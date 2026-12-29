"""Cinema v3.0 / v3.2 Full-Bleed Vertical Renderers for Channels 12 (`kotoba` v2.0), 13 (`otona`), and 6 (`showa_cinema`).

1. `kotoba` v2.0 (Channel 12 — Marital & Gender Inner-Voice `TOP 5`, modeled 1:1 on `@kano_kotoba` 553K–922K viral formula, locked 24/12/2026):
   - Full-bleed `1080x1920` (`9:16`) realistic modern Japanese couple/adult AI visuals (32–48yo consistent character
     across 15–18 scenes, 30fps `.mp4` or 2-layer 3D Parallax + handheld camera breathing; zero top banner clutter,
     zero progress bars, zero thud SFX).
   - Opening Poster Hook (`0.0s`, Scene 1 Line 1 & `cover.jpg`): 3-tier Poster Title from `"masthead"` (e.g.
     `夫が一瞬で冷める / 妻の行動 / TOP5`) in heavy Gothic Black (`MPLUS1p-Black`) — White top row, Crimson Red middle
     row, Giant `96px` Crimson Red `TOP5` badge row with thick black outline and ZERO dark background box.
   - Body Beats (`12–32` chars): Sleek semi-transparent dark rectangle positioned at center-lower eye level
     (`y_center = 1075`, strictly inside `x = 152..928` TikTok safe zone), heavy Gothic `64px` popping instantly at
     100% contrast (zero blurry grey karaoke sweep) with inline multi-color keyword highlighting (Crimson Red `#ff3b3b`
     & Amber Gold `#ffd43b` phrases embedded seamlessly inside Pure White `#ffffff` sentences).

2. `otona` (Channel 13 — Adult Social Behavioral Psychology & Serene 50+ Solitude Cinema):
   - Serene `9:16` Japanese 50+ everyday cinematography + floating `Shippori Mincho` literary header & crisp instant
     evening-ink subtitle card (`y_center = 1210`).

3. `showa_cinema` (Channel 6 — Shōwa Retro & Bubble Era `1955–1995` Full-Bleed Kodachrome Cinema):
   - Full-bleed `9:16` warm 1975 Kodachrome film grading (preserving horizontal archival photos cleanly over a soft
     Kodachrome blurred backdrop when needed), top-left retro Shōwa era badge, and crisp Skia Mincho/Rounded subtitles.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from .skia_text import (
    measure_text,
    optical_whip_slide,
    optical_zoom_transition,
    render_japanese_line_rgba,
    render_multicolor_line_rgba,
)

try:
    import cv2 as _cv2
except Exception:
    _cv2 = None

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
MINCHO_FONT = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
ROUNDED_FONT = ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"
BLACK_FONT = ROOT / "fonts" / "MPLUS1p-Black.ttf"
FALLBACK_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FALLBACK_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

NO_HEAD = set("、，。．」』）】！？!?ー〜…・っゃゅょぁぃぅぇぉゎッャュョァィゥェォヮ")
NO_TAIL = set("「『（【")
RANK_RE = re.compile(r"^(?:そして|特に)?(?:第?[0-9０-９一二三四五六七八九十]+位|[1-9１-９]つ目|[①②③④⑤])")
POSTER_BADGE_RE = re.compile(
    r"^(?:TOP|ワースト)\s*[0-9０-９]+$|^[0-9０-９]+選$|^[0-9０-９]+段階$"
    r"|^[0-9０-９]+つの(?:サイン|特徴|習慣|行動|言葉|共通点|秘密|理由|心理|法則)$"
    r"|^決定的な違い$|^本当の理由$|^(?:たった[1一１]つの)?(?:共通点|理由|法則)$|^一番怖いサイン$",
    re.I,
)
POSTER_STAMP_RE = re.compile(r"^【([^】]{2,8})】$")
PURE_SAY_BAD_RE = re.compile(r"[\u4e00-\u9fffA-Za-z0-9０-９]")

KOTOBA_V2_FROM = "2026-12-28"
KOTOBA_V4_1_FROM = "2026-12-30"
KOTOBA_V5_FROM = "2026-12-31"
KOTOBA_BANNED_SLEEPY_BGM = ("bach-prelude", "satie-gymnopedie", "satie-gnossienne", "owner-flute", "fluffing-a-duck")
KOTOBA_U70_ESSAY_BANNED = ("定年退職の日", "38年間", "老後の夫婦", "遺言", "お墓", "仏壇", "孫が")
KOTOBA_FABLE_BANNED = ("ある街のパン屋", "ある牧場に", "一匹の子羊", "白猫の", "黒猫の", "昔あるところに", "むかしむかし")
KOTOBA_OTONA_OVERLAP = ("定年後の友人", "老後の孤独", "同窓会", "役職定年", "ご近所付き合い")
KOTOBA_PREACHY_CLOSERS = ("内面を磨いていきましょう", "自分を磨きましょう", "幸せな恋を運びます", "素敵ですね", "いかがでしたか")
KOTOBA_PSYCH_ANCHORS = (
    "本音", "心理", "脳", "ドーパミン", "PEA", "効果", "本能", "プライド",
    "冷め", "惚れ", "余裕", "サイン", "無意識", "オキシトシン", "ホルモン", "愛情",
    "優先順位", "防衛", "期待", "沈黙", "距離", "記憶", "特別", "無関心", "勘違い", "顔色",
)
KOTOBA_RED_PHRASES = (
    "第1位", "１位", "1位", "④", "4つ目", "ATMなのかな", "ATM", "家政婦",
    "二度と手伝いません", "二度と", "一生忘れない", "一生忘れ",
    "一瞬で冷め", "心が冷め", "冷めきって", "居場所がなくな", "居場所がない",
    "帰りたくなくなる", "帰りたくなくな", "無理、ダサい", "ダサい", "キモい",
    "絶対にNG", "要注意", "浮気", "離婚", "他人", "地獄", "限界", "アウト",
    "老けて見", "ドン引き", "嫌われ", "見下し", "プライドを傷", "悪用厳禁", "本能", "色気",
    "無関心", "心の引っ越し", "白い封筒", "優しい沈黙", "危険なサイン", "危険です", "生返事",
)
KOTOBA_GOLD_PHRASES = (
    "第5位", "第4位", "第3位", "第2位", "5位", "4位", "3位", "2位",
    "①", "②", "③", "1つ目", "2つ目", "3つ目",
    "惚れ直", "100%", "百パーセント", "本命", "沼る", "沼らせ", "沼られ",
    "いつもありがとう", "おかえり", "手放せない", "愛され",
    "余裕", "ギャップ", "特別扱い", "ドーパミン", "PEA", "単純接触", "清潔感", "聞き上手",
)
OTONA_RED_PHRASES = (
    "距離を置", "離れる", "壊れやすい", "危険", "要注意", "後悔", "消耗", "限界", "不機嫌", "支配", "見下",
)
OTONA_GOLD_RE = re.compile(
    r"(?:50|60|40|70)代|第[0-9０-９一二三四五]+位|[1-5１-５]つ目|[①②③④⑤]"
    r"|[0-9０-９,]+(?:万|千)?(?:人|年|歳|割|%|％|倍|選|秒|分)"
)
SHOWA_SAFE_CX = 486
SHOWA_SAFE_RIGHT = 892
SHOWA_RED_PHRASES = (
    "第1位", "１位", "1位", "今じゃ考えられない", "今では考えられない", "今ではありえない",
    "喫煙OK", "吸い放題", "タバコ", "放送禁止", "絶対NG", "1万円札", "一万円札",
    "半ドン", "体罰", "黒電話", "ダイヤル", "砂嵐",
)
SHOWA_GOLD_RE = re.compile(
    r"(?:昭和|平成|令和)[0-9０-９一二三四五六七八九十元]+年(?:代)?"
    r"|第[0-9０-９一二三四五]+位|[1-5１-５]つ目"
    r"|[0-9０-９,]+(?:万|千|億)?(?:円|時代|年代|歳|時間|分|秒|%|％|倍|選|個|本)"
)


def _segment_showa_row(row_text: str, base_hex: str, keywords: tuple[str, ...] = ()) -> tuple[tuple[str, str], ...]:
    """Highlight Showa eras/prices/quotes (`#ffd966` Amber-Gold) and shock phrases (`#ff5c5c` Retro Vermilion) inline."""
    if not row_text:
        return (("", base_hex),)
    n = len(row_text)
    cols = [base_hex] * n
    red_terms = tuple(k for k in keywords if k) + SHOWA_RED_PHRASES
    if base_hex == "#ffffff":
        for m in re.finditer(r"[「『][^」』]+[」』]", row_text):
            for idx in range(m.start(), m.end()):
                cols[idx] = "#ffd966"
        for m in SHOWA_GOLD_RE.finditer(row_text):
            for idx in range(m.start(), m.end()):
                cols[idx] = "#ffd966"
    for rp in red_terms:
        for m in re.finditer(re.escape(rp), row_text):
            for idx in range(m.start(), m.end()):
                cols[idx] = "#ff5c5c"
    segs: list[tuple[str, str]] = []
    start = 0
    for idx in range(1, n + 1):
        if idx == n or cols[idx] != cols[start]:
            segs.append((row_text[start:idx], cols[start]))
            start = idx
    return tuple(segs)

MOVES = ("push", "pull", "pan_right", "pan_left", "rise", "push", "pull", "fall")
MOVE_MAP = {
    "push": "push", "push-in": "push", "close-up": "push",
    "punch": "punch", "punch-in": "punch",
    "pull": "pull", "pull-back": "pull", "reveal": "pull",
    "pan_right": "pan_right", "pan-right": "pan_right",
    "pan_left": "pan_left", "pan-left": "pan_left",
    "rise": "rise", "pan-up": "rise",
    "fall": "fall", "pan-down": "fall",
    "hold": "hold",
}


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def _pick_font_path(prefer: str) -> str:
    if prefer == "gothic":
        order = (BLACK_FONT, ROUNDED_FONT, MINCHO_FONT)
    elif prefer == "rounded":
        order = (ROUNDED_FONT, BLACK_FONT, MINCHO_FONT)
    else:
        order = (MINCHO_FONT, ROUNDED_FONT, BLACK_FONT)
    for p in order:
        if p.is_file():
            return str(p)
    for sys_p in (FALLBACK_SERIF if prefer == "mincho" else FALLBACK_SANS, FALLBACK_SANS):
        if Path(sys_p).is_file():
            return sys_p
    return ""


def _wrap_japanese(text: str, max_chars: int = 16, max_rows: int = 3) -> list[str]:
    from .jp_wrap import split_balanced_rows
    clean = (text or "").strip()
    if "\n" in clean:
        pre_rows = [r.strip() for r in clean.splitlines() if r.strip()]
        if pre_rows and len(pre_rows) <= max_rows and all(len(r) <= max_chars + 1 for r in pre_rows):
            return pre_rows[:max_rows]
        clean = "".join(pre_rows)
    if len(clean) <= max_chars:
        return [clean]
    return split_balanced_rows(
        clean,
        max_rows=max_rows,
        max_chars_one=max_chars,
        target_max_chars=max_chars,
        strip_comma_at_break=False,
    )


@lru_cache(maxsize=3)
def _cinema_shade(variant: str) -> Image.Image:
    """Smooth C1 lower/upper readability vignette keeping faces & central action 100% clear."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if variant == "kotoba":
            if y < 220:
                a = 42.0 * ((1.0 - y / 220.0) ** 1.6)
            elif y > 880:
                t = min(1.0, (y - 880.0) / 960.0)
                a = 128.0 * (t * t * (3.0 - 2.0 * t))
        elif variant == "otona":
            if y < 280:
                t = 1.0 - y / 280.0
                a = 72.0 * (t ** 1.5)
            elif y > 1060:
                t = min(1.0, (y - 1060.0) / 780.0)
                a = 148.0 * (t * t * (3.0 - 2.0 * t))
        else:  # showa_cinema
            if y < 340:
                a = 118.0 * ((1.0 - y / 340.0) ** 1.4)
            elif y > 1080:
                t = min(1.0, (y - 1080.0) / 760.0)
                a = 168.0 * (t * t * (3.0 - 2.0 * t))
        px[0, y] = int(round(clamp(a, 0, 235)))
    veil = Image.new("RGBA", (W, H), (10, 11, 16, 255) if variant != "showa_cinema" else (20, 14, 9, 255))
    veil.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return veil


