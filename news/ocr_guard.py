"""Lightweight ONNX OCR guard for picture review (`tools/review_picks.py`).

Scans candidate images and video mid-frames with RapidOCR (bundled PP-OCRv6 small ONNX models) to flag:
  - Stock agency watermarks (`PIXTA`, `Shutterstock`, `Getty`, `iStock`, `123RF`, `Alamy`, `carview`, etc.) across all channels.
  - Japanese & Latin supermarket brand logos (`SHOKU_BRAND_TABOO` + major packaging marks) on Channel 9 (`shoku`).
  - Heavy English-only signage / foreign-label diagrams on Japanese explainer channels (`shoku`, `kagaku`, `okane`, `jinja`, `edo`).

Degrades gracefully to `[]` when `rapidocr` is not installed so offline environments never break.
"""
from __future__ import annotations

from functools import lru_cache
import logging
import re

from PIL import Image

from news.custom import SHOKU_BRAND_TABOO

STOCK_WATERMARK_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("PIXTA", re.compile(r"pixta", re.I)),
    ("Shutterstock", re.compile(r"shutterstock", re.I)),
    ("Getty", re.compile(r"\bgetty(?:\s*images)?\b|gettyimages", re.I)),
    ("iStock", re.compile(r"\bistock(?:photo)?\b", re.I)),
    ("123RF", re.compile(r"123rf", re.I)),
    ("Alamy", re.compile(r"\balamy\b", re.I)),
    ("Depositphotos", re.compile(r"depositphotos", re.I)),
    ("Adobe Stock", re.compile(r"adobe\s*stock", re.I)),
    ("Dreamstime", re.compile(r"dreamstime", re.I)),
    ("Fotolia", re.compile(r"fotolia", re.I)),
    ("carview", re.compile(r"\bcarview\b", re.I)),
    ("Response.jp", re.compile(r"response\.jp", re.I)),
    ("URL-Watermark", re.compile(r"(?:https?://)?www\.[a-z0-9-]{2,}\.(?:com|jp|net|org|co\.jp|ne\.jp|info|biz)\b", re.I)),
)

SHOKU_EXTRA_JP_BRANDS: tuple[str, ...] = (
    "トップバリュ",
    "セブンプレミアム",
    "ブルガリアヨーグルト",
    "明治プロビオ",
    "雪印",
    "メグミルク",
    "小岩井",
    "六甲バター",
    "ミツカン",
    "カゴメ",
    "キユーピー",
    "マルコメ",
)

SHOKU_LATIN_BRAND_RE = re.compile(
    r"\b(pasco|yamazaki|calbee|yakult|ajinomoto|nissin|kikkoman|nestle|suntory|kirin|asahi|meiji|morinaga|sujata|schauessen)\b",
    re.I,
)

_JP_CHAR_RE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff]")
_ASCII_WORD_RE = re.compile(r"\b[A-Za-z]{4,}\b")


@lru_cache(maxsize=1)
def _engine():
    try:
        logging.getLogger("RapidOCR").setLevel(logging.WARNING)
        from rapidocr import RapidOCR  # type: ignore

        eng = RapidOCR()
        logging.getLogger("RapidOCR").setLevel(logging.WARNING)
        return eng
    except Exception:
        return None


def extract_ocr_lines(image: Image.Image, min_score: float = 0.55) -> list[str]:
    """Return high-confidence text lines detected in `image`, or `[]` if `rapidocr` is unavailable."""
    eng = _engine()
    if eng is None:
        return []
    try:
        import numpy as np
    except Exception:
        return []

    rgb = image.convert("RGB")
    longest = max(rgb.width, rgb.height)
    if longest > 1080:
        scale = 1080.0 / longest
        rgb = rgb.resize(
            (max(16, round(rgb.width * scale)), max(16, round(rgb.height * scale))),
            Image.Resampling.BILINEAR,
        )
    try:
        out = eng(np.asarray(rgb))
    except Exception:
        return []

    txts = getattr(out, "txts", None)
    scores = getattr(out, "scores", None)
    if txts is None and isinstance(out, tuple) and out and isinstance(out[0], list):
        # Fallback compatibility with legacy `(result, elapse)` tuple API
        lines: list[str] = []
        for item in out[0]:
            if len(item) >= 3 and float(item[2]) >= min_score and item[1]:
                lines.append(str(item[1]).strip())
        return lines
    if not txts:
        return []
    if not scores:
        return [str(t).strip() for t in txts if str(t).strip()]
    return [
        str(t).strip()
        for t, s in zip(txts, scores)
        if str(t).strip() and float(s) >= min_score
    ]


def scan_image_warnings(image: Image.Image, style: str = "") -> list[str]:
    """Scan `image` for stock watermarks, Channel 9 food brand logos, and heavy foreign-only signage."""
    lines = extract_ocr_lines(image)
    if not lines:
        return []

    joined = " ".join(lines)
    compact = re.sub(r"\s+", "", joined)
    warnings: list[str] = []

    hit_wm: list[str] = []
    for label, pat in STOCK_WATERMARK_PATTERNS:
        if pat.search(joined) or pat.search(compact):
            hit_wm.append(label)
    if hit_wm:
        warnings.append(f"⚠ OCR WATERMARK ({', '.join(dict.fromkeys(hit_wm))})")

    if style == "shoku":
        hit_brands: list[str] = []
        for brand in (*SHOKU_BRAND_TABOO, *SHOKU_EXTRA_JP_BRANDS):
            if brand in compact or brand in joined:
                hit_brands.append(brand)
        for m in SHOKU_LATIN_BRAND_RE.finditer(joined):
            hit_brands.append(m.group(1))
        if hit_brands:
            uniq = list(dict.fromkeys(hit_brands))[:4]
            warnings.append(f"⚠ OCR BRAND TABOO ({', '.join(uniq)})")

    if style in ("shoku", "kagaku", "okane", "jinja", "edo", "kotoba", "otona", "showa_cinema", "jintai"):
        en_words = _ASCII_WORD_RE.findall(joined)
        if len(en_words) >= 5 and not _JP_CHAR_RE.search(joined):
            sample = " ".join(en_words[:4])
            warnings.append(f"⚠ OCR ENGLISH-TEXT ({sample}…)")

    return warnings
