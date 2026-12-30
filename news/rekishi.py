"""16:9 (1920x1080 @ 30fps) Long-Form History Documentary Engine (`style: "rekishi"`).

Supports two distinct long-form (7–9 min) documentary channel themes:
1. `theme: "nihonshi"` (Kênh Dài 1 — 日本史):
   - Deep Sumi Black (`#0B0A0A`), Vermilion Accent (`#D63826`), Antique Gold (`#D8B15B`), Warm Ivory (`#F7F3EA`).
   - Authoritative male documentary narrator (`VOICEVOX:青山龍星`, brisk NHK Taiga cadence ~350–390 chars/min).
2. `theme: "sekaishi"` (Kênh Dài 2 — 世界史・大戦):
   - Deep Midnight Navy (`#07101D`), Amber-Bronze Accent (`#DF9B38`), Crisp Ice-Silver (`#EDF2F7`).
   - Composed female documentary narrator (`aivis:まお/おちつき`, *NHK 映像の世紀* archive cadence ~350–390 chars/min).

Core Visual Systems:
- True `1920x1080` (`16:9`) 30fps widescreen render & still pipeline.
- Opening Paradox Hook (`Scene 0`, first ~5–7s): full-bleed archival portrait/photo + directional cinema vignette +
  bold Shippori Mincho paradox headline (accent-highlighted trigger) + series eyebrow (`8分でわかる日本史` / `8分でわかる世界史`).
- Tight `1.6–1.8s` Cinema Chapter Cards (`第一章　…`) with gold/amber hairline rule and soft acoustic harmonic chime.
- Portrait-safe archival framing + single-pass float32 `cv2.warpAffine(..., flags=cv2.INTER_CUBIC)` Ken Burns (6–9% travel)
  with strong-referenced image caching and subtle organic archival film grain.
- 3D Shaded Topographic Relief Map Engine (`立体地形図`): real GSI DEM (`dem_png` / `demgm_png`) + multi-azimuth
  Lambertian hillshade + true 3D projective perspective diorama tilt + glowing borders/routes/amphibious arrows +
  frosted-glass tactical callouts.
- Furigana-topped (`ふりがな` / `ルビ`) Shippori Mincho bottom subtitles inside a frosted dark cinema bar (`100%` solid
  immediate contrast, zero vertical bounce, held cleanly across short inter-sentence breath pauses).
- Top-right chronological & location stamp (`1863年（文久3年）京都` / `1950年6月25日 北緯38度線`) + subtle archival credit.
- Auto-generated Netflix-history-style `9:16` (`1080x1920`) TikTok portrait cover PNG (`cover_9x16.png`) and
  `16:9` (`1920x1080`) YouTube documentary thumbnail PNG (`cover_16x9.png`).
"""
from __future__ import annotations

import concurrent.futures
from functools import lru_cache
from io import BytesIO
import math
import os
from pathlib import Path
import re
import subprocess
import urllib.request

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from . import faces
from .jp_wrap import NO_END, NO_START, atomic_phrases, has_unclosed_quote, split_balanced_rows

try:
    import cv2 as _cv2
except Exception:  # pragma: no cover
    _cv2 = None

W, H, FPS = 1920, 1080, 30
COVER_9X16_W, COVER_9X16_H = 1080, 1920

ROOT = Path(__file__).resolve().parent.parent
MINCHO_PATH = ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
SERIF_VAR_PATH = ROOT / "fonts" / "NotoSerifJP-wght.ttf"
GOTHIC_PATH = ROOT / "fonts" / "MPLUS1p-Black.ttf"
FALLBACK_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FALLBACK_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

UA = "JapanNewsVideoFactory/1.0 (https://github.com/maihaianh2911-bit/japan-news-video-factory)"

THEMES: dict[str, dict] = {
    "nihonshi": {
        "name": "nihonshi",
        "bg_hex": "#0B0A0A",
        "bg": (11, 10, 10),
        "accent_hex": "#D63826",
        "accent": (214, 56, 38),
        "gold_hex": "#D8B15B",
        "gold": (216, 177, 91),
        "text_hex": "#F7F3EA",
        "text": (247, 243, 234),
        "muted_hex": "#C4B9A5",
        "muted": (196, 185, 165),
        "series": "8分でわかる日本史",
        "default_speaker": "aivis:阿井田 茂/Calm",
    },
    "sekaishi": {
        "name": "sekaishi",
        "bg_hex": "#07101D",
        "bg": (7, 16, 29),
        "accent_hex": "#DF9B38",
        "accent": (223, 155, 56),
        "gold_hex": "#E6B85C",
        "gold": (230, 184, 92),
        "text_hex": "#EDF2F7",
        "text": (237, 242, 247),
        "muted_hex": "#A3B4C8",
        "muted": (163, 180, 200),
        "series": "8分でわかる世界史",
        "default_speaker": "aivis:Shinjou Tomoharu/ノーマル",
    },
}

REKISHI_TOP_KEYS = {
    "theme", "series", "topic", "years", "hook_headline", "hook_highlights",
    "hook_sub", "cover_9x16", "cover_16x9", "canvases", "stamp_flag",
}
REKISHI_SCENE_KEYS = {
    "kind", "stamp", "stamp_flag", "flag", "flags", "credit", "hook_headline", "hook_highlights", "hook_sub", "hook_layout",
    "chapter", "chapter_title", "chapter_sub", "chapter_seconds",
    "map",
}

# Built-in deterministic Kanji -> Furigana fallback dictionary (used when explicit line "ruby" is omitted).
AUTO_RUBY_DICT: tuple[tuple[str, str], ...] = tuple(
    sorted(
        {
            "新選組": "しんせんぐみ",
            "剣客集団": "けんかくしゅうだん",
            "土方歳三": "ひじかたとしぞう",
            "近藤勇": "こんどういさみ",
            "沖田総司": "おきたそうじ",
            "池田屋事件": "いけだやじけん",
            "池田屋": "いけだや",
            "蛤御門": "はまぐりごもん",
            "禁門の変": "きんもんのへん",
            "京都御所": "きょうとごしょ",
            "鳥羽・伏見": "とば・ふしみ",
            "鳥羽伏見": "とばふしみ",
            "五稜郭": "ごりょうかく",
            "箱館戦争": "はこだてせんそう",
            "箱館": "はこだて",
            "幕末": "ばくまつ",
            "幕府": "ばくふ",
            "薩摩": "さつま",
            "長州": "ちょうしゅう",
            "薩長同盟": "さっちょうどうめい",
            "新政府軍": "しんせいふぐん",
            "浅葱色": "あさぎいろ",
            "羽織": "はおり",
            "局中法度": "きょくちゅうはっと",
            "切腹": "せっぷく",
            "浪士": "ろうし",
            "最新鋭": "さいしんえい",
            "大砲": "たいほう",
            "銃火器": "じゅうかき",
            "洋式銃": "ようしきじゅう",
            "白兵戦": "はくへいせん",
            "三川合流": "さんせんごうりゅう",
            "朝鮮戦争": "ちょうせんせんそう",
            "朝鮮半島": "ちょうせんはんとう",
            "北緯38度線": "ほくいさんじゅうはちどせん",
            "38度線": "さんじゅうはちどせん",
            "北緯": "ほくい",
            "休戦協定": "きゅうせんきょうてい",
            "休戦": "きゅうせん",
            "終戦": "しゅうせん",
            "仁川上陸作戦": "いんちょんじょうりくさくせん",
            "仁川": "いんちょん",
            "釜山橋頭堡": "ぷさんきょうとうほ",
            "釜山": "ぷさん",
            "洛東江": "らくとうこう",
            "板門店": "はんもんてん",
            "平壌": "ぴょんやん",
            "鴨緑江": "おうりょっこう",
            "国連軍": "こくれんぐん",
            "北朝鮮軍": "きたちょうせんぐん",
            "韓国軍": "かんこくぐん",
            "中国人民志願軍": "ちゅうごくじんみんしがんぐん",
            "義勇軍": "ぎゆうぐん",
            "奇襲上陸": "きしゅうじょうりく",
            "補給路": "ほきゅうろ",
            "干満差": "かんまんさ",
            "民族": "みんぞく",
            "分断": "ぶんだん",
            "砲火": "ほうか",
            "陥落": "かんらく",
            "最強": "さいきょう",
            "最悪": "さいあく",
            "突然": "とつぜん",
            "逆転": "ぎゃくてん",
        }.items(),
        key=lambda kv: len(kv[0]),
        reverse=True,
    )
)


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def ease_out_cubic(v: float) -> float:
    v = clamp(v)
    return 1.0 - (1.0 - v) ** 3


def cinema_drive(u: float) -> float:
    """Bold documentary motion curve: strong immediate velocity from frame 0 (slope ~1.42), zero start lag, zero jitter."""
    x = clamp(u)
    return 0.58 * x + 0.42 * (1.0 - (1.0 - x) ** 2.0)


def hex_rgb(color, default=(214, 56, 38)) -> tuple[int, int, int]:
    if isinstance(color, (tuple, list)) and len(color) >= 3:
        return (int(color[0]), int(color[1]), int(color[2]))
    s = str(color or "").strip().lstrip("#")
    if len(s) == 6:
        try:
            return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
        except ValueError:
            pass
    return default


def get_theme(release_or_data) -> dict:
    if isinstance(release_or_data, dict):
        rk = release_or_data.get("rekishi") or {}
    else:
        extra = getattr(release_or_data, "extra", None) or {}
        rk = extra.get("rekishi") or {}
    tname = str((rk if isinstance(rk, dict) else {}).get("theme") or "nihonshi").strip().lower()
    return THEMES.get(tname, THEMES["nihonshi"])


@lru_cache(maxsize=4)
def _font_file(prefer: str = "mincho") -> str:
    if prefer == "gothic":
        candidates = (
            GOTHIC_PATH,
            Path(FALLBACK_SANS),
            Path("C:/Windows/Fonts/YuGothB.ttc"),
            Path("C:/Windows/Fonts/msgothic.ttc"),
            MINCHO_PATH,
        )
    else:
        candidates = (
            MINCHO_PATH,
            SERIF_VAR_PATH,
            Path(FALLBACK_SERIF),
            Path("C:/Windows/Fonts/yuminb.ttf"),
            GOTHIC_PATH,
        )
    for c in candidates:
        if c.is_file():
            return str(c)
    return ""


@lru_cache(maxsize=128)
def get_font(size: int, prefer: str = "mincho"):
    fp = _font_file(prefer)
    if fp:
        try:
            f = ImageFont.truetype(fp, int(size), index=0) if fp.lower().endswith(".ttc") else ImageFont.truetype(fp, int(size))
            if fp.endswith("NotoSerifJP-wght.ttf"):
                try:
                    f.set_variation_by_axes([900])
                except Exception:
                    pass
            return f
        except Exception:
            pass
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# 1. Widescreen Subtitle Chunking & Furigana (ルビ) Parser / Renderer
# ---------------------------------------------------------------------------

_CLAUSE_SPLIT_RE = re.compile(r"(?<=[、，。！？!?])")
_INLINE_RUBY_RE = re.compile(
    r"\{([^{}|]+)\|([^{}|]+)\}"
    r"|([一-龥々ヶヵ]+|[0-9０-９]+[一-龥々ヶヵ]+)\[([^\]\s]+)\]"
)


def strip_ruby_markup(text: str) -> str:
    """Strip `{base|ruby}` and `漢字[かんじ]` markup down to pure base Japanese characters."""
    if not text:
        return ""
    return _INLINE_RUBY_RE.sub(lambda m: m.group(1) if m.group(1) is not None else m.group(3), text)


def _auto_ruby_tokens(plain: str) -> list[tuple[str, str]]:
    """Deterministic dictionary-based Furigana fallback when explicit `ruby` markup is omitted."""
    if not plain:
        return []
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(plain)
    while i < n:
        matched = False
        for word, reading in AUTO_RUBY_DICT:
            if plain.startswith(word, i):
                tokens.append((word, reading))
                i += len(word)
                matched = True
                break
        if not matched:
            start = i
            i += 1
            while i < n and not any(plain.startswith(w, i) for w, _ in AUTO_RUBY_DICT):
                i += 1
            tokens.append((plain[start:i], ""))
    return tokens


_DIGIT_START_RE = re.compile(r"^[0-9０-９]")


def parse_ruby_tokens(plain_text: str, ruby_markup: str = "") -> list[tuple[str, str]]:
    """Parse `ruby_markup` (`漢字[ふりがな]` or `{語句|ふりがな}`) aligned against `plain_text`.

    Invariant: `"".join(base for base, _ in tokens) == plain_text` is ALWAYS preserved.
    Arabic-numeral tokens (e.g. `1868年`, `1953年`, `38度線`) keep empty ruby so numbers never get wide kana gaps.
    """
    clean_plain = (plain_text or "").replace("\n", "")
    if not clean_plain:
        return []
    raw_ruby = (ruby_markup or "").replace("\n", "").strip()
    if not raw_ruby:
        return [(b, "" if _DIGIT_START_RE.match(b) else r) for b, r in _auto_ruby_tokens(clean_plain)]

    tokens: list[tuple[str, str]] = []
    pos = 0
    for m in _INLINE_RUBY_RE.finditer(raw_ruby):
        if m.start() > pos:
            tokens.append((raw_ruby[pos:m.start()], ""))
        if m.group(1) is not None:
            b_seg, r_seg = m.group(1), m.group(2).strip()
        else:
            b_seg, r_seg = m.group(3), m.group(4).strip()
        if _DIGIT_START_RE.match(b_seg):
            r_seg = ""
        tokens.append((b_seg, r_seg))
        pos = m.end()
    if pos < len(raw_ruby):
        tokens.append((raw_ruby[pos:], ""))

    reconstructed = "".join(b for b, _ in tokens)
    if reconstructed != clean_plain:
        # Normalize percentage or whitespace discrepancy if any, otherwise fallback cleanly
        reconstructed_pct = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", reconstructed)
        if reconstructed_pct == clean_plain:
            norm_tokens: list[tuple[str, str]] = []
            for b, r in tokens:
                norm_tokens.append((re.sub(r"([0-9０-９])パーセント", r"\g<1>％", b), r))
            if "".join(b for b, _ in norm_tokens) == clean_plain:
                return norm_tokens
        return _auto_ruby_tokens(clean_plain)
    return tokens


def slice_ruby_tokens(tokens: list[tuple[str, str]], start_char: int, end_char: int) -> list[tuple[str, str]]:
    """Extract the exact `(base, ruby)` token list covering `plain_text[start_char:end_char]`."""
    if start_char >= end_char or not tokens:
        return []
    out: list[tuple[str, str]] = []
    cur = 0
    for base, ruby in tokens:
        nxt = cur + len(base)
        if nxt <= start_char:
            cur = nxt
            continue
        if cur >= end_char:
            break
        s0 = max(0, start_char - cur)
        s1 = min(len(base), end_char - cur)
        sub_base = base[s0:s1]
        if s0 == 0 and s1 == len(base):
            out.append((sub_base, ruby))
        elif ruby and len(base) > 0:
            # Proportional ruby fallback only if a card boundary ever cuts a ruby token
            r0 = round(len(ruby) * (s0 / len(base)))
            r1 = round(len(ruby) * (s1 / len(base)))
            out.append((sub_base, ruby[r0:r1]))
        else:
            out.append((sub_base, ""))
        cur = nxt
    return out


def _wrap_widescreen_card(card_text: str) -> str:
    """Wrap a widescreen `16:9` subtitle card into 1 row (<= 27 chars) or 2 balanced rows (<= 26 chars/row)."""
    flat = " ".join((card_text or "").strip().splitlines()).strip()
    if not flat:
        return ""
    if len(flat) <= 27:
        return flat
    rows = split_balanced_rows(
        flat,
        max_rows=2,
        max_chars_one=27,
        target_max_chars=25,
        strip_comma_at_break=False,
    )
    return "\n".join(rows[:2])


