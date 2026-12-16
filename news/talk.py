"""The board frames (owner, 8/12/2026): "bbs", a thread board (channel 7), and "2ch", a family story told by its
speakers (channels 12 and 13). Vertical 1080x1920, large gothic type for a reader of middle age on a phone.

What stands on the screen, top to bottom: the title of the thread (the story's "masthead", its keywords in colour),
in "2ch" a picture window when the story has pictures, the board, and under it one or two rows for the narrator.
The board fills post by post: a line that carries "who" puts its words on the board at the moment the voice reaches
them (the 「…」 parts of the line; the whole line when it has none or is nothing else; or the line's own "post"), the
newest post at the foot in a bright box, the older ones moving up. A line without "who" is the narrator's: it is read
as a caption under the board, and before the first post it stands big on the empty board (the hook).

"bbs": a pastel page, a green board, each post numbered 「3：名無しさん」, the thread starter in red. "2ch": a navy
page, a cream board, each speaker a round mark and a name plate in their own colour ("cast" gives the colours).
One voice reads everything (common rule 21): the speakers are told apart by what is seen.
"""
from dataclasses import dataclass, field
from functools import lru_cache
import re

from PIL import Image, ImageDraw, ImageFilter

from . import render as R

QUOTED = re.compile(r"「([^「」]+)」")
ONLY_MARKS = re.compile(r"^[\s。、．，！？!?…・]*$")
LEADS = ("スレ主", "イッチ", "投稿者", "主", "1")          # the names of the one who started the thread
CROWD = ("スレ民", "名無し", "名無しさん", "住民", "コメント")   # the others on the board, all in one quiet colour
PALETTE = ("#c62828", "#2e7d32", "#6a1b9a", "#ef6c00", "#00838f", "#5d4037", "#ad1457")
LEAD_BLUE, CROWD_GREY = "#1565c0", "#546e7a"
SLIDE, FADE = 0.35, 0.18        # seconds: the board moving up for a new post, the post coming in
EDGE = 84                       # pixels: the older posts fade into the board at its top once it has moved up
OPENING = 0.12                  # seconds: what starts before this opens the video and is drawn whole at once
X, PANEL_W, FOOT = 40, 1000, 1535    # the legacy scrolling board: its left edge, its width, its foot
PIC_STAGE_FOOT, PIC_PANEL_FOOT = 1190, 1736   # Kiểu 1 2ch: large 4:3 upper stage + spacious lower dialogue card
CAPTION_Y, CAPTION_SIZE = 1628, 62   # the narrator's rows under the legacy scrolling board
PICTURE = (355, 695)                 # fallback tuple before setup() computes exact title_foot

LOOKS = {
    "bbs": dict(page=("#fff3d4", "#ffdce8", "#d9ecff"), title="#141414", title_edge="#ffffff", mark="#e0262c",
                bar="#2f9e52", bar_text="#ffffff", board="#fffdf6", edge="#2f9e52", ink="#161616", name="#1d8a3c",
                lead="#d8262c", rule="#d9d2bf", now="#ffffff", now_edge="#ff8a00", reply="#1565c0",
                caption="#141414", caption_edge="#ffffff", body=58),
    "2ch": dict(page=("#13213a", "#0c1526", "#0a111f"), title="#ffffff", title_edge="#050a14", mark="#ffd84a",
                bar="#c62828", bar_text="#ffffff", board="#f6f1e3", edge="#28374f", ink="#141414", name="#1d8a3c",
                lead=LEAD_BLUE, rule="#d5cdb8", now="#ffffff", now_edge="#ffb300", reply="#1565c0",
                caption="#ffffff", caption_edge="#050a14", body=56),
}


@dataclass
class Post:
    number: int
    who: str
    words: str
    start: float
    reply: object = None
    tag: str = ""
    strong: bool = False
    colour: str = "#1d8a3c"
    top: int = 0
    height: int = 0


@dataclass
class Board:
    kind: str = "bbs"
    pictures: bool = False
    area: tuple = (0, 0, 0, 0)      # where the posts stand: left, top, width, height
    posts: list = field(default_factory=list)
    cues: list = field(default_factory=list)   # per caption: (the whole line, True when on board, line_start)
    last: object = None             # the last picture shown ("2ch": a scene without one keeps it)


BOARD = Board()


