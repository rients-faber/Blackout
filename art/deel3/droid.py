"""The droid BN-1, "Binny" (part 3), after the author's picture: a cream
box body with orange trim, a box head with a black screen face and cyan
eyes, a red light on an antenna, grey arms with claws, one wheel.

VIEW 73: Binny as Stanley finds him in the scrap: no wheel, no left arm
(loose wires), dim eyes, his right arm on the sand.
  0 slumped (1 cel), 1 writing in the sand / waving (2 cels)
VIEW 74: Binny repaired, rolling on his wheel.
  0 right, 1 left, 2 front, 3 back (2 cels each, the wheel turning)
VIEW 73 loop 2: Binny just repaired, happy face (eyes as arcs), waving.

Also the parts Stanley brings him (in VIEW 76, scrap_items.py uses
WHEEL/ARM/BATTERY from here).
"""

from agi import *

CMAP = {"c": WHITE, "C": LCYAN, "e": LCYAN, "E": DGREY, "o": BROWN, "O": LRED, "k": BLACK,
        "d": DGREY, "g": LGREY, "R": LRED, "w": YELLOW, "b": BLUE}


class G:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.a = [["."] * w for _ in range(h)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.a[y][x] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)

    def box(self, x0, y0, x1, y1, fill):
        self.rect(x0, y0, x1, y1, "k")
        self.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)

    def rows(self):
        return ["".join(r) for r in self.a]


def head(g, x0, y0, face="front", eyes="e"):
    """A box head 11 wide, 8 tall (front) or 9 wide (side)."""
    g.px(x0 + 5, y0, "R")
    g.px(x0 + 5, y0 + 1, "k")
    if face == "front":
        g.box(x0, y0 + 2, x0 + 10, y0 + 9, "c")
        g.rect(x0 - 1, y0 + 4, x0 - 1, y0 + 7, "o")
        g.rect(x0 + 11, y0 + 4, x0 + 11, y0 + 7, "o")
        g.rect(x0 + 2, y0 + 4, x0 + 8, y0 + 7, "k")
        if eyes == "happy":
            for ex in (x0 + 3, x0 + 6):
                g.px(ex, y0 + 6, "e")
                g.px(ex + 1, y0 + 5, "e")
                g.px(ex + 2, y0 + 6, "e")
        else:
            g.rect(x0 + 3, y0 + 5, x0 + 4, y0 + 6, eyes)
            g.rect(x0 + 6, y0 + 5, x0 + 7, y0 + 6, eyes)
        g.rect(x0 + 3, y0 + 3, x0 + 7, y0 + 3, "o")
    elif face == "back":
        g.box(x0, y0 + 2, x0 + 10, y0 + 9, "c")
        g.rect(x0 - 1, y0 + 4, x0 - 1, y0 + 7, "o")
        g.rect(x0 + 11, y0 + 4, x0 + 11, y0 + 7, "o")
        g.rect(x0 + 3, y0 + 3, x0 + 7, y0 + 4, "o")
        g.rect(x0 + 3, y0 + 7, x0 + 7, y0 + 7, "d")
    else:                       # side, facing right
        g.box(x0, y0 + 2, x0 + 9, y0 + 9, "c")
        g.rect(x0 + 2, y0 + 4, x0 + 3, y0 + 7, "o")
        g.rect(x0 + 6, y0 + 4, x0 + 9, y0 + 7, "k")
        g.rect(x0 + 7, y0 + 5, x0 + 8, y0 + 6, eyes if eyes != "happy" else "e")
        g.rect(x0 + 4, y0 + 3, x0 + 8, y0 + 3, "o")


def torso(g, x0, y0, back=False):
    g.box(x0, y0, x0 + 8, y0 + 8, "c")
    if back:
        for y in (y0 + 3, y0 + 5):
            g.rect(x0 + 2, y, x0 + 6, y, "k")
    else:
        g.rect(x0 + 2, y0 + 1, x0 + 6, y0 + 2, "o")
        g.rect(x0 + 3, y0 + 5, x0 + 5, y0 + 5, "k")
        g.rect(x0 + 3, y0 + 7, x0 + 5, y0 + 7, "k")


