"""Channel 14 ("chiri"): Satellite & Geographic Map Mystery renderer.

Stitches official GSI Japan (`国土地理院 seamlessphoto`) or Esri World Imagery aerial tiles, masks ocean water cleanly
against the compressed 47-prefecture polygon dataset (`news/data/japan_prefs.json.gz`), animates smooth sub-pixel camera
zooms/pans, draws glowing prefecture/enclave boundaries, pulsing radar rings, curved dashed arrows/river paths, clamped
callout badges, persistent 2-row bold top question banner, gold-keyword captions, and seamless ground-photo cuts.
"""
import concurrent.futures
from functools import lru_cache
import gzip
import json
import math
import os
from pathlib import Path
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


@lru_cache(maxsize=32)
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


def hex_rgb(color: str, default=(255, 56, 56)):
    if isinstance(color, (list, tuple)) and len(color) >= 3:
        return (int(color[0]), int(color[1]), int(color[2]))
    if isinstance(color, str) and color.startswith("#") and len(color) == 7:
        return (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))
    return default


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
    ocean = Image.new("RGB", (256, 256), (11, 38, 72))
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
        bbox = spec.get("bbox")            # [west, south, east, north]
        ex_bbox = spec.get("exclude_bbox") # [west, south, east, north]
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
    """Pre-stitched satellite or offline vector map canvas over a geographic bounding box."""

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
            canvas = Image.new("RGB", (cols * 256, rows * 256), (14, 52, 96))
            cdraw = ImageDraw.Draw(canvas)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    cdraw.polygon(pts, fill=(44, 78, 52), outline=(74, 112, 82))
            self.base = canvas
            return

        canvas = Image.new("RGB", (cols * 256, rows * 256), (11, 38, 72))
        coords = [(tx, ty) for ty in range(self.ty0, self.ty1 + 1) for tx in range(self.tx0, self.tx1 + 1)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            tiles = list(ex.map(lambda c: fetch_aerial_tile(z, c[0], c[1], source=source), coords))
        for (tx, ty), im in zip(coords, tiles):
            canvas.paste(im, ((tx - self.tx0) * 256, (ty - self.ty0) * 256))

        canvas = ImageEnhance.Color(canvas).enhance(1.26)
        canvas = ImageEnhance.Contrast(canvas).enhance(1.08)

        if local_rings and source != "esri":
            land_mask = Image.new("L", canvas.size, 0)
            ldraw = ImageDraw.Draw(land_mask)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    ldraw.polygon(pts, fill=255)
            land_mask_blur = land_mask.filter(ImageFilter.GaussianBlur(radius=2.5))
            arr = np.asarray(canvas, dtype=np.float32)
            m = np.asarray(land_mask_blur, dtype=np.float32)[..., None] / 255.0
            sea_color = np.array([14.0, 52.0, 96.0], dtype=np.float32)
            sea_tinted = arr * 0.28 + sea_color * 0.72
            comp = arr * m + sea_tinted * (1.0 - m)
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
        patch = Image.new("RGB", (max(4, ix1 - ix0), max(4, iy1 - iy0)), (14, 52, 96))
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
                          fill_alpha=95, border_alpha=245, border_w=5, glow_r=9):
    if (fill_alpha <= 0 and border_alpha <= 0) or not rings_lonlat:
        return frame
    fill_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stroke_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(fill_layer, "RGBA")
    sdraw = ImageDraw.Draw(stroke_layer, "RGBA")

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

    if not drawn:
        return frame
    if glow_r > 0:
        sw, sh = W // 3, H // 3
        glow = stroke_layer.resize((sw, sh), Image.Resampling.BILINEAR).filter(
            ImageFilter.GaussianBlur(radius=max(1.0, glow_r / 3.0))
        ).resize((W, H), Image.Resampling.BILINEAR)
        frame = Image.alpha_composite(frame, glow)
    frame = Image.alpha_composite(frame, fill_layer)
    frame = Image.alpha_composite(frame, stroke_layer)
    return frame


