"""Run the Japanese news video factory."""
import argparse
from dataclasses import asdict
from datetime import datetime, timedelta
import json
import os
from pathlib import Path
import tempfile
import wave

from .custom import KIROKU_LONGEST, StoryError, load_story
from .render import (encode, stills, use_fx, use_host, use_keywords, use_speaker, use_style, use_voice,
                     write_subtitles)
from .sources import JST, discover, get_release
from .story import build_story
from .visuals import find_photos
from .voice import narration, voice_credit

DEMO_URL = "https://www.boj.or.jp/mopo/mpmdeci/state_2025/k250124a.htm"
# Common rules 2 and 3 (CLAUDE.md; owner, 19/11/2026: "chỉ cần trên 61s"; 26/11/2026: "trừ phim ra, còn lại cho về hết
# 61-65s"): every video is 61–65 s (67 s ceiling allows up to 2 s of VOICEVOX pause variance over a 65 s estimate).
# A trial or sample video ("trial": true, or thu, mau, test or demo in the story's name) is the exception.
MINIMUM = 61.0
MAXIMUM = 67.0
# "uchu" (channel 4's space explainer; owner, 9/12/2026: "Bỏ luật thời gian, chỉ cần tối thiểu 60s, còn lại cứ làm theo
# kịch bản t đưa là đc"): at least 60 s and no ceiling: the video is as long as the owner's script.
UCHU_MINIMUM = 60.0
# "fushi" (channel 14's harsh truths; owner, 11/12/2026, of a script of 75.9 s: "Đổi luật, cứ làm đúng như kịch bản t
# gửi, đừng quan tâm đến thời gian"): no ceiling either; the floor of 61 s (common rule 2) stays.
# "xpost" (channel 13's long post; owner, 11/12/2026, asked whether a script of 158 s is cut to 61–65 s or channel 13
# makes long videos like its 197-second sample: "Giữ nguyên, dựng đi"): no ceiling, the floor of 61 s stays.
# "kiroku" (channel 6's documentary; owner, 11/12/2026, of the Yamato script of #203 measured at 84 s: "Trên 60s là
# đc"): at least 60 s, as channel 4, and no ceiling (until then 90–100 s, the machine refusing over 102 s).
# "meiga" (channel 14's secrets of famous paintings since 12/12/2026): as "fushi" was, no ceiling, the floor of 61 s.
NO_CEILING = ("uchu", "fushi", "xpost", "kiroku", "meiga", "chiri", "neon", "edo",
              "kagaku", "mukashi", "okane", "shoku", "jinja", "ura", "yasei", "tabi", "jintai",
              "kotoba", "otona", "showa_cinema", "koshitsu", "rekishi", "misuteri")
# Every video since 11/12/2026 (owner, asked whether the 聖断 script of #205, 82 s, was kept or cut to 64 s: "đã bỏ luật
# cũ rồi cơ mà, giờ chỉ cần trên 60s là đc"): no ceiling for any style; the floors above stay.
ANY_CEILING = False
SIXTY = ("uchu", "kiroku", "chiri", "edo", "kagaku", "mukashi", "okane", "shoku", "jinja", "ura", "yasei", "tabi", "jintai",
         "kotoba", "otona", "showa_cinema", "koshitsu", "rekishi", "misuteri")   # floor is 60 s


def refuse(why, message):
    """Stop before the video is made; on GitHub the issue's failure comment gives `why` (Vietnamese)."""
    if env_path := os.environ.get("GITHUB_ENV"):
        with Path(env_path).open("a", encoding="utf-8") as output:
            output.write(f"WHY={why}\n")
    raise SystemExit(f"error: {message}")


def prepare(args, today):
    if args.demo or args.url:
        release = get_release(DEMO_URL if args.demo else args.url)
        beats = build_story(release)
        if not beats:
            raise ValueError("This release has too little readable material for a grounded video")
        return release, beats
    for entry in discover(today)[:8]:
        try:
            release = get_release(entry.url, entry)
        except (OSError, ValueError) as error:
            print(f"Skipping unreadable release: {error}")
            continue
        if not today - timedelta(days=1) <= release.published <= today:
            continue
        beats = build_story(release)
        if beats:
            return release, beats
    return None, []


