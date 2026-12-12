"""Channel 14 ("meiga", 名画の秘密, fixed on 12/12/2026 on the trial 「晩鐘」): the camera moving over a painting, as in
the owner's two samples (「最後の晩餐」, 「Breaking Home Ties」): the whole painting across the width on black, then in
close on the detail the voice speaks of, a slow pan from one figure to the next; a detail painted in the dark may be
lit while the rest goes a little darker. No ring, arrow or word is drawn on the painting.

    python tools/meiga_zoom.py <spec> <out.mp4> [--at <seconds> <still.jpg>]

<spec> is JSON, kept as stories/media/<story>/<name>.zoom.txt beside the clip (not .json: the workflow takes every
.json under stories/ for a story); its paths are from the root of the repository:
    {"picture": "stories/media/<story>/bansho-big.jpg", "seconds": 5.0, "light": [1.14, 1.08],
     "views": [[0, 0.53, 0.62, 0.40], [1.6, 0.53, 0.80, 0.22], [5.0, 0.53, 0.835, 0.13]],
     "dim": [[0, 0], [1.8, 0], [3.4, 0.35]], "lift": [[0, 1], [1.8, 1], [3.4, 1.9]],
     "spots": [{"shape": "ellipse", "box": [0.44, 0.77, 0.62, 0.90]}]}
- picture: the painting, sharpened first (python3 -I tools/upscale.py <in> <out> --long 5400: a view of a tenth of
  its width still fills the frame); light: [brightness, colour] it is given as it is loaded (1, 1 as it is).
- views: [seconds, centre x, centre y, width], the centre in fractions of the picture, the width of the view as a
  fraction of the picture's width (its height follows at 9:16, kept inside the picture where it fits; a width of 1
  or more shows the whole painting on black, as the samples open); between two views the camera moves with an ease,
  after the last one it drifts on slowly (2 % a second closer), so that no frame stands still.
- dim: [seconds, darkness] of what lies outside the spots (0 none, 1 black), eased between the points.
- lift: [seconds, brightness] of what lies inside the spots (1 as painted), for a detail painted in the dark.
- spots: the parts kept lit, "ellipse" or "rect", "box" [x0, y0, x1, y1] in fractions of the picture, feathered.
The clip is 1080 x 1920, 30 frames a second, no sound, --seconds long (its time on screen plus half a second: the
next picture fades in over it). Keep what the line speaks of between y 300 and y 1300 of the frame: the kicker's tag
stands above it, the captions under it (from about y 1340). `--at` writes one frame to look at. Picked as `file:`
with "move": "hold"; credited in <name>.credit.txt (the painting, its painter, year, museum and licence, then
「…をコードで拡大」). Needs Pillow and ffmpeg.
"""
import json
import subprocess
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

W, H, FPS = 1080, 1920, 30
SMALL = 4   # the mask is drawn at a quarter of the size, then blurred and enlarged


def ease(value):
    value = min(1.0, max(0.0, value))
    return value * value * (3 - 2 * value)


def between(points, t):
    """The value of a list of [seconds, v1, v2, …] at t, eased between the points."""
    if t <= points[0][0]:
        return list(points[0][1:])
    for (t0, *a), (t1, *b) in zip(points, points[1:]):
        if t <= t1:
            k = ease((t - t0) / max(1e-6, t1 - t0))
            return [x + (y - x) * k for x, y in zip(a, b)]
    return list(points[-1][1:])


def view_box(size, cx, cy, width, drift=1.0):
    """The part of the picture in view, 9:16. Wider than the picture it shows it whole on black (the opening of
    the owner's sample); on each side it is kept inside the picture as long as it fits there."""
    iw, ih = size
    vw = width * iw / drift
    vh = vw * H / W
    x0 = min(max(cx * iw - vw / 2, 0), iw - vw) if vw <= iw else (iw - vw) / 2
    y0 = min(max(cy * ih - vh / 2, 0), ih - vh) if vh <= ih else (ih - vh) / 2
    return x0, y0, x0 + vw, y0 + vh


def render_view(picture, view):
    x0, y0, x1, y1 = view
    iw, ih = picture.size
    if x0 >= 0 and y0 >= 0 and x1 <= iw and y1 <= ih:
        return picture.resize((W, H), Image.BICUBIC, box=view)
    sx, sy = W / (x1 - x0), H / (y1 - y0)
    frame = Image.new("RGB", (W, H), (0, 0, 0))
    ix0, iy0, ix1, iy1 = max(0, x0), max(0, y0), min(iw, x1), min(ih, y1)
    size = (round((ix1 - ix0) * sx), round((iy1 - iy0) * sy))
    if size[0] > 0 and size[1] > 0:
        frame.paste(picture.resize(size, Image.BICUBIC, box=(ix0, iy0, ix1, iy1)),
                    (round((ix0 - x0) * sx), round((iy0 - y0) * sy)))
    return frame


def to_frame(box, view, size):
    iw, ih = size
    x0, y0, x1, y1 = view
    sx, sy = W / (x1 - x0), H / (y1 - y0)
    return [(box[0] * iw - x0) * sx, (box[1] * ih - y0) * sy, (box[2] * iw - x0) * sx, (box[3] * ih - y0) * sy]


def frame_at(picture, spec, t):
    views = spec["views"]
    cx, cy, width = between(views, t)
    drift = 1 + 0.02 * max(0.0, t - views[-1][0])
    view = view_box(picture.size, cx, cy, width, drift)
    frame = render_view(picture, view)
    dim = between(spec.get("dim", [[0, 0]]), t)[0]
    lift = between(spec.get("lift", [[0, 1]]), t)[0]
    spots = spec.get("spots", [])
    if dim > 0.003 or lift > 1.003:
        mask = Image.new("L", (W // SMALL, H // SMALL), 0)
        draw = ImageDraw.Draw(mask)
        for spot in spots:
            box = [v / SMALL for v in to_frame(spot["box"], view, picture.size)]
            (draw.ellipse if spot.get("shape", "ellipse") == "ellipse" else draw.rectangle)(box, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)
        lit = ImageEnhance.Brightness(frame).enhance(lift) if lift > 1.003 else frame
        dark = ImageEnhance.Color(ImageEnhance.Brightness(frame).enhance(1 - dim)).enhance(1 - 0.5 * dim)
        frame = Image.composite(lit, dark, mask)
    return frame


def main(argv):
    still = None
    if "--at" in argv:
        i = argv.index("--at"); still = (float(argv[i + 1]), argv[i + 2]); del argv[i:i + 3]
    if len(argv) != 2:
        sys.exit(__doc__)
    spec = json.load(open(argv[0], encoding="utf-8"))
    picture = Image.open(spec["picture"]).convert("RGB")
    brightness, colour = spec.get("light", [1, 1])
    if (brightness, colour) != (1, 1):
        picture = ImageEnhance.Color(ImageEnhance.Brightness(picture).enhance(brightness)).enhance(colour)
    if still:
        frame_at(picture, spec, still[0]).save(still[1], quality=92)
        return
    count = round(spec["seconds"] * FPS)
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
               "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-an", argv[1]]
    pipe = subprocess.Popen(command, stdin=subprocess.PIPE)
    for n in range(count):
        pipe.stdin.write(frame_at(picture, spec, n / FPS).tobytes())
    pipe.stdin.close()
    if pipe.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{argv[1]}: {count} frames, {spec['seconds']} s")


if __name__ == "__main__":
    main(sys.argv[1:])
