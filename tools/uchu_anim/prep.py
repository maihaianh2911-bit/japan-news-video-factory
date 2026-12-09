"""The pictures an animation of this folder draws on, made from the story's own pictures (run before `render.sh`).

    python tools/uchu_anim/prep.py <planet picture>

Writes public/starfield.png (the sky of the "uchu" frame, news/render.py: the animation lies on the same sky as the
still pictures) and public/planet.png (the planet cut out of its picture as a round disc with a clear edge, by
tools/space_pair.py). The planet picture is one of the agencies' drawings (NASA/ESA), credited as the picture is.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
sys.path.insert(0, str(HERE.parent))
from news import render  # noqa: E402
from space_pair import disc  # noqa: E402

if len(sys.argv) != 2:
    sys.exit(__doc__)
public = HERE / "public"
public.mkdir(exist_ok=True)
render.starfield(render.H).save(public / "starfield.png")
planet = disc(sys.argv[1])
planet.thumbnail((1024, 1024))
planet.save(public / "planet.png")
print(f"public/starfield.png, public/planet.png ({planet.width} px)")
