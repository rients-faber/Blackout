"""GGW 2 intro, draft: aboard the Finders Keepers, weeks of nothing.

Pic 1: like the zoom on Rients's window (flat.py), a close-up from
outside: the patched orange hull of the Finders Keepers drifting among the
stars, with a big window cut into it (as in the author's own hall drawing,
GGW 1 room 31). Inside, the hall: Grabbz's empty cage, a pipe along the
ceiling, a bench, tally marks scratched on the wall (the days go by).
Stanley sits on the bench staring at nothing, Binny stands beside him with
dimmed eyes, Plum hangs upside down from the pipe. The day counter
("Day 1... Day 9... Day 23...") will be printed over it in the game.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402

WX1, WY1, WX2, WY2 = 12, 34, 148, 128      # the window cut into the hull
FLOOR = 112                               # the hall's floor line
BENCH_Y = 106                             # top of the bench

# Stanley sitting, from the front: his top half, knees towards us
SIT_LEGS = [
    "..ggggggg..",
    "..ggg.ggg..",
    "...gg.gg...",
    "...gg.gg...",
    "...gg.gg...",
    "..kkk.kkk..",
    ".kkkk.kkkk.",
]


def rivets(v, x1, x2, y, step=6):
    for x in range(x1, x2 + 1, step):
        v.px(x, y, BLACK)


def draw(v):
    rnd = random.Random(1)
    v.rect(0, 0, 159, 167, BLACK)                    # space
    for _ in range(70):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))
    # the hull: a fat orange tube across the screen, a blue stripe
    top, bot = 16, 150
    v.rect(0, top, 159, bot, BROWN)
    v.hline(0, 159, top, BLACK)
    v.hline(0, 159, bot, BLACK)
    v.rect(0, top + 1, 159, top + 3, YELLOW)         # a highlight on top
    v.rect(0, bot - 10, 159, bot - 5, BLUE)          # the low blue stripe
    v.hline(0, 159, bot - 10, LBLUE)
    for y in (top + 8, bot - 14):
        rivets(v, 2, 158, y)
    # Plum's patches: grey plates bolted on (GGW 1, the end of part 3)
    for x1, y1, x2, y2 in ((96, 19, 120, 29), (20, 132, 44, 139), (150, 50, 159, 90),
                           (0, 96, 8, 120)):
        v.rect(x1, y1, x2, y2, LGREY)
        v.frame(x1, y1, x2, y2, BLACK)
        for x, y in ((x1 + 2, y1 + 2), (x2 - 2, y1 + 2), (x1 + 2, y2 - 2), (x2 - 2, y2 - 2)):
            v.px(x, y, DGREY)
    v.rect(60, 22, 63, 24, DGREY)                    # a scorch mark
    v.px(62, 25, DGREY)

    # the window cut into the hull, a yellow frame
    v.rect(WX1 - 3, WY1 - 3, WX2 + 3, WY2 + 3, BLACK)
    v.rect(WX1 - 2, WY1 - 2, WX2 + 2, WY2 + 2, YELLOW)
    v.frame(WX1 - 1, WY1 - 1, WX2 + 1, WY2 + 1, BLACK)
    # inside: the lounge in blue
    v.rect(WX1, WY1, WX2, FLOOR, LBLUE)
    v.rect(WX1, WY1, WX2, WY1 + 6, BLUE)             # ceiling
    v.hline(WX1, WX2, WY1 + 6, BLACK)
    for x in range(WX1 + 12, WX2, 22):               # wall panels
        v.vline(x, WY1 + 13, FLOOR - 1, BLUE)
    v.rect(WX1, FLOOR, WX2, WY2, DGREY)              # floor
    v.hline(WX1, WX2, FLOOR, BLACK)
    for y in range(FLOOR + 5, WY2, 5):
        v.hline(WX1, WX2, y, BLACK)
    for x in range(WX1 + 8, WX2, 14):
        v.vline(x, FLOOR + 1, WY2, BLACK)
    # a rug in front of the sofa
    v.rect(34, FLOOR + 3, 84, FLOOR + 10, RED)
    v.frame(34, FLOOR + 3, 84, FLOOR + 10, BLACK)
    v.rect(37, FLOOR + 5, 81, FLOOR + 8, LRED)
    v.rect(40, FLOOR + 6, 78, FLOOR + 7, RED)
    # a pipe along the ceiling (Plum hangs from it)
    v.rect(WX1, WY1 + 9, WX2, WY1 + 11, LGREY)
    v.hline(WX1, WX2, WY1 + 9, WHITE)
    v.hline(WX1, WX2, WY1 + 12, BLACK)
    for x in range(WX1 + 6, WX2, 24):
        v.rect(x, WY1 + 7, x + 1, WY1 + 12, DGREY)

    # a potted jungle plant in the corner (a souvenir from Blistervale)
    v.rect(15, 100, 27, FLOOR + 2, BLACK)            # the pot
    v.rect(16, 101, 26, FLOOR + 1, BROWN)
    v.hline(16, 26, 103, RED)
    v.rect(17, 99, 25, 100, BLACK)
    for (x0, y0, x1, y1, c) in ((21, 99, 14, 70, GREEN), (21, 99, 28, 66, GREEN),
                                (21, 99, 19, 60, LGREEN), (21, 99, 31, 80, LGREEN),
                                (21, 99, 13, 84, GREEN), (21, 99, 25, 56, CYAN)):
        v.line(x0, y0, x1, y1, BLACK)
        v.line(x0 + 1, y0, x1 + 1, y1, c)
    for (x, y, c) in ((14, 69, LGREEN), (28, 65, GREEN), (19, 59, GREEN), (31, 79, GREEN),
                      (12, 83, LGREEN), (25, 55, LCYAN)):
        v.rect(x - 1, y - 1, x + 1, y + 1, c)
        v.px(x, y - 2, BLACK)

    # the poster: a kitten hanging from a branch, HANG IN THERE
    px1, py1, px2, py2 = 36, 50, 54, 74
    v.rect(px1, py1, px2, py2, BLACK)
    v.rect(px1 + 1, py1 + 1, px2 - 1, py2 - 1, LCYAN)
    v.rect(px1 + 1, py2 - 6, px2 - 1, py2 - 1, WHITE)
    v.hline(px1 + 2, px2 - 2, py1 + 4, BROWN)        # the branch
    v.hline(px1 + 2, px2 - 2, py1 + 5, BROWN)
    v.px(px1 + 6, py1 + 3, GREEN)
    v.px(px1 + 13, py1 + 3, GREEN)
    v.rect(px1 + 8, py1 + 6, px1 + 9, py1 + 8, LGREY)    # paws
    v.rect(px1 + 7, py1 + 9, px1 + 11, py1 + 14, LGREY)  # the kitten
    v.rect(px1 + 7, py1 + 9, px1 + 7, py1 + 9, BROWN)
    v.px(px1 + 8, py1 + 11, BLACK)
    v.px(px1 + 10, py1 + 11, BLACK)
    v.px(px1 + 12, py1 + 15, LGREY)                  # tail
    for i, x in enumerate(range(px1 + 3, px2 - 2, 2)):   # the caption, tiny
        v.px(x, py2 - 4, BLACK)
        if i % 2:
            v.px(x, py2 - 3, BLACK)
    # tally marks scratched on the wall: the days go by
    tx, ty = 76, 52
    for group in range(4):
        gx = tx + group * 9
        for i in range(4):
            v.vline(gx + i * 2, ty, ty + 6, BLACK)
        v.line(gx - 1, ty + 5, gx + 7, ty + 1, BLACK)
    for i in range(3):                               # ...and three more
        v.vline(tx + 36 + i * 2, ty, ty + 6, BLACK)
    # the dartboard, three darts nowhere near the middle
    dx, dy = 126, 62
    for r, c in ((7, BLACK), (6, RED), (4, WHITE), (3, GREEN), (1, RED)):
        for y in range(dy - r, dy + r + 1):
            for x in range(dx - r, dx + r + 1):
                if (x - dx) ** 2 + (y - dy) ** 2 <= r * r + 1:
                    v.px(x, y, c)
    v.px(dx, dy, YELLOW)
    for (x, y) in ((112, 74), (139, 70), (131, 79)):     # darts in the wall
        v.line(x, y, x + 2, y - 2, YELLOW)
        v.px(x + 3, y - 3, RED)

    # the sofa: fat, red, sagging in the middle
    sx1, sx2 = 32, 86
    v.rect(sx1 + 4, 86, sx2 - 4, 104, BLACK)         # the back
    v.rect(sx1 + 5, 87, sx2 - 5, 103, RED)
    v.hline(sx1 + 6, sx2 - 6, 88, LRED)
    v.vline((sx1 + sx2) // 2, 89, 102, BLACK)        # two cushions
    v.rect(sx1, 102, sx2, 112, BLACK)                # seat and front
    v.rect(sx1 + 1, 103, sx2 - 1, 105, LRED)
    v.rect(sx1 + 1, 107, sx2 - 1, 110, RED)
    v.hline(sx1 + 1, sx2 - 1, 106, BLACK)
    for x in (sx1, sx2 - 6):                         # the arm rests
        v.rect(x, 95, x + 6, 110, BLACK)
        v.rect(x + 1, 96, x + 5, 109, RED)
        v.hline(x + 1, x + 5, 96, LRED)
    v.rect(sx1 + 1, 111, sx1 + 3, 112, BROWN)        # stubby feet
    v.rect(sx2 - 3, 111, sx2 - 1, 112, BROWN)
    v.rect(sx1 + 12, 108, sx1 + 14, 109, BROWN)      # a patch on the front
    # the bin beside it, a crumpled cup on top
    v.rect(89, 102, 96, FLOOR + 1, BLACK)
    v.rect(90, 103, 95, FLOOR, LGREY)
    v.vline(92, 104, FLOOR - 1, DGREY)
    v.rect(91, 100, 93, 101, WHITE)
    # the little table with a coffee cup, and a chair
    v.rect(116, 98, 136, 100, BLACK)
    v.rect(117, 98, 135, 99, BROWN)
    v.rect(118, 101, 119, FLOOR + 3, BLACK)
    v.rect(133, 101, 134, FLOOR + 3, BLACK)
    v.rect(122, 94, 126, 97, WHITE)                  # the cup
    v.frame(122, 94, 126, 97, BLACK)
    v.px(127, 95, BLACK)
    v.px(124, 92, LGREY)
    v.px(123, 90, LGREY)
    v.rect(138, 84, 140, 106, BLACK)                 # the chair, side on
    v.rect(138, 100, 146, 102, BLACK)
    v.rect(139, 85, 139, 100, BROWN)
    v.rect(139, 101, 145, 101, BROWN)
    v.rect(145, 103, 146, FLOOR + 3, BLACK)
    v.rect(138, 103, 139, FLOOR + 3, BLACK)


def characters(img):
    """The three of them, for the draft (in the game they are views)."""
    import droid
    import plum
    import stanley
    sit = stanley.FRONT_TOP + SIT_LEGS
    img.sprite(54, FLOOR - len(sit) + 1, sit, stanley.UNIFORM)
    binny = droid.front(eyes="E")
    img.sprite(98, FLOOR + 7 - len(binny) + 1, binny, droid.CMAP)
    hang = list(reversed(plum.FRONT_FRAMES[1]))
    img.sprite(60, WY1 + 12, hang, plum.CMAP)


def build(out_dir, preview_dir=None, num=2):
    pic = Picture()
    draw(pic.vis)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/{num}.agipic")
    if preview_dir:
        img = Layer(0)
        img.a[:] = pic.vis.a
        characters(img)
        render(img.a, 4).save(f"{preview_dir}/aboard.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
