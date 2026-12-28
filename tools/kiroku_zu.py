"""Maps and figures drawn in code for channel 6's documentary frame ("kiroku"): short clips (5 seconds at most) used
beside the archive pictures, where a place, a route or a figure of the script is told. Python and Pillow only, as the
engine; ffmpeg writes the clip.

    python tools/kiroku_zu.py <spec> <out.mp4>            the clip
    python tools/kiroku_zu.py <spec> <out.jpg> --at 2.5   one frame of it (to look at before the clip is made)
    python tools/kiroku_zu.py land <out.json> --box 98,8,160,56 <ne_10m_land.geojson> [<ne_10m_minor_islands.geojson>]
                                                               the coastlines of a region, from Natural Earth

The spec says what is drawn ("kind") and is kept beside the clip (stories/media/<story>/<name>.zu.txt, JSON inside: a .json under stories/ is taken for a story by the workflow), so that the
clip can be made again at another length. The clip is asked for like a picture (a search "file:stories/media/<story>/
<name>.mp4"), picked with "move": "hold" and a "note", and credited in <name>.credit.txt (the data or the drawing it
is made from, then 「コードで描画」). Its content stands in the upper half of the frame (y 250-1020): the frame's
label, the picture's note and the captions lie under that. "seconds" is the time the picture has on screen and a
little more (a clip shorter than its place is slowed down).

"kind": "chizu" (a map: a route sailed or marched, the way never made, the places named)
    {"kind": "chizu", "seconds": 4.6, "land": "higashi-ajia",
     "centre": [130.0, 30.3], "at": [540, 640], "km": 1500,          the point of the map at `at` (pixels), the
                                                                      kilometres across the frame's width
     "regions": [{"at": [131.0, 32.6], "name": "九州"}],              names printed faintly on the land or the sea
     "places": [{"at": [131.8, 34.0], "name": "徳山沖", "sub": "4月6日 出撃", "side": "right"}],
     "route": [[131.8, 34.0], [132.0, 33.3], ...],                    drawn in red from its first point to its last
     "end": {"at": [128.07, 30.72], "name": "4月7日 沈没"},           a red cross where the route stops
     "dash": [[128.07, 30.72], [127.8, 26.5]],                        the way never made, in gold dashes
     "goal": {"at": [127.8, 26.5], "name": "沖縄", "side": "left"}}   a gold ring that beats from the first frame

"kind": "sunpou" (a size, then a distance at the same scale: the ship shrinks to its true size beside its range)
    {"kind": "sunpou", "seconds": 3.8, "picture": "stories/media/<story>/<profile>.png",   cut out, bow to the right
     "length": {"label": "全長", "value": 263, "unit": "m"},
     "range": {"label": "主砲の射程", "value": 40, "unit": "km", "tail": "超", "from": 1.6}}   seconds it starts at

"kind": "kazu" (a count against another: 380 planes against none)
    {"kind": "kazu", "seconds": 4.2, "rows": [{"label": "アメリカ軍機", "count": 380, "text": "約380機", "icon":
     "plane", "colour": "#e2463a"}, {"label": "味方の戦闘機", "count": 0, "text": "0機"}]}
    or a count that falls to the few left (210 men set out, 11 came back): "icon": "person", "keep": 11,
    "keep_label": "生きて帰れた兵士", "keep_colour": "#dcb86c" in the row, and "fade": [1.6, 2.8] (seconds) and
    "most": 48 (the largest icon pitch, 40 by default) in the spec. The icons: "plane", "person", "carrier" (an
    aircraft carrier from the side: 4 carriers with "most": 240 stand in one row).

A map's route is red; "route_colour": "#dcb86c" draws it in another colour (a march that came home). A map with
"dash" and no "route" (a plan: the way meant to be made) draws its dashes in "dash_span" seconds (0.8 by default).

The coastlines are Natural Earth's (public domain, naturalearthdata.com; 1:10m land and minor islands), cut to a
region and thinned by the "land" command: tools/kiroku_zu/higashi-ajia.json holds East Asia and the western Pacific
(98-160°E, 8-56°N: Japan, Korea, Manchuria, eastern China, Taiwan, the Philippines, the Marianas);
tools/kiroku_zu/taiheiyo.json the North Pacific across the date line (118-215°E, 5-72°N: Japan, Midway, Hawaii,
the Aleutians), where a longitude east of 180° is written past 180 (Midway 182.63, Pearl Harbor 202.05: the rings of
the western hemisphere were moved by 360° before the "land" command). Another region is made the same way from
https://github.com/nvkelso/natural-earth-vector (geojson/ne_10m_land.geojson).
"""
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from news import render   # noqa: E402  (the faces of the frame)

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).resolve().parent / "kiroku_zu"
NAVY, GOLD, RED, IVORY = (8, 13, 23), (220, 184, 108), (226, 70, 58), (244, 237, 221)
SEA_TOP, SEA_FOOT = (28, 58, 92), (12, 26, 46)
LAND, COAST = (214, 203, 170), (247, 240, 216)
S = 2   # the lines are drawn twice as large and brought down: smooth edges


def clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))


def ease(value):
    value = clamp(value)
    return value * value * (3 - 2 * value)


def out_cubic(value):
    return 1 - (1 - clamp(value)) ** 3


def overshoot(value):
    """0 to 1, a little past 1 on the way (a thing that pops in)."""
    value = clamp(value)
    return 1 + 1.6 * (value - 1) ** 3 + 0.6 * (value - 1) ** 2


def serif(size):
    return render.face_of("Serif", size, True)


def display(size):
    path = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
    from PIL import ImageFont
    return ImageFont.truetype(str(path), size) if path.exists() else serif(size)


def gradient(top, foot, height=H, width=W):
    column = Image.new("RGB", (1, height))
    pixels = column.load()
    for y in range(height):
        share = y / max(1, height - 1)
        pixels[0, y] = tuple(round(a + (b - a) * share) for a, b in zip(top, foot))
    return column.resize((width, height))


def label(draw, at, words, face, fill, anchor="lm", stroke=4, scale=S):
    """A row of text with a dark navy outline, on a layer drawn `scale` times as large."""
    draw.text((at[0] * scale, at[1] * scale), words, font=face, fill=fill, anchor=anchor,
              stroke_width=stroke * scale, stroke_fill=NAVY)


# ---------------------------------------------------------------- the coastlines of a region (Natural Earth)

