"""How the voice will read every line of a story, and how long the voice will be — before any render.

python tools/readings.py stories/<name>.json

Common rules 22 and 23 (`CLAUDE.md`, owner 26/11/2026: check before the render, render once). Needs
`pip install pyopenjtalk` in the session (the render does not use it, so it is not in requirements.txt).

1. The reading: each spoken line (its `say` when it has one) in kana, as Open JTalk reads it — the dictionary the
   VOICEVOX engine reads with. Look at names, numbers, counters and kanji with several readings (名, 方, 一言, 間,
   月日 …); a wrong one is written `{"text": "<caption>", "say": "<reading in kana>"}` in the story, and this is
   run again. The engine has a few words of its own on top of the dictionary, so a rare line can still differ.
2. The length: measured on the finished videos of 20–26/11/2026 (34 videos in 青山龍星, speeds 1.08–1.3: 0.5 s off
   on average, 1.8 s at most; a guess from the written characters was 5 s off on average):
       seconds = (0.0975 × kana + 0.425 × commas + 0.59 × lines) ÷ speed × voice
                 + line_pause × lines + scene_pause × scenes
   `commas`: every 、 and every 。？！ inside a line (each is a pause of the voice; a `say` written with a comma
   after every word reads much slower). `voice`: 1 for 青山龍星, the one voice of every video since 27/11/2026 (a
   "speaker" key is not read); the factors of the voices tried before (もち子さん 1.08, 剣崎雌雄 0.99, 玄野武宏
   0.94) stay in VOICES for the record only.
   **Since 30/11/2026 the quote marks and the middle dot count too**: the voice also pauses at a 「 『 （ that does
   not open the line, at a 」 』 ） that does not close it (0.425 each, like a comma) and at every ・ (0.33). Found
   on the videos of 28–30/11/2026: three of four came out 2 to 2.5 s longer than estimated and were rendered again
   (「ジャスト・イン・タイム」, 能の『誓願寺』, 主君・信長). On 17 videos the estimate was then 0.6 s off on average,
   1.9 s at most, with no lean to either side (before: 0.7 s too short on average, 2.8 s at most). **The warning
   "over" now starts at 64 s**: a video estimated at 64–65 s came out over 65 s four times in those 17.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PER_KANA, PER_COMMA, PER_LINE = 0.0975, 0.425, 0.59
VOICES = {"青山龍星": 1.0, "もち子さん": 1.08, "剣崎雌雄": 0.99, "玄野武宏": 0.94}
DEFAULT_VOICE = "青山龍星"
DEFAULT_SPEED = 0.96          # news/custom.py: the speed of a story without "pace"
MINIMUM, MARGIN = 61.0, 2.0   # common rule 2, and the margin of common rule 23
LOUD = 2.4                    # "voice" of every new story (CLAUDE.md, "The rules of each kind of video")
MAXIMUM = 65.0                # common rule 3 (owner, 26/11/2026: every video 61–65 s, the film channel excepted)
OVER = 64.0                   # the estimate warns from here: the real voice can come out a second longer
PER_BRACKET, PER_DOT = 0.425, 0.33   # a quote mark inside a line, a middle dot: pauses of the voice (30/11/2026)
MARKS = "、，,。！？!?"
OPENING, CLOSING = "「『（(", "」』）)"


def inner_pauses(text):
    """(quote marks, middle dots) the voice pauses at inside a line: a mark that opens the line, closes it or
    stands beside a comma or a full stop adds nothing of its own."""
    text = text.rstrip(LINE_END)
    opening = sum(1 for at, char in enumerate(text) if char in OPENING and at > 0 and text[at - 1] not in MARKS)
    closing = sum(1 for at, char in enumerate(text)
                  if char in CLOSING and at < len(text) - 1 and text[at + 1] not in MARKS)
    return opening + closing, text.count("・")
KANA = re.compile(r"[ァ-ヺー]")
PAUSES = re.compile(r"[、，,。！？!?]")
LINE_END = "。．.！？!?」』）) 　"


def spoken(line):
    return line if isinstance(line, str) else line.get("say") or line["text"]


def main(path):
    try:
        import pyopenjtalk
    except ImportError:
        sys.exit("pip install pyopenjtalk   (the dictionary of the voice engine; then run this again)")
    story = json.loads(Path(path).read_text(encoding="utf-8"))
    pace = story.get("pace") or {}
    speed = float(pace.get("speed", DEFAULT_SPEED))
    line_pause, scene_pause = float(pace.get("line_pause", 0.0)), float(pace.get("scene_pause", 0.0))
    scenes = story.get("scenes") or []
    seconds = kana = commas = lines = 0
    for number, scene in enumerate(scenes, 1):
        name = DEFAULT_VOICE   # the one voice: a "speaker" key is not read (news/voice.py, owner 27/11/2026)
        print(f"\n{number}. {scene.get('label', '')}")
        for line in scene.get("lines") or []:
            if isinstance(line, dict) and line.get("sound"):   # the source's own sound: its real length
                length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                               "csv=p=0", line["sound"]], capture_output=True, text=True,
                                              check=True).stdout.strip())
                seconds += length + line_pause
                lines += 1
                print(f"   {line['text']}")
                print(f"   → (the source's own sound, {length:.1f} s: {line['sound']})")
                continue
            text = spoken(line)
            reading = pyopenjtalk.g2p(text, kana=True)
            k, c = len(KANA.findall(reading)), len(PAUSES.findall(text.rstrip(LINE_END)))
            kana, commas, lines = kana + k, commas + c, lines + 1
            brackets, dots = inner_pauses(text)
            seconds += ((PER_KANA * k + PER_COMMA * c + PER_BRACKET * brackets + PER_DOT * dots + PER_LINE) / speed
                        * VOICES.get(name, 1.0) + line_pause)
            shown = line if isinstance(line, str) else line["text"]
            print(f"   {shown}")
            print(f"   → {reading}" + ("   (say)" if not isinstance(line, str) and line.get("say") else ""))
        seconds += scene_pause
    voice = DEFAULT_VOICE
    print(f"\n{kana} kana, {commas} pauses, {lines} lines, {len(scenes)} scenes; {voice} at speed {speed:g}"
          f" (pauses {line_pause:g} / {scene_pause:g})")
    print(f"estimated voice: {seconds:.1f} s")
    if '"speaker"' in Path(path).read_text(encoding="utf-8"):
        print(f'note: "speaker" is not read: every video is read by {DEFAULT_VOICE} (owner, 27/11/2026); leave the key out')
    if seconds < MINIMUM + MARGIN:
        print(f"warning: under {MINIMUM + MARGIN:g} s: the video must pass {MINIMUM:g} s (common rule 2) with a "
              f"margin of {MARGIN:g} s (common rule 23): add true details of the same story before the render "
              f"(a trial or sample video is the exception)")
    if seconds > MAXIMUM:
        print(f"warning: over {MAXIMUM:g} s: every video is {MINIMUM:g}–{MAXIMUM:g} s (common rule 3): cut it to the main "
              f"thread before the render (only the film channel, 2–3 minutes, is longer)")
    elif seconds > OVER:
        print(f"warning: over {OVER:g} s: the real voice can come out a second longer than this estimate, and the "
              f"video must stay under {MAXIMUM:g} s (common rule 3): aim at {MINIMUM + MARGIN:g}–{OVER:g} s, cut a "
              f"few words before the render")
    if float(story.get("voice", 1.0)) < LOUD:
        print(f'warning: the sound is at {float(story.get("voice", 1.0)):g}: every new story carries "voice": {LOUD:g} '
              f'(owner, 26/11/2026: every video is loud)')
    others = sorted({(scene.get("speaker") or story.get("speaker") or DEFAULT_VOICE).split("/")[0]
                     for scene in scenes} - {DEFAULT_VOICE})
    if others:
        print(f"warning: the voice is {', '.join(others)}: every channel reads in {DEFAULT_VOICE} (common rule 21); "
              f"another voice only in a trial the owner asks for")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
