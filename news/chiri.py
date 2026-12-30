"""Channel 14 ("chiri"): High-Impact Viral Japanese Map & Survival/Paradox Geography Renderer.

Upgraded (16/12/2026) for zero typographic/framing defects and high viewer retention across 0–65s:
- Deep royal cobalt-sapphire ocean (`#073666`) with glowing cyan coastal rim (`#38bdf8`) + subtle neighboring
  prefecture border lines (`県境線`) on the base map so regional boundary paradoxes read in 0.1s.
- Vivid candy-saturated prefecture/zone fills + crisp white inner boundary (`#ffffff`) + outer glow.
- Instant `0.0s` visual hook primitives:
  * `impact`: `"danger_circle"` (pulsing red `1分` tsunami zone), `"counter_circle"` (`7つの県`), or `"alert_banner"`.
  * `marks`: bold red `❌` (`"x"`), bouncing `？` (`"question"`), or `！` (`"bang"`) right on the map at `0.0s`.
  * Fast `0.0s -> 1.6s` `"hook_slam"` zoom curve on Scene 1 + hard guardrail keeping `0.0s–3.5s` on the map hook.
- Exact OpenType kerning & `anchor="ls"` baseline alignment on both the 2-row `76px` TV-variety top headline and
  progressive mora-timed bottom subtitle, with full Japanese `禁則処理` (`kinsoku`) line wrapping.
- Dynamic per-scene chapter/turn ribbon pill (`y=304`) from Scene 2 onwards so the upper screen evolves on every cut.
- Collision-free badge layout (pre-seeded with `pulse`, `marks`, and `impact` exclusion boxes).
- Framed TV-variety Inset Photo Card over the dimmed live map so landscape photos (bridges, straits, towns) are never
  chopped by 65% into narrow vertical slivers and never hide a scene's map at `t=0.0s`.
"""
import concurrent.futures
from functools import lru_cache
import gzip
import io
import json
import math
import os
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen
import zipfile

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
CHIRI_SAFE_LEFT = 172
CHIRI_SAFE_CX = 540
CHIRI_SAFE_RIGHT = 908
DATA_PATH = Path(__file__).resolve().parent / "data" / "japan_prefs.json.gz"
WORLD_DATA_PATH = Path(__file__).resolve().parent / "data" / "world_countries.json.gz"
WORLD_FLAGS_PATH = Path(__file__).resolve().parent / "data" / "world_flags.zip"
TILES_CACHE = Path(os.environ.get("CHIRI_TILE_CACHE", Path.home() / ".cache" / "news-chiri-tiles"))

ISO3_TO_ISO2 = {
    "JPN": "jp", "GBR": "gb", "DEU": "de", "FRA": "fr", "ITA": "it", "ESP": "es", "PRT": "pt",
    "CHE": "ch", "AUT": "at", "NLD": "nl", "BEL": "be", "LUX": "lu", "POL": "pl", "CZE": "cz",
    "SVK": "sk", "HUN": "hu", "ROU": "ro", "BGR": "bg", "GRC": "gr", "TUR": "tr", "NOR": "no",
    "SWE": "se", "FIN": "fi", "DNK": "dk", "ISL": "is", "IRL": "ie", "UKR": "ua", "RUS": "ru",
    "BLR": "by", "EST": "ee", "LVA": "lv", "LTU": "lt", "HRV": "hr", "SRB": "rs", "SVN": "si",
    "USA": "us", "CAN": "ca", "MEX": "mx", "BRA": "br", "ARG": "ar", "CHL": "cl", "PER": "pe",
    "COL": "co", "VEN": "ve", "URY": "uy", "PRY": "py", "BOL": "bo", "ECU": "ec", "CUB": "cu",
    "CHN": "cn", "KOR": "kr", "PRK": "kp", "TWN": "tw", "HKG": "hk", "MNG": "mn", "VNM": "vn",
    "THA": "th", "IDN": "id", "PHL": "ph", "MYS": "my", "SGP": "sg", "MMR": "mm", "KHM": "kh",
    "LAO": "la", "IND": "in", "PAK": "pk", "BGD": "bd", "LKA": "lk", "NPL": "np", "KAZ": "kz",
    "UZB": "uz", "SAU": "sa", "ARE": "ae", "QAT": "qa", "KWT": "kw", "OMN": "om", "ISR": "il",
    "IRN": "ir", "IRQ": "iq", "SYR": "sy", "JOR": "jo", "LBN": "lb", "EGY": "eg", "MAR": "ma",
    "DZA": "dz", "TUN": "tn", "LBY": "ly", "ZAF": "za", "NGA": "ng", "KEN": "ke", "ETH": "et",
    "AUS": "au", "NZL": "nz", "PNG": "pg", "FJI": "fj",
}

# Ordered longest-match Japanese country/region/capital keywords -> ISO-3166-1 alpha-2 flag code
JP_FLAG_KEYWORDS: tuple[tuple[str, str], ...] = tuple(
    sorted(
        (
            ("日本列島", "jp"), ("日本", "jp"), ("北海道", "jp"), ("本州", "jp"), ("四国", "jp"), ("九州", "jp"), ("沖縄", "jp"), ("東京", "jp"),
            ("イギリス", "gb"), ("英国", "gb"), ("ロンドン", "gb"), ("スコットランド", "gb"), ("イングランド", "gb"),
            ("ドイツ", "de"), ("ベルリン", "de"),
            ("フランス", "fr"), ("パリ", "fr"),
            ("イタリア", "it"), ("ローマ", "it"), ("シチリア", "it"),
            ("スペイン", "es"), ("マドリード", "es"),
            ("ポルトガル", "pt"), ("リスボン", "pt"),
            ("スイス", "ch"), ("オーストリア", "at"), ("ウィーン", "at"),
            ("オランダ", "nl"), ("アムステルダム", "nl"), ("ベルギー", "be"), ("ブリュッセル", "be"),
            ("ポーランド", "pl"), ("ワルシャワ", "pl"), ("チェコ", "cz"), ("ハンガリー", "hu"),
            ("ノルウェー", "no"), ("スウェーデン", "se"), ("フィンランド", "fi"), ("デンマーク", "dk"), ("アイスランド", "is"),
            ("アイルランド", "ie"), ("ギリシャ", "gr"), ("アテネ", "gr"), ("トルコ", "tr"), ("イスタンブール", "tr"),
            ("ウクライナ", "ua"), ("キーウ", "ua"), ("ロシア", "ru"), ("モスクワ", "ru"),
            ("アメリカ合衆国", "us"), ("アメリカ", "us"), ("米国", "us"), ("ニューヨーク", "us"), ("ワシントン", "us"), ("アラスカ", "us"), ("ハワイ", "us"),
            ("カナダ", "ca"), ("メキシコ", "mx"), ("ブラジル", "br"), ("アルゼンチン", "ar"), ("チリ", "cl"), ("ペルー", "pe"),
            ("中華人民共和国", "cn"), ("中国", "cn"), ("北京", "cn"), ("上海", "cn"),
            ("大韓民国", "kr"), ("韓国", "kr"), ("ソウル", "kr"), ("北朝鮮", "kp"), ("台湾", "tw"), ("台北", "tw"), ("モンゴル", "mn"),
            ("インドネシア", "id"), ("ジャカルタ", "id"), ("インド", "in"), ("ニューデリー", "in"),
            ("ベトナム", "vn"), ("タイ", "th"), ("バンコク", "th"), ("フィリピン", "ph"), ("マレーシア", "my"), ("シンガポール", "sg"),
            ("ネパール", "np"), ("パキスタン", "pk"), ("バングラデシュ", "bd"),
            ("サウジアラビア", "sa"), ("アラブ首長国連邦", "ae"), ("ドバイ", "ae"), ("イスラエル", "il"), ("イラン", "ir"), ("イラク", "iq"),
            ("エジプト", "eg"), ("カイロ", "eg"), ("南アフリカ", "za"), ("ナイジェリア", "ng"), ("ケニア", "ke"), ("モロッコ", "ma"),
            ("オーストラリア", "au"), ("豪州", "au"), ("シドニー", "au"), ("ニュージーランド", "nz"),
            ("欧州連合", "eu"), ("EU", "eu"), ("国連軍", "un"), ("国連", "un"),
            ("新選組", "makoto"), ("誠の旗", "makoto"), ("錦の御旗", "kinki"), ("薩長軍", "kinki"), ("新政府軍", "kinki"), ("官軍", "kinki"),
        ),
        key=lambda kv: len(kv[0]),
        reverse=True,
    )
)

HISTORICAL_FACTION_FLAGS = frozenset(("makoto", "kinki"))

WORLD_COUNTRY_ALIASES = {
    "日本": "JPN", "日本列島": "JPN", "japan": "JPN",
    "イギリス": "GBR", "英国": "GBR", "uk": "GBR", "united kingdom": "GBR", "great britain": "GBR",
    "フランス": "FRA", "france": "FRA",
    "ドイツ": "DEU", "germany": "DEU",
    "イタリア": "ITA", "italy": "ITA",
    "スペイン": "ESP", "spain": "ESP",
    "ポルトガル": "PRT", "portugal": "PRT",
    "スイス": "CHE", "switzerland": "CHE",
    "オーストリア": "AUT", "austria": "AUT",
    "オランダ": "NLD", "netherlands": "NLD",
    "ベルギー": "BEL", "belgium": "BEL",
    "ポーランド": "POL", "poland": "POL",
    "ノルウェー": "NOR", "norway": "NOR",
    "スウェーデン": "SWE", "sweden": "SWE",
    "フィンランド": "FIN", "finland": "FIN",
    "デンマーク": "DNK", "denmark": "DNK",
    "アイルランド": "IRL", "ireland": "IRL",
    "ギリシャ": "GRC", "greece": "GRC",
    "トルコ": "TUR", "turkey": "TUR",
    "アメリカ": "USA", "米国": "USA", "アメリカ合衆国": "USA", "usa": "USA", "united states": "USA",
    "カナダ": "CAN", "canada": "CAN",
    "中国": "CHN", "china": "CHN",
    "韓国": "KOR", "south korea": "KOR",
    "台湾": "TWN", "taiwan": "TWN",
    "ロシア": "RUS", "russia": "RUS",
    "インド": "IND", "india": "IND",
    "オーストラリア": "AUS", "豪州": "AUS", "australia": "AUS",
    "ブラジル": "BRA", "brazil": "BRA",
    "エジプト": "EGY", "egypt": "EGY",
}

TTC_BOLD = "/usr/share/fonts/opentype/noto/noto-cjk/NotoSansCJK-Bold.ttc"
TTC_BOLD_ALT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

# Japanese line-breaking rules (禁則処理 / kinsoku)
NO_HEAD_CHARS = frozenset(
    "、。，．・：；？！⁉⁇⁈々ー〜…‥」』）】〉》〕］｝"
    "ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ"
)
NO_TAIL_CHARS = frozenset("「『（【〈《〔［｛")
COMPOUND_PAIRS = frozenset((
    "では", "には", "とは", "から", "まで", "より", "ほど", "など",
    "だけ", "しか", "でも", "のに", "ので", "ため", "って", "という", "として",
))
TOKEN_SPAN_RE = re.compile(
    r"\d[\d,.]*(?:兆|億|万)?\d*(?:都道府県|道府県|都府県|道県|市町村|平方キロ|メートル|ヘルツ|時間|ミリ|センチ|キロ|気圧|km²|km|m|%|％|Hz|倍|県|国|人|年|歳|区|選|位|つ|本|円|度|℃|割|隻|藩)?"
    r"|「[^」]{1,9}」"
)
_UNSUPPORTED_EMOJI_RE = re.compile(r"[\u2600-\u27bf\U0001f300-\U0001faff\ufe0f]+")


def _clean_cjk_label(text: str) -> str:
    """Strip unsupported emoji codepoints (e.g. ⚡/⚠) that render as tofu boxes in NotoSansCJK."""
    return _UNSUPPORTED_EMOJI_RE.sub("", str(text or "")).strip()


@lru_cache(maxsize=1)
def _ttc_path() -> str:
    for p in (TTC_BOLD_ALT, TTC_BOLD):
        if Path(p).exists():
            return p
    return ""


@lru_cache(maxsize=1)
def _jp_bold_index() -> int:
    ttc = _ttc_path()
    if ttc:
        for idx in range(10):
            try:
                f = ImageFont.truetype(ttc, 40, index=idx)
                if "JP" in " ".join(f.getname()):
                    return idx
            except Exception:
                break
    return 0


@lru_cache(maxsize=64)
def font_bold(size: int):
    ttc = _ttc_path()
    if ttc:
        return ImageFont.truetype(ttc, size, index=_jp_bold_index())
    from . import render as R
    return R.face_of("Sans", size, True)


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease_in_out(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def ease_out_cubic(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def hex_rgb(color: str, default=(255, 56, 56)):
    if isinstance(color, (list, tuple)) and len(color) >= 3:
        return (int(color[0]), int(color[1]), int(color[2]))
    if isinstance(color, str) and color.startswith("#") and len(color) == 7:
        return (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))
    return default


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


@lru_cache(maxsize=1)
def load_japan_prefs() -> dict:
    if not DATA_PATH.exists():
        return {}
    with gzip.open(DATA_PATH, "rb") as f:
        return json.loads(f.read().decode("utf-8"))


@lru_cache(maxsize=1)
def load_world_countries() -> dict:
    if not WORLD_DATA_PATH.exists():
        return {}
    with gzip.open(WORLD_DATA_PATH, "rb") as f:
        return json.loads(f.read().decode("utf-8"))


@lru_cache(maxsize=1)
def _world_country_lookup() -> dict[str, str]:
    countries = load_world_countries()
    lut: dict[str, str] = {}
    for code, info in countries.items():
        lut[code.upper()] = code
        lut[code.lower()] = code
        en = str(info.get("name") or "").strip().lower()
        ja = str(info.get("name_ja") or "").strip()
        if en:
            lut[en] = code
        if ja:
            lut[ja] = code
    for alias, code in WORLD_COUNTRY_ALIASES.items():
        if code in countries:
            lut[alias] = code
            lut[alias.lower()] = code
    return lut


def resolve_world_country_rings(key_name: str) -> list:
    countries = load_world_countries()
    raw = str(key_name or "").strip()
    if not raw:
        return []
    lut = _world_country_lookup()
    code = lut.get(raw) or lut.get(raw.upper()) or lut.get(raw.lower())
    if not code or code not in countries:
        return []
    return countries[code].get("rings") or []


def world_rings_in_box(west: float, south: float, east: float, north: float) -> list:
    countries = load_world_countries()
    found = []
    for info in countries.values():
        for ring in info.get("rings") or ():
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) >= west and min(lons) <= east and max(lats) >= south and min(lats) <= north:
                found.append(ring)
    return found


@lru_cache(maxsize=1)
def _world_flags_bytes() -> dict[str, bytes]:
    """Load bundled offline official `w160` PNG flags (`news/data/world_flags.zip`, ~250 ISO codes)."""
    if not WORLD_FLAGS_PATH.exists():
        return {}
    out: dict[str, bytes] = {}
    with zipfile.ZipFile(WORLD_FLAGS_PATH, "r") as zf:
        for name in zf.namelist():
            base = name.rsplit("/", 1)[-1].lower()
            if base.endswith(".png"):
                out[base[:-4]] = zf.read(name)
    return out


def normalize_flag_code(raw: str) -> str:
    """Normalize an ISO-2 (`JP`/`uk`), ISO-3 (`JPN`/`GBR`), or Japanese/English country name into a valid bundled flag code."""
    s = str(raw or "").strip()
    if not s:
        return ""
    flags = _world_flags_bytes()
    low = s.lower()
    if low == "uk":
        low = "gb"
    if low in HISTORICAL_FACTION_FLAGS or low in flags:
        return low
    up = s.upper()
    if up in ISO3_TO_ISO2 and ISO3_TO_ISO2[up] in flags:
        return ISO3_TO_ISO2[up]
    lut = _world_country_lookup()
    iso3 = lut.get(s) or lut.get(up) or lut.get(low)
    if iso3 and iso3 in ISO3_TO_ISO2 and ISO3_TO_ISO2[iso3] in flags:
        return ISO3_TO_ISO2[iso3]
    for kw, code in JP_FLAG_KEYWORDS:
        if s == kw and (code in flags or code in HISTORICAL_FACTION_FLAGS):
            return code
    return ""


