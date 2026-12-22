"""Round 38 polish of CROAKHOLLOW's ground (pics 134-137).

Called from croak.py behind ON (off until the author approves). The slate
walk of the village was a wall of slabs, the mud a field of specks and
dashes. Now: one colour, a lit lip at the back edge, and a few clean
things on it: puddles that mirror the green sky, a stone or two, moss.
Only the visual layer changes; priority and control stay croak.py's.
"""
from agi import *                                   # noqa: F401,F403

ON = True


def dith(x, y, f):
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


def puddle(v, cx, cy, rx, ry, base=DGREY):
    """Still water on dark ground, mirroring the green sky: a dark far
    bank, the green sheet, a paler streak and one bright glint."""
    rows = {}
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / float(ry + 0.5)
        w = int(round(rx * (1.0 - t * t) ** 0.5))
        xs = [x for x in range(cx - w, cx + w + 1)
              if 0 <= x < 160 and 0 <= y < 168 and v.a[y, x] == base]
        rows[y] = xs
        for x in xs:
            v.a[y, x] = GREEN
    for y, xs in rows.items():                                       # the far bank's shadow
        for x in xs:
            if y == cy - ry or v.a[y - 1, x] == base:
                v.a[y, x] = BLACK
    for x in range(cx - rx // 2, cx + rx // 3):
        if v.a[cy, x] == GREEN:
            v.a[cy, x] = LGREEN
    if v.a[cy, cx + rx // 3 + 2] == GREEN:
        v.a[cy, cx + rx // 3 + 2] = YELLOW


def stone(v, cx, base, rx=3):
    """A small flat stone: lit top, black foot."""
    v.hline(cx - rx, cx + rx, base, BLACK)
    v.hline(cx - rx + 1, cx + rx - 1, base - 1, LGREY)
    v.hline(cx - rx + 1, cx + rx - 2, base - 2, LGREY)
    v.px(cx - rx + 1, base - 2, WHITE)
    v.px(cx + rx - 1, base - 1, BLACK)


def moss(v, x, y, n=3):
    """A tuft of glowing moss."""
    for k in range(n):
        v.px(x + k * 2, y, GREEN)
        v.px(x + k * 2, y - 1, LGREEN if k % 2 == 0 else GREEN)


def lip(v, y1, x1, x2, edge=LGREY):
    """The back edge of the ground: a black line, a lit lip, a short
    shadow fading into the ground."""
    v.hline(x1, x2, y1, BLACK)
    v.hline(x1, x2, y1 + 1, edge)
    for x in range(x1, x2 + 1):
        v.a[y1 + 2, x] = BLACK
        if dith(x, y1 + 3, 0.5):
            v.a[y1 + 3, x] = BLACK


def slate(v, y1, y2, x1=0, x2=159):
    """The village walk (134): one sheet of dark slate, wet, with three
    puddles, a crack and moss creeping in from the edges."""
    v.rect(x1, y1, x2, y2, DGREY)
    lip(v, y1, x1, x2)
    if x2 - x1 < 100:                                # the jetty of 35/133: just a puddle
        puddle(v, (x1 + x2) // 2 + 5, y1 + 22, 10, 2)
        moss(v, x1 + 3, y1 + 12)
        moss(v, x2 - 9, y2 - 4, 2)
        return
    for cx, cy, rx, ry in ((20, 146, 11, 3), (104, 136, 14, 3), (140, 158, 9, 2)):
        puddle(v, cx, cy, rx, ry)
    pts = ((62, 167), (66, 160), (64, 154), (70, 148), (69, 143))    # one long crack
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        v.line(xa, ya, xb, yb, BLACK)
    for x, y in ((3, 132), (150, 128), (76, 164), (118, 166), (36, 122)):
        moss(v, x, y)
    stone(v, 128, 146, 2)


# explicit spots per ground, clear of the boot prints (135), the bog and
# the lily/pole spots (136)
MUD_135 = {"puddles": ((26, 150, 12, 3), (96, 156, 14, 3), (40, 128, 8, 2)),
           "stones": ((14, 138, 3), (132, 158, 2), (70, 146, 2)),
           "moss": ((4, 160), (58, 164), (120, 122), (22, 120))}
MUD_136 = {"puddles": ((36, 132, 10, 2), (30, 158, 12, 3)),
           "stones": ((58, 128, 3), (104, 136, 2), (50, 150, 2)),
           "moss": ((90, 124), (10, 146), (62, 164))}


def mud(v, y1, y2, x1=0, x2=159):
    """The mud bank (135, 136): one colour, moss along the back edge, a
    few puddles and stones."""
    v.rect(x1, y1, x2, y2, DGREY)
    lip(v, y1, x1, x2, edge=GREEN)
    spec = MUD_135 if x2 == 159 else MUD_136
    for cx, cy, rx, ry in spec["puddles"]:
        puddle(v, cx, cy, rx, ry)
    for cx, base, rx in spec["stones"]:
        stone(v, cx, base, rx)
    for x, y in spec["moss"]:
        moss(v, x, y)


def water(v, pts, rnd):
    """Open water beside the mud (136): calm teal, a pale line of light at
    the far edge, a few short glints; a dark line along the bank."""
    v.poly(pts, CYAN)
    ys = [y for _, y in pts]
    top = min(ys)
    for y in range(top, top + 5):
        for x in range(160):
            if v.a[y, x] == CYAN and (y == top or dith(x, y, 0.4 - (y - top) * 0.09)):
                v.a[y, x] = LCYAN
    for _ in range(9):
        x, y = rnd.randrange(112, 152), rnd.randrange(top + 8, 166)
        for xx in range(x, x + rnd.randrange(3, 7)):
            if xx < 160 and v.a[y, xx] == CYAN and v.a[y, max(0, xx - 3)] == CYAN:
                v.a[y, xx] = LCYAN
    for y in range(top, 168):                                        # the bank's shadow
        xs = [x for x in range(160) if v.a[y, x] in (CYAN, LCYAN)]
        if xs:
            v.a[y, xs[0]] = BLUE
            if len(xs) > 1:
                v.a[y, xs[1]] = BLUE


def island(v, cx, cy, rx, ry):
    """Skeevo's mud island (137): one colour, a mossy rim on the far side,
    a pale ripple round the near shore, a puddle and stones."""
    v.ellipse(cx, cy + 2, rx + 2, ry + 1, LCYAN)                     # ripples at the shore
    v.ellipse(cx, cy + 1, rx + 1, ry + 1, CYAN)
    v.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
    v.ellipse(cx, cy, rx, ry, DGREY)
    v.ellipse(cx, cy - 1, rx - 1, ry - 1, GREEN)                     # moss on the far rim
    v.ellipse(cx, cy + 1, rx - 2, ry - 1, DGREY)
    for px_, py_, prx, pry in ((36, 152, 10, 2), (84, 156, 12, 3)):
        puddle(v, px_, py_, prx, pry)
    for sx, sb, sr in ((122, 154, 3), (52, 140, 2), (70, 150, 2), (20, 144, 2)):
        stone(v, sx, sb, sr)
    for x, y in ((98, 142), (44, 160), (136, 146)):
        moss(v, x, y)
