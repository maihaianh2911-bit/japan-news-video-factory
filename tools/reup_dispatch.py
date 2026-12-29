#!/usr/bin/env python3
"""Local Windows Helper CLI for Cloud Reup Localization Pipeline (100% Python 3.12 Stdlib Only).

Zero heavy local dependencies — uses `gh` CLI + GitHub Release `reup-staging` + `.github/workflows/reup-video.yml`.

Usage:
  1. Transcribe + inspect frames (`~40-60s`):
     python tools/reup_dispatch.py transcribe \
       --input "C:\\Users\\Administrator\\Downloads\\reup_inbox\\1_phim_my\\clip.mp4" \
       --job-id 2026-12-30-reup1-good-doctor-01 \
       [--start 0 --end 180 --lang en]

  2. Render localized `1080x1920` Japanese MP4 + 3x3 QC sheet (`~60-120s`):
     python tools/reup_dispatch.py render \
       --spec spec.json \
       --job-id 2026-12-30-reup1-good-doctor-01 \
       --out "C:\\Users\\Administrator\\Downloads\\reup_done\\reup1_good_doctor_jp.mp4"

  3. Optional staging cleanup:
     python tools/reup_dispatch.py cleanup --job-id 2026-12-30-reup1-good-doctor-01
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

DEFAULT_REPO = "maihaianh2911-bit/japan-news-video-factory"
STAGING_TAG = "reup-staging"
WORKFLOW_FILE = "reup-video.yml"
JOB_ID_RE = re.compile(r"^[A-Za-z0-9._-]+$")
REPO_ROOT = Path(__file__).resolve().parent.parent


def validate_job_id(job_id: str) -> str:
    jid = (job_id or "").strip()
    if not jid or not JOB_ID_RE.match(jid):
        raise ValueError(f"Invalid --job-id {job_id!r}: use only ASCII letters, digits, '.', '_', '-'")
    return jid


def validate_spec_stdlib(spec: dict) -> None:
    """Fast local stdlib-only schema check before dispatching to GitHub Actions."""
    if not isinstance(spec, dict):
        raise ValueError("Spec JSON must be an object")
    mode = str(spec.get("audio_mode") or "sub_vocal").strip().lower()
    if mode not in ("sub_vocal", "narration"):
        raise ValueError(f"Invalid audio_mode {mode!r}: expected 'sub_vocal' or 'narration'")
    layout = str(spec.get("layout") or "auto").strip().lower()
    if layout not in ("auto", "cinema_box", "face_crop_4x3", "vertical_cover"):
        raise ValueError(f"Invalid layout {layout!r}")
    spd = float(spec.get("speed_factor", 1.04))
    if not (0.75 <= spd <= 1.50):
        raise ValueError(f"speed_factor {spd} out of range [0.75, 1.50]")
    cb = float(spec.get("crop_bottom_pct", 0.0))
    ct = float(spec.get("crop_top_pct", 0.0))
    if not (0.0 <= cb <= 0.40) or not (0.0 <= ct <= 0.35):
        raise ValueError(f"Invalid crop percentages top={ct}, bottom={cb}")
    mb = spec.get("mask_band")
    if mb is not None:
        if not isinstance(mb, (list, tuple)) or len(mb) != 2 or not (0.0 <= float(mb[0]) < float(mb[1]) <= 1.0):
            raise ValueError(f"Invalid mask_band {mb!r}: expected [y1_pct, y2_pct] in 0..1")
    subs = spec.get("subtitles") or []
    beats = spec.get("beats") or []
    narr = spec.get("narration_segments") or spec.get("narration") or []
    if mode == "sub_vocal" and not subs:
        raise ValueError("sub_vocal spec requires non-empty 'subtitles'")
    if mode == "narration" and not (beats or narr or subs):
        raise ValueError("narration spec requires 'beats', 'narration_segments', 'narration', or 'subtitles'")
    for idx, s in enumerate(subs):
        if not isinstance(s, dict) or not str(s.get("text") or "").strip():
            raise ValueError(f"subtitles[{idx}] missing 'text'")
        if float(s.get("end", 0)) <= float(s.get("start", 0)):
            raise ValueError(f"subtitles[{idx}] has end <= start")
    clips = spec.get("clips")
    if clips is not None:
        if not isinstance(clips, list) or len(clips) < 3:
            raise ValueError("'clips' must be a list of >= 3 non-linear micro-clips")
        max_c = float(spec.get("max_clip_sec", 3.8))
        non_mono = 0
        backwards = 0
        parsed: list[tuple[float, float]] = []
        for i, c in enumerate(clips):
            s0 = float(c["src_start"] if "src_start" in c else c.get("start", -1))
            s1 = float(c["src_end"] if "src_end" in c else c.get("end", -1))
            if s0 < 0 or s1 <= s0 + 0.35 or (s1 - s0) > max_c + 1e-4:
                raise ValueError(f"clips[{i}] ({s0}..{s1}) must have duration in [0.35s, {max_c}s]")
            parsed.append((s0, s1))
        for (p0, p1), (n0, _) in zip(parsed, parsed[1:]):
            if n0 < p0:
                non_mono += 1
                backwards += 1
            elif (n0 - p1) > 12.0:
                non_mono += 1
        if non_mono / max(1, len(parsed) - 1) < 0.40 - 1e-6 or (len(parsed) >= 4 and backwards == 0):
            raise ValueError("'clips' must be genuinely non-monotonic (>=40% backward jumps or >12s skips, >=1 backward jump)")


def _run_gh(args: list[str], repo: str, check: bool = True, retries: int = 1) -> subprocess.CompletedProcess:
    cmd = ["gh", *args, "-R", repo]
    last_res = None
    for attempt in range(1, retries + 1):
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        last_res = res
        if res.returncode == 0:
            return res
        if attempt < retries:
            time.sleep(2 * attempt)
    assert last_res is not None
    if check and last_res.returncode != 0:
        raise RuntimeError(f"Command failed ({' '.join(cmd)}):\n{last_res.stderr or last_res.stdout}")
    return last_res


def ensure_staging_release(repo: str) -> None:
    res = _run_gh(["release", "view", STAGING_TAG], repo=repo, check=False)
    if res.returncode == 0:
        return
    print(f"[staging] Creating GitHub prerelease '{STAGING_TAG}' on {repo}...", flush=True)
    subprocess.run(
        [
            "gh", "release", "create", STAGING_TAG,
            "-R", repo,
            "--prerelease",
            "--title", "Reup Cloud Staging",
            "--notes", "Temporary staging assets for Cloud Reup Localization Pipeline.",
        ],
        check=True,
    )


def list_staging_asset_sizes(repo: str) -> dict[str, int]:
    res = _run_gh(["release", "view", STAGING_TAG, "--json", "assets"], repo=repo, check=False)
    if res.returncode != 0:
        return {}
    data = json.loads(res.stdout or "{}")
    return {str(a.get("name", "")): int(a.get("size") or 0) for a in (data.get("assets") or [])}


def list_staging_assets(repo: str) -> set[str]:
    return set(list_staging_asset_sizes(repo).keys())


def delete_staging_assets(repo: str, names: list[str]) -> None:
    existing = list_staging_assets(repo)
    for name in names:
        if name in existing:
            _run_gh(["release", "delete-asset", STAGING_TAG, name, "-y"], repo=repo, check=False)


def upload_named_asset(repo: str, src_file: Path, asset_name: str) -> None:
    """Stage `src_file` under exact `asset_name` (instant NTFS hardlink when on same drive) and upload."""
    if not src_file.is_file():
        raise FileNotFoundError(f"Input file not found: {src_file}")
    with tempfile.TemporaryDirectory(prefix="reup_up_") as tmp:
        staged = Path(tmp) / asset_name
        if src_file.name == asset_name:
            upload_target = src_file
        else:
            try:
                os.link(src_file, staged)
            except OSError:
                shutil.copy2(src_file, staged)
            upload_target = staged

        mb = upload_target.stat().st_size / (1024 * 1024)
        print(f"[staging] Uploading {asset_name} ({mb:.2f} MB) -> {STAGING_TAG}...", flush=True)
        _run_gh(["release", "upload", STAGING_TAG, str(upload_target), "--clobber"], repo=repo, retries=3)


def trigger_and_wait_workflow(
    repo: str,
    job_id: str,
    mode: str,
    extra_fields: dict[str, str] | None = None,
    poll_interval_sec: float = 5.0,
    timeout_sec: int = 1200,
) -> int:
    """Trigger `reup-video.yml`, locate the exact run via `displayTitle` + `createdAt`, and wait for success."""
    dispatch_utc = datetime.now(timezone.utc)
    wf_args = [
        "workflow", "run", WORKFLOW_FILE,
        "--ref", "main",
        "-f", f"job_id={job_id}",
        "-f", f"mode={mode}",
    ]
    for k, v in (extra_fields or {}).items():
        if v is not None and str(v) != "":
            wf_args.extend(["-f", f"{k}={v}"])

    print(f"[workflow] Dispatching {WORKFLOW_FILE} (mode={mode}, job_id={job_id})...", flush=True)
    _run_gh(wf_args, repo=repo, retries=2)

    expected_token = f"{mode} · {job_id}"
    cutoff = dispatch_utc - timedelta(seconds=20)
    run_id: int | None = None
    t0 = time.monotonic()

    # 1. Discover newly spawned run ID
    while run_id is None:
        if time.monotonic() - t0 > 120:
            raise TimeoutError(f"Timed out waiting for GitHub Actions run to appear for {job_id} ({mode})")
        time.sleep(3.0)
        res = _run_gh(
            [
                "run", "list",
                "--workflow", WORKFLOW_FILE,
                "--event", "workflow_dispatch",
                "--limit", "12",
                "--json", "databaseId,status,conclusion,createdAt,displayTitle,url",
            ],
            repo=repo,
            check=False,
        )
        if res.returncode != 0:
            continue
        runs = json.loads(res.stdout or "[]")
        for r in runs:
            title = str(r.get("displayTitle") or "")
            created_str = str(r.get("createdAt") or "")
            try:
                created_dt = datetime.fromisoformat(created_str.replace("Z", "+00:00"))
            except ValueError:
                created_dt = dispatch_utc
            if created_dt < cutoff:
                continue
            if job_id in title and mode in title:
                run_id = int(r["databaseId"])
                print(f"[workflow] Run #{run_id} started: {r.get('url', '')}", flush=True)
                break
        # Fallback if GitHub hasn't rendered run-name yet and only 1 fresh run exists
        if run_id is None and (time.monotonic() - t0) > 18:
            fresh = []
            for r in runs:
                try:
                    cdt = datetime.fromisoformat(str(r.get("createdAt") or "").replace("Z", "+00:00"))
                except ValueError:
                    continue
                if cdt >= dispatch_utc - timedelta(seconds=5):
                    fresh.append(r)
            if len(fresh) == 1 and expected_token not in str(fresh[0].get("displayTitle", "")):
                run_id = int(fresh[0]["databaseId"])
                print(f"[workflow] Run #{run_id} matched by dispatch timestamp: {fresh[0].get('url', '')}", flush=True)

    # 2. Poll run status until completed
    last_step = ""
    while True:
        elapsed = int(time.monotonic() - t0)
        if elapsed > timeout_sec:
            raise TimeoutError(f"Workflow run #{run_id} exceeded timeout ({timeout_sec}s)")
        res = _run_gh(
            ["run", "view", str(run_id), "--json", "status,conclusion,jobs,url"],
            repo=repo,
            check=False,
        )
        if res.returncode == 0:
            info = json.loads(res.stdout or "{}")
            status = str(info.get("status") or "")
            conclusion = str(info.get("conclusion") or "")
            cur_step = ""
            for job in info.get("jobs") or []:
                for st in job.get("steps") or []:
                    if st.get("status") == "in_progress":
                        cur_step = str(st.get("name") or "")
                        break
            if cur_step and cur_step != last_step:
                print(f"[workflow] [{elapsed:3d}s] Step: {cur_step}", flush=True)
                last_step = cur_step
            if status == "completed":
                if conclusion == "success":
                    print(f"[workflow] Run #{run_id} SUCCEEDED in {elapsed}s!", flush=True)
                    return run_id
                log_res = _run_gh(["run", "view", str(run_id), "--log-failed"], repo=repo, check=False)
                tail = (log_res.stdout or log_res.stderr or "")[-4000:]
                raise RuntimeError(
                    f"Workflow run #{run_id} failed (conclusion={conclusion}): {info.get('url', '')}\n{tail}"
                )
        time.sleep(poll_interval_sec)


def download_staging_assets(repo: str, patterns: list[str], dest_dir: Path) -> None:
    dest_dir.mkdir(parents=True, exist_ok=True)
    args = ["release", "download", STAGING_TAG, "-D", str(dest_dir), "--clobber"]
    for p in patterns:
        args.extend(["-p", p])
    _run_gh(args, repo=repo, retries=3)


def cmd_transcribe(args: argparse.Namespace) -> int:
    job_id = validate_job_id(args.job_id)
    src = Path(args.input).resolve()
    if not src.is_file():
        raise FileNotFoundError(f"--input video does not exist: {src}")

    out_dir = Path(args.out_dir).resolve() if args.out_dir else (REPO_ROOT / "work" / "reup" / job_id)
    ensure_staging_release(args.repo)
    delete_staging_assets(args.repo, [f"{job_id}_transcript.json", f"{job_id}_frames.jpg", f"{job_id}_timeline.jpg"])
    raw_asset = f"{job_id}_raw.mp4"
    existing_sizes = list_staging_asset_sizes(args.repo)
    if existing_sizes.get(raw_asset) == src.stat().st_size:
        print(f"[staging] {raw_asset} ({src.stat().st_size / (1024 * 1024):.2f} MB) already staged; skipping re-upload.", flush=True)
    else:
        upload_named_asset(args.repo, src, raw_asset)

    extra = {}
    if args.start is not None:
        extra["start_sec"] = str(args.start)
    if args.end is not None:
        extra["end_sec"] = str(args.end)
    if args.lang:
        extra["language"] = str(args.lang)

    trigger_and_wait_workflow(args.repo, job_id=job_id, mode="transcribe", extra_fields=extra)
    dl_pats = [f"{job_id}_transcript.json", f"{job_id}_frames.jpg"]
    if f"{job_id}_timeline.jpg" in list_staging_assets(args.repo):
        dl_pats.append(f"{job_id}_timeline.jpg")
    download_staging_assets(args.repo, dl_pats, out_dir)

    tr_path = out_dir / f"{job_id}_transcript.json"
    fr_path = out_dir / f"{job_id}_frames.jpg"
    tl_path = out_dir / f"{job_id}_timeline.jpg"
    print(f"[done] Transcript: {tr_path}", flush=True)
    print(f"[done] Ruler sheet: {fr_path}", flush=True)
    if tl_path.is_file():
        print(f"[done] Timeline 4x4: {tl_path}", flush=True)
    return 0


def resolve_render_outputs(out_arg: str, job_id: str) -> tuple[Path, Path]:
    """Support `--out` as either an `.mp4` file path OR an output directory path."""
    raw = str(out_arg).strip()
    p = Path(raw)
    if raw.endswith(("/", "\\")) or p.suffix.lower() != ".mp4":
        out_dir = p.resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        return out_dir / f"{job_id}_jp.mp4", out_dir / f"{job_id}_sheet.jpg"
    out_mp4 = p.resolve()
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_sheet = out_mp4.with_name(f"{out_mp4.stem}_sheet.jpg")
    return out_mp4, out_sheet


def cmd_render(args: argparse.Namespace) -> int:
    job_id = validate_job_id(args.job_id)
    spec_path = Path(args.spec).resolve()
    if not spec_path.is_file():
        raise FileNotFoundError(f"--spec file not found: {spec_path}")

    spec_obj = json.loads(spec_path.read_text(encoding="utf-8"))
    spec_obj["job_id"] = job_id
    validate_spec_stdlib(spec_obj)

    ensure_staging_release(args.repo)
    existing_assets = list_staging_assets(args.repo)
    if args.input:
        upload_named_asset(args.repo, Path(args.input).resolve(), f"{job_id}_raw.mp4")
    elif f"{job_id}_raw.mp4" not in existing_assets:
        raise FileNotFoundError(
            f"{job_id}_raw.mp4 is not on '{STAGING_TAG}' release yet; run 'transcribe' first or pass --input"
        )

    delete_staging_assets(args.repo, [f"{job_id}_jp.mp4", f"{job_id}_sheet.jpg", f"{job_id}_beats_qc.jpg", f"{job_id}_meta.json"])

    with tempfile.TemporaryDirectory(prefix="reup_sp_") as tmp:
        staged_spec = Path(tmp) / f"{job_id}_spec.json"
        staged_spec.write_text(json.dumps(spec_obj, ensure_ascii=False, indent=2), encoding="utf-8")
        upload_named_asset(args.repo, staged_spec, f"{job_id}_spec.json")

    trigger_and_wait_workflow(args.repo, job_id=job_id, mode="render")

    out_mp4, out_sheet = resolve_render_outputs(args.out, job_id)
    out_beats_qc = out_mp4.with_name(f"{out_mp4.stem}_beats_qc.jpg")
    with tempfile.TemporaryDirectory(prefix="reup_dl_") as dl_tmp:
        dl_dir = Path(dl_tmp)
        pats = [f"{job_id}_jp.mp4", f"{job_id}_sheet.jpg"]
        if f"{job_id}_beats_qc.jpg" in list_staging_assets(args.repo):
            pats.append(f"{job_id}_beats_qc.jpg")
        download_staging_assets(args.repo, pats, dl_dir)
        shutil.move(str(dl_dir / f"{job_id}_jp.mp4"), str(out_mp4))
        shutil.move(str(dl_dir / f"{job_id}_sheet.jpg"), str(out_sheet))
        if (dl_dir / f"{job_id}_beats_qc.jpg").is_file():
            shutil.move(str(dl_dir / f"{job_id}_beats_qc.jpg"), str(out_beats_qc))

    print(f"[done] Rendered MP4 : {out_mp4} ({out_mp4.stat().st_size / (1024 * 1024):.2f} MB)", flush=True)
    print(f"[done] QC Sheet 3x3 : {out_sheet}", flush=True)
    if out_beats_qc.is_file():
        print(f"[done] Beats Sync QC: {out_beats_qc}", flush=True)
    return 0


def cmd_cleanup(args: argparse.Namespace) -> int:
    job_id = validate_job_id(args.job_id)
    delete_staging_assets(
        args.repo,
        [
            f"{job_id}_raw.mp4",
            f"{job_id}_spec.json",
            f"{job_id}_transcript.json",
            f"{job_id}_frames.jpg",
            f"{job_id}_jp.mp4",
            f"{job_id}_sheet.jpg",
            f"{job_id}_meta.json",
        ],
    )
    print(f"[cleanup] Removed staging assets for {job_id} from '{STAGING_TAG}'.", flush=True)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Local Windows Dispatch CLI for Cloud Reup Localization Pipeline")
    p.add_argument("--repo", default=DEFAULT_REPO, help=f"GitHub owner/repo (default: {DEFAULT_REPO})")
    sub = p.add_subparsers(dest="cmd", required=True)

    tr = sub.add_parser("transcribe", help="Upload raw clip, run faster-whisper + hardsub ruler sheet on CI")
    tr.add_argument("--input", required=True, help="Path to local raw MP4 file")
    tr.add_argument("--job-id", required=True, help="Unique ASCII job slug")
    tr.add_argument("--start", type=float, default=None, help="Optional trim start in seconds")
    tr.add_argument("--end", type=float, default=None, help="Optional trim end in seconds")
    tr.add_argument("--lang", default="", help="Optional language hint (en, ko, zh, auto)")
    tr.add_argument("--out-dir", default="", help="Local directory to save transcript.json + frames.jpg")

    rn = sub.add_parser("render", help="Upload spec.json, render 1080x1920 Japanese MP4 on CI, download to --out")
    rn.add_argument("--spec", required=True, help="Path to local <job_id>_spec.json")
    rn.add_argument("--job-id", required=True, help="Unique ASCII job slug")
    rn.add_argument("--out", required=True, help="Destination directory or .mp4 file path")
    rn.add_argument("--input", default="", help="Optional raw MP4 path if not already uploaded during transcribe")

    cl = sub.add_parser("cleanup", help="Delete temporary staging assets for --job-id from reup-staging release")
    cl.add_argument("--job-id", required=True, help="Unique ASCII job slug")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cmd == "transcribe":
        return cmd_transcribe(args)
    if args.cmd == "render":
        return cmd_render(args)
    if args.cmd == "cleanup":
        return cmd_cleanup(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
