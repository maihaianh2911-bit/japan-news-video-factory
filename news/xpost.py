"""The "xpost" frame (owner, 9/12/2026, of a sample short 「亡くなった同級生を41人目の卒業生にした話」: "dạng này dựng đc ko,
chọn 1 trong 2 kênh 4 và 13"; Claude chose 13): a story told in the first person as a long post on a social network.

A white page. The title of the post (the story's "masthead") big and black at the top, there from the first frame.
Under it the post: every line of the story is a paragraph, every sentence of a line on a row of its own (wrapped when
it is long), a blank between paragraphs; the words come in as the voice reads them, phrase by phrase (owner, of the
first trial, where a whole sentence came at once: "của họ là đọc đến đâu chữ hiện đến đây cơ mà"). Under the post the
row of counts (replies, reposts, likes, bookmarks). A scene is one post of the thread: a new scene clears the page and
brings new counts, and a scene that does not fit on one page goes on to the next one. No names: one voice reads
everything (common rule 21). The counts are drawn for the look of the frame, a different set for every page (the same
for the same story), as the sample has them.

Pictures (owner, the same day: "m có thể cho 1 hình ảnh phù hợp với câu nói nhảy ra đc k"): a scene may carry them,
each with the line it goes with (`"line": n`, counted from 0 in the scene). The picture stands in a card with rounded
corners between the post and the counts, as a picture of a post does; it pops in (a quick scale with a little
overshoot) when the voice reaches its line, and stays, slowly closing in, until the next one replaces it. A picture of
the first line of the story is there from the first frame, without the pop. With pictures the title is smaller and
higher, and a page holds fewer rows.

It answers what news/render.py asks of a board frame (news/talk.py): setup, prepare, prepare_stills, layout, draw.
"""
from dataclasses import dataclass, field
from functools import lru_cache
import random
import re

from PIL import Image, ImageDraw

from . import render as R

PAGE, INK, GREY, MARK = "#ffffff", "#0f1419", "#536471", "#d8262c"
LEFT, WIDTH = 84, 900            # the post: left edge and width (the buttons of the app stand on the right)
BODY, STEP, GAP = 46, 68, 34     # the type of the post, one row, the blank between two paragraphs
TITLE_TOP, TITLE_WIDTH = 300, 940
TITLE_TOP_PICTURES = 230         # with pictures: the title higher, and at most 72 px
BAR_Y = 1462                     # the middle of the row of counts; the post ends above it
FADE, RISE = 0.16, 8             # a phrase coming in: seconds, pixels it rises
OPENING = 0.12                   # seconds: what starts before this is there from the first frame
CARD_W, CARD_H = 900, 440        # the largest picture card; it stands on the counts, the post above it
CARD_LINE = "#cfd9de"
POP, ZOOM = 0.38, 0.06           # a picture popping in: seconds; how much it closes in over ZOOM_SECONDS
ZOOM_SECONDS = 8.0
ENDS = "。！？!?"
OPEN, CLOSE = "「『（(", "」』）)"
TRAILING = "」』）)。、！？!?…"


@dataclass
class Sentence:
    rows: list
    top: int          # from the top of the post
    start: float
    page: int
    pieces: list = field(default_factory=list)   # (row, left, right, when): each phrase and when the voice reaches it


@dataclass
class Post:
    top: int = 0                    # where the post starts on the screen
    height: int = 0                 # how much of the screen it may take
    sentences: list = field(default_factory=list)
    pages: list = field(default_factory=list)   # per page: (when it opens, its counts)
    cues: list = field(default_factory=list)    # per caption, as news/talk.py: (line, whole)
    photos: list = field(default_factory=list)  # (scene, line, Photo), in the order of the story
    shown: list = field(default_factory=list)   # (when it pops in, Photo)
    title_top: int = TITLE_TOP
    biggest: int = 84                           # the largest type of the title


BOARD = Post()


def body_face():
    return R.face_of("Sans", BODY, False)