def clip_ring(ring, box):
    """Sutherland-Hodgman: the ring cut to the box (west, south, east, north)."""
    west, south, east, north = box

    def cut(points, inside, cross):
        out = []
        for index, point in enumerate(points):
            before = points[index - 1]
            if inside(point):
                if not inside(before):
                    out.append(cross(before, point))
                out.append(point)
            elif inside(before):
                out.append(cross(before, point))
        return out

    def at_x(x):
        return lambda a, b: (x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))

    def at_y(y):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y)

    points = [tuple(point[:2]) for point in ring]
    for inside, cross in ((lambda p: p[0] >= west, at_x(west)), (lambda p: p[0] <= east, at_x(east)),
                          (lambda p: p[1] >= south, at_y(south)), (lambda p: p[1] <= north, at_y(north))):
        points = cut(points, inside, cross)
        if len(points) < 3:
            return []
    return points


def thin(points, tolerance):
    """Douglas-Peucker: the ring with the points that move it less than `tolerance` degrees taken out."""
    if len(points) < 5:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        first, last = stack.pop()
        (ax, ay), (bx, by) = points[first], points[last]
        dx, dy = bx - ax, by - ay
        length = math.hypot(dx, dy) or 1e-12
        far, where = 0.0, None
        for index in range(first + 1, last):
            px, py = points[index]
            distance = abs(dy * (px - ax) - dx * (py - ay)) / length if length > 1e-9 else math.hypot(px - ax, py - ay)
            if distance > far:
                far, where = distance, index
        if where is not None and far > tolerance:
            keep[where] = True
            stack += [(first, where), (where, last)]
    return [point for point, kept in zip(points, keep) if kept]


def land(out, box, sources, tolerance=0.004):
    rings = []
    for source in sources:
        for feature in json.loads(Path(source).read_text(encoding="utf-8"))["features"]:
            shape = feature["geometry"]
            polygons = shape["coordinates"] if shape["type"] == "MultiPolygon" else [shape["coordinates"]]
            for polygon in polygons:
                ring = polygon[0]   # the outline; the few inland seas of the land layer are left filled
                if (max(p[0] for p in ring) < box[0] or min(p[0] for p in ring) > box[2]
                        or max(p[1] for p in ring) < box[1] or min(p[1] for p in ring) > box[3]):
                    continue
                ring = thin(clip_ring(ring, box), tolerance)
                if len(ring) >= 3:
                    rings.append([[round(x, 3), round(y, 3)] for x, y in ring])
    rings.sort(key=len, reverse=True)
    Path(out).write_text(json.dumps({"source": "Natural Earth 1:10m land and minor islands (public domain)",
                                     "box": list(box), "rings": rings}, separators=(",", ":")), encoding="utf-8")
    print(f"{out}: {len(rings)} outlines, {sum(len(ring) for ring in rings)} points")


# ---------------------------------------------------------------- "chizu": a map

