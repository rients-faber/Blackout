"""PIC 1: the title screen of Galaxy Gone Wrong 2: the logo of part 1
(GALAXY in gold, GONE WRONG in red, knocked out of line) with a big
chunky blue 2 under it; the subtitle is printed by logic 1."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
from agi import *                                    # noqa: E402
import title                                         # noqa: E402

title.FONT["2"] = ["01110", "10001", "00001", "00110", "01000", "10000", "11111"]


def build(out_dir, preview_dir=None):
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    title.starfield(v, 2)
    title.planet(v, 16, 120, 9, ring=True)
    galaxy = title.word_masks("GALAXY", 4.0, 5.0, 12, 26)
    title.draw_extruded(v, galaxy, 6, YELLOW, BROWN, WHITE, YELLOW, dx=0.7, dy=0.8)
    wobble = [(0, 0), (-2, 0), (1, 0), (0, 0), None, (2, 0), (-1, 0), (3, 0), (0, 0), (-2, 0)]
    gone = title.word_masks("GONE WRONG", 2.6, 3.4, 4, 72, [w or (0, 0) for w in wobble])
    title.draw_extruded(v, gone, 3, LRED, RED, YELLOW, LRED, dx=0.7, dy=0.8)
    glyph = ["01110", "11011", "00011", "00110", "01100", "11000", "11111"]
    bw, bh, x0, y0 = 4, 4, 70, 96
    two = {(x0 + gx * bw + i, y0 + gy * bh + j)
           for gy, row in enumerate(glyph) for gx, bit in enumerate(row) if bit == "1"
           for i in range(bw) for j in range(bh)}
    title.draw_extruded(v, [two], 5, LCYAN, BLUE, WHITE, LCYAN, dx=0.7, dy=0.8)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    p.save(f"{out_dir}/pic/1.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/title.png", scale=4, with_pri=False)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
