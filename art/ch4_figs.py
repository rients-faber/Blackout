"""Blackout, chapter 4: the figures of the practice on the hill, drawn by
hand, one character a pixel (no build(): art/ch4.py makes the views).

VALE       Doctor Vale, the vet: grey hair in a bun, a white coat over a
           green sweater, grey trousers, brown boots. 11 x 33 with the
           black outline, like Mitchell. vale_cel("stand" | "talk" |
           "blink" | "work" | "work2" | "wave1" | "wave2")
           gives a Cel; another chapter imports it from here (or
           ch4.vale_cel, the same function).
GOAT       a white goat with a brown patch, from the side (2 cels: chewing)
SHY        the frightened grey dog: cowering at the back of its kennel,
           and sitting up once it trusts you
JACKET     Mitchell's jacket, folded (Murphy sleeps on it: heroes' pose 1)
"""
from agi import *          # noqa: F401,F403

CMAP = {"k": BLACK, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED, "m": MAGENTA,
        "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE, "G": LGREEN, "C": LCYAN,
        "s": LRED, "R": LRED, "M": LMAGENTA, "y": YELLOW, "w": WHITE}


def cel(rows, swap=None, cmap=None):
    """A Cel from rows; swap = {row number: new row} for an animation cel."""
    rows = list(rows)
    for j, r in (swap or {}).items():
        rows[j] = r
    w = max(len(r) for r in rows)
    assert all(len(r) == w for r in rows), [(j, len(r)) for j, r in enumerate(rows)
                                            if len(r) != w]
    return Cel(rows, cmap or CMAP)


def put(v, rows, x0, y0, cmap=None):
    """Paint rows into a picture layer, (x0, y0) = top-left."""
    cm = cmap or CMAP
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in cm:
                v.px(x0 + i, y0 + j, cm[ch])


# ----------------------------------------------------------- DOCTOR VALE
VALE = [
    "....kkk....",   # 0 the bun
    "...klllk...",
    "..kklllkk..",
    ".klllllllk.",
    ".kllRRRllk.",
    ".klRkRkRlk.",   # 5 eyes
    "..kRRRRRk..",
    "..kRRrRRk..",   # 7 mouth
    "...kRRRk...",
    "..kkRRRkk..",
    ".kwwgggwwk.",   # 10 the coat's collar, the green sweater
    "kwwwgggwwwk",
    "kwlwwgwwlwk",
    "kwlwwwwwlwk",
    "kwlwwkwwlwk",
    "kwlwwwwwlwk",
    "kwlwwkwwlwk",
    "kwlwwwwwlwk",
    "kRlwwkwwlRk",   # 18 hands
    "kRkwwwwwkRk",
    ".kkwwwwwkk.",
    "..kwwwwwk..",
    "..kwwwwwk..",
    "..kkkkkkk..",
    "..kdlkldk..",   # 24 trousers
    "..kdlkldk..",
    "..kdlkldk..",
    "..kdlkldk..",
    "..kdlkldk..",
    "..kkkkkkk..",
    "..knnknnk..",   # 30 boots
    "..knnknnk..",
    ".knnnknnnk.",
]
VALE_TALK = {7: "..kRrrrRk.."}
VALE_BLINK = {5: ".klRRRRRlk."}
# bent over the table, both hands at work
VALE_WORK = {
    0: "...........",
    1: "....kkk....",
    2: "...klllk...",
    3: "..kklllkk..",
    4: ".klllllllk.",
    5: ".klllllllk.",
    6: ".kllRRRllk.",
    7: ".klRkRkRlk.",
    8: "..kRRRRRk..",
    9: "..kkRRRkk..",
    16: "kwlwwkwwlwk",
    17: ".kwlwwwlwk.",
    18: "..kwRRRwk..",
    19: "..kwkRkwk..",
    20: "..kwwwwwk..",
}
VALE_WORK2 = dict(VALE_WORK)
VALE_WORK2.update({18: "..kwRRwwk..", 19: "..kwkRRwk.."})
VALE_WAVE1 = {
    5: ".klRkRkRlRk",
    6: "..kRRRRRkRk",
    7: "..kRRrRRkwk",
    8: "...kRRRkkwk",
    9: "..kkRRRkkwk",
    10: ".kwwgggwwwk",
    11: "kwwwgggwwwk",
    12: "kwlwwgwwwk.",
    13: "kwlwwwwwlk.",
    14: "kwlwwkwwlk.",
    15: "kwlwwwwwlk.",
    16: "kwlwwkwwlk.",
    17: "kwlwwwwwlk.",
    18: "kRlwwkwwlk.",
    19: "kRkwwwwwk..",
    20: ".kkwwwwwk..",
}
VALE_WAVE2 = dict(VALE_WAVE1)
VALE_WAVE2.update({
    4: ".kllRRRllRk",
    5: ".klRkRkRlwk",
    6: "..kRRRRRkwk",
})