def rekishi_caption_chunks(line: str) -> list[str]:
    """Widescreen `16:9` (`1920x1080`) documentary subtitle chunker.

    Keeps natural Japanese sentences whole on 1–2 wide Mincho rows (up to ~46 chars per card) so subtitles
    rest calmly for 3–5 seconds without rapid vertical-short blinking, splitting longer sentences strictly at
    natural clause boundaries while honoring `kinsoku` and atomic date/number tokens.
    """
    s = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", (line or "").strip())
    if not s:
        return []
    if len(s) <= 46:
        return [_wrap_widescreen_card(s)]

    raw_parts = [p.strip() for p in _CLAUSE_SPLIT_RE.split(s) if p.strip()]
    clauses: list[str] = []
    idx = 0
    while idx < len(raw_parts):
        cur = raw_parts[idx]
        while idx + 1 < len(raw_parts) and has_unclosed_quote(cur, "".join(raw_parts[idx + 1:])):
            idx += 1
            cur += raw_parts[idx]
        clauses.append(cur)
        idx += 1

    cards: list[str] = []
    buf = ""
    for cl in clauses:
        if not buf:
            buf = cl
        elif len(buf + cl) <= 44 or len(buf.rstrip("、，。")) <= 7:
            buf += cl
        else:
            cards.append(buf)
            buf = cl
    if buf:
        if cards and len(buf.rstrip("、，。！？!?")) <= 7 and len(cards[-1] + buf) <= 48:
            cards[-1] += buf
        else:
            cards.append(buf)

    # Split any single >=49-char comma-less clause cleanly via atomic_phrases
    final_cards: list[str] = []
    for c in cards:
        if len(c) <= 48:
            final_cards.append(_wrap_widescreen_card(c))
        else:
            toks = atomic_phrases(c)
            mid = len(c) // 2
            acc = ""
            best_k = None
            best_d = 1e9
            for k in range(1, len(toks)):
                l_s = "".join(toks[:k])
                r_s = "".join(toks[k:])
                if len(l_s) >= 10 and len(r_s) >= 10 and r_s[0] not in NO_START and l_s[-1] not in NO_END and not has_unclosed_quote(l_s, r_s):
                    d = abs(len(l_s) - mid)
                    if d < best_d:
                        best_d = d
                        best_k = k
            if best_k is not None:
                final_cards.append(_wrap_widescreen_card("".join(toks[:best_k])))
                final_cards.append(_wrap_widescreen_card("".join(toks[best_k:])))
            else:
                final_cards.append(_wrap_widescreen_card(c))
    return [c for c in final_cards if c]


_HIGHLIGHT_RE = re.compile(
    r"「[^」]{1,18}」|『[^』]{1,18}』"
    r"|(?:文久|元治|慶応|明治|大正|昭和|平成|令和)[0-9０-９元]+年"
    r"|[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百)?(?:年間|年後|年前|年|か月|ヶ月|月|日間|日|時間|分|秒|度線|度|人|万人|名|倍|％|%|km|キロ)"
)


def _highlight_mask(row_text: str, keywords: tuple[str, ...]) -> list[bool]:
    mask = [False] * len(row_text)
    for kw in keywords:
        if not kw:
            continue
        pos = 0
        while True:
            at = row_text.find(kw, pos)
            if at < 0:
                break
            for k in range(at, at + len(kw)):
                mask[k] = True
            pos = at + len(kw)
    for m in _HIGHLIGHT_RE.finditer(row_text):
        for k in range(m.start(), m.end()):
            mask[k] = True
    return mask


_SUBTITLE_BAR_CACHE: dict[tuple, tuple[tuple[int, int, int, int, int, int, int, int], Image.Image, Image.Image, Image.Image, Image.Image]] = {}


def _build_subtitle_bar_static(
    card_text: str,
    row_ruby_tokens: list[list[tuple[str, str]]],
    theme: dict,
    keywords: tuple[str, ...],
):
    rows = [r for r in (card_text or "").splitlines() if r.strip()]
    if not rows:
        return None
    n_rows = min(2, len(rows))
    rows = rows[:n_rows]
    tokens_per_row = row_ruby_tokens[:n_rows] if len(row_ruby_tokens) >= n_rows else [_auto_ruby_tokens(r) for r in rows]
    tok_key = tuple(tuple(r_toks) for r_toks in tokens_per_row)
    cache_key = (card_text, tok_key, theme["name"], tuple(keywords))
    if cache_key in _SUBTITLE_BAR_CACHE:
        return _SUBTITLE_BAR_CACHE[cache_key]

    bar_x0, bar_x1 = 112, W - 112
    bar_y0, bar_y1 = (882, 1044) if n_rows == 1 else (830, 1054)
    rx0, ry0 = bar_x0 - 2, bar_y0 - 2
    rx1, ry1 = bar_x1 + 6, bar_y1 + 8
    rw_box, rh_box = rx1 - rx0, ry1 - ry0
    bw, bh = bar_x1 - bar_x0, bar_y1 - bar_y0

    bg_r, bg_g, bg_b = theme["bg"]
    tint = Image.new("RGBA", (bw, bh), (bg_r, bg_g, bg_b, 218))
    bar_mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(bar_mask).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=14, fill=255)

    chrome = Image.new("RGBA", (rw_box, rh_box), (0, 0, 0, 0))
    cd = ImageDraw.Draw(chrome, "RGBA")
    ox, oy = bar_x0 - rx0, bar_y0 - ry0
    cd.rounded_rectangle((ox + 3, oy + 6, ox + bw + 3, oy + bh + 6), radius=15, fill=(0, 0, 0, 138))

    rim = Image.new("RGBA", (rw_box, rh_box), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim, "RGBA")
    gr, gg, gb = theme["gold"]
    ar, ag, ab = theme["accent"]
    rd.rounded_rectangle((ox, oy, ox + bw - 1, oy + bh - 1), radius=14, outline=(gr, gg, gb, 112), width=2)
    rd.line((ox + 18, oy + 1, ox + bw - 18, oy + 1), fill=(gr, gg, gb, 195), width=2)
    rd.rounded_rectangle((ox + 18, oy + 22, ox + 25, oy + bh - 22), radius=3, fill=(ar, ag, ab, 238))

    base_sz = 45 if n_rows == 1 else 40
    ruby_sz = 20 if n_rows == 1 else 18
    max_text_w = bw - 110
    f_base1 = get_font(base_sz, "mincho")

    def measure_row_tokens(toks, fb) -> float:
        return sum(fb.getlength(b_txt) for b_txt, _ in toks)

    while base_sz > 30 and any(measure_row_tokens(toks, f_base1) > max_text_w for toks in tokens_per_row):
        base_sz -= 2
        ruby_sz = max(15, round(base_sz * 0.44))
        f_base1 = get_font(base_sz, "mincho")

    SS = 2
    fb2 = get_font(base_sz * SS, "mincho")
    fr2 = get_font(ruby_sz * SS, "mincho")
    bw2, bh2 = bw * SS, bh * SS
    txt_lay2 = Image.new("RGBA", (bw2, bh2), (0, 0, 0, 0))
    td2 = ImageDraw.Draw(txt_lay2, "RGBA")

    text_rgb = theme["text"]
    hl_rgb = theme["gold"]
    ruby_rgb = (
        min(255, int(text_rgb[0] * 0.96)),
        min(255, int(text_rgb[1] * 0.95)),
        min(255, int(text_rgb[2] * 0.92)),
    )
    row_baselines_1x = [114] if n_rows == 1 else [92, 190]

    for r_idx, (row_str, toks) in enumerate(zip(rows, tokens_per_row)):
        hl_chars = _highlight_mask(row_str, keywords)
        spans2 = []
        total_w2 = 0.0
        c_cursor = 0
        for b_txt, r_txt in toks:
            bw_seg = fb2.getlength(b_txt)
            seg_hl = hl_chars[c_cursor:c_cursor + len(b_txt)]
            c_cursor += len(b_txt)
            spans2.append((b_txt, r_txt, bw_seg, seg_hl))
            total_w2 += bw_seg

        cur_x2 = (bw2 - total_w2) * 0.5
        base_y2 = row_baselines_1x[r_idx] * SS
        ruby_y2 = base_y2 - round(base_sz * SS * 0.95)
        prev_ruby_right2 = -1e9

        for b_txt, r_txt, bw_seg, seg_hl in spans2:
            for ch_i, ch in enumerate(b_txt):
                cx_i = cur_x2 + fb2.getlength(b_txt[:ch_i])
                is_hl = ch_i < len(seg_hl) and seg_hl[ch_i]
                fill_c = (*hl_rgb, 255) if is_hl else (*text_rgb, 255)
                td2.text((cx_i, base_y2 + 4), ch, font=fb2, fill=(0, 0, 0, 185), anchor="ls",
                         stroke_width=8, stroke_fill=(0, 0, 0, 185))
                td2.text((cx_i, base_y2), ch, font=fb2, fill=fill_c, anchor="ls",
                         stroke_width=5, stroke_fill=(4, 6, 10, 248))

            if r_txt:
                f_r_use = fr2
                rw_seg = f_r_use.getlength(r_txt)
                max_rw = bw_seg * 1.24
                if rw_seg > max_rw:
                    fit_sz2 = max(24, int(math.floor(ruby_sz * SS * (max_rw / max(1.0, rw_seg)))))
                    f_r_use = get_font(fit_sz2, "mincho")
                    rw_seg = f_r_use.getlength(r_txt)
                center_x2 = cur_x2 + bw_seg * 0.5
                is_all_hl = bool(seg_hl) and all(seg_hl)
                r_col = (*hl_rgb, 248) if is_all_hl else (*ruby_rgb, 246)
                if len(r_txt) >= 2 and bw_seg > rw_seg * 1.45:
                    gap = min(ruby_sz * SS * 0.38, (bw_seg * 0.84 - rw_seg) / max(1, len(r_txt) - 1))
                    tracked_w = rw_seg + gap * (len(r_txt) - 1)
                    rx2 = max(prev_ruby_right2 + 6.0, center_x2 - tracked_w * 0.5)
                    for rc in r_txt:
                        td2.text((rx2, ruby_y2 + 2), rc, font=f_r_use, fill=(0, 0, 0, 210), anchor="ls",
                                 stroke_width=5, stroke_fill=(0, 0, 0, 210))
                        td2.text((rx2, ruby_y2), rc, font=f_r_use, fill=r_col, anchor="ls",
                                 stroke_width=3, stroke_fill=(4, 6, 10, 246))
                        rx2 += f_r_use.getlength(rc) + gap
                    prev_ruby_right2 = rx2 - gap
                else:
                    rx2 = max(prev_ruby_right2 + 6.0, center_x2 - rw_seg * 0.5)
                    td2.text((rx2, ruby_y2 + 2), r_txt, font=f_r_use, fill=(0, 0, 0, 210), anchor="ls",
                             stroke_width=5, stroke_fill=(0, 0, 0, 210))
                    td2.text((rx2, ruby_y2), r_txt, font=f_r_use, fill=r_col, anchor="ls",
                             stroke_width=3, stroke_fill=(4, 6, 10, 246))
                    prev_ruby_right2 = rx2 + rw_seg
            cur_x2 += bw_seg

    txt_lay1 = txt_lay2.resize((bw, bh), Image.Resampling.LANCZOS)
    rim.alpha_composite(txt_lay1, (ox, oy))
    if len(_SUBTITLE_BAR_CACHE) >= 160:
        _SUBTITLE_BAR_CACHE.pop(next(iter(_SUBTITLE_BAR_CACHE)))
    entry = ((rx0, ry0, rx1, ry1, bar_x0, bar_y0, bar_x1, bar_y1), tint, bar_mask, chrome, rim)
    _SUBTITLE_BAR_CACHE[cache_key] = entry
    return entry


def draw_rekishi_subtitle_bar(
    frame_rgb: Image.Image,
    card_text: str,
    row_ruby_tokens: list[list[tuple[str, str]]],
    theme: dict,
    keywords: tuple[str, ...] = (),
) -> Image.Image:
    """Render Furigana-topped (`ふりがな`) Shippori Mincho subtitles inside a frosted lower cinema bar (`1920x1080`)."""
    built = _build_subtitle_bar_static(card_text, row_ruby_tokens, theme, keywords)
    if built is None:
        return frame_rgb
    (rx0, ry0, rx1, ry1, bar_x0, bar_y0, bar_x1, bar_y1), tint, bar_mask, chrome, rim_txt = built
    region = frame_rgb.crop((rx0, ry0, rx1, ry1)).convert("RGBA")
    raw_patch = frame_rgb.crop((bar_x0, bar_y0, bar_x1, bar_y1)).convert("RGB")
    if _cv2 is not None:
        b_arr = _cv2.GaussianBlur(np.asarray(raw_patch, dtype=np.uint8), (0, 0), 11.0)
        patch = Image.fromarray(b_arr, "RGB").convert("RGBA")
    else:
        patch = raw_patch.filter(ImageFilter.GaussianBlur(radius=11.0)).convert("RGBA")
    frosted = Image.alpha_composite(patch, tint)
    region = Image.alpha_composite(region, chrome)
    region.paste(frosted, (bar_x0 - rx0, bar_y0 - ry0), bar_mask)
    region = Image.alpha_composite(region, rim_txt)
    out = frame_rgb.copy()
    out.paste(region.convert("RGB"), (rx0, ry0))
    return out


# ---------------------------------------------------------------------------
# 2. Portrait-Safe Subpixel Ken Burns (`cv2.warpAffine(..., INTER_CUBIC)`)
# ---------------------------------------------------------------------------

_PLATE_CACHE: dict[tuple, tuple[Image.Image, Image.Image, tuple[float, float] | None]] = {}
_BLUR_BG_CACHE: dict[tuple, tuple[Image.Image, Image.Image]] = {}
_PORTRAIT_STAGE_CACHE: dict[tuple, tuple[Image.Image, Image.Image]] = {}


_FACE_CACHE: dict[tuple, tuple[Image.Image, tuple[float, float, float, float] | None]] = {}


def _detect_top_face(im: Image.Image) -> tuple[float, float, float, float] | None:
    """Return `(cx, cy, top_y, bot_y)` in `0..1` of the highest/main human face when YuNet is available."""
    key = (id(im), im.size)
    cached = _FACE_CACHE.get(key)
    if cached is not None and cached[0] is im:
        return cached[1]
    res = None
    try:
        boxes = faces.main_faces(faces.find(im) or [])
        if boxes:
            top_y = min(b[1] for b in boxes)
            bot_y = max(b[3] for b in boxes)
            cx = sum((b[0] + b[2]) * 0.5 for b in boxes) / len(boxes)
            cy = sum((b[1] + b[3]) * 0.5 for b in boxes) / len(boxes)
            res = (cx, cy, top_y, bot_y)
    except Exception:
        res = None
    if len(_FACE_CACHE) >= 96:
        _FACE_CACHE.pop(next(iter(_FACE_CACHE)))
    _FACE_CACHE[key] = (im, res)
    return res


_NP_SRC_CACHE: dict[tuple, tuple[Image.Image, np.ndarray]] = {}


