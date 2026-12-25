"""Generate 2 clean, 100% royalty-free (0-cost, CC0 procedural synthesis) stereo broadcast BGM tracks:
1. stories/media/music/kotoba-modern-rhodes.mp3 — Warm electric Rhodes & soft pluck progression (zero drums/sub-bass) for K12 kotoba & K13 otona.
2. stories/media/music/chiri-pulse-discovery.mp3 — Crisp marimba/kalimba & atmospheric pad discovery loop (zero drums/sub-bass) for K14 chiri.
"""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MUSIC_DIR = ROOT / "stories" / "media" / "music"
SR = 44100


def _ffmpeg_bin() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    cached = Path.home() / ".cache" / "news-tools" / "ffmpeg" / "ffmpeg.exe"
    return str(cached) if cached.is_file() else "ffmpeg"


def _encode_mp3(stereo: np.ndarray, out_mp3: Path) -> None:
    MUSIC_DIR.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(stereo, -0.95, 0.95)
    pcm16 = (pcm * 32767.0).astype(np.int16)
    cmd = [
        _ffmpeg_bin(), "-hide_banner", "-loglevel", "error", "-y",
        "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-codec:a", "libmp3lame", "-b:a", "128k",
        str(out_mp3),
    ]
    res = subprocess.run(cmd, input=pcm16.tobytes(), capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg MP3 encode failed: {res.stderr.decode('utf-8', 'replace')}")


def build_kotoba_rhodes(dur: float = 96.0) -> np.ndarray:
    n = int(SR * dur)
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)
    # Am9 -> Fmaj7 -> Cmaj9 -> G6 (2.4s per chord = 9.6s cycle x 10)
    chords = [
        (220.00, 261.63, 329.63, 392.00, 493.88),
        (174.61, 220.00, 261.63, 329.63, 440.00),
        (261.63, 329.63, 392.00, 493.88, 587.33),
        (196.00, 246.94, 293.66, 329.63, 392.00),
    ]
    bar = 2.4
    steps = int(dur / bar)
    for idx in range(steps):
        freqs = chords[idx % len(chords)]
        i0 = int(idx * bar * SR)
        i1 = min(n, int((idx + 1.15) * bar * SR))
        m = i1 - i0
        if m <= 0:
            continue
        t = np.arange(m, dtype=np.float64) / SR
        att = np.minimum(1.0, t / 0.045)
        env = att * np.exp(-t * 0.95)
        bell_env = att * np.exp(-t * 3.8)
        sig_l = np.zeros(m, dtype=np.float64)
        sig_r = np.zeros(m, dtype=np.float64)
        for k, f in enumerate(freqs):
            pan_l = 0.65 - 0.08 * k
            pan_r = 0.35 + 0.08 * k
            tone = np.sin(2.0 * np.pi * f * t) * env + 0.22 * np.sin(2.0 * np.pi * (2.0 * f) * t) * bell_env
            sig_l += pan_l * tone
            sig_r += pan_r * tone
        # Gentle upper pluck arpeggio (beatless, zero sub-bass)
        for arp_i, f in enumerate(freqs[1:]):
            a0 = i0 + int((0.45 + arp_i * 0.45) * SR)
            a1 = min(n, a0 + int(0.85 * SR))
            if a1 > a0:
                ta = np.arange(a1 - a0, dtype=np.float64) / SR
                ae = np.minimum(1.0, ta / 0.012) * np.exp(-ta * 4.5)
                plk = 0.14 * (np.sin(2.0 * np.pi * (f * 2.0) * ta) + 0.3 * np.sin(2.0 * np.pi * (f * 3.0) * ta)) * ae
                L[a0:a1] += plk * (0.7 if arp_i % 2 == 0 else 0.35)
                R[a0:a1] += plk * (0.35 if arp_i % 2 == 0 else 0.7)
        L[i0:i1] += sig_l * 0.16
        R[i0:i1] += sig_r * 0.16
    fade = int(1.5 * SR)
    L[:fade] *= np.linspace(0.0, 1.0, fade)
    R[:fade] *= np.linspace(0.0, 1.0, fade)
    L[-fade:] *= np.linspace(1.0, 0.0, fade)
    R[-fade:] *= np.linspace(1.0, 0.0, fade)
    return np.column_stack([L, R])


