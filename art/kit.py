"""Blackout: shared drawing helpers. Everything a chapter module
(art/chN.py) needs besides tools/agi.py:
  text(v, x, y, "TEXT", colour)   tiny 3x5 capitals
  lay_cel(draw, w, h)             a Cel from a draw(layer) function
  cel_of([draw, ...])             cels cropped to one box + their (x, y) spot
  stars(v, seed, n)               a starfield
  paste(v, cel, x, y)             a Cel's pixels into a picture layer (x, y =
                                  bottom-left, like position())
  mitchell_cel(loop, cel, view)   Mitchell as a Cel (view 0 pajamas, 1 day
                                  clothes, 2 carrying Murphy); loops 0 right,
                                  1 left, 2 front, 3 back
  murphy_cel(loop, cel)           Murphy walking (view 74), same loops
  murphy_pose(loop, cel)          Murphy's other poses (view 73, see heroes.py)
The heroes are drawn in art/heroes.py: don't change them, paste them.
"""
import random
import numpy as np
from agi import *          # noqa: F401,F403
from croak import lay_cel                  # noqa: F401
from bruise import cel_of                  # noqa: F401

F3 = {
    "A": "010101111101101", "B": "110101110101110", "C": "011100100100011",
    "D": "110101101101110", "E": "111100110100111", "F": "111100110100100",
    "G": "011100101101011", "H": "101101111101101", "I": "111010010010111",
    "J": "001001001101010", "K": "101101110101101", "L": "100100100100111",
    "M": "101111111101101", "N": "110101101101101", "O": "010101101101010",
    "P": "110101110100100", "Q": "010101101110011", "R": "110101110101101",
    "S": "011100010001110", "T": "111010010010010", "U": "101101101101111",
    "V": "101101101101010", "W": "101101111111101", "X": "101101010101101",
    "Y": "101101010010010", "Z": "111001010100111",
    "0": "111101101101111", "1": "010110010010111", "2": "110001010100111",
    "3": "110001010001110", "4": "101101111001001", "5": "111100110001110",
    "6": "011100111101111", "7": "111001010010010", "8": "111101111101111",
    "9": "111101111001110", " ": "000000000000000", ".": "000000000000010",
    ",": "000000000010100", "!": "010010010000010", "?": "110001010000010",
    "-": "000000111000000", ":": "000010000010000", "'": "010010000000000",
    "/": "001001010100100", "+": "000010111010000", "#": "101111101111101",
}


def text(v, x, y, s, c):
    """Tiny 3x5 capitals, digits and . , ! ? - : ' / + # (4 pixels a letter)."""
    for ch in s:
        g = F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.px(x + i, y + j, c)
        x += 4


def stars(v, seed=1, n=90, y1=0, y2=167):
    rnd = random.Random(seed)
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(y1, y2 + 1),
             rnd.choice((WHITE, LGREY, LGREY, DGREY)))


def paste(v, cel, x, y):
    for j, row in enumerate(cel.pix):
        for i, c in enumerate(row):
            if c is not None:
                v.px(x + i, y - cel.h + 1 + j, c)


def mitchell_cel(loop=2, cel=0, view=1):
    import heroes
    return heroes.mitchell_loops(view)[loop][cel]


def murphy_cel(loop=2, cel=0):
    import heroes
    return heroes.murphy_walk()[loop][cel]


def murphy_pose(loop=0, cel=0):
    import heroes
    return heroes.murphy_poses()[loop][cel]


def build(out_dir, preview_dir=None):
    """A black placeholder picture 2 until chapter 0 draws its own."""
    import os
    if not os.path.exists(f"{out_dir}/pic/2.agipic"):
        p = Picture()
        p.vis.rect(0, 0, 159, 167, BLACK)
        text(p.vis, 64, 80, "BLACKOUT", WHITE)
        p.save(f"{out_dir}/pic/2.agipic")
