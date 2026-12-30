"""`@makotosan1.3` Satirical Wealth-Parable Renderer (`style: "fushi"`).

Visual & Editing Architecture (modeled 1:1 on `@makotosan1.3` 687.3K / 241.5K / 238.5K hits + dynamic C1 camera motion):
1. Scene 1 — White-Banner Hook (`0.0s` until narrator finishes reading the cover title, + `cover.jpg` at `0.04s`):
   - Pure white `#FFFFFF` canvas (`1080x1920`).
   - Top 42% (`y = 220..835`, `cx = 540`, `x < 916` safe zone): 3–4 centered rows of ultra-bold black Heavy Mincho
     (`#111111`), with `[...]` row highlighted inside `@makotosan1.3`'s signature pale-grey `#EAEAEA` rectangle.
   - Bottom 52% (`x = 104..976`, `y = 858..1678`): Framed `872x820` satirical watercolor-and-ink caricature zooming in
     `+24.5%` smoothly (paired with a `+7.5%` whole-card push-in that never clips a single character) while the
     narrator reads the exact cover title out loud.
2. Body Scenes (`Scenes 2..N`):
   - Full-bleed `1080x1920` (`9:16`) warm ink-and-watercolor satirical picture-book caricatures (`風刺絵本`), zero dark
     curtain veil, strong `+21.5% – +24.5%` C1 sub-pixel `cv2.warpAffine` camera motion (`push-in`, `punch-in`,
     `pull-back`, `pan-right`, `pan-left`), and crisp editorial hard cuts (`0.04s`).
3. Subtitles (`cx = 540, cy = 1135`, strictly `x < 916`):
   - Standard narration: Pure white `#FFFFFF` Heavy Mincho (`52px`) with crisp `4.4px` black outline + soft dark glow,
     auto-sliced into brisk 1–2 row breath clauses (`<= 13` chars/row).
   - Harsh-truth climax (`"strong": true` or `"yellow": true`): Pure white `#FFFFFF` Heavy Mincho (`52px`) with vivid
     crimson-red stroke (`#c80e14`) + red outer halo glow (`#e61922`).
   - Numbered Law Banner (`scene.value`, e.g. `"1. 時間を売る限り\n収入には天井が来る"`): Frosted translucent white banner
     card (`rgba(246, 246, 246, 224)`) with red-outlined white Heavy Mincho text.
"""
from __future__ import annotations

from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from .skia_text import measure_text, render_japanese_line_rgba

try:
    import cv2 as _cv2
except Exception:
    _cv2 = None

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
MINCHO_FONT = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
NOTO_SERIF_FONT = ROOT / "fonts" / "NotoSerifJP-wght.ttf"
ROUNDED_FONT = ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"
BLACK_FONT = ROOT / "fonts" / "MPLUS1p-Black.ttf"
FALLBACK_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

MOVES = ("push", "pull", "pan_right", "pan_left", "push", "punch")
MOVE_MAP = {
    "push": "push", "push-in": "push", "close-up": "push",
    "punch": "punch", "punch-in": "punch",
    "pull": "pull", "pull-back": "pull", "reveal": "pull",
    "pan_right": "pan_right", "pan-right": "pan_right",
    "pan_left": "pan_left", "pan-left": "pan_left",
    "hold": "hold",
}

_FUSHI_GRAIN = np.clip(
    np.round(np.random.default_rng(20261229).normal(0.0, 1.25, (H, W, 1))), -4, 4
).astype(np.int16)

_OVERSIZED_CACHE: dict[tuple, tuple[Image.Image, Image.Image]] = {}


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def _motion_curve(u: float) -> float:
    """Immediate strong-launch C1 camera curve (de/du = 1.35 at u=0, smooth settle, zero Frame-0 freeze)."""
    t = clamp(u)
    return 0.68 * t + 0.32 * (1.0 - ((1.0 - t) ** 2.1))


def _pick_mincho_path() -> str:
    for p in (MINCHO_FONT, NOTO_SERIF_FONT, ROUNDED_FONT, BLACK_FONT):
        if p.is_file():
            return str(p)
    if Path(FALLBACK_SERIF).is_file():
        return FALLBACK_SERIF
    return ""


def _grade_caricature(img: Image.Image) -> Image.Image:
    rgb = img.convert("RGB")
    arr0 = np.asarray(rgb, dtype=np.int16)
    ih, iw = arr0.shape[:2]
    if ih <= H and iw <= W:
        g = _FUSHI_GRAIN[:ih, :iw]
    else:
        g = np.resize(_FUSHI_GRAIN, (ih, iw, 1))
    arr = np.clip(arr0 + g, 0, 255).astype(np.uint8)
    return ImageEnhance.Color(ImageEnhance.Contrast(Image.fromarray(arr, "RGB")).enhance(1.04)).enhance(1.03)