class Map:
    def __init__(self, spec):
        self.lon, self.lat = spec["centre"]
        self.cx, self.cy = spec.get("at", (W / 2, 720))
        self.kmpp = spec["km"] / W   # kilometres a pixel
        self.wide = math.cos(math.radians(self.lat)) * 111.32 / self.kmpp
        self.tall = 110.57 / self.kmpp
        pts = [p["at"] for p in spec.get("places", ()) if isinstance(p, dict) and "at" in p]
        for k in ("goal", "end"):
            if isinstance(spec.get(k), dict) and "at" in spec[k]:
                pts.append(spec[k]["at"])
        pts += [pt for pt in spec.get("route", ()) if isinstance(pt, (list, tuple)) and len(pt) == 2]
        if pts:
            ys = [self.cy - (pt[1] - self.lat) * self.tall for pt in pts]
            top_y, bot_y = min(ys), max(ys)
            if top_y < 510 and bot_y < 1100:
                self.cy += min(510 - top_y, 1100 - bot_y)

    def at(self, point):
        return (self.cx + (point[0] - self.lon) * self.wide, self.cy - (point[1] - self.lat) * self.tall)

    def base(self, spec):
        """The sea, the lines of the globe, the land with its pale shore: drawn once."""
        rings = json.loads((HERE / f"{spec.get('land', 'higashi-ajia')}.json").read_text(encoding="utf-8"))["rings"]
        page = gradient(SEA_TOP, SEA_FOOT, H * S, W * S)
        draw = ImageDraw.Draw(page, "RGBA")
        west, east = self.lon - (self.cx + 40) / self.wide, self.lon + (W - self.cx + 40) / self.wide
        north, south = self.lat + (self.cy + 40) / self.tall, self.lat - (H - self.cy + 40) / self.tall
        step = 2 if spec["km"] < 2500 else 5 if spec["km"] < 6000 else 10
        for lon in range(math.floor(west / step) * step, math.ceil(east) + 1, step):
            x = self.at((lon, 0))[0] * S
            draw.line((x, 0, x, H * S), fill=(255, 255, 255, 20), width=2)
        for lat in range(math.floor(south / step) * step, math.ceil(north) + 1, step):
            y = self.at((0, lat))[1] * S
            draw.line((0, y, W * S, y), fill=(255, 255, 255, 20), width=2)
        mask = Image.new("L", (W * S, H * S), 0)
        pen = ImageDraw.Draw(mask)
        shown = []
        for ring in rings:
            if (max(p[0] for p in ring) < west or min(p[0] for p in ring) > east
                    or max(p[1] for p in ring) < south or min(p[1] for p in ring) > north):
                continue
            points = [(x * S, y * S) for x, y in map(self.at, ring)]
            pen.polygon(points, fill=255)
            shown.append(points)
        # the shallow water along the shore: a pale halo round the land
        halo = mask.filter(ImageFilter.GaussianBlur(26 * S // 2)).point(lambda level: round(min(255, level * 1.5) * 0.42))
        page.paste(Image.new("RGB", page.size, (96, 150, 196)), (0, 0), halo)
        ground = gradient(LAND, tuple(round(value * 0.86) for value in LAND), H * S, W * S)
        page.paste(ground, (0, 0), mask)
        # a soft shade inside the shore gives the land a little body
        inner = ImageChops.subtract(mask, mask.filter(ImageFilter.GaussianBlur(9 * S // 2)))
        page.paste(Image.new("RGB", page.size, (120, 108, 78)), (0, 0), inner.point(lambda level: round(level * 0.55)))
        draw = ImageDraw.Draw(page, "RGBA")
        for points in shown:
            draw.line(points + points[:1], fill=(*COAST, 255), width=3, joint="curve")
        face = serif(40 * S)
        for region in spec.get("regions", ()):
            x, y = self.at(region["at"])
            colour = (104, 92, 62, 235) if region.get("on", "land") == "land" else (150, 184, 216, 200)
            words, size = region["name"], region.get("size", 40)
            face = serif(size * S)
            tracking = region.get("tracking", 10) * S
            width = sum(face.getlength(char) for char in words) + tracking * (len(words) - 1)
            left = x * S - width / 2
            for char in words:
                draw.text((left, y * S), char, font=face, fill=colour, anchor="lm")
                left += face.getlength(char) + tracking
        return page.resize((W, H), Image.Resampling.LANCZOS)


def along(points, share):
    """The polyline up to `share` of its length, and its last point."""
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    left = sum(lengths) * clamp(share)
    out = [points[0]]
    for (a, b), length in zip(zip(points, points[1:]), lengths):
        if left >= length:
            out.append(b)
            left -= length
            continue
        if length > 0 and left > 0:
            part = left / length
            out.append((a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part))
        break
    return out


def smooth(points, steps=10):
    """A Catmull-Rom curve through the points: a route sailed, not a row of straight legs."""
    if len(points) < 3:
        return list(points)
    padded = [points[0]] + list(points) + [points[-1]]
    out = []
    for p0, p1, p2, p3 in zip(padded, padded[1:], padded[2:], padded[3:]):
        for step in range(steps):
            t = step / steps
            out.append(tuple(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                    + (-a + 3 * b - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out + [points[-1]]


def stroke(draw, points, fill, width):
    if len(points) < 2:
        return
    scaled = [(x * S, y * S) for x, y in points]
    draw.line(scaled, fill=fill, width=width * S, joint="curve")
    radius = width * S / 2
    for x, y in (scaled[0], scaled[-1]):
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=fill)


def dashes(draw, points, share, fill, width, dash=20, gap=15):
    total = sum(math.dist(a, b) for a, b in zip(points, points[1:]))
    done, shown = 0.0, total * clamp(share)
    while done < shown:
        start, end = done / total, min(done + dash, shown) / total
        first = along(points, start)[-1]
        piece = [first] + [point for point in along(points, end)[len(along(points, start)) - 1:]]
        stroke(draw, piece if len(piece) > 1 else [first, along(points, end)[-1]], fill, width)
        done += dash + gap


def _box_overlap(a, b, pad=8):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def place_label(draw, at, entry, colour=IVORY, size=44, gap=22, placed=None):
    side = entry.get("side", "right")
    name, sub = entry.get("name", ""), entry.get("sub", "")
    x, y = at
    if y < 465 and side == "above":
        side = "below"
    f_main, f_sub = serif(size * S), serif(30 * S)
    need_w = max(f_main.getlength(name), f_sub.getlength(sub) if sub else 0.0) / S
    need_h = (size + 42) if sub else (size + 10)

    def candidate(s, y_off=0):
        safe_r = 888
        ys = max(435, min(1005, y + y_off)) if s in ("right", "left") else max(435, min(980, y + y_off))
        dx, dy = {"right": (gap, 0), "left": (-gap, 0), "above": (0, -gap), "below": (0, gap)}[s]
        tx = max(28, min(safe_r, x + dx))
        if s in ("above", "below"):
            tx = max(28 + need_w / 2, min(safe_r - need_w / 2, x))
        if s == "right":
            x0, x1 = tx, tx + need_w
        elif s == "left":
            x0, x1 = tx - need_w, tx
        else:
            x0, x1 = tx - need_w / 2, tx + need_w / 2
        if s in ("right", "left"):
            cy = max(445, ys) if sub else (ys + dy)
            y0, y1 = cy - need_h / 2, cy + need_h / 2
        elif s == "above":
            base_y = max(475, y + y_off) - gap
            y0, y1 = base_y - need_h, base_y
        else:
            base_y = min(945, ys) + gap
            y0, y1 = base_y, base_y + need_h
        in_bounds = (x0 >= 24 and x1 <= safe_r and y0 >= 415 and y1 <= 1025)
        return s, ys, tx, (x0, y0, x1, y1), in_bounds

    if side == "left" and x - gap - need_w < 28:
        side = "right"
    elif side == "right" and x + gap + need_w > 888:
        side = "left"

    opp = {"left": "right", "right": "left", "above": "below", "below": "above"}[side]
    tries = [(side, 0), (opp, 0), (side, 74), (side, -74), ("below", 0), ("above", 0), (opp, 74), (opp, -74)]
    chosen = candidate(side, 0)
    if placed is not None:
        for s_try, y_off in tries:
            cand = candidate(s_try, y_off)
            if cand[4] and not any(_box_overlap(cand[3], prev) for prev in placed):
                chosen = cand
                break
        placed.append(chosen[3])

    side, y_safe, tx, _, _ = chosen
    anchor = {"right": "lm", "left": "rm", "above": "mb", "below": "mt"}[side]
    dy = {"right": 0, "left": 0, "above": -gap, "below": gap}[side]
    if sub and side in ("right", "left"):
        label(draw, (tx, max(445, y_safe) - 26), name, f_main, colour, anchor)
        label(draw, (tx, max(445, y_safe) + 24), sub, f_sub, GOLD, anchor, stroke=3)
    elif sub and side == "above":   # the name over its small row, both over the point
        label(draw, (tx, max(475, y_safe) - gap - 40), name, f_main, colour, anchor)
        label(draw, (tx, max(475, y_safe) - gap), sub, f_sub, GOLD, anchor, stroke=3)
    elif sub:
        label(draw, (tx, min(945, y_safe) + gap), name, f_main, colour, anchor)
        label(draw, (tx, min(945, y_safe) + gap + size + 12), sub, f_sub, GOLD, anchor, stroke=3)
    else:
        ty = y_safe + dy if side in ("right", "left") else max(435, min(1005, y_safe + dy))
        label(draw, (tx, ty), name, f_main, colour, anchor)


def chizu(spec):
    world = Map(spec)
    base = world.base(spec)
    seconds = spec["seconds"]
    route = smooth([world.at(point) for point in spec.get("route", ())])
    dash = [world.at(point) for point in spec.get("dash", ())]
    sail = spec.get("sail", (0.35, min(seconds - 1.6, seconds * 0.62)))   # when the route starts and ends
    reach = sail[1] if route else 0.3
    top, foot = 0, min(H, int(spec.get("foot", 1240)))   # what moves stands above this line
    route_colour = hex_colour(spec.get("route_colour", "#e2463a"))   # red; gold for a march that came home

    def frame(moment):
        layer = Image.new("RGBA", (W * S, (foot - top) * S), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        placed = []
        for index, entry in enumerate(spec.get("places", ())):
            shown = overshoot((moment - 0.05 - 0.12 * index) / 0.35)
            if moment < 0.05 + 0.12 * index:
                continue
            x, y = world.at(entry["at"])
            radius = 10 * shown
            draw.ellipse(((x - radius - 4) * S, (y - radius - 4) * S, (x + radius + 4) * S, (y + radius + 4) * S),
                         fill=NAVY)
            draw.ellipse(((x - radius) * S, (y - radius) * S, (x + radius) * S, (y + radius) * S), fill=IVORY)
            place_label(draw, (x, y), entry, placed=placed)
        goal = spec.get("goal")
        if goal:   # a gold ring that beats: where the route was meant to end
            x, y = world.at(goal["at"])
            beat = (moment % 1.2) / 1.2
            for wave in (beat, (beat + 0.5) % 1.0):
                radius = 16 + 44 * wave
                draw.ellipse(((x - radius) * S, (y - radius) * S, (x + radius) * S, (y + radius) * S),
                             outline=(*GOLD, round(220 * (1 - wave))), width=4 * S)
            draw.ellipse(((x - 13) * S, (y - 13) * S, (x + 13) * S, (y + 13) * S), fill=NAVY)
            draw.ellipse(((x - 9) * S, (y - 9) * S, (x + 9) * S, (y + 9) * S), fill=GOLD)
            place_label(draw, (x, y), goal, colour=(255, 226, 150), size=52, gap=34, placed=placed)
        if dash:
            dashes(draw, dash, ease((moment - reach - 0.25) / spec.get("dash_span", 0.8)), (255, 214, 120, 255), 7,
                   dash=24, gap=15)
        if route:
            share = ease((moment - sail[0]) / max(0.1, sail[1] - sail[0]))
            done = along(route, share)
            stroke(draw, done, (*NAVY, 255), 15)
            stroke(draw, done, (*route_colour, 255), 8)
            x, y = done[-1]
            if 0 < share < 1:   # the head of the route, while it is under way
                draw.ellipse(((x - 15) * S, (y - 15) * S, (x + 15) * S, (y + 15) * S), fill=NAVY)
                draw.ellipse(((x - 11) * S, (y - 11) * S, (x + 11) * S, (y + 11) * S), fill=(255, 255, 255))
        end = spec.get("end")
        if end and moment >= reach - 0.05:   # the red cross where it stops, its rings going out
            x, y = world.at(end["at"])
            age = moment - reach
            for wave in (age / 1.1 % 1.0, (age / 1.1 + 0.5) % 1.0):
                radius = 20 + 70 * wave
                draw.ellipse(((x - radius) * S, (y - radius) * S, (x + radius) * S, (y + radius) * S),
                             outline=(*RED, round(230 * (1 - wave) * clamp(age / 0.2))), width=5 * S)
            arm = 26 * overshoot((age + 0.05) / 0.3)
            for width, colour in ((17, NAVY), (9, (255, 92, 78))):
                for sign in (1, -1):
                    draw.line(((x - arm) * S, (y - arm * sign) * S, (x + arm) * S, (y + arm * sign) * S),
                              fill=colour, width=width * S)
            if age > 0.12:
                place_label(draw, (x, y), {"side": "left", **end}, colour=(255, 120, 104), size=48, gap=46, placed=placed)
        layer = layer.resize((W, foot - top), Image.Resampling.LANCZOS)
        page = base.copy()
        page.paste(layer, (0, top), layer)
        return page

    return frame


# ---------------------------------------------------------------- "sunpou": a size, then a distance at its scale

def count_text(value, shown):
    number = value * shown
    return f"{number:.0f}" if float(value).is_integer() else f"{number:.1f}"


def big_figure(draw, cx, y, small, number, unit, tail="", fill=IVORY):
    """「全長」 small in gold, then the figure big with its unit: centred on cx, its top at y (drawn S times)."""
    label(draw, (cx, y), small, serif(50 * S), GOLD, "mt", stroke=3)
    face, unit_face = display(156 * S), display(80 * S)
    width = face.getlength(number) + unit_face.getlength(unit + tail) + 10 * S
    left = cx * S - width / 2
    base = (y + 72 + 138) * S
    draw.text((left, base), number, font=face, fill=fill, anchor="ls", stroke_width=5 * S, stroke_fill=NAVY)
    draw.text((left + face.getlength(number) + 10 * S, base), unit + tail, font=unit_face, fill=fill, anchor="ls",
              stroke_width=4 * S, stroke_fill=NAVY)


def sunpou(spec):
    seconds = spec["seconds"]
    art = Image.open(ROOT / spec["picture"]).convert("RGBA")
    length, reach = spec["length"], spec.get("range")
    turn = reach.get("from", seconds * 0.45) if reach else seconds + 1   # when the distance starts
    waterline, left, right = 790, 60, 1020
    sky = gradient((30, 52, 82), (58, 92, 128), waterline)
    sea = gradient((20, 44, 72), SEA_FOOT, H - waterline)
    base = Image.new("RGB", (W, H))
    base.paste(sky, (0, 0))
    base.paste(sea, (0, waterline))
    glow = Image.new("L", (W, H), 0)   # a pale light low on the sky, over the horizon
    ImageDraw.Draw(glow).ellipse((-200, waterline - 170, W + 200, waterline + 170), fill=120)
    base.paste(Image.new("RGB", (W, H), (150, 178, 204)), (0, 0), glow.filter(ImageFilter.GaussianBlur(90)).crop((0, 0, W, H)))
    base.paste(sea, (0, waterline))
    ImageDraw.Draw(base).line((0, waterline, W, waterline), fill=(170, 196, 220), width=2)
    full = right - left   # the ship across the frame at first
    true = full   # its width once the distance is on the same scale
    if reach:
        metres = reach["value"] * (1000 if reach["unit"] == "km" else 1)
        true = max(8.0, (right - left - 30) * length["value"] / metres)

    def frame(moment):
        page = base.copy()
        out = ease((moment - turn) / 0.7)   # 0: the ship large; 1: the ship at the scale of its range
        width = full * (true / full) ** out   # shrinking evenly to the eye
        height = max(2, round(art.height * width / art.width))
        ship = art.resize((max(2, round(width)), height), Image.Resampling.LANCZOS)
        page.paste(ship, (left, waterline - height + max(1, round(height * 0.012))), ship)
        layer = Image.new("RGBA", (W * S, 1240 * S), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        if out < 1:   # the rule under the ship and its figure
            grown = out_cubic((moment - 0.15) / 0.9)
            fade = round(255 * (1 - ease((moment - turn) / 0.35)))
            y = waterline + 64
            end = left + width * grown
            if grown > 0 and fade > 0:
                draw.line((left * S, y * S, end * S, y * S), fill=(*GOLD, fade), width=5 * S)
                for x in (left, end):
                    draw.line((x * S, (y - 20) * S, x * S, (y + 20) * S), fill=(*GOLD, fade), width=5 * S)
                text_layer = Image.new("RGBA", layer.size, (0, 0, 0, 0))
                big_figure(ImageDraw.Draw(text_layer), W / 2, 425, length["label"],
                           count_text(length["value"], grown), length["unit"], length.get("tail", ""))
                if fade < 255:
                    text_layer.putalpha(text_layer.getchannel("A").point(lambda level: level * fade // 255))
                layer.alpha_composite(text_layer)
        if reach and moment > turn + 0.3:   # the shell's way to the end of its range
            flown = ease((moment - turn - 0.45) / 1.0)
            start, target = left + true * 0.72, right - 30
            peak = 110
            points = [(start + (target - start) * step / 60, waterline - 8 - peak * 4 * (step / 60) * (1 - step / 60))
                      for step in range(61)]
            done = along(points, flown)
            dashes(draw, done, 1.0, (*IVORY, 235), 5, dash=16, gap=12) if len(done) > 1 else None
            x, y = done[-1]
            if flown < 1:
                draw.ellipse(((x - 11) * S, (y - 11) * S, (x + 11) * S, (y + 11) * S), fill=(255, 226, 150))
            else:   # where it falls: rings on the water
                age = moment - turn - 1.45
                for wave in (age / 1.0 % 1.0, (age / 1.0 + 0.5) % 1.0):
                    radius = 12 + 46 * wave
                    draw.ellipse(((target - radius) * S, (waterline - radius * 0.45) * S, (target + radius) * S,
                                  (waterline + radius * 0.45) * S), outline=(*RED, round(235 * (1 - wave))),
                                 width=5 * S)
            shown = ease((moment - turn - 0.3) / 0.25)
            text_layer = Image.new("RGBA", layer.size, (0, 0, 0, 0))
            pen = ImageDraw.Draw(text_layer)
            big_figure(pen, W / 2, 425, reach["label"], count_text(reach["value"], out_cubic((moment - turn - 0.45) / 1.0)),
                       reach["unit"], reach.get("tail", ""), fill=(255, 226, 150))
            # the ship at its true size, named, a small gold mark pointing at it
            mark = left + true / 2
            pen.polygon([((mark - 12) * S, (waterline + 34) * S), ((mark + 12) * S, (waterline + 34) * S),
                         (mark * S, (waterline + 14) * S)], fill=GOLD)
            label(pen, (mark + 22, waterline + 26), spec.get("name", ""), serif(38 * S), IVORY, "lm", stroke=3)
            # the rule of the distance under the water line
            y = waterline + 96
            pen.line(((left + true * 0.72) * S, y * S, (left + true * 0.72 + (target - start) * flown) * S, y * S),
                     fill=(*GOLD, 255), width=5 * S)
            for x in (start, start + (target - start) * flown):
                pen.line((x * S, (y - 20) * S, x * S, (y + 20) * S), fill=(*GOLD, 255), width=5 * S)
            if shown < 1:
                text_layer.putalpha(text_layer.getchannel("A").point(lambda level: round(level * shown)))
            layer.alpha_composite(text_layer)
        layer = layer.resize((W, 1240), Image.Resampling.LANCZOS)
        page.paste(layer, (0, 0), layer)
        return page

    return frame


# ---------------------------------------------------------------- "kazu": a count against another

def plane(draw, x, y, size, fill):
    """A small aircraft seen from above, its nose down (coming at the ship)."""
    s = size / 2
    draw.polygon([(x, y + s), (x + s * 0.16, y + s * 0.35), (x + s, y + s * 0.02), (x + s, y - s * 0.2),
                  (x + s * 0.16, y - s * 0.08), (x + s * 0.12, y - s * 0.72), (x + s * 0.42, y - s * 0.86),
                  (x + s * 0.42, y - s), (x - s * 0.42, y - s), (x - s * 0.42, y - s * 0.86),
                  (x - s * 0.12, y - s * 0.72), (x - s * 0.16, y - s * 0.08), (x - s, y - s * 0.2),
                  (x - s, y + s * 0.02), (x - s * 0.16, y + s * 0.35)], fill=fill)


def person(draw, x, y, size, fill):
    """A small standing figure: a head over the shoulders and a long coat."""
    s = size / 2
    head = s * 0.32
    draw.ellipse((x - head, y - s, x + head, y - s * 0.36), fill=fill)
    draw.rounded_rectangle((x - s * 0.6, y - s * 0.28, x + s * 0.6, y + s * 0.6), radius=s * 0.3, fill=fill)
    draw.rectangle((x - s * 0.46, y + s * 0.4, x - s * 0.08, y + s), fill=fill)
    draw.rectangle((x + s * 0.08, y + s * 0.4, x + s * 0.46, y + s), fill=fill)


def carrier(draw, x, y, size, fill):
    """An aircraft carrier seen from the side, its bow to the right: the hull, the long flat deck, the island."""
    s = size / 2
    draw.polygon([(x - s, y - s * 0.06), (x + s, y - s * 0.06), (x + s * 0.86, y + s * 0.2),
                  (x - s * 0.8, y + s * 0.2)], fill=fill)                                    # the hull
    draw.rectangle((x - s * 1.02, y - s * 0.14, x + s * 1.04, y - s * 0.06), fill=fill)      # the flight deck
    draw.rectangle((x + s * 0.28, y - s * 0.4, x + s * 0.46, y - s * 0.14), fill=fill)      # the island
    draw.rectangle((x + s * 0.34, y - s * 0.56, x + s * 0.4, y - s * 0.4), fill=fill)       # its mast


def hex_colour(value):
    return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))


ICONS = {"plane": plane, "person": person, "carrier": carrier}


def kazu(spec):
    seconds = spec["seconds"]
    rows = spec["rows"]
    base = gradient((22, 40, 66), (10, 20, 36))
    first = rows[0]
    top = 568
    room = 305 if len(rows) > 1 else 430              # stands cleanly below KIROKU_TOP/era (y <= 418) and above y 1005
    columns = spec.get("columns")
    most = int(spec.get("most", 40))                  # the largest icon pitch allowed
    safe_grid_w = 836
    safe_r = 884
    if columns:
        pitch = min(most, safe_grid_w // columns)
    else:                                             # the largest icons whose grid stands in the room
        pitch = next((size for size in range(most, 11, -1)
                      if math.ceil(first["count"] / (safe_grid_w // size)) * size <= room), 12)
        columns = safe_grid_w // pitch
    lines = math.ceil(first["count"] / columns)
    grid_left = 466 - (columns * pitch) / 2 + pitch / 2
    foot = top + lines * pitch
    second = rows[1] if len(rows) > 1 else None
    fill_time = spec.get("fill", min(2.2, seconds * 0.5))
    colour = hex_colour(first.get("colour", "#e2463a"))
    icon = ICONS[first.get("icon", "plane")]
    keep = first.get("keep")
    if keep is not None:
        import random
        order = list(range(first["count"]))
        random.Random(spec.get("seed", 7)).shuffle(order)
        kept = set(order[:keep])
        fading = order[keep:]
        fade_at = spec.get("fade", (fill_time + 0.4, fill_time + 1.6))
        kept_colour = hex_colour(first.get("keep_colour", "#dcb86c"))

    def frame(moment):
        page = base.copy()
        layer = Image.new("RGBA", (W * S, 1240 * S), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        grown = out_cubic((moment - 0.1) / fill_time)
        shown = round(first["count"] * grown)
        gone, fall = set(), 0.0
        if keep is not None:
            fall = ease((moment - fade_at[0]) / max(0.1, fade_at[1] - fade_at[0]))
            gone = set(fading[:round(len(fading) * fall)])
        for index in range(shown):
            x = grid_left + (index % columns) * pitch
            y = top + (index // columns) * pitch + pitch / 2
            fill = (*colour, 255)
            if index in gone:
                fill = (*colour, 46)
            elif keep is not None and index in kept and fall > 0:
                fill = tuple(round(a + (b - a) * min(1.0, fall * 1.6)) for a, b in zip(colour, kept_colour)) + (255,)
            icon(draw, x * S, y * S, pitch * 0.78 * S, fill)
        title = first["label"]
        text = first.get("text", "")
        if keep is not None and fall > 0:
            shown = first["count"] - len(gone)
            if fall > 0.5:
                title = first.get("keep_label", title)
        digits = "".join(char for char in text if char.isdigit())
        counted = text.replace(digits, str(shown)) if digits else text
        num_face = display(96 * S)
        room1 = max(220, safe_r - 76 - num_face.getlength(counted) / S)
        sz1 = next((sz for sz in range(44, 24, -2) if serif(sz * S).getlength(title) <= room1 * S), 24)
        label(draw, (48, 492), title, serif(sz1 * S), IVORY, "lm", stroke=3)
        figure = (255, 226, 150) if keep is not None and fall > 0.5 else (255, 120, 104)
        draw.text((safe_r * S, 526 * S), counted, font=num_face, fill=figure, anchor="rs",
                  stroke_width=5 * S, stroke_fill=NAVY)
        if second:
            arrive = ease((moment - 0.1 - fill_time - 0.15) / 0.4)
            if arrive > 0:
                band = Image.new("RGBA", layer.size, (0, 0, 0, 0))
                pen = ImageDraw.Draw(band)
                y = foot + 42
                pen.line((48 * S, y * S, safe_r * S, y * S), fill=(*GOLD, 200), width=3 * S)
                sec_text = second.get("text", str(second["count"]))
                sec_num_face = display(94 * S)
                room2 = max(220, safe_r - 76 - sec_num_face.getlength(sec_text) / S)
                sz2 = next((sz for sz in range(44, 24, -2) if serif(sz * S).getlength(second["label"]) <= room2 * S), 24)
                label(pen, (48, y + 60), second["label"], serif(sz2 * S), IVORY, "lm", stroke=3)
                pen.text((safe_r * S, (y + 88) * S), sec_text, font=sec_num_face,
                         fill=IVORY, anchor="rs", stroke_width=5 * S, stroke_fill=NAVY)
                if arrive < 1:
                    band.putalpha(band.getchannel("A").point(lambda level: round(level * arrive)))
                layer.alpha_composite(band)
        layer = layer.resize((W, 1240), Image.Resampling.LANCZOS)
        page.paste(layer, (0, 0), layer)
        return page

    return frame


def kurashi(spec):
    """Animated Edo Daily Life diagram ("kind": "kurashi") positioned inside y = 475..1175 (uncovered center window of
    style "edo"): supports modern-Yen price/income comparison cards ("rows") and Nagaya floorplan layout ("mode": "madori")."""
    def norm(s):
        return (str(s or "").replace("㎡", "平米").replace("㎞", "km").replace("㎝", "cm").replace("㎜", "mm")).strip()

    base = gradient((24, 19, 14), (11, 8, 6))
    grain = Image.effect_noise((W // 2, H // 2), 10).resize((W, H), Image.Resampling.BICUBIC)
    base = Image.blend(base, Image.merge("RGB", (grain, grain, grain)).point(lambda v: v // 5), 0.10)
    heading = norm(spec.get("heading") or "江戸庶民の暮らし図解")
    foot_note = norm(spec.get("note") or "")
    mode = norm(spec.get("mode") or "bukka")
    rows = [{**r, "label": norm(r.get("label")), "edo": norm(r.get("edo")), "modern": norm(r.get("modern"))}
            for r in (spec.get("rows") or [])]
    rooms = [{**rm, "name": norm(rm.get("name")), "sub": norm(rm.get("sub"))}
             for rm in (spec.get("rooms") or [])]

    def frame(moment):
        page = base.copy()
        layer = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        # Cinema v4.0 centered Washi-and-Sumi scroll panel at cx = 540 inside x = 166..914 (< 920 right-rail), y = 478..1172
        px0, py0, px1, py1 = 166 * S, 478 * S, 914 * S, 1172 * S
        cx_ku = (px0 + px1) // 2
        ix0, ix1 = 186 * S, 894 * S
        tx_l, tx_r = 204 * S, 876 * S
        d.rounded_rectangle((px0, py0, px1, py1), 22 * S, fill=(28, 22, 16, 238), outline=(*GOLD, 215), width=3 * S)
        d.rounded_rectangle((px0 + 10 * S, py0 + 10 * S, px1 - 10 * S, py1 - 10 * S), 16 * S,
                            outline=(220, 184, 108, 95), width=2 * S)
        # Heading banner at top of panel
        hy = 528 * S
        d.rounded_rectangle((ix0, 496 * S, ix1, 560 * S), 10 * S, fill=(146, 26, 20, 245))
        h_sz = next((sz for sz in range(40, 22, -2) if display(sz * S).getlength(heading) <= 680 * S), 22)
        d.text((cx_ku, hy), heading, font=display(h_sz * S), fill=(255, 248, 231, 255), anchor="mm")

        if mode == "madori" and rooms:
            rx0, ry0, rx1, ry1 = 194 * S, 586 * S, 886 * S, (1096 if foot_note else 1134) * S
            rw, rh = rx1 - rx0, ry1 - ry0
            for idx, rm in enumerate(rooms):
                appear = out_cubic((moment - 0.12 - idx * 0.28) / 0.45)
                if appear <= 0:
                    continue
                bx0, by0, bx1, by1 = (float(v) for v in rm["box"])
                x0, y0 = round(rx0 + bx0 * rw), round(ry0 + by0 * rh)
                x1, y1 = round(rx0 + bx1 * rw), round(ry0 + by1 * rh)
                tone = rm.get("tone", "tatami")
                accent = bool(rm.get("accent"))
                fill_rgb = (182, 166, 114) if tone == "tatami" else (112, 96, 80)
                alpha = round(235 * appear)
                d.rectangle((x0, y0, x1, y1), fill=(*fill_rgb, alpha),
                            outline=(*(RED if accent else GOLD), round(255 * appear)), width=(6 if accent else 4) * S)
                if tone == "tatami":
                    mid_x, mid_y = (x0 + x1) // 2, (y0 + y1) // 2
                    d.line((mid_x, y0, mid_x, y1), fill=(92, 82, 52, round(150 * appear)), width=2 * S)
                    d.line((x0, mid_y, x1, mid_y), fill=(92, 82, 52, round(150 * appear)), width=2 * S)
                cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
                nm = rm.get("name", "")
                sb = rm.get("sub", "")
                box_w = max(104, (x1 - x0) // S - 20)
                nsz = next((sz for sz in range(40, 24, -2) if display(sz * S).getlength(nm) <= box_w * S), 24)
                d.text((cx, cy - (22 * S if sb else 0)), nm, font=display(nsz * S),
                       fill=(255, 252, 240, round(255 * appear)), anchor="mm",
                       stroke_width=4 * S, stroke_fill=(18, 12, 8, round(245 * appear)))
                if sb:
                    ssz = next((sz for sz in range(30, 20, -2) if display(sz * S).getlength(sb) <= box_w * S), 20)
                    scol = (255, 224, 112) if accent else (244, 237, 221)
                    d.text((cx, cy + 26 * S), sb, font=display(ssz * S),
                           fill=(*scol, round(255 * appear)), anchor="mm",
                           stroke_width=3 * S, stroke_fill=(18, 12, 8, round(240 * appear)))
        else:
            count = max(1, min(4, len(rows)))
            top_y = 582
            avail_h = (1100 if foot_note else 1142) - top_y
            pitch_y = avail_h // count
            for idx, row in enumerate(rows[:4]):
                appear = out_cubic((moment - 0.06 - idx * 0.14) / 0.34)
                if appear <= 0:
                    continue
                cy0 = (top_y + idx * pitch_y) * S
                cy1 = cy0 + (pitch_y - 14) * S
                accent = bool(row.get("accent"))
                c_fill = (52, 26, 20, round(228 * appear)) if accent else (40, 32, 24, round(215 * appear))
                c_out = (*(RED if accent else GOLD), round(210 * appear))
                d.rounded_rectangle((ix0, cy0, ix1, cy1), 14 * S, fill=c_fill, outline=c_out, width=2 * S)
                lbl_txt = row.get("label", "")
                edo_txt = row.get("edo", "")
                mod_txt = row.get("modern", "")
                mid_y = (cy0 + cy1) // 2 - (12 * S if "share" in row else 0)
                val_str = f"{edo_txt} → {mod_txt}" if edo_txt and mod_txt else (mod_txt or edo_txt)
                vsz = next((sz for sz in range(38, 20, -2) if display(sz * S).getlength(val_str) <= 336 * S), 20)
                v_w = display(vsz * S).getlength(val_str)
                max_lbl_w = max(180 * S, (tx_r - tx_l) - v_w - 28 * S)
                lsz = next((sz for sz in range(36, 18, -2) if display(sz * S).getlength(lbl_txt) <= min(326 * S, max_lbl_w)), 18)
                d.text((tx_l, mid_y), lbl_txt, font=display(lsz * S),
                       fill=(*IVORY, round(255 * appear)), anchor="lm", stroke_width=3 * S, stroke_fill=(12, 9, 7, round(245 * appear)))
                vcol = (255, 214, 92) if accent else (246, 228, 178)
                d.text((tx_r, mid_y), val_str, font=display(vsz * S),
                       fill=(*vcol, round(255 * appear)), anchor="rm", stroke_width=4 * S, stroke_fill=(12, 9, 7, round(245 * appear)))
                if "share" in row:
                    bar_y = cy1 - 22 * S
                    bar_w = tx_r - tx_l
                    d.rounded_rectangle((tx_l, bar_y - 6 * S, tx_l + bar_w, bar_y + 6 * S), 6 * S,
                                        fill=(20, 15, 12, round(210 * appear)))
                    fill_w = max(14 * S, round(bar_w * clamp(float(row["share"])) * appear))
                    bcol = (232, 74, 58) if accent else (220, 184, 108)
                    d.rounded_rectangle((tx_l, bar_y - 6 * S, tx_l + fill_w, bar_y + 6 * S), 6 * S,
                                        fill=(*bcol, round(245 * appear)))

        if foot_note:
            f_ap = ease((moment - 0.55) / 0.4)
            if f_ap > 0:
                fsz = next((sz for sz in range(28, 19, -1) if display(sz * S).getlength(foot_note) <= 696 * S), 19)
                d.text((cx_ku, 1134 * S), foot_note, font=display(fsz * S),
                       fill=(242, 222, 168, round(245 * f_ap)), anchor="mm")

        smooth = layer.resize((W, H), Image.Resampling.LANCZOS)
        page.paste(smooth, (0, 0), smooth)
        return page

    return frame


def jintai_zu(spec):
    """Animated NHK-Special-style Human Body & Biometrics diagram ("kind": "jintai") inside y = 478..1172 (uncovered center
    window of style "jintai"): crisp MRI-slate panel, bio-mint borders, and staggered MPLUS1p-Black clinical metric rows."""
    def norm(s):
        return (str(s or "").replace("㎡", "平米").replace("㎞", "km").replace("㎝", "cm").replace("㎜", "mm")).strip()

    def gothic(size):
        path = ROOT / "fonts" / "MPLUS1p-Black.ttf"
        from PIL import ImageFont
        return ImageFont.truetype(str(path), size) if path.exists() else render.face_of("Sans", size, True)

    base = gradient((8, 24, 30), (4, 11, 15))
    heading = norm(spec.get("heading") or "人体・生体データ比較")
    foot_note = norm(spec.get("note") or "")
    rows = [{**r, "label": norm(r.get("label")), "sub": norm(r.get("sub")), "value": norm(r.get("value"))}
            for r in (spec.get("rows") or [])]

    def frame(moment):
        page = base.copy()
        layer = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        # Cinema v4.0 centered clinical biometric grid panel at cx = 540 inside x = 166..914 (< 920 right-rail), y = 478..1172
        px0, py0, px1, py1 = 166 * S, 478 * S, 914 * S, 1172 * S
        cx_zu = (px0 + px1) // 2
        ix0, ix1 = 186 * S, 894 * S
        tx_l, tx_r = 204 * S, 876 * S
        d.rounded_rectangle((px0, py0, px1, py1), 22 * S, fill=(9, 25, 32, 242), outline=(79, 240, 200, 215), width=3 * S)
        for gx in range(px0 + 88 * S, px1, 88 * S):
            d.line((gx, py0 + 70 * S, gx, py1 - 14 * S), fill=(79, 240, 200, 22), width=2)
        d.rounded_rectangle((ix0, 496 * S, ix1, 560 * S), 10 * S, fill=(15, 118, 110, 248))
        h_sz = next((sz for sz in range(40, 22, -2) if gothic(sz * S).getlength(heading) <= 680 * S), 22)
        d.text((cx_zu, 528 * S), heading, font=gothic(h_sz * S), fill=(236, 254, 255, 255), anchor="mm")

        count = max(1, min(4, len(rows)))
        top_y = 582
        avail_h = (1100 if foot_note else 1142) - top_y
        pitch_y = avail_h // count
        for idx, row in enumerate(rows[:4]):
            appear = out_cubic((moment - 0.10 - idx * 0.22) / 0.46)
            if appear <= 0:
                continue
            cy0 = (top_y + idx * pitch_y) * S
            cy1 = cy0 + (pitch_y - 14) * S
            accent = bool(row.get("accent"))
            c_fill = (38, 16, 24, round(232 * appear)) if accent else (14, 36, 44, round(224 * appear))
            c_out = (255, 56, 92, round(225 * appear)) if accent else (79, 240, 200, round(185 * appear))
            d.rounded_rectangle((ix0, cy0, ix1, cy1), 14 * S, fill=c_fill, outline=c_out, width=2 * S)
            lbl_txt = row.get("label", "")
            val_txt = row.get("value", "")
            mid_y = (cy0 + cy1) // 2 - (12 * S if "share" in row else 0)
            lsz = next((sz for sz in range(36, 23, -2) if gothic(sz * S).getlength(lbl_txt) <= 410 * S), 23)
            d.text((tx_l, mid_y), lbl_txt, font=gothic(lsz * S),
                   fill=(236, 254, 255, round(255 * appear)), anchor="lm", stroke_width=3 * S, stroke_fill=(4, 10, 14, round(245 * appear)))
            vsz = next((sz for sz in range(40, 24, -2) if gothic(sz * S).getlength(val_txt) <= 330 * S), 24)
            vcol = (255, 102, 128) if accent else (79, 240, 200)
            d.text((tx_r, mid_y), val_txt, font=gothic(vsz * S),
                   fill=(*vcol, round(255 * appear)), anchor="rm", stroke_width=4 * S, stroke_fill=(4, 10, 14, round(245 * appear)))
            if "share" in row:
                bar_y = cy1 - 22 * S
                bar_w = tx_r - tx_l
                d.rounded_rectangle((tx_l, bar_y - 6 * S, tx_l + bar_w, bar_y + 6 * S), 6 * S,
                                    fill=(6, 15, 20, round(215 * appear)))
                fill_w = max(14 * S, round(bar_w * clamp(float(row["share"])) * appear))
                bcol = (255, 56, 92) if accent else (45, 212, 191)
                d.rounded_rectangle((tx_l, bar_y - 6 * S, tx_l + fill_w, bar_y + 6 * S), 6 * S,
                                    fill=(*bcol, round(248 * appear)))

        if foot_note:
            f_ap = ease((moment - 0.55) / 0.4)
            if f_ap > 0:
                fsz = next((sz for sz in range(28, 20, -1) if gothic(sz * S).getlength(foot_note) <= 780 * S), 20)
                d.text((cx_zu, 1134 * S), foot_note, font=gothic(fsz * S),
                       fill=(153, 246, 228, round(245 * f_ap)), anchor="mm")

        smooth = layer.resize((W, H), Image.Resampling.LANCZOS)
        page.paste(smooth, (0, 0), smooth)
        return page

    return frame


KINDS = {"chizu": chizu, "sunpou": sunpou, "kazu": kazu, "kurashi": kurashi, "jintai": jintai_zu}


def main(argv):
    if argv and argv[0] == "land":
        box = (98, 8, 160, 56)
        rest = argv[1:]
        if "--box" in rest:
            where = rest.index("--box")
            box = tuple(float(value) for value in rest[where + 1].split(","))
            rest = rest[:where] + rest[where + 2:]
        return land(rest[0], box, rest[1:])
    at = None
    if "--at" in argv:
        where = argv.index("--at")
        at = float(argv[where + 1])
        argv = argv[:where] + argv[where + 2:]
    if len(argv) != 2:
        raise SystemExit(__doc__)
    spec = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    if spec.get("kind") not in KINDS:
        raise SystemExit(f'{argv[0]}: "kind" is one of {", ".join(KINDS)}')
    spec["seconds"] = min(5.0, float(spec.get("seconds", 4.5)))   # every picture at most 5 seconds on screen
    frame = KINDS[spec["kind"]](spec)
    out = Path(argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    if at is not None:
        frame(at).save(out, quality=92)
        return print(out)
    process = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-crf", "18",
                                "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)],
                               stdin=subprocess.PIPE)
    for number in range(round(spec["seconds"] * FPS)):
        process.stdin.write(frame(number / FPS).convert("RGB").tobytes())
    process.stdin.close()
    if process.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{out}: {spec['seconds']} s")


if __name__ == "__main__":
    main(sys.argv[1:])
