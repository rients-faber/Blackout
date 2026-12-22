"""Rients, the writer of Galaxy Gone Wrong (GGW 2's kidnapped author),
after the author's own photographs: a brown herringbone flat cap, black
rectangular glasses, a grey beard with a darker moustache, a white shirt
with rolled-up sleeves, a black bow tie, black braces, khaki trousers
and brown shoes (no apron: the author's wish).

Same size and walk scheme as Stanley (GGW 1, art/stanley.py): front 11x31,
side and back 15x35, feet on the bottom row.

Letters:
  c cap  C cap brim  s skin  r skin shadow / mouth  k black (glasses,
  bow tie, shoes)  e eye  b beard  m moustache  W shirt  u braces
  t trousers (khaki)  T trouser crease  o shoes (brown)  p sleeve shade

Loops: 0 right, 1 left (mirror), 2 front, 3 back, 4 sitting (from behind).
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "tools"))
from agi import *                                    # noqa: E402

CMAP = {"c": BROWN, "C": DGREY, "s": LRED, "r": RED, "k": BLACK, "e": BROWN,
        "b": LGREY, "m": LGREY, "W": WHITE, "u": BLACK, "t": BROWN,
        "T": BROWN, "o": RED, "p": LGREY,
        "h": LGREY, "!": BLACK}

FRONT_TOP = [
    "...ccccc...",
    "..ccccccc..",
    ".ccccccccc.",
    ".CCCCCCCCC.",
    "..sssssss..",
    ".skkkskkks.",
    ".skekskeks.",
    ".skkkrkkks.",
    ".bsssrsssb.",
    ".bmmmmmmmb.",
    "..bbrrrbb..",
    "..bbbbbbb..",
    "...bbbbb...",
    "..WkkWkkW..",
    ".WuWWWWWuW.",
    "WWuWWWWWuWW",
    "WWuWWWWWuWW",
    "WWuWWWWWuWW",
    "WWuWWWWWuWW",
    "sWuWWWWWuWs",
    "s.tttTttt.s",
]

FRONT_LEGS = {
    "left": [
        "..tttTttt..",
        "..tttTttt..",
        "...ttTtt...",
        "...tt.tt...",
        "...tt.tt...",
        "...tt.ooo..",
        "...tt.ooo..",
        "..ooo......",
        "..ooo......",
        "..oooo.....",
    ],
    "stand": [
        "..tttTttt..",
        "..tttTttt..",
        "...ttTtt...",
        "...tt.tt...",
        "...tt.tt...",
        "...tt.tt...",
        "...tt.tt...",
        "..ooo.ooo..",
        "..ooo.ooo..",
        ".oooo.oooo.",
    ],
    "right": [
        "..tttTttt..",
        "..tttTttt..",
        "...ttTtt...",
        "...tt.tt...",
        "...tt.tt...",
        "..ooo.tt...",
        "..ooo.tt...",
        "......ooo..",
        "......ooo..",
        ".....oooo..",
    ],
}

FRONT_FRAMES = [FRONT_TOP + FRONT_LEGS[k] for k in ("left", "stand", "right", "stand")]

W, H = 15, 35
HIP_Y, FOOT_Y = 22, 32


class Grid:
    def __init__(self):
        self.a = [["."] * W for _ in range(H)]

    def px(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.a[y][x] = c

    def line(self, x0, y0, x1, y1, c, width=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n)
            y = round(y0 + (y1 - y0) * i / n)
            for dx in range(width):
                self.px(x + dx, y, c)

    def stamp(self, rows, top):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != ".":
                    self.px(i, top + j, ch)

    def rows(self):
        return ["".join(r) for r in self.a]


SIDE_HEAD = [               # facing right, top row = 2
    "....ccccc......",
    "...cccccccc....",
    "...ccccccccc...",
    "...CCCCCCCCCCC.",
    "...bsssskkkk...",
    "...bsrsskeks...",
    "...bbssssssss..",
    "....bbbbmmms...",
    "....bbbbbbrr...",
    ".....bbbbbbb...",
    "......bbbb.....",
]

SIDE_STEPS = [(4, 0, -3, 0), (3, 0, -2, 1), (1, 0, 0, 2), (-1, 0, 2, 1),
              (-3, 0, 4, 0), (-2, 1, 3, 0), (0, 2, 1, 0), (2, 1, -1, 0)]


def leg(g, hip, foot, lift):
    fx = hip + foot
    fy = FOOT_Y - lift
    g.line(hip, HIP_Y + 3, fx, fy - 1, "t", 2)
    for y in range(fy, min(H, fy + 3)):
        g.line(fx - 1, y, fx + 2, y, "o")
    if fy + 2 < H:
        g.px(fx + 3, fy + 2, "o")


def side_frame(k):
    g = Grid()
    ff, fl, bf, bl = SIDE_STEPS[k]
    hip = 7
    leg(g, hip, bf, bl)
    leg(g, hip, ff, fl)
    swing = -ff // 2
    g.px(8 - swing, 21, "s")                    # far hand
    for y in range(13, 23):                     # shirt and back
        for x in range(5, 10):
            g.px(x, y, "W")
    for y in range(22, 26):                     # trousers up to the waist
        for x in range(5, 10):
            g.px(x, y, "t")
    g.px(10, 13, "k")                           # bow tie
    g.line(9, 14, 9, 21, "u")                   # braces, front and back
    g.line(5, 14, 5, 21, "u")
    g.stamp(SIDE_HEAD, 2)
    hx = 7 - swing                              # near arm: rolled-up sleeve
    mid = 7 + (hx - 7) // 2
    g.line(7, 14, mid, 17, "p")
    g.line(8, 14, mid + 1, 17, "W")
    g.line(7 + (hx - 7) // 2, 18, hx, 20, "s", 2)
    g.px(hx, 21, "s")
    g.px(hx + 1, 21, "s")
    return g.rows()


BACK_HEAD = [
    ".....ccccc.....",
    "....ccccccc....",
    "...ccccccccc...",
    "...CCCCCCCCC...",
    "...sbbbbbbbs...",
    "....bbbbbbb....",
    ".....bbbbb.....",
    "......sss......",
]

BACK_STEPS = [(0, 0), (1, 0), (2, 0), (0, 0), (0, 1), (0, 2)]


def back_frame(k):
    g = Grid()
    ll, rl = BACK_STEPS[k]
    for x0, lift in ((5, ll), (8, rl)):
        foot = FOOT_Y - lift
        for y in range(HIP_Y + 3, foot):
            g.px(x0, y, "t")
            g.px(x0 + 1, y, "t")
        for y in range(foot, min(H, foot + 3)):
            for x in range(x0 - (1 if x0 == 5 else 0), x0 + (2 if x0 == 5 else 3)):
                g.px(x, y, "o")
    for y in range(10, 25):                     # shirt, then trousers
        for x in range(4, 11):
            g.px(x, y, "W" if y < 21 else "t")
    g.line(5, 10, 7, 16, "u")                   # braces: a Y on the back
    g.line(9, 10, 7, 16, "u")
    g.line(7, 16, 7, 20, "u")
    swing = 1 if ll else (-1 if rl else 0)
    for side, x in ((-1, 3), (1, 11)):
        dy = swing * side
        for y in range(11, 15):
            g.px(x, y, "W")
        for y in range(15, 19 + dy):
            g.px(x, y, "s")
        g.px(x, 19 + dy, "s")
    g.stamp(BACK_HEAD, 2)
    return g.rows()


SIT_BACK = [                # sitting at the desk, seen from behind (loop 4)
    ".....ccccc.....",
    "....ccccccc....",
    "...ccccccccc...",
    "...CCCCCCCCC...",
    "...sbbbbbbbs...",
    "....bbbbbbb....",
    ".....bbbbb.....",
    "......sss......",
    "...WWWWWWWWW...",
    "..WWuWWWWWuWW..",
    "..WWWuWWWuWWW..",
    "..WWWWuWuWWWW..",
    "..WWWWWuWWWWW..",
    "..WWWWWuWWWWW..",
    "...WWWWuWWWW...",
    "...ttttttttt...",
]

# Close-up (the zoomed-in window, about twice his walking size): sitting
# at his desk in profile, facing right, hands on the keyboard. The chair
# and the desk are part of the picture.
SIT_BIG = [
    "......cccccc......",
    "....cccccccccc....",
    "...ccccccccccccc..",
    "...cccccccccccccc.",
    "...CCCCCCCCCCCCCCC",
    "...bbsssssssss....",
    "...bbssrsskkkkk...",
    "...bbssrrsskeks...",
    "...bbbsssssssssss.",
    "....bbbbbbmmmmss..",
    "....bbbbbbbbbrr...",
    ".....bbbbbbbbbb...",
    "......bbbbbbbb....",
    ".......bbbbbb.....",
    "........Wsskk.....",
    ".......WWWWkkk....",
    "......WWWWWWuW....",
    ".....WWWWWWWuWW...",
    ".....WWWWWWWuWWp..",
    ".....WWWWWWWuWppps",
    ".....WWWWWWWuWW.ss",
    ".....WWWWWWWuWW...",
    ".....WWWWWWWuWW...",
    ".....WWWWWWWuWW...",
    ".....ttttttttTTt..",
    ".....tttttttttttt.",
    ".....tttttttttttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............ttt.",
    "..............oooo",
    ".............ooooo",
]


def sit_big_scared():
    """The close-up, startled: he spins round towards the door (facing
    left), both arms up, his cap jumping off his head (his short grey hair
    shows as a round dome underneath), eyes wide, mouth open."""
    W2, off = 20, 4                    # SIT_BIG row r (r >= 5) -> row r + off
    H2 = len(SIT_BIG) + off
    g = [["."] * W2 for _ in range(H2)]

    def px(x, y, c):
        if 0 <= x < W2 and 0 <= y < H2:
            g[y][x] = c

    def line(x0, y0, x1, y1, c):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            px(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)

    # the far arm, up behind his head
    line(6, 19, 2, 9, "p")
    line(7, 19, 3, 9, "W")
    for y in (6, 7, 8):
        px(2, y, "s")
        px(3, y, "s")
    # body and face, without the arm that was on the keyboard
    for r in range(5, len(SIT_BIG)):
        for x, ch in enumerate(SIT_BIG[r]):
            if ch == "." or (17 <= r <= 21 and x >= 14 and ch in "ps"):
                continue
            px(x, r + off, ch)
    for x in range(4, 16):              # the round dome of short grey hair
        px(x, 8, "h")
    for x in range(5, 14):
        px(x, 7, "h")
    for x in range(7, 12):
        px(x, 6, "h")
    for x, ch in enumerate("...bbssrrskWWkW...."):   # eyes wide open
        if ch != ".":
            px(x, 7 + off, ch)
    for x in range(14, 17):             # a shorter nose: just its tip shows
        px(x, 8 + off, "b" if x < 15 else ".")
    px(14, 8 + off, "s")
    px(13, 10 + off, "k")               # mouth open
    px(14, 10 + off, "k")
    px(13, 9 + off, "k")
    # the near arm, up in front of him, hand above his head
    line(13, 19, 17, 15, "W")          # out past his beard, then straight up
    line(14, 19, 18, 15, "W")
    line(13, 20, 17, 16, "p")
    line(17, 15, 17, 9, "W")
    line(18, 15, 18, 9, "W")
    line(19, 15, 19, 9, "p")
    for y in (6, 7, 8):
        px(17, y, "s")
        px(18, y, "s")
    # the cap, jumped off and tilted
    for x, y, ch in [(x, 0, "c") for x in range(8, 14)] + \
                    [(x, 1, "c") for x in range(6, 16)] + \
                    [(x, 2, "c") for x in range(5, 17)] + \
                    [(x, 3, "C") for x in range(4, 19)]:
        px(x, y, ch)
    return ["".join(r)[::-1] for r in g]


SIT_BIG_SCARED = sit_big_scared()

SIDE_FRAMES = [side_frame(k) for k in range(8)]
BACK_FRAMES = [back_frame(k) for k in range(6)]


def loops():
    side = [Cel(r, CMAP) for r in SIDE_FRAMES]
    return [side, [c.mirrored() for c in side],
            [Cel(r, CMAP) for r in FRONT_FRAMES],
            [Cel(r, CMAP) for r in BACK_FRAMES],
            [Cel(SIT_BACK, CMAP)]]


def draft(out_dir, preview_dir=None, num=1):
    ls = loops()
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(ls))
    if preview_dir:
        preview_cels([c for l in ls for c in l], f"{preview_dir}/rients.png", scale=5)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    draft(os.path.join(here, "..", "src"), os.path.join(here, "..", "preview"))