def _get_oversized_graded(raw_im: Image.Image, tw: int, th: int, fx_x: float = 0.5, fx_y: float = 0.5,
                          cacheable: bool = True) -> Image.Image:
    """Grade once and LANCZOS-upscale once per persistent source image.
    Stores `(raw_im, cropped)` so `raw_im` stays alive while cached — eliminating any `id()` reuse collision."""
    key = (id(raw_im), raw_im.size, tw, th, round(fx_x, 3), round(fx_y, 3))
    if cacheable and key in _OVERSIZED_CACHE:
        cached_src, cached_crop = _OVERSIZED_CACHE[key]
        if cached_src is raw_im:
            return cached_crop
    graded = _grade_caricature(raw_im)
    iw, ih = graded.size
    sc = max(tw / max(1, iw), th / max(1, ih))
    nw, nh = max(tw, round(iw * sc)), max(th, round(ih * sc))
    scaled = graded.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx_x)))
    oy = int(round((nh - th) * clamp(fx_y)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    if cacheable:
        if len(_OVERSIZED_CACHE) >= 32:
            _OVERSIZED_CACHE.pop(next(iter(_OVERSIZED_CACHE)))
        _OVERSIZED_CACHE[key] = (raw_im, cropped)
    return cropped


def _warp_viewport(over: Image.Image, out_w: int, out_h: int, z_a: float, z_b: float,
                   ax: float, ay: float, bx: float, by: float, ez: float) -> Image.Image:
    """Single-pass C1-continuous sub-pixel affine viewport interpolation with exact pixel-center alignment."""
    sw, sh = float(over.width), float(over.height)
    cw_a, ch_a = sw / z_a, sh / z_a
    cw_b, ch_b = sw / z_b, sh / z_b
    x0_a = clamp(sw * ax - cw_a * 0.5, 0.0, max(0.0, sw - cw_a))
    y0_a = clamp(sh * ay - ch_a * 0.5, 0.0, max(0.0, sh - ch_a))
    x0_b = clamp(sw * bx - cw_b * 0.5, 0.0, max(0.0, sw - cw_b))
    y0_b = clamp(sh * by - ch_b * 0.5, 0.0, max(0.0, sh - ch_b))

    x0 = x0_a + (x0_b - x0_a) * ez
    y0 = y0_a + (y0_b - y0_a) * ez
    cw = cw_a + (cw_b - cw_a) * ez
    ch = ch_a + (ch_b - ch_a) * ez

    if _cv2 is not None:
        sx = cw / float(out_w)
        sy = ch / float(out_h)
        tx = x0 + 0.5 * (sx - 1.0)
        ty = y0 + 0.5 * (sy - 1.0)
        mat = np.array([[sx, 0.0, tx], [0.0, sy, ty]], dtype=np.float32)
        warped = _cv2.warpAffine(
            np.asarray(over, dtype=np.uint8), mat, (out_w, out_h),
            flags=_cv2.INTER_CUBIC | _cv2.WARP_INVERSE_MAP,
            borderMode=_cv2.BORDER_REPLICATE,
        )
        return Image.fromarray(warped, "RGB")
    return over.resize((out_w, out_h), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def _parse_cover_rows(masthead: str, kicker: str) -> list[tuple[str, bool]]:
    """Parse `masthead` (+ optional legacy `kicker`) into `[(text, is_grey_box), ...]` (`3–4` rows)."""
    from .jp_wrap import split_balanced_rows
    raw_m = (masthead or "").strip()
    raw_k = (kicker or "").strip()
    if "\n" in raw_m:
        lines = [r.strip() for r in raw_m.splitlines() if r.strip()]
    elif raw_m:
        lines = [r.strip() for r in split_balanced_rows(raw_m, max_rows=2, max_chars_one=12, target_max_chars=12) if r.strip()]
    else:
        lines = []
    if raw_k and raw_k not in raw_m and len(lines) <= 2:
        lines.append(raw_k)

    parsed: list[tuple[str, bool]] = []
    has_explicit_box = any(r.startswith("[") and r.endswith("]") or r.startswith("【") and r.endswith("】") for r in lines)
    for idx, r in enumerate(lines[:4]):
        if (r.startswith("[") and r.endswith("]")) or (r.startswith("【") and r.endswith("】")):
            parsed.append((r[1:-1].strip(), True))
        else:
            # Legacy compatibility: if no `[...]` marker was given, highlight row 0 (or penultimate key phrase)
            auto_box = (not has_explicit_box) and (idx == (len(lines[:4]) - 1 if len(lines[:4]) >= 3 else 0))
            parsed.append((r, auto_box))
    return parsed


@lru_cache(maxsize=16)
def _cached_white_cover_header(masthead: str, kicker: str) -> Image.Image:
    """Cinema v5.1 high-impact K05 White-Banner Cover (`1080x1920` RGBA): bold 76-82px black Heavy Mincho title
    with a high-contrast Editorial Crimson `#C8102E` highlight pill (white bold lettering) strictly inside x=128..912."""
    layer = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(layer)
    rows = _parse_cover_rows(masthead, kicker)
    if not rows:
        return layer

    font_path = _pick_mincho_path()
    base_sz = 74 if len(rows) >= 4 else 82
    box_sz = base_sz + 8
    while base_sz > 48 and any(
        measure_text(txt, font_path, box_sz if is_box else base_sz) > 764
        for txt, is_box in rows
    ):
        base_sz -= 2
        box_sz = base_sz + 8

    rendered: list[tuple[Image.Image, bool, int]] = []
    for txt, is_box in rows:
        sz = box_sz if is_box else base_sz
        fill_col = "#ffffff" if is_box else "#111111"
        stroke_col = "#ffffff" if is_box else "#111111"
        im = render_japanese_line_rgba(
            txt, font_path, sz,
            fill=fill_col, stroke_fill=stroke_col, stroke_width=1.4,
            shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=8,
        )
        bbox = im.getbbox()
        if bbox:
            im = im.crop(bbox)
        gap = sz + (42 if is_box else 28)
        rendered.append((im, is_box, gap))

    total_h = sum(g for _, _, g in rendered)
    # Center boldly in upper editorial zone (y = 200..752), strictly inside x = 128..912
    cur_y = max(202, min(752 - total_h, 478 - total_h // 2))
    for im, is_box, gap in rendered:
        rx = max(136, min(908 - im.width, 540 - im.width // 2))
        if is_box:
            pad_x, pad_y = 30, 14
            bx0 = max(124, rx - pad_x)
            bx1 = min(918, rx + im.width + pad_x)
            d.rounded_rectangle(
                (bx0, cur_y - pad_y, bx1, cur_y + im.height + pad_y),
                radius=12,
                fill=(200, 16, 46, 255),
            )
        layer.alpha_composite(im, (rx, cur_y))
        cur_y += gap
    return layer


def _render_cover_at(photo, masthead: str, kicker: str, u: float) -> Image.Image:
    """Compose Cinema v5.1 K05 White-Banner Hook:
    - White page + oversized 76-82px Heavy Mincho title + crimson highlight box locked stationary (0.0px text shimmer).
    - Large framed bottom caricature (`912x864`) zooms smoothly `+22.5%` via single-pass C1 sub-pixel `warpAffine`."""
    page = _cached_white_cover_header(masthead, kicker).convert("RGB").copy()
    box_w, box_h = 912, 864
    box_x, box_y = (W - box_w) // 2, 774

    ez = _motion_curve(u)
    if photo is not None and getattr(photo, "image", None) is not None:
        fx_x, fx_y = getattr(photo, "focus", (0.5, 0.5))
        over_pic = _get_oversized_graded(photo.image, int(box_w * 1.28), int(box_h * 1.28), fx_x, fx_y, cacheable=True)
        inner = _warp_viewport(over_pic, box_w, box_h, 1.000, 1.225, 0.50, 0.50, 0.50, 0.478, ez)
        page.paste(inner, (box_x, box_y))
        d = ImageDraw.Draw(page)
        d.rectangle((box_x - 2, box_y - 2, box_x + box_w + 1, box_y + box_h + 1), outline=(36, 34, 32), width=3)
    return page


def _render_body_shot_at(photo, u: float, fallback_idx: int) -> Image.Image:
    if photo is None:
        return Image.new("RGB", (W, H), (22, 20, 18))
    is_live = False
    if getattr(photo, "clip", None) is not None:
        raw_im = photo.clip.at(u * max(1.5, getattr(photo.clip, "length", lambda: 3.5)()))
        is_live = True
    elif getattr(photo, "footage", None) is not None:
        raw_im = photo.footage.at(u * 3.6, 3.6)
        is_live = True
    else:
        raw_im = photo.image

    fx_x, fx_y = getattr(photo, "focus", (0.5, 0.5))
    over = _get_oversized_graded(raw_im, int(W * 1.28), int(H * 1.28), fx_x, fx_y, cacheable=(not is_live))
    mv = MOVE_MAP.get((getattr(photo, "move", "") or "").strip().lower()) or MOVES[fallback_idx % len(MOVES)]
    ez = _motion_curve(u)

    if mv == "punch":
        z_a, z_b = 1.000, 1.215
        ax, ay, bx, by = 0.500, 0.510, 0.500, 0.462
    elif mv == "push":
        z_a, z_b = 1.000, 1.195
        ax, ay, bx, by = 0.500, 0.510, 0.500, 0.466
    elif mv == "pull":
        z_a, z_b = 1.195, 1.000
        ax, ay, bx, by = 0.500, 0.466, 0.500, 0.510
    elif mv == "pan_right":
        z_a, z_b = 1.145, 1.195
        ax, ay, bx, by = 0.442, 0.490, 0.558, 0.482
    elif mv == "pan_left":
        z_a, z_b = 1.145, 1.195
        ax, ay, bx, by = 0.558, 0.490, 0.442, 0.482
    else:
        z_a, z_b = 1.000, 1.170
        ax, ay, bx, by = 0.500, 0.508, 0.500, 0.474
    return _warp_viewport(over, W, H, z_a, z_b, ax, ay, bx, by, ez)


@lru_cache(maxsize=256)
def _split_fushi_clauses(text: str) -> tuple[str, ...]:
    """Slice long sentences into crisp 1–2 line `@makotosan1.3` storytelling beats while keeping TTS prosody seamless."""
    s = " ".join((text or "").splitlines()).strip()
    if not s or len(s) <= 18:
        return (s,) if s else ()
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    n = len(s)
    for i, ch in enumerate(s):
        buf.append(ch)
        if ch in "「『（(":
            depth += 1
        elif ch in "」』）)":
            depth = max(0, depth - 1)
        if depth == 0 and ch in "、，。！？!?" and (i + 1) < n:
            if len(buf) >= 6 and (n - (i + 1)) >= 5:
                parts.append("".join(buf).strip())
                buf = []
    if buf:
        tail = "".join(buf).strip()
        if tail:
            if parts and len(tail) <= 4:
                parts[-1] += tail
            else:
                parts.append(tail)
    return tuple(parts) or (s,)


def _clause_weight(cl: str) -> float:
    vis = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", cl))
    bonus = 2.0 * sum(1 for c in cl if c in "、，") + 2.5 * sum(1 for c in cl if c in "。！？!?")
    return max(3.0, float(vis) + bonus)


@lru_cache(maxsize=256)
def _cached_fushi_rows(clean: str, red_glow: bool = False):
    """Render Heavy Mincho rows (`52px`):
    - `red_glow=False`: White `#FFFFFF` + crisp `4.4px` black outline + soft black drop glow (`step_46_shot_3..5`).
    - `red_glow=True`: White `#FFFFFF` + vivid crimson `#c80e14` outline + crimson outer halo (`step_15_shot_2_v2_t1`)."""
    from .jp_wrap import NO_END, NO_START, split_balanced_rows
    font_path = _pick_mincho_path()
    if len(clean) <= 13:
        rows = (clean,)
    else:
        rebuilt = split_balanced_rows(clean, max_rows=2, max_chars_one=13, target_max_chars=12, strip_comma_at_break=False)
        rows = tuple(r.strip() for r in rebuilt if r and r.strip()) or (clean,)
        if len(rows) == 1 and len(clean) >= 14:
            mid = len(clean) // 2
            best_k = None
            for m in re.finditer(r"(?:から|けど|のに|ても|ながら|ほど|限り|とは|には|では|は|が|を|に|で|と|も)", clean):
                k = m.end()
                left, right = clean[:k], clean[k:]
                vis_l = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", left))
                vis_r = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", right))
                if vis_l >= 3 and vis_r >= 3 and left[-1] not in NO_END and right[0] not in NO_START:
                    if best_k is None or abs(k - mid) < abs(best_k - mid):
                        best_k = k
            if best_k is not None:
                rows = (clean[:best_k], clean[best_k:])

    sz = 62
    while sz > 46 and any(measure_text(r, font_path, sz) > 736 for r in rows):
        sz -= 2

    rendered: list[Image.Image] = []
    for r in rows:
        if red_glow:
            fg = render_japanese_line_rgba(
                r, font_path, sz,
                fill="#ffffff", stroke_fill="#b91018", stroke_width=6.4,
                shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=18,
            )
            alpha = fg.getchannel("A")
            halo_a = alpha.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(9.5))
            halo = Image.new("RGBA", fg.size, (215, 16, 26, 0))
            halo.putalpha(halo_a.point(lambda v: min(255, int(round(v * 0.94)))))
            im = Image.alpha_composite(halo, fg)
        else:
            im = render_japanese_line_rgba(
                r, font_path, sz,
                fill="#ffffff", stroke_fill="#06070a", stroke_width=6.6,
                shadow_blur=10.5, shadow_offset=(0, 3), shadow_alpha=235, pad=16,
            )
        rendered.append(im)
    return rows, sz, tuple(rendered)


@lru_cache(maxsize=32)
def _cached_law_banner(law_text: str) -> Image.Image:
    """Cinema v5.1 high-contrast Editorial Law Banner: solid crimson `#B91C1C` & sumi-black `#141418` Heavy Mincho
    on crisp cream-white `#FAF8F4` card with a bold crimson top bar (fixes white-on-white legibility bug)."""
    clean = (law_text or "").strip()
    if not clean:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    font_path = _pick_mincho_path()
    if "\n" in clean:
        raw_rows = [r.strip() for r in clean.splitlines() if r.strip()][:2]
    else:
        from .jp_wrap import split_balanced_rows
        raw_rows = [r.strip() for r in split_balanced_rows(clean, max_rows=2, max_chars_one=14, target_max_chars=13) if r.strip()][:2] or [clean]

    sz = 52
    while sz > 38 and any(measure_text(r, font_path, sz) > 688 for r in raw_rows):
        sz -= 2

    row_ims = []
    for idx, r in enumerate(raw_rows):
        ink = "#b91c1c" if idx == 0 else "#141418"
        fg = render_japanese_line_rgba(
            r, font_path, sz,
            fill=ink, stroke_fill=ink, stroke_width=0.9,
            shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=10,
        )
        row_ims.append(fg)

    line_step = sz + 14
    max_w = max(im.width for im in row_ims)
    bw = min(764, max(440, max_w + 56))
    bh = len(row_ims) * line_step + 44
    card = Image.new("RGBA", (bw + 8, bh + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((4, 6, bw + 4, bh + 6), radius=16, fill=(0, 0, 0, 145))
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=16, fill=(250, 248, 244, 246), outline=(185, 28, 28, 255), width=4)
    d.rectangle((4, 4, bw - 5, 14), fill=(185, 28, 28, 255))
    cur_y = 26
    for im in row_ims:
        card.alpha_composite(im, ((bw - im.width) // 2, cur_y - 6))
        cur_y += line_step
    return card


def _render_fushi_stat_card(card_spec: dict) -> Image.Image:
    """Optional K05 Yen Comparison / Save-Worthy Ledger Card (`scene.fushi.card`) locked inside K05's cream/crimson shell."""
    if not isinstance(card_spec, dict) or not (card_spec.get("rows") or ()):
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    font_path = _pick_mincho_path()
    title = str(card_spec.get("title") or "").strip()
    rows = [r for r in (card_spec.get("rows") or ()) if isinstance(r, dict)][:5]
    if not rows:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))

    bw = 760
    row_h = 84
    hdr_h = 86 if title else 24
    bh = hdr_h + len(rows) * row_h + 28
    card = Image.new("RGBA", (bw + 10, bh + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((5, 7, bw + 5, bh + 7), radius=20, fill=(0, 0, 0, 155))
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=20, fill=(250, 248, 244, 246), outline=(185, 28, 28, 255), width=4)

    if title:
        d.rounded_rectangle((0, 0, bw - 1, hdr_h), radius=18, fill=(185, 28, 28, 255))
        d.rectangle((0, hdr_h - 18, bw - 1, hdr_h), fill=(185, 28, 28, 255))
        t_sz = 38
        while t_sz > 26 and measure_text(title, font_path, t_sz) > bw - 48:
            t_sz -= 2
        t_im = render_japanese_line_rgba(title, font_path, t_sz, fill="#ffffff", stroke_fill="#ffffff", stroke_width=0.7, shadow_blur=0.0, pad=6)
        card.alpha_composite(t_im, ((bw - t_im.width) // 2, (hdr_h - t_im.height) // 2))

    cur_y = hdr_h + 14
    for idx, r in enumerate(rows):
        lbl = str(r.get("label") or "").strip()
        val = str(r.get("value") or "").strip()
        accent = bool(r.get("accent") or r.get("red"))
        if accent:
            d.rounded_rectangle((22, cur_y, bw - 22, cur_y + row_h - 10), radius=12, fill=(254, 226, 226, 240))
        elif idx % 2 == 1:
            d.rounded_rectangle((22, cur_y, bw - 22, cur_y + row_h - 10), radius=12, fill=(241, 238, 230, 220))
        l_sz = 34
        while l_sz > 24 and measure_text(lbl, font_path, l_sz) > 390:
            l_sz -= 2
        v_sz = 40 if accent else 36
        while v_sz > 26 and measure_text(val, font_path, v_sz) > 290:
            v_sz -= 2
        if lbl:
            lim = render_japanese_line_rgba(lbl, font_path, l_sz, fill="#1f2329", stroke_fill="#1f2329", stroke_width=0.6, shadow_blur=0.0, pad=6)
            card.alpha_composite(lim, (38, cur_y + (row_h - 10 - lim.height) // 2))
        if val:
            v_col = "#b91c1c" if accent else "#111111"
            vim = render_japanese_line_rgba(val, font_path, v_sz, fill=v_col, stroke_fill=v_col, stroke_width=0.9, shadow_blur=0.0, pad=6)
            card.alpha_composite(vim, (bw - 38 - vim.width, cur_y + (row_h - 10 - vim.height) // 2))
        cur_y += row_h
    return card


def _draw_fushi_caption(frame: Image.Image, text: str, red_glow: bool, age: float, span: float = 0.0) -> None:
    """Draw instant 100%-opacity Heavy Mincho subtitle backed by a soft dark contrast pillow (never washes out on gold art)."""
    clean = (text or "").strip()
    if not clean:
        return
    clauses = _split_fushi_clauses(clean)
    active = clauses[0]
    if len(clauses) > 1 and span > 0.15:
        weights = [_clause_weight(c) for c in clauses]
        tot_w = sum(weights)
        acc = 0.0
        for idx, (cl, w) in enumerate(zip(clauses, weights)):
            t1 = span * ((acc + w) / tot_w)
            acc += w
            if age < t1 or idx == len(clauses) - 1:
                active = cl
                break

    _, sz, row_ims = _cached_fushi_rows(active, red_glow=red_glow)
    line_step = sz + 16
    total_h = len(row_ims) * line_step
    y_top = 1135 - total_h // 2

    max_w = max((im.width for im in row_ims), default=320)
    sc_w = min(784, max(360, max_w + 84))
    sc_h = total_h + 58
    sx0 = max(132, min(916 - sc_w, 540 - sc_w // 2))
    sy0 = max(200, y_top - 28)
    sx1 = min(916, sx0 + sc_w)
    sy1 = min(1450, sy0 + sc_h)
    pw, ph = sx1 - sx0, sy1 - sy0
    if pw > 40 and ph > 30:
        scrim = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        sd = ImageDraw.Draw(scrim)
        sd.rounded_rectangle((16, 14, pw - 16, ph - 14), radius=30, fill=(10, 12, 16, 134))
        scrim = scrim.filter(ImageFilter.GaussianBlur(radius=14.0))
        patch = frame.crop((sx0, sy0, sx1, sy1)).convert("RGBA")
        patch.alpha_composite(scrim)
        frame.paste(patch.convert("RGB"), (sx0, sy0))

    rgba = frame.convert("RGBA")
    cur_y = y_top
    for im in row_ims:
        rx = max(148, min(916 - im.width, 540 - im.width // 2))
        rgba.alpha_composite(im, (rx, cur_y))
        cur_y += line_step
    frame.paste(rgba.convert("RGB"))


def _match_line_starts_and_red_flags(beats, release, intervals, captions) -> tuple[list[list[float]], list[bool]]:
    """Map each scene's spoken lines to exact `captions` timestamps by character matching (100% font-independent)."""
    extra = getattr(release, "extra", None) or {}
    yellows = extra.get("line_yellows") or ()
    strongs = extra.get("line_strongs") or ()

    def _norm(s: str) -> str:
        return re.sub(r"\s+", "", (s or ""))

    cap_ptr = 0
    n_caps = len(captions)
    scene_line_starts: list[list[float]] = []
    red_flags: list[bool] = [False] * n_caps

    for b_idx, (beat, (s0, s1)) in enumerate(zip(beats, intervals)):
        by = yellows[b_idx] if b_idx < len(yellows) else ()
        bs = strongs[b_idx] if b_idx < len(strongs) else ()
        l_starts: list[float] = []
        for l_idx, ln in enumerate(beat.lines):
            is_red = (l_idx < len(by) and bool(by[l_idx])) or (l_idx < len(bs) and bool(bs[l_idx]))
            target = _norm(ln)
            l_starts.append(captions[cap_ptr].start if cap_ptr < n_caps else s0)
            consumed = ""
            while cap_ptr < n_caps:
                c_txt = _norm(captions[cap_ptr].text)
                red_flags[cap_ptr] = is_red
                consumed += c_txt
                cap_ptr += 1
                if len(consumed) >= len(target) or (cap_ptr < n_caps and captions[cap_ptr].start >= s1 - 0.02):
                    break
        scene_line_starts.append(l_starts)
    return scene_line_starts, red_flags


def _build_shot_timeline(beats, photos, intervals, scene_line_starts: list[list[float]]):
    shots = []
    for s_idx, (beat, (s0, s1)) in enumerate(zip(beats, intervals)):
        sc_photos = list((photos or {}).get(s_idx) or [])
        line_starts = scene_line_starts[s_idx] if s_idx < len(scene_line_starts) else []
        if line_starts:
            s0 = line_starts[0] if s_idx > 0 else s0
        if not sc_photos:
            shots.append((s0, s1, None, s_idx, 0, beat))
            continue
        n_p = len(sc_photos)
        starts = [s0]
        for p_i in range(1, n_p):
            ln_ref = getattr(sc_photos[p_i], "line", -1)
            if isinstance(ln_ref, int) and 0 < ln_ref < len(line_starts):
                starts.append(max(starts[-1] + 0.2, min(s1 - 0.2, line_starts[ln_ref])))
            else:
                starts.append(s0 + (s1 - s0) * (p_i / n_p))
        for p_i, ph in enumerate(sc_photos):
            t_a = starts[p_i]
            t_b = starts[p_i + 1] if p_i + 1 < n_p else s1
            shots.append((t_a, max(t_a + 0.05, t_b), ph, s_idx, p_i, beat))
    # Close any gap between consecutive scenes so previous shot holds cleanly right up to the next shot's first word
    closed = []
    for i, sh in enumerate(shots):
        t_a, t_b, ph, s_idx, p_i, beat = sh
        if i + 1 < len(shots):
            t_b = shots[i + 1][0]
        closed.append((t_a, max(t_a + 0.05, t_b), ph, s_idx, p_i, beat))
    return closed


def encode_fushi(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    duration = intervals[-1][1]
    raw_masthead = (release.masthead or "").strip()
    raw_kicker = (release.kicker or "").strip()
    scene_line_starts, red_flags = _match_line_starts_and_red_flags(beats, release, intervals, captions)
    shots = _build_shot_timeline(beats, photos, intervals, scene_line_starts)
    cover_end = shots[0][1] if shots else 0.0
    scene_fushis = (getattr(release, "extra", None) or {}).get("scene_fushis") or ()
    rendered_stat_cards: dict[int, Image.Image] = {}
    for si_f, fspec in enumerate(scene_fushis):
        if isinstance(fspec, dict) and isinstance(fspec.get("card"), dict):
            sc_im = _render_fushi_stat_card(fspec["card"])
            if sc_im.width > 10:
                rendered_stat_cards[si_f] = sc_im

    def compose_at(moment: float, frame_idx: int) -> Image.Image:
        sh_i = 0
        for idx, sh in enumerate(shots):
            if moment >= sh[0] or idx == 0:
                sh_i = idx
            else:
                break
        t_a, t_b, ph, s_idx, p_i, beat = shots[sh_i]
        u = clamp((moment - t_a) / max(0.1, t_b - t_a))
        is_cover_shot = (sh_i == 0)

        if is_cover_shot:
            frame = _render_cover_at(ph, raw_masthead, raw_kicker, u)
        else:
            # Pure 0-frame hard cut between caricature shots (eliminates 1-frame 50/50 double-exposure ghost flash!)
            frame = _render_body_shot_at(ph, u, sh_i)

        if not is_cover_shot:
            stat_card = rendered_stat_cards.get(s_idx)
            if stat_card is not None:
                sc_x = max(144, min(916 - stat_card.width, 540 - stat_card.width // 2))
                sc_y = max(220, 680 - stat_card.height // 2)
                rgba_sc = frame.convert("RGBA")
                rgba_sc.alpha_composite(stat_card, (sc_x, sc_y))
                frame = rgba_sc.convert("RGB")
            law_val = (beat.value or "").strip()
            if law_val and p_i == 0 and stat_card is None:
                card = _cached_law_banner(law_val)
                cx0 = max(144, min(916 - card.width, 540 - card.width // 2))
                cy0 = 1115 - card.height // 2
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(card, (cx0, cy0))
                frame = rgba.convert("RGB")
            elif captions and moment >= cover_end - 0.005:
                first_body = next((i for i, cp in enumerate(captions) if cp.end > cover_end + 0.05), len(captions))
                if first_body < len(captions):
                    c_i = first_body
                    for idx in range(first_body, len(captions)):
                        if moment >= captions[idx].start - 0.005:
                            c_i = idx
                        else:
                            break
                    cap = captions[c_i]
                    if moment <= cap.end + 0.65:
                        is_red = red_flags[c_i] if c_i < len(red_flags) else False
                        age = max(0.0, moment - cap.start)
                        span = max(0.10, cap.end - cap.start)
                        _draw_fushi_caption(frame, cap.text, is_red, age, span=span)
        return frame

    cover = compose_at(0.04, 1)
    cover.save(out / "cover.jpg", quality=93)

    cmd = R.audio_cmd(wav, release, duration, out / "video.mp4")
    total_frames = math.ceil(duration * FPS)
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        try:
            for f_i in range(total_frames):
                fr = compose_at(f_i / FPS, f_i)
                proc.stdin.write(fr.tobytes())
        finally:
            proc.stdin.close()
            R.close_clips()
        if proc.wait() != 0:
            raise RuntimeError("FFmpeg encode failed for fushi")


def stills_fushi(beats, release, photos, out: Path) -> None:
    from . import render as R
    out.mkdir(parents=True, exist_ok=True)
    raw_masthead = (release.masthead or "").strip()
    raw_kicker = (release.kicker or "").strip()
    extra = getattr(release, "extra", None) or {}
    yellows = extra.get("line_yellows") or ()
    strongs = extra.get("line_strongs") or ()
    scene_fushis = extra.get("scene_fushis") or ()

    tiles = []
    global_shot = 0
    for s_idx, beat in enumerate(beats):
        sc_photos = list((photos or {}).get(s_idx) or [None])
        by = yellows[s_idx] if s_idx < len(yellows) else ()
        bs = strongs[s_idx] if s_idx < len(strongs) else ()
        fspec = scene_fushis[s_idx] if s_idx < len(scene_fushis) else None
        stat_card = _render_fushi_stat_card(fspec["card"]) if (isinstance(fspec, dict) and isinstance(fspec.get("card"), dict)) else None
        for p_i, ph in enumerate(sc_photos):
            is_cover = (s_idx == 0 and p_i == 0)
            if is_cover:
                frame = _render_cover_at(ph, raw_masthead, raw_kicker, 0.0)
            else:
                frame = _render_body_shot_at(ph, 0.5, global_shot)
                if stat_card is not None and stat_card.width > 10:
                    sc_x = max(144, min(916 - stat_card.width, 540 - stat_card.width // 2))
                    sc_y = max(220, 680 - stat_card.height // 2)
                    rgba_sc = frame.convert("RGBA")
                    rgba_sc.alpha_composite(stat_card, (sc_x, sc_y))
                    frame = rgba_sc.convert("RGB")
                law_val = (beat.value or "").strip()
                if law_val and p_i == 0 and stat_card is None:
                    card = _cached_law_banner(law_val)
                    cx0 = max(144, min(916 - card.width, 540 - card.width // 2))
                    cy0 = 1115 - card.height // 2
                    rgba = frame.convert("RGBA")
                    rgba.alpha_composite(card, (cx0, cy0))
                    frame = rgba.convert("RGB")
                elif beat.lines:
                    l_idx = min(len(beat.lines) - 1, p_i)
                    raw_ln = beat.lines[l_idx]
                    clauses = [cl for ch in R.caption_chunks(raw_ln) for cl in _split_fushi_clauses(ch)]
                    txt = clauses[min(len(clauses) - 1, p_i)] if clauses else R.caption_chunks(raw_ln)[0]
                    is_red = (l_idx < len(by) and bool(by[l_idx])) or (l_idx < len(bs) and bool(bs[l_idx]))
                    _draw_fushi_caption(frame, txt, is_red, 1.0, span=0.0)

            name = f"scene-{s_idx + 1:02d}" + (f"-{p_i + 1}" if len(sc_photos) > 1 else "")
            frame.save(out / f"{name}.jpg", quality=90)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))
            global_shot += 1

    if tiles:
        cols = min(5, len(tiles))
        rows_n = math.ceil(len(tiles) / cols)
        sheet = Image.new("RGB", (cols * 415 + 10, rows_n * 730 + 10), "#000000")
        for idx, t in enumerate(tiles):
            sheet.paste(t, (10 + (idx % cols) * 415, 10 + (idx // cols) * 730))
        sheet.save(out / "sheet.jpg", quality=86)
    R.close_clips()
