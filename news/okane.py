"""Channel 7 ("okane"): Viral Japanese Everyday Rules, Car/License & Money Lifehack Renderer (@ensutoking style).

Modeled 1:1 on @ensutoking (エンスト大王 · 1.1M–8.3M views across 60s & long-form):
- Shot 0 (`0.0s – ~4.8s`): Full-bleed `1080x1920` real everyday Japanese object/document macro shot + object-locked
  anti-aliased Red Arrow / Red Ellipse callout pointing directly at the key detail + 3–5 giant `MPLUS1p-Black` rows
  slamming onto screen within the first `0.0s – 1.05s` (`0.21s/row` with pop-bounce, Red `#ff2222` / Yellow `#ffe600` /
  White `#ffffff` with `14–16px` black stroke).
- Shots 1..N (`~4.8s – 63s+`): Rapid `2.6–3.4s` cuts (`16–22` cuts per 60s) inside the upper `1080x1350` (`y = 0..1350`)
  frame with pure `#000000` black bottom (`y = 1350..1920`) keeping TikTok UI completely clear, object-locked Red Circle /
  Red Arrow callouts that track zoom/pan with zero drift, lower-window contrast vignette, and giant `66–86px`
  `MPLUS1p-Black` 3-color inline captions centered at `y = 1015`.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
UPPER_H = 1350
CAPTION_Y = 1015
OKANE_SAFE_CX = 540.0
OKANE_SAFE_RIGHT = 916

BLACK_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUS1p-Black.ttf"
ROUNDED_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"

MOVES = ("push", "pull", "pan_right", "push", "pan_left", "pull", "pan_up", "push")
MOVE_ALIASES = {
    "push": "push",
    "push-in": "push",
    "zoom-in": "push",
    "pull": "pull",
    "pull-back": "pull",
    "zoom-out": "pull",
    "reveal": "pull",
    "pan_right": "pan_right",
    "pan-right": "pan_right",
    "pan_left": "pan_left",
    "pan-left": "pan_left",
    "pan_up": "pan_up",
    "pan-up": "pan_up",
    "rise": "pan_up",
    "pan_down": "pan_down",
    "pan-down": "pan_down",
    "fall": "pan_down",
    "punch": "punch",
    "punch-in": "punch",
    "closeup": "closeup",
    "close-up": "closeup",
    "hold": "hold",
    "static": "hold",
}

NO_HEAD_CHARS = set("んンっッー〜！？、。」』）ゃゅょャュョぁぃぅぇぉァィゥェォ")
NO_TAIL_CHARS = set("「『（【")
COMPOUND_PAIRS = {
    "のは", "もの", "こと", "ため", "から", "まで", "より", "ほど", "だけ", "しか", "でも", "とか",
    "ので", "のに", "けど", "たら", "なら", "って", "という", "ない", "ます", "です", "した", "して",
    "れる", "られる", "せる", "させる", "だよ", "だね", "よね", "かも", "免許", "証の", "運転", "再発",
    "発行", "番号", "桁目", "中型", "限定", "罰金", "反則", "違反", "減点", "電気", "料金", "口座",
    "凍結", "万円", "千円", "億円", "時間", "ヶ月", "か月", "パー", "セン", "ント",
}

RED_COL = "#ff2222"
YEL_COL = "#ffe600"
WHT_COL = "#ffffff"

RED_WORDS_DEFAULT = (
    "絶対に", "絶対", "大損", "損する", "損", "激ヤバ", "超ヤバい", "ヤバい", "詐欺", "ニセ", "危険",
    "要注意", "注意", "違反点数", "違反", "免停", "取消", "失効", "紛失", "再発行", "罰金", "反則金",
    "減点", "無効", "凍結", "差し押さえ", "追徴", "課税", "違法", "禁止", "逮捕", "発火", "火災",
    "電気代", "警察庁", "警視庁", "警察", "総務省", "厚労省", "国税庁", "会社のルール", "法律の抜け穴",
    "覆面パトカー", "覆面", "NG", "落とし穴", "審査", "悪用",
)
YELLOW_REGEX = re.compile(
    r"(第[0-9０-９一二三四五六七八九十]+位"
    r"|[1-9１-９]つ目"
    r"|中型車\([0-9.]+t\)|中型車（[0-9.]+t）|[0-9.]+t限定"
    r"|[0-9０-９]+(?:,[0-9０-９]{3})*(?:\.[0-9]+)?(?:万|千|億)?(?:円|桁目|桁|番目|回|年間|年|ヶ月|か月|月|日|時間|分|秒|歳|%|％|パーセント|割|点|℃|度|つ|選|個|台|枚|本|倍以上|倍|t|トン|km/h|キロ|km|m|L|リットル|W|ワット)?"
    r"|ゴールド免許|一発で|一発|ガラッと|無料|0円|ゼロ|半額|お得)"
)


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def _pop_scale(age: float, dur: float = 0.14) -> float:
    """Snappy TV-style scale bounce (`0.84 -> 1.12 -> 1.00`) when a hook line slams onto screen."""
    if age < 0.0:
        return 0.0
    if age >= dur:
        return 1.0
    u = age / dur
    if u < 0.58:
        return lerp(0.84, 1.12, ease(u / 0.58))
    return lerp(1.12, 1.00, ease((u - 0.58) / 0.42))


@lru_cache(maxsize=32)
def font_black(size: int):
    for p in (BLACK_FONT_PATH, ROUNDED_FONT_PATH):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    from . import render as R
    return R.face_of("Sans", size, True)


@lru_cache(maxsize=1)
def _hook_top_veil() -> Image.Image:
    """Dark top/mid gradient veil (`y = 0..1240`) on Shot 0 so stacked Red/Yellow/White hook rows pop over bright
    documents while leaving the lower callout zone (`y = 1240..1860`) bright and vivid."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        if y <= 820:
            a = 122
        elif y <= 1260:
            t = (y - 820) / 440.0
            a = round(122 * ((1.0 - t) ** 1.5))
        else:
            a = 0
        px[0, y] = a
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    veil.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return veil


