"""Channel 10 ("misuteri"): Dark Historical-Mystery, Forbidden Relics & Taboo Lands 9:16 Cinema Renderer.

Modeled 1:1 on `@yofukashi_misuteri` (`夜更かしミステリー`, 94.7K–2.5M views):
1. 100% Full-Bleed `9:16` (`1080x1920`) Dark Historical-Mystery Living Cinema:
   - Subtle dark atmospheric color grading (deep rich shadows, radial mist/corner vignette, 35mm film grain)
   - Bold 3x subpixel-smooth float32 `cv2.warpAffine(..., flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)` camera motion
     (`+28% .. +34%` dramatic push-in / pull-back zoom + `11% .. 16%` diagonal/vertical pan, strong immediate frame-0
     velocity, strong-reference cache, ZERO jitter, ZERO cut-boundary blink).
   - Procedural live volumetric counter-drifting eerie mist banks + floating antique-gold & crimson spirit/ember motes
     so dark historical shots play as living 30fps cinema rather than static stills.
2. Signature `@yofukashi_misuteri` Typography (ZERO solid top banner boxes):
   - Scene 0 / Key Term Reveal Overlay (`中央大見出し` with Furigana Ruby `ルビ`):
     Dramatic blood-crimson bold Mincho (`ShipporiMinchoB1-ExtraBold`, `#E11D24`) + crisp ivory-white Mincho (`#F8FAFC`)
     centered at `cx = 540` (`y ~ 760..910`), thick black outer stroke (`12–14px`) + soft dark radial shadow glow,
     and crisp white Furigana (`ルビ`) with black stroke positioned cleanly above difficult Kanji compounds,
     auto-fading cleanly after Scene 1 or updating only on major artifact/keyword reveal scenes.
   - Narration Subtitles:
     Crisp `ShipporiMinchoB1-ExtraBold` (`58–62px`, thick black stroke `12px`, subtle dark drop shadow, ZERO opaque box,
     ZERO `。、`), centered at `cx = 540` (`y ~ 1250..1345`, strictly inside TikTok safe zone `x = 120..920, y < 1460`),
     100% instant solid opacity (ZERO alpha-0 fade blink, ZERO vertical bounce), highlighting years/numbers in antique
     gold `#FFCF56` and forbidden/mystery keywords in crimson `#F04438`, wrapped cleanly via `jp_wrap`.
"""
from __future__ import annotations

from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from .jp_wrap import split_balanced_rows
from .skia_text import (
    measure_text,
    render_japanese_line_rgba,
    render_multicolor_line_rgba,
)

try:
    import cv2 as _cv2
except Exception:
    _cv2 = None

W, H, FPS = 1080, 1920, 30
SAFE_LEFT = 140
SAFE_CX = 540
SAFE_RIGHT = 916
SAFE_MAX_W = 732  # centered at cx=540 -> x in [174 - pad, 906 + pad], strictly inside 120..920!

ROOT = Path(__file__).resolve().parent.parent
MINCHO_FONT = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
FALLBACK_SERIF_LINUX = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FALLBACK_SANS_LINUX = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FALLBACK_SERIF_WIN = "C:/Windows/Fonts/yuminb.ttf"
FALLBACK_SANS_WIN = "C:/Windows/Fonts/YuGothB.ttc"

CRIMSON_HEAD = "#FF1E27"
IVORY_WHITE = "#F8FAFC"
GOLD_NUM = "#FFCF56"
CRIMSON_KW = "#F04438"
STROKE_BLACK = "#050608"

MISUTERI_GOLD_RE = re.compile(
    r"(?:明治|大正|昭和|平成|令和|紀元前)[0-9０-９一二三四五六七八九十百元]+年(?:代)?"
    r"|(?:約|およそ|全長|高さ|深さ|直径|樹齢|築)?[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:万|億|千|百)?"
    r"(?:メートル|キロメートル|キロ|平方キロ|km²|km|m|cm|センチ|ミリ|年|年間|世紀|時代|代|歳|人|体|基|本|選|つ|倍|割|%|％|トン|t)"
)
MISUTERI_DEFAULT_CRIMSON_TERMS = (
    "禁足地", "仁徳天皇陵", "天の逆鉾", "黄金の甲冑", "完全封鎖", "立入禁止", "立ち入りを禁じる",
    "空白の4世紀", "空白の四世紀", "空白の150年", "オーパーツ", "宮内庁", "封印", "消された", "極秘",
)
PURE_NUMERIC_KW_RE = re.compile(
    r"^(?:明治|大正|昭和|平成|令和|全長|約)?[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:万|億|千|百)?"
    r"(?:メートル|キロ|平方キロ|km²|km|m|cm|年|年間|人|倍|%|％|トン|選)$"
)

MOVES_CYCLE = ("push", "pull", "pan_right", "pan_left", "rise", "fall")
MOVE_ALIASES = {
    "push": "push", "push-in": "push", "close-up": "push", "punch": "push", "punch-in": "push",
    "pull": "pull", "pull-back": "pull", "reveal": "pull",
    "pan_right": "pan_right", "pan-right": "pan_right",
    "pan_left": "pan_left", "pan-left": "pan_left",
    "rise": "rise", "pan-up": "rise",
    "fall": "fall", "pan-down": "fall",
    "hold": "push",
}

