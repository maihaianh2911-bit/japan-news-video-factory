"""Channel 14 ("chiri"): High-Impact Viral Japanese Map & Survival/Paradox Geography Renderer.

Upgraded (15/12/2026 — Direction 1) to eliminate 0–5s viewer drop-off and match top 150K–1M+ view Japanese map TikToks:
- Deep royal cobalt-sapphire ocean (`#073666`) with glowing cyan coastal rim (`#38bdf8`) so islands & straits pop in 0.1s.
- Vivid candy-saturated prefecture/zone fills (`fill_alpha=178`) + crisp white inner boundary (`#ffffff`) + outer glow.
- Instant `0.0s` visual hook primitives:
  * `impact`: `"danger_circle"` (e.g. giant pulsing red `1分` tsunami zone), `"counter_circle"` (giant `7つの県` badge),
    or `"alert_banner"`.
  * `marks`: bold red `❌` (`"x"`), giant bouncing `？` (`"question"`), or `！` (`"bang"`) right on the map at `0.0s`.
  * Fast `0.0s -> 1.6s` `"hook_slam"` zoom curve on Scene 1 + hard guardrail preventing uncolored ground photos from
    hiding the opening `0.0s–3.5s` map hook.
- Giant 2-row TV-variety Gothic top headline (`74–78px`, automatic red/yellow pop on numbers, `「…」`, `なぜ`, keywords)
  + unboxed heavy-stroke progressive bottom subtitle synced to VOICEVOX mora timing.
"""
import concurrent.futures
from functools import lru_cache
import gzip
import json
import math
import os
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
DATA_PATH = Path(__file__).resolve().parent / "data" / "japan_prefs.json.gz"
TILES_CACHE = Path(os.environ.get("CHIRI_TILE_CACHE", Path.home() / ".cache" / "news-chiri-tiles"))

TTC_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


@lru_cache(maxsize=1)
def _jp_bold_index() -> int:
    if Path(TTC_BOLD).exists():
        for idx in range(10):
            try:
                f = ImageFont.truetype(TTC_BOLD, 40, index=idx)
                if "JP" in " ".join(f.getname()):
                    return idx
            except Exception:
                break
    return 0


