"""GGW 3, draft 2 (not in the game yet): the cockpit of the Rust in Peace.

Like GGW 2's opening shot (art/deel2/aboard.py): a close-up from outside,
the rusty grey hull of the Rust in Peace among the stars, with a window
cut into it. Inside, the cockpit, nose to the right (the way she flies):
the slanted windscreen full of stars, the dashboard with the yoke and
Plum in the pilot's seat; in the middle Stanley and Binny; on the left
wall the old radio set with its red lamp (it will blink: the distress
signal) and Stanley's own touch, a little espresso machine on a shelf.
Old Gorp didn't clean much: rust stains, a loose cable, a dent.

`python3 art/rip_cockpit.py` writes drafts/rip_cockpit.png (4x).
Not built into the game until the author approves.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

WX1, WY1, WX2, WY2 = 12, 34, 148, 128      # the window cut into the hull
FLOOR = 112                               # the cockpit floor line
SCREEN_X = 112                            # where the windscreen starts


def hull(v, rnd):
    """The Rust in Peace's hull, as in GGW 2: light grey and white plates,
    brown and red rust running down, rivets, a dent."""
    top, bot = 16, 150
    v.rect(0, top, 159, bot, LGREY)
    v.rect(0, top + 1, 159, top + 3, WHITE)                  # highlight
    v.rect(0, bot - 12, 159, bot, DGREY)                     # the belly
    v.hline(0, 159, top, BLACK)
    v.hline(0, 159, bot, BLACK)
    v.hline(0, 159, bot - 12, BLACK)
    for x in range(0, 160, 26):                              # plate seams
        v.vline(x, top + 4, bot - 13, DGREY)
    for y in (top + 8, bot - 16):
        for x in range(3, 158, 6):
            v.px(x, y, DGREY)
    for x, y0, n in ((8, 21, 9), (57, 20, 7), (63, 22, 5), (101, 19, 10), (150, 22, 8),
                     (22, WY2 + 5, 7), (84, WY2 + 4, 9), (118, WY2 + 6, 6)):   # rust streaks
        for k in range(n):
            if v.a[y0 + k, x] == LGREY:
                v.px(x, y0 + k, BROWN)
                if k < n // 2 and v.a[y0 + k, x + 1] == LGREY:
                    v.px(x + 1, y0 + k, BROWN)
    v.ellipse(132, 140, 6, 3, DGREY)                         # a dent in the belly
    v.hline(128, 136, 139, BLACK)
    v.rect(30, 20, 44, 27, WHITE)                            # the name, half gone
    v.frame(30, 20, 44, 27, BLACK)
    for x in (32, 35, 38, 41):
        v.vline(x, 22, 25, DGREY)


def inside(v, rnd):
    # the window frame
    v.rect(WX1 - 3, WY1 - 3, WX2 + 3, WY2 + 3, BLACK)
    v.rect(WX1 - 2, WY1 - 2, WX2 + 2, WY2 + 2, DGREY)
    v.frame(WX1 - 1, WY1 - 1, WX2 + 1, WY2 + 1, BLACK)
    # the back wall: dull grey-blue panels, a darker ceiling
    v.rect(WX1, WY1, WX2, FLOOR, BLUE)
    v.rect(WX1, WY1, WX2, WY1 + 6, DGREY)
    v.hline(WX1, WX2, WY1 + 6, BLACK)
    for x in range(WX1 + 14, SCREEN_X, 20):
        v.vline(x, WY1 + 7, FLOOR - 1, BLACK)
    v.hline(WX1, SCREEN_X, WY1 + 28, BLACK)
    for x, y, n in ((28, 50, 6), (95, 44, 9), (88, 92, 5)):   # rust stains
        for k in range(n):
            v.px(x, y + k, BROWN)
        v.px(x + 1, y, BROWN)
    # the floor: a grating
    v.rect(WX1, FLOOR, WX2, WY2, DGREY)
    v.hline(WX1, WX2, FLOOR, BLACK)
    for y in range(FLOOR + 4, WY2, 4):
        v.hline(WX1, WX2, y, BLACK)
    for x in range(WX1 + 4, WX2, 6):
        v.vline(x, FLOOR + 1, WY2, BLACK)
    # a pipe along the ceiling, a loose cable hanging from it
    v.rect(WX1, WY1 + 8, SCREEN_X, WY1 + 9, LGREY)
    v.hline(WX1, SCREEN_X, WY1 + 10, BLACK)
    for i in range(14):
        v.px(70 + (i // 3) % 2, WY1 + 11 + i, RED if i < 13 else YELLOW)


def windscreen(v, rnd):
    """The slanted windscreen in the nose, full of stars."""
    pts = [(SCREEN_X, WY1), (WX2, WY1), (WX2, 92), (SCREEN_X + 22, 92)]
    v.poly(pts, BLACK)
    for _ in range(26):
        x, y = rnd.randrange(SCREEN_X + 2, WX2), rnd.randrange(WY1 + 1, 91)
        if v.a[y, x] == BLACK and (y - WY1) * 22 > (x - SCREEN_X) * -1:
            v.px(x, y, rnd.choice((WHITE, LGREY, DGREY)))
    v.line(SCREEN_X, WY1, SCREEN_X + 22, 92, LGREY)          # the frame
    v.line(SCREEN_X - 1, WY1, SCREEN_X + 21, 92, BLACK)
    v.hline(SCREEN_X + 22, WX2, 92, LGREY)
    v.line(SCREEN_X + 14, WY1, SCREEN_X + 28, 92, DGREY)     # a strut
    v.line(SCREEN_X + 20, WY1 + 6, SCREEN_X + 26, WY1 + 20, LCYAN)   # glints
    v.line(SCREEN_X + 30, WY1 + 4, SCREEN_X + 34, WY1 + 12, LCYAN)


def dashboard(v):
    """The dashboard under the windscreen: lamps, a scanner, the yoke."""
    x1, y1 = SCREEN_X + 16, 93
    v.poly([(SCREEN_X + 10, 100), (x1, y1), (WX2, y1), (WX2, 104), (SCREEN_X + 10, 104)], DGREY)
    v.line(SCREEN_X + 10, 100, x1, y1, BLACK)
    v.hline(x1, WX2, y1, BLACK)
    v.rect(SCREEN_X + 10, 104, WX2, FLOOR, BLACK)
    v.rect(SCREEN_X + 12, 105, WX2, FLOOR - 1, DGREY)
    for x, c in ((131, LRED), (134, YELLOW), (137, LGREEN), (140, LRED), (143, LGREEN)):
        v.px(x, 96, c)
    v.rect(130, 98, 138, 102, BLACK)                         # the scanner: empty
    v.hline(131, 137, 100, GREEN)
    v.vline(124, 96, 102, BLACK)                             # the yoke
    v.rect(121, 94, 127, 95, BLACK)
    v.px(121, 93, BLACK)
    v.px(127, 93, BLACK)
    # the pilot's seat, facing the nose
    v.rect(100, 88, 103, 108, BLACK)
    v.rect(101, 89, 102, 107, BROWN)
    v.rect(100, 104, 114, 107, BLACK)
    v.rect(101, 104, 113, 106, BROWN)
    v.rect(106, 108, 108, FLOOR + 2, BLACK)


def radio(v):
    """The old radio on the left wall; its red lamp will blink."""
    x1, y1, x2, y2 = 18, 60, 42, 82
    v.rect(x1, y1, x2, y2, BLACK)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, LGREY)
    v.rect(x1 + 3, y1 + 3, x1 + 11, y1 + 11, DGREY)          # the speaker
    for y in range(y1 + 4, y1 + 11, 2):
        v.hline(x1 + 4, x1 + 10, y, BLACK)
    v.rect(x1 + 14, y1 + 3, x2 - 3, y1 + 6, BLACK)           # the frequency strip
    v.px(x1 + 17, y1 + 4, YELLOW)
    for x in (x1 + 15, x1 + 20):                             # two knobs
        v.rect(x, y1 + 9, x + 2, y1 + 11, BLACK)
    v.rect(x2 - 4, y1 + 9, x2 - 2, y1 + 11, RED)             # the lamp (blinks)
    v.rect(x1 + 3, y1 + 15, x2 - 3, y1 + 19, DGREY)          # a tray
    v.vline(x1 + 6, y2, y2 + 6, BLACK)                       # the microphone lead
    v.rect(x1 + 4, y2 + 6, x1 + 8, y2 + 9, BLACK)


def espresso(v):
    """Stanley's own touch: a little espresso machine on a shelf."""
    v.rect(48, 70, 66, 71, BLACK)                            # the shelf
    v.rect(48, 70, 66, 70, BROWN)
    v.rect(52, 58, 62, 69, BLACK)
    v.rect(53, 59, 61, 68, LRED)
    v.rect(53, 59, 61, 60, WHITE)
    v.rect(56, 63, 58, 64, BLACK)                            # the group head
    v.rect(56, 66, 58, 68, WHITE)                            # a cup
    v.px(57, 57, LGREY)                                      # steam
    v.px(58, 55, LGREY)
    v.rect(60, 61, 60, 62, YELLOW)                           # its lamp


def draw(v):
    rnd = random.Random(303)
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(70):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))
    hull(v, rnd)
    inside(v, rnd)
    windscreen(v, rnd)
    dashboard(v)
    radio(v)
    espresso(v)


def characters(img):
    """The three of them, for the draft (in the game they are views)."""
    import droid
    import plum
    import stanley
    img.sprite(72, FLOOR - len(stanley.FRONT) + 1, stanley.FRONT, stanley.UNIFORM)
    binny = droid.front()
    img.sprite(46, FLOOR + 5 - len(binny) + 1, binny, droid.CMAP)
    side = plum.SIDE_FRAMES[0]
    img.sprite(104, 104 - len(side) + 1, side, plum.CMAP)


def draft(out=os.path.join(HERE, "..", "drafts")):
    os.makedirs(out, exist_ok=True)
    img = Layer(BLACK)
    draw(img)
    characters(img)
    render(img.a, 4).save(f"{out}/rip_cockpit.png")


if __name__ == "__main__":
    draft()
