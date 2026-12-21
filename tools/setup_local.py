"""One-Command Full Machine Restore & GPU Environment Bootstrap (`tools/setup_local.py`).

Restores 100% of the Cinema Visual Engine v3.0 local production stack onto ANY new Windows PC from this
repository's own GitHub Release (`cinema-v3-assets`), completely independent of Windows username or external links:
  1. Python libraries (`pillow`, `lxml`, `numpy`, `opencv-python-headless`, `rapidocr`, `skia-python`) + automatic
     NVIDIA GPU detection (`onnxruntime-gpu[cuda,cudnn]` when `nvidia-smi` is present, else `onnxruntime`).
  2. All 6 Group 1 AI ONNX models (`rmbg14.onnx`, `lama_fp32.onnx`, `codeformer.onnx`, `rife49.onnx`,
     `rife425lite.onnx`, `depth_anything_v2_vits.onnx`).
  3. Group 2 `AivisSpeech-Engine 1.3.1` GPU (`Windows-x64`) + pre-baked `%APPDATA%\\AivisSpeech-Engine` voice models
     (`まお` / `コハク` / `Anneli` ready at first boot with zero background download).
  4. `VOICEVOX 0.26.1` GPU (`青山龍星` & cast) + `FFmpeg 8.0` (`h264_nvenc` ready).
  5. All 4 broadcast Japanese fonts (`ShipporiMinchoB1-ExtraBold`, `MPLUS1p-Black`, `MPLUSRounded1c-ExtraBold`, `NotoSerifJP`).

Usage:
  python tools/setup_local.py              # Full 1-command setup (skips components already present)
  python tools/setup_local.py --check      # Fast non-destructive health report of all tools, models & GPU providers
  python tools/setup_local.py --force      # Re-download and overwrite all bundles from GitHub Releases
  python tools/setup_local.py --only <slot>  # Restore a specific slot (e.g. tools_ffmpeg, cache_news_models)
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

GITHUB_REPO = "maihaianh2911-bit/japan-news-video-factory"
RELEASE_TAG = "cinema-v3-assets"
MANIFEST_NAME = "cinema-v3-manifest.json"
RELEASE_BASE_URL = f"https://github.com/{GITHUB_REPO}/releases/download/{RELEASE_TAG}"

FONTS = {
    "ShipporiMinchoB1-ExtraBold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/shipporiminchob1/ShipporiMinchoB1-ExtraBold.ttf",
    "NotoSerifJP-wght.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifjp/NotoSerifJP%5Bwght%5D.ttf",
    "MPLUSRounded1c-ExtraBold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/mplusrounded1c/MPLUSRounded1c-ExtraBold.ttf",
    "MPLUS1p-Black.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/mplus1p/MPLUS1p-Black.ttf",
}

CORE_PIP_PACKAGES = [
    "pillow",
    "lxml",
    "numpy",
    "budoux",
    "tzdata",
    "opencv-python-headless",
    "rapidocr",
    "skia-python",
]


def slot_target_dir(slot: str) -> Path:
    """Resolve user-independent installation directory for each asset slot on the current Windows/Linux user account."""
    home = Path.home()
    appdata = Path(os.environ.get("APPDATA") or (home / "AppData" / "Roaming"))
    mapping = {
        "cache_news_models": home / ".cache" / "news-models",
        "cache_news_depth": home / ".cache" / "news-depth",
        "tools_ffmpeg": home / ".cache" / "news-tools" / "ffmpeg",
        "tools_aivisspeech": home / ".cache" / "news-tools" / "aivisspeech",
        "appdata_aivisspeech": appdata / "AivisSpeech-Engine",
        "tools_voicevox": home / ".cache" / "news-tools" / "voicevox",
    }
    if slot not in mapping:
        raise KeyError(f"Unknown target_slot: {slot}")
    return mapping[slot]


def slot_already_satisfied(slot: str, sentinel: str) -> tuple[bool, Path]:
    """Check both the canonical `~/.cache/news-tools` path and legacy scratch paths so existing setups aren't re-fetched."""
    primary = slot_target_dir(slot)
    if slot == "cache_news_models":
        req = ("rmbg14.onnx", "lama_fp32.onnx", "codeformer.onnx", "rife49.onnx")
        if all((primary / name).is_file() for name in req):
            return True, primary
        return False, primary

    if (primary / sentinel).is_file():
        return True, primary

    if slot == "tools_ffmpeg":
        from tools import turbo
        if shutil.which("ffmpeg") and shutil.which("ffprobe"):
            return True, Path(shutil.which("ffmpeg")).parent
        for d in turbo.DEFAULT_FFMPEG_DIRS:
            if (d / "ffmpeg.exe").is_file() or (d / "ffmpeg").is_file():
                return True, d
    elif slot == "tools_aivisspeech":
        from tools import turbo
        for c in turbo.DEFAULT_AIVIS_CANDIDATES:
            if c.is_file() and (c.parent.parent / sentinel).is_file():
                return True, c.parent.parent
    elif slot == "tools_voicevox":
        from tools import turbo
        for c in turbo.DEFAULT_VV_CANDIDATES:
            if c.is_file() and (c.parent.parent / sentinel).is_file():
                return True, c.parent.parent
    return False, primary


