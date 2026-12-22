"""Blackout, chapter 3: figures drawn by hand, one character a pixel (no
build(): art/ch3.py makes the views).

MAN_GLASS  the old man of number 14 as a pale shape behind the dark window
MAN        the same man at the open window, from the chest up: white hair,
           a cardigan, a hand on the sill (MAN_TALK: his mouth)
WALKER     the film's little figure: a man with a pack on his back and a
           dog on his chest, walking right, all in silhouette (4 cels)
"""
from agi import *          # noqa: F401,F403

CMAP = {"k": BLACK, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED, "m": MAGENTA,
        "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE, "G": LGREEN, "C": LCYAN,
        "R": LRED, "M": LMAGENTA, "y": YELLOW, "w": WHITE}


def cel(rows, swap=None):
    rows = list(rows)
    for j, r in (swap or {}).items():
        rows[j] = r
    w = max(len(r) for r in rows)
    assert all(len(r) == w for r in rows), [(j, len(r)) for j, r in enumerate(rows) if len(r) != w]
    return Cel(rows, CMAP)


def put(v, rows, x0, y0):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in CMAP:
                v.px(x0 + i, y0 + j, CMAP[ch])


# 11 wide: he fits the lower half of the window (15 wide, 12 high open)
MAN_GLASS = [
    "...........",
    "....ddd....",
    "...ddddd...",
    "...dkdkd...",
    "...ddddd...",
    "....ddd....",
    "..ddddddd..",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
]

MAN = [
    "...wwwww...",   # 0 thin white hair
    "..wRRRRRw..",
    "..wRRRRRl..",
    "..RkRRkRR..",   # 3 eyes
    "..RRRRRRR..",
    "...RRnRR...",   # 5 the nose
    "...RkkkR...",   # 6 the mouth
    "....RRR....",
    "..bbwRwbb..",   # 8 collar
    ".bbbbwbbbb.",
    ".bbbbybbbb.",   # a cardigan, buttoned wrong
    "RRbbbybbbb.",   # 11 a hand on the sill
]
MAN_TALK = {6: "...RkRkR...", 7: "....RkR...."}

# The walker: 9 wide, 19 high. A pack behind, a bundle (the dog) in front.
_W = [
    "...kkk...",
    "..kkkkk..",
    "..kkkkk..",
    "...kkk...",
    "..kkkkkk.",
    ".kkkkkkkk",   # the dog's head shows over the sling
    "kkkkkkkkk",
    "kkkkkkkk.",
    "kkkkkkkk.",
    "kkkkkkk..",
    ".kkkkkk..",
    "..kkkk...",
    "..kkkk...",
]
_LEGS = [
    ["..kkkk...",
     "..kk.kk..",
     ".kk..kk..",
     ".kk...kk.",
     "kk....kk.",
     "kkk...kkk"],
    ["..kkkk...",
     "..kkkk...",
     "..kkkk...",
     "...kkk...",
     "...kkk...",
     "...kkkk.."],
    ["..kkkk...",
     "..kkkkk..",
     "..kk.kk..",
     ".kk..kk..",
     ".kk...kk.",
     ".kkk..kkk"],
    ["..kkkk...",
     "..kkkk...",
     "...kkk...",
     "...kkk...",
     "...kk....",
     "...kkk..."],
]
WALKER = [_W + l for l in _LEGS]
