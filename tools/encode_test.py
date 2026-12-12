"""Encode 3 seconds of a story without the voice engine: two scenes with a scene change, in four frames (news,
paper with its film grain, story with a quote over the picture and a test tone as music under the voice, and full: the
picture over the whole frame, the same quote and music), with silence as the voice. Checks that the frames, FFmpeg, the music mix and the output format work.
Usage: python tools/encode_test.py stories/mau-boj.json <find folder> <out folder>"""
from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import wave

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news.custom import Music, load_story   # noqa: E402
from news.render import caption_chunks, encode, use_keywords, use_style   # noqa: E402
from news.voice import Caption   # noqa: E402

SECONDS, RATE = 3.0, 24000


def main():
    story, pictures, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    release, beats, photos = load_story(story, pictures)
    beats = beats[:2]
    half = SECONDS / len(beats)
    intervals = [(index * half, (index + 1) * half) for index in range(len(beats))]
    captions = [Caption(start, end, caption_chunks(beat.lines[0])[0]) for beat, (start, end) in zip(beats, intervals)]
    use_keywords(release.keywords)
    for name in ("news", "paper", "story", "full", "band", "album", "magazine", "jidai", "kami", "nazo", "jiken", "square", "showa", "sengoku", "shinen", "dagashi", "omotenashi", "mochi", "history", "bbs", "2ch", "countdown", "kiroku", "uchu", "xpost", "fushi", "ikimono", "meiga"):
        folder = out / name
        folder.mkdir(parents=True, exist_ok=True)
        scene_beats, scene_release = beats, release
        if name in ("story", "full", "band", "album", "magazine", "jidai", "kami", "nazo", "jiken", "square", "showa",
                    "sengoku", "shinen", "dagashi", "omotenashi", "mochi", "history", "bbs", "2ch", "countdown", "kiroku", "uchu", "xpost", "fushi", "ikimono", "meiga"):   # the first line printed big as a quote, a test tone as the music
            tone = folder / "tone.ogg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=330:duration=2",
                            "-c:a", "libvorbis", str(tone)], check=True)
            scene_beats = [replace(beats[0], quotes=(0,), era="1921年"), *beats[1:]]
            scene_release = replace(release, music=Music(str(tone), "Test tone.ogg", "", "", ""))
            if name in ("showa", "shinen"):   # the second scene a chapter card on its picture, with the hit on the sound
                scene_beats = [scene_beats[0], replace(scene_beats[1], value="1", headline="暮らしのお金"), *scene_beats[2:]]
            if name == "kiroku":   # the title card (no quote), then a scene with its card, its year and its red label
                scene_beats = [replace(beats[0], quotes=(), era="1877", headline="なぜ英雄は、\n賊軍の将となったのか"),
                               replace(beats[1], value="約32万発", evidence="1日に撃った弾", era="1877年3月",
                                       headline="17昼夜の激戦"), *beats[2:]]
                scene_release = replace(scene_release, kicker="日本最後の内戦", masthead="西南戦争")
            if name in ("bbs", "2ch"):   # the board: the first line a post, the second scene the narrator
                scene_beats = [replace(beats[0], posts=(("スレ主", None, None, "続報", True),) + (None,) * (len(beats[0].lines) - 1)),
                               *beats[1:]]
                scene_release = replace(scene_release, masthead="もし私がアレクサンドロスでなかったら", kicker="深夜の掲示板",
                                        extra={"cast": {"スレ主": "#1565c0"}, "clock": None})
            if name == "uchu":   # the purple tag, the hook in the middle, then a scene with its big label at the top
                scene_beats = [scene_beats[0], replace(scene_beats[1], value="約64光年"), *scene_beats[2:]]
                scene_release = replace(scene_release, kicker="宇宙の不思議")
            if name == "ikimono":   # the green tag, the hook under the window, then a scene with its big label on top
                scene_beats = [scene_beats[0], replace(scene_beats[1], value="体長 約50cm"), *scene_beats[2:]]
                scene_release = replace(scene_release, kicker="生き物の不思議")
            if name == "meiga":   # the crimson tag, the hook under the painting, then a scene with its big label on top
                scene_beats = [scene_beats[0], replace(scene_beats[1], value="1859年"), *scene_beats[2:]]
                scene_release = replace(scene_release, kicker="名画の秘密")
            if name == "xpost":   # the long post: its title on top, every line a paragraph, no picture
                scene_release = replace(scene_release, masthead="亡くなった同級生を41人目の卒業生にした話",
                                        extra={"cast": {}, "clock": None})
            if name == "fushi":   # the white cover (no quote, no caption), then a scene with its card and the hit
                scene_beats = [replace(beats[0], quotes=()), replace(beats[1], value="残酷な理由", evidence="1つ目"),
                               *beats[2:]]
                scene_release = replace(scene_release, kicker="残酷な理由3選", masthead="なぜ「優しい人」ほど\n一生貧乏なのか？")
            if name == "countdown":   # the clock over the full-screen frame
                scene_release = replace(scene_release, extra={"cast": {}, "clock": 60})
            if name in ("square", "mochi"):   # its title: a real line of the story, up to 3 rows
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
        if found != (1080, 1920, "30/1", "h264", "aac") or not SECONDS - 0.3 <= duration <= SECONDS + 0.3:
            sys.exit(f"error: encode test ({name}): unexpected video {found}, {duration:.2f} s")
        print(f"encode test ({name}): OK, {duration:.2f} s, {(folder / 'video.mp4').stat().st_size // 1000} kB")


if __name__ == "__main__":
    main()