def draw_map_badge(frame: Image.Image, xy, text: str, border_rgb, size=38, alpha_mul=1.0):
    if alpha_mul <= 0.02 or not text:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    f = font_bold(size)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 22, 12
    cx = max(tw / 2 + pad_x + 20, min(W - tw / 2 - pad_x - 20, xy[0]))
    cy = max(320, min(1320, xy[1]))
    x0, y0 = cx - tw / 2 - pad_x, cy - th / 2 - pad_y
    x1, y1 = cx + tw / 2 + pad_x, cy + th / 2 + pad_y
    d.rounded_rectangle((x0, y0, x1, y1), radius=16,
                        fill=(10, 16, 28, int(218 * alpha_mul)),
                        outline=(*border_rgb, int(255 * alpha_mul)), width=4)
    d.text((cx, cy - 2), text, font=f, fill=(255, 255, 255, int(255 * alpha_mul)), anchor="mm",
           stroke_width=3, stroke_fill=(0, 0, 0, int(220 * alpha_mul)))
    return Image.alpha_composite(frame, layer)


def draw_pulsing_ring(frame: Image.Image, xy, t_sec: float, color_rgb=(255, 230, 0)):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for offset in (0.0, 0.5):
        phase = (t_sec * 1.15 + offset) % 1.0
        r = 18 + phase * 64
        alpha = int(245 * (1.0 - phase) ** 1.3)
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=(*color_rgb, alpha), width=5)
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
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(0, 0, 0, 205), width=11)
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(*color_rgb, 250), width=6)

    if len(pts) >= 2:
        tx, ty = pts[-1]
        px, py = pts[-2]
        ang = math.atan2(ty - py, tx - px)
        ah = 22
        a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
        a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
        d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 220))
    return Image.alpha_composite(frame, layer)


def draw_polyline_route(frame: Image.Image, screen_pts: list, progress: float, color_rgb=(56, 189, 248), width=8):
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
    d.line(pts, fill=(0, 0, 0, 195), width=width + 6, joint="curve")
    d.line(pts, fill=(*color_rgb, 250), width=width, joint="curve")
    tx, ty = pts[-1]
    px, py = pts[-2]
    ang = math.atan2(ty - py, tx - px)
    ah = 20
    a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
    a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
    d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 220))
    return Image.alpha_composite(frame, layer)


@lru_cache(maxsize=4)
def _top_header_layer(kicker: str, masthead: str) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(365):
        a = int(178 * (1.0 - y / 365.0) ** 1.5)
        d.line((0, y, W, y), fill=(6, 12, 24, a))

    ktext = (kicker or "日本の地図ミステリー").strip()
    fk = font_bold(28)
    kb = d.textbbox((0, 0), ktext, font=fk)
    kw = kb[2] - kb[0]
    d.rounded_rectangle((W / 2 - kw / 2 - 22, 66, W / 2 + kw / 2 + 22, 114),
                        radius=24, fill=(210, 38, 38, 235), outline=(255, 255, 255, 210), width=2)
    d.text((W / 2, 90), ktext, font=fk, fill=(255, 255, 255, 255), anchor="mm")

    rows = [r.strip() for r in (masthead or "").splitlines() if r.strip()]
    if not rows:
        return layer
    if len(rows) == 1 and len(rows[0]) > 14:
        mid = len(rows[0]) // 2
        rows = [rows[0][:mid], rows[0][mid:]]
    rows = rows[:2]

    for idx, row in enumerate(rows):
        size = 66 if idx == 0 else 62
        while size > 42 and d.textlength(row, font=font_bold(size)) > 990:
            size -= 2
        f = font_bold(size)
        y = 170 if idx == 0 else 256
        fill = (255, 255, 255, 255) if idx == 0 else (255, 230, 35, 255)
        d.text((W / 2, y + 5), row, font=f, fill=(0, 0, 0, 180), anchor="mm",
               stroke_width=10, stroke_fill=(0, 0, 0, 180))
        d.text((W / 2, y), row, font=f, fill=fill, anchor="mm",
               stroke_width=9, stroke_fill=(10, 14, 24, 255))
    return layer


@lru_cache(maxsize=1)
def _bottom_shade() -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(1320, H):
        share = (y - 1320) / (H - 1320)
        a = int(178 * (share ** 1.2))
        d.line((0, y, W, y), fill=(6, 12, 22, a))
    return layer