def _detect_flags_in_text(text: str, max_flags: int = 2) -> tuple[str, ...]:
    """Detect national flag codes left-to-right from Japanese country/region/capital mentions without substring overlap."""
    src = str(text or "")
    if not src:
        return ()
    flags = _world_flags_bytes()
    hits: list[tuple[int, int, str]] = []
    occupied = [False] * len(src)
    for kw, code in JP_FLAG_KEYWORDS:
        if code not in flags and code not in HISTORICAL_FACTION_FLAGS:
            continue
        start = 0
        klen = len(kw)
        while True:
            idx = src.find(kw, start)
            if idx == -1:
                break
            if not any(occupied[idx:idx + klen]):
                for pos in range(idx, idx + klen):
                    occupied[pos] = True
                hits.append((idx, klen, code))
            start = idx + klen
    hits.sort(key=lambda item: item[0])
    ordered: list[str] = []
    for _, _, code in hits:
        if code not in ordered:
            ordered.append(code)
            if len(ordered) >= max_flags:
                break
    return tuple(ordered)


def resolve_flag_codes(spec: dict, *texts: str, max_flags: int = 2, auto_detect: bool = False) -> tuple[str, ...]:
    """Resolve explicit `"flag"` / `"flags"` on a `glass_card` or `map_label`, with optional left-to-right Japanese fallback."""
    if not isinstance(spec, dict):
        return ()
    raw_flag = spec.get("flag")
    if raw_flag is False or (isinstance(raw_flag, str) and raw_flag.strip().lower() in ("none", "off", "false", "no")):
        return ()
    if "flags" in spec:
        raw_list = spec["flags"]
        if isinstance(raw_list, (list, tuple)):
            if not raw_list:
                return ()
            out: list[str] = []
            for item in raw_list:
                c = normalize_flag_code(item)
                if c and c not in out:
                    out.append(c)
            return tuple(out[:max(max_flags, len(out), 1)][:3])
    if isinstance(raw_flag, str) and raw_flag.strip():
        out = []
        for part in re.split(r"[,/|+\s]+", raw_flag.strip()):
            c = normalize_flag_code(part)
            if c and c not in out:
                out.append(c)
        return tuple(out[:3])
    if auto_detect:
        joined = "\n".join(str(t or "") for t in texts if t)
        return _detect_flags_in_text(joined, max_flags=max_flags)
    return ()