def look():
    return LOOKS[BOARD.kind]


@lru_cache(maxsize=64)
def _rounded_2ch_face(size):
    from pathlib import Path
    from PIL import ImageFont
    root = Path(__file__).resolve().parent.parent
    for candidate in ("fonts/MPLUSRounded1c-ExtraBold.ttf", "fonts/MPLUS1p-Black.ttf"):
        p = root / candidate
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return R.face_of("Sans", size, True)


def face(size):
    if BOARD.kind == "2ch":
        return _rounded_2ch_face(size)
    return R.face_of("Sans", size, True)


def fit(value, width, largest, most, smallest):
    """The text on at most `most` rows, in the largest gothic size that allows it: (rows, size)."""
    for size in range(largest, smallest - 1, -2):
        rows = R.wrap_lines(value, width, face(size))
        if len(rows) <= most:
            break
    return rows, size


# --- what a line puts on the board

def words_of(line, info):
    """The posts of a line: ([(words, the character of the line where they start)], whole) — `whole`: the line is
    nothing but its posts, so no caption is printed for it."""
    who, post, _, _, _ = info
    quoted = [(found.group(1), found.start()) for found in QUOTED.finditer(line)]
    whole = not quoted or bool(ONLY_MARKS.match(QUOTED.sub("", line)))
    if post:
        given = [post] if isinstance(post, str) else list(post)
        places = [line.find(words) for words in given]
        return [(words.strip(), place if place >= 0 else round(len(line) * index / len(given)))
                for index, (words, place) in enumerate(zip(given, places))], whole
    if quoted:
        return quoted, whole
    return [(line.strip().rstrip("。"), 0)], True


def colour_of(who, cast, seen):
    if who in cast:
        return cast[who]
    if BOARD.kind == "bbs":
        return look()["lead"] if who in LEADS else look()["name"]
    if who in LEADS:
        return LEAD_BLUE
    if who in CROWD:
        return CROWD_GREY
    if who not in seen:
        seen[who] = PALETTE[len(seen) % len(PALETTE)]
    return seen[who]


def setup(release, pictures):
    """Choose the board of the story and where its parts stand (before the scenes are laid out)."""
    global BOARD
    kind = R.style.talk
    BOARD = Board(kind=kind, pictures=bool(pictures) and kind == "2ch")
    title_foot = title_block(release)[1]
    window = PICTURE
    if BOARD.pictures:   # Kiểu 1: flush 4:3 stage under the crimson title rule + spacious lower dialogue card
        win_top = title_foot + 6
        window = (win_top, PIC_STAGE_FOOT - win_top)
        top = PIC_STAGE_FOOT + 18
        panel_foot = PIC_PANEL_FOOT
    else:
        top = title_foot + 24
        panel_foot = FOOT
    head = 86 if kind == "bbs" else 0   # the green bar of the board
    BOARD.area = (X + 14, top + head + 12, PANEL_W - 28, panel_foot - top - head - 24)
    R.BOXES["talk"] = window
    page.cache_clear()
    card.cache_clear()


def prepare(beats, release, captions, intervals):
    """For the video: the posts with the moment each one appears, and for each caption its line and whether the
    line is all on the board."""
    lines, number = {}, 0
    for scene, beat in enumerate(beats):
        for index, line in enumerate(beat.lines):
            chunks = R.caption_chunks(line)
            lines[scene, index] = (chunks, captions[number:number + len(chunks)])
            number += len(chunks)
    matched = number == len(captions)

    def times(scene, index, at):
        chunks, cues = lines[scene, index]
        if not matched or not cues:   # the captions do not follow the lines: an equal share of the scene's time
            start = intervals[scene - 1][1] if scene else 0.0
            return start + (intervals[scene][1] - start) * index / max(1, len(beats[scene].lines))
        passed = 0
        for chunk, cue in zip(chunks, cues):
            length = len(chunk.replace("\n", ""))
            if at < passed + length or cue is cues[-1]:
                return cue.start + (cue.end - cue.start) * min(1.0, max(0.0, (at - passed) / max(1, length)))
            passed += length

    fill(beats, release, times)
    BOARD.cues = []
    for scene, beat in enumerate(beats):
        for index, line in enumerate(beat.lines):
            info = beat.posts[index] if beat.posts else None
            whole = bool(info) and words_of(line, info)[1]
            chunks, cues = lines[scene, index]
            line_start = cues[0].start if (matched and cues) else times(scene, index, 0)
            BOARD.cues += [(line, whole, line_start)] * len(chunks)
    if not matched:
        BOARD.cues = [("", False, 0.0)] * len(captions)


