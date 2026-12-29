"""Channel 5 ("ura"): Dark Money Cinema v2.0 — Hidden Wealth & Money Mechanics Renderer.

Upgraded on 24/12/2026 to the viral Japanese "Dark Money Cinema" visual architecture (modeled on @akamen_money / 裏マネー学):
- 100% full-bleed `1080x1920` (`9:16`) 2D Japanese dark-wealth anime/manga panels (locked Host IP "KUROMEN" in obsidian-gold
  mask + slate-gray featureless white-sticker mannequin story characters + luminous golden money-flow visuals).
- Instant 0.00s Two-Tier Hook Poster (`_paint_ura_hook_poster`) & `cover.jpg`:
    1. Tier 1 (`hook_lead`): Bold Gold-Yellow (`#FFD83B`) `MPLUS1p-Black` Gothic lead-in with thick round-join black stroke.
    2. Tier 2 (`hook_box`): Bold pure White (`#FFFFFF`) `MPLUS1p-Black` hook inside a Deep Crimson-to-Burgundy rounded box
       (`#A60C24` -> `#660616`) with optional yellow tag (`hook_tag`), centered at `x = 494` (`x = 80..908 < 925` right-rail
       TikTok button safe-zone, `y < 1465 < 1480` bottom caption safe-zone). Complete on frame 0 (zero truncated cover sentences).
- Live 30fps upward-drifting Golden Wealth Bokeh particles (`_apply_gold_particles`) + C++ OpenCV `optical_zoom_transition`
  across rapid `2.4–3.2s` cuts (`22–28` panels per video) for continuous anti-CLT optical motion.
- Lower-third Heavy Gothic (`MPLUS1p-Black`, `52–58px`) phrase cards (`y_center = 1365`, `x = 74..914`) with crisp `0.10s`
  pop-in (replacing slow character-by-character chest typing) across 5 emphasis modes:
    * `"normal"`: Crisp white bold Gothic (auto-highlighting money/percentage rows in gold `#FFD83B`) over sleek dark pill.
    * `"gold_box"`: Vivid wealth-gold `#FFD83B` bold Gothic over obsidian pill with subtle gold rim.
    * `"red_box"`: Crisp white/crimson warning Gothic over deep dark-crimson obsidian pill.
    * `"red"`: Vivid crimson `#FF3B3B` bold Gothic over dark pill.
    * `"bw_red"`: High-contrast gritty monochrome B&W impact zoom-punch + micro-shake + vivid crimson `#FF3B3B` Gothic.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from . import skia_text

try:
    import cv2 as _cv2
except ImportError:  # pragma: no cover - fallback when opencv-python-headless is absent
    _cv2 = None

W, H, FPS = 1080, 1920, 30
HOOK_CX = 540          # True dead-center symmetry (`x = 170..910 < 920` keeps TikTok right-rail action buttons 100% clear)
SUB_CY = 1368          # Lower-third subtitle center (`y ~ 1280..1464`, strictly above TikTok `y = 1480` caption line)
GOTHIC_BLACK_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUS1p-Black.ttf"
MINCHO_BOLD_PATH = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"

MONEY_NUM_RE = re.compile(r"[0-9０-９]+(?:[.,．][0-9０-９]+)?\s*(?:兆円|億円|万円|千円|円|％|%|倍|割|年|万)")

# Precompute subtle organic cinema grain + smooth lower-third readability vignette (centered at y = 1330, zero seam)
_RNG = np.random.default_rng(2026122405)
_GRAIN = np.clip(np.round(_RNG.normal(0.0, 2.1, (H, W, 1))), -5, 5).astype(np.int16)
_YS = np.arange(H, dtype=np.float32)[:, None, None]
_LOWER_VIGNETTE = (1.0 - 0.30 * np.exp(-0.5 * ((_YS - 1345.0) / 185.0) ** 2)).astype(np.float32)

_VIG_LUT = np.round(
    np.arange(256, dtype=np.float32)[None, :] * _LOWER_VIGNETTE[:, 0, 0][:, None]
).astype(np.uint8)
_VIG_ACTIVE = np.where(np.any(_VIG_LUT != np.arange(256, dtype=np.uint8)[None, :], axis=1))[0]
_VIG_Y0 = int(_VIG_ACTIVE[0])
_VIG_Y1 = int(_VIG_ACTIVE[-1]) + 1
_VIG_BAND_LUT = np.ascontiguousarray(_VIG_LUT[_VIG_Y0:_VIG_Y1])
_VIG_BAND_ROWS = np.arange(_VIG_Y1 - _VIG_Y0, dtype=np.intp)[:, None, None]
_GRAIN_POS_RGB = np.ascontiguousarray(np.broadcast_to(np.maximum(_GRAIN, 0).astype(np.uint8), (H, W, 3)))
_GRAIN_NEG_RGB = np.ascontiguousarray(np.broadcast_to(np.maximum(-_GRAIN, 0).astype(np.uint8), (H, W, 3)))

# Smooth quadratic dark curtain multiplier for 0.00s Hook Poster lower zone (y = 920..1920, 0px hard edge)
_HOOK_RAMP = np.ones((H, 1, 1), dtype=np.float32)
_HR_Y = np.clip((np.arange(H, dtype=np.float32) - 920.0) / 560.0, 0.0, 1.0)
_HOOK_RAMP[:, 0, 0] = 1.0 - 0.62 * (_HR_Y * _HR_Y * (3.0 - 2.0 * _HR_Y))

# Deterministic 30fps Golden Wealth Bokeh particle specs: (x0, y0, vy, sway_amp, sway_freq, phase, radius, peak_alpha)
_P_RNG = np.random.default_rng(2026122499)
_GOLD_PARTICLES: tuple[tuple[float, float, float, float, float, float, int, float], ...] = tuple(
    (
        float(_P_RNG.uniform(54.0, 910.0)),
        float(_P_RNG.uniform(160.0, 1520.0)),
        float(_P_RNG.uniform(26.0, 62.0)),
        float(_P_RNG.uniform(10.0, 30.0)),
        float(_P_RNG.uniform(0.7, 1.8)),
        float(_P_RNG.uniform(0.0, math.tau)),
        int(_P_RNG.choice((3, 4, 5, 6, 8))),
        float(_P_RNG.uniform(0.20, 0.52)),
    )
    for _ in range(24)
)

MOVES = ("push", "punch", "pull", "pan_right", "push", "pan_up", "pan_left", "pan_down")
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


def _active_font_path() -> str:
    if GOTHIC_BLACK_PATH.is_file():
        return str(GOTHIC_BLACK_PATH)
    if MINCHO_BOLD_PATH.is_file():
        return str(MINCHO_BOLD_PATH)
    return ""


@lru_cache(maxsize=24)
def font_gothic(size: int):
    if GOTHIC_BLACK_PATH.is_file():
        return ImageFont.truetype(str(GOTHIC_BLACK_PATH), size)
    if MINCHO_BOLD_PATH.is_file():
        return ImageFont.truetype(str(MINCHO_BOLD_PATH), size)
    from . import render as R
    return R.face_of("Sans", size, True)


@lru_cache(maxsize=24)
def font_mincho(size: int):
    if MINCHO_BOLD_PATH.is_file():
        return ImageFont.truetype(str(MINCHO_BOLD_PATH), size)
    return font_gothic(size)


@lru_cache(maxsize=320)
def _gothic_line_sprite(text: str, size: int, fill: str, stroke_width: float = 7.0) -> Image.Image:
    if not text:
        return Image.new("RGBA", (4, max(8, size)), (0, 0, 0, 0))
    fpath = _active_font_path()
    if fpath:
        return skia_text.render_japanese_line_rgba(
            text=text,
            font_path=fpath,
            size=size,
            fill=fill,
            stroke_fill="#07080e",
            stroke_width=stroke_width,
            shadow_blur=8.0,
            shadow_offset=(0, 4),
            shadow_alpha=188,
            pad=20,
        )
    # Fallback when custom font files are absent in minimal offline unit test environments
    f = font_gothic(size)
    adv = max(12, int(round(f.getlength(text))))
    pad = 18
    im = Image.new("RGBA", (adv + pad * 2, int(size * 1.55) + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sw = max(2, int(round(stroke_width)))
    d.text((pad, pad + 3), text, font=f, fill=(0, 0, 0, 185), stroke_width=sw + 2, stroke_fill=(0, 0, 0, 185))
    d.text((pad, pad), text, font=f, fill=fill, stroke_width=sw, stroke_fill=(7, 8, 14, 255))
    return im


@lru_cache(maxsize=16)
def _gold_bokeh_sprite(radius: int) -> Image.Image:
    sz = radius * 6 + 4
    c = sz * 0.5
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    dist2 = ((xx - c) ** 2 + (yy - c) ** 2) / max(1.0, float(radius * radius))
    core = np.exp(-0.5 * dist2 * 1.8)
    halo = 0.45 * np.exp(-0.5 * dist2 * 0.36)
    alpha = np.clip((core + halo) * 255.0, 0.0, 255.0).astype(np.uint8)
    rgba = np.zeros((sz, sz, 4), dtype=np.uint8)
    rgba[..., 0] = 255
    rgba[..., 1] = np.clip(208.0 + 44.0 * core, 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(76.0 + 135.0 * core, 0, 255).astype(np.uint8)
    rgba[..., 3] = alpha
    return Image.fromarray(rgba, "RGBA")


def _apply_gold_particles(frame_rgb: Image.Image, moment: float) -> Image.Image:
    """Composite calm, silky 30fps upward-drifting golden wealth bokeh onto dark-money manga scenes."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    span_y = 1420.0
    for x0, y0, vy, amp, freq, ph, rad, peak_a in _GOLD_PARTICLES[:14]:
        y = 120.0 + ((y0 - 120.0 - (vy * 0.48) * moment) % span_y)
        x = x0 + math.sin(moment * (freq * 0.55) + ph) * (amp * 0.65)
        twinkle = 0.80 + 0.20 * math.sin(moment * (freq * 0.75) + ph)
        a_scale = clamp(peak_a * 0.72 * twinkle, 0.05, 0.42)
        sp = _gold_bokeh_sprite(rad)
        arr = np.array(sp, dtype=np.uint8, copy=True)
        arr[..., 3] = (arr[..., 3].astype(np.float32) * a_scale).astype(np.uint8)
        mote = Image.fromarray(arr, "RGBA")
        dx = max(0, min(W - mote.width, int(round(x - mote.width * 0.5))))
        dy = max(0, min(H - mote.height, int(round(y - mote.height * 0.5))))
        overlay.alpha_composite(mote, (dx, dy))
    return Image.alpha_composite(frame_rgb.convert("RGBA"), overlay).convert("RGB")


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
    if any(k in t for k in ("本当に怖いのは", "本当に残酷なのは", "ここからが地獄", "ここからだ", "最大の罠はここから", "本当の狙いは")):
        return "bw_red"
    if global_idx == 0 or global_idx == total_lines - 1:
        return "red"
    if any(k in t for k in ("裏ルール", "暗黙のルール", "吸い上げ", "手数料", "罠", "奪われ", "消えていく")):
        return "red_box"
    if any(k in t for k in ("カラクリ", "順番", "最後に残った利益", "資産と知識", "仕組み", "税金を引かれ")) or MONEY_NUM_RE.search(t):
        return "gold_box"
    return "normal"