def has_nvidia_gpu() -> bool:
    try:
        res = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True, timeout=8)
        return res.returncode == 0 and "GPU " in res.stdout
    except Exception:
        return False


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(8 * 1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def download_release_asset(asset_name: str, dest: Path, expected_bytes: int = 0) -> None:
    """Download an asset from the repo's GitHub Release using `gh` CLI (if logged in) or direct HTTPS streaming."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_suffix(dest.suffix + ".part")
    if part.exists():
        part.unlink()

    gh_exe = shutil.which("gh") or (r"C:\Program Files\GitHub CLI\gh.exe" if Path(r"C:\Program Files\GitHub CLI\gh.exe").is_file() else None)
    if gh_exe:
        res = subprocess.run(
            [gh_exe, "release", "download", RELEASE_TAG, "--repo", GITHUB_REPO, "--pattern", asset_name, "--dir", str(dest.parent), "--clobber"],
            capture_output=True, text=True,
        )
        if res.returncode == 0 and dest.is_file():
            return

    url = f"{RELEASE_BASE_URL}/{asset_name}"
    req = urllib.request.Request(url, headers={"User-Agent": "japan-news-video-factory-setup/3.0"})
    t0 = time.perf_counter()
    done = 0
    last_print = 0.0
    with urllib.request.urlopen(req, timeout=120) as resp, part.open("wb") as out:
        total = int(resp.headers.get("Content-Length") or expected_bytes or 0)
        while chunk := resp.read(4 * 1024 * 1024):
            out.write(chunk)
            done += len(chunk)
            now = time.perf_counter()
            if now - last_print >= 1.5:
                mb = done / (1024 * 1024)
                tot_s = f"/{total / (1024 * 1024):.1f} MB" if total else " MB"
                speed = mb / max(0.1, now - t0)
                print(f"    downloading {asset_name}: {mb:.1f}{tot_s} ({speed:.1f} MB/s)", flush=True)
                last_print = now
    os.replace(part, dest)


def install_python_packages(skip_pip: bool = False) -> None:
    if skip_pip:
        return
    gpu = has_nvidia_gpu()
    ort_pkg = "onnxruntime-gpu[cuda,cudnn]" if gpu else "onnxruntime"
    print(f"[1/4] Installing Python packages (NVIDIA GPU detected={gpu} -> {ort_pkg}) ...", flush=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", *CORE_PIP_PACKAGES, ort_pkg], check=True)


def install_fonts() -> None:
    print("[2/4] Checking 4 Japanese broadcast fonts ...", flush=True)
    font_dir = REPO / "fonts"
    font_dir.mkdir(parents=True, exist_ok=True)
    for fname, url in FONTS.items():
        fpath = font_dir / fname
        if fpath.is_file() and fpath.stat().st_size > 100_000:
            continue
        print(f"  downloading font {fname} ...", flush=True)
        part = fpath.with_suffix(".part")
        urllib.request.urlretrieve(url, part)
        os.replace(part, fpath)


def fetch_manifest() -> dict:
    local_manifest = REPO / "tools" / MANIFEST_NAME
    if local_manifest.is_file():
        return json.loads(local_manifest.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="manifest-") as tmp:
        dest = Path(tmp) / MANIFEST_NAME
        download_release_asset(MANIFEST_NAME, dest)
        return json.loads(dest.read_text(encoding="utf-8"))


def restore_bundles(force: bool = False, only_slot: str = "") -> None:
    print(f"[3/4] Restoring AI models & engines from GitHub Release {GITHUB_REPO}@{RELEASE_TAG} ...", flush=True)
    manifest = fetch_manifest()
    with tempfile.TemporaryDirectory(prefix="cinema-v3-dl-") as tmp_str:
        tmp_dir = Path(tmp_str)
        for item in manifest["assets"]:
            slot = item["target_slot"]
            if only_slot and slot != only_slot:
                continue
            asset = item["asset"]
            sentinel = item["sentinel"]
            ok, where = slot_already_satisfied(slot, sentinel)
            if ok and not force:
                print(f"  [skip] {asset} already present at {where}", flush=True)
                continue

            target_dir = slot_target_dir(slot)
            target_dir.mkdir(parents=True, exist_ok=True)
            zip_path = tmp_dir / asset
            mb = item["size_bytes"] / (1024 * 1024)
            print(f"  [fetch] {asset} ({mb:.1f} MB) -> {target_dir}", flush=True)
            download_release_asset(asset, zip_path, expected_bytes=item["size_bytes"])

            digest = sha256_of(zip_path)
            if digest != item["sha256"]:
                raise RuntimeError(f"SHA-256 mismatch on {asset}: expected {item['sha256']}, got {digest}")

            print(f"  [extract] {asset} ({item['file_count']} files) ...", flush=True)
            with zipfile.ZipFile(zip_path, "r") as zf:
                zf.extractall(target_dir)
            zip_path.unlink(missing_ok=True)


def run_health_check() -> int:
    print("[4/4] Verifying Cinema Visual Engine v3.0 readiness ...", flush=True)
    from tools import turbo
    from news import depth, enhance, rife, skia_text

    problems = []

    # 1. FFmpeg
    ff_ok = bool(shutil.which("ffmpeg")) or any((d / "ffmpeg.exe").is_file() or (d / "ffmpeg").is_file() for d in turbo.DEFAULT_FFMPEG_DIRS)
    if not ff_ok:
        problems.append("FFmpeg 8.0 missing")

    # 2. Skia
    skia_ok = skia_text.has_skia()
    if not skia_ok:
        problems.append("skia-python missing")

    # 3. 6 ONNX Models
    models_dir = slot_target_dir("cache_news_models")
    depth_dir = slot_target_dir("cache_news_depth")
    expected_onnx = [
        models_dir / "rmbg14.onnx",
        models_dir / "lama_fp32.onnx",
        models_dir / "codeformer.onnx",
        models_dir / "rife49.onnx",
        depth_dir / "depth_anything_v2_vits.onnx",
        REPO / "news" / "upscale_x4.onnx",
    ]
    missing_onnx = [p.name for p in expected_onnx if not p.is_file()]
    if missing_onnx:
        problems.append(f"Missing ONNX models: {missing_onnx}")

    # 4. Engines
    vv_bin = next((c for c in turbo.DEFAULT_VV_CANDIDATES if c.is_file()), None)
    av_bin = next((c for c in turbo.DEFAULT_AIVIS_CANDIDATES if c.is_file()), None)
    av_appdata = slot_target_dir("appdata_aivisspeech")
    av_voices = list(av_appdata.rglob("*.aivmx")) if av_appdata.is_dir() else []
    if vv_bin is None:
        problems.append("VOICEVOX 0.26.1 binary missing")
    if av_bin is None:
        problems.append("AivisSpeech 1.3.1 binary missing")
    if not av_voices:
        problems.append("AivisSpeech voice weights (.aivmx) missing in APPDATA")

    # 5. Fonts
    missing_fonts = [f for f in FONTS if not (REPO / "fonts" / f).is_file()]
    if missing_fonts:
        problems.append(f"Missing fonts: {missing_fonts}")

    # Provider report
    rife_sess = rife._session()
    providers = rife_sess.get_providers() if rife_sess is not None else ["none"]

    print(f"  - FFmpeg 8.0:        {'OK' if ff_ok else 'MISSING'}")
    print(f"  - Skia C++ Text:     {'OK' if skia_ok else 'FALLBACK'}")
    print(f"  - ONNX AI Models:    {6 - len(missing_onnx)}/6 ready | Active Providers: {providers}")
    print(f"  - VOICEVOX 0.26.1:   {vv_bin if vv_bin else 'MISSING'}")
    print(f"  - AivisSpeech 1.3.1: {av_bin if av_bin else 'MISSING'} ({len(av_voices)} .aivmx voice model(s) cached)")
    print(f"  - Broadcast Fonts:   {4 - len(missing_fonts)}/4 ready")

    if problems:
        print("\nSETUP INCOMPLETE:", "; ".join(problems), flush=True)
        return 1
    print("\n100% READY — Cinema Visual Engine v3.0 (Group 1 + Group 2 + GPU) is fully operational!", flush=True)
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description="One-command Cinema v3.0 local machine setup & GitHub Release restore")
    ap.add_argument("--check", action="store_true", help="Only run non-destructive readiness check")
    ap.add_argument("--force", action="store_true", help="Force re-download and extract all bundles")
    ap.add_argument("--skip-pip", action="store_true", help="Skip pip package installation step")
    ap.add_argument("--only", default="", help="Only restore one specific target_slot")
    args = ap.parse_args()

    if args.check:
        sys.exit(run_health_check())

    install_python_packages(skip_pip=args.skip_pip)
    install_fonts()
    restore_bundles(force=args.force, only_slot=args.only)
    sys.exit(run_health_check())


if __name__ == "__main__":
    main()
