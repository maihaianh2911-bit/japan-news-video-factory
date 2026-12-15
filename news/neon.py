"""Channel 13 ("neon"): Adult Psychology & Relationships — Warm Minimalist 2D Paper-Cutout Picturebook Renderer.

Upgraded in the direction of @tosi_hitomote ("Tosi｜人モテの心理学"):
- 3-tier vertical editorial frame on deep midnight ink (`#090c15`):
  1. Top pure-white rounded card (`x=86..994, y=380..624`) with 2 lines of bold literary Mincho (`Shippori Mincho`)
     in dark ink (`#151722`) and warm terracotta-rust red (`#a23a1c`) focal keywords.
  2. Center `16:9` (`1080x608`, `y=660..1268`) handmade paper-cutout picturebook stage with warm floor spotlight,
     soft radial vignette, fine Echizen washi / linen paper weave grain, and 24+ animated visual metaphor acts
     (rapid ~3–4s per sentence pacing).
  3. Clean 1–2 line white Gothic Bold subtitle inside the lower `16:9` stage (`y=1148..1236`) with smooth
     VOICEVOX mora-synced progressive character glide-in, plus a Bottom pure-white rounded hook strip
     (`x=66..1014, y=1304..1404`) anchoring the core takeaway.
"""
from functools import lru_cache
import math
from pathlib import Path
import random
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
STAGE_TOP, STAGE_BOT = 660, 1268
SH = STAGE_BOT - STAGE_TOP          # 608 px (exact 16:9 with W=1080)
FY = 416                            # grounded stage floor inside 0..608
S = 1.5                             # 1.5x supersampling (1620x912) for fast anti-aliased paper cutouts
SW, SSH = int(W * S), int(SH * S)

OUTER_BG = (9, 12, 21)              # #090c15 deep midnight ink
INK_DARK = (21, 23, 34)             # #151722 literary dark ink
INK_RED = (162, 58, 28)             # #a23a1c warm terracotta-rust accent

SANS_BOLD_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SANS_REG_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
MINCHO_BOLD_PATH = Path(__file__).resolve().parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"

# Paper-cutout character palettes: (body_rgb, hair_and_shoe_rgb)
PAPER_MAN = ((238, 231, 220), (196, 188, 176))
PAPER_WOMAN = ((214, 178, 146), (154, 122, 94))
PAPER_BLUE = ((172, 188, 204), (128, 144, 164))
PAPER_TAUPE = ((164, 152, 145), (122, 112, 105))

AMBER_LIGHT = (244, 206, 134)
SOFT_CREAM = (245, 239, 228)
TERRA_RED = (204, 76, 58)
SAGE_GREEN = (124, 168, 126)

DEFAULT_PALETTES = (
    (62, 50, 44),    # warm walnut cafe
    (58, 44, 54),    # muted dusk plum
    (38, 54, 48),    # quiet sage room
    (36, 46, 60),    # night slate blue
    (68, 58, 44),    # warm ochre lamp
    (62, 44, 42),    # twilight terracotta dusk
    (32, 48, 58),    # deep ocean calm
)

# All 24 new acts + 10 legacy aliases so existing stories & tests work 100% seamlessly
ACTS = (
    "cafe_drift",
    "elevator_ego",
    "halo_preach",
    "spotlight_shadow",
    "billboard_praise",
    "battery_drain",
    "endless_bubble",
    "pingpong_hijack",
    "height_pushdown",
    "loudspeaker_wall",
    "taxi_leave",
    "whisper_pillars",
    "mailbox_empty",
    "conveyor_loop",
    "ball_to_thorn",
    "phone_kidoku",
    "overwater_plant",
    "glass_passby",
    "bench_wall",
    "train_stars",
    "mirror_pause",
    "warm_house_heart",
    "trees_distance",
    "moon_share",
    "cafe_harmony",
    # Legacy aliases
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

LEGACY_MAP = {
    "crossed_bubble": "cafe_drift",
    "wall_drift": "glass_passby",
    "blocks_shatter": "loudspeaker_wall",
    "closed_door": "mailbox_empty",
    "house_compare": "height_pushdown",
    "locked_chest": "ball_to_thorn",
    "silent_rain": "bench_wall",
    "spotlight_others": "whisper_pillars",
    "thaw_bridge": "trees_distance",
    "warm_thankyou": "moon_share",
}

AUTO_ACT_SEQUENCE = (
    "cafe_drift",
    "elevator_ego",
    "halo_preach",
    "spotlight_shadow",
    "battery_drain",
    "endless_bubble",
    "pingpong_hijack",
    "height_pushdown",
    "loudspeaker_wall",
    "taxi_leave",
    "whisper_pillars",
    "mailbox_empty",
    "conveyor_loop",
    "warm_house_heart",
    "train_stars",
    "mirror_pause",
    "trees_distance",
    "cafe_harmony",
    "moon_share",
)

# Precompute tactile handmade washi horizontal paper-fiber weave + subtle organic film grain (608x1080x1 int16)
_NP_RNG = np.random.default_rng(20261215)
_ROW_WEAVE = (_NP_RNG.normal(0.0, 1.9, (SH, 1, 1)) + 1.4 * np.sin(np.arange(SH)[:, None, None] * 1.55))
_FINE_GRAIN = _NP_RNG.normal(0.0, 3.1, (SH, W, 1))
_PAPER_GRAIN = np.clip(np.round(_ROW_WEAVE + _FINE_GRAIN), -8, 8).astype(np.int16)

_STAR_RNG = random.Random(20261215)
STARS = [
    (_STAR_RNG.uniform(44, W - 44), _STAR_RNG.uniform(28, 220),
     _STAR_RNG.uniform(1.1, 2.2), _STAR_RNG.uniform(0.0, 6.28), _STAR_RNG.uniform(0.55, 0.95))
    for _ in range(22)
]


def clamp(v: float, lo=0.0, hi=1.0) -> float:
    return max(lo, min(hi, v))


def ease(v: float) -> float:
    v = clamp(v)
    return v * v * (3.0 - 2.0 * v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def hex_rgb(color, default=DEFAULT_PALETTES[0]) -> tuple[int, int, int]:
    if isinstance(color, (list, tuple)) and len(color) >= 3:
        rgb = (int(color[0]), int(color[1]), int(color[2]))
    elif isinstance(color, str) and color.startswith("#") and len(color) == 7:
        rgb = (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))
    else:
        return default
    # Lift overly dark old-neon hexes (#151226 etc.) into warm muted storybook mid-tones
    if max(rgb) < 42:
        return (min(85, rgb[0] * 2 + 28), min(82, rgb[1] * 2 + 26), min(88, rgb[2] * 2 + 28))
    return rgb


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


@lru_cache(maxsize=24)
def _base_stage_rgb(bg_rgb: tuple[int, int, int]) -> np.ndarray:
    """Pre-bake warm storybook backdrop, gently arched floor, crisp oval spotlight mat, and lower subtitle veil."""
    yy, xx = np.mgrid[0:SH, 0:W].astype(np.float32)

    # Gently arched stage horizon around FY (slightly higher in center like a paper diorama stage)
    arch_fy = FY - 9.0 * (1.0 - ((xx - W * 0.5) / (W * 0.52)) ** 2)
    wall_t = np.clip(yy / np.maximum(1.0, arch_fy), 0.0, 1.0)
    floor_t = np.clip((yy - arch_fy) / np.maximum(1.0, SH - arch_fy), 0.0, 1.0)
    floor_edge = np.clip((yy - arch_fy + 1.2) / 2.4, 0.0, 1.0)
    wall_mult = 0.80 + 0.34 * wall_t
    floor_mult = 0.56 - 0.22 * floor_t
    base_mult = wall_mult * (1.0 - floor_edge) + floor_mult * floor_edge

    # Warm overhead / center ambient glow
    amb_d2 = ((xx - W * 0.5) / 450.0) ** 2 + ((yy - FY * 0.54) / 245.0) ** 2
    amb = np.exp(-amb_d2 * 1.15) * 0.26

    # Iconic @tosi_hitomote paper-cutout oval spotlight mat on the stage floor
    oval_d = np.sqrt(((xx - W * 0.5) / 382.0) ** 2 + ((yy - (FY + 3.0)) / 27.0) ** 2)
    oval_mask = np.clip((1.0 - oval_d) * 18.0, 0.0, 1.0)
    oval_inner = np.clip(1.0 - 0.30 * (oval_d ** 2), 0.70, 1.0)
    floor_spot = oval_mask * oval_inner * 0.34

    # Edge radial vignette + lower subtitle contrast veil (y = 456..608)
    vig_d2 = ((xx - W * 0.5) / 620.0) ** 2 + ((yy - SH * 0.46) / 365.0) ** 2
    vig = np.clip(1.08 - 0.34 * vig_d2, 0.52, 1.04)
    sub_veil = np.where(yy > 456, 1.0 - 0.42 * np.clip((yy - 456.0) / (SH - 456.0), 0.0, 1.0) ** 1.15, 1.0)

    arr = np.zeros((SH, W, 3), dtype=np.float32)
    warm_tint = (42.0, 32.0, 22.0)
    for c in range(3):
        val = (bg_rgb[c] * (base_mult + amb + floor_spot * 0.45)
               + warm_tint[c] * (amb * 0.75 + floor_spot * 1.35)) * vig * sub_veil
        arr[:, :, c] = np.clip(val, 0, 255)

    return arr.astype(np.uint8)


class StageCanvas:
    """1.5x supersampled RGBA paper-cutout stage painter with layered translucency and crisp downsampling."""

    def __init__(self, bg_rgb: tuple[int, int, int]):
        self.base_np = _base_stage_rgb(bg_rgb)
        self.over = Image.new("RGBA", (SW, SSH), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.over, "RGBA")

    def s(self, v: float) -> float:
        return v * S

    def rgba(self, rgb, alpha=1.0) -> tuple[int, int, int, int]:
        return (int(rgb[0]), int(rgb[1]), int(rgb[2]), int(round(255 * clamp(alpha))))

    def rect(self, box, fill, alpha=1.0, radius=0, outline=None, width=1.5):
        x0, x1 = min(box[0], box[2]), max(box[0], box[2])
        y0, y1 = min(box[1], box[3]), max(box[1], box[3])
        b = (self.s(x0), self.s(y0), self.s(x1), self.s(y1))
        fl = self.rgba(fill, alpha) if fill is not None else None
        ol = self.rgba(outline, alpha) if outline is not None else None
        if radius > 0:
            self.d.rounded_rectangle(b, radius=self.s(radius), fill=fl, outline=ol, width=max(1, round(self.s(width))))
        else:
            self.d.rectangle(b, fill=fl, outline=ol, width=max(1, round(self.s(width))))

    def circle(self, cx, cy, r, fill=None, alpha=1.0, outline=None, width=2.0):
        b = (self.s(cx - r), self.s(cy - r), self.s(cx + r), self.s(cy + r))
        fl = self.rgba(fill, alpha) if fill is not None else None
        ol = self.rgba(outline, alpha) if outline is not None else None
        self.d.ellipse(b, fill=fl, outline=ol, width=max(1, round(self.s(width))))

    def oval(self, box, fill=None, alpha=1.0, outline=None, width=2.0):
        x0, x1 = min(box[0], box[2]), max(box[0], box[2])
        y0, y1 = min(box[1], box[3]), max(box[1], box[3])
        b = (self.s(x0), self.s(y0), self.s(x1), self.s(y1))
        fl = self.rgba(fill, alpha) if fill is not None else None
        ol = self.rgba(outline, alpha) if outline is not None else None
        self.d.ellipse(b, fill=fl, outline=ol, width=max(1, round(self.s(width))))

    def poly(self, pts, fill, alpha=1.0, outline=None):
        p2 = [(self.s(x), self.s(y)) for x, y in pts]
        fl = self.rgba(fill, alpha) if fill is not None else None
        ol = self.rgba(outline, alpha) if outline is not None else None
        self.d.polygon(p2, fill=fl, outline=ol)

    def capsule(self, x0, y0, x1, y1, thickness, fill, alpha=1.0):
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy)
        r = thickness * 0.5
        if ln < 0.5:
            self.circle(x0, y0, r, fill=fill, alpha=alpha)
            return
        nx, ny = -dy / ln * r, dx / ln * r
        self.poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)],
                  fill=fill, alpha=alpha)
        self.circle(x0, y0, r, fill=fill, alpha=alpha)
        self.circle(x1, y1, r, fill=fill, alpha=alpha)

    def line(self, pts, fill, width=2.5, alpha=1.0):
        p2 = [(self.s(x), self.s(y)) for x, y in pts]
        self.d.line(p2, fill=self.rgba(fill, alpha), width=max(1, round(self.s(width))), joint="curve")

    def glow(self, cx, cy, r, rgb=AMBER_LIGHT, alpha=0.22):
        for mult, op in ((1.0, alpha * 0.34), (0.66, alpha * 0.55), (0.36, alpha * 0.85)):
            self.circle(cx, cy, r * mult, fill=rgb, alpha=op)

    def text(self, cx, cy, txt, size=24, fill=SOFT_CREAM, alpha=1.0, bold=True):
        if not txt or alpha <= 0.02:
            return
        f = font_sans_bold(round(self.s(size))) if bold else font_sans_reg(round(self.s(size)))
        self.d.text((self.s(cx), self.s(cy)), txt, font=f, fill=self.rgba(fill, alpha), anchor="mm")

    def speech_tag(self, cx, cy, txt="", w_override=0.0, bg=SOFT_CREAM, fg=(38, 34, 36), alpha=0.94, wave_lines=False):
        if alpha <= 0.02:
            return
        f = font_sans_bold(round(self.s(22)))
        if txt:
            bb = self.d.textbbox((0, 0), txt, font=f)
            tw = (bb[2] - bb[0]) / S
            bw = max(w_override, tw + 34)
        else:
            bw = max(84.0, w_override)
        bh = 42.0
        self.rect((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), fill=bg, alpha=alpha, radius=11)
        if txt:
            self.d.text((self.s(cx), self.s(cy - 1)), txt, font=f, fill=self.rgba(fg, alpha), anchor="mm")
        elif wave_lines:
            pts = []
            for i in range(13):
                px = cx - bw * 0.32 + (bw * 0.64) * i / 12.0
                py = cy + math.sin(i * 1.25) * 4.5
                pts.append((px, py))
            self.line(pts, fill=fg, width=2.4, alpha=alpha * 0.75)
        else:
            for dx in (-16, 0, 16):
                self.circle(cx + dx, cy, 3.3, fill=fg, alpha=alpha * 0.68)

    def finish_rgb(self) -> Image.Image:
        over1x = self.over.resize((W, SH), Image.Resampling.BILINEAR)
        base_rgba = Image.fromarray(self.base_np, mode="RGB").convert("RGBA")
        comp = np.array(Image.alpha_composite(base_rgba, over1x).convert("RGB"), dtype=np.int16)
        grained = np.clip(comp + _PAPER_GRAIN, 0, 255).astype(np.uint8)
        return Image.fromarray(grained, mode="RGB")


