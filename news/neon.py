"""Channel 13 ("neon"): Adult Psychology & Relationships — Starry Stage + 2x Neon Stickman Metaphor Renderer.

Features:
- Seamless borderless night-sky stage band (`y=470..1210`, `floor=1083`) with subtle dust-like stars & glowing horizon.
- 2x-supersampled anti-aliased neon stickman actors (`Amber` & `Cyan`), crisp unblurred speech bubble pills, and huge
  breathable 2–6 character `Shippori Mincho` neon stage keywords with delicate translucent red-pink strikethrough.
- 10 expressive built-in 2-person psychological metaphor acts (`crossed_bubble`, `wall_drift`, `blocks_shatter`,
  `closed_door`, `house_compare`, `locked_chest`, `silent_rain`, `spotlight_others`, `thaw_bridge`, `warm_thankyou`).
- Progressive character-by-character subtitle reveal synced to exact VOICEVOX mora timing (`Caption.marks`), locked to
  each character's centered position so text glides in smoothly as spoken without horizontal shifting.
- Loud broadcast audio normalization (`-14.0 LUFS`, `amix=normalize=0`, `mean_volume ~ -15.4 dB`).
"""
from functools import lru_cache
import math
from pathlib import Path
import random
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
STAGE_TOP, STAGE_BOT, FLOOR_Y = 470, 1210, 1083
SH = STAGE_BOT - STAGE_TOP
FY = FLOOR_Y - STAGE_TOP

SANS_BOLD_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_REG_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
MINCHO_BOLD_PATH = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"

AMBER = (255, 178, 72)
CYAN = (78, 224, 236)
CRIMSON = (255, 88, 112)
GOLD = (246, 198, 88)
SOFT_WHITE = (232, 238, 248)

ACTS = (
    "crossed_bubble",
    "wall_drift",
    "blocks_shatter",
    "closed_door",
    "house_compare",
    "locked_chest",
    "silent_rain",
    "spotlight_others",
    "thaw_bridge",
    "warm_thankyou",
)

DEFAULT_PALETTES = (
    (36, 13, 21),   # deep burgundy
    (39, 27, 11),   # warm bronze
    (8, 14, 38),    # midnight navy
    (13, 30, 36),   # deep slate teal
    (28, 14, 38),   # night plum
    (14, 28, 22),   # quiet forest
)

_RNG = random.Random(20261214)
STARS = [
    (_RNG.uniform(28, W - 28), _RNG.uniform(26, FY - 28),
     _RNG.uniform(0.8, 1.8), _RNG.uniform(0.0, 6.28), _RNG.uniform(1.1, 2.4),
     _RNG.uniform(0.28, 0.72))
    for _ in range(46)
]


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def hex_rgb(color, default=(36, 13, 21)):
    if isinstance(color, (list, tuple)) and len(color) >= 3:
        return (int(color[0]), int(color[1]), int(color[2]))
    if isinstance(color, str) and color.startswith("#") and len(color) == 7:
        return (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))
    return default


@lru_cache(maxsize=32)
def font_sans_bold(size: int):
    if Path(SANS_BOLD_PATH).exists():
        return ImageFont.truetype(SANS_BOLD_PATH, size, index=0)
    from . import render as R
    return R.face_of("Sans", size, True)


@lru_cache(maxsize=32)
def font_sans_reg(size: int):
    if Path(SANS_REG_PATH).exists():
        return ImageFont.truetype(SANS_REG_PATH, size, index=0)
    from . import render as R
    return R.face_of("Sans", size, False)


@lru_cache(maxsize=32)
def font_mincho(size: int):
    if MINCHO_BOLD_PATH.exists():
        return ImageFont.truetype(str(MINCHO_BOLD_PATH), size)
    from . import render as R
    return R.face_of("Serif", size, True)


def fast_bloom_stage(layer_im: Image.Image, r_wide: float, r_tight: float) -> Image.Image:
    sw, sh = W // 3, SH // 3
    small = layer_im.resize((sw, sh), Image.Resampling.BILINEAR)
    w_im = small.filter(ImageFilter.GaussianBlur(radius=max(1.0, r_wide / 3.0))).resize((W, SH), Image.Resampling.BILINEAR)
    t_im = small.filter(ImageFilter.GaussianBlur(radius=max(0.7, r_tight / 3.0))).resize((W, SH), Image.Resampling.BILINEAR)
    return Image.alpha_composite(w_im, t_im)


@lru_cache(maxsize=16)
def _base_stage_gradient(bg_rgb: tuple[int, int, int]) -> Image.Image:
    ys = np.arange(SH, dtype=np.float32)
    above = ys < FY
    u_above = ys / max(1.0, float(FY))
    u_below = (ys - FY) / max(1.0, float(SH - FY))
    mult = np.where(above, 0.74 + 0.44 * (u_above ** 1.15), 0.90 - 0.58 * u_below)[:, None]

    arr = np.zeros((SH, W, 4), dtype=np.uint8)
    arr[..., 3] = 255
    for c in range(3):
        arr[:, :, c] = np.clip(bg_rgb[c] * mult, 0, 255).astype(np.uint8)

    im = Image.fromarray(arr, mode="RGBA")
    hr = min(255, int(bg_rgb[0] * 2.6 + 82))
    hg = min(255, int(bg_rgb[1] * 2.6 + 76))
    hb = min(255, int(bg_rgb[2] * 2.6 + 82))
    fg_layer = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
    fg = ImageDraw.Draw(fg_layer, "RGBA")
    fg.line((0, FY, W, FY), fill=(hr, hg, hb, 155), width=6)
    im = Image.alpha_composite(im, fast_bloom_stage(fg_layer, 16, 5))
    d = ImageDraw.Draw(im, "RGBA")
    d.line((0, FY, W, FY), fill=(min(255, hr + 48), min(255, hg + 48), min(255, hb + 48), 195), width=2)
    return im


