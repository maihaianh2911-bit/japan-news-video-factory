"""C++ Skia Japanese Typography & OpenCV Optical Motion-Blur Transitions (`Cinema Visual Engine v3.0`).

Provides:
1. Sub-pixel anti-aliased Japanese text rendering with round stroke joins (`kRound_Join` — eliminates spiky miter
   horns on complex Kanji strokes) via `skia-python` when installed, degrading seamlessly to 2x-supersampled Pillow.
2. Multi-tap C++ OpenCV Optical Zoom Motion-Blur & Directional Whip-Slide Motion-Blur transitions so rapid cuts feel
   like Premiere Pro / After Effects optical lens motion rather than stiff frame swaps.
"""
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    import skia as _skia
except Exception:
    _skia = None

try:
    import cv2 as _cv2
    import numpy as _np
except Exception:
    _cv2 = None
    _np = None


def has_skia() -> bool:
    return _skia is not None


def _hex_rgba(col, alpha: int = 255) -> tuple[int, int, int, int]:
    if isinstance(col, (tuple, list)):
        if len(col) == 4:
            return (int(col[0]), int(col[1]), int(col[2]), int(col[3]))
        return (int(col[0]), int(col[1]), int(col[2]), int(alpha))
    s = str(col or "#ffffff").lstrip("#")
    if len(s) == 6:
        return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), int(alpha))
    return (255, 255, 255, int(alpha))


@lru_cache(maxsize=24)
def _skia_typeface(font_path: str):
    if _skia is None or not font_path or not Path(font_path).is_file():
        return None
    try:
        return _skia.Typeface.MakeFromFile(str(font_path))
    except Exception:
        return None


def measure_text(text: str, font_path: str, size: int, pil_font=None) -> float:
    tf = _skia_typeface(str(font_path)) if font_path else None
    if tf is not None:
        font = _skia.Font(tf, float(size))
        font.setSubpixel(True)
        return float(font.measureText(text))
    if pil_font is not None:
        return float(pil_font.getlength(text))
    f = ImageFont.truetype(str(font_path), size)
    return float(f.getlength(text))