def draw_paper_person(sc: StageCanvas, x: float, floor_y: float = FY, *, kind="man", facing=1,
                      scale=1.0, alpha=0.95, bow_deg=0.0, seated=False, pose="rest", walk_phase=0.0):
    """Minimalist Japanese picturebook paper-cutout person (ivory/caramel/slate) with hair silhouette & limbs."""
    if alpha <= 0.02:
        return
    palette = {
        "man": PAPER_MAN,
        "woman": PAPER_WOMAN,
        "blue": PAPER_BLUE,
        "taupe": PAPER_TAUPE,
    }.get(kind, PAPER_MAN)
    body_col, hair_col = palette
    is_skirt = kind in ("woman", "blue")
    a_body = alpha * 0.94
    a_limb = alpha * 0.90

    # Soft ground contact shadow
    sc.oval((x - 32 * scale, floor_y - 5 * scale, x + 32 * scale, floor_y + 7 * scale),
            fill=(14, 11, 12), alpha=alpha * 0.32)

    leg_h = 68.0 * scale
    torso_h = 88.0 * scale
    head_r = 22.5 * scale

    if not seated:
        hip_x, hip_y = x, floor_y - leg_h
        stride = math.sin(walk_phase) * 16.0 * scale if walk_phase else 0.0
        for side, s_off in ((-1, -stride), (1, stride)):
            fx = hip_x + side * 9.5 * scale + s_off
            sc.capsule(hip_x + side * 7.5 * scale, hip_y - 4 * scale, fx, floor_y - 5 * scale,
                       13.5 * scale, body_col, alpha=a_limb)
            # Rounded paper shoe facing forward
            sx0 = fx - 5 * scale if facing > 0 else fx - 12 * scale
            sx1 = fx + 12 * scale if facing > 0 else fx + 5 * scale
            sc.oval((sx0, floor_y - 9 * scale, sx1, floor_y + 1 * scale), fill=hair_col, alpha=a_body)
    else:
        seat_y = floor_y - 42.0 * scale
        hip_x = x - facing * 10.0 * scale
        hip_y = seat_y - 4.0 * scale
        # Subtle minimalist paper-cutout stool under seated figure so nobody floats
        sc.rect((hip_x - 16 * scale, seat_y + 1 * scale, hip_x + 16 * scale, seat_y + 7 * scale),
                fill=(78, 60, 48), alpha=alpha * 0.44, radius=2)
        sc.rect((hip_x - 4 * scale, seat_y + 7 * scale, hip_x + 4 * scale, floor_y - 1 * scale),
                fill=(66, 50, 40), alpha=alpha * 0.40)
        knee_x = hip_x + facing * 34.0 * scale
        sc.capsule(hip_x, hip_y, knee_x, seat_y, 14.5 * scale, body_col, alpha=a_limb)
        sc.capsule(knee_x, seat_y, knee_x, floor_y - 5 * scale, 13.5 * scale, body_col, alpha=a_limb)
        sx0 = knee_x - 5 * scale if facing > 0 else knee_x - 13 * scale
        sx1 = knee_x + 13 * scale if facing > 0 else knee_x + 5 * scale
        sc.oval((sx0, floor_y - 9 * scale, sx1, floor_y + 1 * scale), fill=hair_col, alpha=a_body)

    # Torso (tilted by bow_deg)
    rad = math.radians(bow_deg) * facing
    sin_r, cos_r = math.sin(rad), math.cos(rad)
    sh_x = hip_x + sin_r * torso_h
    sh_y = hip_y - cos_r * torso_h
    px, py = cos_r, sin_r  # perpendicular vector

    top_hw = (18.5 if is_skirt else 21.5) * scale
    bot_hw = (31.5 if is_skirt else 23.0) * scale
    hip_drop = (14.0 if is_skirt and not seated else 4.0) * scale
    hx_b = hip_x - sin_r * hip_drop
    hy_b = hip_y + cos_r * hip_drop

    torso_pts = [
        (sh_x - px * top_hw, sh_y - py * top_hw),
        (sh_x + px * top_hw, sh_y + py * top_hw),
        (hx_b + px * bot_hw, hy_b + py * bot_hw),
        (hx_b - px * bot_hw, hy_b - py * bot_hw),
    ]
    sc.poly(torso_pts, fill=body_col, alpha=a_body)
    sc.circle(sh_x, sh_y + 4 * scale, top_hw * 0.96, fill=body_col, alpha=a_body)

    # Neck & Head with 2-tone directional hair silhouette
    head_cx = sh_x + sin_r * (head_r + 7.5 * scale)
    head_cy = sh_y - cos_r * (head_r + 7.5 * scale)
    sc.capsule(sh_x, sh_y, head_cx, head_cy, 11.0 * scale, body_col, alpha=a_body)

    if is_skirt:
        # Back hair bob behind head
        bh_x = head_cx - facing * 7.5 * scale
        sc.oval((bh_x - head_r * 0.95, head_cy - head_r * 1.04,
                 bh_x + head_r * 0.95, head_cy + head_r * 1.32), fill=hair_col, alpha=a_body)
        sc.circle(head_cx, head_cy, head_r, fill=body_col, alpha=a_body)
        # Side & crown hair framing face direction
        crown_pts = [
            (head_cx - facing * head_r * 1.02, head_cy - head_r * 0.35),
            (head_cx - facing * head_r * 0.72, head_cy - head_r * 1.05),
            (head_cx + facing * head_r * 0.55, head_cy - head_r * 0.98),
            (head_cx + facing * head_r * 0.18, head_cy - head_r * 0.42),
            (head_cx - facing * head_r * 0.25, head_cy + head_r * 1.24),
            (head_cx - facing * head_r * 1.04, head_cy + head_r * 1.18),
        ]
        sc.poly(crown_pts, fill=hair_col, alpha=a_body)
    else:
        sc.circle(head_cx, head_cy, head_r, fill=body_col, alpha=a_body)
        # Clean inner crescent short hair strictly hugging the circular head contour (like @tosi_hitomote)
        hair_pts = []
        for step in range(13):
            # Sweep from back-nape (152 deg behind facing) over top (-90 deg) to front forehead (-28 deg)
            ang_deg = lerp(152.0, -28.0, step / 12.0)
            rad_a = math.radians(ang_deg)
            dx = facing * math.cos(rad_a) * head_r * 1.01
            dy = math.sin(rad_a) * head_r * 1.01
            hair_pts.append((head_cx + dx, head_cy + dy))
        # Inner hairline curve returning smoothly from forehead to back-nape
        hair_pts.extend([
            (head_cx + facing * head_r * 0.34, head_cy - head_r * 0.36),
            (head_cx - facing * head_r * 0.18, head_cy - head_r * 0.20),
            (head_cx - facing * head_r * 0.46, head_cy + head_r * 0.16),
        ])
        sc.poly(hair_pts, fill=hair_col, alpha=a_body)

    # Articulated arms
    ax0 = sh_x + facing * 3.0 * scale
    ay0 = sh_y + 11.0 * scale
    aw = 11.5 * scale

    if pose == "talk":
        el_x, el_y = ax0 + facing * 18 * scale, ay0 + 24 * scale
        hd_x, hd_y = el_x + facing * 17 * scale, el_y - 19 * scale
        sc.capsule(ax0, ay0, el_x, el_y, aw, body_col, alpha=a_body)
        sc.capsule(el_x, el_y, hd_x, hd_y, aw * 0.92, body_col, alpha=a_body)
    elif pose == "point":
        sc.capsule(ax0, ay0, ax0 + facing * 46 * scale, ay0 - 12 * scale, aw, body_col, alpha=a_body)
    elif pose == "raise":
        sc.capsule(ax0, ay0, ax0 + facing * 36 * scale, ay0 - 34 * scale, aw, body_col, alpha=a_body)
    elif pose == "offer":
        el_x, el_y = ax0 + facing * 18 * scale, ay0 + 20 * scale
        hd_x, hd_y = el_x + facing * 24 * scale, el_y - 4 * scale
        sc.capsule(ax0, ay0, el_x, el_y, aw, body_col, alpha=a_body)
        sc.capsule(el_x, el_y, hd_x, hd_y, aw * 0.92, body_col, alpha=a_body)
    elif pose == "reach":
        sc.capsule(ax0, ay0, ax0 + facing * 44 * scale, ay0 + 2 * scale, aw, body_col, alpha=a_body)
    elif pose == "phone":
        el_x, el_y = ax0 + facing * 18 * scale, ay0 + 25 * scale
        hd_x, hd_y = el_x + facing * 15 * scale, el_y - 14 * scale
        sc.capsule(ax0, ay0, el_x, el_y, aw, body_col, alpha=a_body)
        sc.capsule(el_x, el_y, hd_x, hd_y, aw * 0.92, body_col, alpha=a_body)
        px0 = hd_x + facing * 3 * scale
        sc.rect((min(px0, px0 + facing * 9 * scale), hd_y - 16 * scale,
                 max(px0, px0 + facing * 9 * scale), hd_y + 3 * scale),
                fill=(185, 222, 255), alpha=alpha, radius=2)
    elif pose == "mirror":
        el_x, el_y = ax0 + facing * 18 * scale, ay0 + 22 * scale
        hd_x, hd_y = el_x + facing * 18 * scale, el_y - 18 * scale
        sc.capsule(ax0, ay0, el_x, el_y, aw, body_col, alpha=a_body)
        sc.capsule(el_x, el_y, hd_x, hd_y, aw * 0.92, body_col, alpha=a_body)
        mx = hd_x + facing * 5 * scale
        sc.line([(mx, hd_y + 4 * scale), (mx, hd_y - 16 * scale)], fill=(190, 182, 172), width=3.5, alpha=alpha)
        sc.oval((mx - 10 * scale, hd_y - 42 * scale, mx + 10 * scale, hd_y - 14 * scale),
                fill=(210, 224, 236), outline=SOFT_CREAM, width=2.2, alpha=alpha)
    elif pose == "heart":
        el_x, el_y = ax0 + facing * 14 * scale, ay0 + 24 * scale
        sc.capsule(ax0, ay0, el_x, el_y, aw, body_col, alpha=a_body)
        sc.capsule(el_x, el_y, ax0 + facing * 6 * scale, ay0 + 16 * scale, aw * 0.9, body_col, alpha=a_body)
    elif pose == "slump":
        sc.capsule(ax0, ay0, ax0 + facing * 16 * scale, ay0 + 42 * scale, aw, body_col, alpha=a_body)
    else:  # "rest"
        swing = math.sin(walk_phase + math.pi) * 11.0 * scale if walk_phase else 0.0
        sc.capsule(ax0, ay0, ax0 + facing * 6 * scale + swing, ay0 + 44 * scale, aw, body_col, alpha=a_body)


