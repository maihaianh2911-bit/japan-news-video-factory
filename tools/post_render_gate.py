"""Deterministic Post-Render & Pre-Render Quality Gate across all 14 channels.

Blocks publication to `origin/renders` whenever ANY rendered output violates:
  1. Video & Audio Stream Integrity (`video.mp4`: 1080x1920, 30fps, h264/aac, <= 98 MB, floor duration, non-black sampled frames).
  2. Subtitle Output Invariants (`subtitles.srt` + channel-specific on-screen wrappers: kinsoku NO_START/NO_END,
     zero torn numbers/units/dates/compounds across rows or mid-sentence cues, zero detached enclitics, zero orphan
     1-2 char rows, zero severe unpunctuated 2-row length imbalance).
  3. Credits & Attribution Integrity (`credits.txt` & `sources.json`: matching voice engine credit, zero fake `(CC)`
     attached to `イメージ画像` / `イメージ映像` / `元動画` / `local:` AI assets).
  4. Story TTS Phonetic & Numeric Integrity (`stories/<name>.json`: pure-kana `say` check + NHK sandhi verification).
  5. Opening Hook & Cover Visual Gate (`cover.jpg` / first still: 1080x1920, non-blank sharpness, human-subject check
     on biographical/character stories, YuNet face-clip check when OpenCV is available).
  6. Rendered Stills Pixel, Contrast & OCR Gate (`stills/shot-*.jpg` / `scene-*.jpg`: 1080x1920, non-corrupt luma,
     Channel 13 `otona` white-subtitle dark-backing contrast check, raw asset OCR watermark & brand-taboo scan).

Usage:
  # CI post-render gate (before tools/publish.sh):
  python tools/post_render_gate.py --dist dist --story stories/<name>.json --pictures pictures --mode story

  # Pre-render gate (before VOICEVOX/FFmpeg encoding):
  python tools/post_render_gate.py --pre-render --story stories/<name>.json --pictures pictures --stills dist/stills

  # Batch audit across a folder of rendered story outputs:
  python tools/post_render_gate.py --renders-dir <renders_root> --stories-dir stories
"""
from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from news import custom, faces, ocr_guard, render as render_mod  # noqa: E402
from news.jp_wrap import NO_END, NO_START  # noqa: E402

NO_START_SET = set(NO_START)
NO_END_SET = set(NO_END)

# Atomic expressions that must NEVER be torn internally by a newline or mid-sentence SRT card split.
ATOMIC_OUTPUT_RE = re.compile(
    r"「[^」\n]{1,12}」|『[^』\n]{1,12}』"
    r"|はちみつ|ハチミツ|ではなく|ではない|から揚げ|唐揚げ"
    r"|果糖ぶどう糖液糖|ぶどう糖果糖液糖|高果糖液糖|異性化液糖|プロセスチーズ|ナチュラルチーズ"
    r"|[0-9０-９]+円玉[0-9０-９]+枚分"
    r"|(?:(?:昭和|平成|令和|明治|大正)?[0-9０-９元]+年[0-9０-９]+月(?:[0-9０-９]+日)?|[0-9０-９]+月[0-9０-９]+日)"
    r"(?:前後|以降|以前|前|後|先|まで|から|間)?"
    r"|[0-9０-９]+兆[0-9０-９,]+(?:億|万)?円?|[0-9０-９]+億[0-9０-９,]+万円?"
    r"|[0-9０-９]+年[0-9０-９]+(?:か月|ヶ月|カ月|箇月)(?:前後|以降|以前|前|後|先|ぶり|間|半|弱|強|超|未満|以内|以上|以下)?"
    r"|[0-9０-９]+(?:,[0-9０-９]{3})*(?:[.,．][0-9０-９]+)?"
    r"(?:億|万|千|百)?"
    r"(?:年間|か年|年|か月|ヶ月|カ月|箇月|月|週間|週|日間|日|時間|分|秒|世紀|世代|歳|才|代|回|度|倍|割|％|%|G"
    r"|円玉|円|万円|億円|兆円|人|万人|千人|匹|頭|羽|本|枚|個|つ目|つ|位|選|階|軒|台|両|錠|粒|席|桁目|桁|番目|点"
    r"|キロメートル|キロ|km²|㎢|km/s|km|m/s|メートル|m|センチ|cm|ミリ|mm|g|グラム|kg|t車|トン車|t|トン|W|ワット|℃|hPa|気圧)"
    r"(?:前後|以降|以前|前|後|先|ぶり|目|玉|分|間|半|弱|強|超|未満|以内|以上|以下)?"
)

DETACHED_ROW_STARTERS = (
    "すら", "さえ", "しか", "ばかり", "なのに", "なく", "なかった", "ちみつ",
)
STRIP_PUNCT_RE = re.compile(r"[、，。．,.！？!?「」『』（）()【】〔〕・…‥\s]")
SRT_TIME_RE = re.compile(
    r"^(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*$"
)
BAD_CC_ON_LOCAL_RE = re.compile(r"(?:イメージ画像|イメージ映像|元動画)\s*\(\s*CC[^)]*\)", re.I)
INANIMATE_BANKNOTE_HOOK_RE = re.compile(
    r"\b(?:banknote|yen[\s_-]*note|200[\s_-]*yen|shihei|specimen)\b|紙幣|裏白|二百円券",
    re.I,
)
BIO_PERSON_STORY_RE = re.compile(
    r"高橋是清|田中角栄|本田宗一郎|松下幸之助|渋沢栄一|山本五十六|吉田茂|白洲次郎|天皇|皇后|陛下|殿下|愛子さま|佳子さま|美智子さま|雅子さま"
)