def make_stage_band(bg_rgb: tuple[int, int, int], t_sec: float) -> Image.Image:
    im = _base_stage_gradient(bg_rgb).copy()
    d = ImageDraw.Draw(im, "RGBA")
    for sx, sy, sr, phase, spd, max_op in STARS:
        tw = (0.35 + 0.65 * (0.5 + 0.5 * math.sin(t_sec * spd + phase))) * max_op
        a = int(165 * tw)
        d.ellipse((sx - sr, sy - sr, sx + sr, sy + sr), fill=(255, 244, 226, a))
    return im


class StageNeon:
    """2x supersampled anti-aliased neon tubing inside the 1080x740 stage band."""

    def __init__(self, color_rgb, alpha=1.0):
        self.color = color_rgb
        self.alpha = clamp(alpha)
        self.aura = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
        self.core2x = Image.new("RGBA", (W * 2, SH * 2), (0, 0, 0, 0))
        self.da = ImageDraw.Draw(self.aura, "RGBA")
        self.dc = ImageDraw.Draw(self.core2x, "RGBA")
        r, g, b = color_rgb
        self.c_aura = (r, g, b, int(235 * self.alpha))
        self.c_core = (
            int(r * 0.24 + 255 * 0.76),
            int(g * 0.24 + 255 * 0.76),
            int(b * 0.24 + 255 * 0.76),
            int(255 * self.alpha),
        )

    def line(self, pts, w=3.6):
        self.da.line(pts, fill=self.c_aura, width=int(round(w + 5)), joint="curve")
        pts2 = [(p[0] * 2.0, p[1] * 2.0) for p in pts]
        self.dc.line(pts2, fill=self.c_core, width=max(2, int(round(w * 2.0))), joint="curve")

    def circle(self, cx, cy, r, w=3.6):
        self.da.ellipse((cx - r, cy - r, cx + r, cy + r), outline=self.c_aura, width=int(round(w + 5)))
        self.dc.ellipse(((cx - r) * 2, (cy - r) * 2, (cx + r) * 2, (cy + r) * 2),
                        outline=self.c_core, width=max(2, int(round(w * 2.0))))

    def arc(self, box, start, end, w=3.2):
        self.da.arc(box, start=start, end=end, fill=self.c_aura, width=int(round(w + 4)))
        b2 = (box[0] * 2, box[1] * 2, box[2] * 2, box[3] * 2)
        self.dc.arc(b2, start=start, end=end, fill=self.c_core, width=max(2, int(round(w * 2.0))))

    def round_rect(self, box, radius=9, w=3.2, fill_rgba=None):
        self.da.rounded_rectangle(box, radius=radius, outline=self.c_aura, width=int(round(w + 4)))
        b2 = (box[0] * 2, box[1] * 2, box[2] * 2, box[3] * 2)
        self.dc.rounded_rectangle(b2, radius=radius * 2, fill=fill_rgba, outline=self.c_core, width=max(2, int(round(w * 2.0))))

    def composite_onto(self, stage: Image.Image, wide_blur=15, tight_blur=4.5) -> Image.Image:
        if self.alpha <= 0.01:
            return stage
        bb = self.aura.getbbox()
        if not bb:
            return stage
        pad = 42
        x0 = max(0, (bb[0] - pad) & ~1)
        y0 = max(0, (bb[1] - pad) & ~1)
        x1 = min(W, ((bb[2] + pad + 1) & ~1))
        y1 = min(SH, ((bb[3] + pad + 1) & ~1))
        bw, bh = x1 - x0, y1 - y0
        if bw <= 4 or bh <= 4:
            return stage
        sub_aura = self.aura.crop((x0, y0, x1, y1))
        sw, sh = max(2, bw // 3), max(2, bh // 3)
        small = sub_aura.resize((sw, sh), Image.Resampling.BILINEAR)
        w_im = small.filter(ImageFilter.GaussianBlur(radius=max(1.0, wide_blur / 3.0))).resize((bw, bh), Image.Resampling.BILINEAR)
        t_im = small.filter(ImageFilter.GaussianBlur(radius=max(0.7, tight_blur / 3.0))).resize((bw, bh), Image.Resampling.BILINEAR)
        bloom = Image.alpha_composite(w_im, t_im)
        core1x = self.core2x.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).resize((bw, bh), Image.Resampling.BILINEAR)
        patch = Image.alpha_composite(bloom, core1x)
        stage.alpha_composite(patch, (x0, y0))
        return stage


def draw_speech_pill(stage: Image.Image, cx: float, cy: float, text: str,
                     border_rgb=SOFT_WHITE, alpha=1.0) -> Image.Image:
    if alpha <= 0.02 or not text:
        return stage
    f = font_sans_reg(34)
    dummy = ImageDraw.Draw(stage)
    bb = dummy.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    px, py = 24, 13
    cx = max(tw / 2 + px + 24, min(W - tw / 2 - px - 24, cx))
    box = (cx - tw / 2 - px, cy - th / 2 - py, cx + tw / 2 + px, cy + th / 2 + py)

    sn = StageNeon(border_rgb, alpha=alpha * 0.92)
    sn.round_rect(box, radius=11, w=2.8, fill_rgba=(10, 14, 24, int(228 * alpha)))
    stage = sn.composite_onto(stage, wide_blur=9, tight_blur=2.5)

    txt_layer = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
    dt = ImageDraw.Draw(txt_layer, "RGBA")
    dt.text((cx, cy - 1), text, font=f, fill=(248, 250, 255, int(255 * alpha)), anchor="mm",
            stroke_width=1, stroke_fill=(248, 250, 255, int(135 * alpha)))
    return Image.alpha_composite(stage, txt_layer)