def _synthesize_historical_flag_hi(norm: str, sw: int, sh: int) -> Image.Image | None:
    """Synthesize 4x-supersampled authentic Bakumatsu historical banners:
    - `makoto`: Shinsengumi Asagi-iro (`#2AA8B8`) banner with white `だんだら` sawtooth band & crisp `誠` character.
    - `kinki`: Imperial Satchō crimson-brocade `錦の御旗` (`#A8181E`) with gleaming 16-petal gold chrysanthemum/sun disc.
    """
    if norm == "makoto":
        im = Image.new("RGBA", (sw, sh), (42, 168, 184, 255))
        d = ImageDraw.Draw(im, "RGBA")
        # White dandara sawtooth (山形模様) along lower band
        n_peaks = 5
        step_x = sw / float(n_peaks)
        peak_y = round(sh * 0.67)
        base_y = round(sh * 0.90)
        poly = [(0.0, float(sh)), (0.0, float(base_y))]
        for i in range(n_peaks):
            x_l = i * step_x
            x_m = (i + 0.5) * step_x
            x_r = (i + 1.0) * step_x
            poly.extend([(x_l, float(base_y)), (x_m, float(peak_y)), (x_r, float(base_y))])
        poly.append((float(sw), float(sh)))
        d.polygon(poly, fill=(248, 251, 255, 255))
        d.rectangle((0, round(sh * 0.91), sw, sh), fill=(42, 168, 184, 255))
        # Crisp bold Mincho '誠' character centered in upper Asagi field
        mincho_p = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
        f_sz = max(24, round(sh * 0.52))
        f_m = ImageFont.truetype(str(mincho_p), f_sz) if mincho_p.is_file() else font_bold(f_sz)
        tw = d.textlength("誠", font=f_m)
        tx = (sw - tw) * 0.5
        ty = round(sh * 0.53)
        d.text((tx, ty + 2), "誠", font=f_m, fill=(10, 52, 64, 210), anchor="ls", stroke_width=4, stroke_fill=(10, 52, 64, 210))
        d.text((tx, ty), "誠", font=f_m, fill=(255, 255, 255, 255), anchor="ls")
        return im
    if norm == "kinki":
        im = Image.new("RGBA", (sw, sh), (156, 22, 28, 255))
        d = ImageDraw.Draw(im, "RGBA")
        # Subtle gold brocade lattice
        step = max(14, sw // 9)
        for gx in range(-sh, sw + sh, step):
            d.line((gx, 0, gx + sh, sh), fill=(218, 170, 74, 42), width=2)
            d.line((gx + sh, 0, gx, sh), fill=(218, 170, 74, 42), width=2)
        cx, cy = sw * 0.5, sh * 0.5
        r_outer = sh * 0.33
        r_inner = sh * 0.16
        # 16-petal Imperial gold chrysanthemum / radiant sun emblem
        for k in range(16):
            ang = k * (math.tau / 16.0)
            px = cx + math.cos(ang) * (r_outer * 0.62)
            py = cy + math.sin(ang) * (r_outer * 0.62)
            pr = r_outer * 0.36
            d.ellipse((px - pr, py - pr, px + pr, py + pr), fill=(238, 192, 78, 252), outline=(120, 16, 20, 215), width=2)
        d.ellipse((cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer), outline=(252, 224, 132, 240), width=3)
        d.ellipse((cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner), fill=(250, 212, 98, 255), outline=(132, 20, 22, 235), width=3)
        return im
    return None


@lru_cache(maxsize=128)
def render_flag_badge_rgba(code: str, width: int = 45, height: int = 30, radius: int = 6, pad: int = 5) -> Image.Image | None:
    """Render a gleaming supersampled rounded-corner national/historical flag badge with subtle glass sheen, 1.5px pearl-white rim,
    1px dark outer keyline, and soft drop shadow (total returned RGBA size is `(width + 2*pad, height + 2*pad)`)."""
    norm = normalize_flag_code(code)
    if not norm:
        return None
    sw, sh = width * 4, height * 4
    hist_hi = _synthesize_historical_flag_hi(norm, sw, sh)
    if hist_hi is not None:
        face_hi = hist_hi
    else:
        raw = _world_flags_bytes().get(norm)
        if not raw:
            return None
        src = Image.open(io.BytesIO(raw)).convert("RGBA")
        ar = src.width / max(1.0, float(src.height))
        if ar >= 1.22:
            face_hi = src.resize((sw, sh), Image.Resampling.LANCZOS)
        else:
            # Square/non-rectangular flags (e.g. Switzerland 1:1, Nepal): preserve true emblem proportions centered on 3:2 field
            sample_px = src.getpixel((min(2, src.width - 1), src.height // 2))
            bg_col = sample_px if sample_px[3] >= 240 else (16, 26, 44, 242)
            face_hi = Image.new("RGBA", (sw, sh), bg_col)
            fit_h = sh
            fit_w = max(1, min(sw, round(fit_h * ar)))
            scaled = src.resize((fit_w, fit_h), Image.Resampling.LANCZOS)
            face_hi.alpha_composite(scaled, ((sw - fit_w) // 2, (sh - fit_h) // 2))

    # Subtle top-to-bottom silky glass sheen so flags gleam cleanly on frosted cards & dark satellite maps
    arr = np.asarray(face_hi, dtype=np.float32).copy()
    yy = np.linspace(0.0, 1.0, sh, dtype=np.float32)[:, None, None]
    sheen = 1.06 - 0.10 * yy
    arr[..., :3] = np.clip(arr[..., :3] * sheen + np.maximum(0.0, 0.32 - yy) * 18.0, 0.0, 255.0)
    face_hi = Image.fromarray(arr.astype(np.uint8), "RGBA")

    mask_hi = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask_hi).rounded_rectangle((0, 0, sw - 1, sh - 1), radius=radius * 4, fill=255)
    clipped_hi = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    clipped_hi.paste(face_hi, (0, 0), mask_hi)

    # Crisp 1.5px (6px at 4x) pearl-white inner glass border
    rim_hi = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    ImageDraw.Draw(rim_hi, "RGBA").rounded_rectangle(
        (2, 2, sw - 3, sh - 3), radius=max(4, radius * 4 - 2),
        outline=(255, 255, 255, 242), width=6,
    )
    clipped_hi = Image.alpha_composite(clipped_hi, rim_hi)
    badge = clipped_hi.resize((width, height), Image.Resampling.LANCZOS)

    cw, ch = width + pad * 2, height + pad * 2
    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    sd = ImageDraw.Draw(out, "RGBA")
    sd.rounded_rectangle((pad, pad + 2, pad + width - 1, pad + height + 1), radius=radius, fill=(0, 0, 0, 185))
    out = out.filter(ImageFilter.GaussianBlur(radius=2.2))
    # Subtle 1px dark outer keyline so white-background flags (JP/KR) pop crisply on milky frosted glass
    ImageDraw.Draw(out, "RGBA").rounded_rectangle(
        (pad - 1, pad - 1, pad + width, pad + height), radius=radius + 1,
        outline=(6, 12, 24, 138), width=1,
    )
    out.alpha_composite(badge, (pad, pad))
    return out


def _paste_flag_badge(target: Image.Image, badge: Image.Image, x: int, y: int, pad: int, opacity: float = 1.0) -> None:
    if opacity <= 0.02:
        return
    if opacity < 0.995:
        b_arr = np.array(badge, dtype=np.uint8, copy=True)
        b_arr[..., 3] = np.clip(np.round(b_arr[..., 3].astype(np.float32) * opacity), 0, 255).astype(np.uint8)
        badge = Image.fromarray(b_arr, "RGBA")
    target.alpha_composite(badge, (int(x - pad), int(y - pad)))


def lonlat_to_tile_xy(lon: float, lat: float, z: int):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lat_rad = math.radians(max(-85.05, min(85.05, lat)))
    y = (1.0 - math.asinh(math.tan(lat_rad)) / math.pi) / 2.0 * n
    return x, y


def _is_fallback_ocean(im: Image.Image) -> bool:
    arr = np.asarray(im)
    return int(np.ptp(arr)) <= 4 and abs(int(arr[0, 0, 0]) - 11) <= 3 and abs(int(arr[0, 0, 2]) - 72) <= 4


def fetch_aerial_tile(z: int, tx: int, ty: int, source: str = "gsi") -> Image.Image:
    TILES_CACHE.mkdir(parents=True, exist_ok=True)
    cache = TILES_CACHE / f"{source}_{z}_{tx}_{ty}.jpg"
    if cache.exists() and cache.stat().st_size > 500:
        im = Image.open(cache).convert("RGB")
        if not (z > 9 and _is_fallback_ocean(im)):
            return im
    urls = (
        [f"https://cyberjapandata.gsi.go.jp/xyz/seamlessphoto/{z}/{tx}/{ty}.jpg",
         f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"]
        if source != "esri"
        else [f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"]
    )
    for url in urls:
        for _ in range(2):
            try:
                req = Request(url, headers={"User-Agent": "JapanGeoFactory/1.0"})
                data = urlopen(req, timeout=7).read()
                if len(data) > 500:
                    cache.write_bytes(data)
                    return Image.open(cache).convert("RGB")
            except Exception:
                pass
    if z > 9:
        step = 2 ** (z - 9)
        parent = fetch_aerial_tile(9, tx // step, ty // step, source=source)
        sub_sz = 256 // step
        sx = (tx % step) * sub_sz
        sy = (ty % step) * sub_sz
        im = parent.crop((sx, sy, sx + sub_sz, sy + sub_sz)).resize((256, 256), Image.Resampling.BICUBIC)
        im.save(cache, quality=92)
        return im
    ocean = Image.new("RGB", (256, 256), (9, 46, 92))
    ocean.save(cache, quality=90)
    return ocean


def rings_in_box(west: float, south: float, east: float, north: float) -> list:
    prefs = load_japan_prefs()
    found = []
    for rings in prefs.values():
        for ring in rings:
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            if max(lons) >= west and min(lons) <= east and max(lats) >= south and min(lats) <= north:
                found.append(ring)
    return found


def resolve_polygons(poly_specs: dict) -> dict:
    """Resolve named polygon specs against compressed Japan prefectures, Natural Earth 50m world countries, or custom rings."""
    prefs = load_japan_prefs()
    out = {}
    for key, spec in (poly_specs or {}).items():
        color = hex_rgb(spec.get("color", "#ff3838"))
        if "rings" in spec:
            out[key] = {"rings": spec["rings"], "color": color, "custom": True}
            continue
        country_names = spec.get("countries") or ([spec["country"]] if spec.get("country") else [])
        pref_names = spec.get("prefs") or ([spec["pref"]] if spec.get("pref") else [])
        bbox = spec.get("bbox")
        ex_bbox = spec.get("exclude_bbox")
        min_pts = int(spec.get("min_points", 4))
        rings = []
        source_rings = []
        for cname in country_names:
            source_rings.extend(resolve_world_country_rings(cname))
        for pname in pref_names:
            if pname in prefs:
                source_rings.extend(prefs.get(pname, []))
            else:
                source_rings.extend(resolve_world_country_rings(pname))
        for ring in source_rings:
            if len(ring) < min_pts:
                continue
            lons = [p[0] for p in ring]
            lats = [p[1] for p in ring]
            cx, cy = (min(lons) + max(lons)) / 2.0, (min(lats) + max(lats)) / 2.0
            if bbox and not (bbox[0] <= cx <= bbox[2] and bbox[1] <= cy <= bbox[3]):
                continue
            if ex_bbox and (ex_bbox[0] <= cx <= ex_bbox[2] and ex_bbox[1] <= cy <= ex_bbox[3]):
                continue
            rings.append(ring)
        out[key] = {"rings": rings, "color": color, "world": bool(country_names)}
    return out


class SatelliteCanvas:
    """Pre-stitched satellite or offline vector map canvas with cobalt ocean, shelf glow & neighboring pref/country borders."""

    def __init__(self, west: float, south: float, east: float, north: float, z: int,
                 local_rings: list, source: str = "gsi", offline: bool = False, theme: str = "classic",
                 scope: str = "japan"):
        self.z = z
        self.theme = theme
        self.scope = scope
        x0f, y0f = lonlat_to_tile_xy(west, north, z)
        x1f, y1f = lonlat_to_tile_xy(east, south, z)
        self.tx0, self.ty0 = int(math.floor(x0f)), int(math.floor(y0f))
        self.tx1, self.ty1 = int(math.ceil(x1f)), int(math.ceil(y1f))
        cols = max(1, self.tx1 - self.tx0 + 1)
        rows = max(1, self.ty1 - self.ty0 + 1)

        if offline:
            canvas = Image.new("RGB", (cols * 256, rows * 256), (7, 33, 68) if theme == "nekosuki" else (9, 48, 96))
            cdraw = ImageDraw.Draw(canvas)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    cdraw.polygon(
                        pts,
                        fill=(34, 54, 38) if theme == "nekosuki" else (48, 94, 58),
                        outline=(165, 195, 215) if theme == "nekosuki" else (145, 200, 160),
                    )
            self.base = canvas
            return

        canvas = Image.new("RGB", (cols * 256, rows * 256), (7, 33, 68) if theme == "nekosuki" else (9, 48, 96))
        coords = [(tx, ty) for ty in range(self.ty0, self.ty1 + 1) for tx in range(self.tx0, self.tx1 + 1)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            tiles = list(ex.map(lambda c: fetch_aerial_tile(z, c[0], c[1], source=source), coords))
        for (tx, ty), im in zip(coords, tiles):
            canvas.paste(im, ((tx - self.tx0) * 256, (ty - self.ty0) * 256))

        canvas = ImageEnhance.Color(canvas).enhance(1.06 if theme == "nekosuki" else 1.20)
        canvas = ImageEnhance.Contrast(canvas).enhance(1.14 if theme == "nekosuki" else 1.08)

        if local_rings and (source != "esri" or scope == "world"):
            land_mask = Image.new("L", canvas.size, 0)
            ldraw = ImageDraw.Draw(land_mask)
            for ring in local_rings:
                pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                if len(pts) >= 3:
                    ldraw.polygon(pts, fill=255)
            blur_r = 1.2 if scope == "world" else 1.8
            shelf_r = 8.5 if scope == "world" else (10.5 if theme == "nekosuki" else 9.0)
            land_smooth = land_mask.filter(ImageFilter.GaussianBlur(radius=blur_r))
            coast_shelf = land_mask.filter(ImageFilter.GaussianBlur(radius=shelf_r))
            arr = np.asarray(canvas, dtype=np.float32)
            m = np.asarray(land_smooth, dtype=np.float32)[..., None] / 255.0
            shelf = np.clip(np.asarray(coast_shelf, dtype=np.float32)[..., None] / 255.0 * 1.45, 0.0, 1.0)
            if theme == "nekosuki":
                deep_sea = np.array([6.0, 25.0, 54.0] if scope == "world" else [7.0, 31.0, 64.0], dtype=np.float32)
                shallow_sea = np.array([20.0, 78.0, 134.0] if scope == "world" else [22.0, 82.0, 138.0], dtype=np.float32)
                sea_base = deep_sea * (1.0 - shelf) + shallow_sea * shelf
                sea_mix = 0.94 if z <= 10 else 0.62
                sea_tinted = arr * (1.0 - sea_mix) + sea_base * sea_mix
                land_gain = 0.80 if scope == "world" else 0.76
                land_bright = np.clip((arr - 8.0) * land_gain, 0.0, 255.0)
            else:
                deep_sea = np.array([8.0, 44.0, 92.0], dtype=np.float32)
                shallow_sea = np.array([24.0, 108.0, 172.0], dtype=np.float32)
                sea_base = deep_sea * (1.0 - shelf) + shallow_sea * shelf
                sea_mix = 0.90 if z <= 10 else 0.52
                sea_tinted = arr * (1.0 - sea_mix) + sea_base * sea_mix
                land_bright = np.clip(arr * 1.08 + 6.0, 0.0, 255.0)
            comp = Image.fromarray(np.clip(land_bright * m + sea_tinted * (1.0 - m), 0, 255).astype(np.uint8)).convert("RGBA")
            if z <= 10:
                b_layer = Image.new("RGBA", comp.size, (0, 0, 0, 0))
                b_draw = ImageDraw.Draw(b_layer, "RGBA")
                if scope == "world":
                    # Crisp unmistakable national borders (`国境線`) over dark satellite relief
                    bw_inner = 2 if z <= 6 else 3
                    for ring in local_rings:
                        if len(ring) >= 5:
                            pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                            b_draw.line(pts + [pts[0]], fill=(4, 12, 24, 132), width=bw_inner + 2, joint="curve")
                            b_draw.line(pts + [pts[0]], fill=(216, 236, 255, 136), width=bw_inner, joint="curve")
                else:
                    bw = 2 if (theme == "nekosuki" or z <= 9) else 3
                    b_alpha = 64 if theme == "nekosuki" else 118
                    for ring in local_rings:
                        if len(ring) >= 6:
                            pts = [self.lonlat_to_px(pt[0], pt[1]) for pt in ring]
                            b_draw.line(pts + [pts[0]], fill=(224, 240, 255, b_alpha), width=bw, joint="curve")
                self.base = Image.alpha_composite(comp, b_layer).convert("RGB")
            else:
                self.base = comp.convert("RGB")
        else:
            self.base = canvas

    def lonlat_to_px(self, lon: float, lat: float):
        xf, yf = lonlat_to_tile_xy(lon, lat, self.z)
        return ((xf - self.tx0) * 256.0, (yf - self.ty0) * 256.0)

    def crop_view(self, center_lon: float, center_lat: float, km_wide: float):
        cx, cy = self.lonlat_to_px(center_lon, center_lat)
        meters_per_px = 156543.03392 * math.cos(math.radians(center_lat)) / (2 ** self.z)
        px_wide = max(16.0, (km_wide * 1000.0) / meters_per_px)
        px_tall = px_wide * (H / W)
        scale = W / px_wide

        x0, y0 = cx - px_wide / 2.0, cy - px_tall / 2.0
        x1, y1 = cx + px_wide / 2.0, cy + px_tall / 2.0

        ix0, iy0 = int(math.floor(x0)) - 2, int(math.floor(y0)) - 2
        ix1, iy1 = int(math.ceil(x1)) + 2, int(math.ceil(y1)) + 2
        patch = Image.new("RGB", (max(4, ix1 - ix0), max(4, iy1 - iy0)), (8, 44, 92))
        sx0, sy0 = max(0, ix0), max(0, iy0)
        sx1, sy1 = min(self.base.width, ix1), min(self.base.height, iy1)
        if sx1 > sx0 and sy1 > sy0:
            patch.paste(self.base.crop((sx0, sy0, sx1, sy1)), (sx0 - ix0, sy0 - iy0))

        a = px_wide / W
        c = x0 - ix0
        e = px_tall / H
        f = y0 - iy0
        frame = patch.transform((W, H), Image.Transform.AFFINE, (a, 0, c, 0, e, f), resample=Image.Resampling.BICUBIC)

        def to_screen(lon: float, lat: float):
            px, py = self.lonlat_to_px(lon, lat)
            return ((px - x0) * scale, (py - y0) * scale)

        return frame.convert("RGBA"), to_screen


def _shift_rings_equal_area(rings_lonlat: list, src_center: tuple[float, float],
                            dst_center: tuple[float, float], prog: float,
                            rotate_deg: float = 0.0) -> list:
    """Transport geographic rings on the Earth sphere from `src_center` to `dst_center` preserving exact geodesic
    ground scale (true km length and true spherical km² area across latitudes, correcting Web-Mercator distortion),
    with optional azimuthal rotation `rotate_deg`."""
    if prog <= 1e-4 or not rings_lonlat:
        return rings_lonlat
    slon, slat = float(src_center[0]), float(src_center[1])
    clon = slon + (float(dst_center[0]) - slon) * prog
    clat = slat + (float(dst_center[1]) - slat) * prog
    rot_rad = math.radians(float(rotate_deg) * prog)

    lat1 = math.radians(slat)
    lon1 = math.radians(slon)
    sin_lat1, cos_lat1 = math.sin(lat1), math.cos(lat1)

    lat_d = math.radians(clat)
    sin_latd, cos_latd = math.sin(lat_d), math.cos(lat_d)

    shifted = []
    for ring in rings_lonlat:
        out_ring = []
        for pt in ring:
            lat2 = math.radians(float(pt[1]))
            lon2 = math.radians(float(pt[0]))
            dlon = lon2 - lon1
            sin_lat2, cos_lat2 = math.sin(lat2), math.cos(lat2)
            cos_c = max(-1.0, min(1.0, sin_lat1 * sin_lat2 + cos_lat1 * cos_lat2 * math.cos(dlon)))
            c = math.acos(cos_c)
            if c < 1e-9:
                out_ring.append((clon, clat))
                continue
            sin_c = math.sin(c)
            y = math.sin(dlon) * cos_lat2
            x = cos_lat1 * sin_lat2 - sin_lat1 * cos_lat2 * math.cos(dlon)
            brng = math.atan2(y, x) + rot_rad
            sin_out_lat = max(-1.0, min(1.0, sin_latd * cos_c + cos_latd * sin_c * math.cos(brng)))
            out_lat = math.asin(sin_out_lat)
            dlon_out = math.atan2(
                math.sin(brng) * sin_c * cos_latd,
                cos_c - sin_latd * sin_out_lat,
            )
            out_ring.append((clon + math.degrees(dlon_out), math.degrees(out_lat)))
        shifted.append(out_ring)
    return shifted


def draw_basemap_labels(frame: Image.Image, labels: list, to_screen, auto_flags: bool = False) -> Image.Image:
    """Draw crisp country/city reference labels (with sleek mini national flag pills on world maps) directly on the satellite basemap."""
    if not labels:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for item in labels:
        if not isinstance(item, dict):
            continue
        txt = _clean_cjk_label(item.get("text", ""))
        if not txt:
            continue
        xy = to_screen(*item["at"]) if "at" in item else tuple(item.get("xy", (540.0, 860.0)))
        cx, cy = float(xy[0]), float(xy[1])
        if not (120.0 <= cx <= 940.0 and 180.0 <= cy <= 1280.0):
            continue
        sz = int(item.get("size", 27))
        f = font_bold(sz)
        tw = d.textlength(txt, font=f)
        alpha = int(item.get("alpha", 228 if auto_flags else 214))
        col = hex_rgb(item.get("color", "#eef6ff" if auto_flags else "#e2f1ff"))

        flag_codes = resolve_flag_codes(item, txt, max_flags=1, auto_detect=auto_flags)
        flag_im = render_flag_badge_rgba(flag_codes[0], width=33, height=22, radius=5, pad=4) if flag_codes else None
        if flag_im is not None:
            fw, fh, fpad = 33, 22, 4
            gap = 9.0
            tot_w = fw + gap + tw
            gx0 = clamp(cx - tot_w * 0.5, float(CHIRI_SAFE_LEFT + 12), float(CHIRI_SAFE_RIGHT - 12) - tot_w)
            pill_x0, pill_y0 = gx0 - 11.0, cy - 18.0
            pill_x1, pill_y1 = gx0 + tot_w + 13.0, cy + 18.0
            d.rounded_rectangle(
                (pill_x0 + 1, pill_y0 + 3, pill_x1 + 1, pill_y1 + 3),
                radius=15, fill=(0, 0, 0, int(alpha * 0.46)),
            )
            d.rounded_rectangle(
                (pill_x0, pill_y0, pill_x1, pill_y1),
                radius=15,
                fill=(7, 17, 34, int(alpha * 0.66)),
                outline=(214, 236, 255, int(alpha * 0.50)),
                width=1,
            )
            _paste_flag_badge(layer, flag_im, round(gx0), round(cy - fh * 0.5), pad=fpad, opacity=clamp(alpha / 255.0))
            tx0 = gx0 + fw + gap
            ty_b = cy + round(sz * 0.35)
            d.text((tx0, ty_b + 2), txt, font=f, fill=(0, 0, 0, int(alpha * 0.90)), anchor="ls",
                   stroke_width=4, stroke_fill=(4, 10, 22, int(alpha * 0.92)))
            d.text((tx0, ty_b), txt, font=f, fill=(*col, alpha), anchor="ls")
        else:
            tx0 = clamp(cx - tw * 0.5, float(CHIRI_SAFE_LEFT), float(CHIRI_SAFE_RIGHT) - tw)
            ty_b = cy + round(sz * 0.36)
            d.text((tx0, ty_b + 2), txt, font=f, fill=(0, 0, 0, int(alpha * 0.88)), anchor="ls",
                   stroke_width=5, stroke_fill=(4, 10, 22, int(alpha * 0.92)))
            d.text((tx0, ty_b), txt, font=f, fill=(*col, alpha), anchor="ls")
    return Image.alpha_composite(frame, layer)


def draw_glowing_polygons(frame: Image.Image, rings_lonlat, to_screen, color_rgb,
                          fill_alpha=172, border_alpha=252, border_w=6, glow_r=11, white_rim=True,
                          extrude_3d: bool = False):
    """Render high-contrast candy-vivid prefecture/zone blocks with optional `@nekosukizugi` 3D floating extrusion & crisp white border."""
    if (fill_alpha <= 0 and border_alpha <= 0) or not rings_lonlat:
        return frame
    shadow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)) if extrude_3d else None
    fill_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stroke_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    white_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shdraw = ImageDraw.Draw(shadow_layer, "RGBA") if shadow_layer is not None else None
    fdraw = ImageDraw.Draw(fill_layer, "RGBA")
    sdraw = ImageDraw.Draw(stroke_layer, "RGBA")
    wdraw = ImageDraw.Draw(white_layer, "RGBA")

    drawn = False
    for ring in rings_lonlat:
        pts = [to_screen(pt[0], pt[1]) for pt in ring]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        if max(xs) < -60 or min(xs) > W + 60 or max(ys) < -60 or min(ys) > H + 60:
            continue
        drawn = True
        if shdraw is not None and fill_alpha > 20:
            sh_pts = [(p[0] + 7.0, p[1] + 10.0) for p in pts]
            shdraw.polygon(sh_pts, fill=(3, 8, 18, min(204, int(fill_alpha * 1.05))))
        if fill_alpha > 0:
            fdraw.polygon(pts, fill=(*color_rgb, int(fill_alpha)))
        if border_alpha > 0:
            if extrude_3d:
                wdraw.line(pts + [pts[0]], fill=(255, 255, 255, min(252, int(border_alpha))),
                           width=max(3, border_w), joint="curve")
            else:
                sdraw.line(pts + [pts[0]], fill=(*color_rgb, int(border_alpha)), width=border_w, joint="curve")
                if white_rim:
                    wdraw.line(pts + [pts[0]], fill=(255, 255, 255, min(245, int(border_alpha * 0.94))),
                               width=max(2, border_w // 2), joint="curve")

    if not drawn:
        return frame
    if shadow_layer is not None:
        shadow_blur = shadow_layer.filter(ImageFilter.GaussianBlur(radius=4.2))
        frame = Image.alpha_composite(frame, shadow_blur)
    if glow_r > 0 and not extrude_3d:
        sw, sh = W // 3, H // 3
        glow = stroke_layer.resize((sw, sh), Image.Resampling.BILINEAR).filter(
            ImageFilter.GaussianBlur(radius=max(1.2, glow_r / 2.8))
        ).resize((W, H), Image.Resampling.BILINEAR)
        frame = Image.alpha_composite(frame, glow)
    frame = Image.alpha_composite(frame, fill_layer)
    if not extrude_3d:
        frame = Image.alpha_composite(frame, stroke_layer)
    if white_rim or extrude_3d:
        frame = Image.alpha_composite(frame, white_layer)
    return frame


def draw_frosted_glass_card(frame: Image.Image, spec: dict, to_screen, u: float, t_sec: float,
                            placed_boxes: list | None = None, min_cy: int = 230, max_cy: int = 1175,
                            auto_flags: bool = False) -> Image.Image:
    """`@nekosukizugi` Apple-style frosted-glass translucent map callout card with live GaussianBlur backdrop,
    optional gleaming rounded-corner national flag badges (`flag` / `flags` / `line_flags`), colored accent divider,
    glass pointer triangle, and pulsing radar target pin."""
    if not isinstance(spec, dict):
        return frame
    fin = float(spec.get("fade_in", 0.0))
    pop = ease_out_cubic(clamp((u - fin) / 0.20)) if fin > 0.0 else 1.0
    if pop <= 0.02:
        return frame

    pin_xy = to_screen(*spec["at"]) if "at" in spec else tuple(spec.get("xy", (540.0, 860.0)))
    px, py = float(pin_xy[0]), float(pin_xy[1])
    accent = hex_rgb(spec.get("accent", "#ff6b6b"))

    title = _clean_cjk_label(spec.get("title", ""))
    raw_lines = spec.get("lines") or ([spec["text"]] if spec.get("text") else [])
    body_lines = [_clean_cjk_label(x) for x in raw_lines if _clean_cjk_label(x)][:4]
    if not title and not body_lines:
        return frame

    raw_line_flags = spec.get("line_flags") if isinstance(spec.get("line_flags"), (list, tuple)) else ()
    line_flag_imgs: list[Image.Image | None] = []
    for idx_l in range(len(body_lines)):
        lf_code = normalize_flag_code(raw_line_flags[idx_l]) if idx_l < len(raw_line_flags) and raw_line_flags[idx_l] else ""
        line_flag_imgs.append(render_flag_badge_rgba(lf_code, width=39, height=26, radius=5, pad=4) if lf_code else None)
    has_line_flags = any(im is not None for im in line_flag_imgs)

    hdr_flag_codes = resolve_flag_codes(
        spec, title, *body_lines, max_flags=2,
        auto_detect=(auto_flags and not has_line_flags),
    )
    hdr_flag_imgs = [im for c in hdr_flag_codes if (im := render_flag_badge_rgba(c, width=45, height=30, radius=6, pad=5)) is not None]

    d_meas = ImageDraw.Draw(frame)
    fw_hdr, fh_hdr, fpad_hdr = 45, 30, 5
    flag_gap_hdr = 7.0
    text_gap_hdr = 12.0
    hdr_flags_w = (len(hdr_flag_imgs) * fw_hdr + (len(hdr_flag_imgs) - 1) * flag_gap_hdr) if hdr_flag_imgs else 0.0

    t_sz = int(spec.get("title_size", 28))
    f_title = font_bold(t_sz)
    while title and t_sz > 22 and (hdr_flags_w + (text_gap_hdr if hdr_flag_imgs else 0.0) + d_meas.textlength(title, font=f_title)) > 524.0:
        t_sz -= 2
        f_title = font_bold(t_sz)

    fw_ln, fh_ln, fpad_ln = 39, 26, 4
    text_gap_ln = 11.0
    b_sz = int(spec.get("size", 46 if len(body_lines) <= 2 else 42))
    f_body = font_bold(b_sz)

    def _body_row_w(idx_b: int, fb_cur) -> float:
        w_txt = d_meas.textlength(body_lines[idx_b], font=fb_cur)
        if idx_b < len(line_flag_imgs) and line_flag_imgs[idx_b] is not None:
            return fw_ln + text_gap_ln + w_txt
        if not title and idx_b == 0 and hdr_flag_imgs:
            return hdr_flags_w + text_gap_hdr + w_txt
        return w_txt

    while b_sz > 26 and any(_body_row_w(i_b, f_body) > 516.0 for i_b in range(len(body_lines))):
        b_sz -= 2
        f_body = font_bold(b_sz)

    tw_t = d_meas.textlength(title, font=f_title) if title else 0.0
    hdr_total_w = (hdr_flags_w + (text_gap_hdr if (hdr_flag_imgs and title) else 0.0) + tw_t) if title else 0.0
    tw_b = max((_body_row_w(i_b, f_body) for i_b in range(len(body_lines))), default=0.0)
    card_w = int(round(min(584.0, max(236.0, max(hdr_total_w, tw_b) + 60.0))))
    line_step = round(b_sz * 1.28)
    title_block = (60 if hdr_flag_imgs else 54) if title else 10
    card_h = int(round(title_block + len(body_lines) * line_step + 28))

    off = spec.get("offset") or [0.0, -(card_h * 0.5 + 82.0)]
    cx = clamp(px + float(off[0]), CHIRI_SAFE_LEFT + card_w / 2.0 + 6.0, CHIRI_SAFE_RIGHT - card_w / 2.0 - 6.0)
    cy = clamp(py + float(off[1]), min_cy + card_h / 2.0, max_cy - card_h / 2.0)

    if placed_boxes is not None:
        margin = 16.0
        for _ in range(6):
            conflict = next(
                (pb for pb in placed_boxes
                 if cx - card_w / 2.0 - margin < pb[2] and cx + card_w / 2.0 + margin > pb[0]
                 and cy - card_h / 2.0 - margin < pb[3] and cy + card_h / 2.0 + margin > pb[1]),
                None,
            )
            if conflict is None:
                break
            up_y = conflict[1] - margin - card_h / 2.0
            dn_y = conflict[3] + margin + card_h / 2.0
            if up_y >= min_cy + card_h / 2.0:
                cy = up_y
            elif dn_y <= max_cy - card_h / 2.0:
                cy = dn_y
            else:
                break
        placed_boxes.append((cx - card_w / 2.0, cy - card_h / 2.0, cx + card_w / 2.0, cy + card_h / 2.0))

    x0 = int(round(cx - card_w / 2.0))
    y0 = int(round(cy - card_h / 2.0 + (1.0 - pop) * 10.0))
    x1, y1 = x0 + card_w, y0 + card_h

    out = frame.copy()
    # 1. Pulsing `@nekosukizugi` radar pin on the map target
    pin_lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pin_lay, "RGBA")
    if 60 <= px <= W - 60 and 160 <= py <= H - 220:
        phase = (t_sec * 1.15) % 1.0
        rr = 14.0 + 54.0 * phase
        r_al = int(170 * ((1.0 - phase) ** 1.35) * pop)
        pd.ellipse((px - rr, py - rr, px + rr, py + rr), outline=(255, 255, 255, r_al), width=3)
        pd.ellipse((px - 6, py - 6, px + 6, py - 6 + 12), fill=(255, 255, 255, int(252 * pop)))

    # 2. Frosted-glass blurred backdrop inside rounded card + pointer triangle
    bx0, by0 = max(0, x0), max(0, y0)
    bx1, by1 = min(W, x1), min(H, y1)
    if bx1 > bx0 + 4 and by1 > by0 + 4:
        patch = out.crop((bx0, by0, bx1, by1)).convert("RGB").filter(ImageFilter.GaussianBlur(radius=13.5)).convert("RGBA")
        tint = Image.new("RGBA", patch.size, (18, 28, 46, 96))
        milk = Image.new("RGBA", patch.size, (235, 244, 255, 64))
        frosted = Image.alpha_composite(Image.alpha_composite(patch, tint), milk)
        mask = Image.new("L", patch.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, patch.width - 1, patch.height - 1), radius=26, fill=int(255 * pop))
        pd.rounded_rectangle((x0 + 3, y0 + 8, x1 + 3, y1 + 8), radius=27, fill=(0, 0, 0, int(112 * pop)))
        out = Image.alpha_composite(out, pin_lay)
        out.paste(frosted, (bx0, by0), mask)

        rim_lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        rd = ImageDraw.Draw(rim_lay, "RGBA")
        dist_p = math.hypot(px - cx, py - cy)
        tri = None
        if 24.0 < dist_p < 460.0:
            if py > y1 + 8:
                ax_b = clamp(px, x0 + 36, x1 - 36)
                tri = [(ax_b - 15, y1 - 1), (ax_b + 15, y1 - 1), (px, py - 9)]
            elif py < y0 - 8:
                ax_b = clamp(px, x0 + 36, x1 - 36)
                tri = [(ax_b - 15, y0 + 1), (ax_b + 15, y0 + 1), (px, py + 9)]
            elif px < x0 - 8:
                ay_b = clamp(py, y0 + 28, y1 - 28)
                tri = [(x0 + 1, ay_b - 13), (x0 + 1, ay_b + 13), (px + 9, py)]
            elif px > x1 + 8:
                ay_b = clamp(py, y0 + 28, y1 - 28)
                tri = [(x1 - 1, ay_b - 13), (x1 - 1, ay_b + 13), (px - 9, py)]
        if tri is not None:
            rd.polygon(tri, fill=(210, 224, 242, int(112 * pop)), outline=(255, 255, 255, int(175 * pop)))

        rd.rounded_rectangle((x0, y0, x1 - 1, y1 - 1), radius=26, outline=(255, 255, 255, int(212 * pop)), width=2)
        cur_y = y0 + 16
        if title:
            tw_ti = rd.textlength(title, font=f_title)
            if hdr_flag_imgs:
                hdr_h = max(fh_hdr, f_title.size)
                hdr_cy = cur_y + hdr_h * 0.5 + 1.0
                tot_hdr_w = hdr_flags_w + text_gap_hdr + tw_ti
                hx_cur = cx - tot_hdr_w * 0.5
                for f_im in hdr_flag_imgs:
                    _paste_flag_badge(rim_lay, f_im, round(hx_cur), round(hdr_cy - fh_hdr * 0.5), pad=fpad_hdr, opacity=pop)
                    hx_cur += fw_hdr + flag_gap_hdr
                tx_t = hx_cur - flag_gap_hdr + text_gap_hdr
                ty_b = round(hdr_cy + f_title.size * 0.36)
                rd.text((tx_t, ty_b + 2), title, font=f_title, fill=(0, 0, 0, int(172 * pop)), anchor="ls")
                rd.text((tx_t, ty_b), title, font=f_title, fill=(255, 255, 255, int(252 * pop)), anchor="ls")
                div_y = round(cur_y + hdr_h + 13)
            else:
                ty_b = cur_y + 2 + round(f_title.size * 0.80)
                rd.text((cx - tw_ti / 2.0, ty_b + 2), title, font=f_title, fill=(0, 0, 0, int(165 * pop)), anchor="ls")
                rd.text((cx - tw_ti / 2.0, ty_b), title, font=f_title, fill=(255, 255, 255, int(252 * pop)), anchor="ls")
                div_y = ty_b + 13
            rd.line((x0 + 26, div_y, x1 - 26, div_y), fill=(*accent, int(235 * pop)), width=3)
            cur_y = div_y + 12

        for idx_b, ln in enumerate(body_lines):
            tw_l = rd.textlength(ln, font=f_body)
            ly_b = cur_y + round(b_sz * 0.86)
            row_cy = ly_b - round(b_sz * 0.36)
            lf_im = line_flag_imgs[idx_b] if idx_b < len(line_flag_imgs) else None
            if lf_im is not None:
                row_w = fw_ln + text_gap_ln + tw_l
                rx0 = cx - row_w * 0.5
                _paste_flag_badge(rim_lay, lf_im, round(rx0), round(row_cy - fh_ln * 0.5), pad=fpad_ln, opacity=pop)
                tx_l = rx0 + fw_ln + text_gap_ln
                rd.text((tx_l, ly_b + 3), ln, font=f_body, fill=(0, 0, 0, int(185 * pop)), anchor="ls")
                rd.text((tx_l, ly_b), ln, font=f_body, fill=(255, 255, 255, int(255 * pop)), anchor="ls")
            elif not title and idx_b == 0 and hdr_flag_imgs:
                row_w = hdr_flags_w + text_gap_hdr + tw_l
                rx0 = cx - row_w * 0.5
                hx_cur = rx0
                for f_im in hdr_flag_imgs:
                    _paste_flag_badge(rim_lay, f_im, round(hx_cur), round(row_cy - fh_hdr * 0.5), pad=fpad_hdr, opacity=pop)
                    hx_cur += fw_hdr + flag_gap_hdr
                tx_l = hx_cur - flag_gap_hdr + text_gap_hdr
                rd.text((tx_l, ly_b + 3), ln, font=f_body, fill=(0, 0, 0, int(185 * pop)), anchor="ls")
                rd.text((tx_l, ly_b), ln, font=f_body, fill=(255, 255, 255, int(255 * pop)), anchor="ls")
            else:
                rd.text((cx - tw_l / 2.0, ly_b + 3), ln, font=f_body, fill=(0, 0, 0, int(182 * pop)), anchor="ls")
                rd.text((cx - tw_l / 2.0, ly_b), ln, font=f_body, fill=(255, 255, 255, int(255 * pop)), anchor="ls")
            cur_y += line_step
        out = Image.alpha_composite(out, rim_lay)
    return out


def draw_map_badge(frame: Image.Image, xy, text: str, border_rgb, size=40, alpha_mul=1.0,
                   placed_boxes: list | None = None, min_cy: int = 386, max_cy: int = 1188):
    text = _clean_cjk_label(text)
    if alpha_mul <= 0.02 or not text:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    f = font_bold(size)
    while size > 24 and d.textlength(text, font=f) > 684:
        size -= 2
        f = font_bold(size)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 22, 12
    half_w, half_h = tw / 2 + pad_x, th / 2 + pad_y
    orig_x, orig_y = float(xy[0]), float(xy[1])
    cx = max(CHIRI_SAFE_LEFT + half_w + 4, min(CHIRI_SAFE_RIGHT - half_w - 4, orig_x))
    cy = max(min_cy + half_h, min(max_cy - half_h, orig_y))

    if placed_boxes is not None:
        margin = 14
        for _ in range(8):
            conflict = next(
                (pb for pb in placed_boxes
                 if cx - half_w - margin < pb[2] and cx + half_w + margin > pb[0]
                 and cy - half_h - margin < pb[3] and cy + half_h + margin > pb[1]),
                None,
            )
            if conflict is None:
                break
            p_mid_y = (conflict[1] + conflict[3]) / 2.0
            down_y = conflict[3] + margin + half_h
            up_y = conflict[1] - margin - half_h
            if cy >= p_mid_y and down_y <= max_cy - half_h:
                cy = down_y
            elif up_y >= min_cy + half_h:
                cy = up_y
            elif down_y <= max_cy - half_h:
                cy = down_y
            else:
                break

    x0, y0 = cx - half_w, cy - half_h
    x1, y1 = cx + half_w, cy + half_h
    if placed_boxes is not None:
        placed_boxes.append((x0, y0, x1, y1))
    if math.hypot(cx - orig_x, cy - orig_y) > 28.0 and 120 <= orig_x <= 960 and 360 <= orig_y <= 1260:
        d.line((cx, cy, orig_x, orig_y), fill=(0, 0, 0, int(195 * alpha_mul)), width=7)
        d.line((cx, cy, orig_x, orig_y), fill=(255, 255, 255, int(245 * alpha_mul)), width=3)
        d.ellipse((orig_x - 7, orig_y - 7, orig_x + 7, orig_y + 7),
                  fill=(*border_rgb, int(255 * alpha_mul)), outline=(255, 255, 255, int(250 * alpha_mul)), width=2)
    d.rounded_rectangle((x0 + 3, y0 + 5, x1 + 3, y1 + 5), radius=16, fill=(0, 0, 0, int(160 * alpha_mul)))
    d.rounded_rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), radius=18, fill=(255, 255, 255, int(246 * alpha_mul)))
    d.rounded_rectangle((x0, y0, x1, y1), radius=16,
                        fill=(12, 20, 36, int(238 * alpha_mul)),
                        outline=(*border_rgb, int(255 * alpha_mul)), width=4)
    tw_exact = d.textlength(text, font=f)
    tx0 = cx - tw_exact / 2.0
    ty_base = cy + round(size * 0.35)
    d.text((tx0, ty_base), text, font=f, fill=(255, 255, 255, int(255 * alpha_mul)), anchor="ls",
           stroke_width=3, stroke_fill=(0, 0, 0, int(230 * alpha_mul)))
    return Image.alpha_composite(frame, layer)


def draw_map_marks(frame: Image.Image, marks: list, to_screen, t_sec: float,
                   placed_boxes: list | None = None) -> Image.Image:
    """Draw bold viral map symbols (`❌` roadblocks, bouncing `？` / `！`) directly at geographic coordinates."""
    if not marks:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for idx, mk in enumerate(marks):
        xy = to_screen(*mk["at"]) if "at" in mk else tuple(mk.get("xy", (540, 860)))
        cx, cy = xy[0], xy[1]
        kind = mk.get("kind", "x")
        sz = float(mk.get("size", 42))
        pulse = 1.0 + 0.08 * math.sin(t_sec * 6.0 + idx * 1.3)
        r = sz * pulse
        if placed_boxes is not None:
            placed_boxes.append((cx - sz - 14, cy - sz - 14, cx + sz + 14, cy + sz + 14))
        if kind == "x":
            for w_line, col in ((18, (0, 0, 0, 215)), (14, (255, 255, 255, 250)), (9, (245, 34, 28, 255))):
                d.line((cx - r, cy - r, cx + r, cy + r), fill=col, width=w_line)
                d.line((cx - r, cy + r, cx + r, cy - r), fill=col, width=w_line)
        else:
            txt = mk.get("text") or ("？" if kind == "question" else "！")
            col = hex_rgb(mk.get("color", "#ffe600" if kind == "question" else "#ff2e1f"))
            f_sz = max(28, round(r * 1.7))
            f = font_bold(f_sz)
            dy = math.sin(t_sec * 5.5 + idx) * 6.0
            tw = d.textlength(txt, font=f)
            tx0 = cx - tw / 2.0
            ty_base = cy + dy + round(f_sz * 0.36)
            d.text((tx0, ty_base + 4), txt, font=f, fill=(0, 0, 0, 210), anchor="ls",
                   stroke_width=11, stroke_fill=(0, 0, 0, 210))
            d.text((tx0, ty_base), txt, font=f, fill=(*col, 255), anchor="ls",
                   stroke_width=5, stroke_fill=(255, 255, 255, 250))
    return Image.alpha_composite(frame, layer)


def draw_impact_overlay(frame: Image.Image, impact: dict, to_screen, t_sec: float,
                        placed_boxes: list | None = None) -> Image.Image:
    """Draw 0.0s viral focal overlays: giant pulsing red danger zone (`1分`), circular counter (`7つの県`), or alert."""
    if not impact or not isinstance(impact, dict):
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    kind = impact.get("kind", "danger_circle")
    big = _clean_cjk_label(impact.get("big", ""))
    sub = _clean_cjk_label(impact.get("sub", ""))

    if kind == "danger_circle":
        raw_cx, raw_cy = to_screen(*impact["at"]) if "at" in impact else tuple(impact.get("xy", (540, 860)))
        base_r = float(impact.get("radius", 118))
        if len(big) >= 5 and "radius" not in impact:
            base_r = min(146.0, base_r + (len(big) - 4) * 9.0)
        b_sz = int(impact.get("size", 76))
        fb = font_bold(b_sz)
        if big:
            max_big_w = base_r * 1.84
            while b_sz > 34 and d.textlength(big, font=fb) > max_big_w:
                b_sz -= 2
                fb = font_bold(b_sz)
        tw_big = d.textlength(big, font=fb) if big else 0.0
        half_x = max(base_r * 1.45 + 6.0, tw_big / 2.0 + 8.0)
        # Clamp circle, pulse ripples & text inside (172..908, 445..1060) so it NEVER collides with top masthead, right icons, or bottom subtitles
        cx = max(CHIRI_SAFE_LEFT + half_x, min(CHIRI_SAFE_RIGHT - half_x, raw_cx))
        cy = max(445.0 + base_r, min(1060.0 - base_r, raw_cy))
        if placed_boxes is not None:
            placed_boxes.append((cx - base_r - 20, cy - base_r - 16, cx + base_r + 20, cy + base_r + 16))
        col = hex_rgb(impact.get("color", "#ff261b"))
        dist = math.hypot(raw_cx - cx, raw_cy - cy)
        if dist > 26.0 and 0 <= raw_cx <= CHIRI_SAFE_RIGHT and 0 <= raw_cy <= 1220:
            ux, uy = (raw_cx - cx) / dist, (raw_cy - cy) / dist
            sx, sy = cx + ux * base_r, cy + uy * base_r
            d.line((sx, sy, raw_cx, raw_cy), fill=(0, 0, 0, 210), width=9)
            d.line((sx, sy, raw_cx, raw_cy), fill=(255, 238, 85, 248), width=5)
            d.ellipse((raw_cx - 11, raw_cy - 11, raw_cx + 11, raw_cy + 11), fill=(*col, 252), outline=(255, 255, 255, 250), width=3)
        for off in (0.0, 0.5):
            ph = (t_sec * 0.95 + off) % 1.0
            rr = base_r * (0.92 + 0.52 * ph)
            al = int(225 * (1.0 - ph) ** 1.35)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(*col, al), width=6)
        pulse_r = base_r * (1.0 + 0.035 * math.sin(t_sec * 5.5))
        d.ellipse((cx - pulse_r, cy - pulse_r, cx + pulse_r, cy + pulse_r),
                  fill=(*col, 136), outline=(255, 255, 255, 235), width=5)
        if big:
            ty = (cy - 20 if sub else cy + 2) + round(b_sz * 0.35)
            d.text((cx - tw_big / 2.0, ty), big, font=fb, fill=(255, 255, 255, 255), anchor="ls",
                   stroke_width=max(6, round(b_sz * 0.11)), stroke_fill=(150, 12, 10, 250))
        if sub:
            fs = font_bold(30)
            while fs.size > 22 and d.textlength(sub, font=fs) > base_r * 1.76:
                fs = font_bold(fs.size - 2)
            tws = d.textlength(sub, font=fs)
            d.text((cx - tws / 2.0, cy + 56), sub, font=fs, fill=(255, 238, 85, 255), anchor="ls",
                   stroke_width=5, stroke_fill=(0, 0, 0, 240))

    elif kind == "counter_circle":
        raw_cx, raw_cy = tuple(impact.get("xy", (284, 1042)))
        r = float(impact.get("radius", 104))
        cx = max(CHIRI_SAFE_LEFT + r + 6.0, min(CHIRI_SAFE_RIGHT - r - 6.0, float(raw_cx)))
        cy = max(445.0 + r, min(1152.0 - r, float(raw_cy)))
        if placed_boxes is not None:
            placed_boxes.append((cx - r - 12, cy - r - 12, cx + r + 12, cy + r + 12))
        bg_col = hex_rgb(impact.get("color", "#0b2e59"))
        d.ellipse((cx - r + 4, cy - r + 6, cx + r + 4, cy + r + 6), fill=(0, 0, 0, 170))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*bg_col, 242), outline=(255, 255, 255, 250), width=7)
        if big:
            b_sz = int(impact.get("size", 92))
            fb = font_bold(b_sz)
            while b_sz > 34 and d.textlength(big, font=fb) > r * 1.82:
                b_sz -= 2
                fb = font_bold(b_sz)
            tw = d.textlength(big, font=fb)
            ty = (cy - 18 if sub else cy + 4) + round(b_sz * 0.35)
            d.text((cx - tw / 2.0, ty), big, font=fb, fill=(255, 234, 45, 255), anchor="ls",
                   stroke_width=6, stroke_fill=(0, 0, 0, 235))
        if sub:
            fs = font_bold(32)
            while fs.size > 22 and d.textlength(sub, font=fs) > r * 1.76:
                fs = font_bold(fs.size - 2)
            tws = d.textlength(sub, font=fs)
            d.text((cx - tws / 2.0, cy + 56), sub, font=fs, fill=(255, 255, 255, 255), anchor="ls",
                   stroke_width=4, stroke_fill=(0, 0, 0, 220))

    elif kind == "alert_banner" and big:
        cx, cy = tuple(impact.get("xy", (CHIRI_SAFE_CX, 412)))
        fb = font_bold(38)
        while fb.size > 24 and d.textlength(big, font=fb) > 668:
            fb = font_bold(fb.size - 2)
        tw = d.textlength(big, font=fb)
        hw = tw / 2 + 28
        hh = 34
        cx = max(CHIRI_SAFE_LEFT + hw + 4, min(CHIRI_SAFE_RIGHT - hw - 4, cx))
        cy = max(396, cy)
        if placed_boxes is not None:
            placed_boxes.append((cx - hw - 10, cy - hh - 10, cx + hw + 10, cy + hh + 10))
        d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), radius=18,
                            fill=(220, 24, 20, 242), outline=(255, 235, 59, 250), width=5)
        d.text((cx - tw / 2.0, cy + 13), big, font=fb, fill=(255, 255, 255, 255), anchor="ls",
               stroke_width=4, stroke_fill=(0, 0, 0, 230))

    return Image.alpha_composite(frame, layer)