def _wrap_ura_rows(text: str) -> tuple[str, ...]:
    """Wrap spoken clause into 1–2 balanced word- & kinsoku-safe Japanese rows (~10–13 chars per row, trailing 。/、 stripped)."""
    from .jp_wrap import split_balanced_rows
    flat = "".join(r.strip() for r in (text or "").strip().splitlines() if r.strip()).rstrip("。、，")
    if not flat:
        return ()
    if len(flat) <= 13:
        return (flat,)
    max_r = 2 if len(flat) <= 26 else 3
    rows = split_balanced_rows(
        flat,
        max_rows=max_r,
        max_chars_one=13,
        target_max_chars=13,
        strip_comma_at_break=True,
    )
    return tuple(r.rstrip("。、，") for r in rows if r.rstrip("。、，")) or (flat,)


def _wrap_hook_rows(text: str, max_rows: int, max_chars: int) -> tuple[str, ...]:
    from .jp_wrap import split_balanced_rows
    clean = (text or "").strip()
    if not clean:
        return ()
    if "\n" in clean:
        explicit = tuple(r.strip() for r in clean.splitlines() if r.strip())
        if 1 <= len(explicit) <= max_rows:
            return explicit
    rows = split_balanced_rows(
        clean.replace("\n", ""),
        max_rows=max_rows,
        max_chars_one=max_chars,
        target_max_chars=max_chars,
        strip_comma_at_break=False,
    )
    return tuple(r for r in rows if r) or (clean.replace("\n", ""),)


