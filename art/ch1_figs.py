"""Blackout, chapter 1: the people of day 2, drawn by hand, one character a
pixel (no build(): art/ch1.py makes the views and pastes them).

side(...)    a person from the side, facing right (13 x 33), legs "a"
             (stride), "b" (together) or "c" (the other stride)
front(...)   a person from the front (11 x 33)
ELI          Eli on his living room floor, on his side, his back to us
BLANKET      the couch blanket laid over him
FOLDED       the blanket folded on the couch's arm
CART         a shopping cart from the side, the handle on the left
"""
from agi import *          # noqa: F401,F403

CMAP = {"k": BLACK, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED, "m": MAGENTA,
        "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE, "G": LGREEN, "C": LCYAN,
        "R": LRED, "M": LMAGENTA, "y": YELLOW, "w": WHITE}


def norm(rows):
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


def cel(rows, swap=None):
    rows = list(rows)
    for j, r in (swap or {}).items():
        rows[j] = r
    return Cel(norm(rows), CMAP)


def put(v, rows, x0, y0):
    """Paint rows into a layer, (x0, y0) = top-left."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in CMAP:
                v.px(x0 + i, y0 + j, CMAP[ch])


def colour(rows, **c):
    """Fill a template: H hair, F skin, T top, t the top's shade, L legs,
    S shoes."""
    c.setdefault("F", "R")
    out = []
    for r in rows:
        out.append("".join(c.get(ch, ch) for ch in r))
    return out


# ------------------------------------------------------------ from the side
SIDE_TOP = [
    "....kkkkk....",   # 0
    "...kHHHHHk...",
    "..kHHHHHHHk..",
    "..kHHHFFFFk..",
    "..kHHFFkFFk..",   # 4 the eye
    "..kHFFFFFFFk.",
    "...kFFFFFk...",
    "....kFFFk....",
    "...kkTTTkk...",   # 8
    "..kTTTTTTTk..",
    "..kTTTTTTTk..",
    "..kTTtTTTTk..",
    "..kTTtTTTTk..",
    "..kTTtTTTTk..",
    "..kTTtTTTTk..",
    "..kTTtTTTTk..",
    "..kTTFTTTTk..",   # 16 the hand
    "..kkkkkkkkk..",
    "...kLLLLLk...",
    "...kLLLLLk...",
    "...kLLkLLk...",   # 20
]
LEGS = {
    "a": [
        "...kLLkLLk...",
        "..kLLk.kLLk..",
        "..kLLk.kLLk..",
        "..kLLk..kLLk.",
        ".kLLk...kLLk.",
        ".kLLk...kLLk.",
        ".kLLk...kLLk.",
        ".kLLk...kLLk.",
        ".kLLk...kLLk.",
        ".kSSkk..kSSkk",
        ".kSSSk..kSSSk",
        ".kkkkk..kkkkk",
    ],
    "b": [
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kLLLk....",
        "....kSSSkk...",
        "....kSSSSk...",
        "....kkkkkk...",
    ],
    "c": [
        "...kLLkLLk...",
        "...kLLkLLk...",
        "...kLLkkLLk..",
        "..kLLk.kLLk..",
        "..kLLk.kLLk..",
        "..kLLk.kLLk..",
        "..kLLk..kLLk.",
        "..kLLk..kLLk.",
        "..kLLk..kLLk.",
        "..kSSkk.kSSkk",
        "..kSSSk.kSSSk",
        "..kkkkk.kkkkk",
    ],
}


def side(legs="b", arm=None, **c):
    """A person from the side, facing right. arm="out": the arm reaches
    forward (pushing, pulling)."""
    rows = list(SIDE_TOP)
    if arm == "out":
        rows[11] = "..kTTTTTTTkkk"
        rows[12] = "..kTTtttttTFk"
        rows[13] = "..kTTTTTTTkkk"
        rows[14] = "..kTTTTTTTk.."
        rows[15] = "..kTTTTTTTk.."
        rows[16] = "..kTTTTTTTk.."
    return colour(rows + LEGS[legs], **c)


# ----------------------------------------------------------- from the front
FRONT = [
    "...kkkkk...",   # 0
    "..kHHHHHk..",
    ".kHHHHHHHk.",
    ".kHFFFFFHk.",
    ".kFkFFFkFk.",   # 4 eyes
    ".kFFFFFFFk.",
    "..kFFrFFk..",   # 6 mouth
    "...kFFFk...",
    "..kkkFkkk..",   # 8
    ".kTTTTTTTk.",
    "kTTTTTTTTTk",
    "kTTTTTTTTTk",
    "kTkTTTTTkTk",   # 12
    "kTkTTTTTkTk",
    "kTkTTTTTkTk",
    "kTkTTTTTkTk",
    "kTkTTTTTkTk",
    "kFkkkkkkkFk",   # 17 hands, belt
    ".kkLLLLLkk.",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    "..kLLkLLk..",
    ".kSSSkSSSk.",
    ".kkkkkkkkk.",
]


def front(swap=None, **c):
    rows = list(FRONT)
    for j, r in (swap or {}).items():
        rows[j] = r
    return colour(rows, **c)


# the tired cop: a cap, a dark blue uniform, a badge
COP = dict(H="n", T="b", t="b", L="b", S="k")
COP_SWAP = {
    0: "..kkkkkkk..",
    1: ".kbbbybbbk.",
    2: "kkkkkkkkkkk",
    3: ".kHFFFFFHk.",
    10: "kTTTTTTyTTk",
    11: "kTTTTTTTTTk",
    17: "kFkkkykkkFk",
}
COP_BLINK = {4: ".kFFFFFFFk."}
COP_TALK = {6: "..kFkkkFk.."}
COP_DOWN = {3: ".kHHHHHHHk.", 4: ".kHFFFFFHk.", 5: ".kFkFFFkFk.", 6: "..kFFFFFk.."}

# the man who keeps calling a name: his hands at his mouth
CALLER = dict(H="d", T="g", t="g", L="n", S="k")
CALL_UP = {
    5: "kTkFFFFFkTk",
    6: "kTFkFkFkFTk",
    7: "kTkkFFFkkTk",
    8: "kTTkkFkkTTk",
    9: ".kTTTTTTTk.",
    10: ".kTTTTTTTk.",
    11: ".kTTTTTTTk.",
    12: ".kTTTTTTTk.",
    13: ".kTTTTTTTk.",
    14: ".kTTTTTTTk.",
    15: ".kTTTTTTTk.",
    16: ".kTTTTTTTk.",
    17: ".kkkkkkkkk.",
}

# ------------------------------------------------------------------ the cart
CART = [
    "kkk...............",
    "..k...............",
    "..kkkkkkkkkkkkkkkk",
    "..klklklklklklklkk",
    "..kllllllllllllllk",
    "..klklklklklklklk.",
    "...kllllllllllllk.",
    "...klklklklklklkk.",
    "....kllllllllllk..",
    "....kkkkkkkkkkkk..",
    ".....k........k...",
    ".....k........k...",
    ".....k........k...",
    ".....k........k...",
    "....kkkkkkkkkkkkk.",
    "....k..........k..",
    "...kkk........kkk.",
    "...kdk........kdk.",
    "...kkk........kkk.",
]
# what is piled in it (sits on the cart's rim, 5 rows)
LOAD = [
    "....kkkkk..kkkk...",
    "...kyyyyykkwwwwk..",
    "...kyyyyykrkwwwk..",
    "...kyyyyykrrkwwk..",
    "...kyyyyykrrrkwk..",
]

# ---------------------------------------------------------------------- Eli
# On his side, his back to us, head to the left: grey hair, a green
# cardigan, dark trousers, slippers. One arm lies out on the floor.
ELI = [
    "..kkkk....kkkkkkk........",
    ".kwwwwk.kkgggggggkk......",
    "kwwwwwwkgggggggggggkkk...",
    "kwwwwllkggggggggggddddkk.",
    "kwwllRRkgggggggggdddddddk",
    "kwlRRRkggggggggggdddddddk",
    "kllRRkgggGGGgggggdddddddk",
    ".kRRkgggGGGGggggdddddddnk",
    "..kkkgggggggggggkkkdddnnk",
    "....kRRkkkkkkkkk...kkknnk",
    ".....kk...............kkk",
]
# the blanket over him: blue checks, the shape of a man under it
BLANKET = [
    "...kkkkk...kkkkkkkk.........",
    "..kBBBBBkkkBBbBBBbBkkkkkk...",
    ".kBBbBBBbBBBbBBBbBBBbBBBBkk.",
    ".kbbbbbbbbbbbbbbbbbbbbbbbbbk",
    "kBBBbBBBbBBBbBBBbBBBbBBBbBBk",
    "kBBBbBBBbBBBbBBBbBBBbBBBbBBk",
    "kBBBbBBBbBBBbBBBbBBBbBBBbBBk",
    "kbbbbbbbbbbbbbbbbbbbbbbbbbbk",
    "kBBBbBBBbBBBbBBBbBBBbBBBbBBk",
    "kBBBbBBBbBBBbBBBbBBBbBBBbBBk",
    "kbbbbbbbbbbbbbbbbbbbbbbbbbbk",
    ".kBBbBBBbBBBbBBBbBBBbBBBbBk.",
    "..kkkkkkkkkkkkkkkkkkkkkkkk..",
]
FOLDED = [
    ".kkkkkkkkkk.",
    "kBBbBBBbBBBk",
    "kbbbbbbbbbbk",
    "kBBbBBBbBBBk",
    "kkkkkkkkkkkk",
    "kBBbBBBbBBBk",
    ".kkkkkkkkkk.",
]
