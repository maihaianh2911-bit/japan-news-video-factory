"""Channel 14 ("meiga", fixed on 12/12/2026): the painter's photograph in an old wooden frame over the painting
blurred and darkened, a torn paper label with the year under it (the insert of the owner's sample 「Breaking Home
Ties」). The frame stands from y 310, the label ends about y 1220: clear of the kicker's tag above and of the captions
under it. The photograph is set in black and white with a touch of sepia.

    python tools/meiga_card.py <painting> <photo> <year> <out.jpg>

<painting>: the painting the video tells (its blurred ground); <photo>: a real photograph of the painter, or his
self-portrait (cut to the upper part when it is tall); <year>: the words of the label, 4 or 5 characters (「1859」).
Then make it move: tools/meiga_zoom.py on the card with two views a little apart ({"views": [[0, 0.5, 0.4, 1.0],
[<seconds>, 0.5, 0.4, 0.95]]}), so that nothing stands still. Needs Pillow and the display typeface
(fonts/ShipporiMinchoB1-ExtraBold.ttf: bash tools/setup_session.sh; NEWS_DISPLAY_FONT=<file> names another).
"""
import os
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 1080, 1920
FONT = os.environ.get("NEWS_DISPLAY_FONT") or str(Path(__file__).resolve().parent.parent / "fonts"
                                                  / "ShipporiMinchoB1-ExtraBold.ttf")
WOOD, WOOD_DARK, GOLD, PAPER, INK = (92, 58, 30), (52, 31, 15), (201, 162, 90), (233, 220, 192), (58, 36, 20)


def cover(image, size):
    return ImageOps.fit(image, size, Image.LANCZOS)


def main(painting, photo, year, out):
    random.seed(7)
    ground = cover(Image.open(painting).convert("RGB"), (W, H)).filter(ImageFilter.GaussianBlur(22))
    ground = ImageEnhance.Brightness(ground).enhance(0.42).convert("RGBA")
    picture = ImageOps.exif_transpose(Image.open(photo)).convert("L").convert("RGB")
    width = 560
    picture = picture.resize((width, round(picture.height * width / picture.width)), Image.LANCZOS)
    if picture.height > 600:
        picture = ImageOps.fit(picture, (width, 600), Image.LANCZOS, centering=(0.5, 0.3))
    picture = ImageEnhance.Color(Image.blend(picture, Image.new("RGB", picture.size, (112, 84, 52)), 0.12)).enhance(1)
    edge = 40
    fw, fh = picture.width + 2 * edge, picture.height + 2 * edge
    x0, y0 = (W - fw) // 2, 310
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rectangle((x0 + 14, y0 + 26, x0 + fw + 14, y0 + fh + 30), fill=200)
    ground.paste((0, 0, 0, 255), (0, 0), shadow.filter(ImageFilter.GaussianBlur(24)))
    frame = Image.new("RGB", (fw, fh), WOOD)
    draw = ImageDraw.Draw(frame)
    for i in range(edge):   # a little bevel: darker at the outer edge, lighter towards the picture
        shade = tuple(round(c * (0.65 + 0.5 * i / edge)) for c in WOOD)
        draw.rectangle((i, i, fw - 1 - i, fh - 1 - i), outline=shade)
    for _ in range(900):   # the grain of the wood
        y = random.randrange(fh)
        draw.line((random.randrange(fw), y, random.randrange(fw), y + random.randint(-2, 2)), fill=WOOD_DARK, width=1)
    frame.paste(picture.resize((fw - 2 * edge, fh - 2 * edge)), (edge, edge))
    draw.rectangle((edge - 6, edge - 6, fw - edge + 5, fh - edge + 5), outline=GOLD, width=5)
    draw.rectangle((0, 0, fw - 1, fh - 1), outline=WOOD_DARK, width=3)
    ground.paste(frame, (x0, y0))
    # the torn paper label with the year
    lw, lh = 420, 170
    ly = y0 + fh + 40
    points = []
    for x in range(0, lw + 1, 14):
        points.append((x, random.randint(0, 12)))
    for y in range(0, lh + 1, 14):
        points.append((lw - random.randint(0, 10), y))
    for x in range(lw, -1, -14):
        points.append((x, lh - random.randint(0, 12)))
    for y in range(lh, -1, -14):
        points.append((random.randint(0, 10), y))
    label = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ImageDraw.Draw(label).polygon(points, fill=PAPER + (255,))
    noise = Image.effect_noise((lw, lh), 18).convert("L")
    tint = Image.merge("RGB", [noise.point(lambda v, c=c: max(0, min(255, c - 20 + v // 6))) for c in PAPER])
    label = Image.composite(tint.convert("RGBA"), label, label.split()[3])
    if not os.path.exists(FONT):
        sys.exit(f"the display typeface is missing: {FONT} (bash tools/setup_session.sh, or NEWS_DISPLAY_FONT=<file>)")
    font = ImageFont.truetype(FONT, 118)
    ImageDraw.Draw(label).text((lw // 2, lh // 2 + 4), year, font=font, fill=INK, anchor="mm")
    label = label.rotate(-2, resample=Image.BICUBIC, expand=True)
    lshadow = Image.new("L", (W, H), 0)
    lshadow.paste(label.split()[3].point(lambda v: v * 0.6), ((W - label.width) // 2 + 8, ly + 12))
    ground.paste((0, 0, 0, 255), (0, 0), lshadow.filter(ImageFilter.GaussianBlur(10)))
    ground.alpha_composite(label, ((W - label.width) // 2, ly))
    ground.convert("RGB").save(out, quality=93)
    print(out, "frame", (x0, y0, x0 + fw, y0 + fh), "label to", ly + label.height)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
