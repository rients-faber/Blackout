"""Stanley Drift, the hero of Galaxy Gone Wrong: a clumsy space janitor
with a mop of tousled ginger hair falling over his forehead, a green
jumpsuit with a white name badge, a zip and a belt, and big black boots
(after the author's poster). Drawn from scratch for
this game (front, side and back); the walk cycles are worked out from leg
and arm angles, frame by frame.

View 0: polka-dot pajamas. View 1: the green jumpsuit.

Letters in the drawings:
  h hair  s skin  r skin shadow / mouth / freckles  k black (eyes, belt, boots)
  g cloth  d cloth shadow (and the leg and arm further away)  W badge
  p sleeve  P sleeve highlight

Loops: 0 right, 1 left (mirror of right), 2 down (front), 3 up (back).
Frame sizes as before: front 11x31, side and back 15x35 (feet on the
bottom row), so every room and every view built from these still fits.
"""

from agi import *

BASE = {"h": BROWN, "r": RED, "s": LRED, "k": BLACK}
UNIFORM = dict(BASE, g=GREEN, d=BLACK, p=GREEN, P=LGREEN, W=WHITE)
PAJAMAS = dict(BASE, g=LBLUE, d=BLUE, p=BLUE, P=LBLUE, W=WHITE, D=WHITE)
FROZEN = {"h": CYAN, "r": CYAN, "s": LCYAN, "k": BLUE, "g": LCYAN, "d": CYAN,
          "p": CYAN, "P": LCYAN, "W": WHITE, "D": WHITE}
CMAP = PAJAMAS

# --- front (facing down) -------------------------------------------------

FRONT_TOP = [
    "...hhhhh...",
    "..hhhhhhhh.",
    ".hhhhhhhhhh",
    ".hhhshhhhh.",
    ".hsssssssh.",
    ".hsksssksh.",
    "..ssssrss..",
    "...srrrs...",
    "....sss....",
    "..dgggggd..",
    ".pggdgdggp.",
    "ppgggdgggpp",
    "pPgWgdgggPp",
    "pPgggdgggPp",
    "pPgggdgggPp",
    "pPgggdgggPp",
    ".pgggdgggp.",
    ".skkkrkkks.",
    ".s.ggdgg.s.",
    "...ggdgg...",
    "...gg.gg...",
]

FRONT_LEGS = {
    "left": [            # left leg planted, right foot lifted
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gd...",
        "...gg.kkk..",
        "...gd.kkk..",
        "..kkk......",
        "..kkk......",
        "..kkkk.....",
    ],
    "stand": [
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...dg.gd...",
        "..kkk.kkk..",
        "..kkk.kkk..",
        ".kkkk.kkkk.",
    ],
    "right": [
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...gg.gg...",
        "...dg.gg...",
        "..kkk.gg...",
        "..kkk.dg...",
        "......kkk..",
        "......kkk..",
        ".....kkkk..",
    ],
}

FRONT_FRAMES = [FRONT_TOP + FRONT_LEGS[k] for k in ("left", "stand", "right", "stand")]
FRONT = FRONT_TOP + FRONT_LEGS["stand"]

# --- side and back: worked out per frame ---------------------------------

W, H = 15, 35
HIP_Y, FOOT_Y = 22, 32           # boots from FOOT_Y to the bottom row


class Grid:
    def __init__(self):
        self.a = [["."] * W for _ in range(H)]

    def px(self, x, y, c, over=True):
        if 0 <= x < W and 0 <= y < H and (over or self.a[y][x] == "."):
            self.a[y][x] = c

    def line(self, x0, y0, x1, y1, c, width=1, over=True):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n)
            y = round(y0 + (y1 - y0) * i / n)
            for dx in range(width):
                self.px(x + dx, y, c, over)

    def rows(self):
        return ["".join(r) for r in self.a]


SIDE_HEAD = [               # facing right, top row = 2
    ".....hhhhh.....",
    "....hhhhhhhh...",
    "...hhhhhhhhhh..",
    "...hhhhhhhhs...",
    "...hhhhsssss...",
    "...hhhsssks....",
    "....hhssssss...",
    ".....hssrrs....",
    "......ssss.....",
    ".......ss......",
]

# one stride: (front foot x, lifted?), (back foot x, lifted?) from the hip
SIDE_STEPS = [(4, 0, -3, 0), (3, 0, -2, 1), (1, 0, 0, 2), (-1, 0, 2, 1),
              (-3, 0, 4, 0), (-2, 1, 3, 0), (0, 2, 1, 0), (2, 1, -1, 0)]


def leg(g, hip, foot, lift, edge):
    """A trouser leg from the hip to the boot; edge: a dark line along its
    back, so the two legs don't run together."""
    fx = hip + foot
    fy = FOOT_Y - lift
    g.line(hip, HIP_Y, fx, fy - 1, "g", 2)
    if edge:
        g.line(hip - 1, HIP_Y + 1, fx - 1, fy - 1, "d")
    for y in range(fy, min(H, fy + 3)):
        g.line(fx - 1, y, fx + 2, y, "k")
    if fy + 2 < H:
        g.px(fx + 3, fy + 2, "k")