@lru_cache(maxsize=48)
def font_bold(size: int):
    if Path(TTC_BOLD).exists():
        return ImageFont.truetype(TTC_BOLD, size, index=_jp_bold_index())
    from . import render as R
    return R.face_of("Sans", size, True)


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease_in_out(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def ease_out_cubic(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def hex_rgb(color: str, default=(255, 56, 56)):
    if isinstance(color, (list, tuple)) and len(color) >= 3:
        return (int(color[0]), int(color[1]), int(color[2]))
    if isinstance(color, str) and color.startswith("#") and len(color) == 7:
        return (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))
    return default


def _read_share(marks: tuple, u: float) -> float:
    if not marks:
        return clamp(u)
    before = marks[0]
    if u <= before[1]:
        return before[0]
    for mark in marks[1:]:
        if u < mark[1]:
            denom = max(1e-5, mark[1] - before[1])
            return before[0] + (mark[0] - before[0]) * (u - before[1]) / denom
        before = mark
    return before[0]


@lru_cache(maxsize=1)
def load_japan_prefs() -> dict:
    if not DATA_PATH.exists():
        return {}
    with gzip.open(DATA_PATH, "rb") as f:
        return json.loads(f.read().decode("utf-8"))


def lonlat_to_tile_xy(lon: float, lat: float, z: int):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lat_rad = math.radians(max(-85.05, min(85.05, lat)))
    y = (1.0 - math.asinh(math.tan(lat_rad)) / math.pi) / 2.0 * n
    return x, y


def _is_fallback_ocean(im: Image.Image) -> bool:
    arr = np.asarray(im)
    return int(np.ptp(arr)) <= 4 and abs(int(arr[0, 0, 0]) - 11) <= 3 and abs(int(arr[0, 0, 2]) - 72) <= 4


def fetch_aerial_tile(z: int, tx: int, ty: int, source: str = "gsi") -> Image.Image:
    TILES_CACHE.mkdir(parents=True, exist_ok=True)
    cache = TILES_CACHE / f"{source}_{z}_{tx}_{ty}.jpg"
    if cache.exists() and cache.stat().st_size > 500:
        im = Image.open(cache).convert("RGB")
        if not (z > 9 and _is_fallback_ocean(im)):
            return im
    urls = (
        [f"https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{tx}/{ty}.jpg",
         f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"]
        if source != "esri"
        else [f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"]
    )
    for url in urls:
        for _ in range(2):
            try:
                req = Request(url, headers={"User-Agent": "JapanGeoFactory/1.0"})
                data = urlopen(req, timeout=7).read()
                if len(data) > 500:
                    cache.write_bytes(data)
                    return Image.open(cache).convert("RGB")
            except Exception:
                pass
    if z > 9:
        step = 2 ** (z - 9)
        parent = fetch_aerial_tile(9, tx // step, ty // step, source=source)
        sub_sz = 256 // step
        sx = (tx % step) * sub_sz
        sy = (ty % step) * sub_sz
        im = parent.crop((sx, sy, sx + sub_sz, sy + sub_sz)).resize((256, 256), Image.Resampling.BICUBIC)
        im.save(cache, quality=92)
        return im
    ocean = Image.new("RGB", (256, 256), (9, 46, 92))
    ocean.save(cache, quality=90)
    return ocean


def rings_in_box(west: float, south: float, east: float, north: float) -> list:
    prefs = load_japan_prefs()
    found = []
    for rings in prefs.values():
        for ring in rings:
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) >= west and min(lons) <= east and max(lats) >= south and min(lats) <= north:
                found.append(ring)
    return found


def resolve_polygons(poly_specs: dict) -> dict:
    """Resolve named polygon specs against compressed Japan prefectures or custom rings."""
    prefs = load_japan_prefs()
    out = {}
    for key, spec in (poly_specs or {}).items():
        color = hex_rgb(spec.get("color", "#ff3838"))
        if "rings" in spec:
            out[key] = {"rings": spec["rings"], "color": color}
            continue
        pref_names = spec.get("prefs") or ([spec["pref"]] if spec.get("pref") else [])
        bbox = spec.get("bbox")
        ex_bbox = spec.get("exclude_bbox")
        min_pts = int(spec.get("min_points", 4))
        rings = []
        for pname in pref_names:
            for ring in prefs.get(pname, []):
                if len(ring) < min_pts:
                    continue
                lons = [p[0] for p in ring]
                lats = [p[1] for p in ring]
                cx, cy = (min(lons) + max(lons)) / 2.0, (min(lats) + max(lats)) / 2.0
                if bbox and not (bbox[0] <= cx <= bbox[2] and bbox[1] <= cy <= bbox[3]):
                    continue
                if ex_bbox and (ex_bbox[0] <= cx <= ex_bbox[2] and ex_bbox[1] <= cy <= ex_bbox[3]):
                    continue
                rings.append(ring)
        out[key] = {"rings": rings, "color": color}
    return out


class SatelliteCanvas:
    """Pre-stitched satellite or offline vector map canvas with deep royal-cobalt ocean & bright coastal shelf glow."""

    def __init__(self, west: float, south: float, east: float, north: float, z: int,
                 local_rings: list, source: str = "gsi", offline: bool = False):
        self.z = z
        x0f, y0f = lonlat_to_tile_xy(west, north, z)
        x1f, y1f = lonlat_to_tile_xy(east, south, z)
        self.tx0, self.ty0 = int(math.floor(x0f)), int(math.floor(y0f))
        self.tx1, self.ty1 = int(math.ceil(x1f)), int(math.ceil(y1f))
        cols = max(1, self.tx1 - self.tx0 + 1)
        rows = max(1, self.ty1 - self.ty0 + 1)

        if offline:
            canvas = Image.new("RGB", (cols * 256, rows * 256), (9, 48, 96))
            cdraw = ImageDraw.Draw(canvas)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    cdraw.polygon(pts, fill=(48, 94, 58), outline=(120, 180, 132))
            self.base = canvas
            return

        canvas = Image.new("RGB", (cols * 256, rows * 256), (9, 48, 96))
        coords = [(tx, ty) for ty in range(self.ty0, self.ty1 + 1) for tx in range(self.tx0, self.tx1 + 1)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            tiles = list(ex.map(lambda c: fetch_aerial_tile(z, c[0], c[1], source=source), coords))
        for (tx, ty), im in zip(coords, tiles):
            canvas.paste(im, ((tx - self.tx0) * 256, (ty - self.ty0) * 256))

        canvas = ImageEnhance.Color(canvas).enhance(1.38)
        canvas = ImageEnhance.Contrast(canvas).enhance(1.12)

        if local_rings and source != "esri":
            land_mask = Image.new("L", canvas.size, 0)
            ldraw = ImageDraw.Draw(land_mask)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    ldraw.polygon(pts, fill=255)
            land_smooth = land_mask.filter(ImageFilter.GaussianBlur(radius=1.8))
            coast_shelf = land_mask.filter(ImageFilter.GaussianBlur(radius=9.0))
            arr = np.asarray(canvas, dtype=np.float32)
            m = np.asarray(land_smooth, dtype=np.float32)[..., None] / 255.0
            shelf = np.clip(np.asarray(coast_shelf, dtype=np.float32)[..., None] / 255.0 * 1.45, 0.0, 1.0)
            deep_sea = np.array([8.0, 44.0, 92.0], dtype=np.float32)
            shallow_sea = np.array([24.0, 108.0, 172.0], dtype=np.float32)
            sea_base = deep_sea * (1.0 - shelf) + shallow_sea * shelf
            sea_tinted = arr * 0.10 + sea_base * 0.90
            # Boost land brightness slightly so coastlines contrast sharply against cobalt sea
            land_bright = np.clip(arr * 1.08 + 6.0, 0.0, 255.0)
            comp = land_bright * m + sea_tinted * (1.0 - m)
            self.base = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8))
        else:
            self.base = canvas

    def lonlat_to_px(self, lon: float, lat: float):
        xf, yf = lonlat_to_tile_xy(lon, lat, self.z)
        return ((xf - self.tx0) * 256.0, (yf - self.ty0) * 256.0)

    def crop_view(self, center_lon: float, center_lat: float, km_wide: float):
        cx, cy = self.lonlat_to_px(center_lon, center_lat)
        meters_per_px = 156543.03392 * math.cos(math.radians(center_lat)) / (2 ** self.z)
        px_wide = max(16.0, (km_wide * 1000.0) / meters_per_px)
        px_tall = px_wide * (H / W)
        scale = W / px_wide

        x0, y0 = cx - px_wide / 2.0, cy - px_tall / 2.0
        x1, y1 = cx + px_wide / 2.0, cy + px_tall / 2.0

        ix0, iy0 = int(math.floor(x0)) - 2, int(math.floor(y0)) - 2
        ix1, iy1 = int(math.ceil(x1)) + 2, int(math.ceil(y1)) + 2
        patch = Image.new("RGB", (max(4, ix1 - ix0), max(4, iy1 - iy0)), (8, 44, 92))
        sx0, sy0 = max(0, ix0), max(0, iy0)
        sx1, sy1 = min(self.base.width, ix1), min(self.base.height, iy1)
        if sx1 > sx0 and sy1 > sy0:
            patch.paste(self.base.crop((sx0, sy0, sx1, sy1)), (sx0 - ix0, sy0 - iy0))

        a = px_wide / W
        c = x0 - ix0
        e = px_tall / H
        f = y0 - iy0
        frame = patch.transform((W, H), Image.Transform.AFFINE, (a, 0, c, 0, e, f), resample=Image.Resampling.BICUBIC)

        def to_screen(lon: float, lat: float):
            px, py = self.lonlat_to_px(lon, lat)
            return ((px - x0) * scale, (py - y0) * scale)

        return frame.convert("RGBA"), to_screen


def draw_glowing_polygons(frame: Image.Image, rings_lonlat, to_screen, color_rgb,
                          fill_alpha=172, border_alpha=252, border_w=6, glow_r=11, white_rim=True):
    """Render high-contrast candy-vivid prefecture/zone blocks with crisp white inner border & glowing halo."""
    if (fill_alpha <= 0 and border_alpha <= 0) or not rings_lonlat:
        return frame
    fill_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stroke_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    white_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(fill_layer, "RGBA")
    sdraw = ImageDraw.Draw(stroke_layer, "RGBA")
    wdraw = ImageDraw.Draw(white_layer, "RGBA")

    drawn = False
    for ring in rings_lonlat:
        pts = [to_screen(pt[0], pt[1]) for pt in ring]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        if max(xs) < -60 or min(xs) > W + 60 or max(ys) < -60 or min(ys) > H + 60:
            continue
        drawn = True
        if fill_alpha > 0:
            fdraw.polygon(pts, fill=(*color_rgb, int(fill_alpha)))
        if border_alpha > 0:
            sdraw.line(pts + [pts[0]], fill=(*color_rgb, int(border_alpha)), width=border_w, joint="curve")
            if white_rim:
                wdraw.line(pts + [pts[0]], fill=(255, 255, 255, min(245, int(border_alpha * 0.94))),
                           width=max(2, border_w // 2), joint="curve")

    if not drawn:
        return frame
    if glow_r > 0:
        sw, sh = W // 3, H // 3
        glow = stroke_layer.resize((sw, sh), Image.Resampling.BILINEAR).filter(
            ImageFilter.GaussianBlur(radius=max(1.2, glow_r / 2.8))
        ).resize((W, H), Image.Resampling.BILINEAR)
        frame = Image.alpha_composite(frame, glow)
    frame = Image.alpha_composite(frame, fill_layer)
    frame = Image.alpha_composite(frame, stroke_layer)
    if white_rim:
        frame = Image.alpha_composite(frame, white_layer)
    return frame


def draw_map_badge(frame: Image.Image, xy, text: str, border_rgb, size=40, alpha_mul=1.0,
                   placed_boxes: list | None = None):
    if alpha_mul <= 0.02 or not text:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    f = font_bold(size)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 24, 13
    half_w, half_h = tw / 2 + pad_x, th / 2 + pad_y
    cx = max(half_w + 20, min(W - half_w - 20, xy[0]))
    cy = max(325, min(1315, xy[1]))

    if placed_boxes is not None:
        margin = 12
        for _ in range(6):
            conflict = next(
                (pb for pb in placed_boxes
                 if cx - half_w - margin < pb[2] and cx + half_w + margin > pb[0]
                 and cy - half_h - margin < pb[3] and cy + half_h + margin > pb[1]),
                None,
            )
            if conflict is None:
                break
            p_mid_y = (conflict[1] + conflict[3]) / 2.0
            if cy >= p_mid_y and conflict[3] + margin + half_h <= 1315:
                cy = conflict[3] + margin + half_h
            elif conflict[1] - margin - half_h >= 325:
                cy = conflict[1] - margin - half_h
            else:
                cy = min(1315, conflict[3] + margin + half_h)

    x0, y0 = cx - half_w, cy - half_h
    x1, y1 = cx + half_w, cy + half_h
    if placed_boxes is not None:
        placed_boxes.append((x0, y0, x1, y1))
    # Shadow + crisp white outer rim + colored inner badge for maximum legibility over bright colors
    d.rounded_rectangle((x0 + 3, y0 + 5, x1 + 3, y1 + 5), radius=16, fill=(0, 0, 0, int(155 * alpha_mul)))
    d.rounded_rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), radius=18, fill=(255, 255, 255, int(245 * alpha_mul)))
    d.rounded_rectangle((x0, y0, x1, y1), radius=16,
                        fill=(12, 20, 36, int(236 * alpha_mul)),
                        outline=(*border_rgb, int(255 * alpha_mul)), width=4)
    d.text((cx, cy - 2), text, font=f, fill=(255, 255, 255, int(255 * alpha_mul)), anchor="mm",
           stroke_width=3, stroke_fill=(0, 0, 0, int(230 * alpha_mul)))
    return Image.alpha_composite(frame, layer)


def draw_map_marks(frame: Image.Image, marks: list, to_screen, t_sec: float) -> Image.Image:
    """Draw bold viral map symbols (`❌` roadblocks, bouncing `？` / `！`) directly at geographic coordinates."""
    if not marks:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for idx, mk in enumerate(marks):
        xy = to_screen(*mk["at"]) if "at" in mk else tuple(mk.get("xy", (540, 860)))
        cx, cy = xy[0], xy[1]
        kind = mk.get("kind", "x")
        sz = float(mk.get("size", 42))
        pulse = 1.0 + 0.08 * math.sin(t_sec * 6.0 + idx * 1.3)
        r = sz * pulse
        if kind == "x":
            for w_line, col in ((18, (0, 0, 0, 215)), (14, (255, 255, 255, 250)), (9, (245, 34, 28, 255))):
                d.line((cx - r, cy - r, cx + r, cy + r), fill=col, width=w_line)
                d.line((cx - r, cy + r, cx + r, cy - r), fill=col, width=w_line)
        else:
            txt = mk.get("text") or ("？" if kind == "question" else "！")
            col = hex_rgb(mk.get("color", "#ffe600" if kind == "question" else "#ff2e1f"))
            f = font_bold(max(28, round(r * 1.7)))
            dy = math.sin(t_sec * 5.5 + idx) * 6.0
            d.text((cx, cy + dy + 4), txt, font=f, fill=(0, 0, 0, 210), anchor="mm",
                   stroke_width=11, stroke_fill=(0, 0, 0, 210))
            d.text((cx, cy + dy), txt, font=f, fill=(*col, 255), anchor="mm",
                   stroke_width=5, stroke_fill=(255, 255, 255, 250))
    return Image.alpha_composite(frame, layer)


def draw_impact_overlay(frame: Image.Image, impact: dict, to_screen, t_sec: float) -> Image.Image:
    """Draw 0.0s viral focal overlays: giant pulsing red danger zone (`1分`), circular counter (`7つの県`), or alert."""
    if not impact or not isinstance(impact, dict):
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    kind = impact.get("kind", "danger_circle")
    big = str(impact.get("big", ""))
    sub = str(impact.get("sub", ""))

    if kind == "danger_circle":
        cx, cy = to_screen(*impact["at"]) if "at" in impact else tuple(impact.get("xy", (540, 860)))
        base_r = float(impact.get("radius", 122))
        col = hex_rgb(impact.get("color", "#ff261b"))
        # Expanding shockwave rings
        for off in (0.0, 0.5):
            ph = (t_sec * 0.95 + off) % 1.0
            rr = base_r * (0.92 + 0.68 * ph)
            al = int(225 * (1.0 - ph) ** 1.35)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(*col, al), width=6)
        # Translucent glowing red danger zone + crisp white/red rim
        pulse_r = base_r * (1.0 + 0.035 * math.sin(t_sec * 5.5))
        d.ellipse((cx - pulse_r, cy - pulse_r, cx + pulse_r, cy + pulse_r),
                  fill=(*col, 136), outline=(255, 255, 255, 235), width=5)
        if big:
            fb = font_bold(int(impact.get("size", 76)))
            ty = cy - 14 if sub else cy - 2
            d.text((cx, ty), big, font=fb, fill=(255, 255, 255, 255), anchor="mm",
                   stroke_width=8, stroke_fill=(150, 12, 10, 250))
        if sub:
            fs = font_bold(30)
            d.text((cx, cy + 44), sub, font=fs, fill=(255, 238, 85, 255), anchor="mm",
                   stroke_width=5, stroke_fill=(0, 0, 0, 240))

    elif kind == "counter_circle":
        cx, cy = tuple(impact.get("xy", (186, 1145)))
        r = float(impact.get("radius", 104))
        bg_col = hex_rgb(impact.get("color", "#0b2e59"))
        d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=(0, 0, 0, 170))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*bg_col, 242), outline=(255, 255, 255, 250), width=7)
        if big:
            fb = font_bold(int(impact.get("size", 94)))
            d.text((cx, cy - 22 if sub else cy), big, font=fb, fill=(255, 234, 45, 255), anchor="mm",
                   stroke_width=6, stroke_fill=(0, 0, 0, 235))
        if sub:
            fs = font_bold(32)
            d.text((cx, cy + 46), sub, font=fs, fill=(255, 255, 255, 255), anchor="mm",
                   stroke_width=4, stroke_fill=(0, 0, 0, 220))

    elif kind == "alert_banner" and big:
        cx, cy = tuple(impact.get("xy", (540, 385)))
        fb = font_bold(42)
        bb = d.textbbox((0, 0), big, font=fb)
        hw = (bb[2] - bb[0]) / 2 + 34
        hh = 38
        d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), radius=18,
                            fill=(220, 24, 20, 242), outline=(255, 235, 59, 250), width=5)
        d.text((cx, cy - 2), big, font=fb, fill=(255, 255, 255, 255), anchor="mm",
               stroke_width=4, stroke_fill=(0, 0, 0, 230))

    return Image.alpha_composite(frame, layer)


