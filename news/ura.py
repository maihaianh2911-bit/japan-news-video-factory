"""Channel 5 ("ura"): Hidden Rules of Society & Wealth — Japanese 2D Satirical Manga Renderer.

Modeled on viral Japanese satirical wealth/society channels (e.g. makotosan1.2 / 社会の裏ルール):
- 100% full-bleed `1080x1920` (`9:16`) 2D Japanese satirical manga/anime cel-shaded panels (no top/bottom chrome bars).
- Dynamic camera motion on every cut (`push`, `pull`, `pan_up`, `pan_down`, `pan_left`, `pan_right`) plus subtle
  aged-paper cinema grain.
- Midpoint cliffhanger (`"bw_red"`) snaps the artwork to high-contrast gritty monochrome B&W with an impact zoom punch
  and micro-shake.
- Center-chest (`y ~ 1130`) heavy bold Mincho (`ShipporiMinchoB1-ExtraBold`) with VOICEVOX mora-synced left-to-right
  progressive character reveal in 5 dramatic modes:
    * `"normal"`: Pure white bold Mincho + 3px black stroke + soft dark drop-shadow aura.
    * `"red"`: Vivid crimson `#ff2a2a` bold Mincho + 3.5px black stroke + dark aura (0.0s hook & final punch).
    * `"bw_red"`: High-contrast B&W comic backdrop + punch-zoom + crimson `#ff2a2a` bold Mincho.
    * `"gold_box"`: Pre-drawn stacked semi-transparent dark charcoal strips hugging each row + warm golden outer glow
      (`#ffd84d`) + cream-white Mincho typing left-to-right across the strips.
    * `"red_box"`: Pre-drawn stacked semi-transparent dark charcoal strips hugging each row + crimson `#ff2e2e` Mincho
      typing left-to-right across the strips.
"""
from functools import lru_cache
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H, FPS = 1080, 1920, 30
MINCHO_BOLD_PATH = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"

# Precompute subtle comic-paper organic grain (1920x1080x1 int16) for fast per-frame compositing
_RNG = np.random.default_rng(2026121505)
_GRAIN = np.clip(np.round(_RNG.normal(0.0, 2.4, (H, W, 1))), -6, 6).astype(np.int16)

MOVES = ("push", "pan_down", "pull", "pan_right", "push", "pan_up", "pan_left", "pull")


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


@lru_cache(maxsize=24)
def font_mincho(size: int):
    if MINCHO_BOLD_PATH.exists():
        return ImageFont.truetype(str(MINCHO_BOLD_PATH), size)
    from . import render as R
    return R.face_of("Serif", size, True)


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


def _auto_mode_for_line(text: str, global_idx: int, total_lines: int) -> str:
    t = text or ""
    if any(k in t for k in ("本当に怖いのは", "本当に残酷なのは", "ここからが地獄", "ここからだ")):
        return "bw_red"
    if global_idx == 0 or global_idx == total_lines - 1:
        return "red"
    if any(k in t for k in ("裏ルール", "暗黙のルール", "都合がいい", "足をみんなで引っ張", "全員で同じ泥沼")):
        return "red_box"
    if any(k in t for k in ("カラクリ", "順番", "最後に残った利益", "資産と知識", "仕組みを持つ側")):
        return "gold_box"
    return "normal"


def _wrap_ura_rows(text: str) -> tuple[str, ...]:
    """Wrap spoken sentence into 2–3 balanced center-chest rows (~11–15 chars per row)."""
    clean = (text or "").strip()
    if not clean:
        return ()
    if "\n" in clean:
        return tuple(r.strip() for r in clean.splitlines() if r.strip())[:3]
    n = len(clean)
    if n <= 14:
        return (clean,)
    breaks = "、。」』）はがをにでとのもへや"
    if n <= 29:
        mid = n // 2
        best = mid
        for off in range(7):
            for cand in (mid + off, mid - off):
                if 3 < cand < n - 3 and clean[cand - 1] in breaks:
                    best = cand
                    break
            if best != mid:
                break
        return (clean[:best], clean[best:])
    # 3 rows for longer sentences (30..46 chars)
    t1, t2 = n // 3, (2 * n) // 3
    b1, b2 = t1, t2
    for off in range(6):
        for cand in (t1 + off, t1 - off):
            if 3 < cand < t2 - 3 and clean[cand - 1] in breaks:
                b1 = cand
                break
        if b1 != t1:
            break
    for off in range(6):
        for cand in (t2 + off, t2 - off):
            if b1 + 3 < cand < n - 3 and clean[cand - 1] in breaks:
                b2 = cand
                break
        if b2 != t2:
            break
    return (clean[:b1], clean[b1:b2], clean[b2:])