def side_frame(k):
    """Walking right, frame k of 8."""
    g = Grid()
    ff, fl, bf, bl = SIDE_STEPS[k]
    hip = 7
    leg(g, hip, bf, bl, False)            # the far leg
    leg(g, hip, ff, fl, True)             # the near leg, outlined at the back
    swing = -ff // 2
    # the far arm, just a hand showing behind
    g.px(8 - swing, 20, "s")
    # body: jumpsuit, collar, badge, belt
    for y in range(12, 22):
        for x in range(5, 10):
            g.px(x, y, "g")
    for x in range(5, 10):
        g.px(x, 20, "k")
    g.px(8, 20, "r")
    g.px(8, 14, "W")
    g.px(9, 12, "d")
    g.px(9, 13, "d")
    # the head and neck
    for j, row in enumerate(SIDE_HEAD):
        for i, ch in enumerate(row):
            if ch != ".":
                g.px(i, 2 + j, ch)
    # the near arm swings opposite to the near leg: a light sleeve with a
    # dark edge, the hand below the cuff
    hx = 6 - swing
    g.line(6, 13, hx, 19, "d")
    g.line(7, 13, hx + 1, 19, "P")
    g.px(hx, 20, "s")
    g.px(hx + 1, 20, "s")
    g.px(hx + 1, 21, "s")
    return g.rows()


BACK_HEAD = [
    ".....hhhhh.....",
    "....hhhhhhh....",
    "...hhhhhhhhh...",
    "...hhhhhhhhh...",
    "...hhhhhhhhh...",
    "....shhhhhhs...",
    ".....hhhhhh....",
    "......ssss.....",
]

BACK_STEPS = [(0, 0), (1, 0), (2, 0), (0, 0), (0, 1), (0, 2)]   # lift of left, right foot


def back_frame(k):
    """Walking away, frame k of 6."""
    g = Grid()
    ll, rl = BACK_STEPS[k]
    for x0, lift in ((5, ll), (8, rl)):
        top = HIP_Y
        foot = FOOT_Y - lift
        for y in range(top, foot):
            g.px(x0, y, "g")
            g.px(x0 + 1, y, "g")
        g.px(x0, foot - 1, "d")
        for y in range(foot, min(H, foot + 3)):
            g.px(x0 - 1 if x0 == 5 else x0, y, "k")
            g.px(x0, y, "k")
            g.px(x0 + 1, y, "k")
            g.px(x0 + 2 if x0 == 8 else x0 + 1, y, "k")
    # body from behind: jumpsuit, belt, sleeves
    for y in range(10, 22):
        for x in range(4, 11):
            g.px(x, y, "g")
    for x in range(4, 11):
        g.px(x, 10, "d")
        g.px(x, 20, "k")
    g.px(7, 11, "d")
    g.px(7, 21, "d")
    swing = 1 if ll else (-1 if rl else 0)
    for side, x in ((-1, 3), (1, 11)):
        dy = swing * side
        for y in range(11, 19 + dy):
            g.px(x, y, "p" if side < 0 else "P")
        g.px(x, 19 + dy, "s")
        g.px(x, 20 + dy, "s")
    for j, row in enumerate(BACK_HEAD):
        for i, ch in enumerate(row):
            if ch != ".":
                g.px(i, 2 + j, ch)
    return g.rows()


SIDE_FRAMES = [side_frame(k) for k in range(8)]
BACK_FRAMES = [back_frame(k) for k in range(6)]


def pajamafy(rows):
    """Turn a jumpsuit drawing into pajamas: polka dots, no belt, bare feet.

    Boots become pajama legs except for the bottom two boot rows (the feet)."""
    grid = [list(r) for r in rows]
    h = len(grid)
    last = max(y for y, r in enumerate(grid) if any(c != "." for c in r))
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == "k" and y > 8:
                if y < last - 4:
                    grid[y][x] = "g"           # the belt
                elif y < last - 1:
                    grid[y][x] = "g"           # the top of the boots
                else:
                    grid[y][x] = "s"           # bare feet
            if ch == "r" and 9 < y < last - 4 and "k" in rows[y]:
                grid[y][x] = "g"               # belt buckle
            if grid[y][x] == "g" and (x + 3 * y) % 7 == 0:
                grid[y][x] = "D"
            if ch == "W":
                grid[y][x] = "g"
    return ["".join(r) for r in grid]


def ego_loops(variant):
    def cel(rows):
        if variant == "pajamas":
            return Cel(pajamafy(rows), PAJAMAS)
        return Cel(rows, UNIFORM)
    side = [cel(r) for r in SIDE_FRAMES]
    return [side, [c.mirrored() for c in side],
            [cel(r) for r in FRONT_FRAMES],
            [cel(r) for r in BACK_FRAMES]]


def build(out_dir, preview_dir=None):
    for num, variant in ((0, "pajamas"), (1, "uniform")):
        loops = ego_loops(variant)
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            preview_cels([c for l in loops for c in l], f"{preview_dir}/stanley{num}.png", scale=5)
