"""Channel 5 ("ura"): Hidden Rules of Society & Wealth — Japanese 2D Satirical Manga Renderer.

Modeled on viral Japanese satirical wealth/society channels (e.g. makotosan1.2 / 社会の裏ルール):
- 100% full-bleed `1080x1920` (`9:16`) 2D Japanese satirical manga/anime cel-shaded panels (no top/bottom chrome bars).
- Dynamic camera motion on every cut (`push-in`, `pull-back`, `rise`, `fall`, `pan-left`, `pan-right`, `punch-in`) plus
  soft center-chest readability vignette (`y = 940..1330`) and subtle aged-paper cinema grain.
- Midpoint cliffhanger (`"bw_red"`) snaps the artwork to high-contrast gritty monochrome B&W with an impact zoom punch
  and micro-shake.
- Center-chest (`y ~ 1140`) heavy bold Mincho (`ShipporiMinchoB1-ExtraBold`, locked `50–62px` for 35–75+ readability)
  with VOICEVOX mora-synced left-to-right progressive character reveal in 5 dramatic modes:
    * `"normal"`: Pure white bold Mincho + 4px black stroke + soft dark drop-shadow aura.
    * `"red"`: Vivid crimson `#ff2a2a` bold Mincho + 4px black stroke + dark aura (0.0s hook & final punch).
    * `"bw_red"`: High-contrast B&W comic backdrop + punch-zoom + crimson `#ff2a2a` bold Mincho.
    * `"gold_box"`: Pre-drawn stacked semi-transparent dark charcoal strips hugging each row + warm golden outer glow
      (`#ffd84d`) + cream-white Mincho typing left-to-right across the strips.
    * `"red_box"`: Pre-drawn stacked semi-transparent dark charcoal strips hugging each row + crimson `#ff2e2e` Mincho
      typing left-to-right across the strips.
- Crisp hold on the final `"red"` punchline (no fade-to-black) for seamless TikTok loop replay.
"""
from functools import lru_cache
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

try:
    import cv2 as _cv2
except ImportError:  # pragma: no cover - fallback when opencv-python-headless is absent
    _cv2 = None

W, H, FPS = 1080, 1920, 30
MINCHO_BOLD_PATH = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"

# Precompute subtle comic-paper organic grain (1920x1080x1 int16) + smooth chest readability vignette multiplier
_RNG = np.random.default_rng(2026121505)
_GRAIN = np.clip(np.round(_RNG.normal(0.0, 2.4, (H, W, 1))), -6, 6).astype(np.int16)
_YS = np.arange(H, dtype=np.float32)[:, None, None]
# Smooth Gaussian darkening band centered at y=1140 (sigma=152px, max ~36% darkening) so white Mincho pops off suits & shirts
_CHEST_VIGNETTE = (1.0 - 0.36 * np.exp(-0.5 * ((_YS - 1140.0) / 152.0) ** 2)).astype(np.float32)

# Bit-exact uint8 lookup table for `np.round(float32(v) * _CHEST_VIGNETTE[y])` over active rows + SIMD grain planes
_VIG_LUT = np.round(
    np.arange(256, dtype=np.float32)[None, :] * _CHEST_VIGNETTE[:, 0, 0][:, None]
).astype(np.uint8)
_VIG_ACTIVE = np.where(np.any(_VIG_LUT != np.arange(256, dtype=np.uint8)[None, :], axis=1))[0]
_VIG_Y0 = int(_VIG_ACTIVE[0])
_VIG_Y1 = int(_VIG_ACTIVE[-1]) + 1
_VIG_BAND_LUT = np.ascontiguousarray(_VIG_LUT[_VIG_Y0:_VIG_Y1])
_VIG_BAND_ROWS = np.arange(_VIG_Y1 - _VIG_Y0, dtype=np.intp)[:, None, None]
_GRAIN_POS_RGB = np.ascontiguousarray(np.broadcast_to(np.maximum(_GRAIN, 0).astype(np.uint8), (H, W, 3)))
_GRAIN_NEG_RGB = np.ascontiguousarray(np.broadcast_to(np.maximum(-_GRAIN, 0).astype(np.uint8), (H, W, 3)))