def paint_metaphor_stage(spec: dict, t_local: float, split_t: float, dur: float, t_abs: float) -> Image.Image:
    raw_act = spec.get("act", "cafe_drift")
    act = LEGACY_MAP.get(raw_act, raw_act)
    bg = hex_rgb(spec.get("bg"), DEFAULT_PALETTES[0])
    pill = spec.get("pill", "") or spec.get("keyword", "")
    u = clamp(t_local / max(0.35, dur))
    ez = ease(u)
    bob = math.sin(t_abs * 4.5) * 3.0

    sc = StageCanvas(bg)

    if act == "cafe_drift":
        # 3 warm pendant lamps + long wooden cafe table; companions fade out leaving protagonist talking alone
        sc.rect((0, 32, W, 52), fill=(36, 28, 24), alpha=0.85)
        for lx in (210, 540, 870):
            sc.glow(lx, 74, 84, AMBER_LIGHT, alpha=0.22)
            sc.circle(lx, 74, 16, fill=AMBER_LIGHT, alpha=0.95)
        sc.rect((275, FY - 62, 825, FY - 50), fill=(116, 86, 58), alpha=0.92, radius=3)
        sc.rect((302, FY - 50, 314, FY), fill=(92, 68, 46), alpha=0.9)
        sc.rect((786, FY - 50, 798, FY), fill=(92, 68, 46), alpha=0.9)
        for cx_cup in (365, 485, 625):
            sc.rect((cx_cup - 9, FY - 80, cx_cup + 9, FY - 62), fill=AMBER_LIGHT, alpha=0.82, radius=3)
        fade_a = clamp(1.0 - ease((u - 0.12) / 0.62))
        fade_b = clamp(1.0 - ease((u - 0.34) / 0.58))
        draw_paper_person(sc, 215, FY, kind="taupe", facing=1, seated=True, pose="slump", alpha=0.52 * fade_a)
        draw_paper_person(sc, 710, FY, kind="woman", facing=-1, seated=True, pose="rest", alpha=0.88 * fade_a)
        draw_paper_person(sc, 835, FY, kind="blue", facing=-1, seated=True, pose="rest", alpha=0.84 * fade_b)
        draw_paper_person(sc, 515, FY, kind="man", facing=1, seated=True,
                          pose="talk" if int(t_abs * 2.5) % 2 == 0 else "offer")
        return sc.finish_rgb()

    if act == "elevator_ego":
        # Dim elevator cabin with floor number & glowing "すごい" thought cloud
        sc.rect((305, 92, 775, FY + 2), fill=(86, 92, 98), alpha=0.45, radius=6, outline=(145, 152, 160), width=2)
        sc.line([(540, 118), (540, FY)], fill=(60, 65, 70), width=2, alpha=0.55)
        fl_num = 5 + min(4, int(u * 5))
        sc.text(540, 108, f"{fl_num}F", size=18, fill=AMBER_LIGHT, alpha=0.9)
        sc.rect((720, 235, 748, 298), fill=(58, 62, 68), alpha=0.85, radius=4)
        sc.circle(734, 255, 5, fill=AMBER_LIGHT, alpha=0.95)
        sc.circle(734, 276, 5, fill=(110, 115, 120), alpha=0.8)
        draw_paper_person(sc, 470, FY, kind="man", facing=1, pose="talk")
        sc.glow(392, 196 + bob, 62, AMBER_LIGHT, alpha=0.25)
        sc.oval((336, 166 + bob, 448, 226 + bob), fill=(195, 184, 152), alpha=0.45)
        sc.text(392, 196 + bob, pill or "すごい", size=23, fill=AMBER_LIGHT, alpha=0.95)
        return sc.finish_rgb()

    if act == "halo_preach":
        # Protagonist with golden "good-person" halo preaching while two seated listeners shrink back
        sc.rect((665, 120, 960, 295), fill=(76, 62, 104), alpha=0.42, radius=6)
        draw_paper_person(sc, 365, FY, kind="man", facing=1, pose="raise")
        sc.oval((334, 174 + bob * 0.7, 396, 192 + bob * 0.7), outline=AMBER_LIGHT, width=3.4, alpha=0.95)
        sc.glow(365, 183, 46, AMBER_LIGHT, alpha=0.20)
        lean = lerp(4.0, 16.0, ez)
        draw_paper_person(sc, 670, FY, kind="woman", facing=-1, seated=True, bow_deg=lean, pose="slump")
        draw_paper_person(sc, 815, FY, kind="blue", facing=-1, seated=True, bow_deg=lean * 0.8, pose="rest")
        return sc.finish_rgb()

    if act == "spotlight_shadow":
        # Floor lamp on left casts a giant dark ego-shadow behind the protagonist
        sc.line([(128, 175), (128, FY)], fill=(155, 148, 138), width=3.5, alpha=0.85)
        sc.glow(128, 168, 48, AMBER_LIGHT, alpha=0.35)
        sc.circle(128, 168, 13, fill=SOFT_CREAM, alpha=0.95)
        # Light cone
        sc.poly([(140, 172), (890, 95), (890, FY), (140, FY)], fill=AMBER_LIGHT, alpha=0.07)
        # Giant dark shadow person on right
        sh_scale = lerp(1.18, 1.46, ez)
        sx = lerp(700, 765, ez)
        sc.capsule(sx - 11 * sh_scale, FY - 72 * sh_scale, sx - 11 * sh_scale, FY, 16 * sh_scale, (18, 17, 22), alpha=0.72)
        sc.capsule(sx + 11 * sh_scale, FY - 72 * sh_scale, sx + 11 * sh_scale, FY, 16 * sh_scale, (18, 17, 22), alpha=0.72)
        sc.rect((sx - 26 * sh_scale, FY - 165 * sh_scale, sx + 26 * sh_scale, FY - 68 * sh_scale),
                fill=(18, 17, 22), alpha=0.74, radius=8)
        sc.circle(sx, FY - 196 * sh_scale, 24 * sh_scale, fill=(18, 17, 22), alpha=0.74)
        sc.capsule(sx + 12 * sh_scale, FY - 142 * sh_scale, sx + 48 * sh_scale, FY - 162 * sh_scale,
                   13 * sh_scale, (18, 17, 22), alpha=0.72)
        draw_paper_person(sc, 375, FY, kind="man", facing=1, pose="talk")
        return sc.finish_rgb()

    if act == "billboard_praise":
        # Quiet city skyline + glowing "★ すごい ★" billboard admired by protagonist
        for bx, bw_b, bh_b in ((70, 95, 110), (180, 75, 145), (275, 110, 95), (720, 90, 130), (835, 115, 105)):
            sc.rect((bx, FY - bh_b, bx + bw_b, FY), fill=(26, 30, 38), alpha=0.68)
        sc.rect((330, 145, 740, 275), fill=(48, 62, 74), alpha=0.88, radius=8, outline=(196, 212, 226), width=2.5)
        sc.line([(410, 275), (410, FY)], fill=(75, 86, 96), width=5, alpha=0.8)
        sc.line([(660, 275), (660, FY)], fill=(75, 86, 96), width=5, alpha=0.8)
        sc.glow(535, 210, 130, AMBER_LIGHT, alpha=0.16)
        label = pill if (pill and len(pill) <= 7) else "すごい"
        sc.text(535, 210, f"★ {label} ★", size=38, fill=SOFT_CREAM, alpha=0.96)
        draw_paper_person(sc, 835, FY, kind="man", facing=-1, pose="raise")
        return sc.finish_rgb()

    if act == "battery_drain":
        # Cord between speaker & listener: speaker's battery charges while listener's drains to red
        sc.rect((485, FY - 175, 565, FY), fill=(58, 76, 70), alpha=0.55, radius=5)
        sc.line([(335, 290), (415, 322), (485, 310)], fill=(26, 30, 28), width=5.5, alpha=0.85)
        sc.line([(565, 310), (650, 336), (750, 280)], fill=(26, 30, 28), width=5.5, alpha=0.85)
        draw_paper_person(sc, 295, FY, kind="man", facing=1, pose="talk")
        draw_paper_person(sc, 775, FY, kind="woman", facing=-1, bow_deg=lerp(2.0, 20.0, ez), pose="slump")
        # Speaker battery (filling up yellow-amber)
        b1_lvl = lerp(0.45, 0.94, ez)
        sc.rect((180, 165, 222, 268), fill=(24, 28, 26), outline=SOFT_CREAM, width=2.2, radius=5, alpha=0.92)
        sc.rect((193, 157, 209, 165), fill=SOFT_CREAM, alpha=0.9)
        sc.rect((186, 262 - 90 * b1_lvl, 216, 262), fill=AMBER_LIGHT, alpha=0.95, radius=2)
        # Listener battery (draining to red sliver)
        b2_lvl = lerp(0.58, 0.13, ez)
        b2_col = TERRA_RED if b2_lvl < 0.28 else AMBER_LIGHT
        sc.rect((842, 165, 884, 268), fill=(24, 28, 26), outline=SOFT_CREAM, width=2.2, radius=5, alpha=0.92)
        sc.rect((855, 157, 871, 165), fill=SOFT_CREAM, alpha=0.9)
        sc.rect((848, 262 - 90 * b2_lvl, 878, 262), fill=b2_col, alpha=0.95, radius=2)
        return sc.finish_rgb()

    if act == "endless_bubble":
        # Seated face-to-face: speaker's speech bar stretches across right over slumped listener + "z"
        sc.rect((235, FY - 108, 285, FY), fill=(72, 60, 82), alpha=0.7, radius=5)
        sc.rect((795, FY - 108, 845, FY), fill=(72, 60, 82), alpha=0.7, radius=5)
        draw_paper_person(sc, 315, FY, kind="man", facing=1, seated=True, pose="talk")
        draw_paper_person(sc, 755, FY, kind="woman", facing=-1, seated=True,
                          bow_deg=lerp(8.0, 26.0, ez), pose="slump")
        bar_w = lerp(120.0, 440.0, ez)
        cx_b = 370.0 + bar_w * 0.5
        sc.rect((370, 156, 370 + bar_w, 198), fill=SOFT_CREAM, alpha=0.94, radius=20)
        sc.rect((388, 171, min(370 + bar_w - 44, 388 + bar_w * 0.72), 183), fill=(176, 174, 178), alpha=0.85, radius=6)
        sc.circle(370 + bar_w - 22, 177, 7, fill=(155, 154, 160), alpha=0.9)
        if u > 0.35:
            za = ease((u - 0.35) / 0.4)
            sc.text(812, 196 - (t_abs * 14 % 22), "z", size=20, fill=(190, 196, 210), alpha=0.75 * za)
        return sc.finish_rgb()

    if act == "pingpong_hijack":
        # Table-tennis table: listener's muted bubble vs protagonist smashing rapid balls back
        sc.rect((335, FY - 68, 745, FY - 56), fill=(62, 118, 162), alpha=0.92, radius=3)
        sc.rect((536, FY - 96, 544, FY - 56), fill=SOFT_CREAM, alpha=0.85)
        sc.rect((537, FY - 56, 543, FY), fill=(52, 86, 118), alpha=0.85)
        draw_paper_person(sc, 278, FY, kind="man", facing=1, pose="offer")
        draw_paper_person(sc, 802, FY, kind="woman", facing=-1, pose="offer")
        sc.speech_tag(250, 152, pill if (pill and len(pill) <= 7) else "でも自分の…", alpha=0.94)
        sc.speech_tag(830, 152, "", w_override=120, bg=(130, 134, 142), fg=(75, 78, 84), alpha=0.55)
        # Rapid balls flying left -> right
        for k in range(3):
            prog = (t_abs * 1.45 + k * 0.33) % 1.0
            bx = lerp(335, 755, prog)
            by = (FY - 92) - abs(math.sin(prog * math.pi * 1.6)) * 66
            sc.circle(bx, by, 8.5, fill=SOFT_CREAM, alpha=0.95)
        return sc.finish_rgb()

    if act == "height_pushdown":
        # Height chart backdrop + curved terracotta-red arrow pressing listener down
        sc.rect((335, 96, 745, FY), fill=(135, 145, 155), alpha=0.18, outline=(165, 175, 185), width=1.6)
        for ty in range(118, FY, 26):
            tk = 18 if (ty - 118) % 52 == 0 else 10
            sc.line([(335, ty), (335 + tk, ty)], fill=SOFT_CREAM, width=1.6, alpha=0.5)
            sc.line([(745 - tk, ty), (745, ty)], fill=SOFT_CREAM, width=1.6, alpha=0.5)
        draw_paper_person(sc, 425, FY, kind="man", facing=1, scale=1.04, pose="rest")
        bow = lerp(6.0, 28.0, ez)
        draw_paper_person(sc, 635, FY, kind="woman", facing=-1, scale=lerp(0.98, 0.90, ez), bow_deg=bow, pose="slump")
        if u > 0.12:
            pa = ease((u - 0.12) / 0.45)
            arc_pts = [(548, 172), (578, 182), (602, 206), (618, 238)]
            sc.line(arc_pts, fill=TERRA_RED, width=4.2, alpha=0.92 * pa)
            sc.poly([(622, 246), (606, 234), (627, 227)], fill=TERRA_RED, alpha=0.92 * pa)
        return sc.finish_rgb()

    if act == "loudspeaker_wall":
        # Wall of pulsing speaker cones behind talker + tired seated listener with low battery
        pulse = 1.0 + 0.08 * math.sin(t_abs * 11.0)
        for sx_sp in (140, 325, 540, 755, 940):
            sc.circle(sx_sp, 225, 58 * pulse, outline=(120, 134, 136), width=3.5, alpha=0.45)
            sc.circle(sx_sp, 225, 36 * pulse, fill=(32, 38, 40), outline=(140, 154, 156), width=2.2, alpha=0.65)
            sc.circle(sx_sp, 225, 14, fill=(95, 108, 110), alpha=0.7)
        draw_paper_person(sc, 355, FY, kind="man", facing=1, seated=True, pose="talk")
        draw_paper_person(sc, 715, FY, kind="woman", facing=-1, seated=True,
                          bow_deg=lerp(8.0, 24.0, ez), pose="slump")
        sc.rect((772, 116, 830, 142), fill=(26, 30, 30), outline=SOFT_CREAM, width=2, radius=4, alpha=0.88)
        sc.rect((777, 121, 790, 137), fill=TERRA_RED, alpha=0.95)
        return sc.finish_rgb()

    if act == "taxi_leave":
        # Yellow taxi drives away with companions while protagonist stands left behind at TAXI sign
        sc.line([(125, 225), (125, FY)], fill=(150, 146, 136), width=3, alpha=0.8)
        sc.rect((88, 194, 162, 226), fill=(214, 188, 104), alpha=0.9, radius=4)
        sc.text(125, 210, "TAXI", size=16, fill=(32, 28, 22), alpha=0.95)
        draw_paper_person(sc, 285, FY, kind="man", facing=1, pose="offer")
        tx = lerp(520, 880, ez)
        # Minimalist paper-cutout yellow car
        sc.rect((tx - 115, FY - 74, tx + 115, FY - 22), fill=(224, 196, 86), alpha=0.94, radius=10)
        sc.poly([(tx - 70, FY - 74), (tx - 42, FY - 122), (tx + 56, FY - 122), (tx + 84, FY - 74)],
                fill=(224, 196, 86), alpha=0.94)
        sc.poly([(tx - 35, FY - 114), (tx + 8, FY - 114), (tx + 8, FY - 76), (tx - 56, FY - 76)],
                fill=(54, 58, 64), alpha=0.85)
        sc.poly([(tx + 18, FY - 114), (tx + 50, FY - 114), (tx + 72, FY - 76), (tx + 18, FY - 76)],
                fill=(54, 58, 64), alpha=0.85)
        sc.circle(tx - 68, FY - 20, 21, fill=(42, 42, 46), outline=(140, 140, 146), width=3, alpha=0.95)
        sc.circle(tx + 68, FY - 20, 21, fill=(42, 42, 46), outline=(140, 140, 146), width=3, alpha=0.95)
        return sc.finish_rgb()

    if act == "whisper_pillars":
        # Archway pillars: isolated protagonist on far left while two figures whisper on right
        for px_a in (120, 300, 480, 660, 840):
            sc.rect((px_a - 16, 130, px_a + 16, FY), fill=(36, 30, 34), alpha=0.72)
        sc.rect((65, 108, 955, 142), fill=(36, 30, 34), alpha=0.78)
        draw_paper_person(sc, 195, FY, kind="man", facing=1, scale=0.84, alpha=0.52, pose="rest")
        sc.glow(715, 295, 155, AMBER_LIGHT, alpha=0.14)
        draw_paper_person(sc, 665, FY, kind="woman", facing=1, bow_deg=10.0, pose="heart")
        draw_paper_person(sc, 765, FY, kind="blue", facing=-1, bow_deg=8.0, pose="rest")
        sc.text(715, 178 + bob * 0.6, pill if (pill and len(pill) <= 6) else "ひそひそ",
                size=21, fill=SOFT_CREAM, alpha=0.85)
        return sc.finish_rgb()

    if act == "mailbox_empty":
        # Grid of apartment mailboxes: protagonist reaches out, red X over unanswered envelope
        for r_i in range(3):
            for c_i in range(4):
                mx0 = 495 + c_i * 116
                my0 = 128 + r_i * 76
                sc.rect((mx0, my0, mx0 + 102, my0 + 64), fill=(92, 98, 108), alpha=0.55,
                        radius=4, outline=(140, 148, 158), width=1.6)
                sc.rect((mx0 + 22, my0 + 18, mx0 + 80, my0 + 26), fill=(40, 44, 50), alpha=0.75)
        draw_paper_person(sc, 325, FY, kind="man", facing=1, pose="reach")
        ex, ey = 905, 392
        sc.rect((ex - 28, ey - 18, ex + 28, ey + 18), fill=(155, 162, 172), alpha=0.78, radius=3)
        sc.line([(ex - 26, ey - 16), (ex, ey + 3), (ex + 26, ey - 16)], fill=(75, 80, 88), width=2, alpha=0.8)
        sc.line([(ex - 16, ey - 46), (ex + 16, ey - 14)], fill=TERRA_RED, width=4.2, alpha=0.92)
        sc.line([(ex + 16, ey - 46), (ex - 16, ey - 14)], fill=TERRA_RED, width=4.2, alpha=0.92)
        return sc.finish_rgb()

    if act == "conveyor_loop":
        # Revolving conveyor belt of plates + ghost echoes of protagonist repeating same habit
        sc.rect((0, 272, W, 294), fill=(110, 114, 120), alpha=0.75)
        shift = (t_abs * 85.0) % 135.0
        for kx in range(-1, 10):
            dx = kx * 135.0 + shift
            sc.oval((dx - 28, 250, dx + 28, 274), fill=SOFT_CREAM, alpha=0.88)
            sc.rect((dx - 16, 258, dx + 16, 266), fill=TERRA_RED, alpha=0.82, radius=2)
        sc.circle(515, 148, 28, outline=SOFT_CREAM, width=2.4, alpha=0.68)
        sc.text(515, 148, "回転", size=17, fill=SOFT_CREAM, alpha=0.82)
        draw_paper_person(sc, 355, FY, kind="man", facing=1, alpha=0.26, pose="talk")
        draw_paper_person(sc, 520, FY, kind="man", facing=1, seated=True, pose="talk")
        return sc.finish_rgb()

    if act == "ball_to_thorn":
        # Friendly orange ball tossed across morphs mid-air into a sharp crimson spiky thorn ball
        sc.poly([(220, 40), (385, FY), (145, FY)], fill=SOFT_CREAM, alpha=0.06)
        sc.poly([(860, 40), (935, FY), (695, FY)], fill=SOFT_CREAM, alpha=0.06)
        draw_paper_person(sc, 255, FY, kind="man", facing=1, pose="offer")
        draw_paper_person(sc, 825, FY, kind="woman", facing=-1,
                          bow_deg=lerp(0.0, -10.0, clamp((u - 0.5) * 2.0)), pose="offer")
        bx = lerp(345, 725, u)
        by = 258 - math.sin(u * math.pi) * 68
        spiky = clamp((u - 0.42) / 0.25)
        b_col = (
            int(lerp(228, 198, spiky)),
            int(lerp(142, 48, spiky)),
            int(lerp(68, 54, spiky)),
        )
        sc.circle(bx, by, 21, fill=b_col, alpha=0.96)
        if spiky > 0.05:
            for k in range(12):
                ang = k * math.pi / 6.0 + t_abs * 1.8
                r_in, r_out = 18.0, 18.0 + 16.0 * spiky
                p_tip = (bx + math.cos(ang) * r_out, by + math.sin(ang) * r_out)
                p_l = (bx + math.cos(ang - 0.22) * r_in, by + math.sin(ang - 0.22) * r_in)
                p_r = (bx + math.cos(ang + 0.22) * r_in, by + math.sin(ang + 0.22) * r_in)
                sc.poly([p_l, p_tip, p_r], fill=b_col, alpha=0.95)
        return sc.finish_rgb()

    if act == "phone_kidoku":
        # Night bedroom: protagonist sits on bed staring at smartphone ("既読"), clock spins
        sc.circle(165, 155, 36, fill=(40, 48, 62), outline=(170, 180, 196), width=2.4, alpha=0.82)
        ang_m = t_abs * 3.8
        sc.line([(165, 155), (165 + math.cos(ang_m) * 24, 155 + math.sin(ang_m) * 24)],
                fill=SOFT_CREAM, width=2.4, alpha=0.85)
        sc.line([(165, 155), (165 + math.cos(ang_m * 0.2) * 15, 155 + math.sin(ang_m * 0.2) * 15)],
                fill=SOFT_CREAM, width=2.8, alpha=0.85)
        # Bed
        sc.rect((270, FY - 44, 650, FY), fill=(86, 96, 114), alpha=0.85, radius=6)
        sc.rect((270, FY - 112, 292, FY), fill=(68, 76, 92), alpha=0.9, radius=4)
        draw_paper_person(sc, 455, FY - 14, kind="man", facing=1, seated=True, bow_deg=14.0, pose="phone")
        sc.glow(518, 255, 68, (150, 200, 255), alpha=0.22)
        sc.rect((665, 140, 915, 295), fill=(48, 62, 86), alpha=0.55, radius=8)
        sc.speech_tag(645, 182, pill if (pill and len(pill) <= 5) else "既読",
                      bg=(188, 204, 224), fg=(30, 38, 52), alpha=0.9)
        if int(t_abs * 3) % 2 == 0:
            sc.text(432, 184, "💢", size=20, fill=TERRA_RED, alpha=0.88)
        return sc.finish_rgb()

    if act == "overwater_plant":
        # Potted green plant between two people: speaker meddles excessively while partner pulls back
        sc.rect((120, FY - 64, 960, FY - 58), fill=(130, 138, 126), alpha=0.45)
        draw_paper_person(sc, 370, FY, kind="man", facing=1, bow_deg=12.0, pose="offer")
        draw_paper_person(sc, 745, FY, kind="woman", facing=-1, pose="heart")
        sc.speech_tag(252, 165, pill if (pill and len(pill) <= 7) else "", wave_lines=not pill, alpha=0.92)
        # Terracotta pot + green plant
        sc.poly([(506, FY - 56), (564, FY - 56), (554, FY), (516, FY)], fill=(168, 98, 58), alpha=0.95)
        sc.line([(535, FY - 56), (535, FY - 135)], fill=SAGE_GREEN, width=4.5, alpha=0.95)
        sc.oval((496, FY - 132, 535, FY - 104), fill=SAGE_GREEN, alpha=0.92)
        sc.oval((535, FY - 146, 576, FY - 118), fill=SAGE_GREEN, alpha=0.92)
        # Water droplets falling onto plant
        for k in range(3):
            dy = ((t_abs * 95 + k * 28) % 66)
            sc.circle(470 + k * 18, 265 + dy, 3.5, fill=(165, 212, 235), alpha=0.8)
        return sc.finish_rgb()

    if act == "glass_passby":
        # Translucent glass frame in center; man and woman walk past each other without noticing
        sc.rect((355, 118, 725, FY), fill=(185, 200, 214), alpha=0.14, outline=(195, 208, 220), width=3.5)
        sc.line([(540, 118), (540, FY)], fill=(195, 208, 220), width=2.4, alpha=0.45)
        mx = lerp(635, 435, u)
        wx = lerp(445, 645, u)
        draw_paper_person(sc, wx, FY, kind="woman", facing=1, scale=0.84, alpha=0.68,
                          pose="rest", walk_phase=t_abs * 8.5)
        draw_paper_person(sc, mx, FY, kind="man", facing=-1, scale=1.0, alpha=0.95,
                          pose="rest", walk_phase=t_abs * 8.5 + 1.4)
        return sc.finish_rgb()

    if act == "bench_wall":
        # Pale moon overhead; two people back-to-back as a dark dividing wall rises between them
        sc.circle(415, 136, 26, fill=(196, 204, 214), alpha=0.65)
        sc.rect((190, FY - 44, 480, FY - 36), fill=(120, 126, 134), alpha=0.75, radius=2)
        draw_paper_person(sc, lerp(310, 255, ez), FY, kind="man", facing=-1, bow_deg=12.0, pose="slump")
        draw_paper_person(sc, lerp(380, 435, ez), FY, kind="woman", facing=1, bow_deg=10.0, pose="slump")
        # Right vignette box: dividing bar rising across table
        sc.rect((565, 112, 980, FY + 4), fill=(68, 78, 88), alpha=0.36, radius=6)
        sc.rect((685, FY - 58, 860, FY - 50), fill=(140, 148, 156), alpha=0.8)
        draw_paper_person(sc, 655, FY, kind="man", facing=1, scale=0.78, seated=True, pose="rest")
        draw_paper_person(sc, 890, FY, kind="blue", facing=-1, scale=0.78, seated=True, pose="rest")
        wall_h = lerp(20.0, 195.0, ez)
        sc.rect((768, FY - 50 - wall_h, 777, FY - 50), fill=(24, 28, 34), alpha=0.95)
        return sc.finish_rgb()

    if act == "train_stars":
        # Commuter train carriage windows: 3 pairs seated, each with the same gentle gold star above
        sc.rect((35, 112, W - 35, 126), fill=(128, 134, 144), alpha=0.6)
        for wx0 in (110, 425, 740):
            sc.rect((wx0, 146, wx0 + 230, 252), fill=(26, 30, 38), outline=(110, 118, 128),
                    width=3, radius=10, alpha=0.85)
            sc.glow(wx0 + 115, 198, 42, AMBER_LIGHT, alpha=0.18)
            sc.text(wx0 + 115, 198, "★", size=26, fill=AMBER_LIGHT, alpha=0.92)
        draw_paper_person(sc, 165, FY, kind="man", facing=1, scale=0.84, seated=True, pose="talk")
        draw_paper_person(sc, 285, FY, kind="woman", facing=-1, scale=0.84, seated=True, pose="rest")
        draw_paper_person(sc, 480, FY, kind="blue", facing=1, scale=0.84, seated=True, pose="rest")
        draw_paper_person(sc, 600, FY, kind="man", facing=-1, scale=0.84, seated=True, pose="offer")
        draw_paper_person(sc, 795, FY, kind="taupe", facing=1, scale=0.84, seated=True, pose="rest")
        draw_paper_person(sc, 915, FY, kind="blue", facing=-1, scale=0.84, seated=True, pose="rest")
        return sc.finish_rgb()

    if act == "mirror_pause":
        # Quiet desk: ON AIR dims -> white || pause bars appear as protagonist looks into hand mirror
        on_alpha = clamp(1.0 - ez * 1.4)
        sc.rect((145, 152, 285, 198), fill=(86, 36, 38), alpha=0.35 + 0.45 * on_alpha, radius=6)
        sc.text(215, 175, "ON AIR", size=20, fill=(215, 125, 125), alpha=0.45 + 0.5 * on_alpha)
        sc.rect((395, FY - 72, 745, FY - 62), fill=(88, 76, 82), alpha=0.75, radius=3)
        draw_paper_person(sc, 535, FY, kind="man", facing=1, seated=True, pose="mirror")
        if u > 0.22:
            pa = ease((u - 0.22) / 0.35)
            sc.rect((650, 148, 662, 198), fill=SOFT_CREAM, alpha=0.94 * pa, radius=2)
            sc.rect((674, 148, 686, 198), fill=SOFT_CREAM, alpha=0.94 * pa, radius=2)
        return sc.finish_rgb()

    if act == "warm_house_heart":
        # Starry sky + cozy home with warm glowing window + protagonist holding warm chest light
        for sx_s, sy_s, sr_s, ph_s, op_s in STARS:
            tw = op_s * (0.55 + 0.45 * math.sin(t_abs * 2.2 + ph_s))
            sc.circle(sx_s, sy_s, sr_s, fill=SOFT_CREAM, alpha=tw)
        # House
        sc.poly([(585, 225), (735, 118), (885, 225)], fill=(78, 64, 52), alpha=0.94)
        sc.rect((612, 225, 858, FY), fill=(72, 58, 48), alpha=0.94)
        sc.glow(735, 310, 95, AMBER_LIGHT, alpha=0.24)
        for wx_i in (0, 1):
            for wy_i in (0, 1):
                sc.rect((696 + wx_i * 42, 274 + wy_i * 42, 730 + wx_i * 42, 308 + wy_i * 42),
                        fill=AMBER_LIGHT, alpha=0.95, radius=2)
        draw_paper_person(sc, 345, FY, kind="man", facing=1, pose="offer")
        sc.glow(372, 295, 48, AMBER_LIGHT, alpha=0.45)
        sc.circle(372, 295, 10, fill=AMBER_LIGHT, alpha=0.95)
        return sc.finish_rgb()

    if act == "trees_distance":
        # Three calm rounded green trees spaced evenly + soft vertical light beams framing comfortable distance
        for tx_t, r_t in ((225, 96), (540, 108), (855, 96)):
            sc.rect((tx_t - 9, 250, tx_t + 9, FY), fill=(72, 56, 46), alpha=0.88)
            sc.circle(tx_t, 196, r_t, fill=(76, 108, 86), alpha=0.78)
        sc.poly([(335, 40), (435, FY), (295, FY)], fill=SOFT_CREAM, alpha=0.09)
        sc.poly([(745, 40), (785, FY), (645, FY)], fill=SOFT_CREAM, alpha=0.09)
        draw_paper_person(sc, 365, FY, kind="man", facing=1, pose="rest")
        draw_paper_person(sc, 715, FY, kind="woman", facing=-1, pose="rest")
        return sc.finish_rgb()

    if act == "cafe_harmony":
        # Warm cafe lanterns where friends/partners sit or walk together in warm connection
        for lx in (150, 345, 540, 735, 930):
            sc.glow(lx, 78, 66, AMBER_LIGHT, alpha=0.22)
            sc.circle(lx, 78, 24, fill=(198, 138, 78), alpha=0.78)
        draw_paper_person(sc, lerp(295, 325, ez), FY, kind="blue", facing=1, scale=0.92,
                          pose="rest", walk_phase=t_abs * 5.0)
        draw_paper_person(sc, lerp(415, 440, ez), kind="blue", floor_y=FY, facing=1, scale=0.94,
                          pose="rest", walk_phase=t_abs * 5.0 + 1.0)
        draw_paper_person(sc, 565, FY, kind="man", facing=1, scale=1.0,
                          pose="offer", walk_phase=t_abs * 5.0 + 2.0)
        draw_paper_person(sc, lerp(720, 695, ez), FY, kind="woman", facing=-1, scale=0.96,
                          pose="offer", walk_phase=t_abs * 5.0 + 3.0)
        if pill:
            sc.speech_tag(630, 170, pill, alpha=0.92 * ease(u / 0.35))
        return sc.finish_rgb()

    # Default / "moon_share": iconic @tosi_hitomote twilight hill + tree silhouette + warm full moon shared together
    for sx_s, sy_s, sr_s, ph_s, op_s in STARS[:14]:
        sc.circle(sx_s, sy_s, sr_s, fill=SOFT_CREAM, alpha=op_s * 0.65)
    # Soft rolling hills & right tree silhouette
    sc.oval((-120, FY - 78, 640, FY + 70), fill=(84, 58, 52), alpha=0.55)
    sc.oval((420, FY - 64, 1200, FY + 80), fill=(72, 50, 46), alpha=0.55)
    sc.rect((922, FY - 115, 934, FY - 4), fill=(44, 30, 26), alpha=0.88)
    sc.circle(928, FY - 155, 48, fill=(52, 36, 32), alpha=0.88)
    sc.circle(896, FY - 135, 34, fill=(52, 36, 32), alpha=0.88)
    sc.circle(960, FY - 135, 34, fill=(52, 36, 32), alpha=0.88)

    # Warm glowing golden moon between them
    moon_y = lerp(195, 255, ez)
    sc.glow(540, moon_y, 145, AMBER_LIGHT, alpha=0.26)
    sc.circle(540, moon_y, 58, fill=(244, 222, 168), alpha=0.96)

    mx = lerp(365, 420, ez)
    wx = lerp(715, 660, ez)
    draw_paper_person(sc, mx, FY, kind="man", facing=1, bow_deg=lerp(2.0, 8.0, ez), pose="offer")
    draw_paper_person(sc, wx, FY, kind="woman", facing=-1, bow_deg=lerp(2.0, 8.0, ez), pose="offer")
    if pill:
        sc.speech_tag(540, 138, pill, alpha=0.92 * ease(u / 0.35))
    return sc.finish_rgb()