_PANEL_CACHE: dict[tuple, tuple[Image.Image, Image.Image]] = {}


def _load_oversized_panel(source, fx: float, fy: float) -> tuple[Image.Image, Image.Image]:
    """Pre-trim any outer comic border and scale panel to 1.20x full-bleed 9:16 (1296x2304) in warm color & gritty B&W."""
    key = (id(source) if isinstance(source, Image.Image) else str(source), round(fx, 3), round(fy, 3))
    if key in _PANEL_CACHE:
        return _PANEL_CACHE[key]
    tw, th = int(W * 1.20), int(H * 1.20)
    raw = source.convert("RGB") if isinstance(source, Image.Image) else Image.open(source).convert("RGB")
    rw, rh = raw.size
    mx, my = round(rw * 0.045), round(rh * 0.045)
    src = raw.crop((mx, my, rw - mx, rh - my))
    sw, sh = src.size
    scale = max(tw / max(1, sw), th / max(1, sh))
    nw, nh = max(tw, round(sw * scale)), max(th, round(sh * scale))
    scaled = src.resize((nw, nh), Image.Resampling.LANCZOS)
    ox = int(round((nw - tw) * clamp(fx)))
    oy = int(round((nh - th) * clamp(fy)))
    cropped = scaled.crop((ox, oy, ox + tw, oy + th))
    # Slightly enrich comic ink contrast
    color_img = ImageEnhance.Contrast(cropped).enhance(1.05)
    # Gritty dramatic monochrome version for midpoint cliffhanger
    gray = ImageOps.grayscale(cropped)
    bw_img = ImageEnhance.Contrast(gray).enhance(1.28).convert("RGB")
    if len(_PANEL_CACHE) >= 32:
        _PANEL_CACHE.pop(next(iter(_PANEL_CACHE)))
    _PANEL_CACHE[key] = (color_img, bw_img)
    return color_img, bw_img


def _render_panel_motion(source, fx: float, fy: float, move: str, u: float,
                         bw: bool = False, t_local: float = 0.0) -> Image.Image:
    color_img, bw_img = _load_oversized_panel(source, fx, fy)
    src = bw_img if bw else color_img
    sw, sh = src.size  # 1296 x 2304
    ez = ease(u)

    if bw:
        # Snappy impact punch-in + subtle micro-shake in first 0.24s
        zoom = lerp(1.04, 1.17, clamp(u * 1.35))
        shake_amp = max(0.0, (0.24 - t_local) / 0.24) * 11.0
        jx = math.sin(t_local * 68.0) * shake_amp
        jy = math.cos(t_local * 54.0) * shake_amp
        cx, cy = sw * 0.5 + jx, sh * 0.48 + jy
    elif move == "push":
        zoom = lerp(1.01, 1.14, ez)
        cx, cy = sw * 0.5, lerp(sh * 0.49, sh * 0.46, ez)
    elif move == "pull":
        zoom = lerp(1.14, 1.01, ez)
        cx, cy = sw * 0.5, lerp(sh * 0.46, sh * 0.50, ez)
    elif move == "pan_down":
        zoom = 1.08
        cx, cy = sw * 0.5, lerp(sh * 0.44, sh * 0.56, ez)
    elif move == "pan_up":
        zoom = 1.08
        cx, cy = sw * 0.5, lerp(sh * 0.56, sh * 0.44, ez)
    elif move == "pan_right":
        zoom = 1.09
        cx, cy = lerp(sw * 0.45, sw * 0.55, ez), sh * 0.49
    else:  # pan_left
        zoom = 1.09
        cx, cy = lerp(sw * 0.55, sw * 0.45, ez), sh * 0.49

    cw = W / zoom * 1.20
    ch = H / zoom * 1.20
    x0 = clamp(cx - cw * 0.5, 0.0, sw - cw)
    y0 = clamp(cy - ch * 0.5, 0.0, sh - ch)
    patch = src.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.Resampling.BILINEAR)

    arr = np.array(patch, dtype=np.int16)
    # Subtle center-chest readability vignette + faint comic-paper grain
    grained = np.clip(arr + _GRAIN, 0, 255).astype(np.uint8)
    return Image.fromarray(grained, mode="RGB")