MOVES = ("push", "pan_down", "pull", "pan_right", "push", "pan_up", "pan_left", "pull")
MOVE_ALIASES = {
    "push": "push",
    "push-in": "push",
    "close-up": "push",
    "punch": "punch",
    "punch-in": "punch",
    "pull": "pull",
    "pull-back": "pull",
    "reveal": "pull",
    "pan_down": "pan_down",
    "fall": "pan_down",
    "pan_up": "pan_up",
    "rise": "pan_up",
    "pan_right": "pan_right",
    "pan-right": "pan_right",
    "pan_left": "pan_left",
    "pan-left": "pan_left",
    "hold": "hold",
}
NO_HEAD_CHARS = set("んンっッー〜！？、。」』）ゃゅょャュョぁぃぅぇぉァィゥェォ")
COMPOUND_PAIRS = {"もの", "ので", "のに", "のは", "かも", "とも", "とは", "には", "では", "ても", "でも"}


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def _norm_move(name: str, fallback_idx: int) -> str:
    key = (name or "").strip().lower()
    return MOVE_ALIASES.get(key) or MOVES[fallback_idx % len(MOVES)]


@lru_cache(maxsize=24)
def font_mincho(size: int):
    if MINCHO_BOLD_PATH.exists():
        return ImageFont.truetype(str(MINCHO_BOLD_PATH), size)
    from . import render as R
    return R.face_of("Serif", size, True)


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


def _auto_mode_for_line(text: str, global_idx: int, total_lines: int) -> str:
    t = text or ""
    if any(k in t for k in ("本当に怖いのは", "本当に残酷なのは", "ここからが地獄", "ここからだ", "最大の罠はここから")):
        return "bw_red"
    if global_idx == 0 or global_idx == total_lines - 1:
        return "red"
    if any(k in t for k in ("裏ルール", "暗黙のルール", "都合がいい", "足をみんなで引っ張", "全員で同じ泥沼")):
        return "red_box"
    if any(k in t for k in ("カラクリ", "順番", "最後に残った利益", "資産と知識", "仕組みを持つ側", "税金を引かれ")):
        return "gold_box"
    return "normal"


def _best_split_near(text: str, target: int, lo: int, hi: int) -> int:
    """Find a kinsoku-safe Japanese break near `target` inside `[lo, hi]`."""
    strong = "、。」』）！？〜"
    particles = "はがをにでとのもへや"
    max_off = max(1, min(8, hi - lo))
    for chars in (strong, particles):
        for off in range(max_off):
            for cand in (target + off, target - off):
                if (lo <= cand <= hi
                        and text[cand] not in NO_HEAD_CHARS
                        and text[cand - 1] in chars
                        and text[cand - 1:cand + 1] not in COMPOUND_PAIRS):
                    return cand
    best = max(lo, min(hi, target))
    while best < hi and text[best] in NO_HEAD_CHARS:
        best += 1
    return best


