"""The "xpost" frame (owner, 9/12/2026, of a sample short 「亡くなった同級生を41人目の卒業生にした話」: "dạng này dựng đc ko,
chọn 1 trong 2 kênh 4 và 13"; Claude chose 13): a story told in the first person as a long post on a social network.

A white page. The title of the post (the story's "masthead") big and black at the top, there from the first frame.
Under it the post: every line of the story is a paragraph, every sentence of a line on a row of its own (wrapped when
it is long), a blank between paragraphs; each sentence comes in when the voice reaches it. Under the post the row of
counts (replies, reposts, likes, bookmarks). A scene is one post of the thread: a new scene clears the page and
brings new counts, and a scene that does not fit on one page goes on to the next one. No pictures, no names: one voice
reads everything (common rule 21). The counts are drawn for the look of the frame, a different set for every page
(the same for the same story), as the sample has them.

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
BAR_Y = 1462                     # the middle of the row of counts; the post ends above it
FADE, RISE = 0.25, 12            # a sentence coming in: seconds, pixels it rises
OPENING = 0.12                   # seconds: what starts before this is there from the first frame
ENDS = "。！？!?"
OPEN, CLOSE = "「『（(", "」』）)"
TRAILING = "」』）)。、！？!?…"


@dataclass
class Sentence:
    rows: list
    top: int          # from the top of the post
    start: float
    page: int


@dataclass
class Post:
    top: int = 0                    # where the post starts on the screen
    height: int = 0                 # how much of the screen it may take
    sentences: list = field(default_factory=list)
    pages: list = field(default_factory=list)   # per page: (when it opens, its counts)
    cues: list = field(default_factory=list)    # per caption, as news/talk.py: (line, whole)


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


def title_rows(masthead):
    title = (masthead or "").strip()
    if not title:
        return [], 0
    for size in range(84, 53, -2):
        rows = R.wrap_lines(title, TITLE_WIDTH, title_face(size))
        if len(rows) <= 2 or (size <= 64 and len(rows) <= 3):
            break
    return rows, size


def title_foot(masthead):
    rows, size = title_rows(masthead)
    return TITLE_TOP + len(rows) * (size + 26)


def setup(release, pictures):
    global BOARD
    top = title_foot(release.masthead) + 64
    BOARD = Post(top=top, height=BAR_Y - 56 - top)
    page.cache_clear()
    sentence_layer.cache_clear()


def counts(release, number):
    """The counts of page `number`: always the same for the same story."""
    pick = random.Random(f"{release.title}|{number}")
    return (pick.randint(140, 900), pick.randint(2400, 19000), pick.randint(11000, 48000), pick.randint(800, 3100))


def fill(beats, release, times):
    """Lay out every sentence of the story on its page. `times(scene, line, character)` says when the voice reaches
    that character of that line."""
    face = body_face()
    BOARD.sentences, BOARD.pages = [], []
    sentence_layer.cache_clear()
    y, number = 0, -1
    for scene, beat in enumerate(beats):
        for index, line in enumerate(beat.lines):
            parts = [(rows_of(words, face), at) for words, at in sentences_of(line)]
            height = sum(len(rows) for rows, _ in parts) * STEP
            new_page = number < 0 or (index == 0 and y > 0) or (y and y + GAP + height > BOARD.height)
            if new_page:
                start = times(scene, index, 0)
                number += 1
                BOARD.pages.append((0.0 if start <= OPENING else start, counts(release, number)))
                y = 0
            elif y:
                y += GAP
            for rows, at in parts:
                start = times(scene, index, at)
                BOARD.sentences.append(Sentence(rows, y, 0.0 if start <= OPENING else start, number))
                y += len(rows) * STEP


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
                return cue.start + (cue.end - cue.start) * min(1.0, max(0.0, (at - passed) / max(1, length)))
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
def page(masthead):
    """What never moves: the white page and the title of the post."""
    image = Image.new("RGB", (R.W, R.H), PAGE)
    draw = ImageDraw.Draw(image)
    rows, size = title_rows(masthead)
    y = TITLE_TOP
    for row in rows:
        font = title_face(size)
        draw.text((R.W / 2, y), row, font=font, fill=INK, anchor="mt", stroke_width=2, stroke_fill=INK)
        y += size + 26
    return image


def layout(beat, release, has_photo, demo):
    return page(release.masthead or ""), Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0)), []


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


def draw(frame, moment, caption=None, age=1.0, line="", whole=False):
    """The post at `moment`: the page that is open, the sentences read so far, its counts."""
    if not BOARD.pages:
        return
    current = max([number for number, (start, _) in enumerate(BOARD.pages) if start <= moment] or [0])
    for number, sentence in enumerate(BOARD.sentences):
        if sentence.page != current or sentence.start > moment:
            continue
        layer = sentence_layer(number)
        age = moment - sentence.start
        lift = 0
        if age < FADE and sentence.start > 0:
            layer = R.faded(layer, R.ease(age / FADE))
            lift = round(RISE * (1 - R.ease(age / FADE)))
        frame.paste(layer, (LEFT, BOARD.top + sentence.top + lift), layer)
    counted = bar(BOARD.pages[current][1])
    frame.paste(counted, (0, BAR_Y - 30), counted)


def keep_picture(picture):
    pass


def last_picture():
    return None
