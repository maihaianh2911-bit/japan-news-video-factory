"""Cinema v3.0 Full-Bleed Vertical Renderers for Channels 12 (`kotoba`), 13 (`otona`), and 6 (`showa_cinema`).

1. `kotoba` (Channel 12 — Marital & Family Inner-Voice Psychology, modeled 1:1 on `@kano_kotoba` 547.7K-view formula):
   - Full-bleed `1080x1920` (`9:16`) realistic warm Japanese family/couple cinematography (30fps `.mp4` or 2-layer 3D
     Parallax + organic handheld camera breathing; zero top banner clutter, zero segmented progress bars, zero thud SFX).
   - Opening Hook (`0.0s`, Scene 1 Line 1): Centered high-impact White/Crimson/Gold typography rendered via C++ Skia.
   - Body Beats (`10–32` chars): Sleek rounded dark translucent glass pill (`y_center = 1365`) with 3-color emotional coding:
     * Gold (`#ffd84d`): Rank headers (`第5位..第1位`) & spoken trigger lines (`"yellow": true`).
     * Crimson (`#ff4545`): Raw unspoken inner voice (`"strong": true` or standalone `「…」` inner-voice counter).
     * Pure White (`#ffffff`): Everyday context & warm closing family truth.

2. `otona` (Channel 13 — Adult Social Behavioral Psychology & Serene 50+ Solitude Cinema):
   - Replaces repetitive programmatic paper-cutout stickmen & `1/6` progress badges with serene `9:16` Japanese 50+
     everyday cinematography + floating `Shippori Mincho` literary header & translucent evening-ink subtitle card.

3. `showa_cinema` (Channel 6 — Shōwa Retro & Bubble Era `1955–1995` Full-Bleed Kodachrome Cinema):
   - Replaces cramped `570x570` WWII war-map box with full-bleed `9:16` warm 1975 Kodachrome film grading (preserving
     horizontal archival photos cleanly over a soft Kodachrome blurred backdrop when needed), top-left retro Shōwa era
     badge, and crisp Skia Mincho/Rounded subtitles highlighting Shōwa keywords & figures in nostalgic gold `#ffe066`.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from .skia_text import measure_text, optical_whip_slide, optical_zoom_transition, render_japanese_line_rgba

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
RANK_RE = re.compile(r"^(?:そして)?(?:第[0-9０-９一二三四五六七八九十]+位|[1-9１-９]つ目)")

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
    order = (
        (ROUNDED_FONT, BLACK_FONT, MINCHO_FONT)
        if prefer == "rounded"
        else (MINCHO_FONT, ROUNDED_FONT, BLACK_FONT)
    )
    for p in order:
        if p.is_file():
            return str(p)
    for sys_p in (FALLBACK_SERIF if prefer == "mincho" else FALLBACK_SANS, FALLBACK_SANS):
        if Path(sys_p).is_file():
            return sys_p
    return ""


def _wrap_japanese(text: str, max_chars: int = 16, max_rows: int = 3) -> list[str]:
    clean = (text or "").strip()
    if "\n" in clean:
        return [r.strip() for r in clean.splitlines() if r.strip()][:max_rows]
    if len(clean) <= max_chars:
        return [clean]
    rows: list[str] = []
    rem = clean
    while rem and len(rows) < max_rows:
        if len(rem) <= max_chars or len(rows) == max_rows - 1:
            rows.append(rem)
            break
        target = min(max_chars, max(6, round(len(rem) / (max_rows - len(rows)))))
        best = target
        for chars in ("、。」』）！？〜", "はがをにでとのもへや"):
            found = None
            for off in range(min(6, target - 3)):
                for cand in (target - off, target + off):
                    if 4 <= cand < len(rem) - 2 and rem[cand - 1] in chars and rem[cand] not in NO_HEAD and rem[cand - 1] not in NO_TAIL:
                        found = cand
                        break
                if found is not None:
                    break
            if found is not None:
                best = found
                break
        while best < len(rem) - 1 and rem[best] in NO_HEAD:
            best += 1
        while best > 3 and rem[best - 1] in NO_TAIL:
            best -= 1
        rows.append(rem[:best])
        rem = rem[best:]
    return rows


@lru_cache(maxsize=3)
def _cinema_shade(variant: str) -> Image.Image:
    """Smooth C1 lower/upper readability vignette keeping faces & central action 100% clear."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if variant == "kotoba":
            if y < 260:
                a = 68.0 * ((1.0 - y / 260.0) ** 1.6)
            elif y > 1060:
                t = min(1.0, (y - 1060.0) / 760.0)
                a = 152.0 * (t * t * (3.0 - 2.0 * t))
        elif variant == "otona":
            if y < 440:
                t = 1.0 - y / 440.0
                a = 148.0 * (t ** 1.4)
            elif y > 1080:
                t = min(1.0, (y - 1080.0) / 760.0)
                a = 166.0 * (t * t * (3.0 - 2.0 * t))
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


