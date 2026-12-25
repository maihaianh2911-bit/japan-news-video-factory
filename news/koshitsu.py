"""Channel 1 ("koshitsu"): Navy-Gold Archival Infographic Engine v2.0 (`docs/KENH-01-KOSHITSU-REKISHI.md`).

Built & locked on 25/12/2026 for `@user9702932172765` (Emperor, Imperial Household & Modern Japanese Power Behind Closed Doors):
- 100% authentic archival portraits, historical architecture/documents & public-domain footage (`0%` AI imagery, `0%` Sengoku).
- Strict TikTok Safe-Zone Geometry (`1080x1920 @ 30fps`):
    * Horizontal safe content band: `x = 64 .. 918` (`width = 854px`, `STAGE_CX = 491px` — 100% clear of `x = 930..1070` right buttons).
    * Tier 1 Editorial Header (`y = 180 .. 432` — strictly below TikTok `y = 180` top search bar):
      Gold vertical bar `▍` (`#e6c15a`, `8x32px`) + archival source tag (`<= 14 chars`) + Dynamic 2-line `ShipporiMinchoB1-ExtraBold`
      title (Row 1 Pure White `#ffffff`, Row 2 Imperial Gold `#ecd078`, `<= 18 chars` total) + `2px` metallic gold hairline (`y = 426`).
    * Tier 2 Central Archival Stage (`y = 450 .. 1244`) rotating 4 Python-rendered Card Architectures:
      1. `"duel"` (Card 1): Side-by-side 2-person confrontation + Cold Open active-speaker spotlight (`100%` bright + glowing
         `#e6c15a` gold border + live `「発言」` 3-bar gold waveform pulse vs `45%` dimmed listener) + animated gold relation arrow `───►`.
      2. `"profile"` (Card 2): 1-person archival dossier (`#05101d`) + animated council/peer hierarchy dot matrix (`● ● ● ● 🟡`)
         highlighting the protagonist's rank/outlier status (`最高齢`, `最年少`, `異例抜擢`...).
      3. `"quote_pause"` (Card 3): Tight expressive close-up portrait + overlapping left Navy-Gold accent box showing ONLY
         Speaker Name (Gold) + animated `・・・・・・` (or `<= 6-char` decisive phrase), zero long-sentence duplication.
      4. `"full"` (Card 4): Full-screen unframed archival photograph / public-domain film (`>= 30-35%` of scenes to break fixed-template
         CLT detection) + subtle place note + optional mid-video retention question box (`相談した相手は？` / `反対したのは誰？`).
    * Tier 3 Lower Subtitle Box (`y = 1280 .. 1442`, `x = 64 .. 918` — strictly above TikTok `y = 1480` bottom caption line):
      Deep Navy `#040e1b` (`opacity 0.94`) with `11px` left vertical gold bar `#e6c15a`, mora-timed short documentary beats
      (`9-16 chars/beat`, `~1.8-2.6s`) in crisp Gothic Bold with inline `#ecd078` gold highlights on years, ages, and quotes.
- Hard On-Screen Character Budget: Simultaneous editorial text across all 3 tiers is strictly `<= 50 characters` on every frame.
- Automatic Multi-Focal Portrait Reframing (`bust` -> `close` -> `eyes`) + Counter-moving Scene-Specific Archival Architecture Backdrops.
"""
from __future__ import annotations

from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from . import faces, skia_text
from .jp_wrap import atomic_phrases, split_balanced_rows

try:
    import cv2 as _cv2
except Exception:  # pragma: no cover
    _cv2 = None

W, H, FPS = 1080, 1920, 30
SAFE_L, SAFE_R = 64, 918
SAFE_W = SAFE_R - SAFE_L          # 854 px (strictly left of x = 930 TikTok right rail)
STAGE_CX = (SAFE_L + SAFE_R) // 2  # 491 px

HEADER_TOP = 182                  # Strictly below y = 180 TikTok top search bar
DIVIDER_Y = 426
STAGE_TOP, STAGE_BOT = 452, 1244
SUB_TOP, SUB_BOT = 1282, 1438     # Strictly above y = 1480 TikTok bottom caption zone

NAVY_BG = (5, 15, 28)
NAVY_BOX = (4, 14, 27)
NAVY_DOSSIER = (5, 16, 29)
GOLD_BAR = (230, 193, 90)         # #e6c15a
GOLD_TEXT = "#ecd078"
GOLD_BAR_HEX = "#e6c15a"
TAG_WHITE = "#eef3f9"
PURE_WHITE = "#ffffff"

ROOT = Path(__file__).resolve().parent.parent
MINCHO_PATH = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
GOTHIC_PATH = ROOT / "fonts" / "MPLUS1p-Black.ttf"
ROUNDED_PATH = ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"
FALLBACK_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FALLBACK_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

KOSHITSU_V2_FROM = "2026-12-28"
KOSHITSU_CARDS = ("duel", "profile", "quote_pause", "full")
KOSHITSU_CARD_KEYS = {
    "card", "cold_open",
    "left_pic", "left_role", "left_name", "left_crop",
    "right_pic", "right_role", "right_name", "right_crop",
    "pic", "pics", "bg_pic", "credit",
    "dots_total", "dots_active", "dot_label",
    "role", "name", "crop",
    "speaker", "accent",
    "arrow", "arrow_dir", "speakers",
    "place", "places", "question",
}

GLUED_QUOTE_TAIL_RE = re.compile(r"[」』]と[^、。]{0,14}(?:告げ|述べ|語り|言い|命じ|叱責|一喝|答え|話し|叫び|呟き|漏らし)")

SENGOKU_BANNED_TERMS = (
    "戦国時代", "戦国武将", "織田信長", "豊臣秀吉", "徳川家康", "本能寺の変",
    "関ヶ原の戦い", "武田信玄", "上杉謙信", "伊達政宗", "真田幸村", "明智光秀",
)
BANNED_KOSHITSU_BGM = ("owner-flute", "fluffing-a-duck", "satie-gymnopedie", "satie-gnossienne", "bach-prelude")
POST_HOOK_COMMENTARY_CLICHES = (
    "今から遡ること", "これは後に語られる", "まさに歴史が動いた瞬間", "若き日の決断であった",
)
GOLD_INLINE_RE = re.compile(
    r"「[^」]{1,12}」|『[^』]{1,12}』"
    r"|(?:明治|大正|昭和|平成|令和)[0-9０-９一二三四五六七八九十百]+年"
    r"|[0-9０-９]+(?:年|月|日|歳|時間|分|秒|人|回|度|％|%)"
)

# Subtle archival dust motes strictly inside safe stage band (x = 74..904, y = 440..1260)
_MOTE_RNG = np.random.default_rng(2026122501)
_ARCHIVAL_MOTES: tuple[tuple[float, float, float, float, float, float, int, float], ...] = tuple(
    (
        float(_MOTE_RNG.uniform(76.0, 898.0)),
        float(_MOTE_RNG.uniform(445.0, 1250.0)),
        float(_MOTE_RNG.uniform(11.0, 26.0)),
        float(_MOTE_RNG.uniform(6.0, 16.0)),
        float(_MOTE_RNG.uniform(0.5, 1.2)),
        float(_MOTE_RNG.uniform(0.0, math.tau)),
        int(_MOTE_RNG.choice((2, 3, 4))),
        float(_MOTE_RNG.uniform(0.12, 0.30)),
    )
    for _ in range(16)
)


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def _font_path(prefer: str = "mincho") -> str:
    order = (MINCHO_PATH, GOTHIC_PATH, ROUNDED_PATH) if prefer == "mincho" else (GOTHIC_PATH, ROUNDED_PATH, MINCHO_PATH)
    for p in order:
        if p.is_file():
            return str(p)
    for sp in (FALLBACK_SERIF if prefer == "mincho" else FALLBACK_SANS, FALLBACK_SANS):
        if Path(sp).is_file():
            return sp
    return ""


