"""VIEW 66: the muggers in the dead-end alleys, one for each alley. Each
loop: something in the dark, it steps out, gets ready, and does Stanley in.
Stanley stands about 16-27 pixels right of the cel's left edge; the last cels
show what's left of him. Loops 0-2 face right (for an alley on the left of
the street), loops 3-5 are the same facing left.

  0 Grub: a squat alien with a big blaster. ZAP: a little pile of ash.
  1 Knuckles: a huge robot with one enormous fist. WHAM: a Stanley pancake.
    (drawn 1.6 times bigger, so Stanley stands 26-43 pixels in)
  2 the Trench Coat: opens his coat; inside he is all mouth. GULP.
"""

from agi import *

MAP = {"k": BLACK, "g": GREEN, "G": LGREEN, "d": DGREY, "l": LGREY, "w": WHITE,
       "y": YELLOW, "r": LRED, "R": RED, "c": LCYAN, "C": CYAN, "b": BROWN,
       "B": BLUE, "m": MAGENTA, "M": LMAGENTA, "o": BROWN}

W_, H_ = 32, 40


class Grid:
    def __init__(self):
        self.g = [["."] * W_ for _ in range(H_)]

    def put(self, x, y, ch):
        if 0 <= x < W_ and 0 <= y < H_:
            self.g[y][x] = ch

    def rect(self, x0, y0, x1, y1, ch):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, ch)

    def ellipse(self, cx, cy, rx, ry, ch, edge=None):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                d = ((x - cx) / max(rx, 0.5)) ** 2 + ((y - cy) / max(ry, 0.5)) ** 2
                if d <= 1:
                    self.put(x, y, edge if edge and d > 0.6 else ch)

    def rows(self, rows, x, y):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != ".":
                    self.put(x + i, y + j, ch)

    def cel(self):
        return Cel(["".join(r) for r in self.g], MAP)


def eyes(x, y, ch="y"):
    g = Grid()
    g.put(x, y, ch)
    g.put(x + 2, y, ch)
    return g.cel()


# --- Grub ------------------------------------------------------------------

def grub(stage):
    g = Grid()
    x = 2 if stage < 1 else 4
    body = [
        "..kkkkk..",
        ".kgGGggk.",
        "kgykgykgk",
        "kgggggggk",
        "kggkkkggk",
        ".kgwkwgk.",
        "kkggggggkk",
        "kggggggggk",
        "kgggggggGk",
        "kgggggggGk",
        ".kgggggGk.",
        ".kgk..kgk.",
        "kkgk..kgkk",
    ]
    g.rows(body, x, H_ - len(body))
    if stage >= 2:
        # the blaster, aimed at Stanley
        g.rect(x + 9, H_ - 8, x + 14, H_ - 7, "d")
        g.rect(x + 13, H_ - 9, x + 15, H_ - 6, "k")
        g.put(x + 15, H_ - 8, "r")
    if stage == 3:
        for i in range(x + 16, 30):
            g.put(i, H_ - 8, "c" if i % 2 else "w")
            g.put(i, H_ - 9, "C" if i % 3 == 0 else ".")
        g.rect(19, H_ - 30, 26, H_ - 1, ".")
        for yy in range(H_ - 30, H_ - 1, 3):
            g.put(20 + yy % 5, yy, "c")
    if stage == 4:
        g.rows([".d..", "dddd", "dkdd", "dddd"], 20, H_ - 4)
        g.put(22, H_ - 6, "l")
        g.put(21, H_ - 8, "l")
    return g.cel()


def grub_loop():
    return [eyes(4, H_ - 11), grub(0), grub(2), grub(3), grub(4)]


# --- Knuckles --------------------------------------------------------------

