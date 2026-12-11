"""The clips of a story, each as long as its place in the video (channel 4, the "uchu" frame).

    python tools/uchu_anim/clips.py stories/<name>.json                    # the time of every picture
    python tools/uchu_anim/clips.py stories/<name>.json --stills [clip …]  # three moments of each clip, to look at
    python tools/uchu_anim/clips.py stories/<name>.json --render [clip …]  # the clips, into stories/media/<name>/

A picture of a scene is on screen for its share of the scene's time (news/render.py, `Scene.lengths`), and the next
picture fades in over it for half a second more. A clip plays at its own speed only when it is that long: its time on
screen plus the half second (a shorter clip is slowed down, a longer one is cut). The times come from the voice, so
the voice engine must run (bash tools/voicevox_session.sh), and they change when a line of the story changes: run
this again then.

How each clip is drawn is written in tools/uchu_anim/clips/<name>.json, the clip's file name without ".mp4" as its key
(not under stories/: the workflow takes every .json there for a story):

    {"hajime": {"composition": "taiyo", "props": {"shot": "hajime"}},
     "ginga":  {"composition": "taiyo", "props": {"shot": "ginga", "photo": true}, "crf": 24}}

"seconds" is added to the props here. The story asks for a clip as for a picture: a search
"file:stories/media/<name>/<clip>.mp4" and a pick of it (a clip may be picked before its file exists: the times are
read from the story alone, no find folder is needed). Before the first render: `npm install` in this folder and
`python tools/uchu_anim/prep_earth.py` (or prep.py). The sheets of --stills are tools/uchu_anim/out/stills/<clip>.jpg:
the first frame, the middle, and the last frame seen whole (half a second before the end).
"""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from news import render  # noqa: E402
from news.custom import load_story, picks_of  # noqa: E402
from news.voice import narration  # noqa: E402

FPS, LONGEST = 30, 5.0


