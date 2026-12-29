#!/usr/bin/env python3
"""Cloud Reup Localization Pipeline for 5 Japanese TikTok Reup Channels.

Self-contained cloud engine executed inside `.github/workflows/reup-video.yml` on Linux runners,
with pure-Python math/wrapping/validation helpers cleanly importable on Windows without heavy deps.

Modes:
  1. `transcribe` (~40-60s):
     - Optional `start_sec` .. `end_sec` trim
     - Extracts video metadata (rotation-aware width, height, fps, duration, has_audio)
     - Captures 4 inspection frames at 15%, 40%, 65%, 85% and renders `<job_id>_frames.jpg`
       (2x2 contact sheet with `y = 0..100%` horizontal pixel ruler ticks on every frame)
     - Transcribes speech via `faster-whisper` (`small`, CPU `int8`, VAD + word timestamps)
       into `<job_id>_transcript.json`

  2. `render` (~60-120s):
     - `audio_mode: "sub_vocal"` (Channels 1-3: US Drama, K-Drama, C-Drama):
       Keeps actors' emotional voices via Demucs `htdemucs --two-stems=vocals` (with timeout &
       automatic fallback to FFmpeg speech-band + mid-channel dialogue isolation) + mixes clean
       royalty-free BGM at `-26 dB`.
     - `audio_mode: "narration"` (Channel 4 `#映画解説` Movie Recap & Channel 5 Animal Rescue):
       Ducks ambient audio to `10-14%` (music-band attenuated), synthesizes Japanese narration via
       VOICEVOX (`青山龍星`), AivisSpeech (`aivis:まお/おちつき`), or `edge-tts`, aligns/paces video
       shots cleanly to narration, and mixes clean BGM.
     - Visual Framing & Hardsub Cleanup (`1080x1920`, `30fps`):
       Anti-fingerprint transforms (`speed_factor` 1.04, `edge_crop_factor` 1.04, subtle cinema
       color grade, optional `micro_cut` 0.15s at detected scene cuts), `crop_bottom_pct` zero-blur
       hardsub slicing, `mask_band: [y1_pct, y2_pct]` feathered dark cinema matte + underlying crush,
       `cinema_box` / `face_crop_4x3` (YuNet per-shot median face center X) / `vertical_cover` layouts.
     - TV-Broadcast Japanese Typography (ZERO blink, ZERO bounce):
       Top Hook Headline (`hook_lines` with `**keyword**` accent highlights at `y ~ 245..365` safely
       below TikTok search bar `y > 190`) + Timed Japanese Subtitles (`y ~ 1320..1440`, `x = 100..920`)
       wrapped via `news.jp_wrap` and rendered via `news.skia_text`.
     - Outputs `<job_id>_jp.mp4` (`1080x1920`, H.264 `crf 19`, AAC `192k`) + `<job_id>_sheet.jpg` (3x3).
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import wave
from io import BytesIO

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

CANVAS_W = 1080
CANVAS_H = 1920
OUT_FPS = 30

# Lower safe zone centered at exact cx = 540 (160 + 760/2 = 540) while keeping right edge x = 920 <= 920
# so TikTok right-side icons (x >= 935) NEVER cover subtitles!
SUB_STRIP_X = 160
SUB_STRIP_W = 760  # x = 160 .. 920 (cx = 540!)
SUB_STRIP_H = 280

JOB_ID_RE = re.compile(r"^[A-Za-z0-9._-]+$")
HIGHLIGHT_TOKEN_RE = re.compile(r"\*\*(.+?)\*\*")

# Hallucination phrases Whisper occasionally emits on pure instrumental music tails
WHISPER_HALLUCINATION_RE = re.compile(
    r"^(?:ご視聴ありがとうございました|チャンネル登録|Thank you for watching|Thanks for watching|"
    r"Subtitles by .*|Amara\.org.*|MBC뉴스.*|시청해 주셔서 감사합니다.*|字幕.*|请不吝点赞.*)$",
    re.IGNORECASE,
)

CHANNEL_DEFAULTS: dict[int, dict] = {
    1: {
        "name": "Reup 1 Phim Mỹ",
        "audio_mode": "sub_vocal",
        "bgm": "satie-gnossienne-1.ogg",
        "bgm_db": -26.0,
        "hook_accent_color": "#FFD43B",
        "font_style": "gothic",
    },
    2: {
        "name": "Reup 2 Phim Hàn",
        "audio_mode": "sub_vocal",
        "bgm": "satie-gymnopedie-3.mp3",
        "bgm_db": -26.0,
        "hook_accent_color": "#FF7597",
        "font_style": "gothic",
    },
    3: {
        "name": "Reup 3 Phim Trung",
        "audio_mode": "sub_vocal",
        "bgm": "owner-flute-1-long.mp3",
        "bgm_db": -26.0,
        "hook_accent_color": "#FFD43B",
        "font_style": "gothic",
    },
    4: {
        "name": "Reup 4 Tóm Tắt Phim Lẻ (#映画解説)",
        "audio_mode": "narration",
        "bgm": "kagaku-scifi-tension.mp3",
        "bgm_db": -23.5,
        "ambient_duck_pct": 0.12,
        "speaker": "青山龍星",
        "voice_speed": 1.14,
        "hook_accent_color": "#FF4D4D",
        "font_style": "gothic",
    },
    5: {
        "name": "Reup 5 Giải Cứu Động Vật",
        "audio_mode": "narration",
        "bgm": "bach-prelude-c-warm.mp3",
        "bgm_db": -23.0,
        "ambient_duck_pct": 0.12,
        "speaker": "青山龍星",
        "voice_speed": 1.08,
        "hook_accent_color": "#4FF0C8",
        "font_style": "rounded",
    },
}


# ---------------------------------------------------------------------------
# Pure Math, Wrapping, Timing & Schema Helpers (100% testable without FFmpeg)
# ---------------------------------------------------------------------------

def even_int(val: float, minimum: int = 2) -> int:
    """Round `val` to the nearest even integer >= `minimum` (required for H.264 yuv420p)."""
    n = int(round(float(val) / 2.0)) * 2
    return max(minimum, n)


def parse_channel_id(raw) -> int:
    """Parse channel identifier (1..5, 'reup1'..'reup5', etc.) -> 1..5 (defaults to 1)."""
    if raw is None or raw == "":
        return 1
    if isinstance(raw, int):
        return raw if 1 <= raw <= 5 else 1
    m = re.search(r"([1-5])", str(raw))
    return int(m.group(1)) if m else 1


def build_atempo_chain(speed: float) -> str:
    """Build an FFmpeg `atempo=...` filter chain supporting any positive speed factor."""
    spd = float(speed)
    if abs(spd - 1.0) < 1e-4:
        return "anull"
    parts: list[str] = []
    while spd > 2.0:
        parts.append("atempo=2.0")
        spd /= 2.0
    while spd < 0.5:
        parts.append("atempo=0.5")
        spd /= 0.5
    parts.append(f"atempo={spd:.6f}")
    return ",".join(parts)


@dataclass(frozen=True)
class TimelineSegment:
    """One kept interval `[src_start, src_end]` (in trimmed-clip seconds) played at `speed`."""
    src_start: float
    src_end: float
    speed: float = 1.0
    exact_frames: int | None = None

    @property
    def src_duration(self) -> float:
        return max(0.0, self.src_end - self.src_start)

    @property
    def out_duration(self) -> float:
        if self.exact_frames is not None and self.exact_frames > 0:
            return float(self.exact_frames) / float(OUT_FPS)
        return self.src_duration / max(0.05, self.speed)


class TimelineMap:
    """Piecewise exact time-mapper from trimmed-clip seconds -> rendered output seconds.

    Guarantees 0.000s drift between video frames, dialogue audio, and Japanese subtitles
    even when `speed_factor != 1.0` and `micro_cut` drops `0.15s` slices at scene cuts.
    """

    def __init__(self, segments: list[TimelineSegment]):
        clean = [s for s in segments if s.src_end > s.src_start + 1e-4]
        if not clean:
            raise ValueError("TimelineMap requires at least one non-empty segment")
        self.segments = clean
        self._out_offsets: list[float] = []
        acc = 0.0
        for seg in self.segments:
            self._out_offsets.append(acc)
            acc += seg.out_duration
        self.total_out_duration = acc

    @classmethod
    def uniform(cls, duration: float, speed_factor: float = 1.04) -> "TimelineMap":
        return cls([TimelineSegment(0.0, max(0.01, float(duration)), float(speed_factor))])

    @classmethod
    def with_micro_cuts(
        cls,
        duration: float,
        cut_times: list[float],
        speed_factor: float = 1.04,
        trim_sec: float = 0.18,
        min_gap_sec: float = 3.2,
        max_cuts: int = 24,
    ) -> "TimelineMap":
        """Drop `trim_sec` immediately before qualifying internal scene cuts."""
        dur = max(0.1, float(duration))
        if not cut_times or trim_sec <= 0 or dur < 4.0:
            return cls.uniform(dur, speed_factor)
        accepted: list[float] = []
        last_t = 1.2
        for ct in sorted(float(x) for x in cut_times):
            if ct - trim_sec <= last_t + 0.5:
                continue
            if ct >= dur - 1.2:
                continue
            if not accepted or (ct - accepted[-1]) >= min_gap_sec:
                accepted.append(ct)
            if len(accepted) >= max_cuts:
                break
        if not accepted:
            return cls.uniform(dur, speed_factor)
        segs: list[TimelineSegment] = []
        cursor = 0.0
        for ct in accepted:
            seg_end = max(cursor, ct - trim_sec)
            if seg_end > cursor + 0.08:
                segs.append(TimelineSegment(cursor, seg_end, speed_factor))
            cursor = ct
        if dur > cursor + 0.08:
            segs.append(TimelineSegment(cursor, dur, speed_factor))
        return cls(segs) if segs else cls.uniform(dur, speed_factor)

    def is_monotonic_uniform_speed(self) -> bool:
        """True when segments are strictly increasing in source time, share one uniform speed, and have no per-shot frame locks."""
        if any(s.exact_frames is not None for s in self.segments):
            return False
        if len(self.segments) <= 1:
            return True
        spd0 = self.segments[0].speed
        for prev, cur in zip(self.segments, self.segments[1:]):
            if cur.src_start < prev.src_end - 1e-4 or abs(cur.speed - spd0) > 1e-4:
                return False
        return True

    def build_select_between_expr(self) -> str:
        """Build FFmpeg `select` / `aselect` expression keeping all `segments` (relative to `trim_start`)."""
        terms = [f"between(t,{seg.src_start:.4f},{seg.src_end:.4f})" for seg in self.segments]
        return "+".join(terms) if terms else "1"

    def to_output_time(self, src_t: float) -> float:
        """Map trimmed-clip timestamp `src_t` -> output video timestamp in seconds."""
        t = float(src_t)
        if t <= self.segments[0].src_start:
            return 0.0
        for idx, seg in enumerate(self.segments):
            out0 = self._out_offsets[idx]
            if t < seg.src_start:
                # Inside a micro-cut gap right before `seg`: snap cleanly to `out0`
                return out0
            if t <= seg.src_end:
                return out0 + (t - seg.src_start) / seg.speed
        return self.total_out_duration


@dataclass(frozen=True)
class LayoutGeometry:
    """Exact source crop & `1080x1920` placement geometry for horizontal and vertical sources."""
    layout: str
    src_w: int
    src_h: int
    # Active visible window on the source frame `[src_x0..src_x0+crop_w, src_y0..src_y0+crop_h]`
    src_x0: int
    src_y0: int
    crop_w: int
    crop_h: int
    # Destination rectangle on `1080x1920` canvas
    dst_x: int
    dst_y: int
    dst_w: int
    dst_h: int
    # Recommended subtitle vertical center on `1080x1920`
    default_sub_cy: int

    def map_source_ypct_to_canvas(self, y_pct: float) -> int:
        """Map a `0.0..1.0` vertical percentage read off `<job_id>_frames.jpg` onto `0..1920` canvas Y."""
        src_y = float(y_pct) * self.src_h
        rel = (src_y - self.src_y0) / max(1.0, float(self.crop_h))
        canvas_y = self.dst_y + rel * self.dst_h
        return max(0, min(CANVAS_H, int(round(canvas_y))))


def compute_layout_geometry(
    src_w: int,
    src_h: int,
    layout: str = "auto",
    edge_crop_factor: float = 1.04,
    crop_top_pct: float = 0.0,
    crop_bottom_pct: float = 0.0,
    video_center_y: int | None = None,
    box_aspect: float | None = None,
) -> LayoutGeometry:
    """Compute exact source crop and `1080x1920` canvas placement."""
    w = max(16, int(src_w))
    h = max(16, int(src_h))
    ecf = max(1.0, min(1.30, float(edge_crop_factor or 1.0)))
    ct = max(0.0, min(0.35, float(crop_top_pct or 0.0)))
    cb = max(0.0, min(0.40, float(crop_bottom_pct or 0.0)))

    # 1. Edge crop margin (symmetric center zoom to slice off corner watermarks)
    keep_frac = 1.0 / ecf
    margin_x = (1.0 - keep_frac) * 0.5
    margin_y = (1.0 - keep_frac) * 0.5

    x0_f = w * margin_x
    x1_f = w * (1.0 - margin_x)
    # `crop_top_pct` and `crop_bottom_pct` are measured against the full source frame (matching `_frames.jpg` ruler!)
    y0_f = h * max(margin_y, ct)
    y1_f = h * min(1.0 - margin_y, 1.0 - cb)
    if y1_f <= y0_f + 32:
        y0_f = h * margin_y
        y1_f = h * (1.0 - margin_y)

    base_x0 = int(round(x0_f))
    base_y0 = int(round(y0_f))
    base_w = even_int(x1_f - x0_f, 16)
    base_h = even_int(y1_f - y0_f, 16)
    base_x0 = max(0, min(w - base_w, base_x0))
    base_y0 = max(0, min(h - base_h, base_y0))

    mode = (layout or "auto").strip().lower()
    is_vertical = base_h >= base_w
    if mode in ("auto", ""):
        mode = "vertical_cover" if is_vertical else "cinema_box"
    if mode in ("cinema_box", "face_crop_4x3") and is_vertical:
        # Vertical input sent with default horizontal layout -> use crisp full-bleed 9:16 cover
        mode = "vertical_cover"

    if mode == "vertical_cover":
        target_aspect = CANVAS_W / CANVAS_H  # 0.5625
        cur_aspect = base_w / base_h
        if cur_aspect > target_aspect:
            # Slightly wider than 9:16 -> crop width to 9:16
            cw = even_int(base_h * target_aspect, 16)
            ch = base_h
            cx0 = base_x0 + (base_w - cw) // 2
            cy0 = base_y0
        else:
            # Slightly taller than 9:16 -> crop height to 9:16
            cw = base_w
            ch = even_int(base_w / target_aspect, 16)
            cx0 = base_x0
            cy0 = base_y0 + (base_h - ch) // 2
        return LayoutGeometry(
            layout="vertical_cover",
            src_w=w,
            src_h=h,
            src_x0=max(0, cx0),
            src_y0=max(0, cy0),
            crop_w=min(w, cw),
            crop_h=min(h, ch),
            dst_x=0,
            dst_y=0,
            dst_w=CANVAS_W,
            dst_h=CANVAS_H,
            default_sub_cy=1380,
        )

    if mode == "face_crop_4x3":
        # Fuller 1080x960 (9:8 / 5:4 cinema portrait window) sitting at y = 380..1340
        dst_w = CANVAS_W
        dst_h = 960
        target_aspect = dst_w / dst_h  # 1.125
        cur_aspect = base_w / base_h
        if cur_aspect >= target_aspect:
            ch = base_h
            cw = even_int(min(base_w, base_h * target_aspect), 16)
        else:
            cw = base_w
            ch = even_int(min(base_h, base_w / target_aspect), 16)
        cx0 = base_x0 + (base_w - cw) // 2
        cy0 = base_y0 + (base_h - ch) // 2
        cy_center = int(video_center_y) if video_center_y is not None else 860
        dst_y = even_int(max(340, min(CANVAS_H - dst_h - 360, cy_center - dst_h // 2)), 0)
        sub_cy = max(1380, min(1465, dst_y + dst_h + 76))
        return LayoutGeometry(
            layout="face_crop_4x3",
            src_w=w,
            src_h=h,
            src_x0=max(0, cx0),
            src_y0=max(0, cy0),
            crop_w=min(w, cw),
            crop_h=min(h, ch),
            dst_x=0,
            dst_y=dst_y,
            dst_w=dst_w,
            dst_h=dst_h,
            default_sub_cy=sub_cy,
        )

    # Default: `cinema_box` — crisp 1080-wide video centered on pure #000000 around y = 840 (y ~ 480..1200)
    if box_aspect is not None and float(box_aspect) > 0.5:
        max_asp = float(box_aspect)
        if (base_w / max(1.0, float(base_h))) > max_asp + 0.02:
            new_w = even_int(base_h * max_asp, 16)
            base_x0 = base_x0 + (base_w - new_w) // 2
            base_w = new_w
    dst_w = CANVAS_W
    dst_h = even_int(CANVAS_W * (base_h / max(1.0, float(base_w))), 16)
    if dst_h > 1040:
        dst_h = 1040
    cy_center = int(video_center_y) if video_center_y is not None else 840
    dst_y = even_int(max(400, min(1280 - dst_h // 2, cy_center - dst_h // 2)), 0)
    sub_cy = max(1360, min(1440, max(1375, dst_y + dst_h + 135)))
    return LayoutGeometry(
        layout="cinema_box",
        src_w=w,
        src_h=h,
        src_x0=base_x0,
        src_y0=base_y0,
        crop_w=base_w,
        crop_h=base_h,
        dst_x=0,
        dst_y=dst_y,
        dst_w=dst_w,
        dst_h=dst_h,
        default_sub_cy=sub_cy,
    )


def build_piecewise_crop_x_expr(shots: list[tuple[float, float, int]]) -> str:
    """Build a balanced binary-tree FFmpeg `if(lt(t,T),left,right)` expression for per-shot `crop_x`.

    Nesting depth is `ceil(log2(N))` (<= 8 even for 256 shots), well below FFmpeg's parser limit of 100,
    enabling zero-jitter per-shot YuNet face centering in a single fast FFmpeg pass.
    """
    if not shots:
        return "0"
    if len(shots) == 1:
        return str(int(shots[0][2]))

    def _rec(lo: int, hi: int) -> str:
        if hi - lo == 1:
            return str(int(shots[lo][2]))
        mid = (lo + hi) // 2
        pivot_t = shots[mid][0]
        return f"if(lt(t,{pivot_t:.4f}),{_rec(lo, mid)},{_rec(mid, hi)})"

    return _rec(0, len(shots))


def parse_styled_chars(text: str, base_color: str = "#FFFFFF", accent_color: str = "#FFD43B") -> tuple[str, list[str]]:
    """Strip `**keyword**` markers from `text` and return `(plain_text, per_char_colors)`."""
    raw = (text or "").strip()
    if not raw:
        return "", []
    plain_parts: list[str] = []
    colors: list[str] = []
    pos = 0
    for m in HIGHLIGHT_TOKEN_RE.finditer(raw):
        if m.start() > pos:
            chunk = raw[pos:m.start()]
            plain_parts.append(chunk)
            colors.extend([base_color] * len(chunk))
        hl = m.group(1)
        plain_parts.append(hl)
        colors.extend([accent_color] * len(hl))
        pos = m.end()
    if pos < len(raw):
        tail = raw[pos:]
        plain_parts.append(tail)
        colors.extend([base_color] * len(tail))
    return "".join(plain_parts), colors


def wrap_styled_japanese_rows(
    text: str,
    base_color: str = "#FFFFFF",
    accent_color: str = "#FFD43B",
    max_rows: int = 2,
    max_chars_one: int = 12,
    target_max_chars: int = 14,
) -> list[tuple[tuple[str, str], ...]]:
    """Wrap Japanese `text` (with optional `**keyword**` highlights) into balanced rows of `(segment, color)`."""
    from news.jp_wrap import split_balanced_rows

    plain, char_colors = parse_styled_chars(text, base_color=base_color, accent_color=accent_color)
    if not plain:
        return []
    rows = split_balanced_rows(
        plain,
        max_rows=max_rows,
        max_chars_one=max_chars_one,
        target_max_chars=target_max_chars,
        strip_comma_at_break=False,
    )
    styled_rows: list[tuple[tuple[str, str], ...]] = []
    cursor = 0
    flat_n = len(plain)
    for row in rows:
        # Advance cursor past any stripped whitespace/newlines
        while cursor < flat_n and plain[cursor] in ("\n", "\r", " ", "\t") and not row.startswith(plain[cursor]):
            cursor += 1
        row_cols: list[str] = []
        for ch in row:
            while cursor < flat_n and plain[cursor] != ch:
                cursor += 1
            if cursor < flat_n:
                row_cols.append(char_colors[cursor])
                cursor += 1
            else:
                row_cols.append(base_color)
        # Collapse runs of identical colors
        segs: list[tuple[str, str]] = []
        for ch, col in zip(row, row_cols):
            if segs and segs[-1][1] == col:
                segs[-1] = (segs[-1][0] + ch, col)
            else:
                segs.append((ch, col))
        if segs:
            styled_rows.append(tuple(segs))
    return styled_rows


def _split_long_japanese_card(text: str, max_card_chars: int = 29) -> list[str]:
    """Split an overly long Japanese subtitle (> `max_card_chars`) at natural clause/phrase boundaries."""
    from news.jp_wrap import atomic_phrases

    plain, _ = parse_styled_chars(text)
    if len(plain) <= max_card_chars:
        return [text.strip()]

    # Preserve `**...**` spans if present by not splitting inside `**...**`
    if "**" in text:
        # Try splitting after sentence/clause punctuation outside `**...**`
        m = re.search(r"([。！？!?、，])(?!.*?\*\*)", text[max(4, len(text) // 4): len(text) * 3 // 4 + 4])
        if m:
            cut = max(4, len(text) // 4) + m.end()
            left, right = text[:cut].strip(), text[cut:].strip()
            if left and right and left.count("**") % 2 == 0:
                return _split_long_japanese_card(left, max_card_chars) + _split_long_japanese_card(right, max_card_chars)
        return [text.strip()]

    phrases = atomic_phrases(text.strip())
    if len(phrases) <= 1:
        mid = len(text) // 2
        return [text[:mid].strip(), text[mid:].strip()]

    total = len(plain)
    half = total / 2.0
    best_idx = 1
    best_cost = 1e18
    acc = 0
    for i in range(1, len(phrases)):
        acc += len(phrases[i - 1])
        cost = abs(acc - half)
        if phrases[i - 1].endswith(("。", "！", "？", "!", "?")):
            cost -= 8.0
        elif phrases[i - 1].endswith(("、", "，", "」", "』")):
            cost -= 5.0
        if cost < best_cost:
            best_cost = cost
            best_idx = i
    left = "".join(phrases[:best_idx]).strip()
    right = "".join(phrases[best_idx:]).strip()
    if not left or not right:
        return [text.strip()]
    out: list[str] = []
    for part in (left, right):
        if len(part) > max_card_chars and len(atomic_phrases(part)) > 1:
            out.extend(_split_long_japanese_card(part, max_card_chars))
        else:
            out.append(part)
    return out


def prepare_output_subtitles(
    raw_subtitles: list[dict],
    timeline: TimelineMap,
    out_duration: float,
    pre_scaled: bool = False,
    bridge_gap_sec: float = 0.12,
    min_hold_sec: float = 0.60,
    max_card_chars: int = 29,
) -> list[dict]:
    """Scale subtitle timestamps through `TimelineMap`, split overly long cards, eliminate overlaps,
    and bridge micro-gaps (`<= 0.12s`) for ZERO blink on screen."""
    mapped: list[dict] = []
    for item in raw_subtitles or []:
        if not isinstance(item, dict):
            continue
        txt = str(item.get("text") or "").strip()
        if not txt:
            continue
        s_raw = float(item.get("start", 0.0))
        e_raw = float(item.get("end", s_raw + 1.5))
        if pre_scaled:
            s_out, e_out = s_raw, e_raw
        else:
            s_out = timeline.to_output_time(s_raw)
            e_out = timeline.to_output_time(e_raw)
        s_out = max(0.0, min(out_duration, s_out))
        e_out = max(0.0, min(out_duration, e_out))
        if e_out <= s_out + 0.04:
            continue

        # Split long cards proportionally by character length
        cards = _split_long_japanese_card(txt, max_card_chars=max_card_chars) if (e_out - s_out) >= 2.2 else [txt]
        if len(cards) <= 1:
            mapped.append({"start": s_out, "end": e_out, "text": txt})
        else:
            weights = [max(1, len(parse_styled_chars(c)[0])) for c in cards]
            w_sum = float(sum(weights))
            cur = s_out
            span = e_out - s_out
            for idx, (card_txt, wt) in enumerate(zip(cards, weights)):
                nxt = e_out if idx == len(cards) - 1 else (cur + span * (wt / w_sum))
                mapped.append({"start": cur, "end": nxt, "text": card_txt})
                cur = nxt

    mapped.sort(key=lambda d: (d["start"], d["end"]))

    # Prevent overlaps, enforce comfortable minimum reading hold, and bridge <= 0.12s blink gaps
    cleaned: list[dict] = []
    for idx, cur in enumerate(mapped):
        s = cur["start"]
        e = cur["end"]
        nxt_s = mapped[idx + 1]["start"] if idx + 1 < len(mapped) else out_duration
        if e > nxt_s:
            e = nxt_s
        if e - s < min_hold_sec and nxt_s > s + 0.08:
            e = min(nxt_s, max(e, s + min_hold_sec))
        if 0.0 < (nxt_s - e) <= bridge_gap_sec:
            e = nxt_s
        if e > s + 0.04:
            cleaned.append({"start": round(s, 4), "end": round(e, 4), "text": cur["text"]})
    return cleaned


def validate_anti_dedup_clips(
    clips: list[dict],
    source_duration: float | None = None,
    max_usage_ratio: float = 0.36,
    max_clip_sec: float = 3.8,
    min_non_monotonic_ratio: float = 0.40,
) -> list[dict]:
    """Validate strict Anti-Deduplication Visual Restructuring rules on `clips`:
      a) Total used source duration <= `max_usage_ratio * source_duration` (when `source_duration >= 150s`),
      b) Every individual clip slice has `0.4 <= (src_end - src_start) <= max_clip_sec` (`3.8s`),
      c) Timestamp sequence is genuinely non-monotonic: >= 40% of adjacent transitions jump backwards
         (`next.src_start < prev.src_start`) or skip `> 12.0s`, AND at least one backward temporal jump exists
         whenever `len(clips) >= 4`.
    Returns normalized `[{'src_start': float, 'src_end': float, ...}, ...]`.
    """
    if not isinstance(clips, list) or len(clips) < 3:
        raise ValueError("Anti-dedup 'clips' must be a list of at least 3 non-linear micro-clips")

    norm_clips: list[dict] = []
    total_used = 0.0
    for idx, item in enumerate(clips):
        if not isinstance(item, dict):
            raise ValueError(f"clips[{idx}] must be an object with 'src_start' and 'src_end'")
        s0 = float(item["src_start"] if "src_start" in item else item.get("start", -1.0))
        s1 = float(item["src_end"] if "src_end" in item else item.get("end", -1.0))
        if s0 < 0.0 or s1 <= s0 + 0.35:
            raise ValueError(f"clips[{idx}] invalid timestamps src_start={s0}, src_end={s1} (min duration 0.35s)")
        dur = s1 - s0
        if dur > max_clip_sec + 1e-4:
            raise ValueError(
                f"clips[{idx}] duration {dur:.2f}s exceeds anti-Content-ID max_clip_sec={max_clip_sec:.2f}s "
                f"(src_start={s0}, src_end={s1})"
            )
        if source_duration is not None and source_duration > 1.0 and s1 > source_duration + 0.5:
            raise ValueError(f"clips[{idx}] src_end={s1:.2f}s exceeds source_duration={source_duration:.2f}s")
        entry = dict(item)
        entry["src_start"] = round(s0, 3)
        entry["src_end"] = round(s1, 3)
        norm_clips.append(entry)
        total_used += dur

    if source_duration is not None and source_duration >= 150.0:
        ratio = total_used / source_duration
        if ratio > max_usage_ratio + 1e-4:
            raise ValueError(
                f"Anti-dedup violation: total used footage {total_used:.1f}s is {ratio * 100:.1f}% of "
                f"source_duration {source_duration:.1f}s (must be <= {max_usage_ratio * 100:.0f}% / ~1/3)"
            )

    n_trans = len(norm_clips) - 1
    if n_trans >= 1:
        non_mono = 0
        backwards = 0
        for prev, nxt in zip(norm_clips, norm_clips[1:]):
            if nxt["src_start"] < prev["src_start"]:
                non_mono += 1
                backwards += 1
            elif (nxt["src_start"] - prev["src_end"]) > 12.0:
                non_mono += 1
        nm_ratio = non_mono / float(n_trans)
        if nm_ratio < min_non_monotonic_ratio - 1e-6:
            raise ValueError(
                f"Anti-dedup violation: clip sequence is too linear ({nm_ratio * 100:.1f}% non-monotonic transitions; "
                f"require >= {min_non_monotonic_ratio * 100:.0f}% jumping backwards or skipping >12s)"
            )
        if len(norm_clips) >= 4 and backwards == 0:
            raise ValueError(
                "Anti-dedup violation: 'clips' has 0 backward timestamp jumps; must shuffle temporal order non-linearly!"
            )

    return norm_clips


def validate_and_normalize_spec(spec: dict, source_duration: float | None = None) -> dict:
    """Validate `<job_id>_spec.json` and fill channel-aware defaults. Raises `ValueError` on bad schema."""
    if not isinstance(spec, dict):
        raise ValueError("spec must be a JSON object")

    ch = parse_channel_id(spec.get("channel"))
    defaults = CHANNEL_DEFAULTS[ch]
    norm = dict(defaults)
    norm.update({k: v for k, v in spec.items() if v is not None})
    norm["channel"] = ch

    audio_mode = str(norm.get("audio_mode") or defaults["audio_mode"]).strip().lower()
    if audio_mode not in ("sub_vocal", "narration"):
        raise ValueError(f"Invalid audio_mode {audio_mode!r}: must be 'sub_vocal' or 'narration'")
    norm["audio_mode"] = audio_mode

    isolate = str(norm.get("isolate_vocals") or "auto").strip().lower()
    if isolate not in ("auto", "demucs", "bandpass"):
        raise ValueError(f"Invalid isolate_vocals {isolate!r}: must be 'auto', 'demucs', or 'bandpass'")
    norm["isolate_vocals"] = isolate

    layout = str(norm.get("layout") or "auto").strip().lower()
    if layout not in ("auto", "cinema_box", "face_crop_4x3", "vertical_cover"):
        raise ValueError(f"Invalid layout {layout!r}: must be 'auto', 'cinema_box', 'face_crop_4x3', or 'vertical_cover'")
    norm["layout"] = layout

    spd = float(norm.get("speed_factor", 1.04))
    if not (0.75 <= spd <= 1.50):
        raise ValueError(f"speed_factor {spd} out of range [0.75, 1.50]")
    norm["speed_factor"] = spd

    ecf = float(norm.get("edge_crop_factor", 1.04))
    if not (1.0 <= ecf <= 1.30):
        raise ValueError(f"edge_crop_factor {ecf} out of range [1.0, 1.30]")
    norm["edge_crop_factor"] = ecf

    cb = float(norm.get("crop_bottom_pct", 0.0))
    ct = float(norm.get("crop_top_pct", 0.0))
    if not (0.0 <= cb <= 0.40) or not (0.0 <= ct <= 0.35) or (cb + ct >= 0.55):
        raise ValueError(f"Invalid crop_top_pct={ct} / crop_bottom_pct={cb}")
    norm["crop_bottom_pct"] = cb
    norm["crop_top_pct"] = ct

    mb = norm.get("mask_band")
    if mb is not None:
        if (
            not isinstance(mb, (list, tuple))
            or len(mb) != 2
            or not (0.0 <= float(mb[0]) < float(mb[1]) <= 1.0)
        ):
            raise ValueError(f"mask_band must be [y1_pct, y2_pct] with 0.0 <= y1 < y2 <= 1.0, got {mb!r}")
        norm["mask_band"] = [float(mb[0]), float(mb[1])]

    start_sec = float(norm.get("start_sec") or 0.0)
    end_sec = norm.get("end_sec")
    end_sec = float(end_sec) if end_sec not in (None, "") else None
    if start_sec < 0.0 or (end_sec is not None and end_sec <= start_sec + 0.3):
        raise ValueError(f"Invalid trim range start_sec={start_sec}, end_sec={end_sec}")
    norm["start_sec"] = start_sec
    norm["end_sec"] = end_sec

    hook_lines = norm.get("hook_lines") or []
    if isinstance(hook_lines, str):
        hook_lines = [ln.strip() for ln in hook_lines.splitlines() if ln.strip()]
    if not isinstance(hook_lines, list) or len(hook_lines) > 3:
        raise ValueError("hook_lines must be a list of 0..3 Japanese strings")
    norm["hook_lines"] = [str(ln).strip() for ln in hook_lines if str(ln).strip()]

    subs = norm.get("subtitles") or []
    beats_spec = norm.get("beats") or []
    narr_segs = norm.get("narration_segments") or []
    narr_lines = norm.get("narration") or []
    if audio_mode == "sub_vocal" and not subs:
        raise ValueError("sub_vocal mode requires a non-empty 'subtitles' list")
    if audio_mode == "narration" and not (beats_spec or narr_segs or narr_lines or subs):
        raise ValueError("narration mode requires 'beats', 'narration_segments', 'narration', or 'subtitles'")

    for idx, sub in enumerate(subs):
        if not isinstance(sub, dict) or not str(sub.get("text") or "").strip():
            raise ValueError(f"subtitles[{idx}] must be an object with non-empty 'text'")
        if float(sub.get("end", 0)) <= float(sub.get("start", 0)):
            raise ValueError(f"subtitles[{idx}] has end <= start ({sub})")

    if beats_spec:
        if not isinstance(beats_spec, list):
            raise ValueError("'beats' must be a list of beat objects")
        flat_beat_shots: list[dict] = []
        norm_beats: list[dict] = []
        for b_i, b_obj in enumerate(beats_spec):
            if not isinstance(b_obj, dict):
                raise ValueError(f"beats[{b_i}] must be an object")
            say_txt = str(b_obj.get("say") or b_obj.get("text") or "").strip()
            disp_txt = str(b_obj.get("text") or say_txt).strip()
            if not say_txt:
                raise ValueError(f"beats[{b_i}] requires non-empty 'say' or 'text'")
            b_shots = b_obj.get("shots") or []
            if not isinstance(b_shots, list) or not b_shots:
                raise ValueError(f"beats[{b_i}] requires a non-empty 'shots' list")
            clean_b_shots: list[dict] = []
            for s_i, sh in enumerate(b_shots):
                if not isinstance(sh, dict):
                    raise ValueError(f"beats[{b_i}].shots[{s_i}] must be an object")
                s0 = float(sh["src_start"] if "src_start" in sh else sh.get("start", -1.0))
                s1 = float(sh["src_end"] if "src_end" in sh else sh.get("end", -1.0))
                if s0 < 0.0 or s1 <= s0 + 0.35:
                    raise ValueError(f"beats[{b_i}].shots[{s_i}] invalid range {s0}..{s1}")
                sh_norm = dict(sh, src_start=round(s0, 3), src_end=round(s1, 3))
                clean_b_shots.append(sh_norm)
                flat_beat_shots.append(sh_norm)
            nb = dict(b_obj, say=say_txt, text=disp_txt, shots=clean_b_shots)
            norm_beats.append(nb)
        # Validate anti-dedup non-linearity & <=36% total window usage across all beat shots
        # (individual candidate windows may offer up to 5.5s headroom; rendered sub-shots are capped at max_clip_sec)
        if len(flat_beat_shots) >= 3:
            validate_anti_dedup_clips(
                flat_beat_shots,
                source_duration=source_duration,
                max_usage_ratio=float(norm.get("max_source_usage_ratio", 0.36)),
                max_clip_sec=max(5.5, float(norm.get("max_clip_sec", 3.5))),
            )
        norm["beats"] = norm_beats

    raw_clips = norm.get("clips")
    if raw_clips is not None:
        max_ratio = float(norm.get("max_source_usage_ratio", 0.36))
        max_c_sec = float(norm.get("max_clip_sec", 3.8))
        norm["clips"] = validate_anti_dedup_clips(
            raw_clips,
            source_duration=source_duration,
            max_usage_ratio=max_ratio,
            max_clip_sec=max_c_sec,
        )

    return norm


# ---------------------------------------------------------------------------
# Font Discovery & Visual Inspection Contact Sheets (Pillow + Skia)
# ---------------------------------------------------------------------------

def resolve_japanese_font(style: str = "gothic") -> str:
    """Locate the best Japanese bold font across Linux CI runners and local Windows."""
    st = (style or "gothic").lower()
    candidates: list[Path] = []
    if st == "rounded":
        candidates.append(REPO_ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf")
    elif st == "mincho":
        candidates.extend([
            REPO_ROOT / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf",
            REPO_ROOT / "fonts" / "NotoSerifJP-wght.ttf",
            Path("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"),
        ])
    candidates.extend([
        REPO_ROOT / "fonts" / "MPLUS1p-Black.ttf",
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
        REPO_ROOT / "fonts" / "MPLUSRounded1c-ExtraBold.ttf",
        Path("C:/Windows/Fonts/meiryob.ttc"),
        Path("C:/Windows/Fonts/YuGothB.ttc"),
        Path("C:/Windows/Fonts/msgothic.ttc"),
    ])
    for p in candidates:
        if p.is_file():
            return str(p)
    return ""


def build_inspection_contact_sheet(
    frame_paths: list[Path],
    timestamps_rel: list[float],
    trim_start_sec: float,
    src_w: int,
    src_h: int,
    out_jpg: Path,
) -> None:
    """Build `<job_id>_frames.jpg`: a 2x2 contact sheet with `y = 0..100%` horizontal ruler ticks
    drawn along the left edge of every frame so burned-in foreign hardsub `y_pct` is readable at a glance."""
    from PIL import Image, ImageDraw, ImageFont

    font_path = resolve_japanese_font("gothic")
    f_hdr = ImageFont.truetype(font_path, 20) if font_path else ImageFont.load_default()
    f_tick = ImageFont.truetype(font_path, 15) if font_path else ImageFont.load_default()

    # Scale each cell's preview image to fit neatly while keeping exact aspect ratio
    aspect = src_w / max(1.0, float(src_h))
    if aspect >= 1.0:
        disp_w = 720
        disp_h = max(180, int(round(disp_w / aspect)))
    else:
        disp_h = 760
        disp_w = max(180, int(round(disp_h * aspect)))

    ruler_w = 76
    pad = 18
    hdr_h = 38
    cell_w = ruler_w + disp_w + pad * 2
    cell_h = hdr_h + disp_h + pad * 2

    sheet_title_h = 54
    sheet_w = cell_w * 2
    sheet_h = sheet_title_h + cell_h * 2
    sheet = Image.new("RGB", (sheet_w, sheet_h), (14, 16, 22))
    draw = ImageDraw.Draw(sheet)

    orient = "HORIZONTAL (16:9 / cinema_box | face_crop_4x3)" if src_w > src_h else "VERTICAL (9:16 / vertical_cover)"
    draw.rectangle((0, 0, sheet_w, sheet_title_h), fill=(24, 28, 38))
    draw.text(
        (20, 14),
        f"REUP HARDSUB & FRAMING RULER  |  Source: {src_w}x{src_h} ({orient})  |  Read y_pct (0%..100%) on left ruler",
        fill=(255, 220, 100),
        font=f_hdr,
    )

    pct_labels = (15, 40, 65, 85)
    for idx in range(4):
        col = idx % 2
        row = idx // 2
        ox = col * cell_w
        oy = sheet_title_h + row * cell_h

        # Cell border & header
        draw.rectangle((ox + 4, oy + 4, ox + cell_w - 4, oy + cell_h - 4), outline=(46, 52, 68), width=2)
        t_rel = timestamps_rel[idx] if idx < len(timestamps_rel) else 0.0
        t_raw = trim_start_sec + t_rel
        p_lbl = pct_labels[idx] if idx < len(pct_labels) else 0
        draw.text(
            (ox + pad, oy + 10),
            f"Frame #{idx + 1} @ {p_lbl}%  (clip t={t_rel:.1f}s / raw {t_raw:.1f}s)",
            fill=(230, 236, 245),
            font=f_hdr,
        )

        img_x = ox + pad + ruler_w
        img_y = oy + hdr_h + 6
        if idx < len(frame_paths) and frame_paths[idx].is_file():
            im = Image.open(frame_paths[idx]).convert("RGB").resize((disp_w, disp_h), Image.Resampling.LANCZOS)
        else:
            im = Image.new("RGB", (disp_w, disp_h), (30, 30, 36))

        # Overlay subtle horizontal dashed percentage guide lines across the lower half (50%..95%)
        im_rgba = im.convert("RGBA")
        guide = Image.new("RGBA", (disp_w, disp_h), (0, 0, 0, 0))
        gd = ImageDraw.Draw(guide)
        for pct in range(0, 101, 5):
            gy = min(disp_h - 1, int(round((pct / 100.0) * disp_h)))
            if pct % 10 == 0 and pct not in (0, 100):
                for x_dash in range(0, disp_w, 24):
                    gd.line([(x_dash, gy), (min(disp_w - 1, x_dash + 12), gy)], fill=(255, 225, 80, 95), width=1)
            elif pct >= 65:
                for x_dash in range(0, disp_w, 32):
                    gd.line([(x_dash, gy), (min(disp_w - 1, x_dash + 8), gy)], fill=(80, 235, 255, 85), width=1)
        im_comp = Image.alpha_composite(im_rgba, guide).convert("RGB")
        sheet.paste(im_comp, (img_x, img_y))

        # Draw crisp left-edge ruler ticks 0% .. 100%
        rx_right = img_x - 2
        draw.line([(rx_right, img_y), (rx_right, img_y + disp_h)], fill=(180, 190, 210), width=2)
        for pct in range(0, 101, 5):
            ty = img_y + int(round((pct / 100.0) * disp_h))
            is_major = (pct % 10 == 0) or (pct >= 70 and pct % 5 == 0)
            tick_len = 12 if pct % 10 == 0 else 8
            col_tick = (255, 215, 70) if pct >= 70 else (200, 210, 225)
            draw.line([(rx_right - tick_len, ty), (rx_right, ty)], fill=col_tick, width=2 if is_major else 1)
            if is_major:
                lbl = f"{pct:3d}%"
                draw.text((ox + pad + 4, ty - 9), lbl, fill=col_tick, font=f_tick)

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_jpg, "JPEG", quality=90, optimize=True)


def build_dense_timeline_sheet_4x4(
    frame_paths: list[Path],
    timestamps_rel: list[float],
    trim_start_sec: float,
    src_w: int,
    src_h: int,
    out_jpg: Path,
) -> None:
    """Build `<job_id>_timeline.jpg`: a 4x4 (16-frame) dense visual timeline sheet so long essay/recap
    source videos can be scanned for title cards, talking-head inserts, or watermarks at ~10-15s granularity."""
    from PIL import Image, ImageDraw, ImageFont

    font_path = resolve_japanese_font("gothic")
    f_hdr = ImageFont.truetype(font_path, 20) if font_path else ImageFont.load_default()
    f_lbl = ImageFont.truetype(font_path, 15) if font_path else ImageFont.load_default()

    aspect = src_w / max(1.0, float(src_h))
    if aspect >= 1.0:
        cw = 400
        ch = max(160, int(round(cw / aspect)))
    else:
        ch = 420
        cw = max(160, int(round(ch * aspect)))

    hdr_h = 48
    lbl_h = 28
    cell_h = ch + lbl_h
    cols = 4
    rows = max(1, math.ceil(len(frame_paths) / cols))
    sheet = Image.new("RGB", (cw * cols, hdr_h + cell_h * rows), (12, 14, 20))
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((0, 0, cw * cols, hdr_h), fill=(24, 28, 38))
    draw.text(
        (16, 12),
        f"DENSE 16-FRAME SCENE TIMELINE  |  Source: {src_w}x{src_h}  |  Pick pure movie intervals (0% graphic overlays)",
        fill=(110, 235, 255),
        font=f_hdr,
    )

    for idx, f_p in enumerate(frame_paths):
        gx = (idx % cols) * cw
        gy = hdr_h + (idx // cols) * cell_h
        draw.rectangle((gx, gy, gx + cw - 1, gy + lbl_h), fill=(20, 24, 32))
        t_rel = timestamps_rel[idx] if idx < len(timestamps_rel) else 0.0
        t_raw = trim_start_sec + t_rel
        rm, rs = int(t_raw // 60), t_raw % 60
        draw.text(
            (gx + 8, gy + 5),
            f"#{idx + 1:02d}  clip {t_rel:5.1f}s  |  raw {t_raw:5.1f}s ({rm:02d}:{rs:04.1f})",
            fill=(255, 224, 110),
            font=f_lbl,
        )
        if f_p.is_file():
            im = Image.open(f_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        else:
            im = Image.new("RGB", (cw, ch), (28, 28, 34))
        sheet.paste(im, (gx, gy + lbl_h))
        draw.rectangle((gx, gy, gx + cw - 1, gy + cell_h - 1), outline=(48, 54, 70), width=1)

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_jpg, "JPEG", quality=88, optimize=True)


def build_beats_qc_sheet(
    rendered_mp4: Path,
    beat_records: list[dict],
    work_dir: Path,
    out_jpg: Path,
) -> None:
    """Build `<job_id>_beats_qc.jpg`: a Beat-by-Beat Visual Sync Audit Sheet extracting Start & End
    frames of EVERY sub-shot directly from `<job_id>_jp.mp4` alongside the exact Japanese spoken text."""
    from PIL import Image, ImageDraw, ImageFont

    if not beat_records:
        return
    font_path = resolve_japanese_font("gothic")
    f_hdr = ImageFont.truetype(font_path, 20) if font_path else ImageFont.load_default()
    f_txt = ImageFont.truetype(font_path, 17) if font_path else ImageFont.load_default()
    f_sm = ImageFont.truetype(font_path, 14) if font_path else ImageFont.load_default()

    max_shots = max(len(b.get("sub_shots") or []) for b in beat_records)
    n_thumbs = max(2, min(6, max_shots * 2))
    tw, th = 200, 356
    info_w = 420
    row_h = th + 34
    hdr_h = 50
    sheet_w = info_w + n_thumbs * (tw + 10) + 16
    sheet_h = hdr_h + len(beat_records) * row_h + 12

    sheet = Image.new("RGB", (sheet_w, sheet_h), (12, 14, 20))
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((0, 0, sheet_w, hdr_h), fill=(24, 28, 40))
    draw.text(
        (16, 13),
        "BEAT-LOCKED VOICE-TO-SHOT SYNC AUDIT  |  Every Beat Row = Spoken Japanese + Start/End Frames of Each Sub-Shot",
        fill=(110, 240, 200),
        font=f_hdr,
    )

    qc_dir = work_dir / "beats_qc_frames"
    qc_dir.mkdir(parents=True, exist_ok=True)
    render_dur = float(probe_media(rendered_mp4)["duration"])

    for r_i, b in enumerate(beat_records):
        ry = hdr_h + r_i * row_h
        draw.rectangle((8, ry + 4, sheet_w - 8, ry + row_h - 4), fill=(18, 21, 30), outline=(46, 54, 72), width=1)
        bt0, bt1 = float(b["start_sec"]), float(b["end_sec"])
        draw.text(
            (20, ry + 14),
            f"BEAT #{b['beat_index']}  [{bt0:05.2f}s -> {bt1:05.2f}s]  ({b['frames']}f)",
            fill=(255, 220, 95),
            font=f_hdr,
        )
        # Wrap spoken text neatly inside info column
        say_str = str(b.get("say") or "")
        y_txt = ry + 48
        for chunk_i in range(0, len(say_str), 20):
            draw.text((20, y_txt), say_str[chunk_i:chunk_i + 20], fill=(240, 244, 252), font=f_txt)
            y_txt += 24

        y_sh = max(y_txt + 10, ry + 150)
        for s_idx, sh in enumerate(b.get("sub_shots") or []):
            draw.text(
                (20, y_sh),
                f"Shot {s_idx + 1}: raw {sh['src_start']:.1f}..{sh['src_end']:.1f}s -> out {sh['out_start']:.2f}..{sh['out_end']:.2f}s ({sh['frames']}f)",
                fill=(150, 210, 245),
                font=f_sm,
            )
            y_sh += 20

        # Extract Start & End frames of each sub-shot in this beat
        sample_points: list[tuple[str, float]] = []
        for s_idx, sh in enumerate(b.get("sub_shots") or []):
            os0, os1 = float(sh["out_start"]), float(sh["out_end"])
            span = max(0.1, os1 - os0)
            t_in = min(render_dur - 0.05, os0 + min(0.22, span * 0.22))
            t_out = min(render_dur - 0.05, max(t_in, os1 - min(0.22, span * 0.22)))
            sample_points.append((f"S{s_idx + 1}-IN {t_in:.2f}s", t_in))
            sample_points.append((f"S{s_idx + 1}-OUT {t_out:.2f}s", t_out))

        for t_i, (lbl, ts) in enumerate(sample_points[:n_thumbs]):
            tx = info_w + t_i * (tw + 10)
            ty = ry + 26
            f_jpg = qc_dir / f"b{r_i}_t{t_i}.jpg"
            extract_frame_jpg(rendered_mp4, ts, f_jpg)
            with Image.open(f_jpg) as im:
                thumb = im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(thumb, (tx, ty))
            draw.rectangle((tx, ty, tx + tw - 1, ty + th - 1), outline=(65, 75, 96), width=1)
            draw.text((tx + 4, ry + 7), lbl, fill=(220, 230, 245), font=f_sm)

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_jpg, "JPEG", quality=90, optimize=True)


def build_verification_sheet_3x3(frame_paths: list[Path], timestamps: list[float], title: str, out_jpg: Path) -> None:
    """Build `<job_id>_sheet.jpg`: 3x3 broadcast verification contact sheet of final `1080x1920` Japanese video."""
    from PIL import Image, ImageDraw, ImageFont

    font_path = resolve_japanese_font("gothic")
    f_hdr = ImageFont.truetype(font_path, 22) if font_path else ImageFont.load_default()
    f_badge = ImageFont.truetype(font_path, 16) if font_path else ImageFont.load_default()

    cw, ch = 360, 640
    hdr_h = 52
    sheet = Image.new("RGB", (cw * 3, hdr_h + ch * 3), (10, 12, 16))
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((0, 0, cw * 3, hdr_h), fill=(22, 26, 36))
    short_title = (title or "Reup Japanese Render Verification")[:58]
    draw.text((18, 13), f"1080x1920 @ 30fps QC  |  {short_title}", fill=(255, 224, 110), font=f_hdr)

    for idx in range(9):
        cx = (idx % 3) * cw
        cy = hdr_h + (idx // 3) * ch
        if idx < len(frame_paths) and frame_paths[idx].is_file():
            im = Image.open(frame_paths[idx]).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
        else:
            im = Image.new("RGB", (cw, ch), (20, 20, 24))
        sheet.paste(im, (cx, cy))
        draw.rectangle((cx, cy, cx + cw - 1, cy + ch - 1), outline=(45, 50, 64), width=1)
        ts = timestamps[idx] if idx < len(timestamps) else 0.0
        mm, ss = int(ts // 60), ts % 60
        badge = f"#{idx + 1}  {mm:02d}:{ss:04.1f}"
        draw.rectangle((cx + 8, cy + 8, cx + 118, cy + 32), fill=(0, 0, 0))
        draw.text((cx + 14, cy + 11), badge, fill=(255, 255, 255), font=f_badge)

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_jpg, "JPEG", quality=91, optimize=True)


# ---------------------------------------------------------------------------
# Static Chrome (`1080x1920` RGBA) & Timed Subtitle Cards (`820x280` RGBA)
# ---------------------------------------------------------------------------

def render_static_chrome_rgba(
    geom: LayoutGeometry,
    hook_lines: list[str],
    hook_accent_color: str = "#FFD43B",
    channel_tag: str = "",
    mask_band_canvas: tuple[int, int] | None = None,
    font_style: str = "gothic",
):
    """Render static `1080x1920` RGBA chrome overlay:
    - Subtle top/bottom gradient scrims for `vertical_cover` so typography pops over bright footage
    - Sleek feathered dark translucent cinema matte over `mask_band_canvas` (`[y1, y2]`)
    - Crisp Japanese Top Hook Headline (`hook_lines` with `**keyword**` accent highlights) at `cx=540`, `y~245..370`
      safely below TikTok's top search bar (`y > 190`).
    """
    import numpy as np
    from PIL import Image, ImageDraw
    from news.skia_text import render_japanese_line_rgba, render_multicolor_line_rgba

    arr = np.zeros((CANVAS_H, CANVAS_W, 4), dtype=np.uint8)

    # 1. Subtle cinema gradient scrims on full-bleed vertical video
    if geom.layout == "vertical_cover":
        if hook_lines or channel_tag:
            y_top_end = 490
            ys = np.arange(y_top_end, dtype=np.float32)
            alphas = np.clip(158.0 * (1.0 - (ys / y_top_end) ** 1.35), 0, 165).astype(np.uint8)
            arr[:y_top_end, :, 3] = np.maximum(arr[:y_top_end, :, 3], alphas[:, None])
        # Lower subtitle contrast scrim (y = 1180 .. 1680)
        y_lo0, y_lo1 = 1180, 1680
        ys_lo = np.linspace(0.0, 1.0, y_lo1 - y_lo0, dtype=np.float32)
        bell = np.sin(np.pi * ys_lo) ** 1.15
        a_lo = np.clip(128.0 * bell, 0, 135).astype(np.uint8)
        arr[y_lo0:y_lo1, :, 3] = np.maximum(arr[y_lo0:y_lo1, :, 3], a_lo[:, None])

    # 2. Feathered dark cinema matte band (`mask_band: [y1_pct, y2_pct]`)
    if mask_band_canvas is not None:
        my1, my2 = mask_band_canvas
        pad_core = 8
        feather = 30
        c1 = max(0, my1 - pad_core)
        c2 = min(CANVAS_H, my2 + pad_core)
        f1 = max(0, c1 - feather)
        f2 = min(CANVAS_H, c2 + feather)
        band_alpha = np.zeros(f2 - f1, dtype=np.float32)
        for y in range(f1, f2):
            if y < c1:
                u = (y - f1) / max(1.0, float(c1 - f1))
                w = 0.5 - 0.5 * math.cos(math.pi * u)
            elif y > c2:
                u = (f2 - y) / max(1.0, float(f2 - c2))
                w = 0.5 - 0.5 * math.cos(math.pi * u)
            else:
                w = 1.0
            band_alpha[y - f1] = 240.0 * w
        # Sleek deep obsidian matte RGB(8, 10, 15)
        sub_view = arr[f1:f2, :, :]
        new_a = np.clip(band_alpha, 0, 244).astype(np.uint8)[:, None]
        mask_higher = new_a > sub_view[:, :, 3]
        sub_view[:, :, 0] = np.where(mask_higher, 8, sub_view[:, :, 0])
        sub_view[:, :, 1] = np.where(mask_higher, 10, sub_view[:, :, 1])
        sub_view[:, :, 2] = np.where(mask_higher, 15, sub_view[:, :, 2])
        sub_view[:, :, 3] = np.maximum(sub_view[:, :, 3], new_a)

    canvas = Image.fromarray(arr, "RGBA")
    font_path = resolve_japanese_font(font_style)

    # 3. Optional small channel tag pill safely below TikTok top search bar (`y >= 198`)
    cur_y = 228 if len(hook_lines) <= 2 else 208
    if channel_tag:
        tag_im = render_japanese_line_rgba(
            channel_tag.strip(),
            font_path,
            34,
            fill=hook_accent_color,
            stroke_fill="#06080D",
            stroke_width=5.0,
            shadow_blur=6.0,
            shadow_offset=(0, 3),
            shadow_alpha=180,
            pad=14,
        )
        if tag_im.width > 940:
            sc = 940.0 / tag_im.width
            tag_im = tag_im.resize((940, max(16, int(round(tag_im.height * sc)))), Image.Resampling.LANCZOS)
        tx = (CANVAS_W - tag_im.width) // 2
        canvas.alpha_composite(tag_im, (tx, max(195, cur_y - 10)))
        cur_y += tag_im.height - 14

    # 4. Top Hook Headline (`hook_lines`: 1-2 bold lines, `cx = 540`, `y ~ 245..370` safely > 190)
    if hook_lines:
        # Respect explicit lines if <= 3, otherwise wrap cleanly
        all_styled_rows: list[tuple[tuple[str, str], ...]] = []
        for raw_ln in hook_lines[:3]:
            plain_ln, _ = parse_styled_chars(raw_ln)
            if len(plain_ln) > 17 and len(hook_lines) == 1:
                all_styled_rows.extend(
                    wrap_styled_japanese_rows(
                        raw_ln,
                        base_color="#FFFFFF",
                        accent_color=hook_accent_color,
                        max_rows=2,
                        max_chars_one=14,
                        target_max_chars=16,
                    )
                )
            else:
                segs = wrap_styled_japanese_rows(
                    raw_ln,
                    base_color="#FFFFFF",
                    accent_color=hook_accent_color,
                    max_rows=1,
                    max_chars_one=99,
                    target_max_chars=99,
                )
                all_styled_rows.extend(segs)

        base_size = 62 if len(all_styled_rows) == 1 else (56 if len(all_styled_rows) == 2 else 48)
        max_hook_w = 960  # x = 60 .. 1020
        # Ensure hook stays strictly above horizontal video top (`geom.dst_y`) when `geom.dst_y > 360`
        avail_bottom = (geom.dst_y - 10) if (geom.layout != "vertical_cover" and geom.dst_y >= 360) else 470
        row_imgs: list[Image.Image] = []
        for row_segs in all_styled_rows[:3]:
            im = render_multicolor_line_rgba(
                row_segs,
                font_path,
                base_size,
                stroke_fill="#07090E",
                stroke_width=6.5,
                shadow_blur=9.0,
                shadow_offset=(0, 4),
                shadow_alpha=200,
                pad=18,
            )
            if im.width > max_hook_w:
                sc = max_hook_w / float(im.width)
                im = im.resize((max_hook_w, max(20, int(round(im.height * sc)))), Image.Resampling.LANCZOS)
            row_imgs.append(im)

        line_step_overlap = 26
        total_h = sum(im.height for im in row_imgs) - line_step_overlap * max(0, len(row_imgs) - 1)
        start_y = max(202, min(cur_y, avail_bottom - total_h))
        y_ptr = start_y
        for im in row_imgs:
            lx = (CANVAS_W - im.width) // 2
            canvas.alpha_composite(im, (lx, y_ptr))
            y_ptr += im.height - line_step_overlap

    return canvas


def render_subtitle_strip_card_bytes(
    text: str,
    font_path: str,
    accent_color: str = "#FFD43B",
    base_color: str = "#FFFDF8",
) -> bytes:
    """Render one Japanese subtitle card into a tight `SUB_STRIP_W x SUB_STRIP_H` (`820x280`) RGBA buffer.

    Positioned on `1080x1920` at `x = 100..920` (`SUB_STRIP_X = 100`) and centered around `subtitle_cy`,
    guaranteeing ZERO blink, ZERO bounce, ZERO right-icon overlap, and crisp TV-broadcast 10px outline.
    """
    from PIL import Image
    from news.skia_text import render_multicolor_line_rgba

    strip = Image.new("RGBA", (SUB_STRIP_W, SUB_STRIP_H), (0, 0, 0, 0))
    rows = wrap_styled_japanese_rows(
        text,
        base_color=base_color,
        accent_color=accent_color,
        max_rows=2,
        max_chars_one=12,
        target_max_chars=14,
    )
    if not rows:
        return strip.tobytes()

    max_row_chars = max(sum(len(t) for t, _ in r) for r in rows)
    if len(rows) == 1 and max_row_chars <= 11:
        fsize = 56
    elif max_row_chars <= 14:
        fsize = 53
    else:
        fsize = 48

    max_inner_w = SUB_STRIP_W - 12  # 808px inside x=100..920
    row_imgs: list[Image.Image] = []
    for r_segs in rows:
        im = render_multicolor_line_rgba(
            r_segs,
            font_path,
            fsize,
            stroke_fill="#05070B",
            stroke_width=6.2,
            shadow_blur=8.0,
            shadow_offset=(0, 4),
            shadow_alpha=195,
            pad=16,
        )
        if im.width > max_inner_w:
            sc = max_inner_w / float(im.width)
            im = im.resize((max_inner_w, max(18, int(round(im.height * sc)))), Image.Resampling.LANCZOS)
        row_imgs.append(im)

    overlap = 24
    total_h = sum(im.height for im in row_imgs) - overlap * max(0, len(row_imgs) - 1)
    y_ptr = max(4, (SUB_STRIP_H - total_h) // 2)
    for im in row_imgs:
        lx = max(0, (SUB_STRIP_W - im.width) // 2)
        strip.alpha_composite(im, (lx, y_ptr))
        y_ptr += im.height - overlap

    return strip.tobytes()


# ---------------------------------------------------------------------------
# FFmpeg / Probe / Scene-Cut / Face-Crop / Audio Helpers (Linux CI Runner)
# ---------------------------------------------------------------------------

def probe_media(path: Path) -> dict:
    """Probe video/audio metadata via `ffprobe`, accounting for displaymatrix rotation."""
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,sample_rate,channels:stream_tags=rotate:stream_side_data=rotation",
        "-of", "json",
        str(path),
    ]
    res = subprocess.run(cmd, check=True, capture_output=True, text=True)
    info = json.loads(res.stdout or "{}")
    streams = info.get("streams") or []
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v_stream:
        raise RuntimeError(f"No video stream found in {path}")

    w = int(v_stream.get("width") or 1080)
    h = int(v_stream.get("height") or 1920)

    # Check rotation tags / displaymatrix
    rot = 0
    tags = v_stream.get("tags") or {}
    if "rotate" in tags:
        try:
            rot = int(round(float(tags["rotate"])))
        except ValueError:
            pass
    for sd in v_stream.get("side_data_list") or []:
        if "rotation" in sd:
            try:
                rot = int(round(float(sd["rotation"])))
            except ValueError:
                pass
    if abs(rot) % 180 == 90:
        w, h = h, w

    fps_raw = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "30/1"
    try:
        if "/" in str(fps_raw):
            num, den = str(fps_raw).split("/", 1)
            fps = float(num) / max(1.0, float(den))
        else:
            fps = float(fps_raw)
    except ValueError:
        fps = 30.0
    if not (5.0 <= fps <= 240.0):
        fps = 30.0

    dur = float((info.get("format") or {}).get("duration") or 0.0)
    return {
        "width": w,
        "height": h,
        "fps": round(fps, 3),
        "duration": round(dur, 3),
        "has_audio": a_stream is not None,
        "audio_channels": int(a_stream.get("channels") or 2) if a_stream else 0,
        "audio_sample_rate": int(a_stream.get("sample_rate") or 48000) if a_stream else 0,
    }


def compute_frames_median_motion_l1(frames_rgb: list) -> float:
    """Compute median consecutive-frame motion score (`0..255` scale) across `frames_rgb`.

    Combines full-frame mean L1 with `0.45 * p90_L1` (90th-percentile active actor region) so:
      - Frozen still photos / slideshows (even with 1 cut spike) score `< 0.35` (`<< 1.2` -> REJECTED),
      - Real live-action tripod shots where an actor speaks/gestures against a dark static background
        score `>= 2.0 - 15.0` (`>= 1.2` -> ACCEPTED).
    """
    import numpy as np

    if len(frames_rgb) < 2:
        return 0.0
    small_arrs = []
    for im in frames_rgb:
        if hasattr(im, "convert"):
            im_s = im.convert("RGB").resize((320, 180))
            small_arrs.append(np.asarray(im_s, dtype=np.float32))
        else:
            small_arrs.append(np.asarray(im, dtype=np.float32))
    scores: list[float] = []
    for a, b in zip(small_arrs, small_arrs[1:]):
        diff = np.abs(b - a)
        mean_l1 = float(np.mean(diff))
        # Spatial 10x10-pixel tile map (18x32 = 576 tiles): measures localized actor/face motion cleanly
        # while averaging out single-pixel H.264 noise so frozen photos still score < 0.35!
        tiles = diff.reshape(18, 10, 32, 10, 3).mean(axis=(1, 3, 4)).ravel()
        top_k = max(1, len(tiles) // 25)  # top 4% active spatial tiles (actor face/mouth/hands)
        active_tile_l1 = float(np.mean(np.partition(tiles, -top_k)[-top_k:]))
        scores.append(max(mean_l1, 0.35 * active_tile_l1))
    return float(statistics.median(scores))


def check_clip_has_real_motion(
    video_path: Path,
    abs_start: float,
    abs_end: float,
    work_dir: Path,
    tag: str = "shot",
    min_median_l1: float = 1.2,
) -> float:
    """Sample 4 frames `~0.35-0.45s` apart inside `[abs_start, abs_end]` and verify real live-action motion."""
    from PIL import Image

    span = max(0.35, abs_end - abs_start)
    # Sample 4 interior timestamps (avoiding the exact boundary cut frames at 0% and 100%)
    if span >= 1.5:
        center = 0.5 * (abs_start + abs_end)
        offsets = (-0.60, -0.20, 0.20, 0.60)
        ts_list = [max(abs_start + 0.04, min(abs_end - 0.04, center + off)) for off in offsets]
    else:
        pcts = (0.14, 0.38, 0.62, 0.86)
        ts_list = [abs_start + span * p for p in pcts]

    mdir = work_dir / "motion_probe"
    mdir.mkdir(parents=True, exist_ok=True)
    imgs = []
    for k, ts in enumerate(ts_list):
        fp = mdir / f"{tag}_{k}.jpg"
        extract_frame_jpg(video_path, ts, fp)
        with Image.open(fp) as im:
            imgs.append(im.convert("RGB").resize((320, 180)))
    med_l1 = compute_frames_median_motion_l1(imgs)
    if med_l1 < min_median_l1:
        raise RuntimeError(
            f"Live-Motion Guard FAILED on {tag} [{abs_start:.2f}s..{abs_end:.2f}s]: "
            f"median inter-frame pixel motion L1={med_l1:.2f} < {min_median_l1:.2f} "
            f"(frozen still image / photo-slideshow detected! Pick real moving live-action footage.)"
        )
    return round(med_l1, 3)


def extract_frame_jpg(video_path: Path, timestamp_sec: float, out_jpg: Path) -> tuple[int, int]:
    """Extract a single auto-rotated frame at `timestamp_sec` and return its actual `(width, height)`."""
    from PIL import Image

    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{max(0.0, timestamp_sec):.3f}",
            "-i", str(video_path),
            "-frames:v", "1",
            "-q:v", "2",
            str(out_jpg),
        ],
        check=True,
    )
    with Image.open(out_jpg) as im:
        return im.size


def detect_scene_cuts(video_path: Path, start_sec: float, end_sec: float, threshold: float = 12.0) -> list[float]:
    """Detect internal scene-cut timestamps (in trimmed-clip seconds `0..clip_dur`) via FFmpeg `scdet`."""
    clip_dur = max(0.1, end_sec - start_sec)
    cmd = [
        "ffmpeg", "-hide_banner",
        "-ss", f"{start_sec:.3f}",
        "-to", f"{end_sec:.3f}",
        "-i", str(video_path),
        "-vf", f"scale=320:-2,scdet=t={threshold:.1f}:s=1",
        "-an", "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    log = (res.stderr or "") + "\n" + (res.stdout or "")
    cuts: list[float] = []
    for m in re.finditer(r"lavfi\.scd\.time:\s*([0-9]+(?:\.[0-9]+)?)", log):
        t = float(m.group(1))
        if 0.4 < t < clip_dur - 0.4:
            cuts.append(t)
    return sorted(set(round(t, 3) for t in cuts))


def compute_face_crop_shots(
    video_path: Path,
    trim_start: float,
    trim_end: float,
    geom: LayoutGeometry,
    timeline: TimelineMap,
    scene_cuts: list[float],
    work_dir: Path,
    edge_crop_factor: float = 1.04,
) -> list[tuple[float, float, int]]:
    """Compute per-shot locked `crop_x` using `news.faces.find` (`face_yunet.onnx`) median face center X.

    Returns `[(out_t0, out_t1, src_crop_x), ...]` in output-video seconds so FFmpeg's `crop` filter
    switches cleanly at exact shot boundaries with ZERO mid-shot camera jitter.
    """
    from PIL import Image
    from news import faces

    clip_dur = max(0.1, trim_end - trim_start)
    # Horizontal pan bounds inside the watermark-safe edge-cropped width
    ecf = max(1.0, float(edge_crop_factor or 1.0))
    ecf_margin_x = int(round(geom.src_w * (1.0 - 1.0 / ecf) * 0.5))
    min_x = max(0, ecf_margin_x)
    max_x = max(min_x, geom.src_w - geom.crop_w - ecf_margin_x)
    center_x_default = (min_x + max_x) // 2
    if max_x <= min_x + 4:
        return [(0.0, timeline.total_out_duration + 1.0, geom.src_x0)]

    # Build shot windows directly from `timeline.segments` so skipped intervals are never sampled
    shot_windows: list[tuple[float, float, float, float]] = []
    if len(timeline.segments) > 1:
        out_acc = 0.0
        for seg in timeline.segments:
            s_dur = seg.src_duration
            o_dur = seg.out_duration
            n_sub = max(1, int(math.ceil(s_dur / 6.0)))
            for k in range(n_sub):
                f0, f1 = k / n_sub, (k + 1) / n_sub
                shot_windows.append((
                    seg.src_start + s_dur * f0,
                    seg.src_start + s_dur * f1,
                    out_acc + o_dur * f0,
                    out_acc + o_dur * f1,
                ))
            out_acc += o_dur
    else:
        pts = [0.0]
        for c in scene_cuts:
            if c - pts[-1] >= 1.0 and clip_dur - c >= 0.8:
                pts.append(c)
        pts.append(clip_dur)
        refined_pts = [0.0]
        for a, b in zip(pts, pts[1:]):
            span = b - a
            if span > 8.5:
                n_sub = int(math.ceil(span / 6.0))
                for k in range(1, n_sub):
                    refined_pts.append(a + span * (k / n_sub))
            refined_pts.append(b)
        for a, b in zip(refined_pts, refined_pts[1:]):
            shot_windows.append((a, b, timeline.to_output_time(a), timeline.to_output_time(b)))

    face_dir = work_dir / "face_samples"
    face_dir.mkdir(parents=True, exist_ok=True)

    out_shots: list[tuple[float, float, int]] = []
    for idx, (s0, s1, out_t0, out_t1) in enumerate(shot_windows):
        sample_pcts = (0.22, 0.50, 0.78) if (s1 - s0) >= 2.2 else (0.50,)
        cx_norms: list[float] = []
        for p_i, pct in enumerate(sample_pcts):
            ts = trim_start + s0 + (s1 - s0) * pct
            f_jpg = face_dir / f"shot_{idx:03d}_{p_i}.jpg"
            try:
                extract_frame_jpg(video_path, ts, f_jpg)
                with Image.open(f_jpg) as im:
                    boxes = faces.find(im)
                if boxes:
                    main = faces.main_faces(boxes) or [boxes[0]]
                    grp_left = min(b[0] for b in main)
                    grp_right = max(b[2] for b in main)
                    if (grp_right - grp_left) * geom.src_w <= geom.crop_w * 0.86:
                        cx_norms.append((grp_left + grp_right) * 0.5)
                    else:
                        b0 = boxes[0]
                        cx_norms.append((b0[0] + b0[2]) * 0.5)
            except Exception:
                continue

        if cx_norms:
            med_cx = statistics.median(cx_norms) * geom.src_w
            crop_x = even_int(max(min_x, min(max_x, med_cx - geom.crop_w * 0.5)), 0)
            crop_x = max(min_x, min(max_x, crop_x))
        else:
            crop_x = even_int(center_x_default, 0)

        if out_t1 > out_t0 + 0.02:
            if out_shots and abs(out_shots[-1][2] - crop_x) <= 18:
                out_shots[-1] = (out_shots[-1][0], out_t1, out_shots[-1][2])
            else:
                out_shots.append((out_t0, out_t1, crop_x))

    return out_shots or [(0.0, timeline.total_out_duration + 1.0, geom.src_x0)]


def resolve_bgm_path(bgm_spec: str, channel: int) -> Path | None:
    """Resolve clean royalty-free BGM asset from `stories/media/music/`."""
    val = (bgm_spec or "auto").strip()
    if val.lower() in ("none", "off", "false", "0", ""):
        return None
    music_dir = REPO_ROOT / "stories" / "media" / "music"
    if val.lower() == "auto":
        val = CHANNEL_DEFAULTS.get(channel, CHANNEL_DEFAULTS[1]).get("bgm", "satie-gnossienne-1.ogg")
    cand = Path(val)
    if cand.is_file():
        return cand
    for p in (music_dir / val, REPO_ROOT / val):
        if p.is_file():
            return p
    # Fallback to any available track in `stories/media/music/`
    for ext in ("*.mp3", "*.ogg", "*.wav"):
        found = sorted(music_dir.glob(ext))
        if found:
            return found[0]
    return None


def extract_timeline_audio_wav(
    raw_video: Path,
    trim_start: float,
    timeline: TimelineMap,
    out_wav: Path,
    has_audio: bool,
) -> None:
    """Extract source audio matching `timeline` (`speed_factor` + `micro_cut` segments) to 44.1kHz stereo WAV."""
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    if not has_audio:
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                "-t", f"{timeline.total_out_duration:.4f}",
                "-c:a", "pcm_s16le", str(out_wav),
            ],
            check=True,
        )
        return

    if len(timeline.segments) == 1:
        seg = timeline.segments[0]
        atempo = build_atempo_chain(seg.speed)
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{trim_start + seg.src_start:.4f}",
            "-to", f"{trim_start + seg.src_end:.4f}",
            "-i", str(raw_video),
            "-vn",
            "-af", f"{atempo},aresample=44100",
            "-ac", "2", "-ar", "44100", "-c:a", "pcm_s16le",
            str(out_wav),
        ]
        subprocess.run(cmd, check=True)
        return

    if timeline.is_monotonic_uniform_speed():
        # Fast O(1)-RAM single-pass `aselect` for micro_cut intervals
        s_min = timeline.segments[0].src_start
        s_max = timeline.segments[-1].src_end
        # Adjust between() relative to `-ss (trim_start + s_min)`
        terms = "+".join(
            f"between(t,{seg.src_start - s_min:.4f},{seg.src_end - s_min:.4f})"
            for seg in timeline.segments
        )
        atempo = build_atempo_chain(timeline.segments[0].speed)
        fscript = out_wav.with_suffix(".af.txt")
        fscript.write_text(f"aselect='{terms}',asetpts=N/SR/TB,{atempo},aresample=44100", encoding="utf-8")
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-ss", f"{trim_start + s_min:.4f}",
                "-to", f"{trim_start + s_max:.4f}",
                "-i", str(raw_video),
                "-vn",
                "-filter_script:a", str(fscript),
                "-ac", "2", "-ar", "44100", "-c:a", "pcm_s16le",
                str(out_wav),
            ],
            check=True,
        )
        return

    # Variable-speed multi-segment audio assembly via fast keyframe-seek per shot (< 100MB RAM even on 20-min inputs)
    seg_wavs: list[Path] = []
    seg_dir = out_wav.parent / "asegs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    for idx, seg in enumerate(timeline.segments):
        sw = seg_dir / f"a_{idx:03d}.wav"
        atempo = build_atempo_chain(seg.speed)
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-ss", f"{trim_start + seg.src_start:.4f}",
                "-to", f"{trim_start + seg.src_end:.4f}",
                "-i", str(raw_video),
                "-vn",
                "-af", f"{atempo},aresample=44100",
                "-ac", "2", "-ar", "44100", "-c:a", "pcm_s16le",
                str(sw),
            ],
            check=True,
        )
        seg_wavs.append(sw)
    list_txt = seg_dir / "alist.txt"
    list_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in seg_wavs), encoding="utf-8")
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(list_txt),
            "-c", "copy", str(out_wav),
        ],
        check=True,
    )


def isolate_vocals_track(
    aligned_wav: Path,
    out_vocals_wav: Path,
    method: str = "auto",
    work_dir: Path | None = None,
    demucs_timeout_sec: int = 165,
) -> str:
    """Isolate actors' emotional dialogue voices while stripping copyrighted OST background music.

    Returns the isolation method actually used (`"demucs"` or `"bandpass"`).
    """
    work = work_dir or out_vocals_wav.parent
    dur_info = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(aligned_wav)],
        capture_output=True, text=True,
    )
    dur = float((dur_info.stdout or "0").strip() or 0.0)

    try_demucs = False
    if method == "demucs":
        try_demucs = True
    elif method == "auto" and dur <= 220.0:
        try:
            import importlib.util
            try_demucs = importlib.util.find_spec("demucs") is not None
        except Exception:
            try_demucs = False

    if try_demucs:
        demucs_out = work / "demucs_sep"
        demucs_out.mkdir(parents=True, exist_ok=True)
        try:
            t0 = time.monotonic()
            subprocess.run(
                [
                    sys.executable, "-m", "demucs.separate",
                    "-n", "htdemucs",
                    "--two-stems=vocals",
                    "-j", "4",
                    "--segment", "7",
                    "-o", str(demucs_out),
                    str(aligned_wav),
                ],
                check=True,
                timeout=demucs_timeout_sec,
            )
            stem_wav = demucs_out / "htdemucs" / aligned_wav.stem / "vocals.wav"
            if stem_wav.is_file() and stem_wav.stat().st_size > 1024:
                # Polish isolated vocal stem: soft gate suppresses between-line residual bleed + broadcast -16 LUFS
                af_polish = (
                    "highpass=f=85,lowpass=f=11000,"
                    "agate=threshold=0.012:ratio=2.4:attack=12:release=180,"
                    "acompressor=threshold=-20dB:ratio=2.4:attack=10:release=120,"
                    "loudnorm=I=-16:TP=-1.5:LRA=11"
                )
                subprocess.run(
                    [
                        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                        "-i", str(stem_wav),
                        "-af", af_polish,
                        "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
                        str(out_vocals_wav),
                    ],
                    check=True,
                )
                print(f"[audio] Demucs htdemucs vocal isolation succeeded in {time.monotonic() - t0:.1f}s", flush=True)
                return "demucs"
        except Exception as exc:
            print(f"::warning::Demucs isolation unavailable/timed out ({exc}); falling back to FFmpeg speech-band isolation", flush=True)

    # Fast FFmpeg center-channel speech-band + FFT spectral de-music + soft expander gate (~2s)
    af_bandpass = (
        "pan=mono|c0=0.5*c0+0.5*c1,"
        "highpass=f=115:poles=2,lowpass=f=5800:poles=2,"
        "afftdn=nr=12:nf=-25:tn=1,"
        "equalizer=f=280:t=q:w=1.2:g=-2.5,"
        "equalizer=f=2400:t=q:w=1.0:g=3.0,"
        "agate=threshold=0.016:ratio=2.6:attack=10:release=170,"
        "acompressor=threshold=-19dB:ratio=2.6:attack=8:release=120,"
        "loudnorm=I=-16:TP=-1.5:LRA=11"
    )
    res = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(aligned_wav),
            "-af", af_bandpass,
            "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
            str(out_vocals_wav),
        ],
        capture_output=True, text=True,
    )
    if res.returncode != 0:
        # Ultra-compatible fallback without afftdn/equalizer
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-i", str(aligned_wav),
                "-af", "highpass=f=120,lowpass=f=5600,acompressor=threshold=-19dB:ratio=2.5,loudnorm=I=-16:TP=-1.5:LRA=11",
                "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
                str(out_vocals_wav),
            ],
            check=True,
        )
    return "bandpass"


def mix_voice_and_bgm(
    voice_wav: Path,
    out_Duration: float,
    bgm_path: Path | None,
    bgm_db: float,
    out_master_wav: Path,
    ambient_wav: Path | None = None,
    ambient_duck_pct: float = 0.0,
) -> None:
    """Mix primary voice/dialogue track + optional ducked ambient sound + looped royalty-free BGM."""
    inputs = ["-i", str(voice_wav)]
    filter_parts = [f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c1[vmain]"]
    mix_labels = ["[vmain]"]
    idx = 1

    if ambient_wav is not None and ambient_wav.is_file() and ambient_duck_pct > 0.005:
        inputs.extend(["-i", str(ambient_wav)])
        # Strip heavy music bass/shimmer from ambient track and duck to 10-14%
        vol = max(0.02, min(0.35, float(ambient_duck_pct)))
        filter_parts.append(
            f"[{idx}:a]highpass=f=130,lowpass=f=4400,volume={vol:.4f},aresample=48000,pan=stereo|c0=c0|c1=c1[amb]"
        )
        mix_labels.append("[amb]")
        idx += 1

    if bgm_path is not None and bgm_path.is_file():
        inputs.extend(["-stream_loop", "-1", "-i", str(bgm_path)])
        fade_out_st = max(0.5, out_Duration - 1.4)
        # Normalize BGM around reference level before applying `bgm_db` (e.g. -26 dB)
        bgm_gain = float(bgm_db)
        filter_parts.append(
            f"[{idx}:a]atrim=0:{out_Duration:.4f},asetpts=PTS-STARTPTS,"
            f"aresample=48000,pan=stereo|c0=c0|c1=c1,"
            f"volume={bgm_gain:.2f}dB,"
            f"afade=t=in:st=0:d=0.6,afade=t=out:st={fade_out_st:.4f}:d=1.3[bgm]"
        )
        mix_labels.append("[bgm]")
        idx += 1

    if len(mix_labels) == 1:
        filter_parts.append("[vmain]alimiter=limit=0.93[aout]")
    else:
        filter_parts.append(
            f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,"
            f"alimiter=limit=0.93[aout]"
        )

    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            *inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", "[aout]",
            "-t", f"{out_Duration:.4f}",
            "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
            str(out_master_wav),
        ],
        check=True,
    )


# ---------------------------------------------------------------------------
# Japanese TTS Synthesis for `audio_mode == "narration"` (Channels 4 & 5)
# ---------------------------------------------------------------------------

def _http_tts_synthesize(base_url: str, speaker_name: str, style_name: str, text: str, speed: float) -> tuple[bytes, dict | None]:
    """Synthesize one Japanese line via VOICEVOX (`:50021`) or AivisSpeech (`:10101`)."""
    with urlopen(Request(f"{base_url}/speakers"), timeout=10) as resp:
        speakers = json.loads(resp.read())
    spk_id = next(
        (st["id"] for sp in speakers if sp.get("name") == speaker_name
         for st in sp.get("styles", []) if st.get("name") == style_name),
        None,
    )
    if spk_id is None:
        spk_id = next(
            (sp["styles"][0]["id"] for sp in speakers if sp.get("name") == speaker_name and sp.get("styles")),
            None,
        )
    if spk_id is None:
        spk_id = speakers[0]["styles"][0]["id"]

    q_url = f"{base_url}/audio_query?{urlencode({'text': text, 'speaker': spk_id})}"
    with urlopen(Request(q_url, data=b""), timeout=60) as resp:
        query = json.loads(resp.read())
    query.update(
        speedScale=float(speed),
        intonationScale=1.08,
        prePhonemeLength=0.06,
        postPhonemeLength=0.10,
        pauseLengthScale=0.75,
        outputSamplingRate=24000,
        outputStereo=False,
    )
    s_url = f"{base_url}/synthesis?{urlencode({'speaker': spk_id})}"
    req = Request(s_url, data=json.dumps(query).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=90) as resp:
        wav_bytes = resp.read()
    return wav_bytes, query


def synthesize_japanese_line_pcm(
    text: str,
    speaker_choice: str = "青山龍星",
    speed: float = 1.12,
    sample_rate: int = 24000,
    work_dir: Path | None = None,
) -> tuple[bytes, float, dict | None]:
    """Synthesize a single Japanese narration line to mono 16-bit PCM @ `sample_rate`.

    Supports:
      - VOICEVOX (`青山龍星`, `玄野武宏`, `四国めたん`, `冥鳴ひまり`, etc. on `127.0.0.1:50021`)
      - AivisSpeech (`aivis:まお/おちつき` on `127.0.0.1:10101`)
      - `edge-tts` (`edge:ja-JP-KeitaNeural` / `edge:ja-JP-NanamiNeural`, or automatic fallback)
    """
    plain, _ = parse_styled_chars(text)
    spoken = plain.strip()
    if not spoken:
        n_sil = int(sample_rate * 0.3)
        return b"\x00\x00" * n_sil, 0.3, None

    choice = (speaker_choice or "青山龍星").strip()
    vv_url = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021")
    av_url = os.environ.get("AIVIS_URL", "http://127.0.0.1:10101")

    wav_bytes: bytes | None = None
    query_obj: dict | None = None

    if not choice.lower().startswith("edge:"):
        if choice.lower().startswith("aivis"):
            after = choice.partition(":")[2].strip() if ":" in choice else ""
            sp_name, _, st_name = after.partition("/") if "/" in after else (after or "まお", "/", "おちつき")
            sp_name = sp_name.strip() or "まお"
            st_name = st_name.strip() or "おちつき"
            try:
                wav_bytes, query_obj = _http_tts_synthesize(av_url, sp_name, st_name, spoken, speed)
            except Exception as exc:
                print(f"::warning::AivisSpeech unavailable ({exc}); trying VOICEVOX fallback", flush=True)
        if wav_bytes is None:
            sp_name, _, st_name = choice.partition("/") if "/" in choice else (choice, "/", "ノーマル")
            if sp_name.lower().startswith("aivis"):
                sp_name, st_name = "青山龍星", "ノーマル"
            try:
                wav_bytes, query_obj = _http_tts_synthesize(vv_url, sp_name.strip(), st_name.strip() or "ノーマル", spoken, speed)
            except Exception as exc:
                print(f"::warning::VOICEVOX unavailable ({exc}); falling back to edge-tts", flush=True)

    if wav_bytes is None:
        # Edge-TTS fallback (`ja-JP-KeitaNeural` male / `ja-JP-NanamiNeural` female)
        voice_id = choice.partition(":")[2].strip() if choice.lower().startswith("edge:") else (
            "ja-JP-NanamiNeural" if ("まお" in choice or "female" in choice.lower()) else "ja-JP-KeitaNeural"
        )
        rate_pct = int(round((float(speed) - 1.0) * 100))
        rate_arg = f"{rate_pct:+d}%"
        tmp_mp3 = (work_dir or Path(tempfile.gettempdir())) / f"edge_{abs(hash((spoken, time.monotonic())))}.mp3"
        subprocess.run(
            [sys.executable, "-m", "edge_tts", "--voice", voice_id, f"--rate={rate_arg}", "--text", spoken, "--write-media", str(tmp_mp3)],
            check=True,
        )
        pcm = subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(tmp_mp3), "-ac", "1", "-ar", str(sample_rate), "-f", "s16le", "-"],
            check=True, capture_output=True,
        ).stdout
        tmp_mp3.unlink(missing_ok=True)
        dur = (len(pcm) // 2) / float(sample_rate)
        return pcm, dur, None

    with wave.open(BytesIO(wav_bytes)) as wf:
        ch_n, sw_n, sr_n = wf.getnchannels(), wf.getsampwidth(), wf.getframerate()
        pcm = wf.readframes(wf.getnframes())
    if (ch_n, sw_n, sr_n) != (1, 2, sample_rate):
        pcm = subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "wav", "-i", "pipe:0", "-ac", "1", "-ar", str(sample_rate), "-f", "s16le", "-"],
            input=wav_bytes, check=True, capture_output=True,
        ).stdout
    dur = (len(pcm) // 2) / float(sample_rate)
    return pcm, dur, query_obj


def normalize_pcm_s16le_exact(pcm_bytes: bytes, target_dbfs: float = -16.0, peak_limit: float = 0.92) -> bytes:
    """Sample-exact broadcast loudness normalizer (0-sample latency, preserves exact byte length!)."""
    import numpy as np

    if not pcm_bytes:
        return pcm_bytes
    samples = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32) / 32768.0
    active = samples[np.abs(samples) > 0.008]
    if active.size < 100:
        return pcm_bytes
    rms = float(np.sqrt(np.mean(active * active)))
    target_rms = 10.0 ** (float(target_dbfs) / 20.0)
    gain = min(6.0, target_rms / max(1e-5, rms))
    boosted = samples * gain
    # Smooth soft-knee peak ceiling so transients never hard-clip
    lim = float(peak_limit)
    over = np.abs(boosted) > lim
    if np.any(over):
        sign = np.sign(boosted[over])
        excess = (np.abs(boosted[over]) - lim) / max(0.02, 1.0 - lim)
        boosted[over] = sign * (lim + (1.0 - lim) * np.tanh(excess))
    pcm_out = np.clip(boosted * 32767.0, -32767.0, 32767.0).astype(np.int16)
    return pcm_out.tobytes()


def allocate_beat_subshots(
    beat_shots: list[dict],
    beat_frames: int,
    trim_start: float,
    clip_dur: float,
    base_spd: float = 1.04,
    max_clip_sec: float = 3.5,
) -> list[TimelineSegment]:
    """Allocate `beat_frames` (`30fps` output frames) across `beat_shots` so `sum(exact_frames) == beat_frames`
    TO THE SINGLE FRAME, while NEVER reading past any shot's `src_end`!"""
    max_sub_frames = max(15, int(round(max_clip_sec * OUT_FPS)))
    expanded: list[tuple[float, float, float]] = []
    for sh in beat_shots:
        s0 = max(0.0, min(clip_dur - 0.35, float(sh["src_start"]) - trim_start))
        s1 = max(s0 + 0.35, min(clip_dur, float(sh["src_end"]) - trim_start))
        spd = float(sh.get("speed") or base_spd)
        expanded.append((s0, s1, spd))

    # If fewer shots were supplied than needed to stay <= max_clip_sec, sub-slice long windows cleanly
    while len(expanded) * max_sub_frames < beat_frames:
        # Sub-divide the widest available window
        widest_i = max(range(len(expanded)), key=lambda i: expanded[i][1] - expanded[i][0])
        a, b, sp = expanded[widest_i]
        if b - a < 1.2:
            max_sub_frames = beat_frames  # fallback if window cannot split further
            break
        mid = 0.5 * (a + b)
        expanded[widest_i:widest_i + 1] = [(a, mid, sp), (min(b - 0.35, mid + 0.12), b, sp)]

    weights = [max(0.2, b - a) for a, b, _ in expanded]
    w_sum = sum(weights)
    raw_f = [max(6, int(round(beat_frames * (w / w_sum)))) for w in weights]
    # Clamp any sub-shot exceeding max_sub_frames and redistribute remainder
    for idx in range(len(raw_f)):
        if raw_f[idx] > max_sub_frames and len(raw_f) > 1:
            raw_f[idx] = max_sub_frames
    diff = beat_frames - sum(raw_f)
    step = 1 if diff > 0 else -1
    k = 0
    while diff != 0 and k < 500:
        idx = k % len(raw_f)
        cand = raw_f[idx] + step
        if 6 <= cand <= max(max_sub_frames, beat_frames // len(raw_f) + 2):
            raw_f[idx] = cand
            diff -= step
        k += 1
    if diff != 0:
        raw_f[-1] = max(1, raw_f[-1] + diff)

    segs: list[TimelineSegment] = []
    for (s0, s1, desired_spd), f_cnt in zip(expanded, raw_f):
        out_dur = f_cnt / float(OUT_FPS)
        avail = s1 - s0
        needed = out_dur * desired_spd
        if avail >= needed:
            used_s1 = s0 + needed
            eff_spd = desired_spd
        else:
            # NEVER read past `s1` into an adjacent scene cut or graphic card!
            used_s1 = s1
            eff_spd = max(0.55, avail / max(0.05, out_dur))
        segs.append(TimelineSegment(src_start=round(s0, 4), src_end=round(used_s1, 4), speed=eff_spd, exact_frames=f_cnt))
    return segs


def build_narration_track_and_timeline(
    spec: dict,
    raw_video: Path,
    trim_start: float,
    trim_end: float,
    work_dir: Path,
) -> tuple[Path, TimelineMap, list[dict], list[dict]]:
    """Build Japanese narration WAV, aligned `TimelineMap`, output `subtitles`, and `beat_audit_records`."""
    speaker = str(spec.get("speaker") or "青山龍星")
    v_speed = float(spec.get("voice_speed") or 1.12)
    sr = 24000
    samples_per_frame = sr // OUT_FPS  # 24000 / 30 = 800 exact integer PCM samples per 30fps video frame!
    clip_dur = max(0.5, trim_end - trim_start)
    out_voice_wav = work_dir / "narration_raw.wav"

    # =========================================================================
    # CASE 0 (PREFERRED): BEAT-LOCKED VOICE-TO-SHOT SYNC (`spec["beats"]`)
    # Every beat's audio, visual cut, and subtitle start/end lock to the EXACT 30fps frame (`0.000s` drift)!
    # =========================================================================
    beats_spec = spec.get("beats") or []
    if beats_spec:
        line_pause = float(spec.get("line_pause", 0.16))
        base_spd = float(spec.get("speed_factor") or 1.04)
        max_clip_sec = float(spec.get("max_clip_sec") or 3.5)

        all_pcm_parts: list[bytes] = []
        all_t_segments: list[TimelineSegment] = []
        locked_subs: list[dict] = []
        beat_records: list[dict] = []
        cur_frame = 0

        for b_idx, b in enumerate(beats_spec):
            spk = str(b.get("speaker") or speaker)
            say_txt = str(b["say"])
            disp_txt = str(b.get("text") or say_txt)
            pcm_raw, _, query_obj = synthesize_japanese_line_pcm(say_txt, spk, v_speed, sr, work_dir)
            pcm_norm = normalize_pcm_s16le_exact(pcm_raw)
            n_speech_samples = len(pcm_norm) // 2

            # 2-frame (0.067s) gentle lead-in on Beat 0 only
            pre_samples = (2 * samples_per_frame) if b_idx == 0 else 0
            pause_sec = 0.22 if b_idx == len(beats_spec) - 1 else line_pause
            want_samples = pre_samples + n_speech_samples + int(round(pause_sec * sr))
            beat_frames = max(15, int(round(want_samples / float(samples_per_frame))))
            while beat_frames * samples_per_frame < (pre_samples + n_speech_samples):
                beat_frames += 1
            post_samples = (beat_frames * samples_per_frame) - (pre_samples + n_speech_samples)

            beat_pcm = (b"\x00\x00" * pre_samples) + pcm_norm + (b"\x00\x00" * post_samples)
            assert len(beat_pcm) == beat_frames * samples_per_frame * 2
            all_pcm_parts.append(beat_pcm)

            b_start_frame = cur_frame
            b_end_frame = cur_frame + beat_frames
            bt0 = b_start_frame / float(OUT_FPS)
            bt1 = b_end_frame / float(OUT_FPS)

            # Allocate exact `beat_frames` across `b["shots"]`
            sub_segs = allocate_beat_subshots(
                b["shots"],
                beat_frames=beat_frames,
                trim_start=trim_start,
                clip_dur=clip_dur,
                base_spd=base_spd,
                max_clip_sec=max_clip_sec,
            )
            assert sum(s.exact_frames or 0 for s in sub_segs) == beat_frames
            all_t_segments.extend(sub_segs)

            # Build frame-snapped subtitles strictly inside `[bt0, bt1]` (ZERO bleed across beat cuts!)
            sub_cards = _split_long_japanese_card(disp_txt, max_card_chars=25)
            if len(sub_cards) <= 1:
                locked_subs.append({"start": round(bt0, 4), "end": round(bt1, 4), "text": disp_txt})
            else:
                speech_offset_s = pre_samples / float(sr)
                speech_dur_s = n_speech_samples / float(sr)
                card_frames: list[int] | None = None
                if query_obj is not None:
                    try:
                        from news.voice import fallback_spoken_times
                        plain_all = "".join(parse_styled_chars(c)[0] for c in sub_cards)
                        ct = fallback_spoken_times(plain_all, query_obj, speech_dur_s)
                        if ct and len(ct) == len(plain_all):
                            cuts_f = [b_start_frame]
                            ch_off = 0
                            for c_str in sub_cards[:-1]:
                                ch_off += len(parse_styled_chars(c_str)[0])
                                split_t = bt0 + speech_offset_s + ct[min(len(ct) - 1, ch_off)][0]
                                sf = max(cuts_f[-1] + 6, min(b_end_frame - 6, int(round(split_t * OUT_FPS))))
                                cuts_f.append(sf)
                            cuts_f.append(b_end_frame)
                            card_frames = cuts_f
                    except Exception:
                        card_frames = None
                if card_frames is None:
                    wts = [max(1, len(parse_styled_chars(c)[0])) for c in sub_cards]
                    w_tot = float(sum(wts))
                    cuts_f = [b_start_frame]
                    acc_w = 0.0
                    for wt in wts[:-1]:
                        acc_w += wt
                        sf = max(cuts_f[-1] + 6, min(b_end_frame - 6, b_start_frame + int(round(beat_frames * (acc_w / w_tot)))))
                        cuts_f.append(sf)
                    cuts_f.append(b_end_frame)
                    card_frames = cuts_f
                for c_str, fa, fb in zip(sub_cards, card_frames, card_frames[1:]):
                    if fb > fa:
                        locked_subs.append({
                            "start": round(fa / float(OUT_FPS), 4),
                            "end": round(fb / float(OUT_FPS), 4),
                            "text": c_str,
                        })

            # Audit metadata for `<job_id>_beats_qc.jpg`
            sub_cursor_f = b_start_frame
            sub_audit = []
            for seg in sub_segs:
                sf_n = seg.exact_frames or 0
                sub_audit.append({
                    "src_start": round(trim_start + seg.src_start, 2),
                    "src_end": round(trim_start + seg.src_end, 2),
                    "out_start": round(sub_cursor_f / float(OUT_FPS), 3),
                    "out_end": round((sub_cursor_f + sf_n) / float(OUT_FPS), 3),
                    "frames": sf_n,
                })
                sub_cursor_f += sf_n
            beat_records.append({
                "beat_index": b_idx + 1,
                "start_sec": round(bt0, 3),
                "end_sec": round(bt1, 3),
                "frames": beat_frames,
                "say": say_txt,
                "sub_shots": sub_audit,
            })
            cur_frame = b_end_frame

        full_pcm = b"".join(all_pcm_parts)
        with wave.open(str(out_voice_wav), "wb") as wf:
            wf.setparams((1, 2, sr, 0, "NONE", "not compressed"))
            wf.writeframesraw(full_pcm)

        # Upsample cleanly 24kHz -> 48kHz stereo WITHOUT loudnorm lookahead delay so 0.000s sample lock holds!
        norm_wav = work_dir / "narration_norm.wav"
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-i", str(out_voice_wav),
                "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
                str(norm_wav),
            ],
            check=True,
        )
        return norm_wav, TimelineMap(all_t_segments), locked_subs, beat_records

    narr_segs = spec.get("narration_segments") or []
    narr_lines = spec.get("narration") or []
    explicit_subs = spec.get("subtitles") or []

    # Case C: Explicit timed `subtitles` on continuous video (`[{"start": s, "end": e, "text": "..."}]`)
    if not narr_segs and not narr_lines and explicit_subs:
        timeline = TimelineMap.uniform(clip_dur, float(spec.get("speed_factor", 1.04)))
        out_dur = timeline.total_out_duration
        scaled_subs = prepare_output_subtitles(
            explicit_subs,
            timeline,
            out_dur,
            pre_scaled=bool(spec.get("subtitles_pre_scaled", False)),
            max_card_chars=999,  # keep 1:1 for TTS synthesis first, then split cards for display
        )
        total_samples = int(round(out_dur * sr)) + sr
        master_pcm = bytearray(total_samples * 2)

        display_subs: list[dict] = []
        for idx, item in enumerate(scaled_subs):
            slot_s = item["start"]
            nxt_s = scaled_subs[idx + 1]["start"] if idx + 1 < len(scaled_subs) else out_dur
            avail = max(0.35, nxt_s - slot_s - 0.05)
            pcm, dur, _ = synthesize_japanese_line_pcm(item["text"], speaker, v_speed, sr, work_dir)
            if dur > avail * 1.03:
                # Re-synthesize faster (up to 1.36x) so adjacent lines never collide
                boosted = min(1.38, v_speed * (dur / avail))
                pcm, dur, _ = synthesize_japanese_line_pcm(item["text"], speaker, boosted, sr, work_dir)
            if dur > avail:
                pcm = pcm[: int(avail * sr) * 2]
                dur = avail

            byte_off = int(round(slot_s * sr)) * 2
            end_off = min(len(master_pcm), byte_off + len(pcm))
            if end_off > byte_off:
                master_pcm[byte_off:end_off] = pcm[: end_off - byte_off]

            actual_end = min(nxt_s, max(item["end"], slot_s + dur))
            display_subs.append({"start": slot_s, "end": actual_end, "text": item["text"]})

        trim_bytes = int(round(out_dur * sr)) * 2
        with wave.open(str(out_voice_wav), "wb") as wf:
            wf.setparams((1, 2, sr, 0, "NONE", "not compressed"))
            wf.writeframesraw(bytes(master_pcm[:trim_bytes]))

        # Normalize narration loudness to -15.5 LUFS
        norm_wav = work_dir / "narration_norm.wav"
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-i", str(out_voice_wav),
                "-af", "loudnorm=I=-15.5:TP=-1.5:LRA=9",
                "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
                str(norm_wav),
            ],
            check=True,
        )
        final_subs = prepare_output_subtitles(display_subs, TimelineMap.uniform(out_dur, 1.0), out_dur, pre_scaled=True)
        return norm_wav, timeline, final_subs, []

    # Case A (`narration_segments`) or Case B (`narration` list of strings)
    beats: list[dict] = []
    if narr_segs:
        for seg in narr_segs:
            if isinstance(seg, str):
                beats.append({"text": seg})
            elif isinstance(seg, dict) and str(seg.get("text") or "").strip():
                beats.append(dict(seg))
    else:
        for ln in narr_lines:
            txt = ln.get("text", "") if isinstance(ln, dict) else str(ln)
            if str(txt).strip():
                beats.append({"text": str(txt).strip()})

    line_pause = float(spec.get("line_pause", 0.20))
    pcm_chunks: list[bytes] = []
    beat_slots: list[tuple[float, float, str]] = []
    raw_timed_subs: list[dict] = []
    cursor_t = 0.10  # crisp 0.10s lead-in for 0.0s hook impact
    pcm_chunks.append(b"\x00\x00" * int(round(cursor_t * sr)))

    for idx, b in enumerate(beats):
        spk = str(b.get("speaker") or speaker)
        spoken_txt = str(b.get("say") or b["text"])
        pcm, dur, query_obj = synthesize_japanese_line_pcm(spoken_txt, spk, v_speed, sr, work_dir)
        t0 = cursor_t
        pcm_chunks.append(pcm)
        cursor_t += dur
        pause = 0.28 if idx == len(beats) - 1 else line_pause
        pcm_chunks.append(b"\x00\x00" * int(round(pause * sr)))
        t1 = cursor_t + (pause if idx == len(beats) - 1 else line_pause * 0.90)
        beat_slots.append((t0, t1, b["text"]))

        # Use VOICEVOX mora timestamps (`news.voice.fallback_spoken_times`) when splitting multi-card narration lines!
        sub_cards = _split_long_japanese_card(b["text"], max_card_chars=26)
        if len(sub_cards) > 1 and query_obj is not None:
            try:
                from news.voice import fallback_spoken_times
                plain_all = "".join(parse_styled_chars(c)[0] for c in sub_cards)
                char_times = fallback_spoken_times(plain_all, query_obj, dur)
                if char_times and len(char_times) == len(plain_all):
                    ch_off = 0
                    for c_i, card_str in enumerate(sub_cards):
                        plen = len(parse_styled_chars(card_str)[0])
                        cs = t0 if c_i == 0 else (t0 + char_times[ch_off][0])
                        ce = t1 if c_i == len(sub_cards) - 1 else (t0 + char_times[min(len(char_times) - 1, ch_off + plen - 1)][1])
                        raw_timed_subs.append({"start": cs, "end": max(cs + 0.25, ce), "text": card_str})
                        ch_off += plen
                else:
                    raw_timed_subs.append({"start": t0, "end": t1, "text": b["text"]})
            except Exception:
                raw_timed_subs.append({"start": t0, "end": t1, "text": b["text"]})
        else:
            raw_timed_subs.append({"start": t0, "end": t1, "text": b["text"]})

        cursor_t += pause

    total_voice_dur = cursor_t
    with wave.open(str(out_voice_wav), "wb") as wf:
        wf.setparams((1, 2, sr, 0, "NONE", "not compressed"))
        for ch in pcm_chunks:
            wf.writeframesraw(ch)

    norm_wav = work_dir / "narration_norm.wav"
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(out_voice_wav),
            "-af", "loudnorm=I=-15.5:TP=-1.5:LRA=9",
            "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le",
            str(norm_wav),
        ],
        check=True,
    )

    # Align video segments cleanly to `total_voice_dur`
    explicit_clips = spec.get("clips") or []
    broll_shots = spec.get("broll_shots") or []
    max_shot_sec = float(spec.get("max_clip_sec") or spec.get("max_shot_sec") or 3.8)
    base_spd = float(spec.get("speed_factor") or 1.04)
    has_explicit_v = any("video_start" in b and "video_end" in b for b in beats)
    t_segments: list[TimelineSegment] = []

    if explicit_clips:
        # Non-linear shuffled micro-clips (`clips: [{"src_start": ..., "src_end": ...}, ...]`).
        # Note: `clips` timestamps are relative to `trim_start` (with default `start_sec: 0.0`, exact raw video seconds!).
        pool: list[TimelineSegment] = []
        for cl in explicit_clips:
            s0 = max(0.0, min(clip_dur - 0.35, float(cl["src_start"]) - trim_start))
            s1 = max(s0 + 0.35, min(clip_dur, float(cl["src_end"]) - trim_start))
            spd = float(cl.get("speed") or base_spd)
            pool.append(TimelineSegment(s0, s1, spd))

        pool_out_dur = sum(s.out_duration for s in pool)
        if pool_out_dur >= total_voice_dur:
            # Trim tail of clip sequence to match `total_voice_dur` to 0.0001s
            rem = total_voice_dur
            for seg in pool:
                if rem <= 0.02:
                    break
                if seg.out_duration <= rem + 0.03:
                    t_segments.append(seg)
                    rem -= seg.out_duration
                else:
                    t_segments.append(TimelineSegment(seg.src_start, seg.src_start + rem * seg.speed, seg.speed))
                    rem = 0.0
                    break
        elif pool_out_dur >= total_voice_dur * 0.72:
            # Adjust per-clip playback speed gently within cinema bounds so the exact non-linear sequence fills `total_voice_dur` without repeating!
            scale_spd = pool_out_dur / total_voice_dur  # < 1.0 -> slightly slower micro-clips, 0 repeats!
            for seg in pool:
                t_segments.append(TimelineSegment(seg.src_start, seg.src_end, max(0.72, seg.speed * scale_spd)))
        else:
            # Cycle through shuffled pool in reverse/interleaved order if voiceover is longer than pool
            rem = total_voice_dur
            order = list(pool) + list(reversed(pool[:-1]))
            p_idx = 0
            while rem > 0.04:
                cand = order[p_idx % len(order)]
                p_idx += 1
                if cand.out_duration <= rem + 0.04:
                    t_segments.append(cand)
                    rem -= cand.out_duration
                else:
                    t_segments.append(TimelineSegment(cand.src_start, cand.src_start + rem * cand.speed, cand.speed))
                    rem = 0.0
    elif broll_shots:
        # Curated anti-Content-ID B-roll shot pool (`[{"start": s0, "end": s1}, ...]`),
        # automatically sub-sliced so NO continuous uncut shot exceeds `max_shot_sec` (e.g. 3.8s)!
        cap_out = max_shot_sec if max_shot_sec >= 1.5 else 3.8
        atomic_pool: list[TimelineSegment] = []
        for sh in broll_shots:
            s0 = max(0.0, min(clip_dur - 0.3, float(sh["start"])))
            s1 = max(s0 + 0.3, min(clip_dur, float(sh["end"])))
            spd = float(sh.get("speed") or base_spd)
            max_src_chunk = cap_out * spd
            cur = s0
            while cur + 0.6 < s1:
                take = min(max_src_chunk, s1 - cur)
                if s1 - (cur + take) < 0.7:
                    # Avoid tiny <0.7s orphan tail; cap at max_src_chunk
                    take = min(max_src_chunk, s1 - cur)
                    atomic_pool.append(TimelineSegment(cur, cur + take, spd))
                    break
                atomic_pool.append(TimelineSegment(cur, cur + take, spd))
                # Advance with a 0.32s jump-cut micro-skip to break sequential frame continuity
                cur += take + 0.32
        if not atomic_pool:
            atomic_pool.append(TimelineSegment(0.0, min(clip_dur, cap_out * base_spd), base_spd))

        rem = total_voice_dur
        p_idx = 0
        while rem > 0.04:
            cand = atomic_pool[p_idx % len(atomic_pool)]
            p_idx += 1
            if cand.out_duration <= rem + 0.05:
                t_segments.append(cand)
                rem -= cand.out_duration
            else:
                t_segments.append(TimelineSegment(cand.src_start, cand.src_start + rem * cand.speed, cand.speed))
                rem = 0.0
    elif has_explicit_v:
        n_b = len(beats)
        for idx, (b, (t0, t1, _)) in enumerate(zip(beats, beat_slots)):
            slot_dur = (t1 - t0) + (t0 if idx == 0 else 0.0) + (total_voice_dur - t1 if idx == n_b - 1 else (beat_slots[idx + 1][0] - t1))
            vs = float(b.get("video_start", (idx / n_b) * clip_dur))
            ve = float(b.get("video_end", ((idx + 1) / n_b) * clip_dur))
            vs = max(0.0, min(clip_dur - 0.2, vs))
            ve = max(vs + 0.2, min(clip_dur, ve))
            v_span = ve - vs
            if v_span > slot_dur * 1.38:
                ve = vs + slot_dur * 1.30
                v_span = ve - vs
            spd = max(0.65, min(1.42, v_span / max(0.15, slot_dur)))
            t_segments.append(TimelineSegment(vs, vs + spd * slot_dur, spd))
    else:
        if clip_dur <= total_voice_dur * 1.42:
            spd = max(0.68, clip_dur / max(0.2, total_voice_dur))
            t_segments.append(TimelineSegment(0.0, min(clip_dur, spd * total_voice_dur), spd))
        else:
            # Story clip is much longer than recap voiceover -> pick proportional highlight shots across full story arc
            n_b = max(1, len(beats))
            chunk_src = clip_dur / n_b
            for idx in range(n_b):
                t0, t1, _ = beat_slots[idx]
                prev_end = 0.0 if idx == 0 else beat_slots[idx - 1][1]
                slot_dur = (t1 - prev_end) if idx < n_b - 1 else (total_voice_dur - prev_end)
                spd = 1.14
                take = min(chunk_src, slot_dur * spd)
                vs = idx * chunk_src
                t_segments.append(TimelineSegment(vs, vs + take, take / max(0.15, slot_dur)))

    timeline = TimelineMap(t_segments)
    final_subs = prepare_output_subtitles(
        raw_timed_subs,
        TimelineMap.uniform(timeline.total_out_duration, 1.0),
        timeline.total_out_duration,
        pre_scaled=True,
        max_card_chars=26,
    )
    return norm_wav, timeline, final_subs, []