_VALE = {"stand": None, "talk": VALE_TALK, "blink": VALE_BLINK, "work": VALE_WORK,
         "work2": VALE_WORK2,
         "wave1": VALE_WAVE1, "wave2": VALE_WAVE2}


def vale_cel(pose="stand"):
    """Doctor Vale from the front as a Cel (11 x 33): stand, talk, blink,
    work (bent over a table), wave1, wave2."""
    return cel(VALE, _VALE[pose])


# -------------------------------------------------------------- THE GOAT
GOAT = [
    "..k...k...............",   # 0 horns
    "..kk..kk..............",
    "...kl.kl..............",
    "..wwwwwww.............",
    ".wwkwwwwwl......w.....",   # 4 the eye
    "wwwwwwwwwlwwwwwwwwww..",
    "swwwwwwwwwwwwwwwwwwwwl",
    ".wwwwwwwwwwnnnwwwwwwwl",
    "..ll.wwwwwnnnnnwwwwwww",
    "..l..wwwwwwnnnwwwwwwww",
    ".....lwwwwwwwwwwwwwwl.",
    "......ww.lw.....ww.lw.",
    "......ww.lw.....ww.lw.",
    "......ww.lw.....ww.lw.",
    "......kk.kk.....kk.kk.",
]
GOAT_CHEW = {6: ".wwwwwwwwwwwwwwwwwwwwl", 7: "swwwwwwwwwwnnnwwwwwwwl",
             8: ".ll..wwwwwnnnnnwwwwwww"}
GOAT_B = {"w": BROWN, "n": WHITE, "l": YELLOW, "k": BLACK, "s": LRED}     # the brown one

# ----------------------------------------------------------- THE SHY DOG
SHY_COWER = [
    "..................",
    "..................",
    "..................",
    "..................",
    "..................",
    "..................",
    ".....kk...........",
    "...kkddkkkkkk.....",
    "..kddddddddddkk...",
    ".kdwkdddddddddlk..",
    ".kddddddlddddddlk.",
    "kkdddkddddlddddddk",
    "kddddkdddddddddddk",
    ".kkkkkkkkkkkkkkkk.",
]
SHY_SHIVER = {9: ".kdkkdddddddddlk.."}
SHY_SIT = [
    "....k....k........",
    "...kdk..kdk.......",
    "...kddkkddk.......",
    "..kddddddddk......",
    "..kdwkddwkdk......",
    "..kddddddddk......",
    "...kddkkddk.......",
    "...kdddrddk.......",
    "....kddddkkk......",
    "...kdlllldddkk....",
    "...kdlllldddddk...",
    "..kddllllddddddk.k",
    "..kddkddkddddddkdk",
    "..kkkkkkkkkkkkkkk.",
]
SHY_WAG = {11: "..kddllllddddddkk.", 12: "..kddkddkdddddddk."}

# Mitchell's jacket, folded: grey-green
JACKET = [
    "..kkkkkkkkkkkkkkkkkkk..",
    ".kgggggggggggggggggggk.",
    "kggdgggggggggggggdggggk",
    "kgggdddddddddddddggggk.",
    ".kkkkkkkkkkkkkkkkkkkk..",
]
ZED = ["kkk", ".k.", "kkk"]
