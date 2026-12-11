"""Make a tall drawing of channel 14 (`fushi`) show its whole width in the vertical frame.

ChatGPT draws the pictures 2:3 (1024×1536); the frame is 9:16, so filling it cuts about a tenth off each side, and a
person drawn near a side loses half the face (coordination rule 2d). This pads the drawing above and below to 9:16 with
a blurred, darkened copy of itself, feathered into it, so that the frame shows it edge to edge:

    python tools/fushi_pad.py <in.jpg> <out.jpg> [--at 0.5]

`--at` is the share of the padding put above the drawing: 0.5 (the default) centres it, 0 puts the drawing at the top
of the frame, which lifts its faces by about 150 px (out of the captions, from 0.57 of the height).

Use it with "fx": {"gentle": true} on the story (a move of about a tenth, not a quarter), or the move cuts the sides
again. The face check of the preview says whether the faces now stay in.
"""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

RATIO = 16 / 9
FEATHER = 70


def pad(source, target, at=0.5):
    picture = Image.open(source).convert("RGB")
    width, height = picture.size
    tall = round(width * RATIO)
    if tall <= height:
        raise SystemExit(f"{source}: already 9:16 or taller ({width}×{height}), nothing to pad")
    scale = tall / height
    ground = picture.resize((round(width * scale), tall), Image.Resampling.BICUBIC)
    left = (ground.width - width) // 2
    ground = ground.crop((left, 0, left + width, tall)).filter(ImageFilter.GaussianBlur(28))
    ground = ImageEnhance.Brightness(ground).enhance(0.55)
    top = round((tall - height) * at)
    mask = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(mask)
    for row in range(FEATHER):   # the drawing melts into the ground at its top and foot
        level = round(255 * (row + 1) / (FEATHER + 1))
        if top > 0:
            draw.line([(0, row), (width, row)], fill=level)
        if top + height < tall:
            draw.line([(0, height - 1 - row), (width, height - 1 - row)], fill=level)
    ground.paste(picture, (0, top), mask)
    ground.save(target, quality=93)
    print(f"{target}: {width}×{tall} (the drawing from y {top} to {top + height})")


if __name__ == "__main__":
    args = sys.argv[1:]
    at = 0.5
    if "--at" in args:
        where = args.index("--at")
        at = float(args[where + 1])
        del args[where:where + 2]
    if len(args) != 2 or not 0 <= at <= 1:
        raise SystemExit(__doc__)
    pad(args[0], args[1], at)