_KOTOBA_GRAIN = np.clip(
    np.round(np.random.default_rng(20261212).normal(0.0, 1.35, (H, W, 1))), -4, 4
).astype(np.int16)


def _grade_frame(img: Image.Image, variant: str, frame_idx: int = 0, book_story: bool = False) -> Image.Image:
    rgb = img.convert("RGB")
    if variant == "showa_cinema":
        arr = np.asarray(rgb, dtype=np.float32)
        arr[..., 0] = np.clip(arr[..., 0] * 1.03 + 4.0, 0, 255)
        arr[..., 1] = np.clip(arr[..., 1] * 1.00 + 1.5, 0, 255)
        arr[..., 2] = np.clip(arr[..., 2] * 0.96 + 2.0, 0, 255)
        rng = np.random.default_rng(197500 + (frame_idx // 2) % 16)
        grain = rng.normal(0.0, 1.9, (H // 2, W // 2, 1)).astype(np.float32)
        if _cv2 is not None:
            g_full = _cv2.resize(grain, (W, H), interpolation=_cv2.INTER_LINEAR)[..., None]
        else:
            g_full = np.repeat(np.repeat(grain, 2, axis=0), 2, axis=1)
        arr = np.clip(arr + g_full, 0, 255).astype(np.uint8)
        rgb = ImageEnhance.Contrast(Image.fromarray(arr)).enhance(1.03)
    elif variant == "kotoba":
        arr = np.clip(np.asarray(rgb, dtype=np.int16) + _KOTOBA_GRAIN, 0, 255).astype(np.uint8)
        rgb = ImageEnhance.Color(ImageEnhance.Contrast(Image.fromarray(arr, "RGB")).enhance(1.03)).enhance(1.02 if book_story else 1.01)
        if book_story:
            return rgb
    else:  # otona
        rgb = ImageEnhance.Color(ImageEnhance.Contrast(rgb).enhance(1.03)).enhance(0.96)
    rgba = rgb.convert("RGBA")
    rgba.alpha_composite(_cinema_shade(variant))
    return rgba.convert("RGB")


@lru_cache(maxsize=1)
def _dip_black_plate() -> np.ndarray:
    """Deep cinema twilight plate (mean ~7.5, std ~3.8) for @shinrinomado `暗転` scene dips without solid-0 encoder blocks."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W * 0.5) / (W * 0.55)) ** 2 + ((yy - H * 0.5) / (H * 0.55)) ** 2
    glow = np.exp(-0.5 * r2 * 1.4)
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[..., 0] = 4.0 + 9.5 * glow
    base[..., 1] = 4.5 + 10.0 * glow
    base[..., 2] = 6.0 + 12.0 * glow
    return base


def _apply_dip_to_black(frame: Image.Image, darkness: float) -> Image.Image:
    """Blend `frame` toward deep cinema `暗転` black (`darkness` in 0..1, peaking at 0.94)."""
    d = clamp(darkness) * 0.94
    if d <= 0.005:
        return frame
    arr = np.asarray(frame, dtype=np.float32)
    out = arr * (1.0 - d) + _dip_black_plate() * d
    return Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8), "RGB")


_KOTOBA_MOTE_RNG = np.random.default_rng(20261231)
_KOTOBA_WARM_MOTES: tuple[tuple[float, float, float, float, float, float, int, float], ...] = tuple(
    (
        float(_KOTOBA_MOTE_RNG.uniform(90.0, 900.0)),
        float(_KOTOBA_MOTE_RNG.uniform(180.0, 1460.0)),
        float(_KOTOBA_MOTE_RNG.uniform(14.0, 30.0)),
        float(_KOTOBA_MOTE_RNG.uniform(8.0, 20.0)),
        float(_KOTOBA_MOTE_RNG.uniform(0.35, 0.85)),
        float(_KOTOBA_MOTE_RNG.uniform(0.0, math.tau)),
        int(_KOTOBA_MOTE_RNG.choice((3, 4, 5, 6))),
        float(_KOTOBA_MOTE_RNG.uniform(0.04, 0.10)),
    )
    for _ in range(8)
)


@lru_cache(maxsize=8)
def _warm_mote_sprite(radius: int) -> Image.Image:
    sz = radius * 6 + 4
    c = sz * 0.5
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    dist2 = ((xx - c) ** 2 + (yy - c) ** 2) / max(1.0, float(radius * radius))
    core = np.exp(-0.5 * dist2 * 1.7)
    halo = 0.42 * np.exp(-0.5 * dist2 * 0.34)
    alpha = np.clip((core + halo) * 255.0, 0.0, 255.0).astype(np.uint8)
    rgba = np.zeros((sz, sz, 4), dtype=np.uint8)
    rgba[..., 0] = 255
    rgba[..., 1] = np.clip(226.0 + 26.0 * core, 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(164.0 + 70.0 * core, 0, 255).astype(np.uint8)
    rgba[..., 3] = alpha
    return Image.fromarray(rgba, "RGBA")


def _apply_kotoba_warm_motes(frame_rgb: Image.Image, moment: float) -> Image.Image:
    """Composite calm, slow-drifting warm light dust motes onto Book-Mode 2D anime story scenes."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    span_y = 1320.0
    for x0, y0, vy, amp, freq, ph, rad, peak_a in _KOTOBA_WARM_MOTES:
        y = 160.0 + ((y0 - 160.0 - vy * moment) % span_y)
        x = x0 + math.sin(moment * freq + ph) * amp
        tw = 0.84 + 0.16 * math.sin(moment * (freq * 0.8) + ph)
        sp = _warm_mote_sprite(rad)
        arr = np.array(sp, dtype=np.uint8, copy=True)
        arr[..., 3] = (arr[..., 3].astype(np.float32) * (peak_a * tw)).astype(np.uint8)
        mote = Image.fromarray(arr, "RGBA")
        dx = max(0, min(W - mote.width, int(round(x - mote.width * 0.5))))
        dy = max(0, min(H - mote.height, int(round(y - mote.height * 0.5))))
        overlay.alpha_composite(mote, (dx, dy))
    return Image.alpha_composite(frame_rgb.convert("RGBA"), overlay).convert("RGB")


_KOTOBA_OVERSIZED_CACHE: dict[tuple, Image.Image] = {}


def _get_kotoba_oversized(raw_im: Image.Image, fx_x: float, fx_y: float, is_book: bool, book_title: str = "") -> Image.Image:
    tw, th = int(W * 1.28), int(H * 1.28)
    clean_bt = (book_title or "").strip() if is_book else ""
    key = (id(raw_im), raw_im.size, round(fx_x, 3), round(fx_y, 3), is_book, clean_bt)
    if key in _KOTOBA_OVERSIZED_CACHE:
        return _KOTOBA_OVERSIZED_CACHE[key]
    rgb = raw_im.convert("RGB")
    if is_book and clean_bt:
        # Bake the vertical sumi-ink calligraphy & slate-blue page margin directly onto the 1080x1920 book page
        # BEFORE oversampling so the printed text zooms 1:1 with the cotton paper!
        if rgb.size != (W, H):
            iw0, ih0 = rgb.size
            sc0 = max(W / max(1, iw0), H / max(1, ih0))
            nw0, nh0 = max(W, round(iw0 * sc0)), max(H, round(ih0 * sc0))
            s0 = rgb.resize((nw0, nh0), Image.Resampling.LANCZOS)
            rgb = s0.crop(((nw0 - W) // 2, (nh0 - H) // 2, (nw0 - W) // 2 + W, (nh0 - H) // 2 + H))
        rgba_bk = rgb.convert("RGBA")
        rgba_bk.alpha_composite(_cached_tategaki_book_overlay(clean_bt), (0, 0))
        rgb = rgba_bk.convert("RGB")
    iw, ih = rgb.size
    sc = max(tw / max(1, iw), th / max(1, ih))
    nw, nh = max(tw, round(iw * sc)), max(th, round(ih * sc))
    scaled = rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx_x)))
    oy = int(round((nh - th) * clamp(fx_y)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    if len(_KOTOBA_OVERSIZED_CACHE) >= 32:
        _KOTOBA_OVERSIZED_CACHE.pop(next(iter(_KOTOBA_OVERSIZED_CACHE)))
    _KOTOBA_OVERSIZED_CACHE[key] = cropped
    return cropped


def _render_photo_at(
    photo,
    parallax_cache: dict,
    u: float,
    moment: float,
    fallback_idx: int,
    variant: str,
    book_title: str = "",
) -> Image.Image:
    """Render moving clip or C1-smooth sub-pixel Ken Burns / 2-layer 3D Parallax to `1080x1920`."""
    mv = MOVE_MAP.get((getattr(photo, "move", "") or "").strip().lower()) or MOVES[fallback_idx % len(MOVES)]
    fx_x, fx_y = getattr(photo, "focus", (0.5, 0.32 if variant == "kotoba" else 0.38))

    breath_x = 0.0 if variant == "kotoba" else (0.008 * math.sin(moment * 1.35 + fallback_idx * 1.7))
    breath_y = 0.0 if variant == "kotoba" else (0.006 * math.cos(moment * 1.05 + fallback_idx * 2.3))

    raw_im = None
    is_live_video = False
    if getattr(photo, "clip", None) is not None:
        raw_im = photo.clip.at(u * max(1.5, getattr(photo.clip, "length", lambda: 3.5)()))
        is_live_video = True
    elif getattr(photo, "footage", None) is not None:
        raw_im = photo.footage.at(u * 3.6, 3.6)
        is_live_video = True
    else:
        raw_im = photo.image

    if variant == "kotoba" and not is_live_video and not getattr(photo, "depth", True):
        is_bk = _is_book_hook_photo(photo)
        over = _get_kotoba_oversized(raw_im, fx_x, fx_y, is_book=is_bk, book_title=book_title if is_bk else "")
        sw, sh = over.size
        # Continuous-momentum C1 curve: immediate visible travel from frame 1 without sluggish dead-ends
        ez = 0.38 * clamp(u) + 0.62 * ease(u)
        if is_bk:
            # +24.5% dramatic push-in zoom diving from the walnut desk right into the vertical Japanese book page,
            # keeping 100% of the vertical calligraphy, blue margin rule, and cat mascot safely inside the frame!
            z_a, z_b = 1.000, 1.245
            ax, ay, bx, by = 0.500, 0.500, 0.508, 0.488
        elif mv == "punch":
            ez = 1.0 - ((1.0 - clamp(u)) ** 2.3)
            z_a, z_b = 1.000, 1.245
            ax, ay, bx, by = 0.500, 0.512, 0.500, 0.448
        elif mv == "push":
            z_a, z_b = 1.000, 1.215
            ax, ay, bx, by = 0.500, 0.515, 0.500, 0.455
        elif mv == "pull":
            z_a, z_b = 1.215, 1.000
            ax, ay, bx, by = 0.500, 0.455, 0.500, 0.510
        elif mv == "pan_right":
            z_a, z_b = 1.150, 1.210
            ax, ay, bx, by = 0.436, 0.488, 0.564, 0.474
        elif mv == "pan_left":
            z_a, z_b = 1.150, 1.210
            ax, ay, bx, by = 0.564, 0.488, 0.436, 0.474
        elif mv == "hold":
            z_a, z_b = 1.000, 1.120
            ax, ay, bx, by = 0.500, 0.505, 0.500, 0.480
        else:
            z_a, z_b = 1.000, 1.210
            ax, ay, bx, by = 0.500, 0.515, 0.500, 0.455
        cw_a, ch_a = sw / z_a, sh / z_a
        cw_b, ch_b = sw / z_b, sh / z_b
        x0 = clamp(sw * ax - cw_a * 0.5, 0.0, max(0.0, sw - cw_a)) * (1.0 - ez) + clamp(sw * bx - cw_b * 0.5, 0.0, max(0.0, sw - cw_b)) * ez
        y0 = clamp(sh * ay - ch_a * 0.5, 0.0, max(0.0, sh - ch_a)) * (1.0 - ez) + clamp(sh * by - ch_b * 0.5, 0.0, max(0.0, sh - ch_b)) * ez
        cw = cw_a * (1.0 - ez) + cw_b * ez
        ch = ch_a * (1.0 - ez) + ch_b * ez
        if _cv2 is not None:
            mat = np.array([[cw / float(W), 0.0, x0], [0.0, ch / float(H), y0]], dtype=np.float32)
            warped = _cv2.warpAffine(
                np.asarray(over, dtype=np.uint8), mat, (W, H),
                flags=_cv2.INTER_CUBIC | _cv2.WARP_INVERSE_MAP,
                borderMode=_cv2.BORDER_REPLICATE,
            )
            return Image.fromarray(warped, "RGB")
        return over.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

    if (variant == "showa_cinema" and raw_im.width > raw_im.height * 1.25) or getattr(photo, "fit", "cover") == "contain":
        bg = raw_im.convert("RGB").resize((W, H), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(bg).enhance(0.46)
        z = 1.0 + 0.06 * ease(u)
        fg_w = W
        fg_h = min(1240, max(620, int(round(raw_im.height * (W / max(1, raw_im.width)) * z))))
        fg_w_z = int(round(raw_im.width * (fg_h / max(1, raw_im.height))))
        fg = raw_im.convert("RGB").resize((fg_w_z, fg_h), Image.Resampling.LANCZOS)
        left = (fg_w_z - W) // 2
        fg = fg.crop((max(0, left), 0, min(fg_w_z, left + W), fg_h))
        bg.paste(fg, ((W - fg.width) // 2, max(230, min(1210 - fg_h, (1200 - fg_h) // 2 + 115))))
        return bg

    p = ease(u)
    if mv == "punch" and variant == "otona":
        mv = "push"
    zoom = 1.05
    pan_x = pan_y = push_v = 0.0
    if mv == "push":
        zoom = 1.03 + 0.09 * p
        push_v = 0.085 * p
    elif mv == "punch":
        q = ease(min(1.0, u * 2.4))
        zoom = 1.02 + 0.12 * q
        push_v = 0.10 * q
    elif mv == "pull":
        zoom = 1.12 - 0.09 * p
        push_v = 0.085 * (1.0 - p)
    elif mv == "pan_right":
        zoom = 1.08
        pan_x = -26.0 * (2.0 * p - 1.0)
        push_v = 0.03 * p
    elif mv == "pan_left":
        zoom = 1.08
        pan_x = 26.0 * (2.0 * p - 1.0)
        push_v = 0.03 * p
    elif mv == "rise":
        zoom = 1.08
        pan_y = 24.0 * (2.0 * p - 1.0)
    elif mv == "fall":
        zoom = 1.08
        pan_y = -24.0 * (2.0 * p - 1.0)

    vx = clamp(fx_x + breath_x)
    vy = clamp(fx_y + breath_y)

    if not is_live_video and getattr(photo, "depth", True):
        key = id(photo.image)
        if key not in parallax_cache:
            try:
                from .depth import Parallax
                parallax_cache[key] = Parallax(photo.image, (fx_x, fx_y))
            except Exception:
                parallax_cache[key] = None
        px_scene = parallax_cache[key]
        if px_scene is not None:
            return px_scene.view_at(W, H, zoom, vx, vy, pan_x=pan_x + breath_x * 600.0, pan_y=pan_y + breath_y * 600.0, push=push_v)

    iw, ih = raw_im.size
    sc = max(W / max(1, iw), H / max(1, ih)) * zoom
    cw, ch = min(iw, W / sc), min(ih, H / sc)
    x0 = max(0.0, (iw - cw) * vx)
    y0 = max(0.0, (ih - ch) * vy)
    return raw_im.convert("RGB").resize((W, H), Image.Resampling.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


def _kotoba_line_color(text: str, is_yellow: bool, is_strong: bool, prev_was_rank: bool) -> str:
    """Base line color before inline keyword segmentation."""
    t = (text or "").strip()
    if is_strong:
        return "#ff3b3b"
    if is_yellow or RANK_RE.search(t):
        return "#ffd43b"
    if (t.startswith("「") and t.endswith(("」", "」。"))) and not prev_was_rank:
        return "#ff3b3b"
    return "#ffffff"


def _segment_kotoba_row(row_text: str, base_hex: str, keywords: tuple[str, ...] = ()) -> tuple[tuple[str, str], ...]:
    """Highlight killer inner-voice phrases (`#ff3b3b` Red) and ranks/quotes (`#ffd43b` Gold) inline inside White/Gold rows."""
    if not row_text:
        return (("", base_hex),)
    if base_hex in ("#ff3b3b", "#ff4545"):
        return ((row_text, "#ff3b3b"),)

    n = len(row_text)
    cols = [base_hex] * n
    gold_protected = set(KOTOBA_GOLD_PHRASES)
    filtered_kw = tuple(
        k for k in keywords
        if k and k not in gold_protected and not re.match(r"^(?:第?[2-9２-９二三四五]位|[1-3１-３]つ目|[①②③]|[0-9０-９]+(?:センチ|cm|秒|分|割|%|％|回))$", k)
    )
    red_terms = filtered_kw + KOTOBA_RED_PHRASES
    has_red_hit = any(rt in row_text for rt in red_terms)

    if base_hex == "#ffffff":
        if not has_red_hit:
            for m in re.finditer(r"[「『][^」』]+[」』]", row_text):
                for idx in range(m.start(), m.end()):
                    cols[idx] = "#ffd43b"
        for gp in KOTOBA_GOLD_PHRASES:
            for m in re.finditer(re.escape(gp), row_text):
                for idx in range(m.start(), m.end()):
                    cols[idx] = "#ffd43b"

    for rp in red_terms:
        for m in re.finditer(re.escape(rp), row_text):
            for idx in range(m.start(), m.end()):
                cols[idx] = "#ff3b3b"

    for m in re.finditer(r"[0-9０-９]+(?:センチ|cm|秒|分|時間|日|週間|年|割|%|％|回|トーン)", row_text):
        for idx in range(m.start(), m.end()):
            if cols[idx] == "#ffffff":
                cols[idx] = "#ffd43b"

    segs: list[tuple[str, str]] = []
    start = 0
    for idx in range(1, n + 1):
        if idx == n or cols[idx] != cols[start]:
            segs.append((row_text[start:idx], cols[start]))
            start = idx
    return tuple(segs)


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


@lru_cache(maxsize=256)
def _cached_glass_pill_rows(clean: str, variant: str, fill_hex: str, keywords: tuple[str, ...] = ()):
    if variant == "kotoba":
        font_path = _pick_font_path("gothic")
        max_c = 12
        base_sz = 64
        max_row_px = 684
        sw = 5.4
        clean = clean.rstrip("。、，")
    elif variant == "otona":
        font_path = _pick_font_path("mincho")
        max_c = 13
        base_sz = 58
        max_row_px = 684
        sw = 8.2
        clean = clean.rstrip("。、，")
    else:  # showa_cinema v4.0: floating high-contrast Kodachrome Mincho (58-62px, rich sepia-black stroke, trailing 。/、 stripped)
        font_path = _pick_font_path("mincho")
        max_c = 13
        base_sz = 60
        max_row_px = 688
        sw = 8.6
        clean = clean.rstrip("。、，")

    raw_wrapped = [r.rstrip("。、，") for r in _wrap_japanese(clean, max_chars=max_c, max_rows=2 if variant == "showa_cinema" else 3) if r.rstrip("。、，")]
    if variant in ("kotoba", "otona"):
        flat_clean = "".join(raw_wrapped)
        if any(len(rw) > 14 for rw in raw_wrapped) and len(flat_clean) > 14:
            from .jp_wrap import split_balanced_rows
            n_target = 2 if len(flat_clean) <= 24 else 3
            rebuilt = split_balanced_rows(
                flat_clean,
                max_rows=n_target,
                max_chars_one=max_c,
                target_max_chars=12 if variant == "kotoba" else 13,
                strip_comma_at_break=False,
            )
            rows = tuple(r.rstrip("。、，") for r in rebuilt if r.rstrip("。、，")) or (flat_clean,)
        else:
            rows = tuple(raw_wrapped) or (clean,)
    else:
        rows = tuple(raw_wrapped) or (clean,)
    min_sz = 42 if variant == "kotoba" else 38
    while base_sz > min_sz and any(measure_text(r, font_path, base_sz) > max_row_px for r in rows):
        base_sz -= 2

    if variant in ("kotoba", "showa_cinema", "otona"):
        def _segment_otona_row(row_text: str, base_hex: str, kw: tuple[str, ...] = ()) -> tuple[tuple[str, str], ...]:
            if not row_text:
                return (("", base_hex),)
            n = len(row_text)
            cols = [base_hex] * n
            for m in re.finditer(r"[「『][^」』]+[」』]", row_text):
                for i_c in range(m.start(), m.end()):
                    cols[i_c] = "#f4c87a"
            for m in OTONA_GOLD_RE.finditer(row_text):
                for i_c in range(m.start(), m.end()):
                    cols[i_c] = "#f4c87a"
            otona_gold_keep = {"腹六分", "腹七分", "腹八分", "品性", "知性", "礼儀", "孤独", "自由", "平穏", "余裕"}
            for gk in otona_gold_keep:
                for m in re.finditer(re.escape(gk), row_text):
                    for i_c in range(m.start(), m.end()):
                        cols[i_c] = "#f4c87a"
            otona_red_kw = tuple(
                k for k in kw
                if k and k not in otona_gold_keep and not OTONA_GOLD_RE.fullmatch(k)
            )
            for rp in otona_red_kw + OTONA_RED_PHRASES:
                for m in re.finditer(re.escape(rp), row_text):
                    for i_c in range(m.start(), m.end()):
                        cols[i_c] = "#ff6b6b"
            segs: list[tuple[str, str]] = []
            st_i = 0
            for i_c in range(1, n + 1):
                if i_c == n or cols[i_c] != cols[st_i]:
                    segs.append((row_text[st_i:i_c], cols[st_i]))
                    st_i = i_c
            return tuple(segs)

        seg_fn = _segment_kotoba_row if variant == "kotoba" else (_segment_otona_row if variant == "otona" else _segment_showa_row)
        active_rows = tuple(
            render_multicolor_line_rgba(
                seg_fn(r, fill_hex, keywords),
                font_path, base_sz,
                stroke_fill="#05070b" if variant != "showa_cinema" else "#120b06", stroke_width=sw,
                shadow_blur=6.0, shadow_offset=(0, 3), shadow_alpha=168, pad=12,
            )
            for r in rows
        )
        return rows, base_sz, active_rows, active_rows

    pale_hex = "#bfc8d6" if fill_hex == "#ffffff" else ("#d9c47c" if fill_hex in ("#ffd84d", "#ffd43b", "#ffe066", "#f4c87a") else "#d98b8b")
    active_rows = tuple(
        render_japanese_line_rgba(
            r, font_path, base_sz,
            fill=fill_hex, stroke_fill="#06080c", stroke_width=sw,
            shadow_blur=6.0, shadow_offset=(0, 3), shadow_alpha=155, pad=12,
        )
        for r in rows
    )
    pale_rows = (
        active_rows
        if variant == "otona"
        else tuple(
            render_japanese_line_rgba(
                r, font_path, base_sz,
                fill=pale_hex, stroke_fill="#06080c", stroke_width=sw,
                shadow_blur=5.0, shadow_offset=(0, 3), shadow_alpha=125, pad=12,
            )
            for r in rows
        )
    )
    return rows, base_sz, pale_rows, active_rows


def _draw_glass_pill_caption(frame: Image.Image, text: str, variant: str, fill_hex: str, age: float,
                             reveal_share: float = 1.0, keywords: tuple[str, ...] = (),
                             has_bottom_pill: bool = True) -> None:
    """Draw centered translucent dark rectangle (`kotoba` at `y_center = 1075` with instant multi-color Gothic type;
    `otona` at `y_center = 1228` when bottom pill active else `1288` clearing hands/teacups; `showa_cinema` at `y_center = 1366`), clamped strictly inside `x = 150..930`."""
    clean = (text or "").strip()
    if not clean:
        return
    kw_tuple = tuple(str(k).strip() for k in (keywords or ()) if str(k).strip())
    rows, base_sz, pale_rows, active_rows = _cached_glass_pill_rows(clean, variant, fill_hex, kw_tuple)
    max_rw = max(im.width for im in active_rows)
    line_step = base_sz + (16 if variant == "kotoba" else 18)
    max_pill_w = 764
    pill_w = min(max_pill_w, max(340, max_rw + (44 if variant == "kotoba" else 52)))
    pill_h = len(rows) * line_step + (32 if variant == "kotoba" else 38)
    otona_yc = 1228 if has_bottom_pill else 1288
    y_center = 1075 if variant == "kotoba" else (otona_yc if variant == "otona" else 1366)

    pop_dur = 0.10 if variant == "kotoba" else 0.14
    pop = ease(min(1.0, max(0.0, age / pop_dur)))
    y_shift = 0 if variant == "kotoba" else int(round(8 * (1.0 - pop)))
    if variant in ("showa_cinema", "otona"):
        max_pill_w = 724
        pill_w = min(max_pill_w, max(320, max_rw + 36))
        pill_cx = 540
        x0 = max(172, min(908 - pill_w, pill_cx - pill_w // 2))
    elif variant == "kotoba":
        max_pill_w = 736
        pill_w = min(max_pill_w, max(340, max_rw + 42))
        pill_cx = 540
        x0 = max(172, min(908 - pill_w, pill_cx - pill_w // 2))
    else:
        pill_cx = SHOWA_SAFE_CX
        x0 = max(44, min(SHOWA_SAFE_RIGHT - pill_w, pill_cx - pill_w // 2))
    max_y_bot = (1356 if has_bottom_pill else 1424) if variant == "otona" else 1456
    y0 = max(188, min(max_y_bot - pill_h, y_center - pill_h // 2 + y_shift))

    pill_box = Image.new("RGBA", (pill_w, pill_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(pill_box)
    if variant == "kotoba":
        bg_alpha = int(round(182 * (0.45 + 0.55 * pop)))
        d.rounded_rectangle(
            (0, 0, pill_w - 1, pill_h - 1),
            radius=12,
            fill=(8, 10, 14, bg_alpha),
            outline=(255, 255, 255, int(round(26 * pop))),
            width=1,
        )
    elif variant == "otona":
        bg_alpha = int(round(172 * (0.45 + 0.55 * pop)))
        d.rounded_rectangle(
            (0, 0, pill_w - 1, pill_h - 1),
            radius=14,
            fill=(10, 12, 18, bg_alpha),
            outline=(212, 195, 163, int(round(52 * pop))),
            width=1,
        )
    elif variant != "showa_cinema":
        bg_alpha = int(round(186 * (0.35 + 0.65 * pop)))
        border_col = (
            (255, 86, 86, int(round(138 * pop))) if fill_hex in ("#ff4545", "#ff3b3b")
            else (255, 216, 77, int(round(130 * pop))) if fill_hex in ("#ffd84d", "#ffd43b", "#ffe066", "#f4c87a")
            else (255, 255, 255, int(round(62 * pop)))
        )
        d.rounded_rectangle((0, 0, pill_w - 1, pill_h - 1), radius=20, fill=(10, 12, 18, bg_alpha), outline=border_col, width=2)

    eff_share = 1.0 if variant in ("kotoba", "otona", "showa_cinema") else reveal_share
    total_chars = max(1, sum(len(r) for r in rows))
    rem_chars = clamp(eff_share) * total_chars
    cur_y = 13 if variant == "kotoba" else 15
    for r_str, p_im, a_im in zip(rows, pale_rows, active_rows):
        rx = max(4, (pill_w - a_im.width) // 2)
        n_c = max(1, len(r_str))
        if eff_share >= 0.995 or rem_chars >= n_c:
            pill_box.alpha_composite(a_im, (rx, cur_y - 6))
        elif rem_chars <= 0.01:
            pill_box.alpha_composite(p_im, (rx, cur_y - 6))
        else:
            pill_box.alpha_composite(p_im, (rx, cur_y - 6))
            frac = clamp(rem_chars / n_c)
            cut_x = int(round(12 + (a_im.width - 24) * frac))
            if cut_x > 0:
                mask = Image.new("L", a_im.size, 0)
                md = ImageDraw.Draw(mask)
                soft = min(22, cut_x)
                if cut_x - soft > 0:
                    md.rectangle((0, 0, cut_x - soft, a_im.height), fill=255)
                for sx in range(max(0, cut_x - soft), min(a_im.width, cut_x + 4)):
                    v = int(round(255 * clamp(1.0 - (sx - (cut_x - soft)) / max(1, soft + 4))))
                    md.line((sx, 0, sx, a_im.height), fill=v)
                sub_a = a_im.copy()
                sub_a.putalpha(Image.composite(a_im.getchannel("A"), Image.new("L", a_im.size, 0), mask))
                pill_box.alpha_composite(sub_a, (rx, cur_y - 6))
        rem_chars -= n_c
        cur_y += line_step

    patch = frame.crop((x0, y0, x0 + pill_w, y0 + pill_h)).convert("RGBA")
    patch.alpha_composite(pill_box)
    frame.paste(patch.convert("RGB"), (x0, y0))


KOTOBA_BOOK_ROTATE_90 = set("「」『』（）()【】［］〈〉《》ー〜～…‥―—－-")
KOTOBA_BOOK_PUNCT_TOPRIGHT = set("、。，．")
KOTOBA_BOOK_SMALL_KANA = set("っゃゅょぁぃぅぇぉゎッャュョァィゥェォヮ")


def _is_book_hook_photo(ph, kicker: str = "") -> bool:
    if (kicker or "").strip().lower() in ("book", "心理の窓", "心の処方箋"):
        return True
    if ph is None:
        return False
    for attr in ("title", "file", "page"):
        val = str(getattr(ph, attr, "") or "").lower()
        if "book_base" in val or "open_book" in val or "tategaki_book" in val:
            return True
    return False


def _tokenize_tategaki_column(col_text: str) -> list[str]:
    """Group 1-2 consecutive ASCII/fullwidth digits into single 縦中横 (tate-chu-yoko) tokens."""
    s = (col_text or "").strip()
    tokens: list[str] = []
    i = 0
    while i < len(s):
        if s[i].isdigit() and (i + 1 >= len(s) or not s[i + 1].isdigit() or i + 2 >= len(s) or not s[i + 2].isdigit()):
            j = i + 1
            while j < len(s) and s[j].isdigit() and (j - i) < 2:
                j += 1
            tokens.append(s[i:j].translate(str.maketrans("０１２３４５６７８９", "0123456789")))
            i = j
        else:
            tokens.append(s[i])
            i += 1
    return tokens


@lru_cache(maxsize=24)
def _cached_tategaki_book_overlay(raw_title: str) -> Image.Image:
    """Render thin slate-blue book margin frame (with bottom-left mascot cutout) + authentic JIS X 4051 vertical
    Japanese sumi-ink typography (`縦書き`, right-to-left columns) onto a `1080x1920` RGBA overlay."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Delicate slate-blue inner page frame (x=196..898 < 920 TikTok right-rail safe zone, y=268..1616),
    # leaving bottom-left corner (x < 336, y > 1345) open for the page-corner mascot illustration.
    fx0, fy0, fx1, fy1 = 196, 268, 898, 1616
    line_col = (88, 122, 138, 188)
    lw = 3
    d.line([(fx0, fy0), (fx1, fy0)], fill=line_col, width=lw)          # top border
    d.line([(fx1, fy0), (fx1, fy1)], fill=line_col, width=lw)          # right border
    d.line([(338, fy1), (fx1, fy1)], fill=line_col, width=lw)          # bottom border (cut out left of x=338)
    d.line([(fx0, fy0), (fx0, 1340)], fill=line_col, width=lw)         # left border (cut out below y=1340)

    clean = (raw_title or "").strip()
    if not clean:
        return overlay
    if "\n" in clean:
        cols = [r.strip() for r in clean.splitlines() if r.strip()][:5]
    else:
        cols = _wrap_japanese(clean, max_chars=13, max_rows=3)
    if not cols:
        return overlay

    font_path = _pick_font_path("mincho")
    tok_cols = [_tokenize_tategaki_column(c) for c in cols]
    max_len = max((len(tc) for tc in tok_cols), default=1)
    n_cols = len(tok_cols)

    # Auto-fit slender cotton-paper sumi lettering (`@shinrinomado` airy vertical book cover typography)
    avail_h = 1190
    avail_w = 576
    sz = 78 if max_len <= 10 else (72 if max_len <= 12 else (64 if max_len <= 14 else 56))
    while sz > 42 and max_len * int(sz * 1.08) > avail_h:
        sz -= 2
    col_step = min(152, max(int(sz * 1.52), avail_w // max(1, n_cols)))
    while col_step * (n_cols - 1) + sz > avail_w and col_step > int(sz * 1.26):
        col_step -= 4

    ink_hex = "#25211e"
    total_cols_w = (n_cols - 1) * col_step
    page_cx = 556  # optical center of the right-hand open book page (clear of bottom-left mascot & < 900 safe rail)
    rightmost_cx = page_cx + total_cols_w // 2

    # Measure each column's vertical span so the whole vertical title block sits optically centered on the page
    col_glyphs: list[list[tuple[Image.Image, int, int, int]]] = []
    col_heights: list[int] = []
    for tc in tok_cols:
        g_list: list[tuple[Image.Image, int, int, int]] = []
        h_sum = 0
        for tok in tc:
            is_tcy = len(tok) >= 2 or tok.isascii()
            g_sz = int(sz * 0.80) if (len(tok) == 2 and tok.isascii()) else sz
            gim = render_japanese_line_rgba(
                tok, font_path, g_sz,
                fill=ink_hex, stroke_fill=ink_hex, stroke_width=0.2,
                shadow_blur=0.0, shadow_offset=(0, 0), shadow_alpha=0, pad=8,
            )
            # Crop tight non-zero alpha bounding box for crisp vertical centering
            bbox = gim.getbbox()
            if bbox:
                gim = gim.crop(bbox)
            dx, dy = 0, 0
            if not is_tcy and tok in KOTOBA_BOOK_ROTATE_90:
                gim = gim.rotate(-90, expand=True, resample=Image.Resampling.BICUBIC)
                adv = max(int(sz * 0.78), gim.height + int(sz * 0.14))
            elif not is_tcy and tok in KOTOBA_BOOK_PUNCT_TOPRIGHT:
                dx = int(sz * 0.30)
                dy = -int(sz * 0.16)
                adv = int(sz * 0.56)
            elif not is_tcy and tok in KOTOBA_BOOK_SMALL_KANA:
                dx = int(sz * 0.07)
                dy = -int(sz * 0.03)
                adv = int(sz * 0.94)
            else:
                adv = int(sz * 1.07)
            g_list.append((gim, dx, dy, adv))
            h_sum += adv
        col_glyphs.append(g_list)
        col_heights.append(h_sum)

    block_h = max(col_heights, default=sz)
    y_start_base = max(335, min(1480 - block_h, 915 - block_h // 2))

    for c_idx, (g_list, c_h) in enumerate(zip(col_glyphs, col_heights)):
        cx = rightmost_cx - c_idx * col_step
        # Slight poetic stagger when columns have very different lengths (keeps top-aligned clean book feel)
        cur_y = y_start_base
        for gim, dx, dy, adv in g_list:
            gx = int(round(cx - gim.width * 0.5 + dx))
            gy = int(round(cur_y + (adv - gim.height) * 0.5 + dy))
            overlay.alpha_composite(gim, (max(0, min(W - gim.width, gx)), max(0, min(H - gim.height, gy))))
            cur_y += adv

    return overlay


@lru_cache(maxsize=256)
def _split_book_breath_clauses(text: str) -> tuple[str, ...]:
    """Split a full narrated sentence into `@shinrinomado`-style short single-line breath phrases (`6–15` chars),
    preserving natural Japanese `、`, `。`, and `「…」` punctuation without breaking AivisSpeech full-sentence prosody."""
    from .jp_wrap import split_balanced_rows
    s = " ".join((text or "").splitlines()).strip()
    if not s:
        return ()
    if len(s) <= 14:
        return (s,)

    # 1. Split along top-level commas, sentence-end punctuation, and closing quotes `」`/`』` when followed by a main clause.
    primary: list[str] = []
    buf: list[str] = []
    depth = 0
    n = len(s)
    for i, ch in enumerate(s):
        buf.append(ch)
        if ch in "「『（(":
            depth += 1
        elif ch in "」』）)":
            depth = max(0, depth - 1)
            rem = n - (i + 1)
            nxt = s[i + 1] if (i + 1) < n else ""
            if depth == 0 and len(buf) >= 6 and rem >= 5 and nxt not in "、，。！？!?」』）)":
                primary.append("".join(buf).strip())
                buf = []
                continue
        if depth == 0 and ch in "、，。！？!?" and (i + 1) < n:
            if len(buf) >= 5 and (n - (i + 1)) >= 4:
                primary.append("".join(buf).strip())
                buf = []
    if buf:
        tail = "".join(buf).strip()
        if tail:
            if primary and len(tail) <= 3:
                primary[-1] += tail
            else:
                primary.append(tail)

    # 2. Sub-split any >13-char non-quoted clause along grammatical bunsetsu boundaries (`夫がスマホを見ながら` / `生返事をしても、`).
    clauses: list[str] = []
    for cl in primary:
        if len(cl) <= 13 or (cl.startswith(("「", "『")) and cl.endswith(("」", "』", "」。", "』。")) and len(cl) <= 16):
            clauses.append(cl)
        else:
            n_rows = 2 if len(cl) <= 26 else 3
            parts = [
                p.strip()
                for p in split_balanced_rows(
                    cl, max_rows=n_rows, max_chars_one=13, target_max_chars=12, strip_comma_at_break=False
                )
                if p and p.strip()
            ]
            clauses.extend(parts or [cl])

    # 3. Merge any ultra-short <=3-char fragment into an adjacent clause so every flash card feels calm and complete.
    merged: list[str] = []
    for cl in clauses:
        vis_len = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", cl))
        if merged and vis_len <= 3:
            merged[-1] += cl
        else:
            merged.append(cl)
    if len(merged) >= 2 and len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", merged[0])) <= 3:
        merged[1] = merged[0] + merged[1]
        merged.pop(0)
    return tuple(merged) or (s,)


def _clause_speech_weight(cl: str) -> float:
    vis = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", cl))
    pause_bonus = 2.2 * sum(1 for c in cl if c in "、，") + 2.6 * sum(1 for c in cl if c in "。！？!?") + 1.2 * sum(1 for c in cl if c in "」』")
    return max(3.0, float(vis) + pause_bonus)


@lru_cache(maxsize=256)
def _cached_book_story_rows(clean: str):
    """Pure snow-white `#FFFFFF` dead-center literary Mincho (`50px`, crisp `3.8px` charcoal outline, `0%` variety colors),
    matching `@shinrinomado`'s centered storytelling subtitles (`<= 12` chars single-line; `> 12` chars 2 short balanced lines)."""
    font_path = _pick_font_path("mincho")
    if len(clean) <= 12:
        rows = (clean,)
    else:
        from .jp_wrap import NO_END, NO_START, split_balanced_rows
        rebuilt = split_balanced_rows(clean, max_rows=2, max_chars_one=12, target_max_chars=10, strip_comma_at_break=False)
        rows = tuple(r.strip() for r in rebuilt if r and r.strip()) or (clean,)
        if len(rows) == 1 and len(clean) >= 14:
            # Long indivisible quote `「...」`: split gracefully at an internal particle near midpoint so 50px font never shrinks
            mid = len(clean) // 2
            best_k = None
            for m in re.finditer(r"(?:から|けど|のに|ても|ながら|ほど|とは|には|では|は|が|を|に|で|と|も)", clean):
                k = m.end()
                left, right = clean[:k], clean[k:]
                vis_l = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", left))
                vis_r = len(re.sub(r"[、，。！？!?「」『』（）()\s]", "", right))
                if vis_l >= 3 and vis_r >= 3 and left[-1] not in NO_END and right[0] not in NO_START:
                    if best_k is None or abs(k - mid) < abs(best_k - mid):
                        best_k = k
            if best_k is not None:
                rows = (clean[:best_k], clean[best_k:])
    sz = 50
    while sz > 42 and any(measure_text(r, font_path, sz) > 712 for r in rows):
        sz -= 2
    rendered = tuple(
        render_japanese_line_rgba(
            r, font_path, sz,
            fill="#ffffff", stroke_fill="#0b0d12", stroke_width=3.8,
            shadow_blur=6.5, shadow_offset=(0, 2), shadow_alpha=192, pad=12,
        )
        for r in rows
    )
    return rows, sz, rendered


def _draw_book_story_caption(
    frame: Image.Image,
    text: str,
    fill_hex: str,
    age: float,
    keywords: tuple[str, ...] = (),
    span: float = 0.0,
    min_visible_start: float = 0.0,
) -> None:
    """Draw `@shinrinomado` 1:1 dead-center (`cx = 540, cy = 960`) pure snow-white Mincho breath-clause subtitles."""
    clean = (text or "").strip()
    if not clean:
        return
    clauses = _split_book_breath_clauses(clean)
    active_clause = clauses[0]
    clause_age = max(0.0, age - min_visible_start)
    if len(clauses) > 1 and span > 0.15:
        weights = [_clause_speech_weight(c) for c in clauses]
        tot_w = sum(weights)
        acc = 0.0
        for idx, (cl, w) in enumerate(zip(clauses, weights)):
            t0 = span * (acc / tot_w)
            t1 = span * ((acc + w) / tot_w)
            acc += w
            if age < t1 or idx == len(clauses) - 1:
                active_clause = cl
                clause_age = max(0.0, age - max(t0, min_visible_start))
                break

    _, sz, row_ims = _cached_book_story_rows(active_clause)
    line_step = sz + 14
    total_h = len(row_ims) * line_step
    y_top = 960 - total_h // 2
    fade_u = ease(clamp(clause_age / 0.14)) if span > 0.0 else 1.0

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


def _draw_tategaki_book_hook(frame: Image.Image, text: str, poster_title: str = "") -> None:
    """Stamp authentic `@shinrinomado`-style vertical `縦書き` calligraphy + slate-blue margin onto open-book Shot 0."""
    raw = (poster_title or text or "").strip()
    if not raw:
        return
    ov = _cached_tategaki_book_overlay(raw)
    rgba = frame.convert("RGBA")
    rgba.alpha_composite(ov, (0, 0))
    frame.paste(rgba.convert("RGB"))


def _draw_center_hook(frame: Image.Image, text: str, age: float, poster_title: str = "") -> None:
    """0.0s `@kano_kotoba` v2.0 3-Tier Poster Hook (`夫が一瞬で冷める / 妻の行動 / TOP5`):
    heavy Gothic Black without background box, White top line + Crimson Red middle line + Giant Red `TOP5` badge."""
    font_path = _pick_font_path("gothic")
    raw = (poster_title or text or "").strip().rstrip("。")
    if not raw:
        return
    if "\n" in raw:
        rows = [r.strip() for r in raw.splitlines() if r.strip()][:4]
    else:
        rows = _wrap_japanese(raw, max_chars=11, max_rows=3)
    if not rows:
        return

    stamp_txt = ""
    if rows and POSTER_STAMP_RE.match(rows[0]):
        stamp_txt = POSTER_STAMP_RE.match(rows[0]).group(1)
        rows = rows[1:]
    if not rows:
        return

    has_badge = len(rows) >= 2 and bool(POSTER_BADGE_RE.match(rows[-1]))
    body_rows = rows[:-1] if has_badge else rows
    sz = 72
    while sz > 46 and any(measure_text(r, font_path, sz) > 684 for r in body_rows):
        sz -= 2
    badge_sz = min(98, sz + (26 if len(rows[-1]) <= 5 else 14))
    if has_badge:
        while badge_sz > 54 and measure_text(rows[-1], font_path, badge_sz) > 684:
            badge_sz -= 2

    pop = ease(min(1.0, max(0.0, age / 0.16)))
    rendered: list[tuple[Image.Image, int]] = []
    for idx, r in enumerate(rows):
        is_last_badge = has_badge and idx == len(rows) - 1
        if is_last_badge:
            is_rank_tag = bool(re.match(r"^(?:TOP|ワースト)\s*[0-9０-９]+$|^[0-9０-９]+選$", r, re.I))
            r_sz = badge_sz
            col = "#ff2a2a" if is_rank_tag else "#ffd43b"
            sw = 9.0
            gap = r_sz + 26
        elif has_badge:
            r_sz, sw = sz, 8.0
            col = "#ffffff" if idx == 0 else "#ff3b3b"
            gap = r_sz + 20
        else:
            r_sz, sw = sz, 7.5
            if "「" in r or "」" in r or "冷め" in r or "NG" in r or "危険" in r:
                col = "#ff3b3b"
            elif re.search(r"TOP\s*[0-9０-９]+|[0-9０-９]+選", r, re.I):
                col = "#ffd43b"
            elif idx > 0 and len(rows) >= 2:
                col = "#ffd43b"
            else:
                col = "#ffffff"
            gap = r_sz + 20
        im = render_japanese_line_rgba(
            r, font_path, r_sz,
            fill=col, stroke_fill="#05070b", stroke_width=sw,
            shadow_blur=12.0, shadow_offset=(0, 4), shadow_alpha=215, pad=14,
        )
        rendered.append((im, gap))

    total_h = sum(g for _, g in rendered)
    y_cur = max(210, min(1450 - total_h, 975 - total_h // 2))
    rgba = frame.convert("RGBA")
    max_im_w = max((im.width for im, _ in rendered), default=520)
    if stamp_txt:
        st_im = render_japanese_line_rgba(stamp_txt, font_path, 34, fill="#fff8eb", stroke_fill="#5c0808", stroke_width=0.0, shadow_blur=0.0, pad=6)
        sw_box, sh_box = st_im.width + 32, st_im.height + 16
        stamp_card = Image.new("RGBA", (sw_box + 16, sh_box + 16), (0, 0, 0, 0))
        sd = ImageDraw.Draw(stamp_card)
        sd.rounded_rectangle((6, 6, 6 + sw_box, 6 + sh_box), radius=8, fill=(198, 22, 22, 240), outline=(255, 224, 130, 245), width=3)
        stamp_card.alpha_composite(st_im, (6 + 16, 6 + 8))
        rot = stamp_card.rotate(6, expand=True, resample=Image.Resampling.BICUBIC)
        stamp_x = max(172, min(908 - rot.width, 540 - max_im_w // 2))
        rgba.alpha_composite(rot, (stamp_x, max(190, y_cur - rot.height + 8)))
    for im, gap in rendered:
        px = max(170, min(910 - im.width, 540 - im.width // 2))
        rgba.alpha_composite(im, (px, y_cur))
        y_cur += gap
    frame.paste(rgba.convert("RGB"))


@lru_cache(maxsize=24)
def _top_header_parts(variant: str, masthead: str, kicker: str, era: str) -> tuple[Image.Image, Image.Image]:
    """Return `(badge_layer, title_layer)` positioned strictly below TikTok's `y = 180` top tabs (`y >= 190`)."""
    badge_lay = Image.new("RGBA", (W, 470), (0, 0, 0, 0))
    title_lay = Image.new("RGBA", (W, 470), (0, 0, 0, 0))
    if variant == "kotoba":
        return badge_lay, title_lay
    d = ImageDraw.Draw(badge_lay)
    font_path = _pick_font_path("mincho")
    if variant == "showa_cinema":
        # showa_cinema v4.0: centered (cx=540, x < 914) Opening Nostalgia Poster Header shown ONLY on cover & Scene 1 (0..~4.2s)
        seal_txt = f"{kicker or '昭和レトロ'} ・ {era}" if era else (kicker or "昭和レトロ")
        seal_im = render_japanese_line_rgba(seal_txt, _pick_font_path("rounded"), 31, fill="#fff6db", stroke_fill="#3b160c", stroke_width=0.0, shadow_blur=0.0, pad=6)
        bw = min(716, seal_im.width + 36)
        bx0 = 540 - bw // 2
        d.rounded_rectangle((bx0, 194, bx0 + bw, 248), radius=12, fill=(168, 38, 24, 236), outline=(255, 220, 128, 225), width=2)
        badge_lay.alpha_composite(seal_im, (540 - seal_im.width // 2, 197))
        if masthead:
            rows = _wrap_japanese(masthead, max_chars=14, max_rows=2)
            sz = 54
            while sz > 36 and any(measure_text(r, font_path, sz) > 696 for r in rows):
                sz -= 2
            for idx, r in enumerate(rows):
                im = render_japanese_line_rgba(r.rstrip("。、"), font_path, sz, fill="#fff9eb" if idx == 0 else "#ffd966", stroke_fill="#140d07", stroke_width=7.2, shadow_blur=10.0, pad=12)
                tx = max(172, min(908 - im.width, 540 - im.width // 2))
                title_lay.alpha_composite(im, (tx, 258 + idx * (sz + 14)))
    else:  # otona v4.0 Centered Editorial Washi-Ivory Top Card (cx = 540, x = 172..908 < 920; shown on cover & Scene 1)
        card_x0, card_y0, card_x1 = 172, 194, 908
        card_h = 0
        if masthead:
            rows = _wrap_japanese(masthead, max_chars=14, max_rows=2)
            sz = 44
            while sz > 30 and any(measure_text(r, font_path, sz) > (card_x1 - card_x0 - 44) for r in rows):
                sz -= 2
            card_h = 32 + len(rows) * (sz + 12)
            td = ImageDraw.Draw(title_lay)
            td.rounded_rectangle((card_x0 + 3, card_y0 + 5, card_x1 + 3, card_y0 + card_h + 5), radius=16, fill=(0, 0, 0, 118))
            td.rounded_rectangle((card_x0, card_y0, card_x1, card_y0 + card_h), radius=16, fill=(250, 247, 240, 244), outline=(198, 186, 164, 255), width=3)
            td.line((card_x0 + 20, card_y0 + 8, card_x1 - 20, card_y0 + 8), fill=(184, 51, 26, 190), width=2)
            for idx, r in enumerate(rows):
                segs = []
                cols = ["#161822"] * len(r)
                for m in re.finditer(r"[「『][^」』]+[」』]|(?:50|60|40)代|[0-9０-９]+(?:選|つ|年|人|割|%|％)", r):
                    for ic in range(m.start(), m.end()):
                        cols[ic] = "#b8331a"
                if idx == 1 and all(c == "#161822" for c in cols):
                    cols = ["#b8331a"] * len(r)
                s0 = 0
                for ic in range(1, len(r) + 1):
                    if ic == len(r) or cols[ic] != cols[s0]:
                        segs.append((r[s0:ic], cols[s0]))
                        s0 = ic
                im = render_multicolor_line_rgba(tuple(segs) or ((r, "#161822"),), font_path, sz, stroke_fill="#faf7f0", stroke_width=0.0, shadow_blur=0.0, pad=6)
                tx = max(card_x0 + 12, min(card_x1 - 12 - im.width, 540 - im.width // 2))
                title_lay.alpha_composite(im, (tx, card_y0 + 14 + idx * (sz + 11)))
        if era:
            ev_sz = 23
            while ev_sz > 18 and measure_text(era, _pick_font_path("gothic"), ev_sz) > 688:
                ev_sz -= 1
            ev_im = render_japanese_line_rgba(era, _pick_font_path("gothic"), ev_sz, fill="#f8fafc", stroke_fill="#090d16", stroke_width=0.0, shadow_blur=0.0, pad=4)
            ew = min(736, ev_im.width + 32)
            ex0 = 540 - ew // 2
            ey = (card_y0 + card_h + 10) if card_h > 0 else 198
            d.rounded_rectangle((ex0, ey, ex0 + ew, ey + 40), radius=10, fill=(15, 23, 42, 228), outline=(212, 195, 163, 210), width=2)
            badge_lay.alpha_composite(ev_im, (540 - ev_im.width // 2, ey + (40 - ev_im.height) // 2))
    return badge_lay, title_lay


@lru_cache(maxsize=24)
def _otona_bottom_pill(takeaway: str) -> tuple[Image.Image, tuple[int, int]]:
    """Centered (cx = 540, x = 172..908 < 920) Bottom Washi-Ivory Takeaway Pill (`y = 1374..1438`) pinning the maxim."""
    clean = " ".join((takeaway or "").splitlines()).strip()
    if not clean:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0)), (172, 1374)
    font_path = _pick_font_path("mincho")
    sz = 30
    while sz > 20 and measure_text(clean, font_path, sz) > 684:
        sz -= 2
    txt_im = render_japanese_line_rgba(clean, font_path, sz, fill="#161822", stroke_fill="#faf7f0", stroke_width=0.0, shadow_blur=0.0, pad=6)
    pw = min(736, max(360, txt_im.width + 44))
    ph = 64
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=32, fill=(250, 247, 240, 242), outline=(184, 51, 26, 225), width=3)
    card.alpha_composite(txt_im, ((pw - txt_im.width) // 2, (ph - txt_im.height) // 2))
    x0 = max(172, min(908 - pw, 540 - pw // 2))
    return card, (x0, 1374)


def _top_header_layer(variant: str, masthead: str, kicker: str, era: str, title_alpha: float = 1.0) -> Image.Image:
    badge_lay, title_lay = _top_header_parts(variant, masthead, kicker, era)
    if variant == "kotoba" or title_alpha <= 0.01:
        return badge_lay
    out = badge_lay.copy()
    if title_alpha >= 0.99:
        out.alpha_composite(title_lay)
    else:
        faded_t = title_lay.copy()
        faded_t.putalpha(title_lay.getchannel("A").point(lambda v: round(v * title_alpha)))
        out.alpha_composite(faded_t)
    return out


def _build_shot_timeline(beats, photos, intervals, captions, kicker: str = ""):
    """Map every visual pick (`photo`) to its exact `[t_start, t_end]` interval across the full video."""
    shots = []
    cap_idx = 0
    from . import render as R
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


def _line_style_table(beats, release):
    """Build per-caption `(is_hook, fill_hex)` table aligned with `narration()` caption chunks."""
    from . import render as R
    extra = getattr(release, "extra", None) or {}
    yellows = extra.get("line_yellows") or ()
    strongs = extra.get("line_strongs") or ()
    variant = release.style
    out = []
    prev_rank = False
    for b_idx, beat in enumerate(beats):
        by = yellows[b_idx] if b_idx < len(yellows) else ()
        bs = strongs[b_idx] if b_idx < len(strongs) else ()
        for l_idx, ln in enumerate(beat.lines):
            is_y = l_idx < len(by) and bool(by[l_idx])
            is_s = l_idx < len(bs) and bool(bs[l_idx])
            is_hook = (variant == "kotoba" and b_idx == 0 and l_idx == 0)
            if variant == "kotoba":
                col = _kotoba_line_color(ln, is_y, is_s, prev_rank)
            elif variant == "showa_cinema":
                col = "#ffe066" if is_y else "#ffffff"
            else:
                col = "#f4c87a" if is_y else "#f8f5ef"
            is_cur_rank = bool(RANK_RE.search((ln or "").strip()))
            for _ in R.caption_chunks(ln):
                out.append((is_hook, col))
            prev_rank = is_cur_rank
    return out


def kotoba_v2_problems(data: dict, extra_caption: str = "") -> list[str]:
    """24/12/2026 locked `@kano_kotoba` v2.0 viral gates for Channel 12 (`style: "kotoba"`, active from `2026-12-28`)."""
    if data.get("style") != "kotoba" or data.get("trial"):
        return []
    d_str = data.get("date") if isinstance(data.get("date"), str) else ""
    if len(d_str) < 10 or d_str[:10] < KOTOBA_V2_FROM:
        return []

    problems: list[str] = []
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]

    # 1. Mandatory 2-4 row Poster Hook `masthead` (supports both TOP5/4選 listicles AND non-listicle contrast/deep-decode titles)
    mh = (data.get("masthead") or "").strip()
    mh_rows = [r.strip() for r in mh.splitlines() if r.strip()]
    title_is_list = bool(re.search(r"TOP\s*[0-9０-９]+|[0-9０-９]+選|ランキング|ワースト", str(data.get("title") or ""), re.I))
    if not (2 <= len(mh_rows) <= 4):
        problems.append(
            '"kotoba" v2.0 requires a 2–4 line Poster Hook "masthead" separated by "\\n" '
            '(e.g. "追われる女性と\\n都合のいい女性の\\n決定的な違い" or "大人の男の色気\\nTOP5") so Frame 0.0s shows a complete title poster'
        )
    else:
        for idx, r in enumerate(mh_rows, 1):
            if len(r) > 13:
                problems.append(f'"kotoba" v2.0 "masthead" line {idx} ({r!r}) must be <= 13 chars for giant poster type (got {len(r)})')
        if title_is_list and not re.search(r"TOP\s*[0-9０-９]+|[0-9０-９]+選|ランキング|ワースト|[0-9０-９]+段階", mh, re.I):
            problems.append('"kotoba" v2.0 listicle "masthead" must include its ranking/list badge (e.g. "TOP5", "5選", "4選")')

    # 2. Ultra-punchy card length (<= 32 chars) + TOP 5 / 4選 / 3段階 countdown curiosity + Scene 1 top-item teaser + >=1-min lock
    all_lines: list[tuple[int, int, str]] = []
    say_moras = 0
    for si, sc in enumerate(scenes, 1):
        for li, ln in enumerate(sc.get("lines") or [], 1):
            txt = (ln if isinstance(ln, str) else (ln.get("text") or "")).strip()
            all_lines.append((si, li, txt))
            if len(txt) > 32:
                problems.append(f'scene {si}, line {li}: "kotoba" v2.0 requires punchy lines <= 32 chars for 64px center box (got {len(txt)} chars)')
            if not isinstance(ln, dict) or not isinstance(ln.get("say"), str) or not ln["say"].strip() or PURE_SAY_BAD_RE.search(ln["say"]):
                problems.append(f'scene {si}, line {li}: "kotoba" v2.0 requires an explicit pure-kana "say" (no Kanji/ASCII digits/letters) for exact AivisSpeech pronunciation & >=60s mora lock')
            else:
                s_clean = re.sub(r"[\s、。！？!?「」『』（）()…・ー〜,\.\-]", "", ln["say"])
                say_moras += sum(0 if ch in "ゃゅょぁぃぅぇぉゎャュョァィゥェォヮ" else 1 for ch in s_clean) + ln["say"].count("ー")

    v4_kotoba = d_str[:10] >= "2026-12-29"
    pace = data.get("pace") if isinstance(data.get("pace"), dict) else {}
    spd = float(pace.get("speed", 0.96))
    lp = float(pace.get("line_pause", 0.0))
    sp = float(pace.get("scene_pause", 0.0))

    if len(scenes) < 6:
        problems.append(f'"kotoba" v2.0 requires >= 6 brisk scenes, got {len(scenes)}')
    min_kt_lines = 16 if (v4_kotoba and spd <= 1.18) else 18
    if len(all_lines) < min_kt_lines:
        problems.append(f'"kotoba" requires >= {min_kt_lines} ultra-short lines (<= 32 chars) for high-tempo TikTok retention, got {len(all_lines)}')

    tot_chars = sum(len(t) for _, _, t in all_lines)
    min_kt_chars = 390 if (v4_kotoba and spd <= 1.18) else 420
    min_kt_moras = 510 if (v4_kotoba and spd <= 1.18) else 560
    if tot_chars < min_kt_chars or say_moras < min_kt_moras:
        problems.append(
            f'"kotoba" 1-minute monetization lock requires >= {min_kt_chars} spoken chars and >= {min_kt_moras} pure-kana "say" moras '
            f'(got {tot_chars} chars, {say_moras} moras)'
        )

    blob = " ".join(t for _, _, t in all_lines)
    mh_is_list = title_is_list or bool(re.search(r"TOP\s*[0-9０-９]+|[0-9０-９]+選|ランキング|ワースト", mh, re.I))
    has_top5 = any(tok in blob for tok in ("第1位", "第１位", "1位", "１位", "第一位")) and any(
        tok in blob for tok in ("第3位", "第３位", "3位", "３位", "第5位", "5位")
    )
    has_4sen = any(tok in blob for tok in ("④", "4つ目", "４つ目", "第4位")) and any(tok in blob for tok in ("①", "1つ目", "１つ目"))
    has_3stage = any(tok in blob for tok in ("③", "3つ目", "一番深い", "最大の理由")) and any(tok in blob for tok in ("①", "1つ目"))
    has_contrast_arc = sum(
        1 for tok in ("一方で", "逆に", "違い", "しかし", "だが", "サイン", "なぜなら", "本命", "共通点", "やがて", "勘違い")
        if tok in blob
    ) >= 2
    if mh_is_list and not (has_top5 or has_4sen or has_3stage):
        problems.append(
            '"kotoba" v2.0 listicle requires structured progression (第5位→第1位, ①→④ 4選, or 1つ目→3つ目)'
        )
    elif not (has_top5 or has_4sen or has_3stage or has_contrast_arc):
        problems.append(
            '"kotoba" v2.0 requires either structured progression (TOP5 / 4選 / 3段階) or a clear psychological contrast arc (一方で / 逆に / 違い / サイン) — flat U70 moral essays are banned'
        )

    for u70_bad in KOTOBA_U70_ESSAY_BANNED:
        if u70_bad in ((data.get("title") or "") + " " + blob):
            problems.append(f'"kotoba" v2.0 bans elderly U70 sentimental essay motif {u70_bad!r} (focus on 32–55yo attraction, active psychology & inner voice)')
    for fab_bad in KOTOBA_FABLE_BANNED:
        if fab_bad in ((data.get("title") or "") + " " + blob):
            problems.append(f'"kotoba" v5.0 bans slow animal-fable openings {fab_bad!r} (open directly at 0.0s in a real adult Japanese household/relationship scene)')
    if d_str[:10] >= KOTOBA_V5_FROM and (tot_chars > 505 or say_moras > 635):
        problems.append(
            f'"kotoba" v5.0 tight 63–69s retention ceiling caps scripts at <= 505 chars and <= 635 moras '
            f'(prevents 90–120s completion-rate collapse; got {tot_chars} chars, {say_moras} moras)'
        )
    if len(re.findall(r"「[^」]{2,28}」", blob)) < 2:
        problems.append('"kotoba" v2.0 (@kano_kotoba / @true_minty law) requires >= 2 direct spoken inner-voice or dialogue quotes 「…」')
    if not any(pa in blob for pa in KOTOBA_PSYCH_ANCHORS):
        problems.append('"kotoba" v2.0 requires psychological / brain-hormone grounding (本音 / 心理 / 脳 / ドーパミン / PEA / 効果 / 本能 / 余裕)')

    # 3. Natural human cadence on v4.0 (aivis:まお/おちつき 1.14–1.16x with emotional 間 0.18–0.36s; backward-compatible for <= 2026-12-28)
    if v4_kotoba:
        if not (1.10 <= spd <= 1.19):
            problems.append(f'"kotoba" v4.0 requires natural intimate "pace.speed" in 1.10–1.19 (recommended 1.15; got {spd:g})')
        if not (0.15 <= lp <= 0.34) or not (0.24 <= sp <= 0.50):
            problems.append(
                f'"kotoba" v4.0 emotional 間 lock requires natural pauses ("line_pause" in 0.15–0.34, "scene_pause" in 0.24–0.50; '
                f'recommended 0.20 / 0.34, got {lp:g} / {sp:g})'
            )
    else:
        if not (1.12 <= spd <= 1.28):
            problems.append(f'"kotoba" v2.0 requires brisk TikTok "pace.speed" in 1.12–1.28 (got {spd:g}; slow 1.07x causes swipe-away)')
        if lp > 0.34 or sp > 0.50:
            problems.append(f'"kotoba" v2.0 requires controlled pauses ("line_pause" <= 0.34, "scene_pause" <= 0.50; got {lp:g} / {sp:g})')

    # 4. Psychological tension BGM (ban sleepy classical Bach / Satie / comedic flute)
    searches = data.get("searches") or []
    music_cfg = data.get("music")
    if not isinstance(music_cfg, dict) or not music_cfg.get("pick"):
        problems.append('"kotoba" v2.0 requires psychological tension BGM ("music", e.g. kagaku-scifi-tension.mp3)')
    else:
        mm = re.match(r"^([1-9][0-9]*)-([1-9][0-9]*)$", str(music_cfg.get("pick") or ""))
        if mm and int(mm[1]) <= len(searches):
            mq = str(searches[int(mm[1]) - 1]).lower()
            for bad_bgm in KOTOBA_BANNED_SLEEPY_BGM:
                if bad_bgm in mq:
                    problems.append(
                        f'"kotoba" v2.0 bans sleepy classical/comedic BGM {bad_bgm!r}; '
                        "use psychological suspense/tension BGM (e.g. kagaku-scifi-tension.mp3)"
                    )

    # 5. v4.1 (date >= 2026-12-30): 体言止め rank headers + です・ます body consistency, <=2-line cold cut after 第1位, K13 firewall & Upper-Third Framing
    if d_str[:10] >= KOTOBA_V4_1_FROM:
        full_kt = (data.get("title") or "") + " " + blob
        for ot_ov in KOTOBA_OTONA_OVERLAP:
            if ot_ov in full_kt:
                problems.append(f'"kotoba" v4.1 bans 50+ non-romantic retirement/friendship topic {ot_ov!r} (belongs to Channel 13 "otona")')
        for pr_cl in KOTOBA_PREACHY_CLOSERS:
            if pr_cl in blob:
                problems.append(f'"kotoba" v4.1 bans preachy self-help lecture closer {pr_cl!r} (cut sharply on a cold emotional truth)')
        if scenes and len(scenes[-1].get("lines") or []) > 2:
            problems.append(
                f'final scene: "kotoba" v4.1 requires a sharp 1–2 line cold paradox cut after the climax (got {len(scenes[-1].get("lines") or [])} lines)'
            )
        for si, li, txt in all_lines:
            stripped_t = re.sub(r"[。！？!?」』）)\s]+$", "", txt)
            no_quote_t = re.sub(r"[。！？!?」』）)\s]+$", "", re.sub(r"「[^」]*」", "", txt))
            if RANK_RE.search(txt):
                if stripped_t.endswith(("です", "ます", "でした", "ました")):
                    problems.append(
                        f'scene {si}, line {li}: "kotoba" v4.1 rank header must use crisp 体言止め noun ending instead of 〜です/〜ます ({txt!r})'
                    )
            elif no_quote_t.endswith(("だ", "である", "だった", "のだ", "終わる", "来る", "出る", "減る", "もったいない")):
                problems.append(
                    f'scene {si}, line {li}: "kotoba" v4.1 body lines must maintain calm です・ます register without abrupt 常体 drift ({txt!r})'
                )
        is_book_v5 = (
            str(data.get("kicker") or "").strip().lower() in ("book", "心理の窓", "心の処方箋")
            or any("book_base" in str(q).lower() for q in searches)
        )
        if data.get("stage") == "render" and not is_book_v5:
            for si, sc in enumerate(scenes, 1):
                raw_p = sc.get("photo") or []
                p_list = [raw_p] if isinstance(raw_p, dict) else (raw_p if isinstance(raw_p, list) else [])
                for pi, p_obj in enumerate(p_list, 1):
                    foc = p_obj.get("focus") if isinstance(p_obj, dict) else None
                    if isinstance(foc, (list, tuple)) and len(foc) == 2 and float(foc[1]) > 0.36:
                        problems.append(
                            f'scene {si}, picture {pi}: "kotoba" v4.1 Upper-Third Framing requires focus_y <= 0.36 '
                            f'so faces/hands stay in y=200..780 above the y=1075 caption box (got focus={list(foc)})'
                        )

    # 6. Interactive non-spoiler comment-magnet caption check
    if extra_caption:
        blocks = [b.strip() for b in re.split(r"\n[ \t　]*\n", extra_caption.strip()) if b.strip()]
        head_block = blocks[0] if blocks else ""
        if not any(m in head_block for m in ("？", "?", "👇", "数字だけ", "何個", "いくつ", "コメント")):
            problems.append(
                'caption: "kotoba" v2.0 caption must end its body lines with an interactive comment question '
                '(e.g. "何個当てはまった？数字だけでコメント教えて👇") instead of passively spoiling the script'
            )
    return problems


def encode_cinema_v3(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    variant = release.style
    duration = intervals[-1][1]
    raw_masthead = (release.masthead or "").strip()
    masthead_top = (raw_masthead or (beats[0].headline if beats else "") or "").strip()
    kicker_top = (release.kicker or "").strip()
    shots = _build_shot_timeline(beats, photos, intervals, captions, kicker=kicker_top)
    cap_styles = _line_style_table(beats, release)
    parallax_cache: dict = {}

    story_keywords = tuple(getattr(release, "keywords", ()) or ())
    story_has_book = (variant == "kotoba" and bool(shots) and _is_book_hook_photo(shots[0][2], kicker_top))
    book_cut_end = shots[0][1] if story_has_book else 0.0
    book_poster_title = raw_masthead or (beats[0].lines[0] if beats and beats[0].lines else "")

    def compose_at(moment: float, frame_idx: int) -> Image.Image:
        sh_i = 0
        for idx, sh in enumerate(shots):
            if moment >= sh[0] or idx == 0:
                sh_i = idx
            else:
                break
        t_a, t_b, ph, s_idx, p_i, beat = shots[sh_i]
        u = clamp((moment - t_a) / max(0.1, t_b - t_a))
        is_book_shot = (variant == "kotoba" and sh_i == 0 and _is_book_hook_photo(ph, kicker_top))
        if ph is not None:
            base = _render_photo_at(
                ph, parallax_cache, u, moment, sh_i, variant,
                book_title=book_poster_title if is_book_shot else "",
            )
        else:
            base = Image.new("RGB", (W, H), (16, 18, 26))

        if is_book_shot:
            frame = base.convert("RGB")
        else:
            frame = _grade_frame(base, variant, frame_idx, book_story=story_has_book)
            if story_has_book:
                frame = _apply_kotoba_warm_motes(frame, moment)

        if story_has_book:
            prev_is_book = (sh_i > 0 and (sh_i - 1) == 0 and _is_book_hook_photo(shots[sh_i - 1][2], kicker_top))
            prev_s_idx = shots[sh_i - 1][3] if sh_i > 0 else s_idx
            next_s_idx = shots[sh_i + 1][3] if (sh_i + 1) < len(shots) else s_idx
            # `@shinrinomado` 1:1 editing grammar:
            # - Scene 1 (Book Cover): held cleanly for the full spoken book-title sentence (~3.0s) with +24.5% push-in zoom, then 0.26s smooth dissolve into Scene 2
            # - Intra-scene angle cuts (Wide -> Medium -> Close-Up): crisp 0.08s cut (zero mushy ghosting)
            # - Inter-scene emotional turns (e.g. Dining Room -> Kitchen): smooth 0.46s Dip-to-Black (`暗転フェード`)
            book_tr = 0.26 if prev_is_book else 0.08
            if not is_book_shot and next_s_idx != s_idx and (t_b - moment) < 0.22:
                frame = _apply_dip_to_black(frame, ease(clamp(1.0 - (t_b - moment) / 0.22)))
            elif sh_i > 0 and not prev_is_book and prev_s_idx != s_idx and (moment - t_a) < 0.24:
                frame = _apply_dip_to_black(frame, ease(clamp(1.0 - (moment - t_a) / 0.24)))
            elif sh_i > 0 and (moment - t_a) < book_tr:
                p_ph = shots[sh_i - 1][2]
                if p_ph is not None:
                    prev_raw = _render_photo_at(
                        p_ph, parallax_cache, 1.0, moment, sh_i - 1, variant,
                        book_title=book_poster_title if prev_is_book else "",
                    )
                    if prev_is_book:
                        prev_frame = prev_raw.convert("RGB")
                    else:
                        prev_frame = _grade_frame(prev_raw, variant, max(0, frame_idx - 1), book_story=True)
                    frame = Image.blend(prev_frame, frame, ease(clamp((moment - t_a) / book_tr)))
        else:
            tr_dur = 0.20
            if sh_i > 0 and (moment - t_a) < tr_dur:
                pt_a, pt_b, p_ph, ps_idx, _, p_beat = shots[sh_i - 1]
                if p_ph is not None:
                    prev_raw = _render_photo_at(p_ph, parallax_cache, 1.0, moment, sh_i - 1, variant)
                    prev_frame = _grade_frame(prev_raw, variant, max(0, frame_idx - 1))
                    tr_u = clamp((moment - t_a) / tr_dur)
                    cut_kind = (beat.cut or "").strip() if ps_idx != s_idx else ""
                    if variant == "otona" and cut_kind in ("zoom", "slide", "flash"):
                        cut_kind = "fade"
                    if not cut_kind and ps_idx != s_idx and variant == "kotoba" and beat.lines and RANK_RE.search(str(beat.lines[0]).strip()):
                        cut_kind = "zoom"
                    if cut_kind == "zoom":
                        frame = optical_zoom_transition(prev_frame, frame, tr_u)
                    elif cut_kind == "slide":
                        frame = optical_whip_slide(prev_frame, frame, tr_u)
                    elif cut_kind != "hard":
                        frame = Image.blend(prev_frame, frame, ease(tr_u))
        otona_pill_on = False
        if variant == "showa_cinema":
            # Show Opening Poster Header ONLY during Scene 1 (0..scenes[0].end), fading out so body scenes keep faces 100% uncovered
            sc0_end = intervals[0][1] if intervals else 4.2
            if moment < sc0_end + 0.25:
                h_alpha = clamp((sc0_end + 0.25 - moment) / 0.30, 0.0, 1.0)
                hdr = _top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0)
                if h_alpha < 0.995:
                    hdr = hdr.copy()
                    hdr.putalpha(hdr.getchannel("A").point(lambda v: round(v * h_alpha)))
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(hdr, (0, 0))
                frame = rgba.convert("RGB")
        elif variant == "otona":
            # otona v4.0: Show Washi-Ivory Title Card ONLY during Opening Scene 1 (0..sc0_end) so middle scenes breathe cleanly;
            # keep compact survey citation pill whenever a scene explicitly carries `evidence`, and bring in the Bottom Washi
            # Takeaway Maxim Pill on the opening hook & final climax scene for high-Save bookmarking.
            sc0_end = intervals[0][1] if intervals else 4.5
            era_or_ev = (beat.evidence or beat.era or "").strip()
            rgba = frame.convert("RGBA")
            if moment < sc0_end + 0.25:
                h_alpha = clamp((sc0_end + 0.25 - moment) / 0.30, 0.0, 1.0)
                hdr = _top_header_layer(variant, masthead_top or kicker_top or "大人の人間心理", kicker_top, era_or_ev, title_alpha=1.0)
                if h_alpha < 0.995:
                    hdr = hdr.copy()
                    hdr.putalpha(hdr.getchannel("A").point(lambda v: round(v * h_alpha)))
                rgba.alpha_composite(hdr, (0, 0))
            elif era_or_ev:
                hdr_ev = _top_header_layer(variant, "", kicker_top, era_or_ev, title_alpha=1.0)
                rgba.alpha_composite(hdr_ev, (0, 0))
            last_sc_start = intervals[-1][0] if intervals else duration
            otona_pill_on = bool(kicker_top and len(kicker_top) >= 6 and (moment < sc0_end or moment >= last_sc_start))
            if otona_pill_on:
                b_pill, b_xy = _otona_bottom_pill(kicker_top)
                rgba.alpha_composite(b_pill, b_xy)
            frame = rgba.convert("RGB")
        elif variant != "kotoba":
            otona_pill_on = False
            hdr = _top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0)
            rgba = frame.convert("RGBA")
            rgba.alpha_composite(hdr, (0, 0))
            frame = rgba.convert("RGB")
        else:
            otona_pill_on = False

        if captions:
            c_i = 0
            for idx, cap in enumerate(captions):
                if moment >= cap.start or idx == 0:
                    c_i = idx
                if moment < cap.end:
                    break
            # Hold previous caption across short <=0.28s line_pause gaps in Book-Mode so text never blinks off for 1-2 frames
            if story_has_book and c_i > 0 and moment < captions[c_i].start:
                prev_c = captions[c_i - 1]
                if captions[c_i].start - prev_c.end <= 0.28 and prev_c.end > shots[0][1] + 0.05:
                    c_i = c_i - 1
            cap = captions[c_i]
            is_hook, fill_col = cap_styles[c_i] if c_i < len(cap_styles) else (False, "#ffffff")
            age = max(0.0, moment - cap.start)
            span = max(0.10, cap.end - cap.start)
            share = _read_share(getattr(cap, "marks", ()), clamp((age + 0.05) / span)) if moment < cap.end else 1.0
            if is_book_shot:
                pass  # vertical 縦書き book title already composited smoothly onto Shot 0 above
            elif is_hook and not story_has_book:
                hook_age = moment if raw_masthead else age
                _draw_center_hook(frame, cap.text, hook_age, poster_title=raw_masthead)
            elif story_has_book:
                if moment >= cap.start - 0.02 and moment <= cap.end + 0.28 and cap.end > book_cut_end + 0.05:
                    min_vis = max(0.0, book_cut_end - cap.start) if cap.start < book_cut_end else 0.0
                    _draw_book_story_caption(frame, cap.text, fill_col, age, keywords=story_keywords, span=span, min_visible_start=min_vis)
            else:
                _draw_glass_pill_caption(frame, cap.text, variant, fill_col, age, reveal_share=share, keywords=story_keywords, has_bottom_pill=otona_pill_on)
        return frame

    if story_has_book:
        # Capture cover.jpg near t=0.04s so the profile grid cover shows the full wide book + walnut desk + pen at 1.00x
        cover_t = 0.04
    elif variant == "kotoba":
        cover_t = min(0.45, (captions[0].end * 0.5) if captions else 0.45)
    else:
        cover_t = min(1.2, duration * 0.15)
    cover = compose_at(cover_t, 8)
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
            raise RuntimeError(f"FFmpeg encode failed for {variant}")


def stills_cinema_v3(beats, release, photos, out: Path) -> None:
    from . import render as R
    variant = release.style
    out.mkdir(parents=True, exist_ok=True)
    parallax_cache: dict = {}
    raw_masthead = (release.masthead or "").strip()
    masthead_top = (raw_masthead or (beats[0].headline if beats else "") or "").strip()
    kicker_top = (release.kicker or "").strip()
    story_keywords = tuple(getattr(release, "keywords", ()) or ())
    extra = getattr(release, "extra", None) or {}
    yellows = extra.get("line_yellows") or ()
    strongs = extra.get("line_strongs") or ()

    story_has_book = (
        variant == "kotoba"
        and bool((photos or {}).get(0))
        and _is_book_hook_photo(list((photos or {}).get(0))[0], kicker_top)
    )
    tiles = []
    global_shot = 0
    for s_idx, beat in enumerate(beats):
        sc_photos = list((photos or {}).get(s_idx) or [None])
        by = yellows[s_idx] if s_idx < len(yellows) else ()
        bs = strongs[s_idx] if s_idx < len(strongs) else ()
        for p_i, ph in enumerate(sc_photos):
            is_book_still = (variant == "kotoba" and s_idx == 0 and p_i == 0 and _is_book_hook_photo(ph, kicker_top))
            bk_title_still = (raw_masthead or (beats[0].lines[0] if beats and beats[0].lines else "")) if is_book_still else ""
            still_u = 0.0 if is_book_still else 0.5
            base = (
                _render_photo_at(ph, parallax_cache, still_u, global_shot * 2.5, global_shot, variant, book_title=bk_title_still)
                if ph is not None else Image.new("RGB", (W, H), (16, 18, 26))
            )
            frame = base.convert("RGB") if is_book_still else _grade_frame(base, variant, global_shot * 4, book_story=story_has_book)
            if story_has_book and not is_book_still:
                frame = _apply_kotoba_warm_motes(frame, global_shot * 1.4 + 0.5)
            otona_pill_still = False
            if variant == "showa_cinema":
                if s_idx == 0 and p_i == 0:
                    rgba = frame.convert("RGBA")
                    rgba.alpha_composite(_top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0), (0, 0))
                    frame = rgba.convert("RGB")
            elif variant == "otona":
                era_or_ev = (beat.evidence or beat.era or "").strip()
                rgba = frame.convert("RGBA")
                if s_idx == 0 and p_i == 0:
                    rgba.alpha_composite(_top_header_layer(variant, masthead_top or kicker_top or "大人の人間心理", kicker_top, era_or_ev, title_alpha=1.0), (0, 0))
                elif era_or_ev:
                    rgba.alpha_composite(_top_header_layer(variant, "", kicker_top, era_or_ev, title_alpha=1.0), (0, 0))
                otona_pill_still = bool(kicker_top and len(kicker_top) >= 6 and ((s_idx == 0 and p_i == 0) or s_idx == len(beats) - 1))
                if otona_pill_still:
                    b_pill, b_xy = _otona_bottom_pill(kicker_top)
                    rgba.alpha_composite(b_pill, b_xy)
                frame = rgba.convert("RGB")
            elif variant != "kotoba":
                otona_pill_still = False
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(_top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0), (0, 0))
                frame = rgba.convert("RGB")
            else:
                otona_pill_still = False
            l_idx = min(len(beat.lines) - 1, p_i) if beat.lines else 0
            txt = R.caption_chunks(beat.lines[l_idx])[0] if beat.lines else ""
            is_y = l_idx < len(by) and bool(by[l_idx])
            is_s = l_idx < len(bs) and bool(bs[l_idx])
            if variant == "kotoba" and s_idx == 0 and p_i == 0:
                if not is_book_still:
                    _draw_center_hook(frame, txt, 1.0, poster_title=raw_masthead)
            elif story_has_book:
                raw_line = beat.lines[l_idx] if beat.lines else txt
                clauses = [cl for ch in R.caption_chunks(raw_line) for cl in _split_book_breath_clauses(ch)]
                cl_idx = max(0, p_i - (1 if s_idx == 0 else 0))
                still_txt = clauses[min(len(clauses) - 1, cl_idx)] if clauses else txt
                _draw_book_story_caption(frame, still_txt, "#ffffff", 1.0, keywords=story_keywords, span=0.0)
            else:
                col = _kotoba_line_color(txt, is_y, is_s, False) if variant == "kotoba" else ("#ffe066" if (variant == "showa_cinema" and is_y) else "#ffffff")
                _draw_glass_pill_caption(frame, txt, variant, col, 1.0, keywords=story_keywords, has_bottom_pill=(variant == "otona" and otona_pill_still))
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
