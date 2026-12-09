"""Two planets side by side on the starfield of the "uchu" frame: the comparisons of the space shorts of channel 4.

    python tools/space_pair.py <out.jpg> <left picture> <between> <right picture> [options]

Owner, 9/12/2026, sending two space shorts for channel 4 ("dạng này dựng đc ko, nếu đc thì làm cho kênh 4"): they
show the Earth and the planet joined by a line under the distance (「約57光年」), or Jupiter and the planet with a 「＜」
between them under the size (「木星の25倍」). This makes such a picture, 1080 x 1920, on the same sky as the frame
(news/render.py, starfield): each planet is cut out of its picture as a disc (the largest bright round thing on a dark
ground, or the circle given), set on the sky at the sizes asked, a small name under it. The words at the top (the
distance, the size) are not in the picture: they are the picture's "note" in the story, which the frame prints.

    <between>        line (a thin white line: a distance), lt (「＜」: the right one is larger), gt (「＞」), none
    --names A,B      the small names under the two planets (地球,HD 189733b); none when left out
    --sizes a,b      the diameters in pixels (default 380,380; the larger at most about 460)
    --circle-left x,y,r / --circle-right x,y,r   the disc in its picture, as shares of the picture's width
                     (x, y the middle, r the radius): when the planet is not alone on black (a star beside it)
    --y Y            the middle of the two planets (default 780: their names stay above the captions, y 1230)
Then push it in stories/media/<story>/ and ask for it with a search "file:stories/media/<story>/<name>.jpg"; credit
the sources of the two pictures (python tools/credits.py or the caption's credit line) as for any picture.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from news import render  # noqa: E402

W, H = render.W, render.H


def disc(path, circle=None):
    """The planet cut out of its picture: a square RGBA image, round, its edge softened by a pixel or two."""
    image = Image.open(path).convert("RGB")
    if circle:
        x, y, r = (value * image.width for value in circle)
    else:
        import cv2
        import numpy
        grey = cv2.cvtColor(numpy.asarray(image), cv2.COLOR_RGB2GRAY)
        _, mask = cv2.threshold(cv2.GaussianBlur(grey, (5, 5), 0), 28, 255, cv2.THRESH_BINARY)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, numpy.ones((15, 15), numpy.uint8))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            sys.exit(f"{path}: no planet found on a dark ground: give its circle (--circle-left/--circle-right)")
        # the middle and the radius of the disc from its area, not the circle around it: a glow or a moon beside
        # the planet would make that circle too large
        largest = max(contours, key=cv2.contourArea)
        moments = cv2.moments(largest)
        x, y = moments["m10"] / moments["m00"], moments["m01"] / moments["m00"]
        r = (cv2.contourArea(largest) / 3.14159) ** 0.5
    r = r * 0.99
    box = (round(x - r), round(y - r), round(x + r), round(y + r))
    square = Image.new("RGB", (box[2] - box[0], box[3] - box[1]), (0, 0, 0))
    square.paste(image.crop(box), (0, 0))
    big = Image.new("L", (square.width * 4, square.height * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, big.width - 1, big.height - 1), fill=255)
    round_mask = big.resize(square.size, Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1))
    square = square.convert("RGBA")
    square.putalpha(round_mask)
    return square


def circle_arg(argv, name):
    if name not in argv:
        return None, argv
    at = argv.index(name)
    values = tuple(float(v) for v in argv[at + 1].split(","))
    if len(values) != 3:
        sys.exit(f"{name} takes x,y,r")
    return values, argv[:at] + argv[at + 2:]


def option(argv, name, default):
    if name not in argv:
        return default, argv
    at = argv.index(name)
    return argv[at + 1], argv[:at] + argv[at + 2:]


def main(argv):
    left_circle, argv = circle_arg(argv, "--circle-left")
    right_circle, argv = circle_arg(argv, "--circle-right")
    names, argv = option(argv, "--names", "")
    sizes, argv = option(argv, "--sizes", "380,380")
    middle, argv = option(argv, "--y", "780")
    if len(argv) != 4 or argv[2] not in ("line", "lt", "gt", "none"):
        sys.exit(__doc__)
    out, left_path, between, right_path = argv
    left_size, right_size = (int(v) for v in sizes.split(","))
    middle = int(middle)
    names = names.split(",") if names else ["", ""]
    render.use_style("uchu")
    sky = render.starfield(H).copy().convert("RGBA")
    gap = {"line": 230, "none": 90}.get(between, 150)
    total = left_size + gap + right_size
    left_x = (W - total) // 2
    right_x = left_x + left_size + gap
    for path, circle, size, x in ((left_path, left_circle, left_size, left_x),
                                  (right_path, right_circle, right_size, right_x)):
        planet = disc(path, circle).resize((size, size), Image.Resampling.LANCZOS)
        sky.alpha_composite(planet, (x, middle - size // 2))
    draw = ImageDraw.Draw(sky)
    centre = left_x + left_size + gap // 2
    if between == "line":
        draw.rectangle((left_x + left_size + 22, middle - 2, right_x - 22, middle + 2), fill="#f2f2f2")
    elif between in ("lt", "gt"):
        tip, back = (centre - 34, centre + 34) if between == "lt" else (centre + 34, centre - 34)
        draw.line(((back, middle - 66), (tip, middle), (back, middle + 66)), fill="#f2f2f2", width=8, joint="curve")
    face = render.face_of("Sans", 40, True)
    for name, size, x in ((names[0], left_size, left_x), (names[1] if len(names) > 1 else "", right_size, right_x)):
        if name:
            draw.text((x + size / 2, middle + max(left_size, right_size) // 2 + 34), name, font=face,
                      fill="#e8e8e8", anchor="mt", stroke_width=3, stroke_fill="#050505")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    sky.convert("RGB").save(out, quality=92)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1:])
