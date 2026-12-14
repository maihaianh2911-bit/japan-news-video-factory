"""The maps of the Earth that stops spinning (issue #216, 「もし地球の回転が止まったら」).

    python tools/uchu_anim/prep_jiten.py [<tiles folder>]

What it makes, in this folder and in public/ (the shots of `src/Jiten.tsx` draw on them):

- `earth_elev.png`  the height of the ground and of the sea floor, 1920 x 960 by longitude and latitude, in metres
                    plus 11000, the high byte in red and the low byte in green (a browser reads 8 bits a channel);
- `earth_seabed.jpg` the colour of the sea floor laid bare: pale dry sand, shaded by its own relief;
- `earth_tomaru.jpg` the Earth once the water has settled (only to look at; the clips draw it from the two above).

The heights are the Terrain Tiles of Mapzen on AWS Open Data (ETOPO1 for the sea floor, SRTM and others on land),
zoom 3 in Web Mercator (64 tiles, fetched into <tiles folder> when they are not there), set again by latitude.

The new sea, as in the model Esri published in 2010 (Witold Fraczek, "Why the Earth's rotation matters"): the
rock keeps its bulge, and the sea, no longer held out at the equator by the spin, settles into a sphere: 21.4 km
(the Earth's equatorial radius less its polar radius) more water at the poles than at the equator,
S(φ) = C + 21.4 km · sin² φ, C found so that the volume of the sea stays the same. (Counting the pull of the rock's
own bulge, the sea would stay a little flattened and the difference would be about half: 11 km. Esri's figure is the
one the script tells; the credit says the map is a sketch, 概略.) A low basin is filled whether or not the sea
reaches it.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 960
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/3/{x}/{y}.png"
BULGE = 21385.0   # metres: the equatorial radius less the polar radius (WGS 84)


def tiles(folder):
    os.makedirs(folder, exist_ok=True)
    mer = np.zeros((2048, 2048), np.float32)
    for x in range(8):
        for y in range(8):
            f = os.path.join(folder, f"z3_{x}_{y}.png")
            if not (os.path.exists(f) and os.path.getsize(f) > 0):
                subprocess.run(["curl", "-s", "-o", f, URL.format(x=x, y=y)], check=True)
            a = np.asarray(Image.open(f).convert("RGB"), np.float32)
            mer[y * 256:(y + 1) * 256, x * 256:(x + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    return mer


def by_latitude(mer):
    lat = 90 - (np.arange(H) + 0.5) * 180 / H
    lon = -180 + (np.arange(W) + 0.5) * 360 / W
    phi = np.radians(np.clip(lat, -85.05, 85.05))
    my = (1 - np.log(np.tan(np.pi / 4 + phi / 2)) / np.pi) / 2 * 2048 - 0.5
    mx = (lon + 180) / 360 * 2048 - 0.5
    y0 = np.clip(np.floor(my).astype(int), 0, 2047)
    y1 = np.clip(y0 + 1, 0, 2047)
    fy = np.clip(my - np.floor(my), 0, 1)[:, None]
    x0 = np.floor(mx).astype(int) % 2048
    x1 = (x0 + 1) % 2048
    fx = (mx - np.floor(mx))[None, :]
    top = mer[y0][:, x0] * (1 - fx) + mer[y0][:, x1] * fx
    bot = mer[y1][:, x0] * (1 - fx) + mer[y1][:, x1] * fx
    h = top * (1 - fy) + bot * fy
    # past the edge of the Mercator tiles: the deep Arctic Ocean, the high ice of Antarctica
    h[lat > 85.05] = -4000
    h[lat < -85.05] = np.maximum(h[lat < -85.05], 2800)
    return h, lat


def new_sea(h, lat):
    area = np.cos(np.radians(lat))[:, None] * np.ones((1, W))
    v0 = (np.maximum(0, -h) * area).sum()
    rise = BULGE * np.sin(np.radians(lat)) ** 2
    lo, hi = -12000.0, 2000.0
    for _ in range(60):
        c = (lo + hi) / 2
        v = (np.maximum(0, c + rise[:, None] - h) * area).sum()
        lo, hi = (c, hi) if v < v0 else (lo, c)
    c = (lo + hi) / 2
    return c, c + rise


def shade(h):
    gy, gx = np.gradient(h)
    nx, ny = -gx / 250.0, gy / 250.0
    n = 1 / np.sqrt(nx * nx + ny * ny + 1)
    lx, ly, lz = -0.55, 0.55, 0.63
    return np.clip((nx * lx + ny * ly + lz) * n, 0, 1)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out", "terrain")
    h, lat = by_latitude(tiles(folder))
    c, sea = new_sea(h, lat)
    print(f"new sea level: {c:.0f} m at the equator, {c + BULGE:.0f} m at the poles")
    land_now = (h >= 0).mean()
    area = np.cos(np.radians(lat))[:, None]
    land_new = ((h >= sea[:, None]) * area).sum() / (area * np.ones((1, W))).sum()
    print(f"land: {land_now * 100:.0f}% of the map now, {land_new * 100:.0f}% of the surface after")

    code = np.clip(np.round(h + 11000), 0, 65535).astype(np.uint16)
    elev = np.zeros((H, W, 3), np.uint8)
    elev[..., 0] = code >> 8
    elev[..., 1] = code & 255
    pub = os.path.join(HERE, "public")
    Image.fromarray(elev).save(os.path.join(HERE, "earth_elev.png"), optimize=True)

    s = shade(h)[..., None]
    deep = np.clip(-h / 6000, 0, 1)[..., None]
    sand = np.array([0.74, 0.64, 0.50]) * (1 - deep) + np.array([0.52, 0.47, 0.42]) * deep
    rng = np.random.default_rng(7)
    grain = 0.94 + 0.06 * rng.random((H, W, 1))
    bed = np.clip(sand * (0.55 + 0.6 * s) * grain, 0, 1)
    Image.fromarray((bed * 255).astype(np.uint8)).save(os.path.join(HERE, "earth_seabed.jpg"), quality=90)

    day = np.asarray(Image.open(os.path.join(HERE, "earth_day.jpg")).convert("RGB").resize((W, H)), np.float32) / 255
    depth = np.clip((sea[:, None] - h) / 4000, 0, 1)[..., None]
    water = np.array([0.10, 0.33, 0.48]) * (1 - depth) + np.array([0.02, 0.07, 0.20]) * depth
    wet = np.clip((sea[:, None] - h) / 120, 0, 1)[..., None]
    dry = np.where((h >= 0)[..., None], day, bed)
    out = dry * (1 - wet) + water * wet
    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(os.path.join(HERE, "earth_tomaru.jpg"), quality=90)
    for name in ("earth_elev.png", "earth_seabed.jpg", "earth_tomaru.jpg"):
        Image.open(os.path.join(HERE, name)).save(os.path.join(pub, name), **({"quality": 90} if name.endswith("jpg") else {}))
    print("written: earth_elev.png, earth_seabed.jpg, earth_tomaru.jpg (and in public/)")


if __name__ == "__main__":
    main()