def _extract_hook_poster(beats, release) -> tuple[tuple[str, ...], tuple[str, ...], str]:
    """Extract `(lead_rows, box_rows, tag_text)` for the 0.00s & cover.jpg 2-Tier Hook Poster (never truncated)."""
    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or []
    u0 = raw_ura[0] if raw_ura and isinstance(raw_ura[0], dict) else {}
    lead_raw = (u0.get("hook_lead") or "").strip()
    box_raw = (u0.get("hook_box") or "").strip()
    tag_raw = (u0.get("hook_tag") or "").strip()

    if lead_raw and box_raw:
        return _wrap_hook_rows(lead_raw, 2, 16), _wrap_hook_rows(box_raw, 3, 12), tag_raw

    # Smart auto-derivation for legacy stories (uses full question/title rather than truncated caption[0])
    first_line = (beats[0].lines[0] if beats and beats[0].lines else "") or getattr(release, "title", "")
    source_q = first_line.strip()
    title_str = (getattr(release, "title", "") or "").strip()
    if "？" in title_str and len(title_str.split("？", 1)[0]) <= 38:
        source_q = title_str.split("？", 1)[0] + "？"
    elif "…" in title_str and len(title_str.split("…", 1)[0]) <= 36:
        source_q = title_str.split("…", 1)[0]

    if "、" in source_q:
        left, right = source_q.split("、", 1)
        if 5 <= len(left) <= 18 and len(right.strip()) >= 6:
            return _wrap_hook_rows(left + "、", 1, 18), _wrap_hook_rows(right.strip(), 3, 12), tag_raw

    all_rows = _wrap_hook_rows(source_q, 4, 13)
    if len(all_rows) >= 2:
        return (all_rows[0],), all_rows[1:4], tag_raw
    return (getattr(release, "kicker", "") or "裏マネー学",), all_rows or ("本当の裏ルールとは？",), tag_raw


def _fit_line_sprite(text: str, start_size: int, min_size: int, max_w: int, fill: str, stroke_w: float) -> Image.Image:
    sz = start_size
    sp = _gothic_line_sprite(text, sz, fill, stroke_w)
    while sz > min_size and sp.width > max_w:
        sz -= 2
        sp = _gothic_line_sprite(text, sz, fill, stroke_w)
    return sp


@lru_cache(maxsize=16)
def _cached_hook_poster_rgba(lead_rows: tuple[str, ...], box_rows: tuple[str, ...], tag_text: str) -> tuple[Image.Image, int, int]:
    """Build the crisp 2-Tier Yellow Lead + Deep Crimson Rounded Box Hook Poster centered at cx=540 (x <= 912 < 920)."""
    lead_sprites = [_fit_line_sprite(r.rstrip("、，。"), 52, 36, 736, "#FFD83B", 8.0) for r in lead_rows]
    box_sprites = [_fit_line_sprite(r.rstrip("、，。"), 64, 42, 696, "#FFFFFF", 8.2) for r in box_rows]
    tag_sprite = _fit_line_sprite(tag_text, 43, 32, 680, "#FFD83B", 6.5) if tag_text else None

    lead_gap = 6
    lead_h = sum(int(s.height * 0.76) for s in lead_sprites) + max(0, len(lead_sprites) - 1) * lead_gap
    inner_rows_h = sum(int(s.height * 0.78) for s in box_sprites)
    tag_h = int(tag_sprite.height * 0.78) + 8 if tag_sprite is not None else 0
    box_pad_y = 26
    box_h = max(176, inner_rows_h + tag_h + box_pad_y * 2)
    max_inner_w = max([s.width for s in box_sprites] + ([tag_sprite.width] if tag_sprite else [500]))
    box_w = int(clamp(max_inner_w + 56, 580, 740))  # centered at HOOK_CX=540 -> x in [170..910] (< 920 safe-zone!)

    total_h = lead_h + 16 + box_h + 32
    canvas = Image.new("RGBA", (W, total_h), (0, 0, 0, 0))

    # 1. Paste Yellow Lead-In rows above the crimson box
    cur_y = 6
    for sp in lead_sprites:
        lx = max(0, min(W - sp.width, int(round(HOOK_CX - sp.width * 0.5))))
        canvas.alpha_composite(sp, (lx, max(0, cur_y)))
        cur_y += int(sp.height * 0.76) + lead_gap

    box_y = cur_y + 10
    box_x = int(round(HOOK_CX - box_w * 0.5))

    # 2. Ambient drop shadow under crimson box
    sh_layer = Image.new("RGBA", (W, total_h), (0, 0, 0, 0))
    ImageDraw.Draw(sh_layer, "RGBA").rounded_rectangle(
        (box_x + 3, box_y + 9, box_x + box_w + 3, box_y + box_h + 9),
        radius=26,
        fill=(0, 0, 0, 185),
    )
    sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=8.0))
    canvas = Image.alpha_composite(canvas, sh_layer)

    # 3. Deep Crimson-to-Burgundy vertical gradient rounded box (#A60C24 -> #640515)
    grad = np.zeros((box_h, box_w, 4), dtype=np.uint8)
    t_col = np.linspace(0.0, 1.0, box_h, dtype=np.float32)[:, None]
    grad[..., 0] = np.round(166.0 * (1.0 - t_col) + 100.0 * t_col).astype(np.uint8)
    grad[..., 1] = np.round(12.0 * (1.0 - t_col) + 5.0 * t_col).astype(np.uint8)
    grad[..., 2] = np.round(36.0 * (1.0 - t_col) + 21.0 * t_col).astype(np.uint8)
    grad[..., 3] = 248
    grad_img = Image.fromarray(grad, "RGBA")

    mask = Image.new("L", (box_w, box_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, box_w - 1, box_h - 1), radius=26, fill=255)
    box_rgba = Image.new("RGBA", (box_w, box_h), (0, 0, 0, 0))
    box_rgba.paste(grad_img, (0, 0), mask)
    ImageDraw.Draw(box_rgba, "RGBA").rounded_rectangle(
        (1, 1, box_w - 2, box_h - 2),
        radius=25,
        outline=(234, 74, 94, 198),
        width=3,
    )
    canvas.alpha_composite(box_rgba, (box_x, box_y))

    # 4. Paste crisp White hook rows (+ optional yellow tag) inside the crimson box
    ty = max(0, box_y + box_pad_y - 8)
    for sp in box_sprites:
        tx = max(0, min(W - sp.width, int(round(HOOK_CX - sp.width * 0.5))))
        canvas.alpha_composite(sp, (tx, ty))
        ty += int(sp.height * 0.78)
    if tag_sprite is not None:
        tx = max(0, min(W - tag_sprite.width, int(round(HOOK_CX - tag_sprite.width * 0.5))))
        canvas.alpha_composite(tag_sprite, (tx, max(0, ty + 6)))

    # Anchor bottom of crimson box strictly <= y = 1452 (well above TikTok y = 1480 bottom red line)
    target_bottom = 1450
    top_y = max(185, min(H - total_h, target_bottom - (box_y + box_h)))
    return canvas, top_y, total_h