def draw_cross_section_card(frame: Image.Image, spec: dict, progress: float = 1.0) -> Image.Image:
    """3D-style Seabed / Terrain Cross-Section Card (`断面図`, centered `cx = 540`, `x = 168..912 < 920`; supports `mode="hero"` `y = 448..1156` with Tokyo Tower `333m` scale silhouette, `banks`, `fault`, and `tunnel`)."""
    if not isinstance(spec, dict) or not isinstance(spec.get("points"), list) or len(spec["points"]) < 2:
        return frame
    pts_raw = [(float(p[0]), float(p[1])) for p in spec["points"] if isinstance(p, (list, tuple)) and len(p) >= 2]
    if len(pts_raw) < 2:
        return frame
    hero = str(spec.get("mode") or "").strip().lower() == "hero"
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    if hero:
        d.rectangle((0, 0, W, H), fill=(3, 9, 20, 118))
    x0, y0, x1, y1 = (168, 448, 912, 1156) if hero else (174, 456, 906, 824)
    d.rounded_rectangle((x0 + 4, y0 + 6, x1 + 4, y1 + 6), radius=24, fill=(0, 0, 0, 185))
    d.rounded_rectangle((x0, y0, x1, y1), radius=24, fill=(7, 17, 34, 244 if hero else 236), outline=(56, 189, 248, 240), width=4 if hero else 3)
    title = _clean_cjk_label(spec.get("title") or "地形・水深断面図") or "地形・水深断面図"
    ft = font_bold(34 if hero else 28)
    while ft.size > 22 and d.textlength(title, font=ft) > (x1 - x0 - 44):
        ft = font_bold(ft.size - 2)
    d.text((x0 + 26, y0 + (46 if hero else 38)), title, font=ft, fill=(255, 232, 46, 255), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 230))

    gx0, gy0, gx1, gy1 = x0 + 36, y0 + (112 if hero else 78), x1 - 36, y1 - (42 if hero else 34)
    xs = [p[0] for p in pts_raw]
    ys = [p[1] for p in pts_raw]
    marker = spec.get("marker") if isinstance(spec.get("marker"), dict) else None
    if marker and isinstance(marker.get("depth"), (int, float)):
        ys.append(float(marker["depth"]))
    ref_pier = spec.get("ref_pier") if isinstance(spec.get("ref_pier"), dict) else None
    if ref_pier and isinstance(ref_pier.get("depth"), (int, float)):
        ys.append(float(ref_pier["depth"]))
    tunnel = spec.get("tunnel") if isinstance(spec.get("tunnel"), dict) else None
    if tunnel and isinstance(tunnel.get("depth"), (int, float)):
        ys.append(float(tunnel["depth"]) - (38.0 if hero else 22.0))
    min_x, max_x = min(xs), max(max(xs), min(xs) + 1e-3)
    min_y, max_y = min(min(ys), -10.0), max(max(ys), 35.0 if hero else 10.0)
    span_y = max(1.0, max_y - min_y)

    def map_pt(xv: float, yv: float) -> tuple[float, float]:
        px = gx0 + (xv - min_x) / (max_x - min_x) * (gx1 - gx0)
        py = gy1 - (yv - min_y) / span_y * (gy1 - gy0)
        return (px, py)

    zero_y = map_pt(min_x, 0.0)[1]
    d.rectangle((gx0, zero_y, gx1, gy1), fill=(12, 72, 142, 152 if hero else 128))
    d.line((gx0, zero_y, gx1, zero_y), fill=(125, 211, 252, 235), width=3 if hero else 2)

    s_pts = [map_pt(px, py) for px, py in pts_raw]
    poly = [(s_pts[0][0], zero_y), *s_pts, (s_pts[-1][0], zero_y)]
    d.polygon(poly, fill=(8, 48, 102, 185 if hero else 165))
    land_poly = [(gx0, gy1), *s_pts, (gx1, gy1)]
    d.polygon(land_poly, fill=(44, 62, 82, 244))
    d.line(s_pts, fill=(125, 211, 252, 120), width=3)

    banks = spec.get("banks")
    if isinstance(banks, (list, tuple)) and len(banks) >= 2:
        fb_bank = font_bold(28 if hero else 21)
        b0_txt = _clean_cjk_label(banks[0])
        b1_txt = _clean_cjk_label(banks[1])
        b0_y = max(y0 + 86, min(zero_y, s_pts[0][1]) - 10)
        b1_y = max(y0 + 86, min(zero_y, s_pts[-1][1]) - 10)
        if b0_txt:
            d.text((gx0 + 4, b0_y), b0_txt, font=fb_bank, fill=(255, 255, 255, 252),
                   anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 235))
        if b1_txt:
            rw_b = d.textlength(b1_txt, font=fb_bank)
            d.text((gx1 - 4 - rw_b, b1_y), b1_txt, font=fb_bank, fill=(255, 255, 255, 252),
                   anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 235))

    prog = clamp(progress, 0.35, 1.0)
    drawn = [s_pts[0]]
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(s_pts, s_pts[1:])]
    rem = sum(segs) * prog
    for (a, b), sl in zip(zip(s_pts, s_pts[1:]), segs):
        if rem >= sl:
            drawn.append(b)
            rem -= sl
        else:
            r_u = rem / max(1e-5, sl)
            drawn.append((a[0] + (b[0] - a[0]) * r_u, a[1] + (b[1] - a[1]) * r_u))
            break
    if len(drawn) >= 2:
        d.line(drawn, fill=(255, 214, 46, 255), width=6 if hero else 5)

    pier_box = None
    if ref_pier and isinstance(ref_pier.get("depth"), (int, float)):
        p_dep = float(ref_pier["depth"])
        px_p = gx0 + (gx1 - gx0) * float(ref_pier.get("x_frac", 0.22))
        _, py_p = map_pt(min_x, p_dep)
        d.rectangle((px_p - 12, zero_y - 18, px_p + 12, py_p), fill=(235, 242, 250, 242), outline=(15, 23, 42, 240), width=2)
        fp_l = font_bold(26 if hero else 20)
        p_lbl = _clean_cjk_label(ref_pier.get("label") or f"橋脚 {int(p_dep)}m")
        pw_l = d.textlength(p_lbl, font=fp_l)
        px_lbl = clamp(px_p - 12, gx0 + 8, gx1 - pw_l - 10)
        py_lbl = min(gy1 - 16, py_p + 32)
        d.text((px_lbl, py_lbl), p_lbl,
               font=fp_l, fill=(224, 242, 254, 255), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 240))
        pier_box = (px_lbl - 6, py_lbl - 30, px_lbl + pw_l + 10, py_lbl + 8)

    tower = str(spec.get("landmark_tower") or "").strip().lower()
    if tower in ("tokyo_tower", "skytree"):
        t_h = 333.0 if tower == "tokyo_tower" else 634.0
        deepest_x, deepest_y = min(pts_raw, key=lambda p: p[1])
        bx_t, by_base = map_pt(deepest_x, deepest_y)
        _, by_top = map_pt(deepest_x, deepest_y + t_h)
        th_px = max(28.0, by_base - by_top)
        bw_t = max(16.0, th_px * 0.28)
        # Red-and-white Tokyo Tower silhouette inside the seabed trench!
        t_col = (245, 52, 38, 248) if tower == "tokyo_tower" else (180, 228, 255, 245)
        t_poly = [
            (bx_t - bw_t, by_base),
            (bx_t - bw_t * 0.28, by_base - th_px * 0.55),
            (bx_t - 3.0, by_top),
            (bx_t + 3.0, by_top),
            (bx_t + bw_t * 0.28, by_base - th_px * 0.55),
            (bx_t + bw_t, by_base),
        ]
        d.polygon(t_poly, fill=t_col, outline=(255, 255, 255, 245), width=2)
        for band_f in (0.32, 0.62, 0.82):
            yb = by_base - th_px * band_f
            hw_b = bw_t * (1.0 - band_f * 0.78)
            d.line((bx_t - hw_b, yb, bx_t + hw_b, yb), fill=(255, 255, 255, 250), width=4)
        ft_lbl = font_bold(29 if hero else 21)
        t_name = "東京タワー 333m" if tower == "tokyo_tower" else "スカイツリー 634m"
        tw_n = d.textlength(t_name, font=ft_lbl)
        tx_n = clamp(bx_t - tw_n / 2.0, gx0 + 10, gx1 - tw_n - 10)
        head_water = round(-deepest_y - t_h)
        has_head_water = bool(hero and head_water >= 30 and by_top > zero_y + 42)
        if has_head_water:
            # Place tower label cleanly across the red tower mid-lower body so the water-gap above by_top is 100% clear
            ty_n = min(by_base - 22.0, by_top + max(48.0, th_px * 0.58))
        else:
            ty_n = max(zero_y + 32, by_top - 8)
        if pier_box and tx_n < pier_box[2] and tx_n + tw_n > pier_box[0] and abs(ty_n - pier_box[3]) < 32:
            tx_n = clamp(pier_box[2] + 14, gx0 + 10, gx1 - tw_n - 10)
        d.text((tx_n, ty_n),
               t_name, font=ft_lbl, fill=(255, 255, 255, 255), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 240))
        if has_head_water:
            hw_txt = f"頭上にまだ海{head_water}m！"
            f_hw = font_bold(27)
            tw_hw = d.textlength(hw_txt, font=f_hw)
            hx_n = clamp(bx_t - tw_hw / 2.0, gx0 + 10, gx1 - tw_hw - 10)
            hy_n = clamp((zero_y + by_top) * 0.5 + 10.0, zero_y + 34.0, by_top - 12.0)
            if pier_box and hx_n < pier_box[2] and hx_n + tw_hw > pier_box[0] and hy_n - 28 < pier_box[3] and hy_n + 6 > pier_box[1]:
                hx_n = clamp(pier_box[2] + 14, gx0 + 10, gx1 - tw_hw - 10)
            if hy_n - 32.0 > zero_y + 6.0:
                d.line((bx_t, zero_y + 4.0, bx_t, hy_n - 32.0), fill=(255, 232, 56, 235), width=3)
            if by_top - 6.0 > hy_n + 8.0:
                d.line((bx_t, hy_n + 8.0, bx_t, by_top - 6.0), fill=(255, 232, 56, 235), width=3)
            d.text((hx_n, hy_n),
                   hw_txt, font=f_hw, fill=(255, 235, 59, 255), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 240))

    fault_y = None
    fault = spec.get("fault") if isinstance(spec.get("fault"), dict) else None
    if fault:
        fx_f = gx0 + (gx1 - gx0) * float(fault.get("x_frac", 0.56))
        fault_bot = gy1 - (76 if tunnel else 18)
        zig = [(fx_f + ((-1) ** k) * 10, zero_y + 20 + k * (max(42.0, fault_bot - zero_y - 24) / 7.0)) for k in range(8)]
        d.line(zig, fill=(255, 38, 38, 250), width=6)
        ff_l = font_bold(29 if hero else 21)
        fl_txt = _clean_cjk_label(fault.get("label") or "活断層・中央構造線") or "活断層・中央構造線"
        fault_y = (fault_bot - 18) if tunnel else (gy1 - 46)
        d.text((clamp(fx_f + 16, gx0 + 12, gx1 - d.textlength(fl_txt, font=ff_l) - 10), fault_y),
               fl_txt, font=ff_l, fill=(255, 118, 118, 255), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 240))

    if tunnel and isinstance(tunnel.get("depth"), (int, float)):
        _, ty_t = map_pt(min_x, float(tunnel["depth"]))
        ty_t = clamp(ty_t, zero_y + 44, gy1 - 14)
        for seg_x in range(int(gx0 + 16), int(gx1 - 24), 28):
            d.line((seg_x, ty_t, min(gx1 - 12, seg_x + 16), ty_t), fill=(56, 228, 255, 248), width=6)
        ftu = font_bold(29 if hero else 21)
        tu_lbl = _clean_cjk_label(tunnel.get("label") or f"海底下 {abs(int(tunnel['depth']))}m")
        tu_y = max(zero_y + 34, ty_t - 12)
        if fault_y is not None and abs(tu_y - fault_y) < 32:
            tu_y = min(gy1 - 8, ty_t + 30) if ty_t + 32 <= gy1 else max(zero_y + 34, fault_y - 34)
        d.text((gx0 + 14, tu_y), tu_lbl, font=ftu, fill=(125, 242, 255, 255),
               anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, 240))

    if marker and isinstance(marker.get("depth"), (int, float)):
        my = clamp(map_pt(min_x, float(marker["depth"]))[1], zero_y + 24, gy1)
        d.line((gx0, my, gx1, my), fill=(255, 68, 68, 235), width=4 if hero else 3)
        mlbl = _clean_cjk_label(marker.get("label") or f"{marker['depth']}m")
        fm = font_bold(34 if hero else 23)
        d.text((gx0 + 14, max(gy0 + 26, my - 10)), mlbl, font=fm, fill=(255, 152, 138, 255), anchor="ls",
               stroke_width=4 if hero else 3, stroke_fill=(0, 0, 0, 240))
    elif not (tower or fault or tunnel or ref_pier):
        # Cinema v5.1: prevent bare unlabeled grey triangles when only `points` are supplied — auto-annotate peak/trough & sea level
        f_auto = font_bold(24 if hero else 21)
        sea_lbl = "海面 0m"
        if gy0 + 28 < zero_y < gy1 - 18:
            d.text((gx0 + 8, zero_y - 6), sea_lbl, font=f_auto, fill=(186, 230, 253, 245), anchor="ls",
                   stroke_width=3, stroke_fill=(0, 0, 0, 230))
        peak_pt = max(pts_raw, key=lambda p: p[1])
        low_pt = min(pts_raw, key=lambda p: p[1])
        if peak_pt[1] >= 100.0:
            pkx, pky = map_pt(peak_pt[0], peak_pt[1])
            pk_lbl = f"最高標高 {int(round(peak_pt[1])):,}m"
            pw_pk = d.textlength(pk_lbl, font=f_auto)
            d.ellipse((pkx - 7, pky - 7, pkx + 7, pky + 7), fill=(255, 232, 46, 255), outline=(0, 0, 0, 240), width=2)
            d.text((clamp(pkx - pw_pk * 0.5, gx0 + 10, gx1 - pw_pk - 10), max(gy0 + 26, pky - 12)),
                   pk_lbl, font=f_auto, fill=(255, 235, 59, 255), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0, 235))
        elif low_pt[1] <= -20.0:
            lwx, lwy = map_pt(low_pt[0], low_pt[1])
            lw_lbl = f"最深 {int(round(low_pt[1])):,}m"
            pw_lw = d.textlength(lw_lbl, font=f_auto)
            d.ellipse((lwx - 7, lwy - 7, lwx + 7, lwy + 7), fill=(255, 92, 92, 255), outline=(0, 0, 0, 240), width=2)
            d.text((clamp(lwx - pw_lw * 0.5, gx0 + 10, gx1 - pw_lw - 10), min(gy1 - 12, lwy - 10)),
                   lw_lbl, font=f_auto, fill=(255, 165, 150, 255), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0, 235))
    return Image.alpha_composite(frame, layer)