def prepare_stills(beats, release):
    """For the stills: every line lasts one made-up second; line n of the story starts at second n."""
    order = {}
    for scene, beat in enumerate(beats):
        for index in range(len(beat.lines)):
            order[scene, index] = len(order)
    fill(beats, release, lambda scene, index, at: order[scene, index] + 0.5 * at / max(1, len(beats[scene].lines[index])))
    return order


# --- the page

def title_rows(release):
    title = (release.masthead or "").strip()
    if not title:
        return [], 0
    largest = 92 if BOARD.kind == "bbs" else (72 if BOARD.pictures else 76)
    return fit(title, 1000 if BOARD.pictures else 980, largest, 3 if BOARD.kind == "bbs" else 2, 48)


def title_block(release):
    """Top and foot of the title at the head of the page."""
    rows, size = title_rows(release)
    if BOARD.kind == "bbs":
        return 150, 150 + (len(rows) * (size + 22) + 20 if rows else 0)
    if BOARD.pictures:
        return 122, 122 + 74 + (len(rows) * (size + 14) + 18 if rows else 10)
    return 130, 130 + 86 + (len(rows) * (size + 18) + 26 if rows else 10)   # the tag, then the title


@lru_cache(maxsize=2)
def gradient(colours):
    small = Image.new("RGB", (1, 3))
    small.putdata([tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) for colour in colours])
    return small.resize((R.W, R.H), Image.Resampling.BICUBIC)


def marked_row(draw, x, y, row, font, fill, mark, edge=None, stroke=0):
    """One row from `x`, the story's keywords in `mark`; the outline of the whole row first."""
    place = []
    for words, keyword in R.marked_spans(row):
        place.append((x, words, keyword))
        x += font.getlength(words)
    if stroke:
        for at, words, _ in place:
            draw.text((at, y), words, font=font, fill=edge, stroke_width=stroke, stroke_fill=edge)
    for at, words, keyword in place:
        draw.text((at, y), words, font=font, fill=mark if keyword else fill)


