"""Cover the middle of every face of a picture with a mosaic, for the news of society (owner, 30/11/2026: "dùng ảnh
người thật, hiện trường đc nhưng che mặt đi, chỉ cần che phần giữa mặt, khoảng 1/2 là đc").

The faces are found by news/faces.py (YuNet). On each face the middle half is covered: from a quarter of the face's
height to three quarters (the eyes, the nose, the top of the mouth), across its whole width, in a coarse mosaic (the
モザイク of Japanese television). A face the finder misses is given by hand with --box (fractions of the picture).

Usage:
  python tools/mask_faces.py <picture> [<picture> ...] [--out <folder>] [--box x0,y0,x1,y1 ...] [--bar] [--sheet]
Each picture is written as <out>/<name>-mask.jpg (default: beside the picture). The tool prints the faces it covered;
"0 faces" means: look at the picture and give --box for every face, or leave the picture out. --sheet also writes
<out>/mask-sheet.jpg, the pictures side by side, to check by eye.
"""
from pathlib import Path
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news import faces   # noqa: E402

TOP, BOTTOM = 0.25, 0.75   # the band of the face that is covered, in shares of the face's height (owner: about half)
SIDE = 0.06                # the band reaches a little past the face on each side, so no cheek edge of an eye shows
TILES = 9                  # mosaic tiles across a face: coarse enough that nobody is recognised


def bands(image, extra):
    """The boxes (pixels) to cover: the middle band of every face found, and of every face given by hand. Every face
    counts here, the small ones of passers-by too (the face rules of the edit pass them over: not this tool)."""
    width, height = image.size
    faces.SMALL = 0.0
    found = faces.find(image)
    if found is None:
        sys.exit(f"error: faces cannot be looked for ({faces.why_off()}): pip install opencv-python-headless numpy")
    covered = []
    for left, top, right, bottom in list(found) + list(extra):
        tall, wide = bottom - top, right - left
        box = (max(0.0, left - SIDE * wide), top + TOP * tall, min(1.0, right + SIDE * wide), top + BOTTOM * tall)
        covered.append((round(box[0] * width), round(box[1] * height), round(box[2] * width), round(box[3] * height)))
    return covered, len(found)


def cover(image, box, bar=False):
    left, top, right, bottom = box
    if right - left < 2 or bottom - top < 2:
        return
    if bar:
        ImageDraw.Draw(image).rectangle(box, fill=(12, 12, 12))
        return
    part = image.crop(box)
    tile = max(2, round((right - left) / TILES))
    small = part.resize((max(1, part.width // tile), max(1, part.height // tile)), Image.Resampling.BILINEAR)
    image.paste(small.resize(part.size, Image.Resampling.NEAREST), box[:2])


def main(argv):
    pictures, out, extra, bar, sheet = [], None, [], False, False
    args = iter(argv)
    for arg in args:
        if arg == "--out":
            out = Path(next(args))
        elif arg == "--box":
            extra.append(tuple(float(value) for value in next(args).split(",")))
        elif arg == "--bar":
            bar = True
        elif arg == "--sheet":
            sheet = True
        else:
            pictures.append(Path(arg))
    if not pictures:
        sys.exit(__doc__)
    done = []
    for path in pictures:
        image = Image.open(path).convert("RGB")
        boxes, count = bands(image, extra)
        for box in boxes:
            cover(image, box, bar)
        folder = out or path.parent
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / f"{path.stem}-mask.jpg"
        image.save(target, quality=92)
        done.append(target)
        print(f"{path.name}: {count} faces found, {len(extra)} given, {len(boxes)} covered -> {target}")
        if not boxes:
            print("  warning: no face covered: look at the picture; give --box x0,y0,x1,y1 for every face")
    if sheet and done:
        thumbs = [Image.open(p).convert("RGB") for p in done]
        thumbs = [t.resize((360, max(1, round(t.height * 360 / t.width)))) for t in thumbs]
        board = Image.new("RGB", (370 * len(thumbs), max(t.height for t in thumbs) + 10), "white")
        for index, thumb in enumerate(thumbs):
            board.paste(thumb, (5 + 370 * index, 5))
        board.save((out or done[0].parent) / "mask-sheet.jpg", quality=88)


if __name__ == "__main__":
    main(sys.argv[1:])
