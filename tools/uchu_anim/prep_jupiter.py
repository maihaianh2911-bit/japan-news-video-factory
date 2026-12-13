"""The pictures the composition `mokusei` (src/Mokusei.tsx) is drawn from: run it before clips.py --render.

    python tools/uchu_anim/prep_jupiter.py                       # the two pictures kept in this folder
    python tools/uchu_anim/prep_jupiter.py <Jupiter map> <astronaut photograph> [--box x0,y0,x1,y1]

Kept here from issue #207: jupiter_map.jpg (the Cassini map PIA07782, 3601 x 1801 on Commons, taken at 1920 and
sharpened to 4096 x 2048 with tools/upscale.py) and astronaut.png (Bruce McCandless II, 1984, cut out with
--box 0.18,0.0,0.86,0.64). With no argument they are used as they are: no rembg, no search.

<Jupiter map>: the whole planet laid out by longitude and latitude (twice as wide as high), such as the Cassini map
PIA07782 (NASA/JPL/Space Science Institute, public domain) -> public/jupiter.jpg.
<astronaut photograph>: an astronaut in a spacesuit, the face hidden by the visor, such as Bruce McCandless II on the
first untethered spacewalk, 1984 (NASA, public domain) -> public/astronaut.png, cut out with rembg (bash
tools/setup_session.sh cut) and trimmed to the figure; --box (fractions of the width and height) keeps only that part
of the photograph first. Both are found by the story's own searches and credited in each clip's <name>.credit.txt.

Also writes public/fog1.png and fog2.png (two seamless clouds of noise made here, white with transparency: the fog,
the clouds and the ink of the clips), the sky of the "uchu" frame and the typeface, as prep_earth.py does.
"""
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from news import render  # noqa: E402


def fog(size, beta, seed, softness):
    """A cloud of noise that tiles without a seam: random waves whose strength falls with their frequency."""
    rng = np.random.default_rng(seed)
    f = np.fft.fftfreq(size)
    k = np.hypot(*np.meshgrid(f, f))
    k[0, 0] = 1
    spectrum = (rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))) / k ** (beta / 2)
    spectrum[0, 0] = 0
    noise = np.real(np.fft.ifft2(spectrum))
    noise = (noise - noise.mean()) / noise.std()
    alpha = np.clip((1 / (1 + np.exp(-noise * softness)) - 0.18) / 0.72, 0, 1) ** 1.3
    picture = np.zeros((size, size, 4), np.uint8)
    picture[..., :3] = 255
    picture[..., 3] = np.round(alpha * 255)
    return Image.fromarray(picture, "RGBA")


def main():
    args = sys.argv[1:]
    box = None
    if "--box" in args:
        at = args.index("--box")
        box = [float(value) for value in args[at + 1].split(",")]
        del args[at:at + 2]
    public = HERE / "public"
    public.mkdir(exist_ok=True)
    if not args:
        shutil.copyfile(HERE / "jupiter_map.jpg", public / "jupiter.jpg")
        shutil.copyfile(HERE / "astronaut.png", public / "astronaut.png")
        print("public/jupiter.jpg, public/astronaut.png (kept in this folder)")
        args = None
    elif len(args) != 2:
        sys.exit(__doc__)
    if args:
        cut_out(args, box, public)
    extras(public)


def cut_out(args, box, public):
    with Image.open(args[0]) as picture:
        picture = picture.convert("RGB")
        if abs(picture.width / picture.height - 2) > 0.03:
            sys.exit(f"{args[0]}: {picture.width} x {picture.height} is not a longitude-latitude map (2:1)")
        if picture.width > 4096:
            picture = picture.resize((4096, 2048), Image.LANCZOS)
        picture.save(public / "jupiter.jpg", quality=93)
        print(f"public/jupiter.jpg ({picture.width} x {picture.height})")
    from rembg import remove   # noqa: PLC0415 (only here: it is heavy)
    with Image.open(args[1]) as picture:
        picture = picture.convert("RGB")
        if box:
            picture = picture.crop((round(box[0] * picture.width), round(box[1] * picture.height),
                                    round(box[2] * picture.width), round(box[3] * picture.height)))
        cut = remove(picture)
        cut = cut.crop(cut.getchannel("A").point(lambda a: 255 if a > 24 else 0).getbbox())
        if cut.height > 900:
            cut = cut.resize((round(cut.width * 900 / cut.height), 900), Image.LANCZOS)
        cut.save(public / "astronaut.png")
        print(f"public/astronaut.png ({cut.width} x {cut.height})")


def extras(public):
    fog(1024, 3.4, 7, 1.5).save(public / "fog1.png")
    fog(1024, 3.0, 19, 1.7).save(public / "fog2.png")
    print("public/fog1.png, public/fog2.png")
    render.starfield(render.H).save(public / "starfield.png")
    face = HERE.parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
    if not face.is_file():
        sys.exit(f"{face} not found: run bash tools/setup_session.sh first")
    shutil.copyfile(face, public / "mincho.ttf")
    print("public/starfield.png, public/mincho.ttf")


if __name__ == "__main__":
    main()
