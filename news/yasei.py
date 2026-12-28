"""Channel 4 ("yasei"): Viral Japanese Animal & Deep-Sea Trivia Tsukkomi Renderer.

Modeled 1:1 on top-performing Japanese animal trivia / Kansai-tsukkomi TikTok channels:
- Pure `#000000` `1080x1920` (`9:16`) frame with an expanded central `1080x1020` (`y = 456..1476`, ~53% of screen)
  cinema moving-video window + crisp hairline border so horizontal `16:9` / `4:3` 4K wildlife & marine `.mp4` footage
  fills the eye razor-sharp without vertical over-zoom or cut-off heads/legs.
- Video-First (`80–95%+` real moving `.mp4` clips, `0.0s` hook strictly moving video, rare 4K photo fallback with
  subtle 3D depth/camera motion) + Cinema Wildlife Dehaze & UnsharpMask clarity grading.
- Rounded heavy Japanese TV-Variety Gothic (`MPLUSRounded1c-ExtraBold`, locked `62–74px`, `5px` outline + drop shadow)
  in a 2-zone comedic layout:
    * Top White (`#ffffff`, `y_center = 330`, right above `y = 456`): short 1–2 row conversational beats (`<= 12–13`
      chars/row) with automatic Aqua-Cyan (`#3df5ff`) & Coral-Red (`#ff5e5e`) number/keyword highlights.
    * Bottom Yellow (`#ffe600`, `y_center = 1600`, right below `y = 1476`): pops with a snappy `0.11s` bounce ONLY on
      twist reveals and Kansai-flavored tsukkomi punchlines while Top White holds the setup phrase above the video.
- Sharp cut ending on the final yellow punchline (no fade-to-black) for seamless TikTok loop replay.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

try:
    import numpy as np
except ImportError:
    np = None

W, H, FPS = 1080, 1920, 30
WIN_W, WIN_H = 1080, 880
WIN_TOP = 382
WIN_BOT = WIN_TOP + WIN_H  # 1262

YASEI_SAFE_CX = 540.0
YASEI_MAX_W = 700
TOP_TEXT_Y = 278
BOT_TEXT_Y = 1368

ROUNDED_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"
MOVES = ("push", "pan_right", "pull", "pan_left", "push", "pan_up", "pan_down", "pull")
MOVE_ALIASES = {
    "push": "push",
    "push-in": "push",
    "close-up": "push",
    "punch": "punch",
    "punch-in": "punch",
    "pull": "pull",
    "pull-back": "pull",
    "reveal": "pull",
    "pan_right": "pan_right",
    "pan-right": "pan_right",
    "pan_left": "pan_left",
    "pan-left": "pan_left",
    "pan_up": "pan_up",
    "rise": "pan_up",
    "pan_down": "pan_down",
    "fall": "pan_down",
    "hold": "hold",
}

AUTO_YELLOW_HINTS = (
    "気持ちえぇ", "やろな", "せえへん", "美容室", "反則やわ", "動けないように",
    "されるがまま", "意外とキレイ", "たまらん", "エグすぎ", "無理ゲー",
)
NO_HEAD_CHARS = set("んンっッー〜！？、。」』）ゃゅょャュョぁぃぅぇぉァィゥェォ")

# Inline TV-Variety highlight patterns for Top White setup captions
RED_ACCENT_RE = re.compile(r"(命がけ|凍え死\w*|猛毒|絶滅\w*|即死|破産\w*|危険|禁止)")
CYAN_ACCENT_RE = re.compile(
    r"(実はコイツら|なんと|たった\d+[頭匹個本秒分%％]?|"
    r"[約マイナス\-＋+]?\d[\d.,]*(?:億|万|千|百)?(?:分の\d+|本|頭|匹|個|倍|キロ|km|m|cm|mm|%|％|時間|分間|分|秒|年|歳|円|度|℃)?|"
    r"「[^」]{1,14}」)"
)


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


@lru_cache(maxsize=24)
def font_rounded(size: int):
    if ROUNDED_FONT_PATH.exists():
        return ImageFont.truetype(str(ROUNDED_FONT_PATH), size)
    from . import render as R
    return R.face_of("Sans", size, True)


def _clean_display_text(text: str) -> str:
    """Strip ONLY trailing sentence-end Japanese period 。/、 (preserve internal commas across pre-wrapped `\\n` boundaries!)."""
    collapsed = "".join(r.strip() for r in (text or "").strip().splitlines() if r.strip())
    return collapsed.rstrip("。、，")


def _find_natural_split(flat: str) -> int:
    """Find the most natural Japanese phrase boundary near the middle of `flat` without splitting inside words."""
    from .jp_wrap import split_balanced_rows
    rows = split_balanced_rows(flat, max_rows=2, max_chars_one=max(1, len(flat) - 1), target_max_chars=14)
    if len(rows) >= 2 and flat.startswith(rows[0]):
        return len(rows[0])
    return max(1, len(flat) // 2)


def _wrap_two_rows(text: str, max_chars_one: int = 13) -> tuple[str, ...]:
    """Wrap a short spoken phrase chunk into 1 or 2 punchy balanced rows (`<= 13` chars stays 1 bold row; 2 rows never strand `の` or eat commas)."""
    from .jp_wrap import split_balanced_rows
    clean = _clean_display_text(text)
    if not clean:
        return ()
    flat = clean.replace("\n", "")
    if len(flat) <= max_chars_one:
        return (flat,)
    rows = split_balanced_rows(
        flat,
        max_rows=2,
        max_chars_one=max_chars_one,
        target_max_chars=14,
        strip_comma_at_break=True,
    )
    return tuple(r for r in rows if r) or (flat,)


def _colorize_segments(row: str, base_colour: str, accent: bool) -> list[tuple[str, str]]:
    """Split one row into `(substring, hex_colour)` segments for TV-variety number/keyword highlighting."""
    if not accent:
        return [(row, base_colour)]
    spans = []
    for m in RED_ACCENT_RE.finditer(row):
        spans.append((m.start(), m.end(), "#ff5e5e"))
    for m in CYAN_ACCENT_RE.finditer(row):
        s, e = m.start(), m.end()
        if not any(not (e <= rs or s >= re_) for rs, re_, _ in spans):
            spans.append((s, e, "#3df5ff"))
    if not spans:
        return [(row, base_colour)]
    spans.sort(key=lambda x: x[0])
    out = []
    cur = 0
    for s, e, col in spans:
        if s > cur:
            out.append((row[cur:s], base_colour))
        out.append((row[s:e], col))
        cur = e
    if cur < len(row):
        out.append((row[cur:], base_colour))
    return out


@lru_cache(maxsize=512)
def _text_block(rows: tuple[str, ...], colour: str, accent: bool = False, safe_right: bool = True) -> Image.Image:
    """Pre-render a centered Safe-Zone 1- or 2-row MPLUSRounded1c-ExtraBold TV-Variety caption block (`cx = 540`, `x < 916`)."""
    max_len = max((len(r) for r in rows), default=1)
    size = 72 if max_len <= 9 else (66 if max_len <= 11 else (60 if max_len <= 13 else 54))
    if len(rows) >= 2:
        size = min(size, 64)
    max_w = YASEI_MAX_W
    font = font_rounded(size)
    while size > 36 and any(font.getlength(r) > max_w for r in rows):
        size -= 2
        font = font_rounded(size)

    line_step = size + 16
    block_h = line_step * len(rows) + 36
    ink = Image.new("RGBA", (W, block_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ink)
    y0 = 18 + size // 2
    for idx, row in enumerate(rows):
        cy = y0 + idx * line_step
        segs = _colorize_segments(row, colour, accent)
        total_w = sum(font.getlength(txt) for txt, _ in segs)
        cx_mid = YASEI_SAFE_CX
        x_cur = max(176.0, min(892.0 - total_w, cx_mid - total_w / 2.0))
        # Pass 1: thick black TV-Variety sticker stroke so adjacent segments join seamlessly
        for txt, _ in segs:
            w_seg = font.getlength(txt)
            draw.text((x_cur, cy), txt, font=font, fill="#000000", anchor="lm",
                      stroke_width=9, stroke_fill="#000000")
            x_cur += w_seg
        # Pass 2: crisp coloured fill on top
        x_cur = max(176.0, min(892.0 - total_w, cx_mid - total_w / 2.0))
        for txt, seg_col in segs:
            w_seg = font.getlength(txt)
            draw.text((x_cur, cy), txt, font=font, fill=seg_col, anchor="lm",
                      stroke_width=2, stroke_fill="#000000")
            x_cur += w_seg

    # Soft drop shadow for broadcast TV depth
    alpha = ink.getchannel("A")
    shadow_a = ImageChops.offset(alpha, 0, 5).filter(ImageFilter.GaussianBlur(4))
    layer = Image.new("RGBA", (W, block_h), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, block_h), (0, 0, 0, 225))
    layer.paste(shadow, (0, 0), shadow_a)
    layer.alpha_composite(ink)
    return layer


def _pop_scale(age: float) -> float:
    """Snappy 0.12s TV-Variety pop-in bounce for Kansai yellow tsukkomi punchlines (capped at 1.035x for Safe-Zone)."""
    if age < 0.0:
        return 1.0
    if age < 0.075:
        return lerp(0.88, 1.035, ease(age / 0.075))
    if age < 0.13:
        return lerp(1.035, 1.00, ease((age - 0.075) / 0.055))
    return 1.0


def _paint_yasei_texts(base_rgb: Image.Image, top_text: str, yellow_text: str, yellow_age: float = 1.0) -> Image.Image:
    out = base_rgb
    if top_text:
        t_rows = _wrap_two_rows(top_text)
        if t_rows:
            t_blk = _text_block(t_rows, "#ffffff", accent=True, safe_right=True)
            ty = max(184, min(WIN_TOP - 6 - t_blk.height, TOP_TEXT_Y - t_blk.height // 2))
            out.paste(t_blk, (0, ty), t_blk)
    if yellow_text:
        y_rows = _wrap_two_rows(yellow_text)
        if y_rows:
            y_blk = _text_block(y_rows, "#ffe600", accent=False, safe_right=True)
            sc = _pop_scale(yellow_age)
            if abs(sc - 1.0) > 0.004:
                nw, nh = max(1, round(y_blk.width * sc)), max(1, round(y_blk.height * sc))
                scaled = y_blk.resize((nw, nh), Image.Resampling.BICUBIC)
                ox = round(YASEI_SAFE_CX * (1.0 - sc))
                by = max(WIN_BOT + 6, min(1466 - nh, BOT_TEXT_Y - nh // 2))
                out.paste(scaled, (ox, by), scaled)
            else:
                by = max(WIN_BOT + 6, min(1464 - y_blk.height, BOT_TEXT_Y - y_blk.height // 2))
                out.paste(y_blk, (0, by), y_blk)
    return out


_CONTAIN_BG_CACHE: dict[int, tuple[object, Image.Image, Image.Image]] = {}
_YASEI_GRADE_CACHE: dict[int, tuple[object, Image.Image]] = {}


def _grade_vivid(img: Image.Image, is_video: bool = False) -> Image.Image:
    """Natural BBC/NHK Wildlife Clarity Grade: lifts dark shadows gently without plastic oversaturation or crunchy halos."""
    out = img
    if np is not None:
        arr = np.asarray(out, dtype=np.float32)
        lo = float(np.percentile(arr, 1.2))
        hi = float(np.percentile(arr, 99.4))
        if hi - lo > 38.0:
            lift_lo = min(lo * 0.55, 18.0)
            gain = min(1.10, 252.0 / max(130.0, hi - lift_lo))
            arr = np.clip((arr - lift_lo) * gain, 0.0, 255.0)
            out = Image.fromarray(arr.astype(np.uint8), mode="RGB")
    out = ImageEnhance.Contrast(out).enhance(1.04)
    out = ImageEnhance.Color(out).enhance(1.05)
    if is_video:
        return out.filter(ImageFilter.UnsharpMask(radius=0.95, percent=38, threshold=5))
    return out.filter(ImageFilter.UnsharpMask(radius=1.05, percent=52, threshold=4))


def _graded_static_yasei(raw: Image.Image) -> Image.Image:
    key = id(raw)
    if key in _YASEI_GRADE_CACHE:
        return _YASEI_GRADE_CACHE[key][1]
    graded = _grade_vivid(raw, is_video=False)
    if len(_YASEI_GRADE_CACHE) >= 24:
        _YASEI_GRADE_CACHE.pop(next(iter(_YASEI_GRADE_CACHE)))
    _YASEI_GRADE_CACHE[key] = (raw, graded)
    return graded


def _crop_window_motion(raw: Image.Image, fx: float, fy: float, fit_mode: str, move: str, u: float,
                        is_video: bool) -> Image.Image:
    """Render one `1080x1020` central cinema window frame with smooth sub-pixel camera motion."""
    t = ease(u)
    if fit_mode == "contain":
        key = id(raw)
        if not is_video and key in _CONTAIN_BG_CACHE:
            _, bg_base, fg_rgba = _CONTAIN_BG_CACHE[key]
            bg = bg_base.copy()
        else:
            bg = raw.resize((WIN_W // 10, WIN_H // 10), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(5))
            bg = ImageEnhance.Brightness(bg.resize((WIN_W, WIN_H), Image.Resampling.BICUBIC)).enhance(0.32)
            fg_src = _grade_vivid(raw, is_video=True) if is_video else _graded_static_yasei(raw)
            fg_rgba = fg_src.convert("RGBA")
            if not is_video:
                if len(_CONTAIN_BG_CACHE) >= 24:
                    _CONTAIN_BG_CACHE.pop(next(iter(_CONTAIN_BG_CACHE)))
                _CONTAIN_BG_CACHE[key] = (raw, bg, fg_rgba)
            bg = bg.copy()
        iw, ih = max(1, raw.width), max(1, raw.height)
        scale = min(WIN_W / iw, WIN_H / ih) * lerp(0.97, 1.025, t)
        nw, nh = max(1.0, iw * scale), max(1.0, ih * scale)
        x_off, y_off = (WIN_W - nw) * 0.5, (WIN_H - nh) * 0.5
        extent = (-x_off * iw / nw, -y_off * ih / nh, (WIN_W - x_off) * iw / nw, (WIN_H - y_off) * ih / nh)
        warped = fg_rgba.transform((WIN_W, WIN_H), Image.Transform.EXTENT, extent, resample=Image.Resampling.BICUBIC)
        bg.paste(warped, (0, 0), warped)
        return bg

    z_hi = 1.055 if is_video else 1.11
    pan_amt = 0.024 if is_video else 0.048
    dx, dy = 0.0, 0.0
    if move == "push":
        zoom = lerp(1.00, z_hi, t)
    elif move == "punch":
        quick = clamp(u * 3.6)
        zoom = lerp(1.00, z_hi + 0.04, quick * quick * (3.0 - 2.0 * quick))
    elif move == "pull":
        zoom = lerp(z_hi, 1.00, t)
    elif move == "pan_right":
        zoom, dx = 1.038, lerp(-pan_amt, pan_amt, t)
    elif move == "pan_left":
        zoom, dx = 1.038, lerp(pan_amt, -pan_amt, t)
    elif move == "pan_up":
        zoom, dy = 1.038, lerp(pan_amt, -pan_amt, t)
    elif move == "pan_down":
        zoom, dy = 1.038, lerp(-pan_amt, pan_amt, t)
    elif move == "hold":
        zoom = lerp(1.00, 1.028, t)
    else:
        zoom = lerp(1.00, z_hi, t)

    iw, ih = raw.size
    base_scale = max(WIN_W / max(1, iw), WIN_H / max(1, ih)) * zoom
    cw = min(iw, WIN_W / base_scale)
    ch = min(ih, WIN_H / base_scale)
    cx = clamp(fx + dx) * max(0.0, iw - cw)
    cy = clamp(fy + dy) * max(0.0, ih - ch)
    if is_video:
        cropped = raw.resize((WIN_W, WIN_H), Image.Resampling.LANCZOS, box=(cx, cy, cx + cw, cy + ch))
        return _grade_vivid(cropped, is_video=True)
    return _graded_static_yasei(raw).resize((WIN_W, WIN_H), Image.Resampling.LANCZOS, box=(cx, cy, cx + cw, cy + ch))


def _render_yasei_frame(sh: dict, t_local: float, s_dur: float) -> Image.Image:
    ph = sh["photo"]
    u = clamp(t_local / max(0.15, s_dur))
    if getattr(ph, "footage", None) is not None:
        raw = ph.footage.at(t_local, s_dur)
        win = _crop_window_motion(raw, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=True)
    elif getattr(ph, "clip", None) is not None:
        raw = ph.clip.at(t_local).convert("RGB")
        win = _crop_window_motion(raw, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=True)
    else:
        if hasattr(ph, "image"):
            if sh["fit"] == "contain":
                raw = ph.image if ph.image.mode == "RGB" else ph.image.convert("RGB")
            else:
                try:
                    from . import render as R
                    depth_move = {"push": "push-in", "pull": "pull-back", "pan_right": "pan-right",
                                  "pan_left": "pan-left", "pan_up": "rise", "pan_down": "fall",
                                  "punch": "punch-in"}.get(sh["move"], "push-in")
                    d_im = R.with_depth(ph, depth_move, ease(u))
                    raw = d_im if d_im.mode == "RGB" else d_im.convert("RGB")
                except Exception:
                    raw = ph.image if ph.image.mode == "RGB" else ph.image.convert("RGB")
        else:
            raw = Image.open(ph).convert("RGB")
        win = _crop_window_motion(raw, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=False)

    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(win, (0, WIN_TOP))
    # Subtle dark-silver cinema border lines separating dark deep-sea/night water cleanly from #000000 bars
    draw = ImageDraw.Draw(canvas)
    draw.line([(0, WIN_TOP - 1), (W, WIN_TOP - 1)], fill=(44, 50, 62), width=2)
    draw.line([(0, WIN_BOT), (W, WIN_BOT)], fill=(44, 50, 62), width=2)
    return canvas


def _is_yellow_line(text: str, explicit_flag: bool, allow_auto: bool = True) -> bool:
    if explicit_flag:
        return True
    if not allow_auto:
        return False
    t = text or ""
    return any(h in t for h in AUTO_YELLOW_HINTS)


def _expand_short_cues(captions, cap_is_yellow: dict):
    """Split >26-char non-yellow spoken chunks into 2 complete clauses so setups stay readable without fragmentary chopping."""
    from .voice import Caption
    cues = []
    cue_yellow = {}
    for c_i, cap in enumerate(captions):
        is_yel = cap_is_yellow.get(c_i, False)
        clean = _clean_display_text(cap.text).replace("\n", "")
        if not is_yel and len(clean) > 26 and (cap.end - cap.start) >= 1.4:
            sp = _find_natural_split(clean)
            p1, p2 = clean[:sp].strip().rstrip("、"), clean[sp:].strip()
            if len(p1) >= 4 and len(p2) >= 4:
                mid_t = cap.start + (cap.end - cap.start) * (len(p1) / max(1, len(p1) + len(p2)))
                idx0 = len(cues)
                cues.append(Caption(cap.start, mid_t, p1, ()))
                cue_yellow[idx0] = False
                idx1 = len(cues)
                cues.append(Caption(mid_t, cap.end, p2, ()))
                cue_yellow[idx1] = False
                continue
        idx = len(cues)
        cues.append(cap)
        cue_yellow[idx] = is_yel
    return cues, cue_yellow


def _build_yasei_timeline(beats, release, photos, intervals, captions):
    """Map every visual pick and VOICEVOX caption chunk to shots and `(top_white, bottom_yellow, yellow_start)` states."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_yasei = extra.get("scene_yaseis") or [None] * len(beats)
    line_yellows = extra.get("line_yellows") or []
    has_any_explicit = any(any(row) for row in line_yellows) or any(
        isinstance(sp, dict) and sp.get("modes") for sp in raw_yasei
    )

    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)

    raw_is_yellow = {}
    line_intervals_by_beat = []

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        y_spec = raw_yasei[b_idx] if b_idx < len(raw_yasei) and isinstance(raw_yasei[b_idx], dict) else {}
        modes = y_spec.get("modes") or []
        b_yel = line_yellows[b_idx] if b_idx < len(line_yellows) else ()
        bt = []
        for l_idx, ln in enumerate(beat.lines):
            explicit_y = (
                (l_idx < len(b_yel) and bool(b_yel[l_idx]))
                or (l_idx < len(modes) and modes[l_idx] == "yellow")
            )
            is_yel = _is_yellow_line(ln, explicit_y, allow_auto=not has_any_explicit)
            n_ch = len(R.caption_chunks(ln))
            if total_chunks == len(captions) and total_chunks > 0:
                st = captions[cap_cursor].start
                en = captions[cap_cursor + n_ch - 1].end
                for c_i in range(cap_cursor, cap_cursor + n_ch):
                    raw_is_yellow[c_i] = is_yel
                cap_cursor += n_ch
            else:
                dur = max(0.1, s_end - s_start)
                n_ln = max(1, len(beat.lines))
                st = s_start + dur * l_idx / n_ln
                en = s_start + dur * (l_idx + 1) / n_ln
            bt.append((st, en, is_yel))
        line_intervals_by_beat.append(bt)

    # Merge multi-chunk Yellow tsukkomi punchlines belonging to the same spoken line so the full 2-row Kansai punchline
    # slams onto the bottom zone in ONE unified comedic beat instead of flickering half-by-half.
    merged_caps = []
    merged_yel = {}
    raw_owner = {}
    cur_c = 0
    for b_idx2, beat2 in enumerate(beats):
        for l_idx2, ln2 in enumerate(beat2.lines):
            for _ in range(len(R.caption_chunks(ln2))):
                raw_owner[cur_c] = (b_idx2, l_idx2)
                cur_c += 1
    from .voice import Caption as _YCap
    c_idx = 0
    while c_idx < len(captions):
        is_y = raw_is_yellow.get(c_idx, False)
        own = raw_owner.get(c_idx)
        if is_y and own is not None:
            j_idx = c_idx + 1
            parts_t = [captions[c_idx].text]
            end_t = captions[c_idx].end
            while j_idx < len(captions) and raw_is_yellow.get(j_idx, False) and raw_owner.get(j_idx) == own:
                parts_t.append(captions[j_idx].text)
                end_t = captions[j_idx].end
                j_idx += 1
            out_i = len(merged_caps)
            merged_caps.append(_YCap(captions[c_idx].start, end_t, "".join(parts_t), ()))
            merged_yel[out_i] = True
            c_idx = j_idx
        else:
            out_i = len(merged_caps)
            merged_caps.append(captions[c_idx])
            merged_yel[out_i] = is_y
            c_idx += 1

    cues, cue_yellow = _expand_short_cues(merged_caps, merged_yel)

    # Precompute `(top_white, bot_yellow, yel_appear_time)` for every expanded cue
    cap_states = []
    held_top = ""
    active_yel_start = None
    for c_i, cap in enumerate(cues):
        if cue_yellow.get(c_i, False) and held_top:
            if active_yel_start is None:
                active_yel_start = cap.start
            cap_states.append((held_top, cap.text, active_yel_start))
        else:
            held_top = cap.text
            active_yel_start = None
            cap_states.append((cap.text, "", 0.0))

    # Build continuous visual shot segments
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
            l_st, l_en = bt[ln_idx][:2] if bt else (s_start, s_end)
            if ln_idx == 0:
                l_st = s_start
            cnt_ln = max(1, line_counts.get(ln_idx, 1))
            sub_i = seen_per_line.get(ln_idx, 0)
            seen_per_line[ln_idx] = sub_i + 1
            st = s_start if p_i == 0 else (l_st + max(0.0, l_en - l_st) * (sub_i / cnt_ln))
            # Head-safe default vertical focus (fy=0.34) prevents tall bird/animal necks & heads from being decapitated at WIN_TOP
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.34)
            fit_m = getattr(ph, "fit", "cover") or "cover"
            mv = _norm_move(getattr(ph, "move", ""), move_cursor)
            shots.append({
                "start": st,
                "end": s_end,
                "photo": ph,
                "fx": float(fx),
                "fy": float(fy),
                "fit": fit_m,
                "move": mv,
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.15, shots[i + 1]["start"])
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots, cues, cap_states


def _build_yasei_cover_texts(beats, release, cap_states) -> tuple[str, str]:
    """Build a complete high-CTR @animal_lovers2310 2-zone cover (Top White contrast hook + Bottom Yellow Kansai punchline)
    so cover.jpg never shows a truncated half-clause like 「フラミンゴは鮮やかな」."""
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        rows = [r.strip() for r in mh.splitlines() if r.strip()]
        if len(rows) >= 2:
            return rows[0], rows[1]
    top_cand = ""
    if beats and beats[0].lines:
        l0 = _clean_display_text(beats[0].lines[0]).replace("\n", "")
        if "、" in l0:
            p0, _, p1 = l0.partition("、")
            top_cand = p0.strip() if 10 <= len(p0.strip()) <= 24 else l0[:22]
        else:
            top_cand = l0[:22]
    yel_cand = next((yv for _, yv, _ in (cap_states or ()) if yv), "")
    if not yel_cand and beats:
        extra = getattr(release, "extra", None) or {}
        ly = extra.get("line_yellows") or []
        for bi, b in enumerate(beats):
            by = ly[bi] if bi < len(ly) else ()
            for li, ln in enumerate(b.lines):
                if li < len(by) and by[li]:
                    yel_cand = _clean_display_text(ln)
                    break
            if yel_cand:
                break
    if not top_cand:
        top_cand = cap_states[0][0] if cap_states else (getattr(release, "title", "") or "")[:22]
    return top_cand, yel_cand


def encode_yasei(beats, release, photos, demo, intervals, captions, wav, out):
    from .clips import close_all as close_clips
    from .render import audio_cmd

    shots, cues, cap_states = _build_yasei_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("yasei frame requires at least 1 video clip or photo")

    # Save high-CTR cover.jpg from Shot 0 with complete Top White contrast hook + Bottom Yellow Kansai punchline
    sh0 = shots[0]
    cov_bg = _render_yasei_frame(sh0, min(0.5, max(0.1, sh0["end"] - sh0["start"]) * 0.3),
                                 max(0.2, sh0["end"] - sh0["start"]))
    c_top, c_yel = _build_yasei_cover_texts(beats, release, cap_states)
    cover = _paint_yasei_texts(cov_bg, c_top, c_yel, yellow_age=1.0)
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
                while cue + 1 < len(cues) and moment >= cues[cue].end:
                    cue += 1

                top_txt, yel_txt, yel_t0 = "", "", 0.0
                if cap_states:
                    if cue and moment < cues[cue].start:
                        shown = cue - 1
                        hold_limit = 0.48 if cap_states[shown][1] else 0.28
                        if moment - cues[shown].end <= hold_limit:
                            top_txt, yel_txt, yel_t0 = cap_states[shown]
                    elif moment >= cues[cue].start - 0.03:
                        top_txt, yel_txt, yel_t0 = cap_states[cue]

                sh = shots[shot_idx]
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                frame = _render_yasei_frame(sh, t_loc, s_dur)
                if top_txt or yel_txt:
                    frame = _paint_yasei_texts(frame, top_txt, yel_txt, yellow_age=max(0.0, moment - yel_t0))

                process.stdin.write(frame.tobytes())
                frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding yasei video")


def stills_yasei(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fake_intervals = [(i * 10.0, (i + 1) * 10.0) for i in range(len(beats))]
    shots, _, _ = _build_yasei_timeline(beats, release, photos, fake_intervals, [])

    extra = getattr(release, "extra", None) or {}
    line_yellows = extra.get("line_yellows") or []
    sample_pairs_by_beat = []
    held = ""
    for b_i, b in enumerate(beats):
        b_yel = line_yellows[b_i] if b_i < len(line_yellows) else ()
        b_pairs = []
        for l_i, ln in enumerate(b.lines):
            is_y = _is_yellow_line(ln, l_i < len(b_yel) and bool(b_yel[l_i]))
            if is_y:
                chunk = _clean_display_text(ln)
            else:
                chunk = R.caption_chunks(ln)[0]
                clean = _clean_display_text(chunk).replace("\n", "")
                if len(clean) > 23:
                    chunk = clean[:_find_natural_split(clean)].strip().rstrip("、")
            if is_y and held:
                b_pairs.append((held, chunk))
            else:
                held = chunk
                b_pairs.append((chunk, ""))
        sample_pairs_by_beat.append(b_pairs)

    # Pair each shot with its corresponding scene & line caption (showing yellow punchlines on the sheet!)
    shot_labels = []
    is_dict = isinstance(photos, dict)
    p_cur = 0
    for b_i, b in enumerate(beats):
        b_photos = list(photos.get(b_i) or []) if is_dict else list((photos or [])[p_cur:p_cur + max(1, getattr(b, "pictures", 1))])
        if not is_dict:
            p_cur += max(1, getattr(b, "pictures", 1))
        b_pairs = sample_pairs_by_beat[b_i] if b_i < len(sample_pairs_by_beat) else [("", "")]
        for p_i, ph in enumerate(b_photos):
            ln_idx = ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(b_pairs)) else min(len(b_pairs) - 1, p_i)
            # If the next line before the next shot is a yellow punchline, preview the yellow punchline pair on this tile!
            pair = b_pairs[ln_idx]
            if not pair[1] and ln_idx + 1 < len(b_pairs) and b_pairs[ln_idx + 1][1]:
                pair = b_pairs[ln_idx + 1]
            shot_labels.append(pair)

    tiles = []
    for idx, sh in enumerate(shots):
        t_txt, y_txt = shot_labels[idx] if idx < len(shot_labels) else ("", "")
        s_dur = max(1.0, sh["end"] - sh["start"])
        bg = _render_yasei_frame(sh, min(1.0, s_dur * 0.4), s_dur)
        frame = _paint_yasei_texts(bg, t_txt, y_txt, yellow_age=1.0)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Khung Video Cinema 1080x1020 + Chữ Trắng/Cyan trên & Vàng nảy Kansai dưới (khung yasei — Kênh 4)\n",
                                  encoding="utf-8")
