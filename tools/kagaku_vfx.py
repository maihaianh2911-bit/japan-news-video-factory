"""Compile static 9:16 disaster/science keyframes into true 30.00fps Living Cinema VFX .mp4 clips for Channel 2 (kagaku).

Uses single-pass float32 Depth-Anything-V2 GPU 3D parallax (`Parallax.view_at`) + optical air/water/shockwave
refraction + particle physics (meteors, sparks, thermal embers, 3-layer depth-of-field snow/ash, water ripples),
encoded via NVIDIA `h264_nvenc` (when available) or `libx264`.

Usage:
  python tools/kagaku_vfx.py stories/media/<slug> [--duration 6.5] [--force]
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys

try:
    import cv2
except ImportError:  # pragma: no cover - optional fallback when opencv-python is absent on light dev hosts
    cv2 = None  # type: ignore[assignment]
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from news.depth import Parallax  # noqa: E402
from news.render import _has_nvenc  # noqa: E402

W, H, FPS = 1080, 1920, 30
DEFAULT_FFMPEG_DIRS = (
    Path.home() / ".cache" / "news-tools" / "ffmpeg",
    REPO / ".local_tools" / "ffmpeg",
    Path.home() / ".gemini" / "antigravity" / "scratch" / "tools" / "ffmpeg",
    Path(r"C:\Users\Administrator\.gemini\antigravity\scratch\tools\ffmpeg"),
)


def ensure_ffmpeg() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    exe_name = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    for d in DEFAULT_FFMPEG_DIRS:
        cand = d / exe_name
        if cand.exists():
            os.environ["PATH"] = f"{d}{os.pathsep}{os.environ.get('PATH', '')}"
            return str(cand)
    sys.exit("error: ffmpeg not found on PATH.")


def add_water_ripples(arr: np.ndarray, t: float, y_start: int, y_end: int = H, amp: float = 4.2) -> np.ndarray:
    y0 = max(0, min(H - 2, y_start))
    y1 = max(y0 + 2, min(H, y_end))
    sub = arr[y0:y1]
    sh, sw = sub.shape[:2]
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    prog = yy / max(1.0, float(sh))
    freq = 0.22 / (0.20 + prog)
    phase = yy * freq - t * 6.8 + 0.015 * xx
    dx = np.sin(phase) * (amp * (0.25 + 0.95 * prog)) * np.minimum(1.0, prog * 5.0)
    dy = np.cos(phase * 0.85 + 0.02 * xx) * (amp * 0.28 * prog) * np.minimum(1.0, prog * 5.0)
    warped = cv2.remap(sub, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32),
                       cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    spec = (0.5 + 0.5 * np.sin(phase * 1.7 + xx * 0.06 - t * 4.5)) ** 6
    boost = (spec * (14.0 * prog))[..., None]
    out = arr.copy()
    out[y0:y1] = np.clip(warped.astype(np.float32) + boost, 0, 255).astype(np.uint8)
    return out


def add_heat_shimmer(arr: np.ndarray, t: float, y0: int, y1: int, strength: float = 2.6) -> np.ndarray:
    y0, y1 = max(0, y0), min(H, y1)
    if y1 <= y0 + 4:
        return arr
    sub = arr[y0:y1]
    sh, sw = sub.shape[:2]
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    env = np.sin(np.pi * (yy / max(1.0, float(sh))))
    dx = (np.sin(yy * 0.055 + t * 9.5 + xx * 0.012) + 0.5 * np.cos(yy * 0.09 + t * 13.0)) * (strength * env)
    dy = np.cos(xx * 0.04 + t * 8.2 + yy * 0.03) * (strength * 0.6 * env)
    out = arr.copy()
    out[y0:y1] = cv2.remap(sub, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32),
                           cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    return out


def add_radial_shockwave(arr: np.ndarray, u: float, cx: float, cy: float,
                         r_min: float, r_max: float, width_px: float = 68.0, refract: float = 18.0,
                         mist_alpha: float = 0.22) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - cx, yy - cy
    dist = np.sqrt(dx * dx + dy * dy) + 1e-4
    radius = r_min + (r_max - r_min) * (u ** 0.78)
    band = (dist - radius) / width_px
    mask = np.exp(-0.5 * (band ** 2)) * np.clip(1.25 - 0.55 * u, 0.25, 1.0)
    disp = -band * mask * refract
    src_x = (xx + (dx / dist) * disp).astype(np.float32)
    src_y = (yy + (dy / dist) * disp).astype(np.float32)
    warped = cv2.remap(arr, src_x, src_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
    rim = np.exp(-0.5 * ((band * 1.6) ** 2)) * (255.0 * mist_alpha * np.clip(1.15 - 0.5 * u, 0.2, 1.0))
    warped += rim[..., None]
    return np.clip(warped, 0, 255).astype(np.uint8)


def draw_glowing_streaks(arr: np.ndarray, streaks: list, blur_ksize: int = 13) -> np.ndarray:
    if not streaks:
        return arr
    overlay = np.zeros_like(arr, dtype=np.uint8)
    core = np.zeros_like(arr, dtype=np.uint8)
    for x0, y0, x1, y1, col, thick in streaks:
        p0, p1 = (int(round(x0)), int(round(y0))), (int(round(x1)), int(round(y1)))
        t_i = max(1, int(round(thick)))
        cv2.line(overlay, p0, p1, col, thickness=t_i * 2 + 2, lineType=cv2.LINE_AA)
        cv2.line(core, p0, p1, (255, 250, 235), thickness=max(1, t_i), lineType=cv2.LINE_AA)
    bloom = cv2.GaussianBlur(overlay, (blur_ksize, blur_ksize), 0)
    out = arr.astype(np.float32) + bloom.astype(np.float32) * 0.95 + core.astype(np.float32) * 0.85
    return np.clip(out, 0, 255).astype(np.uint8)


def infer_preset(img_path: Path, idx: int) -> str:
    """Detect VFX physics preset from filename keywords or shot sidecar `.vfx.txt`."""
    sidecar = img_path.with_suffix(".vfx.txt")
    if sidecar.exists():
        return sidecar.read_text(encoding="utf-8").strip().lower()
    stem = img_path.stem.lower()
    for key, preset in (
        ("tsunami", "tsunami"), ("wave", "tsunami"), ("ocean", "tsunami"), ("bay", "fireball_bay"),
        ("quake", "quake"), ("shinkansen", "quake"), ("seismic", "quake"),
        ("shock", "shockwave"), ("blast", "shockwave"), ("crater", "crater"),
        ("meteor", "meteors"), ("fuji", "meteors"), ("rain", "meteors"),
        ("winter", "snow"), ("snow", "snow"), ("ice", "snow"), ("ash", "snow"),
        ("sun", "solar"), ("solar", "solar"), ("corona", "solar"),
        ("alert", "alert"), ("warn", "alert"), ("night", "alert"),
        ("fire", "embers"), ("thermal", "embers"), ("burn", "embers"),
    ):
        if key in stem:
            return preset
    # Default to clean 3D Depth-Anything-V2 parallax + organic 35mm grain when no explicit .vfx.txt or keyword is given,
    # never injecting blind hardcoded water/fireball/sun coordinates onto unrelated generic shot_XX.jpg scenes.
    return "cinema"


def compile_one(args_tuple: tuple[Path, int, float, bool, str, bool]) -> str:
    img_path, idx, duration, force, ffmpeg_bin, use_nvenc = args_tuple
    mp4_path = img_path.with_suffix(".mp4")
    if not force and mp4_path.exists() and mp4_path.stat().st_size > 400_000:
        return f"{mp4_path.name} (cached {mp4_path.stat().st_size // 1024} KB)"

    preset = infer_preset(img_path, idx)
    frames = max(30, int(round(duration * FPS)))
    base_im = Image.open(img_path).convert("RGB")
    px_scene = Parallax(base_im, (0.50, 0.50))
    rng = np.random.default_rng(20261222 + idx * 97)
    n_part = 220
    p_x = rng.uniform(0, W, n_part)
    p_y = rng.uniform(0, H, n_part)
    p_spd = rng.uniform(0.65, 1.55, n_part)
    p_sz = rng.uniform(1.0, 3.4, n_part)
    p_ph = rng.uniform(0, 2 * math.pi, n_part)

    v_enc = (["-c:v", "h264_nvenc", "-preset", "p5", "-tune", "hq", "-rc", "vbr", "-cq", "18"]
             if use_nvenc else ["-c:v", "libx264", "-preset", "fast", "-crf", "18"])
    cmd = [
        ffmpeg_bin, "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-an", *v_enc, "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    sign = 1.0 if idx % 2 == 1 else -1.0

    for f in range(frames):
        t = f / float(FPS)
        u = f / float(max(1, frames - 1))
        u_smooth = 0.86 * u + 0.14 * (1.0 - (1.0 - u) ** 2)

        zoom = (1.34 - 0.30 * u_smooth) if preset in ("crater", "meteors") else (1.03 + 0.32 * u_smooth)
        fx, fy = 0.50, 0.50
        pan_x = sign * 38.0 * (2.0 * u_smooth - 1.0)
        pan_y = -18.0 * (2.0 * u_smooth - 1.0)
        push = 0.16 * ((1.0 - u_smooth) if preset in ("crater", "meteors") else u_smooth)

        if preset == "quake":
            env_q = 0.35 + 0.65 * math.exp(-((t - 1.2) ** 2) / 5.5)
            fx += env_q * (0.014 * math.sin(t * 41.0) + 0.008 * math.cos(t * 67.0))
            fy += env_q * (0.012 * math.cos(t * 53.0) + 0.007 * math.sin(t * 79.0))
        elif preset == "shockwave":
            jolt = math.exp(-max(0.0, t - 0.25) * 3.5) * (1.0 if t >= 0.25 else 0.0)
            fx += 0.015 * jolt * math.sin(t * 48.0)
            fy += 0.012 * jolt * math.cos(t * 43.0)

        arr = np.asarray(px_scene.view_at(W, H, zoom, fx, fy, pan_x=pan_x, pan_y=pan_y, push=push), dtype=np.uint8)

        if preset == "fireball_bay":
            arr = add_water_ripples(arr, t, y_start=1245, y_end=H, amp=4.4)
            arr = add_heat_shimmer(arr, t, 520, 1060, strength=2.2)
            streaks = [
                (470 + ((t * 0.85 * p_spd[i] + p_ph[i] / 6.28) % 1.0) * 470,
                 920 - ((t * 0.85 * p_spd[i] + p_ph[i] / 6.28) % 1.0) * 460,
                 488 + ((t * 0.85 * p_spd[i] + p_ph[i] / 6.28) % 1.0) * 470,
                 904 - ((t * 0.85 * p_spd[i] + p_ph[i] / 6.28) % 1.0) * 460,
                 (255, 155, 50), p_sz[i] * 0.7)
                for i in range(70)
            ]
            arr = draw_glowing_streaks(arr, streaks, blur_ksize=13)
        elif preset == "embers":
            arr = add_heat_shimmer(arr, t, 820, 1680, strength=2.8)
            streaks = [
                ((p_x[i] + 38.0 * math.sin(t * 2.4 + p_ph[i])) % W,
                 1440 - ((t * 210.0 * p_spd[i] + p_y[i]) % 960),
                 ((p_x[i] + 38.0 * math.sin(t * 2.4 + p_ph[i])) % W) + 5 * math.sin(t * 5 + i),
                 1440 - ((t * 210.0 * p_spd[i] + p_y[i]) % 960) + 14 * p_spd[i],
                 (255, 165, 45), p_sz[i] * 0.7)
                for i in range(105)
            ]
            arr = draw_glowing_streaks(arr, streaks, blur_ksize=11)
        elif preset in ("shockwave", "crater"):
            cy = 985 if preset == "crater" else 780
            arr = add_radial_shockwave(arr, u, 540, cy, 150, 780, width_px=60.0, refract=17.0, mist_alpha=0.20)
            arr = add_heat_shimmer(arr, t, 760, 1340, strength=2.1)
        elif preset == "quake":
            origins = [(465, 940), (795, 1035)]
            streaks = []
            for i in range(140):
                ox, oy = origins[i % 2]
                age_p = (t * 1.9 * p_spd[i] + p_ph[i] / 6.28) % 1.0
                vx, vy = 140.0 + 190.0 * (p_x[i] / W), -35.0 + 110.0 * (p_y[i] / H)
                sx, sy = ox + vx * age_p, oy + vy * age_p + 290.0 * (age_p ** 2)
                if 0 <= sx < W and 0 <= sy < H:
                    streaks.append((sx, sy, sx - vx * 0.045, sy - (vy + 580.0 * age_p) * 0.045,
                                    (255, 175, 55), p_sz[i] * 0.65))
            arr = draw_glowing_streaks(arr, streaks, blur_ksize=11)
        elif preset == "tsunami":
            arr = add_water_ripples(arr, t, y_start=1300, y_end=H, amp=5.4)
            arr = add_heat_shimmer(arr, t * 0.7, 680, 1280, strength=3.2)
            streaks = [
                ((p_x[i] - t * 280.0 * p_spd[i]) % W,
                 720 + ((p_y[i] + t * 95.0 * p_spd[i]) % 880),
                 ((p_x[i] - t * 280.0 * p_spd[i]) % W) + 16 * p_spd[i],
                 716 + ((p_y[i] + t * 95.0 * p_spd[i]) % 880),
                 (220, 232, 245), p_sz[i] * 0.5)
                for i in range(110)
            ]
            arr = draw_glowing_streaks(arr, streaks, blur_ksize=9)
        elif preset == "meteors":
            arr = add_water_ripples(arr, t, y_start=1460, y_end=H, amp=3.6)
            streaks = []
            for i in range(32):
                pm = (t * 0.52 * p_spd[i] + p_ph[i] / 6.28) % 1.0
                sx, sy = (p_x[i] * 1.25 + 180) - pm * 520.0, -60 + pm * 1220.0
                if -40 <= sx <= W + 40 and 0 <= sy <= 1120 and not (sy > 1040 and 260 < sx < 820):
                    streaks.append((sx, sy, sx + 52 * p_spd[i], sy - 64 * p_spd[i],
                                    (255, 155, 45), 1.4 + (i % 3) * 0.8))
            arr = draw_glowing_streaks(arr, streaks, blur_ksize=15)
        elif preset == "snow":
            flake_layer = np.zeros((H, W, 3), dtype=np.uint8)
            big_layer = np.zeros((H, W, 3), dtype=np.uint8)
            for i in range(210):
                lk = i % 3
                vy, vx = (115.0, 210.0, 360.0)[lk] * p_spd[i], (35.0, 68.0, 120.0)[lk]
                sx = int((p_x[i] + vx * t + 24.0 * math.sin(t * 2.3 + p_ph[i])) % W)
                sy = int((p_y[i] + vy * t) % H)
                if lk == 2 and i % 9 == 0:
                    cv2.circle(big_layer, (sx, sy), int(6 + (i % 5)), (215, 224, 232), -1, lineType=cv2.LINE_AA)
                else:
                    cv2.circle(flake_layer, (sx, sy), 1 if lk == 0 else int(2 + (i % 2)),
                               (225, 232, 238), -1, lineType=cv2.LINE_AA)
            arr = np.clip(
                arr.astype(np.float32)
                + cv2.GaussianBlur(flake_layer, (3, 3), 0).astype(np.float32) * 0.78
                + cv2.GaussianBlur(big_layer, (15, 15), 0).astype(np.float32) * 0.45,
                0, 255,
            ).astype(np.uint8)
        elif preset == "solar":
            arr = add_heat_shimmer(arr, t, 460, 1220, strength=2.4)
            pulse = 0.5 + 0.5 * math.sin(t * 6.0)
            corona = np.zeros_like(arr, dtype=np.uint8)
            cv2.circle(corona, (355, 775), int(210 + 34 * pulse), (255, 215, 115), -1)
            luma = np.mean(arr.astype(np.float32), axis=2, keepdims=True) / 255.0
            arr = np.clip(
                arr.astype(np.float32) + cv2.GaussianBlur(corona, (151, 151), 0).astype(np.float32) * (0.32 * pulse) * luma,
                0, 255,
            ).astype(np.uint8)
        elif preset == "alert":
            arr = add_water_ripples(arr, t, y_start=920, y_end=1160, amp=2.6)
            warn_pulse = (0.5 + 0.5 * math.sin(t * 2.0 * math.pi * 1.8)) ** 1.5
            red_glow = np.zeros_like(arr, dtype=np.uint8)
            cv2.circle(red_glow, (495, 965), 165, (255, 28, 38), -1)
            arr = np.clip(
                arr.astype(np.float32) + cv2.GaussianBlur(red_glow, (131, 131), 0).astype(np.float32) * (0.25 * warn_pulse),
                0, 255,
            ).astype(np.uint8)

        proc.stdin.write(arr.tobytes())

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"FFmpeg failed compiling {mp4_path.name}")
    credit_txt = img_path.with_suffix(".credit.txt")
    if not credit_txt.exists():
        credit_txt.write_text(
            "30fps 物理VFXシミュレーション映像 / 編集部制作\n惑星・災害3Dパララックス＆流体・粒子VFXシミュレーション\n",
            encoding="utf-8",
        )
    return f"{mp4_path.name} [{preset}] ({mp4_path.stat().st_size // 1024} KB)"


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile 9:16 keyframes into 30fps Living VFX .mp4 clips")
    parser.add_argument("media_dir", help="Path to stories/media/<slug>")
    parser.add_argument("--duration", type=float, default=6.5, help="Duration in seconds per clip (default: 6.5)")
    parser.add_argument("--force", action="store_true", help="Re-render even if .mp4 already exists")
    args = parser.parse_args()

    ffmpeg_bin = ensure_ffmpeg()
    media_dir = Path(args.media_dir).resolve()
    images = sorted([p for p in media_dir.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png")])
    if not images:
        sys.exit(f"error: no .jpg/.png keyframes found in {media_dir}")

    from news import depth
    depth.session()
    use_nvenc = _has_nvenc()
    workers = 2 if use_nvenc else 3
    tasks = [(img, idx, args.duration, args.force, ffmpeg_bin, use_nvenc) for idx, img in enumerate(images, 1)]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for msg in pool.map(compile_one, tasks):
            print(f"[kagaku_vfx] {msg}", flush=True)


if __name__ == "__main__":
    main()
