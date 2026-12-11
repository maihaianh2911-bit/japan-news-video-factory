"""The maps the Earth of `src/earth.ts` is drawn from (run before `render.sh taiyo …` or `clips.py --render`).

    python tools/uchu_anim/prep_earth.py
    python tools/uchu_anim/prep_earth.py <day map> <night-lights map> <cloud map> [<milky way photograph>]

Without arguments, the maps kept in this folder (the ones the model video of 11/12/2026 was drawn from):
earth_day.jpg (Blue Marble: Next Generation + topography + bathymetry, Reto Stöckli, NASA Earth Observatory),
earth_lights.jpg (Earth's City Lights by DMSP, 1994-1995, Marc Imhoff/NASA GSFC, Christopher Elvidge/NOAA NGDC; image
by Craig Mayhew and Robert Simmon), both public domain, from Wikimedia Commons (1920 x 960);
earth_clouds.jpg (the sample texture of three.js, MIT License; no cloud map of NASA was found on Commons);
milky_way.jpg (the centre of the Milky Way, 2MASS/G. Kopan, R. Hurt, public domain, from Commons). A clip drawn from
them is credited so in its <name>.credit.txt (the model's: stories/media/2026-12-11-thu-uchu-taiyo-nashi/).

With arguments, other maps: three pictures of the whole Earth laid out by longitude and latitude (twice as wide as
high), found by the story's own searches and credited as pictures are, and a photograph of the Milky Way if wanted.

Writes public/earth_day.jpg, earth_lights.jpg and earth_clouds.jpg (the clouds as white on black),
public/starfield.png (the sky of the "uchu" frame), public/mincho.ttf (the frame's display typeface,
fonts/ShipporiMinchoB1-ExtraBold.ttf, fetched by tools/setup_session.sh) for the words drawn inside a clip, and
public/ginga.jpg (the last clip of the model drifts across it).
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from news import render  # noqa: E402

if len(sys.argv) not in (1, 4, 5):
    sys.exit(__doc__)
public = HERE / "public"
public.mkdir(exist_ok=True)
render.starfield(render.H).save(public / "starfield.png")
if len(sys.argv) == 1:   # the kept maps, as they are
    for kept, name in (("earth_day", "earth_day"), ("earth_lights", "earth_lights"), ("earth_clouds", "earth_clouds"),
                       ("milky_way", "ginga")):
        shutil.copyfile(HERE / f"{kept}.jpg", public / f"{name}.jpg")
        print(f"public/{name}.jpg (tools/uchu_anim/{kept}.jpg)")
for name, path in zip(("earth_day", "earth_lights", "earth_clouds"), sys.argv[1:4]):
    with Image.open(path) as picture:
        if name == "earth_clouds" and picture.mode in ("RGBA", "LA", "P"):   # clouds kept as transparency
            picture = picture.convert("RGBA").split()[-1]
        picture = picture.convert("RGB")
        if abs(picture.width / picture.height - 2) > 0.02:
            sys.exit(f"{path}: {picture.width} x {picture.height} is not a longitude-latitude map (2:1)")
        picture.save(public / f"{name}.jpg", quality=93)
        print(f"public/{name}.jpg ({picture.width} x {picture.height})")
if len(sys.argv) == 5:
    with Image.open(sys.argv[4]) as picture:   # a little soft: the grain of a star field makes the clip heavy
        picture = picture.convert("RGB")
        picture = picture.resize((1300, round(1300 * picture.height / picture.width)), Image.LANCZOS)
        picture.filter(ImageFilter.GaussianBlur(0.7)).save(public / "ginga.jpg", quality=93)
        print(f"public/ginga.jpg ({picture.width} x {picture.height})")
face = HERE.parent.parent / "fonts" / "ShipporiMinchoB1-ExtraBold.ttf"
if not face.is_file():
    sys.exit(f"{face} not found: run bash tools/setup_session.sh first")
shutil.copyfile(face, public / "mincho.ttf")
print("public/starfield.png, public/mincho.ttf")