@lru_cache(maxsize=512)
def _line_sprite(
    text: str,
    prefer: str,
    size: int,
    fill: str = PURE_WHITE,
    stroke_width: float = 4.5,
    stroke_fill: str = "#030811",
    shadow_alpha: int = 165,
) -> Image.Image:
    clean = (text or "").strip()
    if not clean:
        return Image.new("RGBA", (8, max(8, size)), (0, 0, 0, 0))
    fp = _font_path(prefer)
    if fp:
        return skia_text.render_japanese_line_rgba(
            clean,
            fp,
            size,
            fill=fill,
            stroke_fill=stroke_fill,
            stroke_width=stroke_width,
            shadow_blur=6.0,
            shadow_offset=(0, 3),
            shadow_alpha=shadow_alpha,
            pad=14,
        )
    f = ImageFont.load_default()
    im = Image.new("RGBA", (max(16, len(clean) * size + 24), size + 24), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((12, 8), clean, font=f, fill=fill)
    return im


def _fit_sprite(
    text: str,
    prefer: str,
    start_size: int,
    min_size: int,
    max_w: int,
    fill: str = PURE_WHITE,
    stroke_width: float = 4.5,
    shadow_alpha: int = 165,
) -> Image.Image:
    sz = start_size
    sp = _line_sprite(text, prefer, sz, fill=fill, stroke_width=stroke_width, shadow_alpha=shadow_alpha)
    while sz > min_size and sp.width > max_w:
        sz -= 2
        sp = _line_sprite(text, prefer, sz, fill=fill, stroke_width=stroke_width, shadow_alpha=shadow_alpha)
    return sp


PUNCT_STRIP_RE = re.compile(r"[\s、，。．！？!?「」『』（）()【】・…―—-]+")


def _clean_char_count(s: str) -> int:
    return len(PUNCT_STRIP_RE.sub("", s or ""))


def _split_headline_two_rows(headline: str) -> tuple[str, str]:
    raw = (headline or "").strip()
    if not raw:
        return ("皇室と昭和の記録", "")
    if "\n" in raw:
        parts = [p.strip() for p in raw.splitlines() if p.strip()]
        if len(parts) >= 2:
            return parts[0], "".join(parts[1:])
        return parts[0], ""
    if len(raw) <= 9:
        return raw, ""
    rows = split_balanced_rows(raw, max_rows=2, max_chars_one=8, target_max_chars=9, strip_comma_at_break=True)
    if len(rows) >= 2:
        return rows[0], "".join(rows[1:])
    mid = len(raw) // 2
    return raw[:mid], raw[mid:]


def split_koshitsu_sub_chunks(line_text: str, max_chars: int = 22) -> list[str]:
    """Segment a Japanese sentence into natural clause-complete broadcast subtitle cards (`13-22` reading chars).

    Never chops short dialogue sentences (`<= 22` reading chars) in half and never leaves dangling modifier `の`
    or orphan `」と` fragments; splits long sentences strictly at commas `、` or natural clause boundaries.
    """
    clean = " ".join((line_text or "").strip().splitlines()).strip()
    if not clean:
        return []
    if _clean_char_count(clean) <= max_chars:
        return [clean]

    # 1. Prefer splitting at natural Japanese commas / sentence punctuation first
    clauses: list[str] = []
    cur = ""
    depth = 0
    for ch in clean:
        cur += ch
        if ch in "「『（(":
            depth += 1
        elif ch in "」』）)" and depth > 0:
            depth -= 1
        elif depth == 0 and ch in "、，。！？":
            clauses.append(cur)
            cur = ""
    if cur:
        clauses.append(cur)

    # Pack comma-separated clauses greedily up to max_chars (never leave a tiny <=5-char opener like "しかし、" flashing alone)
    packed: list[str] = []
    buf = ""
    for cl in clauses:
        if not buf:
            buf = cl
        elif _clean_char_count(buf + cl) <= max_chars or _clean_char_count(buf) <= 5:
            buf += cl
        else:
            packed.append(buf)
            buf = cl
    if buf:
        if packed and _clean_char_count(buf) <= 6 and _clean_char_count(packed[-1] + buf) <= max_chars + 3:
            packed[-1] += buf
        else:
            packed.append(buf)

    # 2. Only split an individual comma-less long clause (> max_chars) via balanced lexical tokens (avoiding trailing `の`)
    final_chunks: list[str] = []
    for seg in packed:
        if _clean_char_count(seg) <= max_chars + 1:
            final_chunks.append(seg)
            continue
        tokens = atomic_phrases(seg)
        if len(tokens) <= 1:
            final_chunks.append(seg)
            continue
        total_c = _clean_char_count(seg)
        n_parts = max(2, math.ceil(total_c / max(12, max_chars - 2)))
        target_c = total_c / n_parts
        sub_buf = ""
        made = 0
        for t_i, tok in enumerate(tokens):
            cand = sub_buf + tok
            rem_tokens = len(tokens) - (t_i + 1)
            # Never break right after adnominal `の` or bare quote-particle `」と` when avoidable
            bad_tail = sub_buf.endswith("の") or sub_buf.endswith(("」と", "』と"))
            if (
                sub_buf
                and not bad_tail
                and made < n_parts - 1
                and rem_tokens >= (n_parts - 1 - made)
                and (_clean_char_count(cand) > max_chars or (_clean_char_count(sub_buf) >= target_c and sub_buf[-1] in "はがをにでとへも、"))
            ):
                final_chunks.append(sub_buf)
                sub_buf = tok
                made += 1
            else:
                sub_buf = cand
        if sub_buf:
            if final_chunks and _clean_char_count(sub_buf) <= 5 and _clean_char_count(final_chunks[-1] + sub_buf) <= max_chars + 3:
                final_chunks[-1] += sub_buf
            else:
                final_chunks.append(sub_buf)

    return [c.strip() for c in final_chunks if c.strip()]


def _time_at_char_share(marks: tuple, start: float, end: float, share: float) -> float:
    """Map character fraction `share` in `[0, 1]` to exact timestamp `[start, end]` using VOICEVOX `Caption.marks`."""
    share = clamp(share)
    if end <= start:
        return start
    if not marks:
        return lerp(start, end, share)
    prev_s, prev_t = 0.0, 0.0
    for s_m, t_m in marks:
        if share <= s_m + 1e-6:
            span = max(1e-5, s_m - prev_s)
            u = clamp((share - prev_s) / span)
            t_rel = lerp(prev_t, t_m, u)
            return start + clamp(t_rel) * (end - start)
        prev_s, prev_t = s_m, t_m
    return end


def _expand_mora_sub_cues(beats, captions, intervals) -> list[dict]:
    """Expand line/caption intervals into tight `9-15 char` subtitle beats with scene & line provenance."""
    from . import render as R

    cues: list[dict] = []
    cap_cursor = 0
    for s_idx, beat in enumerate(beats):
        s_start, s_end = intervals[s_idx]
        for l_idx, line in enumerate(beat.lines):
            raw_chunks = R.caption_chunks(line)
            n_rc = max(1, len(raw_chunks))
            matched = captions[cap_cursor:cap_cursor + n_rc]
            cap_cursor += n_rc
            if not matched:
                l_dur = (s_end - s_start) / max(1, len(beat.lines))
                l_st = s_start + l_idx * l_dur
                sub_parts = split_koshitsu_sub_chunks(line)
                tot = max(1, sum(_clean_char_count(p) for p in sub_parts))
                cur = l_st
                for p in sub_parts:
                    nxt = cur + l_dur * (_clean_char_count(p) / tot)
                    cues.append({"start": cur, "end": nxt, "text": p, "scene": s_idx, "line": l_idx})
                    cur = nxt
                continue

            for cap in matched:
                flat = cap.text.replace("\n", "").strip()
                sub_parts = split_koshitsu_sub_chunks(flat, max_chars=22)
                if len(sub_parts) <= 1:
                    cues.append({
                        "start": cap.start,
                        "end": cap.end,
                        "text": flat,
                        "scene": s_idx,
                        "line": l_idx,
                    })
                    continue
                total_len = max(1, sum(len(p) for p in sub_parts))
                acc = 0
                for p_i, part in enumerate(sub_parts):
                    sh0 = acc / total_len
                    acc += len(part)
                    sh1 = 1.0 if p_i == len(sub_parts) - 1 else (acc / total_len)
                    t0 = _time_at_char_share(getattr(cap, "marks", ()), cap.start, cap.end, sh0)
                    t1 = _time_at_char_share(getattr(cap, "marks", ()), cap.start, cap.end, sh1)
                    if t1 <= t0 + 0.08:
                        t1 = min(cap.end, t0 + 0.12)
                    cues.append({
                        "start": t0,
                        "end": t1,
                        "text": part,
                        "scene": s_idx,
                        "line": l_idx,
                    })
    return cues


@lru_cache(maxsize=64)
def _detected_face_center(img_id: int, size: tuple[int, int], _img_ref_holder=None) -> tuple[float, float] | None:
    return None


_FACE_CACHE: dict[int, tuple[float, float, float] | None] = {}
_BACKDROP_CACHE: dict[int, Image.Image] = {}


def _detect_face_metrics(im: Image.Image) -> tuple[float, float, float] | None:
    """Return `(cx_norm, cy_norm, face_h_ratio)` from `faces.find` `(left, top, right, bottom)` in `0..1`."""
    key = id(im)
    if key not in _FACE_CACHE:
        try:
            found = faces.find(im)
            if found:
                left, top, right, bottom = found[0]
                cx = clamp((left + right) * 0.5, 0.20, 0.80)
                cy = clamp(top + (bottom - top) * 0.46, 0.12, 0.64)
                fh = clamp(bottom - top, 0.05, 0.85)
                _FACE_CACHE[key] = (cx, cy, fh)
            else:
                _FACE_CACHE[key] = None
        except Exception:
            _FACE_CACHE[key] = None
    return _FACE_CACHE[key]


def _smart_focus(photo, default_fy: float = 0.26) -> tuple[float, float]:
    fx, fy = getattr(photo, "focus", (0.5, default_fy)) or (0.5, default_fy)
    im = getattr(photo, "image", None)
    if im is None:
        return float(fx), float(fy)
    fm = _detect_face_metrics(im)
    if fm is not None:
        return fm[0], fm[1]
    if (fx, fy) == (0.5, 0.5):
        return 0.5, default_fy
    return float(fx), float(fy)


def _photo_frame_at(photo, u: float, dur: float = 4.0) -> Image.Image:
    if photo is None:
        return Image.new("RGB", (W, H), NAVY_BG)
    if getattr(photo, "clip", None) is not None:
        span = max(1.2, getattr(photo.clip, "length", lambda: dur)())
        return photo.clip.at(clamp(u) * min(dur, span)).convert("RGB")
    if getattr(photo, "footage", None) is not None:
        return photo.footage.at(clamp(u) * dur, dur).convert("RGB")
    return photo.image.convert("RGB")


def _crop_portrait_box(
    photo,
    box_w: int,
    box_h: int,
    u: float,
    crop_mode: str = "bust",
    pan_dir: int = 1,
) -> Image.Image:
    """Render an archival portrait into `(box_w, box_h)` with face-normalized bust framing and smooth push-in."""
    raw = _photo_frame_at(photo, u)
    iw, ih = raw.size
    fx, fy = _smart_focus(photo, default_fy=0.25)

    # Auto-normalize standing full-body archival portraits so face height matches bust portraits harmoniously
    auto_face_boost = 1.0
    im_ref = getattr(photo, "image", None)
    if im_ref is not None:
        fm = _detect_face_metrics(im_ref)
        if fm is not None:
            base_sc0 = max(box_w / max(1, iw), box_h / max(1, ih))
            rendered_face_share = (fm[2] * ih * base_sc0) / max(1.0, float(box_h))
            if rendered_face_share < 0.27:
                auto_face_boost = clamp(0.28 / max(0.08, rendered_face_share), 1.0, 1.45)

    p = ease(u)
    if crop_mode == "eyes":
        z0, z1 = 1.22, 1.30
        fy_adj = clamp(fy - 0.02, 0.10, 0.65)
    elif crop_mode == "close":
        z0, z1 = 1.12, 1.19
        fy_adj = clamp(fy - 0.01, 0.11, 0.68)
    else:
        z0, z1 = 1.02, 1.08
        fy_adj = clamp(fy, 0.11, 0.72)

    zoom = lerp(z0, z1, p) * auto_face_boost
    base_scale = max(box_w / max(1, iw), box_h / max(1, ih)) * zoom
    cw = min(float(iw), box_w / max(1e-5, base_scale))
    ch = min(float(ih), box_h / max(1e-5, base_scale))

    drift_x = 0.016 * pan_dir * (p - 0.5)
    # Place face center right at horizontal 50% and vertical ~38% of portrait window so hats/crowns & collars stay intact
    x0 = clamp(fx * iw - cw * 0.5 + drift_x * cw, 0.0, max(0.0, iw - cw))
    y0 = clamp(fy_adj * ih - ch * 0.38, 0.0, max(0.0, ih - ch))
    cropped = raw.resize((box_w, box_h), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    return ImageEnhance.Contrast(cropped).enhance(1.04)


@lru_cache(maxsize=8)
def _mote_sprite(radius: int) -> Image.Image:
    sz = radius * 6 + 4
    c = sz * 0.5
    yy, xx = np.mgrid[0:sz, 0:sz].astype(np.float32)
    d2 = ((xx - c) ** 2 + (yy - c) ** 2) / max(1.0, float(radius * radius))
    alpha = np.clip(np.exp(-0.5 * d2 * 1.4) * 255.0, 0.0, 255.0).astype(np.uint8)
    rgba = np.zeros((sz, sz, 4), dtype=np.uint8)
    rgba[..., 0] = 236
    rgba[..., 1] = 208
    rgba[..., 2] = 128
    rgba[..., 3] = alpha
    return Image.fromarray(rgba, "RGBA")


@lru_cache(maxsize=64)
def _mote_alpha_sprite(radius: int, alpha_pct: int) -> Image.Image:
    base = _mote_sprite(radius)
    arr = np.array(base, dtype=np.uint8, copy=True)
    arr[..., 3] = (arr[..., 3].astype(np.float32) * (alpha_pct / 100.0)).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


@lru_cache(maxsize=2)
def _full_bleed_shade() -> Image.Image:
    """Smooth C1 top/bottom dark-navy editorial shade for Card 4 (`full`) keeping center `y = 465..1215` bright
    while guaranteeing 100% header contrast even over bright white archival sky/curtains."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        if y < 456:
            t = clamp((456.0 - y) / 456.0)
            a = 52.0 + 188.0 * (t ** 0.85)
        elif y > 1175:
            t = clamp((y - 1175.0) / 745.0)
            a = 224.0 * (t * t * (3.0 - 2.0 * t))
        else:
            a = 18.0
        px[0, y] = int(round(clamp(a, 0.0, 242.0)))
    veil = Image.new("RGBA", (W, H), (4, 12, 23, 255))
    veil.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return veil


def _cached_oversized_backdrop(bg_photo) -> Image.Image | None:
    """Pre-blur & Navy-grade static archival backdrop once at `1.16x` (`1252x2228`) for 10x faster 30fps encoding."""
    if bg_photo is None:
        return None
    if getattr(bg_photo, "clip", None) is not None or getattr(bg_photo, "footage", None) is not None:
        return None
    im = getattr(bg_photo, "image", None)
    if im is None:
        return None
    key = id(im)
    if key not in _BACKDROP_CACHE:
        tw, th = int(round(W * 1.16)), int(round(H * 1.16))
        rw, rh = im.size
        mx, my = int(round(rw * 0.03)), int(round(rh * 0.03))
        trimmed = im.convert("RGB").crop((mx, my, max(mx + 16, rw - mx), max(my + 16, rh - my)))
        sw, sh = trimmed.size
        sc = max(tw / max(1, sw), th / max(1, sh))
        nw, nh = max(tw, int(round(sw * sc))), max(th, int(round(sh * sc)))
        scaled = trimmed.resize((nw, nh), Image.Resampling.BICUBIC)
        ox, oy = (nw - tw) // 2, int((nh - th) * 0.38)
        cropped = scaled.crop((ox, oy, ox + tw, oy + th)).filter(ImageFilter.GaussianBlur(radius=5.4))
        arr = np.asarray(cropped, dtype=np.float32)
        navy = np.array([5.0, 15.0, 28.0], dtype=np.float32)[None, None, :]
        mixed = np.clip(arr * 0.24 + navy * 0.76, 0.0, 255.0).astype(np.uint8)
        _BACKDROP_CACHE[key] = Image.fromarray(mixed, "RGB")
    return _BACKDROP_CACHE[key]


def _render_archival_backdrop(bg_photo, u: float, moment: float, scene_idx: int) -> Image.Image:
    """Scene-specific historical architecture/document backdrop (`depth blur 5px` + `#050f1c` 76% wash + counter-pan)."""
    p = ease(u)
    pre = _cached_oversized_backdrop(bg_photo)
    if pre is not None:
        pw, ph = pre.size
        z = lerp(1.00, 0.91, p) if scene_idx % 2 == 0 else lerp(0.91, 1.00, p)
        cw, ch = min(pw, W / z), min(ph, H / z)
        pan_u = (1.0 - p) if scene_idx % 2 == 0 else p
        x0 = clamp((pw - cw) * pan_u, 0.0, max(0.0, pw - cw))
        y0 = clamp((ph - ch) * lerp(0.35, 0.65, p), 0.0, max(0.0, ph - ch))
        canvas = pre.resize((W, H), Image.Resampling.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
    else:
        raw = _photo_frame_at(bg_photo, 1.0 - clamp(u), dur=6.0)
        iw, ih = raw.size
        zoom = lerp(1.13, 1.05, p) if scene_idx % 2 == 0 else lerp(1.05, 1.13, p)
        sc = max(W / max(1, iw), H / max(1, ih)) * zoom
        cw, ch = min(float(iw), W / sc), min(float(ih), H / sc)
        pan_u = (1.0 - p) if scene_idx % 2 == 0 else p
        x0 = clamp((iw - cw) * lerp(0.32, 0.68, pan_u), 0.0, max(0.0, iw - cw))
        y0 = clamp((ih - ch) * 0.38, 0.0, max(0.0, ih - ch))
        bg = raw.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).filter(ImageFilter.GaussianBlur(radius=5.2))
        arr = np.asarray(bg, dtype=np.float32)
        navy = np.array([5.0, 15.0, 28.0], dtype=np.float32)[None, None, :]
        canvas = Image.fromarray(np.clip(arr * 0.24 + navy * 0.76, 0.0, 255.0).astype(np.uint8), "RGB").convert("RGBA")

    # Subtle soft bokeh archival dust motes strictly inside safe stage area (zero per-frame numpy allocation)
    span_y = 790.0
    for mx0, my0, vy, amp, freq, ph_a, rad, peak_a in _ARCHIVAL_MOTES:
        my = 445.0 + ((my0 - 445.0 - vy * moment) % span_y)
        mx = clamp(mx0 + math.sin(moment * freq + ph_a) * amp, 72.0, 902.0)
        tw = 0.65 + 0.35 * math.sin(moment * (freq * 1.7) + ph_a)
        a_pct = max(4, min(32, int(round(100.0 * clamp(peak_a * tw, 0.04, 0.32)))))
        sp = _mote_alpha_sprite(rad, a_pct)
        canvas.alpha_composite(sp, (int(round(mx)) - sp.width // 2, int(round(my)) - sp.height // 2))

    return canvas


def _draw_header(canvas: Image.Image, tag_text: str, headline: str, intro_u: float = 1.0) -> None:
    """Tier 1 Header (`y = 182 .. 432`, `x = 64 .. 918`): Gold `▍` source tag + 2-line White/Gold Mincho title + gold rule."""
    d = ImageDraw.Draw(canvas, "RGBA")
    u = ease(clamp(intro_u))
    slide_dx = int(round(14 * (1.0 - u)))

    # 1. Source tag bar `▍` at y = 186..218
    tag_clean = (tag_text or "歴史資料・記録").strip()
    d.rectangle((SAFE_L, HEADER_TOP + 4, SAFE_L + 8, HEADER_TOP + 36), fill=(*GOLD_BAR, 255))
    tag_sp = _fit_sprite(tag_clean, "gothic", 29, 22, SAFE_W - 26, fill=TAG_WHITE, stroke_width=3.6)
    canvas.alpha_composite(tag_sp, (SAFE_L + 16 + slide_dx, HEADER_TOP - 8))

    # 2. Dynamic 2-line Shippori Mincho ExtraBold Headline (Row 1 White #ffffff, Row 2 Gold #ecd078)
    row1, row2 = _split_headline_two_rows(headline)
    r1_sp = _fit_sprite(row1, "mincho", 62, 42, SAFE_W, fill=PURE_WHITE, stroke_width=5.2)
    canvas.alpha_composite(r1_sp, (SAFE_L - 10 + slide_dx, 222))
    if row2:
        r2_sp = _fit_sprite(row2, "mincho", 62, 42, SAFE_W, fill=GOLD_TEXT, stroke_width=5.2)
        canvas.alpha_composite(r2_sp, (SAFE_L - 10 + slide_dx, 304))

    # 3. Hairline metallic gold divider at y = 426 (strictly inside SAFE_L..SAFE_R)
    rule_w = int(round(SAFE_W * lerp(0.35, 1.0, u)))
    d.rectangle((SAFE_L, DIVIDER_Y, SAFE_L + rule_w, DIVIDER_Y + 2), fill=(230, 193, 90, 212))


def _draw_speaking_badge(canvas: Image.Image, x0: int, y0: int, moment: float) -> None:
    """Crisp Navy-Gold live speech indicator (`発言` + 3-bar animated gold waveform) on active Cold Open speaker."""
    bw, bh = 112, 40
    pill = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill, "RGBA")
    pd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=8, fill=(4, 14, 27, 236), outline=(*GOLD_BAR, 245), width=2)
    # 3-bar animated gold waveform on left
    for b_i in range(3):
        amp = 0.38 + 0.62 * abs(math.sin(moment * 9.5 + b_i * 1.15))
        bar_h = max(6, int(round(22 * amp)))
        bx = 12 + b_i * 8
        by0 = (bh - bar_h) // 2
        pd.rounded_rectangle((bx, by0, bx + 4, by0 + bar_h), radius=2, fill=(236, 208, 120, 255))
    lbl = _fit_sprite("発言", "gothic", 22, 18, 72, fill=GOLD_TEXT, stroke_width=2.5)
    pill.alpha_composite(lbl, (34, (bh - lbl.height) // 2 - 1))
    canvas.alpha_composite(pill, (x0 + 12, y0 + 12))


def _draw_gold_arrow(
    canvas: Image.Image,
    label: str,
    direction: str,
    progress: float,
) -> None:
    """Animated metallic gold relation arrow (`───►` / `◄───` / `◄──►`) + centered Navy-Gold keyword pill."""
    u = ease(clamp(progress))
    ay = 1158
    x_start, x_end = SAFE_L + 64, SAFE_R - 64
    span = int(round((x_end - x_start) * lerp(0.25, 1.0, u)))
    d = ImageDraw.Draw(canvas, "RGBA")

    if direction == "left":
        xa, xb = x_end - span, x_end
    else:
        xa, xb = x_start, x_start + span

    # Outer glow + crisp gold shaft
    d.line((xa, ay, xb, ay), fill=(230, 193, 90, 80), width=10)
    d.line((xa, ay, xb, ay), fill=(230, 193, 90, 248), width=4)

    if direction in ("right", "both"):
        d.polygon([(xb + 14, ay), (xb - 10, ay - 12), (xb - 10, ay + 12)], fill=(236, 208, 120, 255))
    if direction in ("left", "both"):
        d.polygon([(xa - 14, ay), (xa + 10, ay - 12), (xa + 10, ay + 12)], fill=(236, 208, 120, 255))

    clean_lbl = (label or "").strip()
    if clean_lbl:
        sp = _fit_sprite(clean_lbl, "gothic", 30, 22, 380, fill=GOLD_TEXT, stroke_width=3.6)
        pw = min(420, max(168, sp.width + 32))
        ph = 54
        px0 = STAGE_CX - pw // 2
        py0 = ay - ph // 2
        d.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=10, fill=(4, 14, 27, 244), outline=(*GOLD_BAR, 225), width=2)
        canvas.alpha_composite(sp, (STAGE_CX - sp.width // 2, py0 + (ph - sp.height) // 2 - 2))


def _render_card_duel(
    canvas: Image.Image,
    k_spec: dict,
    sc_photos: list,
    u: float,
    moment: float,
    active_side: str,
    left_crop: str,
    right_crop: str,
) -> None:
    """Card 1 (`duel`): 2 side-by-side archival portraits + nameplates + Cold Open spotlight or relation arrow."""
    lp_i = int(k_spec.get("left_pic", 0))
    rp_i = int(k_spec.get("right_pic", min(1, max(0, len(sc_photos) - 1))))
    l_photo = sc_photos[lp_i] if 0 <= lp_i < len(sc_photos) else None
    r_photo = sc_photos[rp_i] if 0 <= rp_i < len(sc_photos) else l_photo

    card_w, card_h = 408, 620
    name_h = 124
    img_h = card_h - name_h
    lx0, rx0 = SAFE_L, SAFE_R - card_w   # 64 and 510 -> right edge 918!
    cy0 = 464

    sides = (
        ("left", lx0, l_photo, k_spec.get("left_role", ""), k_spec.get("left_name", ""), left_crop, 1),
        ("right", rx0, r_photo, k_spec.get("right_role", ""), k_spec.get("right_name", ""), right_crop, -1),
    )
    d = ImageDraw.Draw(canvas, "RGBA")

    for side_key, x0, ph, role_txt, name_txt, c_mode, p_dir in sides:
        is_speaking = active_side == side_key
        is_dimmed = active_side in ("left", "right") and not is_speaking

        # Drop shadow
        d.rounded_rectangle((x0 + 4, cy0 + 8, x0 + card_w + 4, cy0 + card_h + 8), radius=10, fill=(0, 0, 0, 145))

        # Portrait image crop
        port = _crop_portrait_box(ph, card_w, img_h, u, crop_mode=c_mode, pan_dir=p_dir).convert("RGBA")
        if is_dimmed:
            veil = Image.new("RGBA", (card_w, img_h), (4, 10, 20, 142))  # ~45% brightness retention
            port = Image.alpha_composite(port, veil)
        canvas.alpha_composite(port, (x0, cy0))

        # Nameplate (`#05101d`)
        ny0 = cy0 + img_h
        plate_alpha = 210 if is_dimmed else 246
        d.rectangle((x0, ny0, x0 + card_w, cy0 + card_h), fill=(*NAVY_DOSSIER, plate_alpha))
        d.line((x0, ny0, x0 + card_w, ny0), fill=(230, 193, 90, 95 if is_dimmed else 210), width=2)

        if role_txt:
            r_col = "#8d8258" if is_dimmed else GOLD_TEXT
            r_sp = _fit_sprite(str(role_txt), "gothic", 25, 19, card_w - 24, fill=r_col, stroke_width=3.0)
            canvas.alpha_composite(r_sp, (x0 + (card_w - r_sp.width) // 2, ny0 + 4))
        if name_txt:
            n_col = "#9aa5b4" if is_dimmed else PURE_WHITE
            n_sp = _fit_sprite(str(name_txt), "mincho", 44, 30, card_w - 20, fill=n_col, stroke_width=4.2)
            canvas.alpha_composite(n_sp, (x0 + (card_w - n_sp.width) // 2, ny0 + (44 if role_txt else 24)))

        # Outer border & active spotlight glow
        if is_speaking:
            for glow_pad, glow_a in ((6, 46), (3, 95)):
                d.rounded_rectangle(
                    (x0 - glow_pad, cy0 - glow_pad, x0 + card_w + glow_pad, cy0 + card_h + glow_pad),
                    radius=10,
                    outline=(236, 208, 120, glow_a),
                    width=3,
                )
            d.rounded_rectangle((x0, cy0, x0 + card_w, cy0 + card_h), radius=8, outline=(*GOLD_BAR, 255), width=4)
            _draw_speaking_badge(canvas, x0, cy0, moment)
        elif is_dimmed:
            d.rounded_rectangle((x0, cy0, x0 + card_w, cy0 + card_h), radius=8, outline=(88, 108, 134, 130), width=1)
        else:
            d.rounded_rectangle((x0, cy0, x0 + card_w, cy0 + card_h), radius=8, outline=(*GOLD_BAR, 215), width=2)

    # Show animated gold relation arrow whenever narrator speaks ("both") or arrow text is given outside Cold Open solo lines
    arrow_lbl = (k_spec.get("arrow") or "").strip()
    if active_side == "both" and (arrow_lbl or not k_spec.get("cold_open")):
        _draw_gold_arrow(
            canvas,
            arrow_lbl,
            str(k_spec.get("arrow_dir") or "right"),
            progress=min(1.0, u * 2.2 + 0.15),
        )


def _render_card_profile(
    canvas: Image.Image,
    k_spec: dict,
    sc_photos: list,
    u: float,
    moment: float,
    crop_mode: str,
) -> None:
    """Card 2 (`profile`): Left 45% Navy dossier + animated council dot matrix (`● ● ● 🟡`), Right 55% portrait."""
    p_i = int(k_spec.get("pic", 0))
    photo = sc_photos[p_i] if 0 <= p_i < len(sc_photos) else None

    cy0, ch = 466, 744
    lw = 374
    lx0 = SAFE_L                  # 64..438
    rx0 = lx0 + lw + 16           # 454..918 (rw = 464)
    rw = SAFE_R - rx0

    d = ImageDraw.Draw(canvas, "RGBA")
    d.rounded_rectangle((lx0 + 4, cy0 + 8, lx0 + lw + 4, cy0 + ch + 8), radius=10, fill=(0, 0, 0, 145))
    d.rounded_rectangle((rx0 + 4, cy0 + 8, rx0 + rw + 4, cy0 + ch + 8), radius=10, fill=(0, 0, 0, 145))

    # 1. Right 55% Archival Portrait
    port = _crop_portrait_box(photo, rw, ch, u, crop_mode=crop_mode, pan_dir=1).convert("RGBA")
    canvas.alpha_composite(port, (rx0, cy0))
    d.rounded_rectangle((rx0, cy0, rx0 + rw, cy0 + ch), radius=8, outline=(*GOLD_BAR, 232), width=3)

    # 2. Left 45% Navy Archival Dossier
    d.rounded_rectangle((lx0, cy0, lx0 + lw, cy0 + ch), radius=8, fill=(*NAVY_DOSSIER, 240), outline=(230, 193, 90, 185), width=2)

    credit = (k_spec.get("credit") or "国立国会図書館蔵").strip()
    c_sp = _fit_sprite(credit, "gothic", 21, 17, lw - 32, fill="#9cb2cc", stroke_width=2.4)
    canvas.alpha_composite(c_sp, (lx0 + 16, cy0 + 18))
    d.line((lx0 + 20, cy0 + 66, lx0 + lw - 20, cy0 + 66), fill=(230, 193, 90, 82), width=1)

    # Animated Hierarchy Dot Matrix (`● ● ● ● 🟡`)
    tot = max(2, min(12, int(k_spec.get("dots_total") or 6)))
    act = max(1, min(tot, int(k_spec.get("dots_active") or tot))) - 1
    per_row = min(5, tot) if tot <= 5 else min(6, math.ceil(tot / 2))
    n_rows = math.ceil(tot / per_row)
    dot_r = 16 if per_row <= 5 else 14
    step_x = 54 if per_row <= 5 else 46
    reveal_n = max(1, int(round(tot * clamp(u * 2.6 + 0.25))))

    matrix_cy = cy0 + 245
    for idx in range(tot):
        r_i, c_i = divmod(idx, per_row)
        row_cnt = min(per_row, tot - r_i * per_row)
        row_w = (row_cnt - 1) * step_x
        dx = lx0 + lw // 2 - row_w // 2 + c_i * step_x
        dy = matrix_cy + (r_i - (n_rows - 1) * 0.5) * 52
        if idx >= reveal_n:
            d.ellipse((dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r), fill=(24, 38, 56, 150), outline=(66, 86, 112, 140), width=2)
        elif idx == act:
            pulse = 4 + int(round(3 * abs(math.sin(moment * 4.2))))
            d.ellipse((dx - dot_r - pulse, dy - dot_r - pulse, dx + dot_r + pulse, dy + dot_r + pulse),
                      outline=(236, 208, 120, 135), width=3)
            d.ellipse((dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r), fill=(236, 208, 120, 255), outline=(255, 245, 200, 255), width=2)
        else:
            d.ellipse((dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r), fill=(48, 70, 96, 235), outline=(112, 138, 168, 210), width=2)

    dot_lbl = (k_spec.get("dot_label") or "").strip()
    if dot_lbl:
        dl_sp = _fit_sprite(dot_lbl, "gothic", 34, 24, lw - 36, fill=GOLD_TEXT, stroke_width=3.8)
        canvas.alpha_composite(dl_sp, (lx0 + (lw - dl_sp.width) // 2, matrix_cy + n_rows * 26 + 22))

    # Bottom role & name inside dossier
    d.line((lx0 + 20, cy0 + ch - 178, lx0 + lw - 20, cy0 + ch - 178), fill=(230, 193, 90, 95), width=1)
    role_txt = (k_spec.get("role") or "").strip()
    name_txt = (k_spec.get("name") or "").strip()
    if role_txt:
        rl_sp = _fit_sprite(role_txt, "gothic", 27, 20, lw - 28, fill=GOLD_TEXT, stroke_width=3.2)
        canvas.alpha_composite(rl_sp, (lx0 + (lw - rl_sp.width) // 2, cy0 + ch - 160))
    if name_txt:
        nm_sp = _fit_sprite(name_txt, "mincho", 46, 32, lw - 24, fill=PURE_WHITE, stroke_width=4.4)
        canvas.alpha_composite(nm_sp, (lx0 + (lw - nm_sp.width) // 2, cy0 + ch - 106))


def _render_card_quote_pause(
    canvas: Image.Image,
    k_spec: dict,
    sc_photos: list,
    u: float,
    crop_mode: str,
) -> None:
    """Card 3 (`quote_pause`): Tight close-up portrait on right + overlapping left Navy-Gold silence/accent box."""
    p_i = int(k_spec.get("pic", 0))
    photo = sc_photos[p_i] if 0 <= p_i < len(sc_photos) else None
    eff_crop = "close" if crop_mode == "bust" else crop_mode

    px0, py0 = 304, 464
    pw, ph = SAFE_R - px0, 748    # 304..918 (614 x 748)
    d = ImageDraw.Draw(canvas, "RGBA")
    d.rounded_rectangle((px0 + 5, py0 + 9, px0 + pw + 5, py0 + ph + 9), radius=10, fill=(0, 0, 0, 155))

    port = _crop_portrait_box(photo, pw, ph, u, crop_mode=eff_crop, pan_dir=-1).convert("RGBA")
    canvas.alpha_composite(port, (px0, py0))
    d.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=8, outline=(*GOLD_BAR, 228), width=3)

    # Overlapping left Navy-Gold accent card (`x = 64..484`, `y = 696..996`)
    bx0, by0, bw, bh = SAFE_L, 696, 420, 296
    d.rounded_rectangle((bx0 + 4, by0 + 8, bx0 + bw + 4, by0 + bh + 8), radius=12, fill=(0, 0, 0, 175))
    d.rounded_rectangle((bx0, by0, bx0 + bw, by0 + bh), radius=10, fill=(*NAVY_BOX, 246), outline=(*GOLD_BAR, 248), width=3)

    spk = (k_spec.get("speaker") or "").strip()
    acc = (k_spec.get("accent") or "・・・・・・").strip()
    if spk:
        s_sp = _fit_sprite(spk, "mincho", 34, 24, bw - 36, fill=GOLD_TEXT, stroke_width=3.8)
        canvas.alpha_composite(s_sp, (bx0 + (bw - s_sp.width) // 2, by0 + 38))
        d.line((bx0 + 42, by0 + 108, bx0 + bw - 42, by0 + 108), fill=(230, 193, 90, 110), width=1)

    if set(acc) <= {"・", "…", "."}:
        n_dots = min(6, max(2, int(round(6 * clamp(u * 2.2 + 0.25)))))
        shown_acc = "・" * n_dots
    else:
        shown_acc = acc
    a_sp = _fit_sprite(shown_acc, "mincho", 48, 32, bw - 36, fill=PURE_WHITE, stroke_width=4.6)
    canvas.alpha_composite(a_sp, (bx0 + (bw - a_sp.width) // 2, by0 + 148))


_FULL_BG_CACHE: dict[int, Image.Image] = {}


@lru_cache(maxsize=16)
def _full_band_feather_mask(stage_h: int) -> Image.Image:
    arr = np.full((stage_h, W), 255, dtype=np.uint8)
    ramp = np.array([int(round(255 * ease(yy / 44.0))) for yy in range(min(44, stage_h // 2))], dtype=np.uint8)
    n_r = len(ramp)
    if n_r > 0:
        arr[:n_r, :] = ramp[:, None]
        arr[-n_r:, :] = ramp[::-1, None]
    return Image.fromarray(arr, "L")


def _render_single_full_shot(
    photo,
    place: str,
    u: float,
    dur: float,
) -> Image.Image:
    raw_src = _photo_frame_at(photo, u, dur=dur)
    is_video = getattr(photo, "clip", None) is not None or getattr(photo, "footage", None) is not None
    # Auto-trim 4.8% outer archive scan border on still scans, or 4:3-in-16:9 black pillarbox bars on archival videos
    if not is_video:
        rw0, rh0 = raw_src.size
        mx0, my0 = int(round(rw0 * 0.048)), int(round(rh0 * 0.048))
        raw = raw_src.crop((mx0, my0, max(mx0 + 32, rw0 - mx0), max(my0 + 32, rh0 - my0)))
    else:
        arr_g = np.asarray(raw_src.convert("L"), dtype=np.uint8)
        nz_x = np.where(arr_g.mean(axis=0) > 10.0)[0]
        nz_y = np.where(arr_g.mean(axis=1) > 10.0)[0]
        if len(nz_x) >= raw_src.width * 0.55 and len(nz_y) >= raw_src.height * 0.55:
            x0_t = min(int(nz_x[0]) + 6, raw_src.width // 4) if int(nz_x[0]) > 12 else 0
            x1_t = max(int(nz_x[-1]) - 5, raw_src.width * 3 // 4) if int(nz_x[-1]) < raw_src.width - 13 else raw_src.width
            y0_t = min(int(nz_y[0]) + 4, raw_src.height // 4) if int(nz_y[0]) > 12 else 0
            y1_t = max(int(nz_y[-1]) - 3, raw_src.height * 3 // 4) if int(nz_y[-1]) < raw_src.height - 13 else raw_src.height
            raw = raw_src.crop((x0_t, y0_t, x1_t, y1_t))
        else:
            raw = raw_src
    iw, ih = raw.size
    fx, fy = _smart_focus(photo, default_fy=0.34)
    p = ease(u)

    b_key = id(photo.image) if (not is_video and photo is not None) else None
    if b_key is not None and b_key in _FULL_BG_CACHE:
        bg = _FULL_BG_CACHE[b_key].copy()
    else:
        bg = raw.resize((W, H), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(radius=18))
        bg = ImageEnhance.Brightness(bg).enhance(0.32)
        if b_key is not None:
            _FULL_BG_CACHE[b_key] = bg.copy()

    zoom = lerp(1.01, 1.05, p) if is_video else lerp(1.02, 1.09, p)
    if iw > ih * 1.12:
        stage_h = min(842, max(668, int(round(ih * (W / max(1, iw)) * zoom))))
        fg_w = max(W, int(round(iw * (stage_h / max(1, ih)))))
        fg = raw.resize((fg_w, stage_h), Image.Resampling.BICUBIC)
        pan_x = int(round((fg_w - W) * lerp(max(0.15, fx - 0.15), min(0.85, fx + 0.15), p)))
        px0 = int(round(clamp(pan_x, 0, max(0, fg_w - W))))
        fg_crop = fg.crop((px0, 0, px0 + W, stage_h))
    else:
        # Tall/square archival photos fill full 1080px width inside the clean y=440..1266 theater band (0% header collision)
        stage_h = 824
        sc = max(W / max(1, iw), stage_h / max(1, ih)) * zoom
        cw, ch = min(float(iw), W / sc), min(float(ih), stage_h / sc)
        x0 = clamp((iw - cw) * fx, 0.0, max(0.0, iw - cw))
        y_bias = lerp(max(0.05, fy - 0.05), min(0.95, fy + 0.04), p)
        y0 = clamp((ih - ch) * y_bias, 0.0, max(0.0, ih - ch))
        fg_crop = raw.resize((W, stage_h), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

    mask = _full_band_feather_mask(stage_h)
    y_put = 442 + max(0, (824 - stage_h) // 2)
    bg.paste(fg_crop, (0, y_put), mask)
    base = bg.convert("RGBA")

    base.alpha_composite(_full_bleed_shade())
    if place:
        pl_sp = _fit_sprite(place, "gothic", 23, 18, SAFE_W - 40, fill="#dbe6f5", stroke_width=3.2)
        base.alpha_composite(pl_sp, (SAFE_L + 4, 446))
    return base


def _full_pic_indices(k_spec: dict, sc_photos: list) -> list[int]:
    if isinstance(k_spec.get("pics"), list) and k_spec["pics"]:
        return [int(x) for x in k_spec["pics"] if isinstance(x, int) and 0 <= x < max(1, len(sc_photos))]
    if "pic" in k_spec:
        return [int(k_spec.get("pic", 0))]
    if len(sc_photos) > 1:
        return list(range(len(sc_photos)))
    return [0]


def _render_card_full(
    k_spec: dict,
    sc_photos: list,
    u: float,
    dur: float,
    active_line_idx: int = 0,
) -> Image.Image:
    """Card 4 (`full`): Unframed full-bleed `1080x1920` archival photo/film (supports multi-cut `pics` + question pill)."""
    indices = _full_pic_indices(k_spec, sc_photos) or [0]
    places = k_spec.get("places") if isinstance(k_spec.get("places"), list) else []
    default_place = (k_spec.get("place") or "").strip()

    n_cuts = len(indices)
    scaled_u = clamp(u) * n_cuts
    cut_pos = min(n_cuts - 1, int(scaled_u))
    local_u = clamp(scaled_u - cut_pos)
    sub_dur = max(1.2, dur / n_cuts)

    idx_cur = indices[cut_pos]
    ph_cur = sc_photos[idx_cur] if 0 <= idx_cur < len(sc_photos) else None
    pl_cur = str(places[cut_pos]).strip() if cut_pos < len(places) and places[cut_pos] else default_place
    base = _render_single_full_shot(ph_cur, pl_cur, local_u, sub_dur)

    # Crisp 0.18s internal archival cross-cut when a `full` scene cycles 2-3 photos/films
    t_into_cut = local_u * sub_dur
    if cut_pos > 0 and t_into_cut < 0.18:
        idx_prev = indices[cut_pos - 1]
        ph_prev = sc_photos[idx_prev] if 0 <= idx_prev < len(sc_photos) else None
        pl_prev = str(places[cut_pos - 1]).strip() if (cut_pos - 1) < len(places) and places[cut_pos - 1] else default_place
        prev_im = _render_single_full_shot(ph_prev, pl_prev, 1.0, sub_dur)
        base = Image.blend(prev_im.convert("RGB"), base.convert("RGB"), ease(t_into_cut / 0.18)).convert("RGBA")

    # Never linger question pill past line 0 (and validator locks question scenes to 1 line)
    question = (k_spec.get("question") or "").strip()
    if question and active_line_idx == 0:
        q_u = ease(clamp(u * 3.0))
        q_sp = _fit_sprite(question, "gothic", 36, 26, SAFE_W - 110, fill=GOLD_TEXT, stroke_width=4.0)
        qw = min(SAFE_W - 20, max(360, q_sp.width + 92))
        qh = 84
        qx0 = STAGE_CX - qw // 2
        qy0 = int(round(1134 + 14 * (1.0 - q_u)))
        d = ImageDraw.Draw(base, "RGBA")
        d.rounded_rectangle((qx0 + 3, qy0 + 7, qx0 + qw + 3, qy0 + qh + 7), radius=12, fill=(0, 0, 0, 170))
        d.rounded_rectangle((qx0, qy0, qx0 + qw, qy0 + qh), radius=12, fill=(*NAVY_BOX, 244), outline=(*GOLD_BAR, 250), width=3)
        d.ellipse((qx0 + 18, qy0 + 18, qx0 + 66, qy0 + 66), fill=(230, 193, 90, 245))
        qm = _fit_sprite("？", "gothic", 28, 22, 42, fill="#040e1b", stroke_width=0.0, shadow_alpha=0)
        base.alpha_composite(qm, (qx0 + 42 - qm.width // 2, qy0 + (qh - qm.height) // 2 - 2))
        base.alpha_composite(q_sp, (qx0 + 74 + (qw - 90 - q_sp.width) // 2, qy0 + (qh - q_sp.height) // 2 - 2))

    return base


def _segment_koshitsu_sub_row(row_text: str) -> tuple[tuple[str, str], ...]:
    """Highlight years, numbers, and short `「…」` quotes in Imperial Gold `#ecd078` inside Pure White `#ffffff`."""
    if not row_text:
        return (("", PURE_WHITE),)
    cols = [PURE_WHITE] * len(row_text)
    for m in GOLD_INLINE_RE.finditer(row_text):
        for idx in range(m.start(), m.end()):
            cols[idx] = GOLD_TEXT
    segs: list[tuple[str, str]] = []
    st = 0
    for idx in range(1, len(row_text) + 1):
        if idx == len(row_text) or cols[idx] != cols[st]:
            segs.append((row_text[st:idx], cols[st]))
            st = idx
    return tuple(segs)


@lru_cache(maxsize=512)
def _cached_sub_box(text: str) -> Image.Image:
    """Pre-render Tier 3 Navy-Gold Subtitle Box (`w = 854`, `h <= 156`, `11px` gold left bar) with 1-2 balanced rows."""
    clean = (text or "").strip()
    if not clean:
        return Image.new("RGBA", (SAFE_W, 10), (0, 0, 0, 0))
    rows = split_balanced_rows(clean, max_rows=2, max_chars_one=14, target_max_chars=14, strip_comma_at_break=False)
    rows = [r for r in rows if r] or [clean]

    fp = _font_path("gothic")
    sz = 44 if len(rows) == 1 else 40
    max_inner_w = SAFE_W - 56
    while sz > 30 and fp and any(skia_text.measure_text(r, fp, sz) > max_inner_w for r in rows):
        sz -= 2

    sprites = [
        skia_text.render_multicolor_line_rgba(
            _segment_koshitsu_sub_row(r),
            fp,
            sz,
            stroke_fill="#030810",
            stroke_width=4.2,
            shadow_blur=5.0,
            shadow_offset=(0, 2),
            shadow_alpha=160,
            pad=10,
        )
        if fp
        else _line_sprite(r, "gothic", sz, fill=PURE_WHITE, stroke_width=4.0)
        for r in rows
    ]

    line_step = sz + 14
    box_h = max(104, min(156, len(rows) * line_step + 34))
    box = Image.new("RGBA", (SAFE_W, box_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(box, "RGBA")
    d.rounded_rectangle((0, 0, SAFE_W - 1, box_h - 1), radius=8, fill=(*NAVY_BOX, 240), outline=(230, 193, 90, 96), width=1)
    # 11px solid metallic gold bar on left edge
    d.rounded_rectangle((0, 0, 11, box_h - 1), radius=4, fill=(*GOLD_BAR, 255))

    total_text_h = len(sprites) * line_step
    cur_y = max(6, (box_h - total_text_h) // 2 - 6)
    inner_cx = 12 + (SAFE_W - 12) // 2
    for sp in sprites:
        tx = max(18, inner_cx - sp.width // 2)
        box.alpha_composite(sp, (tx, cur_y))
        cur_y += line_step
    return box


def _draw_subtitle_box(canvas: Image.Image, sub_text: str, age: float = 1.0) -> None:
    if not (sub_text or "").strip():
        return
    box = _cached_sub_box(sub_text)
    pop = ease(clamp(age / 0.09))
    dy = int(round(5 * (1.0 - pop)))
    # Anchor centered around y = 1358, strictly <= SUB_BOT (1442 < 1480!)
    y0 = clamp(1358 - box.height // 2 + dy, SUB_TOP, 1444 - box.height)
    canvas.alpha_composite(box, (SAFE_L, int(round(y0))))


def _default_koshitsu_spec(scene_idx: int, total_scenes: int, beat, sc_photos: list) -> dict:
    """Sensible card rotation fallback when a scene omits explicit `koshitsu` dict."""
    if scene_idx == 0 and len(sc_photos) >= 2:
        return {
            "card": "duel",
            "left_pic": 0,
            "left_name": "昭和天皇",
            "right_pic": 1,
            "right_name": "",
            "bg_pic": min(2, len(sc_photos) - 1),
        }
    if scene_idx % 3 == 2:
        return {"card": "full", "pic": 0, "place": beat.label or ""}
    return {"card": "profile", "pic": 0, "bg_pic": min(1, max(0, len(sc_photos) - 1)), "name": beat.label or ""}


def _build_portrait_crop_schedule(beats, release, photos) -> list[tuple[str, str]]:
    """Auto-advance focal crop (`bust` -> `close` -> `eyes`) whenever the same archival portrait reappears."""
    extra = getattr(release, "extra", None) or {}
    raw_specs = extra.get("scene_koshitsus") or [None] * len(beats)
    seen_counts: dict[str, int] = {}
    cycle = ("bust", "close", "eyes")
    schedule: list[tuple[str, str]] = []

    def next_crop(ph, explicit: str) -> str:
        if explicit in ("bust", "close", "eyes"):
            return explicit
        if ph is None:
            return "bust"
        key = (getattr(ph, "page", "") or getattr(ph, "caption", "") or str(id(ph.image))).strip()
        cnt = seen_counts.get(key, 0)
        seen_counts[key] = cnt + 1
        return cycle[min(len(cycle) - 1, cnt)]

    for s_idx, beat in enumerate(beats):
        sc_photos = list((photos or {}).get(s_idx) or [])
        ks = raw_specs[s_idx] if s_idx < len(raw_specs) and isinstance(raw_specs[s_idx], dict) else _default_koshitsu_spec(s_idx, len(beats), beat, sc_photos)
        card = ks.get("card") or "profile"
        if card == "duel":
            lp = sc_photos[int(ks.get("left_pic", 0))] if sc_photos and int(ks.get("left_pic", 0)) < len(sc_photos) else None
            rp_idx = int(ks.get("right_pic", min(1, max(0, len(sc_photos) - 1))))
            rp = sc_photos[rp_idx] if sc_photos and rp_idx < len(sc_photos) else None
            schedule.append((next_crop(lp, str(ks.get("left_crop") or "")), next_crop(rp, str(ks.get("right_crop") or ""))))
        elif card in ("profile", "quote_pause"):
            p_idx = int(ks.get("pic", 0))
            ph = sc_photos[p_idx] if sc_photos and p_idx < len(sc_photos) else None
            schedule.append((next_crop(ph, str(ks.get("crop") or "")), "bust"))
        else:
            schedule.append(("bust", "bust"))
    return schedule


def _compose_scene_frame(
    s_idx: int,
    beat,
    k_spec: dict,
    sc_photos: list,
    u_scene: float,
    moment: float,
    s_dur: float,
    active_line_idx: int,
    sub_text: str,
    sub_age: float,
    crops: tuple[str, str],
) -> Image.Image:
    card = str(k_spec.get("card") or "profile")
    tag_txt = (beat.era or beat.label or "歴史記録").strip()
    head_txt = (beat.headline or beat.label or "").strip()

    if card == "full":
        canvas = _render_card_full(k_spec, sc_photos, u_scene, s_dur, active_line_idx=active_line_idx)
    else:
        bg_idx = int(k_spec.get("bg_pic", len(sc_photos) - 1 if sc_photos else 0))
        bg_photo = sc_photos[bg_idx] if 0 <= bg_idx < len(sc_photos) else (sc_photos[0] if sc_photos else None)
        canvas = _render_archival_backdrop(bg_photo, u_scene, moment, s_idx)
        if card == "duel":
            speakers = k_spec.get("speakers") or []
            active_side = "both"
            if isinstance(speakers, list) and 0 <= active_line_idx < len(speakers):
                cand = str(speakers[active_line_idx] or "both").strip().lower()
                if cand in ("left", "right", "both"):
                    active_side = cand
            _render_card_duel(canvas, k_spec, sc_photos, u_scene, moment, active_side, crops[0], crops[1])
        elif card == "quote_pause":
            _render_card_quote_pause(canvas, k_spec, sc_photos, u_scene, crops[0])
        else:
            _render_card_profile(canvas, k_spec, sc_photos, u_scene, moment, crops[0])

    _draw_header(canvas, tag_txt, head_txt, intro_u=min(1.0, (u_scene * s_dur) / 0.22 if s_idx > 0 else 1.0))
    if sub_text:
        _draw_subtitle_box(canvas, sub_text, age=sub_age)
    return canvas.convert("RGB")


def encode_koshitsu(beats, release, photos, demo, intervals, captions, wav: Path, out: Path) -> None:
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    duration = intervals[-1][1]
    extra = getattr(release, "extra", None) or {}
    raw_specs = extra.get("scene_koshitsus") or [None] * len(beats)
    specs = [
        raw_specs[i] if i < len(raw_specs) and isinstance(raw_specs[i], dict)
        else _default_koshitsu_spec(i, len(beats), beats[i], list((photos or {}).get(i) or []))
        for i in range(len(beats))
    ]
    crop_sched = _build_portrait_crop_schedule(beats, release, photos)
    sub_cues = _expand_mora_sub_cues(beats, captions, intervals)

    def frame_at_moment(moment: float) -> Image.Image:
        s_idx = 0
        for idx, (st, en) in enumerate(intervals):
            if moment >= st or idx == 0:
                s_idx = idx
            if moment < en:
                break
        st, en = intervals[s_idx]
        s_dur = max(0.25, en - st)
        u_sc = clamp((moment - st) / s_dur)

        # Active subtitle beat & active line index inside scene
        sub_txt, sub_age, act_line = "", 1.0, 0
        if sub_cues:
            c_idx = 0
            for idx, c in enumerate(sub_cues):
                if moment >= c["start"] or idx == 0:
                    c_idx = idx
                if moment < c["end"]:
                    break
            cue = sub_cues[c_idx]
            if cue["scene"] == s_idx:
                act_line = cue["line"]
                if moment <= cue["end"] + 0.22:
                    sub_txt = cue["text"]
                    sub_age = max(0.0, moment - cue["start"])
            elif c_idx + 1 < len(sub_cues) and sub_cues[c_idx + 1]["scene"] == s_idx:
                act_line = sub_cues[c_idx + 1]["line"]

        sc_photos = list((photos or {}).get(s_idx) or [])
        cur = _compose_scene_frame(
            s_idx, beats[s_idx], specs[s_idx], sc_photos,
            u_sc, moment, s_dur, act_line, sub_txt, sub_age, crop_sched[s_idx],
        )

        # Smooth 0.18s cross-dissolve between archival card stages (0% bass thud!)
        t_in = moment - st
        if s_idx > 0 and 0.0 <= t_in < 0.18:
            pst, pen = intervals[s_idx - 1]
            pdur = max(0.25, pen - pst)
            p_photos = list((photos or {}).get(s_idx - 1) or [])
            prev_line = max(0, len(beats[s_idx - 1].lines) - 1)
            prev = _compose_scene_frame(
                s_idx - 1, beats[s_idx - 1], specs[s_idx - 1], p_photos,
                1.0, moment, pdur, prev_line, "", 1.0, crop_sched[s_idx - 1],
            )
            cur = Image.blend(prev, cur, ease(t_in / 0.18))
        return cur

    # Save crisp cover.jpg at 0.35s into Cold Open (active speaker lit + complete 2-line title + first punchy line)
    cover_t = min(0.35, max(0.08, (sub_cues[0]["start"] + 0.18) if sub_cues else 0.30))
    frame_at_moment(cover_t).save(out / "cover.jpg", quality=93)

    cmd = R.audio_cmd(wav, release, duration, out / "video.mp4")
    total_frames = math.ceil(duration * FPS)
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        try:
            for f_i in range(total_frames):
                fr = frame_at_moment(f_i / FPS)
                proc.stdin.write(fr.tobytes())
        finally:
            proc.stdin.close()
            close_clips()
        if proc.wait() != 0:
            raise RuntimeError("FFmpeg failed while encoding koshitsu video")


def stills_koshitsu(beats, release, photos, out: Path) -> None:
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    extra = getattr(release, "extra", None) or {}
    raw_specs = extra.get("scene_koshitsus") or [None] * len(beats)
    crop_sched = _build_portrait_crop_schedule(beats, release, photos)

    tiles = []
    for s_idx, beat in enumerate(beats):
        sc_photos = list((photos or {}).get(s_idx) or [])
        ks = (
            raw_specs[s_idx]
            if s_idx < len(raw_specs) and isinstance(raw_specs[s_idx], dict)
            else _default_koshitsu_spec(s_idx, len(beats), beat, sc_photos)
        )
        speakers = ks.get("speakers") if isinstance(ks.get("speakers"), list) else []
        if ks.get("card") == "duel" and speakers:
            n_views = max(1, min(len(beat.lines), len(speakers)))
        elif ks.get("card") == "full":
            n_views = max(1, len(_full_pic_indices(ks, sc_photos)))
        else:
            n_views = 1
        for v_i in range(n_views):
            line_txt = beat.lines[min(v_i, len(beat.lines) - 1)] if beat.lines else ""
            chunks = split_koshitsu_sub_chunks(line_txt, max_chars=22)
            sub_txt = chunks[0] if chunks else ""
            if ks.get("card") == "full" and n_views > 1:
                u_val = (v_i + 0.5) / n_views
                act_ln = min(v_i, max(0, len(beat.lines) - 1))
            else:
                u_val = 0.25 if (v_i == 0 and n_views > 1) else 0.55
                act_ln = v_i
            fr = _compose_scene_frame(
                s_idx, beat, ks, sc_photos, u_val, s_idx * 5.0 + v_i * 2.0 + 0.6,
                6.0, act_ln, sub_txt, 1.0, crop_sched[s_idx],
            )
            suffix = f"-{v_i + 1}" if n_views > 1 else ""
            fr.save(out / f"scene-{s_idx + 1:02d}{suffix}.jpg", quality=90)
            tiles.append(fr.resize((405, 720), Image.Resampling.BICUBIC))

    if tiles:
        cols = min(5, len(tiles))
        rows_n = math.ceil(len(tiles) / cols)
        sheet = Image.new("RGB", (cols * 415 + 10, rows_n * 730 + 10), (5, 12, 22))
        for idx, t in enumerate(tiles):
            sheet.paste(t, (10 + (idx % cols) * 415, 10 + (idx // cols) * 730))
        sheet.save(out / "sheet.jpg", quality=88)
    close_clips()
    (out / "edits.md").write_text(
        "# Navy-Gold Archival Infographic v2.0 (khung koshitsu — Kênh 1: 皇室の物語)\n",
        encoding="utf-8",
    )


def simultaneous_char_budget_of_scene(scene: dict) -> tuple[int, dict[str, int]]:
    """Compute peak simultaneous editorial reading load `(tag + headline + card_keywords + max_sub_clause)`.

    Portrait identity nameplates (`left_name`, `right_name`, `name`, `speaker`) are separately locked to
    proper names (`<= 8 chars` each, combined duel nameplates `<= 22 chars`) in `koshitsu_problems`, while
    all dynamic card callouts (`role`, `arrow`, `dot_label`, `accent`, `question`) count against the `<= 50` ceiling.
    """
    tag = str(scene.get("era") or scene.get("label") or "").strip()
    head = str(scene.get("headline") or "").strip()
    ks = scene.get("koshitsu") if isinstance(scene.get("koshitsu"), dict) else {}
    card = str(ks.get("card") or "profile")

    tag_n = _clean_char_count(tag)
    head_n = _clean_char_count(head)

    if card == "duel":
        left_r = _clean_char_count(str(ks.get("left_role") or ""))
        right_r = _clean_char_count(str(ks.get("right_role") or ""))
        speakers = ks.get("speakers") if isinstance(ks.get("speakers"), list) else []
        arrow_n = _clean_char_count(str(ks.get("arrow") or "")) if (not speakers or "both" in speakers) else 0
        card_n = max(left_r, right_r) + arrow_n
    elif card == "profile":
        card_n = _clean_char_count(str(ks.get("dot_label") or "")) + _clean_char_count(str(ks.get("role") or ""))
    elif card == "quote_pause":
        acc = str(ks.get("accent") or "・・・・・・")
        card_n = 0 if set(acc) <= {"・", "…", "."} else _clean_char_count(acc)
    else:  # full
        card_n = _clean_char_count(str(ks.get("question") or ""))

    max_sub = 0
    for ln in scene.get("lines") or ():
        txt = ln if isinstance(ln, str) else str(ln.get("text") or "")
        for ch in split_koshitsu_sub_chunks(txt, max_chars=22):
            max_sub = max(max_sub, _clean_char_count(ch))

    total = tag_n + head_n + card_n + max_sub
    return total, {"tag": tag_n, "headline": head_n, "card": card_n, "subtitle": max_sub}


def koshitsu_problems(data: dict, extra_caption: str = "") -> list[str]:
    """Strict Channel 1 Navy-Gold Archival Infographic v2.0 validator (`docs/KENH-01-KOSHITSU-REKISHI.md`)."""
    if data.get("style") != "koshitsu":
        return []
    problems: list[str] = []
    is_trial = bool(data.get("trial"))
    scenes = [s for s in (data.get("scenes") or []) if isinstance(s, dict)]
    if not scenes:
        return ['"koshitsu" requires non-empty "scenes"']

    # 1. 0% Sengoku / ancient history firewall
    blob_parts = [str(data.get("title") or ""), extra_caption or ""]
    for sc in scenes:
        for k in ("era", "label", "headline"):
            if isinstance(sc.get(k), str):
                blob_parts.append(sc[k])
        for ln in sc.get("lines") or ():
            blob_parts.append(ln if isinstance(ln, str) else str(ln.get("text") or ""))
    full_blob = " ".join(blob_parts)
    for sg in SENGOKU_BANNED_TERMS:
        if sg in full_blob:
            problems.append(f'"koshitsu" (Channel 1 Modern Imperial & Political Power) strictly bans Sengoku topic {sg!r} (0% Sengoku on Channel 1)')

    # 2. 0% AI imagery rule (100% authentic archival portraits, architecture, documents, or public-domain film)
    searches = [str(s).strip() for s in (data.get("searches") or []) if isinstance(s, str)]
    for idx, q in enumerate(searches, 1):
        if q.startswith("file:"):
            rel = q[5:].strip()
            if not rel.startswith("stories/media/library/") and not rel.startswith("stories/media/music/"):
                problems.append(
                    f'search {idx}: "koshitsu" requires 100% authentic archival photos/footage (wiki:/jps:/video:/NDL) '
                    f"and strictly bans custom AI storyboard files ({q!r})"
                )

    # 3. BGM & Dignified Pause Cadence (`0.20-0.42s` short dramatic pauses, ban old flute / comedic / Satie BGM)
    pace = data.get("pace") if isinstance(data.get("pace"), dict) else {}
    spd = float(pace.get("speed", 1.18))
    lp = float(pace.get("line_pause", 0.28))
    sp = float(pace.get("scene_pause", 0.30))
    if not (1.10 <= spd <= 1.26):
        problems.append(f'"koshitsu" requires dignified documentary "pace.speed" in 1.10–1.26 (got {spd:g})')
    if lp >= 0.55 or sp >= 0.55:
        problems.append(f'"koshitsu" bans sluggish pauses >= 0.55s ("line_pause"={lp:g}, "scene_pause"={sp:g}; keep crisp 0.22–0.38s)')

    music_cfg = data.get("music")
    if isinstance(music_cfg, dict) and isinstance(music_cfg.get("pick"), str):
        m = re.match(r"^([1-9][0-9]*)-([1-9][0-9]*)$", music_cfg["pick"])
        if m and int(m[1]) <= len(searches):
            mq = searches[int(m[1]) - 1].lower()
            for bad in BANNED_KOSHITSU_BGM:
                if bad in mq:
                    problems.append(f'"koshitsu" bans legacy flute/classical/comedic BGM {bad!r} (use low minimal documentary ambient BGM at volume 0.12–0.20)')
        vol = float(music_cfg.get("volume", 0.16))
        if vol > 0.26:
            problems.append(f'"koshitsu" requires subtle documentary ambient BGM "music.volume" <= 0.26 (got {vol:g}; recommended 0.12–0.18)')

    # 4. Per-Scene Card Validation, Pacing (<=6.8s/cut), Question->Reveal Cut, Isolated Climax Quote & <=50-Char Budget
    full_count = 0
    total_visual_cuts = 0
    distinct_headlines: set[str] = set()
    for si, sc in enumerate(scenes, 1):
        tag = str(sc.get("era") or sc.get("label") or "").strip()
        head = str(sc.get("headline") or "").strip()
        if not tag:
            problems.append(f'scene {si}: "koshitsu" requires archival source/date tag in "era" (<= 14 chars)')
        elif _clean_char_count(tag) > 14:
            problems.append(f'scene {si}: top tag {tag!r} is {_clean_char_count(tag)} chars (must be <= 14 chars)')

        if not head:
            problems.append(f'scene {si}: "koshitsu" requires 2-line dynamic "headline" (<= 18 chars)')
        else:
            distinct_headlines.add(head)
            r1, r2 = _split_headline_two_rows(head)
            if _clean_char_count(head) > 18 or _clean_char_count(r1) > 10 or _clean_char_count(r2) > 10:
                problems.append(
                    f'scene {si}: "headline" {head!r} exceeds 2-row x <=10-char (<=18 total) budget '
                    f'(got row1={_clean_char_count(r1)}, row2={_clean_char_count(r2)}, total={_clean_char_count(head)})'
                )

        ks = sc.get("koshitsu")
        if not isinstance(ks, dict):
            problems.append(f'scene {si}: missing "koshitsu" card specification object')
            continue
        unknown_k = sorted(set(ks) - KOSHITSU_CARD_KEYS)
        if unknown_k:
            problems.append(f'scene {si}.koshitsu: unknown key(s) {unknown_k}')
        card = ks.get("card")
        if card not in KOSHITSU_CARDS:
            problems.append(f'scene {si}.koshitsu: "card" must be one of {KOSHITSU_CARDS}, got {card!r}')
            continue
        if card == "full":
            full_count += 1
            raw_ph = sc.get("photo")
            n_ph_list = len(raw_ph) if isinstance(raw_ph, list) else (1 if raw_ph else 1)
            sc_cuts = len(ks["pics"]) if isinstance(ks.get("pics"), list) and ks["pics"] else (1 if "pic" in ks else max(1, n_ph_list))
        else:
            sc_cuts = 1
        total_visual_cuts += sc_cuts

        # Rule 1 (Anti-Sluggish Hold Gate): forbid holding 1 static card/photo for > ~6.8s (> 48 reading chars per cut)
        sc_lines = sc.get("lines") or []
        sc_line_texts = [(ln if isinstance(ln, str) else str(ln.get("text") or "")).strip() for ln in sc_lines]
        sc_reading_chars = sum(_clean_char_count(t) for t in sc_line_texts)
        est_sec_per_cut = (sc_reading_chars * 0.145) / max(1, sc_cuts)
        if est_sec_per_cut > 6.9:
            problems.append(
                f"scene {si}: holds {sc_cuts} visual cut(s) for ~{est_sec_per_cut:.1f}s ({sc_reading_chars} chars > ~6.5s max hold); "
                'split into 2 dynamic card scenes or use multi-cut "pics" on a "full" scene'
            )

        # Rule 2 (Instant Question -> Answer Reveal Gate): question scene must be 1 setup line only, then cut immediately to answer scene
        q_str = str(ks.get("question") or "").strip()
        if q_str:
            if len(sc_line_texts) > 1:
                problems.append(
                    f'scene {si}: "question" {q_str!r} scene has {len(sc_line_texts)} lines; keep ONLY 1 question-setup line '
                    "in this scene and move the answer line to the next scene so the reveal portrait flips immediately (0s stale question box)"
                )
            if si == len(scenes):
                problems.append(f'scene {si}: mid-video "question" {q_str!r} cannot be placed on the final scene')

        # Rule 3 (Isolated Climax Quote on Card 3 `quote_pause`): forbid burying the decisive quote in a trailing narrator clause
        if card == "quote_pause":
            for li_q, qt in enumerate(sc_line_texts, 1):
                if GLUED_QUOTE_TAIL_RE.search(qt):
                    problems.append(
                        f'scene {si}, line {li_q}: on Card 3 ("quote_pause"), isolate the climax 「quote」 as its own standalone '
                        f"spoken line instead of gluing trailing narrator commentary ({qt!r})"
                    )

        # Field-level keyword length caps inside Card
        for r_key in ("left_role", "right_role", "role"):
            rv = str(ks.get(r_key) or "").strip()
            if _clean_char_count(rv) > 6:
                problems.append(f'scene {si}.koshitsu.{r_key} {rv!r} exceeds 6-char keyword limit')
        for n_key in ("left_name", "right_name", "name", "speaker"):
            nv = str(ks.get(n_key) or "").strip()
            if _clean_char_count(nv) > 8:
                problems.append(f'scene {si}.koshitsu.{n_key} {nv!r} exceeds 8-char proper-name limit')
        if card == "duel":
            both_names = (
                _clean_char_count(str(ks.get("left_role") or ""))
                + _clean_char_count(str(ks.get("left_name") or ""))
                + _clean_char_count(str(ks.get("right_role") or ""))
                + _clean_char_count(str(ks.get("right_name") or ""))
            )
            if both_names > 22:
                problems.append(f"scene {si}.koshitsu: combined duel nameplates ({both_names} chars) exceed 22-char compact limit")
        if _clean_char_count(str(ks.get("arrow") or "")) > 8:
            problems.append(f'scene {si}.koshitsu.arrow {ks.get("arrow")!r} exceeds 8-char limit')
        if _clean_char_count(str(ks.get("dot_label") or "")) > 4:
            problems.append(f'scene {si}.koshitsu.dot_label {ks.get("dot_label")!r} exceeds 4-char limit')
        acc_v = str(ks.get("accent") or "").strip()
        if acc_v and not (set(acc_v) <= {"・", "…", "."}) and _clean_char_count(acc_v) > 6:
            problems.append(f'scene {si}.koshitsu.accent {acc_v!r} exceeds 6-char limit (never paste long sentences into Card 3)')
        if _clean_char_count(q_str) > 12:
            problems.append(f'scene {si}.koshitsu.question {q_str!r} exceeds 12-char limit')

        tot_chars, breakdown = simultaneous_char_budget_of_scene(sc)
        if tot_chars > 50:
            problems.append(
                f"scene {si}: simultaneous on-screen text is {tot_chars} chars (hard ceiling <= 50 chars; "
                f"breakdown={breakdown})"
            )

    # 5. Cold Open post-hook direct-cut check & Anti-CLT full-screen breakthrough ratio
    if len(scenes) >= 2 and isinstance(scenes[0].get("koshitsu"), dict) and scenes[0]["koshitsu"].get("cold_open"):
        sc2_lines = scenes[1].get("lines") or []
        if sc2_lines:
            sc2_first = (sc2_lines[0] if isinstance(sc2_lines[0], str) else str(sc2_lines[0].get("text") or "")).strip()
            for bad_post in POST_HOOK_COMMENTARY_CLICHES:
                if bad_post in sc2_first:
                    problems.append(f'scene 2, line 1: bans post-hook filler commentary {bad_post!r} (jump straight into the year & event)')
        # Check Cold Open sentences aren't copied verbatim later
        co_lines = [
            (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
            for ln in (scenes[0].get("lines") or [])
        ]
        for si_later, sc_later in enumerate(scenes[1:], 2):
            for li_later, ln_later in enumerate(sc_later.get("lines") or [], 1):
                lt = (ln_later if isinstance(ln_later, str) else str(ln_later.get("text") or "")).strip()
                if lt and lt in co_lines:
                    problems.append(f"scene {si_later}, line {li_later}: repeats Cold Open line {lt!r} verbatim (continue to the climax reply instead)")

    if full_count < 1:
        problems.append('"koshitsu" requires at least 1 full-screen archival scene ("card": "full") to break fixed-frame CLT')
    elif not is_trial:
        if len(scenes) < 10:
            problems.append(f'"koshitsu" full production video requires >= 10 dynamic card/archival scenes (~4.5-5.5s/scene), got {len(scenes)}')
        if total_visual_cuts < 12:
            problems.append(f'"koshitsu" requires >= 12 visual cuts across the video (~4.5-5.5s/cut; no sluggish 8-cut videos), got {total_visual_cuts}')
        if full_count / len(scenes) < 0.28:
            problems.append(
                f'"koshitsu" anti-CLT rule requires >= 30% full-screen archival scenes ("card": "full"), '
                f"got {full_count}/{len(scenes)} ({full_count * 100 // len(scenes)}%)"
            )
        if len(distinct_headlines) < 8:
            problems.append(f'"koshitsu" requires >= 8 dynamic 2-line headline changes across the video, got {len(distinct_headlines)}')
        if data.get("stage") == "render":
            has_video_pick = False
            for sc in scenes:
                raw_ph = sc.get("photo")
                items = raw_ph if isinstance(raw_ph, list) else ([raw_ph] if raw_ph else [])
                for it in items:
                    pk = it if isinstance(it, str) else (it.get("pick") if isinstance(it, dict) else "")
                    m_pk = re.match(r"^([1-9][0-9]*)-([1-9][0-9]*)$", str(pk or ""))
                    if m_pk and int(m_pk[1]) <= len(searches):
                        sq = searches[int(m_pk[1]) - 1].lower()
                        if sq.startswith("video:") or sq.endswith(".mp4"):
                            has_video_pick = True
                            break
            if not has_video_pick:
                problems.append(
                    '"koshitsu" at stage "render" requires >= 1 authentic Public-Domain archival video clip ("video:..." / ".mp4") '
                    'inside a "full" scene to guarantee genuine motion against CLT'
                )

    # 6. Polite historical reflection question in posting caption (for 50-75+ audience comment engagement)
    if extra_caption and not is_trial:
        blocks = [b.strip() for b in re.split(r"\n[ \t　]*\n", extra_caption.strip()) if b.strip()]
        head_block = blocks[0] if blocks else ""
        if "？" not in head_block and "?" not in head_block:
            problems.append(
                'caption: "koshitsu" v2.0 caption must end its body paragraph with a polite historical reflection question '
                '(e.g. "皆さんはこの決断をどう受け止めますか？") to spark 50-75+ viewer discussion'
            )

    return problems