def draw_pulsing_ring(frame: Image.Image, xy, t_sec: float, color_rgb=(255, 230, 0)):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for offset in (0.0, 0.5):
        phase = (t_sec * 1.25 + offset) % 1.0
        r = 22 + phase * 76
        alpha = int(250 * (1.0 - phase) ** 1.25)
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=(*color_rgb, alpha), width=6)
    d.ellipse((xy[0] - 11, xy[1] - 11, xy[0] + 11, xy[1] + 11), fill=(*color_rgb, 250), outline=(255, 255, 255, 255), width=3)
    return Image.alpha_composite(frame, layer)


def draw_dashed_curve(frame: Image.Image, p0, p1, progress: float, color_rgb=(255, 230, 59), bend=-95.0):
    if progress <= 0.02:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    mx, my = (p0[0] + p1[0]) / 2.0, (p0[1] + p1[1]) / 2.0
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy) or 1.0
    cx, cy = mx - dy / length * bend, my + dx / length * bend

    steps = 48
    pts = []
    max_i = max(2, int(steps * min(1.0, progress)))
    for i in range(max_i + 1):
        u = i / steps
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * cx + u ** 2 * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * cy + u ** 2 * p1[1]
        pts.append((x, y))

    for i in range(0, len(pts) - 1, 2):
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(0, 0, 0, 215), width=13)
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(*color_rgb, 255), width=7)

    if len(pts) >= 2:
        tx, ty = pts[-1]
        px, py = pts[-2]
        ang = math.atan2(ty - py, tx - px)
        ah = 26
        a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
        a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
        d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 230))
    return Image.alpha_composite(frame, layer)