FALLBACK_RED_TOKENS = (
    "自分の欲", "仲がいい人", "壊れやすい", "離れていく", "近すぎ", "聞かれていない話",
    "言わない", "言ってはいけない", "口癖", "本音", "押しつけ", "否定", "我慢",
    "距離", "無自覚", "認められたい", "悪口", "すれ違い", "孤独", "信頼",
)


def _highlight_mask(text: str, keywords: tuple[str, ...]) -> list[bool]:
    """Choose tasteful terracotta-red focal spans inside a Top or Bottom Mincho card line."""
    mask = [False] * len(text)

    # 1. Quoted phrases 「…」 (highlight inside quotes or full quote)
    in_q = False
    for i, ch in enumerate(text):
        if ch == "「":
            in_q = True
        if in_q:
            mask[i] = True
        if ch == "」":
            in_q = False

    # 2. Explicit story keywords (up to ~55% of line so whole line never turns all-red)
    for kw in sorted(set(keywords) | set(FALLBACK_RED_TOKENS), key=len, reverse=True):
        if not kw or len(kw) >= len(text):
            continue
        idx = text.find(kw)
        if idx != -1 and (sum(mask) + len(kw)) <= max(6, int(len(text) * 0.62)):
            for k in range(idx, idx + len(kw)):
                mask[k] = True

    # 3. Numeric hooks like 6つの / 3選 / 5つ
    for m in re.finditer(r"\d+[つ選個秒年割%]+", text):
        for k in range(m.start(), m.end()):
            mask[k] = True

    return mask