def _wrap_caption(text: str) -> list[str]:
    wrapped = []
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if len(ln) > 18:
            mid = len(ln) // 2
            best = mid
            for off in range(7):
                for cand in (mid + off, mid - off):
                    if 3 < cand < len(ln) - 3 and ln[cand - 1] in "、はがをにでとのも":
                        best = cand
                        break
                if best != mid:
                    break
            wrapped += [ln[:best], ln[best:]]
        else:
            wrapped.append(ln)
    return wrapped[:3]


def draw_caption_and_credit(frame: Image.Image, text: str, keywords: tuple, credit: str) -> Image.Image:
    frame = Image.alpha_composite(frame, _bottom_shade())
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    wrapped = _wrap_caption(text)
    if wrapped:
        size = 50
        while size > 38 and max(d.textlength(ln, font=font_bold(size)) for ln in wrapped) > 970:
            size -= 2
        fc = font_bold(size)
        line_h = round(size * 1.44)
        base_y = 1485 - (len(wrapped) - 1) * (line_h // 2)
        max_w = max(d.textbbox((0, 0), ln, font=fc)[2] for ln in wrapped)
        top_box = base_y - 46
        bot_box = base_y + (len(wrapped) - 1) * line_h + 46
        d.rounded_rectangle((W / 2 - max_w / 2 - 28, top_box, W / 2 + max_w / 2 + 28, bot_box),
                            radius=22, fill=(8, 14, 26, 198), outline=(255, 255, 255, 58), width=2)

        for idx, ln in enumerate(wrapped):
            y = base_y + idx * line_h
            hl_mask = [False] * len(ln)
            for kw in keywords:
                if not kw:
                    continue
                pos = 0
                while True:
                    found = ln.find(kw, pos)
                    if found == -1:
                        break
                    for k in range(found, found + len(kw)):
                        hl_mask[k] = True
                    pos = found + len(kw)
            total_w = d.textlength(ln, font=fc)
            cur_x = W / 2 - total_w / 2
            d.text((W / 2, y), ln, font=fc, fill=(0, 0, 0, 255), anchor="mm",
                   stroke_width=7, stroke_fill=(0, 0, 0, 255))
            for ch, is_hl in zip(ln, hl_mask):
                cw = d.textlength(ch, font=fc)
                color = (255, 224, 32, 255) if is_hl else (255, 255, 255, 255)
                d.text((cur_x + cw / 2, y), ch, font=fc, fill=color, anchor="mm")
                cur_x += cw

    if credit:
        fcr = font_bold(22)
        d.text((38, 1655), credit, font=fcr, fill=(230, 236, 245, 190), anchor="lm",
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
    zoom = 1.0 + 0.065 * clamp(progress)
    scale = max(W / src.width, H / src.height) * zoom
    sw, sh = max(W, round(src.width * scale)), max(H, round(src.height * scale))
    resized = src.resize((sw, sh), Image.Resampling.BICUBIC)
    ox = int(round((sw - W) * clamp(fx)))
    oy = int(round((sh - H) * clamp(fy)))
    cropped = resized.crop((ox, oy, ox + W, oy + H))
    if getattr(photo, "note", ""):
        rgba = cropped.convert("RGBA")
        return draw_map_badge(rgba, (W / 2, 1285), photo.note, (255, 214, 50), size=36)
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

    def render_map_view(self, mspec: dict, u: float, t_abs: float) -> Image.Image:
        cname = mspec.get("canvas") or self.default_canvas
        canvas = self.canvases.get(cname) or self.canvases[self.default_canvas]
        p_from = mspec.get("from") or [135.75, 34.0, 180.0]
        p_to = mspec.get("to") or p_from
        ez = ease_in_out(u)
        lon = p_from[0] + (p_to[0] - p_from[0]) * ez
        lat = p_from[1] + (p_to[1] - p_from[1]) * ez
        # Logarithmic interpolation of km_wide gives natural constant-speed camera zoom!
        km0, km1 = max(1.0, float(p_from[2])), max(1.0, float(p_to[2]))
        km = math.exp(math.log(km0) + (math.log(km1) - math.log(km0)) * ez)

        frame, to_screen = canvas.crop_view(lon, lat, km)

        for layer in mspec.get("layers") or ():
            pinfo = self.polygons.get(layer.get("poly", ""))
            if not pinfo:
                continue
            fin = layer.get("fade_in")
            mul = ease_in_out((u - fin[0]) / max(0.05, fin[1] - fin[0])) if isinstance(fin, list) and len(fin) == 2 else 1.0
            color = hex_rgb(layer["color"]) if "color" in layer else pinfo["color"]
            frame = draw_glowing_polygons(
                frame, pinfo["rings"], to_screen, color,
                fill_alpha=int(layer.get("fill", 95) * mul),
                border_alpha=int(layer.get("border", 245) * mul),
                border_w=int(layer.get("width", 5)),
                glow_r=int(layer.get("glow", 9)),
            )

        for route in mspec.get("routes") or ():
            span = route.get("span") or [0.1, 0.85]
            prog = clamp((u - span[0]) / max(0.05, span[1] - span[0]))
            spts = [to_screen(pt[0], pt[1]) for pt in route.get("path") or ()]
            frame = draw_polyline_route(frame, spts, prog, hex_rgb(route.get("color", "#38bdf8")),
                                        width=int(route.get("width", 8)))

        for arr in mspec.get("arrows") or ():
            span = arr.get("span") or [0.15, 0.80]
            prog = ease_in_out((u - span[0]) / max(0.05, span[1] - span[0]))
            p0 = to_screen(*arr["from"])
            p1 = to_screen(*arr["to"])
            frame = draw_dashed_curve(frame, p0, p1, prog, hex_rgb(arr.get("color", "#ffe63b")),
                                      bend=float(arr.get("bend", -95.0)))

        pulse = mspec.get("pulse")
        if pulse:
            pt = pulse["at"] if isinstance(pulse, dict) else pulse
            col = hex_rgb(pulse.get("color", "#ffe600")) if isinstance(pulse, dict) else (255, 230, 0)
            frame = draw_pulsing_ring(frame, to_screen(pt[0], pt[1]), t_abs, color_rgb=col)

        for badge in mspec.get("badges") or ():
            fin = float(badge.get("fade_in", 0.0))
            alpha = ease_in_out((u - fin) / 0.18) if fin > 0 else 1.0
            frame = draw_map_badge(
                frame, to_screen(*badge["at"]), badge["text"],
                hex_rgb(badge.get("color", "#ff3c3c")),
                size=int(badge.get("size", 38)),
                alpha_mul=alpha,
            )
        return frame

    def render_scene_visual(self, index: int, local_t: float, scene_dur: float, t_abs: float,
                            line_starts: list[float] | None = None) -> tuple[Image.Image, str]:
        u = clamp(local_t / max(0.1, scene_dur))
        mspec = self.scene_maps[index] if index < len(self.scene_maps) else None
        sphotos = self.photos.get(index) or []
        voice_cr = "VOICEVOX:青山龍星"

        # Pure photo scene (no map spec)
        if not mspec and sphotos:
            slot = min(len(sphotos) - 1, int(u * len(sphotos)))
            sub_u = clamp(u * len(sphotos) - slot)
            p = sphotos[slot]
            credit = f"写真：{p.creator} ({p.license or 'CC'}) / {voice_cr}"
            return _render_ground_photo(p, sub_u), credit

        map_credit = f"地図・航空写真：国土地理院 / {voice_cr}"
        base_map = self.render_map_view(mspec or {}, u, t_abs)

        # Mixed map + ground photo cut inside the same scene (photo pops in at its `line`!)
        if sphotos and line_starts:
            active_photo = None
            p_start, p_end = 0.0, scene_dur
            for k, p in enumerate(sphotos):
                ln = p.line if p.line >= 0 else len(line_starts) - 1
                st = line_starts[min(ln, len(line_starts) - 1)]
                en = scene_dur if k + 1 >= len(sphotos) else line_starts[min(max(ln + 1, sphotos[k + 1].line), len(line_starts) - 1)]
                if st - 0.15 <= local_t <= en + 0.15:
                    active_photo, p_start, p_end = p, st, max(st + 0.5, en)
            if active_photo is not None:
                pu = clamp((local_t - p_start) / max(0.4, p_end - p_start))
                p_img = _render_ground_photo(active_photo, pu)
                fade = ease_in_out((local_t - (p_start - 0.15)) / 0.30)
                credit = f"写真：{active_photo.creator} ({active_photo.license or 'CC'}) / {voice_cr}"
                if fade < 0.99:
                    return Image.blend(base_map, p_img, fade), credit
                return p_img, credit

        return base_map, map_credit

    def compose(self, visual: Image.Image, caption_text: str, credit: str) -> Image.Image:
        frame = Image.alpha_composite(visual, _top_header_layer(self.kicker, self.masthead))
        frame = draw_caption_and_credit(frame, caption_text, self.keywords, credit)
        return frame.convert("RGB")


def _audio_cmd(wav: Path, release, duration: float, out_mp4: Path) -> list[str]:
    from . import render as R
    kbps = R.video_kbps(duration)
    music = getattr(release, "music", None)
    if music:
        fade_out = max(0.0, duration - 2.5)
        skip = ["-ss", f"{music.start:.2f}"] if getattr(music, "start", 0) else []
        af = (
            "[1:a]aformat=sample_rates=44100:channel_layouts=mono,"
            f"loudnorm=I=-14.0:TP=-1.2:LRA=8,apad=whole_dur={duration:.2f},atrim=0:{duration:.2f}[v];"
            f"[2:a]aformat=sample_rates=44100:channel_layouts=mono,volume=0.09,"
            f"afade=t=in:st=0:d=1.2,afade=t=out:st={fade_out:.2f}:d=2.2,atrim=0:{duration:.2f}[m];"
            "[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.93[a]"
        )
        return [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
            "-i", str(wav), *skip, "-stream_loop", "-1", "-i", music.path,
            "-filter_complex", af, "-map", "0:v", "-map", "[a]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
            str(out_mp4),
        ]
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav),
        "-af", f"loudnorm=I=-14.0:TP=-1.2:LRA=8,apad=whole_dur={duration:.2f},atrim=0:{duration:.2f},alimiter=limit=0.93",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
        str(out_mp4),
    ]