def title_face(size):
    return R.face_of("Sans", size, True)


def sentences_of(line):
    """The sentences of a line, each with the character where it starts: a break after 。！？ (and what closes on
    them), never inside 「…」."""
    found, depth, start, index = [], 0, 0, 0
    while index < len(line):
        char = line[index]
        if char in OPEN:
            depth += 1
        elif char in CLOSE:
            depth = max(0, depth - 1)
        if depth == 0 and (char in ENDS or (char in "」』" and index + 1 < len(line) and line[index + 1] not in TRAILING)):
            end = index + 1
            while end < len(line) and line[end] in TRAILING:
                end += 1
            if line[end:].strip():
                found.append((line[start:end].strip(), start))
                start = end
            index = end
            continue
        index += 1
    if line[start:].strip():
        found.append((line[start:].strip(), start))
    return found


def rows_of(words, face):
    """The rows of one sentence. As a person writes a post: a sentence too long for one row is cut after a 、 where
    that takes no more rows than cutting it anywhere (「修学旅行の帰りのバスで、／先生が突然こう言った。」, not
    「…先生が突然こう／言った。」); a clause still too long is cut between BudouX phrases."""
    plain = R.wrap_lines(words, WIDTH, face)
    if len(plain) == 1:
        return plain
    rows, row = [], ""
    for clause in re.findall(r"[^、]+、*|、+", words):
        if row and face.getlength(row + clause) <= WIDTH:
            row += clause
            continue
        if row:
            rows.append(row)
        *full, row = R.wrap_lines(clause, WIDTH, face)
        rows += full
    rows.append(row)
    return rows if len(rows) <= len(plain) else plain


def title_rows(masthead, biggest=84):
    title = (masthead or "").strip()
    if not title:
        return [], 0
    for size in range(biggest, 53, -2):
        rows = R.wrap_lines(title, TITLE_WIDTH, title_face(size))
        if len(rows) <= 2 or (size <= 64 and len(rows) <= 3):
            break
    return rows, size


def title_foot(masthead, top=TITLE_TOP, biggest=84):
    rows, size = title_rows(masthead, biggest)
    return top + len(rows) * (size + 26)


def setup(release, pictures):
    """Where the post stands. `pictures`: the scenes' pictures (news/custom.py), each with the line it goes with."""
    global BOARD
    photos = [(scene, photo.line, photo) for scene, found in sorted((pictures or {}).items()) for photo in found]
    if photos:
        top = title_foot(release.masthead, TITLE_TOP_PICTURES, 72) + 48
        BOARD = Post(top=top, height=BAR_Y - 56 - CARD_H - 36 - top, photos=photos, title_top=TITLE_TOP_PICTURES,
                     biggest=72)
    else:
        top = title_foot(release.masthead) + 64
        BOARD = Post(top=top, height=BAR_Y - 56 - top)
    page.cache_clear()
    sentence_layer.cache_clear()
    card.cache_clear()


def counts(release, number):
    """The counts of page `number`: always the same for the same story."""
    pick = random.Random(f"{release.title}|{number}")
    return (pick.randint(140, 900), pick.randint(2400, 19000), pick.randint(11000, 48000), pick.randint(800, 3100))


def pieces_of(words, at, rows, line, face, when):
    """The phrases of one sentence as they stand on its rows: (row, left, right, when the voice reaches it). `at`:
    where the sentence starts in its line; `when(character)`: the moment the voice reaches that character."""
    found, cursor = [], max(0, line.find(words, at))
    for number, row in enumerate(rows):
        start = line.find(row, cursor)
        start = cursor if start < 0 else start
        inside, phrases = 0, R.phrases(row)
        for order, phrase in enumerate(phrases):
            begin = row.find(phrase, inside)
            begin = inside if begin < 0 else begin
            left = round(face.getlength(row[:begin]))
            right = WIDTH + 40 if order == len(phrases) - 1 else round(face.getlength(row[:begin + len(phrase)]))
            found.append((number, left, right, when(start + begin)))
            inside = begin + len(phrase)
        cursor = start + len(row)
    return found