def draw_polyline_route(frame: Image.Image, screen_pts: list, progress: float, color_rgb=(56, 189, 248), width=9):
    if progress <= 0.02 or len(screen_pts) < 2:
        return frame
    segs = []
    total_len = 0.0
    for a, b in zip(screen_pts, screen_pts[1:]):
        seg_l = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, seg_l))
        total_len += seg_l
    if total_len <= 1.0:
        return frame
    target = total_len * clamp(progress)
    pts = [screen_pts[0]]
    acc = 0.0
    for a, b, seg_l in segs:
        if acc + seg_l <= target:
            pts.append(b)
            acc += seg_l
        else:
            rem = (target - acc) / max(1e-6, seg_l)
            pts.append((a[0] + (b[0] - a[0]) * rem, a[1] + (b[1] - a[1]) * rem))
            break
    if len(pts) < 2:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    d.line(pts, fill=(0, 0, 0, 205), width=width + 6, joint="curve")
    d.line(pts, fill=(*color_rgb, 252), width=width, joint="curve")
    tx, ty = pts[-1]
    px, py = pts[-2]
    ang = math.atan2(ty - py, tx - px)
    ah = 22
    a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
    a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
    d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 225))
    return Image.alpha_composite(frame, layer)


def _headline_char_colors(row: str, row_idx: int, keywords: tuple) -> list[tuple[int, int, int]]:
    """Assign high-impact Japanese TV-variety colors (Vermilion Red on numbers/brackets, Electric Yellow on punch row)."""
    base = (255, 255, 255) if row_idx == 0 else (255, 230, 28)
    red = (255, 44, 30)
    yellow = (255, 232, 24)
    cols = [base] * len(row)

    # Highlight keywords in yellow (on row 0) or vermilion-red (on row 1)
    for kw in keywords:
        if not kw or len(kw) < 2:
            continue
        pos = 0
        while True:
            idx = row.find(kw, pos)
            if idx == -1:
                break
            c_use = yellow if row_idx == 0 else red
            for k in range(idx, idx + len(kw)):
                cols[k] = c_use
            pos = idx + len(kw)

    # Pop numbers + counter units (1分, 7つ, 0本, 1ミリ, 2つの国, 300m, etc.) and 「…」 in vivid Vermilion-Red!
    for m in re.finditer(r"(\d+[.,]?\d*(?:分|秒|時間|つ|本|ミリ|キロ|km|m|%|倍|県|国|人)?|「[^」]+」)", row):
        for k in range(m.start(), m.end()):
            cols[k] = red
    return cols