@lru_cache(maxsize=1)
def _upper_foot_shade() -> Image.Image:
    """Smooth bottom vignette (`y = 760..1350`) inside the `1080x1350` upper window so 3-color MPLUS1p-Black captions
    at `y = 1015` stay razor-sharp even over white printed Japanese forms and blend seamlessly into `#000000`."""
    col = Image.new("L", (1, UPPER_H), 0)
    px = col.load()
    for y in range(UPPER_H):
        if y < 740:
            px[0, y] = 0
        else:
            t = (y - 740) / (UPPER_H - 740)
            px[0, y] = round(168 * (t ** 1.35))
    shade = Image.new("RGBA", (W, UPPER_H), (0, 0, 0, 255))
    shade.putalpha(col.resize((W, UPPER_H), Image.Resampling.BILINEAR))
    return shade


def _clean_text(text: str) -> str:
    lines = [r.strip().rstrip("。、，") for r in (text or "").strip().splitlines() if r.strip().rstrip("。、，")]
    return "\n".join(lines)


def _bad_split(s: str, idx: int) -> bool:
    """True when splitting `s` at `idx` breaks kinsoku, digits/units, or common 2-char Japanese compounds."""
    if idx <= 0 or idx >= len(s):
        return True
    prev_c, next_c = s[idx - 1], s[idx]
    if next_c in NO_HEAD_CHARS or prev_c in NO_TAIL_CHARS:
        return True
    if prev_c.isdigit() and (next_c.isdigit() or next_c in ".,万千億円桁年目回歳%％倍tkmW"):
        return True
    if s[idx - 1:idx + 1] in COMPOUND_PAIRS:
        return True
    if idx >= 2 and s[idx - 2:idx + 1] in COMPOUND_PAIRS:
        return True
    # Never split a Kanji stem from its Hiragana okurigana (e.g. 見分/ける)
    if ("\u4e00" <= prev_c <= "\u9fff") and ("\u3041" <= next_c <= "\u3096"):
        return True
    return False


def _split_two(flat: str) -> tuple[str, str]:
    n = len(flat)
    breaks = "、」』）！？〜はがをにでとのもへや"
    mid = n / 2.0
    best = None
    best_cost = 1e9
    for cand in range(3, n - 2):
        if _bad_split(flat, cand):
            continue
        longest = max(cand, n - cand)
        cost = abs(cand - mid) + (0.0 if flat[cand - 1] in breaks else 3.2) + max(0, longest - 13) * 4.0
        if cost < best_cost:
            best_cost = cost
            best = cand
    if best is None:
        best = n // 2
    return flat[:best].strip().rstrip("、"), flat[best:].strip()


_OKANE_DIAGRAM_RE = re.compile(r"(?:^|/|:|[_-])(?:chizu|kazu|sunpou|kurashi|bukka|madori|jintai|map|zu)[-_]", re.I)


def _is_diagram_photo(ph) -> bool:
    """True when `ph` is a programmatic infographic/diagram card (`zu_*` / `kiroku_zu`) full of Japanese text,
    where stamping a red oval/arrow callout on top would obscure the diagram typography."""
    if ph is None:
        return False
    img = getattr(ph, "image", None)
    if img is not None and isinstance(getattr(img, "info", None), dict) and img.info.get("zu_exact"):
        return True
    blob = f"{getattr(ph, 'title', '')} {getattr(ph, 'page', '')} {getattr(ph, 'creator', '')}"
    if _OKANE_DIAGRAM_RE.search(blob):
        return True
    return any(tag in blob for tag in ("オリジナル図解", "コードで描画"))


def _wrap_rows(text: str, max_chars_one: int = 11) -> tuple[str, ...]:
    """Wrap spoken phrase into 1, 2, or 3 punchy balanced rows (`<= 13` chars/row) without chopping Japanese words."""
    from .jp_wrap import NO_START, split_balanced_rows
    clean = _clean_text(text)
    if not clean:
        return ()
    if "\n" in clean:
        explicit = tuple(r.strip() for r in clean.splitlines() if r.strip())
        if 1 <= len(explicit) <= 3 and max(len(r) for r in explicit) <= 13 and all(r[0] not in NO_START for r in explicit):
            return explicit
    flat = clean.replace("\n", "")
    if len(flat) <= max_chars_one:
        return (flat,)
    max_r = 3 if len(flat) >= 24 else 2
    rows = split_balanced_rows(
        flat,
        max_rows=max_r,
        max_chars_one=max_chars_one,
        target_max_chars=13,
        strip_comma_at_break=True,
    )
    return tuple(r for r in rows if r) or (flat,)


def _tokenize_3color(row: str, extra_reds: tuple[str, ...] = ()) -> list[tuple[str, str]]:
    """Split a single caption row into (substring, hex_color) spans using Red keywords & Yellow numbers/ranks."""
    reds = sorted(set(RED_WORDS_DEFAULT) | set(w for w in extra_reds if w), key=len, reverse=True)
    spans: list[tuple[int, int, str]] = []
    occupied = [False] * len(row)

    for m in YELLOW_REGEX.finditer(row):
        s, e = m.span()
        if s < e and not any(occupied[s:e]):
            spans.append((s, e, YEL_COL))
            for k in range(s, e):
                occupied[k] = True

    for kw in reds:
        start = 0
        while kw:
            idx = row.find(kw, start)
            if idx < 0:
                break
            end = idx + len(kw)
            if not any(occupied[idx:end]):
                spans.append((idx, end, RED_COL))
                for k in range(idx, end):
                    occupied[k] = True
            start = idx + 1

    spans.sort(key=lambda x: x[0])
    out: list[tuple[str, str]] = []
    cur = 0
    for s, e, col in spans:
        if cur < s:
            out.append((row[cur:s], WHT_COL))
        out.append((row[s:e], col))
        cur = e
    if cur < len(row):
        out.append((row[cur:], WHT_COL))
    return out if out else [(row, WHT_COL)]