def _warp_subpixel_box(src_rgb: Image.Image, x0: float, y0: float, cw: float, ch: float, out_w: int, out_h: int) -> Image.Image:
    """Single-pass float32 sub-pixel bicubic crop/scale via `cv2.warpAffine(..., INTER_CUBIC)`."""
    if _cv2 is not None:
        key = (id(src_rgb), src_rgb.size)
        cached_arr = _NP_SRC_CACHE.get(key)
        if cached_arr is not None and cached_arr[0] is src_rgb:
            arr = cached_arr[1]
        else:
            arr = np.asarray(src_rgb, dtype=np.uint8)
            if len(_NP_SRC_CACHE) >= 16:
                _NP_SRC_CACHE.pop(next(iter(_NP_SRC_CACHE)))
            _NP_SRC_CACHE[key] = (src_rgb, arr)
        sx = cw / float(out_w)
        sy = ch / float(out_h)
        tx = x0 + 0.5 * sx - 0.5
        ty = y0 + 0.5 * sy - 0.5
        mat = np.array([[sx, 0.0, tx], [0.0, sy, ty]], dtype=np.float32)
        warped = _cv2.warpAffine(
            arr, mat, (out_w, out_h),
            flags=_cv2.INTER_CUBIC | _cv2.WARP_INVERSE_MAP,
            borderMode=_cv2.BORDER_REPLICATE,
        )
        return Image.fromarray(warped, "RGB")
    return src_rgb.resize((out_w, out_h), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def _get_blurred_museum_bg(im: Image.Image, theme: dict) -> Image.Image:
    key = (id(im), im.size, theme["name"])
    if key in _BLUR_BG_CACHE and _BLUR_BG_CACHE[key][0] is im:
        return _BLUR_BG_CACHE[key][1]
    iw, ih = im.size
    sc = max((W * 1.12) / max(1, iw), (H * 1.12) / max(1, ih))
    nw, nh = max(W + 32, round(iw * sc)), max(H + 32, round(ih * sc))
    small = im.convert("RGB").resize((nw // 4, nh // 4), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(9))
    bg = small.resize((nw, nh), Image.Resampling.BICUBIC)
    arr = np.asarray(bg, dtype=np.float32) * 0.24 + np.array(theme["bg"], dtype=np.float32) * 0.76
    made = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    if len(_BLUR_BG_CACHE) >= 24:
        _BLUR_BG_CACHE.pop(next(iter(_BLUR_BG_CACHE)))
    _BLUR_BG_CACHE[key] = (im, made)
    return made


def _extract_photo_image(photo, u: float) -> Image.Image:
    if getattr(photo, "clip", None) is not None:
        span = max(1.5, getattr(photo.clip, "length", lambda: 5.0)())
        return photo.clip.at(clamp(u) * span).convert("RGB")
    if getattr(photo, "footage", None) is not None:
        return photo.footage.at(clamp(u) * 5.0, 5.0).convert("RGB")
    im = photo.image
    if im.mode == "RGB":
        return im
    cached_rgb = getattr(photo, "_cached_rgb_image", None)
    if cached_rgb is None or cached_rgb[0] is not im:
        cached_rgb = (im, im.convert("RGB"))
        try:
            photo._cached_rgb_image = cached_rgb
        except Exception:
            pass
    return cached_rgb[1]


@lru_cache(maxsize=1)
def _static_micro_grain() -> np.ndarray:
    """Subtle static archival paper/halide micro-texture (zero 15Hz white-noise bitrate bloat)."""
    rng = np.random.default_rng(20261230)
    g_small = rng.normal(0.0, 0.55, (H // 2, W // 2, 1)).astype(np.float32)
    return np.repeat(np.repeat(g_small, 2, axis=0), 2, axis=1)


@lru_cache(maxsize=2)
def _particle_table(theme_name: str) -> tuple[dict, ...]:
    """Deterministic multi-depth bokeh embers (`nihonshi`) or archival projector dust motes (`sekaishi`)."""
    rng = np.random.default_rng(18631869 if theme_name == "nihonshi" else 19501953)
    items = []
    count = 44
    for i in range(count):
        depth = float(rng.uniform(0.28, 1.0))
        rad = int(round(2.0 + depth * 5.8))
        d_sz = rad * 2 + 1
        yy, xx = np.mgrid[-rad:rad + 1, -rad:rad + 1].astype(np.float32)
        r2 = (xx * xx + yy * yy) / max(1.0, float(rad * rad))
        kern = np.exp(-2.35 * r2) * (r2 <= 1.05)
        if theme_name == "nihonshi":
            col = np.array([246.0, 196.0, 102.0] if (i % 3 != 0) else [232.0, 86.0, 58.0], dtype=np.float32)
            vx = float(rng.uniform(22.0, 62.0)) * (0.45 + 0.75 * depth)
            vy = -float(rng.uniform(28.0, 74.0)) * (0.45 + 0.75 * depth)
            alpha = float(rng.uniform(0.16, 0.42)) * (0.55 + 0.45 * depth)
        else:
            col = np.array([220.0, 235.0, 252.0] if (i % 4 != 0) else [236.0, 184.0, 98.0], dtype=np.float32)
            vx = float(rng.uniform(24.0, 64.0)) * (0.45 + 0.75 * depth)
            vy = float(rng.uniform(-22.0, 26.0)) * (0.45 + 0.75 * depth)
            alpha = float(rng.uniform(0.14, 0.36)) * (0.55 + 0.45 * depth)
        items.append({
            "x0": float(rng.uniform(0.0, float(W))),
            "y0": float(rng.uniform(0.0, float(H))),
            "vx": vx,
            "vy": vy,
            "amp_x": float(rng.uniform(10.0, 32.0)),
            "amp_y": float(rng.uniform(8.0, 24.0)),
            "omega": float(rng.uniform(1.05, 2.35)),
            "phase": float(rng.uniform(0.0, math.tau)),
            "rad": rad,
            "sz": d_sz,
            "kern": kern[..., None].astype(np.float32),
            "col": col,
            "alpha": alpha,
        })
    return tuple(items)


def _apply_atmospheric_particles(arr: np.ndarray, theme: dict, t_abs: float) -> None:
    """In-place additive/screen blend of drifting foreground cinema embers or projector dust motes."""
    span_w, span_h = float(W + 48), float(H + 48)
    for p in _particle_table(theme["name"]):
        ph = p["phase"]
        om = p["omega"]
        cx = ((p["x0"] + p["vx"] * t_abs + p["amp_x"] * math.sin(om * t_abs + ph)) % span_w) - 24.0
        cy = ((p["y0"] + p["vy"] * t_abs + p["amp_y"] * math.cos(om * 0.85 * t_abs + ph)) % span_h) - 24.0
        pulse = 0.72 + 0.28 * math.sin(om * 1.3 * t_abs + ph * 1.7)
        al = p["alpha"] * pulse
        rad = p["rad"]
        ix, iy = int(round(cx)), int(round(cy))
        x0, x1 = ix - rad, ix + rad + 1
        y0, y1 = iy - rad, iy + rad + 1
        if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H:
            continue
        sx0, sy0 = max(0, -x0), max(0, -y0)
        dx0, dy0 = max(0, x0), max(0, y0)
        dx1, dy1 = min(W, x1), min(H, y1)
        w_s, h_s = dx1 - dx0, dy1 - dy0
        if w_s <= 0 or h_s <= 0:
            continue
        k = p["kern"][sy0:sy0 + h_s, sx0:sx0 + w_s] * al
        patch = arr[dy0:dy1, dx0:dx1]
        arr[dy0:dy1, dx0:dx1] = patch * (1.0 - k * 0.45) + p["col"] * k


@lru_cache(maxsize=1)
def _nihonshi_lut_u8() -> np.ndarray:
    x = np.arange(256, dtype=np.float32)
    lut = np.empty((1, 256, 3), dtype=np.uint8)
    lut[0, :, 0] = np.clip(np.round(x * 1.02 + 2.0), 0, 255).astype(np.uint8)
    lut[0, :, 1] = np.clip(np.round(x * 1.00 + 1.0), 0, 255).astype(np.uint8)
    lut[0, :, 2] = np.clip(np.round(x * 0.96), 0, 255).astype(np.uint8)
    return lut


@lru_cache(maxsize=1)
def _sekaishi_mat_f32() -> np.ndarray:
    lw = np.array([0.299, 0.587, 0.114], dtype=np.float32)
    m = np.zeros((3, 4), dtype=np.float32)
    m[0, :3] = lw * 0.05
    m[0, 0] += 0.93
    m[1, :3] = lw * 0.03
    m[1, 1] += 0.97
    m[1, 3] = 1.0
    m[2, :3] = lw * 0.02
    m[2, 2] += 1.02
    m[2, 3] = 3.5
    return m


@lru_cache(maxsize=1)
def _widescreen_vignette_u8() -> np.ndarray:
    v = np.clip(np.round(_widescreen_vignette_mul() * 255.0), 0, 255).astype(np.uint8)
    return np.broadcast_to(v, (H, W, 3)).copy()


@lru_cache(maxsize=1)
def _static_micro_grain_u8() -> tuple[np.ndarray, np.ndarray]:
    g = np.round(_static_micro_grain()).astype(np.int16)
    pos = np.broadcast_to(np.clip(g, 0, 16).astype(np.uint8), (H, W, 3)).copy()
    neg = np.broadcast_to(np.clip(-g, 0, 16).astype(np.uint8), (H, W, 3)).copy()
    return pos, neg


def _apply_atmospheric_particles_u8(arr_u8: np.ndarray, theme: dict, t_abs: float) -> None:
    """In-place blend of 44 tiny drifting bokeh embers / projector dust motes directly on uint8 frame."""
    span_w, span_h = float(W + 48), float(H + 48)
    for p in _particle_table(theme["name"]):
        ph = p["phase"]
        om = p["omega"]
        cx = ((p["x0"] + p["vx"] * t_abs + p["amp_x"] * math.sin(om * t_abs + ph)) % span_w) - 24.0
        cy = ((p["y0"] + p["vy"] * t_abs + p["amp_y"] * math.cos(om * 0.85 * t_abs + ph)) % span_h) - 24.0
        pulse = 0.72 + 0.28 * math.sin(om * 1.3 * t_abs + ph * 1.7)
        al = p["alpha"] * pulse
        rad = p["rad"]
        ix, iy = int(round(cx)), int(round(cy))
        x0, x1 = ix - rad, ix + rad + 1
        y0, y1 = iy - rad, iy + rad + 1
        if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H:
            continue
        sx0, sy0 = max(0, -x0), max(0, -y0)
        dx0, dy0 = max(0, x0), max(0, y0)
        dx1, dy1 = min(W, x1), min(H, y1)
        w_s, h_s = dx1 - dx0, dy1 - dy0
        if w_s <= 0 or h_s <= 0:
            continue
        k = p["kern"][sy0:sy0 + h_s, sx0:sx0 + w_s] * al
        patch_f = arr_u8[dy0:dy1, dx0:dx1].astype(np.float32)
        blended = patch_f * (1.0 - k * 0.45) + p["col"] * k
        arr_u8[dy0:dy1, dx0:dx1] = np.clip(blended, 0.0, 255.0).astype(np.uint8)


def _grade_archival_widescreen(frame_rgb: Image.Image, theme: dict, frame_idx: int = 0, add_vignette: bool = True) -> Image.Image:
    """Apply warm museum (`nihonshi`) or silver-halide archive (`sekaishi`) grade + live drifting atmospheric particles."""
    rgb_im = frame_rgb if frame_rgb.mode == "RGB" else frame_rgb.convert("RGB")
    t_abs = frame_idx / float(FPS)
    if _cv2 is not None:
        u8 = np.asarray(rgb_im, dtype=np.uint8)
        if theme["name"] == "nihonshi":
            u8 = _cv2.LUT(u8, _nihonshi_lut_u8())
        else:
            u8 = _cv2.transform(u8, _sekaishi_mat_f32())
        if add_vignette:
            u8 = _cv2.multiply(u8, _widescreen_vignette_u8(), scale=1.0 / 255.0)
        else:
            u8 = u8.copy()
        _apply_atmospheric_particles_u8(u8, theme, t_abs)
        g_pos, g_neg = _static_micro_grain_u8()
        u8 = _cv2.add(u8, g_pos)
        u8 = _cv2.subtract(u8, g_neg)
        return Image.fromarray(u8, "RGB")

    arr = np.asarray(rgb_im, dtype=np.float32)
    if theme["name"] == "nihonshi":
        arr[..., 0] = np.clip(arr[..., 0] * 1.02 + 2.0, 0, 255)
        arr[..., 1] = np.clip(arr[..., 1] * 1.00 + 1.0, 0, 255)
        arr[..., 2] = np.clip(arr[..., 2] * 0.96, 0, 255)
    else:
        luma = 0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]
        arr[..., 0] = np.clip(arr[..., 0] * 0.93 + luma * 0.05, 0, 255)
        arr[..., 1] = np.clip(arr[..., 1] * 0.97 + luma * 0.03 + 1.0, 0, 255)
        arr[..., 2] = np.clip(arr[..., 2] * 1.02 + luma * 0.02 + 3.5, 0, 255)
    if add_vignette:
        arr = arr * _widescreen_vignette_mul()
    _apply_atmospheric_particles(arr, theme, t_abs)
    out = np.clip(arr + _static_micro_grain(), 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGB")


@lru_cache(maxsize=1)
def _widescreen_vignette_mul() -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.5) / (W * 0.52)
    ny = (yy - H * 0.48) / (H * 0.54)
    r2 = nx * nx + ny * ny
    mul = 1.0 - 0.26 * np.clip(r2 - 0.35, 0.0, 1.4) / 1.4
    return mul[..., None].astype(np.float32)


def _convex_subpixel_box(
    src_rgb: Image.Image,
    out_w: int,
    out_h: int,
    z_a: float,
    z_b: float,
    fx_a: float,
    fy_a: float,
    fx_b: float,
    fy_b: float,
    ez: float,
    head_top_norm: float | None = None,
) -> Image.Image:
    """Single-pass unbroken `(cx, cy, z)` float32 `cv2.warpAffine(..., INTER_CUBIC)` into `(out_w, out_h)`."""
    iw, ih = float(src_rgb.width), float(src_rgb.height)
    target_ar = out_w / float(out_h)
    aspect = iw / max(1.0, ih)
    if aspect >= target_ar:
        base_ch = ih
        base_cw = base_ch * target_ar
    else:
        base_cw = iw
        base_ch = base_cw / target_ar

    cw_a, ch_a = base_cw / z_a, base_ch / z_a
    cw_b, ch_b = base_cw / z_b, base_ch / z_b

    cx_a = clamp(iw * fx_a, cw_a * 0.5, iw - cw_a * 0.5)
    cx_b = clamp(iw * fx_b, cw_b * 0.5, iw - cw_b * 0.5)
    cy_a = clamp(ih * fy_a, ch_a * 0.5, ih - ch_a * 0.5)
    cy_b = clamp(ih * fy_b, ch_b * 0.5, ih - ch_b * 0.5)

    if head_top_norm is not None:
        max_y0 = max(0.0, (head_top_norm - 0.055) * ih)
        cy_a = min(cy_a, clamp(max_y0 + ch_a * 0.5, ch_a * 0.5, ih - ch_a * 0.5))
        cy_b = min(cy_b, clamp(max_y0 + ch_b * 0.5, ch_b * 0.5, ih - ch_b * 0.5))

    z = z_a + (z_b - z_a) * ez
    cw, ch = base_cw / z, base_ch / z
    cx = cx_a + (cx_b - cx_a) * ez
    cy = cy_a + (cy_b - cy_a) * ez
    x0 = clamp(cx - cw * 0.5, 0.0, max(0.0, iw - cw))
    y0 = clamp(cy - ch * 0.5, 0.0, max(0.0, ih - ch))
    return _warp_subpixel_box(src_rgb, x0, y0, cw, ch, out_w, out_h)


def _convex_subpixel_glide(
    src_rgb: Image.Image,
    z_a: float,
    z_b: float,
    fx_a: float,
    fy_a: float,
    fx_b: float,
    fy_b: float,
    ez: float,
    head_top_norm: float | None = None,
) -> Image.Image:
    return _convex_subpixel_box(src_rgb, W, H, z_a, z_b, fx_a, fy_a, fx_b, fy_b, ez, head_top_norm=head_top_norm)


@lru_cache(maxsize=4)
def _hook_right_portrait_alpha(vp_w: int, vp_h: int) -> Image.Image:
    """Smooth left-edge cinema feather mask so right-anchored hook portraits blend seamlessly into left text stage."""
    yy, xx = np.mgrid[0:vp_h, 0:vp_w].astype(np.float32)
    lx = np.clip(xx / (vp_w * 0.26), 0.0, 1.0)
    lx = lx * lx * (3.0 - 2.0 * lx)
    ty = np.clip(yy / 32.0, 0.0, 1.0)
    by = np.clip((vp_h - 1 - yy) / 44.0, 0.0, 1.0)
    af = np.clip(lx * np.minimum(ty, by) * 255.0, 0.0, 255.0).astype(np.uint8)
    return Image.fromarray(af, "L")


def render_archival_shot(
    photo,
    u: float,
    theme: dict,
    fallback_idx: int = 0,
    frame_idx: int = 0,
    for_hook: bool = False,
) -> Image.Image:
    """Render one archival photograph or woodblock print into `1920x1080` with ONE unbroken bold camera move (ZERO double-zoom)."""
    raw = _extract_photo_image(photo, u)
    iw, ih = raw.size
    aspect = iw / max(1.0, float(ih))
    fit_mode = str(getattr(photo, "fit", "cover") or "cover").strip().lower()
    raw_move = str(getattr(photo, "move", "") or "").strip().lower()
    moves = ("push-in", "pan-right", "pull-back", "pan-left")
    mv = raw_move if raw_move else moves[fallback_idx % len(moves)]
    ez = cinema_drive(u)
    fmeta = _detect_top_face(raw)
    head_top = fmeta[2] if fmeta is not None else None

    is_vertical_portrait = (aspect < 1.04) or (fit_mode == "contain")
    if is_vertical_portrait and for_hook:
        # Stationary right-half cinema viewport (`x = 880..1920`) so subject NEVER slides left behind hook headline
        # and NEVER gets sliced by 16:9 vertical cropping, paired with ONE continuous +30% inner subpixel push-in!
        bg_blur = _get_blurred_museum_bg(raw, theme)
        stage = _convex_subpixel_box(bg_blur, W, H, 1.00, 1.10, 0.50, 0.50, 0.55, 0.47, ez).convert("RGBA")
        dark_left = Image.new("RGBA", (W, H), (*theme["bg"], 220))
        stage = Image.alpha_composite(stage, dark_left)

        vp_w, vp_h = 920, H
        fx_t, fy_t = getattr(photo, "focus", (0.50, 0.32)) or (0.50, 0.32)
        if aspect < 1.04 and fmeta is not None:
            fy_t = clamp(fmeta[1], 0.22, 0.38)
        inner = _convex_subpixel_box(
            raw, vp_w, vp_h,
            z_a=1.00, z_b=1.30,
            fx_a=clamp(fx_t - 0.03, 0.35, 0.65), fy_a=clamp(fy_t + 0.06, 0.20, 0.56),
            fx_b=clamp(fx_t + 0.02, 0.35, 0.65), fy_b=clamp(fy_t - 0.02, 0.16, 0.48),
            ez=ez,
            head_top_norm=head_top,
        ).convert("RGBA")
        inner.putalpha(_hook_right_portrait_alpha(vp_w, vp_h))
        stage.alpha_composite(inner, (W - vp_w, 0))
        return _grade_archival_widescreen(stage.convert("RGB"), theme, frame_idx=frame_idx, add_vignette=True)

    if is_vertical_portrait:
        # Wide cinema upper-body museum plate (`980x796` centered above subtitle bar — fills widescreen boldly,
        # border stays 100% stationary & intact) + ONE continuous +32% subpixel push-in INSIDE the portrait plate!
        bg_blur = _get_blurred_museum_bg(raw, theme)
        stage = _convex_subpixel_box(bg_blur, W, H, 1.00, 1.12, 0.46, 0.50, 0.54, 0.46, ez)

        vp_w, vp_h = 980, 796
        px0 = (W - vp_w) // 2
        py0 = 40

        fy_eye = clamp(fmeta[1] if fmeta is not None else 0.30, 0.20, 0.38)
        if mv in ("pull", "pull-back", "reveal"):
            z_a, z_b = 1.32, 1.00
            fy_a, fy_b = fy_eye - 0.02, fy_eye + 0.06
        else:
            z_a, z_b = 1.00, 1.32
            fy_a, fy_b = fy_eye + 0.06, fy_eye - 0.02

        inner = _convex_subpixel_box(
            raw, vp_w, vp_h,
            z_a=z_a, z_b=z_b,
            fx_a=0.48, fy_a=fy_a,
            fx_b=0.52, fy_b=fy_b,
            ez=ez,
            head_top_norm=head_top,
        )

        bx0, by0, bx1, by1 = px0 - 3, py0 - 3, px0 + vp_w + 10, py0 + vp_h + 14
        vp_key = (theme["name"], vp_w, vp_h)
        if vp_key not in _PORTRAIT_STAGE_CACHE:
            deco = Image.new("RGBA", (bx1 - bx0, by1 - by0), (0, 0, 0, 0))
            ImageDraw.Draw(deco, "RGBA").rounded_rectangle(
                (px0 - bx0 + 8, py0 - by0 + 12, px0 - bx0 + vp_w + 8, py0 - by0 + vp_h + 12),
                radius=8, fill=(0, 0, 0, 185),
            )
            gr, gg, gb = theme["gold"]
            rim = Image.new("RGBA", (bx1 - bx0, by1 - by0), (0, 0, 0, 0))
            ImageDraw.Draw(rim, "RGBA").rectangle(
                (px0 - bx0 - 2, py0 - by0 - 2, px0 - bx0 + vp_w + 1, py0 - by0 + vp_h + 1),
                outline=(gr, gg, gb, 195), width=2,
            )
            _PORTRAIT_STAGE_CACHE[vp_key] = (deco, rim)
        deco, rim = _PORTRAIT_STAGE_CACHE[vp_key]
        sub_stage = stage.crop((bx0, by0, bx1, by1)).convert("RGBA")
        sub_stage = Image.alpha_composite(sub_stage, deco)
        sub_stage.paste(inner.convert("RGBA"), (px0 - bx0, py0 - by0))
        sub_stage = Image.alpha_composite(sub_stage, rim).convert("RGB")
        stage.paste(sub_stage, (bx0, by0))
        return _grade_archival_widescreen(stage, theme, frame_idx=frame_idx, add_vignette=True)

    # Landscape / 4:3 Archival Photo or Wide Panoramic Triptych -> ONE continuous +28..32% camera move
    fx, fy = getattr(photo, "focus", (0.5, 0.38)) or (0.5, 0.38)
    if (fx, fy) == (0.5, 0.5) and fmeta is not None:
        fx, fy = fmeta[0], clamp(fmeta[1] * 0.85, 0.18, 0.46)

    dir_pan = -1.0 if (fallback_idx % 2 == 1) else 1.0
    is_wide_scroll = aspect >= 1.80

    if for_hook:
        # Opening Hook on landscape photo: confident single +28% push-in without violently swinging subjects sideways behind text
        z_a, z_b = 1.00, 1.28
        fx_a, fx_b = 0.50, clamp(fx, 0.42, 0.58)
        fy_a, fy_b = clamp(fy + 0.05, 0.22, 0.52), clamp(fy - 0.03, 0.18, 0.46)
    elif mv in ("pan-right", "pan_right"):
        z_a, z_b = (1.08, 1.34) if is_wide_scroll else (1.12, 1.36)
        fx_a, fx_b = (0.16, 0.84) if is_wide_scroll else (0.34, 0.66)
        fy_a, fy_b = clamp(fy + 0.03, 0.18, 0.72), clamp(fy - 0.03, 0.16, 0.68)
    elif mv in ("pan-left", "pan_left"):
        z_a, z_b = (1.34, 1.08) if is_wide_scroll else (1.36, 1.12)
        fx_a, fx_b = (0.84, 0.16) if is_wide_scroll else (0.66, 0.34)
        fy_a, fy_b = clamp(fy - 0.03, 0.16, 0.68), clamp(fy + 0.03, 0.18, 0.72)
    elif mv in ("pull", "pull-back", "reveal"):
        z_a, z_b = 1.30, 1.01
        fx_a, fx_b = clamp(fx, 0.35, 0.65), 0.50
        fy_a, fy_b = clamp(fy - 0.03, 0.16, 0.62), clamp(fy + 0.05, 0.22, 0.68)
    else:  # bold single push-in (+30% zoom)
        z_a, z_b = 1.01, 1.31
        fx_a, fx_b = clamp(0.50 - 0.08 * dir_pan, 0.36, 0.64), clamp(fx, 0.34, 0.66)
        fy_a, fy_b = clamp(fy + 0.05, 0.20, 0.68), clamp(fy - 0.03, 0.15, 0.60)

    warped = _convex_subpixel_glide(raw, z_a, z_b, fx_a, fy_a, fx_b, fy_b, ez, head_top_norm=head_top)
    return _grade_archival_widescreen(warped, theme, frame_idx=frame_idx, add_vignette=True)


# ---------------------------------------------------------------------------
# 3. 3D Shaded Topographic Relief Map Engine (`立体地形図`)
# ---------------------------------------------------------------------------

def _lonlat_to_merc_xy(lon: float, lat: float, z: int = 10) -> tuple[float, float]:
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lr = math.radians(max(-85.05, min(85.05, lat)))
    y = (1.0 - math.asinh(math.tan(lr)) / math.pi) / 2.0 * n
    return x, y


def _solve_perspective_coeffs(dst_pts: np.ndarray, src_pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute both Pillow's 8 perspective transform coeffs (`dst -> src`) and forward `3x3` homography (`src -> dst`)."""
    # Pillow maps output (x, y) -> input (X, Y): X = (a*x + b*y + c)/(g*x + h*y + 1)
    matrix = []
    rhs = []
    for (x, y), (X, Y) in zip(dst_pts, src_pts):
        matrix.append([x, y, 1, 0, 0, 0, -X * x, -X * y])
        matrix.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
        rhs.extend([X, Y])
    coeffs = np.linalg.solve(np.array(matrix, dtype=np.float64), np.array(rhs, dtype=np.float64))
    H_inv = np.array(
        [[coeffs[0], coeffs[1], coeffs[2]],
         [coeffs[3], coeffs[4], coeffs[5]],
         [coeffs[6], coeffs[7], 1.0]],
        dtype=np.float64,
    )
    H_fwd = np.linalg.inv(H_inv)
    return coeffs, H_fwd


def _fetch_tile_bytes(url: str) -> bytes | None:
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=9) as r:
                return r.read()
        except Exception:
            pass
    return None


def _decode_gsi_dem_tile(png_bytes: bytes | None) -> tuple[np.ndarray, np.ndarray]:
    if not png_bytes:
        return np.zeros((256, 256), dtype=np.float32), np.ones((256, 256), dtype=bool)
    im = Image.open(BytesIO(png_bytes)).convert("RGB")
    arr = np.asarray(im, dtype=np.int32)
    x = arr[..., 0] * 65536 + arr[..., 1] * 256 + arr[..., 2]
    invalid = (x == 8388608)
    elev = np.where(invalid, 0.0, np.where(x < 8388608, x * 0.01, (x - 16777216) * 0.01)).astype(np.float32)
    return elev, invalid


def _gaussian_blur_f32(arr: np.ndarray, sigma: float = 1.4) -> np.ndarray:
    rad = max(1, int(math.ceil(sigma * 3.0)))
    xs = np.arange(-rad, rad + 1, dtype=np.float32)
    k = np.exp(-0.5 * (xs / sigma) ** 2)
    k /= k.sum()
    px = np.pad(arr, ((0, 0), (rad, rad)), mode="edge")
    ox = sum(k[i] * px[:, i:i + arr.shape[1]] for i in range(len(k)))
    py = np.pad(ox, ((rad, rad), (0, 0)), mode="edge")
    return sum(k[i] * py[i:i + arr.shape[0], :] for i in range(len(k)))


_LIVE_RELIEF_CACHE: dict[tuple, Image.Image] = {}


def build_live_3d_relief_plate(box: tuple[float, float, float, float], region: str = "japan", out_size=(2560, 1440)) -> Image.Image:
    """Synthesize a high-resolution `2560x1440` 3D shaded-relief topographic map live from GSI DEM + Hillshade/Satellite."""
    key = (tuple(round(v, 4) for v in box), region, out_size)
    if key in _LIVE_RELIEF_CACHE:
        return _LIVE_RELIEF_CACHE[key]

    west, south, east, north = box
    is_jp = (region == "japan") or (128.0 <= west <= 146.0 and 30.0 <= south <= 46.0 and (east - west) <= 2.5)
    z_dem = 12 if (is_jp and (east - west) <= 0.6) else (10 if is_jp else 8)
    dem_layer = "dem_png" if is_jp else "demgm_png"

    def stitch(z_use: int, url_fn, is_dem: bool = False):
        x0f, y0f = _lonlat_to_merc_xy(west, north, z_use)
        x1f, y1f = _lonlat_to_merc_xy(east, south, z_use)
        tx0, ty0 = int(math.floor(x0f)), int(math.floor(y0f))
        tx1, ty1 = int(math.ceil(x1f)), int(math.ceil(y1f))
        cols, rows = max(1, tx1 - tx0 + 1), max(1, ty1 - ty0 + 1)
        coords = [(tx, ty) for ty in range(ty0, ty1 + 1) for tx in range(tx0, tx1 + 1)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            blobs = list(ex.map(lambda c: _fetch_tile_bytes(url_fn(z_use, c[0], c[1])), coords))
        px0, py0 = (x0f - tx0) * 256.0, (y0f - ty0) * 256.0
        px1, py1 = (x1f - tx0) * 256.0, (y1f - ty0) * 256.0
        if is_dem:
            eg = np.zeros((rows * 256, cols * 256), dtype=np.float32)
            ng = np.ones((rows * 256, cols * 256), dtype=bool)
            for (tx, ty), b in zip(coords, blobs):
                el, inv = _decode_gsi_dem_tile(b)
                r0, c0 = (ty - ty0) * 256, (tx - tx0) * 256
                eg[r0:r0 + 256, c0:c0 + 256] = el
                ng[r0:r0 + 256, c0:c0 + 256] = inv
            e_im = Image.fromarray(eg, mode="F").resize(out_size, Image.Resampling.BICUBIC, box=(px0, py0, px1, py1))
            n_im = Image.fromarray(ng.astype(np.float32) * 255.0, mode="F").resize(out_size, Image.Resampling.BILINEAR, box=(px0, py0, px1, py1))
            return np.asarray(e_im, dtype=np.float32), (np.asarray(n_im, dtype=np.float32) > 127.0)
        canvas = Image.new("RGB", (cols * 256, rows * 256), (9, 20, 38))
        for (tx, ty), b in zip(coords, blobs):
            if b:
                try:
                    canvas.paste(Image.open(BytesIO(b)).convert("RGB"), ((tx - tx0) * 256, (ty - ty0) * 256))
                except Exception:
                    pass
        return canvas.resize(out_size, Image.Resampling.BICUBIC, box=(px0, py0, px1, py1))

    try:
        elev, nodata = stitch(z_dem, lambda z, x, y: f"https://cyberjapandata.gsi.go.jp/xyz/{dem_layer}/{z}/{x}/{y}.png", is_dem=True)
        if is_jp:
            sat = np.asarray(stitch(z_dem, lambda z, x, y: f"https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{x}/{y}.jpg"), dtype=np.float32)
            pale = np.asarray(stitch(z_dem, lambda z, x, y: f"https://cyberjapandata.gsi.go.jp/xyz/pale/{z}/{x}/{y}.png"), dtype=np.float32)
        else:
            sat = np.asarray(stitch(max(4, z_dem - 1), lambda z, x, y: f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"), dtype=np.float32)
            pale = None
    except Exception:
        fallback = Image.new("RGB", out_size, (10, 22, 40))
        _LIVE_RELIEF_CACHE[key] = fallback
        return fallback

    mid_lat = 0.5 * (south + north)
    cell_m = max(5.0, ((east - west) * 111320.0 * math.cos(math.radians(mid_lat))) / out_size[0])
    z_exag = 3.8 if is_jp else 7.8
    el_s = _gaussian_blur_f32(elev, sigma=1.5)
    dy, dx = np.gradient(el_s * z_exag, cell_m, cell_m)
    slope = np.arctan(np.hypot(dx, dy))
    aspect = np.arctan2(-dx, dy)

    def _sh(az_d, alt_d):
        az, ze = math.radians(az_d), math.radians(90.0 - alt_d)
        return np.clip(np.cos(ze) * np.cos(slope) + np.sin(ze) * np.sin(slope) * np.cos(az - aspect), 0.0, 1.0)

    ao = 1.0 - 0.30 * np.clip(slope / (math.pi * 0.38), 0.0, 1.0)
    hs = np.clip((0.60 * _sh(315.0, 35.0) + 0.24 * _sh(270.0, 26.0) + 0.16 * _sh(50.0, 58.0)) * ao, 0.0, 1.0)

    h_norm = np.clip(elev / (580.0 if is_jp else 1450.0), 0.0, 1.0)[..., None]
    low_c = np.array([34.0, 36.0, 34.0] if is_jp else [34.0, 48.0, 46.0], dtype=np.float32)
    mid_c = np.array([58.0, 74.0, 50.0] if is_jp else [72.0, 78.0, 68.0], dtype=np.float32)
    hi_c = np.array([168.0, 136.0, 86.0] if is_jp else [174.0, 150.0, 114.0], dtype=np.float32)
    hypso = np.where(h_norm < 0.25, low_c * (1.0 - h_norm / 0.25) + mid_c * (h_norm / 0.25),
                     mid_c * (1.0 - (h_norm - 0.25) / 0.75) + hi_c * ((h_norm - 0.25) / 0.75))
    land = (hypso * 0.72 + sat * 0.28) * (0.28 + 1.40 * (hs[..., None] ** 0.90)) + np.clip(hs[..., None] - 0.60, 0.0, 0.40) * 145.0 * np.array([1.0, 0.86, 0.64])

    if is_jp and pale is not None:
        is_w = ((pale[..., 2] - pale[..., 0]) > 24.0) & (pale[..., 2] > 185.0)
        wm = np.asarray(Image.fromarray(is_w.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.4)), dtype=np.float32)[..., None] / 255.0
        comp = land * (1.0 - wm * 0.90) + np.array([26.0, 84.0, 136.0], dtype=np.float32) * (wm * 0.90)
    else:
        land_raw = (~nodata & (elev > -5.0)).astype(np.uint8) * 255
        lim = Image.fromarray(land_raw)
        lm = np.asarray(lim.filter(ImageFilter.GaussianBlur(1.4)), dtype=np.float32)[..., None] / 255.0
        sn = np.asarray(lim.filter(ImageFilter.GaussianBlur(14.0)), dtype=np.float32)[..., None] / 255.0
        sw = np.asarray(lim.filter(ImageFilter.GaussianBlur(46.0)), dtype=np.float32)[..., None] / 255.0
        sea = np.array([6.0, 15.0, 30.0]) * (1.0 - sw) + np.array([14.0, 42.0, 74.0]) * sw
        sea = sea * (1.0 - sn * 0.74) + np.array([34.0, 92.0, 140.0]) * (sn * 0.74) + sat * 0.10
        comp = land * lm + sea * (1.0 - lm)

    plate = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8), "RGB")
    _LIVE_RELIEF_CACHE[key] = plate
    return plate


def _draw_tactical_polyline(
    draw: ImageDraw.ImageDraw,
    pts: list[tuple[float, float]],
    progress: float,
    color_rgb: tuple[int, int, int],
    width: int = 7,
    dashed: bool = False,
    arrow_head: bool = True,
    t_abs: float = 0.0,
):
    if progress <= 0.02 or len(pts) < 2:
        return
    segs = [(a, b, math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:])]
    tot = sum(s[2] for s in segs)
    if tot <= 2.0:
        return
    target = tot * clamp(progress)
    sub_pts = [pts[0]]
    acc = 0.0
    for a, b, sl in segs:
        if acc + sl <= target:
            sub_pts.append(b)
            acc += sl
        else:
            r = (target - acc) / max(1e-5, sl)
            sub_pts.append((a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r))
            break
    if len(sub_pts) < 2:
        return

    if dashed:
        dense: list[tuple[float, float]] = [sub_pts[0]]
        for a, b in zip(sub_pts, sub_pts[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            steps = max(1, int(d / 16.0))
            for k in range(1, steps + 1):
                u = k / steps
                dense.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
        for i in range(0, len(dense) - 1, 2):
            draw.line([dense[i], dense[i + 1]], fill=(0, 0, 0, 215), width=width + 5)
            draw.line([dense[i], dense[i + 1]], fill=(*color_rgb, 248), width=width)
    else:
        draw.line(sub_pts, fill=(*color_rgb, 76), width=width + 12, joint="curve")
        draw.line(sub_pts, fill=(0, 0, 0, 215), width=width + 6, joint="curve")
        draw.line(sub_pts, fill=(*color_rgb, 252), width=width, joint="curve")
        if arrow_head and target > 36.0:
            spacing = 74.0
            shift = (t_abs * 135.0) % spacing
            d_pos = shift
            sub_segs = [(a, b, math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(sub_pts, sub_pts[1:])]
            while d_pos < target - 18.0:
                walk = 0.0
                for sa, sb, ssl in sub_segs:
                    if walk + ssl >= d_pos and ssl > 1e-4:
                        rr = (d_pos - walk) / ssl
                        bx = sa[0] + (sb[0] - sa[0]) * rr
                        by = sa[1] + (sb[1] - sa[1]) * rr
                        ang_b = math.atan2(sb[1] - sa[1], sb[0] - sa[0])
                        ch_l = max(8.0, width * 1.15)
                        w1 = (bx - ch_l * math.cos(ang_b - 0.65), by - ch_l * math.sin(ang_b - 0.65))
                        w2 = (bx - ch_l * math.cos(ang_b + 0.65), by - ch_l * math.sin(ang_b + 0.65))
                        draw.line([w1, (bx, by), w2], fill=(255, 252, 235, 228), width=3)
                        break
                    walk += ssl
                d_pos += spacing

    if arrow_head and len(sub_pts) >= 2:
        tx, ty = sub_pts[-1]
        px, py = sub_pts[-2]
        ang = math.atan2(ty - py, tx - px)
        ah = max(20, width * 2.95)
        a1 = (tx - ah * math.cos(ang - 0.52), ty - ah * math.sin(ang - 0.52))
        a2 = (tx - ah * math.cos(ang + 0.52), ty - ah * math.sin(ang + 0.52))
        draw.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 235))
        ph = (t_abs * 1.75) % 1.0
        rr = 10.0 + 38.0 * ph
        al = int(205 * ((1.0 - ph) ** 1.35))
        draw.ellipse((tx - rr, ty - rr, tx + rr, ty + rr), outline=(*color_rgb, al), width=3)


def _draw_curved_tactical_arrow(
    draw: ImageDraw.ImageDraw,
    p0: tuple[float, float],
    p1: tuple[float, float],
    progress: float,
    color_rgb: tuple[int, int, int],
    bend: float = -110.0,
    width: int = 8,
    dashed: bool = False,
    t_abs: float = 0.0,
):
    if progress <= 0.02:
        return
    mx, my = (p0[0] + p1[0]) * 0.5, (p0[1] + p1[1]) * 0.5
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    dist = math.hypot(dx, dy) or 1.0
    cx, cy = mx - (dy / dist) * bend, my + (dx / dist) * bend
    steps = 56
    max_i = max(2, int(round(steps * clamp(progress))))
    pts = []
    for i in range(max_i + 1):
        u = i / steps
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * cx + u ** 2 * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * cy + u ** 2 * p1[1]
        pts.append((x, y))
    _draw_tactical_polyline(draw, pts, 1.0, color_rgb, width=width, dashed=dashed, arrow_head=True, t_abs=t_abs)


def _draw_frosted_tactical_callout(
    frame_rgba: Image.Image,
    pin_xy: tuple[float, float],
    spec: dict,
    theme: dict,
    u: float,
    t_abs: float,
    placed_boxes: list[tuple[float, float, float, float]],
) -> Image.Image:
    """Frosted-glass documentary tactical callout card + pulsing radar target pin in `1920x1080` widescreen."""
    fin = float(spec.get("fade_in", 0.0))
    pop = ease_out_cubic(clamp((u - fin) / 0.22)) if fin > 0 else 1.0
    if pop <= 0.03:
        return frame_rgba

    px, py = pin_xy
    edge_vis = clamp(min((px - 12.0) / 72.0, (W - 12.0 - px) / 72.0, (py - 28.0) / 72.0, (900.0 - py) / 88.0))
    pop *= edge_vis
    if pop <= 0.03:
        return frame_rgba
    accent = hex_rgb(spec.get("color"), default=theme["accent"])
    title = str(spec.get("title") or "").strip()
    sub = str(spec.get("sub") or "").strip()
    if not title and not sub:
        return frame_rgba

    from . import chiri as _chiri_flags
    flag_codes = _chiri_flags.resolve_flag_codes(spec, title, sub, max_flags=2, auto_detect=True)
    fw_fl, fh_fl, fpad_fl = 39, 26, 4
    flag_gap = 6.0
    text_gap = 10.0
    flag_imgs = [
        im for c in flag_codes
        if (im := _chiri_flags.render_flag_badge_rgba(c, width=fw_fl, height=fh_fl, radius=5, pad=fpad_fl)) is not None
    ]
    flags_w = (len(flag_imgs) * fw_fl + (len(flag_imgs) - 1) * flag_gap) if flag_imgs else 0.0

    f_t = get_font(int(spec.get("size", 28)), "gothic")
    f_s = get_font(int(spec.get("sub_size", 20)), "mincho")
    dm = ImageDraw.Draw(frame_rgba)
    tw_t = dm.textlength(title, font=f_t) if title else 0.0
    tw_s = dm.textlength(sub, font=f_s) if sub else 0.0
    title_row_w = (flags_w + (text_gap if (flag_imgs and title) else 0.0) + tw_t) if (title or flag_imgs) else 0.0
    cw = int(round(max(180.0, max(title_row_w, tw_s) + 50.0)))
    ch = int(round((50 if (title and flag_imgs) else (46 if title else 12)) + (32 if sub else 0) + 18))

    off = spec.get("offset") or [0.0, -(ch * 0.5 + 48.0)]
    cx = clamp(px + float(off[0]), 90.0 + cw * 0.5, W - 90.0 - cw * 0.5)
    cy = clamp(py + float(off[1]), 112.0 + ch * 0.5, 810.0 - ch * 0.5)

    margin = 14.0
    for _ in range(6):
        hit = next(
            (b for b in placed_boxes
             if cx - cw * 0.5 - margin < b[2] and cx + cw * 0.5 + margin > b[0]
             and cy - ch * 0.5 - margin < b[3] and cy + ch * 0.5 + margin > b[1]),
            None,
        )
        if hit is None:
            break
        up_y = hit[1] - margin - ch * 0.5
        dn_y = hit[3] + margin + ch * 0.5
        if up_y >= 112.0 + ch * 0.5:
            cy = up_y
        elif dn_y <= 810.0 - ch * 0.5:
            cy = dn_y
        else:
            break
    placed_boxes.append((cx - cw * 0.5, cy - ch * 0.5, cx + cw * 0.5, cy + ch * 0.5))

    x0 = int(round(cx - cw * 0.5))
    y0 = int(round(cy - ch * 0.5 + (1.0 - pop) * 10.0))
    x1, y1 = x0 + cw, y0 + ch

    out = frame_rgba.copy()
    pin_lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pin_lay, "RGBA")

    # Pulsing radar pin + leader line
    if 24 <= px <= W - 24 and 24 <= py <= H - 180:
        ph = (t_abs * 1.2) % 1.0
        rr = 10.0 + 36.0 * ph
        r_al = int(190 * ((1.0 - ph) ** 1.3) * pop)
        pd.ellipse((px - rr, py - rr, px + rr, py + rr), outline=(*accent, r_al), width=3)
        pd.ellipse((px - 8, py - 8, px + 8, py + 8), fill=(*accent, int(250 * pop)), outline=(255, 255, 255, int(252 * pop)), width=2)
        if math.hypot(px - cx, py - cy) > 22.0:
            ax = clamp(px, x0 + 18, x1 - 18)
            ay = y1 if py > cy else y0
            pd.line((ax, ay, px, py), fill=(0, 0, 0, int(190 * pop)), width=5)
            pd.line((ax, ay, px, py), fill=(255, 255, 255, int(220 * pop)), width=2)

    pd.rounded_rectangle((x0 + 3, y0 + 6, x1 + 3, y1 + 6), radius=14, fill=(0, 0, 0, int(150 * pop)))
    out = Image.alpha_composite(out, pin_lay)

    patch = out.crop((x0, y0, x1, y1)).convert("RGB").filter(ImageFilter.GaussianBlur(radius=11.0)).convert("RGBA")
    bg_r, bg_g, bg_b = theme["bg"]
    frosted = Image.alpha_composite(patch, Image.new("RGBA", patch.size, (bg_r, bg_g, bg_b, 194)))
    mask = Image.new("L", patch.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=14, fill=int(255 * pop))
    out.paste(frosted, (x0, y0), mask)

    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg, "RGBA")
    fd.rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius=14, outline=(255, 255, 255, int(188 * pop)), width=2)
    fd.rounded_rectangle((x0 + 12, y0 + 12, x0 + 17, y1 - 12), radius=2, fill=(*accent, int(245 * pop)))

    ty = y0 + 14
    if title:
        hx_cur = x0 + 27.0
        row_h = max(fh_fl if flag_imgs else 0, f_t.size)
        row_cy = ty + row_h * 0.5 + 1.0
        if flag_imgs:
            for f_im in flag_imgs:
                _chiri_flags._paste_flag_badge(fg, f_im, round(hx_cur), round(row_cy - fh_fl * 0.5), pad=fpad_fl, opacity=pop)
                hx_cur += fw_fl + flag_gap
            hx_cur = hx_cur - flag_gap + text_gap
        fd.text((hx_cur, round(row_cy + f_t.size * 0.36)), title, font=f_t, fill=(255, 255, 255, int(255 * pop)),
                anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0, int(215 * pop)))
        ty += round(row_h * 1.18) + (3 if flag_imgs else 0)
    if sub:
        gr, gg, gb = theme["gold"]
        fd.text((x0 + 27, ty + round(f_s.size * 0.86)), sub, font=f_s, fill=(gr, gg, gb, int(248 * pop)),
                anchor="ls", stroke_width=2, stroke_fill=(0, 0, 0, int(210 * pop)))
    return Image.alpha_composite(out, fg)


