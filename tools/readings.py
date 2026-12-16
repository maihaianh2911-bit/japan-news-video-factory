"""How the voice will read every line of a story, and how long the voice will be — before any render.

python tools/readings.py stories/<name>.json

Common rules 22 and 23 (`CLAUDE.md`, owner 26/11/2026: check before the render, render once). Needs
`pip install pyopenjtalk` in the session (the render does not use it, so it is not in requirements.txt).

1. The reading: each spoken line (its `say` when it has one) in kana, as Open JTalk reads it — the dictionary the
   VOICEVOX engine reads with. Look at names, numbers, counters and kanji with several readings (名, 方, 一言, 間,
   月日 …); a wrong one is written `{"text": "<caption>", "say": "<reading in kana>"}` in the story, and this is
   run again. The engine has a few words of its own on top of the dictionary, so a rare line can still differ.
2. The length. **Measured again on 8/12/2026 against the voice engine itself** (the 977 lines of 70 stories, asked
   of VOICEVOX 0.26.1 in a session: 0.3 s off on average for a whole story, 1.2 s at most; the formula before it was
   0.9 s off on average and 3.4 s at most on the same stories):
       seconds = (0.107 × moras + 0.43 × pauses + 0.15 × questions + 0.32 × lines) ÷ speed
                 + line_pause × lines + scene_pause × scenes
   `moras`: the kana of the reading, a small ャ ュ ョ ァ ィ ゥ ェ ォ not counted (キャ is one sound: counting it as two
   was the larger half of the old error). `pauses`: every place inside a line where the voice stops — a run of
   marks between two spoken stretches counts once, whatever it holds: 、 。 ！？ … 「」 ・ 〜 ― → 【】 ： or a space
   (！？ is one pause, 」「 is one, …… is one; the count is the engine's own on all 977 lines). A mark that opens or
   closes the line adds nothing. A `say` written with a comma after every word reads much slower. `questions`:
   every ？ (the voice ends a question on one more sound, rising).
   The formula of 20–30/11/2026 (0.0975 a kana, 0.425 a comma or quote mark, 0.33 a middle dot, 0.59 a line) counted
   ！？ twice and … not at all: the board stories of 8/12/2026, full of both, came out 1.0 and 1.8 s longer.
3. **With a voice engine in the session the length is measured, not estimated** (`bash tools/voicevox_session.sh`
   starts one on 127.0.0.1:50021; `VOICEVOX_URL` names another): the tool asks it for the length of every sound of
   every line, as the voice step does, and prints `measured with the voice engine`; on five finished videos
   (62.7–65.8 s) that was 0.13 s from the real length at most. Without an engine it prints the estimate.
   The tool warns under 63 s (rule 2 and its margin). Since 11/12/2026 a video has no ceiling (owner: "giờ chỉ cần
   trên 60s là đc", common rule 3): it no longer warns of a long script.
"""
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

PER_MORA, PER_PAUSE, PER_LINE = 0.107, 0.43, 0.32
QUESTIONS = re.compile(r"[？?]+")
VOICES = {"青山龍星": 1.0, "もち子さん": 1.08, "剣崎雌雄": 0.99, "玄野武宏": 0.94}   # the record of the voices tried
DEFAULT_VOICE = "青山龍星"
DEFAULT_SPEED = 0.96          # news/custom.py: the speed of a story without "pace"
MINIMUM, MARGIN = 61.0, 2.0   # common rule 2, and the margin of common rule 23
LOUD = 2.4                    # "voice" of every new story (CLAUDE.md, "The rules of each kind of video")
MAXIMUM = 65.0                # common rule 3 (owner, 26/11/2026: every video 61–65 s, the film channel excepted)
OVER = 64.0                   # the estimate warns from here: the real voice can come out a second longer
KANA = re.compile(r"[ァ-ヺー]")
SMALL = "ャュョァィゥェォヮ"
# what the voice says: kana, kanji, digits, letters and the few signs it reads aloud; anything else is a break
SPOKEN = r"0-9０-９A-Za-zＡ-Ｚａ-ｚぁ-ゖァ-ヺー々〆ヶ一-鿿㐀-䶿%％&＆+＋"
BREAKS = re.compile(rf"(?<=[{SPOKEN}])[^{SPOKEN}]+(?=[{SPOKEN}])")
NO_BREAK = re.compile(r"(?<=[0-9０-９])[.．,，](?=[0-9０-９])|(?<=[A-Za-z])\.")   # 1.5, 1,000, No.1: read through
ENGINE = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021")
PRE, POST, PAUSE_SCALE = 0.07, 0.12, 0.72   # as the voice step sets them (news/voice.py)
UPSPEAK = 0.15   # a question ends on one more sound, rising (the engine adds it when it makes the sound)