def build_chiri_discovery(dur: float = 96.0) -> np.ndarray:
    n = int(SR * dur)
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)
    # Dm9 -> Bbmaj7 -> C6 -> Am7 inquisitive geography marimba/kalimba pulse (zero kick/sub-bass)
    chords = [
        (293.66, 349.23, 440.00, 523.25, 659.25),
        (233.08, 293.66, 349.23, 440.00, 587.33),
        (261.63, 329.63, 392.00, 440.00, 523.25),
        (220.00, 261.63, 329.63, 392.00, 493.88),
    ]
    step_s = 0.25  # brisk 120 BPM 8th-note kalimba/marimba discovery pulse
    total_steps = int(dur / step_s)
    pattern = (0, 2, 1, 3, 2, 4, 3, 1)
    for idx in range(total_steps):
        chord = chords[(idx // 8) % len(chords)]
        f = chord[pattern[idx % len(pattern)]]
        i0 = int(idx * step_s * SR)
        i1 = min(n, i0 + int(0.48 * SR))
        m = i1 - i0
        if m <= 0:
            continue
        t = np.arange(m, dtype=np.float64) / SR
        env = np.minimum(1.0, t / 0.008) * np.exp(-t * 6.8)
        note = (np.sin(2.0 * np.pi * f * t) + 0.24 * np.sin(2.0 * np.pi * (4.0 * f) * t) * np.exp(-t * 14.0)) * env
        pan = 0.5 + 0.24 * np.sin(idx * 0.9)
        L[i0:i1] += note * (1.0 - pan) * 0.34
        R[i0:i1] += note * pan * 0.34
        # Soft airy harmonic pad every 8 steps (2.0s)
        if idx % 8 == 0:
            p1 = min(n, i0 + int(2.2 * SR))
            tp = np.arange(p1 - i0, dtype=np.float64) / SR
            penv = np.sin(np.pi * np.minimum(1.0, tp / 2.2)) ** 1.2
            pad = sum(np.sin(2.0 * np.pi * cf * tp) for cf in chord[:3]) * penv * 0.055
            L[i0:p1] += pad
            R[i0:p1] += pad
    fade = int(1.2 * SR)
    L[:fade] *= np.linspace(0.0, 1.0, fade)
    R[:fade] *= np.linspace(0.0, 1.0, fade)
    L[-fade:] *= np.linspace(1.0, 0.0, fade)
    R[-fade:] *= np.linspace(1.0, 0.0, fade)
    return np.column_stack([L, R])


def main() -> None:
    p1 = MUSIC_DIR / "kotoba-modern-rhodes.mp3"
    _encode_mp3(build_kotoba_rhodes(), p1)
    (MUSIC_DIR / "kotoba-modern-rhodes.credit.txt").write_text(
        "Title: Modern Rhodes & Pluck Ambient (Original Procedural Synthesis)\n"
        "Creator: japan-news-video-factory (tools/gen_psych_bgm.py)\n"
        "License: CC0 1.0 Public Domain\n",
        encoding="utf-8",
    )
    p2 = MUSIC_DIR / "chiri-pulse-discovery.mp3"
    _encode_mp3(build_chiri_discovery(), p2)
    (MUSIC_DIR / "chiri-pulse-discovery.credit.txt").write_text(
        "Title: Map Discovery Kalimba Pulse (Original Procedural Synthesis)\n"
        "Creator: japan-news-video-factory (tools/gen_psych_bgm.py)\n"
        "License: CC0 1.0 Public Domain\n",
        encoding="utf-8",
    )
    print(f"Generated {p1.name} ({p1.stat().st_size} B) & {p2.name} ({p2.stat().st_size} B)")


if __name__ == "__main__":
    main()
