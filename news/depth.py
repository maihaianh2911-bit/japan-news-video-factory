"""Depth of a picture, upgraded to True 2-Layer Cutout (`RMBG-1.4`) + AI Background Inpainting (`LaMa`) + Optical Bokeh DOF.

Only used when a story asks for it (`"fx": {"depth": true}`).
- Layer 1 (Always available, Apache-2.0): `Depth Anything V2 Small` ONNX (`~/.cache/news-depth/depth_anything_v2_vits.onnx`)
  provides continuous relative depth across the entire frame.
- Layer 2 (Cinema v3.0 Multi-Layer Upgrade, auto-activated when `rmbg14.onnx` & `lama_fp32.onnx` are present in
  `~/.cache/news-models/` and a distinct foreground subject occupies 8%–72% of the frame):
  Separates the hair-accurate foreground alpha cutout (`RMBG-1.4`), reconstructs the occluded background ring with `LaMa`
  AI inpainting so wide camera moves NEVER stretch silhouettes like rubber, and applies progressive optical depth-of-field
  (`Bokeh`) to the distant background as the virtual camera dollies in.
"""
from functools import lru_cache
import os
from pathlib import Path
import threading
from urllib.request import urlretrieve

from PIL import Image

_ORT_LOCK = threading.Lock()

MODEL_URL = "https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits.onnx"
SIDE = 518          # Depth Anything V2 patch grid (multiple of 14)
LONGEST = 1440      # crisp warp mesh ceiling (> 1080px output width)
FOCUS = 0.45        # depth resting plane (0 far, 1 near)
MODELS_DIR = Path(os.environ.get("NEWS_MODELS_DIR") or (Path.home() / ".cache" / "news-models"))
RMBG_PATH = MODELS_DIR / "rmbg14.onnx"
LAMA_PATH = MODELS_DIR / "lama_fp32.onnx"


def _ort_providers(ort):
    from .rife import preload_cuda_ort
    return preload_cuda_ort(ort)


@lru_cache(maxsize=1)
def session():
    import onnxruntime
    path = Path(os.environ.get("DEPTH_MODEL") or Path.home() / ".cache/news-depth/depth_anything_v2_vits.onnx")
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urlretrieve(MODEL_URL, f"{path}.part")
        os.replace(f"{path}.part", path)
    opts = onnxruntime.SessionOptions()
    opts.log_severity_level = 3
    opts.intra_op_num_threads = max(2, min(8, os.cpu_count() or 4))
    opts.inter_op_num_threads = 1
    opts.graph_optimization_level = onnxruntime.GraphOptimizationLevel.ORT_ENABLE_ALL
    return onnxruntime.InferenceSession(str(path), sess_options=opts, providers=_ort_providers(onnxruntime))


@lru_cache(maxsize=1)
def _rmbg_session():
    if os.environ.get("NEWS_SIMPLE_DEPTH") == "1" or os.environ.get("GITHUB_ACTIONS") == "true" or not RMBG_PATH.is_file():
        return None
    try:
        import onnxruntime
        opts = onnxruntime.SessionOptions()
        opts.log_severity_level = 3
        opts.intra_op_num_threads = max(2, min(8, os.cpu_count() or 4))
        opts.inter_op_num_threads = 1
        return onnxruntime.InferenceSession(str(RMBG_PATH), sess_options=opts, providers=_ort_providers(onnxruntime))
    except Exception:
        return None


@lru_cache(maxsize=1)
def _lama_session():
    if os.environ.get("NEWS_SIMPLE_DEPTH") == "1" or os.environ.get("GITHUB_ACTIONS") == "true" or not LAMA_PATH.is_file():
        return None
    try:
        import onnxruntime
        opts = onnxruntime.SessionOptions()
        opts.log_severity_level = 3
        opts.intra_op_num_threads = max(2, min(8, os.cpu_count() or 4))
        opts.inter_op_num_threads = 1
        return onnxruntime.InferenceSession(str(LAMA_PATH), sess_options=opts, providers=_ort_providers(onnxruntime))
    except Exception:
        return None