@lru_cache(maxsize=128)
def _layout_metrics(rows: tuple[str, ...]) -> tuple[int, int, tuple[float, ...]]:
    probe = ImageDraw.Draw(Image.new("RGBA", (16, 16)))
    size = 54
    while size > 36:
        f = font_mincho(size)
        if max(probe.textlength(r, font=f) for r in rows) <= 936:
            break
        size -= 2
    f = font_mincho(size)
    widths = tuple(probe.textlength(r, font=f) for r in rows)
    line_h = round(size * 1.46)
    return size, line_h, widths


def _paint_ura_subtitle(frame_rgb: Image.Image, rows: tuple[str, ...], mode: str, reveal_share: float) -> Image.Image:
    if not rows or reveal_share <= 0.001:
        return frame_rgb

    size, line_h, widths = _layout_metrics(rows)
    fs = font_mincho(size)
    band_h = 340
    y_band_top = 970  # center around y = 1140 (~59% height, matching makotosan1.2)
    cy0 = (band_h // 2) - round((len(rows) - 1) * line_h * 0.5)

    has_box = mode in ("gold_box", "red_box")
    is_red = mode in ("red", "bw_red", "red_box")
    is_gold = mode == "gold_box"

    # Base shadow/glow layer + crisp foreground glyph layer
    box_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    glow_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    fg_layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))

    db = ImageDraw.Draw(box_layer, "RGBA")
    dg = ImageDraw.Draw(glow_layer, "RGBA")
    df = ImageDraw.Draw(fg_layer, "RGBA")

    if has_box:
        # Pre-drawn stacked semi-transparent dark charcoal strips visible immediately on the line
        box_h = round(size * 1.24)
        for idx, rw in enumerate(widths):
            yc = cy0 + idx * line_h
            pad_x = 22
            x0 = round(W * 0.5 - rw * 0.5 - pad_x)
            x1 = round(W * 0.5 + rw * 0.5 + pad_x)
            db.rectangle((x0, yc - box_h // 2, x1, yc + box_h // 2), fill=(8, 8, 11, 208))

    total_chars = max(1, sum(len(r) for r in rows))
    revealed = clamp(reveal_share) * total_chars
    g_idx = 0

    for idx, (row, rw) in enumerate(zip(rows, widths)):
        yc = cy0 + idx * line_h
        cx = W * 0.5 - rw * 0.5
        for ch in row:
            cw = df.textlength(ch, font=fs)
            alpha = 1.0 if reveal_share >= 0.999 else clamp((revealed - g_idx) / 1.15)
            if alpha > 0.01:
                ez = ease(alpha)
                a255 = int(255 * ez)
                px = cx + cw * 0.5
                if is_gold:
                    dg.text((px, yc), ch, font=fs, fill=(255, 214, 74, int(235 * ez)), anchor="mm",
                            stroke_width=6, stroke_fill=(255, 200, 45, int(185 * ez)))
                    df.text((px, yc), ch, font=fs, fill=(255, 253, 244, a255), anchor="mm",
                            stroke_width=2, stroke_fill=(20, 16, 8, int(230 * ez)))
                elif is_red:
                    dg.text((px, yc + 2), ch, font=fs, fill=(0, 0, 0, int(230 * ez)), anchor="mm",
                            stroke_width=7, stroke_fill=(0, 0, 0, int(210 * ez)))
                    df.text((px, yc), ch, font=fs, fill=(255, 42, 42, a255), anchor="mm",
                            stroke_width=3, stroke_fill=(10, 4, 4, int(245 * ez)))
                else:
                    dg.text((px, yc + 2), ch, font=fs, fill=(0, 0, 0, int(225 * ez)), anchor="mm",
                            stroke_width=7, stroke_fill=(0, 0, 0, int(205 * ez)))
                    df.text((px, yc), ch, font=fs, fill=(255, 255, 255, a255), anchor="mm",
                            stroke_width=3, stroke_fill=(10, 10, 14, int(245 * ez)))
            cx += cw
            g_idx += 1

    glow_blurred = glow_layer.filter(ImageFilter.GaussianBlur(radius=4.5 if is_gold else 5.5))
    sub_patch = frame_rgb.crop((0, y_band_top, W, y_band_top + band_h)).convert("RGBA")
    if has_box:
        sub_patch = Image.alpha_composite(sub_patch, box_layer)
    sub_patch = Image.alpha_composite(sub_patch, glow_blurred)
    sub_patch = Image.alpha_composite(sub_patch, fg_layer)

    out = frame_rgb.copy()
    out.paste(sub_patch.convert("RGB"), (0, y_band_top))
    return out


def _build_ura_timeline(beats, release, photos, intervals, captions):
    """Map every picture and caption chunk across the story to its visual panel, camera move, and subtitle mode."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or [None] * len(beats)

    # Map each line -> caption index range
    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    total_lines = sum(len(b.lines) for b in beats)

    line_modes_by_cap = {}
    line_intervals_by_beat = []
    g_line = 0

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        u_spec = raw_ura[b_idx] if b_idx < len(raw_ura) and isinstance(raw_ura[b_idx], dict) else {}
        modes = u_spec.get("modes") or []
        bt = []
        for l_idx, ln in enumerate(beat.lines):
            mode = modes[l_idx] if l_idx < len(modes) and modes[l_idx] else _auto_mode_for_line(ln, g_line, total_lines)
            n_ch = len(R.caption_chunks(ln))
            if total_chunks == len(captions) and total_chunks > 0:
                st = captions[cap_cursor].start
                en = captions[cap_cursor + n_ch - 1].end
                for c_i in range(cap_cursor, cap_cursor + n_ch):
                    line_modes_by_cap[c_i] = mode
                cap_cursor += n_ch
            else:
                dur = max(0.1, s_end - s_start)
                n_ln = max(1, len(beat.lines))
                st = s_start + dur * l_idx / n_ln
                en = s_start + dur * (l_idx + 1) / n_ln
            bt.append((st, en, mode))
            g_line += 1
        line_intervals_by_beat.append(bt)

    # Build continuous visual shot segments from each scene's photos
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
        for p_i, ph in enumerate(b_photos):
            ln_idx = ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(bt)) else (p_i * len(bt) // len(b_photos))
            st = s_start if p_i == 0 else bt[ln_idx][0]
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.45)
            src_img = ph.image if hasattr(ph, "image") else ph.path
            mv = ph.move if (getattr(ph, "move", "") in MOVES) else MOVES[move_cursor % len(MOVES)]
            shots.append({
                "start": st,
                "end": s_end,
                "path": src_img,
                "fx": float(fx),
                "fy": float(fy),
                "move": mv,
            })
            move_cursor += 1

    for i in range(len(shots) - 1):
        shots[i]["end"] = max(shots[i]["start"] + 0.15, shots[i + 1]["start"])
    if shots:
        shots[0]["start"] = 0.0
        shots[-1]["end"] = intervals[-1][1]
    return shots, line_modes_by_cap


def encode_ura(beats, release, photos, demo, intervals, captions, wav, out):
    from .chiri import _audio_cmd
    from .clips import close_all as close_clips

    shots, line_modes_by_cap = _build_ura_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("ura frame requires at least 1 illustration panel")

    # Save cover.jpg from Shot 0 at full hook text reveal
    sh0 = shots[0]
    cov_bg = _render_panel_motion(sh0["path"], sh0["fx"], sh0["fy"], sh0["move"], 0.35, bw=False)
    cov_rows = _wrap_ura_rows(captions[0].text if captions else release.title)
    cov_mode = line_modes_by_cap.get(0, "red")
    cover = _paint_ura_subtitle(cov_bg, cov_rows, "red" if cov_mode == "bw_red" else cov_mode, 1.0)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    shot_idx = 0
    frame_index = 0
    fade = 0.14  # snappy comic cut transition

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            total_frames = math.ceil(duration * FPS)
            while frame_index < total_frames:
                moment = frame_index / FPS
                while shot_idx + 1 < len(shots) and moment >= shots[shot_idx]["end"]:
                    shot_idx += 1
                while cue + 1 < len(captions) and moment >= captions[cue].end:
                    cue += 1

                cap_txt, share, mode = "", 0.0, "normal"
                if captions:
                    if cue and moment < captions[cue].start:
                        shown = cue - 1
                        # Brief gap (<0.12s) holds completed text cleanly; longer pause clears
                        if moment - captions[shown].end <= 0.14:
                            cap_txt = captions[shown].text
                            share = 1.0
                            mode = line_modes_by_cap.get(shown, "normal")
                    else:
                        cap = captions[cue]
                        mode = line_modes_by_cap.get(cue, "normal")
                        if moment >= cap.start - 0.02:
                            cap_txt = cap.text
                            span = max(0.08, cap.end - cap.start)
                            u_cap = clamp((moment - cap.start + 0.04) / span)
                            share = _read_share(getattr(cap, "marks", ()), u_cap) if moment < cap.end else 1.0

                is_bw = (mode == "bw_red")
                sh = shots[shot_idx]
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                frame = _render_panel_motion(sh["path"], sh["fx"], sh["fy"], sh["move"],
                                             clamp(t_loc / s_dur), bw=is_bw, t_local=t_loc)
                if shot_idx > 0 and t_loc < fade and not is_bw:
                    psh = shots[shot_idx - 1]
                    pdur = max(0.2, psh["end"] - psh["start"])
                    pframe = _render_panel_motion(psh["path"], psh["fx"], psh["fy"], psh["move"],
                                                  clamp((moment - psh["start"]) / pdur), bw=False)
                    frame = Image.blend(pframe, frame, ease(t_loc / fade))

                if cap_txt:
                    frame = _paint_ura_subtitle(frame, _wrap_ura_rows(cap_txt), mode, share)

                if duration - moment < 0.55:
                    edge = ease(max(0.0, (duration - moment) / 0.55))
                    frame = Image.blend(Image.new("RGB", (W, H), (8, 8, 10)), frame, edge)

                process.stdin.write(frame.tobytes())
                frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding ura video")


def stills_ura(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fake_intervals = [(i * 12.0, (i + 1) * 12.0) for i in range(len(beats))]
    shots, _ = _build_ura_timeline(beats, release, photos, fake_intervals, [])

    extra = getattr(release, "extra", None) or {}
    raw_ura = extra.get("scene_uras") or [None] * len(beats)
    all_lines = []
    total_lines = sum(len(b.lines) for b in beats)
    g_idx = 0
    for b_i, b in enumerate(beats):
        u_spec = raw_ura[b_i] if b_i < len(raw_ura) and isinstance(raw_ura[b_i], dict) else {}
        modes = u_spec.get("modes") or []
        for l_i, ln in enumerate(b.lines):
            m = modes[l_i] if l_i < len(modes) and modes[l_i] else _auto_mode_for_line(ln, g_idx, total_lines)
            all_lines.append((R.caption_chunks(ln)[0], m))
            g_idx += 1

    tiles = []
    for idx, sh in enumerate(shots):
        txt, mode = all_lines[min(len(all_lines) - 1, idx)] if all_lines else ("", "normal")
        bg = _render_panel_motion(sh["path"], sh["fx"], sh["fy"], sh["move"], 0.5, bw=(mode == "bw_red"), t_local=0.5)
        frame = _paint_ura_subtitle(bg, _wrap_ura_rows(txt), mode, 1.0)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Tranh truyện tranh châm biếm 9:16 — Quy luật ngầm xã hội (khung ura — Kênh 5)\n", encoding="utf-8")
