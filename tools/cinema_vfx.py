"""Universal 14-Channel GPU 30.00fps Living Cinema VFX Compiler (`tools/cinema_vfx.py`).

Upgrades static 9:16 keyframes (`stories/media/<slug>/shot_*.jpg`) into true 30.00fps Living Cinema `.mp4` clips
using 2-Layer `RMBG-1.4` + `LaMa` / `Depth-Anything-V2` 3D Parallax (`Parallax.view_at`) + channel-tailored physical
atmosphere presets, encoded at high bitrate (`CRF 18` / `h264_nvenc` `p6`):
  - `steam`: Rising translucent hot vapor wisps & gentle thermal shimmer (Channels 9 Food, 12 Family kitchen, 13 Tea)
  - `komorebi`: Warm dappled sunbeams & drifting golden dust motes (Channels 6 Shōwa, 8 Edo, 10 Shrine/Forest)
  - `bio_pulse`: Bioluminescent cyan/coral vascular & neural light pulses + microscopic bokeh cells (Channel 3 Anatomy)
  - `handheld_breath`: Organic 50mm f/1.2 handheld camera breath sway (Channels 12 `@kano_kotoba` & 13 `otona`)
  - `rain_glass`: Window raindrop streaks + warm interior bokeh breath (Channels 12 & 13 evening car/cafe shots)
  - `ash_storm`: Dark volcanic glass-ash particles sweeping across city skyline (Channel 2 Mt. Fuji eruption)
  - Plus full backward compatibility with all `kagaku_vfx.py` disaster presets (`tsunami`, `quake`, `shockwave`, `meteors`, `snow`, `embers`).

Usage:
  python tools/cinema_vfx.py stories/media/<slug> [--preset auto|steam|komorebi|bio_pulse|handheld_breath|ash_storm] [--duration 6.5] [--force]
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import math
import os
from pathlib import Path
import sys
import subprocess

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from news.depth import Parallax  # noqa: E402
from news.render import _has_nvenc  # noqa: E402
from tools.kagaku_vfx import (  # noqa: E402
    W, H, FPS, add_heat_shimmer, add_radial_shockwave, add_water_ripples,
    draw_glowing_streaks, ensure_ffmpeg, infer_preset as _kagaku_infer_preset,
)


def _add_steam(arr: np.ndarray, t: float, rng_seed: int) -> np.ndarray:
    """Soft rising hot steam wisps (`湯気`) from bowls, teacups, and hot pots."""
    out = add_heat_shimmer(arr, t * 0.45, int(H * 0.32), int(H * 0.85), strength=0.9)
    wisps = np.zeros((H // 4, W // 4), dtype=np.float32)
    sh, sw = wisps.shape
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    for k in range(4):
        cx = sw * (0.34 + 0.11 * k) + 9.0 * np.sin(yy * 0.055 - t * (1.5 + 0.25 * k) + k * 1.9 + rng_seed)
        cy_prog = np.clip((sh * 0.78 - yy) / (sh * 0.55), 0.0, 1.0)
        envelope = np.maximum(0.0, np.sin(np.pi * cy_prog)) ** 1.4
        width = 12.0 + 18.0 * cy_prog
        band = np.exp(-0.5 * (((xx - cx) / width) ** 2)) * envelope
        pulse = 0.55 + 0.45 * np.sin(yy * 0.04 - t * 2.2 + k * 2.1)
        wisps += band * pulse * 24.0
    wisps = cv2.GaussianBlur(wisps, (21, 21), 7.0)
    vapor = cv2.resize(wisps, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    res = out.astype(np.float32) + vapor * np.array([1.0, 0.99, 0.97], dtype=np.float32)
    return np.clip(res, 0, 255).astype(np.uint8)


def _add_komorebi(arr: np.ndarray, t: float, rng_seed: int) -> np.ndarray:
    """Warm diagonal sunbeams (`木漏れ日`) & slow floating sunlight dust motes for Shōwa, Edo, and Shinto shrines."""
    beam = np.zeros((H // 4, W // 4, 3), dtype=np.float32)
    sh, sw = beam.shape[:2]
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    diag = (xx * 0.78 - yy * 0.44)
    rays = (0.5 + 0.5 * np.sin(diag * 0.055 + t * 0.55)) ** 4 * np.clip(1.0 - yy / (sh * 0.95), 0.0, 1.0)
    warm = np.array([255.0, 224.0, 162.0], dtype=np.float32)
    beam += (rays[..., None] * warm) * 0.11
    beam_full = cv2.resize(cv2.GaussianBlur(beam, (19, 19), 6.0), (W, H), interpolation=cv2.INTER_LINEAR)

    rng = np.random.default_rng(7700 + rng_seed)
    motes = np.zeros_like(arr, dtype=np.uint8)
    for _ in range(34):
        bx = rng.uniform(60, W - 60)
        by = rng.uniform(140, H - 260)
        sp_x = rng.uniform(-14.0, 18.0)
        sp_y = rng.uniform(-22.0, -7.0)
        r = int(rng.choice([2, 3, 4]))
        px = int((bx + sp_x * t + 10.0 * math.sin(t * 1.4 + bx * 0.02)) % W)
        py = int((by + sp_y * t) % H)
        tw = 0.45 + 0.55 * math.sin(t * 2.3 + bx)
        col = (int(255 * tw), int(232 * tw), int(175 * tw))
        cv2.circle(motes, (px, py), r, col, -1, lineType=cv2.LINE_AA)
    motes_blur = cv2.GaussianBlur(motes, (9, 9), 2.6)
    out = arr.astype(np.float32) + beam_full + motes_blur.astype(np.float32) * 0.75
    return np.clip(out, 0, 255).astype(np.uint8)


def _add_bio_pulse(arr: np.ndarray, t: float, rng_seed: int) -> np.ndarray:
    """Bioluminescent vascular/neural energy pulse wave + floating cellular depth bokeh for Channel 3 (`jintai`)."""
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
    wave_y = ((t * 360.0) % (H + 360.0)) - 180.0
    band = np.exp(-0.5 * (((yy * 4.0 - wave_y) / 105.0) ** 2))
    small = cv2.resize(arr, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    # Boost glowing cyan/coral vessel highlights as the biological pulse sweeps across them
    lum = np.max(small, axis=2)
    vessel_mask = np.clip((lum - 105.0) / 110.0, 0.0, 1.0) * band
    glow_small = np.zeros_like(small)
    glow_small[..., 0] = vessel_mask * 36.0
    glow_small[..., 1] = vessel_mask * 115.0
    glow_small[..., 2] = vessel_mask * 98.0
    glow_full = cv2.resize(cv2.GaussianBlur(glow_small, (15, 15), 4.5), (W, H), interpolation=cv2.INTER_LINEAR)

    rng = np.random.default_rng(3300 + rng_seed)
    cells = np.zeros_like(arr, dtype=np.uint8)
    for _ in range(24):
        bx, by = rng.uniform(40, W - 40), rng.uniform(160, H - 220)
        vy = rng.uniform(-35.0, -14.0)
        vx = rng.uniform(-14.0, 14.0)
        rad = int(rng.choice([4, 6, 9]))
        px = int((bx + vx * t + 12.0 * math.sin(t * 1.8 + by * 0.01)) % W)
        py = int((by + vy * t) % H)
        cv2.circle(cells, (px, py), rad, (85, 242, 208), -1, lineType=cv2.LINE_AA)
    cells_blur = cv2.GaussianBlur(cells, (17, 17), 5.0)
    out = arr.astype(np.float32) + glow_full + cells_blur.astype(np.float32) * 0.45
    return np.clip(out, 0, 255).astype(np.uint8)


def _add_rain_glass(arr: np.ndarray, t: float, rng_seed: int) -> np.ndarray:
    """Gentle diagonal evening rain streaks on window glass for emotional family/solitude scenes."""
    rng = np.random.default_rng(9100 + rng_seed)
    streaks = []
    for _ in range(36):
        bx = rng.uniform(-80, W + 80)
        by = rng.uniform(0, H)
        spd = rng.uniform(420.0, 680.0)
        ln = rng.uniform(28.0, 58.0)
        py = (by + spd * t) % (H + 90.0) - 45.0
        px = bx - (py - by) * 0.11
        streaks.append((px, py, px - ln * 0.11, py + ln, (190, 208, 228), 1))
    return draw_glowing_streaks(arr, streaks, blur_ksize=7)


def _add_ash_storm(arr: np.ndarray, t: float, rng_seed: int) -> np.ndarray:
    """3-layer volcanic glass-ash blizzard sweeping diagonally across Tokyo skyline (Channel 2 Mt. Fuji)."""
    rng = np.random.default_rng(2200 + rng_seed)
    ash = np.zeros_like(arr, dtype=np.float32)
    for layer_i, (cnt, spd_x, spd_y, rad, kblur, alpha) in enumerate((
        (95, 130.0, 185.0, 2, 3, 0.36),
        (45, 220.0, 260.0, 4, 7, 0.44),
        (16, 340.0, 380.0, 8, 17, 0.30),
    )):
        lay = np.zeros_like(arr, dtype=np.uint8)
        for _ in range(cnt):
            bx, by = rng.uniform(0, W), rng.uniform(0, H)
            px = int((bx + spd_x * t + 16.0 * math.sin(t * 2.1 + by * 0.02 + layer_i)) % W)
            py = int((by + spd_y * t) % H)
            g = int(rng.integers(145, 210))
            cv2.circle(lay, (px, py), rad, (g, g - 4, g - 10), -1, lineType=cv2.LINE_AA)
        if kblur > 1:
            lay = cv2.GaussianBlur(lay, (kblur, kblur), 0)
        ash += lay.astype(np.float32) * alpha
    return np.clip(arr.astype(np.float32) * 0.96 + ash, 0, 255).astype(np.uint8)


def infer_cinema_preset(img_path: Path, idx: int, forced: str = "auto") -> str:
    if forced and forced != "auto":
        return forced
    sidecar = img_path.with_suffix(".vfx.txt")
    if sidecar.is_file():
        return sidecar.read_text(encoding="utf-8").strip().lower()
    stem = img_path.stem.lower()
    for kw, preset in (
        ("steam", "steam"), ("soup", "steam"), ("rice", "steam"), ("tea", "steam"), ("natto", "steam"), ("nabe", "steam"),
        ("komorebi", "komorebi"), ("showa", "komorebi"), ("jinja", "komorebi"), ("shrine", "komorebi"), ("edo", "komorebi"), ("forest", "komorebi"),
        ("bio", "bio_pulse"), ("anatomy", "bio_pulse"), ("blood", "bio_pulse"), ("stomach", "bio_pulse"), ("nerve", "bio_pulse"),
        ("rain", "rain_glass"), ("car", "rain_glass"), ("window", "rain_glass"),
        ("ash", "ash_storm"), ("volcano", "ash_storm"), ("fuji_ash", "ash_storm"),
        ("kotoba", "handheld_breath"), ("family", "handheld_breath"), ("couple", "handheld_breath"), ("otona", "handheld_breath"),
    ):
        if kw in stem:
            return preset
    return _kagaku_infer_preset(img_path, idx)


def compile_shot(img_path: Path, idx: int, preset: str, duration: float, force: bool = False) -> tuple[str, str]:
    out_mp4 = img_path.with_suffix(".mp4")
    if out_mp4.is_file() and not force and out_mp4.stat().st_size > 40_000:
        return out_mp4.name, f"cached ({preset})"

    im = Image.open(img_path).convert("RGB")
    px = Parallax(im, centre=(0.5, 0.42))
    n_frames = max(30, int(round(duration * FPS)))
    use_nv = _has_nvenc()
    v_enc = (
        ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", "18", "-b:v", "10M", "-pix_fmt", "yuv420p"]
        if use_nv
        else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"]
    )
    tmp_mp4 = out_mp4.with_suffix(".part.mp4")
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        *v_enc, "-movflags", "+faststart", str(tmp_mp4),
    ]
    dir_sign = 1.0 if (idx % 2 == 0) else -1.0
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        try:
            for f_i in range(n_frames):
                t = f_i / FPS
                u = f_i / max(1, n_frames - 1)
                e = u * u * (3.0 - 2.0 * u)
                breath_x = 8.5 * math.sin(t * 1.25 + idx * 1.3)
                breath_y = 6.0 * math.cos(t * 0.95 + idx * 2.1)
                zoom = 1.03 + 0.085 * e if idx % 3 != 2 else (1.11 - 0.08 * e)
                pan_x = dir_sign * 22.0 * (2.0 * e - 1.0) + breath_x
                pan_y = -12.0 * (2.0 * e - 1.0) + breath_y
                push = 0.095 * (e if idx % 3 != 2 else (1.0 - e))

                base_pil = px.view_at(W, H, zoom, 0.5, 0.42, pan_x=pan_x, pan_y=pan_y, push=push)
                arr = np.asarray(base_pil, dtype=np.uint8)

                if preset == "steam":
                    arr = _add_steam(arr, t, idx)
                elif preset == "komorebi":
                    arr = _add_komorebi(arr, t, idx)
                elif preset == "bio_pulse":
                    arr = _add_bio_pulse(arr, t, idx)
                elif preset == "rain_glass":
                    arr = _add_rain_glass(arr, t, idx)
                elif preset == "ash_storm":
                    arr = _add_ash_storm(arr, t, idx)
                elif preset == "tsunami":
                    arr = add_water_ripples(arr, t, int(H * 0.48), H, amp=4.4)
                elif preset == "shockwave":
                    arr = add_radial_shockwave(arr, u, W * 0.5, H * 0.46, 60.0, 980.0)
                elif preset == "quake":
                    jx = int(round(6.0 * math.sin(t * 41.0) * math.exp(-0.25 * t)))
                    jy = int(round(4.5 * math.cos(t * 53.0) * math.exp(-0.25 * t)))
                    m = np.float32([[1, 0, jx], [0, 1, jy]])
                    arr = cv2.warpAffine(arr, m, (W, H), borderMode=cv2.BORDER_REFLECT_101)
                proc.stdin.write(arr.tobytes())
        finally:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"FFmpeg VFX encode failed on {img_path.name}")
    os.replace(tmp_mp4, out_mp4)
    return out_mp4.name, preset


def main() -> None:
    ensure_ffmpeg()
    ap = argparse.ArgumentParser(description="Compile 9:16 keyframes into 30.00fps Living Cinema VFX .mp4 clips")
    ap.add_argument("folder", type=Path, help="Folder containing shot_*.jpg / *.png keyframes")
    ap.add_argument("--preset", default="auto", help="Force preset (auto|steam|komorebi|bio_pulse|handheld_breath|rain_glass|ash_storm)")
    ap.add_argument("--duration", type=float, default=6.2, help="Clip length in seconds (default 6.2s)")
    ap.add_argument("--workers", type=int, default=2, help="Parallel compile workers")
    ap.add_argument("--force", action="store_true", help="Re-encode existing .mp4 files")
    args = ap.parse_args()

    imgs = sorted(p for p in args.folder.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png") and not p.stem.endswith("_cover"))
    if not imgs:
        sys.exit(f"No keyframe images found in {args.folder}")
    jobs = [(p, i, infer_cinema_preset(p, i, args.preset), args.duration, args.force) for i, p in enumerate(imgs)]
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        for name, used in ex.map(lambda j: compile_shot(*j), jobs):
            print(f"[cinema_vfx] {name} -> {used} ({args.duration:.1f}s @ 30fps)")


if __name__ == "__main__":
    main()