_MISUTERI_GRAIN = np.clip(
    np.round(np.random.default_rng(20261230).normal(0.0, 1.45, (H, W, 1))), -4, 4
).astype(np.int16)

# Strong-reference cache: key -> (raw_im_ref, oversized_uint8_rgb_ndarray)
_OVERSIZED_CACHE: dict[tuple, tuple[Image.Image, np.ndarray]] = {}

# Precomputed deterministic spirit/ember particles: (x0, y0, vy, amp_x, freq, phase, radius, kind, peak_alpha)
_EMBER_RNG = np.random.default_rng(20261011)
_MISUTERI_PARTICLES: tuple[tuple[float, float, float, float, float, float, int, str, float], ...] = tuple(
    (
        float(_EMBER_RNG.uniform(75.0, 1005.0)),
        float(_EMBER_RNG.uniform(140.0, 1820.0)),
        float(_EMBER_RNG.uniform(48.0, 96.0)),
        float(_EMBER_RNG.uniform(22.0, 48.0)),
        float(_EMBER_RNG.uniform(0.75, 1.55)),
        float(_EMBER_RNG.uniform(0.0, math.tau)),
        int(_EMBER_RNG.choice((4, 5, 6, 7, 9))),
        "crimson" if i % 3 == 0 else "gold",
        float(_EMBER_RNG.uniform(0.24, 0.48)),
    )
    for i in range(22)
)


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def _motion_curve(u: float) -> float:
    """Immediate strong-launch C1 camera curve (de/du = 1.35 at u=0, smooth settle, zero sluggish start)."""
    t = clamp(u)
    return 0.68 * t + 0.32 * (1.0 - ((1.0 - t) ** 2.1))


@lru_cache(maxsize=1)
def _mincho_font_path() -> str:
    for cand in (MINCHO_FONT, Path(FALLBACK_SERIF_LINUX), Path(FALLBACK_SERIF_WIN),
                 Path(FALLBACK_SANS_LINUX), Path(FALLBACK_SANS_WIN)):
        if cand.is_file():
            return str(cand)
    return ""


@lru_cache(maxsize=1)
def _vignette_and_shade_arrays() -> tuple[np.ndarray, np.ndarray]:
    """Precomputed float32 dark-cinema corner vignette multiplier & lower subtitle readability veil."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.56)
    ny = (yy - H * 0.46) / (H * 0.58)
    r2 = nx * nx + ny * ny
    vig = np.clip(1.0 - 0.19 * np.clip(r2 - 0.36, 0.0, 1.5), 0.72, 1.0)[..., None].astype(np.float32)

    # Smooth C1 lower veil (y = 1080..1920) so crisp Mincho subtitles read effortlessly without muddying dark scenes
    foot_t = np.clip((yy - 1080.0) / 800.0, 0.0, 1.0)
    foot_e = foot_t * foot_t * (3.0 - 2.0 * foot_t)
    top_t = np.clip(1.0 - yy / 220.0, 0.0, 1.0)
    veil = np.clip(1.0 - 0.42 * foot_e - 0.12 * (top_t ** 1.5), 0.46, 1.0)[..., None].astype(np.float32)
    return vig, veil


@lru_cache(maxsize=1)
def _mist_banks_lowres() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate 2 seamlessly periodic organic wispy fog banks (`270x480` float32) + vertical mist envelope."""
    mw, mh = 270, 480
    yy, xx = np.mgrid[0:mh, 0:mw].astype(np.float32)
    ux = (xx / float(mw)) * math.tau
    uy = (yy / float(mh)) * math.tau

    rng = np.random.default_rng(20261010)
    bank_a = np.zeros((mh, mw), dtype=np.float32)
    bank_b = np.zeros((mh, mw), dtype=np.float32)
    for kx, ky, amp in ((1, 1, 0.42), (2, 1, 0.30), (3, 2, 0.22), (1, 3, 0.18), (4, 2, 0.12), (2, 4, 0.10)):
        ph1, ph2 = float(rng.uniform(0, math.tau)), float(rng.uniform(0, math.tau))
        ph3, ph4 = float(rng.uniform(0, math.tau)), float(rng.uniform(0, math.tau))
        bank_a += amp * np.sin(kx * ux + ky * uy + ph1) * np.cos(kx * ux * 0.5 - ky * uy + ph2)
        bank_b += amp * np.cos(kx * ux - ky * uy + ph3) * np.sin(kx * ux + ky * uy * 0.5 + ph4)

    def _shape(b: np.ndarray) -> np.ndarray:
        lo, hi = float(b.min()), float(b.max())
        n = (b - lo) / max(1e-5, hi - lo)
        # Carve clear dark air pockets between billowing fog tendrils
        return (np.clip((n - 0.34) / 0.66, 0.0, 1.0) ** 1.45).astype(np.float32)

    # Vertical envelope: eerie low/mid rolling mist (strongest across y = 380..1760)
    yn = yy[:, 0] / float(mh)
    env_1d = np.clip(np.sin(np.clip((yn - 0.12) / 0.84, 0.0, 1.0) * math.pi), 0.0, 1.0) ** 1.15
    env_2d = env_1d[:, None].astype(np.float32)
    return _shape(bank_a), _shape(bank_b), env_2d