def picture_times(path):
    """(scene, pick, start, seconds on screen, what the pick is, its note) for every picture, as the frame will show
    them: the scenes end where the voice ends them, and the pictures of a scene share its time."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    bare = {key: value for key, value in data.items() if key != "music"}
    bare["scenes"] = [{key: value for key, value in scene.items() if key not in ("photo", "product")}
                      for scene in data["scenes"]]
    with tempfile.TemporaryDirectory(prefix="clips-") as scratch:
        copy = Path(scratch) / Path(path).name   # the same name: a trial is told by it
        copy.write_text(json.dumps(bare, ensure_ascii=False), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):   # "scenes without a picture": every one, in this copy
            release, beats, _ = load_story(copy)
        fx = data.get("fx") or {}
        intervals, _ = narration(beats, Path(scratch) / "voice.wav", speed=release.speed,
                                 line_pause=release.line_pause, exact=bool(fx.get("text")),
                                 scene_pause=release.scene_pause)
    searches, rows, start = data.get("searches") or [], [], 0.0
    for index, (scene, (_, end)) in enumerate(zip(data["scenes"], intervals, strict=True)):
        picks = [pick for pick in picks_of(scene) if pick.get("role") != "product"]
        count, total = len(picks), end - start
        if count:
            lengths = [total / count] * count
            if index == 0 and fx and count > 1 and total / count > render.HOOK_SECONDS:   # Scene.lengths
                lengths = [render.HOOK_SECONDS] + [(total - render.HOOK_SECONDS) / (count - 1)] * (count - 1)
            moment = start
            for pick, length in zip(picks, lengths):
                search = searches[int(pick["pick"].split("-")[0]) - 1] if searches else ""
                rows.append((index + 1, pick["pick"], moment, length, search.split(" => ")[0], pick.get("note", "")))
                moment += length
        start = end
    return rows, intervals[-1][1]


def clip_name(search, story):
    """The clip a pick stands for: "file:stories/media/<story>/<clip>.mp4" -> "<clip>" (else nothing)."""
    prefix = f"file:stories/media/{story}/"
    return search[len(prefix):-4] if search.startswith(prefix) and search.endswith(".mp4") else ""


def browser():
    found = os.environ.get("REMOTION_BROWSER") or next(iter(sorted(str(path) for path in Path("/opt/pw-browsers").glob(
        "chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))), "")
    return [f"--browser-executable={found}"] if found else []


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    path, mode, wanted = Path(args[0]), (args[1] if len(args) > 1 else ""), args[2:]
    if mode not in ("", "--stills", "--render"):
        sys.exit(__doc__)
    story = path.stem
    media = ROOT / "stories" / "media" / story
    recipe_file = HERE / "clips" / f"{story}.json"
    recipes = json.loads(recipe_file.read_text(encoding="utf-8")) if recipe_file.is_file() else {}
    rows, total = picture_times(path)
    needs, seen = {}, set()
    print("scene\tpick\tstart\ton screen\tclip needs\twhat")
    for scene, pick, start, length, search, note in rows:
        clip = clip_name(search, story)
        need = min(LONGEST, length + render.PHOTO_FADE) if clip else None
        flag = ""
        if length > LONGEST + 0.005:
            flag = "   <-- over 5 s on screen: give the scene one more picture"
        elif clip and length + render.PHOTO_FADE > LONGEST + 0.005:
            flag = "   <-- the clip cannot be that long (5 s at most): it will be slowed down a little"
        if pick in seen:
            flag += "   <-- picked twice"
        seen.add(pick)
        if clip:
            needs[clip] = need
            if clip not in recipes:
                flag += f"   <-- no entry \"{clip}\" in {recipe_file.relative_to(ROOT)}"
            elif (media / f"{clip}.mp4").is_file():
                have = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                             "csv=p=0", str(media / f"{clip}.mp4")], capture_output=True,
                                            text=True).stdout.strip() or 0)
                if abs(have - need) > 0.06:
                    flag += f"   <-- the file is {have:.2f} s: render it again"
            else:
                flag += "   <-- not rendered yet"
        print(f"{scene}\t{pick}\t{start:.2f}\t{length:.2f}\t{f'{need:.2f}' if clip else '-'}\t"
              f"{clip or search[:48]}{'  ' + note if note else ''}{flag}")
    print(f"the video: {total:.1f} s, {len(rows)} pictures, {len(needs)} of them clips")
    for clip in recipes:
        if clip not in needs:
            print(f"note: {recipe_file.name} has \"{clip}\", which the story does not pick")
    if not mode:
        return
    unknown = [clip for clip in wanted if clip not in needs or clip not in recipes]
    if unknown:
        sys.exit(f"not a clip of this story with an entry in {recipe_file.relative_to(ROOT)}: {', '.join(unknown)}")
    sheets = HERE / "out" / "stills"
    for clip in wanted or [clip for clip in needs if clip in recipes]:
        recipe = recipes[clip]
        seconds = round(needs[clip], 2)
        props = json.dumps({**recipe.get("props", {}), "seconds": seconds}, ensure_ascii=False)
        frames = round(seconds * FPS)
        if mode == "--stills":
            from PIL import Image
            sheets.mkdir(parents=True, exist_ok=True)
            shots = []
            for frame in (0, frames // 2, max(0, frames - 1 - round(render.PHOTO_FADE * FPS))):
                png = sheets / f"{clip}-{frame:03d}.png"
                subprocess.run(["npx", "remotion", "still", "src/index.ts", recipe["composition"], str(png),
                                f"--frame={frame}", f"--props={props}", "--log=error", *browser()],
                               cwd=HERE, check=True)
                with Image.open(png) as shot:
                    shots.append(shot.convert("RGB").resize((360, 640)))
                png.unlink()
            sheet = Image.new("RGB", (360 * len(shots), 640))
            for number, shot in enumerate(shots):
                sheet.paste(shot, (360 * number, 0))
            sheet.save(sheets / f"{clip}.jpg", quality=88)
            print(f"{clip}: {sheets / f'{clip}.jpg'}  ({seconds} s)")
        else:
            media.mkdir(parents=True, exist_ok=True)
            subprocess.run(["npx", "remotion", "render", "src/index.ts", recipe["composition"],
                            str(media / f"{clip}.mp4"), "--codec=h264", f"--crf={recipe.get('crf', 20)}", "--muted",
                            "--log=error", f"--props={props}", *browser()], cwd=HERE, check=True)
            print(f"{clip}: {media / f'{clip}.mp4'}  ({seconds} s)")


if __name__ == "__main__":
    main()