def _draw_mincho_colored_line(draw: ImageDraw.ImageDraw, cx: float, cy: float,
                              text: str, font, mask: list[bool]):
    total_w = sum(draw.textlength(ch, font=font) for ch in text)
    x = cx - total_w * 0.5
    for ch, is_red in zip(text, mask):
        cw = draw.textlength(ch, font=font)
        col = INK_RED if is_red else INK_DARK
        draw.text((x + cw * 0.5, cy), ch, font=font, fill=col, anchor="mm")
        x += cw


def _split_masthead_two_rows(masthead: str) -> list[str]:
    rows = [r.strip() for r in (masthead or "").splitlines() if r.strip()]
    if len(rows) >= 2:
        return rows[:2]
    if not rows:
        return [""]
    s = rows[0]
    if len(s) <= 10:
        return [s]
    if "、" in s:
        h, _, t = s.partition("、")
        if h and t:
            return [h + "、", t]
    mid = len(s) // 2
    best = mid
    for off in range(6):
        for cand in (mid + off, mid - off):
            if 3 <= cand <= len(s) - 3 and s[cand - 1] in "はがをにでとのもへや":
                best = cand
                break
        if best != mid:
            break
    return [s[:best], s[best:]]


def _derive_footer_text(kicker: str, masthead: str, keywords: tuple[str, ...]) -> str:
    k = (kicker or "").strip()
    if len(k) >= 6:
        return k
    # Auto-derive a punchy @tosi_hitomote bottom summary strip when story only had a short 2-4 char label kicker
    flat = (masthead or "").replace("\n", "")
    if "口癖" in flat:
        return "口癖の裏にある「認められたい」心理"
    if "夫婦" in flat:
        return "一番近い関係を壊すのは「言葉の油断」"
    if keywords:
        return f"人間関係を左右する「{keywords[0]}」の正体"
    return f"{k or '人間関係'}のすれ違いが起きる本当の理由"