def _subpixel_roll_2d(arr: np.ndarray, dx: float, dy: float) -> np.ndarray:
    """Sub-pixel bilinear periodic scroll of a 2D float32 mist bank (0.00px stepping jitter)."""
    h, w = arr.shape
    sx = dx % w
    sy = dy % h
    ix, iy = int(math.floor(sx)), int(math.floor(sy))
    fx, fy = float(sx - ix), float(sy - iy)
    r00 = np.roll(np.roll(arr, iy, axis=0), ix, axis=1)
    r01 = np.roll(r00, 1, axis=1)
    r10 = np.roll(r00, 1, axis=0)
    r11 = np.roll(r10, 1, axis=1)
    top = r00 * (1.0 - fx) + r01 * fx
    bot = r10 * (1.0 - fx) + r11 * fx
    return top * (1.0 - fy) + bot * fy


@lru_cache(maxsize=24)
def _particle_sprite(radius: int, kind: str) -> Image.Image:
    sz = radius * 6 + 6
    c = sz * 0.5
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    d2 = ((xx - c) ** 2 + (yy - c) ** 2) / max(1.0, float(radius * radius))
    core = np.exp(-0.5 * d2 * 2.1)
    halo = 0.48 * np.exp(-0.5 * d2 * 0.36)
    alpha = np.clip((core + halo) * 255.0, 0.0, 255.0).astype(np.uint8)
    rgba = np.zeros((sz, sz, 4), dtype=np.uint8)
    if kind == "crimson":
        rgba[..., 0] = 255
        rgba[..., 1] = np.clip(82.0 + 115.0 * core, 0, 255).astype(np.uint8)
        rgba[..., 2] = np.clip(64.0 + 95.0 * core, 0, 255).astype(np.uint8)
    else:  # antique gold spirit mote
        rgba[..., 0] = 255
        rgba[..., 1] = np.clip(206.0 + 44.0 * core, 0, 255).astype(np.uint8)
        rgba[..., 2] = np.clip(118.0 + 105.0 * core, 0, 255).astype(np.uint8)
    rgba[..., 3] = alpha
    return Image.fromarray(rgba, "RGBA")