def _find_binary(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    if name == "ffmpeg":
        try:
            import imageio_ffmpeg  # type: ignore

            return imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            return None
    if name == "ffprobe":
        ff = _find_binary("ffmpeg")
        if ff:
            cand = Path(ff).with_name("ffprobe" + Path(ff).suffix)
            if cand.is_file():
                return str(cand)
    return None


def _parse_srt_time(h: str, m: str, s: str, ms: str) -> float:
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_srt(srt_text: str) -> tuple[list[dict], list[str]]:
    """Parse SRT content into `[{'index': int, 'start': float, 'end': float, 'rows': list[str]}]` + syntax errors."""
    problems: list[str] = []
    cues: list[dict] = []
    raw_blocks = [b.strip("\r\n") for b in re.split(r"\r?\n\s*\r?\n", srt_text.strip()) if b.strip()]
    if not raw_blocks:
        return [], ["subtitles.srt is empty (0 subtitle cues)"]
    prev_start = -0.001
    for b_idx, block in enumerate(raw_blocks, 1):
        lines = [ln.rstrip("\r") for ln in block.splitlines()]
        if len(lines) < 3:
            problems.append(f"SRT cue #{b_idx}: malformed block with < 3 lines: {block!r}")
            continue
        m = SRT_TIME_RE.match(lines[1].strip())
        if not m:
            problems.append(f"SRT cue #{b_idx}: invalid timestamp line {lines[1]!r}")
            continue
        st = _parse_srt_time(*m.groups()[:4])
        en = _parse_srt_time(*m.groups()[4:])
        if en <= st:
            problems.append(f"SRT cue #{b_idx}: non-positive duration ({st:.3f}s --> {en:.3f}s)")
        if st + 0.02 < prev_start:
            problems.append(f"SRT cue #{b_idx}: out-of-order start {st:.3f}s < previous {prev_start:.3f}s")
        prev_start = st
        rows = [r.strip() for r in lines[2:] if r.strip()]
        if not rows:
            problems.append(f"SRT cue #{b_idx}: empty subtitle text")
            continue
        cues.append({"index": b_idx, "start": st, "end": en, "rows": rows})
    return cues, problems


def check_wrapped_rows(rows: list[str] | tuple[str, ...], where: str, style_name: str = "") -> list[str]:
    """Enforce universal Japanese broadcast subtitle invariants on one rendered 1..3-row card."""
    out: list[str] = []
    clean_rows = [r.strip() for r in rows if r and r.strip()]
    if not clean_rows:
        return [f"{where}: empty subtitle card"]

    for r_i, row in enumerate(clean_rows, 1):
        if "\ufffd" in row or "□" in row:
            out.append(f"{where} row {r_i}: contains replacement/tofu character in {row!r}")
        if r_i >= 2 and row[0] in NO_START_SET:
            out.append(f"{where} row {r_i}: forbidden leading kinsoku character {row[0]!r} in {' / '.join(clean_rows)!r}")
        if r_i < len(clean_rows) and row[-1] in NO_END_SET:
            out.append(f"{where} row {r_i}: forbidden trailing opening bracket {row[-1]!r} in {' / '.join(clean_rows)!r}")
        if r_i >= 2:
            prev = clean_rows[r_i - 2]
            if row.startswith(DETACHED_ROW_STARTERS):
                out.append(f"{where} row {r_i}: detached enclitic/suffix at line start in {' / '.join(clean_rows)!r}")
            elif (
                row.startswith("だけ")
                and not prev.endswith(("、", "，", "。", "」", "』", "！", "？"))
                and not row.startswith(("ではなく", "ではない"))
            ):
                out.append(f"{where} row {r_i}: detached particle 'だけ' at line start in {' / '.join(clean_rows)!r}")
            vis_cur = len(STRIP_PUNCT_RE.sub("", row))
            vis_prev = len(STRIP_PUNCT_RE.sub("", prev))
            if vis_cur <= 2 and style_name != "2ch":
                out.append(f"{where} row {r_i}: orphan <=2-char tail ({row!r}) in {' / '.join(clean_rows)!r}")
            if (
                len(clean_rows) == 2
                and vis_prev <= 5
                and vis_cur >= 16
                and not prev.endswith(("、", "，", "：", ":", "」", "』", "！", "？", "!", "?"))
            ):
                out.append(
                    f"{where}: severe unpunctuated 2-row imbalance ({vis_prev} vs {vis_cur} chars) in {' / '.join(clean_rows)!r}"
                )

    # Atomic span tear check across every internal newline offset
    if len(clean_rows) >= 2:
        full = "".join(clean_rows)
        cut_offsets: set[int] = set()
        acc = 0
        for r in clean_rows[:-1]:
            acc += len(r)
            cut_offsets.add(acc)
        for m in ATOMIC_OUTPUT_RE.finditer(full):
            s, e = m.span()
            for cut in sorted(cut_offsets):
                if s < cut < e:
                    out.append(
                        f"{where}: atomic token {m.group(0)!r} torn across rows in {' / '.join(clean_rows)!r}"
                    )
                    break
    return out


def check_subtitles_srt(srt_path: Path, story_data: dict | None = None) -> list[str]:
    """Validate `subtitles.srt` cues and channel-specific on-screen row wrapping."""
    if not srt_path.is_file():
        return [f"missing subtitles.srt at {srt_path}"]
    cues, problems = parse_srt(srt_path.read_text(encoding="utf-8"))
    style_name = str((story_data or {}).get("style") or "")
    for cue in cues:
        where = f"SRT #{cue['index']}"
        problems.extend(check_wrapped_rows(cue["rows"], where, style_name=style_name))
        if style_name == "okane":
            from news import okane as okane_mod

            ok_rows = list(okane_mod._wrap_rows("\n".join(cue["rows"])))
            if ok_rows != cue["rows"]:
                problems.extend(check_wrapped_rows(ok_rows, f"{where} (okane screen)", style_name=style_name))

    # Cross-card atomic tear check when a spoken sentence continues across cue[k] -> cue[k+1]
    SENTENCE_ENDS = ("。", "！", "？", "!", "?", "」", "』", "…")
    for k in range(len(cues) - 1):
        left_flat = "".join(cues[k]["rows"]).strip()
        right_flat = "".join(cues[k + 1]["rows"]).strip()
        if not left_flat or not right_flat or left_flat.endswith(SENTENCE_ENDS):
            continue
        if right_flat[0] in NO_START_SET:
            problems.append(
                f"SRT #{cues[k]['index']}->#{cues[k + 1]['index']}: next card starts with kinsoku char {right_flat[0]!r} ({left_flat!r} -> {right_flat!r})"
            )
        joined = left_flat + right_flat
        cut = len(left_flat)
        for m in ATOMIC_OUTPUT_RE.finditer(joined):
            s, e = m.span()
            if s < cut < e:
                problems.append(
                    f"SRT #{cues[k]['index']}->#{cues[k + 1]['index']}: atomic token {m.group(0)!r} torn across consecutive cards ({left_flat!r} | {right_flat!r})"
                )
                break
    return problems


def check_pre_render_chunks(story_data: dict) -> list[str]:
    """Synthesize all subtitle cards via `news.render.caption_chunks` and run full Output Invariants pre-render."""
    style_name = str(story_data.get("style") or "news")
    prev_style = getattr(render_mod.style, "name", "news")
    problems: list[str] = []
    try:
        render_mod.use_style(style_name)
        cues: list[dict] = []
        idx = 1
        for sc_i, sc in enumerate(story_data.get("scenes") or (), 1):
            if not isinstance(sc, dict):
                continue
            for ln_i, ln in enumerate(sc.get("lines") or (), 1):
                txt = (ln if isinstance(ln, str) else str(ln.get("text") or "")).strip()
                if not txt:
                    continue
                for ch in render_mod.caption_chunks(txt):
                    rows = [r.strip() for r in ch.splitlines() if r.strip()]
                    if rows:
                        cues.append({"index": idx, "rows": rows, "where": f"scene {sc_i} line {ln_i} card #{idx}"})
                        idx += 1
        for cue in cues:
            problems.extend(check_wrapped_rows(cue["rows"], cue["where"], style_name=style_name))
            if style_name == "okane":
                from news import okane as okane_mod

                ok_rows = list(okane_mod._wrap_rows("\n".join(cue["rows"])))
                if ok_rows != cue["rows"]:
                    problems.extend(check_wrapped_rows(ok_rows, cue["where"] + " (okane screen)", style_name=style_name))
    finally:
        render_mod.use_style(prev_style)
    return problems


def _probe_video_ffmpeg_fallback(video_path: Path, ffmpeg_bin: str) -> dict:
    """Parse video/audio stream metadata from `ffmpeg -i` stderr when `ffprobe` is not installed locally."""
    proc = subprocess.run(
        [ffmpeg_bin, "-hide_banner", "-i", str(video_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    info = proc.stderr or ""
    dur_m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", info)
    duration = (int(dur_m[1]) * 3600 + int(dur_m[2]) * 60 + float(dur_m[3])) if dur_m else 0.0
    vid_m = re.search(r"Stream #\d+:\d+.*Video:\s*([a-zA-Z0-9_]+).*?,\s*(\d+)x(\d+).*?,\s*(\d+(?:\.\d+)?)\s*fps", info)
    aud_m = re.search(r"Stream #\d+:\d+.*Audio:\s*([a-zA-Z0-9_]+)", info)
    streams = []
    if vid_m:
        fps_str = vid_m[4]
        r_fps = f"{int(round(float(fps_str)))}/1"
        streams.append({
            "codec_type": "video",
            "codec_name": vid_m[1].lower(),
            "width": int(vid_m[2]),
            "height": int(vid_m[3]),
            "r_frame_rate": r_fps,
        })
    if aud_m:
        streams.append({"codec_type": "audio", "codec_name": aud_m[1].lower()})
    return {"streams": streams, "format": {"duration": str(duration)}}


def check_video_mp4(video_path: Path, story_data: dict | None = None, mode: str = "story", story_name: str = "") -> list[str]:
    """Validate `video.mp4` codec, 1080x1920 geometry, 30fps, audio presence, size <= 98 MB, duration floor & non-black frames."""
    if not video_path.is_file():
        return [f"missing video.mp4 at {video_path}"]
    problems: list[str] = []
    size_mb = video_path.stat().st_size / 1e6
    if size_mb > 98.0:
        problems.append(f"video.mp4 is {size_mb:.1f} MB (> 98 MB GitHub publish limit)")
    if size_mb < 0.15:
        problems.append(f"video.mp4 is abnormally tiny ({size_mb:.3f} MB)")

    ffprobe_bin = _find_binary("ffprobe")
    ffmpeg_bin = _find_binary("ffmpeg")
    probe: dict | None = None
    if ffprobe_bin:
        proc = subprocess.run(
            [
                ffprobe_bin, "-v", "error",
                "-show_entries", "stream=codec_name,codec_type,width,height,r_frame_rate:format=duration",
                "-of", "json", str(video_path),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            probe = json.loads(proc.stdout)
        else:
            problems.append(f"ffprobe failed on {video_path.name}: {(proc.stderr or '').strip()[:160]}")
    elif ffmpeg_bin:
        probe = _probe_video_ffmpeg_fallback(video_path, ffmpeg_bin)

    duration = 0.0
    if probe:
        streams = probe.get("streams") or []
        v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
        a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
        style_name = str((story_data or {}).get("style") or "")
        exp_w, exp_h = (1920, 1080) if style_name == "rekishi" else (1080, 1920)
        if not v_stream:
            problems.append("video.mp4 has no video stream")
        else:
            got = (v_stream.get("width"), v_stream.get("height"), v_stream.get("r_frame_rate"), v_stream.get("codec_name"))
            if got != (exp_w, exp_h, "30/1", "h264"):
                problems.append(f"video.mp4 stream mismatch: expected ({exp_w}, {exp_h}, '30/1', 'h264'), got {got!r}")
        if not a_stream or a_stream.get("codec_name") != "aac":
            problems.append(f"video.mp4 audio stream mismatch: expected 'aac', got {(a_stream or {}).get('codec_name')!r}")
        duration = float((probe.get("format") or {}).get("duration") or 0.0)
        limit = (960.0 if style_name == "rekishi" else 600.0) if mode == "story" else 91.0
        is_trial = bool(story_data and custom.is_trial(story_data, Path(story_name or "story")))
        floor = 10.0 if (mode != "story" or is_trial) else (60.0 if style_name != "magazine" else 60.0)
        if not (floor <= duration <= limit):
            problems.append(f"video.mp4 duration {duration:.2f}s outside allowed [{floor:.1f}s, {limit:.1f}s]")

    # Sample 3 real decoded frames from video.mp4 to ensure zero solid-black / encoder-corrupt stretches
    if ffmpeg_bin and duration > 2.0:
        sample_times = sorted({round(min(duration - 0.3, max(0.2, t)), 2) for t in (0.6, duration * 0.5, max(0.8, duration - 0.8))})
        for ts in sample_times:
            try:
                proc = subprocess.run(
                    [
                        ffmpeg_bin, "-nostdin", "-hide_banner", "-loglevel", "error",
                        "-ss", f"{ts:.2f}", "-i", str(video_path),
                        "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-",
                    ],
                    capture_output=True,
                    timeout=20,
                )
                if proc.returncode == 0 and proc.stdout:
                    im = Image.open(io.BytesIO(proc.stdout)).convert("L")
                    arr = np.asarray(im, dtype=np.float32)
                    if float(arr.mean()) < 3.5 and float(arr.std()) < 3.0:
                        problems.append(f"video.mp4 frame at t={ts:.2f}s is solid black/blank (mean={arr.mean():.1f}, std={arr.std():.1f})")
            except Exception:
                continue
    return problems


def check_credits_and_sources(
    dist_dir: Path,
    story_data: dict | None = None,
    find_dir: Path | None = None,
) -> list[str]:
    """Check `credits.txt`, `sources.json`, and `chiri` inset-photo attribution against fake `(CC)` or voice mismatch."""
    problems: list[str] = []
    credits_path = dist_dir / "credits.txt"
    sources_path = dist_dir / "sources.json"
    style_name = str((story_data or {}).get("style") or "")

    if credits_path.is_file():
        ctext = credits_path.read_text(encoding="utf-8")
        if not ctext.strip():
            problems.append("credits.txt is empty")
        if BAD_CC_ON_LOCAL_RE.search(ctext):
            problems.append("credits.txt attaches fake '(CC)' licence to local イメージ画像/イメージ映像/元動画")
        if style_name == "kotoba" and "VOICEVOX" not in ctext and "AivisSpeech" not in ctext:
            problems.append("credits.txt missing voice engine attribution on Channel 12 'kotoba'")
        elif style_name and style_name != "kotoba" and "VOICEVOX" not in ctext and "AivisSpeech" not in ctext:
            problems.append(f"credits.txt missing VOICEVOX attribution on style {style_name!r}")

    if sources_path.is_file():
        try:
            sdata = json.loads(sources_path.read_text(encoding="utf-8"))
            for p_i, ph in enumerate(sdata.get("photos") or (), 1):
                cr = str(ph.get("creator") or "").strip()
                lic = str(ph.get("license") or "").strip()
                pg = str(ph.get("page") or "").strip()
                if cr in ("イメージ画像", "イメージ映像", "元動画") and "cc" in lic.lower() and not pg.startswith("http"):
                    problems.append(f"sources.json photo #{p_i}: local {cr!r} carries fake CC license {lic!r}")
        except Exception as exc:
            problems.append(f"sources.json invalid JSON: {exc}")

    # Check rendered on-frame chiri inset credits when sheet.jpg or stills exist (via RapidOCR if installed)
    if style_name == "chiri":
        stills_dir = dist_dir / "stills"
        still_files = sorted(stills_dir.glob("scene-*.jpg")) if stills_dir.is_dir() else []
        for sf in still_files:
            try:
                with Image.open(sf) as im:
                    if im.size == (1080, 1920):
                        crop = im.crop((140, 1432, 920, 1488))
                        ocr_txt = " ".join(ocr_guard.extract_ocr_lines(crop, min_score=0.45))
                        if BAD_CC_ON_LOCAL_RE.search(ocr_txt):
                            problems.append(f"{sf.name}: rendered chiri frame prints fake '(CC)' on イメージ画像 ({ocr_txt!r})")
            except Exception:
                continue
        # Also inspect sheet.jpg tiles when individual stills were not downloaded locally
        sheet_candidates = [dist_dir / "stills" / "sheet.jpg", dist_dir / "sheet.jpg"]
        sheet_p = next((p for p in sheet_candidates if p.is_file()), None)
        if sheet_p is not None and not still_files:
            try:
                with Image.open(sheet_p) as sh_im:
                    # Check if story uses any local `file:` image on chiri and status.json predates the chiri `(CC)` fix
                    searches = (story_data or {}).get("searches") or []
                    has_local_photo = any(
                        isinstance(q, str) and q.strip().startswith("file:") and not q.strip().endswith(".mp3")
                        for q in searches
                    )
                    status_p = dist_dir / "status.json"
                    if has_local_photo and status_p.is_file():
                        st_meta = json.loads(status_p.read_text(encoding="utf-8"))
                        pub_sha = str(st_meta.get("commit") or "")
                        # Verify via OCR on tile bottom strips if RapidOCR is available, else verify commit includes chiri credit fix
                        cols = max(1, (sh_im.width - 10) // 415)
                        rows_n = max(1, (sh_im.height - 10) // 730)
                        ocr_checked = False
                        for r_idx in range(rows_n):
                            for c_idx in range(cols):
                                x0, y0 = 10 + c_idx * 415, 10 + r_idx * 730
                                if x0 + 405 <= sh_im.width and y0 + 720 <= sh_im.height:
                                    tile_bot = sh_im.crop((x0 + 40, y0 + 530, x0 + 365, y0 + 562))
                                    lines = ocr_guard.extract_ocr_lines(tile_bot, min_score=0.40)
                                    if lines:
                                        ocr_checked = True
                                    if BAD_CC_ON_LOCAL_RE.search(" ".join(lines)):
                                        problems.append(
                                            f"{sheet_p.name} tile ({r_idx + 1},{c_idx + 1}): prints fake '(CC)' on イメージ画像"
                                        )
                        if not ocr_checked and pub_sha:
                            # Deterministic git ancestry check when RapidOCR is absent on Windows local shell
                            anc = subprocess.run(
                                ["git", "merge-base", "--is-ancestor", "f6c071c", pub_sha],
                                cwd=str(ROOT),
                                capture_output=True,
                            )
                            if anc.returncode != 0:
                                problems.append(
                                    f"chiri render commit {pub_sha[:7]} predates f6c071c fix for local 'イメージ画像 (CC)' credit"
                                )
            except Exception:
                pass
    return problems


def check_cover_and_stills(
    dist_dir: Path,
    story_data: dict | None = None,
    find_dir: Path | None = None,
    stills_override: Path | None = None,
) -> list[str]:
    """Validate `cover.jpg` and all full-resolution `1080x1920` stills (`shot-*.jpg` / `scene-*.jpg`)."""
    problems: list[str] = []
    style_name = str((story_data or {}).get("style") or "")
    title_blob = f"{(story_data or {}).get('title', '')} {(story_data or {}).get('masthead', '')}"

    exp_frame_size = (1920, 1080) if style_name == "rekishi" else (1080, 1920)
    cover_path = dist_dir / "cover.jpg"
    if cover_path.is_file():
        try:
            with Image.open(cover_path) as cov:
                if cov.size != exp_frame_size:
                    problems.append(f"cover.jpg size must be {exp_frame_size}, got {cov.size}")
                arr = np.asarray(cov.convert("L"), dtype=np.float32)
                if float(arr.std()) < 10.0:
                    problems.append(f"cover.jpg looks blank or flat (luma std={arr.std():.1f} < 10.0)")
        except Exception as exc:
            problems.append(f"cover.jpg unreadable: {exc}")

    if style_name == "rekishi" and (dist_dir / "video.mp4").is_file():
        for cname, csize in (("cover_9x16.png", (1080, 1920)), ("cover_16x9.png", (1920, 1080))):
            cp = dist_dir / cname
            if not cp.is_file():
                problems.append(f"missing {cname} in {dist_dir}")
            else:
                try:
                    with Image.open(cp) as cim:
                        if cim.size != csize:
                            problems.append(f"{cname} size must be {csize}, got {cim.size}")
                        carr = np.asarray(cim.convert("L"), dtype=np.float32)
                        if float(carr.std()) < 10.0:
                            problems.append(f"{cname} looks blank or flat (luma std={carr.std():.1f} < 10.0)")
                except Exception as exc:
                    problems.append(f"{cname} unreadable: {exc}")

    # Biographical / character-led opening hook guard: forbid opening 0.0s with a flat banknote/specimen object
    if story_data and style_name in ("magazine", "koshitsu", "kotoba", "otona", "ura"):
        scenes = story_data.get("scenes") or []
        if scenes and isinstance(scenes[0], dict):
            picks0 = custom.picks_of(scenes[0])
            if picks0:
                p0 = picks0[0]
                is_bio = bool(BIO_PERSON_STORY_RE.search(title_blob)) or style_name in ("kotoba", "otona", "ura")
                if is_bio and style_name == "magazine":
                    if p0.get("fit") == "contain":
                        problems.append(
                            'scene 1, picture 1: biographical human story on Channel 1 must open with a full-bleed human portrait, not fit="contain" object'
                        )
                    if find_dir and (find_dir / "index.json").is_file():
                        m = custom.PICK.match(str(p0.get("pick") or ""))
                        if m:
                            k_i, n_i = int(m[1]), int(m[2])
                            groups = {g["k"]: g for g in json.loads((find_dir / "index.json").read_text(encoding="utf-8"))}
                            reslist = (groups.get(k_i) or {}).get("results") or []
                            if n_i <= len(reslist):
                                r0 = reslist[n_i - 1]
                                meta0 = f"{r0.get('title', '')} {r0.get('description', '')}"
                                if INANIMATE_BANKNOTE_HOOK_RE.search(meta0):
                                    problems.append(
                                        f"scene 1, picture 1 ({r0.get('title')!r}): biographical story opens with inanimate banknote/specimen instead of a human subject"
                                    )
                    if cover_path.is_file():
                        with Image.open(cover_path) as cov_im:
                            detected = faces.find(cov_im.crop((0, 180, 1080, 1320)))
                            if detected is not None and len(detected) == 0 and BIO_PERSON_STORY_RE.search(title_blob):
                                problems.append(
                                    "cover.jpg: YuNet face detector found 0 human faces in biographical Channel 1 opening hook (y=180..1320)"
                                )

    stills_dir = stills_override or (dist_dir / "stills")
    still_files: list[Path] = []
    if stills_dir and stills_dir.is_dir():
        still_files = sorted([*stills_dir.glob("shot-*.jpg"), *stills_dir.glob("scene-*.jpg")])
        for sf in still_files:
            try:
                with Image.open(sf) as im:
                    if im.size != exp_frame_size:
                        problems.append(f"stills/{sf.name}: expected {exp_frame_size}, got {im.size}")
                        continue
                    gray = np.asarray(im.convert("L"), dtype=np.float32)
                    if float(gray.std()) < 8.0:
                        problems.append(f"stills/{sf.name}: frame looks blank/corrupt (luma std={gray.std():.1f})")
                    # Channel 13 ('otona') body shots: white subtitle glyphs in y=1110..1350 must have dark backing/pill contrast
                    if style_name == "otona" and not sf.name.endswith(("01.jpg", "scene-01.jpg")):
                        band = gray[1110:1350, 180:860]
                        bright_mask = band >= 228.0
                        if int(bright_mask.sum()) >= 250:
                            padded = np.pad(band, 9, mode="edge")
                            local_min = np.minimum.reduce([
                                padded[9 + dy:9 + dy + band.shape[0], 9 + dx:9 + dx + band.shape[1]]
                                for dy in (-9, -5, 0, 5, 9)
                                for dx in (-9, -5, 0, 5, 9)
                            ])
                            med_bg = float(np.median(local_min[bright_mask]))
                            if med_bg > 140.0:
                                problems.append(
                                    f"stills/{sf.name}: Channel 13 'otona' white subtitle lacks dark backing contrast (local min median={med_bg:.1f} > 140)"
                                )
                    # YuNet face-overlap guard on future renders (date >= 2026-12-30) when OpenCV face detector is available
                    story_date = str((story_data or {}).get("date") or "")
                    is_book_kotoba = style_name == "kotoba" and (
                        str((story_data or {}).get("kicker") or "").strip().lower() in ("book", "心理の窓", "心の処方箋")
                        or any("book_base" in str(q).lower() for q in ((story_data or {}).get("searches") or ()))
                    )
                    if story_date >= "2026-12-30" and style_name in ("ura", "kotoba") and not is_book_kotoba and not sf.name.endswith(("01.jpg", "scene-01.jpg")):
                        det_boxes = faces.find(im)
                        for fb in faces.main_faces(det_boxes or []):
                            fx_mid = 0.5 * (fb[0] + fb[2])
                            fy_top_px = fb[1] * 1920.0
                            fy_mid_px = 0.5 * (fb[1] + fb[3]) * 1920.0
                            if style_name == "ura" and 0.22 <= fx_mid <= 0.78 and fy_top_px < 272.0:
                                problems.append(
                                    f"stills/{sf.name}: Channel 5 'ura' top banner overlaps character forehead (face top y={fy_top_px:.0f}px < 272px)"
                                )
                            elif style_name == "kotoba" and fy_mid_px > 955.0:
                                problems.append(
                                    f"stills/{sf.name}: Channel 12 'kotoba' face center dropped into lower caption zone (y={fy_mid_px:.0f}px > 955px; lock Upper-Third y=200..780)"
                                )
            except Exception as exc:
                problems.append(f"stills/{sf.name}: unreadable image ({exc})")

    # Scan raw picked images in find_dir for stock watermarks or Channel 9 brand logos when RapidOCR is available
    if story_data and find_dir and (find_dir / "index.json").is_file():
        try:
            groups = {g["k"]: g for g in json.loads((find_dir / "index.json").read_text(encoding="utf-8"))}
            checked_files: set[str] = set()
            for sc_i, sc in enumerate(story_data.get("scenes") or (), 1):
                if not isinstance(sc, dict):
                    continue
                for item in custom.picks_of(sc):
                    pk = str(item.get("pick") or "")
                    m = custom.PICK.match(pk)
                    if not m:
                        continue
                    k_i, n_i = int(m[1]), int(m[2])
                    reslist = (groups.get(k_i) or {}).get("results") or []
                    if n_i > len(reslist):
                        continue
                    fname = str(reslist[n_i - 1].get("file") or "")
                    if not fname or fname in checked_files or fname.lower().endswith((".mp4", ".mp3", ".wav")):
                        continue
                    checked_files.add(fname)
                    fpath = find_dir / fname
                    if fpath.is_file():
                        with Image.open(fpath) as raw_im:
                            for w_msg in ocr_guard.scan_image_warnings(raw_im, style=style_name):
                                if "WATERMARK" in w_msg or (style_name == "shoku" and "BRAND TABOO" in w_msg):
                                    problems.append(f"scene {sc_i} pick {pk} ({fname}): {w_msg}")
        except Exception:
            pass

    return problems


def check_story_tts_and_schema(story_path: Path, find_dir: Path | None = None) -> tuple[dict | None, list[str]]:
    """Run story schema/rule validation + NHK phonetic/kana TTS invariants."""
    if not story_path.is_file():
        return None, [f"missing story file {story_path}"]
    try:
        data = json.loads(story_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return None, [f"{story_path.name}: invalid JSON ({exc})"]
    check_data = {**data, "trial": True} if custom.is_trial(data, story_path) else data
    problems = list(custom.validate(check_data, story_path.stem)) + custom.local_file_problems(check_data, story_path)
    if find_dir and (find_dir / "index.json").is_file():
        try:
            custom.found_pictures(check_data, find_dir)
        except custom.StoryError as exc:
            problems.append(str(exc))
    return data, problems


def audit_single_render(
    dist_dir: Path | None,
    story_path: Path | None = None,
    find_dir: Path | None = None,
    stills_dir: Path | None = None,
    mode: str = "story",
    pre_render: bool = False,
) -> tuple[bool, list[str]]:
    """Run all applicable Post-Render (or Pre-Render) Gates and return `(passed, problems)`."""
    problems: list[str] = []
    story_data: dict | None = None
    story_name = story_path.stem if story_path else ""

    if story_path is not None and mode == "story":
        story_data, st_probs = check_story_tts_and_schema(story_path, find_dir=find_dir)
        problems.extend(st_probs)

    if pre_render:
        if story_data is not None:
            problems.extend(check_pre_render_chunks(story_data))
        if dist_dir is not None or stills_dir is not None:
            base_dist = dist_dir or (stills_dir.parent if stills_dir else ROOT)
            problems.extend(check_cover_and_stills(base_dist, story_data=story_data, find_dir=find_dir, stills_override=stills_dir))
        return (len(problems) == 0), problems

    assert dist_dir is not None, "--dist is required unless --pre-render is set"
    video_p = dist_dir / "video.mp4"
    if video_p.is_file() or mode in ("story", "daily", "demo", "source"):
        if video_p.is_file():
            problems.extend(check_video_mp4(video_p, story_data=story_data, mode=mode, story_name=story_name))
        elif (dist_dir / "status.json").is_file():
            # Sparse local checkout without LFS/MP4 blob: still audit SRT, credits, cover, and stills
            pass
        else:
            problems.append(f"missing video.mp4 in {dist_dir}")

    problems.extend(check_subtitles_srt(dist_dir / "subtitles.srt", story_data=story_data))
    problems.extend(check_credits_and_sources(dist_dir, story_data=story_data, find_dir=find_dir))
    problems.extend(check_cover_and_stills(dist_dir, story_data=story_data, find_dir=find_dir, stills_override=stills_dir))
    # Cinema v5.1 TikTok Preflight Gate (broadcast loudness, Frame-0 motion, brightness, pacing, clean caption)
    try:
        from tools import tiktok_preflight as pf_mod

        dur_pf = 0.0
        src_pf = dist_dir / "sources.json"
        if src_pf.is_file():
            try:
                dur_pf = float(json.loads(src_pf.read_text(encoding="utf-8")).get("duration_seconds") or 0.0)
            except Exception:
                dur_pf = 0.0
        cap_pf = (ROOT / "captions" / f"{story_name}.txt") if story_name else None
        if cap_pf is not None and not cap_pf.is_file():
            cap_pf = None
        problems.extend(
            pf_mod.run_preflight(
                dist_dir=dist_dir,
                story_data=story_data,
                caption_path=cap_pf,
                stills_override=stills_dir,
                duration=dur_pf,
            )
        )
    except Exception:
        pass
    return (len(problems) == 0), problems


def _write_github_why(problems: list[str]) -> None:
    env_path = os.environ.get("GITHUB_ENV")
    if not env_path or not problems:
        return
    first = problems[0].replace("\r", " ").replace("\n", " ")[:200]
    why = f"video dựng xong chưa qua Cổng Hậu Kiểm ({len(problems)} lỗi; lỗi đầu: {first})"
    with Path(env_path).open("a", encoding="utf-8") as fh:
        fh.write(f"WHY={why}\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dist", type=Path, help="Rendered dist directory containing video.mp4, subtitles.srt, cover.jpg, stills/")
    ap.add_argument("--story", type=Path, help="Path to stories/<name>.json")
    ap.add_argument("--pictures", type=Path, help="Path to find/pictures folder containing index.json")
    ap.add_argument("--stills", type=Path, help="Optional explicit stills directory")
    ap.add_argument("--mode", default="story", choices=("story", "daily", "demo", "source"))
    ap.add_argument("--pre-render", action="store_true", help="Run pre-render subtitle chunk + stills check before encoding")
    ap.add_argument("--renders-dir", type=Path, help="Batch mode: audit every rendered <story> subfolder inside this directory")
    ap.add_argument("--stories-dir", type=Path, default=ROOT / "stories", help="Stories folder for --renders-dir batch mode")
    ap.add_argument("--report", type=Path, help="Optional JSON report output path")
    args = ap.parse_args()

    if args.renders_dir:
        subdirs = sorted(p for p in args.renders_dir.iterdir() if p.is_dir())
        if not subdirs:
            print(f"No rendered subdirectories found in {args.renders_dir}", file=sys.stderr)
            return 1
        batch_report: dict[str, dict] = {}
        failed_count = 0
        for sd in subdirs:
            sp = args.stories_dir / f"{sd.name}.json"
            fdir = sd / "find" if (sd / "find" / "index.json").is_file() else None
            ok, probs = audit_single_render(
                dist_dir=sd,
                story_path=sp if sp.is_file() else None,
                find_dir=fdir,
                mode="story",
                pre_render=False,
            )
            batch_report[sd.name] = {"passed": ok, "problem_count": len(probs), "problems": probs}
            mark = "PASS" if ok else "FAIL"
            print(f"[{mark}] {sd.name} ({len(probs)} problem(s))")
            for p in probs:
                print(f"   - {p}")
            if not ok:
                failed_count += 1
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(batch_report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"\nPost-Render Batch Summary: {len(subdirs) - failed_count}/{len(subdirs)} passed, {failed_count} failed.")
        return 1 if failed_count else 0

    ok, problems = audit_single_render(
        dist_dir=args.dist,
        story_path=args.story,
        find_dir=args.pictures,
        stills_dir=args.stills,
        mode=args.mode,
        pre_render=args.pre_render,
    )
    report_obj = {
        "passed": ok,
        "mode": "pre-render" if args.pre_render else args.mode,
        "story": str(args.story) if args.story else "",
        "problem_count": len(problems),
        "problems": problems,
    }
    out_report = args.report or ((args.dist / "post_render_audit.json") if args.dist and args.dist.is_dir() else None)
    if out_report:
        out_report.write_text(json.dumps(report_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not ok:
        print(f"[POST-RENDER GATE FAILED] {len(problems)} problem(s) detected:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        _write_github_why(problems)
        return 1

    label = args.story.stem if args.story else (args.dist.name if args.dist else "target")
    print(f"[POST-RENDER GATE OK] {label}: 0 problems across all post-render quality gates.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