@lru_cache(maxsize=8)
def _base_full_rgb(masthead: str, footer_text: str, keywords: tuple[str, ...]) -> Image.Image:
    """Render static 2x-supersampled outer frame: #090c15 background + Top White Mincho Card + Bottom White Hook Strip."""
    # Draw at 2x for razor-sharp rounded corners and Mincho serifs
    c2 = Image.new("RGBA", (W * 2, H * 2), (*OUTER_BG, 255))

    # Subtle drop shadows under Top and Bottom white cards
    sh_layer = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh_layer, "RGBA")
    ds.rounded_rectangle((86 * 2, 386 * 2, 994 * 2, 630 * 2), radius=24, fill=(0, 0, 0, 120))
    ds.rounded_rectangle((66 * 2, 1310 * 2, 1014 * 2, 1410 * 2), radius=20, fill=(0, 0, 0, 120))
    sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=14))
    c2 = Image.alpha_composite(c2, sh_layer)

    d = ImageDraw.Draw(c2, "RGBA")
    # Top White Rounded Card (x=86..994, y=380..624)
    d.rounded_rectangle((86 * 2, 380 * 2, 994 * 2, 624 * 2), radius=24, fill=(255, 255, 255, 255))

    rows = _split_masthead_two_rows(masthead)
    # Ensure at least one focal red phrase across the top card
    masks = [_highlight_mask(r, keywords) for r in rows]
    if rows and not any(any(m) for m in masks):
        target = rows[-1]
        n_hi = min(len(target), max(3, len(target) // 2))
        masks[-1] = [i < n_hi for i in range(len(target))]

    if len(rows) == 1:
        sz = 64
        while sz > 40 and d.textlength(rows[0], font=font_mincho(sz * 2)) > 836 * 2:
            sz -= 2
        _draw_mincho_colored_line(d, W, 502 * 2, rows[0], font_mincho(sz * 2), masks[0])
    else:
        sz1, sz2 = 60, 62
        while sz1 > 38 and d.textlength(rows[0], font=font_mincho(sz1 * 2)) > 836 * 2:
            sz1 -= 2
        while sz2 > 38 and d.textlength(rows[1], font=font_mincho(sz2 * 2)) > 836 * 2:
            sz2 -= 2
        _draw_mincho_colored_line(d, W, 456 * 2, rows[0], font_mincho(sz1 * 2), masks[0])
        _draw_mincho_colored_line(d, W, 550 * 2, rows[1], font_mincho(sz2 * 2), masks[1])

    # Bottom White Rounded Strip (snugly hugs footer text at y=1304..1404)
    if footer_text:
        f_mask = _highlight_mask(footer_text, keywords)
        if not any(f_mask):
            n_hi = min(len(footer_text), max(3, len(footer_text) // 2))
            f_mask = [i < n_hi for i in range(len(footer_text))]
        fsz = 47
        while fsz > 30 and d.textlength(footer_text, font=font_mincho(fsz * 2)) > 884 * 2:
            fsz -= 2
        f_font = font_mincho(fsz * 2)
        tw2 = d.textlength(footer_text, font=f_font)
        hw2 = max(320 * 2, min(476 * 2, round(tw2 * 0.5 + 48 * 2)))
        cx2 = W  # 540 * 2 in 2x canvas
        d.rounded_rectangle((cx2 - hw2, 1304 * 2, cx2 + hw2, 1404 * 2), radius=20, fill=(255, 255, 255, 255))
        _draw_mincho_colored_line(d, W, 1354 * 2, footer_text, f_font, f_mask)

    return c2.resize((W, H), Image.Resampling.LANCZOS).convert("RGB")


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
        if len(raw) <= 20:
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
    return rows[:2]


@lru_cache(maxsize=128)
def _full_sub_overlay(rows: tuple[str, ...]) -> tuple[Image.Image, int]:
    """Pre-render crisp 2-line white Gothic Bold subtitle overlay for the bottom of the 16:9 stage."""
    band_h = 152
    layer = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    size = 39
    while size > 28 and max(d.textlength(r, font=font_sans_bold(size)) for r in rows) > 950:
        size -= 2
    fs = font_sans_bold(size)
    line_h = round(size * 1.42)
    cy0 = (band_h // 2 + 8) - (len(rows) - 1) * (line_h // 2)
    for idx, row in enumerate(rows):
        y = cy0 + idx * line_h
        d.text((W * 0.5, y + 2), row, font=fs, fill=(0, 0, 0, 175), anchor="mm",
               stroke_width=3, stroke_fill=(0, 0, 0, 175))
        d.text((W * 0.5, y), row, font=fs, fill=(252, 252, 254, 255), anchor="mm",
               stroke_width=1, stroke_fill=(18, 20, 28, 220))
    return layer, size


def _paint_progressive_sub_onto(stage_rgb: Image.Image, rows: tuple[str, ...], reveal_share: float) -> Image.Image:
    band_h = 152
    y_top = SH - band_h
    if reveal_share >= 0.999:
        ov, _ = _full_sub_overlay(rows)
        sub_patch = stage_rgb.crop((0, y_top, W, SH)).convert("RGBA")
        sub_patch = Image.alpha_composite(sub_patch, ov)
        out = stage_rgb.copy()
        out.paste(sub_patch.convert("RGB"), (0, y_top))
        return out

    total_chars = sum(len(r) for r in rows)
    revealed = clamp(reveal_share) * total_chars
    _, size = _full_sub_overlay(rows)
    fs = font_sans_bold(size)
    line_h = round(size * 1.42)
    cy0 = (band_h // 2 + 8) - (len(rows) - 1) * (line_h // 2)

    ov = Image.new("RGBA", (W, band_h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    g_idx = 0
    for idx, row in enumerate(rows):
        y = cy0 + idx * line_h
        total_w = sum(d.textlength(ch, font=fs) for ch in row)
        cx = W * 0.5 - total_w * 0.5
        for ch in row:
            cw = d.textlength(ch, font=fs)
            alpha = clamp((revealed - g_idx) / 1.25)
            if alpha > 0.01:
                ez = ease(alpha)
                dy = round(3.0 * (1.0 - ez))
                a_fg = int(255 * ez)
                a_sh = int(175 * ez)
                d.text((cx + cw * 0.5, y + dy + 2), ch, font=fs, fill=(0, 0, 0, a_sh), anchor="mm",
                       stroke_width=3, stroke_fill=(0, 0, 0, a_sh))
                d.text((cx + cw * 0.5, y + dy), ch, font=fs, fill=(252, 252, 254, a_fg), anchor="mm",
                       stroke_width=1, stroke_fill=(18, 20, 28, int(215 * ez)))
            cx += cw
            g_idx += 1

    sub_patch = stage_rgb.crop((0, y_top, W, SH)).convert("RGBA")
    sub_patch = Image.alpha_composite(sub_patch, ov)
    out = stage_rgb.copy()
    out.paste(sub_patch.convert("RGB"), (0, y_top))
    return out


def assemble_neon_frame(stage: Image.Image, masthead: str, caption_text: str, keywords: tuple,
                        reveal_share: float = 1.0, footer_text: str = "") -> Image.Image:
    full = _base_full_rgb(masthead, footer_text, keywords).copy()
    st_rgb = stage.convert("RGB") if stage.mode != "RGB" else stage
    rows = tuple(_wrap_neon_subtitle(caption_text))
    if rows:
        st_rgb = _paint_progressive_sub_onto(st_rgb, rows, reveal_share)
    full.paste(st_rgb, (0, STAGE_TOP))
    return full


def _auto_act_for_line(line_text: str, seq_cursor: int) -> str:
    t = line_text or ""
    rules = (
        (("離れていく", "誘わなく"), "cafe_drift"),
        (("すごいと思われ", "無自覚"), "elevator_ego"),
        (("いい人のつもり", "盛り上げて"), "halo_preach"),
        (("でも", "自分の場合", "戦いに"), "pingpong_hijack"),
        (("下げる", "比べ", "大きく見せる"), "height_pushdown"),
        (("延々と", "昔の話", "長くなる"), "endless_bubble"),
        (("疲れ", "削り取", "息苦しく"), "battery_drain"),
        (("陰で", "ひそひそ"), "whisper_pillars"),
        (("教えてくれない", "本音を話さなく"), "mailbox_empty"),
        (("繰り返して", "同じこと"), "conveyor_loop"),
        (("悪口", "正論", "否定"), "ball_to_thorn"),
        (("既読", "返事が遅い"), "phone_kidoku"),
        (("ためを思って", "押しつけ", "口出し"), "overwater_plant"),
        (("すれ違い", "気づかない"), "glass_passby"),
        (("誰だって同じ", "寂しい", "認めて"), "train_stars"),
        (("一回気づく", "うなずいて", "立ち止ま"), "mirror_pause"),
        (("距離", "受け止め"), "trees_distance"),
        (("ありがとう", "ごめん", "残しておく"), "moon_share"),
    )
    for triggers, act_name in rules:
        if any(w in t for w in triggers):
            return act_name
    return AUTO_ACT_SEQUENCE[seq_cursor % len(AUTO_ACT_SEQUENCE)]


def _build_stage_segments(beats, release, intervals, captions) -> list[dict]:
    """Expand scenes into rapid (~3–4s sentence-by-sentence) paper-cutout metaphor stage segments."""
    from . import render as R

    extra = getattr(release, "extra", None) or {}
    raw_specs = extra.get("scene_neons") or [None] * len(beats)

    line_times = []
    cap_cursor = 0
    total_chunks = sum(len(R.caption_chunks(ln)) for b in beats for ln in b.lines)
    for beat, (s_start, s_end) in zip(beats, intervals):
        bt = []
        if total_chunks == len(captions) and total_chunks > 0:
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
    seq_cursor = 0
    last_act = None

    for b_idx, (beat, (s_start, s_end)) in enumerate(zip(beats, intervals)):
        spec = raw_specs[b_idx] if b_idx < len(raw_specs) else None
        bt = line_times[b_idx]
        if isinstance(spec, list) and spec:
            for item_i, item in enumerate(spec):
                l0 = int(item.get("from_line", item_i))
                l1 = int(spec[item_i + 1].get("from_line", len(bt))) - 1 if item_i + 1 < len(spec) else len(bt) - 1
                l0 = max(0, min(len(bt) - 1, l0))
                l1 = max(l0, min(len(bt) - 1, l1))
                seg_st = s_start if item_i == 0 else bt[l0][0]
                seg_en = s_end if item_i + 1 == len(spec) else bt[min(len(bt) - 1, l1 + 1)][0]
                split_ln = int(item.get("split_line", min(l1, l0 + 1)))
                split_t = max(0.4, bt[max(l0, min(l1, split_ln))][0] - seg_st) if l1 > l0 else (seg_en - seg_st) * 0.5
                use_spec = dict(item)
                if "bg" not in use_spec:
                    use_spec["bg"] = DEFAULT_PALETTES[len(segments) % len(DEFAULT_PALETTES)]
                segments.append({"start": seg_st, "end": max(seg_st + 0.2, seg_en), "split": split_t, "spec": use_spec})
        elif isinstance(spec, dict) and len(bt) <= 2:
            use_spec = dict(spec)
            if "bg" not in use_spec:
                use_spec["bg"] = DEFAULT_PALETTES[len(segments) % len(DEFAULT_PALETTES)]
            split_t = (s_end - s_start) * 0.5
            segments.append({"start": s_start, "end": max(s_start + 0.2, s_end), "split": split_t, "spec": use_spec})
        else:
            # Multi-line scene without per-line list: automatically create 1 visual metaphor cut per sentence!
            base_bg = spec.get("bg") if isinstance(spec, dict) else None
            for ln_i, (ln_txt, (lst, len_t)) in enumerate(zip(beat.lines, bt)):
                act_name = (spec.get("act") if (isinstance(spec, dict) and ln_i == 0 and spec.get("act"))
                            else _auto_act_for_line(ln_txt, seq_cursor))
                act_name = LEGACY_MAP.get(act_name, act_name)
                if act_name == last_act:
                    seq_cursor += 1
                    act_name = AUTO_ACT_SEQUENCE[seq_cursor % len(AUTO_ACT_SEQUENCE)]
                last_act = act_name
                seq_cursor += 1
                item_spec = {
                    "act": act_name,
                    "bg": base_bg if (base_bg and ln_i == 0) else DEFAULT_PALETTES[len(segments) % len(DEFAULT_PALETTES)],
                }
                segments.append({
                    "start": s_start if ln_i == 0 else lst,
                    "end": s_end if ln_i == len(bt) - 1 else bt[ln_i + 1][0],
                    "split": max(0.35, (len_t - lst) * 0.5),
                    "spec": item_spec,
                })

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
    footer_text = _derive_footer_text(release.kicker, masthead, keywords)
    segments = _build_stage_segments(beats, release, intervals, captions)

    # Cover thumbnail
    seg0 = segments[0]
    cov_t = min(1.2, (seg0["end"] - seg0["start"]) * 0.55)
    stage0 = paint_metaphor_stage(seg0["spec"], cov_t, seg0["split"], seg0["end"] - seg0["start"], cov_t)
    cover = assemble_neon_frame(stage0, masthead, captions[0].text if captions else "", keywords,
                                reveal_share=1.0, footer_text=footer_text)
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    cmd = _audio_cmd(wav, release, duration, out / "video.mp4")
    cue = 0
    seg_idx = 0
    frame_index = 0
    fade = 0.24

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

                cap_txt, share = "", 1.0
                if captions:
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

                frame = assemble_neon_frame(stage, masthead, cap_txt, keywords,
                                            reveal_share=share, footer_text=footer_text)
                if duration - moment < 0.65:
                    edge = ease(max(0.0, (duration - moment) / 0.65))
                    frame = Image.blend(Image.new("RGB", (W, H), OUTER_BG), frame, edge)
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
    footer_text = _derive_footer_text(release.kicker, masthead, keywords)
    fake_intervals = [(i * 10.0, (i + 1) * 10.0) for i in range(len(beats))]
    segments = _build_stage_segments(beats, release, fake_intervals, [])

    all_lines = [R.caption_chunks(ln)[0] for b in beats for ln in b.lines] or [""]
    tiles = []
    for idx, seg in enumerate(segments):
        s_dur = max(1.0, seg["end"] - seg["start"])
        t_loc = s_dur * 0.55
        stage = paint_metaphor_stage(seg["spec"], t_loc, seg["split"], s_dur, seg["start"] + t_loc)
        cap = all_lines[min(len(all_lines) - 1, idx)]
        frame = assemble_neon_frame(stage, masthead, cap, keywords, reveal_share=1.0, footer_text=footer_text)
        name = f"seg-{idx + 1:02}"
        frame.save(out / f"{name}.jpg", quality=88)
        tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))

    columns = min(5, max(1, len(tiles)))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), OUTER_BG)
    for idx, tile in enumerate(tiles):
        sheet.paste(tile, (10 + idx % columns * 415, 10 + idx // columns * 730))
    close_clips()
    sheet.save(out / "sheet.jpg", quality=86)
    (out / "edits.md").write_text("# Sân khấu hoạt hình cắt giấy 2D tâm lý học (khung neon — Kênh 13)\n", encoding="utf-8")
