"""Pic 11: the meadow in the bushes on Earth, the AUTHOR'S OWN DRAWING
(art/ref/field_author.png, converted pixel for pixel into art/field.txt,
one hex digit per pixel). The patched Finders Keepers stands in it.

Stanley walks on the grey meadow in front of the ship (y 122 and down) and
on the right towards the gap where the path to the flats goes; the bushes
and trunks are solid (a control line round the walkable ground), and the
foliage in the front corners stands in front of him (priority 15).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from agi import *                                    # noqa: E402

WALK_TOP = 122          # in front of the ship
RIGHT_X = 112           # from here right, the ground goes back to the path
RIGHT_TOP = 108


def walkable(a, x, y):
    if a[y, x] != DGREY:
        return False
    if y >= WALK_TOP:
        return True
    return x >= RIGHT_X and y >= RIGHT_TOP


def build(out_dir, preview_dir=None):
    rows = open(os.path.join(HERE, "field.txt")).read().split()
    pic = Picture()
    v, pr = pic.vis, pic.pri
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            v.px(x, y, int(c, 16))
    a = v.a
    for y in range(90, 168):
        pr.hline(0, 159, y, band(y))
    # the foliage low down stands in front of Stanley
    for y in range(110, 168):
        for x in range(160):
            if a[y, x] in (BLACK, GREEN, LGREEN, BROWN) and (x < 40 or x > 118 or y > 150):
                pr.px(x, y, 15)
    # a control line round the walkable ground (y is the feet line)
    import numpy as np
    w = np.zeros((168, 160), bool)
    for y in range(90, 168):
        for x in range(160):
            w[y, x] = walkable(a, x, y)
    # grass tufts and leaves in the grey are no obstacles: fill small holes
    for _ in range(2):
        f = w.copy()
        for y in range(90, 168):
            for x in range(2, 158):
                if not w[y, x] and (w[y, x - 2] or w[y, x - 1]) and (w[y, x + 1] or w[y, x + 2]):
                    f[y, x] = True
        for y in range(91, 167):
            for x in range(160):
                if not f[y, x] and f[y - 1, x] and f[y + 1, x]:
                    f[y, x] = True
        w = f
    for y in range(90, 168):
        for x in range(160):
            if w[y, x]:
                continue
            near = any(0 <= y + dy < 168 and 0 <= x + dx < 160 and w[y + dy, x + dx]
                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if near:
                pr.px(x, y, 0)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/11.agipic")
    if preview_dir:
        pic.preview(f"{preview_dir}/pic11_pri.png", scale=2, with_pri=True)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