def pauses_in(text):
    """How often the voice stops inside a line: once at every run of marks between two spoken stretches."""
    return len(BREAKS.findall(NO_BREAK.sub("0", text)))


def moras_of(reading):
    return len(KANA.findall(reading)) - sum(reading.count(small) for small in SMALL)


def spoken(line):
    return line if isinstance(line, str) else line.get("say") or line["text"]


def engine_voices():
    """All speakers from the session's VOICEVOX engine, or None when no engine answers."""
    try:
        with urllib.request.urlopen(ENGINE + "/speakers", timeout=3) as answer:
            return json.load(answer)
    except (OSError, ValueError):
        return None


def speaker_id_in(voices, name=DEFAULT_VOICE, wanted="ノーマル"):
    if not voices:
        return None
    for voice in voices:
        if voice.get("name") == name:
            styles = voice.get("styles") or []
            for st in styles:
                if st.get("name") == wanted:
                    return st["id"]
            if styles:
                return styles[0]["id"]
    return None


def engine_speaker():
    """The id of 青山龍星 (ノーマル) in the voice engine of the session, or None when no engine answers."""
    return speaker_id_in(engine_voices(), DEFAULT_VOICE, "ノーマル")


ROLE_PACE_FACTOR = {
    "青山龍星": 1.00,
    "四国めたん": 1.11,
    "No.7": 1.12,
    "冥鳴ひまり": 1.08,
    "玄野武宏": 0.99,
    "剣崎雌雄": 1.00,
}


def engine_seconds(text, speaker, speed):
    """The real length of one line: the lengths the engine gives for every sound and pause, as the voice step
    sets them (no sound is made). None when the engine does not answer for this line."""
    address = ENGINE + "/audio_query?" + urllib.parse.urlencode({"text": text, "speaker": speaker})
    try:
        with urllib.request.urlopen(urllib.request.Request(address, data=b"", method="POST"), timeout=60) as answer:
            query = json.load(answer)
    except (OSError, ValueError):
        return None
    total = PRE + POST
    for phrase in query.get("accent_phrases") or []:
        total += sum((mora.get("consonant_length") or 0.0) + (mora.get("vowel_length") or 0.0)
                     for mora in phrase.get("moras") or [])
        total += ((phrase.get("pause_mora") or {}).get("vowel_length") or 0.0) * PAUSE_SCALE
        moras = phrase.get("moras") or []
        if phrase.get("is_interrogative") and moras and (moras[-1].get("pitch") or 0.0) > 0:
            total += UPSPEAK
    return total / speed


