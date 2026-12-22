"""GGW 3, draft (not in the game yet): the intro's first shot.

The Rust in Peace has just dropped out of warp. In front of her, in the
middle of nowhere, drifts an enormous freighter of the GALACTIC POSTAL
SERVICE ("We always deliver. Eventually."): a long, dented hull that runs
off the left edge of the screen, stacks of cargo containers on her back,
the bridge tower at the stern, flaking paint, rust, a few parcels and
letters drifting loose round her, and a dish antenna sending the distress
signal (in the game: a blinking red light and rings, an animated object).
The Rust in Peace, small, comes in from the lower left.

`python3 art/postship.py` writes drafts/postship.png (4x) and
drafts/postship_1x.png. Not built into the game until the author approves.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402
from city import FONT                               # noqa: E402  (3x5 font)

WIDE = {"W": ["#...#", "#...#", "#.#.#", "#.#.#", ".#.#."],
        "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"]}


def text(v, x, y, s, c):
    """The tiny font, with a W and M that read as such (5 wide)."""
    for ch in s.upper():
        g = WIDE.get(ch) or FONT.get(ch, FONT[" "])
        for j, row in enumerate(g):
            for k, px in enumerate(row):
                if px == "#":
                    v.px(x + k, y + j, c)
        x += len(g[0]) + 1
    return x

HULL_TOP, HULL_BOT = 58, 116          # the side of the hull
STERN = 146                           # where the hull ends on the right


def stars(v, rnd, n):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168),
             rnd.choice((WHITE, LGREY, DGREY, DGREY, DGREY)))


def hull(v, rnd):
    # the side: big grey plates, a darker belly, the deck edge on top
    v.rect(0, HULL_TOP, STERN, HULL_BOT, LGREY)
    v.rect(0, HULL_BOT - 14, STERN, HULL_BOT, DGREY)
    for x in range(0, STERN, 18):                       # plate seams
        v.vline(x, HULL_TOP + 1, HULL_BOT - 15, DGREY)
    v.hline(0, STERN, HULL_TOP + 22, DGREY)
    for x in range(4, STERN - 4, 9):                    # rivets on the belly
        if not 2 < x < 74:
            v.px(x, HULL_BOT - 8, LGREY)
    text(v, 6, HULL_BOT - 10, "RETURN TO SENDER", LGREY)   # her name
    # the stern: slanted, with three dead engine nozzles
    v.poly([(STERN, HULL_TOP), (STERN + 6, HULL_TOP + 8), (STERN + 6, HULL_BOT - 6),
            (STERN, HULL_BOT)], DGREY)
    for y in (HULL_TOP + 12, HULL_TOP + 26, HULL_TOP + 40):
        v.rect(STERN + 6, y, STERN + 10, y + 8, DGREY)
        v.frame(STERN + 6, y, STERN + 10, y + 8, BLACK)
        v.vline(STERN + 10, y + 2, y + 6, BLACK)
    # a faded red band with the name, and the slogan below it
    v.rect(0, HULL_TOP + 4, STERN, HULL_TOP + 17, RED)
    v.hline(0, STERN, HULL_TOP + 4, LRED)
    text(v, 14, HULL_TOP + 7, "GALACTIC POSTAL SERVICE", YELLOW)
    # the logo: an envelope with little wings
    ex, ey = 116, HULL_TOP + 6
    v.rect(ex, ey, ex + 14, ey + 9, WHITE)
    v.frame(ex, ey, ex + 14, ey + 9, BLACK)
    v.line(ex, ey, ex + 7, ey + 5, BLACK)
    v.line(ex + 14, ey, ex + 7, ey + 5, BLACK)
    for i in range(4):
        v.hline(ex - 6 + i, ex - 1, ey + 2 + i * 2, WHITE)
        v.hline(ex + 15, ex + 20 - i, ey + 2 + i * 2, WHITE)
    # flaking paint: bits of the name band and the slogan gone to bare metal
    for _ in range(40):
        x, y = rnd.randrange(0, STERN), rnd.randrange(HULL_TOP + 5, HULL_TOP + 17)
        if v.a[y, x] == YELLOW and rnd.random() < 0.35:
            v.px(x, y, RED)
    for px_, py_ in ((4, 8), (98, 6), (136, 11)):             # peeled patches
        v.rect(px_, HULL_TOP + py_, px_ + 3, HULL_TOP + py_ + 2, LGREY)
        v.px(px_ + 4, HULL_TOP + py_ + 1, LGREY)
        v.px(px_ + 1, HULL_TOP + py_ + 3, LGREY)
    # rust streaks running down from the seams
    for _ in range(26):
        x = rnd.randrange(2, STERN - 2)
        y0 = rnd.randrange(HULL_TOP + 18, HULL_BOT - 18)
        for k in range(rnd.randint(3, 9)):
            if v.a[y0 + k, x] == LGREY:
                v.px(x, y0 + k, BROWN)
    # the slogan on a pale strip, a little worn
    v.rect(2, HULL_TOP + 25, 140, HULL_TOP + 33, WHITE)
    text(v, 5, HULL_TOP + 27, "WE ALWAYS DELIVER. EVENTUALLY.", BLACK)
    for _ in range(14):
        x, y = rnd.randrange(3, 139), rnd.randrange(HULL_TOP + 27, HULL_TOP + 32)
        if v.a[y, x] == BLACK and rnd.random() < 0.5:
            v.px(x, y, LGREY)
    # a dent and a hole with torn edges
    v.ellipse(60, HULL_BOT - 22, 7, 4, DGREY)
    v.ellipse(60, HULL_BOT - 22, 5, 3, BLACK)
    for dx, dy in ((-5, -2), (4, -3), (6, 1), (-6, 2), (0, -4)):
        v.px(60 + dx, HULL_BOT - 22 + dy, LGREY)
    # the outline
    v.hline(0, STERN, HULL_TOP, BLACK)
    v.hline(0, STERN, HULL_BOT, BLACK)
    v.line(STERN, HULL_TOP, STERN + 6, HULL_TOP + 8, BLACK)
    v.line(STERN, HULL_BOT, STERN + 6, HULL_BOT - 6, BLACK)
    v.vline(STERN + 6, HULL_TOP + 8, HULL_BOT - 6, BLACK)


def containers(v, rnd):
    """Stacks of cargo containers on the deck, in faded colours."""
    cols = (BROWN, DGREY, BLUE, RED, CYAN, BROWN)
    x = 2
    while x < 108:
        w = rnd.choice((12, 14, 16))
        h = rnd.choice((1, 2, 2, 3))
        for k in range(h):
            y1 = HULL_TOP - 8 * (k + 1)
            c = rnd.choice(cols)
            v.rect(x, y1, x + w - 1, y1 + 7, c)
            v.frame(x, y1, x + w - 1, y1 + 7, BLACK)
            for xx in range(x + 3, x + w - 2, 3):          # ribs
                v.vline(xx, y1 + 2, y1 + 5, BLACK if c != DGREY else LGREY)
        x += w + rnd.choice((0, 1, 3))
    # one container has burst open: parcels spilling out
    v.rect(64, HULL_TOP - 8, 76, HULL_TOP - 1, BROWN)
    v.frame(64, HULL_TOP - 8, 76, HULL_TOP - 1, BLACK)
    v.rect(66, HULL_TOP - 7, 74, HULL_TOP - 2, BLACK)


def bridge(v):
    """The bridge tower at the stern: dark windows, one red light, a dish."""
    x1, x2, top = 112, 140, 22
    v.rect(x1, top, x2, HULL_TOP - 1, LGREY)
    v.rect(x1, top, x1 + 3, HULL_TOP - 1, DGREY)
    v.frame(x1, top, x2, HULL_TOP - 1, BLACK)
    v.rect(x1 - 4, top + 6, x2 + 4, top + 13, DGREY)           # the bridge deck
    v.frame(x1 - 4, top + 6, x2 + 4, top + 13, BLACK)
    for x in range(x1 - 2, x2 + 3, 5):                         # windows, all dark
        v.rect(x, top + 8, x + 2, top + 11, BLACK)
    v.rect(x1 + 1, top + 8, x1 + 3, top + 11, BLUE)             # but one glints
    for y in range(top + 18, HULL_TOP - 3, 6):
        v.hline(x1 + 6, x2 - 3, y, DGREY)
    # the dish antenna on top, sending the distress signal
    v.vline(126, top - 8, top, LGREY)
    v.ellipse(126, top - 10, 6, 3, LGREY)
    v.ellipse(126, top - 11, 5, 2, WHITE)
    v.line(126, top - 10, 129, top - 16, BLACK)
    v.px(129, top - 17, LRED)
    v.px(130, top - 17, LRED)


def flotsam(v, rnd):
    """Letters and parcels drifting loose round the ship."""
    for x, y in ((20, 24), (44, 14), (92, 18), (150, 40), (8, 128), (98, 134),
                 (140, 128), (30, 150), (72, 146), (154, 150)):
        if rnd.random() < 0.5:
            v.rect(x, y, x + 3, y + 2, WHITE)                    # a letter
            v.px(x + 1, y + 1, LGREY)
        else:
            v.rect(x, y, x + 3, y + 3, BROWN)                    # a parcel
            v.vline(x + 1, y, y + 3, YELLOW)


def draw(v):
    rnd = random.Random(301)
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 130)
    containers(v, rnd)
    bridge(v)
    hull(v, rnd)
    flotsam(v, rnd)


def rip_small(v, x0, y0):
    """The Rust in Peace (GGW 2's view 48), stamped for the draft only; in
    the game she'll be an object gliding in."""
    import fuzzbol
    cel = fuzzbol.view48()[0][0]
    for y, row in enumerate(cel.pix):
        for x, c in enumerate(row):
            if c is not None:
                v.px(x0 + x, y0 + y, c)


def draft(out=os.path.join(HERE, "..", "drafts")):
    os.makedirs(out, exist_ok=True)
    img = Layer(BLACK)
    draw(img)
    try:
        rip_small(img, 14, 126)
    except Exception as e:                              # the draft can do without
        print("no Rust in Peace in the draft:", e)
    render(img.a, 4).save(f"{out}/postship.png")
    render(img.a, 1).save(f"{out}/postship_1x.png")


if __name__ == "__main__":
    draft()