@lru_cache(maxsize=32)
def _keyword_layers(word: str, color_rgb: tuple[int, int, int]) -> tuple[Image.Image, Image.Image, tuple]:
    size = 144 if len(word) <= 2 else 128 if len(word) <= 5 else 116 if len(word) <= 6 else 98
    f = font_mincho(size)
    glow_l = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
    core_l = Image.new("RGBA", (W, SH), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow_l, "RGBA")
    dc = ImageDraw.Draw(core_l, "RGBA")
    r, g, b = color_rgb
    dg.text((W / 2, 172), word, font=f, fill=(r, g, b, 230), anchor="mm",
            stroke_width=6, stroke_fill=(r, g, b, 180))
    core_col = (int(r * 0.18 + 255 * 0.82), int(g * 0.18 + 255 * 0.82), int(b * 0.18 + 255 * 0.82), 255)
    dc.text((W / 2, 172), word, font=f, fill=core_col, anchor="mm")
    bbox = dc.textbbox((W / 2, 172), word, font=f, anchor="mm")
    return fast_bloom_stage(glow_l, 24, 7), core_l, bbox


def draw_stage_keyword(stage: Image.Image, word: str, color_rgb, strike_prog=0.0, alpha=1.0) -> Image.Image:
    if alpha <= 0.01 or not word:
        return stage
    bloom, core, bbox = _keyword_layers(word, color_rgb)
    if alpha < 0.99:
        b_copy = bloom.copy()
        b_copy.putalpha(b_copy.getchannel("A").point(lambda v: int(v * alpha)))
        c_copy = core.copy()
        c_copy.putalpha(c_copy.getchannel("A").point(lambda v: int(v * alpha)))
        stage = Image.alpha_composite(stage, b_copy)
        stage = Image.alpha_composite(stage, c_copy)
    else:
        stage = Image.alpha_composite(stage, bloom)
        stage = Image.alpha_composite(stage, core)

    if strike_prog > 0.01:
        sn = StageNeon((255, 86, 110), alpha=alpha * 0.76)
        x0 = bbox[0] - 14
        x1 = lerp(x0, bbox[2] + 14, ease(strike_prog))
        sy = (bbox[1] + bbox[3]) / 2.0 + 3
        sn.line([(x0, sy), (x1, sy)], w=2.6)
        stage = sn.composite_onto(stage, wide_blur=10, tight_blur=2.5)
    return stage


def draw_stickman(sn: StageNeon, x: float, floor_local: float, facing=1, scale=1.0, bow_deg=0.0,
                  seated=False, arm_pose="rest", walk_phase=0.0):
    head_r = 20.5 * scale
    torso_len = 75 * scale
    leg_len = 65 * scale

    if not seated:
        hip_x, hip_y = x, floor_local - leg_len
        stride = math.sin(walk_phase) * 15 * scale if walk_phase else 0.0
        sn.line([(hip_x, hip_y), (hip_x - 13.5 * scale + stride, floor_local)], w=3.5)
        sn.line([(hip_x, hip_y), (hip_x + 13.5 * scale - stride, floor_local)], w=3.5)
    else:
        seat_y = floor_local - 42 * scale
        hip_x, hip_y = x - facing * 10 * scale, seat_y - 3 * scale
        knee_x, knee_y = hip_x + facing * 33 * scale, seat_y
        sn.line([(hip_x, hip_y), (knee_x, knee_y), (knee_x, floor_local)], w=3.5)

    rad = math.radians(bow_deg) * facing
    mid_x = hip_x + math.sin(rad * 0.45) * (torso_len * 0.5)
    mid_y = hip_y - math.cos(rad * 0.45) * (torso_len * 0.5)
    neck_x = mid_x + math.sin(rad) * (torso_len * 0.5)
    neck_y = mid_y - math.cos(rad) * (torso_len * 0.5)
    sn.line([(hip_x, hip_y), (mid_x, mid_y), (neck_x, neck_y)], w=3.5)

    head_cx = neck_x + math.sin(rad * 1.15) * (head_r + 5.5 * scale)
    head_cy = neck_y - math.cos(rad * 1.15) * (head_r + 5.5 * scale)
    sn.circle(head_cx, head_cy, head_r, w=3.5)

    sh_x = lerp(mid_x, neck_x, 0.76)
    sh_y = lerp(mid_y, neck_y, 0.76)

    if arm_pose == "rest":
        sn.line([(sh_x, sh_y), (sh_x - 15 * scale, sh_y + 45 * scale)], w=3.3)
        sn.line([(sh_x, sh_y), (sh_x + 15 * scale, sh_y + 45 * scale)], w=3.3)
    elif arm_pose == "hold":
        hx, hy = sh_x + facing * 31 * scale, sh_y + 23 * scale
        sn.line([(sh_x, sh_y), (sh_x + facing * 15 * scale, sh_y + 29 * scale), (hx, hy)], w=3.3)
        sn.line([(sh_x, sh_y), (sh_x - facing * 12 * scale, sh_y + 43 * scale)], w=3.3)
        c0, c1 = min(hx, hx + facing * 21 * scale), max(hx, hx + facing * 21 * scale)
        sn.round_rect((c0, hy - 17 * scale, c1, hy + 13 * scale), radius=4, w=2.8)
    elif arm_pose == "point":
        sn.line([(sh_x, sh_y), (sh_x + facing * 45 * scale, sh_y - 7 * scale)], w=3.3)
        sn.line([(sh_x, sh_y), (sh_x - facing * 13 * scale, sh_y + 43 * scale)], w=3.3)
    elif arm_pose == "table_slump":
        sn.line([(sh_x, sh_y), (sh_x + facing * 33 * scale, sh_y + 29 * scale)], w=3.3)
    elif arm_pose == "heart":
        sn.line([(sh_x, sh_y), (sh_x + facing * 11 * scale, sh_y + 21 * scale)], w=3.3)
        sn.line([(sh_x, sh_y), (sh_x - facing * 9 * scale, sh_y + 25 * scale)], w=3.3)
    elif arm_pose == "offer":
        sn.line([(sh_x, sh_y), (sh_x + facing * 36 * scale, sh_y + 10 * scale)], w=3.3)
        sn.line([(sh_x, sh_y), (sh_x + facing * 28 * scale, sh_y + 20 * scale)], w=3.3)


