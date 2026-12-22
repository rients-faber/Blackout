"""Round 38 polish of HAGGLESTONE's floors: the customs dock (140), the
market (141) and the auction hall (142).

Called from haggle2.py behind ON (off until the author approves). The
author on the decks: a floor in one colour, no stripes. So the plate grids
go; each floor is one colour with a shadow strip under the wall and the
bright things above it mirrored in the polish as short reflections that
fade towards us. Only the visual layer changes: priority and control stay
those of haggle2.
"""
from agi import *                                   # noqa: F401,F403

ON = True


def dith(x, y, f):
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


def floor(v, y1, col, shade, glow=None, y2=167, shadow=2):
    """One colour from y1 down; a line of light at the wall's foot and a
    shadow strip under it."""
    v.rect(0, y1, 159, y2, col)
    v.hline(0, 159, y1, BLACK)
    if glow is not None:
        v.hline(0, 159, y1 + 1, glow)
    top = y1 + (2 if glow is not None else 1)
    for y in range(top, top + shadow + 2):
        d = y - top
        for x in range(160):
            if d < shadow or dith(x, y, 0.5 if d == shadow else 0.25):
                v.a[y, x] = shade
    return top + shadow + 2


def streak(v, cx, ytop, n, c, base, half=1):
    """A light mirrored in the polished floor: a long vertical streak that
    widens a little towards us; solid, then fading out."""
    for k in range(n):
        y = ytop + k
        if y > 167:
            break
        t = k / float(n)
        fade = (1.0 - t) ** 0.7
        h = half + k // 10
        for x in range(cx - h, cx + h + 1):
            edge = abs(x - cx) / float(h + 1)
            f = fade * (1.0 if edge < 0.5 else 0.5)
            if 0 <= x < 160 and v.a[y, x] == base and dith(x, y, f):
                v.a[y, x] = c


def dock_floor(v):
    y = floor(v, 112, LGREY, DGREY, LCYAN)
    streak(v, 118, y, 30, CYAN, LGREY, 5)        # the customs booth
    streak(v, 118, y, 22, LCYAN, CYAN, 3)
    streak(v, 152, y, 26, LMAGENTA, LGREY, 1)    # the arch to the market
    streak(v, 146, y, 12, BLUE, LGREY, 2)        # the crate of forms


def market_floor(v):
    y = floor(v, 118, DGREY, BLACK, LMAGENTA)
    streak(v, 28, y, 40, BROWN, DGREY, 7)        # FUEL
    streak(v, 28, y, 32, YELLOW, BROWN, 3)
    streak(v, 15, y, 26, RED, DGREY, 2)          # its red door
    streak(v, 77, y, 40, MAGENTA, DGREY, 6)      # BITS
    streak(v, 77, y, 32, LMAGENTA, MAGENTA, 2)
    for cx in (108, 150):                        # the auction house
        streak(v, cx, y, 30, RED, DGREY, 2)