@lru_cache(maxsize=2)
def page(masthead, kicker):
    """What never moves: the page, the title of the thread, the empty board."""
    colours = look()
    image = gradient(colours["page"]).copy()
    draw = ImageDraw.Draw(image)

    class Named:   # title_rows reads the title from a release
        pass
    named = Named()
    named.masthead = masthead
    rows, size = title_rows(named)
    top, foot = title_block(named)
    if BOARD.kind == "2ch":
        draw.rectangle((0, 0 if BOARD.pictures else top - 20, R.W, foot), fill="#0a111f")
        draw.rectangle((0, foot, R.W, foot + 6), fill=colours["bar"])
        tag = kicker or "2chスカッと"
        tag_face = face(40 if BOARD.pictures else 44)
        tag_h = 58 if BOARD.pictures else 66
        width = round(tag_face.getlength(tag)) + 52
        draw.rounded_rectangle((R.W // 2 - width // 2, top, R.W // 2 + width // 2, top + tag_h), radius=10, fill=colours["bar"])
        draw.text((R.W // 2, top + tag_h // 2), tag, font=tag_face, fill=colours["bar_text"], anchor="mm")
        y = top + (74 if BOARD.pictures else 86)
        step = size + (14 if BOARD.pictures else 18)
    else:
        y, step = top, size + 22
    for row in rows:
        font = face(size)
        marked_row(draw, R.W / 2 - font.getlength(row) / 2, y, row, font, colours["title"], colours["mark"],
                   colours["title_edge"], 10 if BOARD.kind == "bbs" else 7)
        y += step
    if BOARD.pictures:
        draw.rectangle((0, PIC_STAGE_FOOT, R.W, PIC_STAGE_FOOT + 5), fill="#ffb300")
    left, area_top, width, height = BOARD.area
    panel_foot = PIC_PANEL_FOOT if BOARD.pictures else FOOT
    panel = (X, area_top - 12 - (86 if BOARD.kind == "bbs" else 0), X + PANEL_W, panel_foot)
    shadow = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((panel[0] + 4, panel[1] + 10, panel[2] + 4, panel[3] + 12), radius=30,
                                             fill=(0, 0, 0, 120 if BOARD.pictures else 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    image.paste(shadow, (0, 0), shadow)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(panel, radius=28, fill=colours["board"], outline=colours["edge"], width=5)
    if BOARD.kind == "bbs":   # the green bar of the board, with its name
        draw.rounded_rectangle((panel[0], panel[1], panel[2], panel[1] + 86), radius=28, fill=colours["bar"])
        draw.rectangle((panel[0], panel[1] + 50, panel[2], panel[1] + 86), fill=colours["bar"])
        draw.text((panel[0] + 34, panel[1] + 43), kicker or "掲示板", font=face(46), fill=colours["bar_text"], anchor="lm")
    return image


def layout(beat, release, has_photo, demo):
    return page(release.masthead or "", release.kicker or ""), Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0)), []


# --- the posts

def rows_of(post, size, width):
    return R.wrap_lines(post.words, width, face(size))


def role_chip_of(who: str, strong: bool = False, tag: str = "") -> tuple[str, str, str]:
    """(label, bg_hex, fg_hex) contextual role badge next to the speaker name on 2ch cards (replaces buggy who[:1])."""
    if tag:
        return tag, "#28374f", "#ffffff"
    if strong:
        return "大逆転", "#d8262c", "#fff59d"
    w = (who or "").strip()
    if w in ("イッチ", "投稿者", "主"):
        return "スレ主", "#e3f2fd", "#0d47a1"
    if w == "スレ主":
        return "", "", ""
    if any(k in w for k in ("スレ民", "名無し", "住民", "コメント")):
        return "ネットの声", "#eceff1", "#37474f"
    if any(k in w for k in ("義母", "姑", "トメ", "義父")):
        return "義実家", "#ffebee", "#b71c1c"
    if any(k in w for k in ("兄嫁", "義姉", "義妹")):
        return "義理の親族", "#f3e5f5", "#4a148c"
    if any(k in w for k in ("兄", "長男", "姉", "弟")):
        return "親族", "#fbe9e7", "#bf360c"
    if any(k in w for k in ("夫", "旦那")):
        return "夫", "" if w == "夫" else "#e8f5e9", "#1b5e20"
    if any(k in w for k in ("私", "妹", "嫁", "妻", "娘")):
        return "相談者", "#e3f2fd", "#0d47a1"
    return "", "", ""


@lru_cache(maxsize=512)
def card(number, now):
    """Post `number` as it stands on the board; `now`: the newest post, in a bright box."""
    post = PENDING[number]
    colours = look()
    width = BOARD.area[2]
    two = BOARD.kind == "2ch"
    kieu1 = two and BOARD.pictures
    pad = 30 if kieu1 else 26
    head = 80 if kieu1 else 74
    text_left = 34 if kieu1 else 30
    inner = width - text_left - (34 if kieu1 else 30)
    size = 62 if kieu1 else colours["body"]
    while True:   # the type gets smaller until the post fits the board
        rows = rows_of(post, size, inner)
        step = size + (22 if kieu1 else 20)
        height = pad + head + (step - 6 if post.reply else 0) + step * len(rows) - (22 if kieu1 else 20) + pad
        if height <= BOARD.area[3] - 8 or size <= (44 if kieu1 else 40):
            break
        size -= 2
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    if now:
        card_bg = "#fff5f3" if (kieu1 and post.strong) else colours["now"]
        card_edge = "#d8262c" if (kieu1 and post.strong) else colours["now_edge"]
        draw.rounded_rectangle((0, 0, width - 1, height - 1), radius=22, fill=card_bg,
                               outline=card_edge, width=7 if (kieu1 and post.strong) else 6)
        if kieu1:
            draw.rounded_rectangle((10, 14, 20, height - 15), radius=5,
                                   fill="#d8262c" if post.strong else post.colour)
    else:
        draw.rectangle((24, height - 3, width - 24, height - 1), fill=colours["rule"])
    y = pad
    chip_handled = False
    if two:   # clean full-name speaker pill + contextual role chip (never duplicate who[:1] like '兄 兄嫁' or '兄 兄')
        name_face = face(44 if kieu1 else 42)
        plate_h = 58 if kieu1 else 56
        plate = round(name_face.getlength(post.who)) + 48
        pill_x = text_left + (6 if kieu1 else 0)
        draw.rounded_rectangle((pill_x, y, pill_x + plate, y + plate_h), radius=14, fill=post.colour)
        draw.text((pill_x + plate // 2, y + plate_h // 2), post.who, font=name_face, fill="#ffffff", anchor="mm")
        after = pill_x + plate + 16
        chip_txt, chip_bg, chip_fg = role_chip_of(post.who, post.strong, post.tag)
        if chip_txt and chip_bg:
            c_face = face(34)
            cw = round(c_face.getlength(chip_txt)) + 30
            draw.rounded_rectangle((after, y + 5, after + cw, y + plate_h - 5), radius=11, fill=chip_bg)
            draw.text((after + cw // 2, y + plate_h // 2), chip_txt, font=c_face, fill=chip_fg, anchor="mm")
        chip_handled = True
        draw.text((width - 34, y + plate_h // 2), f"#{post.number}" if kieu1 else f"{post.number}",
                  font=face(34), fill="#8d8573", anchor="rm")
    else:   # 「3：名無しさん」, the thread starter in red
        name = f"{post.number}：{post.who}"
        name_face = face(46)
        draw.text((text_left, y + 28), name, font=name_face, fill=post.colour, anchor="lm")
        after = text_left + round(name_face.getlength(name)) + 20
    if post.tag and not chip_handled:
        tag_face = face(34)
        plate = round(tag_face.getlength(post.tag)) + 28
        draw.rounded_rectangle((after, y + 4, after + plate, y + 52), radius=10, fill=colours["mark"])
        draw.text((after + plate / 2, y + 28), post.tag, font=tag_face, fill="#ffffff", anchor="mm")
    y += head
    if post.reply:
        draw.text((text_left + (6 if kieu1 else 0), y), f"＞＞{post.reply}", font=face(size - 8), fill=colours["reply"])
        y += step - 6
    tx = text_left + (6 if kieu1 else 0)
    for row in rows:
        ink = colours["lead"] if post.strong and not two else "#c61c22" if post.strong else colours["ink"]
        marked_row(draw, tx, y, row, face(size), ink, ink if post.strong else "#d8262c")
        y += step
    return image


PENDING = {}   # every post of the story by its number (card() is cached by number)


def measure(post):
    PENDING[post.number] = post
    return card(post.number, False).height


def fill(beats, release, times):
    """Put every post of the story on the board. `times(beat number, line number, character)` says when the
    voice reaches that character of that line."""
    cast = dict((getattr(release, "extra", None) or {}).get("cast") or {})
    seen, posts = {}, []
    PENDING.clear()
    card.cache_clear()
    BOARD.posts = []
    y = 0
    for scene, beat in enumerate(beats):
        for index, line in enumerate(beat.lines):
            info = beat.posts[index] if beat.posts else None
            if not info:
                continue
            for words, at in words_of(line, info)[0]:
                start = times(scene, index, at)
                start = 0.0 if start <= OPENING else start   # the post that opens the video: there from frame 0
                post = Post(len(posts) + 1, info[0], words, start, info[2], info[3], info[4],
                            colour_of(info[0], cast, seen))
                post.top, post.height = y, measure(post)
                y += post.height + 14
                posts.append(post)
    BOARD.posts = posts


def offset(count):
    """How far the board has moved up when `count` posts stand on it: the newest one ends at the foot."""
    if not count:
        return 0
    newest = BOARD.posts[count - 1]
    return max(0, newest.top + newest.height + 8 - BOARD.area[3])


@lru_cache(maxsize=64)
def veil(width, amount):
    """The mask of the board's top edge: a row of text that leaves the board fades out, it is not cut in half."""
    column = Image.new("L", (1, EDGE))
    column.putdata([round(255 * amount * (1 - y / EDGE) ** 1.5) for y in range(EDGE)])
    return column.resize((width, EDGE))


@lru_cache(maxsize=4)
def _strong_speedlines(w: int, h: int) -> Image.Image:
    """2x-supersampled radial manga impact lines around only the outer 15% rim of the upper stage (faces stay 100% clear)."""
    import math
    sw, sh = w * 2, h * 2
    lines = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lines)
    cx, cy = sw * 0.5, sh * 0.48
    rmax = math.hypot(sw, sh) * 0.62
    for i in range(76):
        ang = (i / 76.0) * math.tau
        # Deterministic alternating ray lengths confined to the outer perimeter
        r_in_ratio = 0.72 + 0.10 * ((i * 7) % 5) / 4.0
        rx0 = cx + math.cos(ang) * (sw * 0.52 * r_in_ratio)
        ry0 = cy + math.sin(ang) * (sh * 0.52 * r_in_ratio)
        rx1 = cx + math.cos(ang) * rmax
        ry1 = cy + math.sin(ang) * rmax
        lw = 5 if (i % 3 == 0) else 3
        col = (255, 244, 214, 54) if (i % 2 == 0) else (20, 12, 12, 46)
        dl.line((rx0, ry0, rx1, ry1), fill=col, width=lw)
    # Soft clear center mask so character faces in the center 72% ellipse have 0.0 overlay
    mask = Image.new("L", (sw, sh), 255)
    ImageDraw.Draw(mask).ellipse((round(sw * 0.13), round(sh * 0.11), round(sw * 0.87), round(sh * 0.89)), fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(28))
    lines.putalpha(Image.composite(lines.getchannel("A"), Image.new("L", (sw, sh), 0), mask))
    return lines.resize((w, h), Image.Resampling.LANCZOS)


def _card_shadow(w: int, h: int, strong: bool) -> Image.Image:
    sh = Image.new("RGBA", (w + 20, h + 22), (0, 0, 0, 0))
    col = (140, 18, 22, 72) if strong else (24, 32, 48, 56)
    ImageDraw.Draw(sh).rounded_rectangle((10, 11, 10 + w - 1, 11 + h - 1), radius=23, fill=col)
    return sh.filter(ImageFilter.GaussianBlur(7))


def draw_board(frame, moment):
    """The posts that have appeared by `moment`. Returns how many there are."""
    shown = [post for post in BOARD.posts if post.start <= moment]
    if not shown:
        return 0
    left, top, width, height = BOARD.area
    newest = shown[-1]
    age = moment - newest.start
    if BOARD.kind == "2ch" and BOARD.pictures:
        # Upper illustration climax impact on "strong": true (`⚡ 大逆転`)
        win_top, win_h = R.BOXES.get("talk", (0, 0))
        if newest.strong and win_h > 100:
            upper = frame.crop((0, win_top, R.W, win_top + win_h))
            if 0 <= age < 0.24 and newest.start > 0:
                zoom = 1.0 + 0.048 * (1.0 - R.ease(age / 0.24))
                cw, ch = R.W / zoom, win_h / zoom
                bx0, by0 = (R.W - cw) * 0.5, (win_h - ch) * 0.45
                upper = upper.resize((R.W, win_h), Image.Resampling.BICUBIC, box=(bx0, by0, bx0 + cw, by0 + ch))
            up_rgba = upper.convert("RGBA")
            up_rgba.alpha_composite(_strong_speedlines(R.W, win_h))
            frame.paste(up_rgba.convert("RGB"), (0, win_top))

        # Kieu 1: ONE large, crystal-clear card for the active speaker with soft 3D drop-shadow
        layer = Image.new("RGBA", (width, height), look()["board"])
        picture = card(newest.number, True)
        anim_span = 0.22 if newest.strong else FADE
        if age < anim_span and newest.start > 0:
            u = max(0.0, min(1.0, age / anim_span))
            if newest.strong:
                # Crisp overshoot slam (0.93 -> 1.028 -> 1.00)
                scale = (0.93 + 0.098 * (u / 0.65)) if u < 0.65 else (1.028 - 0.028 * ((u - 0.65) / 0.35))
            else:
                scale = 0.96 + 0.04 * R.ease(u)
            sw, sh = max(2, min(width, round(picture.width * scale))), max(2, min(height, round(picture.height * scale)))
            scaled_pic = R.faded(picture.resize((sw, sh), Image.Resampling.BICUBIC), min(1.0, 0.40 + 0.60 * R.ease(u)))
            px, py = (width - sw) // 2, max(4, (height - sh) // 2)
            sh_img = _card_shadow(sw, sh, newest.strong)
            layer.alpha_composite(sh_img, (px - 10, py - 5))
            layer.alpha_composite(scaled_pic, (px, py))
        else:
            px, py = 0, max(4, (height - picture.height) // 2)
            sh_img = _card_shadow(picture.width, picture.height, newest.strong)
            if py - 5 >= 0 and py - 5 + sh_img.height <= height and px - 10 >= -10:
                # Clip shadow safely within board bounds
                sx0 = max(0, 10 - px)
                layer.alpha_composite(sh_img.crop((sx0, 0, min(sh_img.width, sx0 + width), min(sh_img.height, height - max(0, py - 5)))),
                                      (max(0, px - 10), max(0, py - 5)))
            layer.alpha_composite(picture, (px, py))
        frame.paste(layer.convert("RGB"), (left, top))
        return len(shown)
    slide = R.ease(age / SLIDE) if age < SLIDE else 1.0
    moved = offset(len(shown) - 1) + (offset(len(shown)) - offset(len(shown) - 1)) * slide
    layer = Image.new("RGB", (width, height), look()["board"])
    for post in shown:
        y = round(post.top + 4 - moved)
        if y + post.height < 0 or y > height:
            continue
        picture = card(post.number, post is newest)
        if post is newest and age < FADE and post.start > 0:   # the post that opens the video is there at once
            picture = R.faded(picture, R.ease(age / FADE))
        layer.paste(picture, (0, y), picture)
    if moved > 0:
        layer.paste(look()["board"], (0, 0), veil(width, min(1.0, round(moved / EDGE, 2))))
    frame.paste(layer, (left, top))
    return len(shown)


def draw_hook(frame, line, age, started_at=0.0):
    """Before the first post (or narrator closing card on Kieu 1 2ch): the narrator's line big on the empty board."""
    left, top, width, height = BOARD.area
    for size in range(74, 43, -2):   # the largest type whose rows stand inside the board
        rows = R.wrap_lines(line, width - 64, face(size))
        if len(rows) <= 6 and (size + 22) * len(rows) <= height - 28:
            break
    step = size + 22
    y = top + (height - step * len(rows)) // 2
    layer = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for row in rows:
        font = face(size)
        marked_row(draw, R.W / 2 - font.getlength(row) / 2, y, row, font, look()["ink"], "#d8262c")
        y += step
    # Opening narrator line (started_at <= OPENING) stays 100% solid across ALL caption chunks (never blinks mid-line!)
    amount = 1.0 if (started_at <= OPENING or age >= 0.22) else R.ease(max(0.0, age) / 0.22)
    layer = R.faded(layer, amount) if amount < 1 else layer
    frame.paste(layer, (0, 0), layer)


def draw_caption(frame, caption, age):
    """The narrator's words under the board: one or two rows, the keywords in colour."""
    colours = look()
    rows = caption.splitlines()
    font = face(CAPTION_SIZE)
    step = CAPTION_SIZE + 22
    layer = Image.new("RGBA", (R.W, step * len(rows) + 30), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for index, row in enumerate(rows):
        marked_row(draw, R.W / 2 - font.getlength(row) / 2, 12 + step * index, row, font, colours["caption"],
                   colours["mark"], colours["caption_edge"], 8)
    amount = R.ease(age / 0.18) if age < 0.18 else 1.0
    layer = R.faded(layer, amount) if amount < 1 else layer
    frame.paste(layer, (0, CAPTION_Y - layer.height // 2), layer)


def draw(frame, moment, caption=None, age=1.0, line="", whole=False, line_start=None):
    """The board at `moment`, and the caption being read when its line is the narrator's."""
    line_age = (moment - line_start) if line_start is not None else age
    started_at = line_start if line_start is not None else max(0.0, moment - age)
    if BOARD.kind == "2ch" and BOARD.pictures and not whole and caption:
        # Kieu 1 narrator line (intro or ending): clear the dialogue box and show the narrator's big card cleanly!
        left, top, width, height = BOARD.area
        frame.paste(Image.new("RGB", (width, height), look()["board"]), (left, top))
        draw_hook(frame, line or caption.replace("\n", ""), line_age, started_at)
        return
    count = draw_board(frame, moment)
    if whole or not caption:
        return
    if not count and line:
        draw_hook(frame, line, line_age, started_at)
    else:
        draw_caption(frame, caption, age)


def keep_picture(picture):
    BOARD.last = picture


def last_picture():
    return BOARD.last if BOARD.pictures else None
