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

_OVERSIZED_CACHE: dict[tuple, Image.Image] = {}


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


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


def _get_oversized(raw_im: Image.Image, tw: int, th: int, fx_x: float = 0.5, fx_y: float = 0.5) -> Image.Image:
    key = (id(raw_im), raw_im.size, tw, th, round(fx_x, 3), round(fx_y, 3))
    if key in _OVERSIZED_CACHE:
        return _OVERSIZED_CACHE[key]
    rgb = raw_im.convert("RGB")
    iw, ih = rgb.size
    sc = max(tw / max(1, iw), th / max(1, ih))
    nw, nh = max(tw, round(iw * sc)), max(th, round(ih * sc))
    scaled = rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx_x)))
    oy = int(round((nh - th) * clamp(fx_y)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    if len(_OVERSIZED_CACHE) >= 32:
        _OVERSIZED_CACHE.pop(next(iter(_OVERSIZED_CACHE)))
    _OVERSIZED_CACHE[key] = cropped
    return cropped


def _warp_viewport(over: Image.Image, out_w: int, out_h: int, z_a: float, z_b: float,
                   ax: float, ay: float, bx: float, by: float, ez: float) -> Image.Image:
    sw, sh = over.size
    cw_a, ch_a = sw / z_a, sh / z_a
    cw_b, ch_b = sw / z_b, sh / z_b
    x0 = clamp(sw * ax - cw_a * 0.5, 0.0, max(0.0, sw - cw_a)) * (1.0 - ez) + clamp(sw * bx - cw_b * 0.5, 0.0, max(0.0, sw - cw_b)) * ez
    y0 = clamp(sh * ay - ch_a * 0.5, 0.0, max(0.0, sh - ch_a)) * (1.0 - ez) + clamp(sh * by - ch_b * 0.5, 0.0, max(0.0, sh - ch_b)) * ez
    cw = cw_a * (1.0 - ez) + cw_b * ez
    ch = ch_a * (1.0 - ez) + ch_b * ez
    if _cv2 is not None:
        mat = np.array([[cw / float(out_w), 0.0, x0], [0.0, ch / float(out_h), y0]], dtype=np.float32)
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
    """Render `@makotosan1.3` pure-white `#FFFFFF` top title header with pale-grey `#EAEAEA` highlight box (`1080x1920` RGBA)."""
    layer = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(layer)
    rows = _parse_cover_rows(masthead, kicker)
    if not rows:
        return layer

    font_path = _pick_mincho_path()
    base_sz = 62 if len(rows) >= 4 else 66
    box_sz = base_sz + 12
    while base_sz > 42 and any(
        measure_text(txt, font_path, box_sz if is_box else base_sz) > 692
        for txt, is_box in rows
    ):
        base_sz -= 2
        box_sz = base_sz + 10

    rendered: list[tuple[Image.Image, bool, int]] = []
    for txt, is_box in rows:
        sz = box_sz if is_box else base_sz
        im = render_japanese_line_rgba(
            txt, font_path, sz,
            fill="#111111", stroke_fill="#111111", stroke_width=1.3,
            shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=8,
        )
        bbox = im.getbbox()
        if bbox:
            im = im.crop(bbox)
        gap = sz + (42 if is_box else 32)
        rendered.append((im, is_box, gap))

    total_h = sum(g for _, _, g in rendered)
    # Center the 3–4 title lines cleanly in the upper white zone (y = 220..825), strictly inside x = 180..900
    cur_y = max(226, min(820 - total_h, 526 - total_h // 2))
    for im, is_box, gap in rendered:
        rx = 540 - im.width // 2
        if is_box:
            pad_x, pad_y = 28, 15
            d.rectangle(
                (rx - pad_x, cur_y - pad_y, rx + im.width + pad_x, cur_y + im.height + pad_y),
                fill=(235, 235, 235, 255),
            )
        layer.alpha_composite(im, (rx, cur_y))
        cur_y += gap
    return layer


def _render_cover_at(photo, masthead: str, kicker: str, u: float) -> Image.Image:
    """Compose `@makotosan1.3` White-Banner Hook with `+24.5%` inner caricature zoom + `+7.5%` living card push-in."""
    page = _cached_white_cover_header(masthead, kicker).convert("RGB")
    box_w, box_h = 868, 816
    box_x, box_y = (W - box_w) // 2, 854

    ez = 0.38 * clamp(u) + 0.62 * ease(u)
    if photo is not None and getattr(photo, "image", None) is not None:
        fx_x, fx_y = getattr(photo, "focus", (0.5, 0.5))
        over_pic = _get_oversized(_grade_caricature(photo.image), int(box_w * 1.28), int(box_h * 1.28), fx_x, fx_y)
        inner = _warp_viewport(over_pic, box_w, box_h, 1.000, 1.245, 0.50, 0.50, 0.50, 0.48, ez)
        page.paste(inner, (box_x, box_y))
        d = ImageDraw.Draw(page)
        d.rectangle((box_x - 1, box_y - 1, box_x + box_w, box_y + box_h), outline=(214, 210, 202), width=2)

    # +11% whole-page living push-in paired with +25% inner illustration zoom (100% text stays inside x < 918 safe zone)
    if ez <= 0.002:
        return page
    over_page = _get_oversized(page, int(W * 1.16), int(H * 1.16), 0.5, 0.5)
    return _warp_viewport(over_page, W, H, 1.000, 1.110, 0.50, 0.50, 0.50, 0.495, ez)


def _render_body_shot_at(photo, u: float, fallback_idx: int) -> Image.Image:
    if photo is None:
        return Image.new("RGB", (W, H), (22, 20, 18))
    if getattr(photo, "clip", None) is not None:
        raw_im = photo.clip.at(u * max(1.5, getattr(photo.clip, "length", lambda: 3.5)()))
    elif getattr(photo, "footage", None) is not None:
        raw_im = photo.footage.at(u * 3.6, 3.6)
    else:
        raw_im = photo.image

    graded = _grade_caricature(raw_im)
    fx_x, fx_y = getattr(photo, "focus", (0.5, 0.5))
    over = _get_oversized(graded, int(W * 1.28), int(H * 1.28), fx_x, fx_y)
    mv = MOVE_MAP.get((getattr(photo, "move", "") or "").strip().lower()) or MOVES[fallback_idx % len(MOVES)]
    ez = 0.38 * clamp(u) + 0.62 * ease(u)

    if mv == "punch":
        ez = 1.0 - ((1.0 - clamp(u)) ** 2.3)
        z_a, z_b = 1.000, 1.245
        ax, ay, bx, by = 0.500, 0.515, 0.500, 0.455
    elif mv == "push":
        z_a, z_b = 1.000, 1.215
        ax, ay, bx, by = 0.500, 0.515, 0.500, 0.460
    elif mv == "pull":
        z_a, z_b = 1.215, 1.000
        ax, ay, bx, by = 0.500, 0.460, 0.500, 0.510
    elif mv == "pan_right":
        z_a, z_b = 1.150, 1.210
        ax, ay, bx, by = 0.435, 0.490, 0.565, 0.480
    elif mv == "pan_left":
        z_a, z_b = 1.150, 1.210
        ax, ay, bx, by = 0.565, 0.490, 0.435, 0.480
    else:
        z_a, z_b = 1.000, 1.180
        ax, ay, bx, by = 0.500, 0.510, 0.500, 0.470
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

    sz = 58
    while sz > 42 and any(measure_text(r, font_path, sz) > 708 for r in rows):
        sz -= 2

    rendered: list[Image.Image] = []
    for r in rows:
        if red_glow:
            fg = render_japanese_line_rgba(
                r, font_path, sz,
                fill="#ffffff", stroke_fill="#c40e14", stroke_width=5.0,
                shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=18,
            )
            alpha = fg.getchannel("A")
            halo_a = alpha.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(8.5))
            halo = Image.new("RGBA", fg.size, (224, 18, 24, 0))
            halo.putalpha(halo_a.point(lambda v: min(255, int(round(v * 0.90)))))
            im = Image.alpha_composite(halo, fg)
        else:
            im = render_japanese_line_rgba(
                r, font_path, sz,
                fill="#ffffff", stroke_fill="#08090c", stroke_width=4.8,
                shadow_blur=9.5, shadow_offset=(0, 3), shadow_alpha=218, pad=14,
            )
        rendered.append(im)
    return rows, sz, tuple(rendered)


@lru_cache(maxsize=32)
def _cached_law_banner(law_text: str) -> Image.Image:
    """`@makotosan1.3` semi-transparent white rectangular law banner (`1. 実は安定を求めるほど / 人生は不安定になる`)
    with white-fill + vivid red-outlined bold Heavy Mincho (`step_10_shot_1_v1_clean_0.png`)."""
    clean = (law_text or "").strip()
    if not clean:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    if "\n" in clean:
        raw_rows = [r.strip() for r in clean.splitlines() if r.strip()][:2]
        font_path = _pick_mincho_path()
        sz = 48
        while sz > 38 and any(measure_text(r, font_path, sz) > 676 for r in raw_rows):
            sz -= 2
        row_ims = []
        for r in raw_rows:
            fg = render_japanese_line_rgba(
                r, font_path, sz,
                fill="#ffffff", stroke_fill="#cc1118", stroke_width=4.6,
                shadow_blur=4.0, shadow_offset=(0, 1), shadow_alpha=120, pad=12,
            )
            row_ims.append(fg)
    else:
        _, sz, row_ims = _cached_fushi_rows(clean, red_glow=True)

    line_step = sz + 14
    max_w = max(im.width for im in row_ims)
    bw = min(744, max(420, max_w + 48))
    bh = len(row_ims) * line_step + 28
    card = Image.new("RGBA", (bw, bh), (246, 246, 246, 224))
    d = ImageDraw.Draw(card)
    d.rectangle((0, 0, bw - 1, bh - 1), outline=(255, 255, 255, 245), width=2)
    cur_y = 14
    for im in row_ims:
        card.alpha_composite(im, ((bw - im.width) // 2, cur_y - 6))
        cur_y += line_step
    return card


def _draw_fushi_caption(frame: Image.Image, text: str, red_glow: bool, age: float, span: float = 0.0) -> None:
    clean = (text or "").strip()
    if not clean:
        return
    clauses = _split_fushi_clauses(clean)
    active = clauses[0]
    c_age = max(0.0, age)
    if len(clauses) > 1 and span > 0.15:
        weights = [_clause_weight(c) for c in clauses]
        tot_w = sum(weights)
        acc = 0.0
        for idx, (cl, w) in enumerate(zip(clauses, weights)):
            t0 = span * (acc / tot_w)
            t1 = span * ((acc + w) / tot_w)
            acc += w
            if age < t1 or idx == len(clauses) - 1:
                active = cl
                c_age = max(0.0, age - t0)
                break

    _, sz, row_ims = _cached_fushi_rows(active, red_glow=red_glow)
    line_step = sz + 16
    total_h = len(row_ims) * line_step
    y_top = 1135 - total_h // 2
    fade_u = ease(clamp(c_age / 0.12)) if span > 0.0 else 1.0

    rgba = frame.convert("RGBA")
    cur_y = y_top
    for im in row_ims:
        rx = max(164, min(916 - im.width, 540 - im.width // 2))
        if fade_u >= 0.995:
            rgba.alpha_composite(im, (rx, cur_y))
        elif fade_u > 0.01:
            arr = np.array(im, dtype=np.uint8, copy=True)
            arr[..., 3] = np.round(arr[..., 3].astype(np.float32) * fade_u).astype(np.uint8)
            rgba.alpha_composite(Image.fromarray(arr, "RGBA"), (rx, cur_y))
        cur_y += line_step
    frame.paste(rgba.convert("RGB"))


def _build_shot_timeline(beats, photos, intervals, captions):
    from . import render as R
    shots = []
    cap_idx = 0
    for s_idx, (beat, (s0, s1)) in enumerate(zip(beats, intervals)):
        sc_photos = list((photos or {}).get(s_idx) or [])
        line_starts = []
        for ln in beat.lines:
            chunks = R.caption_chunks(ln)
            line_starts.append(captions[cap_idx].start if cap_idx < len(captions) else s0)
            cap_idx += len(chunks)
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
    return shots


def _line_red_flags(beats, release) -> list[bool]:
    from . import render as R
    extra = getattr(release, "extra", None) or {}
    yellows = extra.get("line_yellows") or ()
    strongs = extra.get("line_strongs") or ()
    flags: list[bool] = []
    for b_idx, beat in enumerate(beats):
        by = yellows[b_idx] if b_idx < len(yellows) else ()
        bs = strongs[b_idx] if b_idx < len(strongs) else ()
        for l_idx, ln in enumerate(beat.lines):
            is_red = (l_idx < len(by) and bool(by[l_idx])) or (l_idx < len(bs) and bool(bs[l_idx]))
            for _ in R.caption_chunks(ln):
                flags.append(is_red)
    return flags


def encode_fushi(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    duration = intervals[-1][1]
    raw_masthead = (release.masthead or "").strip()
    raw_kicker = (release.kicker or "").strip()
    shots = _build_shot_timeline(beats, photos, intervals, captions)
    red_flags = _line_red_flags(beats, release)
    cover_end = shots[0][1] if shots else 0.0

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
            frame = _render_body_shot_at(ph, u, sh_i)
            # Crisp 0.04s anti-pop editorial cut between body shots
            if sh_i > 1 and (moment - t_a) < 0.04:
                prev_ph = shots[sh_i - 1][2]
                if prev_ph is not None:
                    prev_fr = _render_body_shot_at(prev_ph, 1.0, sh_i - 1)
                    frame = Image.blend(prev_fr, frame, clamp((moment - t_a) / 0.04))

        if not is_cover_shot:
            law_val = (beat.value or "").strip()
            if law_val and p_i == 0:
                card = _cached_law_banner(law_val)
                cx0 = max(164, min(916 - card.width, 540 - card.width // 2))
                cy0 = 1115 - card.height // 2
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(card, (cx0, cy0))
                frame = rgba.convert("RGB")
            elif captions:
                c_i = 0
                for idx, cap in enumerate(captions):
                    if moment >= cap.start or idx == 0:
                        c_i = idx
                    if moment < cap.end:
                        break
                if c_i > 0 and moment < captions[c_i].start:
                    prev_c = captions[c_i - 1]
                    if captions[c_i].start - prev_c.end <= 0.24 and prev_c.end > cover_end + 0.05:
                        c_i = c_i - 1
                cap = captions[c_i]
                if moment >= cap.start - 0.02 and moment <= cap.end + 0.24 and cap.end > cover_end + 0.05:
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

    tiles = []
    global_shot = 0
    for s_idx, beat in enumerate(beats):
        sc_photos = list((photos or {}).get(s_idx) or [None])
        by = yellows[s_idx] if s_idx < len(yellows) else ()
        bs = strongs[s_idx] if s_idx < len(strongs) else ()
        for p_i, ph in enumerate(sc_photos):
            is_cover = (s_idx == 0 and p_i == 0)
            if is_cover:
                frame = _render_cover_at(ph, raw_masthead, raw_kicker, 0.0)
            else:
                frame = _render_body_shot_at(ph, 0.5, global_shot)
                law_val = (beat.value or "").strip()
                if law_val and p_i == 0:
                    card = _cached_law_banner(law_val)
                    cx0 = max(164, min(916 - card.width, 540 - card.width // 2))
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
