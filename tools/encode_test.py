"""Encode 3 seconds of a story without the voice engine: two scenes with a scene change, in four frames (news,
paper with its film grain, story with a quote over the picture and a test tone as music under the voice, and full: the
picture over the whole frame, the same quote and music), with silence as the voice. Checks that the frames, FFmpeg, the music mix and the output format work.
Usage: python tools/encode_test.py stories/mau-boj.json <find folder> <out folder>"""
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
import json
import os
from pathlib import Path
import subprocess
import sys
import wave

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news.custom import Music, load_story   # noqa: E402
from news.render import caption_chunks, encode, use_keywords, use_style   # noqa: E402
from news.voice import Caption   # noqa: E402

SECONDS, RATE = 3.0, 24000


ALL_STYLES = (
    "news", "paper", "story", "full", "band", "album", "magazine", "jidai", "kami", "nazo", "jiken",
    "square", "showa", "sengoku", "shinen", "dagashi", "omotenashi", "mochi", "history", "bbs", "2ch",
    "kiroku", "chiri", "neon", "edo", "kagaku", "yasei", "mukashi", "okane", "shoku", "jinja", "ura",
    "tabi", "jintai", "kotoba", "otona", "showa_cinema", "rekishi",
)


def _encode_one(args: tuple[str, str, str, str]) -> str:
    name, story_s, pictures_s, out_s = args
    story, pictures, out = Path(story_s), Path(pictures_s), Path(out_s)
    release, beats, photos = load_story(story, pictures)
    beats = beats[:2]
    half = SECONDS / len(beats)
    intervals = [(index * half, (index + 1) * half) for index in range(len(beats))]
    captions = [Caption(start, end, caption_chunks(beat.lines[0])[0]) for beat, (start, end) in zip(beats, intervals)]
    use_keywords(release.keywords)

    folder = out / name
    folder.mkdir(parents=True, exist_ok=True)
    scene_beats, scene_release = beats, release
    if name in ("story", "full", "band", "album", "magazine", "jidai", "kami", "nazo", "jiken", "square", "showa",
                "sengoku", "shinen", "dagashi", "omotenashi", "mochi", "history", "bbs", "2ch", "kiroku", "chiri",
                "neon", "edo", "kagaku", "yasei", "mukashi", "okane", "shoku", "jinja", "ura",
                "tabi", "jintai", "kotoba", "otona", "showa_cinema", "rekishi"):
        tone = folder / "tone.ogg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=330:duration=2",
                        "-c:a", "libvorbis", str(tone)], check=True)
        scene_beats = [replace(beats[0], quotes=(0,), era="1921年"), *beats[1:]]
        scene_release = replace(release, music=Music(str(tone), "Test tone.ogg", "", "", ""))
        if name in ("showa", "shinen"):
            scene_beats = [scene_beats[0], replace(scene_beats[1], value="1", headline="暮らしのお金"), *scene_beats[2:]]
        if name == "kiroku":
            scene_beats = [replace(beats[0], quotes=(), era="1877", headline="なぜ英雄は、\n賊軍の将となったのか"),
                           replace(beats[1], value="約32万発", evidence="1日に撃った弾", era="1877年3月",
                                   headline="17昼夜の激戦"), *beats[2:]]
            scene_release = replace(scene_release, kicker="日本最後の内戦", masthead="西南戦争")
        if name in ("bbs", "2ch"):
            scene_beats = [replace(beats[0], posts=(("スレ主", None, None, "続報", True),) + (None,) * (len(beats[0].lines) - 1)),
                           *beats[1:]]
            scene_release = replace(scene_release, masthead="もし私がアレクサンドロスでなかったら", kicker="深夜の掲示板",
                                    extra={"cast": {"スレ主": "#1565c0"}, "clock": None})
        if name == "chiri":
            scene_release = replace(scene_release, kicker="日本の地図ミステリー",
                                    masthead="和歌山県なのに\nなぜ他県に囲まれている？",
                                    extra={"chiri": None, "scene_maps": [None, None]})
        if name == "neon":
            scene_release = replace(scene_release, kicker="人間心理",
                                    masthead="夫婦で、\n言ってはいけない6つの言葉",
                                    extra={"scene_neons": [
                                        {"act": "crossed_bubble", "keyword": "夫婦"},
                                        {"act": "wall_drift", "keyword": "言わなくても", "pill": "わかるでしょ"},
                                    ]})
        if name == "ura":
            scene_release = replace(scene_release, kicker="社会の裏ルール",
                                    extra={"scene_uras": [{"modes": ["red"]}, {"modes": ["gold_box"]}]})
        if name == "yasei":
            scene_release = replace(scene_release, kicker="野生と深海の謎",
                                    extra={"scene_yaseis": [None, None], "line_yellows": [(False,), (True,)]})
        if name in ("edo", "kagaku", "mukashi", "okane", "shoku", "jinja", "tabi", "jintai", "kotoba", "otona", "showa_cinema"):
            scene_beats = [scene_beats[0], replace(scene_beats[1], value="1つ目", evidence="要点チェック：重要データ"), *scene_beats[2:]]
            scene_release = replace(scene_release, kicker="特集アーカイブ")
        if name == "rekishi":
            scene_release = replace(
                scene_release,
                kicker="幕末ドキュメント",
                masthead="新選組",
                extra={"rekishi": {"theme": "nihonshi", "topic": "新選組", "years": "1863–1869"},
                       "scene_rekishis": [{"kind": "hook"}, {"stamp": "1863年 京都"}],
                       "line_rubies": [(), ()]},
            )
        if name in ("square", "mochi"):
            scene_release = replace(scene_release, masthead="もし私がアレクサンドロスでなかったら、ディオゲネスになりたかった")
    wav = folder / "silence.wav"
    with wave.open(str(wav), "wb") as silence:
        silence.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        silence.writeframes(bytes(2 * int(SECONDS * RATE)))
    use_style(name)
    encode(scene_beats, scene_release, photos, False, intervals, captions, wav, folder)
    wav.unlink()
    probe = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,codec_type,width,height,r_frame_rate:"
         "format=duration", "-of", "json", str(folder / "video.mp4")], check=True, capture_output=True).stdout)
    video = next(stream for stream in probe["streams"] if stream["codec_type"] == "video")
    audio = next(stream for stream in probe["streams"] if stream["codec_type"] == "audio")
    found = (video["width"], video["height"], video["r_frame_rate"], video["codec_name"], audio["codec_name"])
    duration = float(probe["format"]["duration"])
    exp_dims = (1920, 1080) if name == "rekishi" else (1080, 1920)
    if found != (*exp_dims, "30/1", "h264", "aac") or not SECONDS - 0.3 <= duration <= SECONDS + 0.3:
        raise RuntimeError(f"error: encode test ({name}): unexpected video {found}, {duration:.2f} s")
    return f"encode test ({name}): OK, {duration:.2f} s, {(folder / 'video.mp4').stat().st_size // 1000} kB"


def main():
    story_s, pictures_s, out_s = sys.argv[1], sys.argv[2], sys.argv[3]
    workers = max(1, min(4, os.cpu_count() or 2))
    tasks = [(name, story_s, pictures_s, out_s) for name in ALL_STYLES]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for msg in pool.map(_encode_one, tasks):
            print(msg, flush=True)


if __name__ == "__main__":
    main()