def render_3d_relief_map_scene(
    mspec: dict,
    sphotos: list,
    u: float,
    t_abs: float,
    theme: dict,
    frame_idx: int = 0,
) -> Image.Image:
    """Render a 16:9 (`1920x1080`) 3D Shaded Topographic Relief Map scene with true 3D perspective tilt & tactical overlays."""
    box = tuple(float(v) for v in (mspec.get("box") or (135.53, 34.85, 135.93, 35.05)))
    west, south, east, north = box
    if sphotos:
        plate = _extract_photo_image(sphotos[0], u)
    else:
        plate = build_live_3d_relief_plate(box, region=str(mspec.get("region") or "japan"))

    pw, ph = float(plate.width), float(plate.height)
    ez = cinema_drive(u)

    # Dynamic +38..46% 3D Oblique Diorama Tactical Camera Dive + Steepening 3D Pitch
    z0 = float(mspec.get("zoom_from", 1.00))
    z1 = float(mspec.get("zoom_to", 1.44))
    pan_from = mspec.get("pan_from") or [0.53, 0.44]
    pan_to = mspec.get("pan_to") or [0.47, 0.58]

    cw0, ch0 = pw / z0, ph / z0
    cw1, ch1 = pw / z1, ph / z1
    cx0 = clamp(pw * float(pan_from[0]), cw0 * 0.5, pw - cw0 * 0.5)
    cy0 = clamp(ph * float(pan_from[1]), ch0 * 0.5, ph - ch0 * 0.5)
    cx1 = clamp(pw * float(pan_to[0]), cw1 * 0.5, pw - cw1 * 0.5)
    cy1 = clamp(ph * float(pan_to[1]), ch1 * 0.5, ph - ch1 * 0.5)

    z = z0 + (z1 - z0) * ez
    cw, ch = pw / z, ph / z
    cx = cx0 + (cx1 - cx0) * ez
    cy = cy0 + (cy1 - cy0) * ez
    x0 = clamp(cx - cw * 0.5, 0.0, max(0.0, pw - cw))
    y0 = clamp(cy - ch * 0.5, 0.0, max(0.0, ph - ch))

    tilt0 = float(mspec.get("tilt_from", mspec.get("tilt", 0.048) * 0.65))
    tilt1 = float(mspec.get("tilt_to", max(0.125, float(mspec.get("tilt", 0.075)) * 1.65)))
    tilt = tilt0 + (tilt1 - tilt0) * ez
    inset_x = cw * tilt
    src_quad = np.array(
        [
            [x0 - inset_x * 0.35, y0],
            [x0 + cw + inset_x * 0.35, y0],
            [x0 + cw - inset_x * 0.85, y0 + ch],
            [x0 + inset_x * 0.85, y0 + ch],
        ],
        dtype=np.float64,
    )
    # Keep quad strictly inside plate bounds
    src_quad[:, 0] = np.clip(src_quad[:, 0], 0.0, pw - 1.0)
    src_quad[:, 1] = np.clip(src_quad[:, 1], 0.0, ph - 1.0)
    dst_quad = np.array([[0.0, 0.0], [float(W), 0.0], [float(W), float(H)], [0.0, float(H)]], dtype=np.float64)

    coeffs, H_fwd = _solve_perspective_coeffs(dst_quad, src_quad)
    if _cv2 is not None:
        warped_arr = _cv2.warpPerspective(
            np.asarray(plate, dtype=np.uint8),
            H_fwd.astype(np.float32),
            (W, H),
            flags=_cv2.INTER_CUBIC,
            borderMode=_cv2.BORDER_REPLICATE,
        )
        terrain_rgb = Image.fromarray(warped_arr, "RGB")
    else:
        terrain_rgb = plate.transform((W, H), Image.Transform.PERSPECTIVE, tuple(coeffs), resample=Image.Resampling.BICUBIC)

    # Exact Web-Mercator (lon, lat) -> 3D screen pixel projection through H_fwd
    x0m, y0m = _lonlat_to_merc_xy(west, north, 10)
    x1m, y1m = _lonlat_to_merc_xy(east, south, 10)

    plate_w, plate_h = pw, ph

    def to_screen(lon: float, lat: float) -> tuple[float, float]:
        xm, ym = _lonlat_to_merc_xy(float(lon), float(lat), 10)
        px = (xm - x0m) / max(1e-9, x1m - x0m) * plate_w
        py = (ym - y0m) / max(1e-9, y1m - y0m) * plate_h
        v = H_fwd @ np.array([px, py, 1.0], dtype=np.float64)
        w_div = v[2] if abs(v[2]) > 1e-9 else 1.0
        return (float(v[0] / w_div), float(v[1] / w_div))

    frame = _grade_archival_widescreen(terrain_rgb, theme, frame_idx=frame_idx, add_vignette=True).convert("RGBA")
    vec = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vec, "RGBA")

    placed: list[tuple[float, float, float, float]] = []

    # 1. Parallel / Border lines (e.g. 北緯38度線 across Korean Peninsula, or Pusan Perimeter defensive line)
    for line_sp in mspec.get("lines") or ():
        pts_ll = line_sp.get("path") or []
        if len(pts_ll) < 2:
            continue
        s_pts = [to_screen(pt[0], pt[1]) for pt in pts_ll]
        col = hex_rgb(line_sp.get("color"), default=theme["accent"])
        span = line_sp.get("span") or [0.0, 0.30]
        prog = 1.0 if span[1] <= span[0] else clamp((u - float(span[0])) / max(0.05, float(span[1]) - float(span[0])))
        _draw_tactical_polyline(
            vd, s_pts, prog, col,
            width=int(line_sp.get("width", 6)),
            dashed=bool(line_sp.get("dashed", True)),
            arrow_head=bool(line_sp.get("arrow", False)),
        )
        lbl = str(line_sp.get("label") or "").strip()
        if lbl and prog > 0.35:
            lx, ly = to_screen(*line_sp["label_at"]) if "label_at" in line_sp else s_pts[len(s_pts) // 2]
            fl = get_font(24, "gothic")
            tw = vd.textlength(lbl, font=fl)
            vd.rounded_rectangle((lx - tw * 0.5 - 14, ly - 18, lx + tw * 0.5 + 14, ly + 18), radius=8,
                                 fill=(*theme["bg"], 224), outline=(*col, 240), width=2)
            vd.text((lx - tw * 0.5, ly + 9), lbl, font=fl, fill=(*col, 255), anchor="ls")
            placed.append((lx - tw * 0.5 - 16, ly - 20, lx + tw * 0.5 + 16, ly + 20))

    # 2. Tactical ground routes
    for rt in mspec.get("routes") or ():
        pts_ll = rt.get("path") or []
        if len(pts_ll) >= 2:
            span = rt.get("span") or [0.06, 0.58]
            prog = cinema_drive(clamp((u - float(span[0])) / max(0.05, float(span[1]) - float(span[0]))))
            _draw_tactical_polyline(
                vd, [to_screen(p[0], p[1]) for p in pts_ll], prog,
                hex_rgb(rt.get("color"), default=theme["accent"]),
                width=int(rt.get("width", 8)),
                dashed=bool(rt.get("dashed", False)),
                arrow_head=True,
                t_abs=t_abs,
            )

    # 3. Sweeping curved tactical / amphibious arrows (e.g. 仁川上陸作戦)
    for arr in mspec.get("arrows") or ():
        span = arr.get("span") or [0.15, 0.68]
        prog = cinema_drive(clamp((u - float(span[0])) / max(0.05, float(span[1]) - float(span[0]))))
        _draw_curved_tactical_arrow(
            vd,
            to_screen(*arr["from"]),
            to_screen(*arr["to"]),
            prog,
            hex_rgb(arr.get("color"), default=theme["gold"]),
            bend=float(arr.get("bend", -110.0)),
            width=int(arr.get("width", 9)),
            dashed=bool(arr.get("dashed", False)),
            t_abs=t_abs,
        )

    # 3b. Multi-ring expanding battle radar / artillery shockwaves (`pulses` or primary callout battlegrounds)
    pulses = list(mspec.get("pulses") or ())
    if not pulses and (mspec.get("callouts") or ()):
        c_first = (mspec.get("callouts") or ())[min(1, len(mspec["callouts"]) - 1)]
        if "at" in c_first:
            pulses.append({"at": c_first["at"], "color": c_first.get("color"), "start": 0.18})
    for pls in pulses:
        if "at" not in pls or u < float(pls.get("start", 0.15)):
            continue
        bx, by = to_screen(*pls["at"])
        pcol = hex_rgb(pls.get("color"), default=theme["accent"])
        for ring_k in range(3):
            ring_phase = ((t_abs * 0.95) + ring_k / 3.0) % 1.0
            rr = 14.0 + 78.0 * ring_phase
            al = int(175 * ((1.0 - ring_phase) ** 1.45))
            vd.ellipse((bx - rr, by - rr, bx + rr, by + rr), outline=(*pcol, al), width=2)

    frame = Image.alpha_composite(frame, vec)

    # 4. Frosted-glass tactical callouts + pulsing target pins
    for card in mspec.get("callouts") or ():
        if "at" in card:
            frame = _draw_frosted_tactical_callout(frame, to_screen(*card["at"]), card, theme, u, t_abs, placed)

    # 5. Top-left 立体地形図 documentary map legend badge (use '・' instead of U+FF5C '｜' absent in ShipporiMincho)
    map_title = str(mspec.get("title") or "立体地形図").replace("｜", "・").strip()
    badge = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(badge, "RGBA")
    fb = get_font(23, "mincho")
    label_full = f"立体地形図 ・ {map_title}" if "立体" not in map_title else map_title
    bw = int(round(bd.textlength(label_full, font=fb) + 42))
    bx0, by0 = 56, 42
    bd.rounded_rectangle((bx0, by0, bx0 + bw, by0 + 46), radius=8,
                         fill=(*theme["bg"], 214), outline=(*theme["gold"], 165), width=1)
    bd.rounded_rectangle((bx0 + 10, by0 + 11, bx0 + 15, by0 + 35), radius=2, fill=(*theme["accent"], 245))
    bd.text((bx0 + 25, by0 + 32), label_full, font=fb, fill=(*theme["text"], 248), anchor="ls")
    frame = Image.alpha_composite(frame, badge)
    return frame.convert("RGB")


# ---------------------------------------------------------------------------
# 4. Opening Paradox Hook (`Scene 0`), Tight `1.7s` Chapter Cards & Stamps
# ---------------------------------------------------------------------------

def _draw_accent_highlighted_row(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y_base: float,
    row: str,
    font_obj,
    base_rgb: tuple[int, int, int],
    accent_rgb: tuple[int, int, int],
    highlights: tuple[str, ...],
    alpha: int = 255,
    stroke_w: int = 6,
):
    mask = [False] * len(row)
    for hw in sorted({h for h in highlights if h}, key=len, reverse=True):
        pos = 0
        while True:
            at = row.find(hw, pos)
            if at < 0:
                break
            for k in range(at, at + len(hw)):
                mask[k] = True
            pos = at + len(hw)

    for i, ch in enumerate(row):
        xi = x0 + font_obj.getlength(row[:i])
        col = (*accent_rgb, alpha) if mask[i] else (*base_rgb, alpha)
        draw.text((xi, y_base + 4), ch, font=font_obj, fill=(0, 0, 0, int(alpha * 0.80)), anchor="ls",
                  stroke_width=stroke_w + 3, stroke_fill=(0, 0, 0, int(alpha * 0.80)))
        draw.text((xi, y_base), ch, font=font_obj, fill=col, anchor="ls",
                  stroke_width=stroke_w, stroke_fill=(5, 7, 12, int(alpha * 0.96)))


_HOOK_OVERLAY_CACHE: dict[tuple, Image.Image] = {}


def draw_opening_paradox_hook(
    base_rgb: Image.Image,
    release,
    beat,
    rk_top: dict,
    rk_scene: dict,
    theme: dict,
) -> Image.Image:
    """Render Scene 0 Opening Paradox Hook Overlay (`1920x1080`, 100% crisp from `t=0.0s`)."""
    out = base_rgb.convert("RGBA")
    layout_mode = str(rk_scene.get("hook_layout") or ("left_stage" if out else "bottom_left")).strip().lower()
    series = str(rk_top.get("series") or theme["series"]).replace("｜", "・").strip()
    topic = str(rk_top.get("topic") or release.masthead or release.title).replace("｜", "・").strip()
    years = str(rk_top.get("years") or getattr(beat, "era", "")).strip()
    eyebrow = f"{series}  ・  {topic}" + (f"（{years}）" if years and years not in topic else "")
    headline_raw = str(rk_scene.get("hook_headline") or rk_top.get("hook_headline") or beat.headline or beat.lines[0]).strip()
    highlights = tuple(rk_scene.get("hook_highlights") or rk_top.get("hook_highlights") or release.keywords or ())
    sub_note = str(rk_scene.get("hook_sub") or rk_top.get("hook_sub") or "").strip()

    h_key = (theme["name"], layout_mode, eyebrow, headline_raw, highlights, sub_note)
    if h_key in _HOOK_OVERLAY_CACHE:
        return Image.alpha_composite(out, _HOOK_OVERLAY_CACHE[h_key]).convert("RGB")

    # Smooth directional dark cinema vignette (left + lower stage) so portrait/photo stays dramatic & text is 100% legible
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if layout_mode == "bottom_left":
        ly = np.clip((yy - H * 0.34) / (H * 0.60), 0.0, 1.0) ** 1.25
        lx = np.clip(1.18 - (xx / (W * 0.88)), 0.18, 1.0)
        alpha_arr = np.clip(ly * lx * 236.0 + np.clip((1.0 - yy / 180.0), 0.0, 1.0) * 95.0, 0.0, 238.0)
    else:
        lx = np.clip(1.28 - (xx / (W * 0.72)), 0.0, 1.0) ** 1.15
        ly = 0.72 + 0.28 * np.clip((yy - H * 0.30) / (H * 0.65), 0.0, 1.0)
        alpha_arr = np.clip(lx * ly * 232.0, 0.0, 236.0)

    bg_r, bg_g, bg_b = theme["bg"]
    vig_arr = np.zeros((H, W, 4), dtype=np.uint8)
    vig_arr[..., 0], vig_arr[..., 1], vig_arr[..., 2] = bg_r, bg_g, bg_b
    vig_arr[..., 3] = alpha_arr.astype(np.uint8)
    vig_rgba = Image.fromarray(vig_arr, "RGBA")

    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay, "RGBA")

    h_rows = [r.strip() for r in headline_raw.splitlines() if r.strip()]
    if len(h_rows) == 1 and len(h_rows[0]) > 15:
        h_rows = split_balanced_rows(h_rows[0], max_rows=2, max_chars_one=15, target_max_chars=16)
    h_rows = h_rows[:3]

    x_left = 108
    max_w = 1040 if layout_mode != "bottom_left" else 1380
    y_eyebrow = 595 if layout_mode == "bottom_left" else 318

    # Eyebrow series badge
    f_eb = get_font(29, "mincho")
    d.rounded_rectangle((x_left, y_eyebrow - 26, x_left + 8, y_eyebrow + 8), radius=3, fill=(*theme["accent"], 255))
    d.text((x_left + 22, y_eyebrow + 3), eyebrow, font=f_eb, fill=(*theme["gold"], 252), anchor="ls",
           stroke_width=3, stroke_fill=(0, 0, 0, 220))

    # Main Mincho Paradox Headline
    h_sz = 74 if len(h_rows) <= 2 else 64
    f_h = get_font(h_sz, "mincho")
    while h_sz > 44 and any(d.textlength(r, font=f_h) > max_w for r in h_rows):
        h_sz -= 2
        f_h = get_font(h_sz, "mincho")

    step_y = round(h_sz * 1.32)
    cur_y = y_eyebrow + round(h_sz * 1.24)
    for row in h_rows:
        _draw_accent_highlighted_row(
            d, x_left, cur_y, row, f_h,
            base_rgb=theme["text"],
            accent_rgb=theme["accent"],
            highlights=highlights,
            stroke_w=6,
        )
        cur_y += step_y

    # Antique Gold / Amber-Bronze hairline rule + archival subject caption
    rule_y = cur_y - round(step_y * 0.62) + 18
    rule_w = min(max_w, int(max(d.textlength(r, font=f_h) for r in h_rows)))
    d.line((x_left, rule_y, x_left + max(320, rule_w), rule_y), fill=(*theme["gold"], 195), width=2)
    if sub_note:
        f_sub = get_font(24, "mincho")
        d.text((x_left, rule_y + 38), sub_note, font=f_sub, fill=(*theme["muted"], 238), anchor="ls",
               stroke_width=3, stroke_fill=(0, 0, 0, 215))

    combined_hook = Image.alpha_composite(vig_rgba, lay)
    if len(_HOOK_OVERLAY_CACHE) >= 12:
        _HOOK_OVERLAY_CACHE.pop(next(iter(_HOOK_OVERLAY_CACHE)))
    _HOOK_OVERLAY_CACHE[h_key] = combined_hook
    return Image.alpha_composite(out, combined_hook).convert("RGB")


