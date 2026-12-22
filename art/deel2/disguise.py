"""GGW 2, draft: the tall stranger on Ploxx.

Plum stands on Binny's head (after the author's picture) and a long coat
with a hood goes round the two of them: one tall, wobbly stranger. Binny
peeps out through a slit between the buttons; Plum's face looks out of
the hood and his pink hands stick out of the sleeves; Binny's wheel rolls
along under the hem.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
from agi import *                                    # noqa: E402
import plum                                          # noqa: E402
import droid                                         # noqa: E402

CMAP = dict(droid.CMAP)
CMAP.update({"m": MAGENTA, "d": BLUE, "s": LMAGENTA, "W": WHITE, "b": BROWN,
             "B": BROWN, "y": YELLOW, "G": DGREY})
W, H = 17, 56
BINNY_Y = 25


def stack(turn=0):
    """Plum standing on Binny's head (no coat)."""
    g = [["."] * W for _ in range(H)]
    b = droid.front(turn)
    b = [r.replace("d", "G") for r in b]            # droid's dark grey vs Plum's blue
    for y, row in enumerate(b):
        for x, ch in enumerate(row):
            if ch != "." and 0 <= y + BINNY_Y < H:
                g[y + BINNY_Y][x] = ch
    p = plum.FRONT_FRAMES[1]
    for y, row in enumerate(p):
        for x, ch in enumerate(row):
            if ch != ".":
                g[y][x + 3] = ch
    return g


def coat(turn=0):
    g = stack(turn)

    def put(x, y, c):
        if 0 <= x < W and 0 <= y < H:
            g[y][x] = c
    # the hood: round over Plum's head and ears, his face in the opening
    for y in range(0, 14):
        half = {0: 3, 1: 5, 2: 6, 12: 6, 13: 5}.get(y, 7)
        for x in range(8 - half, 9 + half):
            put(x, y, "B")
        put(8 - half - 1, y, "k")
        put(9 + half, y, "k")
    for x in range(4, 13):
        put(x, 0, "k")
    for y in range(4, 13):                           # the face opening
        for x in range(4, 13):
            if not (y in (4, 12) and x in (4, 12)):
                put(x, y, "k")
    for y in range(5, 12):
        for x in range(5, 12):
            put(x, y, plum.FRONT_FRAMES[1][y][x - 3] if x - 3 < 11 else "k")
    # the coat: from the shoulders down to Binny's waist, flaring out
    top, hem = 14, 46
    for y in range(top, hem + 1):
        t = (y - top) / (hem - top)
        l = round(3 - 3 * t) + (1 if y == top else 0)
        r = round(13 + 3 * t) - (1 if y == top else 0)
        for x in range(l, r + 1):
            put(x, y, "B")
        put(l - 1 if l > 0 else l, y, "k")
        put(r + 1 if r < W - 1 else r, y, "k")
    for x in range(0, W):
        put(x, hem, "k")
    for y in range(top, hem):                        # the opening down the middle
        put(8, y, "k")
    for y in (14, 15, 16):                           # lapels
        put(8 - (y - 13), y, "k")
        put(8 + (y - 13), y, "k")
    for y in (20, 26, 40):                           # buttons
        put(9, y, "y")
    # the slit Binny peeps through
    for x in range(5, 12):
        put(x, 30, "k")
        put(x, 31, "k")
    for x in (6, 7, 9, 10):
        put(x, 30, "e")
        put(x, 31, "e")
    put(4, 30, "k")
    put(12, 31, "k")
    for y in range(38, 46, 2):                       # folds in the skirt
        put(4, y, "k")
        put(12, y + 1, "k")
    # a belt
    for x in range(1, 16):
        put(x, 36, "k")
    put(8, 36, "y")
    put(9, 36, "y")
    # sleeves with Plum's pink hands
    for y in range(17, 33):
        put(1, y, "B")
        put(15, y, "B")
        put(0, y, "k")
        put(16, y, "k")
        put(2, y, "k")
        put(14, y, "k")
    for x in (1, 15):
        put(x, 33, "s")
        put(x, 34, "s")
    return ["".join(r) for r in g]


# The author's own drawing (art/stranger.txt, one EGA colour digit per
# pixel): Plum sits on Binny's neck, so the stranger is smaller and slimmer.
EGA_CHARS = "0123456789abcdef"


def stranger(turn=0):
    rows = open(os.path.join(HERE, "stranger.txt")).read().split()
    if turn:                                         # the wheel turns
        rows = [r.replace("7", "x").replace("6", "7", 1 if i == 41 else 0)
                .replace("x", "6") if i in (39, 41) else r for i, r in enumerate(rows)]
    return rows


STRANGER_CMAP = {ch: i for i, ch in enumerate(EGA_CHARS)}


def build(out_dir, preview_dir=None):
    if not preview_dir:
        return
    import stanley
    img = Layer(LCYAN)
    plain = ["".join(r) for r in stack()]
    img.sprite(4, 4, plain, CMAP)
    img.sprite(28, 4, coat(0), CMAP)
    img.sprite(48, 4, coat(1), CMAP)
    img.sprite(70, 4 + 56 - len(stanley.FRONT), stanley.FRONT, stanley.UNIFORM)
    render(img.a[:64, :90], 6).save(f"{preview_dir}/disguise.png")
    img = Layer(LCYAN)
    st = stranger()
    img.sprite(4, 4, st, STRANGER_CMAP)
    img.sprite(24, 4 + len(st) - len(stanley.FRONT), stanley.FRONT, stanley.UNIFORM)
    render(img.a[:56, :44], 6).save(f"{preview_dir}/stranger.png")


if __name__ == "__main__":
    build(None, os.path.join(HERE, "..", "preview"))