def _apply_live_mist_and_embers(comp_u8: np.ndarray, moment: float, shot_idx: int) -> Image.Image:
    """Composite volumetric counter-drifting eerie mist + rising spirit/ember particles onto `1080x1920` RGB."""
    bank_a, bank_b, env_2d = _mist_banks_lowres()
    # Low-res bank is 1/4 screen size (270x480 -> 1080x1920), so 16.5 lowres px/s = 66 full-res px/s!
    dir_sign = 1.0 if (shot_idx % 2 == 0) else -1.0
    m1 = _subpixel_roll_2d(bank_a, dx=moment * 16.5 * dir_sign + shot_idx * 47.0, dy=-moment * 3.4)
    m2 = _subpixel_roll_2d(bank_b, dx=-moment * 11.8 * dir_sign + shot_idx * 83.0, dy=-moment * 5.1)
    pulse = 0.90 + 0.10 * math.sin(moment * 1.25 + shot_idx)
    mist_low = np.clip((0.62 * m1 + 0.52 * m2) * env_2d * pulse, 0.0, 1.0).astype(np.float32)

    if _cv2 is not None:
        mist_full = _cv2.resize(mist_low, (W, H), interpolation=_cv2.INTER_LINEAR)[..., None]
    else:
        mist_full = np.asarray(
            Image.fromarray(np.clip(mist_low * 255.0, 0, 255).astype(np.uint8), "L").resize((W, H), Image.Resampling.BILINEAR),
            dtype=np.float32,
        )[..., None] / 255.0

    # Moonlit slate-silver eerie fog screen blend (peak ~21% opacity in fog tendrils)
    fog_alpha = mist_full * 0.21
    fog_color = np.array([184.0, 204.0, 226.0], dtype=np.float32)
    blended = comp_u8.astype(np.float32) * (1.0 - fog_alpha) + fog_color * fog_alpha
    frame_rgba = Image.fromarray(np.clip(np.round(blended), 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    # Composite rising antique-gold & crimson spirit/ember motes
    p_lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    span_y = 1740.0
    for idx_p, (x0, y0, vy, amp_x, freq, ph, rad, kind, peak_a) in enumerate(_MISUTERI_PARTICLES):
        y = 90.0 + ((y0 - 90.0 - vy * moment + shot_idx * 137.0) % span_y)
        x = x0 + math.sin(moment * freq + ph + idx_p * 0.4) * amp_x
        twinkle = 0.72 + 0.28 * math.sin(moment * (freq * 1.9) + ph)
        edge_fade = min(clamp((y - 90.0) / 140.0), clamp((1830.0 - y) / 140.0))
        eff_a = peak_a * twinkle * edge_fade
        if eff_a <= 0.02:
            continue
        sp = _particle_sprite(rad, kind)
        sp_arr = np.array(sp, dtype=np.uint8, copy=True)
        sp_arr[..., 3] = (sp_arr[..., 3].astype(np.float32) * eff_a).astype(np.uint8)
        mote = Image.fromarray(sp_arr, "RGBA")
        dx = max(0, min(W - mote.width, int(round(x - mote.width * 0.5))))
        dy = max(0, min(H - mote.height, int(round(y - mote.height * 0.5))))
        p_lay.alpha_composite(mote, (dx, dy))

    frame_rgba.alpha_composite(p_lay)
    return frame_rgba.convert("RGB")


def _grade_dark_mystery(img: Image.Image) -> Image.Image:
    """Cinema v5.1 `@yofukashi_misuteri` crisp atmospheric color grading (preserves aerial & night detail on mobile)."""
    rgb = img.convert("RGB")
    arr = np.asarray(rgb, dtype=np.float32)
    norm = arr / 255.0
    curved = np.clip(norm * (0.97 + 0.06 * norm) - 0.005, 0.0, 1.0)
    out = curved * 255.0
    luma = 0.299 * out[..., 0] + 0.587 * out[..., 1] + 0.114 * out[..., 2]
    shadow_w = np.clip(1.0 - luma / 145.0, 0.0, 1.0)
    out[..., 0] = np.clip(out[..., 0] - 2.5 * shadow_w, 0.0, 255.0)
    out[..., 1] = np.clip(out[..., 1] - 1.0 * shadow_w, 0.0, 255.0)
    out[..., 2] = np.clip(out[..., 2] + 3.5 * shadow_w, 0.0, 255.0)

    ih, iw = out.shape[:2]
    if (ih, iw) == (H, W):
        g = _MISUTERI_GRAIN.astype(np.float32)
    else:
        g = np.resize(_MISUTERI_GRAIN, (ih, iw, 1)).astype(np.float32)
    out = np.clip(np.round(out + g), 0, 255).astype(np.uint8)
    return ImageEnhance.Contrast(Image.fromarray(out, "RGB")).enhance(1.04)


def _get_oversized_graded(raw_im: Image.Image, fx_x: float = 0.5, fx_y: float = 0.48,
                          cacheable: bool = True) -> np.ndarray:
    """Grade once & LANCZOS-scale once to 1.42x (`1534x2726`) for bold `+28..34%` zoom + diagonal pan headroom."""
    tw, th = int(round(W * 1.42)), int(round(H * 1.42))
    key = (id(raw_im), raw_im.size, tw, th, round(fx_x, 3), round(fx_y, 3))
    if cacheable and key in _OVERSIZED_CACHE:
        cached_src, cached_arr = _OVERSIZED_CACHE[key]
        if cached_src is raw_im:
            return cached_arr

    graded = _grade_dark_mystery(raw_im)
    iw, ih = graded.size
    sc = max(tw / max(1, iw), th / max(1, ih))
    nw, nh = max(tw, round(iw * sc)), max(th, round(ih * sc))
    scaled = graded.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx_x)))
    oy = int(round((nh - th) * clamp(fx_y)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    arr = np.ascontiguousarray(np.asarray(cropped, dtype=np.uint8))

    if cacheable:
        if len(_OVERSIZED_CACHE) >= 32:
            _OVERSIZED_CACHE.pop(next(iter(_OVERSIZED_CACHE)))
        _OVERSIZED_CACHE[key] = (raw_im, arr)
    return arr


def _render_shot_at(photo, u: float, shot_idx: int, moment: float | None = None) -> Image.Image:
    """Render 100% full-bleed `1080x1920` dark-cinema frame with bold `+28..34%` single-pass float32 `cv2.warpAffine`
    camera motion + live drifting eerie mist & floating spirit/ember motes."""
    if photo is None:
        return Image.new("RGB", (W, H), (8, 10, 15))

    is_live = False
    if getattr(photo, "clip", None) is not None:
        raw_im = photo.clip.at(u * max(1.5, getattr(photo.clip, "length", lambda: 3.5)()))
        is_live = True
    elif getattr(photo, "footage", None) is not None:
        raw_im = photo.footage.at(u * 3.6, 3.6)
        is_live = True
    else:
        raw_im = photo.image

    fx_x, fx_y = getattr(photo, "focus", (0.5, 0.48))
    over_arr = _get_oversized_graded(raw_im, fx_x, fx_y, cacheable=not is_live)
    sh_h, sw_w = over_arr.shape[:2]
    sw, sh = float(sw_w), float(sh_h)

    mv_raw = (getattr(photo, "move", "") or "").strip().lower()
    mv = MOVE_ALIASES.get(mv_raw) or MOVES_CYCLE[shot_idx % len(MOVES_CYCLE)]

    # Strong immediate-velocity motion curve (`+28% .. +34%` zoom + `11% .. 16%` diagonal/vertical pan)
    ez = _motion_curve(u)
    if mv == "pull":
        # Dramatic 33.5% high-altitude pull-back reveal + 12% vertical/diagonal glide
        z_a, z_b = 1.335, 1.000
        ax, ay, bx, by = 0.522, 0.432, 0.490, 0.548
    elif mv == "pan_right":
        # Bold +29% zoom combined with 16% diagonal left-to-right sweep
        z_a, z_b = 1.045, 1.335
        ax, ay, bx, by = 0.415, 0.548, 0.585, 0.436
    elif mv == "pan_left":
        z_a, z_b = 1.045, 1.335
        ax, ay, bx, by = 0.585, 0.548, 0.415, 0.436
    elif mv == "rise":
        z_a, z_b = 1.035, 1.325
        ax, ay, bx, by = 0.482, 0.582, 0.518, 0.418
    elif mv == "fall":
        z_a, z_b = 1.035, 1.325
        ax, ay, bx, by = 0.518, 0.418, 0.482, 0.582
    else:  # "push" (+31.5% .. +33.0% deep dramatic push-in + 12.5% vertical/diagonal pan!)
        if shot_idx % 2 == 1:
            # Diagonal deep push onto focal relic/chamber (e.g. golden armor & lantern)
            z_a, z_b = 1.000, 1.330
            ax, ay, bx, by = 0.458, 0.442, 0.548, 0.554
        else:
            # Deep overhead/frontal plunge into forbidden sanctuary
            z_a, z_b = 1.000, 1.315
            ax, ay, bx, by = 0.506, 0.558, 0.488, 0.434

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
        sx = cw / float(W)
        sy = ch / float(H)
        tx = x0 + 0.5 * (sx - 1.0)
        ty = y0 + 0.5 * (sy - 1.0)
        mat = np.array([[sx, 0.0, tx], [0.0, sy, ty]], dtype=np.float32)
        warped = _cv2.warpAffine(
            over_arr, mat, (W, H),
            flags=_cv2.INTER_CUBIC | _cv2.WARP_INVERSE_MAP,
            borderMode=_cv2.BORDER_REPLICATE,
        )
    else:
        pil_over = Image.fromarray(over_arr, "RGB")
        warped = np.asarray(
            pil_over.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)),
            dtype=np.uint8,
        )

    vig, veil = _vignette_and_shade_arrays()
    comp_u8 = np.clip(np.round(warped.astype(np.float32) * vig * veil), 0, 255).astype(np.uint8)
    eff_t = float(moment) if moment is not None else (shot_idx * 4.5 + u * 4.2)
    return _apply_live_mist_and_embers(comp_u8, eff_t, shot_idx)