def draw_chapter_card(
    bg_photo,
    rk_scene: dict,
    theme: dict,
    local_t: float,
    card_dur: float = 1.7,
) -> Image.Image:
    """Render tight `1.6–1.8s` Cinema Chapter Card (`第一章　…`) with gold/amber hairline rule."""
    bg_r, bg_g, bg_b = theme["bg"]
    if bg_photo is not None:
        raw = _extract_photo_image(bg_photo, 0.0)
        blurred = _get_blurred_museum_bg(raw, theme)
        plate = _warp_subpixel_box(
            blurred,
            (blurred.width - W) * 0.5,
            (blurred.height - H) * 0.5,
            float(W), float(H), W, H,
        )
        arr = np.asarray(plate, dtype=np.float32) * 0.42 + np.array([bg_r, bg_g, bg_b], dtype=np.float32) * 0.58
    else:
        arr = np.zeros((H, W, 3), dtype=np.float32)
        arr[..., 0], arr[..., 1], arr[..., 2] = bg_r, bg_g, bg_b

    # Subtle cinema radial spotlight so the dark card has rich museum depth (never flat dead-black RGB 0)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W * 0.5) / (W * 0.48)) ** 2 + ((yy - H * 0.5) / (H * 0.48)) ** 2
    glow = np.exp(-0.5 * r2 * 1.5)[..., None]
    gr, gg, gb = theme["gold"]
    arr = np.clip(arr + glow * np.array([gr * 0.08, gg * 0.07, gb * 0.06], dtype=np.float32), 0, 255)
    canvas = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay, "RGBA")

    chap_num = str(rk_scene.get("chapter") or "第一章").strip()
    chap_spaced = "　".join(list(chap_num)) if len(chap_num) <= 4 and " " not in chap_num and "　" not in chap_num else chap_num
    chap_title = str(rk_scene.get("chapter_title") or "").strip()
    chap_sub = str(rk_scene.get("chapter_sub") or rk_scene.get("stamp") or "").strip()

    rule_prog = ease_out_cubic(clamp(local_t / 0.36))
    f_num = get_font(36, "mincho")
    f_tit = get_font(68, "mincho")
    while f_tit.size > 44 and d.textlength(chap_title, font=f_tit) > 1560:
        f_tit = get_font(f_tit.size - 2, "mincho")

    # Outer cinema frame hairlines
    d.rectangle((64, 52, W - 64, H - 52), outline=(gr, gg, gb, 62), width=1)

    wn = d.textlength(chap_spaced, font=f_num)
    d.text((W * 0.5 - wn * 0.5, 434), chap_spaced, font=f_num, fill=(gr, gg, gb, 250), anchor="ls",
           stroke_width=3, stroke_fill=(0, 0, 0, 210))

    # Expanding gold/amber hairline rule + center vermilion/amber diamond
    half_rule = round(340 * (0.25 + 0.75 * rule_prog))
    ry = 476
    d.line((W // 2 - half_rule, ry, W // 2 - 16, ry), fill=(gr, gg, gb, 215), width=2)
    d.line((W // 2 + 16, ry, W // 2 + half_rule, ry), fill=(gr, gg, gb, 215), width=2)
    ar, ag, ab = theme["accent"]
    d.polygon([(W // 2, ry - 7), (W // 2 + 7, ry), (W // 2, ry + 7), (W // 2 - 7, ry)], fill=(ar, ag, ab, 250))

    if chap_title:
        wt = d.textlength(chap_title, font=f_tit)
        d.text((W * 0.5 - wt * 0.5, 578), chap_title, font=f_tit, fill=(*theme["text"], 255), anchor="ls",
               stroke_width=5, stroke_fill=(0, 0, 0, 225))

    if chap_sub:
        f_sub = get_font(26, "mincho")
        ws = d.textlength(chap_sub, font=f_sub)
        d.text((W * 0.5 - ws * 0.5, 648), chap_sub, font=f_sub, fill=(*theme["muted"], 232), anchor="ls",
               stroke_width=2, stroke_fill=(0, 0, 0, 200))

    return Image.alpha_composite(canvas, lay).convert("RGB")


_CHRONO_STAMP_CACHE: dict[tuple, tuple[tuple[int, int, int, int] | None, Image.Image | None]] = {}


def draw_chrono_stamp_and_credit(
    frame_rgb: Image.Image,
    stamp: str,
    credit: str,
    theme: dict,
    stamp_flag=None,
    topic_hint: str = "",
) -> Image.Image:
    """Draw refined top-right chronological & location stamp (with sleek mini national/faction flag badges) + archival credit."""
    stamp_clean = (stamp or "").strip()
    credit_clean = (credit or "").strip()
    if not stamp_clean and not credit_clean:
        return frame_rgb

    sf_key = tuple(stamp_flag) if isinstance(stamp_flag, (list, tuple)) else stamp_flag
    c_key = (stamp_clean, credit_clean, theme["name"], sf_key, topic_hint)
    if c_key not in _CHRONO_STAMP_CACHE:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay, "RGBA")

        if stamp_clean:
            from . import chiri as _chiri_flags
            flag_spec: dict = {}
            if isinstance(stamp_flag, (list, tuple)):
                flag_spec["flags"] = list(stamp_flag)
            elif stamp_flag is False or (isinstance(stamp_flag, str) and stamp_flag.strip()):
                flag_spec["flag"] = stamp_flag
            s_codes = _chiri_flags.resolve_flag_codes(flag_spec, stamp_clean, topic_hint, max_flags=3, auto_detect=True)
            if not s_codes and stamp_flag is not False and theme.get("name") == "nihonshi":
                s_codes = ("jp",)
            fw_s, fh_s, fpad_s = 30, 20, 3
            fgap_s = 5
            s_imgs = [
                im for c in s_codes[:3]
                if (im := _chiri_flags.render_flag_badge_rgba(c, width=fw_s, height=fh_s, radius=4, pad=fpad_s)) is not None
            ]
            flags_w = (len(s_imgs) * fw_s + (len(s_imgs) - 1) * fgap_s) if s_imgs else 0

            fs = get_font(25, "mincho")
            tw = d.textlength(stamp_clean, font=fs)
            extra_w = (flags_w + 18) if s_imgs else 0
            bw = int(round(tw + 44 + extra_w))
            bh = 48
            x1 = W - 56
            x0 = x1 - bw
            y0 = 40
            y1 = y0 + bh
            d.rounded_rectangle((x0 + 2, y0 + 4, x1 + 2, y1 + 4), radius=8, fill=(0, 0, 0, 130))
            d.rounded_rectangle((x0, y0, x1, y1), radius=8, fill=(*theme["bg"], 216), outline=(*theme["gold"], 172), width=1)
            d.rounded_rectangle((x1 - 13, y0 + 10, x1 - 8, y1 - 10), radius=2, fill=(*theme["accent"], 245))
            tx_s = x0 + 18
            if s_imgs:
                fx_cur = x0 + 15
                fy_top = y0 + (bh - fh_s) // 2
                for s_im in s_imgs:
                    _chiri_flags._paste_flag_badge(lay, s_im, fx_cur, fy_top, pad=fpad_s, opacity=1.0)
                    fx_cur += fw_s + fgap_s
                sep_x = fx_cur - fgap_s + 8
                d.line((sep_x, y0 + 11, sep_x, y1 - 11), fill=(*theme["gold"], 128), width=1)
                tx_s = sep_x + 10
            d.text((tx_s, y0 + 34), stamp_clean, font=fs, fill=(*theme["text"], 250), anchor="ls",
                   stroke_width=2, stroke_fill=(0, 0, 0, 210))

        if credit_clean:
            cc_str = credit_clean.replace("｜", "・")
            fc = get_font(17, "mincho")
            if len(cc_str) > 48:
                cc_str = cc_str[:47] + "…"
            cw = d.textlength(cc_str, font=fc)
            cx1 = W - 58
            cy = 114 if stamp_clean else 58
            d.text((cx1 - cw, cy), cc_str, font=fc, fill=(*theme["muted"], 205), anchor="ls",
                   stroke_width=3, stroke_fill=(0, 0, 0, 225))

        bbox = lay.getbbox()
        if len(_CHRONO_STAMP_CACHE) >= 64:
            _CHRONO_STAMP_CACHE.pop(next(iter(_CHRONO_STAMP_CACHE)))
        _CHRONO_STAMP_CACHE[c_key] = (bbox, lay.crop(bbox) if bbox else None)

    bbox, sub_lay = _CHRONO_STAMP_CACHE[c_key]
    if not bbox or sub_lay is None:
        return frame_rgb
    sub_bg = frame_rgb.crop(bbox).convert("RGBA")
    comp = Image.alpha_composite(sub_bg, sub_lay).convert("RGB")
    out = frame_rgb.copy()
    out.paste(comp, (bbox[0], bbox[1]))
    return out


# ---------------------------------------------------------------------------
# 5. Netflix-History Vertical `9:16` (`1080x1920`) & `16:9` (`1920x1080`) Covers
# ---------------------------------------------------------------------------

def generate_rekishi_cover_9x16(release, beats, photos: dict, theme: dict) -> Image.Image:
    """Generate a high-CTR Netflix-history-style `9:16` (`1080x1920`) human-portrait cover PNG.

    Addresses `@10minutes_history`'s 98% cover CTR drop (cluttered maps vs close-up human portraits) by placing a
    dramatic close-up historical human portrait in the upper two-thirds, melting into a rich Sumi/Midnight lower
    poster stage with `— 8分でわかる日本史/世界史 —`, huge Mincho hero title, and accent-highlighted paradox hook.
    """
    cw, ch = COVER_9X16_W, COVER_9X16_H
    extra = getattr(release, "extra", None) or {}
    rk_top = extra.get("rekishi") or {}
    cov_cfg = rk_top.get("cover_9x16") or {}

    # Choose the designated human portrait pick (defaulting to Scene 0's portrait photo)
    port_photo = None
    want_pick = int(cov_cfg.get("scene_index", 0))
    p_idx = int(cov_cfg.get("photo_index", 0))
    cand_list = (photos or {}).get(want_pick) or (photos or {}).get(0) or []
    if cand_list:
        port_photo = cand_list[min(p_idx, len(cand_list) - 1)]
    else:
        for plist in (photos or {}).values():
            if plist:
                port_photo = plist[0]
                break

    bg_r, bg_g, bg_b = theme["bg"]
    canvas = Image.new("RGB", (cw, ch), (bg_r, bg_g, bg_b))

    if port_photo is not None:
        src = _extract_photo_image(port_photo, 0.0)
        iw, ih = src.size
        port_h = 1360
        fx, fy = cov_cfg.get("focus") or getattr(port_photo, "focus", (0.5, 0.30)) or (0.5, 0.30)
        fx, fy = float(fx), float(fy)
        zoom = float(cov_cfg.get("zoom", 1.06))
        sc = max(cw / max(1.0, float(iw)), port_h / max(1.0, float(ih))) * zoom
        win_w = min(float(iw), cw / sc)
        win_h = min(float(ih), port_h / sc)
        x0 = clamp((iw - win_w) * fx, 0.0, max(0.0, iw - win_w))
        y0 = clamp((ih - win_h) * fy, 0.0, max(0.0, ih - win_h))
        fmeta = _detect_top_face(src)
        if fmeta is not None:
            head_guard = max(0.0, (fmeta[2] - 0.08) * ih)
            if y0 > head_guard:
                y0 = clamp(head_guard, 0.0, max(0.0, ih - win_h))
        hero_crop = _warp_subpixel_box(src, x0, y0, win_w, win_h, cw, port_h)
        hero_crop = ImageEnhance.Contrast(hero_crop).enhance(1.10)
        canvas.paste(hero_crop, (0, 0))

    # Rich Chiaroscuro top + bottom poster gradient melting portrait into Sumi Black / Midnight Navy
    arr = np.asarray(canvas, dtype=np.float32)
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    top_fade = np.clip(1.0 - yy / 290.0, 0.0, 1.0) ** 1.4 * 0.78
    bot_fade = np.clip((yy - 790.0) / 530.0, 0.0, 1.0)
    bot_fade = bot_fade * bot_fade * (3.0 - 2.0 * bot_fade)
    side_vig = 0.24 * np.clip(((xx - cw * 0.5) / (cw * 0.5)) ** 2, 0.0, 1.0)
    dark_mix = np.clip(np.maximum(top_fade, bot_fade) + side_vig * (1.0 - bot_fade), 0.0, 1.0)[..., None]
    bg_vec = np.array([bg_r, bg_g, bg_b], dtype=np.float32)
    arr = arr * (1.0 - dark_mix) + bg_vec * dark_mix
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    lay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay, "RGBA")
    gr, gg, gb = theme["gold"]
    ar, ag, ab = theme["accent"]

    # Subtle outer gold museum poster frame
    d.rectangle((36, 44, cw - 36, ch - 44), outline=(gr, gg, gb, 88), width=2)

    # Top Series Emblem: — 8分でわかる日本史 —
    series_raw = str(cov_cfg.get("series") or rk_top.get("series") or theme["series"]).strip()
    emblem = f"— {series_raw} —"
    f_em = get_font(36, "mincho")
    we = d.textlength(emblem, font=f_em)
    d.text((cw * 0.5 - we * 0.5, 132), emblem, font=f_em, fill=(gr, gg, gb, 252), anchor="ls",
           stroke_width=4, stroke_fill=(0, 0, 0, 225))

    years = str(cov_cfg.get("years") or rk_top.get("years") or "").strip()
    if years:
        f_yr = get_font(26, "mincho")
        wy = d.textlength(years, font=f_yr)
        d.rounded_rectangle((cw * 0.5 - wy * 0.5 - 22, 152, cw * 0.5 + wy * 0.5 + 22, 194),
                            radius=18, fill=(bg_r, bg_g, bg_b, 196), outline=(gr, gg, gb, 150), width=1)
        d.text((cw * 0.5 - wy * 0.5, 182), years, font=f_yr, fill=(*theme["text"], 242), anchor="ls")

    # Kicker seal pill above main title
    kicker = str(cov_cfg.get("kicker") or release.kicker or "歴史ドキュメント").strip()
    f_kk = get_font(30, "gothic")
    wk = d.textlength(kicker, font=f_kk)
    ky0 = 1096
    d.rounded_rectangle((cw * 0.5 - wk * 0.5 - 28, ky0, cw * 0.5 + wk * 0.5 + 28, ky0 + 52),
                        radius=8, fill=(ar, ag, ab, 244), outline=(gr, gg, gb, 185), width=2)
    d.text((cw * 0.5 - wk * 0.5, ky0 + 37), kicker, font=f_kk, fill=(255, 255, 255, 255), anchor="ls",
           stroke_width=2, stroke_fill=(0, 0, 0, 180))

    # Giant Hero Title (e.g. 新選組 / 朝鮮戦争)
    main_title = str(cov_cfg.get("title") or rk_top.get("topic") or release.masthead or release.title).strip()
    t_sz = 152 if len(main_title) <= 4 else (126 if len(main_title) <= 6 else 96)
    f_mt = get_font(t_sz, "mincho")
    while t_sz > 64 and d.textlength(main_title, font=f_mt) > 940:
        t_sz -= 4
        f_mt = get_font(t_sz, "mincho")
    wt = d.textlength(main_title, font=f_mt)
    ty_base = 1316
    d.text((cw * 0.5 - wt * 0.5, ty_base + 8), main_title, font=f_mt, fill=(0, 0, 0, 225), anchor="ls",
           stroke_width=14, stroke_fill=(0, 0, 0, 225))
    d.text((cw * 0.5 - wt * 0.5, ty_base), main_title, font=f_mt, fill=(*theme["text"], 255), anchor="ls",
           stroke_width=6, stroke_fill=(8, 10, 14, 248))

    # Gold Ornamental Divider
    div_y = 1368
    d.line((150, div_y, cw // 2 - 18, div_y), fill=(gr, gg, gb, 205), width=2)
    d.line((cw // 2 + 18, div_y, cw - 150, div_y), fill=(gr, gg, gb, 205), width=2)
    d.polygon([(cw // 2, div_y - 7), (cw // 2 + 7, div_y), (cw // 2, div_y + 7), (cw // 2 - 7, div_y)],
              fill=(ar, ag, ab, 252))

    # 2–3 Row Paradox Hook below divider
    hook_raw = str(cov_cfg.get("hook") or rk_top.get("hook_headline") or (beats[0].headline if beats else "")).strip()
    h_rows = [r.strip() for r in hook_raw.splitlines() if r.strip()]
    if len(h_rows) == 1 and len(h_rows[0]) > 14:
        h_rows = split_balanced_rows(h_rows[0], max_rows=2, max_chars_one=14, target_max_chars=15)
    h_rows = h_rows[:3]
    highlights = tuple(cov_cfg.get("highlights") or rk_top.get("hook_highlights") or release.keywords or ())

    hk_sz = 58 if len(h_rows) <= 2 else 50
    f_hk = get_font(hk_sz, "mincho")
    while hk_sz > 36 and any(d.textlength(r, font=f_hk) > 940 for r in h_rows):
        hk_sz -= 2
        f_hk = get_font(hk_sz, "mincho")

    hy_cur = 1456
    h_step = round(hk_sz * 1.38)
    for row in h_rows:
        rw = d.textlength(row, font=f_hk)
        _draw_accent_highlighted_row(
            d, cw * 0.5 - rw * 0.5, hy_cur, row, f_hk,
            base_rgb=theme["text"],
            accent_rgb=theme["accent"],
            highlights=highlights,
            stroke_w=5,
        )
        hy_cur += h_step

    person_note = str(cov_cfg.get("portrait_label") or "").strip()
    if person_note:
        f_pn = get_font(22, "mincho")
        wpn = d.textlength(person_note, font=f_pn)
        d.text((cw * 0.5 - wpn * 0.5, ch - 82), person_note, font=f_pn, fill=(*theme["muted"], 210), anchor="ls",
               stroke_width=2, stroke_fill=(0, 0, 0, 210))

    return Image.alpha_composite(out, lay).convert("RGB")


def generate_rekishi_cover_16x9(release, beats, photos: dict, theme: dict) -> Image.Image:
    """Generate matching `16:9` (`1920x1080`) YouTube documentary thumbnail PNG from Scene 0 Opening Paradox Hook."""
    extra = getattr(release, "extra", None) or {}
    rk_top = extra.get("rekishi") or {}
    scene_rks = extra.get("scene_rekishis") or []
    rk_sc0 = (scene_rks[0] if scene_rks and isinstance(scene_rks[0], dict) else {}) or {}
    p0_list = (photos or {}).get(0) or []
    base = render_archival_shot(p0_list[0], 0.35, theme, fallback_idx=0, for_hook=True) if p0_list else Image.new("RGB", (W, H), theme["bg"])
    return draw_opening_paradox_hook(base, release, beats[0], rk_top, rk_sc0, theme)


# ---------------------------------------------------------------------------
# 6. Full Video Encoder & Stills Pipeline (`encode_rekishi`, `stills_rekishi`)
# ---------------------------------------------------------------------------

class RekishiEngine:
    """Stateful 16:9 (`1920x1080`) documentary renderer for a complete `style: "rekishi"` story."""

    def __init__(self, beats, release, photos: dict | None):
        self.beats = beats
        self.release = release
        self.photos = photos or {}
        self.theme = get_theme(release)
        extra = getattr(release, "extra", None) or {}
        self.rk_top = extra.get("rekishi") or {}
        self.scene_rks = extra.get("scene_rekishis") or [{}] * len(beats)
        self.line_rubies = extra.get("line_rubies") or [() for _ in beats]
        self.keywords = tuple(sorted({w for w in (release.keywords or ()) if w}, key=len, reverse=True))

    def scene_cfg(self, s_idx: int) -> dict:
        if 0 <= s_idx < len(self.scene_rks) and isinstance(self.scene_rks[s_idx], dict):
            return self.scene_rks[s_idx]
        return {}

    def chapter_lead_seconds(self, s_idx: int) -> float:
        cfg = self.scene_cfg(s_idx)
        if cfg.get("chapter") or cfg.get("chapter_title") or str(cfg.get("kind") or "") == "chapter":
            return float(cfg.get("chapter_seconds", 1.7))
        return 0.0

    def build_caption_ruby_table(self, captions) -> list[list[list[tuple[str, str]]]]:
        """Pre-align every `Caption` in `captions` with its exact per-row `[(base, ruby), ...]` tokens."""
        table: list[list[list[tuple[str, str]]]] = []
        cap_idx = 0
        for s_i, beat in enumerate(self.beats):
            rubies_s = self.line_rubies[s_i] if s_i < len(self.line_rubies) else ()
            for l_i, line in enumerate(beat.lines):
                clean_line = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", line)
                rmark = rubies_s[l_i] if l_i < len(rubies_s) else ""
                full_tokens = parse_ruby_tokens(clean_line, rmark)
                chunks = rekishi_caption_chunks(clean_line)
                char_pos = 0
                for ch in chunks:
                    if cap_idx >= len(captions):
                        break
                    rows = [r for r in captions[cap_idx].text.splitlines() if r]
                    row_toks: list[list[tuple[str, str]]] = []
                    for r_str in rows:
                        # Advance through any stripped space if present
                        at = clean_line.find(r_str, char_pos)
                        if at >= 0 and at - char_pos <= 3:
                            char_pos = at
                        row_toks.append(slice_ruby_tokens(full_tokens, char_pos, char_pos + len(r_str)))
                        char_pos += len(r_str)
                    table.append(row_toks)
                    cap_idx += 1
        while len(table) < len(captions):
            rows = [r for r in captions[len(table)].text.splitlines() if r]
            table.append([_auto_ruby_tokens(r) for r in rows])
        return table

    def render_visual_at(self, s_idx: int, local_t: float, s_dur: float, t_abs: float, frame_idx: int = 0) -> tuple[Image.Image, bool, bool]:
        """Return `(visual_rgb, is_hook_overlay, is_chapter_card)` at `local_t` inside scene `s_idx`."""
        cfg = self.scene_cfg(s_idx)
        beat = self.beats[s_idx]
        sphotos = self.photos.get(s_idx) or []
        kind = str(cfg.get("kind") or ("hook" if s_idx == 0 else ("map" if cfg.get("map") else "archive"))).strip().lower()

        # 1. Scene 0 Opening Paradox Hook — strictly ONE unbroken continuous camera move per photo (ZERO double-zoom!)
        if kind == "hook":
            if sphotos:
                n_hp = len(sphotos)
                h_seg = max(0.2, s_dur) / n_hp
                hp_i = min(n_hp - 1, int(local_t / h_seg))
                sub_u = (local_t - hp_i * h_seg) / max(0.1, h_seg)
                base = render_archival_shot(
                    sphotos[hp_i], clamp(sub_u), self.theme,
                    fallback_idx=hp_i, frame_idx=frame_idx, for_hook=True,
                )
            else:
                base = Image.new("RGB", (W, H), self.theme["bg"])
            hook_frame = draw_opening_paradox_hook(base, self.release, beat, self.rk_top, cfg, self.theme)
            return hook_frame, True, False

        # 2. Optional Tight `1.5–1.8s` Cinema Chapter Card lead-in before scene's spoken body
        chap_dur = self.chapter_lead_seconds(s_idx)
        dissolve = 0.20
        body_t = max(0.0, local_t - chap_dur)
        body_dur = max(0.2, s_dur - chap_dur)
        u_body = clamp(body_t / body_dur)

        if chap_dur > 0.0 and local_t < chap_dur - dissolve:
            bg_p = sphotos[0] if sphotos else None
            return draw_chapter_card(bg_p, cfg, self.theme, local_t, chap_dur), False, True

        # 3. Render main scene body (3D Shaded Relief Map OR crisp hard-cut multi-photo Archival Ken Burns — ZERO double-zoom, ZERO ghost crossfade!)
        if kind == "map" or isinstance(cfg.get("map"), dict):
            mspec = cfg.get("map") or {}
            body_rgb = render_3d_relief_map_scene(mspec, sphotos, u_body, t_abs, self.theme, frame_idx=frame_idx)
        elif sphotos:
            n_p = len(sphotos)
            seg_len = body_dur / n_p
            p_i = min(n_p - 1, int(body_t / max(0.05, seg_len)))
            p_local = body_t - p_i * seg_len
            body_rgb = render_archival_shot(
                sphotos[p_i], clamp(p_local / max(0.1, seg_len)), self.theme,
                fallback_idx=s_idx * 3 + p_i, frame_idx=frame_idx, for_hook=False,
            )
        else:
            body_rgb = Image.new("RGB", (W, H), self.theme["bg"])

        stamp = str(cfg.get("stamp") or getattr(beat, "era", "") or "").strip()
        credit = str(cfg.get("credit") or "").strip()
        if not credit and sphotos:
            p0 = sphotos[0]
            cr_artist = str(getattr(p0, "creator", "") or "").strip()
            if cr_artist and cr_artist not in ("元動画", "Wikimedia Commons"):
                credit = f"出典：{cr_artist.split(' / ')[0]}"
        s_flag = cfg.get("stamp_flag")
        if s_flag is None:
            s_flag = cfg.get("flags") if "flags" in cfg else cfg.get("flag")
        if s_flag is None:
            s_flag = self.rk_top.get("stamp_flag")
        topic_hint = str(self.rk_top.get("topic") or self.release.masthead or self.release.title or "")
        body_rgb = draw_chrono_stamp_and_credit(
            body_rgb, stamp, credit, self.theme, stamp_flag=s_flag, topic_hint=topic_hint,
        )

        if chap_dur > 0.0 and local_t < chap_dur:
            card_rgb = draw_chapter_card(sphotos[0] if sphotos else None, cfg, self.theme, local_t, chap_dur)
            mix = ease((local_t - (chap_dur - dissolve)) / dissolve)
            return Image.blend(card_rgb, body_rgb, mix), False, (mix < 0.65)

        return body_rgb, False, False


def chapter_leads_of(release) -> tuple[float, ...]:
    """Return per-scene chapter card lead-in durations (`1.7s` where `chapter` is declared, else `0.0s`)."""
    extra = getattr(release, "extra", None) or {}
    rks = extra.get("scene_rekishis") or ()
    out = []
    for cfg in rks:
        if isinstance(cfg, dict) and (cfg.get("chapter") or cfg.get("chapter_title") or str(cfg.get("kind") or "") == "chapter"):
            out.append(float(cfg.get("chapter_seconds", 1.7)))
        else:
            out.append(0.0)
    return tuple(out)


def _rekishi_ffmpeg_cmd(wav: Path, release, duration: float, out_mp4: Path) -> list[str]:
    from . import render as R
    R.use_style("rekishi")
    R.use_voice(getattr(release, "voice", 2.4) or 2.4)
    music = getattr(release, "music", None)
    inputs, mapping = R.music_args(music, duration) if music else ([], [])
    kbps = min(3200, R.video_kbps(duration))
    if R._has_nvenc():
        v_args = ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", "20",
                  "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k", "-pix_fmt", "yuv420p"]
    else:
        preset = os.environ.get("NEWS_X264_PRESET") or "medium"
        crf = os.environ.get("NEWS_X264_CRF") or "20"
        v_args = ["-c:v", "libx264", "-preset", preset, "-crf", crf,
                  "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k", "-pix_fmt", "yuv420p"]
    c_args = [*v_args, "-c:a", "aac", "-b:a", f"{R.AUDIO_KBPS}k",
              *([] if music else ["-af", R.loudness()]), "-map_metadata", "-1", "-movflags", "+faststart", "-shortest"]
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav), *inputs, *mapping, *c_args,
        str(out_mp4),
    ]


def encode_rekishi(beats, release, photos, demo, intervals, captions, wav, out):
    """Encode complete `1920x1080` (`16:9` @ 30fps) documentary MP4 + `cover_9x16.png`, `cover_16x9.png` & `cover.jpg`."""
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    engine = RekishiEngine(beats, release, photos)
    ruby_table = engine.build_caption_ruby_table(captions)

    # Generate & save both 9:16 TikTok Portrait Cover PNG and 16:9 YouTube Thumbnail PNG (+ cover.jpg)
    cov_9x16 = generate_rekishi_cover_9x16(release, beats, photos, engine.theme)
    cov_9x16.save(out / "cover_9x16.png", optimize=True)
    cov_16x9 = generate_rekishi_cover_16x9(release, beats, photos, engine.theme)
    cov_16x9.save(out / "cover_16x9.png", optimize=True)
    cov_16x9.save(out / "cover.jpg", quality=93)

    duration = intervals[-1][1]
    cmd = _rekishi_ffmpeg_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    frame_index = 0
    scene_fade = 0.24

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        try:
            for s_idx, (s_start, s_end) in enumerate(intervals):
                s_dur = max(0.1, s_end - s_start)
                has_chap = engine.chapter_lead_seconds(s_idx) > 0.0
                while frame_index < math.ceil(s_end * FPS):
                    moment = frame_index / FPS
                    local_t = moment - s_start
                    while cue + 1 < len(captions) and moment >= captions[cue].end:
                        cue += 1

                    frame, is_hook, is_chap = engine.render_visual_at(s_idx, local_t, s_dur, moment, frame_idx=frame_index)

                    # Subtle cross-dissolve between archival scenes (never smear into or out of crisp Chapter Card cuts)
                    if s_idx > 0 and not has_chap and local_t < scene_fade:
                        p_start, p_end = intervals[s_idx - 1]
                        p_frame, _, _ = engine.render_visual_at(
                            s_idx - 1, moment - p_start, max(0.1, p_end - p_start), moment, frame_idx=frame_index
                        )
                        frame = Image.blend(p_frame, frame, ease(local_t / scene_fade))

                    # Subtitle selection: hold cleanly across tiny inter-sentence breath pauses (< 0.45s), hide on Hook & Chapter Cards
                    if captions and not is_hook and not is_chap:
                        active_idx = None
                        if captions[cue].start - 0.03 <= moment <= captions[cue].end + 0.04:
                            active_idx = cue
                        elif cue > 0 and moment < captions[cue].start:
                            gap = captions[cue].start - captions[cue - 1].end
                            if gap <= 0.48 and captions[cue - 1].end >= s_start + engine.chapter_lead_seconds(s_idx):
                                active_idx = cue - 1
                        if active_idx is not None:
                            frame = draw_rekishi_subtitle_bar(
                                frame,
                                captions[active_idx].text,
                                ruby_table[active_idx],
                                engine.theme,
                                keywords=engine.keywords,
                            )

                    # Smooth 0.6s fade-to-dark at final end of documentary
                    if duration - moment < 0.55:
                        edge = ease(max(0.0, (duration - moment) / 0.55))
                        frame = Image.blend(Image.new("RGB", (W, H), engine.theme["bg"]), frame, edge)

                    proc.stdin.write(frame.tobytes())
                    frame_index += 1
        finally:
            proc.stdin.close()
            close_clips()
        if proc.wait() != 0:
            raise RuntimeError("FFmpeg failed while encoding 16:9 rekishi documentary video")


def stills_rekishi(beats, release, photos, out):
    """Save full-resolution `1920x1080` preview stills (including Hook, Chapter Card, Archival shots & 3D Map) + contact sheet."""
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    engine = RekishiEngine(beats, release, photos)
    tiles: list[Image.Image] = []

    for s_idx, beat in enumerate(beats):
        cfg = engine.scene_cfg(s_idx)
        chap_dur = engine.chapter_lead_seconds(s_idx)
        sphotos = (photos or {}).get(s_idx) or []
        sim_dur = 10.0 + chap_dur

        # 1. If scene opens with a Chapter Card, save a dedicated still of the Chapter Card first
        if chap_dur > 0.0:
            ch_frame, _, _ = engine.render_visual_at(s_idx, chap_dur * 0.5, sim_dur, s_idx * 10.0 + 0.8)
            ch_name = f"scene-{s_idx + 1:02}-chapter.jpg"
            ch_frame.save(out / ch_name, quality=90)
            tiles.append(ch_frame.resize((640, 360), Image.Resampling.BICUBIC))

        # 2. Save still(s) of the scene's visual shots with Furigana subtitle bar
        is_map = (str(cfg.get("kind") or "") == "map") or isinstance(cfg.get("map"), dict)
        n_shots = 1 if (s_idx == 0 or is_map) else max(1, len(sphotos))
        rubies_s = engine.line_rubies[s_idx] if s_idx < len(engine.line_rubies) else ()

        for p_i in range(n_shots):
            local_t = chap_dur + 10.0 * ((p_i + 0.55) / n_shots)
            frame, is_hook, _ = engine.render_visual_at(s_idx, local_t, sim_dur, s_idx * 10.0 + local_t)
            if not is_hook and beat.lines:
                ln_idx = min(len(beat.lines) - 1, p_i)
                clean_ln = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", beat.lines[ln_idx])
                rmark = rubies_s[ln_idx] if ln_idx < len(rubies_s) else ""
                full_toks = parse_ruby_tokens(clean_ln, rmark)
                card0 = rekishi_caption_chunks(clean_ln)[0]
                rows0 = [r for r in card0.splitlines() if r]
                row_toks = []
                cpos = 0
                for r_str in rows0:
                    row_toks.append(slice_ruby_tokens(full_toks, cpos, cpos + len(r_str)))
                    cpos += len(r_str)
                frame = draw_rekishi_subtitle_bar(frame, card0, row_toks, engine.theme, keywords=engine.keywords)

            name = f"scene-{s_idx + 1:02}" + (f"-{p_i + 1}" if n_shots > 1 else "") + ".jpg"
            frame.save(out / name, quality=90)
            tiles.append(frame.resize((640, 360), Image.Resampling.BICUBIC))

    cols = min(3, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * 652 + 12, rows_n * 372 + 12), "#08090c")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (12 + (idx % cols) * 652, 12 + (idx // cols) * 372))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=88)
    (out / "edits.md").write_text(
        f"# 16:9 Long-Form History Documentary (`style: rekishi`, theme: `{engine.theme['name']}`, `1920x1080`)\n",
        encoding="utf-8",
    )


def rekishi_problems(data: dict) -> list[str]:
    """Schema & quality validation for `style: "rekishi"` stories."""
    if data.get("style") != "rekishi":
        return []
    problems: list[str] = []
    rk = data.get("rekishi")
    if rk is not None and not isinstance(rk, dict):
        return ['"rekishi" must be a configuration object']
    rk = rk or {}
    extra_keys = set(rk) - REKISHI_TOP_KEYS
    if extra_keys:
        problems.append(f'story.rekishi: unknown key(s) {sorted(extra_keys)}')
    theme_name = str(rk.get("theme") or "nihonshi").strip().lower()
    if theme_name not in THEMES:
        problems.append(f'story.rekishi.theme must be one of {sorted(THEMES)}, got {rk.get("theme")!r}')

    from . import chiri as _chiri_flags

    def _chk_flag_val(val, loc_str: str) -> None:
        if val is None or val is False:
            return
        if isinstance(val, str):
            s = val.strip()
            if s and s.lower() not in ("none", "off", "false", "no"):
                for part in re.split(r"[,/|+\s]+", s):
                    if part and not _chiri_flags.normalize_flag_code(part):
                        problems.append(f"{loc_str}: unknown flag code {part!r}")
        elif isinstance(val, list):
            for item_c in val:
                if not isinstance(item_c, str) or not _chiri_flags.normalize_flag_code(item_c):
                    problems.append(f"{loc_str}: unknown flag code {item_c!r}")
        else:
            problems.append(f"{loc_str}: must be a flag code string or list of flag codes, got {val!r}")

    _chk_flag_val(rk.get("stamp_flag"), "story.rekishi.stamp_flag")

    scenes_list = [s for s in (data.get("scenes") or ()) if isinstance(s, dict)]
    d_str = str(data.get("date") or "")
    if theme_name == "sekaishi" and len(d_str) >= 10 and d_str[:10] >= "2026-12-31" and not data.get("trial") and scenes_list:
        sc0_lines = scenes_list[0].get("lines") or []
        if sc0_lines:
            l0_raw = sc0_lines[0]
            l0_txt = (l0_raw if isinstance(l0_raw, str) else str(l0_raw.get("text") or "")).strip()
            if len(l0_txt) > 58 or not re.search(r"(?:なぜ|どうして|いかに|のか|？|\?)", l0_txt):
                problems.append(
                    'scene 1, line 1: Long-02 ("rekishi" theme="sekaishi" Cinema v5.0) requires firing a 1-sentence '
                    'direct paradox question at 0.0s (<= 58 chars, e.g. "なぜ中国史上初の統一王朝『秦』は、わずか15年で滅び去ったのか。"); '
                    'multi-sentence preambles before the collapse question are banned'
                )

    for s_i, sc in enumerate(data.get("scenes") or (), 1):
        if not isinstance(sc, dict):
            continue
        srk = sc.get("rekishi")
        if srk is not None:
            if not isinstance(srk, dict):
                problems.append(f'scene {s_i}.rekishi must be an object')
            else:
                bad_sk = set(srk) - REKISHI_SCENE_KEYS
                if bad_sk:
                    problems.append(f'scene {s_i}.rekishi: unknown key(s) {sorted(bad_sk)}')
                for fk in ("stamp_flag", "flag", "flags"):
                    if fk in srk:
                        _chk_flag_val(srk[fk], f"scene {s_i}.rekishi.{fk}")
                mp = srk.get("map")
                if isinstance(mp, dict):
                    for ci, co in enumerate(mp.get("callouts") or (), 1):
                        if isinstance(co, dict):
                            for fk in ("flag", "flags"):
                                if fk in co:
                                    _chk_flag_val(co[fk], f"scene {s_i}.rekishi.map.callouts[{ci}].{fk}")
        for l_i, ln in enumerate(sc.get("lines") or (), 1):
            if isinstance(ln, dict) and "ruby" in ln:
                rb = ln["ruby"]
                if not isinstance(rb, str) or not rb.strip():
                    problems.append(f'scene {s_i}, line {l_i}: "ruby" must be a non-empty string with 漢字[ふりがな] markup')
                else:
                    plain_t = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", str(ln.get("text") or "").replace("\n", ""))
                    stripped_r = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", strip_ruby_markup(rb).replace("\n", ""))
                    if stripped_r != plain_t:
                        problems.append(
                            f'scene {s_i}, line {l_i}: "ruby" base text {stripped_r!r} does not match "text" {plain_t!r}'
                        )
    return problems
