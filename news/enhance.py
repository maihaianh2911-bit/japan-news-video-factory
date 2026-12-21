"""Finer pictures (`Cinema Visual Engine v3.0`): 2K Real-ESRGAN Super-Resolution + CodeFormer Historical Face Restoration.

- `sharp()` measures crispness at display scale (`news/find.py`).
- `enhanced()` restores tonal dynamic range (`lit`), restores historical/portrait facial & eye clarity (`restore_faces`
  via `CodeFormer` ONNX at high historical fidelity `w=0.78` when `~/.cache/news-models/codeformer.onnx` is present),
  and enlarges images under true 2K zoom headroom (`SMALL = 1200`, `LONGEST = 2560` locally; `720 / 1920` on CI) using
  `Real-ESRGAN x4` (`news/upscale_x4.onnx`).
"""
from functools import lru_cache
import math
import os
from pathlib import Path

from PIL import Image, ImageFilter, ImageStat

MODEL = Path(__file__).with_name("upscale_x4.onnx")
MODELS_DIR = Path(os.environ.get("NEWS_MODELS_DIR") or (Path.home() / ".cache" / "news-models"))
CODEFORMER_MODEL = MODELS_DIR / "codeformer.onnx"
SIDE = 540
SOFT = 12
_ON_CI = os.environ.get("GITHUB_ACTIONS") == "true"
SMALL = 680                         # Only super-resolve genuinely low-res archival images; keep 720p-4K grain natural
TARGET = 1360
LONGEST = 1920
STRETCH = 1.28
MIX = 0.38                          # Gentle 38% detail blend with Lanczos so textures never look waxy or plastic
TILE, PAD = 256, 12
LAPLACE = ImageFilter.Kernel((3, 3), (0, 1, 0, 1, -4, 1, 0, 1, 0), scale=1, offset=128)
WARNED = []


def _ort_providers(ort):
    from .rife import preload_cuda_ort
    return preload_cuda_ort(ort)


def sharp(image):
    """How crisp a picture is at the size the frame shows it: about 5 (soft) to 60+ (crisp)."""
    grey = image.convert("L")
    scale = SIDE / min(grey.size)
    grey = grey.resize((max(SIDE, round(grey.width * scale)), max(SIDE, round(grey.height * scale))),
                       Image.Resampling.BICUBIC)
    left, top = (grey.width - SIDE) // 2, (grey.height - SIDE) // 2
    return min(99, round(ImageStat.Stat(grey.crop((left, top, left + SIDE, top + SIDE)).filter(LAPLACE)).stddev[0]))


def lit(image):
    """Restore natural black/white dynamic range and gently lift dark archival shadows without shifting hue."""
    histogram = image.convert("L").histogram()
    total = sum(histogram)

    def level(share):
        running = 0
        for value, count in enumerate(histogram):
            running += count
            if running >= total * share:
                return value
        return 255

    low, middle, high = level(0.005), level(0.5), level(0.995)
    if high - low < 48:
        return image
    black, white = low * 0.7, 255 - (255 - high) * 0.7
    if white - black < 255 / STRETCH:
        centre = min(255 - 127.5 / STRETCH, max(127.5 / STRETCH, (black + white) / 2))
        black, white = centre - 127.5 / STRETCH, centre + 127.5 / STRETCH
    after = (middle - black) / max(1.0, white - black)
    gamma = 1.0
    if 0.02 < after < 0.36:
        gamma = max(0.82, math.log(0.40) / math.log(after))
    if black < 2 and white > 253 and gamma == 1.0:
        return image
    table = [round(255 * min(1.0, max(0.0, (value - black) / (white - black))) ** gamma) for value in range(256)]
    return image.point(table * len(image.getbands()))


@lru_cache(maxsize=1)
def session():
    import onnxruntime
    opts = onnxruntime.SessionOptions()
    opts.log_severity_level = 3
    threads = max(2, min(8, os.cpu_count() or 4))
    opts.intra_op_num_threads = threads
    opts.inter_op_num_threads = 1
    opts.graph_optimization_level = onnxruntime.GraphOptimizationLevel.ORT_ENABLE_ALL
    return onnxruntime.InferenceSession(str(MODEL), sess_options=opts, providers=_ort_providers(onnxruntime))


@lru_cache(maxsize=1)
def _codeformer_session():
    # Disabled by default to prevent waxy/plastic AI face hallucination on real photographs; opt-in via NEWS_ENABLE_CODEFORMER=1.
    if (_ON_CI
            or os.environ.get("NEWS_ENABLE_CODEFORMER") != "1"
            or os.environ.get("NEWS_DISABLE_CODEFORMER") == "1"
            or not CODEFORMER_MODEL.is_file()):
        return None
    try:
        import onnxruntime
        opts = onnxruntime.SessionOptions()
        opts.log_severity_level = 3
        opts.intra_op_num_threads = max(2, min(8, os.cpu_count() or 4))
        opts.inter_op_num_threads = 1
        opts.graph_optimization_level = onnxruntime.GraphOptimizationLevel.ORT_ENABLE_ALL
        return onnxruntime.InferenceSession(str(CODEFORMER_MODEL), sess_options=opts, providers=_ort_providers(onnxruntime))
    except Exception:
        return None