def _extract_top_banner(beats, release, lead_rows: tuple[str, ...], box_rows: tuple[str, ...]) -> tuple[str, str]:
    """Extract concise 2-tier persistent top banner (`top_lead`, `top_box`) modeled 1:1 on @burugori_official (551K views)."""
    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or []
    u0 = raw_ura[0] if raw_ura and isinstance(raw_ura[0], dict) else {}
    t_lead = " ".join((u0.get("top_lead") or "").splitlines()).strip()
    t_box = " ".join((u0.get("top_box") or "").splitlines()).strip()
    if t_lead and t_box:
        return t_lead, t_box
    lead_flat = "".join(lead_rows).strip().rstrip("、")
    box_flat = "".join(box_rows).strip()
    return (t_lead or lead_flat or "裏マネー学"), (t_box or box_flat)


@lru_cache(maxsize=16)
def _cached_ura_top_banner(top_lead: str, top_box: str) -> Image.Image:
    """Pre-render @burugori_official-style 2-Tier Red-over-Obsidian Top Topic Banner centered at cx=540 (y = 194..346, x < 916).
    Wraps >19-char `top_box` cleanly onto 2 bold rows (34-38px) so the main yellow title never shrinks smaller than `top_lead`."""
    sp_top = _fit_line_sprite(top_lead.rstrip("、，。"), 31, 22, 696, "#FFFFFF", 5.5)
    clean_box = top_box.rstrip("、，。")
    box_lines = _wrap_hook_rows(clean_box, 2, 16) if len(clean_box) > 19 else (clean_box,)
    start_b_sz = 36 if len(box_lines) >= 2 else 40
    sp_bots = [_fit_line_sprite(r.rstrip("、，。"), start_b_sz, 28, 704, "#FFD83B", 6.5) for r in box_lines]
    max_bot_w = max((s.width for s in sp_bots), default=320)
    ban_w = int(clamp(max(sp_top.width, max_bot_w) + 38, 500, 740))  # HOOK_CX=540 -> x in [170..910] < 916!
    top_h = 48
    bot_h = 114 if len(sp_bots) >= 2 else 68
    ban_h = top_h + bot_h
    bx = int(round(HOOK_CX - ban_w * 0.5))
    by = 192

    layer = Image.new("RGBA", (W, by + ban_h + 18), (0, 0, 0, 0))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh, "RGBA").rounded_rectangle((bx + 2, by + 6, bx + ban_w + 2, by + ban_h + 6), radius=16, fill=(0, 0, 0, 178))
    layer = Image.alpha_composite(layer, sh.filter(ImageFilter.GaussianBlur(6)))

    box_im = Image.new("RGBA", (ban_w, ban_h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box_im, "RGBA")
    # Bottom obsidian rounded base + Top crimson header strip
    bd.rounded_rectangle((0, 0, ban_w - 1, ban_h - 1), radius=16, fill=(9, 11, 18, 236))
    top_strip = Image.new("RGBA", (ban_w, top_h), (174, 14, 36, 248))
    t_mask = Image.new("L", (ban_w, ban_h), 0)
    ImageDraw.Draw(t_mask).rounded_rectangle((0, 0, ban_w - 1, ban_h - 1), radius=16, fill=255)
    top_cropped = Image.new("RGBA", (ban_w, ban_h), (0, 0, 0, 0))
    top_cropped.paste(top_strip, (0, 0))
    box_im.paste(top_cropped, (0, 0), ImageChops.darker(t_mask, top_cropped.getchannel("A")) if hasattr(ImageChops, "darker") else t_mask)
    bd = ImageDraw.Draw(box_im, "RGBA")
    bd.line((2, top_h, ban_w - 3, top_h), fill=(255, 216, 59, 175), width=2)
    bd.rounded_rectangle((1, 1, ban_w - 2, ban_h - 2), radius=15, outline=(234, 74, 94, 196), width=2)
    layer.alpha_composite(box_im, (bx, by))

    tx0 = int(round(HOOK_CX - sp_top.width * 0.5))
    ty0 = by + (top_h - sp_top.height) // 2 - 2
    layer.alpha_composite(sp_top, (tx0, max(0, ty0)))
    if len(sp_bots) == 1:
        tx1 = int(round(HOOK_CX - sp_bots[0].width * 0.5))
        ty1 = by + top_h + (bot_h - sp_bots[0].height) // 2 - 2
        layer.alpha_composite(sp_bots[0], (tx1, max(0, ty1)))
    else:
        step_b = 46
        mid_b0 = by + top_h + bot_h // 2 - step_b // 2
        for idx_b, sp_b in enumerate(sp_bots):
            tx_b = int(round(HOOK_CX - sp_b.width * 0.5))
            cy_b = mid_b0 + idx_b * step_b - sp_b.height // 2 - 2
            layer.alpha_composite(sp_b, (tx_b, max(0, cy_b)))
    return layer


def _paint_ura_top_banner(frame_rgb: Image.Image, top_lead: str, top_box: str) -> Image.Image:
    """Pin persistent 2-Tier Red/Black Topic Banner at y = 188..306 throughout body panels (t > hook_end)."""
    if not top_box:
        return frame_rgb
    ban = _cached_ura_top_banner(top_lead, top_box)
    h = ban.height
    patch = Image.alpha_composite(frame_rgb.crop((0, 0, W, h)).convert("RGBA"), ban)
    out = frame_rgb.copy()
    out.paste(patch.convert("RGB"), (0, 0))
    return out


def _paint_ura_hook_poster(
    frame_rgb: Image.Image,
    lead_rows: tuple[str, ...],
    box_rows: tuple[str, ...],
    tag_text: str = "",
    pop_u: float = 1.0,
) -> Image.Image:
    """Overlay seamless lower darkening curtain + 2-Tier Yellow/Crimson Hook Poster onto `frame_rgb`."""
    arr = np.asarray(frame_rgb, dtype=np.float32) * _HOOK_RAMP
    darkened = Image.fromarray(np.clip(np.round(arr), 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    poster, top_y, total_h = _cached_hook_poster_rgba(lead_rows, box_rows, tag_text)
    if pop_u < 0.999:
        alpha_mul = lerp(0.82, 1.00, ease(clamp(pop_u)))
        sa = np.array(poster, dtype=np.uint8, copy=True)
        sa[..., 3] = (sa[..., 3].astype(np.float32) * alpha_mul).astype(np.uint8)
        darkened.alpha_composite(Image.fromarray(sa, "RGBA"), (0, max(0, min(H - total_h, top_y))))
    else:
        darkened.alpha_composite(poster, (0, max(0, min(H - total_h, top_y))))
    return darkened.convert("RGB")


_PANEL_CACHE: dict[tuple, tuple[object, Image.Image, Image.Image]] = {}


def _is_ledger_source(source, ph=None) -> bool:
    if isinstance(source, (str, Path)) and str(source).lower().endswith(".png"):
        return True
    if ph is not None:
        if getattr(ph, "depth", True) is False or getattr(ph, "fit", "") == "contain":
            return True
        for attr in ("title", "file", "page"):
            val = str(getattr(ph, attr, "") or "").lower()
            if val.endswith(".png") or "ledger_" in val:
                return True
    return False


def _load_oversized_panel(source, fx: float, fy: float, cacheable: bool = True, is_ledger: bool = False,
                          body_panel: bool = False) -> tuple[Image.Image, Image.Image]:
    """Pre-trim outer edge margin (skipped on flat `.png` Yen Ledger Cards) and scale panel to 1.14x full-bleed 9:16.
    Applies the `+54px` top-banner headroom shift ONCE here before sub-pixel camera motion so motion stays 100% jitter-free."""
    is_pil = isinstance(source, Image.Image)
    key = (("pil", id(source), source.size) if is_pil else ("path", str(source)), round(fx, 3), round(fy, 3), is_ledger, body_panel)
    if cacheable and key in _PANEL_CACHE:
        _, cached_color, cached_bw = _PANEL_CACHE[key]
        return cached_color, cached_bw

    tw, th = (W, H) if is_ledger else (int(W * 1.14), int(H * 1.14))
    raw = source.convert("RGB") if is_pil else Image.open(source).convert("RGB")
    rw, rh = raw.size
    mx, my = (0, 0) if is_ledger else (round(rw * 0.025), round(rh * 0.025))
    src = raw if is_ledger else raw.crop((mx, my, rw - mx, rh - my))
    sw, sh = src.size
    scale = max(tw / max(1, sw), th / max(1, sh))
    nw, nh = max(tw, round(sw * scale)), max(th, round(sh * scale))
    scaled = src.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx)))
    oy = int(round((nh - th) * clamp(fy)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    if body_panel and not is_ledger:
        shift_y = round(54 * (th / H))
        top_strip = ImageOps.flip(cropped.crop((0, 0, tw, shift_y + 18))).filter(ImageFilter.GaussianBlur(14))
        top_strip = ImageEnhance.Brightness(top_strip).enhance(0.45)
        shifted = Image.new("RGB", (tw, th))
        shifted.paste(top_strip.crop((0, 0, tw, shift_y)), (0, 0))
        shifted.paste(cropped.crop((0, 0, tw, th - shift_y)), (0, shift_y))
        cropped = shifted
    color_img = ImageEnhance.Contrast(cropped).enhance(1.05)
    gray = ImageOps.grayscale(cropped)
    bw_img = ImageEnhance.Contrast(gray).enhance(1.26).convert("RGB")
    if cacheable:
        if len(_PANEL_CACHE) >= 40:
            _PANEL_CACHE.pop(next(iter(_PANEL_CACHE)))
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
                         bw: bool = False, t_local: float = 0.0, cacheable: bool = True,
                         is_ledger: bool = False, body_panel: bool = False, ph=None) -> Image.Image:
    if is_ledger or _is_ledger_source(source, ph=ph) or not cacheable:
        # Ura Yen Ledger Cards and pre-animated video/depth clips stay at rock-steady 1.000x (zero double-motion or border shimmer)
        color_img, bw_img = _load_oversized_panel(
            source, 0.5, 0.5, cacheable=cacheable, is_ledger=True, body_panel=False
        )
        base_img = bw_img if (bw and not is_ledger and not _is_ledger_source(source, ph=ph)) else color_img
        if _cv2 is not None:
            buf = np.array(base_img, dtype=np.uint8, copy=True)
            buf[_VIG_Y0:_VIG_Y1] = _VIG_BAND_LUT[_VIG_BAND_ROWS, buf[_VIG_Y0:_VIG_Y1]]
            grained = _cv2.subtract(_cv2.add(buf, _GRAIN_POS_RGB), _GRAIN_NEG_RGB)
        else:
            arr = np.asarray(base_img, dtype=np.float32) * _LOWER_VIGNETTE
            grained = np.clip(np.round(arr).astype(np.int16) + _GRAIN, 0, 255).astype(np.uint8)
        return Image.fromarray(grained, mode="RGB")

    color_img, bw_img = _load_oversized_panel(source, fx, fy, cacheable=cacheable, is_ledger=False, body_panel=body_panel)
    src = bw_img if bw else color_img
    sw, sh = src.size  # 1231 x 2188 (1.14x oversized; fx/fy already applied in _load_oversized_panel)
    ez = ease(u)

    # Pure C1-continuous convex box interpolation between pre-clamped start & end viewports:
    # guarantees zero mid-shot clamp-wall kinks and zero keyframe velocity discontinuities!
    if bw:
        z_a, z_b = 1.015, 1.075
        ax, ay, bx, by = 0.50, 0.505, 0.50, 0.485
    elif move in ("push", "punch"):
        z_a, z_b = 1.012, (1.075 if move == "punch" else 1.065)
        ax, ay, bx, by = 0.50, 0.505, 0.50, 0.485
    elif move == "pull":
        z_a, z_b = 1.070, 1.012
        ax, ay, bx, by = 0.50, 0.485, 0.50, 0.505
    elif move == "pan_down":
        z_a, z_b = 1.060, 1.060
        ax, ay, bx, by = 0.50, 0.478, 0.50, 0.522
    elif move == "pan_up":
        z_a, z_b = 1.060, 1.060
        ax, ay, bx, by = 0.50, 0.522, 0.50, 0.478
    elif move == "pan_right":
        z_a, z_b = 1.060, 1.060
        ax, ay, bx, by = 0.478, 0.50, 0.522, 0.50
    elif move == "hold":
        z_a, z_b = 1.012, 1.032
        ax, ay, bx, by = 0.50, 0.50, 0.50, 0.494
    else:  # pan_left
        z_a, z_b = 1.060, 1.060
        ax, ay, bx, by = 0.522, 0.50, 0.478, 0.50

    cw_a, ch_a = sw / z_a, sh / z_a
    cw_b, ch_b = sw / z_b, sh / z_b
    x0_a = clamp(sw * ax - cw_a * 0.5, 0.0, max(0.0, sw - cw_a))
    y0_a = clamp(sh * ay - ch_a * 0.5, 0.0, max(0.0, sh - ch_a))
    x0_b = clamp(sw * bx - cw_b * 0.5, 0.0, max(0.0, sw - cw_b))
    y0_b = clamp(sh * by - ch_b * 0.5, 0.0, max(0.0, sh - ch_b))

    cw = lerp(cw_a, cw_b, ez)
    ch = lerp(ch_a, ch_b, ez)
    x0 = lerp(x0_a, x0_b, ez)
    y0 = lerp(y0_a, y0_b, ez)

    if _cv2 is not None:
        # True C++ floating-point affine sub-pixel resampling (eliminates 1px keyframe stepping completely)
        src_arr = np.asarray(src, dtype=np.uint8)
        sx = cw / float(W)
        sy = ch / float(H)
        mat = np.array([[sx, 0.0, x0], [0.0, sy, y0]], dtype=np.float32)
        buf = _cv2.warpAffine(
            src_arr, mat, (W, H),
            flags=_cv2.INTER_CUBIC | _cv2.WARP_INVERSE_MAP,
            borderMode=_cv2.BORDER_REPLICATE,
        )
        buf[_VIG_Y0:_VIG_Y1] = _VIG_BAND_LUT[_VIG_BAND_ROWS, buf[_VIG_Y0:_VIG_Y1]]
        grained = _cv2.subtract(_cv2.add(buf, _GRAIN_POS_RGB), _GRAIN_NEG_RGB)
        return Image.fromarray(grained, mode="RGB")

    patch = src.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    arr = np.asarray(patch, dtype=np.float32) * _LOWER_VIGNETTE
    grained = np.clip(np.round(arr).astype(np.int16) + _GRAIN, 0, 255).astype(np.uint8)
    return Image.fromarray(grained, mode="RGB")


@lru_cache(maxsize=96)
def _cached_ura_subtitle_card(rows: tuple[str, ...], mode: str) -> Image.Image:
    """Pre-render centered (cx=540) Heavy Gothic (`MPLUS1p-Black`) 1-2 row phrase card (`x < 916, y < 1470`):
    - Floating clean bold Gothic with thick black stroke on normal/red/bw_red lines (no muddy chest-covering box!)
    - Crisp gold/crimson callout frame reserved strictly for `gold_box` / `red_box` money-math highlights."""
    is_gold = mode in ("gold_box", "gold")
    is_red_box = mode == "red_box"
    is_red = mode in ("red", "bw_red")

    max_chars = max((len(r) for r in rows), default=1)
    base_sz = 64 if (len(rows) == 1 and max_chars <= 11) else (60 if max_chars <= 12 else (56 if max_chars <= 14 else 52))

    sprites: list[Image.Image] = []
    for idx, r in enumerate(rows):
        if is_gold:
            col = "#FFD83B" if idx == 0 or MONEY_NUM_RE.search(r) else "#FFFDF2"
        elif is_red:
            col = "#FF3B3B"
        elif is_red_box:
            col = "#FFD83B" if MONEY_NUM_RE.search(r) else "#FFFFFF"
        else:
            col = "#FFD83B" if MONEY_NUM_RE.search(r) else "#FFFFFF"
        sprites.append(_fit_line_sprite(r, base_sz, 38, 712, col, 9.2))

    row_step = [int(s.height * 0.77) for s in sprites]
    text_h = sum(row_step)
    pad_y = 16
    pill_h = max(88, text_h + pad_y * 2)
    max_sw = max((s.width for s in sprites), default=320)
    pill_w = int(clamp(max_sw + 36, 340, 744))  # HOOK_CX=540 -> x in [168..912] (< 920 right button rail!)

    band_h = pill_h + 24
    card = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    px = int(round(HOOK_CX - pill_w * 0.5))
    py = 10

    db = ImageDraw.Draw(card, "RGBA")
    if is_gold:
        db.rounded_rectangle(
            (px, py, px + pill_w, py + pill_h),
            radius=18,
            fill=(8, 10, 18, 224),
            outline=(255, 212, 68, 208),
            width=3,
        )
    elif is_red_box:
        db.rounded_rectangle(
            (px, py, px + pill_w, py + pill_h),
            radius=18,
            fill=(56, 6, 15, 228),
            outline=(236, 72, 88, 212),
            width=3,
        )

    cy = max(0, py + pad_y - 6)
    for sp, step in zip(sprites, row_step):
        tx = max(0, min(W - sp.width, int(round(HOOK_CX - sp.width * 0.5))))
        card.alpha_composite(sp, (tx, cy))
        cy += step
    return card


def _paint_ura_subtitle(frame_rgb: Image.Image, rows: tuple[str, ...], mode: str, reveal_share: float) -> Image.Image:
    """Composite lower-third Heavy Gothic subtitle card at rock-steady 1.000x coordinates (zero scale-pop jitter, y <= 1468)."""
    if not rows or reveal_share <= 0.001:
        return frame_rgb

    card = _cached_ura_subtitle_card(rows, mode)
    band_h = card.height
    # Clamp bottom strictly <= y = 1468 so subtitles never touch TikTok's y = 1480 bottom caption zone
    y_top = max(0, min(min(H - band_h, 1468 - band_h), int(round(SUB_CY - band_h * 0.5))))

    sub_patch = Image.alpha_composite(frame_rgb.crop((0, y_top, W, y_top + band_h)).convert("RGBA"), card)
    out = frame_rgb.copy()
    out.paste(sub_patch.convert("RGB"), (0, y_top))
    return out


def _build_ura_timeline(beats, release, photos, intervals, captions):
    """Map every picture and caption chunk across the story to its visual panel, camera move, and subtitle mode."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or [None] * len(beats)

    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    total_lines = sum(len(b.lines) for b in beats)
    first_line_chunks = len(R.caption_chunks(beats[0].lines[0])) if beats and beats[0].lines else 1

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

    if captions and first_line_chunks <= len(captions):
        hook_end = captions[first_line_chunks - 1].end
    elif line_intervals_by_beat and line_intervals_by_beat[0]:
        hook_end = line_intervals_by_beat[0][0][1]
    else:
        hook_end = min(4.0, intervals[0][1] if intervals else 3.8)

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
        m_pics = len(b_photos)
        n_lines = len(bt)
        # Allocate photos across spoken lines without duplicate timestamps (prevents 0.15s / 4-frame strobe flashes
        # whenever a scene has more panels than spoken lines, e.g. 22 panels across 15 lines).
        slot_starts: list[tuple[float, int]] = []
        if n_lines > 0 and m_pics >= n_lines:
            if b_idx == 0 and n_lines >= 2 and m_pics > n_lines:
                # Keep Shot 0 whole across Line 0 (the 0.00s..hook_end Hook Poster), distribute remaining panels across Lines 1..N-1
                per_line = [1] + [1] * (n_lines - 1)
                extra_left = m_pics - n_lines
                rem_durs = [max(0.1, bt[i][1] - bt[i][0]) for i in range(1, n_lines)]
                while extra_left > 0:
                    best_rel = max(range(len(rem_durs)), key=lambda idx: rem_durs[idx] / per_line[1 + idx])
                    per_line[1 + best_rel] += 1
                    extra_left -= 1
            else:
                per_line = [1] * n_lines
                extra_left = m_pics - n_lines
                line_durs = [max(0.1, bt[i][1] - bt[i][0]) for i in range(n_lines)]
                while extra_left > 0:
                    best_l = max(range(n_lines), key=lambda idx: line_durs[idx] / per_line[idx])
                    per_line[best_l] += 1
                    extra_left -= 1
            for l_i, k_sub in enumerate(per_line):
                l_st = s_start if l_i == 0 else bt[l_i][0]
                l_en = s_end if l_i == n_lines - 1 else bt[l_i + 1][0]
                span_l = max(0.2, l_en - l_st)
                for sub_i in range(k_sub):
                    slot_starts.append((l_st + span_l * sub_i / k_sub, l_i))
        else:
            span_s = max(0.2, s_end - s_start)
            for p_i in range(m_pics):
                l_i = (p_i * n_lines // m_pics) if n_lines else 0
                slot_starts.append((s_start + span_s * p_i / max(1, m_pics), l_i))

        for p_i, ph in enumerate(b_photos):
            auto_st, auto_ln = slot_starts[p_i]
            if getattr(ph, "line", -1) >= 0 and ph.line < n_lines:
                cand_st = s_start if p_i == 0 else bt[ph.line][0]
                prev_st = shots[-1]["start"] if (p_i > 0 and shots) else -99.0
                if cand_st >= prev_st + 1.2:
                    st, ln_idx = cand_st, ph.line
                else:
                    st, ln_idx = auto_st, ph.line
            else:
                st, ln_idx = auto_st, auto_ln
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.45)
            src_img = ph.path if getattr(ph, "path", None) else (ph.image if hasattr(ph, "image") else ph)
            mv = _norm_move(getattr(ph, "move", ""), move_cursor)
            ln_mode = bt[ln_idx][2] if (0 <= ln_idx < len(bt)) else "normal"
            shot_bw = (len(shots) > 0) and (ln_mode == "bw_red") and (not _is_ledger_source(src_img, ph=ph))
            shots.append({
                "start": st,
                "end": s_end,
                "path": src_img,
                "photo": ph,
                "beat_idx": b_idx,
                "line_idx": ln_idx,
                "bw": shot_bw,
                "fx": float(fx),
                "fy": float(fy),
                "move": mv,
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.50, shots[i + 1]["start"])
        if shots[i + 1]["start"] < shots[i]["end"]:
            shots[i + 1]["start"] = shots[i]["end"]
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots, line_modes_by_cap, hook_end


def encode_ura(beats, release, photos, demo, intervals, captions, wav, out):
    from .clips import close_all as close_clips
    from .render import audio_cmd

    shots, line_modes_by_cap, hook_end = _build_ura_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("ura frame requires at least 1 illustration panel")

    lead_rows, box_rows, tag_text = _extract_hook_poster(beats, release)
    top_lead, top_box = _extract_top_banner(beats, release, lead_rows, box_rows)

    # Save cover.jpg from Shot 0 with complete 2-Tier Yellow + Deep Crimson Hook Poster (zero truncated sentences)
    sh0 = shots[0]
    sh0_dur = max(0.2, sh0["end"] - sh0["start"])
    cov_src, cov_cache = _resolve_shot_image(sh0, 0.30 * sh0_dur, sh0_dur)
    cov_bg = _render_panel_motion(cov_src, sh0["fx"], sh0["fy"], sh0["move"], 0.30, bw=False, cacheable=cov_cache)
    cov_bg = _apply_gold_particles(cov_bg, 0.8)
    cover = _paint_ura_hook_poster(cov_bg, lead_rows, box_rows, tag_text, pop_u=1.0)
    cover.save(out / "cover.jpg", quality=93)

    duration = intervals[-1][1]
    cmd = audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    shot_idx = 0
    frame_index = 0
    fade = 0.12  # calm 4-frame broadcast crossfade (zero radial zoom-blur flash on cuts)

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            total_frames = math.ceil(duration * FPS)
            while frame_index < total_frames:
                moment = frame_index / FPS
                while shot_idx + 1 < len(shots) and moment >= shots[shot_idx]["end"]:
                    shot_idx += 1
                while cue + 1 < len(captions) and moment >= captions[cue].end:
                    cue += 1

                in_hook = moment <= hook_end
                cap_txt, share, mode = "", 0.0, "normal"
                if captions and not in_hook:
                    if cue and moment < captions[cue].start:
                        shown = cue - 1
                        gap = captions[cue].start - captions[shown].end
                        # Hold previous line seamlessly across short line_pause (<= 0.30s) so subtitles NEVER blink off for 1-2 frames!
                        hold_lim = gap if gap <= 0.30 else 0.12
                        if moment - captions[shown].end <= hold_lim and captions[shown].end > hook_end + 0.02:
                            cap_txt = captions[shown].text
                            share = 1.0
                            mode = line_modes_by_cap.get(shown, "normal")
                    else:
                        cap = captions[cue]
                        mode = line_modes_by_cap.get(cue, "normal")
                        if moment >= cap.start - 0.02:
                            cap_txt = cap.text
                            share = 1.0

                sh = shots[shot_idx]
                is_bw = (not in_hook) and bool(sh.get("bw", False))
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                src_cur, cur_cache = _resolve_shot_image(sh, t_loc, s_dur)
                frame = _render_panel_motion(src_cur, sh["fx"], sh["fy"], sh["move"],
                                             clamp(t_loc / s_dur), bw=is_bw, t_local=t_loc,
                                             cacheable=cur_cache, body_panel=(not in_hook), ph=sh.get("photo"))
                if shot_idx > 0 and t_loc < fade:
                    psh = shots[shot_idx - 1]
                    pdur = max(0.2, psh["end"] - psh["start"])
                    pt_loc = max(0.0, moment - psh["start"])
                    psrc, p_cache = _resolve_shot_image(psh, pt_loc, pdur)
                    p_in_hook = (psh["start"] < hook_end * 0.5) and (shot_idx == 1)
                    pframe = _render_panel_motion(psrc, psh["fx"], psh["fy"], psh["move"],
                                                  clamp(pt_loc / pdur), bw=(not p_in_hook) and bool(psh.get("bw", False)),
                                                  cacheable=p_cache, body_panel=(not p_in_hook), ph=psh.get("photo"))
                    frame = Image.blend(pframe, frame, ease(t_loc / fade))

                if not is_bw:
                    frame = _apply_gold_particles(frame, moment)

                if in_hook:
                    frame = _paint_ura_hook_poster(frame, lead_rows, box_rows, tag_text, pop_u=clamp(moment / 0.14))
                else:
                    frame = _paint_ura_top_banner(frame, top_lead, top_box)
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
    shots, _, _ = _build_ura_timeline(beats, release, photos, fake_intervals, [])
    lead_rows, box_rows, tag_text = _extract_hook_poster(beats, release)
    top_lead, top_box = _extract_top_banner(beats, release, lead_rows, box_rows)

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
        is_bw = (idx > 0) and (mode == "bw_red")
        bg = _render_panel_motion(src_cur, sh["fx"], sh["fy"], sh["move"], 0.5,
                                  bw=is_bw, t_local=0.5, cacheable=cur_cache, body_panel=(idx > 0), ph=sh.get("photo"))
        if not is_bw:
            bg = _apply_gold_particles(bg, idx * 1.1 + 0.6)
        if idx == 0:
            frame = _paint_ura_hook_poster(bg, lead_rows, box_rows, tag_text, pop_u=1.0)
        else:
            bg_ban = _paint_ura_top_banner(bg, top_lead, top_box)
            frame = _paint_ura_subtitle(bg_ban, _wrap_ura_rows(txt), mode, 1.0)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text(
        "# Dark Money Cinema v2.0 (khung ura — Kênh 5: クロメン｜裏マネー学)\n",
        encoding="utf-8",
    )
