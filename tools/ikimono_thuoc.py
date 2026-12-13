"""Channel 13 ("ikimono", 12/12/2026): a ruler drawn in code under a creature, for a line that tells its size.

    python tools/ikimono_thuoc.py <picture> <out.mp4> [--cm 50] [--unit cm] [--span 1] [--seconds 4.6] [--length 740]
                                  [--dark 28]

<picture>: the creature photographed on a dark ground (a museum specimen on black: Commons has many), seen from above
or from the side; it is cut out of its ground (what is darker than --dark is taken away), set on a dark green page,
and a yellow ruler draws itself under it from one end to the other, its ticks every 5 (labels every 10) and the
figure counting up to --cm. The clip is 1080 x 720 (the 3:2 window of the frame, nothing cut), --seconds long (the
picture's time on screen plus half a second: the next picture fades in over it), 30 frames a second, no sound.
The creature is drawn --length pixels long whatever its true size: the ruler is the comparison, not the picture.
It is kept as stories/media/<story>/<name>.mp4 with <name>.credit.txt (「コードで描いた比較（写真: <its credit>）」)
and picked as `file:` with "move": "hold" and its "note" (「体長 約50cm」). Needs Pillow and ffmpeg.
--unit names the unit the figure is in (cm by default; mm for a small creature: a figure under 2 is marked every tenth,
「0.2」「0.4」…). --span is the creature's share of the ruler (1 by default: the creature as long as the figure); under
1 the ruler runs on past the creature, for a line that says it is shorter than the figure (#208, 2026-12-13-kumamushi:
「体長は1ミリにも満たず」, --cm 1 --unit mm --span 0.6).
The trial of 12/12/2026 (stories/2026-12-12-thu-ikimono-guso.json, 03-50cm.mp4) was drawn from
Bathynomus giganteus (MNHN-IU-2013-2920) 001.jpeg of Wikimedia Commons with the defaults.
"""
import argparse
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 720, 30
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
YELLOW, INK = (255, 212, 59, 255), (5, 8, 6, 255)


def ease(value):
    value = min(1.0, max(0.0, value))
    return value * value * (3 - 2 * value)


def page():
    """The dark green page, a faint light behind the creature."""
    small = Image.new("RGB", (108, 72))
    pixels = small.load()
    for y in range(72):
        for x in range(108):
            glow = max(0.0, 1 - ((x - 54) ** 2 / 64 ** 2 + (y - 32) ** 2 / 46 ** 2) ** 0.5) ** 2
            pixels[x, y] = (round(6 + 16 * glow), round(12 + 34 * glow), round(9 + 22 * glow))
    return small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(6))


def cut_out(path, dark):
    """The creature without its dark ground, cut to what it holds."""
    photo = Image.open(path).convert("RGB")
    alpha = photo.convert("L").point(lambda v: 0 if v < dark else min(255, (v - dark) * 6))
    alpha = alpha.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    photo.putalpha(alpha)
    return photo.crop(alpha.point(lambda v: 255 if v > 60 else 0).getbbox())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("picture")
    parser.add_argument("out")
    parser.add_argument("--cm", type=float, default=50, help="the figure the ruler counts to")
    parser.add_argument("--unit", default="cm", help="the unit of the figure (cm, mm)")
    parser.add_argument("--span", type=float, default=1.0, help="the creature's share of the ruler's length")
    parser.add_argument("--seconds", type=float, default=4.6)
    parser.add_argument("--length", type=int, default=740, help="the creature's length in pixels")
    parser.add_argument("--dark", type=int, default=28, help="what is darker than this is the ground")
    args = parser.parse_args()
    creature = cut_out(args.picture, args.dark)
    length = args.length
    creature = creature.resize((length, round(creature.height * length / creature.width)), Image.Resampling.LANCZOS)
    if creature.height > 520:   # a tall creature (seen from the side, legs down) is made smaller to leave the ruler room
        length = round(length * 520 / creature.height)
        creature = creature.resize((length, 520), Image.Resampling.LANCZOS)
    span = min(1.0, max(0.2, args.span))
    ruler_length = min(round(length / span), W - 240)   # the ruler, as long as the creature or longer; its figure fits
    if length > ruler_length * span:   # the ruler could not grow: the creature is made smaller to keep its share
        length = round(ruler_length * span)
        creature = creature.resize((length, round(creature.height * length / creature.width)), Image.Resampling.LANCZOS)
    rx = (W - ruler_length) // 2
    x0, y0 = rx + (round(ruler_length * span) - length) // 2 if span < 1 else rx, 262 - creature.height // 2
    base = page().convert("RGBA")
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 170), (x0 + 10, y0 + 24), creature.getchannel("A"))
    base.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(creature, (x0, y0))
    small, big = ImageFont.truetype(FONT, 34), ImageFont.truetype(FONT, 64)
    ruler = y0 + creature.height + 46
    step = 5 if args.cm >= 20 else 1 if args.cm >= 2 else 0.1
    marks = round(args.cm / step)
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
               "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", args.out]
    pipe = subprocess.Popen(command, stdin=subprocess.PIPE)
    for number in range(round(args.seconds * FPS)):
        moment = number / FPS
        frame = base.copy()
        draw = ImageDraw.Draw(frame)
        grow = ease((moment - 0.4) / 2.0)   # the ruler draws itself from 0.4 s to 2.4 s
        end = rx + ruler_length * grow
        if grow > 0:
            draw.rectangle((rx, ruler, end, ruler + 8), fill=YELLOW)
            for mark in range(marks + 1):
                x = rx + ruler_length * mark / marks
                if x <= end + 0.5:
                    tall = 34 if mark % 2 == 0 else 20
                    draw.rectangle((x - 2, ruler - tall + 8, x + 2, ruler + 8), fill=YELLOW)
                    if mark % 2 == 0 and mark < marks:
                        draw.text((x, ruler + 22), f"{mark * step:g}", font=small, fill=(240, 240, 240, 255), anchor="mt")
            shown = f"{args.cm:g}" if grow >= 1 else f"{args.cm * grow:.1f}" if step < 1 else f"{round(args.cm * grow)}"
            draw.text((end, ruler + 18), f"{shown}{args.unit}", font=big if grow >= 1 else small,
                      fill=YELLOW, anchor="mt", stroke_width=4, stroke_fill=INK)
        pipe.stdin.write(frame.convert("RGB").tobytes())
    pipe.stdin.close()
    if pipe.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{args.out}: {args.seconds} s, {W}x{H}")


if __name__ == "__main__":
    main()