def draw_pulsing_ring(frame: Image.Image, xy, t_sec: float, color_rgb=(255, 230, 0)):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for offset in (0.0, 0.5):
        phase = (t_sec * 1.25 + offset) % 1.0
        r = 22 + phase * 76
        alpha = int(250 * (1.0 - phase) ** 1.25)
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), outline=(*color_rgb, alpha), width=6)
    d.ellipse((xy[0] - 11, xy[1] - 11, xy[0] + 11, xy[1] + 11), fill=(*color_rgb, 250), outline=(255, 255, 255, 255), width=3)
    return Image.alpha_composite(frame, layer)


def draw_dashed_curve(frame: Image.Image, p0, p1, progress: float, color_rgb=(255, 230, 59), bend=-95.0):
    if progress <= 0.02:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    mx, my = (p0[0] + p1[0]) / 2.0, (p0[1] + p1[1]) / 2.0
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy) or 1.0
    cx, cy = mx - dy / length * bend, my + dx / length * bend

    steps = 48
    pts = []
    max_i = max(2, int(steps * min(1.0, progress)))
    for i in range(max_i + 1):
        u = i / steps
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * cx + u ** 2 * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * cy + u ** 2 * p1[1]
        pts.append((x, y))

    for i in range(0, len(pts) - 1, 2):
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(0, 0, 0, 215), width=13)
        d.line([pts[i], pts[min(i + 1, len(pts) - 1)]], fill=(*color_rgb, 255), width=7)

    if len(pts) >= 2:
        tx, ty = pts[-1]
        px, py = pts[-2]
        ang = math.atan2(ty - py, tx - px)
        ah = 26
        a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
        a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
        d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 230))
    return Image.alpha_composite(frame, layer)