# ---------------------------------------------------------------------------
# Command 1: `transcribe`
# ---------------------------------------------------------------------------

def run_transcribe(
    raw_video: Path,
    job_id: str,
    out_dir: Path,
    start_sec: float | None = None,
    end_sec: float | None = None,
    language: str = "",
    model_size: str = "small",
) -> dict:
    """Execute fast cloud transcription + 4-frame hardsub ruler sheet generation."""
    t_begin = time.monotonic()
    if not raw_video.is_file():
        raise FileNotFoundError(f"Raw video not found: {raw_video}")
    out_dir.mkdir(parents=True, exist_ok=True)

    meta = probe_media(raw_video)
    raw_dur = max(0.5, float(meta["duration"]))
    t0 = max(0.0, float(start_sec or 0.0))
    t1 = min(raw_dur, float(end_sec)) if (end_sec is not None and float(end_sec) > 0) else raw_dur
    if t1 <= t0 + 0.4:
        raise ValueError(f"Invalid trim window start_sec={t0}, end_sec={t1} on clip of duration {raw_dur}s")
    trimmed_dur = round(t1 - t0, 3)

    with tempfile.TemporaryDirectory(prefix="reup_tr_") as tmp:
        work = Path(tmp)
        # 1. Extract 4 inspection frames at 15%, 40%, 65%, 85% of trimmed clip
        pcts = (0.15, 0.40, 0.65, 0.85)
        frame_files: list[Path] = []
        rel_times: list[float] = []
        actual_w, actual_h = meta["width"], meta["height"]
        for idx, p in enumerate(pcts):
            rel_t = round(trimmed_dur * p, 2)
            rel_times.append(rel_t)
            f_path = work / f"frame_{idx}.jpg"
            fw, fh = extract_frame_jpg(raw_video, t0 + rel_t, f_path)
            if idx == 0:
                actual_w, actual_h = fw, fh
            frame_files.append(f_path)

        # Sample 4 consecutive 0.45s frames near 35% of trimmed clip to flag static photo-slideshows early!
        probe_base = t0 + trimmed_dur * 0.35
        m_imgs = []
        from PIL import Image as _PILImage
        for mk in range(4):
            mf = work / f"mprobe_{mk}.jpg"
            extract_frame_jpg(raw_video, min(t1 - 0.05, probe_base + mk * 0.45), mf)
            with _PILImage.open(mf) as mim:
                m_imgs.append(mim.convert("RGB").resize((320, 180)))
        clip_motion_l1 = round(compute_frames_median_motion_l1(m_imgs), 3)

        frames_jpg = out_dir / f"{job_id}_frames.jpg"
        build_inspection_contact_sheet(
            frame_paths=frame_files,
            timestamps_rel=rel_times,
            trim_start_sec=t0,
            src_w=actual_w,
            src_h=actual_h,
            out_jpg=frames_jpg,
        )

        # Also build a dense 48-frame 4x12 scene timeline sheet (`<job_id>_timeline.jpg`) for clips >= 45s
        if trimmed_dur >= 30.0:
            n_tl = 48 if trimmed_dur >= 90.0 else 24
            tl_files: list[Path] = []
            tl_times: list[float] = []
            for k in range(n_tl):
                rt = round(trimmed_dur * ((k + 0.5) / float(n_tl)), 2)
                tl_times.append(rt)
                tf = work / f"tl_{k:02d}.jpg"
                extract_frame_jpg(raw_video, t0 + rt, tf)
                tl_files.append(tf)
            build_dense_timeline_sheet_4x4(
                frame_paths=tl_files,
                timestamps_rel=tl_times,
                trim_start_sec=t0,
                src_w=actual_w,
                src_h=actual_h,
                out_jpg=out_dir / f"{job_id}_timeline.jpg",
            )

        # 2. Run faster-whisper (`small`, CPU `int8`) if audio exists
        segments_out: list[dict] = []
        detected_lang = language or "unknown"
        lang_prob = 0.0

        if meta["has_audio"]:
            wav_16k = work / "trimmed_16k.wav"
            subprocess.run(
                [
                    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-ss", f"{t0:.3f}",
                    "-to", f"{t1:.3f}",
                    "-i", str(raw_video),
                    "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
                    str(wav_16k),
                ],
                check=True,
            )

            import numpy as np
            from faster_whisper import WhisperModel

            with wave.open(str(wav_16k), "rb") as wf_in:
                pcm_raw = wf_in.readframes(wf_in.getnframes())
            audio_f32 = np.frombuffer(pcm_raw, dtype=np.int16).astype(np.float32) / 32768.0

            lang_arg = language.strip().lower() if language and language.strip().lower() not in ("auto", "") else None
            cpu_threads = max(2, min(8, os.cpu_count() or 4))
            model = WhisperModel(model_size, device="cpu", compute_type="int8", cpu_threads=cpu_threads)
            raw_segs, tr_info = model.transcribe(
                audio_f32,
                language=lang_arg,
                beam_size=3,
                vad_filter=True,
                vad_parameters={"min_silence_duration_ms": 320, "speech_pad_ms": 180},
                word_timestamps=True,
                condition_on_previous_text=False,
            )
            detected_lang = getattr(tr_info, "language", lang_arg or "unknown")
            lang_prob = round(float(getattr(tr_info, "language_probability", 0.0)), 4)

            for seg in raw_segs:
                txt = (seg.text or "").strip()
                if not txt:
                    continue
                if getattr(seg, "no_speech_prob", 0.0) > 0.78 and getattr(seg, "avg_logprob", 0.0) < -1.05:
                    continue
                if WHISPER_HALLUCINATION_RE.match(txt):
                    continue

                words = list(getattr(seg, "words", None) or [])
                # Split long segments (> 5.2s or > 75 chars) at natural word pauses (> 0.28s or sentence punctuation)
                if words and ((seg.end - seg.start) > 5.2 or len(txt) > 75):
                    cur_words = []
                    for w_idx, w_obj in enumerate(words):
                        cur_words.append(w_obj)
                        w_txt = (w_obj.word or "").strip()
                        cur_span = w_obj.end - cur_words[0].start
                        gap_after = (words[w_idx + 1].start - w_obj.end) if w_idx + 1 < len(words) else 9.0
                        ends_punct = w_txt.endswith((".", "?", "!", ",", ";", "。", "？", "！", "，", "、"))
                        if cur_span >= 2.2 and (gap_after >= 0.26 or (ends_punct and cur_span >= 2.8) or cur_span >= 4.8):
                            sub_txt = "".join(x.word for x in cur_words).strip()
                            if sub_txt:
                                segments_out.append({
                                    "id": len(segments_out),
                                    "start": round(max(0.0, float(cur_words[0].start)), 2),
                                    "end": round(min(trimmed_dur, float(w_obj.end)), 2),
                                    "text": sub_txt,
                                })
                            cur_words = []
                    if cur_words:
                        sub_txt = "".join(x.word for x in cur_words).strip()
                        if sub_txt:
                            segments_out.append({
                                "id": len(segments_out),
                                "start": round(max(0.0, float(cur_words[0].start)), 2),
                                "end": round(min(trimmed_dur, float(cur_words[-1].end)), 2),
                                "text": sub_txt,
                            })
                else:
                    segments_out.append({
                        "id": len(segments_out),
                        "start": round(max(0.0, float(seg.start)), 2),
                        "end": round(min(trimmed_dur, float(seg.end)), 2),
                        "text": txt,
                    })

    payload = {
        "job_id": job_id,
        "width": actual_w,
        "height": actual_h,
        "orientation": "horizontal" if actual_w > actual_h else "vertical",
        "recommended_layout": "cinema_box" if actual_w > actual_h else "vertical_cover",
        "fps": meta["fps"],
        "has_audio": meta["has_audio"],
        "sample_motion_l1": clip_motion_l1,
        "is_live_action_sample": bool(clip_motion_l1 >= 1.2),
        "raw_duration_sec": raw_dur,
        "trim_start_sec": round(t0, 3),
        "trim_end_sec": round(t1, 3),
        "trimmed_duration_sec": trimmed_dur,
        "detected_language": detected_lang,
        "language_probability": lang_prob,
        "segment_count": len(segments_out),
        "elapsed_sec": round(time.monotonic() - t_begin, 2),
        "segments": segments_out,
    }
    transcript_json = out_dir / f"{job_id}_transcript.json"
    transcript_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[transcribe] Done in {payload['elapsed_sec']}s: {actual_w}x{actual_h} ({payload['orientation']}), "
        f"lang={detected_lang} ({lang_prob}), {len(segments_out)} segments -> {transcript_json.name}",
        flush=True,
    )
    return payload