@lru_cache(maxsize=256)
def render_japanese_line_rgba(
    text: str,
    font_path: str,
    size: int,
    fill="#ffffff",
    stroke_fill="#080a0f",
    stroke_width: float = 6.0,
    shadow_blur: float = 8.0,
    shadow_offset: tuple[int, int] = (0, 4),
    shadow_alpha: int = 175,
    pad: int = 28,
) -> Image.Image:
    """Render a single Japanese line to a tight RGBA Image with round-join vector outline & soft optical shadow."""
    tf = _skia_typeface(str(font_path)) if font_path else None
    fr, fg, fb, fa = _hex_rgba(fill)
    sr, sg, sb, sa = _hex_rgba(stroke_fill)

    if tf is not None and _np is not None:
        font = _skia.Font(tf, float(size))
        font.setSubpixel(True)
        font.setEdging(_skia.Font.Edging.kSubpixelAntiAlias)
        adv = max(4.0, float(font.measureText(text)))
        metrics = font.getMetrics()
        ascent = abs(float(metrics.fAscent)) or (size * 0.88)
        descent = abs(float(metrics.fDescent)) or (size * 0.24)
        w = int(round(adv + pad * 2 + stroke_width * 2))
        h = int(round(ascent + descent + pad * 2 + stroke_width * 2))
        surface = _skia.Surface(w, h)
        canvas = surface.getCanvas()
        canvas.clear(_skia.Color4f(0, 0, 0, 0))
        x = float(pad + stroke_width)
        y = float(pad + stroke_width + ascent)

        if shadow_blur > 0 and shadow_alpha > 0:
            p_sh = _skia.Paint(AntiAlias=True)
            p_sh.setColor(_skia.Color(0, 0, 0, int(shadow_alpha)))
            p_sh.setImageFilter(_skia.ImageFilters.Blur(shadow_blur * 0.5, shadow_blur * 0.5))
            if stroke_width > 0:
                p_sh.setStyle(_skia.Paint.kStrokeAndFill_Style)
                p_sh.setStrokeWidth(float(stroke_width))
                p_sh.setStrokeJoin(_skia.Paint.kRound_Join)
            canvas.drawString(text, x + shadow_offset[0], y + shadow_offset[1], font, p_sh)

        if stroke_width > 0:
            p_st = _skia.Paint(AntiAlias=True)
            p_st.setStyle(_skia.Paint.kStroke_Style)
            p_st.setStrokeWidth(float(stroke_width) * 2.0)
            p_st.setStrokeJoin(_skia.Paint.kRound_Join)
            p_st.setStrokeCap(_skia.Paint.kRound_Cap)
            p_st.setColor(_skia.Color(sr, sg, sb, sa))
            canvas.drawString(text, x, y, font, p_st)

        p_fl = _skia.Paint(AntiAlias=True)
        p_fl.setStyle(_skia.Paint.kFill_Style)
        p_fl.setColor(_skia.Color(fr, fg, fb, fa))
        canvas.drawString(text, x, y, font, p_fl)

        arr = surface.makeImageSnapshot().toarray(colorType=_skia.kRGBA_8888_ColorType)
        return Image.fromarray(arr, "RGBA")

    # 2x supersampled Pillow fallback (Linux CI without skia-python)
    pil_f2 = ImageFont.truetype(str(font_path), size * 2) if Path(font_path).is_file() else ImageFont.load_default()
    adv2 = int(round(pil_f2.getlength(text)))
    w2 = max(16, adv2 + (pad + int(stroke_width)) * 4)
    h2 = max(16, int(size * 2.7) + (pad + int(stroke_width)) * 4)
    lay = Image.new("RGBA", (w2, h2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tx, ty = (pad + int(stroke_width)) * 2, (pad + int(stroke_width)) * 2
    if shadow_blur > 0 and shadow_alpha > 0:
        sh = Image.new("RGBA", (w2, h2), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text(
            (tx + shadow_offset[0] * 2, ty + shadow_offset[1] * 2),
            text, font=pil_f2, fill=(0, 0, 0, shadow_alpha),
            stroke_width=int(round(stroke_width * 2)), stroke_fill=(0, 0, 0, shadow_alpha),
        )
        sh = sh.filter(ImageFilter.GaussianBlur(max(1.0, shadow_blur)))
        lay = Image.alpha_composite(lay, sh)
        d = ImageDraw.Draw(lay)
    d.text(
        (tx, ty), text, font=pil_f2, fill=(fr, fg, fb, fa),
        stroke_width=int(round(stroke_width * 2)), stroke_fill=(sr, sg, sb, sa),
    )
    return lay.resize((w2 // 2, h2 // 2), Image.Resampling.LANCZOS)


def optical_zoom_transition(before: Image.Image, after: Image.Image, amount: float) -> Image.Image:
    """5-tap radial optical lens zoom-blur transition with highlight energy preservation (0% audio thud)."""
    u = max(0.0, min(1.0, float(amount)))
    step = u * u * (3.0 - 2.0 * u)
    if _cv2 is None or _np is None:
        return Image.blend(before, after, step)

    a0 = _np.asarray(before.convert("RGB"), dtype=_np.float32)
    a1 = _np.asarray(after.convert("RGB"), dtype=_np.float32)
    h, w = a0.shape[:2]
    cx, cy = w * 0.5, h * 0.5

    # Outgoing shot accelerates radially toward viewer with 5-tap motion streak
    acc0 = _np.zeros_like(a0)
    weights0 = (0.30, 0.24, 0.20, 0.15, 0.11)
    for idx, wt in enumerate(weights0):
        g = 1.0 + (0.14 + 0.085 * idx) * step
        m = _np.array([[g, 0.0, cx * (1.0 - g)], [0.0, g, cy * (1.0 - g)]], dtype=_np.float32)
        acc0 += _cv2.warpAffine(a0, m, (w, h), flags=_cv2.INTER_LINEAR, borderMode=_cv2.BORDER_REFLECT_101) * wt

    # Incoming shot settles smoothly from wide optical pull-in with decelerating blur
    rem = 1.0 - step
    acc1 = _np.zeros_like(a1)
    weights1 = (0.42, 0.33, 0.25)
    for idx, wt in enumerate(weights1):
        g = 1.0 + (0.16 + 0.05 * idx) * rem
        m = _np.array([[g, 0.0, cx * (1.0 - g)], [0.0, g, cy * (1.0 - g)]], dtype=_np.float32)
        acc1 += _cv2.warpAffine(a1, m, (w, h), flags=_cv2.INTER_LINEAR, borderMode=_cv2.BORDER_REFLECT_101) * wt

    mix = min(1.0, max(0.0, (u * 1.35) ** 1.15))
    blended = acc0 * (1.0 - mix) + acc1 * mix
    return Image.fromarray(_np.clip(blended + 0.5, 0, 255).astype(_np.uint8))


def optical_whip_slide(before: Image.Image, after: Image.Image, amount: float) -> Image.Image:
    """Directional horizontal whip-pan transition with velocity-proportional horizontal motion-blur kernel."""
    u = max(0.0, min(1.0, float(amount)))
    step = u * u * (3.0 - 2.0 * u)
    h, w = before.height, before.width
    shift = int(round(w * step))
    canvas = Image.new("RGB", (w, h))
    canvas.paste(before, (-shift, 0))
    canvas.paste(after, (w - shift, 0))
    if _cv2 is None or _np is None:
        return canvas
    # Velocity peaks at u = 0.5: 6u(1-u) in [0, 1.5]
    vel = 4.0 * u * (1.0 - u)
    k = int(round(1 + 36 * vel))
    if k <= 2:
        return canvas
    if k % 2 == 0:
        k += 1
    arr = _np.asarray(canvas, dtype=_np.uint8)
    kernel = _np.zeros((1, k), dtype=_np.float32)
    kernel[0, :] = 1.0 / k
    blurred = _cv2.filter2D(arr, -1, kernel, borderType=_cv2.BORDER_REFLECT_101)
    return Image.fromarray(blurred)