def picture_lengths(scenes, starts, end, real):
    """"xpost" / "2ch": how long every picture stays, from the line it pops in with to the next picture; a
    picture over 5 s is named before the render (owner, 12/12/2026, of #204, where three stood 5.4–6.1 s: every
    picture at most 5 s). The same rule as the frame: a picture comes in as the voice reaches its
    line ("line", or the lines of the scene shared in order), and stays until the next one comes."""
    which = 1 if real else 0
    shown = []
    for number, scene in enumerate(scenes):
        picks = scene.get("photo") or []
        picks = [picks] if isinstance(picks, (str, dict)) else picks
        count = len(scene.get("lines") or [])
        for order, pick in enumerate(picks):
            pick = {"pick": pick} if isinstance(pick, str) else pick
            line = pick.get("line", order * count // max(1, len(picks)))
            line = min(line, count - 1)
            start = starts[number, line][which] if (number, line) in starts else None
            if start is not None:
                shown.append((0.0 if start <= 0.12 else start, number + 1, pick.get("pick", "?")))
    if not shown:
        return
    shown.sort()
    longest = 5.0 if real else 4.7   # an estimate can come out a few tenths longer
    over = []
    for (start, scene, pick), after in zip(shown, shown[1:] + [(end[which], 0, "")]):
        if after[0] - start > longest:
            over.append(f"{pick} (scene {scene}, {start:.1f}–{after[0]:.1f} s: {after[0] - start:.1f} s)")
    print(f"{len(shown)} pictures, {sum(after[0] - start for (start, _, _), after in zip(shown, shown[1:] + [(end[which], 0, '')])) / len(shown):.1f} s each on average")
    if over:
        print(f"warning: {len(over)} picture(s) {'over 5 s' if real else 'near or over 5 s'} (every picture at most "
              f"5 s): give the line a picture of its own, or move a picture to an earlier or later line: "
              + "; ".join(over))


def main(path):
    try:
        import pyopenjtalk
    except ImportError:
        sys.exit("pip install pyopenjtalk   (the dictionary of the voice engine; then run this again)")
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from news.voice import role_voice
    story = json.loads(Path(path).read_text(encoding="utf-8"))
    multi_voice = story.get("style") == "2ch"
    pace = story.get("pace") or {}
    speed = float(pace.get("speed", DEFAULT_SPEED))
    line_pause, scene_pause = float(pace.get("line_pause", 0.0)), float(pace.get("scene_pause", 0.0))
    scenes = story.get("scenes") or []
    voices = engine_voices()
    speaker = speaker_id_in(voices, DEFAULT_VOICE, "ノーマル")
    used_voices = []
    seconds = measured = 0.0
    moras = pauses = lines = 0
    starts = {}   # (scene, line) → when the voice reaches it: the estimate, and the engine's measure when there is one
    for number, scene in enumerate(scenes, 1):
        print(f"\n{number}. {scene.get('label', '')}")
        for index, line in enumerate(scene.get("lines") or []):
            starts[number - 1, index] = (seconds, measured)
            if isinstance(line, dict) and line.get("sound"):   # the source's own sound: its real length
                length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                               "csv=p=0", line["sound"]], capture_output=True, text=True,
                                              check=True).stdout.strip())
                seconds += length + line_pause
                measured += length + line_pause
                lines += 1
                print(f"   {line['text']}")
                print(f"   → (the source's own sound, {length:.1f} s: {line['sound']})")
                continue
            who = (line.get("who") or "").strip() if (multi_voice and isinstance(line, dict)) else ""
            v_name, v_style = role_voice(who) if multi_voice else (DEFAULT_VOICE, "ノーマル")
            if v_name not in used_voices:
                used_voices.append(v_name)
            line_spk = speaker_id_in(voices, v_name, v_style) if (speaker is not None and multi_voice) else speaker
            text = spoken(line)
            reading = pyopenjtalk.g2p(text, kana=True)
            m, c = moras_of(reading), pauses_in(text)
            moras, pauses, lines = moras + m, pauses + c, lines + 1
            factor = ROLE_PACE_FACTOR.get(v_name, 1.0) if multi_voice else 1.0
            estimate = factor * (PER_MORA * m + PER_PAUSE * c + UPSPEAK * len(QUESTIONS.findall(text)) + PER_LINE) / speed
            seconds += estimate + line_pause
            real = engine_seconds(text, line_spk, speed) if line_spk is not None else None
            if real is None:
                speaker = None   # no engine, or it stopped answering: the estimate from here on
            measured += (estimate if real is None else real) + line_pause
            shown = line if isinstance(line, str) else line["text"]
            who_tag = f"[{who} → {v_name}] " if (multi_voice and who) else (f"[語り → {v_name}] " if multi_voice else "")
            print(f"   {who_tag}{shown}")
            print(f"   → {reading}" + ("   (say)" if not isinstance(line, str) and line.get("say") else ""))
        seconds += scene_pause
        measured += scene_pause
    voice_summary = " / ".join(used_voices) if multi_voice and used_voices else DEFAULT_VOICE
    print(f"\n{moras} moras, {pauses} pauses, {lines} lines, {len(scenes)} scenes; {voice_summary} at speed {speed:g}"
          f" (pauses {line_pause:g} / {scene_pause:g})")
    print(f"estimated voice: {seconds:.1f} s")
    if speaker is not None:
        print(f"measured with the voice engine: {measured:.1f} s   (the length the video will have)")
        seconds = measured
    else:
        print("(no voice engine in this session: `bash tools/voicevox_session.sh` starts one, and the length is "
              "then measured instead of estimated)")
    if story.get("style") in ("xpost", "2ch"):
        picture_lengths(scenes, starts, (seconds, measured), speaker is not None)
    if '"speaker"' in Path(path).read_text(encoding="utf-8") and not multi_voice:
        print(f'note: "speaker" is not read: every video is read by {DEFAULT_VOICE} (owner, 27/11/2026); leave the key out')
    # "kiroku" (channel 6's documentary, owner 9/12/2026: "bỏ luật dựng cũ"): about 90–100 s instead of 61–65 s
    kiroku = story.get("style") == "kiroku"
    top, near = (100.0, 98.0) if kiroku else (MAXIMUM, OVER)
    rule = "; the kiroku frame of channel 6: up to 100 s" if kiroku else ""
    # "uchu" (channel 4; owner, 9/12/2026: "Bỏ luật thời gian, chỉ cần tối thiểu 60s"): at least 60 s, no ceiling;
    # "fushi" (channel 14; owner, 11/12/2026: "cứ làm đúng như kịch bản t gửi, đừng quan tâm đến thời gian"): no
    # ceiling, at least 61 s (common rule 2)
    # "kiroku" (channel 6; owner, 11/12/2026: "Trên 60s là đc"): at least 60 s, no ceiling (until then 90–100 s)
    least = 60.0 if story.get("style") in ("uchu", "kiroku") else MINIMUM
    # "xpost" (channel 13; owner, 11/12/2026, of a script of 158 s: "Giữ nguyên, dựng đi"): no ceiling either
    # every video since 11/12/2026 (owner: "đã bỏ luật cũ rồi cơ mà, giờ chỉ cần trên 60s là đc"): no ceiling at all
    top = near = float("inf")
    if speaker is not None:   # measured: the length is known to a few tenths of a second
        if seconds < least + 0.5:
            print(f"warning: under {least:g} s, or too near it: the machine refuses a voice under {least:g} s "
                  f"(common rule 2): add true details of the same story before the render (a trial or sample video "
                  f"is the exception)")
        elif seconds > top:
            print(f"warning: over {top:g} s: every video is {least:g}–{top:g} s (common rule 3{rule}): cut it to "
                  f"the main thread before the render (only the film channel, 2–3 minutes, is longer)")
    elif seconds < least + MARGIN:
        print(f"warning: under {least + MARGIN:g} s: the video must pass {least:g} s (common rule 2) with a "
              f"margin of {MARGIN:g} s (common rule 23): add true details of the same story before the render "
              f"(a trial or sample video is the exception)")
    elif seconds > top:
        print(f"warning: over {top:g} s: every video is {least:g}–{top:g} s (common rule 3{rule}): cut it to the main "
              f"thread before the render (only the film channel, 2–3 minutes, is longer)")
    elif seconds > near:
        print(f"warning: over {near:g} s: the real voice can come out a second longer than this estimate, and the "
              f"video must stay under {top:g} s (common rule 3{rule}): aim at {least + MARGIN:g}–{near:g} s, cut a "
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