def _grade_frame(img: Image.Image, variant: str, frame_idx: int = 0) -> Image.Image:
    rgb = img.convert("RGB")
    if variant == "showa_cinema":
        # Subtle warm 1970s archival film print tone (preserve real monochrome/color photography without plastic saturation)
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
        # Natural warm Japanese domestic cinema tone + faint 35mm organic grain (zero glossy plastic boost)
        arr = np.asarray(rgb, dtype=np.float32)
        rng = np.random.default_rng(202612 + (frame_idx // 2) % 16)
        grain = rng.normal(0.0, 1.5, (H // 2, W // 2, 1)).astype(np.float32)
        g_full = (_cv2.resize(grain, (W, H), interpolation=_cv2.INTER_LINEAR)[..., None]
                  if _cv2 is not None else np.repeat(np.repeat(grain, 2, axis=0), 2, axis=1))
        rgb = Image.fromarray(np.clip(arr + g_full, 0, 255).astype(np.uint8))
        rgb = ImageEnhance.Color(ImageEnhance.Contrast(rgb).enhance(1.02)).enhance(1.01)
    else:  # otona
        # Calm evening NHK documentary tone
        rgb = ImageEnhance.Color(ImageEnhance.Contrast(rgb).enhance(1.03)).enhance(0.96)
    rgba = rgb.convert("RGBA")
    rgba.alpha_composite(_cinema_shade(variant))
    return rgba.convert("RGB")


def _render_photo_at(photo, parallax_cache: dict, u: float, moment: float, fallback_idx: int, variant: str) -> Image.Image:
    """Render moving clip or 2-layer 3D Parallax + subtle handheld camera breath to `1080x1920`."""
    mv = MOVE_MAP.get((getattr(photo, "move", "") or "").strip().lower()) or MOVES[fallback_idx % len(MOVES)]
    fx_x, fx_y = getattr(photo, "focus", (0.5, 0.38))

    # Subtle handheld 50mm lens breathing sway so no shot ever looks frozen
    breath_x = 0.008 * math.sin(moment * 1.35 + fallback_idx * 1.7)
    breath_y = 0.006 * math.cos(moment * 1.05 + fallback_idx * 2.3)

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

    # Preserve wide horizontal archival photos cleanly on showa_cinema when aspect > 1.28 or fit == "contain"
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
        bg.paste(fg, ((W - fg.width) // 2, max(250, (1320 - fg_h) // 2 + 120)))
        return bg

    p = ease(u)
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
    return raw_im.convert("RGB").resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def _kotoba_line_color(text: str, is_yellow: bool, is_strong: bool, prev_was_rank: bool) -> str:
    """3-color `@kano_kotoba` emotional coding: Gold (rank/trigger), Crimson (raw inner voice), White (context)."""
    t = (text or "").strip()
    if is_strong:
        return "#ff4545"
    if is_yellow or RANK_RE.search(t):
        return "#ffd84d"
    if (t.startswith("「") and t.endswith(("」", "」。"))) and not prev_was_rank:
        return "#ff4545"
    return "#ffffff"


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


@lru_cache(maxsize=192)
def _cached_glass_pill_rows(clean: str, variant: str, fill_hex: str):
    font_path = _pick_font_path("rounded" if variant == "kotoba" else "mincho")
    max_c = 13 if variant == "kotoba" else 14
    rows = tuple(_wrap_japanese(clean, max_chars=max_c, max_rows=3))
    base_sz = 56 if variant == "kotoba" else 52
    while base_sz > 38 and any(measure_text(r, font_path, base_sz) > 732 for r in rows):
        base_sz -= 2
    sw = 4.5 if variant == "kotoba" else 4.0
    pale_hex = "#bfc8d6" if fill_hex == "#ffffff" else ("#d9c47c" if fill_hex in ("#ffd84d", "#ffe066", "#f4c87a") else "#d98b8b")
    active_rows = tuple(
        render_japanese_line_rgba(
            r, font_path, base_sz,
            fill=fill_hex, stroke_fill="#06080c", stroke_width=sw,
            shadow_blur=6.0, shadow_offset=(0, 3), shadow_alpha=155, pad=12,
        )
        for r in rows
    )
    pale_rows = tuple(
        render_japanese_line_rgba(
            r, font_path, base_sz,
            fill=pale_hex, stroke_fill="#06080c", stroke_width=sw,
            shadow_blur=5.0, shadow_offset=(0, 3), shadow_alpha=125, pad=12,
        )
        for r in rows
    )
    return rows, base_sz, pale_rows, active_rows


def _draw_glass_pill_caption(frame: Image.Image, text: str, variant: str, fill_hex: str, age: float,
                             reveal_share: float = 1.0) -> None:
    """Draw centered translucent dark-glass rounded pill (`cx = 540`, `pill_w <= 792`, `x = 144..936`, `y <= 1455`)
    with smooth mora-synced karaoke sweep."""
    clean = (text or "").strip()
    if not clean:
        return
    rows, base_sz, pale_rows, active_rows = _cached_glass_pill_rows(clean, variant, fill_hex)
    max_rw = max(im.width for im in active_rows)
    line_step = base_sz + 18
    pill_w = min(792, max(360, max_rw + 56))
    pill_h = len(rows) * line_step + 38
    y_center = 1334

    pop = ease(min(1.0, max(0.0, age / 0.16)))
    y_shift = int(round(10 * (1.0 - pop)))
    x0 = (W - pill_w) // 2
    y0 = max(188, min(1456 - pill_h, y_center - pill_h // 2 + y_shift))

    pill_box = Image.new("RGBA", (pill_w, pill_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(pill_box)
    bg_alpha = int(round((196 if variant == "kotoba" else 186) * (0.35 + 0.65 * pop)))
    border_col = (
        (255, 86, 86, int(round(138 * pop))) if fill_hex == "#ff4545"
        else (255, 216, 77, int(round(130 * pop))) if fill_hex in ("#ffd84d", "#ffe066", "#f4c87a")
        else (255, 255, 255, int(round(62 * pop)))
    )
    d.rounded_rectangle((0, 0, pill_w - 1, pill_h - 1), radius=22, fill=(10, 12, 18, bg_alpha), outline=border_col, width=2)

    total_chars = max(1, sum(len(r) for r in rows))
    rem_chars = clamp(reveal_share) * total_chars
    cur_y = 15
    for r_str, p_im, a_im in zip(rows, pale_rows, active_rows):
        rx = max(6, (pill_w - a_im.width) // 2)
        n_c = max(1, len(r_str))
        if reveal_share >= 0.995 or rem_chars >= n_c:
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


def _draw_center_hook(frame: Image.Image, text: str, age: float) -> None:
    """0.0s `@kano_kotoba` centered White/Crimson/Gold hook typography (`cx = 540`, symmetric safe margins)."""
    font_path = _pick_font_path("rounded")
    rows = _wrap_japanese((text or "").strip().rstrip("。"), max_chars=11, max_rows=3)
    sz = 64
    while sz > 44 and any(measure_text(r, font_path, sz) > 748 for r in rows):
        sz -= 2
    pop = ease(min(1.0, max(0.0, age / 0.18)))
    step = sz + 22
    total_h = len(rows) * step
    y_start = 930 - total_h // 2 + int(round(16 * (1.0 - pop)))
    rgba = frame.convert("RGBA")
    for idx, r in enumerate(rows):
        col = "#ff4545" if ("「" in r or "」" in r or "冷め" in r or "NG" in r) else ("#ffd84d" if re.search(r"[0-9０-９]+選", r) else "#ffffff")
        im = render_japanese_line_rgba(r, font_path, sz, fill=col, stroke_fill="#05070b", stroke_width=7.0, shadow_blur=12.0, shadow_alpha=210, pad=16)
        px = (W - im.width) // 2
        rgba.alpha_composite(im, (px, y_start + idx * step))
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
        seal = kicker or "昭和レトロ"
        seal_im = render_japanese_line_rgba(seal, _pick_font_path("rounded"), 34, fill="#fff6db", stroke_fill="#3b160c", stroke_width=0.0, shadow_blur=0.0, pad=6)
        bw = seal_im.width + 36
        d.rounded_rectangle((46, 192, 46 + bw, 250), radius=11, fill=(168, 38, 24, 232), outline=(255, 220, 128, 220), width=2)
        badge_lay.alpha_composite(seal_im, (64, 196))
        if era:
            era_im = render_japanese_line_rgba(era, font_path, 32, fill="#ffe082", stroke_fill="#120b06", stroke_width=4.0, shadow_blur=6.0, pad=8)
            badge_lay.alpha_composite(era_im, (W - era_im.width - 44, 196))
        if masthead:
            rows = _wrap_japanese(masthead, max_chars=15, max_rows=2)
            sz = 54
            while sz > 38 and any(measure_text(r, font_path, sz) > 940 for r in rows):
                sz -= 2
            for idx, r in enumerate(rows):
                im = render_japanese_line_rgba(r, font_path, sz, fill="#fff9eb" if idx == 0 else "#ffd966", stroke_fill="#140d07", stroke_width=6.0, shadow_blur=10.0, pad=12)
                title_lay.alpha_composite(im, ((W - im.width) // 2, 264 + idx * (sz + 14)))
    else:  # otona
        if kicker:
            k_im = render_japanese_line_rgba(kicker, font_path, 32, fill="#f3cfa4", stroke_fill="#080b12", stroke_width=3.5, shadow_blur=6.0, pad=8)
            badge_lay.alpha_composite(k_im, ((W - k_im.width) // 2, 194))
        if masthead:
            rows = _wrap_japanese(masthead, max_chars=15, max_rows=2)
            sz = 52
            while sz > 38 and any(measure_text(r, font_path, sz) > 940 for r in rows):
                sz -= 2
            for idx, r in enumerate(rows):
                im = render_japanese_line_rgba(r, font_path, sz, fill="#f8f5ef" if idx == 0 else "#f4c87a", stroke_fill="#070a10", stroke_width=5.5, shadow_blur=10.0, pad=12)
                title_lay.alpha_composite(im, ((W - im.width) // 2, 248 + idx * (sz + 14)))
    return badge_lay, title_lay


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


def _build_shot_timeline(beats, photos, intervals, captions):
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
                col = "#ffe066" if (is_y or "「" in ln) else "#ffffff"
            else:
                col = "#f4c87a" if is_y else "#f8f5ef"
            is_cur_rank = bool(RANK_RE.search((ln or "").strip()))
            for _ in R.caption_chunks(ln):
                out.append((is_hook, col))
            prev_rank = is_cur_rank
    return out


def encode_cinema_v3(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    variant = release.style
    duration = intervals[-1][1]
    shots = _build_shot_timeline(beats, photos, intervals, captions)
    cap_styles = _line_style_table(beats, release)
    parallax_cache: dict = {}

    masthead_top = (release.masthead or (beats[0].headline if beats else "") or "").strip()
    kicker_top = (release.kicker or "").strip()

    def compose_at(moment: float, frame_idx: int) -> Image.Image:
        # Locate active shot
        sh_i = 0
        for idx, sh in enumerate(shots):
            if moment >= sh[0] or idx == 0:
                sh_i = idx
            else:
                break
        t_a, t_b, ph, s_idx, p_i, beat = shots[sh_i]
        u = clamp((moment - t_a) / max(0.1, t_b - t_a))
        if ph is not None:
            base = _render_photo_at(ph, parallax_cache, u, moment, sh_i, variant)
        else:
            base = Image.new("RGB", (W, H), (16, 18, 26))

        # Smooth optical transition from previous shot (0.20s)
        if sh_i > 0 and (moment - t_a) < 0.20:
            pt_a, pt_b, p_ph, ps_idx, _, p_beat = shots[sh_i - 1]
            if p_ph is not None:
                prev_im = _render_photo_at(p_ph, parallax_cache, 1.0, moment, sh_i - 1, variant)
                tr_u = clamp((moment - t_a) / 0.20)
                cut_kind = (beat.cut or "").strip() if ps_idx != s_idx else ""
                if cut_kind == "zoom":
                    base = optical_zoom_transition(prev_im, base, tr_u)
                elif cut_kind == "slide":
                    base = optical_whip_slide(prev_im, base, tr_u)
                elif cut_kind != "hard":
                    base = Image.blend(prev_im, base, ease(tr_u))

        frame = _grade_frame(base, variant, frame_idx)
        if variant != "kotoba":
            # Keep persistent top masthead/era anchor visible across all scenes on showa_cinema & otona
            hdr = _top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0)
            rgba = frame.convert("RGBA")
            rgba.alpha_composite(hdr, (0, 0))
            frame = rgba.convert("RGB")

        # Active caption
        if captions:
            c_i = 0
            for idx, cap in enumerate(captions):
                if moment >= cap.start or idx == 0:
                    c_i = idx
                if moment < cap.end:
                    break
            cap = captions[c_i]
            is_hook, fill_col = cap_styles[c_i] if c_i < len(cap_styles) else (False, "#ffffff")
            age = max(0.0, moment - cap.start)
            span = max(0.10, cap.end - cap.start)
            share = _read_share(getattr(cap, "marks", ()), clamp((age + 0.05) / span)) if moment < cap.end else 1.0
            if is_hook:
                _draw_center_hook(frame, cap.text, age)
            else:
                _draw_glass_pill_caption(frame, cap.text, variant, fill_col, age, reveal_share=share)
        return frame

    cover = compose_at(min(1.2, duration * 0.15), 12)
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
    masthead_top = (release.masthead or (beats[0].headline if beats else "") or "").strip()
    kicker_top = (release.kicker or "").strip()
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
            base = _render_photo_at(ph, parallax_cache, 0.5, global_shot * 2.5, global_shot, variant) if ph is not None else Image.new("RGB", (W, H), (16, 18, 26))
            frame = _grade_frame(base, variant, global_shot * 4)
            if variant != "kotoba":
                rgba = frame.convert("RGBA")
                rgba.alpha_composite(_top_header_layer(variant, masthead_top, kicker_top, beat.era or "", title_alpha=1.0), (0, 0))
                frame = rgba.convert("RGB")
            l_idx = min(len(beat.lines) - 1, p_i) if beat.lines else 0
            txt = R.caption_chunks(beat.lines[l_idx])[0] if beat.lines else ""
            is_y = l_idx < len(by) and bool(by[l_idx])
            is_s = l_idx < len(bs) and bool(bs[l_idx])
            if variant == "kotoba" and s_idx == 0 and p_i == 0:
                _draw_center_hook(frame, txt, 1.0)
            else:
                col = _kotoba_line_color(txt, is_y, is_s, False) if variant == "kotoba" else ("#ffe066" if (variant == "showa_cinema" and is_y) else "#ffffff")
                _draw_glass_pill_caption(frame, txt, variant, col, 1.0)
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
