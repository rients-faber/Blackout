"""Pic 12: the car park behind the flats (earth2.draw_parking, approved by
the author), with priorities and control for the game.

Stanley walks on the tarmac (it widens towards us); the edges of the lot
are control lines; the cars and the van are solid (a footprint along
their wheels) and get the priority of their base, so Stanley passes in
front of and behind them properly. The back door (x 72..88) leads into
the flats; the bottom edge back to the meadow.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
import earth2                                        # noqa: E402

GROUND = 104
CARS = [  # (function, x, base, extra args)
    ("car", 30, 130, (RED, LRED)),
    ("car", 6, 160, (LGREY, WHITE)),
    ("van", 98, 148, ()),
]


def build(out_dir, preview_dir=None):
    pic = Picture()
    earth2.draw_parking(pic.vis)
    pr = pic.pri
    for y in range(GROUND + 1, 168):
        pr.hline(0, 159, y, band(y))
    # cars and the van: their own pixels get the priority of their base
    for kind, x, base, extra in CARS:
        lay = Layer(0)
        lay.a = lay.a.astype("int16")
        lay.a[:] = -1
        if kind == "car":
            earth2.car(lay, x, base, *extra)
        else:
            earth2.van(lay, x, base)
        for yy in range(168):
            for xx in range(160):
                if lay.a[yy, xx] >= 0:
                    pr.px(xx, yy, band(base))
    # control: the edges of the lot, the footprints
    pr.hline(28, 132, GROUND + 3, 0)                       # along the wall
    pr.line(27, GROUND + 3, 0, 147, 0)                     # the left edge
    pr.line(133, GROUND + 3, 159, 141, 0)                  # the right edge
    pr.rect(31, 126, 65, 130, 0)                           # the red car
    pr.rect(7, 156, 41, 160, 0)                            # the grey car
    pr.rect(99, 144, 145, 148, 0)                          # the van
    pr.rect(145, 146, 148, 150, 0)                         # the lamp post
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/12.agipic")
    if preview_dir:
        pic.preview(f"{preview_dir}/pic12_pri.png", scale=2, with_pri=True)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