@lru_cache(maxsize=1)
def _face_blend_mask():
    import numpy as np
    yy, xx = np.mgrid[0:512, 0:512].astype(np.float32)
    rx = (xx - 256.0) / 220.0
    ry = (yy - 256.0) / 232.0
    r = np.sqrt(rx * rx + ry * ry)
    m = np.clip((1.0 - r) / 0.34, 0.0, 1.0)
    return (m * m * (3.0 - 2.0 * m))[..., None].astype(np.float32)


def restore_faces(image: Image.Image, fidelity: float = 0.78) -> Image.Image:
    """Restore historical/portrait eyes, nose & facial clarity with CodeFormer ONNX while preserving 100% likeness."""
    cf = _codeformer_session()
    if cf is None:
        return image
    try:
        import cv2
        import numpy as np
        from . import faces
        boxes = faces.main_faces(faces.find(image) or [])
        if not boxes:
            return image
        arr = np.asarray(image.convert("RGB"), dtype=np.float32).copy()
        ih, iw = arr.shape[:2]
        is_mono = float(np.mean(np.std(arr, axis=2))) < 3.5
        mask512 = _face_blend_mask()
        w_val = np.array(float(fidelity), dtype=np.float64)

        for bx0, by0, bx1, by1 in boxes[:4]:
            fw, fh = (bx1 - bx0) * iw, (by1 - by0) * ih
            if max(fw, fh) < 42 or max(fw, fh) > 540:
                continue  # skip tiny crowd specks and already razor-sharp studio macro portraits
            cx, cy = (bx0 + bx1) * 0.5 * iw, (by0 + by1) * 0.5 * ih
            half = round(max(fw, fh) * 0.88)
            x0, y0 = max(0, int(round(cx - half))), max(0, int(round(cy - half)))
            x1, y1 = min(iw, int(round(cx + half))), min(ih, int(round(cy + half)))
            if x1 - x0 < 36 or y1 - y0 < 36:
                continue
            crop = arr[y0:y1, x0:x1]
            crop512 = cv2.resize(crop, (512, 512), interpolation=cv2.INTER_CUBIC)
            inp = np.ascontiguousarray(((crop512 / 255.0 - 0.5) / 0.5).transpose(2, 0, 1)[None], dtype=np.float32)
            out512 = cf.run(None, {"x": inp, "w": w_val})[0][0].transpose(1, 2, 0)
            rest512 = np.clip((out512 + 1.0) * 0.5 * 255.0, 0.0, 255.0)
            if is_mono:
                lum = np.mean(rest512, axis=2, keepdims=True)
                rest512 = np.repeat(lum, 3, axis=2)
            blended512 = crop512 * (1.0 - mask512 * 0.82) + rest512 * (mask512 * 0.82)
            arr[y0:y1, x0:x1] = cv2.resize(blended512, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        return Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    except Exception:
        return image


def four_times(image):
    """Enlarge image 4x via Real-ESRGAN ONNX tile-by-tile with overlap padding."""
    import numpy as np
    model = session()
    pixels = np.asarray(image.convert("RGB"), dtype=np.float32) / 255
    height, width, _ = pixels.shape
    large = np.zeros((height * 4, width * 4, 3), dtype=np.float32)
    for top in range(0, height, TILE):
        for left in range(0, width, TILE):
            y0, x0 = max(0, top - PAD), max(0, left - PAD)
            y1, x1 = min(height, top + TILE + PAD), min(width, left + PAD + TILE)
            tile = np.ascontiguousarray(pixels[y0:y1, x0:x1].transpose(2, 0, 1)[None])
            made = model.run(None, {"input": tile})[0][0].transpose(1, 2, 0)
            rows, columns = (min(height, top + TILE) - top) * 4, (min(width, left + TILE) - left) * 4
            large[top * 4:top * 4 + rows, left * 4:left * 4 + columns] = \
                made[(top - y0) * 4:(top - y0) * 4 + rows, (left - x0) * 4:(left - x0) * 4 + columns]
    return Image.fromarray((np.clip(large, 0, 1) * 255 + 0.5).astype(np.uint8))


def finer(image):
    """Super-resolve genuinely small archival images (<1150px longest or <680px shortest) without over-processing HD photos."""
    factor = min(4.0, TARGET / min(image.size), LONGEST / max(image.size))
    if (min(image.size) >= SMALL and max(image.size) >= (960 if _ON_CI else 1150)) or factor < 1.22:
        return image
    size = (round(image.width * factor), round(image.height * factor))
    plain = image.resize(size, Image.Resampling.LANCZOS)
    try:
        model = four_times(image).resize(size, Image.Resampling.LANCZOS)
    except Exception as error:
        if not WARNED:
            print(f"warning: picture upscale off ({type(error).__name__}: {str(error)[:120]})")
            WARNED.append(True)
        return plain
    return Image.blend(plain, model, MIX)


def enhanced(image):
    """Tonal recovery (`lit`) -> Historical Face Restoration (`CodeFormer`) -> 2K Super-Resolution (`Real-ESRGAN`)."""
    out = lit(image)
    out = restore_faces(out)
    return finer(out)
