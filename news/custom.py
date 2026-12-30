"""Load a story written by hand (stories/<name>.json) with the pictures chosen for it.

python -m news.custom stories/<name>.json [<find folder>]   checks a story (and its picks against the find index)
"""
from dataclasses import dataclass
from datetime import date
from difflib import get_close_matches
import json
from pathlib import Path
import re
import sys

from PIL import Image, ImageOps

from .captions import caption_path, check as check_caption
from .clips import Clip
from .edits import cut_problems, move_problems
from .koshitsu import SENGOKU_BANNED_TERMS, koshitsu_problems
from .sources import Release
from .story import Beat
from .visuals import Footage, Photo

STORY_KEYS = {"stage", "title", "date", "source", "source_url", "searches", "scenes", "issue", "style", "kicker",
              "music", "pace", "fx", "voice", "masthead", "speaker", "host", "keywords", "trial", "cast", "clock",
              "max_seconds", "review", "chiri", "rekishi"}
STYLES = ("news", "paper", "story", "history", "full", "band", "square", "slide", "album", "magazine", "jidai", "goods",
          "kami", "nazo", "jiken", "showa", "sengoku", "shinen", "dagashi", "omotenashi", "mochi", "bbs", "2ch",
          "countdown", "kiroku", "uchu", "xpost", "fushi", "ikimono", "meiga", "chiri", "neon", "edo",
          "kagaku", "mukashi", "okane", "shoku", "jinja", "ura", "yasei", "tabi", "jintai",
          "kotoba", "otona", "showa_cinema", "koshitsu", "rekishi", "misuteri")
UNCOVERED_STYLES = ("edo", "kagaku", "mukashi", "okane", "shoku", "jinja", "ura", "yasei", "tabi", "jintai",
                    "kotoba", "otona", "showa_cinema", "koshitsu", "rekishi", "misuteri")
# "fushi" (channel 14, owner 9/12/2026: "chốt kênh này vào kênh 14", then "Ok chốt, đẩy lên nhánh main thay cho luật
# cũ"): harsh truths about money and life over drawn Showa caricatures. The first scene is the cover: the "masthead"
# (the title, FUSHI_TITLE characters at most) in a grey box, the "kicker" (「残酷な理由3選」) under it; a scene's "value"
# is the card of its turn (「1つ目」 as its "evidence"), FUSHI_VALUE characters at most.
FUSHI_TITLE, FUSHI_KICKER, FUSHI_VALUE = 52, 24, 36
# "uchu" (channel 4, owner 9/12/2026, sending two space shorts: "dạng này dựng đc ko, nếu đc thì làm cho kênh 4"): the
# planet over a starfield; a picture's "note" (or a scene's "value") stands big at the top: a name, a figure.
# "kiroku" (channel 6, owner 9/12/2026: "dựng kiểu này nhưng nhanh hơn, thế này lâu quá, bỏ luật dựng cũ"): the calm
# documentary of an event of history, rich in figures, about 90–100 s (KIROKU_LONGEST); each picture may carry a
# "note", what it shows, printed small at its left.
KIROKU_LONGEST = 100
NOTE_MOST = 24   # characters of a picture's note
# A "kiroku" scene with "points" is the summary of the sample (「満州国が13年で終わった3つの理由」, 11/12/2026): its
# headline in gold on top, a card for each point under it, side by side, each coming in with its line.
KIROKU_POINT, KIROKU_POINT_NOTE = 12, 24
# The frames of 8/12/2026. "bbs" (channel 7, a thread board) and "2ch" (channels 12 and 13, a family story told by its
# speakers) put posts on a board: a line carries "who" (and "post", "reply", "tag", "strong"). "countdown" (channel
# 14's 60-second situations until 9/12/2026, now no channel's) is the full-screen frame with a clock: "clock".
TALK_STYLES = ("bbs", "2ch")
# "xpost" and "neon" (channel 13 starry stage + neon stickmen): drawn in code, no headline or photo required.
TEXT_STYLES = TALK_STYLES + ("xpost", "neon")
# The stages of a story. "script" (8/12/2026): the script side pushed the story with its caption and its issue; the
# machine only checks it. Claude then adds the searches (stage "find") and the picks (stage "render").
STAGES = ("script", "find", "render")
NEW_RULES = "2026-12-09"   # stories dated from this day: no picture or cut twice in a video, source cuts apart
COLOUR = re.compile(r"^#[0-9a-fA-F]{6}$")
SCENE_KEYS = {"label", "headline", "lines", "value", "evidence", "photo", "cut", "why", "era", "speaker", "points",
              "product", "map", "neon", "ura", "yasei", "okane", "tabi", "jintai", "koshitsu", "kagaku", "rekishi", "misuteri", "fushi"}
LINE_KEYS = {"text", "say", "quote", "sound", "who", "post", "reply", "tag", "strong", "yellow", "voice_role", "ruby"}
QUOTE_MOST = 56   # characters of a quote line: 4 rows (owner, 21/11/2026: 3 rows, 42; 25/11/2026: "Cho phép kể hết ý chứ k ép xuống 3 dòng")
PHOTO_KEYS = {"pick", "focus", "fit", "move", "tone", "depth", "start", "seconds", "enhance", "note", "line"}
FX_KEYS = {"motion", "depth", "text", "face", "enhance", "gentle", "window"}
TONES = ("sepia", "mono", "color")
MUSIC_KEYS = {"pick", "volume", "start"}
PACE_KEYS = {"speed", "line_pause", "scene_pause"}
PACE_LIMITS = {"speed": (0.7, 1.3), "line_pause": (0.0, 2.0), "scene_pause": (0.0, 3.0)}


@dataclass(frozen=True)
class Music:
    """A quiet piece under the voice: a file of the find folder (search "music:…") and its credit."""
    path: str
    title: str
    page: str
    creator: str
    license: str
    volume: float = 1.0   # 1 = the usual level under the voice (about 17 dB below it); 0.5 quieter, 1.5 louder
    start: float = 0.0    # seconds of the recording skipped (a silence or a noise at its beginning)

    def credit(self):
        return {"title": self.title, "page": self.page, "creator": self.creator, "license": self.license}
PICK = re.compile(r"^([1-9][0-9]*)-([1-9][0-9]*)$")
NAME = re.compile(r"^[A-Za-z0-9._-]+$")
# prefixes of a search; without one: Commons words
SEARCH_KINDS = ("file", "music", "video", "web", "url", "page", "jps", "nasa", "wiki", "geo")
WISH = "=>"                                                     # "<search> => <what the picture must show>"
GEO = re.compile(r"^(-?\d+(?:\.\d+)?)\s*[,; ]\s*(-?\d+(?:\.\d+)?)(?:\s+(\d+)\s*m?)?$")
NOT_LATIN = re.compile(r"[^\x00-\u024f\u2000-\u206f]")          # Japanese, Chinese, Cyrillic …: the ranking reads English


class StoryError(ValueError):
    """A story file that cannot be used; the message lists every problem found."""


def unknown(keys, allowed, where):
    problems = []
    for key in sorted(set(keys) - allowed):
        guess = get_close_matches(key, allowed, n=1)
        hint = f" (did you mean {guess[0]!r}?)" if guess else f" (allowed: {', '.join(sorted(allowed))})"
        problems.append(f"{where}: unknown key {key!r}{hint}")
    return problems


def text_problem(value, where, *, required=True):
    if value is None and not required:
        return []
    if not isinstance(value, str) or (required and not value.strip()):
        return [f"{where} must be a non-empty string, got {value!r}"]
    return []


def search_parts(search):
    """(kind, words, wish) of a search: "wiki:美空ひばり => a singer on a stage" → ("wiki", "美空ひばり",
    "a singer on a stage"). The kind is the prefix ("commons" without one); the wish is what the picture must show,
    in English, and is empty when the search has none. url:, file: and music: are taken whole (no wish)."""
    kind, words, wish = "commons", search, ""
    for name in SEARCH_KINDS:
        if search.startswith(name + ":"):
            kind, words = name, search[len(name) + 1:]
            break
    if kind not in ("file", "music", "video", "url"):
        words, _, wish = words.partition(WISH)
    return kind, words.strip(), wish.strip()


def search_problems(search, where):
    """The problems of the new search syntax (wiki:, geo:, the wish after "=>"); old searches have none."""
    kind, words, wish = search_parts(search)
    if kind in ("file", "music", "video", "url"):
        if f" {WISH} " in search:
            return [f'{where}: a wish ("{WISH} …") works with Commons words, web:, page:, jps:, wiki: and geo:, not with {kind}:']
        return []
    problems = []
    if WISH in search:
        if not words:
            problems.append(f'{where}: nothing to search before "{WISH}", got {search!r}')
        if not wish:
            problems.append(f'{where}: after "{WISH}" write what the picture must show, in English, got {search!r}')
        elif NOT_LATIN.search(wish):
            problems.append(f'{where}: the wish after "{WISH}" must be in English (the ranking reads English only; '
                            f"the search words before it may be Japanese), got {wish!r}")
    if kind == "wiki" and not words:
        problems.append(f'{where}: "wiki:" needs a name or a Wikidata item, e.g. "wiki:美空ひばり" or "wiki:Q467982"')
    if kind == "jps" and not words:
        problems.append(f'{where}: "jps:" needs words to look for in Japan Search, e.g. "jps:黒船来航"')
    if kind == "page" and not re.fullmatch(r"https?://\S+", words):
        problems.append(f'{where}: "page:" needs the address of one article, e.g. "page:https://www.example.jp/'
                        f'articles/123", got {search!r}')
    if kind == "geo" and not GEO.match(words):
        problems.append(f'{where}: "geo:" must be "geo:<lat>,<lon> <metres>", e.g. "geo:35.6852,139.7528 400", '
                        f"got {search!r}")
    return problems


def picks_of(scene):
    """The pictures of a scene as a list of {"pick": …} (a scene may have one picture or a list of them)."""
    photo = scene.get("photo")
    picks = [] if photo is None else [{"pick": item} if isinstance(item, str) else item
                                      for item in (photo if isinstance(photo, list) else [photo])]
    product = scene.get("product")   # "goods": the product's card at the top of the frame
    if product is not None:
        picks.append({**({"pick": product} if isinstance(product, str) else product), "role": "product"})
    return picks


def check_photos(photo, where, searches, most=4):
    if isinstance(photo, list):
        if not 1 <= len(photo) <= most:
            return [f'{where}: "photo" as a list must have 1 to {most} pictures, got {len(photo)}']
        return [problem for number, item in enumerate(photo, 1)
                for problem in check_photo(item, f"{where}, picture {number}", searches)]
    return check_photo(photo, where, searches)


def check_photo(photo, where, searches):
    problems = []
    if isinstance(photo, str):
        photo = {"pick": photo}
    if not isinstance(photo, dict):
        return [f'{where}: "photo" must be "<k>-<n>" or {{"pick": "<k>-<n>", ...}}, got {photo!r}']
    problems += unknown(photo, PHOTO_KEYS, where + ".photo")
    pick = photo.get("pick")
    match = PICK.match(pick) if isinstance(pick, str) else None
    if not match:
        problems.append(f'{where}: "pick" must look like "5-6" (search 5, picture 6), got {pick!r}')
    elif int(match[1]) > len(searches):
        problems.append(f"{where}: picture {pick} refers to search {match[1]}, but the story has only "
                        f"{len(searches)} searches")
    if "focus" in photo:
        focus = photo["focus"]
        if (not isinstance(focus, list) or len(focus) != 2
                or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 1 for v in focus)):
            problems.append(f'{where}: "focus" must be [x, y] with numbers from 0 to 1, got {focus!r}')
    if "fit" in photo and photo["fit"] not in ("cover", "contain"):
        problems.append(f'{where}: "fit" must be "cover" or "contain", got {photo["fit"]!r}')
    if "note" in photo and (not isinstance(photo["note"], str) or not 0 < len(photo["note"].strip()) <= NOTE_MOST):
        problems.append(f'{where}: "note" is what the picture shows, printed small at its left in the "kiroku" frame '
                        f'and big at the top in the "uchu" frame ({NOTE_MOST} characters at most), got {photo["note"]!r}')
    if "line" in photo and (not isinstance(photo["line"], int) or isinstance(photo["line"], bool) or photo["line"] < 0):
        problems.append(f'{where}: "line" (the line of the scene, from 0, the picture pops in with) must be a whole '
                        f'number from 0, got {photo["line"]!r}')
    if "enhance" in photo and not isinstance(photo["enhance"], bool):
        problems.append(f'{where}: "enhance" must be true or false (false: this picture is left as it is, not lit '
                        f'and not enlarged), got {photo["enhance"]!r}')
    if "depth" in photo and not isinstance(photo["depth"], bool):
        problems.append(f'{where}: "depth" must be true or false (false: a flat picture such as a document), got {photo["depth"]!r}')
    if "start" in photo and (not isinstance(photo["start"], (int, float)) or isinstance(photo["start"], bool)
                             or photo["start"] < 0):
        problems.append(f'{where}: "start" (seconds into a clip where it begins to play) must be a number from 0, '
                        f'got {photo["start"]!r}')
    if "tone" in photo and photo["tone"] not in TONES:
        problems.append(f'{where}: "tone" must be one of {", ".join(TONES)}, got {photo["tone"]!r}')
    for key, most in (("start", 600), ("seconds", 20)):   # of a clip (a video: search)
        if key in photo and (not isinstance(photo[key], (int, float)) or isinstance(photo[key], bool)
                             or not 0 <= photo[key] <= most or (key == "seconds" and photo[key] < 1)):
            problems.append(f'{where}: "{key}" must be a number of seconds (of a clip), got {photo[key]!r}')
    problems += move_problems(photo, where)
    return problems


def line_problems(picks, scene, frame, where):
    """"line" says which line of the scene an "xpost" picture pops in with: a line the scene has, one picture a line.
    In the "kiroku", "chiri" and UNCOVERED_STYLES frames it says which line a picture comes in with (a map, a ground photo or a
    figure drawn in code starts with the words it shows); the pictures without one share the time between two that have."""
    lines = [pick["line"] for pick in picks if isinstance(pick, dict) and isinstance(pick.get("line"), int)
             and not isinstance(pick.get("line"), bool)]
    if not lines:
        return []
    if frame not in ("xpost", "2ch", "kiroku", "chiri", "fushi", *UNCOVERED_STYLES):
        return [f'{where}: "line" (the line a picture comes in with) is for the "xpost", "2ch", "kiroku", "chiri" and uncovered channel frames only']
    problems = []
    count = len(scene.get("lines") or [])
    for line in lines:
        if line >= count:
            problems.append(f'{where}: a picture pops in with line {line}, but the scene has {count} lines (from 0)')
    if frame in ("kiroku", "chiri", *UNCOVERED_STYLES):   # the pictures keep their order: the lines named rise with them
        if lines != sorted(lines):
            problems.append(f'{where}: the lines the pictures come in with ("line") must rise with the pictures, '
                            f'got {lines}')
    if len(set(lines)) < len(lines):
        problems.append(f'{where}: two pictures pop in with the same line')
    return problems


def validate(data, name=None):
    """Return the list of problems of a story (empty when it is usable)."""
    problems = []
    if name is not None and not NAME.match(name):
        problems.append(f"file name {name!r}: use only ASCII letters, digits, '.', '_' and '-' "
                        "(no spaces, no Japanese or Vietnamese characters), e.g. 2026-11-12-boj-rate.json")
    if not isinstance(data, dict):
        return problems + ["the story must be a JSON object"]
    problems += unknown(data, STORY_KEYS, "story")
    problems += text_problem(data.get("title"), '"title"')
    try:
        date.fromisoformat(data.get("date"))
    except (TypeError, ValueError):
        problems.append(f'"date" must be YYYY-MM-DD, got {data.get("date")!r}')
    if data.get("stage", "find") not in STAGES:
        problems.append(f'"stage" must be "script", "find" or "render", got {data.get("stage")!r}')
    issue = data.get("issue")
    if issue is not None and (not isinstance(issue, int) or isinstance(issue, bool) or issue < 1):
        problems.append(f'"issue" must be the issue number (a whole number), got {issue!r}')
    problems += text_problem(data.get("source"), '"source"', required=False)
    problems += text_problem(data.get("source_url"), '"source_url"', required=False)
    problems += text_problem(data.get("kicker"), '"kicker"', required=False)
    keywords = data.get("keywords")
    if keywords is not None and (not isinstance(keywords, list) or not all(isinstance(word, str) and 0 < len(word) <= 16
                                                                           for word in keywords)):
        problems.append('"keywords": a list of short words (16 characters at most) printed in colour in the captions '
                        'of the "nazo" frame')
    problems += text_problem(data.get("masthead"), '"masthead"', required=False)
    if "chiri" in data and data["chiri"] is not None:
        if data.get("style") != "chiri" or not isinstance(data["chiri"], dict):
            problems.append('"chiri" (satellite map canvases & polygons) must be an object on a "style": "chiri" story')
    host = data.get("host")
    if host is not None:
        from .render import HOST_POSES
        poses = host.get("poses") if isinstance(host, dict) else None
        name = host.get("name") if isinstance(host, dict) else None
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9-]+", name or ""):
            problems.append(f'"host": {{"name": "<folder in stories/media/host>", "poses": [one per scene]}}, got {host!r}')
        elif not (Path(__file__).resolve().parent.parent / "stories" / "media" / "host" / name / "neutral.png").exists():
            problems.append(f'"host": no pictures in stories/media/host/{name}/ (tools/host_cut.py makes them)')
        if not isinstance(poses, list) or len(poses) != len(data.get("scenes") or []) or not all(
                pose in HOST_POSES for pose in poses):
            problems.append(f'"host": "poses" is one pose per scene, each one of {", ".join(HOST_POSES)}, got {poses!r}')
        if data.get("style") != "band":
            problems.append('"host" works with "style": "band" only')
    talk = data.get("style") in TALK_STYLES
    drawn = data.get("style") in TEXT_STYLES
    cast = data.get("cast")
    if cast is not None:
        if not talk:
            problems.append('"cast" (the colour of each speaker) belongs to the "bbs" and "2ch" styles')
        if not isinstance(cast, dict) or not all(isinstance(name, str) and 0 < len(name) <= 12 and isinstance(colour, str)
                                                 and COLOUR.match(colour) for name, colour in cast.items()):
            problems.append(f'"cast": {{"<name, 12 characters at most>": "#rrggbb", …}}, got {cast!r}')
    clock = data.get("clock")
    if clock is not None:
        if data.get("style") != "countdown":
            problems.append('"clock" (the seconds the clock counts down from) belongs to the "countdown" style')
        if not isinstance(clock, int) or isinstance(clock, bool) or not 10 <= clock <= 180:
            problems.append(f'"clock": the seconds the clock counts down from, a whole number from 10 to 180, got {clock!r}')
    if data.get("style") in ("square", "mochi", "bbs", "2ch", "xpost", "chiri", "neon", *UNCOVERED_STYLES):   # a real line / question on top
        if isinstance(data.get("masthead"), str) and len(data["masthead"]) > 45:
            problems.append(f'"masthead": the title on top of the "{data.get("style")}" frame, 45 characters at most, got '
                            f'{len(data["masthead"])}')
    elif data.get("style") == "fushi":   # `@makotosan1.3` white-banner cover (`masthead` 2–4 rows with optional `[...]` grey box)
        masthead, kicker = data.get("masthead"), data.get("kicker")
        if not isinstance(masthead, str) or not masthead.strip() or len(masthead) > FUSHI_TITLE:
            problems.append(f'"masthead": the title on the cover of the "fushi" frame, 1–{FUSHI_TITLE} characters, got {masthead!r}')
        has_multi_cover = isinstance(masthead, str) and ("\n" in masthead.strip() and (len(masthead.strip().splitlines()) >= 3 or "[" in masthead))
        if not has_multi_cover and (not isinstance(kicker, str) or not kicker.strip() or len(kicker) > FUSHI_KICKER):
            problems.append(f'"kicker": the line under the title on the cover of the "fushi" frame (「残酷な理由3選」), '
                            f'1–{FUSHI_KICKER} characters, got {kicker!r}')
        elif isinstance(kicker, str) and len(kicker) > FUSHI_KICKER:
            problems.append(f'"kicker": 1–{FUSHI_KICKER} characters, got {kicker!r}')
        for number, scene in enumerate(data.get("scenes") or [], 1):
            value = scene.get("value") if isinstance(scene, dict) else None
            if isinstance(value, str) and len(value) > FUSHI_VALUE:
                problems.append(f'scene {number}: "value" is the law banner of the "fushi" frame, '
                                f'{FUSHI_VALUE} characters at most, got {len(value)}')
    elif isinstance(data.get("masthead"), str) and len(data["masthead"]) > 12:
        problems.append(f'"masthead": the big title at the top of the "band" frame, 12 characters at most (9 keep '
                        f'it at its full size, a longer one is drawn smaller), got {len(data["masthead"])}')
    if data.get("style", "news") not in STYLES:
        problems.append(f'"style" must be one of {", ".join(STYLES)}, got {data.get("style")!r}')
    searches = data.get("searches", [])
    if not isinstance(searches, list) or not all(isinstance(s, str) and s.strip() for s in searches):
        problems.append(f'"searches" must be a list of non-empty strings, got {searches!r}')
        searches = []
    for number, search in enumerate(searches, 1):
        problems += search_problems(search, f"search {number}")
    music = data.get("music")
    if music is not None:
        if not isinstance(music, dict):
            problems.append(f'"music" must be {{"pick": "<k>-<n>", "volume": 1}}, got {music!r}')
        else:
            problems += unknown(music, MUSIC_KEYS, "music")
            match = PICK.match(music.get("pick", "")) if isinstance(music.get("pick"), str) else None
            if not match:
                problems.append(f'"music": "pick" must look like "25-1", got {music.get("pick")!r}')
            elif int(match[1]) > len(searches) or not searches[int(match[1]) - 1].startswith("music:"):
                problems.append(f'"music": pick {music["pick"]} must come from a "music:…" search')
            volume = music.get("volume", 1.0)
            if not isinstance(volume, (int, float)) or isinstance(volume, bool) or not 0.1 <= volume <= 3:
                problems.append(f'"music": "volume" must be a number from 0.1 to 3, got {volume!r}')
            start = music.get("start", 0.0)
            if not isinstance(start, (int, float)) or isinstance(start, bool) or not 0 <= start <= 120:
                problems.append(f'"music": "start" must be seconds from 0 to 120, got {start!r}')
    fx = data.get("fx")
    if fx is not None:
        if not isinstance(fx, dict):
            problems.append(f'"fx" must be {{"motion": true, "depth": true, "text": true, "face": true, '
                            f'"enhance": true}}, got {fx!r}')
        else:
            problems += unknown(fx, FX_KEYS, "fx")
    # "speaker" (the trials of 25–26/11/2026) is not read any more: every video is read by 青山龍星 (voice_warnings)
    for where, speaker in speakers_named(data):
        if not isinstance(speaker, str):
            problems.append(f'{where}: "speaker" must be text, got {speaker!r} (better: leave it out)')
    voice = data.get("voice", 1.0)
    if not isinstance(voice, (int, float)) or isinstance(voice, bool) or not 0.5 <= voice <= 2.5:
        problems.append(f'"voice" must be a number from 0.5 to 2.5 (1.7 = 70 % louder), got {voice!r}')
    # "max_seconds": the owner let this one video run longer than 61–65 s (common rule 3); the render's ceiling of 67 s
    # becomes this number (owner, 9/12/2026, of the Nogi script measured at 72 s: "Cho dài 72 giây lần này").
    ceiling = data.get("max_seconds")
    if ceiling is not None and (not isinstance(ceiling, (int, float)) or isinstance(ceiling, bool)
                                or not 67 < ceiling <= 90):
        problems.append(f'"max_seconds" must be a number over 67 and at most 90 (only for a video the owner allowed to '
                        f'run longer than 61–65 s), got {ceiling!r}')
    # "review": the record that every pick was looked at beside its words (tools/review_picks.py), "<passed>/<pictures>";
    # nothing reads it but this check (CLAUDE.md, "The tools of every channel": until 11/12/2026 the key was refused)
    if "review" in data and not (isinstance(data["review"], str) and re.fullmatch(r"\d+/\d+", data["review"])):
        problems.append(f'"review" is the record of the picture review, "<pictures passed>/<pictures>" '
                        f'(e.g. "31/31"), got {data["review"]!r}')
    if "trial" in data and not isinstance(data["trial"], bool):
        problems.append(f'"trial" must be true or false (true: a trial or sample video, the 61-second rule does not '
                        f'stop its render), got {data["trial"]!r}')
    elif (data.get("trial") is True and name is not None and not TRIAL_NAME.search(name)
          and isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM):
        problems.append(f'"trial": true is reserved for sample/test stories named *-thu-* / *-test-* / mau-* (got {name!r}); '
                        f'production channel stories must never set "trial": true to bypass quality gates')
    pace = data.get("pace")
    if pace is not None:
        if not isinstance(pace, dict):
            problems.append(f'"pace" must be {{"speed": 0.9, "line_pause": 0.3, "scene_pause": 0.6}}, got {pace!r}')
        else:
            problems += unknown(pace, PACE_KEYS, "pace")
            for key, (low, high) in PACE_LIMITS.items():
                value = pace.get(key, low)
                if not isinstance(value, (int, float)) or isinstance(value, bool) or not low <= value <= high:
                    problems.append(f'"pace": "{key}" must be a number from {low} to {high}, got {value!r}')
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return problems + ['"scenes" must be a non-empty list']
    for number, scene in enumerate(scenes, 1):
        where = f"scene {number}"
        if not isinstance(scene, dict):
            problems.append(f"{where} must be an object")
            continue
        problems += unknown(scene, SCENE_KEYS, where)
        points = scene.get("points")
        if data.get("style") == "kiroku" and points is not None:   # the summary's cards: 「時代遅れの戦術｜大艦巨砲の…」
            if not isinstance(points, list) or not 1 <= len(points) <= 3 or not all(
                    isinstance(point, str) and point.count("｜") <= 1
                    and 1 <= len(point.partition("｜")[0].strip()) <= KIROKU_POINT
                    and len(point.partition("｜")[2].strip()) <= KIROKU_POINT_NOTE for point in points):
                problems.append(f'{where}: "points" of the "kiroku" frame are the summary\'s cards, 1 to 3, each '
                                f'"<title>｜<small text>" (the title {KIROKU_POINT} characters at most, the small text '
                                f'{KIROKU_POINT_NOTE}, it may be left out), got {points!r}')
        elif points is not None and (not isinstance(points, list) or not 1 <= len(points) <= 3 or not all(
                isinstance(point, str) and 1 <= len(point) <= 16 for point in points)):
            problems.append(f'{where}: "points" is a list of 1 to 3 short texts (16 characters at most), got {points!r}')
        # "kiroku": a scene after the title card may go without its red label, as many shots of the sample do
        problems += text_problem(scene.get("headline"), f'{where}: "headline"',
                                 required=not drawn and data.get("style") not in ("chiri", "fushi", "ura", "yasei", "okane", "kotoba", "otona", "showa_cinema", "kagaku", "jintai", "misuteri")
                                 and not (data.get("style") in ("kiroku", *UNCOVERED_STYLES) and number > 1))
        if "map" in scene and scene["map"] is not None:
            if data.get("style") != "chiri" or not isinstance(scene["map"], dict):
                problems.append(f'{where}: "map" must be an object on a "style": "chiri" scene')
        if "neon" in scene and scene["neon"] is not None:
            from . import neon as neon_mod
            ns = scene["neon"]
            items = [ns] if isinstance(ns, dict) else (ns if isinstance(ns, list) else [])
            if data.get("style") != "neon" or not items or not all(isinstance(x, dict) for x in items):
                problems.append(f'{where}: "neon" must be a stage object (or list of stage objects) on a "style": "neon" scene')
            else:
                for ni, nobj in enumerate(items, 1):
                    act_n = nobj.get("act")
                    if act_n is not None and (not isinstance(act_n, str) or act_n not in neon_mod.ACTS):
                        problems.append(f'{where}, neon[{ni}]: unknown "act" {act_n!r} (must be one of the 25 neon metaphor acts)')
        if "ura" in scene and scene["ura"] is not None:
            if data.get("style") != "ura" or not isinstance(scene["ura"], dict):
                problems.append(f'{where}: "ura" must be an object on a "style": "ura" scene')
            else:
                problems += unknown(scene["ura"], {"modes", "hook_lead", "hook_box", "hook_tag", "top_lead", "top_box"}, where + ".ura")
        if "yasei" in scene and scene["yasei"] is not None:
            if data.get("style") != "yasei" or not isinstance(scene["yasei"], dict):
                problems.append(f'{where}: "yasei" must be an object on a "style": "yasei" scene')
            else:
                problems += unknown(scene["yasei"], {"modes"}, where + ".yasei")
        if "okane" in scene and scene["okane"] is not None:
            if data.get("style") != "okane" or not isinstance(scene["okane"], dict):
                problems.append(f'{where}: "okane" must be an object on a "style": "okane" scene')
        if "tabi" in scene and scene["tabi"] is not None:
            if data.get("style") != "tabi" or not isinstance(scene["tabi"], dict):
                problems.append(f'{where}: "tabi" must be an object on a "style": "tabi" scene')
        if "koshitsu" in scene and scene["koshitsu"] is not None:
            if data.get("style") != "koshitsu" or not isinstance(scene["koshitsu"], dict):
                problems.append(f'{where}: "koshitsu" must be an object on a "style": "koshitsu" scene')
        if "rekishi" in scene and scene["rekishi"] is not None:
            if data.get("style") != "rekishi" or not isinstance(scene["rekishi"], dict):
                problems.append(f'{where}: "rekishi" must be an object on a "style": "rekishi" scene')
        if "misuteri" in scene and scene["misuteri"] is not None:
            if data.get("style") != "misuteri" or not isinstance(scene["misuteri"], dict):
                problems.append(f'{where}: "misuteri" must be an object on a "style": "misuteri" scene')
            else:
                problems += unknown(scene["misuteri"], {"lead", "title", "ruby", "hold"}, where + ".misuteri")
        if "fushi" in scene and scene["fushi"] is not None:
            if data.get("style") != "fushi" or not isinstance(scene["fushi"], dict):
                problems.append(f'{where}: "fushi" must be an object on a "style": "fushi" scene')
            else:
                problems += unknown(scene["fushi"], {"card"}, where + ".fushi")
                fcard = scene["fushi"].get("card")
                if fcard is not None:
                    if not isinstance(fcard, dict) or not isinstance(fcard.get("rows"), list) or not fcard["rows"]:
                        problems.append(f'{where}.fushi.card: must be an object with non-empty "rows" list')
        for key in ("label", "value", "evidence", "era"):
            problems += text_problem(scene.get(key), f'{where}: "{key}"', required=False)
        lines = scene.get("lines")
        if not isinstance(lines, list) or not lines:
            problems.append(f'{where}: "lines" must be a non-empty list of sentences, got {lines!r}')
        else:
            for index, line in enumerate(lines, 1):
                at = f"{where}, line {index}"
                if isinstance(line, dict):
                    problems += unknown(line, LINE_KEYS, at)
                    problems += text_problem(line.get("text"), f'{at}: "text"')
                    problems += text_problem(line.get("say"), f'{at}: "say"', required=False)
                    if "quote" in line and not isinstance(line["quote"], bool):
                        problems.append(f'{at}: "quote" must be true or false, got {line["quote"]!r}')
                    if "yellow" in line and not isinstance(line["yellow"], bool):
                        problems.append(f'{at}: "yellow" must be true or false, got {line["yellow"]!r}')
                    if "voice_role" in line and (not isinstance(line["voice_role"], str) or not line["voice_role"].strip()):
                        problems.append(f'{at}: "voice_role" must be a non-empty speaker role string ("A" or "B"), got {line["voice_role"]!r}')
                    problems += post_problems(line, at, talk, data.get("style"))
                    if "sound" in line:   # the ghost-story channel: a line heard in the source's own sound
                        sound = line["sound"]
                        if (not isinstance(sound, str) or not sound.startswith("stories/media/")
                                or Path(sound).suffix.lower() not in (".mp4", ".m4a", ".wav", ".mp3")):
                            problems.append(f'{at}: "sound" is a file of the repository under stories/media/ '
                                            f'(.mp4, .m4a, .wav, .mp3), got {sound!r}')
                        elif not (Path(__file__).resolve().parent.parent / sound).is_file():
                            problems.append(f'{at}: "sound": no such file {sound}')

                else:
                    problems += text_problem(line, at)
        if "photo" in scene:
            most_picks = 8 if data.get("style") in ("kiroku", "chiri", *UNCOVERED_STYLES) else (10 if data.get("style") == "xpost" else 4)
            problems += check_photos(scene["photo"], where, searches, most_picks)
            problems += line_problems(picks_of(scene), scene, data.get("style"), where)
            if data.get("style") in ("uchu", "ikimono", "meiga", *UNCOVERED_STYLES) and scene.get("value"):
                shown = scene["photo"] if isinstance(scene["photo"], list) else [scene["photo"]]
                if any(isinstance(photo, dict) and photo.get("note") for photo in shown):
                    problems.append(f'{where}: in the "{data.get("style")}" frame the scene\'s "value" and a '
                                    f'picture\'s "note" both stand big at the top: keep one of them')
        if "product" in scene:
            if data.get("style") != "goods":
                problems.append(f'{where}: "product" (the card of the product) belongs to the "goods" style')
            problems += check_photo(scene["product"], f"{where}, product", searches)
        problems += cut_problems(scene, where)
    if isinstance(data.get("date"), str) and data["date"] >= NEW_RULES:
        problems += reuse_problems(scenes, searches)
    if (data.get("style") == "2ch" and data.get("stage") == "render"
            and isinstance(data.get("date"), str) and data["date"] >= "2026-12-15"):
        missing_2ch = [idx for idx, sc in enumerate(scenes, 1) if isinstance(sc, dict) and not sc.get("photo")]
        if missing_2ch:
            problems.append(f'"style": "2ch" requires Irasutoya/scene illustrations ("photo") on every scene '
                            f'(wall-of-text banned; missing on scene(s) {missing_2ch})')
    if data.get("style") == "koshitsu":
        problems += koshitsu_problems(data)
    if data.get("style") == "rekishi":
        from .rekishi import rekishi_problems
        problems += rekishi_problems(data)
    if isinstance(data.get("date"), str) and data["date"] >= "2026-12-16" and not data.get("trial"):
        v5_firewall = data["date"] >= CINEMA_V5_FROM
        if v5_firewall and data.get("style") not in CINEMA_V5_ACTIVE_STYLES:
            problems.append(
                f'Cinema v5.0 firewall: style {data.get("style")!r} is retired and permanently banned from {CINEMA_V5_FROM}; '
                f'active content styles are strictly {", ".join(CINEMA_V5_ACTIVE_STYLES)}'
            )
            return problems
        if data.get("style") in TEN_CHANNEL_STYLES:
            v_val = data.get("voice")
            if not isinstance(v_val, (int, float)) or isinstance(v_val, bool) or float(v_val) < 2.0:
                problems.append(f'"{data.get("style")}" requires broadcast loudness "voice": 2.4 (-9.3 dB), got {v_val!r}')
        problems += k1_safety_problems(data)
        problems += number_problems(data)
        problems += bad_kana_problems(data)
        problems += fushi_economy_problems(data)
        problems += misuteri_problems(data)
        problems += chiri_problems(data)
        problems += kotoba_problems(data)
        if not v5_firewall:
            problems += kagaku_problems(data)
            problems += yasei_problems(data)
            problems += ura_problems(data)
            problems += kiroku_problems(data)
            problems += showa_cinema_problems(data)
            problems += okane_problems(data)
            problems += edo_problems(data)
            problems += shoku_problems(data)
            problems += jinja_problems(data)
            problems += tabi_problems(data)
            problems += jintai_problems(data)
            problems += twoch_problems(data)
            problems += neon_problems(data)
        problems += ai_fleet_problems(data)
        problems += ai_prose_problems(data, name)
        problems += script_craft_problems(data, name)
    return problems


CINEMA_V5_FROM = "2026-12-31"
CINEMA_V5_1_FROM = "2027-01-01"
CINEMA_V5_ACTIVE_STYLES = ("magazine", "fushi", "misuteri", "chiri", "kotoba", "otona", "rekishi")
TEN_CHANNEL_STYLES = ("magazine", "koshitsu", "kagaku", "jintai", "yasei", "ura", "fushi", "kiroku", "okane", "edo", "shoku", "jinja", "misuteri", "tabi", "2ch",
                      "kotoba", "otona", "showa_cinema")
CINEMA_V3_FROM = "2026-12-23"
AI_FLEET_LOCK_FROM = "2026-12-26"
AI_TIER_A_STYLES = ("ura", "fushi", "kotoba", "otona", "misuteri")
AI_TIER_B_MIN_RATIOS = {
    "showa_cinema": 0.65,
    "kagaku": 0.55,
    "jintai": 0.55,
    "okane": 0.50,
    "shoku": 0.45,
    "jinja": 0.35,
    "tabi": 0.35,
    "edo": 0.30,
}
AI_HOOK_REQUIRED_STYLES = ("ura", "kotoba", "otona", "showa_cinema", "jintai", "misuteri")
AI_TRANSLATIONESE_BANNED = (
    "文字どおり",
    "文字通り",
    "単なる",
    "過言ではない",
    "過言ではありません",
    "究極の省エネを実現",
    "記憶を静かに伝えているのです",
    "何よりの証なのです",
    "気づいただろうか",
    "笑顔で生きられるのだ",
)
BANNED_CAPTION_HASHTAGS = {
    "#皇室の物語", "#皇室秘話", "#令和の皇室", "#皇室の話題", "#昭和の秘話", "#近代史秘話", "#昭和の物語", "#政治家の決断", "#日本政治秘話",
    "#人体の衝撃科学", "#脳と睡眠の謎", "#体の不思議チェック", "#体内ミクロ科学", "#睡眠と男女の科学", "#人体データ",
    "#野生と深海の謎", "#生き物の衝撃科学", "#深海モンスター図鑑",
    "#社会の裏ルール", "#裏マネー学", "#昔ばなし裏録",
    "#昭和の常識", "#昭和の学校",
    "#江戸秘録", "#江戸の裏知識", "#江戸の食と物価", "#江戸史料",
    "#食と健康の裏知識", "#原材料チェック",
    "#神社の作法", "#日本の禁忌", "#神社の裏知識", "#冠婚葬祭の作法", "#聖域と禁足地", "#正しい作法",
    "#旅と乗り物の裏知識", "#世界の衝撃雑学", "#ホテルと空港の謎", "#鉄道と新幹線の謎", "#現地データ",
    "#2chスカッと", "#家族の修羅場", "#遺産相続スカッと",
}
K1_SEALS = {"皇室の物語", "皇室の話題", "皇室秘話", "令和の皇室", "昭和の秘話", "近代史秘話", "政治家の決断", "日本政治秘話"}
K1_TABOO = ("暗殺", "銃撃", "虐殺", "殺戮", "死体", "血まみれ", "焼けただれた", "処刑", "自決", "自殺", "洗脳")
K1_ABSTRACT_ENDINGS = (
    "今も空に静かに息づいて",
    "今も歴史に刻まれて",
    "国民の心を照らし続けて",
    "今も静かに語りかけて",
    "いかがでしたか",
    "いかがでしょうか",
    "今も大切に残されています",
    "記念館が建てられ",
    "銅像が建てられ",
)
BAD_SAY_MORA = ("ドュ", "トュ", "テュ", "ヴュ")   # malformed foreign mora typos (e.g. エンケラドュス) that break VOICEVOX
KAGAKU_FILLER_HOOKS = ("ご存じでしょうか", "ご存知でしょうか", "知っていますか", "ご存じですか")
KAGAKU_V2_FROM = "2026-12-22"
KAGAKU_V3_FROM = "2026-12-28"
KAGAKU_V4_JOTAI_FROM = "2026-12-29"
KAGAKU_V4_1_FROM = "2026-12-30"   # Post-batch v4.1 strict @holermen cadence, masthead & anti-bloat gates
KAGAKU_POLITE_END_RE = re.compile(r"(?:です|ます|ました|でした|ません|でしょうか)[。！？!?」』）)\s]*$")
KAGAKU_SEALS = {"宇宙と地球の科学", "もしもの科学検証", "宇宙の未解明ミステリー", "NASA観測ファイル", "禁断の科学実験"}
KAGAKU_BANNED_CLICHES = ("本当の悪夢はここから", "いかがでしたか", "いかがでしょうか")
KAGAKU_PREACHY_PSA_ENDINGS = (
    "点検してください", "備えこそが", "携帯トイレ", "非常食", "ハザードマップ",
    "避難場所を確認", "防災グッズ", "備蓄を見直", "家具の転倒防止",
)
KAGAKU_SUMMARY_OUTRO_BANNED = (
    "つまり", "要するに", "まとめると", "このように", "こうして見ると",
    "改めて", "不思議ですね", "ロマンが", "都合よく法則を",
)
KAGAKU_SAY_TYPO_PAIRS = (
    ("わずか", "わすか"),
    ("地球", "ちきゆ"),
    ("衝突", "しようとつ"),
    ("蒸発", "じようはつ"),
    ("秒速", "びようそく"),
)
KAGAKU_DRY_PROBE_TOPICS = ("ボイジャー", "はやぶさ2", "探査機が持ち帰った", "NASAが発表した")
KAGAKU_BANNED_MUSIC = ("bach-prelude", "satie-", "fluffing-a-duck", "owner-flute")
KAGAKU_LEGACY_SIM_RE = re.compile(r"(?:^|/)sim_\d+\.mp4$", re.I)
KAGAKU_WHITE_CHART_RE = re.compile(r"\.(?:svg|gif)(?:$|\?)|(?:diagram|chart|graph|map|schematic).*\.png$", re.I)
KAGAKU_JAPAN_ANCHORS = ("日本", "東京", "富士山", "太平洋", "新幹線", "列島", "渋谷", "新宿", "大阪", "沖縄", "北海道")
KAGAKU_COSMIC_SCIENCE_ANCHORS = (
    "NASA", "JAXA", "太陽系", "地球", "惑星", "ブラックホール", "銀河", "宇宙",
    "月", "太陽", "深海", "永久凍土", "実験", "観測", "光年", "真空", "重力", "プルトニウム",
)
KAGAKU_HOOK_TRIGGERS = ("もし", "謎", "異常", "実は", "なぜ", "秒", "音", "実験", "禁断", "消え", "衝突", "爆発", "覆", "不思議", "恐怖")
NATURAL_VIRAL_HOOK_RE = re.compile(
    r"\d|[「『]|？|\?|なぜ|どうして|もし|実は|ではなく|ではない|のに|くせに|"
    r"見えて|思われ|誤解|間違い|反対|逆|唯一|禁止|絶対|二度と|消え|謎|不思議|"
    r"異常|秘密|裏|昭和|バブル|今じゃ|今では|もう一度|懐かしい|当たり前|禁足地|怨霊|封印"
)
SCRIPT_BAIT_BANNED = (
    "最後まで見て", "最後までご覧", "飛ばさずに", "見逃さないで",
    "特に第1位は", "特に１位は", "特に最後は", "保存必須",
    "知らないと損", "知らないとヤバ", "コメントで教えて", "コメント欄で",
    "フォローして", "チャンネル登録", "その理由を見て", "順番に見て",
    "詳しく解説して", "本当に怖いのはここから", "本当に残酷なのはここから",
    "ここからが地獄", "衝撃の真相とは", "驚くべき理由とは",
)
SCRIPT_HOLLOW_EXCLAMATIONS = (
    "まさに奇跡", "奇跡としか言いよう", "信じられない光景", "信じられない事実",
    "驚くべきことに", "驚くべき事実", "衝撃の事実が", "とんでもないことが起き",
    "凄すぎませんか", "ヤバすぎます",
)
SCRIPT_TEXTBOOK_SUMMARY_BANNED = (
    "安全思想が詰まって", "知恵が詰まって", "技術が詰まって", "歴史が詰まって", "ロマンが詰まって",
    "体への負担は確実に", "健康への第一歩", "固定されていない全ての物",
    "改めて考えさせられ", "大変興味深い", "奥が深いですね", "先人の知恵には驚かされ",
)
SCRIPT_HYPE_MODIFIERS_RE = re.compile(
    r"衝撃|驚愕|驚くほど|驚くべき|恐ろしい|恐ろしく|とんでもない|まさかの|ヤバい|凄まじい|奇跡の"
)
SCRIPT_STOP_TOKENS = {
    "日本", "日本人", "人間", "人々", "自分", "相手", "時代", "理由", "場合", "特徴", "行動", "言葉",
    "世界", "地球", "時間", "毎日", "本当", "実際", "最後", "最初", "一つ", "二つ", "三つ", "四つ",
    "一つ目", "二つ目", "三つ目", "四つ目", "第1位", "第2位", "第3位", "第4位", "第5位",
    "1つ目", "2つ目", "3つ目", "4つ目", "5つ目", "現在", "当時", "結果", "状態", "方法", "仕組み",
}
KAGAKU_METRIC_RE = re.compile(
    r"\d+(?:[.,]\d+)?\s*(?:万|億|兆)?\s*(?:秒|分|時間|日|年|キロ|km|メートル|m|センチ|cm|ミリ|mm|度|℃|倍|%|％|トン|気圧|hPa|光年|オクターブ|Hz|kHz|ヘルツ|dB|デシベル|分の1|選)"
)
K1_NHK_READINGS = {
    "御前会議": ("ごぜんかいぎ",),
    "聖断": ("せいだん",),
    "玉音放送": ("ぎょくおんほうそう",),
    "侍従": ("じじゅう",),
    "行幸": ("ぎょうこう", "みゆき"),
    "崩御": ("ほうぎょ",),
    "詔書": ("しょうしょ",),
    "側室": ("そくしつ",),
    "皇太后": ("こうたいごう",),
    "東條英機": ("とうじょうひでき",),
    "近衛文麿": ("このえふみまろ",),
    "幣原喜重郎": ("しではらきじゅうろう",),
    "皇子": ("こうし", "みこ"),
    "占守島": ("しゅむしゅとう",),
    "大本営": ("だいほんえい",),
    "枢密院": ("すうみついん",),
}
K1_V4_1_FROM = "2026-12-30"   # Post-batch v4.1 script craft gates (zero impact on <= 2026-12-29 active/completed renders)
K1_V4_1_NHK_READINGS = {
    "香淳皇后": ("こうじゅんこうごう",),
    "貞明皇后": ("ていめいこうごう",),
    "昭憲皇太后": ("しょうけんこうたいごう",),
    "良宮": ("ながみや",),
    "内廷費": ("ないていひ",),
    "皇統譜": ("こうとうふ",),
    "重光葵": ("しげみつまもる",),
    "白洲次郎": ("しらすじろう",),
    "大蔵省": ("おおくらしょう",),
    "内奏": ("ないそう",),
}
K1_HOOK_GENERIC_TOKENS = {
    "その辺", "一言", "理由", "秘密", "真実", "決断", "覚悟", "物語", "記録",
    "歴史", "言葉", "瞬間", "素顔", "日本人", "日本", "男", "人々", "最後", "伝説",
}
NHK_V4_1_MONTH_SANDHI_RULES: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r"(?<![0-9０-９])4月"), "よんがつ", "しがつ"),
    (re.compile(r"(?<![0-9０-９])7月"), "なながつ", "しちがつ"),
    (re.compile(r"(?<![0-9０-９])9月"), "きゅうがつ", "くがつ"),
)
K1_EULOGY_ENDINGS = ("墓前に眠っています", "安らかに眠っています", "冥福を祈り", "墓所に眠っています")
NHK_PHONETIC_SANDHI_RULES: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r"皇子"), "おうじ", "こうし"),
    (re.compile(r"[1-9１-９]月1日"), "がついちにち", "がつついたち"),
    (re.compile(r"(?<![035-9０３５-９])4日"), "よんにち", "よっか"),
    (re.compile(r"(?<![0-9０-９])8日"), "はちにち", "ようか"),
    (re.compile(r"(?<![0-9０-９])20日"), "にじゅうにち", "はつか"),
    (re.compile(r"(?<![0-9０-９])300"), "さんひゃく", "さんびゃく"),
    (re.compile(r"(?<![0-9０-９])600"), "ろくひゃく", "ろっぴゃく"),
    (re.compile(r"(?<![0-9０-９])800"), "はちひゃく", "はっぴゃく"),
    (re.compile(r"(?<![0-9０-９])3000"), "さんせん", "さんぜん"),
    (re.compile(r"(?<![0-9０-９])8000"), "はちせん", "はっせん"),
    (re.compile(r"(?<![0-9０-９])1兆"), "いちちょう", "いっちょう"),
    (re.compile(r"(?<![0-9０-９])8兆"), "はちちょう", "はっちょう"),
    (re.compile(r"(?<![0-9０-９])1本"), "いちほん", "いっぽん"),
    (re.compile(r"(?<![0-9０-９])3本"), "さんほん", "さんぼん"),
    (re.compile(r"(?<![0-9０-９])6本"), "ろくほん", "ろっぽん"),
    (re.compile(r"(?<![0-9０-９])8本"), "はちほん", "はっぽん"),
    (re.compile(r"(?<![0-9０-９])1杯"), "いちはい", "いっぱい"),
    (re.compile(r"(?<![0-9０-９])3杯"), "さんはい", "さんばい"),
    (re.compile(r"(?<![0-9０-９])3分"), "さんふん", "さんぷん"),
    (re.compile(r"(?<![0-9０-９])4分"), "よんふん", "よんぷん"),
    (re.compile(r"(?<![0-9０-９])6分"), "ろくふん", "ろっぷん"),
    (re.compile(r"(?<![0-9０-９])8分"), "はちふん", "はっぷん"),
)
_KAGAKU_SMALL_KANA = set("ゃゅょぁぃぅぇぉゎャュョァィゥェォヮ")


def _count_say_moras(say_str: str) -> int:
    return sum(
        1 for ch in say_str
        if ("\u3041" <= ch <= "\u3096" or "\u30a1" <= ch <= "\u30fa" or ch == "ー")
        and ch not in _KAGAKU_SMALL_KANA
    )
CHIRI_FILLER_HOOKS = ("日本の地図をよく見ると", "地図をよく見ると", "地図を眺めていると", *KAGAKU_FILLER_HOOKS)
URA_FUNNEL_SPAM = ("プロフ", "プロフィール", "公式LINE", "LINE登録", "無料講座", "オンラインサロン", "メルマガ", "リンクから")
URA_BW_TRIGGERS = ("本当に怖いのは", "本当に残酷なのは", "ここからが地獄", "ここからだ", "最大の罠はここから", "本当の狙いは")
URA_V2_FROM = "2026-12-28"
YASEI_V3_FROM = "2026-12-28"
JINTAI_V3_FROM = "2026-12-28"
SHOWA_V3_FROM = "2026-12-28"
OKANE_V3_FROM = "2026-12-28"
EDO_V3_FROM = "2026-12-28"
SHOKU_V3_FROM = "2026-12-28"
JINJA_V3_FROM = "2026-12-28"
TABI_V3_FROM = "2026-12-28"
OTONA_V3_FROM = "2026-12-28"
CHIRI_V3_FROM = "2026-12-28"
OTONA_HOOK_SHOCK_MARKERS = (
    "実は", "ではなく", "危険", "特徴", "理由", "違い", "距離", "後悔",
    "共通点", "10年後", "壊れ", "離れ", "手放", "限界", "サイン", "冷たい",
)
OTONA_PREACHY_ENDINGS = (
    "心地よいご縁だけが残っていきます", "穏やかな毎日を送りましょう", "大切に育てていきたいものです",
    "いかがでしたか", "いかがでしょうか",
)
CHIRI_POETIC_ENDINGS = (
    "刻まれているのです", "証なのかもしれません", "誇り高く守り続けて",
    "静かに伝えているのです", "いかがでしたか", "いかがでしょうか",
)
CHIRI_NARROW_ENCLAVE_BANNED = ("北山村の飛び地", "田んぼの三県境", "たった3歩で3つの県")
CHIRI_HOOK_SHOCK_RE = re.compile(r"\d|なぜ|実は|存在しない|消え|唯一|ひとりぼっち|接して|不思議|謎")
CHIRI_METRIC_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:万|億|兆)?\s*(?:平方キロ|km²|㎢|キロ|km|メートル|m|ミリ|センチ|県|都道府県|道府県|道県|国|人|時間|分|秒|倍|%|％|合目|年|本|島|気圧|隻)")
CHIRI_HOMETOWN_CTA = ("あなたの県", "あなたの地元", "住んでいる", "お住まい", "どちら", "何県", "コメント", "教えて", "？", "?")
CHIRI_V4_1_FROM = "2026-12-30"
CHIRI_NHK_READINGS = {
    "海釜": ("かいふ",),
    "伊方町": ("いかたちょう",),
    "佐賀関": ("さがのせき",),
    "佐田岬": ("さだみさき",),
    "糸魚川": ("いといがわ",),
    "豊予海峡": ("ほうよかいきょう",),
    "関門海峡": ("かんもんかいきょう",),
    "紀淡海峡": ("きたんかいきょう",),
    "津軽海峡": ("つがるかいきょう",),
    "浦賀水道": ("うらがすいどう",),
    "観音崎": ("かんのんざき",),
    "富津岬": ("ふっつみさき",),
    "中央構造線": ("ちゅうおうこうぞうせん",),
    "廃藩置県": ("はいはんちけん",),
    "戊辰戦争": ("ぼしんせんそう",),
    "県庁所在地": ("けんちょうしょざいち",),
}
CHIRI_OFF_CHANNEL_OVERLAP = (
    "ブラックホール", "太陽系外", "何億光年", "銀河系", "超新星爆発",
    "飛行機の窓の小さな穴", "電車の座席シート",
)
CHIRI_EMOJI_TOFU_RE = re.compile(r"[\u2600-\u27bf\U0001f300-\U0001faff]")
SHOWA_SEALS = {"昭和レトロ", "昭和の常識", "昭和の学校", "バブル時代"}
SHOWA_WWII_OVERLAP = (
    "戦艦大和", "特攻隊", "神風特攻", "原爆投下", "ミッドウェー海戦", "太平洋戦争",
    "東京大空襲", "終戦の聖断", "東條英機", "山本五十六", "ガダルカナル", "インパール",
)
SHOWA_DRY_ETYMOLOGY = ("語源は", "語源をたどると", "統計によると", "調査データによると")
SHOWA_HOOK_TRIGGERS = ("もう一度味わいたい", "今じゃ考えられない", "今では考えられない", "今ではありえない", "昭和", "バブル", "覚えています", "知っています", "当たり前", "懐かしい")
SHOWA_V4_1_FROM = "2026-12-30"
SHOWA_MC_FILLER_INTROS = ("光景を振り返ります", "記憶を振り返ります", "今回は", "紹介していきます", "見ていきましょう")
SHOWA_REGIONAL_ONLY_ITEMS = ("吉本新喜劇", "ソフト麺")
SHOWA_NATIONWIDE_CLAIMS = ("日本中", "全国の", "誰もが必ず", "日本全国")
SHOWA_ANACHRONISMS = ("ペットボトルのお茶", "スマホで撮影", "Suicaで", "PayPay")
SHOWA_ANCHOR_RE = re.compile(r"(?:\d+\s*(?:円|万円|%|％|年代|年|時間目|時|分|歳|回|選|つ目)|昭和\d+|バブル)")
YASEI_SEALS = {"野生と深海の謎", "生き物の衝撃科学", "深海モンスター図鑑"}
YASEI_V4_1_FROM = "2026-12-30"
YASEI_KANSAI_MARKERS = (
    "やん", "やろ", "やで", "ねん", "へん", "かい", "やないか", "すぎ", "なんで",
    "！？", "!?", "バグ", "ツッコミ", "無理", "おる", "とる", "とん", "なや", "すな",
    "せえ", "やんけ", "んか！", "んかい", "わ！", "や！", "ぞ！",
)
YASEI_SCALE_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:m|メートル|cm|センチ|mm|ミリ|トン|kg|キロ|g|グラム|倍|%|％|万|億|年|秒|分|時間|日|℃|度|気圧|ボルト|V|km)")
YASEI_PREACHY_ENDINGS = ("自然を大切に", "環境を守り", "地球環境について", "いかがでしたか", "いかがでしょうか")
URA_DRY_LAW_LECTURES = (
    "平成15年のルール改正", "日本の労働法では", "労働基準法では", "法律で定められて",
    "経費として計上", "利益を圧縮", "法人口座", "キャッシュフロー", "損金算入", "減価償却", "課税所得", "B2B",
    "モチベーション", "ポジティブ思考", "引き寄せの法則", "朝活で人生", "成功マインド",
)
URA_V4_1_FROM = "2026-12-30"
URA_V4_1_DRY_JARGON = ("法定耐用年数", "定率法", "定額法", "青色申告特別控除", "減価償却費")
URA_OKANE_OVERLAP = ("エアコンの設定温度", "電気代を節約", "運転免許証", "サイドブレーキ", "ガソリンスタンド", "セラミックヒーター")
URA_SUMMARY_OUTRO_BANNED = ("つまり", "要するに", "まとめると", "いかがでしたか", "いかがでしょうか")
URA_MONEY_MATH_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:万円|億円|兆円|円|%|％|割|倍)")
URA_ACTOR_ANCHORS = ("社長", "富豪", "金持ち", "店", "オーナー", "銀行", "税務署", "会社", "カード", "家賃", "客", "男", "プロ", "素人", "資産", "税金")
URA_WEAK_TRIVIA_HOOKS = ("見たことはないだろうか", "見たことないだろうか", "ご存じだろうか", "ご存知だろうか")
URA_PREACHY_ENDINGS = ("明細の引かれた金額を嘆くより", "嘆くより、", "賢く買い物をしよう", "家計を見直そう")
KIROKU_ZU_RE = re.compile(r"(?:^|/|:)(?:chizu|kazu|sunpou|kurashi|bukka|madori|jintai|map|zu)[-_]", re.I)
OKANE_DIRECT_BODY_RE = re.compile(r"^(?:「)?(?:第[0-9０-９一二三四五]+位|[1１]つ目|まず[1１]つ目|①|実はこの|結論から)")
OKANE_STIFF_ENDINGS = ("いかがでしたか", "いかがでしょうか", "参考になれば幸いです")
OKANE_SPOKEN_MARKERS = ("だよ", "だね", "注意して", "気をつけて", "確認してね", "チェックして", "見てみて", "してみて", "なんだ", "ちゃう", "知ってた")
OKANE_V3_ENSUTOKING_MARKERS = (
    "んです", "なんですよね", "なんですけど", "んですね", "ヤバいです", "やばいです",
    "じゃないでしょうか", "教えてください", "覚えておきましょう", "覚えておいてください",
    "注意してください", "チェックしてみて", "確認してみて", "見てみてください",
)
OKANE_V3_CHILDSPEAK_RE = re.compile(r"(?:だよ|だね|するよ|なるよ|でるよ|ちゃうよ|動くんだ|食うんだ|みてね|してね)[。！？!?」』）)\s]*$")
PURE_SAY_BAD_CHAR_RE = re.compile(r"[\u4e00-\u9fffA-Za-z0-9０-９]")
OKANE_MYTH_MARKERS = ("実は", "違", "ガセ", "間違い", "間違え", "勘違い", "思っている人", "思われがち", "思って", "知らない", "逆効果", "落とし穴", "損")
OKANE_STAKE_RE = re.compile(r"\d+(?:,\d{3})*(?:[.,]\d+)?\s*(?:万円|億円|円|%|％|割|点|倍|秒|分|時間|年|桁|度|℃|W|ワット)")
OKANE_CTA_MARKERS = ("保存", "コメント", "教えて", "チェック", "確認", "見てみて")
OKANE_V4_1_FROM = "2026-12-30"
OKANE_TABI_OVERLAP = ("新幹線の", "飛行機の", "旅客機", "滑走路", "豪華客船", "クルーズ船", "パスポートの", "空港の地下")
OKANE_URA_OVERLAP = ("減価償却", "損金算入", "役員報酬", "タックスヘイブン", "法人税の抜け穴")
EDO_SEALS = {"江戸秘録", "江戸の暮らし", "江戸の裏知識", "江戸の食と物価"}
EDO_UNIT_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:文|両|分|朱|合|升|俵|石|貫|匁|畳|円|万円|人|万人|倍|年|時間|キロ|km|m|メートル|センチ|cm|割|%|％|選)")
EDO_SLOW_PREAMBLES = ("江戸時代の人々は", "江戸時代の暮らしは", "かつての日本では", "歴史の授業では", "昔の人々は")
EDO_ABSTRACT_ENDINGS = ("裏で縛り続けていたのです", "今に伝えているのです", "歴史に刻まれているのです", "考えさせられます", "いかがでしたか", "いかがでしょうか")
EDO_V3_ABSTRACT_ENDINGS = ("今に伝えています", "受け継がれているのです", "語り継がれています", "伝えられています")
EDO_V4_1_FROM = "2026-12-30"
EDO_MODERN_OVERLAP = ("明治時代の", "大正時代の", "昭和の", "太平洋戦争", "第二次世界大戦", "GHQ", "高度経済成長", "バブル時代")
EDO_MON_CONV_RE = re.compile(r"([1-9][0-9]{0,2})文[、，はがで＝=（(\s]*(?:今の|現在の|現代の)?約?([0-9,]+)円")
SHOKU_BRAND_TABOO = (
    "スジャータ", "ベターハーフ", "パスコ", "山崎製パン", "ヤマザキ", "フジパン", "シャウエッセン",
    "伊藤ハム", "日本ハム", "丸大ハム", "明治ブルガリア", "森永乳業", "ヤクルト", "カルビー", "フルグラ",
    "日清食品", "味の素", "キッコーマン", "ネスレ", "コカ・コーラ", "サントリー", "キリンビバレッジ", "アサヒ飲料",
)
SHOKU_SLOW_PREAMBLES = ("健康や手軽さのために", "健康のために毎朝食べているのに", "毎日の食事で大切な", "皆さんはスーパーで")
SHOKU_PREACHY_ENDINGS = (
    "美味しく楽しんでください", "ジューシーに楽しんで", "バランスの良い食事を", "健康な毎日を送りましょう",
    "食生活を見直しましょう", "いかがでしたか", "いかがでしょうか",
)
SHOKU_METRIC_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:g|グラム|mg|ミリグラム|%|％|割|倍|万人|人|℃|度|個|本|杯|kcal|カロリー|年|時間|分|秒)")
SHOKU_LABEL_MARKERS = (
    "原材料", "裏面", "表示", "添加物", "成分", "植物油", "果糖", "砂糖", "塩分", "無塩せき",
    "肝臓", "血糖値", "腸", "菌", "吸収", "スラッシュ", "見分ける", "選ぶ",
    "芽胞", "ウェルシュ菌", "食中毒", "毒素", "ソラニン", "ヒスタミン", "発酵", "死亡リスク", "血管",
)
SHOKU_CTA_MARKERS = ("冷蔵庫", "スーパー", "裏面", "選ぶ", "選んで", "保存", "チェック", "確認", "教えて", "あなた", "？", "?")
SHOKU_HOOK_SHOCK_MARKERS = (
    "実は", "ではなく", "本物", "偽物", "裏面", "原材料", "絶対", "危険", "損",
    "ワースト", "NG", "共通点", "意外", "勘違い", "知らない", "スラッシュ", "食中毒", "沸騰", "死なない",
)
SHOKU_V4_1_FROM = "2026-12-30"
SHOKU_HIDDEN_KITCHEN_BRANDS = (
    "タッパー", "ジップロック", "サランラップ", "クレラップ",
    "バーモントカレー", "ジャワカレー", "ゴールデンカレー", "ほんだし", "キッチンハイター",
)
SHOKU_TEACHER_IMPERATIVES = ("選びましょう", "心がけましょう", "気をつけましょう", "意識しましょう", "見直しましょう")
SHOKU_JINTAI_OVERLAP = ("スマホ首", "寝相", "HLA遺伝子", "耳鳴りのツボ")
SHOKU_KITCHEN_CHECK_MARKERS = ("冷蔵庫", "キッチン", "台所", "裏面", "鍋", "保存容器", "確かめ", "チェック", "確認")
JINJA_SEALS = {"神社の作法", "日本の禁忌", "神社の裏知識", "冠婚葬祭の作法", "聖域と禁足地"}
JINJA_SLOW_PREAMBLES = ("初詣やお参りで良かれと思って", "年末年始や初詣の前にぜひ", "お参りに行くときに知っておきたい")
JINJA_SEASONAL_NEWYEAR_BANNED = ("お年玉", "ポチ袋", "鏡餅", "除夜の鐘", "温かいお正月をお迎え", "良いお年をお迎え")
JINJA_PREACHY_ENDINGS = ("温かいお正月をお迎え", "良い一年になりますように", "いかがでしたか", "いかがでしょうか")
JINJA_METRIC_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:年|世紀|メートル|m|キロ|km|人|柱|回|倍|度|選|位|つ|礼|拍手|円)")
JINJA_SACRED_ANCHORS = (
    "神社", "鳥居", "参道", "御神体", "禁足地", "神職", "天皇", "神様", "伊勢", "出雲",
    "三輪山", "八幡", "天満宮", "怨霊", "お守り", "御札", "賽銭", "手水舎", "聖域", "結界",
    "御霊前", "御仏前", "香典", "玉串", "神葬祭", "四十九日",
)
JINJA_HOOK_SHOCK_MARKERS = (
    "実は", "絶対", "二度と", "禁足地", "許されない", "失礼", "NG", "怨霊", "封印",
    "謎", "禁忌", "やってはいけない", "入ってはいけない", "天皇すら", "神様", "開かず", "間違える",
)
JINJA_V4_1_FROM = "2026-12-30"
JINJA_CHEAP_SLANG_BANNED = ("心霊スポット", "呪いの掟", "ヤバい", "やばい", "マジで", "ガチで")
JINJA_SACRED_SEALS = {"聖域と禁足地", "日本の禁忌", "神社の裏知識"}
JINJA_ETIQUETTE_SEALS = {"神社の作法", "冠婚葬祭の作法"}
TABI_SEALS = {"旅と乗り物の裏知識", "世界の衝撃雑学", "ホテルと空港の謎", "鉄道と新幹線の謎"}
TABI_SLOW_PREAMBLES = ("旅行に行くときに", "海外旅行が好きな皆さん", "飛行機に乗るときに皆さんは", "日本の美しい絶景を", "死ぬまでに行きたい日本の絶景")
TABI_PREACHY_ENDINGS = ("ぜひ訪れてみてください", "素敵な旅を楽しんで", "いかがでしたか", "いかがでしょうか")
TABI_OKANE_OVERLAP = ("運転免許証", "ガソリンスタンド", "サイドブレーキ", "車検の見積もり", "軽自動車の燃費", "シフトロック", "覆面パトカー")
TABI_CHIRI_OVERLAP = ("都道府県境", "県境クイズ", "飛び地クイズ", "47都道府県")
TABI_HOOK_SHOCK_RE = re.compile(r"\d|なぜ|実は|消える|爆発|秘密|禁止|許されない|存在|ゼロ|謎|裏側|NG|絶対|罰金|逮捕")
TABI_METRIC_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:万|億)?\s*(?:キロ|km|メートル|m|ミリ|mm|センチ|cm|トン|人|秒|分|時間|年|円|ドル|倍|%|％|度|℃|気圧|階)")
TABI_TWIST_MARKERS = ("実は", "さらに", "しかも", "きっかけは", "かつて", "もし", "ただし", "なんと", "驚")
TABI_CTA_MARKERS = ("次に", "次の", "探して", "見てみて", "チェック", "確認", "確かめ", "窓", "足元", "スーツケース", "カバン", "空港", "あなた", "？", "?", "教えて")
TABI_V4_1_FROM = "2026-12-30"
TABI_OBSERVABLE_MARKERS = ("次に", "次の", "窓", "足元", "床", "スーツケース", "カバン", "空港", "ホーム", "座席", "探して", "見て", "確かめ", "確認", "チェック")
JINTAI_SEALS = {"人体の衝撃科学", "脳と睡眠の謎", "体の不思議チェック", "体内ミクロ科学", "睡眠と男女の科学"}
JINTAI_V4_2_FROM = "2026-12-30"
JINTAI_SLOW_PREAMBLES = ("人間の体には", "私たちの体には", "健康のために大切な", "皆さんは毎日", "普段何気なく")
JINTAI_SOFT_HOOKS_V3 = ("たことはありませんか", "感じたことはありませんか", "経験はありませんか")
JINTAI_POETIC_ENDINGS_V3 = (
    "体の記憶まで一緒に震えている", "祖先の記憶が隠されて", "静かに教えてくれているのです", "太古の祖先", "祖先の記憶",
    "規則正しい生活を", "バランスの良い食事", "適度な運動を心がけ", "いかがでしたか", "いかがでしょうか",
)
JINTAI_MYTH_MARKERS = ("実は", "ではなく", "勘違い", "思われがち", "普通", "通常", "本当は", "逆に", "意外")
JINTAI_HOOK_CONTRAST_V4_2 = JINTAI_MYTH_MARKERS + (
    "試して", "見て", "チェック", "人に1人", "%", "％", "倍", "kg", "キロ", "℃", "度", "秒", "分",
)
JINTAI_METRIC_RE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|％|割|人に1人|分|秒|時間|倍|kg|キロ|g|℃|度|歳|万|億|m|ミリ|センチ|cm|Hz)")
JINTAI_SHARE_CHECK_MARKERS = (
    "あなた", "身近に", "パートナー", "周り", "家族", "チェック", "試して", "確かめて", "何分", "いくつ", "？", "?",
    "隣", "そば", "誰", "思い当た", "右手", "左手", "今夜", "今すぐ",
)
JINTAI_V4_2_WEAK_HEDGES = (
    "ためとされています", "とされています", "とされます", "証拠といえます",
    "と考えられています", "と考えられます", "といわれています", "といわれます",
    "示唆されています", "見られています", "可能性があります", "かもしれません",
)
JINTAI_V4_2_RANUKI = (
    "寝れる", "寝れない", "見れる", "見れない", "食べれる", "食べれない",
    "起きれる", "起きれない", "出れる", "出れない", "来れる", "来れない",
)
JINTAI_V4_2_BANNED_MUSIC = (
    "satie-", "kagaku-scifi-tension", "ura-dark-cello", "edo-shamisen",
    "fluffing-a-duck", "owner-flute", "bach-prelude",
)
JINTAI_V4_2_SUMMARY_OUTRO_BANNED = ("つまり", "要するに", "まとめると", "このように", "こうして見ると", "改めて")
JINTAI_POLITE_END_RE = re.compile(r"(?:です|ます|ました|でした|ません|でしょうか|ませんか|ください)[。！？!?」』）)\s]*$")
JINTAI_CURIOSITY_MASTHEAD_MARKERS = ("〇〇", "○○", "◯◯", "？", "?", "なぜ", "正体", "サイン", "警告", "理由", "チェック", "裏側", "秘密")
JINTAI_BANNED_META_RE = re.compile(
    r"(?<![A-Za-z])(?:goosebumps[\s_-]*in[\s_-]*cat|cat|kitten|dog|puppy|monkey|chimpanzee|klangfigur|chladni"
    r"|otoscop[A-Za-z]*|tympanic[\s_-]*membrane|eardrum|histolog[A-Za-z]*|h&e[\s_-]*stain|cadaver|autopsy)(?![A-Za-z])",
    re.I,
)
JINTAI_SHOKU_OVERLAP = ("スーパーの食品", "食品添加物", "原材料名", "コーヒーフレッシュ", "菓子パン", "みりん風調味料", "加工食品")
JINTAI_MEDICAL_CLAIMS = ("絶対に治る", "がんが消える", "100%治る", "必ず治る")
JINJA_NHK_READINGS = {
    "手水舎": ("ちょうずや",),
    "御札": ("おふだ",),
    "お札": ("おふだ", "おさつ"),
    "古札納所": ("こさつおさめしょ", "こさつのうしょ"),
    "納札所": ("のうさつしょ", "おさめふだしょ"),
    "御神体": ("ごしんたい",),
    "祝詞": ("のりと",),
    "注連縄": ("しめなわ",),
    "お神酒": ("おみき",),
    "御神酒": ("おみき", "ごしんしゅ"),
    "大祓": ("おおはらえ",),
    "玉串": ("たまぐし",),
    "一木一草一石": ("いちぼくいっそういっせき",),
    "不言様": ("おいわずさま",),
    "沖津宮": ("おきつぐう",),
    "心の御柱": ("しんのみはしら",),
    "心御柱": ("しんのみはしら",),
    "式年遷宮": ("しきねんせんぐう",),
    "禊": ("みそぎ",),
    "磐座": ("いわくら",),
    "柏手": ("かしわで",),
    "御霊前": ("ごれいぜん", "みたままえ"),
    "御仏前": ("ごぶつぜん",),
    "袱紗": ("ふくさ",),
    "薄墨": ("うすずみ",),
    "斎場御嶽": ("せーふぁうたき", "せーふぁーうたき"),
}
TWOCH_SEALS = {"2chスカッと", "家族の修羅場", "遺産相続スカッと"}
FIGURE_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(万円|億円|円|万人|千人|百人|人|年間|か年|年|歳|か月|ヶ月|カ月|時間|キロ|km|倍|%|％)")


def bad_kana_problems(data):
    """Catch malformed kana combinations in 'say' fields that make VOICEVOX mispronounce foreign names."""
    problems = []
    for number, scene in enumerate(data.get("scenes") or [], 1):
        if not isinstance(scene, dict):
            continue
        for index, line in enumerate(scene.get("lines") or [], 1):
            say = line.get("say") if isinstance(line, dict) and isinstance(line.get("say"), str) else ""
            for bad in BAD_SAY_MORA:
                if bad in say:
                    problems.append(f'scene {number}, line {index}: "say" contains invalid Japanese mora {bad!r} '
                                    f'(use standard VOICEVOX katakana such as ドゥ/ドス/トゥ/チュ)')
    return problems


def kagaku_problems(data):
    """Channel 2 ('style': 'kagaku') quality gates — Option B (16/12/2026) & Full-Bleed 9:16 v2.0 Overhaul (from 22/12/2026)."""
    if data.get("style") != "kagaku":
        return []
    problems = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    v2 = isinstance(data.get("date"), str) and data["date"] >= KAGAKU_V2_FROM and not data.get("trial")
    v3 = isinstance(data.get("date"), str) and data["date"] >= KAGAKU_V3_FROM and not data.get("trial")
    v4_1 = isinstance(data.get("date"), str) and data["date"] >= KAGAKU_V4_1_FROM and not data.get("trial")
    searches = data.get("searches") or []

    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = l0 if isinstance(l0, str) else (l0.get("text") or "")
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "kagaku" requires "quote": true on the 0.0s hook line')
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "kagaku" bans textbook museum hook phrasing {filler!r} (open directly with the shock/twist)')
        hook_cap = 42 if v4_1 else (44 if v3 else 46)
        if v2 and len(l0_text) > hook_cap:
            problems.append(f'scene 1, line 1: "kagaku" hook must be <= {hook_cap} chars for 1-breath 0.0s impact (got {len(l0_text)})')
        if v4_1 and len(first_lines) > 1:
            problems.append(
                f'scene 1: "kagaku" v4.1 requires a single crisp 0.0s hook line in scene 1 (got {len(first_lines)} lines); '
                'jump straight into item 1 / the first anomaly in scene 2'
            )

    if v4_1:
        mh_raw = str(data.get("masthead") or "").strip()
        mh_rows = [r.strip() for r in mh_raw.splitlines() if r.strip()]
        if not (2 <= len(mh_rows) <= 3):
            problems.append('"kagaku" v4.1 requires an explicit 2–3 line "masthead" (<= 9 chars/row) for centered cover.jpg Safe-Zone framing')
        elif any(len(r) > 9 for r in mh_rows):
            bad_r = next(r for r in mh_rows if len(r) > 9)
            problems.append(f'"kagaku" v4.1 "masthead" row {bad_r!r} is {len(bad_r)} chars (keep <= 9 chars/row so cover.jpg stays inside x < 920)')

    fx = data.get("fx")
    if isinstance(fx, dict) and fx.get("enhance") is False:
        problems.append('"kagaku" must not set "fx.enhance": false (keep sharp high-contrast visuals)')

    if v3:
        seal = str(data.get("kicker") or "").strip()
        if seal not in KAGAKU_SEALS:
            problems.append(f'"kagaku" v3.0 requires "kicker" in {sorted(KAGAKU_SEALS)!r} (got {seal!r})')
        pace_cfg = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd = float(pace_cfg.get("speed", 1.11))
        lp = float(pace_cfg.get("line_pause", 0.26))
        sp = float(pace_cfg.get("scene_pause", 0.44))
        if v4_1:
            if not (1.08 <= spd <= 1.15):
                problems.append(
                    f'"kagaku" v4.1 (@holermen eerie cadence) requires "pace.speed" in 1.08–1.15 '
                    f'(recommended 1.11, got {spd:g})'
                )
            if not (0.18 <= lp <= 0.38) or not (0.32 <= sp <= 0.56):
                problems.append(
                    f'"kagaku" v4.1 (@holermen eerie pauses) requires "line_pause" in 0.18–0.38 and "scene_pause" in 0.32–0.56 '
                    f'(recommended 0.26 / 0.44, got {lp:g} / {sp:g})'
                )
        else:
            if not (1.05 <= spd <= 1.28):
                problems.append(f'"kagaku" requires VOICEVOX pace.speed in 1.05..1.28 (recommended 1.10-1.14 @holermen cadence; got {spd})')
            if lp > 0.55 or sp > 0.85:
                problems.append(f'"kagaku" requires controlled pauses (line_pause <= 0.55, scene_pause <= 0.85; got {lp}, {sp})')

    if v2:
        title_txt = str(data.get("title") or "")
        viral_mystery_frame = any(tok in (title_txt + l0_text) for tok in ("もし", "謎", "音", "実験", "選", "異常", "禁断", "恐怖"))
        if not viral_mystery_frame and any(tok in title_txt for tok in KAGAKU_DRY_PROBE_TOPICS):
            problems.append('"kagaku" v2.0+ bans dry probe/telemetry news reports; frame as a What-If simulation, unsolved anomaly, NASA audio file, or lethal experiment')
        if len(scenes) < 6:
            problems.append(f'"kagaku" v2.0 requires >= 6 timeline escalation scenes, got {len(scenes)}')

        spoken_texts: list[str] = []
        say_texts: list[str] = []
        line_cap = 46 if v3 else 48
        for s_idx, sc in enumerate(scenes, 1):
            for l_idx, ln in enumerate(sc.get("lines") or [], 1):
                txt = ln if isinstance(ln, str) else str(ln.get("text") or "")
                say_val = txt if isinstance(ln, str) else str(ln.get("say") or txt)
                spoken_texts.append(txt)
                say_texts.append(say_val)
                if len(txt) > line_cap:
                    problems.append(f'scene {s_idx}, line {l_idx}: "kagaku" requires punchy sentences <= {line_cap} chars (got {len(txt)})')
                for cliche in KAGAKU_BANNED_CLICHES:
                    if cliche in txt:
                        problems.append(f'scene {s_idx}, line {l_idx}: "kagaku" v2.0 bans overused cliché {cliche!r}')
                if v3:
                    raw_say = ln.get("say") if isinstance(ln, dict) else None
                    if not isinstance(raw_say, str) or not raw_say.strip() or PURE_SAY_BAD_CHAR_RE.search(raw_say):
                        problems.append(f'scene {s_idx}, line {l_idx}: "kagaku" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if v3 and isinstance(ln, dict) and ln.get("say"):
                    for src_word, bad_kana in KAGAKU_SAY_TYPO_PAIRS:
                        if src_word in txt and bad_kana in say_val:
                            problems.append(f'scene {s_idx}, line {l_idx}: "say" contains kana typo {bad_kana!r} for {src_word!r}')

        if len(spoken_texts) < 15:
            problems.append(f'"kagaku" v2.0 requires >= 15 fast-paced spoken lines across the timeline, got {len(spoken_texts)}')
        joined_spoken = "".join(spoken_texts)
        if v3:
            tot_chars = len(joined_spoken)
            tot_moras = _count_say_moras("".join(say_texts))
            pace_c = data.get("pace") if isinstance(data.get("pace"), dict) else {}
            spd_c = float(pace_c.get("speed", 1.11))
            min_chars = 430 if spd_c <= 1.16 else 490
            min_moras = 540 if spd_c <= 1.16 else 620
            if tot_chars < min_chars or tot_moras < min_moras:
                problems.append(
                    f'"kagaku" v3.0 1-minute monetization lock requires >= 490 spoken chars and >= 620 moras at fast speed '
                    f'(or >= 430 chars / >= 540 moras at 1.08-1.15x @holermen tempo; got {tot_chars} chars, {tot_moras} moras)'
                )
            if v4_1 and spd_c <= 1.15 and not data.get("max_seconds") and (tot_chars > 520 or tot_moras > 640):
                problems.append(
                    f'"kagaku" v4.1 (1.11x retention ceiling) requires <= 520 spoken chars and <= 640 moras '
                    f'(sweet spot 450–485 chars / 555–595 moras for 65–74s; got {tot_chars} chars, {tot_moras} moras)'
                )
            v4_jotai = isinstance(data.get("date"), str) and data["date"] >= KAGAKU_V4_JOTAI_FROM and not data.get("trial")
            if v4_jotai and spoken_texts:
                if v4_1:
                    narr_polite = [t for t in spoken_texts if "「" not in t and "『" not in t and KAGAKU_POLITE_END_RE.search(t)]
                    if narr_polite:
                        problems.append(
                            f'"kagaku" v4.1 dark cosmic mystery requires 100% 常体 narrator lines (だ・である・体言止め・〜だろうか) — '
                            f'ban polite classroom 〜です/〜ます narrator line {narr_polite[0]!r}'
                        )
                else:
                    polite_cnt = sum(1 for t in spoken_texts if KAGAKU_POLITE_END_RE.search(t))
                    if polite_cnt / len(spoken_texts) > 0.25:
                        problems.append(
                            f'"kagaku" v4.0 dark cosmic mystery requires 常体 (だ・である・体言止め・〜だろうか) storytelling '
                            f'like @holermen/@toshi_dense2 — ban polite classroom 〜です/〜ます narration ({polite_cnt}/{len(spoken_texts)} lines polite)'
                        )
            if spoken_texts and not (NATURAL_VIRAL_HOOK_RE.search(l0_text) or any(ht in l0_text for ht in KAGAKU_HOOK_TRIGGERS)):
                problems.append('scene 1, line 1: "kagaku" v3.0 hook must open directly with a concrete number, anomaly, contrast, quote, or What-If (no bland textbook preamble)')
            if len(KAGAKU_METRIC_RE.findall(joined_spoken)) < 3:
                problems.append('"kagaku" v3.0 requires >= 3 concrete scientific measurements/numbers (e.g. 0.1秒, 400倍, 5000兆トン, 27.3日, 3時間)')
            if spoken_texts and not any(a in joined_spoken for a in (*KAGAKU_JAPAN_ANCHORS, *KAGAKU_COSMIC_SCIENCE_ANCHORS)):
                problems.append('"kagaku" v3.0 requires concrete scientific/cosmic or Japan grounding (e.g. NASA, 地球, 太陽系, 東京, 実験)')
            tail_two = "".join(spoken_texts[-2:])
            for psa in KAGAKU_PREACHY_PSA_ENDINGS:
                if psa in tail_two:
                    problems.append(f'scene {len(scenes)}: "kagaku" v3.0 bans mood-killing civil-defense pamphlet ending {psa!r} (end on a physics paradox, lingering aftermath fact, or genuine debate question)')
            if v4_1 and len(spoken_texts) >= 4:
                for sm in KAGAKU_SUMMARY_OUTRO_BANNED:
                    if sm in tail_two:
                        problems.append(
                            f'scene {len(scenes)}: "kagaku" v4.1 bans essay-summary outro phrase {sm!r} '
                            '(まとめ落ち禁止: drop a final cosmic/origin bomb in the last 10s and cut sharply into a 0.0s loop)'
                        )
                last_ln = spoken_texts[-1].strip()
                if ("？" in last_ln or "?" in last_ln or last_ln.rstrip("。！？!?」』").endswith("だろうか")) and len(last_ln) > 34:
                    problems.append(
                        f'scene {len(scenes)}, last line: "kagaku" v4.1 outro question is {len(last_ln)} chars (> 34 chars essay question); '
                        'keep final rhetorical questions razor-sharp <= 34 chars or end on a declarative cosmic/second-person bomb'
                    )
        else:
            if spoken_texts and not any(anchor in joined_spoken for anchor in KAGAKU_JAPAN_ANCHORS):
                problems.append('"kagaku" v2.0 requires anchoring the cosmic/Earth scenario directly to Japan/Tokyo (e.g. 東京, 日本, 富士山, 新幹線)')
        if spoken_texts and spoken_texts[-1].lstrip("「『 ").startswith("ちなみに"):
            problems.append(f'scene {len(scenes)}, last line: "kagaku" v2.0 bans mood-killing "ちなみに…" trivia endings (end on a visual/existential punch)')

        for q_idx, q in enumerate(searches, 1):
            q_str = str(q).strip()
            if KAGAKU_LEGACY_SIM_RE.search(q_str):
                problems.append(f'searches[{q_idx}]: "kagaku" v2.0 bans primitive OpenCV polygon/chart clip {q_str!r}; use photorealistic 9:16 visuals + real 4K NASA/Wikimedia clips')
            if v3 and KAGAKU_WHITE_CHART_RE.search(q_str):
                problems.append(f'searches[{q_idx}]: "kagaku" v3.0 bans white-background SVG/PNG schematic {q_str!r}; use dark telemetry HUD or real NASA/observatory visuals')

        music_cfg = data.get("music")
        if not isinstance(music_cfg, dict) or not music_cfg.get("pick"):
            problems.append('"kagaku" v2.0 requires dark Sci-Fi tension BGM ("music", e.g. kagaku-scifi-tension.mp3)')
        else:
            mm = PICK.match(str(music_cfg.get("pick") or ""))
            if mm and int(mm[1]) <= len(searches):
                mq = str(searches[int(mm[1]) - 1]).lower()
                for bad_m in KAGAKU_BANNED_MUSIC:
                    if bad_m in mq:
                        problems.append(f'"kagaku" v2.0 bans classical/comedic BGM {bad_m!r}; use dark Sci-Fi tension BGM (e.g. kagaku-scifi-tension.mp3)')

    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 16:
            problems.append(f'"kagaku" at stage "render" requires at least 16 visual cuts (~3.5s/cut max) for retention, got {len(all_picks)}')

        def _pick_query(pick_obj) -> str:
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return ""
            return str(searches[int(m[1]) - 1]).strip()

        def is_video_pick(pick_obj):
            q = _pick_query(pick_obj)
            return q.startswith("video:") or q.endswith(".mp4")

        vid_count = sum(1 for p in all_picks if is_video_pick(p))
        if v2:
            if vid_count < 4:
                problems.append(f'"kagaku" v2.0 requires >= 4 real 4K/HD .mp4 clips (NASA/ESO/Wikimedia) alongside photorealistic 9:16 disaster scenes, got {vid_count}')
            if v3:
                real_sci_videos = sum(1 for p in all_picks if _pick_query(p).startswith("video:"))
                real_sci_total = sum(1 for p in all_picks if (q := _pick_query(p)) and not q.startswith(("file:", "music:")))
                if real_sci_videos < 2 or real_sci_total < 3:
                    problems.append(
                        f'"kagaku" v3.0 forbids 0-real-footage AI-still workarounds: require >= 2 real "video:" '
                        f'science clips and >= 3 real NASA/observatory/archive picks alongside >= 55% 9:16 AI shots '
                        f'(got {real_sci_videos} real videos, {real_sci_total} total real picks)'
                    )
            if all_picks and not is_video_pick(all_picks[0]):
                m0 = all_picks[0].get("move") if isinstance(all_picks[0], dict) else ""
                if m0 not in ("punch-in", "push-in", "reveal", "rise"):
                    problems.append(f'scene 1, picture 1: "kagaku" v2.0 0.0s hook requires either a moving .mp4 clip or an active impact camera move ("punch-in"/"push-in"/"reveal"/"rise"), got {m0!r}')
            hold_count = sum(1 for p in all_picks if isinstance(p, dict) and p.get("move") == "hold")
            if all_picks and hold_count / len(all_picks) > 0.25:
                problems.append(f'"kagaku" v2.0 allows at most 25% static "move": "hold" cuts, got {hold_count}/{len(all_picks)}')
            energetic_cuts = sum(1 for sc in scenes[1:] if sc.get("cut") in ("hard", "flash", "zoom", "dip"))
            if len(scenes) >= 4 and energetic_cuts < 3:
                problems.append(f'"kagaku" v2.0 bans 100%-fade slideshows: require >= 3 energetic scene transitions ("hard"/"flash"/"zoom"/"dip"), got {energetic_cuts}')
        else:
            if all_picks and not is_video_pick(all_picks[0]):
                problems.append('scene 1, picture 1: "kagaku" Option B requires a moving .mp4 video at 0.0s (static image hook banned)')
            if all_picks and vid_count / len(all_picks) < 0.55:
                problems.append(f'"kagaku" Option B requires >= 55% moving .mp4 clips (NASA + simulation clips), got {vid_count}/{len(all_picks)}')
    return problems


def yasei_problems(data):
    """Channel 4 ('style': 'yasei') 4K wildlife & deep-sea Kansai-tsukkomi quality gates (from 16/12/2026)."""
    if data.get("style") != "yasei":
        return []
    problems = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"yasei" must not set "fx.enhance": false (keep 4K wildlife & deep-sea visuals razor-sharp)')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    v3_yasei = isinstance(data.get("date"), str) and data["date"] >= YASEI_V3_FROM and not data.get("trial")
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).strip()
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "yasei" bans textbook hook phrasing {filler!r} (open directly with conversational question/action)')
        if v3_yasei and not NATURAL_VIRAL_HOOK_RE.search(l0_text):
            problems.append('scene 1, line 1: "yasei" v3.0 bans flat encyclopedic noun hooks; open with a number, contrast, or question')
    yellow_count = sum(
        1 for sc in scenes for ln in (sc.get("lines") or [])
        if isinstance(ln, dict) and (ln.get("yellow") or ln.get("strong"))
    )
    min_yellow = 3 if v3_yasei else 4
    if yellow_count < min_yellow:
        problems.append(f'"yasei" requires at least {min_yellow} Kansai-tsukkomi punchlines ("yellow": true), got {yellow_count}')
    last_lines = scenes[-1].get("lines") or []
    if last_lines and not (isinstance(last_lines[-1], dict) and (last_lines[-1].get("yellow") or last_lines[-1].get("strong"))):
        problems.append(f'scene {len(scenes)}, last line: "yasei" must end sharply on a "yellow": true Kansai punchline for TikTok loop replay')
    if v3_yasei:
        if len(scenes) < 6:
            problems.append(f'"yasei" v3.0 requires >= 6 brisk wildlife/deep-sea scenes, got {len(scenes)}')
        seal = str(data.get("kicker") or "").strip()
        if seal not in YASEI_SEALS:
            problems.append(f'"yasei" v3.0 requires "kicker" in {sorted(YASEI_SEALS)!r} (got {seal!r})')
        pace_cfg = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd = float(pace_cfg.get("speed", 1.16))
        if not (1.12 <= spd <= 1.28):
            problems.append(f'"yasei" requires VOICEVOX pace.speed in 1.12..1.28 (recommended 1.15-1.18; got {spd})')
        v4_yasei = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        v41_yasei = isinstance(data.get("date"), str) and data["date"] >= YASEI_V4_1_FROM and not data.get("trial")
        if v4_yasei:
            lp_y = float(pace_cfg.get("line_pause", 0.20))
            sp_y = float(pace_cfg.get("scene_pause", 0.34))
            if spd > (1.19 if v41_yasei else 1.21) or lp_y < 0.14 or sp_y < 0.24:
                problems.append(
                    f'"yasei" v4.0 comedic timing lock requires natural pace (speed <= {1.19 if v41_yasei else 1.21}, line_pause >= 0.14, '
                    f'scene_pause >= 0.24; recommended 1.16 / 0.20 / 0.34, got {spd} / {lp_y} / {sp_y})'
                )
        if v41_yasei:
            mh_y = (data.get("masthead") or "").strip()
            mh_y_rows = [r.strip() for r in mh_y.splitlines() if r.strip()]
            if len(mh_y_rows) != 2:
                problems.append('"yasei" v4.1 requires a 2-line "masthead" ("TopWhiteSetup<=18c\\nBottomYellowKansai<=16c") for cover.jpg')
            else:
                if len(mh_y_rows[0]) > 18:
                    problems.append(f'"yasei" v4.1 masthead Row 1 (White Setup) must be <= 18 chars, got {len(mh_y_rows[0])}: {mh_y_rows[0]!r}')
                if len(mh_y_rows[1]) > 16:
                    problems.append(f'"yasei" v4.1 masthead Row 2 (Yellow Kansai) must be <= 16 chars, got {len(mh_y_rows[1])}: {mh_y_rows[1]!r}')
        spoken_y: list[str] = []
        say_y: list[str] = []
        kansai_yellow_hits = 0
        prev_was_yel = False
        prev_setup_nouns: set[str] = set()
        white_streak = 0
        for s_i, sc in enumerate(scenes, 1):
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                is_yel = isinstance(ln, dict) and bool(ln.get("yellow") or ln.get("strong"))
                if prev_was_yel and is_yel:
                    problems.append(f'scene {s_i}, line {l_i}: "yasei" v3.0 bans 2 consecutive yellow tsukkomi lines in a row (set up concrete creature facts between punchlines)')
                prev_was_yel = is_yel
                spoken_y.append(t_val)
                say_y.append(s_val)
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "yasei" v3.0 requires punchy variety lines <= 46 chars so captions never clip Safe-Zone (got {len(t_val)})')
                if is_yel:
                    white_streak = 0
                    max_yel_len = 25 if v41_yasei else (28 if v4_yasei else 38)
                    if len(t_val) > max_yel_len:
                        problems.append(f'scene {s_i}, line {l_i}: "yasei" yellow Kansai punchline must be crisp <= {max_yel_len} chars (got {len(t_val)})')
                    if any(km in t_val for km in YASEI_KANSAI_MARKERS):
                        kansai_yellow_hits += 1
                    if v41_yasei:
                        if any(ex_k in t_val for ex_k in ("なんやで", "やで。", "やねん。")):
                            problems.append(
                                f'scene {s_i}, line {l_i}: "yasei" v4.1 bans explanatory fake-Kansai (説明ツッコミ) {t_val!r}; '
                                f'deliver a sharp everyday Osaka metaphor punchline instead'
                            )
                        yel_nouns = {
                            w for w in re.findall(r"[一-龥]{2,}|[ァ-ヶー]{3,}", t_val)
                            if w not in ("バグ", "ツッコミ", "レベル", "サイズ", "モード")
                        }
                        overlap_nouns = sorted(yel_nouns & prev_setup_nouns)
                        if len(overlap_nouns) >= 2:
                            problems.append(
                                f'scene {s_i}, line {l_i}: "yasei" v4.1 bans 説明ツッコミ repeating >= 2 nouns {overlap_nouns!r} '
                                f'from the preceding White setup line; jump to a fresh everyday metaphor'
                            )
                    prev_setup_nouns = set()
                else:
                    white_streak += 1
                    if v41_yasei and white_streak >= 5:
                        problems.append(
                            f'scene {s_i}, line {l_i}: "yasei" v4.1 bans >= 5 consecutive White setup lines without a Yellow Kansai punchline '
                            f'(keep brisk Manzai tempo without dead comedy gaps)'
                        )
                    prev_setup_nouns = {w for w in re.findall(r"[一-龥]{2,}|[ァ-ヶー]{3,}", t_val)}
                    if v4_yasei:
                        if t_val.lstrip("「『 ").startswith("ちなみに"):
                            problems.append(f'scene {s_i}, line {l_i}: "yasei" v4.0 bans textbook "ちなみに…" filler; keep punchy variety transitions')
                        for museum_tail in ("ためとされています", "証拠といえます", "と考えられています", "といわれています"):
                            if museum_tail in t_val:
                                problems.append(f'scene {s_i}, line {l_i}: "yasei" v4.0 bans stiff museum-pamphlet hedging {museum_tail!r}')
                    if v41_yasei:
                        if KAGAKU_POLITE_END_RE.search(t_val) or "てしまう" in t_val or "てしまいます" in t_val or "ではありません" in t_val:
                            problems.append(
                                f'scene {s_i}, line {l_i}: "yasei" v4.1 requires 100% deadpan 常体 on White Setup lines '
                                f'(banning です・ます / 〜てしまう / 〜ではありません so Osaka Yellow punchlines pop in sharp Manzai contrast)'
                            )
                for pr_y in YASEI_PREACHY_ENDINGS:
                    if pr_y in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "yasei" v3.0 bans preachy nature-pamphlet cliché {pr_y!r}')
                if any(stiff_y in t_val for stiff_y in ("ございます", "いたします", "存じております")):
                    problems.append(f'scene {s_i}, line {l_i}: "yasei" v3.0 bans stiff formal honorifics (keep casual variety setup + Kansai yellow tsukkomi)')
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "yasei" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if isinstance(ln, dict) and ln.get("say"):
                    for src_word, bad_kana in (*KAGAKU_SAY_TYPO_PAIRS, ("離乳食", "りゅうしょく")):
                        if src_word in t_val and bad_kana in s_val:
                            problems.append(f'scene {s_i}, line {l_i}: "say" contains kana typo {bad_kana!r} for {src_word!r}')
        if kansai_yellow_hits < 3:
            problems.append(
                f'"yasei" v3.0 requires >= 3 "yellow": true lines with authentic Kansai-tsukkomi phrasing '
                f'(〜やん！ / 〜やろ！ / 〜へん / 〜すぎ / なんで〜！？; got {kansai_yellow_hits})'
            )
        joined_y = " ".join(spoken_y)
        if len(YASEI_SCALE_RE.findall(joined_y)) < 2:
            problems.append('"yasei" v3.0 requires >= 2 concrete physical scale numbers (e.g. 3000m, 10メートル, 2トン, 80km, 300気圧) to set up Kansai contrasts')
        min_yc_lines = 14 if spd <= 1.19 else 15
        if len(spoken_y) < min_yc_lines:
            problems.append(f'"yasei" requires >= {min_yc_lines} spoken lines, got {len(spoken_y)}')
        tot_c = len("".join(spoken_y))
        tot_m = _count_say_moras("".join(say_y))
        min_yc = 435 if spd <= 1.19 else 490
        min_ym = 545 if spd <= 1.19 else 620
        if tot_c < min_yc or tot_m < min_ym:
            problems.append(
                f'"yasei" 1-minute monetization lock requires >= {min_yc} spoken chars and >= {min_ym} pure-kana "say" moras '
                f'(got {tot_c} chars, {tot_m} moras)'
            )
        if v41_yasei and (tot_c > 545 or tot_m > 670):
            problems.append(
                f'"yasei" v4.1 tight comedic retention lock caps scripts at <= 545 spoken chars and <= 670 moras '
                f'(~65-75s at 1.16x including 間 pauses; got {tot_c} chars, {tot_m} moras)'
            )
        searches_v3 = data.get("searches") or []
        music_cfg = data.get("music")
        if not isinstance(music_cfg, dict) or not music_cfg.get("pick"):
            problems.append('"yasei" v3.0 requires quirky/deep-sea BGM ("music", e.g. fluffing-a-duck.mp3 or kagaku-scifi-tension.mp3)')
        else:
            mm = PICK.match(str(music_cfg.get("pick") or ""))
            if mm and int(mm[1]) <= len(searches_v3):
                mq = str(searches_v3[int(mm[1]) - 1]).lower()
                for bad_m in ("satie-", "bach-prelude", "owner-flute"):
                    if bad_m in mq:
                        problems.append(f'"yasei" v3.0 bans slow classical/flute BGM {bad_m!r}')
    if data.get("stage") == "render":
        searches = data.get("searches") or []
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 14:
            problems.append(f'"yasei" at stage "render" requires at least 14 crisp visual cuts (<= 4.8s/cut), got {len(all_picks)}')

        def _yasei_query(pick_obj) -> str:
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return ""
            return str(searches[int(m[1]) - 1]).strip()

        def is_video_pick(pick_obj):
            q = _yasei_query(pick_obj)
            if v3_yasei and q.startswith("file:") and q.lower().endswith(".mp4"):
                # Block static .jpg/.png disguised as .mp4 on yasei v3.0!
                repo_root = Path(__file__).resolve().parent.parent
                rel_p = repo_root / q[5:].strip()
                if not rel_p.is_file() and any(rel_p.with_suffix(ext).is_file() for ext in (".jpg", ".jpeg", ".png", ".webp")):
                    return False
            return q.startswith("video:") or q.endswith(".mp4")

        if all_picks and not is_video_pick(all_picks[0]):
            problems.append('scene 1, picture 1: "yasei" requires a genuine moving .mp4 video at 0.0s (static image or compiled .jpg->.mp4 hook banned)')
        vid_count = sum(1 for p in all_picks if is_video_pick(p))
        if all_picks and vid_count / len(all_picks) < 0.75:
            problems.append(f'"yasei" requires >= 75% genuine moving 1080p .mp4 wildlife/ocean clips (video:wiki: / video:noaa: / video:ia:), got {vid_count}/{len(all_picks)}')
        if v3_yasei:
            import hashlib
            real_stream_vids = sum(1 for p in all_picks if _yasei_query(p).startswith("video:"))
            if real_stream_vids < 8:
                problems.append(f'"yasei" v3.0 requires >= 8 real "video:" wildlife/NOAA/Wikimedia clips (banning static-image .mp4 workarounds), got {real_stream_vids}')
            repo_root = Path(__file__).resolve().parent.parent
            seen_hashes: dict[str, str] = {}
            for p in all_picks:
                q = _yasei_query(p)
                if q.startswith("file:"):
                    fp = repo_root / q[5:].strip()
                    cand = fp if fp.is_file() else next((fp.with_suffix(ext) for ext in (".jpg", ".jpeg", ".png", ".webp") if fp.with_suffix(ext).is_file()), None)
                    if cand is not None:
                        h = hashlib.sha256(cand.read_bytes()).hexdigest()[:16]
                        if h in seen_hashes and seen_hashes[h] != cand.name:
                            problems.append(f'"yasei" v3.0 bans duplicate byte-identical local files ({cand.name!r} duplicates {seen_hashes[h]!r})')
                        seen_hashes[h] = cand.name
        pick_counts = {}
        query_idx_counts = {}
        for p in all_picks:
            name = p.get("pick") if isinstance(p, dict) else None
            if isinstance(name, str):
                pick_counts[name] = pick_counts.get(name, 0) + 1
                pm = PICK.match(name)
                if pm:
                    q_num = pm[1]
                    query_idx_counts[q_num] = query_idx_counts.get(q_num, 0) + 1
        v4_y_r = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        max_same_pick = 1 if v4_y_r else 2
        overused = [f"{k} ({n}x)" for k, n in pick_counts.items() if n > max_same_pick]
        if overused:
            problems.append(f'"yasei" bans slicing the same source video more than {max_same_pick} times across a video (avoid repetitive zoo shots): {", ".join(overused)}')
        if v4_y_r:
            over_q = [f"search #{k} ({n}x)" for k, n in query_idx_counts.items() if n > 3]
            if over_q:
                problems.append(f'"yasei" v4.0 bans pulling > 3 clips from a single search query (diversify angles/actions): {", ".join(over_q)}')
    return problems


def fushi_economy_problems(data, extra_caption=""):
    """Channel 5 (`style: "fushi"`, `date >= 2026-12-31`) Real Japanese Economy & Money-Flow Satirical Caricature gate.
    Locks `@makotosan1.3` white-banner + watercolor caricature visuals paired strictly with real Yen/% economy math (banning recycled AI farm self-help clichés)."""
    if data.get("style") != "fushi" or data.get("trial"):
        return []
    d_str = data.get("date") if isinstance(data.get("date"), str) else ""
    if len(d_str) < 10 or d_str[:10] < "2026-12-31":
        return []
    problems: list[str] = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if len(scenes) < 6:
        problems.append(f'Channel 5 "fushi" requires >= 6 structured economy scenes, got {len(scenes)}')
    farm_banned = ("部屋が汚い人は一生貧乏", "引き寄せの法則", "スポンジの法則", "ハイエナ理論", "ザリガニ理論", "人間バンパイア", "モチベーション")
    spoken: list[str] = []
    says: list[str] = []
    for si, sc in enumerate(scenes, 1):
        for li, ln in enumerate(sc.get("lines") or [], 1):
            t_v = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
            s_v = "" if isinstance(ln, str) else str(ln.get("say") or "").strip()
            spoken.append(t_v)
            says.append(s_v)
            if not s_v or PURE_SAY_BAD_CHAR_RE.search(s_v):
                problems.append(f'scene {si}, line {li}: "fushi" requires explicit pure-kana "say"')
    blob = (data.get("title") or "") + " " + " ".join(spoken)
    for bad in farm_banned:
        if bad in blob:
            problems.append(f'Channel 5 "fushi" bans recycled AI-farm self-help trope {bad!r} (focus on real Japanese tax/economy/business Yen math)')
    if len(re.findall(r"[0-9０-９一二三四五六七八九十百千万億]+(?:万円|億円|兆円|円|%|％|割|年)", blob)) < 3:
        problems.append('Channel 5 "fushi" requires >= 3 concrete Yen / % / year economy numbers so scripts never degenerate into vague self-help')
    tot_c = len("".join(spoken))
    tot_m = _count_say_moras("".join(says))
    v5_1_f = d_str[:10] >= CINEMA_V5_1_FROM
    max_c_f, max_m_f = (520, 660) if v5_1_f else (560, 710)
    if not (420 <= tot_c <= max_c_f) or not (530 <= tot_m <= max_m_f):
        problems.append(
            f'Channel 5 "fushi" 61–69s BKT window requires 420–{max_c_f} chars and 530–{max_m_f} moras '
            f'(got {tot_c} chars, {tot_m} moras)'
        )
    if v5_1_f and scenes:
        sc0_lines = scenes[0].get("lines") or []
        if sc0_lines:
            l0_f = (sc0_lines[0] if isinstance(sc0_lines[0], str) else str(sc0_lines[0].get("text") or "")).strip()
            if len(l0_f) > 28:
                problems.append(
                    f'scene 1, line 1: Channel 5 v5.1 cover hook must be <= 28 chars (~2.2s fast cover cut, never 4.5s drag; got {len(l0_f)} chars)'
                )
    if data.get("stage") == "render":
        picks = [p for sc in scenes for p in picks_of(sc)]
        if len(picks) < 14:
            problems.append(f'Channel 5 "fushi" at stage "render" requires >= 14 custom 9:16 satirical caricature shots, got {len(picks)}')
    return problems


def ura_problems(data, extra_caption=""):
    """Channel 5 ('style': 'ura') Japanese 2D satirical manga wealth/society quality gates (from 16/12/2026)."""
    if data.get("style") != "ura":
        return []
    problems = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"ura" must not set "fx.enhance": false (keep 2D manga linework crisp)')
    if extra_caption:
        for spam in URA_FUNNEL_SPAM:
            if spam in extra_caption:
                problems.append(f'caption: "ura" strictly bans course/funnel/bio-link spam {spam!r} in caption.txt')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    first_lines = scenes[0].get("lines") or []
    if first_lines:
        l0 = first_lines[0]
        l0_text = l0 if isinstance(l0, str) else (l0.get("text") or "")
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "ura" bans textbook hook phrasing {filler!r} (open directly with contrast/pain point)')
    has_bw_twist = False
    for sc_num, sc in enumerate(scenes, 1):
        modes = ((sc.get("ura") or {}).get("modes") or []) if isinstance(sc.get("ura"), dict) else []
        if "bw_red" in modes:
            has_bw_twist = True
        for ln_num, ln in enumerate(sc.get("lines") or [], 1):
            txt = ln if isinstance(ln, str) else (ln.get("text") or "")
            if any(k in txt for k in URA_BW_TRIGGERS):
                has_bw_twist = True
            for spam in URA_FUNNEL_SPAM:
                if spam in txt:
                    problems.append(f'scene {sc_num}, line {ln_num}: "ura" strictly bans course/funnel/bio-link spam {spam!r}')
    v3 = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM and not data.get("trial")
    v2_dark = isinstance(data.get("date"), str) and data["date"] >= URA_V2_FROM and not data.get("trial")
    v41_ura = isinstance(data.get("date"), str) and data["date"] >= URA_V4_1_FROM and not data.get("trial")
    if not has_bw_twist and not v41_ura and (v2_dark or not v3):
        problems.append('"ura" requires a midpoint B&W cliffhanger twist ("bw_red" in scene.ura.modes)')
    if v41_ura:
        if len(scenes) < 6:
            problems.append(f'Channel 5 v4.1 requires >= 6 structured money-flow scenes, got {len(scenes)}')
        bw_mode_cnt = sum(
            1 for sc in scenes
            for m_val in (((sc.get("ura") or {}).get("modes") or []) if isinstance(sc.get("ura"), dict) else [])
            if m_val == "bw_red"
        )
        if bw_mode_cnt > 2:
            problems.append(
                f'Channel 5 v4.1 1-Shot Impact Rule caps "bw_red" at <= 2 lines per video '
                f'(keep Yen Ledger Cards in vivid gold/crimson; got {bw_mode_cnt} bw_red entries)'
            )
    if v2_dark:
        if str(data.get("kicker") or "").strip() != "裏マネー学":
            problems.append(f'Channel 5 v2.0+ requires "kicker": "裏マネー学" (got {data.get("kicker")!r})')
        pace_cfg = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd = float(pace_cfg.get("speed", 1.14))
        if not (1.10 <= spd <= 1.28):
            problems.append(f'Channel 5 requires VOICEVOX pace.speed in 1.10..1.28 (recommended 1.13-1.16; got {spd})')
        v4_ura = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if v4_ura:
            lp_u = float(pace_cfg.get("line_pause", 0.22))
            sp_u = float(pace_cfg.get("scene_pause", 0.38))
            if spd > 1.19 or lp_u < 0.16 or sp_u < 0.28:
                problems.append(
                    f'Channel 5 v4.0 (KUROMEN cold insider cadence) requires calm authoritative pace '
                    f'(speed <= 1.19, line_pause >= 0.16, scene_pause >= 0.28; recommended 1.14 / 0.22 / 0.38, got {spd} / {lp_u} / {sp_u})'
                )
        u0 = scenes[0].get("ura") if isinstance(scenes[0].get("ura"), dict) else {}
        lead0 = (u0.get("hook_lead") or "").strip()
        box0 = (u0.get("hook_box") or "").strip()
        if not lead0 or not box0:
            problems.append('scene 1.ura: Channel 5 Dark Money Cinema v2.0 requires non-empty "hook_lead" (yellow lead-in) and "hook_box" (crimson box question) for the 0.00s Hook Poster & cover.jpg')
        else:
            if len(lead0.replace("\n", "")) > 26:
                problems.append(f'scene 1.ura.hook_lead: keep <= 26 chars so yellow lead-in stays punchy above the crimson box (got {len(lead0.replace(chr(10), ""))} chars)')
            if len(box0.replace("\n", "")) > 34:
                problems.append(f'scene 1.ura.hook_box: keep <= 34 chars inside the crimson hook box (got {len(box0.replace(chr(10), ""))} chars)')
        if v41_ura:
            raw_tlead = u0.get("top_lead")
            raw_tbox = u0.get("top_box")
            tlead_s = (raw_tlead or "").strip() if isinstance(raw_tlead, str) else ""
            tbox_s = (raw_tbox or "").strip() if isinstance(raw_tbox, str) else ""
            if raw_tlead is not None and ("\n" in tlead_s or not (1 <= len(tlead_s) <= 22)):
                problems.append(f'scene 1.ura.top_lead: Channel 5 v4.1 requires a single-line 1..22 char header lead so the top banner stays compact above character heads (got {raw_tlead!r})')
            if raw_tbox is not None and ("\n" in tbox_s or not (1 <= len(tbox_s) <= 19)):
                problems.append(f'scene 1.ura.top_box: Channel 5 v4.1 requires a single-line 1..19 char persistent banner title (y = 192..308, never 2 rows over foreheads; got {raw_tbox!r})')
            if data.get("stage") in ("find", "render") and (not tlead_s or not tbox_s):
                problems.append(
                    'scene 1.ura: Channel 5 v4.1 (date >= 2026-12-30) at stage "find"/"render" requires explicit single-line '
                    '"top_lead" (<= 22 chars) and "top_box" (<= 19 chars) so body panels keep a 1-row y=192..308 header above character heads'
                )
        if first_lines:
            l0_v2 = first_lines[0] if isinstance(first_lines[0], str) else (first_lines[0].get("text") or "")
            for weak in URA_WEAK_TRIVIA_HOOKS:
                if weak in l0_v2:
                    problems.append(f'scene 1, line 1: Channel 5 v2.0 bans soft trivia-MC hooks ({weak!r}); open in first-person ("私") or direct cold insider command/question like @akamen_money')
        ura_spoken: list[str] = []
        ura_says: list[str] = []
        for sc_num, sc in enumerate(scenes, 1):
            for ln_num, ln in enumerate(sc.get("lines") or [], 1):
                txt = (ln if isinstance(ln, str) else (ln.get("text") or "")).strip()
                s_val = txt if isinstance(ln, str) else str(ln.get("say") or txt)
                ura_spoken.append(txt)
                ura_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v2.5 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(txt) > 46:
                    problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v2.0+ requires punchy sentences <= 46 chars (got {len(txt)})')
                for dry in URA_DRY_LAW_LECTURES + (URA_V4_1_DRY_JARGON if v41_ura else ()):
                    if dry in txt:
                        problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v2.0 bans dry textbook statute lectures ({dry!r}); explain the money flow through concrete story numbers instead')
                if v41_ura:
                    for ok_ov in URA_OKANE_OVERLAP:
                        if ok_ov in txt:
                            problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v4.1 bans household/car-switch tip {ok_ov!r} (0% overlap with Channel 7 okane)')
                for preach in URA_PREACHY_ENDINGS:
                    if preach in txt:
                        problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v2.0 bans preachy household-budget moralizing ({preach!r}); close with a cold KUROMEN wealth-rule insight')
                if v4_ura and txt.lstrip("「『 ").startswith("ちなみに"):
                    problems.append(f'scene {sc_num}, line {ln_num}: Channel 5 v4.0 bans trivia-style "ちなみに…" filler')
        tot_uc = len("".join(ura_spoken))
        tot_um = _count_say_moras("".join(ura_says))
        min_u_lines = 14 if spd <= 1.18 else 15
        if len(ura_spoken) < min_u_lines:
            problems.append(f'Channel 5 requires >= {min_u_lines} brisk story lines across the money mechanism, got {len(ura_spoken)}')
        min_uc = 440 if spd <= 1.18 else 490
        min_um = 550 if spd <= 1.18 else 620
        if tot_uc < min_uc or tot_um < min_um:
            problems.append(
                f'Channel 5 1-minute monetization lock requires >= {min_uc} spoken chars and >= {min_um} pure-kana "say" moras '
                f'(got {tot_uc} chars, {tot_um} moras)'
            )
        if v41_ura and (tot_uc > 560 or tot_um > 675):
            problems.append(
                f'Channel 5 v4.1 tight retention lock caps scripts at <= 560 spoken chars and <= 675 moras '
                f'(~65-75s at 1.14x; got {tot_uc} chars, {tot_um} moras)'
            )
        if v41_ura and ura_spoken:
            last_u = ura_spoken[-1].strip()
            if last_u.endswith(("？", "?")):
                problems.append(
                    'scene ' + str(len(scenes)) + ', last line: Channel 5 v4.1 (KUROMEN cold closer law) bans weak question endings on the final spoken line; '
                    'close with an authoritative declarative wealth maxim (put comment questions in caption.txt)'
                )
            for s_bad in URA_SUMMARY_OUTRO_BANNED:
                if last_u.lstrip("「『 ").startswith(s_bad):
                    problems.append(
                        f'scene {len(scenes)}, last line: Channel 5 v4.1 bans まとめ落ち starter {s_bad!r}; '
                        f'close with a sharp KUROMEN contrast maxim (e.g. 素人は〜、プロは〜)'
                    )
        ura_blob = " ".join(ura_spoken)
        if len(URA_MONEY_MATH_RE.findall(ura_blob)) < 3:
            problems.append(
                'Channel 5 v2.5 (@burugori_official / @akamen_money viral script law) requires >= 3 concrete Yen / % arithmetic figures '
                '(e.g. 1500万円, 500万円, 3%, 月64万円) — abstract mindset essays without hard money math are banned'
            )
        if not any(act in ura_blob for act in URA_ACTOR_ANCHORS):
            problems.append('Channel 5 v2.5 requires a concrete money actor/setting (e.g. 社長, 富豪, 店, 銀行, 税務署, カード)')
        ura_polite = sum(
            1 for t in ura_spoken
            if re.sub(r"[。！？!?」』）)\s]+$", "", t).endswith(("ます", "ました", "です", "でした", "ません"))
        )
        max_polite_ratio = 0.0 if v4_ura else 0.40
        if ura_spoken and ura_polite / len(ura_spoken) > max_polite_ratio:
            problems.append(
                f'Channel 5 (KUROMEN insider persona) bans polite customer-service narration ({ura_polite}/{len(ura_spoken)} lines end with 〜です/〜ます); '
                "use 100% cold authoritative 常体 (〜だ / 〜のだ / 〜ている / 〜である)"
            )
        searches_u = data.get("searches") or []
        music_u = data.get("music")
        if not isinstance(music_u, dict) or not music_u.get("pick"):
            problems.append('Channel 5 v2.0+ requires dark tension BGM ("music", e.g. kagaku-scifi-tension.mp3)')
        else:
            mm = PICK.match(str(music_u.get("pick") or ""))
            if mm and int(mm[1]) <= len(searches_u):
                mq = str(searches_u[int(mm[1]) - 1]).lower()
                for bad_m in KAGAKU_BANNED_MUSIC:
                    if bad_m in mq:
                        problems.append(f'Channel 5 v2.0+ bans classical/comedic/flute BGM {bad_m!r}; use dark tension BGM')
    if data.get("stage") == "render" and not data.get("trial"):
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        min_panels = 22 if v2_dark else 16
        if len(all_picks) < min_panels:
            problems.append(f'"ura" at stage "render" requires at least {min_panels} distinct 9:16 manga panels (~2.5–3.2s/panel), got {len(all_picks)}')
        if v3 and all_picks:
            searches = data.get("searches") or []
            non_local = []
            for p in all_picks:
                pk = p.get("pick", "") if isinstance(p, dict) else ""
                m = PICK.match(pk)
                q = searches[int(m[1]) - 1].strip() if m and int(m[1]) <= len(searches) else ""
                if not q.startswith("file:"):
                    non_local.append(pk)
            if non_local:
                problems.append(f'"ura" (2D Japanese satirical manga) requires 100% custom "file:" 9:16 manga panels and '
                                f'forbids substituting Wikimedia photos (non-file picks: {non_local[:5]})')
    return problems


def kiroku_problems(data):
    """Channel 6 ('style': 'kiroku') WWII & Showa documentary anti-0:02-dropoff gates (from 16/12/2026)."""
    if data.get("style") != "kiroku":
        return []
    problems = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"kiroku" must not set "fx.enhance": false (keep historical WWII & Showa archival photos restored and sharp)')
    if (data.get("masthead") or "").strip():
        problems.append('"kiroku" bans legacy 5s "masthead" dark cover (open immediately with moving visual at 0.0s)')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    first_lines = scenes[0].get("lines") or []
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "kiroku" bans textbook museum hook phrasing {filler!r}')
        if len(l0_text) > 42:
            problems.append(f'scene 1, line 1: "kiroku" opening hook line is {len(l0_text)} chars (must be <= 42 chars '
                            f'hitting the core figure/paradox within 0–2s to break the 0:02 drop-off)')
    if data.get("stage") == "render":
        searches = data.get("searches") or []
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"kiroku" at stage "render" requires at least 15 visual cuts (~3.8–4.4s/cut), got {len(all_picks)}')

        def pick_query(pick_obj):
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return ""
            return searches[int(m[1]) - 1].strip()

        if all_picks:
            q0 = pick_query(all_picks[0])
            if not (q0.startswith("video:") or q0.endswith(".mp4")):
                problems.append('scene 1, picture 1: "kiroku" requires moving .mp4 archival footage or animated battle map at 0.0s (static portrait hook banned)')
        zu_count = 0
        film_count = 0
        for p in all_picks:
            q = pick_query(p)
            if q.startswith("file:") and q.endswith(".mp4") and KIROKU_ZU_RE.search(q):
                zu_count += 1
            elif q.startswith("video:") or q.endswith(".mp4"):
                film_count += 1
        if film_count < 4:
            problems.append(f'"kiroku" requires at least 4 Public Domain archival moving film clips ("video:" Commons/NARA), got {film_count}')
        if zu_count < 2:
            problems.append(f'"kiroku" requires at least 2 animated battle maps/diagrams ("tools/kiroku_zu.py": chizu/kazu/sunpou), got {zu_count}')
    return problems


def showa_cinema_problems(data, extra_caption=""):
    """Channel 6 ('style': 'showa_cinema' v3.0) Showa Retro & Bubble Nostalgia (1955–1995) viral & Safe-Zone gates."""
    if data.get("style") != "showa_cinema" or data.get("trial"):
        return []
    d_str = data.get("date") if isinstance(data.get("date"), str) else ""
    if len(d_str) < 10 or d_str[:10] < SHOWA_V3_FROM:
        return []
    problems: list[str] = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"showa_cinema" must not set "fx.enhance": false (keep Showa & Bubble era visuals crisp)')
    kicker = (data.get("kicker") or "").strip()
    if kicker not in SHOWA_SEALS:
        problems.append(f'"showa_cinema" v3.0 requires "kicker" in {sorted(SHOWA_SEALS)!r}, got {data.get("kicker")!r}')
    mh = (data.get("masthead") or "").strip()
    mh_flat = mh.replace("\n", "").strip()
    if not mh_flat or len(mh_flat) > 28 or len([r for r in mh.splitlines() if r.strip()]) > 2:
        problems.append('"showa_cinema" v3.0 requires a concise 1–2 row "masthead" (1–28 non-newline chars) so top header fits Safe-Zone x < 892')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if len(scenes) < 6:
        problems.append(f'"showa_cinema" v3.0 requires >= 6 nostalgic story scenes, got {len(scenes)}')
    pace = data.get("pace") if isinstance(data.get("pace"), dict) else {}
    spd = float(pace.get("speed", 1.14))
    if not (1.10 <= spd <= 1.28):
        problems.append(f'"showa_cinema" requires VOICEVOX pace.speed in 1.10..1.28 (recommended 1.13-1.16; got {spd})')
    v4_showa = d_str[:10] >= "2026-12-29"
    v41_showa = d_str[:10] >= SHOWA_V4_1_FROM
    if v4_showa:
        lp_s = float(pace.get("line_pause", 0.24))
        sp_s = float(pace.get("scene_pause", 0.40))
        if spd > 1.18 or lp_s < 0.18 or sp_s < 0.28:
            problems.append(
                f'"showa_cinema" v4.0 nostalgic cadence lock requires warm unhurried pace '
                f'(speed <= 1.18, line_pause >= 0.18, scene_pause >= 0.28; recommended 1.14 / 0.24 / 0.40, got {spd} / {lp_s} / {sp_s})'
            )
    if v41_showa:
        sc0_lines = scenes[0].get("lines") or []
        if len(sc0_lines) != 1:
            problems.append(
                f'scene 1: "showa_cinema" v4.1 requires a single crisp opening hook line in Scene 1 '
                f'(got {len(sc0_lines)} lines; keep Scene 1 to 1 line <= 44 chars so the top nostalgic poster fades out cleanly at ~4.0s)'
            )

    spoken_s: list[str] = []
    says_s: list[str] = []
    for sc_i, sc in enumerate(scenes, 1):
        era_s = str(sc.get("era") or "").strip()
        if len(era_s) > 14:
            problems.append(f'scene {sc_i}: "showa_cinema" v3.0 "era" badge must be <= 14 chars to stay inside Safe-Zone x < 892 (got {era_s!r})')
        for ln_i, ln in enumerate(sc.get("lines") or [], 1):
            t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
            s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
            spoken_s.append(t_val)
            says_s.append(s_val)
            if sc_i == 1 and ln_i == 1:
                for filler in KAGAKU_FILLER_HOOKS:
                    if filler in t_val:
                        problems.append(f'scene 1, line 1: "showa_cinema" bans textbook filler hook {filler!r}')
            if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                problems.append(f'scene {sc_i}, line {ln_i}: "showa_cinema" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
            if len(t_val) > 46:
                problems.append(f'scene {sc_i}, line {ln_i}: "showa_cinema" v3.0 requires punchy lines <= 46 chars (got {len(t_val)})')
            for dry_et in SHOWA_DRY_ETYMOLOGY:
                if dry_et in t_val:
                    problems.append(f'scene {sc_i}, line {ln_i}: "showa_cinema" v3.0 bans dry textbook etymology detours ({dry_et!r}); keep 100% sensory Showa nostalgia')
            if v41_showa:
                for mc_bad in SHOWA_MC_FILLER_INTROS:
                    if mc_bad in t_val:
                        problems.append(
                            f'scene {sc_i}, line {ln_i}: "showa_cinema" v4.1 bans slow MC filler intro {mc_bad!r}; '
                            f'jump straight into sensory Showa memories (1つ目は… on Scene 2)'
                        )
                for anach in SHOWA_ANACHRONISMS:
                    if anach in t_val:
                        problems.append(f'scene {sc_i}, line {ln_i}: "showa_cinema" v4.1 bans post-Showa anachronism {anach!r}')
                if any(rg in t_val for rg in SHOWA_REGIONAL_ONLY_ITEMS) and any(nw in t_val for nw in SHOWA_NATIONWIDE_CLAIMS):
                    problems.append(
                        f'scene {sc_i}, line {ln_i}: "showa_cinema" v4.1 regional barrier (関東 vs 関西) bans claiming regional memory '
                        f'(吉本新喜劇 / ソフト麺) was universal across all of Japan'
                    )
                if re.search(r"(?:である|なのだ|だったのだ)[。！？!?]*$", t_val):
                    problems.append(
                        f'scene {sc_i}, line {ln_i}: "showa_cinema" v4.1 bans stiff essay endings (〜である / 〜なのだ); '
                        f'keep warm nostalgic です・ます + evocative 体言止め'
                    )
    min_s_lines = 14 if spd <= 1.18 else 15
    if len(spoken_s) < min_s_lines:
        problems.append(f'"showa_cinema" requires >= {min_s_lines} spoken lines, got {len(spoken_s)}')
    tot_sc = len("".join(spoken_s))
    tot_sm = _count_say_moras("".join(says_s))
    min_sc = 435 if spd <= 1.18 else 490
    min_sm = 545 if spd <= 1.18 else 620
    if tot_sc < min_sc or tot_sm < min_sm:
        problems.append(
            f'"showa_cinema" 1-minute monetization lock requires >= {min_sc} spoken chars and >= {min_sm} pure-kana "say" moras '
            f'(got {tot_sc} chars, {tot_sm} moras)'
        )
    if v41_showa:
        if tot_sc > 550 or tot_sm > 675:
            problems.append(
                f'"showa_cinema" v4.1 nostalgic pacing lock caps scripts at <= 550 spoken chars and <= 675 moras '
                f'(~66-75s at 1.14x; got {tot_sc} chars, {tot_sm} moras)'
            )
        if spoken_s and not (spoken_s[-1].endswith(("？", "?")) or any(q in spoken_s[-1] for q in ("ましたか", "でしたか", "覚えていますか", "ありましたか"))):
            problems.append(
                f'scene {len(scenes)}, last line: "showa_cinema" v4.1 requires a concrete 0.5-second memory-reflex question closer '
                f'(〜何でしたか？ / 〜覚えていますか？) to turn comments into a generational reunion'
            )

    # Zero-WWII firewall (WWII & Emperor wartime decisions belong strictly to Channel 1!)
    story_blob = " ".join([str(data.get("title") or ""), mh, *spoken_s])
    for ww2 in SHOWA_WWII_OVERLAP:
        if ww2 in story_blob:
            problems.append(f'"showa_cinema" v3.0 bans WWII military topic {ww2!r} (1955–1995 Showa/Bubble daily-life nostalgia only; WWII belongs to Channel 1)')
        if extra_caption and ww2 in extra_caption:
            problems.append(f'caption: "showa_cinema" v3.0 bans WWII military topic {ww2!r} in caption.txt')
    if spoken_s and not (NATURAL_VIRAL_HOOK_RE.search(spoken_s[0]) or any(ht in spoken_s[0] for ht in SHOWA_HOOK_TRIGGERS)):
        problems.append('scene 1, line 1: "showa_cinema" v3.0 requires an immediate spoken Showa/Bubble nostalgia trigger, era/price number, quote, or contrast at 0.0s (no bland "かつて日本の…" preamble)')
    if len(SHOWA_ANCHOR_RE.findall(" ".join(spoken_s))) < 2:
        problems.append('"showa_cinema" v3.0 requires >= 2 concrete Showa era/price/time anchors (e.g. 20円, 100円, 8%, 4時間目, 昭和50年代, 1つ目)')

    searches = data.get("searches") or []
    if v4_showa:
        for qi, qs_raw in enumerate(searches, 1):
            qs_s = str(qs_raw).strip()
            if qs_s.lower().startswith("wiki:") and any(pre in qs_s for pre in ("明治", "大正", "戦前", "幕末")):
                problems.append(f'searches[{qi}]: "showa_cinema" v4.0 bans pre-war/Meiji monochrome archive query {qs_s!r} (1955–1995 Showa/Bubble only)')
    music = data.get("music")
    if not isinstance(music, dict) or not music.get("pick"):
        problems.append('"showa_cinema" v3.0 requires nostalgic or suspense BGM ("music")')
    else:
        mm = PICK.match(str(music.get("pick") or ""))
        if mm and int(mm[1]) <= len(searches):
            mq = str(searches[int(mm[1]) - 1]).lower()
            if "fluffing-a-duck" in mq or "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append(f'"showa_cinema" v3.0 bans comedic/funeral BGM {mq!r}')
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"showa_cinema" at stage "render" requires >= 15 nostalgic visual cuts, got {len(all_picks)}')
    return problems


def _count_okane_callouts(scene):
    ok = scene.get("okane") if isinstance(scene.get("okane"), dict) else {}
    total = 0
    if ok.get("circle") or ok.get("arrow"):
        total += 1
    for entry in (ok.get("callouts") or []) if isinstance(ok.get("callouts"), list) else ():
        if isinstance(entry, dict) and (entry.get("circle") or entry.get("arrow")):
            total += 1
    return total


def okane_problems(data):
    """Channel 7 ('style': 'okane') @ensutoking car/license/electricity/lifehack quality gates (from 16/12/2026)."""
    if data.get("style") != "okane":
        return []
    problems = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"okane" must not set "fx.enhance": false (keep license, dashboard, and Japanese form visuals sharp)')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Scene 1 (0.0s–4.8s): 1 punchy hook line (<= 46 chars), explicit 3–5 row "stack" + red circle/arrow at 0.0s
    sc0 = scenes[0]
    first_lines = sc0.get("lines") or []
    v3_okane_strict = isinstance(data.get("date"), str) and data["date"] >= OKANE_V3_FROM and not data.get("trial")
    v4_1_okane = isinstance(data.get("date"), str) and data["date"] >= OKANE_V4_1_FROM and not data.get("trial")
    max_sc0_lines = 1 if v4_1_okane else (2 if v3_okane_strict else 1)
    if len(first_lines) > max_sc0_lines:
        problems.append(f'scene 1: "okane" allows at most {max_sc0_lines} crisp hook sentence(s), got {len(first_lines)} lines')
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "okane" bans textbook filler hook phrasing {filler!r}')
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "okane" hook line is {len(l0_text)} chars (must be <= 46 chars so scene 2 starts by ~4.9s)')

    ok0 = sc0.get("okane") if isinstance(sc0.get("okane"), dict) else {}
    stack0 = ok0.get("stack")
    if not isinstance(stack0, list) or not (3 <= len(stack0) <= 5):
        problems.append('scene 1: "okane" requires scene 1 "okane.stack" with 3 to 5 short stacking rows (MPLUS1p-Black 0.0s burst)')
    else:
        for r_i, item in enumerate(stack0, 1):
            r_txt = str(item[0] if isinstance(item, (list, tuple)) and item else item).strip()
            max_stack_c = 10 if v4_1_okane else 11
            min_stack_c = 3 if v4_1_okane else 1
            if not r_txt or not (min_stack_c <= len(r_txt) <= max_stack_c):
                problems.append(
                    f'scene 1: "okane.stack" row {r_i} ({r_txt!r}) must be {min_stack_c}–{max_stack_c} chars so giant 96–118px type bursts cleanly'
                )
    if _count_okane_callouts(sc0) < 1:
        problems.append('scene 1: "okane" requires a red "circle" or "arrow" callout at 0.0s pointing directly at the key detail')

    # 2. Scene 2 (~4.9s): jump straight into 第3位 / 第4位 / 1つ目 / ① without filler preamble (relaxed in v3 for single-point deep dives)
    v3_ok = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM and not data.get("trial")
    is_list_ok = bool(re.search(r"[2-9２-９]選|ランキング", (data.get("title") or "") + " " + (l0_text if first_lines else "")))
    if len(scenes) >= 2 and (not v3_ok or is_list_ok):
        sc1_lines = scenes[1].get("lines") or []
        if sc1_lines:
            s1_l0 = sc1_lines[0]
            s1_txt = (s1_l0 if isinstance(s1_l0, str) else (s1_l0.get("text") or "")).strip()
            if not OKANE_DIRECT_BODY_RE.search(s1_txt):
                problems.append('scene 2, line 1: "okane" must jump straight into the first item at ~4.9s (start with 第3位 / 第4位 / 1つ目 / ① / 実はこの / 結論から)')

    # 3. Conversational spoken tone (~だよ / ~注意して / ~確認してね) & ban stiff preachy endings / funeral Satie BGM
    spoken_hits = 0
    ok_texts: list[str] = []
    ok_says: list[str] = []
    for sc_num, sc in enumerate(scenes, 1):
        for ln_num, ln in enumerate(sc.get("lines") or [], 1):
            txt = (ln if isinstance(ln, str) else (ln.get("text") or "")).strip()
            s_val = txt if isinstance(ln, str) else str(ln.get("say") or txt)
            ok_texts.append(txt)
            ok_says.append(s_val)
            if v3_okane_strict:
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {sc_num}, line {ln_num}: "okane" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters, e.g. A/C -> エーシー) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(txt) > 46:
                    problems.append(f'scene {sc_num}, line {ln_num}: "okane" v3.0 requires punchy lines <= 46 chars for Safe-Zone 3-color captions (got {len(txt)})')
                if OKANE_V3_CHILDSPEAK_RE.search(txt):
                    problems.append(f'scene {sc_num}, line {ln_num}: "okane" v3.0 bans old childish endings (〜だよ / 〜するよ / 〜動くんだ / 〜みてね); use authentic @ensutoking adult urgent phrasing (〜んです / 〜なんですよね / 〜なんですけど / 〜教えてください)')
                if any(m in txt for m in OKANE_V3_ENSUTOKING_MARKERS):
                    spoken_hits += 1
            else:
                if any(m in txt for m in OKANE_SPOKEN_MARKERS):
                    spoken_hits += 1
            for stiff in OKANE_STIFF_ENDINGS:
                if stiff in txt:
                    problems.append(f'scene {sc_num}, line {ln_num}: "okane" bans stiff textbook phrasing {stiff!r} (use conversational @ensutoking phrasing like 〜んです / 〜なんですよね / 〜教えてください)')
    min_spoken = 3 if v3_okane_strict else (1 if v3_ok else 2)
    if spoken_hits < min_spoken:
        problems.append(f'"okane" requires conversational @ensutoking spoken phrasing (at least {min_spoken} lines using 〜んです / 〜なんですよね / 〜ヤバいです / 〜教えてください / 〜確認して)')
    if v3_okane_strict:
        if len(scenes) < 6:
            problems.append(f'"okane" v3.0 requires >= 6 rapid @ensutoking scenes, got {len(scenes)}')
        pace_ok = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_ok = float(pace_ok.get("speed", 1.16))
        if not (1.12 <= spd_ok <= 1.28):
            problems.append(f'"okane" requires VOICEVOX pace.speed in 1.12..1.28 (recommended 1.15-1.18; got {spd_ok})')
        v4_okane = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if v4_okane:
            lp_ok = float(pace_ok.get("line_pause", 0.18))
            sp_ok = float(pace_ok.get("scene_pause", 0.32))
            if spd_ok > 1.20 or lp_ok < 0.14 or sp_ok < 0.24:
                problems.append(
                    f'"okane" v4.0 clear lifehack cadence lock requires natural pauses '
                    f'(speed <= 1.20, line_pause >= 0.14, scene_pause >= 0.24; recommended 1.16 / 0.18 / 0.32, got {spd_ok} / {lp_ok} / {sp_ok})'
                )
        tot_oc = len("".join(ok_texts))
        tot_om = _count_say_moras("".join(ok_says))
        if len(ok_texts) < 14:
            problems.append(f'"okane" v3.0 requires >= 14 crisp spoken lines, got {len(ok_texts)}')
        min_oc = 440 if spd_ok <= 1.19 else 490
        min_om = 550 if spd_ok <= 1.19 else 620
        if tot_oc < min_oc or tot_om < min_om:
            problems.append(
                f'"okane" 1-minute monetization lock requires >= {min_oc} spoken chars and >= {min_om} pure-kana "say" moras '
                f'(got {tot_oc} chars, {tot_om} moras)'
            )
        ok_blob = " ".join(ok_texts)
        if not any(mm in ok_blob for mm in OKANE_MYTH_MARKERS):
            problems.append('"okane" v3.0 (@ensutoking viral script law) requires a myth-busting / misconception pivot (実は〜 / 〜と思っている人が多い / ガセネタ / 間違い)')
        if len(OKANE_STAKE_RE.findall(ok_blob)) < 1:
            problems.append('"okane" v3.0 requires concrete loss/penalty/efficiency figures (e.g. 1割, 1万円, 反則金9000円, 12桁, 5秒)')
        if v4_1_okane:
            if tot_oc > 565 or tot_om > 700:
                problems.append(
                    f'"okane" v4.1 tight retention ceiling allows <= 565 chars and <= 700 moras at 1.16x (got {tot_oc} chars, {tot_om} moras)'
                )
            full_ok_scope = (data.get("title") or "") + " " + ok_blob
            for tb_ov in OKANE_TABI_OVERLAP:
                if tb_ov in full_ok_scope:
                    problems.append(f'"okane" v4.1 bans railway/aviation/cruise topic {tb_ov!r} (belongs exclusively to Channel 11 "tabi")')
            for ur_ov in OKANE_URA_OVERLAP:
                if ur_ov in full_ok_scope:
                    problems.append(f'"okane" v4.1 bans corporate accounting/tax-scheme jargon {ur_ov!r} (belongs exclusively to Channel 5 "ura")')
            tail_two = " ".join(ok_texts[-2:])
            if not any(cm in tail_two for cm in OKANE_CTA_MARKERS):
                problems.append(
                    '"okane" v4.1 requires a concrete Save / Check-Now / Comment trigger in the final 2 lines '
                    '(保存 / チェック / 確認 / コメント / 教えて)'
                )
            for sc_i, sc in enumerate(scenes, 1):
                ok_s = sc.get("okane") if isinstance(sc.get("okane"), dict) else {}
                c_entries = [ok_s] + [x for x in (ok_s.get("callouts") or []) if isinstance(x, dict)]
                for ce in c_entries:
                    cir = ce.get("circle")
                    if cir is not None:
                        if not isinstance(cir, list) or len(cir) != 4 or not all(isinstance(v, (int, float)) for v in cir):
                            problems.append(f'scene {sc_i}: "okane" v4.1 requires 4-float "circle": [cx, cy, rx, ry] (got {cir!r})')
                        else:
                            sp_mode = str(ce.get("space") or ok_s.get("space") or "screen").strip().lower()
                            if sp_mode == "screen":
                                max_cy = 0.80 if sc_i == 1 else 0.60
                                if cir[1] + cir[3] > max_cy:
                                    problems.append(
                                        f'scene {sc_i}: "okane" v4.1 screen-space circle bottom (cy+ry={cir[1]+cir[3]:.2f}) exceeds '
                                        f'Safe-Zone {max_cy:.2f} ({"TikTok bottom UI y>=1480" if sc_i == 1 else "y=1015 3-color subtitle zone"})'
                                    )

    searches = data.get("searches") or []
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"okane" bans melancholic war/funeral Satie piano BGM (use brisk lifehack BGM such as fluffing-a-duck at low volume 0.16–0.22 or upbeat Commons BGM)')

    # 4. Render-stage rapid cut, callout density & diagram-callout safety gates
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 16:
            problems.append(f'"okane" at stage "render" requires at least 16 rapid visual cuts (~2.8–3.5s/cut), got {len(all_picks)}')
        total_callouts = sum(_count_okane_callouts(sc) for sc in scenes)
        if total_callouts < 3:
            problems.append(f'"okane" at stage "render" requires red circle/arrow callouts on at least 3 key evidence shots, got {total_callouts}')
        if v3_ok:
            for sc_i, sc in enumerate(scenes, 1):
                ok_s = sc.get("okane") if isinstance(sc.get("okane"), dict) else {}
                sc_picks = picks_of(sc)
                if not sc_picks or not ok_s:
                    continue

                def _is_zu_pick(p_obj):
                    m = PICK.match(p_obj.get("pick", "")) if isinstance(p_obj, dict) else None
                    if not m or int(m[1]) > len(searches):
                        return False
                    return bool(KIROKU_ZU_RE.search(searches[int(m[1]) - 1].strip()))

                c_list = ok_s.get("callouts") if isinstance(ok_s.get("callouts"), list) else []
                for p_idx, p_obj in enumerate(sc_picks):
                    c_sp = c_list[p_idx] if p_idx < len(c_list) and isinstance(c_list[p_idx], dict) else {}
                    has_c = bool(c_sp.get("circle") or c_sp.get("arrow"))
                    if has_c and _is_zu_pick(p_obj):
                        problems.append(f'scene {sc_i}, picture {p_idx + 1}: "okane" red circle/arrow callout must not be placed '
                                        f'on a programmatic text diagram card ({p_obj.get("pick")})')
                    if v4_1_okane and (has_c or (p_idx == 0 and (ok_s.get("circle") or ok_s.get("arrow")))) and isinstance(p_obj, dict):
                        m_pk = PICK.match(p_obj.get("pick", ""))
                        q_pk = searches[int(m_pk[1]) - 1].lower() if (m_pk and int(m_pk[1]) <= len(searches)) else ""
                        if not q_pk.endswith(".mp4") and not q_pk.startswith("video:") and p_obj.get("depth") is not False:
                            problems.append(
                                f'scene {sc_i}, picture {p_idx + 1}: "okane" v4.1 static pick with red circle/arrow callout '
                                f'must set "depth": false to prevent 2-layer parallax drift'
                            )
                if (ok_s.get("circle") or ok_s.get("arrow")) and all(_is_zu_pick(p_obj) for p_obj in sc_picks):
                    problems.append(f'scene {sc_i}: "okane" scene-level red circle/arrow callout has only programmatic text '
                                    f'diagram pick(s); place red callouts only on real object/document photos')
    return problems


def edo_problems(data, extra_caption=""):
    """Channel 8 ('style': 'edo') 2-pillar Edo Daily Life (江戸の暮らし / 江戸の裏知識) & Edo–Sengoku Secret Records (江戸秘録) gates."""
    if data.get("style") != "edo":
        return []
    problems = []
    kicker = (data.get("kicker") or "").strip()
    if kicker not in EDO_SEALS:
        problems.append(f'"edo" requires crimson seal "kicker" in {sorted(EDO_SEALS)!r}, got {data.get("kicker")!r}')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"edo" must not set "fx.enhance": false (keep sharp woodblock & archive contrast)')
    if fx.get("depth") is False:
        problems.append('"edo" must not set "fx.depth": false (enable 3D parallax depth on historical prints & site photos)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "edo" requires "quote": true on the 0.0s hook line so the low hook quote appears from Frame 0')
        for filler in KAGAKU_FILLER_HOOKS + EDO_SLOW_PREAMBLES:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "edo" bans textbook filler hook phrasing {filler!r}')
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "edo" hook line is {len(l0_text)} chars (must be <= 46 chars hitting the core human shock/paradox within 0–2s)')

    # Structured item progression for Edo daily-life listicles (…選 / ランキング):
    # - ランキング requires 第1位 countdown
    # - …選 accepts EITHER 第3位→第1位 (#221 28.9% full-watch) OR 一つ目は/1つ目は→三つ目は/3つ目は (@edotimetravelno2 1.3M/1.1M)
    title_str = (data.get("title") or "") + " " + l0_text
    if re.search(r"[2-9２-９]選|ランキング", title_str):
        body_chunks = []
        for sc in scenes:
            for k in ("headline", "value", "evidence", "label"):
                if isinstance(sc.get(k), str):
                    body_chunks.append(sc[k])
            for ln in sc.get("lines") or []:
                body_chunks.append(ln if isinstance(ln, str) else (ln.get("text") or ""))
        body_blob = " ".join(body_chunks)
        has_countdown = ("第1位" in body_blob or "第１位" in body_blob)
        has_edotime_123 = any(x in body_blob for x in ("一つ目", "1つ目", "１つ目")) and any(x in body_blob for x in ("二つ目", "2つ目", "２つ目"))
        if "ランキング" in title_str and not has_countdown:
            problems.append('"edo" ranking videos (…ランキング) must use countdown order reaching 第1位')
        elif not (has_countdown or has_edotime_123):
            problems.append('"edo" list videos (…選) must use structured progression (第3位→第1位 or 一つ目は→二つ目は→三つ目は)')

    last_lines = scenes[-1].get("lines") or []
    if last_lines:
        ln_last = last_lines[-1]
        last_txt = (ln_last if isinstance(ln_last, str) else (ln_last.get("text") or "")).strip()
        for bad_end in EDO_ABSTRACT_ENDINGS:
            if bad_end in last_txt:
                problems.append(f'final line: "edo" bans abstract textbook summary ending {bad_end!r} (end on a concrete historical artifact, surviving custom/word, museum replica, or site)')

    searches = data.get("searches") or []
    v3_edo = isinstance(data.get("date"), str) and data["date"] >= EDO_V3_FROM and not data.get("trial")
    if v3_edo:
        if len(scenes) < 6:
            problems.append(f'"edo" v3.0 requires >= 6 brisk scenes, got {len(scenes)}')
        pace_e = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_e = float(pace_e.get("speed", 1.14))
        if not (1.10 <= spd_e <= 1.28):
            problems.append(f'"edo" requires VOICEVOX pace.speed in 1.10..1.28 (recommended 1.13-1.16; got {spd_e})')
        v4_edo = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if v4_edo:
            lp_e = float(pace_e.get("line_pause", 0.24))
            sp_e = float(pace_e.get("scene_pause", 0.40))
            if spd_e > 1.18 or lp_e < 0.18 or sp_e < 0.28:
                problems.append(
                    f'"edo" v4.0 documentary emaki cadence lock requires unhurried pace '
                    f'(speed <= 1.18, line_pause >= 0.18, scene_pause >= 0.28; recommended 1.14 / 0.24 / 0.40, got {spd_e} / {lp_e} / {sp_e})'
                )
        edo_texts: list[str] = []
        edo_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            val_e = str(sc.get("value") or "").strip()
            if not v4_edo and (not val_e or len(val_e) > 15 or "｜" in val_e):
                problems.append(f'scene {s_i}: "edo" v3.0 requires concise 1-row top HUD "value" <= 15 chars without "｜" (got {val_e!r})')
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                edo_texts.append(t_val)
                edo_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "edo" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "edo" v3.0 requires punchy lines <= 46 chars (got {len(t_val)})')
                if v4_edo and t_val.lstrip("「『 ").startswith("ちなみに"):
                    problems.append(f'scene {s_i}, line {l_i}: "edo" v4.0 bans momentum-killing "ちなみに…" filler')
        min_e_lines = 14 if spd_e <= 1.18 else 15
        if len(edo_texts) < min_e_lines:
            problems.append(f'"edo" requires >= {min_e_lines} spoken lines, got {len(edo_texts)}')
        tot_ec = len("".join(edo_texts))
        tot_em = _count_say_moras("".join(edo_says))
        min_ec = 435 if spd_e <= 1.18 else 490
        min_em = 545 if spd_e <= 1.18 else 620
        if tot_ec < min_ec or tot_em < min_em:
            problems.append(
                f'"edo" 1-minute monetization lock requires >= {min_ec} spoken chars and >= {min_em} pure-kana "say" moras '
                f'(got {tot_ec} chars, {tot_em} moras)'
            )
        edo_blob = " ".join(edo_texts)
        if len(EDO_UNIT_RE.findall(edo_blob)) < 2:
            problems.append('"edo" v3.0 (@edotimetravelno2 viral script law) requires >= 2 concrete Edo money/quantity conversions (e.g. 4文, 100円, 1日5合, 200年, 3000人)')
        polite_endings_e = sum(
            1 for t in edo_texts
            if re.sub(r"[。！？!?」』）)\s]+$", "", re.sub(r"「[^」]*」", "", t)).endswith(("ます", "ました", "です", "でした", "ません", "でしょうか"))
        )
        v4_1_edo = isinstance(data.get("date"), str) and data["date"] >= EDO_V4_1_FROM and not data.get("trial")
        max_e_polite = 0.0 if v4_1_edo else (0.25 if v4_edo else 0.65)
        if edo_texts and polite_endings_e / len(edo_texts) > max_e_polite:
            problems.append(
                f'"edo" bans monotonous textbook "〜です/〜ます/〜ました" narration ({polite_endings_e}/{len(edo_texts)} lines > {int(max_e_polite*100)}%); '
                f'use 100% vivid documentary 常体 (〜だった / 〜ていた / 〜である / 〜のだ) like @edotimetravelno2'
            )
        if v4_1_edo:
            mh_e = (data.get("masthead") or "").strip()
            mh_rows_e = [r.strip() for r in mh_e.splitlines() if r.strip()]
            if len(mh_rows_e) != 2 or len(mh_rows_e[0]) > 16 or len(mh_rows_e[1]) > 18:
                problems.append(
                    f'"edo" v4.1 requires explicit 2-row "masthead" (row 1 <= 16 chars, row 2 <= 18 chars) for clean Emaki banner (got {mh_e!r})'
                )
            if tot_ec > 555 or tot_em > 680:
                problems.append(
                    f'"edo" v4.1 tight Emaki documentary ceiling allows <= 555 chars and <= 680 moras at 1.14x (got {tot_ec} chars, {tot_em} moras)'
                )
            full_edo_scope = (data.get("title") or "") + " " + edo_blob
            for mod_ov in EDO_MODERN_OVERLAP:
                if mod_ov in full_edo_scope:
                    problems.append(f'"edo" v4.1 bans post-1868 modern history topic {mod_ov!r} (belongs to Channel 1 "magazine" or Channel 6 "showa_cinema")')
            for m_mon in EDO_MON_CONV_RE.finditer(edo_blob):
                mon_n = int(m_mon.group(1))
                yen_n = int(m_mon.group(2).replace(",", ""))
                rate = yen_n / max(1, mon_n)
                if not (12.0 <= rate <= 45.0):
                    problems.append(
                        f'"edo" v4.1 currency conversion error: {mon_n}文 -> {yen_n}円 ({rate:.1f}円/文) violates Edo standard 1文≒20〜30円 (25円 benchmark)'
                    )
            if edo_texts and edo_texts[-1].rstrip().endswith(("？", "?", "か。", "か")):
                problems.append(
                    'final line: "edo" v4.1 must close voiceover on a resonant contrasting 常体 statement over bamboo flute (put interactive questions in caption.txt)'
                )
        if edo_texts:
            for bad_v3_end in EDO_V3_ABSTRACT_ENDINGS:
                if bad_v3_end in edo_texts[-1]:
                    problems.append(f'final line: "edo" v3.0 bans museum-plaque ending {bad_v3_end!r}')
        music_e = data.get("music")
        if not isinstance(music_e, dict) or not music_e.get("pick"):
            problems.append('"edo" v3.0 requires wagakki flute or historical suspense BGM ("music", e.g. owner-flute-1-long.mp3 or kagaku-scifi-tension.mp3)')
        else:
            mm_e = PICK.match(str(music_e.get("pick") or ""))
            if mm_e and int(mm_e[1]) <= len(searches):
                mq_e = str(searches[int(mm_e[1]) - 1]).lower()
                if "satie-" in mq_e or "fluffing-a-duck" in mq_e:
                    problems.append(f'"edo" v3.0 bans Western Satie/comedic duck BGM {mq_e!r}')
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"edo" at stage "render" requires at least 15 rapid visual cuts (~3.8s/cut, matching #221 28.9% full-watch pace), got {len(all_picks)}')

        zu_count = 0
        has_local_ai_img = False
        for p in all_picks:
            m = PICK.match(p.get("pick", "")) if isinstance(p, dict) else None
            if not m or int(m[1]) > len(searches):
                continue
            q = searches[int(m[1]) - 1].strip()
            if q.startswith("file:") and q.endswith(".mp4") and KIROKU_ZU_RE.search(q):
                zu_count += 1
            elif q.startswith("file:stories/media/") and q.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                has_local_ai_img = True
        if zu_count < 1:
            problems.append('"edo" at stage "render" requires at least 1 animated historical map or Edo daily-life/price diagram ("tools/kiroku_zu.py": chizu/kurashi/kazu/sunpou)')
        if extra_caption and has_local_ai_img and not ("イメージ画像" in extra_caption or "イメージ映像" in extra_caption):
            problems.append('caption: "edo" story uses custom illustration(s) in stories/media/ and must include "一部イメージ画像（または映像）を含みます" in caption.txt')
    elif extra_caption:
        if any(isinstance(q, str) and q.startswith("file:stories/media/") and q.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) for q in searches):
            if not ("イメージ画像" in extra_caption or "イメージ映像" in extra_caption):
                problems.append('caption: "edo" story uses custom illustration(s) in stories/media/ and must include "一部イメージ画像（または映像）を含みます" in caption.txt')
    return problems


def shoku_problems(data, extra_caption=""):
    """Channel 9 ('style': 'shoku') Japanese food & health quality gates (anti-0:02 drop-off, countdown retention & brand safety)."""
    if data.get("style") != "shoku":
        return []
    problems = []
    if (data.get("kicker") or "").strip() != "食と健康の裏知識":
        problems.append(f'"shoku" requires crimson seal "kicker": "食と健康の裏知識", got {data.get("kicker")!r}')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"shoku" must not set "fx.enhance": false (keep food & ingredient visuals crisp and appetizing)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Brand-name defamation guard across title, scenes, and caption
    text_chunks = [("title", data.get("title") or "")]
    if extra_caption:
        text_chunks.append(("caption", extra_caption))
    for sc_i, sc in enumerate(scenes, 1):
        for k in ("headline", "value", "evidence", "label"):
            if isinstance(sc.get(k), str):
                text_chunks.append((f"scene {sc_i} {k}", sc[k]))
        for ln_i, ln in enumerate(sc.get("lines") or [], 1):
            t = ln if isinstance(ln, str) else (ln.get("text") or "")
            text_chunks.append((f"scene {sc_i}, line {ln_i}", t))
    v4_1_shoku = isinstance(data.get("date"), str) and data["date"] >= SHOKU_V4_1_FROM and not data.get("trial")
    for where, txt in text_chunks:
        for brand in SHOKU_BRAND_TABOO:
            if brand in txt:
                prefix = "caption: " if where == "caption" else f"{where}: "
                problems.append(f'{prefix}"shoku" bans specific trademark/brand name {brand!r} (use generic food categories only, e.g. コーヒーフレッシュ / フルーツグラノーラ / 飲むヨーグルト)')
        if v4_1_shoku:
            for h_brand in SHOKU_HIDDEN_KITCHEN_BRANDS:
                if h_brand in txt:
                    prefix = "caption: " if where == "caption" else f"{where}: "
                    problems.append(
                        f'{prefix}"shoku" v4.1 bans hidden kitchen trademark {h_brand!r} '
                        f'(use NHK generic terms: 保存容器 / 保存袋 / 食品用ラップ / カレールウ)'
                    )

    # 2. Scene 1 (0.0s): "quote": true, <= 46 chars, direct shock ingredient (ban 3s slow preamble)
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "shoku" requires "quote": true on the 0.0s hook line so Frame 0 displays the warning hook')
        for filler in KAGAKU_FILLER_HOOKS + SHOKU_SLOW_PREAMBLES:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "shoku" bans slow 3s preamble {filler!r} (hit the shock ingredient/risk immediately)')
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "shoku" hook line is {len(l0_text)} chars (must be <= 46 chars so countdown starts by ~4.5s)')

    # 3. Structured progression for listicles (…選 / ランキング): v3.0 allows causal 1つ目..Nつ目 on …選 while keeping countdown on ランキング/TOP/ワースト
    v3_shoku = isinstance(data.get("date"), str) and data["date"] >= SHOKU_V3_FROM and not data.get("trial")
    title_str = (data.get("title") or "") + " " + l0_text
    if re.search(r"[2-9２-９]選|ランキング|ワースト|TOP", title_str, re.I):
        body_blob = " ".join(txt for where, txt in text_chunks if where not in ("title", "caption"))
        has_cd = ("第1位" in body_blob or "第１位" in body_blob)
        has_fwd = any(x in body_blob for x in ("1つ目", "１つ目", "一つ目", "①")) and any(x in body_blob for x in ("2つ目", "２つ目", "二つ目", "②"))
        must_cd = (not v3_shoku) or bool(re.search(r"ランキング|ワースト|TOP", title_str, re.I))
        if must_cd and not has_cd:
            problems.append('"shoku" ranking/worst videos must use countdown order (第4位/第3位 → 第1位)')
        elif not (has_cd or has_fwd):
            problems.append('"shoku" list videos (…選) must use structured progression (第3位→第1位 or 1つ目→3つ目)')

    # 4. Ban melancholic funeral Satie piano & catch broken "url:...mp4" searches + v3.0 viral scriptwriting gates
    searches = data.get("searches") or []
    for s_idx, q in enumerate(searches, 1):
        if isinstance(q, str) and q.strip().startswith("url:") and q.strip().lower().endswith(".mp4"):
            problems.append(f'searches[{s_idx}]: video URL must use "video:" prefix instead of "url:" ({q!r})')
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"shoku" bans melancholic war/funeral Satie piano BGM on food & health videos')

    if v3_shoku:
        if len(l0_text) > 44:
            problems.append(f'scene 1, line 1: "shoku" v3.0 hook must be <= 44 chars for 1-breath 0.0s impact (got {len(l0_text)})')
        if l0_text and not (NATURAL_VIRAL_HOOK_RE.search(l0_text) or any(hm in l0_text for hm in SHOKU_HOOK_SHOCK_MARKERS)):
            problems.append('scene 1, line 1: "shoku" v3.0 hook must open directly with a concrete food contrast, number, label fact, quote, or myth-reversal (no bland preamble)')
        if len(scenes) < 6:
            problems.append(f'"shoku" v3.0 requires >= 6 brisk scenes, got {len(scenes)}')
        v4_shoku = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if not v4_shoku and sum(1 for sc in scenes if str(sc.get("evidence") or "").strip()) < 2:
            problems.append('"shoku" v3.0 requires >= 2 scenes carrying bottom 【原材料チェック】 "evidence" tags')
        pace_sh = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_sh = float(pace_sh.get("speed", 1.15))
        if not (1.10 <= spd_sh <= 1.28):
            problems.append(f'"shoku" requires VOICEVOX pace.speed in 1.10..1.28 (recommended 1.14-1.17; got {spd_sh})')
        if v4_shoku:
            lp_sh = float(pace_sh.get("line_pause", 0.22))
            sp_sh = float(pace_sh.get("scene_pause", 0.36))
            if spd_sh > 1.19 or lp_sh < 0.16 or sp_sh < 0.26:
                problems.append(
                    f'"shoku" v4.0 clear 40-75+ health cadence lock requires natural pauses '
                    f'(speed <= 1.19, line_pause >= 0.16, scene_pause >= 0.26; recommended 1.15 / 0.22 / 0.36, got {spd_sh} / {lp_sh} / {sp_sh})'
                )
        sh_spoken: list[str] = []
        sh_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            val_sh = str(sc.get("value") or "").strip()
            if not v4_shoku and (not val_sh or len(val_sh) > 15 or "｜" in val_sh):
                problems.append(f'scene {s_i}: "shoku" v3.0 requires concise 1-row top HUD "value" <= 15 chars without "｜" (got {val_sh!r})')
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                sh_spoken.append(t_val)
                sh_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "shoku" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "shoku" v3.0 requires punchy lines <= 46 chars (got {len(t_val)})')
                for pr_s in SHOKU_PREACHY_ENDINGS:
                    if pr_s in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "shoku" v3.0 bans Home-Ec brochure cliché {pr_s!r}')
                if v4_shoku and t_val.lstrip("「『 ").startswith("ちなみに"):
                    problems.append(f'scene {s_i}, line {l_i}: "shoku" v4.0 bans momentum-killing "ちなみに…" filler')
        min_sh_lines = 14 if spd_sh <= 1.19 else 15
        if len(sh_spoken) < min_sh_lines:
            problems.append(f'"shoku" requires >= {min_sh_lines} spoken lines, got {len(sh_spoken)}')
        tot_shc = len("".join(sh_spoken))
        tot_shm = _count_say_moras("".join(sh_says))
        min_shc = 440 if spd_sh <= 1.19 else 490
        min_shm = 550 if spd_sh <= 1.19 else 620
        if tot_shc < min_shc or tot_shm < min_shm:
            problems.append(
                f'"shoku" 1-minute monetization lock requires >= {min_shc} spoken chars and >= {min_shm} pure-kana "say" moras '
                f'(got {tot_shc} chars, {tot_shm} moras)'
            )
        sh_blob = " ".join(sh_spoken)
        if len(SHOKU_METRIC_RE.findall(sh_blob)) < 2:
            problems.append('"shoku" v3.0 requires >= 2 concrete nutritional/cohort numbers (e.g. 11万人, 4割減, 0%, 角砂糖7個, 30g)')
        if not any(lm in sh_blob for lm in SHOKU_LABEL_MARKERS):
            problems.append('"shoku" v3.0 requires concrete back-label / physiological mechanism anchors (原材料 / 裏面 / 添加物 / スラッシュ / 血糖値 / 肝臓)')
        if sum(1 for t in sh_spoken if "てください" in t or "ましょう" in t) >= 3:
            problems.append('"shoku" v3.0 bans Home-Ec cooking-class lecture tone (>= 3 〜てください / 〜ましょう imperatives; expose mechanisms & back-label facts instead)')
        if v4_1_shoku:
            mh_sh = (data.get("masthead") or "").strip()
            mh_rows_sh = [r.strip() for r in mh_sh.splitlines() if r.strip()]
            if len(mh_rows_sh) != 2 or len(mh_rows_sh[0]) > 16 or len(mh_rows_sh[1]) > 16:
                problems.append(
                    f'"shoku" v4.1 requires explicit 2-row "masthead" (each row <= 16 chars) so 0.0s banner stays inside x < 892 (got {mh_sh!r})'
                )
            if tot_shc > 555 or tot_shm > 685:
                problems.append(
                    f'"shoku" v4.1 tight 40-75+ retention ceiling allows <= 555 chars and <= 685 moras at 1.15x (got {tot_shc} chars, {tot_shm} moras)'
                )
            short_brakes = sum(1 for t in sh_spoken if len(t) <= 25)
            if short_brakes < 3:
                problems.append(
                    f'"shoku" v4.1 rhythm lock requires >= 3 short <=25-char brake/体言止め lines to break monotonous narration (got {short_brakes})'
                )
            for s_idx, t_line in enumerate(sh_spoken, 1):
                for t_imp in SHOKU_TEACHER_IMPERATIVES:
                    if t_imp in t_line:
                        problems.append(
                            f'line {s_idx}: "shoku" v4.1 bans preachy Home-Ec teacher imperative {t_imp!r} (pull viewer to check their own fridge/kitchen tonight instead)'
                        )
            full_sh_scope = (data.get("title") or "") + " " + sh_blob
            for jt_ov in SHOKU_JINTAI_OVERLAP:
                if jt_ov in full_sh_scope:
                    problems.append(f'"shoku" v4.1 bans non-food anatomy topic {jt_ov!r} (belongs to Channel 3 "jintai")')
            tail_sh = " ".join(sh_spoken[-2:])
            if not any(km in tail_sh for km in SHOKU_KITCHEN_CHECK_MARKERS):
                problems.append(
                    '"shoku" v4.1 must close in the final 2 lines with a concrete tonight kitchen/fridge/back-label check '
                    '(冷蔵庫 / キッチン / 台所 / 裏面 / 鍋 / 保存容器 / 確かめ / チェック)'
                )

    # 5. Render-stage 0.0s moving food B-roll + >=15 cuts + >=45% moving video share
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"shoku" at stage "render" requires at least 15 rapid visual cuts (~3.8s/cut), got {len(all_picks)}')

        def is_vid_pick(pick_obj):
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return False
            q = searches[int(m[1]) - 1].strip()
            return q.startswith("video:") or (q.startswith("file:") and q.lower().endswith(".mp4"))

        if all_picks and not is_vid_pick(all_picks[0]):
            problems.append('scene 1, picture 1: "shoku" requires a moving .mp4 food B-roll clip at 0.0s (static photo hook banned)')
        vid_count = sum(1 for p in all_picks if is_vid_pick(p))
        if all_picks and vid_count / len(all_picks) < 0.45:
            problems.append(f'"shoku" at stage "render" requires >= 45% moving .mp4 food B-roll clips, got {vid_count}/{len(all_picks)}')
    return problems


def chiri_problems(data, extra_caption=""):
    """Channel 14 ('style': 'chiri') high-impact 0.0s map hook, polygon integrity & anti-22s pacing gates (from 16/12/2026)."""
    if data.get("style") != "chiri":
        return []
    problems = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    masthead = (data.get("masthead") or "").strip()
    if not masthead or len(masthead.replace("\n", "")) > 32:
        problems.append('"chiri" requires a crisp 2-row "masthead" (1–32 non-newline characters) for the 76px top TV headline')
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).strip()
        for filler in CHIRI_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "chiri" bans slow filler hook {filler!r} (hit the number/paradox in the first 2.5s)')
    if not data.get("trial") and len(scenes) < 7:
        problems.append(f'"chiri" requires at least 7 rapid scenes (~5–8s/scene) to prevent 22s drop-off, got {len(scenes)}')
    if isinstance(data.get("date"), str) and data["date"] >= "2026-12-31" and not data.get("trial"):
        for si_c, sc_c in enumerate(scenes, 1):
            if picks_of(sc_c):
                problems.append(
                    f'scene {si_c}: "chiri" (@nekosukizugi mode from 2026-12-31) forbids rectangular Wikipedia "photo" popups over the map; '
                    f'use "glass_cards", 3D polygon "drag"/splits, and routes directly on the satellite canvas'
                )

    v3_chiri = isinstance(data.get("date"), str) and data["date"] >= CHIRI_V3_FROM and not data.get("trial")
    v4_chiri = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
    v4_1_chiri = isinstance(data.get("date"), str) and data["date"] >= CHIRI_V4_1_FROM and not data.get("trial")
    if v4_1_chiri:
        mh_rows_ch = [r.strip() for r in masthead.splitlines() if r.strip()]
        if len(mh_rows_ch) != 2 or max(len(r) for r in mh_rows_ch) > 17:
            problems.append(
                f'"chiri" v4.1 requires an explicit 2-row "masthead" (each row <= 17 chars) so both 60px rows fit inside x < 908 (got {masthead!r})'
            )
        fx_ch = data.get("fx") if isinstance(data.get("fx"), dict) else {}
        if fx_ch.get("depth") is True:
            problems.append('"chiri" v4.1 forbids "fx.depth": true (3D depth parallax warps flat map borders and cross_section diagrams)')
    if v3_chiri:
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "chiri" v3.0 hook must be <= 46 chars (got {len(l0_text)})')
        if l0_text and not (NATURAL_VIRAL_HOOK_RE.search(l0_text) or CHIRI_HOOK_SHOCK_RE.search(l0_text)):
            problems.append('scene 1, line 1: "chiri" v3.0 hook must open with a concrete geographic number, contrast, or map paradox')
        pace_ch = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_ch = float(pace_ch.get("speed", 1.15 if v4_chiri else 1.18))
        lp_ch = float(pace_ch.get("line_pause", 0.20 if v4_chiri else 0.05))
        sp_ch = float(pace_ch.get("scene_pause", 0.34 if v4_chiri else 0.11))
        if v4_chiri:
            if not (1.11 <= spd_ch <= 1.19):
                problems.append(f'"chiri" v4.0 map-explainer cadence requires VOICEVOX pace.speed in 1.11..1.19 (recommended 1.15; got {spd_ch:g})')
            if not (0.16 <= lp_ch <= 0.34) or not (0.26 <= sp_ch <= 0.48):
                problems.append(
                    f'"chiri" v4.0 map-explainer cadence requires natural pauses (line_pause in 0.16..0.34, scene_pause in 0.26..0.48; '
                    f'recommended 0.20 / 0.34, got {lp_ch:g}/{sp_ch:g})'
                )
        elif not (1.18 <= spd_ch <= 1.28):
            problems.append(f'"chiri" v3.0 requires brisk VOICEVOX pace.speed in 1.18..1.28 (got {spd_ch:g})')
        searches_ch = data.get("searches") or []
        music_ch = data.get("music")
        if isinstance(music_ch, dict) and isinstance(music_ch.get("pick"), str):
            m_ch = PICK.match(music_ch["pick"])
            if m_ch and int(m_ch[1]) <= len(searches_ch):
                mq_ch = str(searches_ch[int(m_ch[1]) - 1]).lower()
                if "bach-prelude" in mq_ch or "satie-" in mq_ch or "fluffing-a-duck" in mq_ch:
                    problems.append('"chiri" v3.0 bans sleepy classical Bach/Satie or comedic BGM on high-impact map videos (use chiri-pulse-discovery.mp3 or kagaku-scifi-tension.mp3)')
        ch_spoken: list[str] = []
        ch_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            ms_v3 = sc.get("map")
            if isinstance(ms_v3, dict) and "cross_section" in ms_v3:
                cs = ms_v3["cross_section"]
                if not isinstance(cs, dict) or not isinstance(cs.get("points"), list) or len(cs["points"]) < 2:
                    problems.append(f'scene {s_i}: map "cross_section" requires a dict with >= 2 [x, elevation_m] points')
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                ch_spoken.append(t_val)
                ch_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "chiri" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "chiri" v3.0 requires punchy lines <= 46 chars so subtitles stay >= 52px (got {len(t_val)})')
                for pe in CHIRI_POETIC_ENDINGS:
                    if pe in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "chiri" v3.0 bans AI lyrical/essay cliché {pe!r}')
        ch_blob = " ".join([str(data.get("title") or ""), *ch_spoken])
        ch_scope_now = str((data.get("chiri") if isinstance(data.get("chiri"), dict) else {}).get("scope") or "").strip().lower()
        v5_chiri = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V5_FROM and not data.get("trial")
        if ch_scope_now != "world" and not v5_chiri:
            for enc_bad in CHIRI_NARROW_ENCLAVE_BANNED:
                if enc_bad in ch_blob:
                    problems.append(f'"chiri" v3.0 bans narrow already-covered micro-enclave topic {enc_bad!r} (focus on 47都道府県 / 海峡・空港パラドックス / 広域県境)')
        min_ch_lines = 14 if (v4_chiri and spd_ch <= 1.19) else 15
        if len(ch_spoken) < min_ch_lines:
            problems.append(f'"chiri" requires >= {min_ch_lines} crisp spoken lines, got {len(ch_spoken)}')
        tot_chc = len("".join(ch_spoken))
        tot_chm = _count_say_moras("".join(ch_says))
        min_chc = 440 if (v4_chiri and spd_ch <= 1.19) else 490
        min_chm = 550 if (v4_chiri and spd_ch <= 1.19) else 620
        if tot_chc < min_chc or tot_chm < min_chm:
            problems.append(
                f'"chiri" 1-minute monetization lock requires >= {min_chc} spoken chars and >= {min_chm} pure-kana "say" moras '
                f'(got {tot_chc} chars, {tot_chm} moras)'
            )
        if len(CHIRI_METRIC_RE.findall(" ".join(ch_spoken))) < 3:
            problems.append('"chiri" v3.0 requires >= 3 concrete geographic/infrastructure numbers (e.g. 14キロ, 水深460メートル, 47都道府県, 40キロ)')
        if extra_caption:
            v5_1_ch = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V5_1_FROM and not data.get("trial")
            if v5_1_ch and ch_scope_now == "world":
                if "あなたの県" in extra_caption:
                    problems.append(
                        'caption: Channel 11 world-map ("scope": "world") forbids domestic copy-paste phrase "あなたの県" '
                        '(ask a world/country/map question instead, e.g. どの国が一番意外でしたか？)'
                    )
                if not any(wc in extra_caption for wc in ("？", "?", "コメント", "教え", "どの国", "どれ", "知って")):
                    problems.append('caption: Channel 11 world-map caption.txt must ask a world/country comment question')
            elif not any(hc in extra_caption for hc in CHIRI_HOMETOWN_CTA):
                problems.append('caption: "chiri" v3.0 caption.txt must ask a hometown/prefecture comment question (e.g. あなたの県では…？ / どちら派ですか？)')
        if isinstance(data.get("date"), str) and data["date"] >= CINEMA_V5_1_FROM and not data.get("trial"):
            if len(scenes) < 9:
                problems.append(f'"chiri" v5.1 rapid map-beat lock requires >= 9 scenes (~5-6s/scene, 10-14 recommended; got {len(scenes)})')
            m0_v51 = scenes[0].get("map") if isinstance(scenes[0].get("map"), dict) else {}
            for l_i, ly in enumerate(m0_v51.get("layers") or (), 1):
                dg = ly.get("drag") if isinstance(ly, dict) else None
                if isinstance(dg, dict) and not dg.get("locked"):
                    sp_dg = dg.get("span")
                    if isinstance(sp_dg, list) and len(sp_dg) == 2 and float(sp_dg[0]) > 0.05:
                        problems.append(
                            f'scene 1, layer {l_i}: "chiri" v5.1 Frame-0 Motion lock requires opening drag.span[0] <= 0.05 '
                            f'(zero 1.3s static map freeze; got {sp_dg[0]})'
                        )
        if v4_1_chiri:
            if tot_chc > 530 or tot_chm > 670:
                problems.append(
                    f'"chiri" v4.1 geographic-number mora ceiling allows <= 530 chars and <= 670 moras at 1.15x (got {tot_chc} chars, {tot_chm} moras)'
                )
            short_ch_brakes = sum(1 for t in ch_spoken if len(t) <= 25)
            if short_ch_brakes < 2:
                problems.append(
                    f'"chiri" v4.1 map-switch rhythm lock requires >= 2 short <= 25-char pivot/brake lines so viewers can read the map/cross_section (got {short_ch_brakes})'
                )
            for ov_ch in CHIRI_OFF_CHANNEL_OVERLAP:
                if ov_ch in ch_blob:
                    problems.append(f'"chiri" v4.1 bans off-channel astrophysics/vehicle topic {ov_ch!r} (belongs to Channel 2 "kagaku" or Channel 11 "tabi")')
            for s_i, sc in enumerate(scenes, 1):
                ms_chk = sc.get("map")
                if isinstance(ms_chk, dict):
                    map_json_str = json.dumps(ms_chk, ensure_ascii=False)
                    if CHIRI_EMOJI_TOFU_RE.search(map_json_str):
                        problems.append(f'scene {s_i}: "chiri" v4.1 forbids raw emoji symbols in map/cross_section labels (renders as tofu box in CJK fonts)')
                for l_i, ln in enumerate(sc.get("lines") or [], 1):
                    t_v = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                    s_v = "" if isinstance(ln, str) else str(ln.get("say") or "")
                    for term_ch, valid_rds in CHIRI_NHK_READINGS.items():
                        if term_ch in t_v and s_v and not any(rd in s_v for rd in valid_rds):
                            problems.append(
                                f'scene {s_i}, line {l_i}: "chiri" v4.1 NHK geographic reading for {term_ch!r} must use {valid_rds[0]!r} in "say"'
                            )
            if ch_scope_now != "world" and ch_spoken and any(ex_c in ch_spoken[-1] for ex_c in ("あなたの県の海", "あなたの県の海峡")):
                problems.append('final line: "chiri" v4.1 hometown prompt must include Japan\'s 8 landlocked prefectures (海なし県), avoiding coastal-only phrasing')

    chiri_spec = data.get("chiri")
    if data.get("stage") in ("find", "render") or isinstance(chiri_spec, dict):
        if not isinstance(chiri_spec, dict) or not isinstance(chiri_spec.get("canvases"), dict) or not chiri_spec["canvases"]:
            problems.append('"chiri" requires non-empty "chiri.canvases" map bounding boxes before find/render')
            canvases = set()
        else:
            canvases = set(chiri_spec["canvases"].keys())
        polys = set((chiri_spec.get("polygons") or {}).keys()) if isinstance(chiri_spec, dict) and isinstance(chiri_spec.get("polygons"), dict) else set()
        if not polys:
            problems.append('"chiri" requires non-empty "chiri.polygons" colored zones before find/render')

        m0 = scenes[0].get("map")
        if not isinstance(m0, dict) or not (m0.get("layers") or ()):
            problems.append('scene 1: "chiri" requires "map" with colored "layers" at 0.0s (gray/uncolored opening banned)')
        elif not (
            m0.get("impact")
            or m0.get("marks")
            or m0.get("arrows")
            or m0.get("glass_cards")
            or any(isinstance(ly, dict) and ly.get("drag") for ly in (m0.get("layers") or ()))
        ):
            problems.append('scene 1: "chiri" requires a 0.0s focal hook on the opening map ("impact", "marks", "arrows", "drag", or "glass_cards")')

        for p0 in picks_of(scenes[0]):
            if isinstance(p0, dict) and p0.get("line") == 0:
                problems.append('scene 1: "chiri" forbids "photo" with "line": 0 (0.0s–3.5s must show the colored map hook)')

        map_count = 0
        for idx, sc in enumerate(scenes, 1):
            ms = sc.get("map")
            if not isinstance(ms, dict):
                continue
            map_count += 1
            cname = ms.get("canvas")
            if cname and canvases and cname not in canvases:
                problems.append(f'scene {idx}: map "canvas" {cname!r} not found in chiri.canvases ({sorted(canvases)})')
            for layer in ms.get("layers") or ():
                pname = layer.get("poly") if isinstance(layer, dict) else None
                if pname and polys and pname not in polys:
                    problems.append(f'scene {idx}: map layer "poly" {pname!r} not found in chiri.polygons ({sorted(polys)})')
            for list_key in ("glass_cards", "map_labels"):
                for item_i, item in enumerate(ms.get(list_key) or (), 1):
                    if not isinstance(item, dict):
                        continue
                    from . import chiri as _chiri_mod
                    f_val = item.get("flag")
                    if isinstance(f_val, str) and f_val.strip() and f_val.strip().lower() not in ("none", "off", "false", "no"):
                        for part in re.split(r"[,/|+\s]+", f_val.strip()):
                            if part and not _chiri_mod.normalize_flag_code(part):
                                problems.append(f'scene {idx}, {list_key}[{item_i}]: unknown national flag code {part!r}')
                    for seq_key in ("flags", "line_flags"):
                        if seq_key in item:
                            seq = item[seq_key]
                            if not isinstance(seq, list):
                                problems.append(f'scene {idx}, {list_key}[{item_i}]: "{seq_key}" must be a list of ISO flag codes')
                            else:
                                for code_raw in seq:
                                    if code_raw and not _chiri_mod.normalize_flag_code(code_raw):
                                        problems.append(f'scene {idx}, {list_key}[{item_i}]: unknown national flag code {code_raw!r} in "{seq_key}"')
        if scenes and map_count / len(scenes) < 0.60:
            problems.append(f'"chiri" requires >= 60% of scenes to carry live "map" views, got {map_count}/{len(scenes)}')
    return problems


def misuteri_problems(data, extra_caption=""):
    """Channel 10 ('style': 'misuteri', from 31/12/2026) @yofukashi_misuteri dark historical-mystery quality gates."""
    if data.get("style") != "misuteri":
        return []
    problems = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems
    fx_m = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx_m.get("depth") is True:
        problems.append('"misuteri" forbids "fx.depth": true (uses single-pass float32 cv2.warpAffine Ken Burns without 2-layer tearing)')

    sc0_rev = scenes[0].get("misuteri") if isinstance(scenes[0].get("misuteri"), dict) else {}
    if not (sc0_rev.get("title") or (data.get("masthead") or "").strip()):
        problems.append('scene 1: "misuteri" requires a center key-term reveal ("misuteri.title" with Furigana "ruby", or "masthead")')

    pace_m = data.get("pace") if isinstance(data.get("pace"), dict) else {}
    spd_m = float(pace_m.get("speed", 1.12))
    lp_m = float(pace_m.get("line_pause", 0.24))
    sp_m = float(pace_m.get("scene_pause", 0.32))
    if not (1.06 <= spd_m <= 1.20):
        problems.append(f'"misuteri" eerie authoritative cadence requires VOICEVOX pace.speed in 1.06..1.20 (recommended 1.12; got {spd_m:g})')
    if not (0.16 <= lp_m <= 0.40) or not (0.20 <= sp_m <= 0.48):
        problems.append(f'"misuteri" requires composed pauses (line_pause in 0.16..0.40, scene_pause in 0.20..0.48; got {lp_m:g}/{sp_m:g})')

    searches = data.get("searches") or []
    music = data.get("music")
    if not isinstance(music, dict) or not music.get("pick"):
        problems.append('"misuteri" requires eerie Shinto flute or dark tension BGM ("music", e.g. owner-flute-1-long.mp3 or kagaku-scifi-tension.mp3)')
    else:
        mm = PICK.match(str(music.get("pick") or ""))
        if mm and int(mm[1]) <= len(searches):
            mq = str(searches[int(mm[1]) - 1]).lower()
            if "fluffing-a-duck" in mq or "satie-" in mq or "bach-prelude" in mq:
                problems.append('"misuteri" bans comedic/Satie/Bach BGM (use owner-flute-1-long.mp3 or kagaku-scifi-tension.mp3)')

    spoken_lines: list[str] = []
    say_lines: list[str] = []
    for s_i, sc in enumerate(scenes, 1):
        for l_i, ln in enumerate(sc.get("lines") or [], 1):
            t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
            s_val = "" if isinstance(ln, str) else str(ln.get("say") or "").strip()
            spoken_lines.append(t_val)
            say_lines.append(s_val)
            if not s_val or PURE_SAY_BAD_CHAR_RE.search(s_val):
                problems.append(f'scene {s_i}, line {l_i}: "misuteri" requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters)')
            if len(t_val) > 46:
                problems.append(f'scene {s_i}, line {l_i}: "misuteri" requires crisp lines <= 46 chars (got {len(t_val)})')
    if spoken_lines:
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in spoken_lines[0]:
                problems.append(f'scene 1, line 1: "misuteri" bans slow preamble {filler!r} (hit the taboo artifact/place hook at 0.0s)')
        if isinstance(data.get("date"), str) and data["date"] >= CINEMA_V5_FROM and not data.get("trial"):
            subj_raw = str(sc0_rev.get("title") or "").strip()
            subj_clean = re.sub(r"[「」『』【】\s・―—-]+", "", subj_raw)
            if len(subj_clean) >= 2:
                pos_subj = spoken_lines[0].find(subj_clean)
                if pos_subj < 0:
                    core_toks = [t for t in re.findall(r"[一-龥ァ-ヴー]{2,}", subj_clean) if len(t) >= 2]
                    positions = [spoken_lines[0].find(t) for t in core_toks if spoken_lines[0].find(t) >= 0]
                    pos_subj = min(positions) if positions else -1
                if pos_subj < 0 or pos_subj > 24:
                    problems.append(
                        f'scene 1, line 1: "misuteri" Cinema v5.0 Subject-First Hook requires naming the forbidden site/artifact '
                        f'{subj_raw!r} upfront within the first 24 chars (0.0–1.8s), never buried after a long relative clause'
                    )

    if not data.get("trial"):
        if len(scenes) < 6:
            problems.append(f'"misuteri" requires >= 6 dark-cinema scenes on full 60s stories, got {len(scenes)}')
        tot_c = len("".join(spoken_lines))
        tot_m = _count_say_moras("".join(say_lines))
        if tot_c < 430 or tot_m < 540:
            problems.append(f'"misuteri" 1-minute monetization lock requires >= 430 spoken chars and >= 540 moras (got {tot_c} chars, {tot_m} moras)')
        if data.get("stage") == "render":
            all_picks = [p for sc in scenes for p in picks_of(sc)]
            if len(all_picks) < 14:
                problems.append(f'"misuteri" at stage "render" requires >= 14 dark-cinema 9:16 cuts, got {len(all_picks)}')
    return problems


def jinja_problems(data, extra_caption=""):
    """Channel 10 ('style': 'jinja') Shinto shrine, forbidden sacred places (禁足地) & Japanese etiquette quality gates."""
    if data.get("style") != "jinja":
        return []
    problems = []
    kicker = (data.get("kicker") or "").strip()
    if kicker not in JINJA_SEALS:
        problems.append(f'"jinja" requires Shinto crimson seal "kicker" in {sorted(JINJA_SEALS)!r} (e.g. "神社の作法"), got {data.get("kicker")!r}')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"jinja" must not set "fx.enhance": false (keep vermilion torii, shrine architecture, and omamori crisp 4K)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Scene 1 (0.0s): "quote": true, <= 46 chars, direct taboo shock (ban slow 2.5s preamble)
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "jinja" requires "quote": true on the 0.0s hook line so Frame 0 displays the taboo hook')
        for filler in KAGAKU_FILLER_HOOKS + JINJA_SLOW_PREAMBLES:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "jinja" bans slow 2.5s preamble {filler!r} (hit the taboo action/etiquette shock immediately)')
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "jinja" hook line is {len(l0_text)} chars (must be <= 46 chars so countdown starts by ~4.5s)')

    # 2. NHK Shinto pronunciation gate & text accrual for countdown check
    body_parts = []
    for sc_i, sc in enumerate(scenes, 1):
        for k in ("headline", "value", "evidence", "label"):
            if isinstance(sc.get(k), str):
                body_parts.append(sc[k])
        for ln_i, ln in enumerate(sc.get("lines") or [], 1):
            t_str = ln if isinstance(ln, str) else (ln.get("text") or "")
            s_str = ln.get("say") if isinstance(ln, dict) and isinstance(ln.get("say"), str) else ""
            body_parts.append(t_str)
            for term, valid_readings in JINJA_NHK_READINGS.items():
                if term in t_str:
                    if not s_str or not any(r in s_str for r in valid_readings):
                        problems.append(f'scene {sc_i}, line {ln_i}: "jinja" requires NHK Shinto reading {" / ".join(valid_readings)!r} '
                                        f'in "say" whenever {term!r} appears in spoken text')

    # 3. Structured progression for listicles (…選 / ランキング): v3.0 allows causal/chronological 1つ目..Nつ目 on …選
    v3_jinja = isinstance(data.get("date"), str) and data["date"] >= JINJA_V3_FROM and not data.get("trial")
    title_str = (data.get("title") or "") + " " + l0_text
    if re.search(r"[2-9２-９]選|ランキング|ワースト|TOP", title_str, re.I):
        body_blob = " ".join(body_parts)
        has_cd = ("第1位" in body_blob or "第１位" in body_blob)
        has_fwd = any(x in body_blob for x in ("1つ目", "１つ目", "一つ目", "①")) and any(x in body_blob for x in ("2つ目", "２つ目", "二つ目", "②"))
        must_cd = (not v3_jinja) or bool(re.search(r"ランキング|ワースト|TOP", title_str, re.I))
        if must_cd and not has_cd:
            problems.append('"jinja" ranking videos must use countdown order (第4位/第3位 → 第1位)')
        elif not (has_cd or has_fwd):
            problems.append('"jinja" list videos (…選) must use structured progression (第3位→第1位 or 1つ目→3つ目)')

    # 4. Ban funeral Satie piano (use traditional Japanese flute BGM) & catch broken "url:...mp4" searches + v3.0 gates
    searches = data.get("searches") or []
    for s_idx, q in enumerate(searches, 1):
        if isinstance(q, str) and q.strip().startswith("url:") and q.strip().lower().endswith(".mp4"):
            problems.append(f'searches[{s_idx}]: video URL must use "video:" prefix instead of "url:" ({q!r})')
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq or "fluffing-a-duck" in mq:
                problems.append('"jinja" bans Western Satie / comedic duck BGM on Shinto & sacred-site videos (use owner-flute-1-long.mp3 or kagaku-scifi-tension.mp3)')

    if v3_jinja:
        if len(l0_text) > 44:
            problems.append(f'scene 1, line 1: "jinja" v3.0 hook must be <= 44 chars (got {len(l0_text)})')
        if l0_text and not (NATURAL_VIRAL_HOOK_RE.search(l0_text) or any(jm in l0_text for jm in JINJA_HOOK_SHOCK_MARKERS)):
            problems.append('scene 1, line 1: "jinja" v3.0 hook must open directly with a sacred mystery, number, forbidden-zone contrast, or quote (no slow preamble)')
        if len(scenes) < 6:
            problems.append(f'"jinja" v3.0 requires >= 6 brisk scenes, got {len(scenes)}')
        v4_jinja = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if not v4_jinja and sum(1 for sc in scenes if str(sc.get("evidence") or "").strip()) < 2:
            problems.append('"jinja" v3.0 requires >= 2 scenes carrying bottom 【正しい作法】 "evidence" tags')
        pace_ji = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_ji = float(pace_ji.get("speed", 1.13))
        if not (1.08 <= spd_ji <= 1.28):
            problems.append(f'"jinja" requires VOICEVOX pace.speed in 1.08..1.28 (recommended 1.12-1.15; got {spd_ji})')
        if v4_jinja:
            lp_ji = float(pace_ji.get("line_pause", 0.25))
            sp_ji = float(pace_ji.get("scene_pause", 0.42))
            if spd_ji > 1.17 or lp_ji < 0.18 or sp_ji < 0.30:
                problems.append(
                    f'"jinja" v4.0 reverent sacred cadence lock requires solemn pauses '
                    f'(speed <= 1.17, line_pause >= 0.18, scene_pause >= 0.30; recommended 1.13 / 0.25 / 0.42, got {spd_ji} / {lp_ji} / {sp_ji})'
                )
        if not isinstance(music, dict) or not music.get("pick"):
            problems.append('"jinja" v3.0 requires flute or sacred suspense BGM ("music", e.g. owner-flute-1-long.mp3 or kagaku-scifi-tension.mp3)')
        ji_spoken: list[str] = []
        ji_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            val_ji = str(sc.get("value") or "").strip()
            if not v4_jinja and (not val_ji or len(val_ji) > 15 or "｜" in val_ji):
                problems.append(f'scene {s_i}: "jinja" v3.0 requires concise 1-row top HUD "value" <= 15 chars without "｜" (got {val_ji!r})')
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                ji_spoken.append(t_val)
                ji_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "jinja" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "jinja" v3.0 requires punchy lines <= 46 chars (got {len(t_val)})')
                for pr_j in JINJA_PREACHY_ENDINGS:
                    if pr_j in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "jinja" v3.0 bans seasonal greeting-card cliché {pr_j!r}')
                if v4_jinja and t_val.lstrip("「『 ").startswith("ちなみに"):
                    problems.append(f'scene {s_i}, line {l_i}: "jinja" v4.0 bans momentum-killing "ちなみに…" filler')
        ji_story_blob = " ".join([str(data.get("title") or ""), *ji_spoken])
        for ny_bad in JINJA_SEASONAL_NEWYEAR_BANNED:
            if ny_bad in ji_story_blob:
                problems.append(f'"jinja" v3.0 bans narrow 3-day seasonal New Year topic {ny_bad!r} (focus on 365-day evergreen 禁足地 / 聖域ミステリー / 神社の禁忌)')
            if extra_caption and ny_bad in extra_caption:
                problems.append(f'caption: "jinja" v3.0 bans narrow 3-day seasonal New Year topic {ny_bad!r} in caption.txt')
        min_ji_lines = 14 if spd_ji <= 1.18 else 15
        if len(ji_spoken) < min_ji_lines:
            problems.append(f'"jinja" requires >= {min_ji_lines} spoken lines, got {len(ji_spoken)}')
        tot_jic = len("".join(ji_spoken))
        tot_jim = _count_say_moras("".join(ji_says))
        min_jic = 435 if spd_ji <= 1.18 else 490
        min_jim = 545 if spd_ji <= 1.18 else 620
        if tot_jic < min_jic or tot_jim < min_jim:
            problems.append(
                f'"jinja" 1-minute monetization lock requires >= {min_jic} spoken chars and >= {min_jim} pure-kana "say" moras '
                f'(got {tot_jic} chars, {tot_jim} moras)'
            )
        ji_blob = " ".join(ji_spoken)
        if len(JINJA_METRIC_RE.findall(ji_blob)) < 2:
            problems.append('"jinja" v3.0 requires >= 2 concrete historical/scale numbers (e.g. 1300年, 20年, 48メートル, 3人, 第1位)')
        if not any(sa in ji_blob for sa in JINJA_SACRED_ANCHORS):
            problems.append('"jinja" v3.0 requires concrete Shinto/sacred-site grounding (神社 / 鳥居 / 禁足地 / 御神体 / 参道 / 伊勢 / 出雲)')
        ji_mashita = sum(1 for t in ji_spoken if t.endswith(("ました。", "でした。", "ました", "でした")))
        if ji_spoken and ji_mashita / len(ji_spoken) > 0.70:
            problems.append(f'"jinja" v3.0 bans dry Wikipedia textbook monotony ({ji_mashita}/{len(ji_spoken)} lines end with 〜ました/〜でした)')
        v4_1_jinja = isinstance(data.get("date"), str) and data["date"] >= JINJA_V4_1_FROM and not data.get("trial")
        if v4_1_jinja:
            mh_ji = (data.get("masthead") or "").strip()
            mh_rows_ji = [r.strip() for r in mh_ji.splitlines() if r.strip()]
            if len(mh_rows_ji) != 2 or len(mh_rows_ji[0]) > 16 or len(mh_rows_ji[1]) > 18:
                problems.append(
                    f'"jinja" v4.1 requires explicit 2-row "masthead" (row 1 <= 16 chars, row 2 <= 18 chars) (got {mh_ji!r})'
                )
            if len(first_lines) != 1:
                problems.append(
                    f'scene 1: "jinja" v4.1 requires a single crisp [QUOTE] hook line in scene 1 so the sacred header fades cleanly at ~4.5s (got {len(first_lines)})'
                )
            if tot_jic > 555 or tot_jim > 685:
                problems.append(
                    f'"jinja" v4.1 tight solemn ceiling allows <= 555 chars and <= 685 moras at 1.13x (got {tot_jic} chars, {tot_jim} moras)'
                )
            for sl_bad in JINJA_CHEAP_SLANG_BANNED:
                if sl_bad in ji_story_blob:
                    problems.append(
                        f'"jinja" v4.1 bans cheap street-horror / casual slang {sl_bad!r} (maintain broadcast Shinto reverence 畏怖)'
                    )
            if kicker in JINJA_SACRED_SEALS:
                polite_ji = sum(
                    1 for t in ji_spoken
                    if re.sub(r"[。！？!?」』）)\s]+$", "", re.sub(r"「[^」]*」", "", t)).endswith(
                        ("ます", "ました", "です", "でした", "ません", "でしょうか", "ください")
                    )
                )
                if polite_ji > 0:
                    problems.append(
                        f'"jinja" v4.1 sacred/禁足地 branch (kicker={kicker!r}) requires 100% solemn 常体 narration '
                        f'({polite_ji} polite です/ます line(s) found)'
                    )
                if ji_spoken and ji_spoken[-1].rstrip().endswith(("？", "?", "か。", "か")):
                    problems.append(
                        'final line: "jinja" v4.1 sacred/禁足地 branch must close on a resonant 常体 ピーク切り・余韻止め statement (no trailing question)'
                    )
            elif kicker in JINJA_ETIQUETTE_SEALS:
                plain_ji = sum(
                    1 for t in ji_spoken
                    if re.sub(r"[。！？!?」』）)\s]+$", "", re.sub(r"「[^」]*」", "", t)).endswith(
                        ("だ", "である", "だった", "のだ", "なのだ")
                    )
                )
                if plain_ji > 0:
                    problems.append(
                        f'"jinja" v4.1 etiquette branch (kicker={kicker!r}) requires calm 100% です・ます (or 体言止め) register '
                        f'({plain_ji} plain 〜だ/〜である line(s) found)'
                    )

    # 5. Render-stage 0.0s moving shrine B-roll + >=15 cuts + >=40% moving video share
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"jinja" at stage "render" requires at least 15 rapid visual cuts (~3.8s/cut), got {len(all_picks)}')

        def is_vid_pick(pick_obj):
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return False
            q = searches[int(m[1]) - 1].strip()
            return q.startswith("video:") or (q.startswith("file:") and q.lower().endswith(".mp4"))

        if all_picks and not is_vid_pick(all_picks[0]):
            problems.append('scene 1, picture 1: "jinja" requires a moving .mp4 shrine B-roll clip at 0.0s (static photo hook banned)')
        vid_count = sum(1 for p in all_picks if is_vid_pick(p))
        if all_picks and vid_count / len(all_picks) < 0.40:
            problems.append(f'"jinja" at stage "render" requires >= 40% moving .mp4 shrine B-roll clips, got {vid_count}/{len(all_picks)}')
    return problems


def tabi_problems(data, extra_caption=""):
    """Channel 11 ('style': 'tabi') 3-pillar Travel, Transit & World Wonders gates (anti-0:02 drop-off, countdown & 4K Video-First)."""
    if data.get("style") != "tabi":
        return []
    problems = []
    kicker = (data.get("kicker") or "").strip()
    if kicker not in TABI_SEALS:
        problems.append(f'"tabi" requires horizon-blue seal "kicker" in {sorted(TABI_SEALS)!r}, got {data.get("kicker")!r}')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"tabi" must not set "fx.enhance": false (keep aircraft, cruise ship, hotel & world visuals crisp)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Validate optional scene["tabi"] callout coordinates (circle / arrow / pic / tag)
    for sc_i, sc in enumerate(scenes, 1):
        t_cfg = sc.get("tabi")
        if isinstance(t_cfg, dict):
            unknown_t = sorted(set(t_cfg) - {"circle", "arrow", "pic", "tag"})
            if unknown_t:
                problems.append(f'scene {sc_i}, tabi: unknown key(s) {unknown_t!r} (allowed: "circle", "arrow", "pic", "tag")')
            for c_key in ("circle", "arrow"):
                val = t_cfg.get(c_key)
                if val is not None:
                    if (not isinstance(val, (list, tuple)) or len(val) != 4
                            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and 0.0 <= float(v) <= 1.0 for v in val)):
                        problems.append(f'scene {sc_i}, tabi.{c_key}: must be 4 normalized numbers in [0.0, 1.0], got {val!r}')
            if "pic" in t_cfg and (not isinstance(t_cfg["pic"], int) or isinstance(t_cfg["pic"], bool) or t_cfg["pic"] < 0):
                problems.append(f'scene {sc_i}, tabi.pic: must be a non-negative integer picture index, got {t_cfg["pic"]!r}')
            if "tag" in t_cfg and not isinstance(t_cfg["tag"], str):
                problems.append(f'scene {sc_i}, tabi.tag: must be a string, got {t_cfg["tag"]!r}')

    # 2. Scene 1 (0.0s): "quote": true, <= 46 chars, direct paradox/shock hook (ban tourist-brochure filler)
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "tabi" requires "quote": true on the 0.0s hook line so Frame 0 displays the shock hook')
        for filler in KAGAKU_FILLER_HOOKS + TABI_SLOW_PREAMBLES:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "tabi" bans slow brochure preamble {filler!r} (hit the shock paradox/number at 0.0s)')
        if len(l0_text) > 46:
            problems.append(f'scene 1, line 1: "tabi" hook line is {len(l0_text)} chars (must be <= 46 chars so Scene 2 starts by ~4.5s)')

    # 3. Countdown tension (第4位/第3位 -> 第1位) for listicles (…選 / ランキング)
    text_chunks = [("title", data.get("title") or "")]
    if extra_caption:
        text_chunks.append(("caption", extra_caption))
    for sc_i, sc in enumerate(scenes, 1):
        for k in ("headline", "value", "evidence", "label"):
            if isinstance(sc.get(k), str):
                text_chunks.append((f"scene {sc_i} {k}", sc[k]))
        for ln_i, ln in enumerate(sc.get("lines") or [], 1):
            t = ln if isinstance(ln, str) else (ln.get("text") or "")
            text_chunks.append((f"scene {sc_i}, line {ln_i}", t))
    v3_tabi = isinstance(data.get("date"), str) and data["date"] >= TABI_V3_FROM and not data.get("trial")
    title_str = (data.get("title") or "") + " " + l0_text
    if re.search(r"[2-9２-９]選|ランキング|ワースト|TOP", title_str, re.I):
        body_blob = " ".join(txt for where, txt in text_chunks if where not in ("title", "caption"))
        has_cd = ("第1位" in body_blob or "第１位" in body_blob)
        has_fwd = any(x in body_blob for x in ("1つ目", "１つ目", "一つ目", "①")) and any(x in body_blob for x in ("2つ目", "２つ目", "二つ目", "②"))
        must_cd = (not v3_tabi) or bool(re.search(r"ランキング|ワースト|TOP", title_str, re.I))
        if must_cd and not has_cd:
            problems.append('"tabi" ranking videos must use countdown order (第4位/第3位 → 第1位)')
        elif not (has_cd or has_fwd):
            problems.append('"tabi" list videos (…選) must use structured progression (第3位→第1位 or 1つ目→3つ目)')

    # 4. Ban funeral Satie piano BGM & catch broken "url:...mp4" searches + v3.0 viral scriptwriting gates
    searches = data.get("searches") or []
    for s_idx, q in enumerate(searches, 1):
        if isinstance(q, str) and q.strip().startswith("url:") and q.strip().lower().endswith(".mp4"):
            problems.append(f'searches[{s_idx}]: video URL must use "video:" prefix instead of "url:" ({q!r})')
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"tabi" bans melancholic funeral Satie piano BGM on travel, transit & world videos')

    if v3_tabi:
        if len(l0_text) > 44:
            problems.append(f'scene 1, line 1: "tabi" v3.0 hook must be <= 44 chars (got {len(l0_text)})')
        if l0_text and not (NATURAL_VIRAL_HOOK_RE.search(l0_text) or TABI_HOOK_SHOCK_RE.search(l0_text)):
            problems.append('scene 1, line 1: "tabi" v3.0 hook must open directly with a concrete number, physical contrast, or engineering/world mystery')
        if len(scenes) < 6:
            problems.append(f'"tabi" v3.0 requires >= 6 brisk scenes (killing 4-scene/9-line slow scripts), got {len(scenes)}')
        v4_tabi = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if not v4_tabi and sum(1 for sc in scenes if str(sc.get("evidence") or "").strip()) < 2:
            problems.append('"tabi" v3.0 requires >= 2 scenes carrying bottom 【現地データ】 "evidence" tags')
        pace_tb = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_tb = float(pace_tb.get("speed", 1.15))
        if not (1.10 <= spd_tb <= 1.28):
            problems.append(f'"tabi" requires VOICEVOX pace.speed in 1.10..1.28 (recommended 1.14-1.17; got {spd_tb})')
        if v4_tabi:
            lp_tb = float(pace_tb.get("line_pause", 0.22))
            sp_tb = float(pace_tb.get("scene_pause", 0.36))
            if spd_tb > 1.19 or lp_tb < 0.16 or sp_tb < 0.26:
                problems.append(
                    f'"tabi" v4.0 engineering cadence lock requires clear natural pauses '
                    f'(speed <= 1.19, line_pause >= 0.16, scene_pause >= 0.26; recommended 1.15 / 0.22 / 0.36, got {spd_tb} / {lp_tb} / {sp_tb})'
                )
        tb_spoken: list[str] = []
        tb_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            val_tb = str(sc.get("value") or "").strip()
            if not v4_tabi and (not val_tb or len(val_tb) > 15 or "｜" in val_tb):
                problems.append(f'scene {s_i}: "tabi" v3.0 requires concise 1-row top HUD "value" <= 15 chars without "｜" (got {val_tb!r})')
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                tb_spoken.append(t_val)
                tb_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "tabi" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "tabi" v3.0 requires punchy lines <= 46 chars (got {len(t_val)})')
                for pr_t in TABI_PREACHY_ENDINGS:
                    if pr_t in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "tabi" v3.0 bans travel-brochure cliché {pr_t!r}')
                if v4_tabi and t_val.lstrip("「『 ").startswith("ちなみに"):
                    problems.append(f'scene {s_i}, line {l_i}: "tabi" v4.0 bans momentum-killing "ちなみに…" filler')
        for where, txt in text_chunks:
            for car_ov in TABI_OKANE_OVERLAP:
                if car_ov in txt:
                    prefix = "caption: " if where == "caption" else f"{where}: "
                    problems.append(f'{prefix}"tabi" v3.0 bans personal-car/license topic {car_ov!r} (belongs to Channel 7 okane)')
            for map_ov in TABI_CHIRI_OVERLAP:
                if map_ov in txt:
                    prefix = "caption: " if where == "caption" else f"{where}: "
                    problems.append(f'{prefix}"tabi" v3.0 bans domestic prefecture-border quiz topic {map_ov!r} (belongs to Channel 14 chiri)')
        min_tb_lines = 14 if spd_tb <= 1.19 else 15
        if len(tb_spoken) < min_tb_lines:
            problems.append(f'"tabi" requires >= {min_tb_lines} spoken lines, got {len(tb_spoken)}')
        tot_tbc = len("".join(tb_spoken))
        tot_tbm = _count_say_moras("".join(tb_says))
        min_tbc = 440 if spd_tb <= 1.19 else 490
        min_tbm = 550 if spd_tb <= 1.19 else 620
        if tot_tbc < min_tbc or tot_tbm < min_tbm:
            problems.append(
                f'"tabi" 1-minute monetization lock requires >= {min_tbc} spoken chars and >= {min_tbm} pure-kana "say" moras '
                f'(got {tot_tbc} chars, {tot_tbm} moras)'
            )
        tb_blob = " ".join(tb_spoken)
        if len(TABI_METRIC_RE.findall(tb_blob)) < 2:
            problems.append('"tabi" v3.0 requires >= 2 concrete engineering/transit/world metrics (e.g. 時速300キロ, 1ミリ, 上空1万メートル, 6000人, 罰金10万円)')
        mid_tb = " ".join(tb_spoken[4:-2])
        if not any(tm in mid_tb for tm in (*TABI_TWIST_MARKERS, "しかし", "だが", "ところが", "一方で", "逆に", "理由")):
            problems.append('"tabi" v3.0 (@koku_zatugaku / @MKITJP viral law) requires a midpoint second-layer twist or mechanism deepen')
        v4_1_tabi = isinstance(data.get("date"), str) and data["date"] >= TABI_V4_1_FROM and not data.get("trial")
        if v4_1_tabi:
            mh_tb = (data.get("masthead") or "").strip()
            mh_rows_tb = [r.strip() for r in mh_tb.splitlines() if r.strip()]
            if len(mh_rows_tb) != 2 or len(mh_rows_tb[0]) > 16 or len(mh_rows_tb[1]) > 16:
                problems.append(
                    f'"tabi" v4.1 requires explicit 2-row "masthead" (each row <= 16 chars) so 0.0s banner stays inside x < 892 (got {mh_tb!r})'
                )
            if len(first_lines) != 1 or len(l0_text) > 42:
                problems.append(
                    f'scene 1: "tabi" v4.1 requires a single crisp [QUOTE] hook line <= 42 chars so the opening banner fades cleanly at ~4.0s '
                    f'(got {len(first_lines)} line(s), {len(l0_text)} chars)'
                )
            if tot_tbc > 535 or tot_tbm > 675:
                problems.append(
                    f'"tabi" v4.1 mora-expansion ceiling allows <= 535 chars and <= 675 moras at 1.15x (got {tot_tbc} chars, {tot_tbm} moras)'
                )
            tail_tb = " ".join(tb_spoken[-2:])
            if not any(om in tail_tb for om in TABI_OBSERVABLE_MARKERS):
                problems.append(
                    '"tabi" v4.1 must close in the final 2 lines on a concrete passenger-observable detail or pre-boarding check '
                    '(次に / 窓 / 足元 / スーツケース / 空港 / 探して / 確認 / チェック)'
                )

    # 5. Render-stage 0.0s moving 4K B-roll + >=15 rapid cuts + >=45% moving video share
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"tabi" at stage "render" requires at least 15 rapid visual cuts (~3.6s/cut), got {len(all_picks)}')

        def is_vid_pick(pick_obj):
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return False
            q = searches[int(m[1]) - 1].strip()
            return q.startswith("video:") or (q.startswith("file:") and q.lower().endswith(".mp4"))

        if all_picks and not is_vid_pick(all_picks[0]):
            problems.append('scene 1, picture 1: "tabi" requires a moving .mp4 B-roll clip at 0.0s (static photo hook banned)')
        vid_count = sum(1 for p in all_picks if is_vid_pick(p))
        if all_picks and vid_count / len(all_picks) < 0.45:
            problems.append(f'"tabi" at stage "render" requires >= 45% moving .mp4 B-roll clips, got {vid_count}/{len(all_picks)}')
        if isinstance(data.get("date"), str) and data["date"] >= TABI_V4_1_FROM and not data.get("trial"):
            for sc_i, sc in enumerate(scenes, 1):
                t_cfg = sc.get("tabi")
                if isinstance(t_cfg, dict) and (t_cfg.get("circle") or t_cfg.get("arrow")):
                    sc_pks = picks_of(sc)
                    p_idx = int(t_cfg.get("pic", 0) or 0)
                    if 0 <= p_idx < len(sc_pks) and isinstance(sc_pks[p_idx], dict):
                        p_obj = sc_pks[p_idx]
                        if not is_vid_pick(p_obj) and p_obj.get("depth") is not False:
                            problems.append(
                                f'scene {sc_i}, picture {p_idx + 1}: "tabi" v4.1 static pick with tabi.circle/arrow callout '
                                f'must set "depth": false to prevent 2-layer parallax drift'
                            )
    return problems


def jintai_problems(data, extra_caption=""):
    """Channel 3 ('style': 'jintai') Human Body, Brain & Biological Limits gates (anti-0:02 drop-off, 0% shoku overlap & 4K Video-First)."""
    if data.get("style") != "jintai":
        return []
    problems = []
    kicker = (data.get("kicker") or "").strip()
    if kicker not in JINTAI_SEALS:
        problems.append(f'"jintai" requires bio-teal seal "kicker" in {sorted(JINTAI_SEALS)!r}, got {data.get("kicker")!r}')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"jintai" must not set "fx.enhance": false (keep anatomy, microscopy & clinical visuals crisp)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Validate optional scene["jintai"] biometric target callout coordinates (circle / arrow / pic / tag)
    v3_jintai = isinstance(data.get("date"), str) and data["date"] >= JINTAI_V3_FROM and not data.get("trial")
    for sc_i, sc in enumerate(scenes, 1):
        j_cfg = sc.get("jintai")
        if isinstance(j_cfg, dict):
            unknown_j = sorted(set(j_cfg) - {"circle", "arrow", "pic", "tag"})
            if unknown_j:
                problems.append(f'scene {sc_i}, jintai: unknown key(s) {unknown_j!r} (allowed: "circle", "arrow", "pic", "tag")')
            for c_key in ("circle", "arrow"):
                val = j_cfg.get(c_key)
                if val is not None:
                    if (not isinstance(val, (list, tuple)) or len(val) != 4
                            or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and 0.0 <= float(v) <= 1.0 for v in val)):
                        problems.append(f'scene {sc_i}, jintai.{c_key}: must be 4 normalized numbers in [0.0, 1.0], got {val!r}')
            if "pic" in j_cfg and (not isinstance(j_cfg["pic"], int) or isinstance(j_cfg["pic"], bool) or j_cfg["pic"] < 0):
                problems.append(f'scene {sc_i}, jintai.pic: must be a non-negative integer picture index, got {j_cfg["pic"]!r}')
            if "tag" in j_cfg and not isinstance(j_cfg["tag"], str):
                problems.append(f'scene {sc_i}, jintai.tag: must be a string, got {j_cfg["tag"]!r}')

    # 2. Scene 1 (0.0s): "quote": true, <= 46 chars, direct anatomical/biological paradox hook
    first_lines = scenes[0].get("lines") or []
    l0_text = ""
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if not (isinstance(l0, dict) and l0.get("quote")):
            problems.append('scene 1, line 1: "jintai" requires "quote": true on the 0.0s hook line so Frame 0 displays the shock hook')
        for filler in KAGAKU_FILLER_HOOKS + JINTAI_SLOW_PREAMBLES + (JINTAI_SOFT_HOOKS_V3 if v3_jintai else ()):
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "jintai" bans slow/soft preamble {filler!r} (hit the biological paradox/ratio at 0.0s)')
        if len(l0_text) > (44 if v3_jintai else 46):
            problems.append(f'scene 1, line 1: "jintai" hook line is {len(l0_text)} chars (must be <= {44 if v3_jintai else 46} chars so Scene 2 starts by ~4.5s)')

    if v3_jintai:
        if len(scenes) < 6:
            problems.append(f'"jintai" v3.0 requires >= 6 brisk scenes, got {len(scenes)}')
        pace_j = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        spd_j = float(pace_j.get("speed", 1.15))
        v4_jintai = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        v42_jintai = isinstance(data.get("date"), str) and data["date"] >= JINTAI_V4_2_FROM and not data.get("trial")
        if v42_jintai:
            if not (1.12 <= spd_j <= 1.18):
                problems.append(f'"jintai" v4.2 (@buzzskeleton 1.15x bio-pulse cadence) requires VOICEVOX pace.speed in 1.12..1.18, got {spd_j}')
            lp_j = float(pace_j.get("line_pause", 0.22))
            sp_j = float(pace_j.get("scene_pause", 0.38))
            if not (0.16 <= lp_j <= 0.32) or not (0.28 <= sp_j <= 0.50):
                problems.append(
                    f'"jintai" v4.2 requires composed physiological breathing pauses (line_pause 0.16..0.32, scene_pause 0.28..0.50; '
                    f'got line_pause={lp_j}, scene_pause={sp_j})'
                )
            if len(first_lines) != 1:
                problems.append(
                    f'scene 1: "jintai" v4.2 requires a single crisp 0.0s hook line in Scene 1 '
                    f'(got {len(first_lines)} lines; keep Scene 1 to 1 line <= 40 chars so the 2-tier Hook Banner turns off at ~3.8s)'
                )
            elif len(l0_text) > 40:
                problems.append(f'scene 1, line 1: "jintai" v4.2 hook line is {len(l0_text)} chars (must be <= 40 chars)')
        elif not (1.08 <= spd_j <= 1.28):
            problems.append(f'"jintai" requires VOICEVOX pace.speed in 1.08..1.28 (recommended 1.14-1.16; got {spd_j})')
        j_spoken: list[str] = []
        j_says: list[str] = []
        for s_i, sc in enumerate(scenes, 1):
            for l_i, ln in enumerate(sc.get("lines") or [], 1):
                t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                j_spoken.append(t_val)
                j_says.append(s_val)
                if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                    problems.append(f'scene {s_i}, line {l_i}: "jintai" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora count')
                if len(t_val) > 46:
                    problems.append(f'scene {s_i}, line {l_i}: "jintai" v3.0 requires punchy sentences <= 46 chars (got {len(t_val)})')
                for poetic in JINTAI_POETIC_ENDINGS_V3:
                    if poetic in t_val:
                        problems.append(f'scene {s_i}, line {l_i}: "jintai" v3.0 bans poetic AI essay cliché {poetic!r}; end with a concrete self-check or partner-share trigger')
                if v4_jintai:
                    for ai_praise in ("人間の設計は実に巧妙", "人体の神秘", "人体の設計は巧妙"):
                        if ai_praise in t_val:
                            problems.append(f'scene {s_i}, line {l_i}: "jintai" v4.1 bans school-essay AI praise {ai_praise!r}')
                    active_hedges = JINTAI_V4_2_WEAK_HEDGES if v42_jintai else (
                        "ためとされています", "証拠といえます", "と考えられています", "といわれています", "示唆されています", "見られています",
                    )
                    for weak_hedge in active_hedges:
                        if weak_hedge in t_val:
                            problems.append(f'scene {s_i}, line {l_i}: "jintai" v4.1 bans hesitant medical-article hedging {weak_hedge!r}; state direct spoken assertions')
                    if t_val.lstrip("「『 ").startswith("ちなみに"):
                        problems.append(f'scene {s_i}, line {l_i}: "jintai" v4.1 bans momentum-killing "ちなみに…" filler')
                    max_j_line = 40 if v42_jintai else 42
                    if len(t_val) > max_j_line:
                        problems.append(f'scene {s_i}, line {l_i}: "jintai" v4.1 requires crisp <= {max_j_line} char sentences for 1-line giant sticker subtitles (got {len(t_val)})')
                if v42_jintai:
                    for ranuki in JINTAI_V4_2_RANUKI:
                        if ranuki in t_val:
                            problems.append(
                                f'scene {s_i}, line {l_i}: "jintai" v4.2 bans colloquial ら抜き言葉 {ranuki!r}; '
                                f'use broadcast-standard potential form (e.g. 寝られる / 見られる)'
                            )
                if isinstance(ln, dict) and ln.get("say"):
                    for src_word, bad_kana in (*KAGAKU_SAY_TYPO_PAIRS, ("ほとんど", "ほどうしなった")):
                        if src_word in t_val and bad_kana in s_val:
                            problems.append(f'scene {s_i}, line {l_i}: "say" contains kana typo {bad_kana!r} for {src_word!r}')
        min_j_lines = 14 if spd_j <= 1.18 else 15
        if len(j_spoken) < min_j_lines:
            problems.append(f'"jintai" requires >= {min_j_lines} spoken lines, got {len(j_spoken)}')
        tot_jc = len("".join(j_spoken))
        tot_jm = _count_say_moras("".join(j_says))
        min_jc = 440 if spd_j <= 1.18 else 490
        min_jm = 550 if spd_j <= 1.18 else 620
        if tot_jc < min_jc or tot_jm < min_jm:
            problems.append(
                f'"jintai" v3.0 1-minute monetization lock requires >= {min_jc} spoken chars and >= {min_jm} pure-kana "say" moras '
                f'(got {tot_jc} chars, {tot_jm} moras)'
            )
        if v42_jintai and (tot_jc > 525 or tot_jm > 650):
            problems.append(
                f'"jintai" v4.2 tight retention lock caps scripts at <= 525 spoken chars and <= 650 moras '
                f'(~64-74s at 1.15x; got {tot_jc} chars, {tot_jm} moras)'
            )
        if v42_jintai and j_spoken:
            polite_cnt = sum(1 for t in j_spoken if JINTAI_POLITE_END_RE.search(t))
            if 0 < polite_cnt < len(j_spoken):
                problems.append(
                    f'"jintai" v4.2 requires 100% narrator 文体統一 (either 100% 常体 clinical assertions or 100% です・ます; '
                    f'got {polite_cnt}/{len(j_spoken)} です・ます lines mixed with 常体/体言止め)'
                )
            last_sc_lines = [
                (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                for ln in (scenes[-1].get("lines") or [])
            ]
            for l_idx_end, end_t in enumerate(last_sc_lines, 1):
                for sum_bad in JINTAI_V4_2_SUMMARY_OUTRO_BANNED:
                    if end_t.lstrip("「『 ").startswith(sum_bad):
                        problems.append(
                            f'scene {len(scenes)}, line {l_idx_end}: "jintai" v4.2 bans まとめ落ち summary starter {sum_bad!r}; '
                            f'deliver the final physiological insight directly into a self-check or partner-share trigger'
                        )
            last_sc_blob = " ".join(last_sc_lines)
            if not any(sm in last_sc_blob for sm in JINTAI_SHARE_CHECK_MARKERS):
                problems.append(
                    f'scene {len(scenes)}: "jintai" v4.2 (@stream1886/@buzzskeleton share law) requires a concrete '
                    f'self-check or partner-share trigger in the closing scene (あなた / 隣 / 身近に / 右手・左手 / ？)'
                )
        early_j = " ".join(j_spoken[:5])
        active_open_markers = JINTAI_HOOK_CONTRAST_V4_2 if v42_jintai else JINTAI_MYTH_MARKERS
        if not any(mm in early_j for mm in active_open_markers):
            problems.append('"jintai" v3.0 (@stream1886 7.7M viral script law) requires a myth-reversal, 3-second body test, or quantitative paradox in the opening scenes')
        j_blob = " ".join(j_spoken)
        if len(JINTAI_METRIC_RE.findall(j_blob)) < 2:
            problems.append('"jintai" v3.0 requires >= 2 concrete physiological numbers/ratios (e.g. 女性20% vs 男性5%, 5人に1人, 3分, 27kg, 70%)')
        for q_i, q_raw in enumerate(data.get("searches") or [], 1):
            qs = str(q_raw).strip()
            if KAGAKU_WHITE_CHART_RE.search(qs):
                problems.append(f'searches[{q_i}]: "jintai" v3.0 bans white-background SVG/PNG schematic {qs!r}; use dark jintai_zu or 9:16 3D glass anatomy')
            if v4_jintai and qs.lower().startswith("wiki:"):
                problems.append(f'searches[{q_i}]: "jintai" v4.1 bans Wikipedia image search {qs!r}; use 100% custom close-up 9:16 3D glass anatomy shots compiled to 30fps Parallax .mp4')
        if v4_jintai:
            mh_raw = (data.get("masthead") or "").strip()
            mh_rows = [r.strip() for r in mh_raw.splitlines() if r.strip()]
            if len(mh_rows) != 2:
                problems.append('"jintai" v4.1 (@buzzskeleton 2-tier banner law) requires a 2-line "masthead" ("Row1\\nRow2")')
            else:
                if len(mh_rows[0]) > 12:
                    problems.append(f'"jintai" v4.1 masthead Row 1 must be <= 12 chars so the red block renders at giant >=70px font (got {len(mh_rows[0])} chars: {mh_rows[0]!r})')
                max_mh_r2 = 15 if v42_jintai else 16
                if len(mh_rows[1]) > max_mh_r2:
                    problems.append(f'"jintai" v4.1 masthead Row 2 must be <= {max_mh_r2} chars so the yellow strip renders cleanly inside frame margins (got {len(mh_rows[1])} chars: {mh_rows[1]!r})')
                if v42_jintai:
                    if not any(cm in mh_raw for cm in JINTAI_CURIOSITY_MASTHEAD_MARKERS):
                        problems.append(
                            f'"jintai" v4.2 masthead must preserve a curiosity gap (e.g. 「〇〇」 / サイン / 警告 / 正体 / 理由), got {mh_raw!r}'
                        )
                    revealed_terms = [
                        t for t in re.findall(r"(?:ではなく|正体は|実は)[^「]{0,14}「([^」]{2,14})」", l0_text)
                        if not any(ph in t for ph in ("〇〇", "○○", "◯◯"))
                    ]
                    for r_term in revealed_terms:
                        if r_term in mh_raw:
                            problems.append(
                                f'"jintai" v4.2 masthead spoils the 0.0s hook reveal {r_term!r} right on the top banner; '
                                f'hide it as 「〇〇」 on masthead Row 2 to maximize curiosity retention'
                            )

    # 3. Zero-overlap firewall against Channel 9 (shoku supermarket food) + Medical claim safety + Countdown on listicles
    text_chunks = [("title", data.get("title") or "")]
    if extra_caption:
        text_chunks.append(("caption", extra_caption))
    for sc_i, sc in enumerate(scenes, 1):
        for k in ("headline", "value", "evidence", "label"):
            if isinstance(sc.get(k), str):
                text_chunks.append((f"scene {sc_i} {k}", sc[k]))
        for ln_i, ln in enumerate(sc.get("lines") or [], 1):
            t = ln if isinstance(ln, str) else (ln.get("text") or "")
            text_chunks.append((f"scene {sc_i}, line {ln_i}", t))
    for where, txt in text_chunks:
        for taboo in JINTAI_SHOKU_OVERLAP:
            if taboo in txt:
                problems.append(f'{where}: "jintai" bans supermarket/food-label topic {taboo!r} (0% overlap with Channel 9 shoku)')
        for claim in JINTAI_MEDICAL_CLAIMS:
            if claim in txt:
                problems.append(f'{where}: "jintai" bans unverified miracle-cure claim {claim!r} (keep grounded physiological science)')

    title_str = (data.get("title") or "") + " " + l0_text
    if re.search(r"[2-9２-９]選|ランキング|ワースト|TOP", title_str, re.I):
        body_blob = " ".join(txt for where, txt in text_chunks if where not in ("title", "caption"))
        has_cd = ("第1位" in body_blob or "第１位" in body_blob)
        has_fwd = any(x in body_blob for x in ("1つ目", "１つ目", "一つ目", "①")) and any(x in body_blob for x in ("2つ目", "２つ目", "二つ目", "②"))
        must_cd = (not v3_jintai) or bool(re.search(r"ランキング|ワースト|TOP", title_str, re.I))
        if must_cd and not has_cd:
            problems.append('"jintai" ranking videos must use countdown order (第4位/第3位 → 第1位)')
        elif not (has_cd or has_fwd):
            problems.append('"jintai" list videos (…選) must use structured progression (第3位→第1位 or 1つ目→3つ目)')

    # 4. Ban funeral Satie piano BGM & catch broken "url:...mp4" searches
    searches = data.get("searches") or []
    for s_idx, q in enumerate(searches, 1):
        if isinstance(q, str) and q.strip().startswith("url:") and q.strip().lower().endswith(".mp4"):
            problems.append(f'searches[{s_idx}]: video URL must use "video:" prefix instead of "url:" ({q!r})')
    music = data.get("music")
    v42_bgm = isinstance(data.get("date"), str) and data["date"] >= JINTAI_V4_2_FROM and not data.get("trial")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"jintai" bans melancholic funeral Satie piano BGM on human body & brain science videos')
            elif v42_bgm and any(bm in mq for bm in JINTAI_V4_2_BANNED_MUSIC):
                problems.append(
                    f'"jintai" v4.2 bans off-brand cosmic-horror/funeral/comedic BGM {searches[int(m[1]) - 1]!r}; '
                    f'use bio-discovery pulse BGM (chiri-pulse-discovery.mp3 or kotoba-modern-rhodes.mp3)'
                )
        if v42_bgm:
            m_vol = float(music.get("volume", 0.32))
            if not (0.24 <= m_vol <= 0.42):
                problems.append(f'"jintai" v4.2 requires Presence Mix music.volume in 0.24..0.42 (-15 dB target; got {m_vol})')

    # 5. Render-stage 0.0s moving .mp4 clip + >=15 rapid cuts + >=40% moving video/diagram share
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 15:
            problems.append(f'"jintai" at stage "render" requires at least 15 rapid visual cuts (~3.8s/cut), got {len(all_picks)}')

        def is_vid_pick(pick_obj):
            m = PICK.match(pick_obj.get("pick", "")) if isinstance(pick_obj, dict) else None
            if not m or int(m[1]) > len(searches):
                return False
            q = searches[int(m[1]) - 1].strip()
            return q.startswith("video:") or (q.startswith("file:") and q.lower().endswith(".mp4"))

        if all_picks and not is_vid_pick(all_picks[0]):
            problems.append('scene 1, picture 1: "jintai" requires a moving .mp4 clip at 0.0s (static photo hook banned)')
        min_vid_share = 0.85 if (isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")) else 0.40
        vid_count = sum(1 for p in all_picks if is_vid_pick(p))
        if all_picks and vid_count / len(all_picks) < min_vid_share:
            problems.append(f'"jintai" at stage "render" requires >= {int(min_vid_share * 100)}% moving .mp4 3D Parallax clips (~4.2s/cut), got {vid_count}/{len(all_picks)}')
    return problems


def twoch_problems(data):
    """Channel 12 ('style': '2ch') Kiểu 1 family/inheritance revenge drama gates (anti-0:01 drop-off & big-bubble pacing)."""
    if data.get("style") != "2ch":
        return []
    problems = []
    kicker = (data.get("kicker") or "").strip()
    if kicker not in TWOCH_SEALS:
        problems.append(f'"2ch" requires crimson seal "kicker" in {sorted(TWOCH_SEALS)!r} (e.g. "2chスカッと"), got {data.get("kicker")!r}')

    masthead = (data.get("masthead") or "").strip()
    if not masthead or len(masthead.replace("\n", "")) > 34:
        problems.append('"2ch" requires a punchy 1–2 row "masthead" (1–34 non-newline chars) at the top of the frame')

    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('"2ch" must not set "fx.enhance": false (keep character & Japanese home illustrations bright and vivid)')

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Anti-0:01 drop-off: open directly with villain dialogue ("who") OR a crisp <=38-char setup immediately followed by dialogue
    all_lines = [(sc_i, ln_i, ln) for sc_i, sc in enumerate(scenes, 1) for ln_i, ln in enumerate(sc.get("lines") or [], 1)]
    if all_lines:
        _, _, first_ln = all_lines[0]
        first_who = (first_ln.get("who") or "").strip() if isinstance(first_ln, dict) else ""
        first_txt = (first_ln if isinstance(first_ln, str) else (first_ln.get("text") or "")).replace("\n", "").strip()
        if not first_who:
            if len(first_txt) > 38:
                problems.append(f'scene 1, line 1: "2ch" opening narrator setup is {len(first_txt)} chars (must be <= 38 chars '
                                f'or open directly at 0.0s with villain dialogue "who" to break the 0:01 drop-off)')
            if len(all_lines) >= 2:
                _, _, second_ln = all_lines[1]
                second_who = (second_ln.get("who") or "").strip() if isinstance(second_ln, dict) else ""
                if not second_who:
                    problems.append('scene 1: "2ch" allows at most 1 short narrator setup line before character dialogue ("who") begins')

    # 2. Crisp <=68-char single-speaker cards (2–3 rows of 56–62px type), >=3 roles, and >=1 "strong": true comeback
    roles = set()
    has_strong = False
    for sc_i, ln_i, ln in all_lines:
        if isinstance(ln, dict) and (ln.get("who") or "").strip():
            w = ln["who"].strip()
            roles.add(w)
            if ln.get("strong"):
                has_strong = True
            t_str = (ln.get("text") or "").replace("\n", "").strip()
            if len(t_str) > 62:
                problems.append(f'scene {sc_i}, line {ln_i} ({w}): dialogue is {len(t_str)} chars (must be <= 62 chars '
                                f'so Kiểu 1 card stays big at 56–62px; split long speeches into 2 rapid turns)')
    if len(roles) < 3:
        problems.append(f'"2ch" requires at least 3 distinct speaking roles ("who") for multi-voice drama, got {sorted(roles)}')
    if not has_strong:
        problems.append('"2ch" requires at least 1 karmic-comeback line marked "strong": true ("大逆転" crimson highlight card)')

    # 3. Ban funeral Satie piano BGM on fast-paced 2chスカッと family revenge stories
    searches = data.get("searches") or []
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"2ch" bans slow funeral Satie piano BGM on 2chスカッと dramas (use brisk/quirky BGM such as fluffing-a-duck.mp3 at low volume 0.18–0.24)')

    # 4. Render-stage >=13 rapid character expression panels (~4.0–4.8s/panel)
    if data.get("stage") == "render":
        all_picks = [p for sc in scenes for p in picks_of(sc)]
        if len(all_picks) < 13:
            problems.append(f'"2ch" at stage "render" requires at least 13 distinct Irasutoya/character expression panels (~4.2s/panel), got {len(all_picks)}')
    return problems


NEON_REPEAT_ENDINGS = (
    "は、言わないでおこう。",
    "は、言わないであげよう。",
    "のは、やめておこう。",
    "のは、手放そう。",
)


def neon_problems(data):
    """Channel 13 ('style': 'neon') adult psychology anti-0:02 drop-off, pacing, BGM & 25-metaphor stage gates (from 16/12/2026)."""
    if data.get("style") != "neon":
        return []
    from . import neon as neon_mod

    problems = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    # 1. Top White Mincho Card ("masthead") & Bottom White Takeaway Strip ("kicker")
    masthead = (data.get("masthead") or "").strip()
    mh_flat = masthead.replace("\n", "").strip()
    if not mh_flat or len(mh_flat) > 32 or len([r for r in masthead.splitlines() if r.strip()]) > 2:
        problems.append('"neon" requires a crisp 1–2 row "masthead" (1–32 non-newline chars) for the Top White Mincho Card')
    kicker = (data.get("kicker") or "").strip()
    if not (6 <= len(kicker) <= 28):
        problems.append(f'"neon" requires a 6–28 char psychological takeaway "kicker" for the Bottom White Strip (got {kicker!r})')

    # 2. Anti-0:02 drop-off gate: Scene 1 must be 1 sharp paradox/empathy hook line (<= 44 chars) and NEVER repeat the masthead title
    first_lines = scenes[0].get("lines") or []
    if len(first_lines) != 1:
        problems.append(f'scene 1: "neon" requires exactly 1 punchy 0.0s hook sentence before entering Item 1 at ~3.5s (got {len(first_lines)} lines)')
    if first_lines:
        l0 = first_lines[0]
        l0_text = (l0 if isinstance(l0, str) else (l0.get("text") or "")).replace("\n", "").strip()
        if len(l0_text) > 44:
            problems.append(f'scene 1, line 1: "neon" 0.0s hook is {len(l0_text)} chars (must be <= 44 chars so Item 1 starts by ~3.5s)')
        norm_re = re.compile(r"[、，。．！？!?「」『』\s]")
        l0_norm = norm_re.sub("", l0_text)
        mh_norm = norm_re.sub("", mh_flat)
        title_norm = norm_re.sub("", (data.get("title") or "").strip())
        if (mh_norm and (l0_norm == mh_norm or mh_norm in l0_norm)) or (title_norm and l0_norm == title_norm):
            problems.append('scene 1, line 1: "neon" bans reading back the Top Card "masthead"/"title" at 0.0s (causes 0:02 swipe-away; open with a sharp psychological paradox or relatable stab)')
        elif re.search(r"[2-9２-９](?:つの(?:言葉|口癖|習慣|特徴|行動)|選)。?$", l0_text):
            problems.append('scene 1, line 1: "neon" bans title-echo listicle headers ("…6つの言葉。") as the 0.0s spoken line; open with a sharp psychological contradiction instead')
        for filler in KAGAKU_FILLER_HOOKS:
            if filler in l0_text:
                problems.append(f'scene 1, line 1: "neon" bans slow filler hook {filler!r}')

    # 3. Brisk pacing lock (speed 1.14–1.24, short pauses so 16–18 lines stay in 61–67s golden zone) & anti-sleep BGM gate
    pace = data.get("pace") if isinstance(data.get("pace"), dict) else {}
    speed = float(pace.get("speed", 0.96))
    line_pause = float(pace.get("line_pause", 0.0))
    scene_pause = float(pace.get("scene_pause", 0.0))
    if not (1.14 <= speed <= 1.24):
        problems.append(f'"neon" requires brisk warm "pace.speed" in 1.14–1.24 (got {speed:g}; slow 1.06–1.10 causes 0:02/22s drop-off)')
    if line_pause > 0.14 or scene_pause > 0.22:
        problems.append(f'"neon" requires tight pauses ("line_pause" <= 0.14, "scene_pause" <= 0.22; got {line_pause:g} / {scene_pause:g})')

    searches = data.get("searches") or []
    music = data.get("music")
    if isinstance(music, dict) and isinstance(music.get("pick"), str):
        m = PICK.match(music["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            if "satie-gymnopedie" in mq or "satie-gnossienne" in mq:
                problems.append('"neon" bans near-silent-intro funeral Satie BGM (-38dB dead air at 0–4s); use stories/media/music/bach-prelude-c-warm.mp3')

    # 4. Anti-monotony gate (ban repeating identical "...は、言わないでおこう。" >= 4 times) & curated metaphor stage checks
    all_texts = []
    stage_items = []
    for sc_i, sc in enumerate(scenes, 1):
        for ln in sc.get("lines") or ():
            all_texts.append((ln if isinstance(ln, str) else (ln.get("text") or "")).strip())
        ns = sc.get("neon")
        if ns is None:
            problems.append(f'scene {sc_i}: "neon" requires explicit curated "neon" metaphor stage specs (auto-fallback banned on production stories)')
        elif isinstance(ns, dict):
            stage_items.append((sc_i, ns))
        elif isinstance(ns, list):
            for x in ns:
                if isinstance(x, dict):
                    stage_items.append((sc_i, x))

    for ending in NEON_REPEAT_ENDINGS:
        cnt = sum(1 for t in all_texts if t.endswith(ending))
        if cnt >= 4:
            problems.append(f'"neon" bans repeating identical sentence ending {ending!r} {cnt} times (vary phrasing across items to prevent 22s monotony)')

    if stage_items:
        if len(stage_items) < 12:
            problems.append(f'"neon" requires at least 12 rapid paper-cutout metaphor stage cuts (~3.5–4.5s/cut), got {len(stage_items)}')
        pill_count = 0
        prev_canon = None
        for sc_i, item in stage_items:
            act_raw = item.get("act")
            if not act_raw or act_raw not in neon_mod.ACTS:
                problems.append(f'scene {sc_i}: invalid or missing neon "act" {act_raw!r}')
            else:
                canon = neon_mod.LEGACY_MAP.get(act_raw, act_raw)
                if canon == prev_canon:
                    problems.append(f'scene {sc_i}: consecutive neon segments repeat the same metaphor act {canon!r}')
                prev_canon = canon
            pill = (item.get("pill") or "").strip() if isinstance(item.get("pill"), str) else ""
            if pill:
                pill_count += 1
                if len(pill) > 14:
                    problems.append(f'scene {sc_i}: neon "pill" {pill!r} is {len(pill)} chars (keep <= 14 chars for crisp speech card legibility)')
        if pill_count < 5:
            problems.append(f'"neon" requires at least 5 explicit "pill" speech cards across the stage acts, got {pill_count}')

    return problems


def k1_safety_problems(data, extra_text=""):
    """Channel 1 NHK-grade vocabulary & frame safety gate (protects high-RPM flagship account from monetization strikes)."""
    if (data.get("kicker") or "").strip() not in K1_SEALS:
        return []
    problems = []
    v3_k1 = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM and not data.get("trial")
    v2_k1 = isinstance(data.get("date"), str) and data["date"] >= "2026-12-28" and not data.get("trial")
    # Classic weekly-magazine style ("magazine", Safe-Zone upgraded) is Channel 1's proven flagship frame (10K-172.7K views);
    # "koshitsu" remains accepted for backward compatibility and dedicated engine tests.
    allowed_k1_styles = ("magazine", "koshitsu") if v2_k1 else (("magazine", "story", "koshitsu") if v3_k1 else ("magazine", "koshitsu"))
    if data.get("style", "news") not in allowed_k1_styles:
        problems.append(f'Channel 1 ({data.get("kicker")}) requires "style" in {allowed_k1_styles!r}, got {data.get("style")!r}')
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append('Channel 1 ("magazine") must not set "fx.enhance": false (keep archival Imperial photographs restored and sharp)')
    chunks = [("title", data.get("title") or "")]
    if extra_text:
        chunks.append(("caption", extra_text))
    for number, scene in enumerate(data.get("scenes") or [], 1):
        if not isinstance(scene, dict):
            continue
        for key in ("headline", "label", "era", "value", "evidence"):
            if isinstance(scene.get(key), str):
                chunks.append((f"scene {number} {key}", scene[key]))
        for index, line in enumerate(scene.get("lines") or [], 1):
            if isinstance(line, str):
                chunks.append((f"scene {number}, line {index}", line))
            elif isinstance(line, dict):
                chunks.append((f"scene {number}, line {index}", line.get("text") or ""))
                if isinstance(line.get("say"), str):
                    chunks.append((f"scene {number}, line {index} say", line["say"]))
    for where, text in chunks:
        for word in K1_TABOO:
            if word in text:
                problems.append(f"{where}: contains Channel 1 banned strike-risk term {word!r} (replace with NHK-safe phrasing)")
        if v2_k1:
            for sg in SENGOKU_BANNED_TERMS:
                if sg in text:
                    problems.append(f"{where}: Channel 1 strictly bans Sengoku/ancient topic {sg!r} (100% Meiji–Reiwa Imperial & modern history only)")
    if isinstance(data.get("date"), str) and data["date"] >= "2026-12-22" and not data.get("trial"):
        # Note: Opening 「quote」 hooks are explicitly UNBANNED on Channel 1 ("magazine") — top hits (172.7K, 134.9K, 110.4K, 24.7K)
        # open at 0.0s with an iconic spoken/recorded 「quote」 hook ("quote": true).
        scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
        if scenes:
            last_lines = scenes[-1].get("lines") or []
            if last_lines:
                ln_last = last_lines[-1]
                last_txt = (ln_last if isinstance(ln_last, str) else (ln_last.get("text") or "")).strip()
                for cliche in K1_ABSTRACT_ENDINGS:
                    if cliche in last_txt:
                        problems.append(f'final line: Channel 1 bans abstract AI praise ending {cliche!r} (end on a concrete historical photograph, date, or aftermath fact)')
        pace = data.get("pace") if isinstance(data.get("pace"), dict) else {}
        speed = float(pace.get("speed", 1.24))
        if not (1.12 <= speed <= 1.28):
            problems.append(f'Channel 1 ("magazine") requires dignified narrator "pace.speed" in 1.12–1.28 (got {speed:g})')
        searches = data.get("searches") or []
        music = data.get("music")
        if isinstance(music, dict) and isinstance(music.get("pick"), str):
            m = PICK.match(music["pick"])
            if m and int(m[1]) <= len(searches) and "fluffing-a-duck" in searches[int(m[1]) - 1].lower():
                problems.append('Channel 1 ("magazine") bans comedic BGM fluffing-a-duck.mp3 on Imperial stories (use owner-flute-1-long.mp3 or classical piano)')
        v4_k1 = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        v4_1_k1 = isinstance(data.get("date"), str) and data["date"] >= K1_V4_1_FROM and not data.get("trial")
        if v2_k1 and data.get("style") == "magazine":
            lp = float(pace.get("line_pause", 0.20 if v4_k1 else 0.06))
            sp = float(pace.get("scene_pause", 0.34 if v4_k1 else 0.15))
            if v4_k1:
                if not (1.12 <= speed <= 1.20):
                    problems.append(
                        f'Channel 1 ("magazine" v4.0 dignified historical cadence) requires "pace.speed" in 1.12–1.20 '
                        f'(recommended 1.16, got {speed:g})'
                    )
                if not (0.16 <= lp <= 0.34) or not (0.26 <= sp <= 0.48):
                    problems.append(
                        f'Channel 1 ("magazine" v4.0 dignified historical cadence) requires natural pauses '
                        f'("line_pause" in 0.16–0.34, "scene_pause" in 0.26–0.48; recommended 0.20 / 0.34, got {lp:g} / {sp:g})'
                    )
            else:
                if speed < 1.18:
                    problems.append(
                        f'Channel 1 ("magazine" viral jet-cut spec) requires brisk "pace.speed" in 1.18–1.28 (recommended 1.24–1.26, got {speed:g})'
                    )
                if lp > 0.14 or sp > 0.24:
                    problems.append(
                        f'Channel 1 ("magazine" viral jet-cut spec) requires tight pauses ("line_pause" <= 0.14, "scene_pause" <= 0.24; '
                        f'recommended 0.04–0.07 / 0.12–0.16, got {lp:g} / {sp:g})'
                    )
            if scenes:
                if len(scenes) < 6:
                    problems.append(f'Channel 1 ("magazine" v3.0) requires >= 6 dramatic scenes, got {len(scenes)}')
                first_lines = scenes[0].get("lines") or []
                v5_k1 = str(data.get("date") or "") >= CINEMA_V5_FROM
                max_h0_chars = 60 if v5_k1 else (45 if v4_1_k1 else 48)
                if not v5_k1 and not (first_lines and isinstance(first_lines[0], dict) and first_lines[0].get("quote")):
                    problems.append('scene 1, line 1: Channel 1 ("magazine") requires "quote": true on the 0.0s opening hook line')
                elif first_lines and isinstance(first_lines[0], dict):
                    h0_txt = str(first_lines[0].get("text") or "").strip()
                    if len(h0_txt) > max_h0_chars:
                        problems.append(f'scene 1, line 1: Channel 1 0.0s hook line must be <= {max_h0_chars} chars (got {len(h0_txt)})')
                    elif v4_1_k1:
                        title_rest = re.sub(r"^「[^」]*」\s*", "", str(data.get("title") or "").strip())
                        topic_toks = {
                            tok for tok in re.findall(r"[一-龥]{2,}|[ァ-ヴー]{3,}", title_rest)
                            if tok not in K1_HOOK_GENERIC_TOKENS
                        }
                        if topic_toks and not re.search(r"[0-9０-９]", h0_txt) and not any(tok in h0_txt for tok in topic_toks):
                            problems.append(
                                'scene 1, line 1: Channel 1 ("magazine") 0.0s opening must anchor a core figure, institution, '
                                'place, or number from the title (avoid contextless anonymous dialogue)'
                            )
                quote_total = sum(
                    1 for sc in scenes for ln in (sc.get("lines") or [])
                    if isinstance(ln, dict) and ln.get("quote")
                )
                min_quote_cards = 1 if v5_k1 else 2
                if quote_total < min_quote_cards:
                    problems.append(
                        f'Channel 1 ("magazine") requires >= {min_quote_cards} "quote": true knock-out quote card(s) across the script '
                        f'(got {quote_total})'
                    )
                all_spoken = []
                k1_says = []
                for si, sc in enumerate(scenes, 1):
                    sc_texts = []
                    for li, ln in enumerate(sc.get("lines") or [], 1):
                        t_k1 = (ln if isinstance(ln, str) else (ln.get("text") or "")).strip()
                        s_k1 = "" if isinstance(ln, str) else str(ln.get("say") or "")
                        all_spoken.append((si, li, t_k1))
                        sc_texts.append(t_k1)
                        k1_says.append(s_k1)
                        if not isinstance(ln, dict) or not s_k1.strip() or PURE_SAY_BAD_CHAR_RE.search(s_k1):
                            problems.append(f'scene {si}, line {li}: Channel 1 v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for NHK-grade Imperial pronunciation & >=60s mora lock')
                        for term_k1, valid_k1 in K1_NHK_READINGS.items():
                            if term_k1 in t_k1 and s_k1 and not any(vk in s_k1 for vk in valid_k1):
                                problems.append(f'scene {si}, line {li}: Channel 1 requires NHK Imperial reading {" / ".join(valid_k1)!r} in "say" for {term_k1!r}')
                        if v4_1_k1:
                            for term_k1, valid_k1 in K1_V4_1_NHK_READINGS.items():
                                if term_k1 in t_k1 and s_k1 and not any(vk in s_k1 for vk in valid_k1):
                                    problems.append(f'scene {si}, line {li}: Channel 1 requires NHK Imperial reading {" / ".join(valid_k1)!r} in "say" for {term_k1!r}')
                    if v4_1_k1:
                        hl_raw = str(sc.get("headline") or "")
                        norm_sc_lines = [re.sub(r"[\s、，。．！？!?…・―—-]+", "", x) for x in sc_texts if x]
                        for hq in re.findall(r"「([^」]{6,})」", hl_raw):
                            hq_norm = re.sub(r"[\s、，。．！？!?…・―—-]+", "", hq)
                            if len(hq_norm) >= 6 and any(hq_norm in nl for nl in norm_sc_lines):
                                problems.append(
                                    f'scene {si} headline: Channel 1 ("magazine" v4.1) bans repeating spoken dialogue 「{hq}」 '
                                    'verbatim in the scene headline (spoils & duplicates the subtitle/quote on screen; '
                                    'write a situational headline instead)'
                                )
                min_k1_lines = 14 if (v4_k1 and speed <= 1.20) else 15
                if len(all_spoken) < min_k1_lines:
                    problems.append(f'Channel 1 ("magazine") requires >= {min_k1_lines} crisp spoken lines, got {len(all_spoken)}')
                total_k1_chars = sum(len(t) for _, _, t in all_spoken)
                total_k1_moras = _count_say_moras("".join(k1_says))
                min_k1_chars = 445 if (v4_k1 and speed <= 1.20) else 490
                min_k1_moras = 560 if (v4_k1 and speed <= 1.20) else 620
                if total_k1_chars < min_k1_chars or total_k1_moras < min_k1_moras:
                    problems.append(
                        f'Channel 1 ("magazine" >= 1-min Creator Rewards spec) requires >= {min_k1_chars} spoken chars and >= {min_k1_moras} pure-kana "say" moras '
                        f'(got {total_k1_chars} chars, {total_k1_moras} moras)'
                    )
                if v4_1_k1 and speed <= 1.20 and not data.get("max_seconds") and (total_k1_chars > 545 or total_k1_moras > 675):
                    problems.append(
                        f'Channel 1 ("magazine" v4.1 1.16x retention ceiling) requires <= 545 spoken chars and <= 675 moras '
                        f'(sweet spot 455–510 chars / 560–625 moras for 64–72s; got {total_k1_chars} chars, {total_k1_moras} moras)'
                    )
                max_k1_line_chars = 60 if v5_k1 else 52
                for si, li, ltxt in all_spoken:
                    if len(ltxt) > max_k1_line_chars:
                        problems.append(
                            f'scene {si}, line {li}: Channel 1 viral pacing requires short punchy lines <= {max_k1_line_chars} chars '
                            f'(15–38 chars ideal, got {len(ltxt)} chars)'
                        )
                mashita_cnt = sum(1 for _, _, t in all_spoken if t.endswith(("ました。", "でした。", "ます。", "です。")))
                if all_spoken and mashita_cnt / len(all_spoken) > 0.70:
                    problems.append(
                        f'Channel 1 bans monotonous textbook report endings ({mashita_cnt}/{len(all_spoken)} lines end in 〜ました/でした > 70%); '
                        'mix direct 「dialogue！」, documentary 〜た。/〜である。/体言止め, or curiosity questions 〜のか？'
                    )
                if v4_1_k1:
                    narr_lines = [(f"scene {si}, line {li}", t) for si, li, t in all_spoken if "「" not in t and "『" not in t]
                    polite_narr = [loc for loc, t in narr_lines if KAGAKU_POLITE_END_RE.search(t)]
                    plain_narr = [
                        loc for loc, t in narr_lines
                        if not KAGAKU_POLITE_END_RE.search(t)
                        and re.search(r"(?:だ|である|だった|ていた|なかった|ない|のだ|る|た)[。！？!?\s]*$", t)
                    ]
                    if polite_narr and plain_narr:
                        problems.append(
                            f'Channel 1 ("magazine" v4.1 文体統一) bans mixing polite です・ます narrator lines ({polite_narr[0]}) '
                            f'with plain 常体 narrator lines ({plain_narr[0]}); keep narrator voice 100% consistent'
                        )
                if all_spoken and "葬" not in str(data.get("title") or ""):
                    for eu_bad in K1_EULOGY_ENDINGS:
                        if eu_bad in all_spoken[-1][2]:
                            problems.append(f'final line: Channel 1 ピーク切り law bans dragging into cemetery eulogy {eu_bad!r} (cut sharply at the historical climax)')
                is_listicle = "選" in (data.get("title") or "")
                spoken_dialogue_cnt = sum(1 for _, _, t in all_spoken if ("「" in t or "『" in t))
                min_k1_quotes = 1 if v4_k1 else 3
                if not is_listicle and spoken_dialogue_cnt < min_k1_quotes:
                    q_unit = "line" if min_k1_quotes == 1 else "lines"
                    problems.append(
                        f'Channel 1 narrative drama requires >= {min_k1_quotes} {q_unit} with direct 「dialogue」/『document』 quotes across the script '
                        f'(got {spoken_dialogue_cnt}; dramatize real spoken clashes instead of textbook summaries)'
                    )
                if data.get("stage") == "render":
                    all_picks = [p for sc in scenes for p in picks_of(sc)]
                    if len(all_picks) < 15:
                        problems.append(
                            f'Channel 1 ("magazine" viral pacing) at stage "render" requires >= 15 archival visual cuts (~3.6–4.3s/cut), got {len(all_picks)}'
                        )
                    if v4_1_k1 and all_picks:
                        p0 = all_picks[0] if isinstance(all_picks[0], dict) else {}
                        m0 = PICK.match(str(p0.get("pick") or ""))
                        q0 = str(searches[int(m0[1]) - 1]).strip() if (m0 and int(m0[1]) <= len(searches)) else ""
                        if (
                            p0.get("fit") == "contain"
                            or p0.get("depth") is False
                            or any(tok in q0 for tok in ("紙幣", "二百円", "百円", "千円", "万円", "券", "文書", "官報", "条約書", "旅券"))
                        ):
                            problems.append(
                                'scene 1, picture 1: Channel 1 ("magazine" v4.1) 0.0s hook picture must show a real person or crowd '
                                '(ban flat documents, banknotes, or fit="contain"/depth=false object stills on Frame 0 / cover.jpg)'
                            )
                        if isinstance(data.get("date"), str) and data["date"] >= "2026-12-31" and not data.get("trial"):
                            if any(
                                tok in q0
                                for tok in ("銀行取付", "取付騒ぎ", "空港", "海岸", "灯台", "国会議事堂", "財務省", "大蔵省", "風景", "外観", "客席")
                            ):
                                problems.append(
                                    'scene 1, picture 1: Channel 1 ("magazine" v4.2) 0.0s hook picture must be a recognizable '
                                    'close-up face/portrait of the central figure (ban anonymous scenery/building queries on Frame 0)'
                                )
                    s1_chars = sum(
                        len((ln if isinstance(ln, str) else (ln.get("text") or "")).strip())
                        for ln in first_lines
                    )
                    if s1_chars > 34 and len(picks_of(scenes[0])) < 2:
                        problems.append(
                            f'scene 1: hook narration is {s1_chars} chars (> 5.0s HOOK_SECONDS); attach >= 2 photos to scene 1 so the hook cuts sharply at 5.0s'
                        )
                if isinstance(data.get("date"), str) and data["date"] >= "2026-12-31" and not data.get("trial"):
                    if len(str(scenes[0].get("era") or "").strip()) < 4:
                        problems.append(
                            'scene 1 era: Channel 1 ("magazine" v4.2) requires an explicit named figure/role badge '
                            '(>= 4 chars, e.g. "第87代首相・小泉純一郎") on scene 1 "era" at 0.0s'
                        )
        if v2_k1:
            for idx, raw_q in enumerate(searches, 1):
                if not isinstance(raw_q, str):
                    continue
                q = raw_q.strip()
                if q.startswith("file:"):
                    rel = q[5:].strip()
                    if (not rel.startswith("stories/media/library/")
                            and not rel.startswith("stories/media/music/")
                            and not source_cut(q)
                            and "/v-" not in rel):
                        problems.append(
                            f"search {idx}: Channel 1 requires 100% authentic archival photos/footage (wiki:/jps:/video:/library/) "
                            f"and strictly bans custom AI storyboard images ({q!r})"
                        )
            if extra_text.strip():
                body_lines = [
                    ln.strip() for ln in extra_text.splitlines()
                    if ln.strip() and not ln.strip().startswith("#") and not ln.strip().startswith("画像出典")
                ]
                if not any(("？" in ln or "?" in ln) for ln in body_lines):
                    problems.append("caption: Channel 1 caption must include a polite reflection question (？) for 50–75+ Japanese viewers")
    return problems


def number_problems(data):
    """Catch figure mismatches between title and body scenes (e.g. title says 約3000万円 while body says 約2800万円)."""
    title = data.get("title") if isinstance(data.get("title"), str) else ""
    scenes = data.get("scenes") if isinstance(data.get("scenes"), list) else []
    if not title or not scenes:
        return []
    body_parts = []
    for scene in scenes:
        if not isinstance(scene, dict):
            continue
        for key in ("headline", "value", "evidence", "era"):
            if isinstance(scene.get(key), str):
                body_parts.append(scene[key])
        for line in scene.get("lines") or []:
            body_parts.append(line if isinstance(line, str) else (line.get("text") or "") if isinstance(line, dict) else "")
    body = "\n".join(body_parts)
    body_by_unit = {}
    for num, unit in FIGURE_RE.findall(body):
        body_by_unit.setdefault(unit, set()).add(num.replace(",", ""))
    problems = []
    for num, unit in FIGURE_RE.findall(title):
        clean = num.replace(",", "")
        if clean + unit in body or clean in body_by_unit.get(unit, set()):
            continue
        others = sorted(body_by_unit.get(unit, set()) - {clean})
        if others:
            problems.append(f'title says "{num}{unit}" but body scenes never mention "{num}{unit}" and instead say '
                            f'{", ".join(x + unit for x in others)}: keep title and body figures identical')
    return problems


def kotoba_problems(data, extra_caption=""):
    """Quality gates for `kotoba` (Channel 12 Open-Book Psychological Story Cinema), `otona` (Channel 13 50+ psych), and `showa_cinema` (Channel 6 Showa/Bubble)."""
    st = data.get("style")
    if st not in ("kotoba", "otona", "showa_cinema"):
        return []
    problems = []
    fx = data.get("fx") if isinstance(data.get("fx"), dict) else {}
    if fx.get("enhance") is False:
        problems.append(f'"{st}" must not set "fx.enhance": false (keep Cinema visuals crisp)')
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return problems

    all_lines = [(si, li, (ln if isinstance(ln, str) else (ln.get("text") or "")).strip())
                 for si, sc in enumerate(scenes, 1) for li, ln in enumerate(sc.get("lines") or [], 1)]
    v3_cin = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM and not data.get("trial")
    searches = data.get("searches") or []

    def _is_custom_ai_pick(p_obj):
        m = PICK.match(p_obj.get("pick", "")) if isinstance(p_obj, dict) else None
        if not m or int(m[1]) > len(searches):
            return False
        q = str(searches[int(m[1]) - 1]).strip()
        return q.startswith("file:") and not KIROKU_ZU_RE.search(q)

    if st == "kotoba":
        share_bait = ("LINEで共有", "LINEで送って", "シェアしてね", "プロフから", "リンクから", "共有からLINE", "LINEを開いて")
        for si, li, txt in all_lines:
            if len(txt) > 40:
                problems.append(f'scene {si}, line {li}: "kotoba" requires concise storytelling lines <= 40 chars (got {len(txt)} chars)')
            for bait in share_bait:
                if bait in txt:
                    problems.append(f'scene {si}, line {li}: "kotoba" strictly bans share-bait filler {bait!r}')
        if data.get("stage") == "render":
            picks = [p for sc in scenes for p in picks_of(sc)]
            if len(picks) < 14:
                problems.append(f'"kotoba" at stage "render" requires >= 14 custom 9:16 shots, got {len(picks)}')
            if v3_cin and picks:
                ai_cnt = sum(1 for p in picks if _is_custom_ai_pick(p))
                if not _is_custom_ai_pick(picks[0]):
                    problems.append('scene 1, picture 1: "kotoba" 0.0s hook must be a custom "file:" 9:16 open-book/storyboard asset (generic Wikimedia fallback banned)')
                if ai_cnt / len(picks) < 0.80:
                    problems.append(f'"kotoba" requires >= 80% custom "file:" 9:16 Japanese storyboard shots (got {ai_cnt}/{len(picks)})')
        from .kotoba import kotoba_book_problems
        problems += kotoba_book_problems(data, extra_caption=extra_caption)
    elif st == "otona":
        v_family_k13 = isinstance(data.get("date"), str) and data["date"] >= "2026-12-31" and not data.get("trial")
        if v_family_k13:
            fam_overlap = ("恋愛心理", "彼氏が", "彼女が", "モテる男", "モテる女")
        else:
            fam_overlap = ("嫁姑", "義母", "義実家", "夫の一言", "妻の本音", "離婚届", "家政婦じゃない", "夫が一瞬で冷める", "妻が一瞬で冷める")
            v4_1_otona_chk = isinstance(data.get("date"), str) and data["date"] >= "2026-12-30" and not data.get("trial")
            if v4_1_otona_chk:
                fam_overlap = fam_overlap + ("恋愛心理", "彼氏が", "彼女が", "モテる男", "モテる女", "浮気", "不倫", "プロポーズ")
        v4_1_otona = isinstance(data.get("date"), str) and data["date"] >= "2026-12-30" and not data.get("trial")
        blob = (data.get("title") or "") + " " + " ".join(t for _, _, t in all_lines)
        for fw in fam_overlap:
            msg_kind = "off-niche dating topic" if v_family_k13 else "marital/in-law family topic"
            if fw in blob:
                problems.append(f'"otona" (Channel 13) bans {msg_kind} {fw!r}')
            if extra_caption and fw in extra_caption:
                problems.append(f'caption: "otona" bans {msg_kind} {fw!r} in caption.txt')
        v3_otona = isinstance(data.get("date"), str) and data["date"] >= OTONA_V3_FROM and not data.get("trial")
        v4_otona = isinstance(data.get("date"), str) and data["date"] >= "2026-12-29" and not data.get("trial")
        if v3_otona:
            mh_ot = (data.get("masthead") or "").strip()
            if not mh_ot or len(mh_ot.replace("\n", "")) > 28:
                problems.append('"otona" v3.0 requires a concise 1–2 row Top Washi-Ivory Card "masthead" (1–28 non-newline chars)')
            kk_ot = (data.get("kicker") or "").strip()
            if not (6 <= len(kk_ot) <= 26):
                problems.append(f'"otona" v3.0 requires a sharp 6–26 char Bottom Washi-Ivory Takeaway Pill "kicker" maxim (got {kk_ot!r})')
            if len(scenes) < 6:
                problems.append(f'"otona" v3.0 requires >= 6 brisk scenes (killing 4-scene/12-line slow essays), got {len(scenes)}')
            pace_ot = data.get("pace") if isinstance(data.get("pace"), dict) else {}
            spd_ot = float(pace_ot.get("speed", 1.13 if v4_otona else 1.14))
            lp_ot = float(pace_ot.get("line_pause", 0.24 if v4_otona else 0.12))
            sp_ot = float(pace_ot.get("scene_pause", 0.40 if v4_otona else 0.20))
            if v4_otona:
                if not (1.09 <= spd_ot <= 1.18):
                    problems.append(f'"otona" v4.0 serene 50+ cadence requires VOICEVOX pace.speed in 1.09..1.18 (recommended 1.13; got {spd_ot:g})')
                if not (0.18 <= lp_ot <= 0.38) or not (0.28 <= sp_ot <= 0.54):
                    problems.append(
                        f'"otona" v4.0 serene 50+ cadence requires natural pauses (line_pause in 0.18..0.38, scene_pause in 0.28..0.54; '
                        f'recommended 0.24 / 0.40, got {lp_ot:g}/{sp_ot:g})'
                    )
            else:
                if not (1.16 <= spd_ot <= 1.26):
                    problems.append(f'"otona" v3.0 requires brisk VOICEVOX pace.speed in 1.16..1.26 (got {spd_ot:g})')
                if lp_ot > 0.08 or sp_ot > 0.15:
                    problems.append(f'"otona" v3.0 requires tight pauses (line_pause <= 0.08, scene_pause <= 0.15; got {lp_ot:g}/{sp_ot:g})')
            mus_ot = data.get("music")
            if not isinstance(mus_ot, dict) or not mus_ot.get("pick"):
                problems.append('"otona" v3.0 requires ambient BGM ("music", e.g. kotoba-modern-rhodes.mp3 or bach-prelude-c-warm.mp3 at volume <= 0.34)')
            elif float(mus_ot.get("volume", 0.28)) > 0.34:
                problems.append(f'"otona" v3.0 caps music.volume at <= 0.34 so BGM never drowns narration (got {mus_ot.get("volume")})')
            ot_spoken: list[str] = []
            ot_says: list[str] = []
            for s_i, sc in enumerate(scenes, 1):
                for l_i, ln in enumerate(sc.get("lines") or [], 1):
                    t_val = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                    s_val = t_val if isinstance(ln, str) else str(ln.get("say") or t_val)
                    ot_spoken.append(t_val)
                    ot_says.append(s_val)
                    if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_CHAR_RE.search(ln["say"]):
                        problems.append(f'scene {s_i}, line {l_i}: "otona" v3.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact VOICEVOX pronunciation & >=60s mora lock')
                    if len(t_val) > 38:
                        problems.append(f'scene {s_i}, line {l_i}: "otona" v3.0 requires crisp lines <= 38 chars so subtitles never tear words (got {len(t_val)})')
                    for pe_o in OTONA_PREACHY_ENDINGS:
                        if pe_o in t_val:
                            problems.append(f'scene {s_i}, line {l_i}: "otona" v3.0 bans bland greeting-card essay cliché {pe_o!r}')
            if ot_spoken and not (NATURAL_VIRAL_HOOK_RE.search(ot_spoken[0]) or any(hm in ot_spoken[0] for hm in OTONA_HOOK_SHOCK_MARKERS)):
                problems.append('scene 1, line 1: "otona" v3.0 hook must open directly with a concrete boundary-paradox, life-fork contrast, quote, or age-50+ insight (no bland greeting preamble)')
            min_ot_lines = 14 if (v4_otona and spd_ot <= 1.18) else 16
            if len(ot_spoken) < min_ot_lines:
                problems.append(f'"otona" requires >= {min_ot_lines} crisp spoken lines, got {len(ot_spoken)}')
            tot_otc = len("".join(ot_spoken))
            tot_otm = _count_say_moras("".join(ot_says))
            min_otc = 420 if (v4_otona and spd_ot <= 1.18) else 470
            min_otm = 530 if (v4_otona and spd_ot <= 1.18) else 610
            if tot_otc < min_otc or tot_otm < min_otm:
                problems.append(
                    f'"otona" 1-minute monetization lock requires >= {min_otc} spoken chars and >= {min_otm} pure-kana "say" moras '
                    f'(got {tot_otc} chars, {tot_otm} moras)'
                )
            ot_blob = " ".join(ot_spoken)
            has_struct = (
                any(tok in ot_blob for tok in ("第1位", "1つ目", "一つ目", "①", "1番目"))
                or len(re.findall(r"「[^」]{2,26}」", ot_blob)) >= 2
                or sum(1 for tok in ("一方で", "逆に", "しかし", "だが", "10年後", "違い") if tok in ot_blob) >= 2
            )
            if not has_struct:
                problems.append('"otona" v3.0 requires structured points (1つ目..3つ目), >= 2 concrete quotes 「…」, or a clear life-fork contrast arc (一方で / 逆に / 10年後)')
            if extra_caption and not any(qm in extra_caption for qm in ("？", "?", "コメント", "教えて", "あなた")):
                problems.append('caption: "otona" v3.0 caption.txt must end with an interactive reflection question')
            if v4_1_otona:
                if tot_otc > 525 or tot_otm > 655:
                    problems.append(
                        f'"otona" v4.1 serene 50+ ceiling allows <= 525 chars and <= 655 moras at 1.13x (got {tot_otc} chars, {tot_otm} moras)'
                    )
                ot_polite = 0
                ot_plain = 0
                for s_ot in scenes:
                    for raw_ln_ot in (s_ot.get("lines") or []):
                        t_ln = (raw_ln_ot if isinstance(raw_ln_ot, str) else str(raw_ln_ot.get("text") or "")).strip()
                        # Cinema v5.1: allow natural 2-character spoken dialogue lines (`voice_role` or full quote 「…」) without triggering narrator register clash
                        if isinstance(raw_ln_ot, dict) and raw_ln_ot.get("voice_role"):
                            continue
                        if t_ln.startswith(("「", "『")) and t_ln.endswith(("」", "』", "」。", "』。")):
                            continue
                        nq = re.sub(r"[。！？!?」』）)\s]+$", "", re.sub(r"「[^」]*」", "", t_ln))
                        if nq.endswith(("です", "ます", "ました", "でした", "ません", "ましょう", "ください", "でしょうか")):
                            ot_polite += 1
                        elif nq.endswith(("だ", "である", "だった", "のだ", "なのだ", "ない", "いい", "なる", "する", "いく", "くる", "れる", "せる", "える", "う", "く", "す", "つ", "む", "ぶ")):
                            ot_plain += 1
                if ot_polite > 0 and ot_plain > 0:
                    problems.append(
                        f'"otona" v4.1 strict 文体統一 requires 100% single register across all lines '
                        f'(found mixed {ot_plain} 常体 line(s) and {ot_polite} です・ます line(s))'
                    )
                if ot_spoken and ot_spoken[-1].rstrip().endswith(("？", "?", "いませんか。", "いませんか", "でしょうか。", "でしょうか")):
                    problems.append(
                        'final line: "otona" v4.1 must close on a sharp binary maxim ピーク切り synchronized with the Bottom Washi Pill (put questions in caption.txt)'
                    )
        if data.get("stage") == "render":
            if v4_1_otona:
                for si_o, sc_o in enumerate(scenes, 1):
                    ck_o = str(sc_o.get("cut") or "").strip().lower()
                    if ck_o in ("zoom", "slide", "flash"):
                        problems.append(f'scene {si_o}: "otona" v4.1 bans jarring transition cut={ck_o!r} (use serene "fade" or at most 1 "hard" cut)')
                    for pi_o, p_o in enumerate(picks_of(sc_o), 1):
                        mv_o = str(p_o.get("move") or "").strip().lower() if isinstance(p_o, dict) else ""
                        if mv_o in ("punch", "punch-in"):
                            problems.append(f'scene {si_o}, picture {pi_o}: "otona" v4.1 bans jarring move={mv_o!r} (use serene push-in / pull-back / pan)')
            picks = [p for sc in scenes for p in picks_of(sc)]
            min_ot_cuts = 15 if v3_otona else 12
            if len(picks) < min_ot_cuts:
                problems.append(f'"otona" at stage "render" requires >= {min_ot_cuts} serene 9:16 Japanese life cuts, got {len(picks)}')
            if v3_cin and picks:
                ai_cnt = sum(1 for p in picks if _is_custom_ai_pick(p))
                if not _is_custom_ai_pick(picks[0]):
                    problems.append('scene 1, picture 1: "otona" 0.0s hook must be a custom "file:" 9:16 Japanese 50+ life AI storyboard shot (generic Wikimedia fallback banned)')
                if ai_cnt / len(picks) < 0.75:
                    problems.append(f'"otona" requires >= 75% custom "file:" 9:16 Japanese 50+ life AI storyboard shots (never replace psychology/solitude scenes with generic Wikimedia photos; got {ai_cnt}/{len(picks)})')
    elif st == "showa_cinema":
        if all_lines:
            _, _, l0 = all_lines[0]
            for fil in KAGAKU_FILLER_HOOKS:
                if fil in l0:
                    problems.append(f'scene 1, line 1: "showa_cinema" bans textbook filler hook {fil!r}')
            if len(l0) > 48:
                problems.append(f'scene 1, line 1: "showa_cinema" hook must be <= 48 chars (got {len(l0)})')
        if data.get("stage") == "render":
            picks = [p for sc in scenes for p in picks_of(sc)]
            if len(picks) < 14:
                problems.append(f'"showa_cinema" at stage "render" requires >= 14 nostalgic Showa/Bubble visual cuts, got {len(picks)}')
    return problems


def ai_fleet_problems(data):
    """Canonical 14-channel AI 9:16 storyboard & AivisSpeech voice gates (locked 22/12/2026).
    Prevents any regression that strips custom `file:` AI storyboards from Tier A (K05/K12/K13 = 100% AI)
    or Tier B (K02/K03/K06/K07/K08/K09/K10/K11 = AI backbone) channels, or drops K12's female AivisSpeech voice."""
    d_str = data.get("date") if isinstance(data.get("date"), str) else ""
    if not (len(d_str) >= 10 and d_str[:10] >= CINEMA_V3_FROM and not data.get("trial")):
        return []
    st = str(data.get("style") or "")
    locked = d_str[:10] >= AI_FLEET_LOCK_FROM
    problems = []

    if locked and st == "kotoba":
        sp = str(data.get("speaker") or "").strip()
        if not sp.lower().startswith("aivis"):
            problems.append(
                '"kotoba" (Channel 12 marital/family psychology) requires "speaker": "aivis:まお/おちつき" '
                "(warm female AivisSpeech narrator; silent fallback to male VOICEVOX is forbidden)"
            )

    if data.get("stage") != "render":
        return problems

    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    picks = [p for sc in scenes for p in picks_of(sc)]
    if not picks:
        return problems
    searches = data.get("searches") or []

    def _is_ai_shot(p_obj):
        m = PICK.match(p_obj.get("pick", "")) if isinstance(p_obj, dict) else None
        if not m or int(m[1]) > len(searches):
            return False
        q = str(searches[int(m[1]) - 1]).strip()
        return q.startswith("file:") and not KIROKU_ZU_RE.search(q)

    ai_cnt = sum(1 for p in picks if _is_ai_shot(p))

    v5_1_ai = d_str[:10] >= CINEMA_V5_1_FROM
    if st == "misuteri" and v5_1_ai:
        # Cinema v5.1: Channel 10 supports real aerial/satellite Wikimedia/GSI photographs (including Scene 1 opener)
        # alongside custom 9:16 dark-mystery AI art (>= 50% custom AI backbone).
        if ai_cnt / len(picks) < 0.50:
            problems.append(
                f'"misuteri" v5.1 hybrid aerial+AI mystery requires >= 50% custom "file:" 9:16 shots '
                f'(got {ai_cnt}/{len(picks)} = {ai_cnt * 100 // len(picks)}%)'
            )
    elif st in AI_TIER_A_STYLES:
        if ai_cnt < len(picks):
            problems.append(
                f'"{st}" (Tier-A 100% AI storyboard channel) requires 100% custom "file:" 9:16 AI shots '
                f"and forbids Wikimedia substitutes (got {ai_cnt}/{len(picks)} AI shots)"
            )
    elif st in AI_TIER_B_MIN_RATIOS:
        if locked:
            req_ratio = AI_TIER_B_MIN_RATIOS[st]
            if st in AI_HOOK_REQUIRED_STYLES and not _is_ai_shot(picks[0]):
                problems.append(
                    f'scene 1, picture 1: "{st}" 0.0s hook must be a custom "file:" 9:16 AI storyboard shot'
                )
            if ai_cnt / len(picks) < req_ratio:
                problems.append(
                    f'"{st}" (Tier-B AI-backbone channel) requires >= {int(req_ratio * 100)}% custom "file:" '
                    f"9:16 AI storyboard shots (got {ai_cnt}/{len(picks)} = {ai_cnt * 100 // len(picks)}%)"
                )
        else:
            min_v3 = max(3, int(len(picks) * 0.25))
            if ai_cnt < min_v3:
                problems.append(
                    f'"{st}" requires custom "file:" 9:16 AI storyboard shots and forbids stripping AI assets '
                    f"to 0 (got {ai_cnt}/{len(picks)}, need >= {min_v3})"
                )
    return problems


def ai_prose_problems(data, name=""):
    """Cinema v3.0 `脱AI・翻訳調チェッカー` (active from 23/12/2026): blocks robotic English-to-Japanese translationese & AI essay clichés."""
    d_str = data.get("date") if isinstance(data.get("date"), str) else (name[:10] if isinstance(name, str) else "")
    if not (len(d_str) >= 10 and d_str[:10] >= CINEMA_V3_FROM and not data.get("trial")):
        return []
    problems = []
    for si, sc in enumerate(data.get("scenes") or [], 1):
        if not isinstance(sc, dict):
            continue
        for li, ln in enumerate(sc.get("lines") or [], 1):
            txt = (ln if isinstance(ln, str) else (ln.get("text") or "")).strip()
            for bad in AI_TRANSLATIONESE_BANNED:
                if bad in txt:
                    problems.append(f'scene {si}, line {li}: contains banned AI-smelling translationese/cliché {bad!r} (rewrite in natural Japanese broadcast prose)')
    return problems


def script_craft_problems(data, name=""):
    """Universal v3.0 Japanese Broadcast Script Craft Gates across ALL 14 channels (`date >= 2026-12-28`, `!trial`):
    1. NHK counter sandhi & Imperial phonetic accuracy (`皇子→こうし`, `300→さんびゃく`, `8月1日→ついたち`, `3分→さんぷん`, etc.).
    2. Zero copy-paste / duplicate-line padding (`コピペ水増し禁止`).
    3. Anti-robotic cadence (`>= 5` identical consecutive sentence endings `ます/です/ました/でした/だった` banned).
    4. Breathability guard (`>= 4` commas `、` in one line or `< 5`-char stub fragments banned).
    5. Complete listicle & monotonic countdown integrity (`TOP5 / 5選 / 4選 / 3選` must deliver all `1..N` items without skipping ranks).
    """
    d_str = data.get("date") if isinstance(data.get("date"), str) else (name[:10] if isinstance(name, str) else "")
    if not (len(d_str) >= 10 and d_str[:10] >= "2026-12-28" and not data.get("trial")):
        return []
    st = str(data.get("style") or "")
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return []

    problems: list[str] = []
    seen_norm: dict[str, str] = {}
    endings: list[tuple[str, str]] = []
    all_texts: list[str] = []
    body_after_sc1: list[str] = []

    def _ending_token(t_raw: str) -> str:
        t2 = re.sub(r"[。！？!?」』）)\s]+$", "", t_raw)
        for suf in ("ました", "でした", "ません", "ます", "です", "だった", "ていた", "である"):
            if t2.endswith(suf):
                return suf
        return ""

    def _content_tokens(t_raw: str) -> set[str]:
        toks = set(re.findall(r"\d+(?:[.,]\d+)?[一-龥ァ-ヶーa-zA-Z%％]+|[一-龥]{2,}|[ァ-ヶー]{2,}", t_raw))
        return {t for t in toks if t not in SCRIPT_STOP_TOKENS}

    line_tokens: list[tuple[str, str, set[str]]] = []
    prev_narrator_excl = False

    for si, sc in enumerate(scenes, 1):
        for li, ln in enumerate(sc.get("lines") or [], 1):
            txt = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
            say = "" if isinstance(ln, str) else str(ln.get("say") or "").strip()
            is_yel_ln = isinstance(ln, dict) and bool(ln.get("yellow") or ln.get("strong"))
            loc = f"scene {si}, line {li}"
            all_texts.append(txt)
            if si >= 2:
                body_after_sc1.append(txt)
            if not txt:
                continue
            # 1. NHK counter sandhi & phonetic traps
            if say:
                active_sandhi = (
                    NHK_PHONETIC_SANDHI_RULES + NHK_V4_1_MONTH_SANDHI_RULES
                    if d_str[:10] >= K1_V4_1_FROM else NHK_PHONETIC_SANDHI_RULES
                )
                for pat, bad_kana, good_kana in active_sandhi:
                    if pat.search(txt) and bad_kana in say:
                        problems.append(
                            f'{loc}: "say" mispronounces {pat.pattern!r} as {bad_kana!r} '
                            f"(NHK Japanese counter sandhi requires {good_kana!r})"
                        )
            # 2. Zero duplicate-line padding
            norm = re.sub(r"[\s、，。．！？!?「」『』（）()…・]", "", txt)
            if len(norm) >= 6:
                if norm in seen_norm:
                    problems.append(f"{loc}: duplicate spoken line repeats {seen_norm[norm]} (copy-paste length padding is strictly banned)")
                else:
                    seen_norm[norm] = loc
            # 3. Breathability & stub guard
            if txt.count("、") >= 4:
                problems.append(f"{loc}: breathless run-on sentence has {txt.count('、')} commas '、' (max 3 per line; split into 2 crisp lines)")
            if len(txt) < 5 and "「" not in txt and st not in ("2ch", "bbs"):
                problems.append(f"{loc}: choppy <5-char fragment {txt!r} (write a complete natural Japanese beat)")
            # 4. Anti-bait / empty teaser / voiceover engagement-begging guard
            for bp in SCRIPT_BAIT_BANNED:
                if bp in txt:
                    problems.append(
                        f"{loc}: banned empty teaser/engagement-bait phrase {bp!r} in voiceover "
                        "(deliver concrete facts immediately; put comment/save prompts in caption.txt)"
                    )
            # 5. Anti-hollow-exclamation & anti-school-essay summary guard
            for he in SCRIPT_HOLLOW_EXCLAMATIONS:
                if he in txt:
                    problems.append(
                        f"{loc}: banned hollow exclamation cliché {he!r} "
                        "(replace empty hype reactions with concrete numbers, sensory details, or actions)"
                    )
            for tbs in SCRIPT_TEXTBOOK_SUMMARY_BANNED:
                if tbs in txt:
                    problems.append(
                        f"{loc}: banned abstract textbook-essay phrase {tbs!r} "
                        "(replace school-essay morals/abstractions with second-person physical actions, concrete Yen math, or specific warnings)"
                    )
            is_narrator_excl = ("！" in txt or "!" in txt) and "「" not in txt and "『" not in txt and not is_yel_ln
            if st not in ("2ch", "bbs", "yasei"):
                if prev_narrator_excl and is_narrator_excl:
                    problems.append(f"{loc}: consecutive narrator exclamation lines ('！') sound artificial; keep narration composed")
                prev_narrator_excl = is_narrator_excl
            # 6. Semantic content tokens & ending tracker
            ctoks = _content_tokens(txt)
            if line_tokens and re.match(r"^(?:つまり|要するに|言い換えると|すなわち)", txt):
                prev_loc, _, prev_toks = line_tokens[-1]
                shared_adj = ctoks & prev_toks
                if len(shared_adj) >= 2 and len(ctoks - prev_toks) <= 1:
                    problems.append(
                        f"{loc}: redundant paraphrase restatement of {prev_loc} ({sorted(shared_adj)}) — cut filler 'つまり/要するに' repetition"
                    )
            line_tokens.append((loc, txt, ctoks))
            endings.append((loc, _ending_token(txt)))

    # Semantic repetition across non-identical lines (catching hook-to-ending summary padding & repeated points)
    is_long_rekishi = (st == "rekishi")
    for idx_a in range(len(line_tokens)):
        loc_a, txt_a, tok_a = line_tokens[idx_a]
        if len(tok_a) < 3:
            continue
        upper_b = min(len(line_tokens), idx_a + 4) if is_long_rekishi else len(line_tokens)
        for idx_b in range(idx_a + 1, upper_b):
            loc_b, txt_b, tok_b = line_tokens[idx_b]
            if len(tok_b) < 3 or txt_a == txt_b:
                continue
            shared = tok_a & tok_b
            union = tok_a | tok_b
            if len(shared) >= 4 or (len(shared) >= 3 and len(shared) / len(union) >= 0.55):
                problems.append(
                    f"{loc_b}: semantic repetition of {loc_a} (repeats core idea {sorted(shared)}; "
                    "advance a new fact or angle instead of restating an earlier sentence)"
                )
                break

    # Ration overused AI filler/hype words across the whole script (scaled 4x for 8-minute rekishi documentaries)
    joined_all = " ".join(all_texts)
    max_jitsu = 8 if is_long_rekishi else 2
    max_nanto = 4 if is_long_rekishi else 1
    max_hype = 8 if is_long_rekishi else 2
    jitsu_cnt = joined_all.count("実は")
    if jitsu_cnt > max_jitsu:
        problems.append(f'overused AI filler "実は" ({jitsu_cnt} times in one script; max {max_jitsu} — vary transitions naturally)')
    nanto_cnt = joined_all.count("なんと")
    if nanto_cnt > max_nanto:
        problems.append(f'overused hype adverb "なんと" ({nanto_cnt} times in one script; max {max_nanto} — let raw numbers speak)')
    hype_hits = SCRIPT_HYPE_MODIFIERS_RE.findall(joined_all)
    if len(hype_hits) > max_hype:
        problems.append(
            f"overused sensational hype modifiers {hype_hits} ({len(hype_hits)} times; max {max_hype} per script — "
            "show concrete facts instead of screaming adjectives)"
        )

    streak = 0
    prev_suf = ""
    for loc, suf in endings:
        if suf and suf == prev_suf:
            streak += 1
            if streak >= 5:
                problems.append(
                    f'{loc}: robotic cadence — {streak} consecutive spoken lines end with "〜{suf}" '
                    "(max 4 in a row; vary Japanese sentence endings with 〜のです / 〜た / 体言止め / 「…」 / 〜か？)"
                )
                break
        else:
            prev_suf = suf
            streak = 1 if suf else 0

    # 5. Viral 0.0s hook speed (< 5.3s = <= 60 moras on Short, <= 75 moras on Long), Short-Beat Cadence Variance (短文の緩急), & 61–77s anti-bloat ceiling
    first_say = ""
    if scenes[0].get("lines"):
        ln0 = scenes[0]["lines"][0]
        first_say = "" if isinstance(ln0, str) else str(ln0.get("say") or "").strip()
    max_h0_moras = 75 if is_long_rekishi else 60
    if first_say and st not in ("2ch", "bbs"):
        h0_moras = _count_say_moras(first_say)
        if h0_moras > max_h0_moras:
            problems.append(
                f"scene 1, line 1: 0.0s hook takes {h0_moras} moras (> {max_h0_moras} mora limit); "
                f"trim to <= {max_h0_moras} moras so the first retention punch lands immediately"
            )
    if len(all_texts) >= 12 and st not in ("2ch", "bbs", "rekishi"):
        short_beats = sum(1 for t in all_texts if len(t) <= 30)
        avg_line_len = sum(len(t) for t in all_texts) / len(all_texts)
        if short_beats < 2 or avg_line_len > 39.5:
            problems.append(
                f"flat wall-of-prose cadence (avg {avg_line_len:.1f} chars/line, only {short_beats} short <=30-char beats); "
                "require >= 2 crisp <=30-char spoken punch beats and avg <= 39.5 chars/line for native Japanese TikTok tempo (緩急)"
            )
    if not data.get("max_seconds") and st not in ("2ch", "bbs", "rekishi"):
        tot_craft_chars = sum(len(t) for t in all_texts)
        tot_craft_moras = sum(
            _count_say_moras("" if isinstance(ln, str) else str(ln.get("say") or ""))
            for sc in scenes for ln in (sc.get("lines") or [])
        )
        if tot_craft_chars > 650 or tot_craft_moras > 820:
            problems.append(
                f"anti-bloat viral retention ceiling exceeded ({tot_craft_chars} chars / {tot_craft_moras} moras > 77s); "
                "keep 1-minute TikTok scripts tight in the 61–76s golden full-watch window (<= 650 chars, <= 820 moras)"
            )

    # 6. Listicle completeness & monotonic countdown order (`TOP5`, `5選`, `4選`, `3選`)
    l0 = all_texts[0] if all_texts else ""
    header_blob = " ".join([str(data.get("title") or ""), str(data.get("masthead") or ""), l0])
    m_list = re.search(r"(?:TOP|ワースト)\s*([3-7３-７])|([3-7３-７])選", header_blob, re.I)
    if m_list:
        n_raw = (m_list.group(1) or m_list.group(2)).translate(str.maketrans("３４５６７", "34567"))
        n_items = int(n_raw)
        full_blob = " ".join(
            [
                *all_texts,
                *(str(sc.get(k) or "") for sc in scenes for k in ("label", "value", "headline")),
            ]
        )
        kanji_map = {1: "一", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七"}
        circ_map = {1: "①", 2: "②", 3: "③", 4: "④", 5: "⑤", 6: "⑥", 7: "⑦"}
        fw_map = {1: "１", 2: "２", 3: "３", 4: "４", 5: "５", 6: "６", 7: "７"}
        missing_items = []
        for k in range(1, n_items + 1):
            tokens = (
                f"第{k}位", f"第{fw_map[k]}位", f"{k}位", f"{fw_map[k]}位",
                f"{k}つ目", f"{fw_map[k]}つ目", f"{kanji_map[k]}つ目",
                f"第{k}の", f"{k}番目", circ_map[k],
            )
            if not any(tok in full_blob for tok in tokens):
                missing_items.append(k)
        if missing_items:
            problems.append(
                f"listicle declares {n_items} items ({m_list.group(0)!r}) but skips item(s) {missing_items} "
                f"(every item 1..{n_items} must be explicitly delivered)"
            )
        # If the script uses countdown ranks 第N位..第1位, enforce descending order in scenes[1:] so #1 is saved for the climax
        rank_body = " ".join(body_after_sc1)
        rank_positions: list[tuple[int, int]] = []
        for k in range(n_items, 0, -1):
            m_pos = re.search(rf"第[{k}{fw_map[k]}]位", rank_body)
            if m_pos:
                rank_positions.append((k, m_pos.start()))
        if len(rank_positions) >= 3:
            for (k_hi, p_hi), (k_lo, p_lo) in zip(rank_positions, rank_positions[1:]):
                if p_hi > p_lo:
                    problems.append(
                        f"countdown order broken: 第{k_lo}位 appears before 第{k_hi}位 "
                        "(save 第1位 for the climax in strict countdown order)"
                    )
                    break

    return problems


def post_problems(line, at, talk, style_name=""):
    """The keys of a line that put a post on the board of the "bbs" and "2ch" frames (and "strong" crimson inner-voice on "kotoba")."""
    problems = []
    if style_name == "kotoba" and set(line).issubset(LINE_KEYS) and not any(k in line for k in ("who", "post", "reply", "tag")):
        if "strong" in line and not isinstance(line["strong"], bool):
            return [f'{at}: "strong" must be true or false, got {line["strong"]!r}']
        return []
    named = [key for key in ("who", "post", "reply", "tag", "strong") if key in line]
    if named and not talk:
        return [f'{at}: {", ".join(named)} belong to the "bbs" and "2ch" styles']
    who = line.get("who")
    if "who" in line and (not isinstance(who, str) or not 0 < len(who.strip()) <= 12):
        problems.append(f'{at}: "who" is the name of the one who posts or speaks (12 characters at most), got {who!r}')
    if named and "who" not in line:
        problems.append(f'{at}: {", ".join(named)} need "who" (a line without "who" is the narrator\'s)')
    post = line.get("post")
    if "post" in line:
        posts = [post] if isinstance(post, str) else post
        if not isinstance(posts, list) or not posts or not all(isinstance(words, str) and 0 < len(words.strip()) <= POST_MOST
                                                               for words in posts):
            problems.append(f'{at}: "post" is the words shown on the board, a text or a list of texts of at most '
                            f'{POST_MOST} characters each, got {post!r}')
    reply = line.get("reply")
    if "reply" in line and (not isinstance(reply, int) or isinstance(reply, bool) or reply < 1):
        problems.append(f'{at}: "reply" is the number of the post answered (＞＞3 → 3), got {reply!r}')
    tag = line.get("tag")
    if "tag" in line and (not isinstance(tag, str) or not 0 < len(tag.strip()) <= 8):
        problems.append(f'{at}: "tag" is a short mark beside the name (続報, 3日後; 8 characters at most), got {tag!r}')
    if "strong" in line and not isinstance(line["strong"], bool):
        problems.append(f'{at}: "strong" must be true or false (true: the post is printed in red), got {line["strong"]!r}')
    return problems


POST_MOST = 96   # characters of one post on the board: 6 rows of 16 at the size a phone shows clearly
SOURCE_CUT = re.compile(r"^file:(stories/media/[^ ]+/)?(?P<source>[a-z0-9]+)_(?P<start>[0-9]{4,6})_(?P<length>[0-9]{2,3})\.mp4$")
CUT_MOST, CUT_APART = 5.0, 5.0   # seconds: the longest cut of a source video; how far apart two cuts shown one after the other are


def source_cut(search):
    """(source, start, length in seconds) of a cut made by tools/source_clips.py (its file name says where it was
    taken: <source>_<start in tenths of a second>_<length in tenths>.mp4), else None."""
    found = SOURCE_CUT.match(search.strip())
    return (found["source"], int(found["start"]) / 10, int(found["length"]) / 10) if found else None


def reuse_problems(scenes, searches):
    """The owner's picture rules of 8/12/2026: no picture and no cut is used twice in one video; a cut of a source
    video lasts 5 seconds at most; two cuts shown one after the other are not taken from the same stretch of the
    source (5 seconds apart at least), which would play the source on for 10 seconds."""
    problems, seen, before = [], {}, None
    for number, scene in enumerate(scenes, 1):
        if not isinstance(scene, dict):
            continue
        try:
            picks = picks_of(scene)
        except (TypeError, AttributeError, KeyError):
            continue
        for pick in picks:
            name = pick.get("pick") if isinstance(pick, dict) else None
            found = PICK.match(name) if isinstance(name, str) else None
            if not found:
                continue
            search = searches[int(found[1]) - 1] if int(found[1]) <= len(searches) else ""
            cut = source_cut(search)
            is_vid = cut is None and (search.endswith(".mp4") or search.strip().startswith("video:"))
            cur_start = float(pick.get("start", 0.0)) if is_vid else None
            key = (name, round(cur_start, 1)) if is_vid else name
            if key in seen:
                problems.append(f"scene {number}: picture {name} is already used in scene {seen[key]}: no picture and no "
                                f"cut twice in one video (owner, 8/12/2026)")
            elif is_vid:
                overlap = next((sc for k, sc in seen.items()
                                if isinstance(k, tuple) and k[0] == name and abs(cur_start - k[1]) < 6.0), None)
                if overlap is not None:
                    problems.append(f"scene {number}: video {name} at {cur_start:g}s overlaps scene {overlap}: "
                                    f"choose another clip or a moment at least 6s apart")
            seen.setdefault(key, number)
            if cut:
                source, start, length = cut
                if length > CUT_MOST:
                    problems.append(f"scene {number}: cut {name} lasts {length:g} s: a cut of a source video lasts "
                                    f"{CUT_MOST:g} s at most")
                if before and before[0] == source and start < before[1] + before[2] + CUT_APART and before[1] < start + length + CUT_APART:
                    problems.append(f"scene {number}: cut {name} follows a cut of the same stretch of the source video "
                                    f"({before[1]:g} s and {start:g} s): put a picture or a cut from elsewhere between them")
                before = cut
            else:
                before = None
    return problems


def speakers_named(data):
    """(where, value) of every "speaker" key of a story and of its scenes."""
    found = [("story", data["speaker"])] if "speaker" in data else []
    for number, scene in enumerate(data.get("scenes") or [], 1):
        if isinstance(scene, dict) and "speaker" in scene:
            found.append((f"scene {number}", scene["speaker"]))
    return found


def voice_warnings(data):
    """Default voice is VOICEVOX:青山龍星; Cinema v3.0 also supports AivisSpeech (`"speaker": "aivis:..."`)."""
    return [f'{where}: "speaker": {speaker!r} is not used: use 青山龍星 (default) or "aivis:<name>"'
            for where, speaker in speakers_named(data)
            if isinstance(speaker, str) and speaker.split("/")[0] not in ("", "青山龍星")
            and not speaker.strip().lower().startswith("aivis")]


def hook_warnings(data):
    """The hook rules of 21/11/2026 for a story with "fx" (owner: "quá dài rồi, chỉ nên để 3 dòng thôi, ảnh hook
    đầu không quá 5s"; 25/11/2026: "Cho phép kể hết ý chứ k ép xuống 3 dòng" → 4 rows): a quote is printed on at
    most 4 rows, so it has at most QUOTE_MOST characters; and the
    first picture stays at most 5 seconds, so a first scene read longer than that needs a second picture (about
    0.15 s a character). Also warns on magazine opening quotes that hide the core hook topic/figure of the title."""
    scenes = data.get("scenes")
    if not data.get("fx") or not isinstance(scenes, list) or not scenes or not isinstance(scenes[0], dict):
        return []
    if data.get("style") in TEXT_STYLES:   # the board frames and the post print no quote over a picture
        return []
    warnings = []
    for number, scene in enumerate(scenes, 1):
        for index, line in enumerate(scene.get("lines") or [], 1) if isinstance(scene, dict) else ():
            if isinstance(line, dict) and line.get("quote") and len(line.get("text") or "") > QUOTE_MOST:
                warnings.append(f"scene {number}, line {index}: a quote is printed on at most 4 rows, so at most "
                                f"{QUOTE_MOST} characters (this one has {len(line['text'])}): make the quote the first "
                                f"part of the sentence and give the rest as the next line, not a quote")
    first = scenes[0]
    photo = first.get("photo")
    count = len(photo) if isinstance(photo, list) else 1 if photo else 0
    lines = first.get("lines") if isinstance(first.get("lines"), list) else []
    chars = sum(len(line if isinstance(line, str) else line.get("text") or "") for line in lines
                if isinstance(line, (str, dict)))
    if count == 1 and chars * 0.15 > 5.5:
        warnings.append(f"scene 1: it is read about {round(chars * 0.15)} s and the hook picture stays at most 5 s: "
                        f"give the scene a second picture")
    if data.get("style") == "magazine" and lines and isinstance(lines[0], dict) and lines[0].get("quote"):
        qtext = lines[0].get("text") or ""
        title = data.get("title") or ""
        katakana_terms = [w for w in re.findall(r"[ァ-ヴー]{3,}", title) if w not in ("テレビ", "ニュース")]
        quoted_terms = re.findall(r"「([^」]{2,20})」", title)
        key_terms = quoted_terms + katakana_terms
        if key_terms and not any(term in qtext for term in key_terms):
            warnings.append(f"scene 1: in 'magazine' style a 'quote' line hides the scene headline, so the opening "
                            f"quote should explicitly name the title's core hook ({', '.join(key_terms[:3])})")
    warnings += number_problems(data)
    return warnings


KIROKU_WINDOW_FROM = "2026-12-12"   # channel 6's pictures in the 1:1 window (owner, 12/12/2026: "ổn, đưa lên đi")


def kiroku_warnings(data):
    """Check top title length on kiroku stories."""
    if data.get("style") != "kiroku":
        return []
    scenes = data.get("scenes")
    first = scenes[0] if isinstance(scenes, list) and scenes and isinstance(scenes[0], dict) else {}
    headline = first.get("headline") if isinstance(first.get("headline"), str) else ""
    if not data.get("masthead") and (len(headline.split("\n")) > 2 or len(headline.replace("\n", "")) > 32):
        return ["scene 1: its headline is the video's title at the top for the whole video: 2 rows of about 16 characters at most"]
    return []


def local_file_problems(data, path):
    """Refuse stage 'find' when 'searches' references local 'file:' / 'music:file:' assets not committed on main."""
    if not isinstance(data, dict) or data.get("stage", "find") != "find":
        return []
    repo_root = Path(__file__).resolve().parent.parent
    try:
        in_repo_stories = path.resolve().parent == (repo_root / "stories").resolve()
    except OSError:
        return []
    if not in_repo_stories or not (repo_root / "stories" / "media" / "music").is_dir():
        return []
    problems = []
    for idx, raw in enumerate(data.get("searches") or [], 1):
        if not isinstance(raw, str):
            continue
        s = raw.strip()
        rel = s[11:].strip() if s.startswith("music:file:") else (s[5:].strip() if s.startswith("file:") else "")
        if not rel:
            continue
        if not rel.startswith("stories/media/"):
            problems.append(f'search {idx}: local file search must point under stories/media/, got {rel!r}')
        elif not (repo_root / rel).is_file():
            mp4_source_ready = rel.lower().endswith(".mp4") and any(
                (repo_root / rel).with_suffix(ext).is_file()
                for ext in (".zu.txt", ".jpg", ".jpeg", ".png", ".webp")
            )
            if not mp4_source_ready:
                problems.append(f'search {idx}: missing local media file {rel!r} (commit the file under stories/media/ first, or keep "stage": "script" while waiting for illustrations)')
    return problems


def read(path):
    """Read and check a story; raises StoryError listing every problem."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise StoryError(f"{path}: not valid JSON: {error}") from None
    problems = validate(data, path.stem) + local_file_problems(data, path)
    if problems:
        raise StoryError(f"{path} has {len(problems)} problem(s):\n  - " + "\n  - ".join(problems))
    return data


JAPAN_DOMESTIC_STYLES = frozenset((
    "magazine", "koshitsu", "story", "jintai", "showa_cinema", "kiroku",
    "okane", "edo", "shoku", "jinja", "misuteri", "kotoba", "otona", "chiri",
))
META_WATERMARK_RE = re.compile(
    r"\b(?:pixta|shutterstock|getty\s*images|gettyimages|istock(?:photo)?|123rf|alamy|depositphotos|dreamstime)\b"
    r"|www\.i-ise\.com|opencage\.info",
    re.I,
)
FOREIGN_GEO_RULES: tuple[tuple[str, tuple[str, ...], re.Pattern[str]], ...] = (
    (
        "US/North America",
        ("アメリカ", "米国", "ホワイトハウス", "ワシントン", "ニューヨーク", "ハワイ", "マッカーサー", "GHQ", "米軍"),
        re.compile(
            r"\b(?:white\s*house|kitchenwhitehouse|memphis|tennessee|arkansas|texas|florida|california|chicago"
            r"|illinois|ohio|michigan|pennsylvania|virginia|interstate[\s_-]*\d+|911[\s_-]*dial(?:ed)?|99[\s_-]*ranch)\b",
            re.I,
        ),
    ),
    (
        "UK/Ireland",
        ("イギリス", "英国", "ロンドン", "アイルランド"),
        re.compile(
            r"\b(?:ireland|dublin|lincolnshire|united[\s_-]*kingdom|england|scotland|wales|british[\s_-]*museum)\b",
            re.I,
        ),
    ),
    (
        "Germany",
        ("ドイツ", "ベルリン", "アウトバーン"),
        re.compile(
            r"\b(?:bundesautobahn|autobahn|deutschland|germany|berlin|k[öo]ln|cologne|munich|m[üu]nchen|frankfurt|abfallkorb)\b",
            re.I,
        ),
    ),
    (
        "Sweden/Nordic/Finland",
        ("スウェーデン", "ストックホルム", "フィンランド", "ヘルシンキ", "北欧"),
        re.compile(r"\b(?:stockholm|sweden|gula[\s_-]*sidorna|gothenburg|finland|mikkeli|helsinki)\b", re.I),
    ),
    (
        "India/Russia/Soviet/SE-Asia",
        ("インド", "ソ連", "ロシア", "モスクワ", "インドネシア"),
        re.compile(
            r"\b(?:india|kakinada|mumbai|delhi|kolkata|soviet|ussr|moscow|russia|indonesia|bromo|java)\b",
            re.I,
        ),
    ),
    (
        "Europe (NL/IT/FR/ES)",
        ("オランダ", "イタリア", "フランス", "スペイン", "ヨーロッパ", "欧州"),
        re.compile(r"\b(?:netherlands|amsterdam|kringloop|boeken|lancia|fiat|paris|france|madrid|spain)\b", re.I),
    ),
    (
        "Africa/Central Asia",
        ("ウガンダ", "アフリカ", "タジキスタン", "中央アジア"),
        re.compile(
            r"\b(?:uganda|kenya|nigeria|tanzania|tajikistan|uzbekistan|kazakhstan|kyrgyzstan|afghanistan)\b",
            re.I,
        ),
    ),
)
WELLCOME_MUSEUM_RE = re.compile(r"(?<![A-Za-z])wellcome[\s_-]*(?:images|collection|library)(?![A-Za-z])", re.I)
FOREIGN_PROP_RE = re.compile(
    r"(?<![A-Za-z])(?:rca[\s_-]*630|petes?[\s_-]*dragon|one[\s_-]*power[\s_-]*strip[\s_-]*to[\s_-]*rule"
    r"|left[\s_-]*hand[\s_-]*drive|schuko|europlug|nema[\s_-]*5|california[\s_-]*driver)(?![A-Za-z])",
    re.I,
)
MODERN_XMAS_RE = re.compile(r"\bchristmas[\s_-]*gift\b", re.I)
FUSHIMI_INARI_RE = re.compile(r"fushimi[\s_-]*inari|伏見稲荷|senbon[\s_-]*torii|千本鳥居", re.I)
WRONG_ANTIDEPRESSANT_RE = re.compile(
    r"\b(?:paroxetine|paxil|fluoxetine|prozac|sertraline|zoloft|alprazolam|xanax|escitalopram|lexapro)\b"
    r"|パロキセチン|パキシル",
    re.I,
)
SHOWA_MODERN_STREET_META_RE = re.compile(
    r"\bcrossing[\s_-]*guards?\b"
    r"|\b(?:schoolkids?|randoseru|elementary[\s_-]*school)[^\n]{0,45}\b20[12][0-9]\b"
    r"|\b20[12][0-9]\b[^\n]{0,45}\b(?:schoolkids?|randoseru|crossing[\s_-]*guards?)\b",
    re.I,
)
EDO_WOODBLOCK_META_RE = re.compile(
    r"\b(?:hiroshige|hokusai|kuniyoshi|utamaro|ukiyo-?e|edo[\s_-]*period|meisho[\s_-]*edo[\s_-]*hyakkei)\b"
    r"|歌川広重|葛飾北斎|名所江戸百景",
    re.I,
)
SHOKU_FOREIGN_PACK_META_RE = re.compile(
    r"\b(?:bio[-_\s]*emmentaler|emmentaler|migros|rewe|edeka|aldi|lidl|carrefour|tesco|sainsbury|waitrose|monoprix|coop[\s_-]*naturaplan)\b",
    re.I,
)
EDO_COLD_ZARUSOBA_META_RE = re.compile(
    r"\b(?:togakushi[\s_-]*soba|zaru[\s_-]*soba|mori[\s_-]*soba)\b|戸隠そば|ざるそば",
    re.I,
)


def _story_text_blob(data: dict) -> str:
    parts = [str(data.get("title") or ""), str(data.get("masthead") or ""), str(data.get("kicker") or "")]
    for sc in data.get("scenes") or ():
        if not isinstance(sc, dict):
            continue
        for k in ("label", "headline", "value", "evidence", "era"):
            if isinstance(sc.get(k), str):
                parts.append(sc[k])
        for ln in sc.get("lines") or ():
            parts.append(ln if isinstance(ln, str) else str(ln.get("text") or ""))
    return " ".join(parts)


def pick_metadata_problems(data: dict, res: dict, pick_id: str, scene_num: int, story_blob: str | None = None) -> list[str]:
    """Check a resolved Wikimedia/search pick's metadata (`title`, `page`, `description`) against the story's
    channel, country setting, landmark identity, medical subject, and stock-watermark rules.
    When no authentic 100%-matching Japanese photo exists on Wikimedia, authors must generate a custom 9:16 AI
    illustration (`file:`) rather than picking a foreign/wrong-landmark/watermarked substitute."""
    if not isinstance(res, dict):
        return []
    page = str(res.get("page") or "")
    if page.startswith("local:"):
        return []
    title = str(res.get("title") or "")
    desc = str(res.get("description") or "")
    meta = f"{title} {page} {desc}"
    if not meta.strip():
        return []

    style_name = str(data.get("style") or "")
    blob = story_blob if story_blob is not None else _story_text_blob(data)
    out: list[str] = []

    wm = META_WATERMARK_RE.search(meta)
    if wm:
        out.append(
            f"scene {scene_num}: picture {pick_id} ({title!r}) carries stock/URL watermark marker {wm.group(0)!r}; "
            f"pick a clean Japanese asset or use a custom 9:16 AI illustration (file:)"
        )

    is_world_chiri = style_name == "chiri" and str((data.get("chiri") or {}).get("scope") or "").strip().lower() == "world"
    if style_name in JAPAN_DOMESTIC_STYLES and not is_world_chiri:
        for region_label, jp_allow, pat in FOREIGN_GEO_RULES:
            m = pat.search(meta)
            if m and not any(kw in blob for kw in jp_allow):
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) is a non-Japanese {region_label} asset "
                    f"(matched {m.group(0)!r}) on Japan-domestic style {style_name!r}; use an authentic Japanese "
                    f"asset or a custom 9:16 AI illustration (file:)"
                )
        fp = FOREIGN_PROP_RE.search(meta)
        if fp and not any(k in blob for k in ("アメリカ", "米国", "海外")):
            out.append(
                f"scene {scene_num}: picture {pick_id} ({title!r}) is a foreign Western appliance/media prop "
                f"({fp.group(0)!r}) on Japanese style {style_name!r}; use a custom 9:16 Japanese AI illustration (file:)"
            )
        if style_name == "edo" and MODERN_XMAS_RE.search(meta) and "クリスマス" not in blob:
            out.append(
                f"scene {scene_num}: picture {pick_id} ({title!r}) is a modern Christmas gift photo on Edo-period "
                f'style "edo"; use an authentic Edo artifact or custom 9:16 Edo AI illustration (file:)'
            )
        if WELLCOME_MUSEUM_RE.search(meta) and not any(k in blob for k in ("イギリス", "英国", "西洋")):
            out.append(
                f"scene {scene_num}: picture {pick_id} ({title!r}) is a Western Wellcome museum specimen on "
                f"Japanese style {style_name!r}; use a Japanese museum artifact or custom 9:16 AI illustration (file:)"
            )
        if style_name == "jintai":
            jm = JINTAI_BANNED_META_RE.search(meta)
            if jm:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) matches banned animal/otoscope/histology/foreign-plate "
                    f"asset {jm.group(0)!r} on Channel 3 'jintai'; use a custom 9:16 3D-glass human anatomy AI shot or jintai_zu"
                )

    if ("伊勢神宮" in blob or "出雲大社" in blob) and "伏見稲荷" not in blob and FUSHIMI_INARI_RE.search(meta):
        shrine_target = "伊勢神宮" if "伊勢神宮" in blob else "出雲大社"
        out.append(
            f"scene {scene_num}: picture {pick_id} ({title!r}) shows Kyoto's vermilion Fushimi Inari torii on a "
            f"{shrine_target} story (landmark mismatch); use authentic {shrine_target} imagery or a custom 9:16 AI illustration"
        )

    if style_name in ("jintai", "shoku") and any(k in blob for k in ("頭痛", "鎮痛", "痛み止め")):
        if not any(k in blob for k in ("抗うつ", "うつ病", "パロキセチン", "SSRI")):
            dm = WRONG_ANTIDEPRESSANT_RE.search(meta)
            if dm:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) shows antidepressant/psychotropic drug "
                    f"{dm.group(0)!r} on a painkiller/headache script; use a generic Japanese painkiller diagram or custom AI shot"
                )

    v41_meta = isinstance(data.get("date"), str) and data["date"] >= "2026-12-30" and not data.get("trial")
    if v41_meta:
        if style_name == "showa_cinema" and not any(k in blob for k in ("令和", "2010年代", "2020年代")):
            sm = SHOWA_MODERN_STREET_META_RE.search(meta)
            if sm:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) is a modern 2010s/2020s street/crossing-guard photo "
                    f"({sm.group(0)!r}) on Shōwa nostalgia style 'showa_cinema'; use authentic Shōwa archival media or a custom 9:16 Shōwa cinema shot (file:)"
                )
        if style_name in ("magazine", "showa_cinema") and "昭和" in blob and not any(k in blob for k in ("江戸", "浮世絵", "広重", "北斎", "明治")):
            em = EDO_WOODBLOCK_META_RE.search(meta)
            if em:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) is an Edo-period ukiyo-e woodblock print "
                    f"({em.group(0)!r}) on a Shōwa-era {style_name!r} story; use Shōwa-era photography or a custom Shōwa illustration (file:)"
                )
        if style_name == "shoku" and not any(k in blob for k in ("スイス", "フランス", "ドイツ", "ヨーロッパ", "欧州", "海外スーパー")):
            fm = SHOKU_FOREIGN_PACK_META_RE.search(meta)
            if fm:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) shows foreign European retail food packaging "
                    f"({fm.group(0)!r}) on Japanese supermarket style 'shoku'; use unbranded 5200K Japanese food macro (file:) or a JAS back-label card"
                )
        if style_name == "edo" and any(k in blob for k in ("夜鳴きそば", "夜鷹そば", "温そば", "かけそば")) and not any(k in blob for k in ("ざるそば", "戸隠", "盛りそば")):
            zm = EDO_COLD_ZARUSOBA_META_RE.search(meta)
            if zm:
                out.append(
                    f"scene {scene_num}: picture {pick_id} ({title!r}) shows modern cold zaru/Togakushi soba ({zm.group(0)!r}) "
                    f"on an Edo hot 夜鳴きそば story; use hot broth yatai soba imagery or a custom Edo illustration (file:)"
                )

    return out


def found_pictures(data, pictures):
    """The pictures of the find index by pick ("k-n"), after checking the picks still match the searches."""
    index_path = Path(pictures) / "index.json" if pictures else None
    if not index_path or not index_path.exists():
        return None
    groups = {group["k"]: group for group in json.loads(index_path.read_text(encoding="utf-8"))}
    searches = data.get("searches", [])
    problems = []
    enforce_unique_page = isinstance(data.get("date"), str) and data["date"] >= "2026-12-16" and not data.get("trial")
    enforce_meta_guard = isinstance(data.get("date"), str) and data["date"] >= CINEMA_V3_FROM and not data.get("trial")
    story_blob = _story_text_blob(data) if enforce_meta_guard else ""
    seen_still_pages = {}
    for number, scene in enumerate(data["scenes"], 1):
        for item in picks_of(scene):
            pick = item["pick"]
            k, n = map(int, PICK.match(pick).groups())
            group = groups.get(k)
            if group is None:
                problems.append(f"scene {number}: picture {pick}: search {k} has not been run yet (stage find)")
            elif group["query"] != searches[k - 1]:
                problems.append(f"scene {number}: picture {pick} was found by search {k} = {group['query']!r}, but "
                                f"searches[{k}] in the story is now {searches[k - 1]!r}. Searches must only be "
                                "appended; put the old search back or pick again after a new find")
            elif group.get("error") and not group["results"]:
                problems.append(f"scene {number}: picture {pick}: search {k} failed ({group['error']})")
            elif group.get("unusable"):
                problems.append(f"scene {number}: picture {pick}: search {k} cannot be used as written "
                                f"({group['unusable']}); append another search")
            elif n > len(group["results"]):
                problems.append(f"scene {number}: picture {pick} is not among the {len(group['results'])} "
                                f"pictures found by search {k}")
            else:
                res = group["results"][n - 1]
                is_clip = bool(res.get("clip") or res.get("kind") == "video" or str(res.get("file", "")).endswith(".mp4"))
                if "start" in item and not is_clip:
                    problems.append(f'scene {number}: picture {pick} has "start", but it is a still picture, not a clip')
                elif is_clip and item.get("start", 0) >= res.get("seconds", 999):
                    problems.append(f'scene {number}: picture {pick}: "start" {item["start"]} is past the end of the '
                                    f'clip ({res["seconds"]} s)')
                elif enforce_unique_page and not is_clip:
                    res_key = (res.get("page") or res.get("title") or "").strip()
                    if res_key and res_key in seen_still_pages:
                        prev_sc, prev_pick = seen_still_pages[res_key]
                        problems.append(f"scene {number}: picture {pick} resolves to the same still image "
                                        f"({res.get('title') or res_key!r}) already picked as {prev_pick} in scene {prev_sc}")
                    elif res_key:
                        seen_still_pages[res_key] = (number, pick)
                if enforce_meta_guard:
                    problems.extend(pick_metadata_problems(data, res, pick, number, story_blob=story_blob))
    if isinstance(data.get("music"), dict):
        k, n = map(int, PICK.match(data["music"]["pick"]).groups())
        group = groups.get(k)
        if group is None or not group["results"] or n > len(group["results"]):
            problems.append(f"music {data['music']['pick']}: not among the files found by search {k} (stage find)")
    if problems:
        raise StoryError(f"{len(problems)} pick problem(s):\n  - " + "\n  - ".join(problems))
    return {f"{k}-{number}": result for k, group in groups.items()
            for number, result in enumerate(group["results"], 1)}


def without_picture(data):
    is_chiri = data.get("style") == "chiri"
    is_rekishi = data.get("style") == "rekishi"
    return [(number, scene.get("label", ""), "value" in scene)
            for number, scene in enumerate(data["scenes"], 1)
            if "photo" not in scene
            and not (is_chiri and scene.get("map"))
            and not (is_rekishi and isinstance(scene.get("rekishi"), dict) and scene["rekishi"].get("map"))]


def report_without_picture(data):
    missing = without_picture(data)
    if data.get("style") in TEXT_STYLES and len(missing) == len(data["scenes"]):
        print("No pictures: the board or the stage of the frame is drawn by the machine.")
        return
    if not missing:
        print("Every scene has a picture (or satellite map).")
        return
    print(f"{len(missing)} scene(s) without a picture (text card) — tell the owner which and why:")
    for number, label, has_value in missing:
        print(f"  scene {number} {label}" + ("" if has_value else "  (no value: not a pure-figure scene)"))


def toned(image, tone):
    """Old-photograph tones: "sepia" (warm brown, as old prints), "mono" (black and white), "color" (as it is)."""
    if tone == "color":
        return image
    grey = ImageOps.autocontrast(image.convert("L"), cutoff=1)
    if tone == "mono":
        return grey.convert("RGB")
    return ImageOps.colorize(grey, black="#1d130a", mid="#8c6c47", white="#f6e8cb")


TRIAL_NAME = re.compile(r"(^|-)(thu|mau|test|demo)(-|$)", re.I)


def is_trial(data, path):
    """A trial or sample video (common rule 2's exception): "trial": true, or a story name with thu, mau, test or demo
    (the trials of this repo are named so: 2026-11-30-thu-jidai-takamatsu, mau-boj). The 61-second rule does not stop it."""
    return data.get("trial") is True or bool(TRIAL_NAME.search(Path(path).stem))


def load_story(path, pictures=None):
    data = read(path)
    found = found_pictures(data, pictures)
    music = None
    if data.get("music"):
        if found is None:
            raise StoryError("the story has music, but no find folder with index.json was given (--pictures)")
        entry = found[data["music"]["pick"]]
        music = Music(str(Path(pictures) / entry["file"]), entry["title"].removeprefix("File:"), entry["page"],
                      entry.get("artist") or "Wikimedia Commons", entry.get("license", ""),
                      float(data["music"].get("volume", 1.0)), float(data["music"].get("start", 0.0)))
    pace = data.get("pace") or {}
    eff_speaker = data.get("speaker", "")
    if data.get("style") == "rekishi" and not eff_speaker:
        from .rekishi import get_theme as _rekishi_theme
        eff_speaker = _rekishi_theme(data).get("default_speaker", "")
    release = Release(data.get("source_url", ""), data["title"], date.fromisoformat(data["date"]),
                      data.get("source", ""), (), data.get("style", "news"), data.get("kicker", ""), music,
                      float(pace.get("speed", 0.96)), float(pace.get("line_pause", 0.0)),
                      float(pace.get("scene_pause", 0.0)), data.get("fx"), float(data.get("voice", 1.0)),
                      data.get("masthead", ""), eff_speaker, data.get("host"),
                      tuple(data.get("keywords") or ()), is_trial(data, path),
                      {"cast": dict(data.get("cast") or {}), "clock": data.get("clock"),
                       "max_seconds": data.get("max_seconds"),
                       "chiri": data.get("chiri"),
                       "rekishi": data.get("rekishi"),
                       "scene_maps": [s.get("map") for s in data["scenes"]],
                       "scene_neons": [s.get("neon") for s in data["scenes"]],
                       "scene_uras": [s.get("ura") for s in data["scenes"]],
                       "scene_yaseis": [s.get("yasei") for s in data["scenes"]],
                       "scene_okanes": [s.get("okane") for s in data["scenes"]],
                       "scene_tabis": [s.get("tabi") for s in data["scenes"]],
                       "scene_kagakus": [s.get("kagaku") for s in data["scenes"]],
                       "scene_jintais": [s.get("jintai") for s in data["scenes"]],
                       "scene_koshitsus": [s.get("koshitsu") for s in data["scenes"]],
                       "scene_rekishis": [s.get("rekishi") for s in data["scenes"]],
                       "scene_misuteris": [s.get("misuteri") for s in data["scenes"]],
                       "scene_fushis": [s.get("fushi") for s in data["scenes"]],
                       "line_rubies": [tuple(str(ln.get("ruby") or "") if isinstance(ln, dict) else ""
                                             for ln in s["lines"]) for s in data["scenes"]],
                       "line_yellows": [tuple(bool(isinstance(ln, dict) and (ln.get("yellow") or ln.get("strong")))
                                              for ln in s["lines"]) for s in data["scenes"]],
                       "line_strongs": [tuple(bool(isinstance(ln, dict) and ln.get("strong"))
                                              for ln in s["lines"]) for s in data["scenes"]]})
    report_without_picture(data)
    beats, photos = [], {}
    for index, scene in enumerate(data["scenes"]):
        lines = [line if isinstance(line, str) else line["text"] for line in scene["lines"]]
        say = [line if isinstance(line, str) else line.get("say", line["text"]) for line in scene["lines"]]
        picks = picks_of(scene)
        visual = "photo" if picks else "data" if scene.get("value") else "document"
        posts = tuple((line["who"].strip(), line.get("post"), line.get("reply"), line.get("tag", ""),
                       bool(line.get("strong"))) if isinstance(line, dict) and line.get("who") else None
                      for line in scene["lines"])
        beats.append(Beat(scene.get("label", "ニュース"), scene.get("headline", ""), tuple(lines), visual,
                          scene.get("value", ""), scene.get("evidence", ""), tuple(say) if say != lines else (),
                          scene.get("cut", ""), scene.get("why", ""), scene.get("era", ""),
                          tuple(number for number, line in enumerate(scene["lines"])
                                if isinstance(line, dict) and line.get("quote")), scene.get("speaker", ""),
                          tuple(scene.get("points") or ()),
                          tuple(line.get("sound", "") if isinstance(line, dict) else "" for line in scene["lines"])
                          if any(isinstance(line, dict) and line.get("sound") for line in scene["lines"]) else (),
                          posts if any(posts) else (),
                          tuple(line.get("voice_role", "") if isinstance(line, dict) else "" for line in scene["lines"])
                          if any(isinstance(line, dict) and line.get("voice_role") for line in scene["lines"]) else ()))
        if picks:
            if found is None:
                raise StoryError(f"Scene {index + 1} picks picture {picks[0]['pick']}, but no find folder with "
                                 "index.json was given (--pictures)")
            photos[index] = []
            for order, pick in enumerate(picks):
                entry = found[pick["pick"]]
                # "xpost": the line it pops in with; "kiroku"/"chiri"/UNCOVERED_STYLES: only when the pick names one
                line = pick.get("line", -1 if data.get("style") in ("kiroku", "chiri", *UNCOVERED_STYLES) else order * len(lines) // len(picks))
                tone = pick.get("tone", "color")
                if entry.get("clip"):   # a clip of the repository (file:…mp4, news/clips.py)
                    clip = Clip(Path(pictures) / entry["clip"], pick.get("start", 0.0))
                    image = toned(clip.at(0.0).copy(), tone)
                    if "fit" in pick:
                        image.info["explicit_fit"] = pick["fit"]
                    photos[index].append(Photo(image, entry["page"], entry["title"].removeprefix("File:"),
                                               entry.get("artist") or "Wikimedia Commons", entry.get("license", ""),
                                               entry.get("license_url", ""), tuple(pick.get("focus", (0.5, 0.5))),
                                               pick.get("fit", "cover"), pick.get("move", ""), False,
                                               clip=clip, tone=tone, role=pick.get("role", ""), line=line, note=pick.get("note", "")))
                    continue
                if entry["file"].endswith(".mp4"):   # a clip: cut to the picture box of the frame, around its focus
                    from .render import STAGE_4_3_H, W, box_height
                    fw = 1920 if release.style == "rekishi" else W
                    fh = box_height(release.style)
                    if (release.style in ("koshitsu", "edo", "kagaku", "jintai", "shoku", "jinja", "tabi")
                            and pick.get("fit") != "cover"
                            and float(entry.get("width") or 1920) > float(entry.get("height") or 1080) * 0.88):
                        fh = STAGE_4_3_H
                    def_foc = (0.5, 0.34) if release.style == "yasei" else (0.5, 0.5)
                    foc_t = tuple(pick.get("focus", def_foc))
                    is_yasei_contain = (release.style == "yasei" and pick.get("fit") == "contain")
                    footage = Footage(Path(pictures) / entry["file"], float(pick.get("start", 0.0)),
                                      float(pick.get("seconds", 6.0)) + 0.6, fw, fh,
                                      foc_t,
                                      None if tone == "color" else lambda picture, tone=tone: toned(picture, tone),
                                      contain=is_yasei_contain)
                    f_img = footage.frame(len(footage.files) // 2)
                    if "fit" in pick:
                        f_img.info["explicit_fit"] = pick["fit"]
                    photos[index].append(Photo(f_img, entry["page"],
                                               entry["title"].removeprefix("File:"),
                                               entry.get("artist") or "Wikimedia Commons", entry.get("license", ""),
                                               entry.get("license_url", ""), foc_t, pick.get("fit", "cover"),
                                               pick.get("move", "") if release.style in ("yasei", "okane") else "hold", False,
                                               footage, role=pick.get("role", ""), line=line, note=pick.get("note", "")))
                    continue
                with Image.open(Path(pictures) / entry["file"]) as original:
                    image = ImageOps.exif_transpose(original).convert("RGB")
                source = ()
                if (data.get("fx") or {}).get("enhance") and pick.get("enhance", True):
                    from .enhance import enhanced   # lit, and enlarged by the model when it is small
                    source, image = image.size, enhanced(image)
                image = toned(image, tone)
                if "fit" in pick:
                    image.info["explicit_fit"] = pick["fit"]
                is_local_png_card = (
                    release.style == "yasei"
                    and str(entry.get("file") or "").lower().endswith(".png")
                    and "kept in the repository:" in str(entry.get("description") or "")
                )
                def_fit = "contain" if is_local_png_card else "cover"
                def_depth = False if is_local_png_card else True
                photos[index].append(Photo(image, entry["page"], entry["title"].removeprefix("File:"),
                                           entry.get("artist") or "Wikimedia Commons", entry.get("license", ""),
                                           entry.get("license_url", ""), tuple(pick.get("focus", (0.5, 0.5))),
                                           pick.get("fit", def_fit), pick.get("move", ""), pick.get("depth", def_depth),
                                           source=source, role=pick.get("role", ""), note=pick.get("note", ""),
                                           line=line))
    return release, beats, photos


DONE_LIST = Path(__file__).resolve().parent.parent / "DA-LAM.md"


def done_warnings(path):
    """A story that goes to its render stands in DA-LAM.md, the list of every video made (owner, 26/11/2026: the
    videos are deleted from GitHub once saved, "nhưng lưu cái gì lại để khỏi dựng nhầm 1 video 2 lần"): the list is
    what keeps a story from being told twice. A sample or a trial (mau-…, …-test-…, …-thu-…) is not listed."""
    name = Path(path).stem
    if name.startswith("mau-") or "-test-" in name or "-thu-" in name:
        return []
    try:
        if json.loads(Path(path).read_text(encoding="utf-8")).get("stage") != "render":
            return []
        listed = f"`{name}`" in DONE_LIST.read_text(encoding="utf-8")
    except (OSError, ValueError, AttributeError):
        return []
    return [] if listed else [f"this story is not in {DONE_LIST.name} (the list of every video made): add its line "
                              f"to its kind's table in this push, so that no story is told twice"]


def review_warnings(data):
    """"review": "<passed>/<pictures>" is the record of the picture review (tools/review_picks.py): it counts every
    pick of the story, all of them passed."""
    review = data.get("review")
    if not isinstance(review, str) or not re.fullmatch(r"\d+/\d+", review):
        return []
    passed, counted = (int(value) for value in review.split("/"))
    picked = sum(len(picks_of(scene)) for scene in data.get("scenes", []) if isinstance(scene, dict))
    said = []
    if counted != picked:
        said.append(f'"review" counts {counted} pictures, the story picks {picked}: review the picks again '
                    f'(tools/review_picks.py)')
    if passed != counted:
        said.append(f'"review" says {passed} of {counted} pictures passed: every pick passes before the render')
    return said


def caption_v51_problems(cap_text, data=None):
    """Cinema v5.1 native TikTok Japan caption gate (active from 2027-01-01):
    blocks internal filename bot-leaks (`credits.txt`), caps hashtags at 4-6 focused Japanese tags,
    and prevents cross-channel template copy-paste bugs."""
    found = []
    txt = cap_text or ""
    if "credits.txt" in txt.lower():
        found.append(
            "caption: Cinema v5.1 bans leaking internal filename 'credits.txt' in public TikTok captions "
            "(write clean native Japanese attribution like '画像出典: イメージ画像・公的資料より作成')"
        )
    tags = re.findall(r"#[^\s#]+", txt)
    if len(tags) > 6:
        found.append(f"caption: Cinema v5.1 caps hashtags at 4–6 focused Japanese search tags (got {len(tags)})")
    if isinstance(data, dict) and data.get("style") == "chiri":
        scope = str((data.get("chiri") if isinstance(data.get("chiri"), dict) else {}).get("scope") or "").strip().lower()
        if scope == "world" and "あなたの県" in txt:
            found.append(
                "caption: Channel 11 world-map caption contains domestic phrase 'あなたの県' "
                "(replace with a world/country/map comment question)"
            )
    return found


def caption_hashtag_problems(cap_text):
    """Ban #shorts and zero-search frame-seal hashtags (e.g. #皇室の物語, #原材料チェック, #神社の作法) in posting captions."""
    found = []
    tokens = re.findall(r"#[^\s#]+", cap_text or "")
    for tag in tokens:
        if tag.lower() == "#shorts":
            found.append("'#shorts' is banned since 14/12/2026 (use 4 fixed channel tags + 1-2 topic tags)")
        elif tag in BANNED_CAPTION_HASHTAGS:
            found.append(f"frame seal hashtag {tag!r} is banned (zero TikTok search volume; use broad Japanese search tags instead)")
    return found


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python -m news.custom stories/<name>.json [<find folder>]")
    try:
        data = read(sys.argv[1])
        if len(sys.argv) == 3:
            if found_pictures(data, sys.argv[2]) is None:
                print(f"note: no index.json in {sys.argv[2]}; picks not checked against the find results")
    except StoryError as error:
        sys.exit(f"error: {error}")
    report_without_picture(data)
    for warning in voice_warnings(data) + hook_warnings(data) + kiroku_warnings(data) + done_warnings(sys.argv[1]) + review_warnings(data):
        print(f"warning: {warning}")
    caption = caption_path(sys.argv[1])
    if caption.exists():
        problems = check_caption(caption)
        if isinstance(data.get("date"), str) and data["date"] >= "2026-12-16" and not data.get("trial"):
            cap_text = caption.read_text(encoding="utf-8", errors="ignore")
            problems += [f"{caption}: {p}" for p in k1_safety_problems(data, extra_text=cap_text) if p.startswith("caption:")]
            if data.get("style") == "koshitsu":
                problems += [f"{caption}: {p}" for p in koshitsu_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in ura_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in showa_cinema_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in edo_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in shoku_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in jinja_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in misuteri_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in tabi_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in jintai_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in kotoba_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in chiri_problems(data, extra_caption=cap_text) if p.startswith("caption:")]
            problems += [f"{caption}: {p}" for p in caption_hashtag_problems(cap_text)]
            if data["date"] >= CINEMA_V5_1_FROM:
                problems += [f"{caption}: {p}" for p in caption_v51_problems(cap_text, data)]
        if problems:
            sys.exit("error: " + "\n  - ".join([f"{len(problems)} caption problem(s):"] + problems))
        print(f"{caption}: OK")
    else:
        print(f"note: no posting caption yet ({caption}); write it before the closing comment")
    print(f"{sys.argv[1]}: OK")


if __name__ == "__main__":
    main()