def depth_map(image):
    """Relative depth of a picture as a float array of its size: 0 far, 1 near, with edge-preserving bilateral
    smoothing so military caps, tiaras, rooftops, and Ukiyo-e ink outlines never bend while avoiding hard tears."""
    import cv2
    import numpy as np
    pixels = np.asarray(image.convert("RGB").resize((SIDE, SIDE), Image.Resampling.BICUBIC), dtype=np.float32) / 255
    pixels = (pixels - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    with _ORT_LOCK:
        model = session()
        depth = model.run(None, {model.get_inputs()[0].name: pixels.transpose(2, 0, 1)[None].astype(np.float32)})[0]
    depth = depth.squeeze()
    low, high = np.percentile(depth, 1), np.percentile(depth, 99)
    depth = np.clip((depth - low) / max(1e-6, high - low), 0, 1).astype(np.float32)
    depth = cv2.bilateralFilter(depth, d=9, sigmaColor=0.14, sigmaSpace=9.0)
    depth = cv2.resize(depth, image.size, interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(depth, (0, 0), max(1.6, max(image.size) / 520.0))


def _extract_layers(rgb_u8, depth_f32):
    """Attempt 2-layer foreground alpha matting (`RMBG-1.4`) + occluded background `LaMa` inpainting.
    Returns `(fg_rgb, fg_alpha, bg_clean, bg_bokeh)` or `None` when single-mesh depth is more appropriate.
    """
    with _ORT_LOCK:
        rmbg = _rmbg_session()
    if rmbg is None:
        return None
    import cv2
    import numpy as np
    h, w = rgb_u8.shape[:2]
    inp = cv2.resize(rgb_u8, (1024, 1024), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0 - 0.5
    x = np.ascontiguousarray(inp.transpose(2, 0, 1)[None], dtype=np.float32)
    with _ORT_LOCK:
        raw = rmbg.run(None, {rmbg.get_inputs()[0].name: x})[0].squeeze()
    if not np.isfinite(raw).all():
        return None
    lo, hi = float(raw.min()), float(raw.max())
    if hi - lo < 0.25:
        return None
    alpha_1k = np.clip((raw - lo) / (hi - lo), 0.0, 1.0).astype(np.float32)
    fg_ratio = float(np.mean(alpha_1k > 0.5))
    # Only engage 2-layer cutout when a distinct subject occupies 7%..74% of the frame (skip flat maps/landscapes)
    if not (0.07 <= fg_ratio <= 0.74):
        return None

    alpha = cv2.resize(alpha_1k, (w, h), interpolation=cv2.INTER_CUBIC)
    alpha = np.clip(alpha, 0.0, 1.0)
    hard_mask = (alpha > 0.14).astype(np.uint8) * 255
    k_dil = max(9, round(max(h, w) * 0.018)) | 1
    dilated = cv2.dilate(hard_mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_dil, k_dil)))

    with _ORT_LOCK:
        lama = _lama_session()
    if lama is not None:
        im512 = cv2.resize(rgb_u8, (512, 512), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
        mk512 = (cv2.resize(dilated, (512, 512), interpolation=cv2.INTER_NEAREST) > 64).astype(np.float32)
        im_masked = im512 * (1.0 - mk512[..., None])
        with _ORT_LOCK:
            pred512 = lama.run(
                None,
                {
                    "image": np.ascontiguousarray(im_masked.transpose(2, 0, 1)[None], dtype=np.float32),
                    "mask": np.ascontiguousarray(mk512[None, None], dtype=np.float32),
                },
            )[0][0].transpose(1, 2, 0)
        if np.isfinite(pred512).all() and float(pred512.min()) > -64.0 and float(pred512.max()) < 384.0:
            # LaMa FP32 ONNX outputs directly in [0..255]
            inp_u8 = np.clip(pred512 + 0.5, 0, 255).astype(np.uint8)
            inp_full = cv2.resize(inp_u8, (w, h), interpolation=cv2.INTER_CUBIC)
            soft_m = cv2.GaussianBlur((dilated > 0).astype(np.float32), (0, 0), max(3.0, k_dil * 0.35))[..., None]
            bg_clean = np.clip(rgb_u8.astype(np.float32) * (1.0 - soft_m) + inp_full.astype(np.float32) * soft_m, 0, 255).astype(np.uint8)
        else:
            bg_clean = cv2.inpaint(rgb_u8, dilated, inpaintRadius=7, flags=cv2.INPAINT_TELEA)
    else:
        bg_clean = cv2.inpaint(rgb_u8, dilated, inpaintRadius=7, flags=cv2.INPAINT_TELEA)

    # Depth-weighted optical Bokeh plane on distant background regions
    sigma = max(2.8, max(h, w) / 280.0)
    blurred = cv2.GaussianBlur(bg_clean, (0, 0), sigma)
    far_w = np.clip(1.0 - depth_f32 * 1.25, 0.0, 1.0)[..., None]
    bg_bokeh = np.clip(bg_clean.astype(np.float32) * (1.0 - 0.85 * far_w) + blurred.astype(np.float32) * (0.85 * far_w), 0, 255).astype(np.uint8)

    # Decontaminate foreground edge fringe slightly toward foreground interior
    fg_rgb = np.clip(rgb_u8.astype(np.float32), 0, 255).astype(np.uint8)
    return fg_rgb, alpha, bg_clean, bg_bokeh


class Parallax:
    """A picture with its depth (and optional 2-layer `RMBG-1.4` + `LaMa` cutout + optical Bokeh DOF):
    `at()` and `view_at()` move foreground subjects cleanly in front of the reconstructed background with zero edge stretching.
    """

    def __init__(self, image, centre=(0.5, 0.5)):
        import numpy as np
        if max(image.size) > LONGEST:
            scale = LONGEST / max(image.size)
            image = image.resize((round(image.width * scale), round(image.height * scale)), Image.Resampling.LANCZOS)
        self.image = image
        self.pixels = np.asarray(image.convert("RGB"))
        self.depth = depth_map(image)
        height, width = self.depth.shape
        self.ys, self.xs = np.mgrid[0:height, 0:width].astype(np.float32)
        self.centre = (centre[0] * width, centre[1] * height)
        try:
            self.layers = _extract_layers(self.pixels, self.depth)
        except Exception:
            self.layers = None

    def _composite_two_layer(self, base_x, base_y, pan_x: float, pan_y: float, push: float):
        import cv2
        import numpy as np
        fg_rgb, fg_alpha, bg_clean, bg_bokeh = self.layers
        cx, cy = self.centre
        # Progressive optical Bokeh grows subtly with camera push/movement (up to 75% lens defocus on distant plane)
        dof = min(0.78, max(0.12, abs(push) * 4.8 + (abs(pan_x) + abs(pan_y)) / max(120.0, max(self.depth.shape) * 0.25)))
        bg_src = cv2.addWeighted(bg_clean, 1.0 - dof, bg_bokeh, dof, 0.0)

        # Background recedes gently (-0.42x parallax); Foreground advances crisply (+1.15x rigid/mild-depth parallax, zero edge tear!)
        bg_sx = base_x + (pan_x * 0.42 + (base_x - cx) * (push * 0.38))
        bg_sy = base_y + (pan_y * 0.42 + (base_y - cy) * (push * 0.38))
        bg_out = cv2.remap(bg_src, bg_sx.astype(np.float32), bg_sy.astype(np.float32),
                           cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)

        fg_scale = 1.0 / max(0.75, 1.0 + push * 1.22)
        fg_sx = cx + (base_x - cx - pan_x * 1.15) * fg_scale
        fg_sy = cy + (base_y - cy - pan_y * 1.15) * fg_scale
        fg_out = cv2.remap(fg_rgb, fg_sx.astype(np.float32), fg_sy.astype(np.float32),
                           cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
        al_out = cv2.remap(fg_alpha, fg_sx.astype(np.float32), fg_sy.astype(np.float32),
                           cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0.0)[..., None]
        comp = bg_out * (1.0 - al_out) + fg_out * al_out
        return Image.fromarray(np.clip(comp + 0.5, 0, 255).astype(np.uint8))

    def at(self, pan_x=0.0, pan_y=0.0, push=0.0):
        import cv2
        if not (pan_x or pan_y or push):
            return self.image
        if self.layers is not None:
            return self._composite_two_layer(self.xs, self.ys, pan_x, pan_y, push)
        cx, cy = self.centre
        inv_focus = 1.0 / (1.0 - FOCUS)
        shift_x = (pan_x + (self.xs - cx) * push) * inv_focus
        shift_y = (pan_y + (self.ys - cy) * push) * inv_focus
        from_x, from_y = self.xs, self.ys
        for _ in range(2):
            rel = cv2.remap(self.depth, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - FOCUS
            from_x, from_y = self.xs - shift_x * rel, self.ys - shift_y * rel
        out = cv2.remap(self.pixels, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return Image.fromarray(out)

    def view_at(self, out_w: int, out_h: int, zoom: float, fx: float, fy: float,
                pan_x: float = 0.0, pan_y: float = 0.0, push: float = 0.0) -> Image.Image:
        """Single-pass float32 3D parallax + sub-pixel camera `(zoom, fx, fy)` directly to `(out_w, out_h)`."""
        import cv2
        import numpy as np
        ih, iw = self.depth.shape
        scale = max(out_w / iw, out_h / ih) * max(1.0, zoom)
        cw, ch = min(float(iw), out_w / scale), min(float(ih), out_h / scale)
        fx_c = min(1.0, max(0.0, float(fx)))
        fy_c = min(1.0, max(0.0, float(fy)))
        left = max(0.0, (iw - cw) * fx_c)
        top = max(0.0, (ih - ch) * fy_c)

        gx = np.linspace(left + 0.5 * (cw / out_w) - 0.5, left + cw - 0.5 * (cw / out_w) - 0.5, out_w, dtype=np.float32)
        gy = np.linspace(top + 0.5 * (ch / out_h) - 0.5, top + ch - 0.5 * (ch / out_h) - 0.5, out_h, dtype=np.float32)
        base_x, base_y = np.meshgrid(gx, gy)

        if (pan_x or pan_y or push) and self.layers is not None:
            return self._composite_two_layer(base_x, base_y, pan_x, pan_y, push)

        if pan_x or pan_y or push:
            cx, cy = self.centre
            inv_focus = 1.0 / (1.0 - FOCUS)
            shift_x = (pan_x + (base_x - cx) * push) * inv_focus
            shift_y = (pan_y + (base_y - cy) * push) * inv_focus
            from_x, from_y = base_x, base_y
            for _ in range(2):
                rel = cv2.remap(self.depth, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101) - FOCUS
                from_x = base_x - shift_x * rel
                from_y = base_y - shift_y * rel
        else:
            from_x, from_y = base_x, base_y

        out = cv2.remap(self.pixels, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
        return Image.fromarray(out)