def summary(message, ready):
    print(message)
    if summary_path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary_path).open("a", encoding="utf-8") as output:
            output.write(message + "\n")
    if output_path := os.environ.get("GITHUB_OUTPUT"):
        with Path(output_path).open("a", encoding="utf-8") as output:
            output.write(f"ready={'true' if ready else 'false'}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--demo", action="store_true")
    mode.add_argument("--url", help="Official METI, Bank of Japan or national CPI release URL")
    mode.add_argument("--story", type=Path, help="A hand-written story, stories/<name>.json")
    parser.add_argument("--pictures", type=Path, help="Folder of the pictures found for the story")
    parser.add_argument("--stills", type=Path, help="Only save one frame per scene of the story here")
    parser.add_argument("--also-stills", type=Path, help="Save preview stills here in the same pass before encoding video")
    parser.add_argument("--out", type=Path, default=Path("dist"))
    parser.add_argument("--plan-only", action="store_true", help="Print the selected source and Japanese script")
    args = parser.parse_args()
    today = datetime.now(JST).date()
    scene_photos = None
    if args.story:
        try:
            release, beats, scene_photos = load_story(args.story, args.pictures)
        except StoryError as error:
            raise SystemExit(f"error: {error}") from None
        use_style(release.style)
        use_keywords(release.keywords)
        use_fx(release.fx)
        use_voice(release.voice)
        use_host(getattr(release, "host", None))
        use_speaker(getattr(release, "speaker", ""))
        if args.stills:
            args.stills.mkdir(parents=True, exist_ok=True)
            stills(beats, release, scene_photos, args.stills)
            return
        if args.also_stills:
            args.also_stills.mkdir(parents=True, exist_ok=True)
            stills(beats, release, scene_photos, args.also_stills)
    else:
        release, beats = prepare(args, today)
    if not beats:
        summary(f"Không có thông cáo đủ mới và đủ dữ kiện ngày {today} (JST).", False)
        return
    script = "\n\n".join("\n".join(beat.lines) for beat in beats) + "\n"
    print(f"{release.published} | {release.publisher} | {release.url}")
    if args.plan_only:
        print(script)
        return

    if scene_photos is None:
        photo_scenes = [index for index, beat in enumerate(beats) if beat.visual == "photo"]
        scene_photos = {index: [photo] for index, photo
                        in zip(photo_scenes, find_photos(release.publisher, len(photo_scenes)))}
    photos = [photo for scene in scene_photos.values() for photo in scene]
    if args.demo and not photos:
        raise RuntimeError("Demo could not retrieve a verified Bank of Japan archival photograph")
    for photo in photos:
        print(f"Archival photo: {photo.page} ({photo.license})")

    args.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="news-") as scratch:
        wav = Path(scratch) / "voice.wav"
        chap_leads = ()
        if release.style == "rekishi":
            from .rekishi import chapter_leads_of
            chap_leads = chapter_leads_of(release)
        intervals, captions = narration(
            beats, wav, speed=release.speed, line_pause=release.line_pause,
            exact=bool((getattr(release, "fx", None) or {}).get("text")) or release.style in ("neon", "ura", "chiri", "yasei", "kotoba", "otona", "showa_cinema", "koshitsu", "rekishi", "misuteri"),
            scene_pause=release.scene_pause,
            speaker_choice=getattr(release, "speaker", ""),
            warm=(release.style in ("neon", "kotoba", "otona")),
            multi_voice=(release.style == "2ch"),
            punchlines=((getattr(release, "extra", None) or {}).get("line_yellows") or ()) if release.style == "yasei" else (),
            chapter_leads=chap_leads,
        )
        duration = intervals[-1][1]
        if duration > 90 and not args.story:
            intervals, captions = narration(beats, wav, speed=min(1.25, 0.96 * duration / 87))
            duration = intervals[-1][1]
        if duration > 90 and not args.story:
            raise RuntimeError(f"Grounded narration exceeds the 90-second format: {duration:.1f}s")
        least = UCHU_MINIMUM if release.style in SIXTY else MINIMUM
        if args.story and duration < least and not getattr(release, "trial", False):
            refuse(f"lời đọc chỉ dài {duration:.1f} giây, dưới {least:.0f} giây (luật chung số 2): cần viết kịch bản dài "
                   "hơn rồi dựng lại", f"the narration is {duration:.1f} s, under {least:.0f} s (common rule 2): write "
                   'the story longer (a trial or sample video carries "trial": true)')
        # "kiroku" (channel 6's documentary, owner 9/12/2026: "bỏ luật dựng cũ") runs to about 100 s, 2 s of allowance;
        # "uchu" (channel 4) has no ceiling since 9/12/2026, "fushi" (channel 14) and "xpost" (13) since 11/12/2026
        longest = KIROKU_LONGEST + 2.0 if release.style == "kiroku" else MAXIMUM
        ceiling = float((getattr(release, "extra", None) or {}).get("max_seconds") or longest)
        if release.style in NO_CEILING or not ANY_CEILING:
            ceiling = float("inf")
        if args.story and duration > ceiling and not getattr(release, "trial", False):
            refuse(f"lời đọc dài {duration:.1f} giây, vượt trần {ceiling:.0f} giây (luật chung số 3; kênh 6 kiroku: 100 giây): "
                   "cần cắt gọn kịch bản rồi dựng lại", f"the narration is {duration:.1f} s, over {ceiling:.0f} s "
                   '(common rule 3, 61–65 s): cut the story shorter (a trial or sample video carries "trial": true)')
        with wave.open(str(wav)) as voice:
            if voice.getnframes() == 0:
                raise RuntimeError("No voice audio produced")
        encode(beats, release, scene_photos, args.demo, intervals, captions, wav, args.out)
    write_subtitles(captions, args.out / "subtitles.srt")
    (args.out / "script-ja.txt").write_text(script, encoding="utf-8")
    report = {
        "demo": args.demo,
        "duration_seconds": round(duration, 2),
        "release": {"url": release.url, "published": release.published.isoformat(),
                    "publisher": release.publisher, "title": release.title},
        "photos": [photo.credit() for photo in photos],
        "voice_credit": voice_credit(getattr(release, "speaker", ""), [beat.speaker for beat in beats if beat.speaker],
                                     beats=beats, multi_voice=(release.style == "2ch")),
        "music": release.music.credit() if release.music else None,
        "scenes": [
            dict(asdict(beat),
                 visual=beat.visual if index in scene_photos or beat.visual != "photo" else "document",
                 image_url=scene_photos[index][0].page if index in scene_photos else None,
                 image_urls=[photo.page for photo in scene_photos.get(index, [])])
            for index, beat in enumerate(beats)
        ],
    }
    (args.out / "sources.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary(f"{release.publisher} · {release.published} · {duration:.1f} s · "
            f"{len(beats)} cảnh · {len(report['photos'])} ảnh.\n\n{release.url}", True)


if __name__ == "__main__":
    main()
