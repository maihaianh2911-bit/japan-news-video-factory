"""Set a wide picture high in the vertical frame for channel 6's documentary ("kiroku"): the picture across the whole
width, in the upper half, over a ground made of itself that fills the rest of the frame.

In the "kiroku" frame the red label (y 1088), the picture's note (y 1196) and the captions (y 1396) stand in the lower
half, and a wide archive photograph that fills the frame is cut to its middle third. Shown whole ("fit": "contain")
it is a small band in the middle with the label over it. This puts it whole across the width and high, so that the
frame can fill with it ("move": "push-in", the "focus" this prints) and its subject stands clear of the text:

    python tools/kiroku_high.py <in.jpg> stories/media/<story>/<name>.jpg [--at 430] [--anchor 0.5]
        [--crop x0,y0,x1,y1] [--ground blur|mirror] [--credit "<site, licence>" "<page of the picture>" "<what it shows>"]

  --at      where the picture's point `--anchor` stands, y in the 1080x1920 frame (430: the middle of the upper half)
  --anchor  that point, as a share of the picture's height (0 its top, 1 its foot; 0.5 by default)
  --crop    the part of the picture to show, as shares of its width and height (0,0.1,1,0.9)
  --ground  "blur" (default): a blurred, darker copy of the picture fills the frame behind it.
            "mirror": for the title card, a picture of a ship on the sea: its own foot (the sea) is mirrored again
            and again under it and its own top (the sky) above it, darker the lower it goes, so that the title
            stands on calm water and not on a blur
  --credit  writes <name>.credit.txt beside the picture (the name shown in credits.txt, the page, what it shows)

The picture is written 1620x2880 (the frame, half as large again). A group of people is then picked with "fit":
"contain" and "move": "push-in", so that no face is cut at a side; anything else fills the frame. Ask for it with a
search "file:stories/media/<story>/<name>.jpg". First used on the Yamato video (#203, 11/12/2026).
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

W, H = 1620, 2880
FEATHER = 40


def high(source, target, at=430.0, anchor=0.5, crop=None, ground="blur", placed=False):
    picture = Image.open(source).convert("RGB")
    if crop:
        x0, y0, x1, y1 = crop
        picture = picture.crop((round(x0 * picture.width), round(y0 * picture.height), round(x1 * picture.width),
                                round(y1 * picture.height)))
    shown = picture.resize((W, round(picture.height * W / picture.width)), Image.Resampling.LANCZOS)
    if shown.height >= H:
        raise SystemExit(f"{source}: the picture is tall enough to fill the frame as it is")
    top = round(at * H / 1920 - anchor * shown.height)
    if not placed:   # a picture nearly as tall as it is wide starts at the top of the frame, not above it
        top = max(0, top)
    mask = Image.new("L", shown.size, 255)
    if ground == "mirror":
        page = Image.new("RGB", (W, H), (10, 16, 30))
        page.paste(shown, (0, top))
        low = shown.crop((0, round(shown.height * 0.8), W, shown.height))
        y, turned = top + shown.height, True
        while y < H:   # the sea under the picture, mirrored again and again
            page.paste(ImageOps.flip(low) if turned else low, (0, y))
            y, turned = y + low.height, not turned
        sky = shown.crop((0, 0, W, max(8, round(shown.height * 0.15))))
        y, turned = top, True
        while y > 0:   # the sky above it
            y -= sky.height
            page.paste(ImageOps.flip(sky) if turned else sky, (0, y))
            turned = not turned
        page = page.filter(ImageFilter.GaussianBlur(16))
        shade = Image.new("L", (W, H), 0)
        for row in range(top + shown.height, H):   # darker the lower it goes
            shade.paste(min(180, round(180 * (row - top - shown.height) / 1000)), (0, row, W, row + 1))
        page = Image.composite(Image.new("RGB", (W, H), (8, 14, 28)), page, shade)
        fade = min(200, shown.height // 5)
        for row in range(fade):
            mask.paste(round(255 * row / fade), (0, shown.height - 1 - row, W, shown.height - row))
        for row in range(50 if top > 0 else 0):
            mask.paste(round(255 * row / 50), (0, row, W, row + 1))
    else:
        scale = max(W / picture.width, H / picture.height)
        page = picture.resize((round(picture.width * scale), round(picture.height * scale)), Image.Resampling.BILINEAR)
        left, up = (page.width - W) // 2, (page.height - H) // 2
        page = page.crop((left, up, left + W, up + H))
        page = ImageEnhance.Brightness(page.filter(ImageFilter.GaussianBlur(60))).enhance(0.45)
        for row in range(FEATHER):   # the picture melts into its ground at its top and its foot
            level = round(255 * row / FEATHER)
            mask.paste(level, (0, row, W, row + 1))
            mask.paste(level, (0, shown.height - 1 - row, W, shown.height - row))
    page.paste(shown, (0, top), mask)
    Path(target).parent.mkdir(parents=True, exist_ok=True)
    page.save(target, quality=92)
    middle = round((top + shown.height / 2) / H, 2)
    print(f'{target}: the picture from y {round(top / 1.5)} to {round((top + shown.height) / 1.5)} of the frame')
    print(f'  search: "file:{target}"')
    print(f'  pick:   {{"pick": "<k>-1", "move": "push-in", "focus": [0.5, {middle}], "note": "…"}}')


def main(args):
    options = {"--at": "430", "--anchor": "0.5", "--crop": "", "--ground": "blur"}
    credit, placed = None, "--at" in args or "--anchor" in args
    for name in list(options):
        if name in args:
            where = args.index(name)
            options[name] = args[where + 1]
            del args[where:where + 2]
    if "--credit" in args:
        where = args.index("--credit")
        credit = args[where + 1:where + 4]
        del args[where:where + 4]
    if len(args) != 2 or options["--ground"] not in ("blur", "mirror") or (credit is not None and len(credit) != 3):
        raise SystemExit(__doc__)
    crop = tuple(float(value) for value in options["--crop"].split(",")) if options["--crop"] else None
    high(args[0], args[1], float(options["--at"]), float(options["--anchor"]), crop, options["--ground"], placed)
    if credit:
        Path(args[1]).with_suffix(".credit.txt").write_text("\n".join(credit) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
