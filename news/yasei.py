"""Channel 4 ("yasei"): Viral Japanese Animal & Deep-Sea Trivia Tsukkomi Renderer.

Modeled 1:1 on top-performing Japanese animal trivia / Kansai-tsukkomi TikTok channels:
- Pure `#000000` `1080x1920` (`9:16`) frame with a clean central `1080x876` (`5:4`, `y = 522..1398`) moving video window
  so horizontal `16:9` / `4:3` wildlife & marine `.mp4` footage stays razor-sharp without vertical over-zoom or cut-off
  heads/legs.
- Video-First (`80–95%+` real moving `.mp4` clips, `0.0s` hook strictly moving video, rare still 4K photo fallback only
  when no footage exists, e.g. a specific Guinness record archival shot) with subtle dynamic anti-duplicate lens drift
  (`1.00x -> 1.055x`) and vivid natural color pop.
- Rounded heavy Japanese Gothic (`MPLUSRounded1c-ExtraBold`, `60px`) in a 2-zone comedic layout:
    * Top White (`#ffffff`, `y_center = 416`, right above `y = 522`): 1–2 short conversational rows changing every
      ~1.8–2.5s in sync with `VOICEVOX:青山龍星`.
    * Bottom Yellow (`#ffe600`, `y_center = 1506`, right below `y = 1398`): normally pure black; pops ONLY on twist
      reveals and Kansai-flavored tsukkomi punchlines while Top White holds the setup phrase above the video.
- Sharp cut ending on the final yellow punchline (no fade-to-black) for seamless TikTok loop replay.
"""
from functools import lru_cache
import math
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
WIN_W, WIN_H = 1080, 876
WIN_TOP = 522
WIN_BOT = WIN_TOP + WIN_H  # 1398

TOP_TEXT_Y = 416
BOT_TEXT_Y = 1506

ROUNDED_FONT_PATH = Path(__file__).resolve().parent.parent / "fonts" / "MPLUSRounded1c-ExtraBold.ttf"
MOVES = ("push", "pan_right", "pull", "pan_left", "push", "pan_up", "pan_down", "pull")

AUTO_YELLOW_HINTS = (
    "気持ちえぇ", "やろな", "せえへん", "美容室", "反則やわ", "動けないように",
    "されるがまま", "意外とキレイ", "たまらん", "エグすぎ", "無理ゲー",
)
NO_HEAD_CHARS = set("んンっッー〜！？、。」』）ゃゅょャュョぁぃぅぇぉァィゥェォ")


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


@lru_cache(maxsize=24)
def font_rounded(size: int):
    if ROUNDED_FONT_PATH.exists():
        return ImageFont.truetype(str(ROUNDED_FONT_PATH), size)
    from . import render as R
    return R.face_of("Sans", size, True)


def _clean_display_text(text: str) -> str:
    """Strip trailing Japanese period 。 (variety/TikTok style keeps ？/！/〜 but never trailing 。)."""
    lines = [r.strip().rstrip("。") for r in (text or "").strip().splitlines() if r.strip().rstrip("。")]
    return "\n".join(lines)


def _wrap_two_rows(text: str, max_chars_one: int = 10) -> tuple[str, ...]:
    """Wrap a short spoken phrase chunk into 1 or 2 punchy balanced rows without splitting before ん/っ/ー."""
    clean = _clean_display_text(text)
    if not clean:
        return ()
    flat = clean.replace("\n", "")
    n = len(flat)
    if n <= max_chars_one:
        return (flat,)
    breaks = "、」』）！？〜はがをにでとのもへや"
    mid = n // 2
    best = None
    for off in range(min(7, mid)):
        for cand in (mid + off, mid - off):
            if 3 <= cand <= n - 3 and flat[cand] not in NO_HEAD_CHARS and flat[cand - 1] in breaks:
                best = cand
                break
        if best is not None:
            break
    if best is None:
        best = mid
        while best < n - 2 and flat[best] in NO_HEAD_CHARS:
            best += 1
    r1, r2 = flat[:best].strip().rstrip("、"), flat[best:].strip()
    return (r1, r2) if r1 and r2 else (flat,)