def _normalize_ruby_pairs(title: str, ruby_spec) -> tuple[tuple[str, str], ...]:
    """Normalize `ruby` specification into `((target_kanji_span, furigana), ...)`."""
    if not ruby_spec or not title:
        return ()
    if isinstance(ruby_spec, str) and ruby_spec.strip():
        return ((title, ruby_spec.strip()),)
    if isinstance(ruby_spec, dict):
        return tuple((str(k).strip(), str(v).strip()) for k, v in ruby_spec.items() if str(k).strip() and str(v).strip())
    if isinstance(ruby_spec, (list, tuple)):
        pairs = []
        for item in ruby_spec:
            if isinstance(item, (list, tuple)) and len(item) >= 2:
                k, v = str(item[0]).strip(), str(item[1]).strip()
                if k and v:
                    pairs.append((k, v))
            elif isinstance(item, dict) and item.get("kanji") and item.get("ruby"):
                pairs.append((str(item["kanji"]).strip(), str(item["ruby"]).strip()))
        return tuple(pairs)
    return ()


@lru_cache(maxsize=32)
def _cached_center_reveal_layer(lead: str, title: str, ruby_pairs: tuple[tuple[str, str], ...]) -> Image.Image:
    """Render `@yofukashi_misuteri` `中央大見出し` with blood-crimson `#E11D24` bold Mincho, optional ivory-white
    upper lead, soft dark radial crimson-black aura glow, thick 12–14px black outer stroke, and crisp Furigana `ルビ`."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lead = (lead or "").strip()
    title = (title or "").strip()
    if not lead and not title:
        return layer

    font_path = _mincho_font_path()
    # Cinema v5.1 oversized 0.0s mobile hook typography (122px <= 5c, 106px 6-7c, 88px 8+c)
    t_sz = 122 if len(title) <= 5 else (106 if len(title) <= 7 else 88)
    while t_sz > 48 and title and measure_text(title, font_path, t_sz) > SAFE_MAX_W - 12:
        t_sz -= 2

    l_sz = 54
    while l_sz > 36 and lead and measure_text(lead, font_path, l_sz) > SAFE_MAX_W - 12:
        l_sz -= 2

    title_im = None
    title_pad = 24
    title_sw = 7.0  # 7.0 * 2 = 14px outer round-join black stroke!
    if title:
        title_im = render_japanese_line_rgba(
            title, font_path, t_sz,
            fill=CRIMSON_HEAD, stroke_fill=STROKE_BLACK, stroke_width=title_sw,
            shadow_blur=10.0, shadow_offset=(0, 4), shadow_alpha=210, pad=title_pad,
        )

    lead_im = None
    if lead:
        lead_im = render_japanese_line_rgba(
            lead, font_path, l_sz,
            fill=IVORY_WHITE, stroke_fill=STROKE_BLACK, stroke_width=6.2,
            shadow_blur=8.0, shadow_offset=(0, 3), shadow_alpha=195, pad=20,
        )

    has_ruby = bool(ruby_pairs and title)
    title_yc = 874 if lead_im is not None else 846
    lead_yc = (title_yc - (124 if has_ruby else 96)) if lead_im is not None else 756

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    glow_w = max(
        int(measure_text(title, font_path, t_sz)) if title else 0,
        int(measure_text(lead, font_path, l_sz)) if lead else 0,
        280,
    ) + 120
    glow_top = (lead_yc - l_sz // 2 - 34) if lead_im is not None else (title_yc - t_sz // 2 - (64 if has_ruby else 36))
    glow_bot = title_yc + t_sz // 2 + 40
    gx0 = max(230, SAFE_CX - glow_w // 2)
    gx1 = min(850, SAFE_CX + glow_w // 2)
    gd.ellipse((gx0, glow_top, gx1, glow_bot), fill=(10, 2, 4, 198))
    gd.ellipse((gx0 + 26, glow_top + 14, gx1 - 26, glow_bot - 14), fill=(38, 4, 8, 138))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=22.0))
    layer = Image.alpha_composite(layer, glow)

    if lead_im is not None:
        lx = int(round(SAFE_CX - lead_im.width * 0.5))
        ly = int(round(lead_yc - lead_im.height * 0.5))
        layer.alpha_composite(lead_im, (lx, ly))

    if title_im is not None:
        tx = int(round(SAFE_CX - title_im.width * 0.5))
        ty = int(round(title_yc - title_im.height * 0.5))
        layer.alpha_composite(title_im, (tx, ty))

        if has_ruby:
            glyph_x0 = tx + float(title_pad + title_sw)
            tbbox = title_im.getbbox()
            kanji_top_y = ty + (tbbox[1] if tbbox else title_pad)
            base_r_sz = max(25, min(33, int(round(t_sz * 0.35))))

            for kanji_sub, ruby_txt in ruby_pairs:
                idx_k = title.find(kanji_sub)
                if idx_k < 0:
                    continue
                span_x0 = glyph_x0 + (measure_text(title[:idx_k], font_path, t_sz) if idx_k > 0 else 0.0)
                span_x1 = glyph_x0 + measure_text(title[:idx_k + len(kanji_sub)], font_path, t_sz)
                span_w = max(24.0, span_x1 - span_x0)
                span_cx = 0.5 * (span_x0 + span_x1)

                r_sz = base_r_sz
                while r_sz > 20 and measure_text(ruby_txt, font_path, r_sz) > min(span_w + 56.0, SAFE_MAX_W - 20):
                    r_sz -= 1

                raw_rw = measure_text(ruby_txt, font_path, r_sz)
                if len(ruby_txt) >= 2 and raw_rw < span_w * 0.84:
                    extra_gap = min(r_sz * 0.30, (span_w * 0.86 - raw_rw) / max(1, len(ruby_txt) - 1))
                    char_ims = []
                    advs = []
                    for ch in ruby_txt:
                        cim = render_japanese_line_rgba(
                            ch, font_path, r_sz,
                            fill=IVORY_WHITE, stroke_fill=STROKE_BLACK, stroke_width=4.4,
                            shadow_blur=4.5, shadow_offset=(0, 2), shadow_alpha=185, pad=10,
                        )
                        char_ims.append(cim)
                        advs.append(measure_text(ch, font_path, r_sz))
                    tot_tracked_w = sum(advs) + extra_gap * (len(ruby_txt) - 1)
                    cur_cx = span_cx - tot_tracked_w * 0.5
                    for cim, adv in zip(char_ims, advs):
                        cb = cim.getbbox()
                        ch_h = (cb[3] - cb[1]) if cb else r_sz
                        rx = int(round(cur_cx + adv * 0.5 - cim.width * 0.5))
                        ry = int(round(kanji_top_y - 2 - ch_h * 0.5 - cim.height * 0.5))
                        rx = max(SAFE_LEFT, min(SAFE_RIGHT - cim.width, rx))
                        layer.alpha_composite(cim, (rx, ry))
                        cur_cx += adv + extra_gap
                else:
                    rim = render_japanese_line_rgba(
                        ruby_txt, font_path, r_sz,
                        fill=IVORY_WHITE, stroke_fill=STROKE_BLACK, stroke_width=4.4,
                        shadow_blur=4.5, shadow_offset=(0, 2), shadow_alpha=185, pad=10,
                    )
                    rb = rim.getbbox()
                    rh = (rb[3] - rb[1]) if rb else r_sz
                    rx = int(round(span_cx - rim.width * 0.5))
                    ry = int(round(kanji_top_y - 2 - rh * 0.5 - rim.height * 0.5))
                    rx = max(SAFE_LEFT, min(SAFE_RIGHT - rim.width, rx))
                    layer.alpha_composite(rim, (rx, ry))

    return layer


def _strip_subtitle_punct(text: str) -> str:
    """Remove `。、，` cleanly for `@yofukashi_misuteri` screen subtitles, turning mid-line `。` into a clean break."""
    s = (text or "").strip()
    s = re.sub(r"[。．]+(?=\S)", " ", s)
    s = re.sub(r"[。．]+", "", s)
    s = re.sub(r"[、，]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _segment_misuteri_row(row_text: str, keywords: tuple[str, ...]) -> tuple[tuple[str, str], ...]:
    """Highlight years/numbers in antique gold `#FFCF56` and forbidden/mystery keywords in crimson `#F04438`."""
    if not row_text:
        return (("", IVORY_WHITE),)
    n = len(row_text)
    cols = [IVORY_WHITE] * n

    for m in MISUTERI_GOLD_RE.finditer(row_text):
        for i in range(m.start(), m.end()):
            cols[i] = GOLD_NUM

    crimson_terms = list(MISUTERI_DEFAULT_CRIMSON_TERMS)
    for kw in keywords:
        k_clean = (kw or "").strip()
        if k_clean and not PURE_NUMERIC_KW_RE.match(k_clean) and k_clean not in crimson_terms:
            crimson_terms.append(k_clean)
    crimson_terms.sort(key=len, reverse=True)

    for term in crimson_terms:
        for m in re.finditer(re.escape(term), row_text):
            for i in range(m.start(), m.end()):
                cols[i] = CRIMSON_KW

    segs: list[tuple[str, str]] = []
    st = 0
    for i in range(1, n + 1):
        if i == n or cols[i] != cols[st]:
            segs.append((row_text[st:i], cols[st]))
            st = i
    return tuple(segs)


@lru_cache(maxsize=256)
def _cached_subtitle_rows(raw_caption: str, keywords: tuple[str, ...]) -> tuple[int, tuple[Image.Image, ...]]:
    """Wrap via `jp_wrap` without `。、`, auto-fit `58–62px` `ShipporiMinchoB1-ExtraBold` inside `x = 120..920`."""
    font_path = _mincho_font_path()
    expanded_raw = re.sub(r"[。．]+(?=\S)", "\n", raw_caption or "")
    pre_rows = [_strip_subtitle_punct(r) for r in expanded_raw.splitlines() if _strip_subtitle_punct(r)]
    flat = " ".join(pre_rows).strip()
    if not flat:
        return 60, ()

    if len(pre_rows) <= 2 and all(len(r) <= 14 for r in pre_rows):
        rows = pre_rows
    elif len(flat) <= 13:
        rows = [flat]
    else:
        clean_for_wrap = re.sub(r"[。．]+", "、", raw_caption or "").strip("、， ")
        max_r = 2 if len(flat) <= 27 else 3
        wrapped = split_balanced_rows(
            clean_for_wrap,
            max_rows=max_r,
            max_chars_one=13,
            target_max_chars=13,
            strip_comma_at_break=True,
        )
        rows = [_strip_subtitle_punct(r) for r in wrapped if _strip_subtitle_punct(r)] or [flat]

    sz = 62 if len(rows) == 1 and len(rows[0]) <= 11 else 60
    while sz > 42 and any(measure_text(r, font_path, sz) > SAFE_MAX_W - 20 for r in rows):
        sz -= 2

    row_ims = tuple(
        render_multicolor_line_rgba(
            _segment_misuteri_row(r, keywords),
            font_path, sz,
            stroke_fill=STROKE_BLACK, stroke_width=6.0,
            shadow_blur=8.0, shadow_offset=(0, 4), shadow_alpha=205, pad=16,
        )
        for r in rows
    )
    return sz, row_ims


def draw_misuteri_subtitle(frame_rgb: Image.Image, caption_text: str, keywords: tuple[str, ...]) -> Image.Image:
    """Composite 100% solid-opacity centered Mincho narration subtitles at `cx = 540, y ~ 1255..1345` (`y < 1460`)."""
    sz, row_ims = _cached_subtitle_rows(caption_text, keywords)
    if not row_ims:
        return frame_rgb

    line_step = sz + 18
    n_rows = len(row_ims)
    block_yc = 1286 if n_rows <= 2 else 1272
    first_yc = block_yc - int(round((n_rows - 1) * line_step * 0.5))

    rgba = frame_rgb.convert("RGBA")
    for idx, rim in enumerate(row_ims):
        yc = first_yc + idx * line_step
        rx = int(round(SAFE_CX - rim.width * 0.5))
        ry = int(round(yc - rim.height * 0.5))
        rx = max(124, min(918 - rim.width, rx))
        ry = max(1060, min(1454 - rim.height, ry))
        rgba.alpha_composite(rim, (rx, ry))
    return rgba.convert("RGB")


def _resolve_scene_reveal(scene_index: int, scene_misuteris: list, release) -> tuple[str, str, tuple[tuple[str, str], ...]]:
    """Extract `(lead, title, ruby_pairs)` for `中央大見出し` on Scene 0 or explicit reveal scenes."""
    spec = scene_misuteris[scene_index] if scene_index < len(scene_misuteris) else None
    if isinstance(spec, dict) and (spec.get("title") or spec.get("lead")):
        lead = str(spec.get("lead") or "").strip()
        title = str(spec.get("title") or "").strip()
        ruby_pairs = _normalize_ruby_pairs(title, spec.get("ruby"))
        return lead, title, ruby_pairs

    if scene_index == 0:
        mh = (getattr(release, "masthead", "") or "").strip()
        if mh:
            rows = [r.strip() for r in mh.splitlines() if r.strip()]
            if len(rows) >= 2:
                return rows[0], rows[1], ()
            return "", rows[0], ()
    return "", "", ()


def _build_shot_timeline(beats, photos: dict, intervals: list[tuple[float, float]], captions) -> list[tuple]:
    """Build gap-free `[(t_start, t_end, photo, scene_idx, shot_idx), ...]` across all scenes."""
    from . import render as R
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    cap_cursor = 0
    shots = []
    global_sh_idx = 0

    for s_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        s_dur = max(0.1, s_end - s_start)
        sphotos = (photos or {}).get(s_idx) or []
        line_starts = []
        if total_chunks == len(captions):
            for ln in beat.lines:
                line_starts.append(max(s_start, captions[cap_cursor].start))
                cap_cursor += len(R.caption_chunks(ln))
        else:
            line_starts = [s_start + s_dur * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]

        if not sphotos:
            shots.append((s_start, s_end, None, s_idx, global_sh_idx))
            global_sh_idx += 1
            continue

        n_p = len(sphotos)
        for p_i, ph in enumerate(sphotos):
            p_line = getattr(ph, "line", -1)
            if isinstance(p_line, int) and 0 <= p_line < len(line_starts) and p_i > 0:
                ta = line_starts[p_line]
            else:
                ta = s_start + s_dur * p_i / n_p
            tb = s_end if p_i + 1 == n_p else (s_start + s_dur * (p_i + 1) / n_p)
            shots.append((ta, max(ta + 0.05, tb), ph, s_idx, global_sh_idx))
            global_sh_idx += 1

    closed = []
    for i, (ta, tb, ph, s_idx, g_idx) in enumerate(shots):
        if i == 0:
            ta = 0.0
        if i + 1 < len(shots):
            tb = shots[i + 1][0]
        closed.append((ta, max(ta + 0.05, tb), ph, s_idx, g_idx))
    return closed


def encode_misuteri(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    R.use_style("misuteri")

    extra = getattr(release, "extra", None) or {}
    scene_misuteris = extra.get("scene_misuteris") or []
    keywords = tuple(sorted({str(w).strip() for w in (release.keywords or ()) if str(w).strip()}, key=len, reverse=True))
    shots = _build_shot_timeline(beats, photos, intervals, captions)
    duration = intervals[-1][1]

    def compose_at(moment: float) -> Image.Image:
        sh_i = 0
        for idx, sh in enumerate(shots):
            if moment >= sh[0] or idx == 0:
                sh_i = idx
            if moment < sh[1]:
                break
        ta, tb, ph, s_idx, g_idx = shots[sh_i]
        u = clamp((moment - ta) / max(0.08, tb - ta))
        frame = _render_shot_at(ph, u, g_idx, moment=moment)

        lead, title, ruby_pairs = _resolve_scene_reveal(s_idx, scene_misuteris, release)
        if lead or title:
            sc_start, sc_end = intervals[s_idx] if s_idx < len(intervals) else (ta, tb)
            fade_out = clamp((sc_end - moment) / 0.28, 0.0, 1.0)
            if fade_out > 0.01:
                rev_lay = _cached_center_reveal_layer(lead, title, ruby_pairs)
                if fade_out < 0.995:
                    rev_lay = rev_lay.copy()
                    rev_lay.putalpha(rev_lay.getchannel("A").point(lambda a: int(round(a * fade_out))))
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(rev_lay)
                frame = rgba.convert("RGB")

        if captions:
            c_i = 0
            for idx, cap in enumerate(captions):
                if moment >= cap.start - 0.005:
                    c_i = idx
                else:
                    break
            cap = captions[c_i]
            if moment <= cap.end + 0.75:
                frame = draw_misuteri_subtitle(frame, cap.text, keywords)
        return frame

    cover = compose_at(min(0.35, duration * 0.1))
    cover.save(out / "cover.jpg", quality=93)

    cmd = R.audio_cmd(wav, release, duration, out / "video.mp4")
    total_frames = math.ceil(duration * FPS)
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            for frame_idx in range(total_frames):
                fr = compose_at(frame_idx / FPS)
                process.stdin.write(fr.tobytes())
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding misuteri video")


def stills_misuteri(beats, release, photos, out: Path) -> None:
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    R.use_style("misuteri")

    extra = getattr(release, "extra", None) or {}
    scene_misuteris = extra.get("scene_misuteris") or []
    keywords = tuple(sorted({str(w).strip() for w in (release.keywords or ()) if str(w).strip()}, key=len, reverse=True))

    tiles = []
    shot_num = 0
    for s_idx, beat in enumerate(beats):
        sphotos = (photos or {}).get(s_idx) or [None]
        lead, title, ruby_pairs = _resolve_scene_reveal(s_idx, scene_misuteris, release)
        for p_i, ph in enumerate(sphotos):
            frame = _render_shot_at(ph, 0.45, shot_num, moment=shot_num * 4.2 + 1.8)
            if lead or title:
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(_cached_center_reveal_layer(lead, title, ruby_pairs))
                frame = rgba.convert("RGB")
            line_txt = beat.lines[min(len(beat.lines) - 1, p_i)] if beat.lines else ""
            chunks = R.caption_chunks(line_txt) if line_txt else [""]
            if chunks and chunks[0]:
                frame = draw_misuteri_subtitle(frame, chunks[0], keywords)
            shot_num += 1
            frame.save(out / f"shot-{shot_num:02d}.jpg", quality=90)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    cols = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * 415 + 10, rows * 730 + 10), "#06080c")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % cols * 415, 10 + idx // cols * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=88)
    (out / "edits.md").write_text(
        "# Dark Historical-Mystery 9:16 Living Cinema (+30% warpAffine + Mist & Embers, style: misuteri — Kênh 10)\n",
        encoding="utf-8",
    )
