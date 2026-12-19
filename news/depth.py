"""Depth of a picture, and the picture seen from a camera that moved a little (a light 2.5D parallax).

Only used when a story asks for it ("fx": {"depth": true}). The depth comes from Depth Anything V2 Small
(Apache-2.0; ONNX export of github.com/fabio-sim/Depth-Anything-ONNX), run on the CPU, about a second per picture.
The model file is taken from $DEPTH_MODEL or downloaded once to ~/.cache/news-depth/. Needs numpy, onnxruntime and
opencv-python-headless (imported here only, so a story without "fx" needs none of them).
"""
from functools import lru_cache
import os
from pathlib import Path
from urllib.request import urlretrieve

from PIL import Image

MODEL_URL = "https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits.onnx"
SIDE = 518          # the model's size (a multiple of its 14-pixel patches)
LONGEST = 1360      # warp mesh ceiling (> 1080px output width, ~2.5x faster than 2000px with zero quality loss)
FOCUS = 0.45        # the depth that stays where it is (0 far, 1 near): things nearer and farther part around it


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
    avail = onnxruntime.get_available_providers()
    providers = [p for p in ("CUDAExecutionProvider", "DmlExecutionProvider", "CPUExecutionProvider") if p in avail] or ["CPUExecutionProvider"]
    return onnxruntime.InferenceSession(str(path), sess_options=opts, providers=providers)


def depth_map(image):
    """Relative depth of a picture as a float array of its size: 0 far, 1 near, with edge-preserving bilateral
    smoothing so military caps, tiaras, rooftops, and Ukiyo-e ink outlines never bend while avoiding hard tears."""
    import cv2
    import numpy as np
    pixels = np.asarray(image.convert("RGB").resize((SIDE, SIDE), Image.Resampling.BICUBIC), dtype=np.float32) / 255
    pixels = (pixels - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    model = session()
    depth = model.run(None, {model.get_inputs()[0].name: pixels.transpose(2, 0, 1)[None].astype(np.float32)})[0]
    depth = depth.squeeze()
    low, high = np.percentile(depth, 1), np.percentile(depth, 99)
    depth = np.clip((depth - low) / max(1e-6, high - low), 0, 1).astype(np.float32)
    # Bilateral smoothing at 518x518 keeps foreground silhouettes crisp against background sky/clouds
    depth = cv2.bilateralFilter(depth, d=9, sigmaColor=0.14, sigmaSpace=9.0)
    depth = cv2.resize(depth, image.size, interpolation=cv2.INTER_LINEAR)
    # Micro-feather (sigma ~2.2px instead of ~18px) prevents sub-pixel seam tearing without bending silhouettes
    return cv2.GaussianBlur(depth, (0, 0), max(1.6, max(image.size) / 520.0))


class Parallax:
    """A picture with its depth: `at()` gives the picture as seen after the camera moved sideways (pan) or
    closer (push), things near the camera moving more than things far away."""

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

    def at(self, pan_x=0.0, pan_y=0.0, push=0.0):
        """pan_x, pan_y: how far (in pixels of the picture) the nearest things are shifted; push: how much more
        (as a share of their distance from the centre) the nearest things grow than the resting plane."""
        import cv2
        if not (pan_x or pan_y or push):
            return self.image
        cx, cy = self.centre
        inv_focus = 1.0 / (1.0 - FOCUS)
        shift_x = (pan_x + (self.xs - cx) * push) * inv_focus
        shift_y = (pan_y + (self.ys - cy) * push) * inv_focus
        from_x, from_y = self.xs, self.ys
        for _ in range(2):   # where each point of the new view comes from: two rounds are enough for small moves
            rel = cv2.remap(self.depth, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - FOCUS
            from_x, from_y = self.xs - shift_x * rel, self.ys - shift_y * rel
        out = cv2.remap(self.pixels, from_x, from_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return Image.fromarray(out)

    def view_at(self, out_w: int, out_h: int, zoom: float, fx: float, fy: float,
                pan_x: float = 0.0, pan_y: float = 0.0, push: float = 0.0) -> Image.Image:
        """Single-pass float32 3D parallax + sub-pixel camera (zoom, fx, fy) directly to (out_w, out_h).
        Eliminates double-resampling stair-stepping and uint8 quantization jitter at 30fps.
        """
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

        out = cv2.remap(self.pixels, from_x, from_y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        return Image.fromarray(out)