def encode_chiri(beats, release, photos, demo, intervals, captions, wav, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    offline = bool(demo) or not bool(((getattr(release, "extra", None) or {}).get("chiri") or {}).get("canvases"))
    engine = ChiriEngine(beats, release, photos, offline=offline)

    # Compute local line start offsets per scene for mixed map+photo transitions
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

    vis0, cr0 = engine.render_scene_visual(0, min(1.0, intervals[0][1] * 0.3), intervals[0][1], 0.5, scene_line_starts[0])
    cover = engine.compose(vis0, captions[0].text if captions else "", cr0)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    frame_index = 0
    fade_sec = 0.28

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            for s_idx, (s_start, s_end) in enumerate(intervals):
                s_dur = max(0.1, s_end - s_start)
                while frame_index < math.ceil(s_end * FPS):
                    moment = frame_index / FPS
                    while cue + 1 < len(captions) and moment >= captions[cue].end:
                        cue += 1
                    shown = cue - 1 if cue and moment < captions[cue].start else cue
                    cap_txt = captions[shown].text if captions else ""

                    vis, cr = engine.render_scene_visual(s_idx, moment - s_start, s_dur, moment, scene_line_starts[s_idx])
                    if s_idx > 0 and (moment - s_start) < fade_sec:
                        prev_start, prev_end = intervals[s_idx - 1]
                        p_vis, _ = engine.render_scene_visual(
                            s_idx - 1, moment - prev_start, max(0.1, prev_end - prev_start), moment,
                            scene_line_starts[s_idx - 1]
                        )
                        vis = Image.blend(p_vis, vis, ease_in_out((moment - s_start) / fade_sec))

                    frame = engine.compose(vis, cap_txt, cr)
                    if duration - moment < 0.7:
                        edge = ease_in_out(max(0.0, (duration - moment) / 0.7))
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
        moments = [2.5, 7.5] if (mspec and sphotos) else [5.0]
        lstarts = [10.0 * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]
        for sub_i, m in enumerate(moments, 1):
            vis, cr = engine.render_scene_visual(idx, m, 10.0, idx * 10.0 + m, lstarts)
            cap = R.caption_chunks(beat.lines[min(len(beat.lines) - 1, sub_i - 1)])[0]
            frame = engine.compose(vis, cap, cr)
            name = f"scene-{idx + 1:02}" + (f"-{sub_i}" if len(moments) > 1 else "")
            frame.save(out / f"{name}.jpg", quality=88)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), "#000000")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=85)
    (out / "edits.md").write_text("# Bản đồ vệ tinh & ảnh thực địa (khung chiri — Kênh 14)\n", encoding="utf-8")
