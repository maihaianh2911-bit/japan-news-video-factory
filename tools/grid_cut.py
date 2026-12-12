"""Cut a sheet of panels drawn by ChatGPT into one picture a panel (channel 13, `xpost`; owner, 12/12/2026).

To spare the owner one drawing a picture, ChatGPT draws four scenes of a story in one landscape image, a 2×2 grid
with thin white gutters ("A 2x2 grid of four separate wide panels…", `stories/media/<story>/PROMPT.md`). This finds
the gutters, cuts the panels, trims their white edges and keeps them in reading order (left to right, top to
bottom) as <first>.jpg, <first+1>.jpg… with a <name>.credit.txt beside each:

    python tools/grid_cut.py <sheet.png> stories/media/<story> 01 [--cols 2 --rows 2] [--credit "AI生成イメージ（ChatGPT）"]

It prints the `file:` searches to append to the story, and the size of each panel: the `xpost` card is 900×440, so
a panel under about 700 px wide is enlarged much by the render ("fx": enhance) and looks softer. Look at every panel
afterwards (common rule 19): a face cut by the gutter is drawn again, not used.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image

WHITE = 232          # a pixel this bright on every channel counts as paper
GUTTER = 0.96        # a row or column is gutter when this share of it is paper
CREDIT = "AI生成イメージ（ChatGPT）"


def runs(flags):
    """The runs of True in a list of booleans, as (start, end) with end excluded."""
    found, start = [], None
    for index, flag in enumerate(list(flags) + [False]):
        if flag and start is None:
            start = index
        elif not flag and start is not None:
            found.append((start, index))
            start = None
    return found


def splits(paper, axis, count):
    """Where to cut a sheet into `count` parts along one axis: the middle of the paper run nearest each even split
    (within an eighth of the sheet), else the even split itself."""
    share = paper.mean(axis=axis)   # for every column (axis 0) or row (axis 1): the share of paper in it
    size = len(share)
    gutters = runs(share >= GUTTER)
    cuts = []
    for part in range(1, count):
        aim = size * part / count
        near = [(abs((a + b) / 2 - aim), a, b) for a, b in gutters
                if 0 < a and b < size and abs((a + b) / 2 - aim) < size / 8]
        cuts.append((min(near)[1], min(near)[2]) if near else (round(aim), round(aim)))
    edges, start = [], 0
    for a, b in cuts:
        edges.append((start, a))
        start = b
    edges.append((start, size))
    return edges


def trimmed(panel):
    """A panel without the paper round it."""
    paper = (np.asarray(panel.convert("RGB")) >= WHITE).all(axis=2)
    rows = np.where(paper.mean(axis=1) < GUTTER)[0]
    cols = np.where(paper.mean(axis=0) < GUTTER)[0]
    if not len(rows) or not len(cols):
        return panel
    return panel.crop((int(cols[0]), int(rows[0]), int(cols[-1]) + 1, int(rows[-1]) + 1))


def cut(sheet, folder, first, cols=2, rows=2, credit=CREDIT):
    picture = Image.open(sheet).convert("RGB")
    paper = (np.asarray(picture) >= WHITE).all(axis=2)
    across, down = splits(paper, 0, cols), splits(paper, 1, rows)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    number, width = int(first), len(first)
    made = []
    for top, foot in down:
        for left, right in across:
            panel = trimmed(picture.crop((left, top, right, foot)))
            name = f"{number:0{width}d}"
            path = folder / f"{name}.jpg"
            panel.save(path, quality=93)
            (folder / f"{name}.credit.txt").write_text(credit + "\n", encoding="utf-8")
            made.append((path, panel.size))
            number += 1
    for path, (w, h) in made:
        note = "" if w >= 700 else "   (small: the render enlarges it)"
        print(f"{path}: {w}×{h}, {w / h:.2f}:1{note}")
    print("searches to append:")
    for path, _ in made:
        print(f'  "file:{path.as_posix()}",')
    return made


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("sheet")
    parser.add_argument("folder")
    parser.add_argument("first", help="the number of the first panel, e.g. 01 (its digits give the width)")
    parser.add_argument("--cols", type=int, default=2)
    parser.add_argument("--rows", type=int, default=2)
    parser.add_argument("--credit", default=CREDIT)
    options = parser.parse_args()
    cut(options.sheet, options.folder, options.first, options.cols, options.rows, options.credit)


if __name__ == "__main__":
    main()