def fill(beats, release, times):
    """Lay out every sentence of the story on its page. `times(scene, line, character)` says when the voice reaches
    that character of that line."""
    face = body_face()
    BOARD.sentences, BOARD.pages = [], []
    sentence_layer.cache_clear()
    y, number = 0, -1

    def moment(scene, index, at):
        start = times(scene, index, at)
        return 0.0 if start <= OPENING else start

    for scene, beat in enumerate(beats):
        for index, line in enumerate(beat.lines):
            parts = [(words, rows_of(words, face), at) for words, at in sentences_of(line)]
            height = sum(len(rows) for _, rows, _ in parts) * STEP
            new_page = number < 0 or (index == 0 and y > 0) or (y and y + GAP + height > BOARD.height)
            if new_page:
                number += 1
                BOARD.pages.append((moment(scene, index, 0), counts(release, number)))
                y = 0
            elif y:
                y += GAP
            for words, rows, at in parts:
                pieces = pieces_of(words, at, rows, line, face, lambda character: moment(scene, index, character))
                start = min([when for *_, when in pieces] or [moment(scene, index, at)])
                BOARD.sentences.append(Sentence(rows, y, start, number, pieces))
                y += len(rows) * STEP
    BOARD.shown = sorted((moment(scene, min(line, len(beats[scene].lines) - 1), 0), photo)
                         for scene, line, photo in BOARD.photos)


def reached(marks, share):
    """The share of a caption's time when the voice reaches `share` of its text: from the caption's marks
    (voice.Caption.marks: (share of the text, share of the time), in the order of the text), else in proportion."""
    if not marks:
        return share
    before = (0.0, marks[0][1])
    for mark in marks:
        if mark[0] >= share - 1e-6:
            if mark[0] <= before[0]:
                return mark[1]
            return before[1] + (mark[1] - before[1]) * (share - before[0]) / (mark[0] - before[0])
        before = mark
    return marks[-1][1]


def prepare(beats, release, captions, intervals):
    """For the video: when each sentence comes in (the captions give the voice's time of every character)."""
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
                share = min(1.0, max(0.0, (at - passed) / max(1, length)))
                return cue.start + (cue.end - cue.start) * reached(cue.marks, share)
            passed += length

    fill(beats, release, times)
    BOARD.cues = [("", True)] * len(captions)   # every word is on the post: no caption is printed


def prepare_stills(beats, release):
    """For the stills: every line lasts one made-up second; line n of the story starts at second n."""
    order = {}
    for scene, beat in enumerate(beats):
        for index in range(len(beat.lines)):
            order[scene, index] = len(order)
    fill(beats, release, lambda scene, index, at: order[scene, index] + 0.5 * at / max(1, len(beats[scene].lines[index])))
    return order


def words_of(line, info):
    return [(line, 0)], True


# --- the page

@lru_cache(maxsize=2)
def page(masthead, top=TITLE_TOP, biggest=84):
    """What never moves: the white page and the title of the post."""
    image = Image.new("RGB", (R.W, R.H), PAGE)
    draw = ImageDraw.Draw(image)
    rows, size = title_rows(masthead, biggest)
    y = top
    for row in rows:
        font = title_face(size)
        draw.text((R.W / 2, y), row, font=font, fill=INK, anchor="mt", stroke_width=2, stroke_fill=INK)
        y += size + 26
    return image


def layout(beat, release, has_photo, demo):
    return page(release.masthead or "", BOARD.title_top, BOARD.biggest), Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0)), []


def heart(scale):
    import math
    points = []
    for step in range(64):
        t = 2 * math.pi * step / 64
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        points.append((20 * scale + x * 1.12 * scale, 19 * scale - y * 1.12 * scale))
    return points