# ---------------------------------------------------------------------------
# Command 2: `render`
# ---------------------------------------------------------------------------

def _build_color_grade_filter(grade: str) -> str:
    """Subtle anti-fingerprint cinema color grade filter."""
    g = (grade or "cinema_warm").strip().lower()
    if g in ("none", "off", "false"):
        return "null"
    if g == "cinema_cool":
        return "eq=contrast=1.04:brightness=0.008:saturation=1.04,colorbalance=rs=-0.02:bs=0.03:rh=0.01:bh=0.02"
    if g == "vibrant":
        return "eq=contrast=1.05:brightness=0.012:saturation=1.10"
    # Default `cinema_warm`: subtle contrast lift + warm skin-tone highlights & cool cinema shadows
    return "eq=contrast=1.04:brightness=0.010:saturation=1.05,colorbalance=rs=0.02:bs=-0.015:rh=0.025:bh=-0.02"


def run_render(raw_video: Path, spec_path: Path, out_dir: Path, job_id_override: str = "") -> dict:
    """Execute full `1080x1920 @ 30fps` Japanese localization render pass."""
    t_begin = time.monotonic()
    if not raw_video.is_file():
        raise FileNotFoundError(f"Raw video not found: {raw_video}")
    if not spec_path.is_file():
        raise FileNotFoundError(f"Spec JSON not found: {spec_path}")

    raw_spec = json.loads(spec_path.read_text(encoding="utf-8"))
    meta = probe_media(raw_video)
    raw_dur = max(0.5, float(meta["duration"]))
    spec = validate_and_normalize_spec(raw_spec, source_duration=raw_dur)
    job_id = (job_id_override or spec.get("job_id") or spec_path.stem.removesuffix("_spec")).strip()
    if not JOB_ID_RE.match(job_id):
        raise ValueError(f"Unsafe job_id: {job_id!r}")

    out_dir.mkdir(parents=True, exist_ok=True)
    trim_start = max(0.0, float(spec["start_sec"]))
    trim_end = min(raw_dur, float(spec["end_sec"])) if spec["end_sec"] is not None else raw_dur
    if trim_end <= trim_start + 0.35:
        raise ValueError(f"Invalid trim window [{trim_start}, {trim_end}] on raw duration {raw_dur}s")
    clip_dur = trim_end - trim_start

    # Enforce <= 36% source footage ratio when neither non-linear `beats` nor `clips` is provided
    if raw_dur >= 150.0 and not (spec.get("clips") or spec.get("beats")) and bool(spec.get("enforce_anti_dedup", spec["audio_mode"] == "narration")):
        max_ratio = float(spec.get("max_source_usage_ratio", 0.36))
        if (clip_dur / raw_dur) > max_ratio + 1e-4:
            raise ValueError(
                f"Anti-dedup violation: linear trim [{trim_start:.1f}s..{trim_end:.1f}s] uses {clip_dur / raw_dur * 100:.1f}% "
                f"of {raw_dur:.1f}s source (> {max_ratio * 100:.0f}%). Provide non-linear 'clips' (<= 3.8s each, <= 35% total)!"
            )

    with tempfile.TemporaryDirectory(prefix="reup_rn_") as tmp:
        work = Path(tmp)

        # Verify actual auto-rotated decoded resolution from 1 sample frame
        sample_jpg = work / "probe_0.jpg"
        src_w, src_h = extract_frame_jpg(raw_video, trim_start + min(1.0, clip_dur * 0.2), sample_jpg)

        geom = compute_layout_geometry(
            src_w=src_w,
            src_h=src_h,
            layout=spec["layout"],
            edge_crop_factor=spec["edge_crop_factor"],
            crop_top_pct=spec["crop_top_pct"],
            crop_bottom_pct=spec["crop_bottom_pct"],
            video_center_y=spec.get("video_center_y"),
            box_aspect=spec.get("box_aspect"),
        )

        # Scene cut detection (needed only for `micro_cut: true` or `face_crop_4x3`)
        need_cuts = bool(spec.get("micro_cut")) or geom.layout == "face_crop_4x3"
        scene_cuts = detect_scene_cuts(raw_video, trim_start, trim_end) if need_cuts else []

        # 1. Build TimelineMap + Audio Track + Timed Output Subtitles
        bgm_path = resolve_bgm_path(str(spec.get("bgm", "auto")), spec["channel"])
        bgm_db = float(spec.get("bgm_db", CHANNEL_DEFAULTS[spec["channel"]]["bgm_db"]))
        master_audio_wav = work / "master_48k.wav"
        isolation_used = "none"

        if spec["audio_mode"] == "sub_vocal":
            beat_records = []
            if spec.get("micro_cut"):
                mc_sec = float(spec.get("micro_cut_sec", 0.18))
                timeline = TimelineMap.with_micro_cuts(
                    clip_dur, scene_cuts, speed_factor=spec["speed_factor"], trim_sec=mc_sec
                )
            else:
                timeline = TimelineMap.uniform(clip_dur, speed_factor=spec["speed_factor"])
            out_dur = timeline.total_out_duration

            aligned_wav = work / "aligned_src.wav"
            extract_timeline_audio_wav(raw_video, trim_start, timeline, aligned_wav, meta["has_audio"])

            if meta["has_audio"]:
                vocals_wav = work / "vocals.wav"
                isolation_used = isolate_vocals_track(
                    aligned_wav,
                    vocals_wav,
                    method=spec["isolate_vocals"],
                    work_dir=work,
                )
            else:
                vocals_wav = aligned_wav
                isolation_used = "silent_source"

            mix_voice_and_bgm(
                voice_wav=vocals_wav,
                out_Duration=out_dur,
                bgm_path=bgm_path,
                bgm_db=bgm_db,
                out_master_wav=master_audio_wav,
            )
            out_subtitles = prepare_output_subtitles(
                spec["subtitles"],
                timeline,
                out_dur,
                pre_scaled=bool(spec.get("subtitles_pre_scaled", False)),
            )
        else:
            # `audio_mode == "narration"` (Reup 4 Movie Recap / 映画考察 & Reup 5 Animal Rescue)
            narr_wav, timeline, out_subtitles, beat_records = build_narration_track_and_timeline(
                spec=spec,
                raw_video=raw_video,
                trim_start=trim_start,
                trim_end=trim_end,
                work_dir=work,
            )
            out_dur = timeline.total_out_duration
            ambient_duck = 0.0 if spec.get("mute_source_audio") else float(spec.get("ambient_duck_pct", 0.12))
            ambient_wav = work / "ambient_aligned.wav"
            if meta["has_audio"] and ambient_duck > 0.005:
                extract_timeline_audio_wav(raw_video, trim_start, timeline, ambient_wav, True)
            else:
                ambient_wav = None

            mix_voice_and_bgm(
                voice_wav=narr_wav,
                out_Duration=out_dur,
                bgm_path=bgm_path,
                bgm_db=bgm_db,
                out_master_wav=master_audio_wav,
                ambient_wav=ambient_wav,
                ambient_duck_pct=ambient_duck,
            )
            isolation_used = "narration_tts"

        # 1b. Hard Live-Motion Guard: verify every sub-shot in `beats`/`clips` has real moving actors/camera!
        motion_scores: list[float] = []
        if not bool(spec.get("allow_static_stills", False)) and (spec.get("beats") or spec.get("clips")):
            min_l1 = float(spec.get("min_motion_l1", 1.2))
            failed_tags: list[str] = []
            for s_i, seg in enumerate(timeline.segments):
                a0 = trim_start + seg.src_start
                a1 = trim_start + seg.src_end
                try:
                    m_score = check_clip_has_real_motion(
                        video_path=raw_video,
                        abs_start=a0,
                        abs_end=a1,
                        work_dir=work,
                        tag=f"seg{s_i:02d}",
                        min_median_l1=min_l1,
                    )
                    motion_scores.append(m_score)
                except RuntimeError as err:
                    motion_scores.append(0.0)
                    failed_tags.append(str(err))
            if failed_tags:
                raise RuntimeError(" ; ".join(failed_tags))
            print(f"[motion-guard] PASSED all {len(motion_scores)} shots (scores: {motion_scores})", flush=True)

        # 2. Compute `mask_band` on `1080x1920` canvas & Subtitle Vertical Center `sub_cy`
        mask_band_canvas: tuple[int, int] | None = None
        if spec.get("mask_band"):
            y1_p, y2_p = spec["mask_band"]
            if str(spec.get("mask_band_space") or "source").lower() == "canvas":
                cy1, cy2 = int(round(y1_p * CANVAS_H)), int(round(y2_p * CANVAS_H))
            else:
                cy1 = geom.map_source_ypct_to_canvas(y1_p)
                cy2 = geom.map_source_ypct_to_canvas(y2_p)
            if cy2 > cy1 + 12:
                mask_band_canvas = (max(0, cy1), min(CANVAS_H, cy2))

        if spec.get("subtitle_y") is not None:
            sub_cy = int(spec["subtitle_y"])
        elif mask_band_canvas is not None and 980 <= (mask_band_canvas[0] + mask_band_canvas[1]) // 2 <= 1650:
            # Place Japanese subtitles right over the sleek dark mask band!
            sub_cy = (mask_band_canvas[0] + mask_band_canvas[1]) // 2
        else:
            sub_cy = geom.default_sub_cy
        sub_strip_y = max(920, min(CANVAS_H - SUB_STRIP_H - 180, sub_cy - SUB_STRIP_H // 2))

        # 3. Pre-render `static_chrome.png` (`1080x1920` RGBA) + unique `820x280` Skia Subtitle Cards
        chrome_png = work / "static_chrome.png"
        chrome_im = render_static_chrome_rgba(
            geom=geom,
            hook_lines=spec["hook_lines"],
            hook_accent_color=str(spec.get("hook_accent_color") or "#FFD43B"),
            channel_tag=str(spec.get("channel_tag") or ""),
            mask_band_canvas=mask_band_canvas,
            font_style=str(spec.get("font_style") or "gothic"),
        )
        chrome_im.save(chrome_png, "PNG")

        sub_font = resolve_japanese_font(str(spec.get("font_style") or "gothic"))
        sub_accent = str(spec.get("hook_accent_color") or "#FFD43B")
        empty_strip_bytes = bytes(SUB_STRIP_W * SUB_STRIP_H * 4)
        card_cache: dict[str, bytes] = {}
        for sub in out_subtitles:
            txt = sub["text"]
            if txt not in card_cache:
                card_cache[txt] = render_subtitle_strip_card_bytes(
                    text=txt,
                    font_path=sub_font,
                    accent_color=sub_accent,
                )

        # 4. Build FFmpeg Video Filtergraph Script
        if geom.layout == "face_crop_4x3":
            face_shots = compute_face_crop_shots(
                raw_video, trim_start, trim_end, geom, timeline, scene_cuts, work,
                edge_crop_factor=spec["edge_crop_factor"],
            )
            crop_x_expr = f"'{build_piecewise_crop_x_expr(face_shots)}'"
        else:
            crop_x_expr = str(geom.src_x0)

        color_filter = _build_color_grade_filter(str(spec.get("color_grade") or "cinema_warm"))
        hflip_filter = ",hflip" if spec.get("hflip") else ""

        fg_lines: list[str] = []
        if len(timeline.segments) == 1:
            seg = timeline.segments[0]
            fg_lines.append(f"[0:v]setpts=(PTS-STARTPTS)/{seg.speed:.6f},fps={OUT_FPS}[vtime]")
            video_input_args = [
                "-ss", f"{trim_start + seg.src_start:.4f}",
                "-to", f"{trim_start + seg.src_end:.4f}",
                "-i", str(raw_video),
            ]
        elif timeline.is_monotonic_uniform_speed():
            # Fast O(1)-RAM single-stream `select` for scene-cut micro-trims!
            s_min = timeline.segments[0].src_start
            s_max = timeline.segments[-1].src_end
            spd = timeline.segments[0].speed
            terms = "+".join(
                f"between(t,{seg.src_start - s_min:.4f},{seg.src_end - s_min:.4f})"
                for seg in timeline.segments
            )
            fg_lines.append(
                f"[0:v]fps={OUT_FPS},select='{terms}',setpts=N/({OUT_FPS}*TB*{spd:.6f}),fps={OUT_FPS}[vtime]"
            )
            video_input_args = [
                "-ss", f"{trim_start + s_min:.4f}",
                "-to", f"{trim_start + s_max:.4f}",
                "-i", str(raw_video),
            ]
        else:
            # Variable-speed / non-contiguous multi-shot assembly (`narration_segments`):
            # Use fast keyframe `-ss` per shot into lossless-ish ultrafast TS segments (< 120MB RAM even on 20m movies!)
            vseg_dir = work / "vsegs"
            vseg_dir.mkdir(parents=True, exist_ok=True)
            vseg_files: list[Path] = []
            for idx, seg in enumerate(timeline.segments):
                ts_out = vseg_dir / f"v_{idx:03d}.ts"
                vf_expr = f"setpts=(PTS-STARTPTS)/{seg.speed:.6f},fps={OUT_FPS}"
                extra_frame_args: list[str] = []
                if seg.exact_frames is not None and seg.exact_frames > 0:
                    # Clone final clean frame if 24->30fps rounding needs 1 frame, and lock exact output frame count!
                    vf_expr = f"setpts=(PTS-STARTPTS)/{seg.speed:.6f},tpad=stop_mode=clone:stop_duration=0.30,fps={OUT_FPS}"
                    extra_frame_args = ["-frames:v", str(seg.exact_frames)]
                subprocess.run(
                    [
                        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                        "-ss", f"{trim_start + seg.src_start:.4f}",
                        "-to", f"{trim_start + seg.src_end:.4f}",
                        "-i", str(raw_video),
                        "-an",
                        "-vf", vf_expr,
                        *extra_frame_args,
                        "-r", str(OUT_FPS),
                        "-c:v", "libx264", "-preset", "ultrafast", "-crf", "14", "-pix_fmt", "yuv420p",
                        str(ts_out),
                    ],
                    check=True,
                )
                vseg_files.append(ts_out)
            vlist = vseg_dir / "vlist.txt"
            vlist.write_text("\n".join(f"file '{p.as_posix()}'" for p in vseg_files), encoding="utf-8")
            assembled_mp4 = vseg_dir / "assembled_vtime.mp4"
            subprocess.run(
                [
                    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-f", "concat", "-safe", "0", "-i", str(vlist),
                    "-c", "copy", str(assembled_mp4),
                ],
                check=True,
            )
            fg_lines.append(f"[0:v]fps={OUT_FPS}[vtime]")
            video_input_args = ["-i", str(assembled_mp4)]

        # Crop -> Scale -> Pad onto 1080x1920 #000000 Cinema Canvas -> Color Grade
        pad_chain = (
            f"[vtime]crop=w={geom.crop_w}:h={geom.crop_h}:x={crop_x_expr}:y={geom.src_y0},"
            f"scale={geom.dst_w}:{geom.dst_h}:flags=lanczos{hflip_filter}"
        )
        if color_filter != "null":
            pad_chain += f",{color_filter}"
        if geom.dst_w != CANVAS_W or geom.dst_h != CANVAS_H:
            pad_chain += f",pad={CANVAS_W}:{CANVAS_H}:{geom.dst_x}:{geom.dst_y}:color=black"
        pad_chain += ",setsar=1[vbase]"
        fg_lines.append(pad_chain)

        # Optional heavy blur + dark crush underneath `mask_band_canvas` so bright white hardsubs NEVER ghost through!
        cur_v = "[vbase]"
        if mask_band_canvas is not None:
            mb_y1 = max(0, mask_band_canvas[0] - 8)
            mb_y2 = min(CANVAS_H, mask_band_canvas[1] + 8)
            mb_h = even_int(mb_y2 - mb_y1, 16)
            mb_y1 = min(CANVAS_H - mb_h, mb_y1)
            fg_lines.append(f"{cur_v}split=2[vb_main][vb_band]")
            fg_lines.append(
                f"[vb_band]crop={CANVAS_W}:{mb_h}:0:{mb_y1},gblur=sigma=20,eq=brightness=-0.50:saturation=0.5[vb_blur]"
            )
            fg_lines.append(f"[vb_main][vb_blur]overlay=0:{mb_y1}[vmasked]")
            cur_v = "[vmasked]"

        # Input 1 = master_audio_wav, Input 2 = static_chrome.png, Input 3 = rawvideo RGBA subtitle strip (`pipe:0`)
        fg_lines.append(f"{cur_v}[2:v]overlay=0:0:format=auto[vchrome]")
        fg_lines.append(
            f"[vchrome][3:v]overlay={SUB_STRIP_X}:{sub_strip_y}:format=auto:eof_action=pass,format=yuv420p[vout]"
        )

        fscript_path = work / "render_fg.txt"
        fscript_path.write_text(";\n".join(fg_lines), encoding="utf-8")

        out_mp4 = out_dir / f"{job_id}_jp.mp4"
        total_frames = max(1, int(round(out_dur * OUT_FPS)))

        ffmpeg_cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            *video_input_args,
            "-i", str(master_audio_wav),
            "-i", str(chrome_png),
            "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{SUB_STRIP_W}x{SUB_STRIP_H}", "-r", str(OUT_FPS), "-i", "pipe:0",
            "-filter_complex_script", str(fscript_path),
            "-map", "[vout]",
            "-map", "1:a",
            "-t", f"{out_dur:.4f}",
            "-r", str(OUT_FPS),
            "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            str(out_mp4),
        ]

        # Stream pre-built `bytes` subtitle frames at 3-5 GB/s (~1s total Python overhead, 0.000s frame drift!)
        proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        sub_idx = 0
        n_subs = len(out_subtitles)
        try:
            assert proc.stdin is not None
            for f_i in range(total_frames):
                t = (f_i + 0.5) / OUT_FPS
                while sub_idx < n_subs and out_subtitles[sub_idx]["end"] <= t:
                    sub_idx += 1
                if sub_idx < n_subs and out_subtitles[sub_idx]["start"] <= t < out_subtitles[sub_idx]["end"]:
                    buf = card_cache[out_subtitles[sub_idx]["text"]]
                else:
                    buf = empty_strip_bytes
                proc.stdin.write(buf)
            proc.stdin.close()
        except BrokenPipeError:
            pass
        stderr_bytes = proc.stderr.read() if proc.stderr else b""
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"FFmpeg render failed (exit {ret}): {stderr_bytes.decode('utf-8', 'replace')}")

        # 5. Post-Render Quality Gate & 3x3 Verification Contact Sheet (`<job_id>_sheet.jpg`)
        out_meta = probe_media(out_mp4)
        if out_meta["width"] != CANVAS_W or out_meta["height"] != CANVAS_H or not out_meta["has_audio"]:
            raise RuntimeError(f"Output QC failed: expected 1080x1920 with audio, got {out_meta}")

        # Prefer timestamps where subtitles are visible so all 9 QC frames show live Japanese typography!
        qc_times: list[float] = []
        render_dur = max(0.5, float(out_meta["duration"]))
        for k in range(9):
            target_t = render_dur * (0.06 + k * 0.11)
            # Nudge slightly (+/- 0.8s) onto the nearest active subtitle midpoint if one is nearby
            nearest = next(
                (
                    0.5 * (s["start"] + min(s["end"], s["start"] + 2.4))
                    for s in out_subtitles
                    if (s["start"] - 0.8) <= target_t <= (s["end"] + 0.8)
                ),
                target_t,
            )
            qc_times.append(max(0.05, min(render_dur - 0.08, nearest)))

        qc_frames: list[Path] = []
        for k, qt in enumerate(qc_times):
            qf = work / f"qc_{k}.jpg"
            extract_frame_jpg(out_mp4, qt, qf)
            qc_frames.append(qf)

        sheet_jpg = out_dir / f"{job_id}_sheet.jpg"
        title_str = str(spec.get("title") or (" / ".join(spec["hook_lines"]) if spec["hook_lines"] else job_id))
        build_verification_sheet_3x3(qc_frames, qc_times, title_str, sheet_jpg)

        if beat_records:
            build_beats_qc_sheet(out_mp4, beat_records, work, out_dir / f"{job_id}_beats_qc.jpg")

    report = {
        "job_id": job_id,
        "channel": spec["channel"],
        "audio_mode": spec["audio_mode"],
        "vocal_isolation": isolation_used,
        "layout": geom.layout,
        "source_resolution": f"{src_w}x{src_h}",
        "output_resolution": f"{CANVAS_W}x{CANVAS_H}",
        "output_duration_sec": out_meta["duration"],
        "subtitle_count": len(out_subtitles),
        "shot_motion_l1_scores": motion_scores,
        "mp4_bytes": out_mp4.stat().st_size,
        "elapsed_sec": round(time.monotonic() - t_begin, 2),
    }
    (out_dir / f"{job_id}_meta.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[render] Done in {report['elapsed_sec']}s: {out_mp4.name} ({report['mp4_bytes'] / 1e6:.2f} MB, "
        f"{report['output_duration_sec']}s, layout={geom.layout}, audio={spec['audio_mode']}/{isolation_used})",
        flush=True,
    )
    return report


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cloud Reup Localization Pipeline (transcribe / render)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_tr = sub.add_parser("transcribe", help="Transcribe raw video + build 2x2 hardsub ruler contact sheet")
    p_tr.add_argument("--raw", required=True, type=Path, help="Path to <job_id>_raw.mp4")
    p_tr.add_argument("--job-id", required=True, help="Unique ASCII job slug")
    p_tr.add_argument("--out-dir", required=True, type=Path, help="Output directory")
    p_tr.add_argument("--start-sec", default="", help="Optional trim start in seconds")
    p_tr.add_argument("--end-sec", default="", help="Optional trim end in seconds")
    p_tr.add_argument("--language", default="", help="Optional language code (en, ko, zh, auto)")
    p_tr.add_argument("--model", default="small", help="faster-whisper model size (default: small)")

    p_rn = sub.add_parser("render", help="Render final 1080x1920 Japanese video + 3x3 QC sheet")
    p_rn.add_argument("--raw", required=True, type=Path, help="Path to <job_id>_raw.mp4")
    p_rn.add_argument("--spec", required=True, type=Path, help="Path to <job_id>_spec.json")
    p_rn.add_argument("--job-id", default="", help="Optional job_id override")
    p_rn.add_argument("--out-dir", required=True, type=Path, help="Output directory")

    p_ins = sub.add_parser("inspect-spec", help="Print GitHub Actions step outputs for <job_id>_spec.json")
    p_ins.add_argument("--spec", required=True, type=Path)

    args = parser.parse_args(argv)

    if args.cmd == "inspect-spec":
        spec = validate_and_normalize_spec(json.loads(args.spec.read_text(encoding="utf-8")))
        need_demucs = "yes" if (spec["audio_mode"] == "sub_vocal" and spec["isolate_vocals"] in ("auto", "demucs")) else "no"
        spk = str(spec.get("speaker") or "青山龍星").strip().lower()
        need_aivis = "yes" if (spec["audio_mode"] == "narration" and spk.startswith("aivis")) else "no"
        need_vv = "yes" if (spec["audio_mode"] == "narration" and not spk.startswith(("aivis", "edge:"))) else "no"
        print(f"audio_mode={spec['audio_mode']}")
        print(f"need_demucs={need_demucs}")
        print(f"need_voicevox={need_vv}")
        print(f"need_aivis={need_aivis}")
        return 0

    if args.cmd == "transcribe":
        s_val = float(args.start_sec) if str(args.start_sec).strip() not in ("", "None") else None
        e_val = float(args.end_sec) if str(args.end_sec).strip() not in ("", "None") else None
        run_transcribe(
            raw_video=args.raw,
            job_id=args.job_id,
            out_dir=args.out_dir,
            start_sec=s_val,
            end_sec=e_val,
            language=args.language,
            model_size=args.model,
        )
        return 0

    if args.cmd == "render":
        run_render(
            raw_video=args.raw,
            spec_path=args.spec,
            out_dir=args.out_dir,
            job_id_override=args.job_id,
        )
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
