"""An illustration with a see-through ground, as a web search gives it, on white (9/12/2026, the "xpost" frame of
channel 13: its pictures pop up on a white page).

    python tools/white_ground.py <found picture> stories/media/<story>/<name>.jpg --credit "<site> (<page>)"

A search engine's copy of a PNG cut-out (いらすとや and the like) comes with its see-through ground turned black: the
black that touches the edge of the picture becomes white, the drawing (its dark hair and lines inside) stays. The
credit is written beside it (<name>.credit.txt, its first line credits the picture, as tools/upscale.py does).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw


def white_ground(image, darkest=12):
    """The black ground of `image` that touches its edge, white. `darkest`: the ground is black to the last bit (a
    copy of a see-through PNG), the hair of a drawing is not (its darkest stripes are about 23)."""
    picture = image.convert("RGB")
    width, height = picture.size
    mask = picture.convert("L").point(lambda level: 255 if level <= darkest else 0)
    seeds = [(x, y) for x in range(0, width, 8) for y in (0, height - 1)] + \
            [(x, y) for y in range(0, height, 8) for x in (0, width - 1)]
    filled = mask.copy()
    for seed in seeds:
        if filled.getpixel(seed) == 255:
            ImageDraw.floodfill(filled, seed, 128)
    ground = filled.point(lambda level: 255 if level == 128 else 0)
    white = Image.new("RGB", picture.size, "#ffffff")
    return Image.composite(white, picture, ground)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--credit", required=True, help="the site and page of the picture")
    args = parser.parse_args()
    with Image.open(args.source) as original:
        picture = white_ground(original)
    args.target.parent.mkdir(parents=True, exist_ok=True)
    picture.save(args.target, quality=93)
    args.target.with_suffix(".credit.txt").write_text(args.credit.strip() + "\n", encoding="utf-8")
    print(f"{args.target}: {picture.width}x{picture.height}, ground white")


if __name__ == "__main__":
    main()