def arm(g, x, y0, side=1, raised=False):
    """An arm hanging from a shoulder at (x, y0): orange shoulder, grey
    segments, a cream elbow, a two-fingered claw."""
    g.rect(x, y0, x + 1, y0 + 1, "o")
    if raised:
        g.rect(x + side * 2, y0 - 2, x + side * 2 + 1, y0, "d")
        g.rect(x + side * 3, y0 - 4, x + side * 3 + 1, y0 - 3, "c")
        g.rect(x + side * 4, y0 - 7, x + side * 4 + 1, y0 - 5, "d")
        g.px(x + side * 4, y0 - 8, "d")
        g.px(x + side * 5 + (1 if side > 0 else 0), y0 - 8, "d")
        return
    g.rect(x, y0 + 2, x + 1, y0 + 4, "d")
    g.rect(x, y0 + 5, x + 1, y0 + 5, "c")
    g.rect(x, y0 + 6, x + 1, y0 + 8, "d")
    g.px(x - 1 if side < 0 else x, y0 + 9, "d")
    g.px(x + 1 if side < 0 else x + 2, y0 + 9, "d")
    g.px(x - 1 if side < 0 else x, y0 + 10, "k")
    g.px(x + 1 if side < 0 else x + 2, y0 + 10, "k")


def wheel(g, cx, cy, turn=0, side=False):
    """One fat black wheel with an orange hub; in side view a full circle."""
    rx = 3 if not side else 4
    for y in range(cy - 4, cy + 5):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / (rx + 0.4)) ** 2 + ((y - cy) / 4.4) ** 2 <= 1:
                g.px(x, y, "k")
    for y in range(cy - 3, cy + 4):
        for x in range(cx - rx + 1, cx + rx):
            if ((x - cx) / (rx - 0.6)) ** 2 + ((y - cy) / 3.4) ** 2 <= 1:
                g.px(x, y, "d")
    g.px(cx, cy, "o")
    if side:
        g.px(cx + (1 if turn else -1), cy + (1 if turn else -1), "o")
        g.px(cx + (-1 if turn else 1), cy + (-1 if turn else 1), "g")
    else:
        g.px(cx, cy - 2 + (2 if turn else 0), "g")


def front(turn=0, eyes="e", arms=2, wheels=True, raised=False):
    g = G(17, 31)
    head(g, 3, 0, "front", eyes)
    g.rect(7, 10, 9, 10, "d")
    torso(g, 4, 11)
    if arms >= 1:
        arm(g, 13, 12, 1, raised)
    if arms >= 2:
        arm(g, 2, 12, -1)
    else:
        g.px(3, 12, "R")
        g.px(2, 13, "w")
        g.px(3, 14, "R")
    g.rect(7, 20, 9, 21, "d")
    if wheels:
        wheel(g, 8, 25, turn)
    return g.rows()


def back(turn=0):
    g = G(17, 31)
    head(g, 3, 0, "back")
    g.rect(7, 10, 9, 10, "d")
    torso(g, 4, 11, back=True)
    arm(g, 13, 12, 1)
    arm(g, 2, 12, -1)
    g.rect(7, 20, 9, 21, "d")
    wheel(g, 8, 25, turn)
    return g.rows()


def side(turn=0):
    g = G(15, 31)
    head(g, 3, 0, "side")
    g.rect(6, 10, 8, 10, "d")
    torso(g, 3, 11)
    g.rect(5, 12, 9, 13, "c")
    arm(g, 6, 12, 1)
    g.rect(6, 20, 8, 21, "d")
    wheel(g, 7, 25, turn, side=True)
    return g.rows()


def broken(raised=False):
    """Sitting in the sand: no wheel, no left arm, dim eyes, head tilted."""
    rows = front(eyes="E", arms=1, wheels=False, raised=raised)[:22]
    # tilt the head one pixel to the left
    tilted = []
    for y, r in enumerate(rows):
        tilted.append(r[1:] + "." if y < 10 else r)
    return tilted


def trim_bottom(rows):
    while rows and set(rows[-1]) == {"."}:
        rows = rows[:-1]
    return rows


def view73():
    return [[Cel(trim_bottom(broken()), CMAP)],
            [Cel(trim_bottom(broken()), CMAP), Cel(trim_bottom(broken(raised=True)), CMAP)]]


def view74():
    s = [Cel(trim_bottom(side(t)), CMAP) for t in (0, 1)]
    return [s, [c.mirrored() for c in s],
            [Cel(trim_bottom(front(t)), CMAP) for t in (0, 1)],
            [Cel(trim_bottom(back(t)), CMAP) for t in (0, 1)]]


def happy():
    """Binny just repaired, waving (VIEW 73 loop 2): kept out of view 74,
    whose four loops the interpreter picks by direction while he follows."""
    return [Cel(trim_bottom(front(0, "happy")), CMAP),
            Cel(trim_bottom(front(0, "happy", raised=True)), CMAP)]


def build(out_dir, preview_dir=None):
    a, b = view73() + [happy()], view74()
    open(f"{out_dir}/view/73.agiview", "wb").write(build_view(a))
    open(f"{out_dir}/view/74.agiview", "wb").write(build_view(b))
    if preview_dir:
        preview_cels([c for l in a + b for c in l], f"{preview_dir}/views_droid.png", scale=6)