@lru_cache(maxsize=1)
def icons():
    """The five icons of the row (reply, repost, like, bookmark, share), 40 px each, drawn large and made small
    so that their lines are smooth."""
    k = 4
    drawn = []
    for name in ("reply", "repost", "like", "bookmark", "share"):
        big = Image.new("RGBA", (40 * k, 40 * k), (0, 0, 0, 0))
        draw = ImageDraw.Draw(big)
        line = dict(fill=GREY, width=3 * k)
        if name == "reply":
            draw.rounded_rectangle((3 * k, 4 * k, 37 * k, 30 * k), radius=13 * k, outline=GREY, width=3 * k)
            draw.polygon([(9 * k, 27 * k), (6 * k, 37 * k), (17 * k, 29 * k)], fill=GREY)
        elif name == "repost":
            draw.line([(21 * k, 33 * k), (9 * k, 33 * k), (9 * k, 8 * k)], **line, joint="curve")
            draw.line([(3 * k, 14 * k), (9 * k, 7 * k), (15 * k, 14 * k)], **line, joint="curve")
            draw.line([(19 * k, 7 * k), (31 * k, 7 * k), (31 * k, 32 * k)], **line, joint="curve")
            draw.line([(25 * k, 26 * k), (31 * k, 33 * k), (37 * k, 26 * k)], **line, joint="curve")
        elif name == "like":
            draw.line(heart(k) + heart(k)[:1], **line, joint="curve")
        elif name == "bookmark":
            draw.line([(9 * k, 4 * k), (31 * k, 4 * k), (31 * k, 37 * k), (20 * k, 28 * k), (9 * k, 37 * k),
                       (9 * k, 4 * k)], **line, joint="curve")
        else:
            draw.line([(20 * k, 4 * k), (20 * k, 26 * k)], **line)
            draw.line([(12 * k, 12 * k), (20 * k, 4 * k), (28 * k, 12 * k)], **line, joint="curve")
            draw.line([(5 * k, 21 * k), (5 * k, 36 * k), (35 * k, 36 * k), (35 * k, 21 * k)], **line, joint="curve")
        drawn.append(big.resize((40, 40), Image.Resampling.LANCZOS))
    return drawn


def short(number):
    """2.7万, 7983: the way the counts are printed."""
    if number < 10000:
        return str(number)
    return f"{number / 10000:.1f}".rstrip("0").rstrip(".") + "万"


@lru_cache(maxsize=16)
def bar(values):
    """The row of counts of one page."""
    layer = Image.new("RGBA", (R.W, 60), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    font = R.face_of("Sans", 36, False)
    for at, icon, value in zip((LEFT, LEFT + 182, LEFT + 380, LEFT + 578, LEFT + 790), icons(), (*values, None)):
        layer.paste(icon, (at, 10), icon)
        if value is not None:
            draw.text((at + 54, 30), short(value), font=font, fill=GREY, anchor="lm")
    return layer


@lru_cache(maxsize=256)
def sentence_layer(number):
    """Sentence `number` as it is printed: its rows, the story's keywords in red."""
    sentence = BOARD.sentences[number]
    face = body_face()
    layer = Image.new("RGBA", (WIDTH + 40, len(sentence.rows) * STEP + 20), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for row_number, row in enumerate(sentence.rows):
        x = 0
        for words, keyword in R.marked_spans(row):
            draw.text((x, row_number * STEP + 8), words, font=face, fill=MARK if keyword else INK)
            x += face.getlength(words)
    return layer


# --- the pictures

def fitted(photo):
    """The size of a picture's card and the part of the picture it shows (before it closes in)."""
    width, height = photo.image.size
    if photo.fit == "contain":   # the whole picture, as large as the card allows
        scale = min(CARD_W / width, CARD_H / height)
        return (round(width * scale), round(height * scale)), (0.0, 0.0, float(width), float(height))
    scale = max(CARD_W / width, CARD_H / height)   # the card filled, cut around the focus
    shown_w, shown_h = CARD_W / scale, CARD_H / scale
    fx, fy = photo.focus
    left = min(max(0.0, fx * width - shown_w / 2), width - shown_w)
    top = min(max(0.0, fy * height - shown_h / 2), height - shown_h)
    return (CARD_W, CARD_H), (left, top, left + shown_w, top + shown_h)


@lru_cache(maxsize=4)
def card(size):
    """The rounded mask of a card of `size` and its thin border."""
    k = 3
    mask = Image.new("L", (size[0] * k, size[1] * k), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] * k - 1, size[1] * k - 1), radius=28 * k, fill=255)
    border = Image.new("RGBA", (size[0] * k, size[1] * k), (0, 0, 0, 0))
    ImageDraw.Draw(border).rounded_rectangle((0, 0, size[0] * k - 1, size[1] * k - 1), radius=28 * k,
                                             outline=CARD_LINE, width=2 * k)
    return (mask.resize(size, Image.Resampling.LANCZOS), border.resize(size, Image.Resampling.LANCZOS))