def draw_polyline_route(frame: Image.Image, screen_pts: list, progress: float, color_rgb=(56, 189, 248), width=9):
    if progress <= 0.02 or len(screen_pts) < 2:
        return frame
    segs = []
    total_len = 0.0
    for a, b in zip(screen_pts, screen_pts[1:]):
        seg_l = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, seg_l))
        total_len += seg_l
    if total_len <= 1.0:
        return frame
    target = total_len * clamp(progress)
    pts = [screen_pts[0]]
    acc = 0.0
    for a, b, seg_l in segs:
        if acc + seg_l <= target:
            pts.append(b)
            acc += seg_l
        else:
            rem = (target - acc) / max(1e-6, seg_l)
            pts.append((a[0] + (b[0] - a[0]) * rem, a[1] + (b[1] - a[1]) * rem))
            break
    if len(pts) < 2:
        return frame
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    d.line(pts, fill=(0, 0, 0, 205), width=width + 6, joint="curve")
    d.line(pts, fill=(*color_rgb, 252), width=width, joint="curve")
    tx, ty = pts[-1]
    px, py = pts[-2]
    ang = math.atan2(ty - py, tx - px)
    ah = 22
    a1 = (tx - ah * math.cos(ang - 0.55), ty - ah * math.sin(ang - 0.55))
    a2 = (tx - ah * math.cos(ang + 0.55), ty - ah * math.sin(ang + 0.55))
    d.polygon([(tx, ty), a1, a2], fill=(*color_rgb, 255), outline=(0, 0, 0, 225))
    return Image.alpha_composite(frame, layer)


def _protected_breaks(text: str) -> set[int]:
    """Character indices inside `text` where a line break is forbidden (numbers+units, short quotes)."""
    locked = set()
    for m in TOKEN_SPAN_RE.finditer(text):
        for k in range(m.start() + 1, m.end()):
            locked.add(k)
    return locked


def _best_kinsoku_split(text: str, target: int, lo: int, hi: int, locked: set[int]) -> int:
    """Find a natural Japanese break point near `target` within `[lo, hi]` honoring full `禁則処理` (`kinsoku`)."""
    if lo > hi:
        return max(1, min(len(text) - 1, target))
    strong = "、。」』）】！？〜…"
    particles = "はがをにでとのもへや"
    max_off = max(1, min(9, hi - lo + 1))

    def legal(idx: int) -> bool:
        if not (lo <= idx <= hi) or idx in locked:
            return False
        if text[idx] in NO_HEAD_CHARS or text[idx - 1] in NO_TAIL_CHARS:
            return False
        if text[idx - 1:idx + 1] in COMPOUND_PAIRS:
            return False
        # Never strand a Japanese particle at the start of the next row right after a closing bracket (e.g. 「1分」で)
        if text[idx - 1] in "」』）】" and text[idx] in "はがをにでとのもへやしか":
            return False
        return True

    for group in (strong, particles):
        for off in range(max_off):
            for cand in (target + off, target - off):
                if legal(cand) and text[cand - 1] in group:
                    return cand

    for off in range(max_off + 4):
        for cand in (target + off, target - off):
            if legal(cand):
                return cand

    best = max(lo, min(hi, target))
    while best < len(text) - 1 and (text[best] in NO_HEAD_CHARS or text[best - 1] in NO_TAIL_CHARS):
        best += 1
    return best


def _wrap_caption(text: str) -> list[str]:
    """Wrap spoken sentence into 1–3 balanced, lexical- & `kinsoku`-compliant Japanese subtitle rows (<= 14 chars/row)."""
    from .jp_wrap import split_balanced_rows
    raw_lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    if not raw_lines:
        return []
    flat = "".join(raw_lines)
    if len(flat) <= 14:
        return [flat]
    max_r = 2 if len(flat) <= 28 else 3
    return split_balanced_rows(
        flat,
        max_rows=max_r,
        max_chars_one=14,
        target_max_chars=14,
        strip_comma_at_break=False,
    )[:3]


def _headline_char_colors(row: str, row_idx: int, keywords: tuple) -> list[tuple[int, int, int]]:
    """Assign high-impact Japanese TV-variety colors (Vermilion Red on numbers/brackets, Electric Yellow on punch row)."""
    base = (255, 255, 255) if row_idx == 0 else (255, 230, 28)
    red = (255, 44, 30)
    yellow = (255, 232, 24)
    cols = [base] * len(row)

    for kw in keywords:
        if not kw or len(kw) < 2:
            continue
        pos = 0
        while True:
            idx = row.find(kw, pos)
            if idx == -1:
                break
            c_use = yellow if row_idx == 0 else red
            for k in range(idx, idx + len(kw)):
                cols[k] = c_use
            pos = idx + len(kw)

    for m in re.finditer(r"(\d[\d,.]*(?:兆|億|万)?\d*(?:都道府県|道府県|都府県|道県|市町村|平方キロ|メートル|ヘルツ|時間|ミリ|キロ|気圧|km²|km|m|%|％|Hz|倍|県|国|人|年|つ|本|円|度|℃|割|選|位|隻|藩)?|「[^」]+」)", row):
        for k in range(m.start(), m.end()):
            cols[k] = red
    return cols


