"""Channel 7 ("okane"): Viral Japanese Everyday Rules, Car/License & Money Lifehack Renderer (@ensutoking style).

Modeled 1:1 on @ensutoking (エンスト大王 · 1.1M–8.3M views across 60s & long-form):
- Shot 0 (`0.0s – ~3.8s`): Full-bleed `1080x1920` real everyday Japanese object/document macro shot + anti-aliased Red
  Arrow / Red Ellipse callout pointing directly at the key detail + 4–5 giant `MPLUS1p-Black` rows popping onto screen
  line-by-line (Red `#ff1e1e` / Yellow `#ffe600` / White `#ffffff` with `14px` black stroke).
- Shots 1..N (`~3.8s – 62s+`): Rapid `2.5–3.2s` cuts (`18–22` cuts per 60s) inside the upper `1080x1350` (`y = 0..1350`)
  frame with pure `#000000` black bottom (`y = 1350..1920`) keeping TikTok UI completely clear, optional Red Circle /
  Red Arrow callouts on key evidence shots, and giant `68–76px` `MPLUS1p-Black` 3-color inline captions (White + Yellow
  numbers/ranks + Red warning/rule keywords) centered at `y = 965`.
"""
from functools import lru_cache
import math
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
UPPER_H = 1350
CAPTION_Y = 965

BLACK_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUS1p-Black.ttf"
ROUNDED_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"

MOVES = ("push", "pull", "pan_right", "push", "pan_left", "pull", "pan_up", "push")
NO_HEAD_CHARS = set("んンっッー〜！？、。」』）ゃゅょャュョぁぃぅぇぉァィゥェォ")

RED_COL = "#ff2222"
YEL_COL = "#ffe600"
WHT_COL = "#ffffff"

RED_WORDS_DEFAULT = (
    "絶対に", "絶対", "大損", "激ヤバ", "超ヤバい", "ヤバい", "詐欺", "ニセ", "危険", "要注意", "注意",
    "違反", "免停", "取消", "失効", "紛失", "再発行", "警察庁", "警視庁", "警察", "総務省", "厚労省",
    "会社のルール", "法律の抜け穴", "覆面パトカー", "覆面", "NG", "落とし穴", "審査", "悪用",
)
YELLOW_REGEX = re.compile(
    r"(第[0-9０-９一二三四五六七八九十]+位"
    r"|中型車\([0-9.]+t\)|中型車（[0-9.]+t）|[0-9.]+t限定"
    r"|[0-9０-９]+(?:\.[0-9]+)?(?:万|千|億)?(?:円|桁目|桁|番目|回|年|ヶ月|か月|月|日|時間|分|秒|歳|%|％|パーセント|つ|選|個|倍|t|トン|キロ|km|m)?"
    r"|ゴールド免許|一発で|一発|ガラッと|無料|0円)"
)


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


@lru_cache(maxsize=32)
def font_black(size: int):
    for p in (BLACK_FONT_PATH, ROUNDED_FONT_PATH):
        if p.exists():
            return ImageFont.truetype(str(p), size)
    from . import render as R
    return R.face_of("Sans", size, True)


def _clean_text(text: str) -> str:
    lines = [r.strip().rstrip("。") for r in (text or "").strip().splitlines() if r.strip().rstrip("。")]
    return "\n".join(lines)


def _wrap_rows(text: str, max_chars_one: int = 11) -> tuple[str, ...]:
    """Wrap spoken phrase into 1 or 2 punchy balanced rows without splitting numbers or ん/っ/ー."""
    clean = _clean_text(text)
    if not clean:
        return ()
    if "\n" in clean:
        explicit = tuple(r.strip() for r in clean.splitlines() if r.strip())
        if len(explicit) <= 3:
            return explicit
    flat = clean.replace("\n", "")
    n = len(flat)
    if n <= max_chars_one:
        return (flat,)
    breaks = "、」』）！？〜はがをにでとのもへや"
    mid = n // 2
    best = None
    for off in range(min(7, mid)):
        for cand in (mid + off, mid - off):
            if 3 <= cand <= n - 3 and flat[cand] not in NO_HEAD_CHARS:
                if flat[cand - 1].isdigit() and flat[cand].isdigit():
                    continue
                if flat[cand - 1] in breaks:
                    best = cand
                    break
        if best is not None:
            break
    if best is None:
        best = mid
        while best < n - 2 and (flat[best] in NO_HEAD_CHARS or (flat[best - 1].isdigit() and flat[best].isdigit())):
            best += 1
    r1, r2 = flat[:best].strip().rstrip("、"), flat[best:].strip()
    return (r1, r2) if r1 and r2 else (flat,)