def pop(amount):
    """The scale of a card popping in: from 0.55 to a little over 1, back to 1."""
    lift = 1.70158 * 1.4
    t = amount - 1
    return 0.55 + 0.45 * (1 + (lift + 1) * t ** 3 + lift * t ** 2)


def draw_picture(frame, moment):
    current = [(start, photo) for start, photo in BOARD.shown if start <= moment]
    if not current:
        return
    start, photo = current[-1]
    age = moment - start
    size, (left, top, right, bottom) = fitted(photo)
    close = 1 - ZOOM * min(1.0, age / ZOOM_SECONDS)   # the part shown shrinks: the picture closes in
    fx = left + (right - left) * (photo.focus[0] if photo.fit != "contain" else 0.5)
    fy = top + (bottom - top) * (photo.focus[1] if photo.fit != "contain" else 0.5)
    box = (fx - (fx - left) * close, fy - (fy - top) * close, fx + (right - fx) * close, fy + (bottom - fy) * close)
    picture = photo.image.resize(size, Image.Resampling.BICUBIC, box=box).convert("RGBA")
    mask, border = card(size)
    picture.putalpha(mask)
    picture.alpha_composite(border)
    centre = (LEFT + CARD_W // 2, BAR_Y - 56 - CARD_H // 2)
    if 0 < start and age < POP:   # popping in
        scale = pop(age / POP)
        shown = (max(1, round(size[0] * scale)), max(1, round(size[1] * scale)))
        picture = picture.resize(shown, Image.Resampling.BICUBIC)
        if age < POP * 0.4:
            picture = R.faded(picture, age / (POP * 0.4))
    frame.paste(picture, (centre[0] - picture.width // 2, centre[1] - picture.height // 2), picture)


def draw(frame, moment, caption=None, age=1.0, line="", whole=False):
    """The post at `moment`: the page that is open, the words read so far, its counts, the picture of the moment."""
    if not BOARD.pages:
        return
    current = max([number for number, (start, _) in enumerate(BOARD.pages) if start <= moment] or [0])
    for number, sentence in enumerate(BOARD.sentences):
        if sentence.page != current or sentence.start > moment:
            continue
        layer = sentence_layer(number)
        for row, left, right, when in sentence.pieces:
            if when > moment:
                continue
            piece = layer.crop((left, row * STEP, min(layer.width, right), (row + 1) * STEP + 4))
            lift, since = 0, moment - when
            if when > 0 and since < FADE:
                piece = R.faded(piece, R.ease(since / FADE))
                lift = round(RISE * (1 - R.ease(since / FADE)))
            frame.paste(piece, (LEFT + left, BOARD.top + sentence.top + row * STEP + lift), piece)
    draw_picture(frame, moment)
    counted = bar(BOARD.pages[current][1])
    frame.paste(counted, (0, BAR_Y - 30), counted)


def keep_picture(picture):
    pass


def last_picture():
    return None