@lru_cache(maxsize=8)
def _top_header_layer(kicker: str, masthead: str, keywords: tuple = ()) -> Image.Image:
    """Giant 2-row ultra-bold Japanese TV-variety headline across the top without wasting space on tiny pills."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(340):
        a = int(196 * (1.0 - y / 340.0) ** 1.45)
        d.line((0, y, W, y), fill=(4, 10, 22, a))

    rows = [r.strip() for r in (masthead or "").splitlines() if r.strip()]
    if not rows:
        return layer
    if len(rows) == 1 and len(rows[0]) > 12:
        mid = len(rows[0]) // 2
        rows = [rows[0][:mid], rows[0][mid:]]
    rows = rows[:2]

    for idx, row in enumerate(rows):
        size = 76 if idx == 0 else 74
        while size > 44 and d.textlength(row, font=font_bold(size)) > 996:
            size -= 2
        f = font_bold(size)
        y = 132 if len(rows) == 2 and idx == 0 else (234 if len(rows) == 2 else 178)
        char_cols = _headline_char_colors(row, idx, keywords)
        total_w = sum(d.textlength(ch, font=f) for ch in row)

        # Pass 1: heavy outer black drop-shadow + thick black outline across the whole joined row
        d.text((W / 2, y + 6), row, font=f, fill=(0, 0, 0, 210), anchor="mm",
               stroke_width=14, stroke_fill=(0, 0, 0, 210))
        d.text((W / 2, y), row, font=f, fill=(0, 0, 0, 255), anchor="mm",
               stroke_width=12, stroke_fill=(6, 10, 20, 255))

        # Pass 2: crisp white inner rim on red characters + vivid foreground fill
        cx = W / 2 - total_w / 2
        for ch, rgb in zip(row, char_cols):
            cw = d.textlength(ch, font=f)
            if rgb == (255, 44, 30):
                d.text((cx + cw / 2, y), ch, font=f, fill=(*rgb, 255), anchor="mm",
                       stroke_width=4, stroke_fill=(255, 255, 255, 250))
                d.text((cx + cw / 2, y), ch, font=f, fill=(*rgb, 255), anchor="mm")
            else:
                d.text((cx + cw / 2, y), ch, font=f, fill=(*rgb, 255), anchor="mm")
            cx += cw
    return layer


@lru_cache(maxsize=1)
def _bottom_shade() -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(1310, H):
        share = (y - 1310) / (H - 1310)
        a = int(205 * (share ** 1.15))
        d.line((0, y, W, y), fill=(4, 10, 20, a))
    return layer


def _wrap_caption(text: str) -> list[str]:
    wrapped = []
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if len(ln) > 17:
            mid = len(ln) // 2
            best = mid
            for off in range(7):
                for cand in (mid + off, mid - off):
                    if 3 < cand < len(ln) - 3 and ln[cand - 1] in "、。はがをにでとのも":
                        best = cand
                        break
                if best != mid:
                    break
            wrapped += [ln[:best], ln[best:]]
        else:
            wrapped.append(ln)
    return wrapped[:3]


def draw_caption_and_credit(frame: Image.Image, text: str, keywords: tuple, credit: str,
                            reveal_share: float = 1.0) -> Image.Image:
    """Large unboxed TV-broadcast Gothic Bold bottom subtitle with progressive mora reveal & yellow/red pops."""
    frame = Image.alpha_composite(frame, _bottom_shade())
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    wrapped = _wrap_caption(text)
    if wrapped:
        size = 54
        while size > 38 and max(d.textlength(ln, font=font_bold(size)) for ln in wrapped) > 984:
            size -= 2
        fc = font_bold(size)
        line_h = round(size * 1.44)
        base_y = 1485 - (len(wrapped) - 1) * (line_h // 2)
        total_chars = max(1, sum(len(ln) for ln in wrapped))
        revealed = clamp(reveal_share) * total_chars
        g_idx = 0

        for idx, ln in enumerate(wrapped):
            y = base_y + idx * line_h
            hl_mask = [0] * len(ln)  # 0=white, 1=yellow, 2=red
            for kw in keywords:
                if not kw:
                    continue
                pos = 0
                while True:
                    found = ln.find(kw, pos)
                    if found == -1:
                        break
                    for k in range(found, found + len(kw)):
                        hl_mask[k] = 1
                    pos = found + len(kw)
            for m in re.finditer(r"\d+[.,]?\d*(?:分|秒|時間|つ|本|ミリ|キロ|km|m|%|倍|人)?", ln):
                for k in range(m.start(), m.end()):
                    hl_mask[k] = 1

            total_w = sum(d.textlength(ch, font=fc) for ch in ln)
            cur_x = W / 2 - total_w / 2
            for ch, hl in zip(ln, hl_mask):
                cw = d.textlength(ch, font=fc)
                alpha = 1.0 if reveal_share >= 0.999 else clamp((revealed - g_idx) / 1.2)
                if alpha > 0.01:
                    ez = ease_in_out(alpha)
                    dy = round(4.0 * (1.0 - ez))
                    a_fg = int(255 * ez)
                    a_st = int(248 * ez)
                    fg = (255, 230, 24, a_fg) if hl else (255, 255, 255, a_fg)
                    d.text((cur_x + cw / 2, y + dy + 4), ch, font=fc, fill=(0, 0, 0, int(190 * ez)), anchor="mm",
                           stroke_width=10, stroke_fill=(0, 0, 0, int(190 * ez)))
                    d.text((cur_x + cw / 2, y + dy), ch, font=fc, fill=fg, anchor="mm",
                           stroke_width=8, stroke_fill=(8, 12, 22, a_st))
                cur_x += cw
                g_idx += 1

    if credit:
        fcr = font_bold(22)
        d.text((38, 1662), credit, font=fcr, fill=(230, 236, 245, 185), anchor="lm",
               stroke_width=3, stroke_fill=(0, 0, 0, 210))
    return Image.alpha_composite(frame, layer)


def _render_ground_photo(photo, progress: float) -> Image.Image:
    """Crisp full-bleed vertical ground photo with gentle slow zoom-in."""
    if getattr(photo, "clip", None) is not None:
        src = photo.clip.at(progress * 4.0).convert("RGB")
    elif getattr(photo, "footage", None) is not None:
        idx = min(len(photo.footage.files) - 1, max(0, int(progress * len(photo.footage.files))))
        src = photo.footage.frame(idx).convert("RGB")
    else:
        src = photo.image.convert("RGB")
    fx, fy = getattr(photo, "focus", (0.5, 0.48))
    zoom = 1.0 + 0.075 * clamp(progress)
    scale = max(W / src.width, H / src.height) * zoom
    sw, sh = max(W, round(src.width * scale)), max(H, round(src.height * scale))
    resized = src.resize((sw, sh), Image.Resampling.BICUBIC)
    ox = int(round((sw - W) * clamp(fx)))
    oy = int(round((sh - H) * clamp(fy)))
    cropped = resized.crop((ox, oy, ox + W, oy + H))
    if getattr(photo, "note", ""):
        rgba = cropped.convert("RGBA")
        return draw_map_badge(rgba, (W / 2, 1285), photo.note, (255, 214, 50), size=38)
    return cropped.convert("RGBA")


class ChiriEngine:
    """Stateful pre-stitched map + ground photo renderer for a whole Channel 14 story."""

    def __init__(self, beats, release, photos: dict, offline: bool = False):
        self.beats = beats
        self.release = release
        self.photos = photos or {}
        extra = getattr(release, "extra", None) or {}
        spec = extra.get("chiri") or {}
        self.scene_maps = extra.get("scene_maps") or [None] * len(beats)
        self.kicker = release.kicker or "日本の地図ミステリー"
        self.masthead = release.masthead or (beats[0].headline if beats else release.title)
        self.keywords = tuple(sorted({w for w in (release.keywords or ()) if w}, key=len, reverse=True))

        canvases_spec = spec.get("canvases") or {}
        if not canvases_spec:
            offline = True
            canvases_spec = {"default": {"box": [134.5, 33.1, 137.1, 35.1], "z": 9}}

        self.canvases = {}
        for cname, cinfo in canvases_spec.items():
            w, s, e, n = cinfo["box"]
            z = int(cinfo.get("z", 9))
            source = cinfo.get("source", "gsi")
            lrings = rings_in_box(w - 0.3, s - 0.3, e + 0.3, n + 0.3) if source != "esri" else []
            self.canvases[cname] = SatelliteCanvas(w, s, e, n, z=z, local_rings=lrings, source=source, offline=offline)
        self.default_canvas = next(iter(self.canvases))
        self.polygons = resolve_polygons(spec.get("polygons") or {})

    def render_map_view(self, mspec: dict, u: float, t_abs: float, is_hook_scene: bool = False) -> Image.Image:
        cname = mspec.get("canvas") or self.default_canvas
        canvas = self.canvases.get(cname) or self.canvases[self.default_canvas]
        p_from = mspec.get("from") or [135.75, 34.0, 180.0]
        p_to = mspec.get("to") or p_from

        curve = mspec.get("zoom_curve") or ("hook_slam" if is_hook_scene else "smooth")
        if curve == "hook_slam":
            # Rocket 78% of the zoom travel in the first 34% (~1.6s) of Scene 1 to grab eyeballs immediately!
            if u < 0.34:
                ez = 0.78 * ease_out_cubic(u / 0.34)
            else:
                ez = 0.78 + 0.22 * ease_in_out((u - 0.34) / 0.66)
        else:
            ez = ease_in_out(u)

        lon = p_from[0] + (p_to[0] - p_from[0]) * ez
        lat = p_from[1] + (p_to[1] - p_from[1]) * ez
        km0, km1 = max(1.0, float(p_from[2])), max(1.0, float(p_to[2]))
        km = math.exp(math.log(km0) + (math.log(km1) - math.log(km0)) * ez)

        frame, to_screen = canvas.crop_view(lon, lat, km)

        for layer in mspec.get("layers") or ():
            pinfo = self.polygons.get(layer.get("poly", ""))
            if not pinfo:
                continue
            fin = layer.get("fade_in")
            # On Scene 1 hook, never leave polygons hidden at t=0.0s!
            if is_hook_scene and fin:
                mul = 1.0
            else:
                mul = ease_in_out((u - fin[0]) / max(0.05, fin[1] - fin[0])) if isinstance(fin, list) and len(fin) == 2 else 1.0
            color = hex_rgb(layer["color"]) if "color" in layer else pinfo["color"]
            # Lift legacy timid fill alphas (e.g. 95) into vivid TV-map saturation (168+) unless explicitly tiny (<40)
            raw_fill = int(layer.get("fill", 172))
            if 45 <= raw_fill <= 130:
                raw_fill = min(190, int(raw_fill * 1.65))
            frame = draw_glowing_polygons(
                frame, pinfo["rings"], to_screen, color,
                fill_alpha=int(raw_fill * mul),
                border_alpha=int(layer.get("border", 252) * mul),
                border_w=int(layer.get("width", 6)),
                glow_r=int(layer.get("glow", 11)),
                white_rim=bool(layer.get("white_rim", True)),
            )

        for route in mspec.get("routes") or ():
            span = route.get("span") or [0.05, 0.80]
            prog = clamp((u - span[0]) / max(0.05, span[1] - span[0]))
            spts = [to_screen(pt[0], pt[1]) for pt in route.get("path") or ()]
            frame = draw_polyline_route(frame, spts, prog, hex_rgb(route.get("color", "#38bdf8")),
                                        width=int(route.get("width", 9)))

        for arr in mspec.get("arrows") or ():
            span = arr.get("span") or ([0.0, 0.35] if is_hook_scene else [0.10, 0.75])
            prog = 1.0 if (is_hook_scene and u >= span[1]) else ease_in_out((u - span[0]) / max(0.05, span[1] - span[0]))
            if is_hook_scene:
                prog = max(0.35, prog)  # visible arrow direction right from 0.0s on hook!
            p0 = to_screen(*arr["from"])
            p1 = to_screen(*arr["to"])
            frame = draw_dashed_curve(frame, p0, p1, prog, hex_rgb(arr.get("color", "#ffe63b")),
                                      bend=float(arr.get("bend", -95.0)))

        pulse = mspec.get("pulse")
        if pulse:
            pt = pulse["at"] if isinstance(pulse, dict) else pulse
            col = hex_rgb(pulse.get("color", "#ffe600")) if isinstance(pulse, dict) else (255, 230, 0)
            frame = draw_pulsing_ring(frame, to_screen(pt[0], pt[1]), t_abs, color_rgb=col)

        if mspec.get("marks"):
            frame = draw_map_marks(frame, mspec["marks"], to_screen, t_abs)

        if mspec.get("impact"):
            frame = draw_impact_overlay(frame, mspec["impact"], to_screen, t_abs)

        placed_boxes = []
        for badge in mspec.get("badges") or ():
            fin = 0.0 if is_hook_scene else float(badge.get("fade_in", 0.0))
            alpha = ease_in_out((u - fin) / 0.18) if fin > 0 else 1.0
            frame = draw_map_badge(
                frame, to_screen(*badge["at"]), badge["text"],
                hex_rgb(badge.get("color", "#ff3c3c")),
                size=int(badge.get("size", 40)),
                alpha_mul=alpha,
                placed_boxes=placed_boxes,
            )
        return frame

    def render_scene_visual(self, index: int, local_t: float, scene_dur: float, t_abs: float,
                            line_starts: list[float] | None = None) -> tuple[Image.Image, str]:
        u = clamp(local_t / max(0.1, scene_dur))
        mspec = self.scene_maps[index] if index < len(self.scene_maps) else None
        sphotos = self.photos.get(index) or []
        voice_cr = "VOICEVOX:青山龍星"

        # Pure photo scene ( ONLY allowed after Scene 0 — Scene 0 MUST open on the colored map hook! )
        if not mspec and sphotos and index > 0:
            slot = min(len(sphotos) - 1, int(u * len(sphotos)))
            sub_u = clamp(u * len(sphotos) - slot)
            p = sphotos[slot]
            credit = f"写真：{p.creator} ({p.license or 'CC'}) / {voice_cr}"
            return _render_ground_photo(p, sub_u), credit

        # If Scene 0 omitted `map`, fall back to next scene's map so `0.0s` NEVER shows an uncolored gray photo!
        effective_mspec = mspec
        if index == 0 and not effective_mspec:
            effective_mspec = next((m for m in self.scene_maps if isinstance(m, dict)), {})

        map_credit = f"地図・航空写真：国土地理院 / {voice_cr}"
        base_map = self.render_map_view(effective_mspec or {}, u, t_abs, is_hook_scene=(index == 0))

        # Mixed map + ground photo cut inside the same scene (blocked during 0.0s..3.5s of Scene 0!)
        if sphotos and line_starts and not (index == 0 and local_t < 3.5):
            active_photo = None
            p_start, p_end = 0.0, scene_dur
            for k, p in enumerate(sphotos):
                if index == 0 and p.line <= 0:
                    continue
                ln = p.line if p.line >= 0 else len(line_starts) - 1
                st = line_starts[min(ln, len(line_starts) - 1)]
                if index == 0:
                    st = max(3.5, st)
                en = scene_dur if k + 1 >= len(sphotos) else line_starts[min(max(ln + 1, sphotos[k + 1].line), len(line_starts) - 1)]
                if st - 0.15 <= local_t <= en + 0.15:
                    active_photo, p_start, p_end = p, st, max(st + 0.5, en)
            if active_photo is not None:
                pu = clamp((local_t - p_start) / max(0.4, p_end - p_start))
                p_img = _render_ground_photo(active_photo, pu)
                fade = ease_in_out((local_t - (p_start - 0.15)) / 0.25)
                credit = f"写真：{active_photo.creator} ({active_photo.license or 'CC'}) / {voice_cr}"
                if fade < 0.99:
                    return Image.blend(base_map, p_img, fade), credit
                return p_img, credit

        return base_map, map_credit

    def compose(self, visual: Image.Image, caption_text: str, credit: str, reveal_share: float = 1.0) -> Image.Image:
        frame = Image.alpha_composite(visual, _top_header_layer(self.kicker, self.masthead, self.keywords))
        frame = draw_caption_and_credit(frame, caption_text, self.keywords, credit, reveal_share=reveal_share)
        return frame.convert("RGB")


def _audio_cmd(wav: Path, release, duration: float, out_mp4: Path) -> list[str]:
    from . import render as R
    R.use_voice(getattr(release, "voice", 2.4) or 2.4)
    music = getattr(release, "music", None)
    inputs, mapping = R.music_args(music, duration) if music else ([], [])
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav), *inputs, *mapping, *R.codec_args(duration, mixed=bool(music)),
        str(out_mp4),
    ]


def encode_chiri(beats, release, photos, demo, intervals, captions, wav, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    offline = bool(demo) or not bool(((getattr(release, "extra", None) or {}).get("chiri") or {}).get("canvases"))
    engine = ChiriEngine(beats, release, photos, offline=offline)

    scene_line_starts = []
    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    for idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        starts = []
        if total_chunks == len(captions):
            for ln in beat.lines:
                starts.append(max(0.0, captions[cap_cursor].start - s_start))
                cap_cursor += len(R.caption_chunks(ln))
        else:
            dur = max(0.1, s_end - s_start)
            starts = [dur * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]
        scene_line_starts.append(starts)

    vis0, cr0 = engine.render_scene_visual(0, min(0.8, intervals[0][1] * 0.25), intervals[0][1], 0.4, scene_line_starts[0])
    cover = engine.compose(vis0, captions[0].text if captions else "", cr0, reveal_share=1.0)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    frame_index = 0
    fade_sec = 0.22

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            for s_idx, (s_start, s_end) in enumerate(intervals):
                s_dur = max(0.1, s_end - s_start)
                while frame_index < math.ceil(s_end * FPS):
                    moment = frame_index / FPS
                    while cue + 1 < len(captions) and moment >= captions[cue].end:
                        cue += 1

                    cap_txt, share = "", 1.0
                    if captions:
                        if cue and moment < captions[cue].start:
                            shown = cue - 1
                            cap_txt = captions[shown].text
                            share = 1.0
                        else:
                            cap = captions[cue]
                            if moment < cap.start - 0.02:
                                cap_txt, share = "", 0.0
                            else:
                                cap_txt = cap.text
                                span = max(0.08, cap.end - cap.start)
                                u_cap = clamp((moment - cap.start + 0.05) / span)
                                share = _read_share(getattr(cap, "marks", ()), u_cap) if moment < cap.end else 1.0

                    vis, cr = engine.render_scene_visual(s_idx, moment - s_start, s_dur, moment, scene_line_starts[s_idx])
                    if s_idx > 0 and (moment - s_start) < fade_sec:
                        prev_start, prev_end = intervals[s_idx - 1]
                        p_vis, _ = engine.render_scene_visual(
                            s_idx - 1, moment - prev_start, max(0.1, prev_end - prev_start), moment,
                            scene_line_starts[s_idx - 1]
                        )
                        vis = Image.blend(p_vis, vis, ease_in_out((moment - s_start) / fade_sec))

                    frame = engine.compose(vis, cap_txt, cr, reveal_share=share)
                    if duration - moment < 0.65:
                        edge = ease_in_out(max(0.0, (duration - moment) / 0.65))
                        frame = Image.blend(Image.new("RGB", (W, H), "#000000"), frame, edge)
                    process.stdin.write(frame.tobytes())
                    frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding chiri video")


def stills_chiri(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    offline = not bool(((getattr(release, "extra", None) or {}).get("chiri") or {}).get("canvases"))
    engine = ChiriEngine(beats, release, photos, offline=offline)
    tiles = []
    for idx, beat in enumerate(beats):
        sphotos = (photos or {}).get(idx) or []
        mspec = engine.scene_maps[idx] if idx < len(engine.scene_maps) else None
        moments = [1.5, 7.5] if (mspec and sphotos) else [1.8 if idx == 0 else 5.0]
        lstarts = [10.0 * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]
        for sub_i, m in enumerate(moments, 1):
            vis, cr = engine.render_scene_visual(idx, m, 10.0, idx * 10.0 + m, lstarts)
            cap = R.caption_chunks(beat.lines[min(len(beat.lines) - 1, sub_i - 1)])[0]
            frame = engine.compose(vis, cap, cr, reveal_share=1.0)
            name = f"scene-{idx + 1:02}" + (f"-{sub_i}" if len(moments) > 1 else "")
            frame.save(out / f"{name}.jpg", quality=88)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), "#000000")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Bản đồ vệ tinh tương phản cao + con số xung kích 0.0s (khung chiri — Kênh 14)\n", encoding="utf-8")