def paint_metaphor_stage(spec: dict, t_local: float, split_t: float, dur: float, t_abs: float) -> Image.Image:
    act = spec.get("act", "wall_drift")
    bg = hex_rgb(spec.get("bg"), DEFAULT_PALETTES[0])
    kw = spec.get("keyword", "")
    kw_col = hex_rgb(spec.get("keyword_color"), (255, 232, 185))
    do_strike = bool(spec.get("strike", act not in ("crossed_bubble", "thaw_bridge", "warm_thankyou")))
    pill = spec.get("pill", "")

    stage = make_stage_band(bg, t_abs)
    strike = clamp((t_local - (split_t - 0.55)) / 0.55) if do_strike else 0.0
    stage = draw_stage_keyword(stage, kw, kw_col, strike_prog=strike, alpha=ease(t_local / 0.35) if act == "crossed_bubble" else 1.0)

    after = ease((t_local - split_t) / max(0.55, (dur - split_t) * 0.72)) if t_local > split_t else 0.0

    if act == "crossed_bubble":
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, 435, FY, facing=1, bow_deg=3.0, arm_pose="rest")
        draw_stickman(nc, 645, FY, facing=-1, bow_deg=0.0, arm_pose="hold")
        stage = nc.composite_onto(na.composite_onto(stage))
        bx0, by0, bx1, by1 = 488, 350, 592, 406
        if t_local < 1.35:
            nb = StageNeon(SOFT_WHITE, alpha=ease(t_local / 0.35))
            nb.round_rect((bx0, by0, bx1, by1), radius=8, w=2.8)
            for i in range(3):
                if t_local > 0.22 + i * 0.22:
                    nb.circle(516 + i * 24, 378, 3.5, w=2.8)
            stage = nb.composite_onto(stage, wide_blur=9, tight_blur=2.5)
        else:
            nx = StageNeon(CRIMSON, alpha=1.0)
            nx.round_rect((bx0, by0, bx1, by1), radius=8, w=3.2)
            p = ease((t_local - 1.35) / 0.35)
            nx.line([(bx0 + 15, by0 + 11), (lerp(bx0 + 15, bx1 - 15, p), lerp(by0 + 11, by1 - 11, p))], w=3.2)
            nx.line([(bx1 - 15, by0 + 11), (lerp(bx1 - 15, bx0 + 15, p), lerp(by0 + 11, by1 - 11, p))], w=3.2)
            stage = nx.composite_onto(stage, wide_blur=11, tight_blur=3)
        return stage

    if act == "wall_drift":
        ax, cx = lerp(470, 235, after), lerp(610, 845, after)
        walk_p = (t_local - split_t) * 9.0 if 0.02 < after < 0.98 else 0.0
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, ax, FY, facing=1, bow_deg=lerp(0.0, 25.0, after),
                      arm_pose="heart" if after > 0.4 else "rest", walk_phase=walk_p)
        draw_stickman(nc, cx, FY, facing=(1 if after > 0.15 else -1), bow_deg=0.0, arm_pose="rest", walk_phase=walk_p)
        stage = nc.composite_onto(na.composite_onto(stage))
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 668, 355, pill, alpha=ba)
        elif t_local >= split_t:
            wa = ease((t_local - split_t - 0.18) / 0.58)
            nw = StageNeon((255, 212, 125), alpha=wa * 0.88)
            nw.line([(W / 2, FY), (W / 2, lerp(FY, 325, wa))], w=3.5)
            if after > 0.25:
                for dx in range(int(ax + 48), int(cx - 48), 28):
                    if abs(dx - W // 2) > 22:
                        nw.line([(dx, 495), (min(dx + 14, int(cx - 48)), 495)], w=2.6)
            stage = nw.composite_onto(stage, wide_blur=9, tight_blur=2.5)
        return stage

    if act == "blocks_shatter":
        nm = StageNeon((210, 225, 255), alpha=0.72)
        nm.arc((890, 255, 946, 311), start=35, end=295, w=2.8)
        stage = nm.composite_onto(stage, wide_blur=7, tight_blur=2)
        shatter = clamp((t_local - split_t) / 1.35) if t_local > split_t else 0.0
        nt = StageNeon((235, 205, 165), alpha=0.88)
        nt.line([(292, FY), (292, FY - 76)], w=3.0)
        nt.line([(292, FY - 42), (336, FY - 42), (336, FY)], w=3.0)
        nt.line([(358, FY - 62), (456, FY - 62)], w=3.0)
        nt.line([(372, FY - 62), (372, FY)], w=3.0)
        nt.line([(442, FY - 62), (442, FY)], w=3.0)
        stage = nt.composite_onto(stage, wide_blur=7, tight_blur=2)
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, 332, FY, facing=1, scale=lerp(1.0, 0.85, after), bow_deg=lerp(6.0, 35.0, after),
                      seated=True, arm_pose="table_slump")
        draw_stickman(nc, 715, FY, facing=-1, bow_deg=0.0, arm_pose="point" if t_local < split_t + 0.5 else "rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        for idx in range(5):
            b_fade = clamp((shatter - (4 - idx) * 0.14) / 0.42)
            if b_fade < 0.99:
                nb = StageNeon((255, 206, 84), alpha=(1.0 - b_fade))
                bx = 555 + (idx % 2 * 2 - 1) * 26 * b_fade
                by = FY - 22 - idx * 32 - 34 * b_fade
                nb.round_rect((bx - 30, by - 11, bx + 30, by + 11), radius=5, w=2.8)
                stage = nb.composite_onto(stage, wide_blur=9, tight_blur=2.5)
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 710, 352, pill, alpha=ba)
        return stage

    if act == "closed_door":
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, lerp(430, 340, after), FY, facing=1, bow_deg=lerp(2.0, 22.0, after), arm_pose="offer" if t_local < split_t else "heart")
        draw_stickman(nc, lerp(650, 745, after), FY, facing=1 if t_local > split_t * 0.5 else -1, bow_deg=4.0, arm_pose="rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        nd = StageNeon((180, 210, 245), alpha=0.35 + 0.6 * after)
        nd.round_rect((505, FY - 210, 575, FY), radius=4, w=3.2, fill_rgba=(12, 18, 32, int(210 * after)))
        nd.circle(560, FY - 102, 4, w=2.6)
        stage = nd.composite_onto(stage, wide_blur=10, tight_blur=3)
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 690, 354, pill, alpha=ba)
        return stage

    if act == "house_compare":
        # Small warm home on left dims while tall cold phantom house rises on right
        nh1 = StageNeon(AMBER, alpha=lerp(0.92, 0.42, after))
        nh1.line([(215, 420), (355, 320), (495, 420)], w=3.2)
        nh1.line([(245, 420), (245, FY), (465, FY), (465, 420)], w=2.8)
        stage = nh1.composite_onto(stage, wide_blur=10, tight_blur=2.5)
        if after > 0.05:
            nh2 = StageNeon((175, 220, 255), alpha=after * 0.85)
            top_y = lerp(360, 255, after)
            nh2.line([(625, top_y + 95), (785, top_y), (945, top_y + 95)], w=3.4)
            nh2.line([(655, top_y + 95), (655, FY), (915, FY), (915, top_y + 95)], w=3.0)
            stage = nh2.composite_onto(stage, wide_blur=11, tight_blur=3)
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, 335, FY, facing=1, scale=lerp(0.96, 0.82, after), bow_deg=lerp(4.0, 28.0, after), arm_pose="heart")
        draw_stickman(nc, 545, FY, facing=1 if after > 0.2 else -1, bow_deg=0.0, arm_pose="point" if t_local < split_t else "rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 580, 345, pill, alpha=ba)
        return stage

    if act == "locked_chest":
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, 390, FY, facing=1, bow_deg=lerp(4.0, 26.0, after), arm_pose="offer" if t_local < split_t else "heart")
        draw_stickman(nc, 690, FY, facing=-1, bow_deg=0.0, arm_pose="hold" if t_local < split_t else "rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        orb_x = lerp(475, 392, after)
        orb_y = lerp(445, 488, after)
        no = StageNeon((255, 138, 162), alpha=lerp(1.0, 0.45, after))
        no.circle(orb_x, orb_y, lerp(16, 9, after), w=3.0)
        if after > 0.25:
            lk = StageNeon((195, 210, 235), alpha=ease((after - 0.25) / 0.5))
            lk.round_rect((orb_x - 24, orb_y - 22, orb_x + 24, orb_y + 24), radius=6, w=2.8)
            stage = lk.composite_onto(stage, wide_blur=8, tight_blur=2.5)
        stage = no.composite_onto(stage, wide_blur=11, tight_blur=3)
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 695, 352, pill, alpha=ba)
        return stage

    if act == "silent_rain":
        # Back-to-back silence while small droplets accumulate into a cold dividing puddle/line
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, lerp(465, 385, after), FY, facing=-1, bow_deg=lerp(6.0, 24.0, after), arm_pose="heart")
        draw_stickman(nc, lerp(615, 695, after), FY, facing=1, bow_deg=lerp(4.0, 18.0, after), arm_pose="rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        nr = StageNeon((165, 205, 245), alpha=0.4 + 0.5 * after)
        for i in range(9):
            rx = 435 + i * 26
            ry = 290 + ((t_abs * 135 + i * 47) % 295)
            nr.line([(rx, ry), (rx, min(FY - 6, ry + 16))], w=2.4)
        stage = nr.composite_onto(stage, wide_blur=7, tight_blur=2)
        if t_local < split_t and pill:
            ba = ease(t_local / 0.32) * (1.0 - ease((t_local - (split_t - 0.32)) / 0.32))
            stage = draw_speech_pill(stage, 665, 352, pill, alpha=ba)
        return stage

    if act == "spotlight_others":
        # Gentle bow to outsider on right, vs sharp arrow toward closest partner on left
        no = StageNeon((160, 175, 200), alpha=0.55)
        draw_stickman(no, 855, FY, facing=-1, scale=0.92, bow_deg=8.0, arm_pose="rest")
        stage = no.composite_onto(stage, wide_blur=8, tight_blur=2)
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, 255, FY, facing=1, bow_deg=24.0, arm_pose="heart")
        draw_stickman(nc, 565, FY, facing=(1 if t_local < split_t else -1), bow_deg=(16.0 if t_local < split_t else 0.0), arm_pose="rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        if after > 0.1:
            nx = StageNeon(CRIMSON, alpha=after * 0.85)
            nx.line([(505, 455), (lerp(505, 325, after), 455)], w=3.2)
            stage = nx.composite_onto(stage, wide_blur=9, tight_blur=2.5)
        return stage

    if act == "thaw_bridge":
        # Dividing wall dissolves and couple turns back toward each other
        step_in = ease(t_local / max(0.8, dur * 0.78))
        na, nc = StageNeon(AMBER), StageNeon(CYAN)
        draw_stickman(na, lerp(275, 435, step_in), FY, facing=1, bow_deg=lerp(22.0, 6.0, step_in), arm_pose="rest")
        draw_stickman(nc, lerp(805, 645, step_in), FY, facing=-1, bow_deg=lerp(16.0, 6.0, step_in), arm_pose="rest")
        stage = nc.composite_onto(na.composite_onto(stage))
        if step_in < 0.85:
            nw = StageNeon((255, 212, 125), alpha=(1.0 - step_in / 0.85) * 0.75)
            nw.line([(W / 2, FY), (W / 2, lerp(340, FY - 30, step_in))], w=3.0)
            stage = nw.composite_onto(stage, wide_blur=9, tight_blur=2.5)
        return stage

    # "warm_thankyou" (default heartfelt resolution)
    close_in = ease(t_local / max(0.8, dur * 0.65))
    na, nc = StageNeon(AMBER), StageNeon(CYAN)
    draw_stickman(na, lerp(395, 455, close_in), FY, facing=1, bow_deg=lerp(4.0, 14.0, close_in), arm_pose="offer")
    draw_stickman(nc, lerp(685, 625, close_in), FY, facing=-1, bow_deg=lerp(2.0, 14.0, close_in), arm_pose="heart")
    stage = nc.composite_onto(na.composite_onto(stage))
    pa = ease((t_local - 0.25) / 0.45)
    stage = draw_speech_pill(stage, W / 2, 348, pill or "ありがとう", border_rgb=GOLD, alpha=pa)
    return stage


@lru_cache(maxsize=4)
def _top_title_layer(masthead: str) -> Image.Image:
    layer = Image.new("RGBA", (W, STAGE_TOP), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    rows = [r.strip() for r in (masthead or "").splitlines() if r.strip()]
    if len(rows) == 1 and "、" in rows[0] and len(rows[0]) > 10:
        head, _, tail = rows[0].partition("、")
        rows = [head + "、", tail]
    elif len(rows) == 1 and len(rows[0]) > 14:
        rows = [rows[0][:7], rows[0][7:]]
    rows = rows[:2]

    if len(rows) == 1:
        sz = 68
        while sz > 44 and d.textlength(rows[0], font=font_sans_bold(sz)) > 980:
            sz -= 2
        f = font_sans_bold(sz)
        d.text((W / 2, 330), rows[0], font=f, fill=(252, 252, 254, 255), anchor="mm",
               stroke_width=1, stroke_fill=(252, 252, 254, 255))
    elif len(rows) == 2:
        sz1, sz2 = 54, 70
        while sz1 > 40 and d.textlength(rows[0], font=font_sans_bold(sz1)) > 960:
            sz1 -= 2
        while sz2 > 44 and d.textlength(rows[1], font=font_sans_bold(sz2)) > 980:
            sz2 -= 2
        d.text((W / 2, 280), rows[0], font=font_sans_bold(sz1), fill=(252, 252, 254, 255), anchor="mm",
               stroke_width=1, stroke_fill=(252, 252, 254, 255))
        d.text((W / 2, 374), rows[1], font=font_sans_bold(sz2), fill=(252, 252, 254, 255), anchor="mm",
               stroke_width=1, stroke_fill=(252, 252, 254, 255))
    return layer


def _read_share(marks: tuple, u: float) -> float:
    if not marks:
        return clamp(u)
    before = marks[0]
    if u <= before[1]:
        return before[0]
    for mark in marks[1:]:
        if u < mark[1]:
            denom = max(1e-5, mark[1] - before[1])
            return before[0] + (mark[0] - before[0]) * (u - before[1]) / denom
        before = mark
    return before[0]


def _wrap_neon_subtitle(text: str) -> list[str]:
    rows = []
    for raw in (text or "").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        if len(raw) <= 19:
            rows.append(raw)
        else:
            mid = len(raw) // 2
            best = mid
            for off in range(8):
                for cand in (mid + off, mid - off):
                    if 3 < cand < len(raw) - 3 and raw[cand - 1] in "、。」はがをにでとのも":
                        best = cand
                        break
                if best != mid:
                    break
            rows += [raw[:best], raw[best:]]
    return rows[:3]


def _char_colors(row: str, keywords: tuple) -> list[tuple[int, int, int]]:
    cols = [(244, 245, 248)] * len(row)
    # Highlight spoken quotes 「…」 in warm gold automatically
    in_quote = False
    for i, ch in enumerate(row):
        if ch == "「":
            in_quote = True
        if in_quote:
            cols[i] = GOLD
        if ch == "」":
            in_quote = False
    for kw in keywords:
        if not kw:
            continue
        pos = 0
        while True:
            idx = row.find(kw, pos)
            if idx == -1:
                break
            tint = (245, 160, 175) if any(w in kw for w in ("遠", "消", "沈黙", "閉", "壊", "無駄")) else GOLD
            for k in range(idx, idx + len(kw)):
                cols[k] = tint
            pos = idx + len(kw)
    return cols


@lru_cache(maxsize=4)
def _base_full_rgb(masthead: str) -> Image.Image:
    full = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    full.alpha_composite(_top_title_layer(masthead), (0, 0))
    return full.convert("RGB")


def _paint_sub_rgb(rows: tuple[str, ...], keywords: tuple, reveal_share: float) -> Image.Image:
    total_chars = sum(len(r) for r in rows)
    revealed = clamp(reveal_share) * total_chars if reveal_share < 0.999 else float(total_chars + 4)

    sub_layer = Image.new("RGB", (W, H - STAGE_BOT), (0, 0, 0))
    d = ImageDraw.Draw(sub_layer)
    size = 48
    while size > 36 and max(d.textlength(r, font=font_sans_reg(size)) for r in rows) > 980:
        size -= 2
    fs = font_sans_reg(size)
    line_h = round(size * 1.58)
    base_y = (1412 - STAGE_BOT) - (len(rows) - 1) * (line_h // 2)

    g_idx = 0
    for r_idx, row in enumerate(rows):
        y = base_y + r_idx * line_h
        cols = _char_colors(row, keywords)
        total_w = d.textlength(row, font=fs)
        cx = W / 2 - total_w / 2
        for ch, rgb in zip(row, cols):
            cw = d.textlength(ch, font=fs)
            alpha = clamp((revealed - g_idx) / 1.35)
            if alpha > 0.01:
                ez = ease(alpha)
                dy = round(4.0 * (1.0 - ez))
                cr = int(rgb[0] * ez)
                cg = int(rgb[1] * ez)
                cb = int(rgb[2] * ez)
                sr = int(rgb[0] * 0.51 * ez)
                sg = int(rgb[1] * 0.51 * ez)
                sb = int(rgb[2] * 0.51 * ez)
                d.text((cx + cw / 2, y + dy), ch, font=fs, fill=(cr, cg, cb), anchor="mm",
                       stroke_width=1, stroke_fill=(sr, sg, sb))
            cx += cw
            g_idx += 1
    return sub_layer


@lru_cache(maxsize=64)
def _cached_full_sub_rgb(rows: tuple[str, ...], keywords: tuple) -> Image.Image:
    return _paint_sub_rgb(rows, keywords, 1.0)


def assemble_neon_frame(stage: Image.Image, masthead: str, caption_text: str, keywords: tuple,
                        reveal_share: float = 1.0) -> Image.Image:
    full = _base_full_rgb(masthead).copy()
    full.paste(stage.convert("RGB") if stage.mode != "RGB" else stage, (0, STAGE_TOP))

    rows = tuple(_wrap_neon_subtitle(caption_text))
    if not rows:
        return full

    sub_rgb = _cached_full_sub_rgb(rows, keywords) if reveal_share >= 0.999 else _paint_sub_rgb(rows, keywords, reveal_share)
    full.paste(sub_rgb, (0, STAGE_BOT))
    return full


def _build_stage_segments(beats, release, intervals, captions) -> list[dict]:
    """Expand scenes (and multi-item scenes with `neon` list or单个 dict) into timed metaphor stage segments."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_specs = extra.get("scene_neons") or [None] * len(beats)

    # Map each line of each beat to its exact start/end time from captions
    line_times = []
    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        bt = []
        if total_chunks == len(captions):
            for ln in beat.lines:
                n_ch = len(R.caption_chunks(ln))
                st = captions[cap_cursor].start
                en = captions[cap_cursor + n_ch - 1].end
                bt.append((st, en))
                cap_cursor += n_ch
        else:
            dur = max(0.1, s_end - s_start)
            n_ln = max(1, len(beat.lines))
            bt = [(s_start + dur * k / n_ln, s_start + dur * (k + 1) / n_ln) for k in range(n_ln)]
        line_times.append(bt)

    segments = []
    act_cycle = ("wall_drift", "blocks_shatter", "closed_door", "house_compare", "locked_chest", "silent_rain")

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        spec = raw_specs[b_idx] if b_idx < len(raw_specs) else None
        bt = line_times[b_idx]
        if isinstance(spec, list) and spec:
            for item_i, item in enumerate(spec):
                l0 = int(item.get("from_line", 0))
                l1 = int(spec[item_i + 1].get("from_line", len(bt))) - 1 if item_i + 1 < len(spec) else len(bt) - 1
                l0 = max(0, min(len(bt) - 1, l0))
                l1 = max(l0, min(len(bt) - 1, l1))
                seg_st = s_start if item_i == 0 else bt[l0][0]
                seg_en = s_end if item_i + 1 == len(spec) else bt[min(len(bt) - 1, l1 + 1)][0]
                split_ln = int(item.get("split_line", min(l1, l0 + 1)))
                split_t = max(0.4, bt[max(l0, min(l1, split_ln))][0] - seg_st) if l1 > l0 else (seg_en - seg_st) * 0.5
                segments.append({"start": seg_st, "end": max(seg_st + 0.2, seg_en), "split": split_t, "spec": item})
        else:
            if not isinstance(spec, dict):
                default_act = "crossed_bubble" if b_idx == 0 else ("warm_thankyou" if b_idx == len(beats) - 1 else act_cycle[(b_idx - 1) % len(act_cycle)])
                spec = {
                    "act": default_act,
                    "bg": DEFAULT_PALETTES[b_idx % len(DEFAULT_PALETTES)],
                    "keyword": (beat.headline or beat.label or "")[:6],
                }
            split_ln = int(spec.get("split_line", 1 if len(bt) > 1 else 0))
            split_t = max(0.4, bt[min(len(bt) - 1, split_ln)][0] - s_start) if len(bt) > 1 else (s_end - s_start) * 0.5
            segments.append({"start": s_start, "end": max(s_start + 0.2, s_end), "split": split_t, "spec": spec})

    # Make segment boundaries contiguous so transitions never leave gaps
    for i in range(len(segments) - 1):
        segments[i]["end"] = segments[i + 1]["start"]
    if segments:
        segments[0]["start"] = 0.0
        segments[-1]["end"] = intervals[-1][1]
    return segments


def encode_neon(beats, release, photos, demo, intervals, captions, wav, out):
    from .chiri import _audio_cmd
    from .clips import close_all as close_clips

    masthead = release.masthead or (beats[0].lines[0].rstrip("。") if beats and beats[0].lines else release.title)
    keywords = tuple(sorted({w for w in (release.keywords or ()) if w}, key=len, reverse=True))
    segments = _build_stage_segments(beats, release, intervals, captions)

    # Cover thumbnail (full reveal of opening subtitle)
    seg0 = segments[0]
    cov_t = min(1.5, seg0["end"] * 0.65)
    stage0 = paint_metaphor_stage(seg0["spec"], cov_t, seg0["split"], seg0["end"] - seg0["start"], cov_t)
    cover = assemble_neon_frame(stage0, masthead, captions[0].text if captions else "", keywords, reveal_share=1.0)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    seg_idx = 0
    frame_index = 0
    fade = 0.34

    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            total_frames = math.ceil(duration * FPS)
            while frame_index < total_frames:
                moment = frame_index / FPS
                while seg_idx + 1 < len(segments) and moment >= segments[seg_idx]["end"]:
                    seg_idx += 1
                while cue + 1 < len(captions) and moment >= captions[cue].end:
                    cue += 1

                seg = segments[seg_idx]
                s_dur = max(0.2, seg["end"] - seg["start"])
                stage = paint_metaphor_stage(seg["spec"], moment - seg["start"], seg["split"], s_dur, moment)
                if seg_idx > 0 and (moment - seg["start"]) < fade:
                    pseg = segments[seg_idx - 1]
                    pdur = max(0.2, pseg["end"] - pseg["start"])
                    pstage = paint_metaphor_stage(pseg["spec"], moment - pseg["start"], pseg["split"], pdur, moment)
                    stage = Image.blend(pstage, stage, ease((moment - seg["start"]) / fade))

                # Progressive character-by-character subtitle reveal synced to exact spoken timing!
                cap_txt, share = "", 1.0
                if captions:
                    # Hide opening line duplicate if it matches masthead? No — in ref.mp4 the opening line is blank or shown below;
                    # showing progressive reveal on every spoken caption (except optional silent intro) feels crisp and alive!
                    if cue and moment < captions[cue].start:
                        shown = cue - 1
                        cap_txt = captions[shown].text
                        share = 1.0
                    else:
                        cap = captions[cue]
                        if moment < cap.start - 0.03:
                            cap_txt, share = "", 0.0
                        else:
                            cap_txt = cap.text
                            span = max(0.08, cap.end - cap.start)
                            u = clamp((moment - cap.start + 0.05) / span)
                            share = _read_share(getattr(cap, "marks", ()), u) if moment < cap.end else 1.0

                frame = assemble_neon_frame(stage, masthead, cap_txt, keywords, reveal_share=share)
                if duration - moment < 0.7:
                    edge = ease(max(0.0, (duration - moment) / 0.7))
                    frame = Image.blend(Image.new("RGB", (W, H), "#000000"), frame, edge)
                process.stdin.write(frame.tobytes())
                frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed while encoding neon video")


def stills_neon(beats, release, photos, out):
    from . import render as R
    from .clips import close_all as close_clips
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)

    masthead = release.masthead or (beats[0].lines[0].rstrip("。") if beats and beats[0].lines else release.title)
    keywords = tuple(sorted({w for w in (release.keywords or ()) if w}, key=len, reverse=True))
    fake_intervals = [(i * 10.0, (i + 1) * 10.0) for i in range(len(beats))]
    segments = _build_stage_segments(beats, release, fake_intervals, [])

    tiles = []
    for idx, seg in enumerate(segments):
        s_dur = max(1.0, seg["end"] - seg["start"])
        for sub_i, frac in enumerate((0.28, 0.78) if seg["spec"].get("act") != "crossed_bubble" else (0.75,), 1):
            t_loc = s_dur * frac
            stage = paint_metaphor_stage(seg["spec"], t_loc, seg["split"], s_dur, seg["start"] + t_loc)
            b_idx = min(len(beats) - 1, int(seg["start"] // 10.0))
            ln_idx = min(len(beats[b_idx].lines) - 1, sub_i - 1)
            cap = R.caption_chunks(beats[b_idx].lines[ln_idx])[0]
            frame = assemble_neon_frame(stage, masthead, cap, keywords, reveal_share=1.0)
            name = f"seg-{idx + 1:02}-{sub_i}"
            frame.save(out / f"{name}.jpg", quality=88)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), "#000000")
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=85)
    (out / "edits.md").write_text("# Sân khấu sao & ẩn dụ Neon (khung neon — Kênh 13)\n", encoding="utf-8")