@lru_cache(maxsize=8)
def _top_header_layer(kicker: str, masthead: str, keywords: tuple = ()) -> Image.Image:
    """Giant 2-row ultra-bold Japanese TV-variety headline positioned below TikTok's `y = 180` top tabs."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(440):
        if y < 190:
            a = 208
        else:
            a = int(208 * (1.0 - (y - 190) / 250.0) ** 1.38)
        d.line((0, y, W, y), fill=(4, 10, 22, a))

    rows = [r.strip() for r in (masthead or "").splitlines() if r.strip()]
    if not rows:
        return layer
    if len(rows) == 1 and len(rows[0]) > 12:
        from .jp_wrap import split_balanced_rows
        rows = split_balanced_rows(rows[0], max_rows=2, max_chars_one=12, target_max_chars=16)
    rows = rows[:2]

    for idx, row in enumerate(rows):
        size = 62 if idx == 0 else 60
        while size > 36 and d.textlength(row, font=font_bold(size)) > 708:
            size -= 2
        f = font_bold(size)
        y_center = 236 if len(rows) == 2 and idx == 0 else (308 if len(rows) == 2 else 258)
        y_base = y_center + round(size * 0.36)
        char_cols = _headline_char_colors(row, idx, keywords)
        row_w = d.textlength(row, font=f)
        x0 = max(float(CHIRI_SAFE_LEFT + 6), min(CHIRI_SAFE_RIGHT - 6 - row_w, CHIRI_SAFE_CX - row_w / 2.0))

        # Pass 1: outer drop-shadow + thick dark stroke on the joined string
        d.text((x0, y_base + 6), row, font=f, fill=(0, 0, 0, 215), anchor="ls",
               stroke_width=15, stroke_fill=(0, 0, 0, 215))
        d.text((x0, y_base), row, font=f, fill=(6, 10, 20, 255), anchor="ls",
               stroke_width=12, stroke_fill=(6, 10, 20, 255))

        # Pass 2a: crisp white inner rim strictly behind vermilion-red characters
        for i, (ch, rgb) in enumerate(zip(row, char_cols)):
            if rgb == (255, 44, 30):
                xi = x0 + d.textlength(row[:i], font=f)
                d.text((xi, y_base), ch, font=f, fill=(*rgb, 255), anchor="ls",
                       stroke_width=4, stroke_fill=(255, 255, 255, 248))

        # Pass 2b: clean foreground glyph faces on exact OpenType prefix offsets
        for i, (ch, rgb) in enumerate(zip(row, char_cols)):
            xi = x0 + d.textlength(row[:i], font=f)
            d.text((xi, y_base), ch, font=f, fill=(*rgb, 255), anchor="ls")
    return layer


def draw_scene_turn_ribbon(frame: Image.Image, tag_text: str, headline_text: str, local_t: float) -> Image.Image:
    """Dynamic TV-variety chapter/turn pill at `y=402` on Scene 2..N so the upper screen evolves on every scene cut."""
    tag = _clean_cjk_label((tag_text or "").replace("\n", " "))
    head = _clean_cjk_label((headline_text or "").replace("\n", " "))
    if not tag and not head:
        return frame
    pop = ease_out_cubic(clamp(local_t / 0.24))
    if pop <= 0.02:
        return frame

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    full = f"{tag}｜{head}" if (tag and head and tag != head) else (head or tag)
    size = 33
    while size > 20 and d.textlength(full, font=font_bold(size)) > 676:
        size -= 2
    f = font_bold(size)
    tw = d.textlength(full, font=f)
    pad_x = 24
    half_w = tw / 2.0 + pad_x
    half_h = max(25, round(size * 0.74))
    cy = 402 - round((1.0 - pop) * 8)
    cx = max(CHIRI_SAFE_LEFT + half_w + 4, min(CHIRI_SAFE_RIGHT - half_w - 4, float(CHIRI_SAFE_CX)))
    a_mul = pop

    x0, y0, x1, y1 = cx - half_w, cy - half_h, cx + half_w, cy + half_h
    d.rounded_rectangle((x0 + 2, y0 + 4, x1 + 2, y1 + 4), radius=half_h, fill=(0, 0, 0, int(155 * a_mul)))
    d.rounded_rectangle((x0, y0, x1, y1), radius=half_h,
                        fill=(14, 24, 46, int(238 * a_mul)),
                        outline=(255, 214, 46, int(248 * a_mul)), width=3)
    # Crimson accent dot on left edge inside pill
    tx0 = cx - tw / 2.0
    ty_base = cy + round(size * 0.35)
    if tag and head and tag != head:
        sep_idx = len(tag) + 1
        d.text((tx0, ty_base), full, font=f, fill=(0, 0, 0, int(230 * a_mul)), anchor="ls",
               stroke_width=4, stroke_fill=(0, 0, 0, int(230 * a_mul)))
        for i, ch in enumerate(full):
            xi = tx0 + d.textlength(full[:i], font=f)
            col = (255, 230, 40, int(255 * a_mul)) if i < len(tag) else (
                (170, 190, 220, int(230 * a_mul)) if i < sep_idx else (255, 255, 255, int(255 * a_mul))
            )
            d.text((xi, ty_base), ch, font=f, fill=col, anchor="ls")
    else:
        d.text((tx0, ty_base), full, font=f, fill=(255, 242, 130, int(255 * a_mul)), anchor="ls",
               stroke_width=4, stroke_fill=(0, 0, 0, int(230 * a_mul)))
    return Image.alpha_composite(frame, layer)


@lru_cache(maxsize=1)
def _bottom_shade() -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    for y in range(1225, H):
        share = (y - 1225) / (H - 1225)
        a = int(218 * (share ** 1.12))
        d.line((0, y, W, y), fill=(4, 10, 20, a))
    return layer


def draw_caption_and_credit(frame: Image.Image, text: str, keywords: tuple, credit: str,
                            reveal_share: float = 1.0) -> Image.Image:
    """Centered (`cx = 540.0`, `x = 178..902 < 920`, `y <= 1465`) crisp TV-broadcast Gothic Bold bottom subtitle
    (zero muddy gray karaoke wipe; trailing `。、，` stripped for clean VREW map-channel punch)."""
    frame = Image.alpha_composite(frame, _bottom_shade())
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    wrapped = [ln.rstrip("。、，") for ln in _wrap_caption(text) if ln.rstrip("。、，")]
    if wrapped:
        size = 60 if max(len(ln) for ln in wrapped) <= 12 else 56
        while size > 38 and max(d.textlength(ln, font=font_bold(size)) for ln in wrapped) > 700:
            size -= 2
        fc = font_bold(size)
        line_h = round(size * 1.34)
        base_y = min(1332 - (len(wrapped) - 1) * (line_h // 2), 1394 - (len(wrapped) - 1) * line_h)
        cx_mid = float(CHIRI_SAFE_CX)

        for idx, ln in enumerate(wrapped):
            y_center = base_y + idx * line_h
            y_base = y_center + round(size * 0.36)
            hl_mask = [0] * len(ln)  # 0=white, 1=yellow
            for kw in keywords:
                if not kw:
                    continue
                pos = 0
                while True:
                    found = ln.find(kw, pos)
                    if found == -1:
                        break
                    for k in range(found, found + len(kw)):
                        hl_mask[k] = 1
                    pos = found + len(kw)
            for m in re.finditer(r"\d[\d,.]*(?:兆|億|万)?\d*(?:都道府県|道府県|都府県|道県|市町村|平方キロ|メートル|ヘルツ|時間|ミリ|センチ|キロ|気圧|km²|km|m|%|％|Hz|倍|県|国|人|年|分|秒|つ|本|円|度|℃|割|選|位|隻|藩)?", ln):
                for k in range(m.start(), m.end()):
                    hl_mask[k] = 1

            line_w = d.textlength(ln, font=fc)
            x0 = max(float(CHIRI_SAFE_LEFT + 6), cx_mid - line_w / 2.0)
            glyphs = [(x0 + d.textlength(ln[:i], font=fc), y_base, ch, hl) for i, (ch, hl) in enumerate(zip(ln, hl_mask))]

            # Pass 1: drop shadow + thick dark outline
            for xi, yb, ch, _ in glyphs:
                d.text((xi, yb + 4), ch, font=fc, fill=(0, 0, 0, 208), anchor="ls",
                       stroke_width=12, stroke_fill=(0, 0, 0, 208))
                d.text((xi, yb), ch, font=fc, fill=(8, 12, 22, 252), anchor="ls",
                       stroke_width=9, stroke_fill=(8, 12, 22, 252))

            # Pass 2: 100% crisp full-contrast White + Electric Yellow from frame 0
            for xi, yb, ch, hl in glyphs:
                col = (255, 230, 24, 255) if hl else (255, 255, 255, 255)
                d.text((xi, yb), ch, font=fc, fill=col, anchor="ls")

    if credit:
        max_credit_w = 720.0  # centered at cx = 540 -> x = 180..900 < 920
        cr_txt = credit.strip()
        fcr = font_bold(20)
        for cr_sz in range(20, 13, -1):
            fcr = font_bold(cr_sz)
            if d.textlength(cr_txt, font=fcr) <= max_credit_w:
                break
        if d.textlength(cr_txt, font=fcr) > max_credit_w and " / " in cr_txt:
            head_cr, tail_cr = cr_txt.rsplit(" / ", 1)
            suffix = f"… / {tail_cr}"
            while len(head_cr) > 4 and d.textlength(head_cr + suffix, font=fcr) > max_credit_w:
                head_cr = head_cr[:-1]
            cr_txt = head_cr + suffix
        cr_w = d.textlength(cr_txt, font=fcr)
        cr_x0 = max(float(CHIRI_SAFE_LEFT), CHIRI_SAFE_CX - cr_w / 2.0)
        d.text((cr_x0, 1460), cr_txt, font=fcr, fill=(224, 232, 244, 175), anchor="ls",
               stroke_width=3, stroke_fill=(0, 0, 0, 205))
    return Image.alpha_composite(frame, layer)


def _extract_photo_rgb(photo, progress: float) -> Image.Image:
    if getattr(photo, "clip", None) is not None:
        return photo.clip.at(progress * 4.0).convert("RGB")
    if getattr(photo, "footage", None) is not None:
        idx = min(len(photo.footage.files) - 1, max(0, int(progress * len(photo.footage.files))))
        return photo.footage.frame(idx).convert("RGB")
    return photo.image.convert("RGB")


def _render_inset_photo_card(base_map: Image.Image, photo, progress: float, pop_alpha: float = 1.0) -> Image.Image:
    """Render ground photo inside a rounded white-rimmed TV card over the dimmed live map (preserves 100% width of 3:2/16:9 photos)."""
    src = _extract_photo_rgb(photo, progress)
    if getattr(photo, "fit", "") == "cover_full":
        fx, fy = getattr(photo, "focus", (0.5, 0.48))
        zoom = 1.0 + 0.07 * clamp(progress)
        scale = max(W / max(1, src.width), H / max(1, src.height)) * zoom
        sw, sh = max(W, round(src.width * scale)), max(H, round(src.height * scale))
        resized = src.resize((sw, sh), Image.Resampling.LANCZOS)
        ox = int(round((sw - W) * clamp(fx)))
        oy = int(round((sh - H) * clamp(fy)))
        cropped = resized.crop((ox, oy, ox + W, oy + H)).convert("RGBA")
        if getattr(photo, "note", ""):
            cropped = draw_map_badge(cropped, (W / 2, 1184), photo.note, (255, 214, 50), size=36)
        return Image.blend(base_map, cropped, clamp(pop_alpha)) if pop_alpha < 0.99 else cropped

    # Dim map slightly so the colored prefecture context stays visible around the framed photo card
    dimmed = ImageEnhance.Brightness(base_map.convert("RGB")).enhance(1.0 - 0.36 * clamp(pop_alpha)).convert("RGBA")

    ar = src.width / max(1.0, float(src.height))
    if ar >= 1.08:
        base_cw, base_ch = 724, min(560, max(468, round(724 / min(ar, 1.60))))
        cy = 836
    else:
        base_cw, base_ch = 668, 652
        cy = 836

    pop_scale = 0.94 + 0.06 * ease_out_cubic(clamp(pop_alpha))
    cw = max(120, round(base_cw * pop_scale))
    ch = max(120, round(base_ch * pop_scale))
    cx = CHIRI_SAFE_CX
    x0, y0 = cx - cw // 2, cy - ch // 2

    fx, fy = getattr(photo, "focus", (0.5, 0.46))
    zoom = 1.0 + 0.065 * clamp(progress)
    scale = max(cw / max(1, src.width), ch / max(1, src.height)) * zoom
    sw, sh = max(cw, round(src.width * scale)), max(ch, round(src.height * scale))
    resized = src.resize((sw, sh), Image.Resampling.LANCZOS)
    ox = int(round((sw - cw) * clamp(fx)))
    oy = int(round((sh - ch) * clamp(fy)))
    card_rgb = resized.crop((ox, oy, ox + cw, oy + ch))

    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=24, fill=int(255 * clamp(pop_alpha)))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay, "RGBA")
    a_i = clamp(pop_alpha)
    od.rounded_rectangle((x0 + 4, y0 + 10, x0 + cw + 4, y0 + ch + 10), radius=28, fill=(0, 0, 0, int(175 * a_i)))
    od.rounded_rectangle((x0 - 6, y0 - 6, x0 + cw + 6, y0 + ch + 6), radius=30, fill=(255, 255, 255, int(248 * a_i)))
    comp = Image.alpha_composite(dimmed, overlay)
    comp.paste(card_rgb, (x0, y0), mask)

    border_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(border_layer, "RGBA").rounded_rectangle(
        (x0 - 5, y0 - 5, x0 + cw + 5, y0 + ch + 5), radius=29,
        outline=(255, 255, 255, int(250 * a_i)), width=6,
    )
    comp = Image.alpha_composite(comp, border_layer)

    note = getattr(photo, "note", "")
    if note:
        comp = draw_map_badge(comp, (CHIRI_SAFE_CX, min(1184, y0 + ch + 14)), note, (255, 214, 50), size=32, alpha_mul=a_i)
    return comp


class ChiriEngine:
    """Stateful pre-stitched map + inset ground photo renderer for a whole Channel 14 story."""

    def __init__(self, beats, release, photos: dict, offline: bool = False):
        self.beats = beats
        self.release = release
        self.photos = photos or {}
        extra = getattr(release, "extra", None) or {}
        spec = extra.get("chiri") or {}
        self.scene_maps = extra.get("scene_maps") or [None] * len(beats)
        self.kicker = release.kicker or ("世界の地図ミステリー" if str(spec.get("scope") or "").lower() == "world" else "日本の地図ミステリー")
        self.masthead = release.masthead or (beats[0].headline if beats else release.title)
        self.keywords = tuple(sorted({w for w in (release.keywords or ()) if w}, key=len, reverse=True))
        self.scope = str(spec.get("scope") or "japan").strip().lower()
        self.theme = str(spec.get("theme") or ("nekosuki" if self.scope == "world" else "classic")).strip().lower()
        self.nekosuki = (self.theme == "nekosuki")

        canvases_spec = spec.get("canvases") or {}
        if not canvases_spec:
            offline = True
            canvases_spec = {"default": {"box": [134.5, 33.1, 137.1, 35.1], "z": 9}}

        self.canvases = {}
        for cname, cinfo in canvases_spec.items():
            w, s, e, n = cinfo["box"]
            z = int(cinfo.get("z", 5 if self.scope == "world" else 9))
            c_scope = str(cinfo.get("scope") or self.scope).strip().lower()
            source = cinfo.get("source") or ("esri" if c_scope == "world" else "gsi")
            if c_scope == "world":
                lrings = world_rings_in_box(w - 2.0, s - 2.0, e + 2.0, n + 2.0)
            else:
                lrings = rings_in_box(w - 0.3, s - 0.3, e + 0.3, n + 0.3) if source != "esri" else []
            self.canvases[cname] = SatelliteCanvas(
                w, s, e, n, z=z, local_rings=lrings, source=source, offline=offline,
                theme="nekosuki" if self.nekosuki else "classic",
                scope=c_scope,
            )
        self.default_canvas = next(iter(self.canvases))
        self.polygons = resolve_polygons(spec.get("polygons") or {})

    def _fallback_map_spec(self, index: int) -> dict:
        for step in range(index, -1, -1):
            if step < len(self.scene_maps) and isinstance(self.scene_maps[step], dict):
                return self.scene_maps[step]
        return next((m for m in self.scene_maps if isinstance(m, dict)), {})

    def render_map_view(self, mspec: dict, u: float, t_abs: float, is_hook_scene: bool = False,
                        badge_alpha: float = 1.0) -> Image.Image:
        cname = mspec.get("canvas") or self.default_canvas
        canvas = self.canvases.get(cname) or self.canvases[self.default_canvas]
        p_from = mspec.get("from") or [135.75, 34.0, 180.0]
        p_to = mspec.get("to") or p_from

        curve = mspec.get("zoom_curve") or ("hook_slam" if is_hook_scene else "smooth")
        if curve == "hook_slam":
            if u < 0.34:
                ez = 0.78 * ease_out_cubic(u / 0.34)
            else:
                ez = 0.78 + 0.22 * ease_in_out((u - 0.34) / 0.66)
        else:
            ez = ease_in_out(u)

        lon = p_from[0] + (p_to[0] - p_from[0]) * ez
        lat = p_from[1] + (p_to[1] - p_from[1]) * ez
        km0, km1 = max(1.0, float(p_from[2])), max(1.0, float(p_to[2]))
        km = math.exp(math.log(km0) + (math.log(km1) - math.log(km0)) * ez)

        is_world_view = (getattr(canvas, "scope", self.scope) == "world" or self.scope == "world")
        frame, to_screen = canvas.crop_view(lon, lat, km)
        if mspec.get("map_labels") and not is_world_view:
            frame = draw_basemap_labels(frame, mspec["map_labels"], to_screen, auto_flags=False)

        for layer in mspec.get("layers") or ():
            pinfo = self.polygons.get(layer.get("poly", ""))
            if not pinfo:
                continue
            fin = layer.get("fade_in")
            if is_hook_scene and fin:
                mul = 1.0
            else:
                mul = ease_in_out((u - fin[0]) / max(0.05, fin[1] - fin[0])) if isinstance(fin, list) and len(fin) == 2 else 1.0
            color = hex_rgb(layer["color"]) if "color" in layer else pinfo["color"]
            raw_fill = int(layer.get("fill", 172))
            if 45 <= raw_fill <= 130:
                raw_fill = min(188, int(raw_fill * 1.60))
            if km < 52.0 and raw_fill > 148:
                raw_fill = 148
            b_alpha = int(layer.get("border", 252))
            if km < 28.0 and not pinfo.get("custom") and not self.nekosuki:
                close_taper = clamp((km - 9.0) / 19.0, 0.16, 1.0)
                raw_fill = int(raw_fill * close_taper)
                b_alpha = int(b_alpha * clamp((km - 11.0) / 17.0, 0.0, 1.0))

            rings_draw = pinfo["rings"]
            drag_cfg = layer.get("drag")
            if isinstance(drag_cfg, dict) and drag_cfg.get("from") and drag_cfg.get("to"):
                d_span = drag_cfg.get("span") or ([0.0, 0.72] if is_hook_scene else [0.10, 0.76])
                if drag_cfg.get("locked") or float(d_span[1]) <= 0.005:
                    d_prog = 1.0
                else:
                    # Cinema v5.1: hook-scene polygon drag starts IMMEDIATELY at Frame 0 (zero 1.3s static freeze!)
                    d_start = min(float(d_span[0]), 0.02) if is_hook_scene else float(d_span[0])
                    d_end = max(d_start + 0.15, float(d_span[1]))
                    d_prog = ease_in_out(clamp((u - d_start) / max(0.05, d_end - d_start)))
                if drag_cfg.get("ghost", True) and d_prog > 0.02:
                    frame = draw_glowing_polygons(
                        frame, rings_draw, to_screen, color,
                        fill_alpha=int(36 * mul),
                        border_alpha=int(128 * mul),
                        border_w=2,
                        glow_r=0,
                        white_rim=True,
                        extrude_3d=False,
                    )
                if drag_cfg.get("src_ref"):
                    # Polygon originates at true geographic `src_ref` (e.g. Japan [137.5, 37.2]) and glides from `from` -> `to` on target map!
                    cur_dst = (
                        float(drag_cfg["from"][0]) + (float(drag_cfg["to"][0]) - float(drag_cfg["from"][0])) * d_prog,
                        float(drag_cfg["from"][1]) + (float(drag_cfg["to"][1]) - float(drag_cfg["from"][1])) * d_prog,
                    )
                    rot_now = float(drag_cfg.get("rotate_from", -35.0)) + (float(drag_cfg.get("rotate", 0.0)) - float(drag_cfg.get("rotate_from", -35.0))) * d_prog
                    rings_draw = _shift_rings_equal_area(
                        rings_draw,
                        tuple(drag_cfg["src_ref"]),
                        cur_dst,
                        1.0,
                        rotate_deg=rot_now,
                    )
                else:
                    rings_draw = _shift_rings_equal_area(
                        rings_draw,
                        tuple(drag_cfg["from"]),
                        tuple(drag_cfg["to"]),
                        d_prog,
                        rotate_deg=float(drag_cfg.get("rotate", 0.0)),
                    )

            use_3d = bool(layer.get("extrude_3d", self.nekosuki))
            frame = draw_glowing_polygons(
                frame, rings_draw, to_screen, color,
                fill_alpha=int((layer.get("fill", 190) if self.nekosuki else raw_fill) * mul),
                border_alpha=int(b_alpha * mul),
                border_w=int(layer.get("width", 4 if use_3d else 6)),
                glow_r=int(layer.get("glow", 0 if use_3d else 11)),
                white_rim=bool(layer.get("white_rim", True)),
                extrude_3d=use_3d,
            )

        if mspec.get("map_labels") and is_world_view:
            frame = draw_basemap_labels(frame, mspec["map_labels"], to_screen, auto_flags=True)

        for route in mspec.get("routes") or ():
            span = route.get("span") or [0.05, 0.80]
            prog = clamp((u - span[0]) / max(0.05, span[1] - span[0]))
            spts = [to_screen(pt[0], pt[1]) for pt in route.get("path") or ()]
            frame = draw_polyline_route(frame, spts, prog, hex_rgb(route.get("color", "#38bdf8")),
                                        width=int(route.get("width", 9)))

        for arr in mspec.get("arrows") or ():
            span = arr.get("span") or ([0.0, 0.35] if is_hook_scene else [0.10, 0.75])
            prog = 1.0 if (is_hook_scene and u >= span[1]) else ease_in_out((u - span[0]) / max(0.05, span[1] - span[0]))
            if is_hook_scene:
                prog = max(0.35, prog)
            p0 = to_screen(*arr["from"])
            p1 = to_screen(*arr["to"])
            frame = draw_dashed_curve(frame, p0, p1, prog, hex_rgb(arr.get("color", "#ffe63b")),
                                      bend=float(arr.get("bend", -95.0)))

        placed_boxes = []
        pulse = mspec.get("pulse")
        if pulse and badge_alpha > 0.05:
            pt = pulse["at"] if isinstance(pulse, dict) else pulse
            col = hex_rgb(pulse.get("color", "#ffe600")) if isinstance(pulse, dict) else (255, 230, 0)
            pxy = to_screen(pt[0], pt[1])
            frame = draw_pulsing_ring(frame, pxy, t_abs, color_rgb=col)
            placed_boxes.append((pxy[0] - 42, pxy[1] - 42, pxy[0] + 42, pxy[1] + 42))

        if mspec.get("marks") and badge_alpha > 0.05:
            frame = draw_map_marks(frame, mspec["marks"], to_screen, t_abs, placed_boxes=placed_boxes)

        if mspec.get("impact") and badge_alpha > 0.05:
            frame = draw_impact_overlay(frame, mspec["impact"], to_screen, t_abs, placed_boxes=placed_boxes)

        min_badge_y = 386 if is_hook_scene else 462
        if isinstance(mspec.get("cross_section"), dict) and badge_alpha > 0.05:
            frame = draw_cross_section_card(frame, mspec["cross_section"], progress=u)
            cs_bot = 1160 if str(mspec["cross_section"].get("mode") or "").lower() == "hero" else 830
            placed_boxes.append((166, 446, 914, cs_bot))
        if badge_alpha > 0.02:
            for badge in mspec.get("badges") or ():
                fin = 0.0 if is_hook_scene else float(badge.get("fade_in", 0.0))
                alpha = (ease_in_out((u - fin) / 0.18) if fin > 0 else 1.0) * badge_alpha
                frame = draw_map_badge(
                    frame, to_screen(*badge["at"]), badge["text"],
                    hex_rgb(badge.get("color", "#ff3c3c")),
                    size=int(badge.get("size", 40)),
                    alpha_mul=alpha,
                    placed_boxes=placed_boxes,
                    min_cy=min_badge_y,
                )
            for gcard in mspec.get("glass_cards") or ():
                frame = draw_frosted_glass_card(
                    frame, gcard, to_screen, u=u, t_sec=t_abs,
                    placed_boxes=placed_boxes,
                    min_cy=360 if is_hook_scene else 224,
                    auto_flags=is_world_view,
                )
        return frame

    def _photo_windows(self, index: int, sphotos: list, has_map: bool, scene_dur: float,
                       line_starts: list[float] | None) -> list[tuple[object, float, float]]:
        """Compute non-overlapping `[start, end]` display windows for ground photos without hiding map at `0.0s`."""
        if not sphotos:
            return []
        if not has_map and index > 0:
            step = scene_dur / len(sphotos)
            return [(p, k * step, (k + 1) * step) for k, p in enumerate(sphotos)]

        # Scene has a map: always reserve at least the opening portion for the live map!
        lstarts = line_starts or [0.0]
        min_map_lead = 3.5 if index == 0 else min(2.2, scene_dur * 0.44)
        untimed = [p for p in sphotos if getattr(p, "line", -1) < 0 or (index == 0 and p.line <= 0)]
        timed = [p for p in sphotos if p not in untimed]

        raw = []
        for p in timed:
            st = lstarts[min(p.line, len(lstarts) - 1)]
            st = max(min_map_lead, st)
            if st < scene_dur - 0.35:
                raw.append((p, st))

        if untimed:
            if index == 0 and scene_dur <= 4.2:
                pass  # Short hook scene stays 100% on the high-impact map
            else:
                band_start = max(
                    min_map_lead,
                    lstarts[1] if len(lstarts) >= 2 and len(untimed) == 1 else scene_dur * 0.46,
                )
                if raw:
                    band_start = max(band_start, raw[-1][1] + 1.0)
                if band_start < scene_dur - 0.45:
                    span = (scene_dur - band_start) / len(untimed)
                    for k, p in enumerate(untimed):
                        raw.append((p, band_start + k * span))

        raw.sort(key=lambda item: item[1])
        windows = []
        for k, (p, st) in enumerate(raw):
            en = scene_dur if k + 1 >= len(raw) else raw[k + 1][1]
            if en - st >= 0.35:
                windows.append((p, st, en))
        return windows

    def render_scene_visual(self, index: int, local_t: float, scene_dur: float, t_abs: float,
                            line_starts: list[float] | None = None) -> tuple[Image.Image, str]:
        u = clamp(local_t / max(0.1, scene_dur))
        mspec = self.scene_maps[index] if index < len(self.scene_maps) else None
        sphotos = self.photos.get(index) or []
        voice_cr = "VOICEVOX:青山龍星"
        map_credit = (
            f"地図データ：Natural Earth・Esri / {voice_cr}"
            if self.scope == "world"
            else f"地図・航空写真：国土地理院 / {voice_cr}"
        )

        has_own_map = isinstance(mspec, dict) and bool(mspec)
        effective_mspec = mspec if has_own_map else self._fallback_map_spec(index)
        map_u = u if (has_own_map or index == 0) else 1.0

        windows = self._photo_windows(index, sphotos, has_map=(has_own_map or index == 0),
                                      scene_dur=scene_dur, line_starts=line_starts)
        for p, p_start, p_end in windows:
            if p_start - 0.12 <= local_t <= p_end + 0.08:
                pu = clamp((local_t - p_start) / max(0.4, p_end - p_start))
                fade_in = ease_in_out((local_t - (p_start - 0.12)) / 0.24) if (has_own_map or index == 0 or p_start > 0.05) else 1.0
                base_map = self.render_map_view(effective_mspec or {}, map_u, t_abs,
                                                is_hook_scene=(index == 0), badge_alpha=1.0 - fade_in)
                cr_raw = (getattr(p, "creator", "") or "Wikimedia Commons").strip()
                pg_raw = str(getattr(p, "page", "") or "")
                lic_raw = str(getattr(p, "license", "") or "").strip()
                if (
                    pg_raw.startswith("local:")
                    or cr_raw in ("Local", "Cinema v3.1", "Cinema v3.2")
                    or "コードで描画" in cr_raw
                    or "オリジナル図解" in cr_raw
                ):
                    credit = f"図解・映像：編集部作成 / {voice_cr}"
                elif cr_raw in ("イメージ画像", "イメージ映像", "元動画") or (not pg_raw and not lic_raw):
                    credit = f"写真：{cr_raw} / {voice_cr}"
                else:
                    if len(cr_raw) > 26:
                        cr_raw = cr_raw[:25].rstrip() + "…"
                    credit = f"写真：{cr_raw} ({lic_raw or 'CC'}) / {voice_cr}"
                return _render_inset_photo_card(base_map, p, pu, pop_alpha=fade_in), credit

        base_map = self.render_map_view(effective_mspec or {}, map_u, t_abs, is_hook_scene=(index == 0))
        return base_map, map_credit

    def _turn_texts(self, s_idx: int) -> tuple[str, str]:
        if s_idx <= 0 or s_idx >= len(self.beats):
            return ("", "")
        b = self.beats[s_idx]
        tag = getattr(b, "value", "") or getattr(b, "era", "")
        head = getattr(b, "headline", "")
        lbl = getattr(b, "label", "")
        if not tag and not head and lbl and lbl not in ("ニュース", "導入"):
            tag = lbl
        return (tag, head)

    def compose(self, visual: Image.Image, caption_text: str, credit: str, reveal_share: float = 1.0,
                scene_index: int = 0, local_t: float = 1.0, header_alpha: float = 1.0) -> Image.Image:
        frame = visual
        eff_h_alpha = header_alpha
        if self.nekosuki and scene_index > 0:
            eff_h_alpha = 0.0
        if eff_h_alpha > 0.01:
            hdr = _top_header_layer(self.kicker, self.masthead, self.keywords)
            if eff_h_alpha < 0.995:
                hdr = hdr.copy()
                hdr.putalpha(hdr.getchannel("A").point(lambda v: int(round(v * eff_h_alpha))))
            frame = Image.alpha_composite(frame, hdr)
        if scene_index > 0 and not self.nekosuki:
            tag, head = self._turn_texts(scene_index)
            concise_turn = tag if (tag and len(tag) <= 18) else (head[:18] if head else "")
            if concise_turn:
                frame = draw_scene_turn_ribbon(frame, concise_turn, "", local_t)
        cap_draw = caption_text
        if self.nekosuki and cap_draw:
            # `@nekosukizugi` clean single-line / short-clause subtitle style (<= 14 chars per beat)
            from .jp_wrap import split_balanced_rows
            clean_c = cap_draw.strip().rstrip("。、，")
            if len(clean_c) > 15:
                parts = [p.strip().rstrip("。、，") for p in re.split(r"[、，。！？!?]+", cap_draw) if p.strip().rstrip("。、，")]
                if len(parts) >= 2:
                    tot_w = sum(max(3, len(p)) for p in parts)
                    acc = 0.0
                    for idx_p, p in enumerate(parts):
                        acc += max(3, len(p))
                        if reveal_share <= (acc / tot_w) + 0.02 or idx_p == len(parts) - 1:
                            cap_draw = p
                            break
        frame = draw_caption_and_credit(frame, cap_draw, () if self.nekosuki else self.keywords, credit, reveal_share=1.0)
        return frame.convert("RGB")


def _audio_cmd(wav: Path, release, duration: float, out_mp4: Path) -> list[str]:
    from . import render as R
    R.use_style("chiri")
    R.use_voice(getattr(release, "voice", 2.4) or 2.4)
    music = getattr(release, "music", None)
    inputs, mapping = R.music_args(music, duration) if music else ([], [])
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav), *inputs, *mapping, *R.codec_args(duration, mixed=bool(music)),
        str(out_mp4),
    ]


def encode_chiri(beats, release, photos, demo, intervals, captions, wav, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    offline = bool(demo) or not bool(((getattr(release, "extra", None) or {}).get("chiri") or {}).get("canvases"))
    engine = ChiriEngine(beats, release, photos, offline=offline)

    scene_line_starts = []
    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    for idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        starts = []
        if total_chunks == len(captions):
            for ln in beat.lines:
                starts.append(max(0.0, captions[cap_cursor].start - s_start))
                cap_cursor += len(R.caption_chunks(ln))
        else:
            dur = max(0.1, s_end - s_start)
            starts = [dur * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]
        scene_line_starts.append(starts)

    vis0, cr0 = engine.render_scene_visual(0, min(0.8, intervals[0][1] * 0.25), intervals[0][1], 0.4, scene_line_starts[0])
    cover = engine.compose(vis0, captions[0].text if captions else "", cr0, reveal_share=1.0, scene_index=0, local_t=0.8)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    frame_index = 0
    fade_sec = 0.22

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            for s_idx, (s_start, s_end) in enumerate(intervals):
                s_dur = max(0.1, s_end - s_start)
                while frame_index < math.ceil(s_end * FPS):
                    moment = frame_index / FPS
                    local_t = moment - s_start
                    while cue + 1 < len(captions) and moment >= captions[cue].end:
                        cue += 1

                    cap_txt, share = "", 1.0
                    if captions:
                        if cue and moment < captions[cue].start:
                            shown = cue - 1
                            cap_txt = captions[shown].text
                            share = 1.0
                        else:
                            cap = captions[cue]
                            if moment < cap.start - 0.02:
                                cap_txt, share = "", 0.0
                            else:
                                cap_txt = cap.text
                                span = max(0.08, cap.end - cap.start)
                                u_cap = clamp((moment - cap.start + 0.05) / span)
                                share = _read_share(getattr(cap, "marks", ()), u_cap) if moment < cap.end else 1.0

                    vis, cr = engine.render_scene_visual(s_idx, local_t, s_dur, moment, scene_line_starts[s_idx])
                    eff_fade = 0.0 if engine.nekosuki else fade_sec
                    if s_idx > 0 and eff_fade > 0.0 and local_t < eff_fade:
                        prev_start, prev_end = intervals[s_idx - 1]
                        p_vis, _ = engine.render_scene_visual(
                            s_idx - 1, moment - prev_start, max(0.1, prev_end - prev_start), moment,
                            scene_line_starts[s_idx - 1]
                        )
                        vis = Image.blend(p_vis, vis, ease_in_out(local_t / eff_fade))

                    h_al = 1.0
                    if engine.nekosuki:
                        sc0_end = intervals[0][1] if intervals else 4.5
                        h_al = clamp((sc0_end - moment) / 0.28, 0.0, 1.0) if s_idx == 0 else 0.0
                    frame = engine.compose(vis, cap_txt, cr, reveal_share=share, scene_index=s_idx, local_t=local_t, header_alpha=h_al)
                    process.stdin.write(frame.tobytes())
                    frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding chiri video")


def stills_chiri(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    offline = not bool(((getattr(release, "extra", None) or {}).get("chiri") or {}).get("canvases"))
    engine = ChiriEngine(beats, release, photos, offline=offline)
    tiles = []
    for idx, beat in enumerate(beats):
        sphotos = (photos or {}).get(idx) or []
        mspec = engine.scene_maps[idx] if idx < len(engine.scene_maps) else None
        if mspec and sphotos and idx > 0:
            moments = [1.4, 7.2]
        elif not mspec and len(sphotos) > 1 and idx > 0:
            step = 10.0 / len(sphotos)
            moments = [k * step + step * 0.5 for k in range(len(sphotos))]
        else:
            moments = [1.8 if idx == 0 else 5.0]
        lstarts = [10.0 * k / max(1, len(beat.lines)) for k in range(len(beat.lines))]
        for sub_i, m in enumerate(moments, 1):
            vis, cr = engine.render_scene_visual(idx, m, 10.0, idx * 10.0 + m, lstarts)
            cap = R.caption_chunks(beat.lines[min(len(beat.lines) - 1, sub_i - 1)])[0]
            frame = engine.compose(vis, cap, cr, reveal_share=1.0, scene_index=idx, local_t=m)
            name = f"scene-{idx + 1:02}" + (f"-{sub_i}" if len(moments) > 1 else "")
            frame.save(out / f"{name}.jpg", quality=88)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), "#000000")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Bản đồ vệ tinh tương phản cao + con số xung kích 0.0s (khung chiri — Kênh 14)\n", encoding="utf-8")