def hall_floor(v):
    floor(v, y1=112, col=MAGENTA, shade=RED, glow=LMAGENTA, shadow=2)
    # the stage's three lit pedestals glow in the floor
    for cx in (62, 84, 106):
        for k in range(6):
            y = 117 + k
            f = 0.6 * (1.0 - k / 6.0)
            for x in range(cx - 6 - k // 2, cx + 7 + k // 2):
                if v.a[y, x] == MAGENTA and dith(x, y, f):
                    v.a[y, x] = LMAGENTA


# ------------------------------------------------------------------ 143
DARK = True                  # the hall in the dark

EYES = {"grey": WHITE, "slug": YELLOW, "robot": LRED, "longneck": LGREEN,
        "jelly": LCYAN, "lizard": YELLOW, "furball": WHITE, "octo": LMAGENTA,
        "shroom": LGREEN, "bird": YELLOW, "twohead": WHITE, "monk": LRED}


def _heads(rows):
    """Where a sprite's eyes go: the middle of every run of pixels four or
    more wide, three rows down from its top (two runs = two heads)."""
    j = min(3, len(rows) - 1)
    out, i, r = [], 0, rows[j]
    while i < len(r):
        if r[i] != ".":
            k = i
            while k < len(r) and r[k] != ".":
                k += 1
            if k - i >= 4:
                out.append(((i + k - 1) // 2, j))
            i = k
        else:
            i += 1
    return out


def dark_hall(lit, crowd_spots):
    """Pic 143: the hall of 142 with the lights out. Starlight still falls
    through the glass globe: the lattice overhead, a pale pool on the
    floor, the audience as black shapes with glowing eyes, every one
    turned round. The big screen is dead, except NO REFUNDS."""
    import folk3_sprites as S
    import haggle as H
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    L = lit.vis.a
    # overhead: the stars through the panes, the lattice dimmed
    for y in range(0, 34):
        for x in range(160):
            c = int(L[y, x])
            if c == LGREY and not (L[max(0, y - 1), x] != LGREY and L[min(33, y + 1), x] != LGREY
                                   and L[y, max(0, x - 1)] != LGREY and L[y, min(159, x + 1)] != LGREY):
                c = DGREY                                           # a strut, not a star
            v.a[y, x] = c
    # the dead screen, its frame catching the starlight; NO REFUNDS stays on
    v.rect(24, 24, 136, 40, BLACK)
    v.frame(24, 24, 136, 40, BLUE)
    H.text(v, 54, 33, "NO REFUNDS", GREEN)
    v.px(133, 27, RED)                                              # standby
    # the eyes on the balconies stay; their rails are a blue line
    for x1, x2 in ((0, 22), (138, 159)):
        for y0 in (36, 60):
            for y in range(y0, y0 + 10):
                for x in range(x1, x2 + 1):
                    if L[y, x] in (YELLOW, LGREEN, WHITE, LRED):
                        v.a[y, x] = L[y, x]
            v.hline(x1, x2, y0 + 10, BLUE)
    # the stage in outline
    v.hline(21, 149, 101, BLUE)
    v.frame(30, 80, 48, 100, BLUE)                                  # the podium
    for cx in (62, 84):
        v.frame(cx - 7, 76, cx + 7, 98, BLUE)                       # lots 5 and 6
    for cx in (62, 84, 106):
        v.hline(cx - 8, cx + 8, 100, BLUE)
    for ex, ey, c in ((60, 86, LCYAN), (82, 90, YELLOW)):           # the lots look back
        v.px(ex, ey, c)
        v.px(ex + 3, ey, c)
    # lot 7's cage: two pairs of eyes where there should be one
    for ex, ey in ((98, 92), (104, 96)):
        v.px(ex, ey, WHITE)
        v.px(ex + 2, ey, WHITE)
    # the auctioneer's lamps
    v.px(36, 66, LRED)
    v.px(40, 66, LRED)
    # starlight on the polished floor: a pale pool under the globe's crown
    for y in range(113, 168):
        for x in range(160):
            dx, dy = (x - 80) / 74.0, (y - 142) / 27.0
            d = dx * dx + dy * dy
            if d < 0.72 or (d < 1.0 and dith(x, y, (1.0 - d) / 0.28 * 0.9)):
                v.a[y, x] = BLUE
    v.hline(0, 159, 112, BLUE)
    # the furniture and the audience: black shapes, eyes turned our way
    v.rect(18, 129, 30, 150, BLACK)                                 # the catalogue stand
    v.hline(20, 28, 126, BLUE)
    v.rect(2, 108, 11, 122, BLACK)                                  # the light panel
    v.frame(2, 108, 11, 122, BLUE)
    v.px(6, 118, LRED)
    for cx, base, name in sorted(crowd_spots, key=lambda t: t[1]):
        rows = S.CROWD[name]
        w = max(len(r) for r in rows)
        x0, y0 = cx - w // 2, base - len(rows) + 1
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != ".":
                    top = j == 0 or i >= len(rows[j - 1]) or rows[j - 1][i] == "."
                    v.px(x0 + i, y0 + j, BLUE if top and y0 + j < 114 else BLACK)
        for hx, hy in _heads(rows):
            c = EYES.get(name, WHITE)
            v.px(x0 + hx - 1, y0 + hy, c)
            v.px(x0 + hx + 1, y0 + hy, c)
    return p
