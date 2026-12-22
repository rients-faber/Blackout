"""GGW 2 intro, picture 2 (draft): the writer's study on Earth, at night.

A cosy room: the back wall in warm grey with a wooden skirting, a door on
the left (the hunter comes in there), a window over the desk looking out on
the dark garden under the moon (the black ship will land there), a GGW
poster with Stanley on it, a bookshelf. On the desk an old 1989 computer
whose screen says GALAXY GONE WRONG 2 / CHAPTER 1 and nothing else, a coffee
mug, a desk lamp, and crumpled paper everywhere: on the desk, on the floor,
spilling out of the bin. Rients sits on the office chair with his back to
us (view 1 loop 4).
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
from city import text                                # noqa: E402

WALL_BOTTOM = 84      # the floor line along the back wall
SEAT_Y = 92           # where Rients sits (bottom of his sitting cel)


def paper_ball(v, x, y, big=False):
    """A crumpled ball of paper: white with grey creases, black outline."""
    rows = ([".kkk.", "kWWpk", "kWpWk", "kpWWk", ".kkk."] if big else
            [".kk.", "kWpk", "kpWk", ".kk."])
    v.sprite(x, y, rows, {"k": BLACK, "W": WHITE, "p": LGREY})


def draw(v):
    rnd = random.Random(2)
    wb = WALL_BOTTOM
    # back wall, ceiling, floor
    v.rect(0, 0, 159, wb, LGREY)
    for x in range(0, 160, 8):                       # quiet wallpaper stripes
        v.vline(x, 0, wb - 6, WHITE)
    v.rect(0, 0, 159, 6, DGREY)                      # ceiling edge and cornice
    v.hline(0, 159, 7, BLACK)
    v.hline(0, 159, 8, WHITE)
    v.rect(0, wb - 5, 159, wb, BROWN)                # skirting
    v.hline(0, 159, wb - 6, BLACK)
    v.rect(0, wb + 1, 159, 167, BROWN)               # wooden floor
    for y in range(wb + 5, 168, 6):
        v.hline(0, 159, y, BLACK)
        off = (y * 7) % 23
        for x in range(off, 160, 23):
            v.vline(x, y - 5, y - 1, BLACK)
    v.ellipse(80, 130, 56, 17, RED)                  # rug
    v.ellipse(80, 130, 52, 14, LRED)
    v.ellipse(80, 130, 46, 11, RED)

    # the door, left (the hunter comes in here)
    v.rect(4, 44, 28, wb, BLACK)
    v.rect(6, 46, 26, wb, BROWN)
    v.frame(9, 49, 23, 62, BLACK)
    v.frame(9, 66, 23, wb - 2, BLACK)
    v.rect(23, 65, 24, 66, YELLOW)

    # the window over the desk: night garden, moon, hedge
    wx1, wy1, wx2, wy2 = 44, 20, 104, 56
    v.rect(wx1 - 2, wy1 - 2, wx2 + 2, wy2 + 2, BLACK)
    v.rect(wx1, wy1, wx2, wy2, BLUE)
    for _ in range(14):
        v.px(rnd.randint(wx1, wx2), rnd.randint(wy1, wy1 + 20), WHITE)
    v.ellipse(94, 28, 5, 4, YELLOW)
    v.ellipse(95, 28, 4, 3, WHITE)
    v.rect(wx1, wy2 - 9, wx2, wy2, GREEN)                    # lawn
    for x in range(wx1, wx2 + 1, 6):                         # hedge and a tree
        v.ellipse(x + 3, wy2 - 11, 4, 3 + (x // 6) % 2, BLACK)
    v.rect(57, 32, 59, 44, BLACK)
    v.ellipse(58, 30, 8, 5, BLACK)
    v.rect(wx1, wy2 - 2, wx2, wy2, LGREEN)
    v.vline(74, wy1, wy2, WHITE)                             # window bars
    v.hline(wx1, wx2, 38, WHITE)
    v.frame(wx1 - 1, wy1 - 1, wx2 + 1, wy2 + 1, WHITE)
    for cx in (wx1 - 8, wx2 + 3):                            # curtains
        v.rect(cx, wy1 - 6, cx + 5, wy2 + 6, RED)
        for x in range(cx + 1, cx + 6, 2):
            v.vline(x, wy1 - 6, wy2 + 6, LRED)
        v.frame(cx, wy1 - 6, cx + 5, wy2 + 6, BLACK)
    v.rect(wx1 - 10, wy1 - 8, wx2 + 10, wy1 - 7, BLACK)      # curtain rail

    # the GGW poster, right of the window
    px1, py1, px2, py2 = 118, 16, 136, 50
    v.rect(px1 - 1, py1 - 1, px2 + 1, py2 + 1, BLACK)
    for _ in range(10):
        v.px(rnd.randint(px1, px2), rnd.randint(py1, py2 - 16), WHITE)
    text(v, px1 + 2, py1 + 2, "GGW", YELLOW)
    from stanley import FRONT, UNIFORM
    v.sprite(px1 + 4, py1 + 8, FRONT[:24], UNIFORM)
    v.rect(px1, py2 - 2, px2, py2, MAGENTA)

    # the bookshelf, far right
    bx1, bx2 = 141, 159
    v.rect(bx1, 42, bx2, wb + 2, BLACK)
    v.rect(bx1 + 1, 43, bx2, wb + 1, BROWN)
    for sy in (43, 57, 71):
        x = bx1 + 2
        while x < bx2 - 1:
            h = rnd.randint(8, 12)
            v.rect(x, sy + 12 - h, x + 1, sy + 12,
                   rnd.choice((RED, BLUE, GREEN, CYAN, MAGENTA, YELLOW)))
            x += 3
        v.hline(bx1 + 1, bx2, sy + 13, BLACK)

    # the desk against the back wall: top from the wall (y 71) to its
    # front edge (y 79), the front down to the floor at y 92
    dx1, dx2, back, front, foot = 34, 114, 71, 79, 92
    v.rect(dx1, back, dx2, front, BROWN)
    v.frame(dx1, back, dx2, front, BLACK)
    v.hline(dx1 + 1, dx2 - 1, front - 1, YELLOW)
    v.rect(dx1 + 2, front + 1, dx1 + 22, foot, BROWN)        # drawers
    v.frame(dx1 + 2, front + 1, dx1 + 22, foot, BLACK)
    for y in (front + 5, front + 9):
        v.hline(dx1 + 2, dx1 + 22, y, BLACK)
    for y in (front + 3, front + 7, front + 11):
        v.hline(dx1 + 11, dx1 + 13, y, YELLOW)
    v.rect(dx2 - 3, front + 1, dx2 - 1, foot, BLACK)         # leg
    v.vline(dx2 - 2, front + 1, foot - 1, BROWN)

    # the computer: a beige 1989 box with a fat monitor on top
    v.rect(58, 66, 92, 73, BLACK)
    v.rect(59, 67, 91, 72, LGREY)
    v.rect(82, 69, 89, 70, DGREY)                            # floppy slot
    v.rect(61, 44, 89, 65, BLACK)
    v.rect(62, 45, 88, 65, LGREY)
    v.rect(64, 47, 86, 63, BLACK)
    v.rect(65, 48, 85, 62, BLUE)
    text(v, 66, 49, "GGW 2", WHITE)
    text(v, 66, 55, "CH.1", LCYAN)
    v.hline(80, 82, 59, WHITE)                               # the cursor
    v.rect(64, 75, 86, 77, BLACK)                            # keyboard
    v.hline(65, 85, 76, LGREY)

    # the coffee mug and the desk lamp
    v.rect(96, 69, 100, 74, BLACK)
    v.rect(97, 70, 99, 74, WHITE)
    v.hline(97, 99, 70, BROWN)
    v.px(101, 71, BLACK)
    v.px(101, 72, BLACK)
    v.rect(104, 73, 111, 74, BLACK)                          # lamp: base,
    v.line(108, 73, 110, 62, BLACK)                          # arm,
    v.line(110, 62, 104, 56, BLACK)
    v.poly([(99, 56), (107, 56), (105, 61), (98, 61)], DGREY)   # shade
    v.hline(99, 104, 61, YELLOW)

    # crumpled paper: on the desk, on the floor, out of the bin
    for x, y in ((38, 70), (45, 71), (51, 69), (92, 72)):
        paper_ball(v, x, y)
    v.rect(120, 82, 132, 98, BLACK)                          # waste bin
    v.rect(121, 83, 131, 97, DGREY)
    for x in range(122, 131, 3):
        v.vline(x, 84, 96, BLACK)
    for x, y in ((119, 77), (124, 75), (129, 78), (122, 80)):
        paper_ball(v, x, y, True)
    for x, y in ((20, 104), (42, 124), (98, 114), (128, 138), (64, 152),
                 (138, 104), (12, 146), (106, 156), (90, 100), (52, 98)):
        paper_ball(v, x, y, big=(x % 3 == 0))

    # the office chair (Rients sits on it, his back to us)
    v.rect(64, SEAT_Y, 84, SEAT_Y + 2, BLACK)                # seat
    v.vline(74, SEAT_Y + 3, SEAT_Y + 9, BLACK)
    v.line(65, SEAT_Y + 10, 83, SEAT_Y + 10, BLACK)
    for x in (65, 74, 83):
        v.rect(x - 1, SEAT_Y + 10, x + 1, SEAT_Y + 11, DGREY)


def draft(out_dir, preview_dir=None, num=2):
    pic = Picture()
    draw(pic.vis)
    for y in range(WALL_BOTTOM + 1, 168):
        pic.pri.hline(0, 159, y, band(y))
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/{num}.agipic")
    if preview_dir:
        # the draft with Rients at his desk, for the author
        import rients
        img = Layer(0)
        img.a[:] = pic.vis.a
        sit = rients.SIT_BACK
        img.sprite(67, SEAT_Y - len(sit) + 1, sit, rients.CMAP)
        render(img.a, 4).save(f"{preview_dir}/study.png")


if __name__ == "__main__":
    draft(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