def knuckles(stage):
    g = Grid()
    x = 0
    body = [
        "...kkkkkk...",
        "..kddddddk..",
        "..kdrkkrdk..",
        "..kddddddk..",
        "..kdkkkkdk..",
        "...kddddk...",
        ".kkllllllkk.",
        "kllddddddllk",
        "kldkkkkkkdlk",
        "kldkRRRRkdlk",
        "kldkkkkkkdlk",
        "kllddddddllk",
        ".kllllllllk.",
        "..kdddddk...",
        "..kdk.kdk...",
        "..kdk.kdk...",
        "..kdk.kdk...",
        ".kkdk.kdkk..",
        ".kkkk.kkkk..",
    ]
    g.rows(body, x, H_ - len(body))
    if stage == 1:
        # the arm, down
        g.rect(x + 12, H_ - 12, x + 13, H_ - 5, "d")
        g.ellipse(x + 13, H_ - 4, 2, 2, "l", "k")
    if stage == 2:
        # the arm up high, an enormous fist
        g.rect(x + 12, H_ - 26, x + 13, H_ - 13, "d")
        g.ellipse(x + 20, H_ - 31, 6, 5, "l", "k")
        g.rect(x + 16, H_ - 33, x + 24, H_ - 33, "k")
    if stage == 3:
        # WHAM
        g.rect(x + 12, H_ - 14, x + 18, H_ - 12, "d")
        g.ellipse(x + 22, H_ - 5, 6, 5, "l", "k")
        for i, (dx, dy) in enumerate(((-8, -10), (8, -9), (-10, -2), (10, -3))):
            g.put(x + 22 + dx, H_ - 5 + dy, "y")
    if stage == 4:
        g.rect(x + 12, H_ - 12, x + 13, H_ - 5, "d")
        g.ellipse(x + 13, H_ - 4, 2, 2, "l", "k")
        g.rows(["kGGGGGGGGGk", "kgggbgggggggk"], 16, H_ - 2)
    return g.cel()


def knuckles_loop():
    return [eyes(4, H_ - 17, "r"), knuckles(1), knuckles(2), knuckles(3), knuckles(4)]


# --- the Trench Coat -------------------------------------------------------

def coat(stage):
    g = Grid()
    x = 3
    hat = ["..kkkkkk..", ".kbbbbbbk.", "kkkkkkkkkkk", "..kkkkkk...", "..kdykdk..."]
    g.rows(hat, x, H_ - 34)
    if stage < 2:
        body = ["..kbbbbk..", ".kbbbbbbk.", "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk",
                "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk",
                "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk", "kbbbbkbbbk",
                "kbbbbkbbbk", ".kbbbkbbk.", "..kk..kk..", "..kk..kk..", ".kkk.kkk..",
                ".........."]
        g.rows(body, x, H_ - 29)
        if stage == 1:
            g.put(x + 3, H_ - 29, "w")
    else:
        # the coat flung open: inside it is all mouth
        open_w = 9 if stage == 2 else 13
        g.rows(["kbbk"] * 18, x - 2, H_ - 29)
        g.rows(["kbbk"] * 18, x + open_w + 2, H_ - 29)
        g.rect(x + 2, H_ - 29, x + open_w + 1, H_ - 12, "R")
        for i in range(x + 2, x + open_w + 2, 2):
            g.put(i, H_ - 29, "w")
            g.put(i, H_ - 12, "w")
        if stage == 2:
            g.ellipse(x + 6, H_ - 20, 2, 3, "m")       # a tongue
        if stage == 3:
            g.rect(x + 2, H_ - 23, x + open_w + 1, H_ - 18, "k")
        g.rows(["..kk..kk..", "..kk..kk..", ".kkk.kkk.."], x, H_ - 4)
    return g.cel()


def coat_loop():
    return [eyes(6, H_ - 30, "y"), coat(1), coat(2), coat(3), coat(1)]


def scaled(cel, f):
    """Nearest-neighbour enlargement of a cel."""
    w, h = round(cel.w * f), round(cel.h * f)
    c = Cel.__new__(Cel)
    c.w, c.h = w, h
    c.pix = [[cel.pix[min(cel.h - 1, int(y / f))][min(cel.w - 1, int(x / f))]
              for x in range(w)] for y in range(h)]
    return c


def view66():
    # Knuckles is big: half as big again as the others (Stanley stands 26-43
    # pixels right of his cel's left edge instead)
    loops = [grub_loop(), [scaled(c, 1.6) for c in knuckles_loop()], coat_loop()]
    loops = [pad_cels(l, right=False) for l in loops]
    return loops + [[c.mirrored() for c in l] for l in loops]


def build(out_dir, preview_dir=None):
    loops = view66()
    open(f"{out_dir}/view/66.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for l in loops[:3] for c in l], f"{preview_dir}/views_muggers.png",
                     scale=4)