def _wrap_ura_rows(text: str) -> tuple[str, ...]:
    """Wrap spoken sentence into 1–3 balanced kinsoku-safe center-chest rows (~10–14 chars per row)."""
    flat = "".join(r.strip() for r in (text or "").strip().splitlines() if r.strip())
    if not flat:
        return ()
    n = len(flat)
    if n <= 13:
        return (flat,)
    if n <= 26:
        b = _best_split_near(flat, n // 2, 4, n - 3)
        r1, r2 = flat[:b].strip(), flat[b:].strip()
        return (r1, r2) if r1 and r2 else (flat,)
    # 3 balanced rows for 27..45 chars so font stays >= 52px
    b1 = _best_split_near(flat, n // 3, 4, max(5, (2 * n) // 3 - 4))
    b2 = _best_split_near(flat, (2 * n) // 3, min(n - 4, b1 + 4), n - 3)
    rows = tuple(r.strip() for r in (flat[:b1], flat[b1:b2], flat[b2:]) if r.strip())
    return rows or (flat,)


_PANEL_CACHE: dict[tuple, tuple[object, Image.Image, Image.Image]] = {}


def _load_oversized_panel(source, fx: float, fy: float, cacheable: bool = True) -> tuple[Image.Image, Image.Image]:
    """Pre-trim any outer comic border and scale panel to 1.20x full-bleed 9:16 (1296x2304) in warm color & gritty B&W."""
    is_pil = isinstance(source, Image.Image)
    key = (("pil", id(source), source.size) if is_pil else ("path", str(source)), round(fx, 3), round(fy, 3))
    if cacheable and key in _PANEL_CACHE:
        _, cached_color, cached_bw = _PANEL_CACHE[key]
        return cached_color, cached_bw
    tw, th = int(W * 1.20), int(H * 1.20)
    raw = source.convert("RGB") if is_pil else Image.open(source).convert("RGB")
    rw, rh = raw.size
    mx, my = round(rw * 0.045), round(rh * 0.045)
    src = raw.crop((mx, my, rw - mx, rh - my))
    sw, sh = src.size
    scale = max(tw / max(1, sw), th / max(1, sh))
    nw, nh = max(tw, round(sw * scale)), max(th, round(sh * scale))
    scaled = src.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx)))
    oy = int(round((nh - th) * clamp(fy)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    color_img = ImageEnhance.Contrast(cropped).enhance(1.05)
    gray = ImageOps.grayscale(cropped)
    bw_img = ImageEnhance.Contrast(gray).enhance(1.28).convert("RGB")
    if cacheable:
        if len(_PANEL_CACHE) >= 32:
            _PANEL_CACHE.pop(next(iter(_PANEL_CACHE)))
        # Keep `source` reference alive while cached so Python never reuses `id(source)` for a different image.
        _PANEL_CACHE[key] = (source if is_pil else None, color_img, bw_img)
    return color_img, bw_img


def _resolve_shot_image(sh: dict, t_local: float, s_dur: float) -> tuple[object, bool]:
    ph = sh.get("photo")
    if ph is not None:
        if getattr(ph, "footage", None) is not None:
            return ph.footage.at(t_local, s_dur), False
        if getattr(ph, "clip", None) is not None:
            return ph.clip.at(t_local).convert("RGB"), False
    return sh["path"], True


def _render_panel_motion(source, fx: float, fy: float, move: str, u: float,
                         bw: bool = False, t_local: float = 0.0, cacheable: bool = True) -> Image.Image:
    color_img, bw_img = _load_oversized_panel(source, fx, fy, cacheable=cacheable)
    src = bw_img if bw else color_img
    sw, sh = src.size  # 1296 x 2304
    ez = ease(u)

    if bw:
        # Snappy impact punch-in + subtle micro-shake in first 0.24s
        zoom = lerp(1.04, 1.17, clamp(u * 1.35))
        shake_amp = max(0.0, (0.24 - t_local) / 0.24) * 11.0
        jx = math.sin(t_local * 68.0) * shake_amp
        jy = math.cos(t_local * 54.0) * shake_amp
        cx, cy = sw * 0.5 + jx, sh * 0.48 + jy
    elif move == "push":
        zoom = lerp(1.01, 1.14, ez)
        cx, cy = sw * 0.5, lerp(sh * 0.49, sh * 0.46, ez)
    elif move == "punch":
        quick = clamp(u * 3.5)
        zoom = lerp(1.01, 1.17, quick * quick * (3.0 - 2.0 * quick))
        cx, cy = sw * 0.5, sh * 0.47
    elif move == "pull":
        zoom = lerp(1.14, 1.01, ez)
        cx, cy = sw * 0.5, lerp(sh * 0.46, sh * 0.50, ez)
    elif move == "pan_down":
        zoom = 1.08
        cx, cy = sw * 0.5, lerp(sh * 0.44, sh * 0.56, ez)
    elif move == "pan_up":
        zoom = 1.08
        cx, cy = sw * 0.5, lerp(sh * 0.56, sh * 0.44, ez)
    elif move == "pan_right":
        zoom = 1.09
        cx, cy = lerp(sw * 0.45, sw * 0.55, ez), sh * 0.49
    elif move == "hold":
        zoom = lerp(1.01, 1.045, ez)
        cx, cy = sw * 0.5, sh * 0.48
    else:  # pan_left
        zoom = 1.09
        cx, cy = lerp(sw * 0.55, sw * 0.45, ez), sh * 0.49

    cw = W / zoom * 1.20
    ch = H / zoom * 1.20
    x0 = clamp(cx - cw * 0.5, 0.0, sw - cw)
    y0 = clamp(cy - ch * 0.5, 0.0, sh - ch)
    patch = src.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

    # Apply soft center-chest readability vignette (y ~ 1140) + subtle comic-paper organic grain (bit-exact fast path)
    if _cv2 is not None:
        buf = np.array(patch, dtype=np.uint8, copy=True)
        buf[_VIG_Y0:_VIG_Y1] = _VIG_BAND_LUT[_VIG_BAND_ROWS, buf[_VIG_Y0:_VIG_Y1]]
        grained = _cv2.subtract(_cv2.add(buf, _GRAIN_POS_RGB), _GRAIN_NEG_RGB)
    else:
        arr = np.asarray(patch, dtype=np.float32) * _CHEST_VIGNETTE
        grained = np.clip(np.round(arr).astype(np.int16) + _GRAIN, 0, 255).astype(np.uint8)
    return Image.fromarray(grained, mode="RGB")


@lru_cache(maxsize=128)
def _layout_metrics(rows: tuple[str, ...]) -> tuple[int, int, tuple[float, ...]]:
    probe = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
    max_chars = max((len(r) for r in rows), default=1)
    size = 60 if max_chars <= 10 else (56 if max_chars <= 13 else 52)
    while size > 42:
        f = font_mincho(size)
        if max(probe.textlength(r, font=f) for r in rows) <= 748:
            break
        size -= 2
    f = font_mincho(size)
    widths = tuple(probe.textlength(r, font=f) for r in rows)
    line_h = round(size * 1.44)
    return size, line_h, widths


def _ura_row_cx(rw: float, max_rw: float) -> float:
    return max(72.0, W * 0.5 - rw * 0.5)


@lru_cache(maxsize=64)
def _cached_ura_static_layers(rows: tuple[str, ...], mode: str) -> tuple[Image.Image | None, Image.Image]:
    """Pre-render static box_layer and full-sentence blurred+foreground composite once per sentence (`~70%` of frames)."""
    size, line_h, widths = _layout_metrics(rows)
    max_rw = max(widths, default=0.0)
    fs = font_mincho(size)
    band_h = 380
    cy0 = (band_h // 2) - round((len(rows) - 1) * line_h * 0.5)
    has_framed_box = mode in ("gold_box", "red_box")
    is_red = mode in ("red", "bw_red", "red_box")
    is_gold = mode == "gold_box"

    box_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    db = ImageDraw.Draw(box_layer, "RGBA")
    box_h = round(size * 1.28)
    for idx, rw in enumerate(widths):
        yc = cy0 + idx * line_h
        pad_x = 22
        rx0 = _ura_row_cx(rw, max_rw)
        x0 = max(136, round(rx0 - pad_x))
        x1 = min(944, round(rx0 + rw + pad_x))
        if has_framed_box:
            border_col = (255, 214, 74, 185) if is_gold else (255, 112, 96, 195)
            db.rounded_rectangle((x0, yc - box_h // 2, x1, yc + box_h // 2), radius=10,
                                 fill=(10, 11, 16, 228), outline=border_col, width=2)
        else:
            db.rounded_rectangle((x0, yc - box_h // 2, x1, yc + box_h // 2), radius=12,
                                 fill=(8, 10, 16, 172))

    glow_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    fg_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow_layer, "RGBA")
    df = ImageDraw.Draw(fg_layer, "RGBA")
    for idx, (row, rw) in enumerate(zip(rows, widths)):
        yc = cy0 + idx * line_h
        cx = _ura_row_cx(rw, max_rw)
        for ch in row:
            cw = df.textlength(ch, font=fs)
            if is_gold:
                dg.text((cx, yc), ch, font=fs, fill=(255, 214, 74, 235), anchor="lm",
                        stroke_width=6, stroke_fill=(255, 200, 45, 185))
                df.text((cx, yc), ch, font=fs, fill=(255, 253, 244, 255), anchor="lm",
                        stroke_width=4, stroke_fill=(18, 14, 6, 245))
            elif is_red:
                dg.text((cx, yc + 2), ch, font=fs, fill=(0, 0, 0, 245), anchor="lm",
                        stroke_width=10, stroke_fill=(0, 0, 0, 240))
                df.text((cx, yc), ch, font=fs, fill=(255, 245, 238, 255), anchor="lm",
                        stroke_width=6, stroke_fill=(16, 6, 6, 252))
                df.text((cx, yc), ch, font=fs, fill=(255, 78, 68, 255), anchor="lm",
                        stroke_width=2, stroke_fill=(255, 236, 224, 220))
            else:
                dg.text((cx, yc + 2), ch, font=fs, fill=(0, 0, 0, 240), anchor="lm",
                        stroke_width=9, stroke_fill=(0, 0, 0, 230))
                df.text((cx, yc), ch, font=fs, fill=(255, 255, 255, 255), anchor="lm",
                        stroke_width=5, stroke_fill=(8, 10, 14, 252))
            cx += cw

    glow_blurred = glow_layer.filter(ImageFilter.GaussianBlur(radius=4.5 if is_gold else 5.5))
    full_overlay = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    if box_layer is not None:
        full_overlay = Image.alpha_composite(full_overlay, box_layer)
    full_overlay = Image.alpha_composite(full_overlay, glow_blurred)
    full_overlay = Image.alpha_composite(full_overlay, fg_layer)
    return box_layer, full_overlay


def _paint_ura_subtitle(frame_rgb: Image.Image, rows: tuple[str, ...], mode: str, reveal_share: float) -> Image.Image:
    if not rows or reveal_share <= 0.001:
        return frame_rgb

    band_h = 380
    y_band_top = 950  # center around y = 1140 (~59% height, matching makotosan1.2)
    box_layer, full_overlay = _cached_ura_static_layers(rows, mode)
    if reveal_share >= 0.999:
        sub_patch = Image.alpha_composite(frame_rgb.crop((0, y_band_top, W, y_band_top + band_h)).convert("RGBA"), full_overlay)
        out = frame_rgb.copy()
        out.paste(sub_patch.convert("RGB"), (0, y_band_top))
        return out

    size, line_h, widths = _layout_metrics(rows)
    max_rw = max(widths, default=0.0)
    fs = font_mincho(size)
    cy0 = (band_h // 2) - round((len(rows) - 1) * line_h * 0.5)
    is_red = mode in ("red", "bw_red", "red_box")
    is_gold = mode == "gold_box"

    glow_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    fg_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow_layer, "RGBA")
    df = ImageDraw.Draw(fg_layer, "RGBA")

    total_chars = max(1, sum(len(r) for r in rows))
    revealed = clamp(reveal_share) * total_chars
    g_idx = 0

    for idx, (row, rw) in enumerate(zip(rows, widths)):
        yc = cy0 + idx * line_h
        cx = _ura_row_cx(rw, max_rw)
        for ch in row:
            cw = df.textlength(ch, font=fs)
            alpha = clamp((revealed - g_idx) / 1.15)
            if alpha > 0.01:
                ez = ease(alpha)
                a255 = int(255 * ez)
                if is_gold:
                    dg.text((cx, yc), ch, font=fs, fill=(255, 214, 74, int(235 * ez)), anchor="lm",
                            stroke_width=6, stroke_fill=(255, 200, 45, int(185 * ez)))
                    df.text((cx, yc), ch, font=fs, fill=(255, 253, 244, a255), anchor="lm",
                            stroke_width=4, stroke_fill=(18, 14, 6, int(245 * ez)))
                elif is_red:
                    dg.text((cx, yc + 2), ch, font=fs, fill=(0, 0, 0, int(245 * ez)), anchor="lm",
                            stroke_width=10, stroke_fill=(0, 0, 0, int(240 * ez)))
                    df.text((cx, yc), ch, font=fs, fill=(255, 245, 238, a255), anchor="lm",
                            stroke_width=6, stroke_fill=(16, 6, 6, int(252 * ez)))
                    df.text((cx, yc), ch, font=fs, fill=(255, 78, 68, a255), anchor="lm",
                            stroke_width=2, stroke_fill=(255, 236, 224, int(220 * ez)))
                else:
                    dg.text((cx, yc + 2), ch, font=fs, fill=(0, 0, 0, int(240 * ez)), anchor="lm",
                            stroke_width=9, stroke_fill=(0, 0, 0, int(230 * ez)))
                    df.text((cx, yc), ch, font=fs, fill=(255, 255, 255, a255), anchor="lm",
                            stroke_width=5, stroke_fill=(8, 10, 14, int(252 * ez)))
            cx += cw
            g_idx += 1

    glow_blurred = glow_layer.filter(ImageFilter.GaussianBlur(radius=4.5 if is_gold else 5.5))
    sub_patch = frame_rgb.crop((0, y_band_top, W, y_band_top + band_h)).convert("RGBA")
    if box_layer is not None:
        sub_patch = Image.alpha_composite(sub_patch, box_layer)
    sub_patch = Image.alpha_composite(sub_patch, glow_blurred)
    sub_patch = Image.alpha_composite(sub_patch, fg_layer)

    out = frame_rgb.copy()
    out.paste(sub_patch.convert("RGB"), (0, y_band_top))
    return out


def _build_ura_timeline(beats, release, photos, intervals, captions):
    """Map every picture and caption chunk across the story to its visual panel, camera move, and subtitle mode."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or [None] * len(beats)

    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    total_lines = sum(len(b.lines) for b in beats)

    line_modes_by_cap = {}
    line_intervals_by_beat = []
    g_line = 0

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        u_spec = raw_ura[b_idx] if b_idx < len(raw_ura) and isinstance(raw_ura[b_idx], dict) else {}
        modes = u_spec.get("modes") or []
        bt = []
        for l_idx, ln in enumerate(beat.lines):
            mode = modes[l_idx] if l_idx < len(modes) and modes[l_idx] else _auto_mode_for_line(ln, g_line, total_lines)
            n_ch = len(R.caption_chunks(ln))
            if total_chunks == len(captions) and total_chunks > 0:
                st = captions[cap_cursor].start
                en = captions[cap_cursor + n_ch - 1].end
                for c_i in range(cap_cursor, cap_cursor + n_ch):
                    line_modes_by_cap[c_i] = mode
                cap_cursor += n_ch
            else:
                dur = max(0.1, s_end - s_start)
                n_ln = max(1, len(beat.lines))
                st = s_start + dur * l_idx / n_ln
                en = s_start + dur * (l_idx + 1) / n_ln
            bt.append((st, en, mode))
            g_line += 1
        line_intervals_by_beat.append(bt)

    shots = []
    photo_cursor = 0
    move_cursor = 0
    is_dict = isinstance(photos, dict)
    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        bt = line_intervals_by_beat[b_idx]
        if is_dict:
            b_photos = list(photos.get(b_idx) or [])
        else:
            n_pics = max(1, getattr(beat, "pictures", 1))
            b_photos = list((photos or [])[photo_cursor:photo_cursor + n_pics])
            photo_cursor += n_pics
        if not b_photos:
            continue
        for p_i, ph in enumerate(b_photos):
            ln_idx = ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(bt)) else (p_i * len(bt) // len(b_photos))
            st = s_start if p_i == 0 else bt[ln_idx][0]
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.45)
            src_img = ph.path if getattr(ph, "path", None) else (ph.image if hasattr(ph, "image") else ph)
            mv = _norm_move(getattr(ph, "move", ""), move_cursor)
            shots.append({
                "start": st,
                "end": s_end,
                "path": src_img,
                "photo": ph,
                "beat_idx": b_idx,
                "line_idx": ln_idx,
                "fx": float(fx),
                "fy": float(fy),
                "move": mv,
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.15, shots[i + 1]["start"])
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots, line_modes_by_cap


def encode_ura(beats, release, photos, demo, intervals, captions, wav, out):
    from .clips import close_all as close_clips
    from .render import audio_cmd

    shots, line_modes_by_cap = _build_ura_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("ura frame requires at least 1 illustration panel")

    # Save cover.jpg from Shot 0 at full hook text reveal
    sh0 = shots[0]
    sh0_dur = max(0.2, sh0["end"] - sh0["start"])
    cov_src, cov_cache = _resolve_shot_image(sh0, 0.35 * sh0_dur, sh0_dur)
    cov_bg = _render_panel_motion(cov_src, sh0["fx"], sh0["fy"], sh0["move"], 0.35, bw=False, cacheable=cov_cache)
    cov_rows = _wrap_ura_rows(captions[0].text if captions else release.title)
    cov_mode = line_modes_by_cap.get(0, "red")
    cover = _paint_ura_subtitle(cov_bg, cov_rows, "red" if cov_mode == "bw_red" else cov_mode, 1.0)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    shot_idx = 0
    frame_index = 0
    fade = 0.14  # snappy comic cut transition

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            total_frames = math.ceil(duration * FPS)
            while frame_index < total_frames:
                moment = frame_index / FPS
                while shot_idx + 1 < len(shots) and moment >= shots[shot_idx]["end"]:
                    shot_idx += 1
                while cue + 1 < len(captions) and moment >= captions[cue].end:
                    cue += 1

                cap_txt, share, mode = "", 0.0, "normal"
                if captions:
                    if cue and moment < captions[cue].start:
                        shown = cue - 1
                        if moment - captions[shown].end <= 0.18:
                            cap_txt = captions[shown].text
                            share = 1.0
                            mode = line_modes_by_cap.get(shown, "normal")
                    else:
                        cap = captions[cue]
                        mode = line_modes_by_cap.get(cue, "normal")
                        if moment >= cap.start - 0.02:
                            cap_txt = cap.text
                            span = max(0.08, cap.end - cap.start)
                            u_cap = clamp((moment - cap.start + 0.04) / span)
                            share = _read_share(getattr(cap, "marks", ()), u_cap) if moment < cap.end else 1.0

                is_bw = (mode == "bw_red")
                sh = shots[shot_idx]
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                src_cur, cur_cache = _resolve_shot_image(sh, t_loc, s_dur)
                frame = _render_panel_motion(src_cur, sh["fx"], sh["fy"], sh["move"],
                                             clamp(t_loc / s_dur), bw=is_bw, t_local=t_loc, cacheable=cur_cache)
                if shot_idx > 0 and t_loc < fade and not is_bw:
                    psh = shots[shot_idx - 1]
                    pdur = max(0.2, psh["end"] - psh["start"])
                    pt_loc = max(0.0, moment - psh["start"])
                    psrc, p_cache = _resolve_shot_image(psh, pt_loc, pdur)
                    pframe = _render_panel_motion(psrc, psh["fx"], psh["fy"], psh["move"],
                                                  clamp(pt_loc / pdur), bw=False, cacheable=p_cache)
                    frame = Image.blend(pframe, frame, ease(t_loc / fade))

                if cap_txt:
                    frame = _paint_ura_subtitle(frame, _wrap_ura_rows(cap_txt), mode, share)

                process.stdin.write(frame.tobytes())
                frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding ura video")


def stills_ura(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fake_intervals = [(i * 12.0, (i + 1) * 12.0) for i in range(len(beats))]
    shots, _ = _build_ura_timeline(beats, release, photos, fake_intervals, [])

    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or [None] * len(beats)
    lines_by_beat = []
    total_lines = sum(len(b.lines) for b in beats)
    g_idx = 0
    for b_i, b in enumerate(beats):
        u_spec = raw_ura[b_i] if b_i < len(raw_ura) and isinstance(raw_ura[b_i], dict) else {}
        modes = u_spec.get("modes") or []
        b_list = []
        for l_i, ln in enumerate(b.lines):
            m = modes[l_i] if l_i < len(modes) and modes[l_i] else _auto_mode_for_line(ln, g_idx, total_lines)
            b_list.append((R.caption_chunks(ln)[0], m))
            g_idx += 1
        lines_by_beat.append(b_list)

    tiles = []
    for idx, sh in enumerate(shots):
        b_i = sh.get("beat_idx", 0)
        l_i = sh.get("line_idx", 0)
        b_list = lines_by_beat[b_i] if b_i < len(lines_by_beat) and lines_by_beat[b_i] else [("", "normal")]
        txt, mode = b_list[min(len(b_list) - 1, max(0, l_i))]
        s_dur = max(1.0, sh["end"] - sh["start"])
        src_cur, cur_cache = _resolve_shot_image(sh, 0.5 * s_dur, s_dur)
        bg = _render_panel_motion(src_cur, sh["fx"], sh["fy"], sh["move"], 0.5,
                                  bw=(mode == "bw_red"), t_local=0.5, cacheable=cur_cache)
        frame = _paint_ura_subtitle(bg, _wrap_ura_rows(txt), mode, 1.0)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Tranh truyện tranh châm biếm 9:16 — Quy luật ngầm xã hội (khung ura — Kênh 5)\n", encoding="utf-8")
