"""The source videos of the video channels (owner, 8/12/2026: channels 2, 3, 4, 5, 6, 10 and 11 are cut from the
videos the owner sends), from the box the owner drops them in to the cuts a story shows.

The boxes: one draft release a channel, `nguon-kenh-<NN>` (GitHub → Releases; a draft is seen by the owner only).
The owner drags the video in and presses "Save draft"; the file name says which story it is for.

  python tools/source_clips.py boxes                  every box and the videos in it
  python tools/source_clips.py get <channel> <file> <folder>
                                                      take one video out of a box (the file's name, or its number
                                                      in the list); a video is never kept in the repository
  python tools/video_frames.py <video> <story>        a numbered sheet of its shots with their times (look at it)
  python tools/source_clips.py cut <video> <story> <start>-<end>[,<start>-<end>…] [--source a] [--crop x,y,w,h]
                                                      cut the moments chosen: seconds, or m:ss ("75.4-79.6", "1:15-1:19")

The rules of a cut (owner, 8/12/2026; `python -m news.custom` holds a story to them):
  - 5 seconds at most, moving, WITHOUT the sound of the source (the voice and the music are ours);
  - clean: no burnt-in words or logo in the picture. `--crop x,y,w,h` (fractions of the frame: "0,0.12,1,0.7" keeps
    a band of the middle) cuts them off; a moment that cannot be cut clean is left;
  - no cut twice in one video, and two cuts shown one after the other are taken at least 5 seconds apart in the
    source (two neighbours in a row would play the source on for 10 seconds).

A cut is kept as stories/media/<story>/<source>_<start in tenths of a second>_<length in tenths>.mp4 (source `a`,
from 75.4 s, 4.2 s long: a_00754_042.mp4), so that the checker knows where every cut was taken; the tool prints the
`file:` searches to append to the story. A second source video of the same story is `--source b`. Needs ffmpeg.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

REPO = Path(__file__).resolve().parent.parent
GITHUB = "maihaianh2911-bit/japan-news-video-factory"
VIDEO_CHANNELS = (2, 3, 4, 5, 6, 10, 11)
NAME = re.compile(r"[A-Za-z0-9._-]+")
MOST, APART, TALL = 5.0, 5.0, 1080


def gh(*arguments, binary=False):
    done = subprocess.run(["gh", "api", *arguments], capture_output=True)
    if done.returncode:
        sys.exit(f"error: GitHub: {done.stderr.decode('utf-8', 'replace').strip()[-300:]}")
    return done.stdout if binary else json.loads(done.stdout or b"null")


def boxes():
    """{channel: release} of the boxes `nguon-kenh-<NN>` (drafts are listed for the owner's token)."""
    found = {}
    for page in range(1, 6):
        releases = gh(f"repos/{GITHUB}/releases?per_page=100&page={page}")
        for release in releases:
            match = re.fullmatch(r"nguon-kenh-(\d{2})", release.get("tag_name") or "")
            if match:
                found[int(match[1])] = release
        if len(releases) < 100:
            break
    return found


def show():
    found = boxes()
    for channel in sorted(set(found) | set(VIDEO_CHANNELS)):
        release = found.get(channel)
        if not release:
            print(f"kênh {channel}: chưa có hộp")
            continue
        state = "nháp (chỉ chủ kênh thấy)" if release["draft"] else "ĐÃ CÔNG KHAI — bấm lại thành nháp"
        print(f"kênh {channel}: {release['name']} · {state}")
        for number, asset in enumerate(release.get("assets") or [], 1):
            print(f"   {number}. {asset['name']}  ({asset['size'] / 1e6:.0f} MB, {asset['created_at'][:10]})")
        if not release.get("assets"):
            print("   (trống)")


def get(channel, wanted, folder):
    release = boxes().get(channel) or sys.exit(f"error: no box for channel {channel} (nguon-kenh-{channel:02d})")
    assets = release.get("assets") or []
    asset = assets[int(wanted) - 1] if wanted.isdigit() and 0 < int(wanted) <= len(assets) else next(
        (asset for asset in assets if asset["name"] == wanted), None)
    if not asset:
        sys.exit(f"error: no file {wanted!r} in the box of channel {channel}: " + ", ".join(a["name"] for a in assets))
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / asset["name"]
    out.write_bytes(gh(f"repos/{GITHUB}/releases/assets/{asset['id']}", "-H", "Accept: application/octet-stream",
                       binary=True))
    print(f"{out}  ({out.stat().st_size / 1e6:.0f} MB)")


def seconds_of(text):
    """"75.4" or "1:15.4" → seconds."""
    parts = text.strip().split(":")
    try:
        value = float(parts[-1]) + sum(float(part) * 60 ** power for power, part in enumerate(reversed(parts[:-1]), 1))
    except ValueError:
        sys.exit(f"error: not a time: {text!r} (seconds, or m:ss)")
    return value


def spans_of(text):
    spans = []
    for part in text.split(","):
        if "-" not in part:
            sys.exit(f"error: a cut is <start>-<end>, got {part!r}")
        start, end = (seconds_of(side) for side in part.split("-", 1))
        if end <= start:
            sys.exit(f"error: cut {part}: the end is before the start")
        if end - start > MOST + 0.001:
            sys.exit(f"error: cut {part} lasts {end - start:.1f} s: {MOST:g} s at most")
        spans.append((round(start, 1), round(end - start, 1)))
    return spans


def cut(video, story, spans, source, crop):
    if not NAME.fullmatch(story) or not re.fullmatch(r"[a-z0-9]+", source):
        sys.exit("error: the story name is the name of stories/<name>.json; --source is one lower-case word (a, b, …)")
    video = Path(video)
    if not video.is_file():
        sys.exit(f"error: no such video: {video}")
    folder = REPO / "stories" / "media" / story
    folder.mkdir(parents=True, exist_ok=True)
    chain = []
    if crop:
        try:
            x, y, w, h = (float(value) for value in crop.split(","))
            assert 0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 - x + 1e-6 and 0 < h <= 1 - y + 1e-6
        except (ValueError, AssertionError):
            sys.exit('error: --crop is x,y,w,h as fractions of the frame, e.g. "0,0.12,1,0.7"')
        chain.append(f"crop=trunc(iw*{w}/2)*2:trunc(ih*{h}/2)*2:trunc(iw*{x}/2)*2:trunc(ih*{y}/2)*2")
    chain += [f"scale=-2:'min({TALL},ih)'", "fps=30"]
    for index, (start, length) in enumerate(spans):
        for other_start, other_length in spans[index + 1:index + 2]:   # the next cut of the list: usually shown next
            if start < other_start + other_length + APART and other_start < start + length + APART:
                print(f"note: {start:g} s and {other_start:g} s are less than {APART:g} s apart in the source: never "
                      "show these two one after the other")
        name = f"{source}_{round(start * 10):05d}_{round(length * 10):03d}.mp4"
        done = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", str(video), "-t",
                               f"{length:.3f}", "-an", "-vf", ",".join(chain), "-c:v", "libx264", "-crf", "20",
                               "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                               str(folder / name)], capture_output=True, text=True)
        if done.returncode:
            sys.exit(f"error: ffmpeg: {done.stderr.strip()[-300:]}")
        size = (folder / name).stat().st_size / 1e6
        print(f'"file:stories/media/{story}/{name}",   # {start:g}–{start + length:g} s, {size:.1f} MB')


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("boxes")
    take = commands.add_parser("get")
    take.add_argument("channel", type=int)
    take.add_argument("file")
    take.add_argument("folder")
    cutter = commands.add_parser("cut")
    cutter.add_argument("video")
    cutter.add_argument("story")
    cutter.add_argument("spans")
    cutter.add_argument("--source", default="a")
    cutter.add_argument("--crop")
    args = parser.parse_args(arguments)
    if args.command == "boxes":
        show()
    elif args.command == "get":
        get(args.channel, args.file, args.folder)
    else:
        cut(args.video, args.story, spans_of(args.spans), args.source, args.crop)


if __name__ == "__main__":
    main()