@lru_cache(maxsize=256)
def _caption_layer(rows: tuple[str, ...], extra_reds: tuple[str, ...]) -> Image.Image:
    """Render 1–3 rows of giant MPLUS1p-Black 3-color captions with thick 12px black outline + drop shadow."""
    max_len = max((len(r) for r in rows), default=1)
    if len(rows) >= 3:
        size = 76 if max_len <= 10 else (70 if max_len <= 12 else (64 if max_len <= 14 else 58))
    else:
        size = 86 if max_len <= 9 else (80 if max_len <= 11 else (74 if max_len <= 13 else (66 if max_len <= 15 else 58)))
    font = font_black(size)
    while size > 38 and any(font.getlength(r) > 684 for r in rows):
        size -= 2
        font = font_black(size)

    stroke = max(10, round(size * 0.155))
    line_step = size + (18 if len(rows) >= 3 else 24)
    block_h = line_step * len(rows) + 48
    layer = Image.new("RGBA", (W, block_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx_mid = OKANE_SAFE_CX

    for r_i, row in enumerate(rows):
        segs = _tokenize_3color(row, extra_reds)
        total_w = sum(font.getlength(t) for t, _ in segs)
        x0 = max(172.0, min(OKANE_SAFE_RIGHT - total_w - stroke, cx_mid - total_w / 2.0))
        y_top = 20 + r_i * line_step

        draw.text((x0, y_top + 6), row, font=font, fill=(0, 0, 0, 225),
                  stroke_width=stroke, stroke_fill=(0, 0, 0, 225))
        draw.text((x0, y_top), row, font=font, fill="#000000",
                  stroke_width=stroke, stroke_fill="#000000")

        cx = x0
        for seg_txt, col in segs:
            draw.text((cx, y_top), seg_txt, font=font, fill=col)
            cx += font.getlength(seg_txt)

    return layer


@lru_cache(maxsize=64)
def _hook_row_art(txt: str, col: str, size: int) -> Image.Image:
    font = font_black(size)
    stroke = max(14, round(size * 0.155))
    tw = round(font.getlength(txt))
    pad = stroke + 16
    w_box = min(W, tw + pad * 2)
    h_box = size + pad * 2
    img = Image.new("RGBA", (w_box, h_box), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = (w_box - tw) / 2.0
    y = pad // 2
    d.text((x, y + 8), txt, font=font, fill=(0, 0, 0, 230), stroke_width=stroke, stroke_fill=(0, 0, 0, 230))
    d.text((x, y), txt, font=font, fill=col, stroke_width=stroke, stroke_fill="#000000")
    return img


def _paint_hook_stack(base_rgb: Image.Image, stack_items: list[tuple[str, str]], t_local: float,
                      instant: bool = False) -> Image.Image:
    """Paint the 0.0s–4.8s stacking headline rows (Red / Yellow / White, 96–132px, 16px stroke).
    All rows burst in rapidly within `0.0s – 1.00s` (`0.21s` interval + snappy pop-bounce) and automatically step clear
    of the Shot-0 red circle/arrow callout."""
    if not stack_items:
        return base_rgb
    max_len = max(len(t) for t, _ in stack_items)
    size = 118 if max_len <= 6 else (108 if max_len <= 7 else (96 if max_len <= 9 else 84))
    font = font_black(size)
    # Keep unscaled width <= 616px so centered at cx=540 even at 1.12x pop-bounce peak right edge stays < 918 (< 920 Safe-Zone!)
    while size > 52 and any(font.getlength(t) > 616 for t, _ in stack_items):
        size -= 3
        font = font_black(size)

    n_total = len(stack_items)
    gap = 30
    step = size + gap
    block_h = (n_total - 1) * step + size
    start_y = max(204, 620 - block_h // 2)

    span = base_rgb.info.get("callout_y_span")
    if span:
        cy0, cy1 = span
        if not (start_y + block_h + 28 <= cy0 or start_y >= cy1 + 28):
            room_above = cy0 - 196
            room_below = 1450 - cy1
            if room_above >= room_below:
                while size > 64 and ((n_total - 1) * (size + 22) + size) > max(240, room_above - 24):
                    size -= 4
                gap = 22 if size < 104 else 30
                step = size + gap
                block_h = (n_total - 1) * step + size
                start_y = max(196, round(cy0 - 30 - block_h))
            else:
                while size > 64 and ((n_total - 1) * (size + 22) + size) > max(240, room_below - 24):
                    size -= 4
                gap = 22 if size < 104 else 30
                step = size + gap
                block_h = (n_total - 1) * step + size
                start_y = min(1450 - block_h, round(cy1 + 32))

    out = base_rgb.convert("RGBA")
    for idx, (txt, col) in enumerate(stack_items):
        appear_t = idx * 0.21
        if not instant and t_local < appear_t:
            break
        scale = 1.0 if instant else _pop_scale(t_local - appear_t)
        if scale <= 0.02:
            continue
        row_img = _hook_row_art(txt, col, size)
        if abs(scale - 1.0) > 0.008:
            rw = max(2, round(row_img.width * scale))
            rh = max(2, round(row_img.height * scale))
            row_img = row_img.resize((rw, rh), Image.Resampling.BICUBIC)
        cy = start_y + idx * step + size // 2
        px = max(164, min(OKANE_SAFE_RIGHT - row_img.width, round(OKANE_SAFE_CX - row_img.width / 2.0)))
        py = max(184, min(1462 - row_img.height, round(cy - row_img.height / 2)))
        out.alpha_composite(row_img, (px, py))
    return out.convert("RGB")


def _draw_callouts(img: Image.Image, circle=None, arrow=None, t_local: float = 1.0,
                   pulse_ok: bool = False) -> Image.Image:
    """Draw 2x-supersampled anti-aliased Red Ellipse (`[cx, cy, rx, ry]`) and/or Red Block Arrow (`[x1, y1, x2, y2]`)
    with a live 0.26s clockwise marker draw-on + arrow slide-in while keeping 0.0px anchor drift.
    Uses tight-ROI supersampling (~25x faster than full-screen LANCZOS with identical pixel anti-aliasing)."""
    if not circle and not arrow:
        return img
    t_val = 1.0 if t_local is None else float(t_local)
    draw_u = clamp(t_val / 0.26, 0.0, 1.0)
    sweep = 1.0 - (1.0 - draw_u) ** 3
    if sweep <= 0.02:
        return img
    pulse = (1.0 + 0.024 * math.sin((t_val - 0.26) * 7.2)) if (pulse_ok and t_local is not None and t_val > 0.26) else 1.0

    iw, ih = img.size
    SS = 2
    sw, sh = iw * SS, ih * SS

    box_out = None
    pts = None
    alpha_a = 255
    xs: list[float] = []
    ys: list[float] = []

    if circle and len(circle) in (3, 4):
        if len(circle) == 3:
            cx, cy, r_raw = circle
            rx, ry = float(r_raw), float(r_raw) * (iw / max(1.0, float(ih)))
        else:
            cx, cy, rx, ry = circle
        prx, pry = rx * pulse, ry * pulse
        x0_ss = round((cx - prx) * sw)
        x1_ss = round((cx + prx) * sw)
        safe_r_ss = (OKANE_SAFE_RIGHT + 6) * SS
        if cx < 0.82 and x1_ss > safe_r_ss:
            x1_ss = safe_r_ss
        box_out = (x0_ss, round((cy - pry) * sh), max(x0_ss + 24 * SS, x1_ss), round((cy + pry) * sh))
        pad_c = 16 * SS
        xs.extend((box_out[0] - pad_c, box_out[2] + pad_c))
        ys.extend((box_out[1] - pad_c, box_out[3] + pad_c))

    if arrow and len(arrow) == 4:
        x1, y1, x2, y2 = arrow[0] * sw, arrow[1] * sh, arrow[2] * sw, arrow[3] * sh
        dx, dy = x2 - x1, y2 - y1
        dist = max(1.0, math.hypot(dx, dy))
        ux, uy = dx / dist, dy / dist
        px, py = -uy, ux

        recoil = (1.0 - sweep) * 22.0 * SS + ((pulse - 1.0) * 140.0 * SS if pulse_ok else 0.0)
        sx1, sy1 = x1 - ux * recoil, y1 - uy * recoil
        sx2, sy2 = x2 - ux * recoil, y2 - uy * recoil
        alpha_a = round(255 * min(1.0, sweep * 1.4))

        head_len = min(dist * 0.50, 84 * SS)
        shaft_half = 28 * SS
        head_half = 64 * SS
        bx, by = sx2 - ux * head_len, sy2 - uy * head_len

        pts = [
            (sx1 + px * shaft_half, sy1 + py * shaft_half),
            (bx + px * shaft_half, by + py * shaft_half),
            (bx + px * head_half, by + py * head_half),
            (sx2, sy2),
            (bx - px * head_half, by - py * head_half),
            (bx - px * shaft_half, by - py * shaft_half),
            (sx1 - px * shaft_half, sy1 - py * shaft_half),
        ]
        pad_a = 12 * SS
        xs.extend(p[0] - pad_a for p in pts)
        xs.extend(p[0] + pad_a for p in pts)
        ys.extend(p[1] - pad_a for p in pts)
        ys.extend(p[1] + pad_a for p in pts)

    if not xs or not ys:
        return img

    rx0 = max(0, int(math.floor(min(xs) / SS)) - 2)
    ry0 = max(0, int(math.floor(min(ys) / SS)) - 2)
    rx1 = min(iw, int(math.ceil(max(xs) / SS)) + 2)
    ry1 = min(ih, int(math.ceil(max(ys) / SS)) + 2)
    if rx1 <= rx0 or ry1 <= ry0:
        return img

    rw, rh = rx1 - rx0, ry1 - ry0
    ox, oy = rx0 * SS, ry0 * SS
    layer = Image.new("RGBA", (rw * SS, rh * SS), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    if box_out is not None:
        shifted_box = (box_out[0] - ox, box_out[1] - oy, box_out[2] - ox, box_out[3] - oy)
        if sweep >= 0.995:
            draw.ellipse(shifted_box, outline=(255, 255, 255, 252), width=22 * SS)
            draw.ellipse(shifted_box, outline=(255, 16, 16, 255), width=14 * SS)
        else:
            end_deg = -90.0 + 360.0 * sweep
            draw.arc(shifted_box, start=-90.0, end=end_deg, fill=(255, 255, 255, 252), width=22 * SS)
            draw.arc(shifted_box, start=-90.0, end=end_deg, fill=(255, 16, 16, 255), width=14 * SS)

    if pts is not None:
        s_pts = [(p[0] - ox, p[1] - oy) for p in pts]
        draw.line(s_pts + [s_pts[0]], fill=(255, 255, 255, min(252, alpha_a)), width=12 * SS, joint="curve")
        draw.polygon(s_pts, fill=(255, 16, 16, alpha_a))

    smooth = layer.resize((rw, rh), Image.Resampling.LANCZOS)
    out = img.copy()
    out.paste(smooth, (rx0, ry0), smooth)
    return out


_OKANE_GRADE_CACHE: dict[int, tuple[object, Image.Image]] = {}


def _grade(img: Image.Image) -> Image.Image:
    graded = ImageEnhance.Color(ImageEnhance.Contrast(img).enhance(1.03)).enhance(1.03)
    return graded.filter(ImageFilter.UnsharpMask(radius=0.95, percent=52, threshold=4))


def _graded_source(raw: Image.Image, is_vid: bool) -> Image.Image:
    if is_vid:
        return _grade(raw)
    key = id(raw)
    if key in _OKANE_GRADE_CACHE:
        return _OKANE_GRADE_CACHE[key][1]
    graded = _grade(raw)
    if len(_OKANE_GRADE_CACHE) >= 24:
        _OKANE_GRADE_CACHE.pop(next(iter(_OKANE_GRADE_CACHE)))
    _OKANE_GRADE_CACHE[key] = (raw, graded)
    return graded


def _view_transform(raw_size: tuple[int, int], target_w: int, target_h: int, fx: float, fy: float,
                    fit_mode: str, move: str, u: float, is_video: bool, is_hook: bool) -> dict:
    """Exact bidirectional coordinate transform between normalized `raw` (`[0..1]`) and normalized `win` (`[0..1]`).
    Guarantees zero callout drift across zoom/pan/punch camera motion."""
    iw, ih = max(1, raw_size[0]), max(1, raw_size[1])
    t = ease(u)
    if fit_mode == "contain":
        zoom = 1.0 if move == "hold" else lerp(0.985, 1.035, t)
        scale = min(target_w / iw, target_h / ih) * zoom
        nw, nh = max(1.0, iw * scale), max(1.0, ih * scale)
        x_off = (target_w - nw) / 2.0
        # On Shot 0 (full 1080x1920), place horizontal card in the lower third (`0.78`) below the 5-row hook stack;
        # on body shots (1080x1350), place document in upper zone (`0.18`) above `y = 1015` captions.
        y_anchor = 0.78 if is_hook else 0.18
        y_off = clamp((target_h - nh) * y_anchor, 0.0, max(0.0, target_h - nh))
        return {
            "mode": "contain",
            "x_off": x_off, "y_off": y_off, "nw": nw, "nh": nh,
            "tw": float(target_w), "th": float(target_h), "iw": float(iw), "ih": float(ih),
        }

    z_hi = 1.05 if is_video else 1.085
    pan_amt = 0.022 if is_video else 0.04
    dx, dy = 0.0, 0.0
    if move == "hold":
        zoom = 1.00
    elif move == "push":
        zoom = lerp(1.00, z_hi, t)
    elif move == "pull":
        zoom = lerp(z_hi, 1.00, t)
    elif move == "punch":
        quick = clamp(u / 0.28)
        zoom = lerp(1.00, 1.15, 1.0 - (1.0 - quick) ** 2) + 0.02 * clamp((u - 0.28) / 0.72)
    elif move == "closeup":
        zoom = lerp(1.14, 1.22, t)
    elif move == "pan_right":
        zoom, dx = 1.04, lerp(-pan_amt, pan_amt, t)
    elif move == "pan_left":
        zoom, dx = 1.04, lerp(pan_amt, -pan_amt, t)
    elif move == "pan_up":
        zoom, dy = 1.04, lerp(pan_amt, -pan_amt, t)
    elif move == "pan_down":
        zoom, dy = 1.04, lerp(-pan_amt, pan_amt, t)
    else:
        zoom = lerp(1.00, z_hi, t)

    base_scale = max(target_w / iw, target_h / ih) * zoom
    cw = min(float(iw), target_w / base_scale)
    ch = min(float(ih), target_h / base_scale)
    cx = clamp(fx + dx) * max(0.0, iw - cw)
    cy = clamp(fy + dy) * max(0.0, ih - ch)
    return {
        "mode": "cover",
        "cx": cx, "cy": cy, "cw": cw, "ch": ch,
        "tw": float(target_w), "th": float(target_h), "iw": float(iw), "ih": float(ih),
    }


def _raw_to_win(pt: tuple[float, float], tf: dict) -> tuple[float, float]:
    ix, iy = pt
    if tf["mode"] == "contain":
        return ((tf["x_off"] + ix * tf["nw"]) / tf["tw"], (tf["y_off"] + iy * tf["nh"]) / tf["th"])
    return ((ix * tf["iw"] - tf["cx"]) / max(1e-6, tf["cw"]),
            (iy * tf["ih"] - tf["cy"]) / max(1e-6, tf["ch"]))


def _win_to_raw(pt: tuple[float, float], tf: dict) -> tuple[float, float]:
    wx, wy = pt
    if tf["mode"] == "contain":
        return ((wx * tf["tw"] - tf["x_off"]) / max(1.0, tf["nw"]),
                (wy * tf["th"] - tf["y_off"]) / max(1.0, tf["nh"]))
    return ((tf["cx"] + wx * tf["cw"]) / tf["iw"],
            (tf["cy"] + wy * tf["ch"]) / tf["ih"])


def _project_callouts(circle, arrow, space: str, tf_ref: dict, tf_cur: dict):
    """Project `circle` (`[cx, cy, rx, ry]`) & `arrow` (`[x1, y1, x2, y2]`) onto `win` at `tf_cur` with zero drift.
    - `space == "image"`: coordinates are normalized `[0..1]` on the source photo (`find/<k>-<n>.jpg`).
    - `space == "screen"` (default): coordinates are normalized `[0..1]` at mid-shot `u = 0.5` (`stills/shot-XX.jpg`),
      automatically anchored to the underlying document feature across the entire zoom/pan move."""
    p_circle, p_arrow = None, None
    to_raw = (lambda p: p) if space == "image" else (lambda p: _win_to_raw(p, tf_ref))

    if circle and len(circle) == 4:
        cx, cy, rx, ry = circle
        c_raw = to_raw((cx, cy))
        r_raw = to_raw((cx + rx, cy))
        b_raw = to_raw((cx, cy + ry))
        c_win = _raw_to_win(c_raw, tf_cur)
        r_win = _raw_to_win(r_raw, tf_cur)
        b_win = _raw_to_win(b_raw, tf_cur)
        p_circle = [c_win[0], c_win[1], abs(r_win[0] - c_win[0]), abs(b_win[1] - c_win[1])]

    if arrow and len(arrow) == 4:
        p1 = _raw_to_win(to_raw((arrow[0], arrow[1])), tf_cur)
        p2 = _raw_to_win(to_raw((arrow[2], arrow[3])), tf_cur)
        p_arrow = [p1[0], p1[1], p2[0], p2[1]]

    return p_circle, p_arrow


_OKANE_CONTAIN_CACHE: dict[tuple[int, int, int], tuple[object, Image.Image, Image.Image, int]] = {}


def _crop_box(raw: Image.Image, tf: dict, is_vid: bool = False) -> Image.Image:
    target_w, target_h = round(tf["tw"]), round(tf["th"])
    if tf["mode"] == "contain":
        ckey = (id(raw), target_w, target_h)
        if not is_vid and ckey in _OKANE_CONTAIN_CACHE:
            _, bg_base, fg_padded, pad_px = _OKANE_CONTAIN_CACHE[ckey]
            bg = bg_base.copy()
        else:
            bg = raw.resize((max(1, target_w // 10), max(1, target_h // 10)), Image.Resampling.BILINEAR)
            bg = bg.filter(ImageFilter.GaussianBlur(6))
            bg = ImageEnhance.Color(ImageEnhance.Brightness(bg.resize((target_w, target_h), Image.Resampling.BICUBIC)).enhance(0.24)).enhance(0.75)
            fg_graded = _graded_source(raw, is_vid).convert("RGBA")
            ImageDraw.Draw(fg_graded).rectangle((0, 0, fg_graded.width - 1, fg_graded.height - 1),
                                                outline=(255, 255, 255, 130), width=max(2, round(fg_graded.width / 420)))
            # Pre-bake soft drop-shadow around fg_graded once so per-frame sub-pixel EXTENT skips GaussianBlur(14)
            base_sc = max(0.1, min(target_w / max(1, raw.width), target_h / max(1, raw.height)))
            pad_px = max(24, round(38 / base_sc))
            blur_r = max(4, round(13 / base_sc))
            dx_s, dy_s = round(6 / base_sc), round(10 / base_sc)
            pw, ph_p = fg_graded.width + pad_px * 2, fg_graded.height + pad_px * 2
            sh = Image.new("RGBA", (pw, ph_p), (0, 0, 0, 0))
            ImageDraw.Draw(sh).rectangle(
                (pad_px + dx_s, pad_px + dy_s, pad_px + fg_graded.width + dx_s, pad_px + fg_graded.height + dy_s),
                fill=(0, 0, 0, 175),
            )
            fg_padded = sh.filter(ImageFilter.GaussianBlur(blur_r))
            fg_padded.alpha_composite(fg_graded, (pad_px, pad_px))
            if not is_vid:
                if len(_OKANE_CONTAIN_CACHE) >= 24:
                    _OKANE_CONTAIN_CACHE.pop(next(iter(_OKANE_CONTAIN_CACHE)))
                _OKANE_CONTAIN_CACHE[ckey] = (raw, bg, fg_padded, pad_px)
            bg = bg.copy()

        nw, nh = max(1.0, tf["nw"]), max(1.0, tf["nh"])
        x_off, y_off = tf["x_off"], tf["y_off"]
        iw, ih = max(1, raw.width), max(1, raw.height)
        extent = (
            pad_px - x_off * iw / nw,
            pad_px - y_off * ih / nh,
            pad_px + (target_w - x_off) * iw / nw,
            pad_px + (target_h - y_off) * ih / nh,
        )
        warped = fg_padded.transform((target_w, target_h), Image.Transform.EXTENT, extent, resample=Image.Resampling.BICUBIC)
        bg.paste(warped, (0, 0), warped)
        return bg

    cx, cy, cw, ch = tf["cx"], tf["cy"], tf["cw"], tf["ch"]
    if is_vid:
        cropped = raw.resize((target_w, target_h), Image.Resampling.BICUBIC, box=(cx, cy, cx + cw, cy + ch))
        return _grade(cropped)
    src_g = _graded_source(raw, False)
    return src_g.resize((target_w, target_h), Image.Resampling.LANCZOS, box=(cx, cy, cx + cw, cy + ch))


def _default_hook_stack(beat, release, okane_spec: dict) -> list[tuple[str, str]]:
    """Build 3–5 stacking rows for Shot 0 (`0.0s – 4.8s`)."""
    palette = (RED_COL, YEL_COL, WHT_COL, RED_COL, YEL_COL)
    raw_stack = okane_spec.get("stack")
    if isinstance(raw_stack, list) and raw_stack:
        items = []
        for idx, entry in enumerate(raw_stack):
            if isinstance(entry, (list, tuple)) and len(entry) == 2:
                col_key = str(entry[1]).lower()
                col = RED_COL if col_key in ("red", "r") else (YEL_COL if col_key in ("yellow", "y") else
                      (WHT_COL if col_key in ("white", "w") else entry[1]))
                items.append((str(entry[0]).strip(), col))
            else:
                items.append((str(entry).strip(), palette[idx % len(palette)]))
        return [it for it in items if it[0]]

    src = beat.headline or release.masthead or (beat.lines[0] if beat.lines else release.title)
    rows = [r.strip() for r in _clean_text(src).splitlines() if r.strip()]
    if len(rows) == 1 and len(rows[0]) > 8:
        s = rows[0]
        step = max(5, math.ceil(len(s) / 4))
        rows = [s[i:i + step] for i in range(0, len(s), step)]
    out = []
    for idx, r in enumerate(rows[:5]):
        col = RED_COL if any(w in r for w in ("絶対", "損", "危険", "ヤバ", "注意", "禁止", "罰金", "2026", "2027")) else (
            YEL_COL if (idx % 2 == 1 or any(ch.isdigit() for ch in r)) else WHT_COL
        )
        if idx == 0 and col == WHT_COL:
            col = RED_COL
        out.append((r, col))
    return out


def _render_okane_shot(sh: dict, t_local: float, s_dur: float, is_still: bool = False) -> Image.Image:
    ph = sh["photo"]
    u = clamp(t_local / max(0.15, s_dur))
    is_hook = sh["is_hook"]
    tw, th = (W, H) if is_hook else (W, UPPER_H)

    if getattr(ph, "footage", None) is not None:
        fr = ph.footage.at(t_local, s_dur)
        raw = fr if fr.mode == "RGB" else fr.convert("RGB")
        is_vid = True
    elif getattr(ph, "clip", None) is not None:
        fr = ph.clip.at(t_local)
        raw = fr if fr.mode == "RGB" else fr.convert("RGB")
        is_vid = True
    else:
        if hasattr(ph, "image"):
            raw = ph.image if ph.image.mode == "RGB" else ph.image.convert("RGB")
        else:
            raw = Image.open(ph).convert("RGB")
        is_vid = False

    tf_cur = _view_transform(raw.size, tw, th, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_vid, is_hook)
    tf_ref = _view_transform(raw.size, tw, th, sh["fx"], sh["fy"], sh["fit"], sh["move"], 0.5, is_vid, is_hook)
    win = _crop_box(raw, tf_cur, is_vid=is_vid)
    p_circle, p_arrow = _project_callouts(sh.get("circle"), sh.get("arrow"), sh.get("space", "screen"), tf_ref, tf_cur)
    ct = 1.0 if is_still else t_local
    cpulse = not is_still

    if is_hook:
        ref_c, ref_a = _project_callouts(sh.get("circle"), sh.get("arrow"), sh.get("space", "screen"), tf_ref, tf_ref)
        ys = []
        if ref_c and len(ref_c) == 4:
            ys += [(ref_c[1] - ref_c[3]) * H - 14, (ref_c[1] + ref_c[3]) * H + 14]
        if ref_a and len(ref_a) == 4:
            ys += [min(ref_a[1], ref_a[3]) * H - 20, max(ref_a[1], ref_a[3]) * H + 20]
        span = (max(0.0, min(ys)), min(float(H), max(ys))) if ys else None
        veil = _hook_top_veil()
        if span and (span[0] - 165) < (1755 - span[1]):
            veil = veil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        win.paste(veil, (0, 0), veil)
        win = _draw_callouts(win, p_circle, p_arrow, t_local=ct, pulse_ok=cpulse)
        if span:
            win.info["callout_y_span"] = span
        return win

    shade = _upper_foot_shade()
    win.paste(shade, (0, 0), shade)
    win = _draw_callouts(win, p_circle, p_arrow, t_local=ct, pulse_ok=cpulse)
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(win, (0, 0))
    return canvas


def _paint_okane_caption(frame: Image.Image, text: str, extra_reds: tuple[str, ...]) -> Image.Image:
    rows = _wrap_rows(text)
    if not rows:
        return frame
    blk = _caption_layer(rows, extra_reds)
    out = frame.copy()
    top_y = min(UPPER_H - blk.height - 10, max(720, CAPTION_Y - blk.height // 2))
    out.paste(blk, (0, top_y), blk)
    return out


def _resolve_move(raw_move: str, cursor: int) -> str:
    key = (raw_move or "").strip().lower()
    if key in MOVE_ALIASES:
        return MOVE_ALIASES[key]
    return MOVES[cursor % len(MOVES)]


def _build_okane_timeline(beats, release, photos, intervals, captions):
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_okanes = extra.get("scene_okanes") or [None] * len(beats)

    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    line_intervals_by_beat = []

    for beat, (s_start, s_end) in zip(beats, intervals):
        bt = []
        for l_idx, ln in enumerate(beat.lines):
            n_ch = len(R.caption_chunks(ln))
            if total_chunks == len(captions) and total_chunks > 0:
                st = captions[cap_cursor].start
                en = captions[cap_cursor + n_ch - 1].end
                cap_cursor += n_ch
            else:
                dur = max(0.1, s_end - s_start)
                n_ln = max(1, len(beat.lines))
                st = s_start + dur * l_idx / n_ln
                en = s_start + dur * (l_idx + 1) / n_ln
            bt.append((st, en))
        line_intervals_by_beat.append(bt)

    shots = []
    photo_cursor = 0
    move_cursor = 0
    is_dict = isinstance(photos, dict)

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        bt = line_intervals_by_beat[b_idx]
        ok_spec = raw_okanes[b_idx] if b_idx < len(raw_okanes) and isinstance(raw_okanes[b_idx], dict) else {}
        callouts_list = ok_spec.get("callouts") if isinstance(ok_spec.get("callouts"), list) else []

        if is_dict:
            b_photos = list(photos.get(b_idx) or [])
        else:
            n_pics = max(1, getattr(beat, "pictures", 1))
            b_photos = list((photos or [])[photo_cursor:photo_cursor + n_pics])
            photo_cursor += n_pics
        if not b_photos:
            continue

        first_real_idx = next((idx for idx, cand in enumerate(b_photos) if not _is_diagram_photo(cand)), None)
        resolved_lines = [
            ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(bt)) else (p_i * len(bt) // len(b_photos))
            for p_i, ph in enumerate(b_photos)
        ]
        line_counts: dict[int, int] = {}
        for li_r in resolved_lines:
            line_counts[li_r] = line_counts.get(li_r, 0) + 1
        seen_per_line: dict[int, int] = {}

        for p_i, ph in enumerate(b_photos):
            ln_idx = resolved_lines[p_i]
            l_st, l_en = bt[ln_idx] if bt else (s_start, s_end)
            if ln_idx == 0:
                l_st = s_start
            cnt_ln = max(1, line_counts.get(ln_idx, 1))
            sub_i = seen_per_line.get(ln_idx, 0)
            seen_per_line[ln_idx] = sub_i + 1
            st = s_start if p_i == 0 else (l_st + max(0.0, l_en - l_st) * (sub_i / cnt_ln))
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.45)
            fit_m = getattr(ph, "fit", "cover") or "cover"
            mv = _resolve_move(getattr(ph, "move", ""), move_cursor)

            c_spec = callouts_list[p_i] if p_i < len(callouts_list) and isinstance(callouts_list[p_i], dict) else {}
            if _is_diagram_photo(ph) and not c_spec.get("allow_on_diagram"):
                circle = None
                arrow = None
            else:
                use_scene_fallback = (p_i == first_real_idx)
                circle = c_spec.get("circle") or (ok_spec.get("circle") if use_scene_fallback else None)
                arrow = c_spec.get("arrow") or (ok_spec.get("arrow") if use_scene_fallback else None)
            space = str(c_spec.get("space") or ok_spec.get("space") or "screen").strip().lower()
            if space not in ("screen", "image"):
                space = "screen"
            is_hook = (b_idx == 0 and p_i == 0)
            line_txt = beat.lines[min(len(beat.lines) - 1, max(0, ln_idx))] if beat.lines else ""
            ok_chunks = R._kagaku_v4_punch_chunks(line_txt) if line_txt else []
            chunk_txt = ok_chunks[0] if ok_chunks else line_txt

            shots.append({
                "start": st,
                "end": s_end,
                "photo": ph,
                "fx": float(fx),
                "fy": float(fy),
                "fit": fit_m,
                "move": mv,
                "is_hook": is_hook,
                "stack": _default_hook_stack(beat, release, ok_spec) if is_hook else [],
                "circle": circle,
                "arrow": arrow,
                "space": space,
                "caption_sample": chunk_txt,
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.15, shots[i + 1]["start"])
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots


def encode_okane(beats, release, photos, demo, intervals, captions, wav, out):
    from .clips import close_all as close_clips
    from .render import audio_cmd

    shots = _build_okane_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("okane frame requires at least 1 photo or video clip")

    extra_reds = tuple(getattr(release, "keywords", ()) or ())

    # Save cover.jpg from Shot 0 at mid-point with full stacked hook text + object-locked callouts
    sh0 = shots[0]
    d0 = max(0.2, sh0["end"] - sh0["start"])
    cov_bg = _render_okane_shot(sh0, d0 * 0.5, d0)
    cover = _paint_hook_stack(cov_bg, sh0["stack"], d0, instant=True)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    shot_idx = 0
    frame_index = 0

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            total_frames = math.ceil(duration * FPS)
            while frame_index < total_frames:
                moment = frame_index / FPS
                while shot_idx + 1 < len(shots) and moment >= shots[shot_idx]["end"]:
                    shot_idx += 1
                while cue + 1 < len(captions) and moment >= captions[cue].end:
                    cue += 1

                sh = shots[shot_idx]
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                frame = _render_okane_shot(sh, t_loc, s_dur)

                if sh["is_hook"] and sh["stack"]:
                    frame = _paint_hook_stack(frame, sh["stack"], t_loc, instant=False)
                elif captions:
                    cap_txt = ""
                    if cue and moment < captions[cue].start:
                        prev = cue - 1
                        if moment - captions[prev].end <= 0.24:
                            cap_txt = captions[prev].text
                    elif moment >= captions[cue].start - 0.03:
                        cap_txt = captions[cue].text
                    if cap_txt:
                        frame = _paint_okane_caption(frame, cap_txt, extra_reds)

                process.stdin.write(frame.tobytes())
                frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding okane video")


def stills_okane(beats, release, photos, out):
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fake_intervals = [(i * 8.0, (i + 1) * 8.0) for i in range(len(beats))]
    shots = _build_okane_timeline(beats, release, photos, fake_intervals, [])
    extra_reds = tuple(getattr(release, "keywords", ()) or ())

    tiles = []
    for idx, sh in enumerate(shots):
        s_dur = max(1.0, sh["end"] - sh["start"])
        # Sample at u = 0.5 with is_still=True so screen-space callouts match 1:1 with stills/shot-XX.jpg
        frame = _render_okane_shot(sh, s_dur * 0.5, s_dur, is_still=True)
        if sh["is_hook"] and sh["stack"]:
            frame = _paint_hook_stack(frame, sh["stack"], s_dur, instant=True)
        else:
            txt = sh.get("caption_sample", "")
            if txt:
                frame = _paint_okane_caption(frame, txt, extra_reds)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Khung 2 tầng @ensutoking + Khoanh đỏ bám vật thể & Chữ nổ xếp tầng (khung okane — Kênh 7)\n",
                                  encoding="utf-8")