def _tokenize_3color(row: str, extra_reds: tuple[str, ...] = ()) -> list[tuple[str, str]]:
    """Split a single caption row into (substring, hex_color) spans using Red keywords & Yellow numbers/ranks."""
    reds = sorted(set(RED_WORDS_DEFAULT) | set(w for w in extra_reds if w), key=len, reverse=True)
    spans: list[tuple[int, int, str]] = []
    occupied = [False] * len(row)

    # 1. Match yellow ranks/numbers first or red warning keywords depending on priority:
    # Ranks like 第3位 are always Yellow; explicit Red warning words are Red.
    for m in YELLOW_REGEX.finditer(row):
        s, e = m.span()
        if s < e and not any(occupied[s:e]):
            spans.append((s, e, YEL_COL))
            for k in range(s, e):
                occupied[k] = True

    for kw in reds:
        start = 0
        while kw and True:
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
    """Render 1–2 rows of giant MPLUS1p-Black 3-color captions with thick 12px black outline + drop shadow."""
    max_len = max((len(r) for r in rows), default=1)
    size = 86 if max_len <= 9 else (80 if max_len <= 11 else (74 if max_len <= 13 else (66 if max_len <= 15 else 58)))
    font = font_black(size)
    while size > 44 and any(font.getlength(r) > 1010 for r in rows):
        size -= 2
        font = font_black(size)

    stroke = max(10, round(size * 0.155))
    line_step = size + 24
    block_h = line_step * len(rows) + 48
    layer = Image.new("RGBA", (W, block_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    for r_i, row in enumerate(rows):
        segs = _tokenize_3color(row, extra_reds)
        total_w = sum(font.getlength(t) for t, _ in segs)
        x0 = (W - total_w) / 2.0
        y_top = 20 + r_i * line_step

        # Pass 1: drop shadow + thick black outer stroke across full row so adjacent colored glyphs weld cleanly
        draw.text((x0, y_top + 6), row, font=font, fill=(0, 0, 0, 220),
                  stroke_width=stroke, stroke_fill=(0, 0, 0, 220))
        draw.text((x0, y_top), row, font=font, fill="#000000",
                  stroke_width=stroke, stroke_fill="#000000")

        # Pass 2: inner colored fills segment-by-segment
        cx = x0
        for seg_txt, col in segs:
            draw.text((cx, y_top), seg_txt, font=font, fill=col)
            cx += font.getlength(seg_txt)

    return layer


def _paint_hook_stack(base_rgb: Image.Image, stack_items: list[tuple[str, str]], shown_count: int) -> Image.Image:
    """Paint the 0.0s–3.8s line-by-line stacking headline rows (Red / Yellow / White, 118–132px, 16px stroke)."""
    if not stack_items or shown_count <= 0:
        return base_rgb
    max_len = max(len(t) for t, _ in stack_items)
    size = 132 if max_len <= 6 else (120 if max_len <= 7 else (108 if max_len <= 9 else 94))
    font = font_black(size)
    while size > 60 and any(font.getlength(t) > 1010 for t, _ in stack_items):
        size -= 3
        font = font_black(size)

    stroke = max(14, round(size * 0.155))
    step = size + 38
    n_total = len(stack_items)
    # Upper-center stack (`y = 260..1150`) leaving bottom `y = 1280..1760` completely open for the red arrow callout
    start_y = max(220, 670 - (n_total * step) // 2)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for idx in range(min(shown_count, n_total)):
        txt, col = stack_items[idx]
        tw = font.getlength(txt)
        x = (W - tw) / 2.0
        y = start_y + idx * step
        draw.text((x, y + 8), txt, font=font, fill=(0, 0, 0, 225),
                  stroke_width=stroke, stroke_fill=(0, 0, 0, 225))
        draw.text((x, y), txt, font=font, fill=col,
                  stroke_width=stroke, stroke_fill="#000000")

    out = base_rgb.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


def _draw_callouts(img: Image.Image, circle=None, arrow=None) -> Image.Image:
    """Draw 2x-supersampled anti-aliased Red Ellipse (`[cx, cy, rx, ry]`) and/or Red Block Arrow (`[x1, y1, x2, y2]`)
    using normalized [0..1] coordinates relative to `img.size`."""
    if not circle and not arrow:
        return img
    iw, ih = img.size
    SS = 2
    sw, sh = iw * SS, ih * SS
    layer = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    if circle and len(circle) == 4:
        cx, cy, rx, ry = circle
        box_out = (round((cx - rx) * sw), round((cy - ry) * sh), round((cx + rx) * sw), round((cy + ry) * sh))
        draw.ellipse(box_out, outline=(255, 255, 255, 250), width=22 * SS)
        draw.ellipse(box_out, outline=(255, 16, 16, 255), width=14 * SS)

    if arrow and len(arrow) == 4:
        x1, y1, x2, y2 = arrow[0] * sw, arrow[1] * sh, arrow[2] * sw, arrow[3] * sh
        dx, dy = x2 - x1, y2 - y1
        dist = max(1.0, math.hypot(dx, dy))
        ux, uy = dx / dist, dy / dist
        px, py = -uy, ux

        head_len = min(dist * 0.50, 84 * SS)
        shaft_half = 28 * SS
        head_half = 64 * SS
        bx, by = x2 - ux * head_len, y2 - uy * head_len

        pts = [
            (x1 + px * shaft_half, y1 + py * shaft_half),
            (bx + px * shaft_half, by + py * shaft_half),
            (bx + px * head_half, by + py * head_half),
            (x2, y2),
            (bx - px * head_half, by - py * head_half),
            (bx - px * shaft_half, by - py * shaft_half),
            (x1 - px * shaft_half, y1 - py * shaft_half),
        ]
        draw.line(pts + [pts[0]], fill=(255, 255, 255, 250), width=12 * SS, joint="curve")
        draw.polygon(pts, fill=(255, 16, 16, 255))

    smooth = layer.resize((iw, ih), Image.Resampling.LANCZOS)
    out = img.convert("RGBA")
    out.alpha_composite(smooth)
    return out.convert("RGB")


def _grade(img: Image.Image) -> Image.Image:
    return ImageEnhance.Color(ImageEnhance.Contrast(img).enhance(1.05)).enhance(1.06)


def _crop_box(raw: Image.Image, target_w: int, target_h: int, fx: float, fy: float, fit_mode: str,
              move: str, u: float, is_video: bool) -> Image.Image:
    t = ease(u)
    if fit_mode == "contain":
        bg = raw.resize((max(1, target_w // 12), max(1, target_h // 12)), Image.Resampling.BILINEAR)
        bg = bg.filter(ImageFilter.GaussianBlur(5))
        bg = ImageEnhance.Brightness(bg.resize((target_w, target_h), Image.Resampling.BICUBIC)).enhance(0.28)
        scale = min(target_w / max(1, raw.width), target_h / max(1, raw.height)) * lerp(0.98, 1.03, t)
        nw, nh = max(1, round(raw.width * scale)), max(1, round(raw.height * scale))
        fg = _grade(raw.resize((nw, nh), Image.Resampling.BICUBIC))
        # Place slightly higher inside upper box so y=965 caption sits below the main document lines
        y_off = max(0, min(target_h - nh, round((target_h - nh) * 0.36)))
        bg.paste(fg, ((target_w - nw) // 2, y_off))
        return bg

    z_hi = 1.05 if is_video else 1.085
    pan_amt = 0.022 if is_video else 0.04
    dx, dy = 0.0, 0.0
    if move == "push":
        zoom = lerp(1.00, z_hi, t)
    elif move == "pull":
        zoom = lerp(z_hi, 1.00, t)
    elif move == "pan_right":
        zoom, dx = 1.035, lerp(-pan_amt, pan_amt, t)
    elif move == "pan_left":
        zoom, dx = 1.035, lerp(pan_amt, -pan_amt, t)
    elif move == "pan_up":
        zoom, dy = 1.035, lerp(pan_amt, -pan_amt, t)
    else:
        zoom = lerp(1.00, z_hi, t)

    iw, ih = raw.size
    base_scale = max(target_w / max(1, iw), target_h / max(1, ih)) * zoom
    cw = min(iw, target_w / base_scale)
    ch = min(ih, target_h / base_scale)
    cx = clamp(fx + dx) * max(0.0, iw - cw)
    cy = clamp(fy + dy) * max(0.0, ih - ch)
    cropped = raw.resize((target_w, target_h), Image.Resampling.BICUBIC, box=(cx, cy, cx + cw, cy + ch))
    return _grade(cropped)


def _default_hook_stack(beat, release, okane_spec: dict) -> list[tuple[str, str]]:
    """Build 3–5 stacking rows for Shot 0 (`0.0s – 3.8s`)."""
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
        # Auto-split into 3-4 short vertical punch rows
        s = rows[0]
        step = max(5, math.ceil(len(s) / 4))
        rows = [s[i:i + step] for i in range(0, len(s), step)]
    out = []
    for idx, r in enumerate(rows[:5]):
        col = RED_COL if any(w in r for w in ("絶対", "損", "危険", "ヤバ", "注意", "禁止", "2026", "2027")) else (
            YEL_COL if (idx % 2 == 1 or any(ch.isdigit() for ch in r)) else WHT_COL
        )
        if idx == 0 and col == WHT_COL:
            col = RED_COL
        out.append((r, col))
    return out


def _render_okane_shot(sh: dict, t_local: float, s_dur: float) -> Image.Image:
    ph = sh["photo"]
    u = clamp(t_local / max(0.15, s_dur))
    is_hook = sh["is_hook"]
    tw, th = (W, H) if is_hook else (W, UPPER_H)

    if getattr(ph, "footage", None) is not None:
        raw = ph.footage.at(t_local, s_dur)
        win = _crop_box(raw, tw, th, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=True)
    elif getattr(ph, "clip", None) is not None:
        raw = ph.clip.at(t_local).convert("RGB")
        win = _crop_box(raw, tw, th, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=True)
    else:
        raw = ph.image.convert("RGB") if hasattr(ph, "image") else Image.open(ph).convert("RGB")
        win = _crop_box(raw, tw, th, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=False)

    if is_hook:
        # Slight top/mid contrast shade so stacked Red/Yellow text pops over bright paper
        win = ImageEnhance.Brightness(win).enhance(0.92)
        win = _draw_callouts(win, sh.get("circle"), sh.get("arrow"))
        return win

    win = _draw_callouts(win, sh.get("circle"), sh.get("arrow"))
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(win, (0, 0))
    return canvas


def _paint_okane_caption(frame: Image.Image, text: str, extra_reds: tuple[str, ...]) -> Image.Image:
    rows = _wrap_rows(text)
    if not rows:
        return frame
    blk = _caption_layer(rows, extra_reds)
    out = frame.copy()
    out.paste(blk, (0, CAPTION_Y - blk.height // 2), blk)
    return out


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

        for p_i, ph in enumerate(b_photos):
            ln_idx = ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(bt)) else (p_i * len(bt) // len(b_photos))
            st = s_start if p_i == 0 else bt[ln_idx][0]
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.45)
            fit_m = getattr(ph, "fit", "cover") or "cover"
            mv = ph.move if (getattr(ph, "move", "") in MOVES) else MOVES[move_cursor % len(MOVES)]

            c_spec = callouts_list[p_i] if p_i < len(callouts_list) and isinstance(callouts_list[p_i], dict) else {}
            circle = c_spec.get("circle") or (ok_spec.get("circle") if p_i == 0 else None)
            arrow = c_spec.get("arrow") or (ok_spec.get("arrow") if p_i == 0 else None)
            is_hook = (b_idx == 0 and p_i == 0)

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
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.15, shots[i + 1]["start"])
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots


def encode_okane(beats, release, photos, demo, intervals, captions, wav, out):
    from .chiri import _audio_cmd
    from .clips import close_all as close_clips

    shots = _build_okane_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("okane frame requires at least 1 photo or video clip")

    extra_reds = tuple(getattr(release, "keywords", ()) or ())

    # Save cover.jpg from Shot 0 with full stacked hook text + callouts
    sh0 = shots[0]
    d0 = max(0.2, sh0["end"] - sh0["start"])
    cov_bg = _render_okane_shot(sh0, d0 * 0.75, d0)
    cover = _paint_hook_stack(cov_bg, sh0["stack"], len(sh0["stack"]))
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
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
                    n_st = len(sh["stack"])
                    u_hook = clamp(t_loc / max(0.3, s_dur * 0.82))
                    shown = max(1, min(n_st, 1 + int(u_hook * n_st)))
                    frame = _paint_hook_stack(frame, sh["stack"], shown)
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
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fake_intervals = [(i * 8.0, (i + 1) * 8.0) for i in range(len(beats))]
    shots = _build_okane_timeline(beats, release, photos, fake_intervals, [])
    extra_reds = tuple(getattr(release, "keywords", ()) or ())

    sample_chunks = [R.caption_chunks(ln)[0] for b in beats for ln in b.lines]
    tiles = []
    for idx, sh in enumerate(shots):
        s_dur = max(1.0, sh["end"] - sh["start"])
        frame = _render_okane_shot(sh, s_dur * 0.55, s_dur)
        if sh["is_hook"] and sh["stack"]:
            frame = _paint_hook_stack(frame, sh["stack"], len(sh["stack"]))
        else:
            txt = sample_chunks[min(len(sample_chunks) - 1, idx)] if sample_chunks else ""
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
    (out / "edits.md").write_text("# Khung 2 tầng @ensutoking + Mũi tên đỏ & Chữ nổ xếp tầng (khung okane — Kênh 7)\n",
                                  encoding="utf-8")