@lru_cache(maxsize=256)
def _text_block(rows: tuple[str, ...], colour: str) -> Image.Image:
    """Pre-render a big, punchy 1- or 2-row MPLUSRounded1c-ExtraBold caption block matching reference TV scale."""
    max_len = max((len(r) for r in rows), default=1)
    size = 72 if max_len <= 10 else (68 if max_len <= 12 else (62 if max_len <= 14 else (56 if max_len <= 16 else 50)))
    font = font_rounded(size)
    while size > 40 and any(font.getlength(r) > 990 for r in rows):
        size -= 2
        font = font_rounded(size)

    line_step = size + 16
    block_h = line_step * len(rows) + 28
    layer = Image.new("RGBA", (W, block_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx = W // 2
    y0 = 14 + size // 2
    for idx, row in enumerate(rows):
        cy = y0 + idx * line_step
        draw.text((cx, cy), row, font=font, fill=colour, anchor="mm",
                  stroke_width=2, stroke_fill="#000000")
    return layer


def _paint_yasei_texts(base_rgb: Image.Image, top_text: str, yellow_text: str) -> Image.Image:
    out = base_rgb
    if top_text:
        t_rows = _wrap_two_rows(top_text)
        if t_rows:
            t_blk = _text_block(t_rows, "#ffffff")
            out.paste(t_blk, (0, TOP_TEXT_Y - t_blk.height // 2), t_blk)
    if yellow_text:
        y_rows = _wrap_two_rows(yellow_text)
        if y_rows:
            y_blk = _text_block(y_rows, "#ffe600")
            out.paste(y_blk, (0, BOT_TEXT_Y - y_blk.height // 2), y_blk)
    return out


def _grade_vivid(img: Image.Image) -> Image.Image:
    return ImageEnhance.Color(ImageEnhance.Contrast(img).enhance(1.04)).enhance(1.06)


def _crop_window_motion(raw: Image.Image, fx: float, fy: float, fit_mode: str, move: str, u: float,
                        is_video: bool) -> Image.Image:
    """Render one `1080x876` central window frame with subtle anti-duplicate camera drift."""
    t = ease(u)
    if fit_mode == "contain":
        bg = raw.resize((WIN_W // 10, WIN_H // 10), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(4))
        bg = ImageEnhance.Brightness(bg.resize((WIN_W, WIN_H), Image.Resampling.BICUBIC)).enhance(0.36)
        scale = min(WIN_W / max(1, raw.width), WIN_H / max(1, raw.height)) * lerp(0.97, 1.02, t)
        nw, nh = max(1, round(raw.width * scale)), max(1, round(raw.height * scale))
        fg = _grade_vivid(raw.resize((nw, nh), Image.Resampling.BICUBIC))
        bg.paste(fg, ((WIN_W - nw) // 2, (WIN_H - nh) // 2))
        return bg

    # Video clips already have 1.06x overscan from Footage; still photos get slightly larger Ken Burns room
    z_hi = 1.05 if is_video else 1.09
    pan_amt = 0.022 if is_video else 0.045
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
    elif move == "pan_down":
        zoom, dy = 1.035, lerp(-pan_amt, pan_amt, t)
    else:
        zoom = lerp(1.00, z_hi, t)

    iw, ih = raw.size
    base_scale = max(WIN_W / max(1, iw), WIN_H / max(1, ih)) * zoom
    cw = min(iw, WIN_W / base_scale)
    ch = min(ih, WIN_H / base_scale)
    cx = clamp(fx + dx) * max(0.0, iw - cw)
    cy = clamp(fy + dy) * max(0.0, ih - ch)
    cropped = raw.resize((WIN_W, WIN_H), Image.Resampling.BICUBIC, box=(cx, cy, cx + cw, cy + ch))
    return _grade_vivid(cropped)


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
        raw = ph.image.convert("RGB") if hasattr(ph, "image") else Image.open(ph).convert("RGB")
        win = _crop_window_motion(raw, sh["fx"], sh["fy"], sh["fit"], sh["move"], u, is_video=False)

    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(win, (0, WIN_TOP))
    return canvas


def _is_yellow_line(text: str, explicit_flag: bool, allow_auto: bool = True) -> bool:
    if explicit_flag:
        return True
    if not allow_auto:
        return False
    t = text or ""
    return any(h in t for h in AUTO_YELLOW_HINTS)


def _build_yasei_timeline(beats, release, photos, intervals, captions):
    """Map every visual pick and VOICEVOX caption chunk to shots and (top_white, bottom_yellow) states."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_yasei = extra.get("scene_yaseis") or [None] * len(beats)
    line_yellows = extra.get("line_yellows") or []
    has_any_explicit = any(any(row) for row in line_yellows) or any(
        isinstance(sp, dict) and sp.get("modes") for sp in raw_yasei
    )

    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)

    cap_is_yellow = {}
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
                    cap_is_yellow[c_i] = is_yel
                cap_cursor += n_ch
            else:
                dur = max(0.1, s_end - s_start)
                n_ln = max(1, len(beat.lines))
                st = s_start + dur * l_idx / n_ln
                en = s_start + dur * (l_idx + 1) / n_ln
            bt.append((st, en, is_yel))
        line_intervals_by_beat.append(bt)

    # Precompute (top_white, bot_yellow) pair for every caption index
    cap_pairs = []
    held_top = ""
    for c_i, cap in enumerate(captions):
        if cap_is_yellow.get(c_i, False) and held_top:
            cap_pairs.append((held_top, cap.text))
        else:
            held_top = cap.text
            cap_pairs.append((cap.text, ""))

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
        for p_i, ph in enumerate(b_photos):
            ln_idx = ph.line if (getattr(ph, "line", -1) >= 0 and ph.line < len(bt)) else (p_i * len(bt) // len(b_photos))
            st = s_start if p_i == 0 else bt[ln_idx][0]
            fx, fy = ph.focus if getattr(ph, "focus", None) else (0.5, 0.5)
            fit_m = getattr(ph, "fit", "cover") or "cover"
            mv = ph.move if (getattr(ph, "move", "") in MOVES) else MOVES[move_cursor % len(MOVES)]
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
    return shots, cap_pairs


def encode_yasei(beats, release, photos, demo, intervals, captions, wav, out):
    from .chiri import _audio_cmd
    from .clips import close_all as close_clips

    shots, cap_pairs = _build_yasei_timeline(beats, release, photos, intervals, captions)
    if not shots:
        raise RuntimeError("yasei frame requires at least 1 video clip or photo")

    # Save cover.jpg from Shot 0 with opening top white hook text
    sh0 = shots[0]
    cov_bg = _render_yasei_frame(sh0, min(0.5, max(0.1, sh0["end"] - sh0["start"]) * 0.3),
                                 max(0.2, sh0["end"] - sh0["start"]))
    c_top, c_yel = cap_pairs[0] if cap_pairs else (release.title, "")
    cover = _paint_yasei_texts(cov_bg, c_top, c_yel)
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

                top_txt, yel_txt = "", ""
                if cap_pairs:
                    if cue and moment < captions[cue].start:
                        shown = cue - 1
                        if moment - captions[shown].end <= 0.28:
                            top_txt, yel_txt = cap_pairs[shown]
                    elif moment >= captions[cue].start - 0.03:
                        top_txt, yel_txt = cap_pairs[cue]

                sh = shots[shot_idx]
                s_dur = max(0.2, sh["end"] - sh["start"])
                t_loc = max(0.0, moment - sh["start"])
                frame = _render_yasei_frame(sh, t_loc, s_dur)
                if top_txt or yel_txt:
                    frame = _paint_yasei_texts(frame, top_txt, yel_txt)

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
    shots, _ = _build_yasei_timeline(beats, release, photos, fake_intervals, [])

    extra = getattr(release, "extra", None) or {}
    line_yellows = extra.get("line_yellows") or []
    sample_pairs = []
    held = ""
    for b_i, b in enumerate(beats):
        b_yel = line_yellows[b_i] if b_i < len(line_yellows) else ()
        for l_i, ln in enumerate(b.lines):
            chunk = R.caption_chunks(ln)[0]
            is_y = _is_yellow_line(ln, l_i < len(b_yel) and bool(b_yel[l_i]))
            if is_y and held:
                sample_pairs.append((held, chunk))
            else:
                held = chunk
                sample_pairs.append((chunk, ""))

    tiles = []
    for idx, sh in enumerate(shots):
        t_txt, y_txt = sample_pairs[min(len(sample_pairs) - 1, idx)] if sample_pairs else ("", "")
        s_dur = max(1.0, sh["end"] - sh["start"])
        bg = _render_yasei_frame(sh, min(1.0, s_dur * 0.4), s_dur)
        frame = _paint_yasei_texts(bg, t_txt, y_txt)
        frame.save(out / f"shot-{idx + 1:02}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows_n = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows_n * 730 + 10), (10, 10, 14))
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Khung Video giữa nền đen + Chữ Trắng trên / Vàng cà khịa dưới (khung yasei — Kênh 4)\n",
                                  encoding="utf-8")
