"""Blackout, chapter 6: the views and sounds of Alder Mill (built by
ch6.build; no build() of its own is run by genassets... it has one, called
from ch6).

150 the water wheel, face on (6 cels over 45 degrees: it turns for ever)
151 water and the sluice (42): loop 0 the water coming down the race (6
    cels, growing), 1 the race running (3), 2 the fall off the spout (3),
    3 the pit filling (2), 4 the pit running (3), 5 the gate board, 6 the
    crank (2), 7 the branches jammed in the race, 8 the race running as
    room 40 sees it (2), 9 the pit's water in room 40 (2)
152 the pit wheel inside the mill (9 cels over 45 degrees)
153 mill things: loop 0 the cog's seat (broken, empty, the new cog), 1 the
    lantern gear (3), 2 the brake lever (on, off), 3 the mallet, 4 the pot
    of grease
154 the kitchen: loop 0 the cupboard open (with the bowl, without), 1 the
    blanket, 2 the basket (empty, a bed), 3 the fire (3), 4 steam (3), 5
    the dog bowl (empty, full), 6 the photo on the floor, 7 the lamp's
    flame (2), 8 one piece of kibble, 9 a candle (2)
155 close-ups: loop 0 the photograph, 1 the shoe
156 Murphy's poses for this chapter (facing left unless said): loop 0
    sitting (2: the tail), 1 eating (2), 2 asleep in the basket (2), 3 up
    on his hind legs (2), 4 sitting, facing right (2), 5 walking left with
    the kibble (2)
157 Mitchell on a chair, side on, facing right (cel 0; cel 1 the spoon up)
158 Mitchell on day 90: his walking loops with three months of beard
159 DOCTOR VALE: loop 0 standing (talking: 2 cels), 1 walking (4), 2
    walking with a sack of grain on her shoulder (4)
160 ANA: loop 0 standing (2), 1 walking (4), 2 walking with a stack of
    bowls (4)
161 the farmer: loop 0 standing, 1 walking with a sack (4)
162 neighbours walking (4 cels each): loop 0 the woman with the headscarf,
    1 the old man, 2 the boy, 3 the young man
163 smoke from a chimney (4)
164 on the roof: loop 0 kneeling, hammering (2), 1 on the ladder (2)
165 working the land: loop 0 hoeing (2), 1 digging (2)
Sounds: 50 the wheel creaks, 51 water, 52 two short notes, 53 the end
tune, 54 a hammer on slate.

Mitchell's poses are built from his own cels (kit.mitchell_cel), so they
follow art/heroes.py whatever he looks like there.
"""
import math
import random
from collections import Counter

import numpy as np

from agi import *          # noqa: F401,F403
import kit
from kit import text
from ch6_kit import (big, outline, lay2cel, cels, put, wheel, wheel_cels)

CM = {"k": BLACK, "s": LRED, "h": BROWN, "n": BROWN, "d": DGREY, "l": LGREY, "w": WHITE,
      "c": CYAN, "C": LCYAN, "g": GREEN, "G": LGREEN, "b": BLUE, "B": LBLUE, "r": RED,
      "y": YELLOW, "m": MAGENTA, "M": LMAGENTA}


def rows_cel(rows, extra=None):
    cm = dict(CM)
    if extra:
        cm.update(extra)
    w = max(len(r) for r in rows)
    for r in rows:
        assert len(r) == w, (r, len(r), w)
    return Cel(rows, cm)


# ---------------------------------------------------------------- people
# A figure is head (9 rows) + body + legs, 11 wide, drawn by hand. Legs come
# in three frames (left, stand, right): four cels make a walk seen from the
# front, good enough to cross a room with.
LEGS = {
    "left": ["...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...",
             "...tt.to...", "...tt.ooo..", "...to.ooo..", "..ooo......", "..oooo....."],
    "stand": ["...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...",
              "...tt.tt...", "...tt.tt...", "...to.ot...", "..ooo.ooo..", ".oooo.oooo."],
    "right": ["...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...", "...tt.tt...",
              "...ot.tt...", "..ooo.tt...", "..ooo.ot...", "......ooo..", ".....oooo.."],
}
SKIRT = {
    "left": ["..mwwwwwm..", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmmmmmmmm.",
             ".mmmmmmmmm.", ".mmmmmmmmm.", "...kk.dd...", "...kk......", "..kkk......"],
    "stand": ["..mwwwwwm..", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmmmmmmmm.",
              ".mmmmmmmmm.", ".mmmmmmmmm.", "...dd.dd...", "...kk.kk...", "..kkk.kkk.."],
    "right": ["..mwwwwwm..", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmwwwwwmm.", ".mmmmmmmmm.",
              ".mmmmmmmmm.", ".mmmmmmmmm.", "...dd.kk...", "......kk...", "......kkk.."],
}
SHORT = {k: v[3:] for k, v in LEGS.items()}

# Doctor Vale and Ana are chapter 4's and chapter 2's figures (their rows
# from art/ch4_figs.py VALE and art/ch2_figs.py ANA, copied here so that
# they are the same women in the endings): the legs get walking frames,
# and each gets the thing she brings.
VALE_HEAD = [          # grey hair in a bun
    "....lll....",
    "...lllll...",
    "..lwlllll..",
    ".lllllllll.",
    ".llsssssll.",
    ".lsssssssl.",
    ".lsksssksl.",
    "..sssssss..",
    "...ssrss...",
    "....sss....",
]
VALE_TALK = VALE_HEAD[:8] + ["...srrrs...", "....sss...."]
VALE_BODY = [          # a white coat over a green sweater
    "..wwgggww..",
    ".wwwgggwww.",
    "wwwwgggwwww",
    "wwlwwgwwlww",
    "wwlwwwwwlww",
    "wwlwwkwwlww",
    "wwlwwwwwlww",
    "wwlwwkwwlww",
    "wwlwwwwwlww",
    ".slwwkwwls.",
    ".s.wwwww.s.",
    "..lwwwwwl..",
    "..lwwwwwl..",
    "...wwwww...",
]
VALE_SACK = [          # the first sack of grain, on her shoulder (our left)
    "nnnngggww..",
    "nynnnngwww.",
    "nnnnnnnwwww",
    "nnynnnswlww",
    ".nnnnnwwlww",
    "wwlwwkwwlww",
    "wwlwwwwwlww",
    "wwlwwkwwlww",
    "wwlwwwwwlww",
    ".wlwwkwwls.",
    "...wwwww.s.",
    "..lwwwwwl..",
    "..lwwwwwl..",
    "...wwwww...",
]
VALE_LEGS = {          # blue trousers, brown boots
    "left": ["...bb.bb...", "...bb.bb...", "...bb.bb...", "...bb.bb...", "...bb.nn...",
             "...nn.nnn..", "..nnn.nnn..", "..nnn......", ".nnnn......"],
    "stand": ["...bb.bb...", "...bb.bb...", "...bb.bb...", "...bb.bb...", "...bb.bb...",
              "...nn.nn...", "..nnn.nnn..", "..nnn.nnn..", ".nnnn.nnnn."],
    "right": ["...bb.bb...", "...bb.bb...", "...bb.bb...", "...bb.bb...", "...nn.bb...",
              "..nnn.nn...", "..nnn.nnn..", "......nnn..", "......nnnn."],
}
ANA_HEAD = [           # dark hair in a bun (13 wide, as chapter 2 drew her)
    ".....kkk.....",
    "....kkkkk....",
    "...kkkkkkk...",
    "..kkkkkkkkk..",
    "..kkssssskk..",
    "..ksksssksk..",
    "..ksssssssk..",
    "...sssrsss...",
    "....sssss....",
    ".....sss.....",
]
ANA_TALK = ANA_HEAD[:7] + ["...ssskss....", "....sskss....", ".....sss....."]
ANA_TALK[7] = "...sssksss..."
ANA_BODY = [           # teal scrubs, a grey cardigan, the badge on its lanyard
    "...ddcwcdd...",
    "..dddcwcddd..",
    ".ddddcwcdddd.",
    ".ddddcccdddd.",
    ".dddcwwwcddd.",
    ".dddcwwwcddd.",
    ".dddcccccddd.",
    ".dddcccccddd.",
    ".dddcccccddd.",
    ".ssdcccccdss.",
    ".ss.ccccc.ss.",
]
ANA_BOWLS = [          # twelve bowls, in two stacks against her chest
    "...ddcwcdd...",
    "..dddcwcddd..",
    ".dddwwwwwddd.",
    ".dddlwwwlddd.",
    ".dddwwwwwddd.",
    ".dddlwwwlddd.",
    ".ddswwwwwsdd.",
    ".ddslwwwlsdd.",
    "..dswwwwwsd..",
    "...dlllllc...",
    "....ccccc....",
]
ANA_LEGS = {           # scrub trousers, white sneakers
    "left": ["....ccccc....", "....cckcc....", "....cc.cc....", "....cc.cc....",
             "....cc.cc....", "....cc.cc....", "....cc.cc....", "....cc.ww....",
             "....cc.www...", "...www.......", "...www......."],
    "stand": ["....ccccc....", "....cckcc....", "....cc.cc....", "....cc.cc....",
              "....cc.cc....", "....cc.cc....", "....cc.cc....", "....cc.cc....",
              "....cc.cc....", "...www.www...", "...www.www..."],
    "right": ["....ccccc....", "....cckcc....", "....cc.cc....", "....cc.cc....",
              "....cc.cc....", "....cc.cc....", "....cc.cc....", "....ww.cc....",
              "...www.cc....", ".......www...", ".......www..."],
}
FARMER_HEAD = [
    "...yyyyy...",
    "..yyyyyyy..",
    "yyyyyyyyyyy",
    "..sssssss..",
    "..sksssks..",
    "..sssssss..",
    "..lllslll..",
    "...lllll...",
    "....lll....",
]
FARMER_BODY = [        # a red shirt under blue overalls
    "..rrblbrr..",
    ".rrrbbbrrr.",
    ".rrbbbbbrr.",
    ".rrbybybrr.",
    ".rrbbbbbrr.",
    ".rrbbbbbrr.",
    ".rrbbbbbrr.",
    ".srbbbbbrs.",
    "..bbbbbbb..",
    "..bbbbbbb..",
    "..bbbbbbb..",
]
FARMER_SACK = [
    "..rrblwwwww",
    ".rrrbwwwwww",
    ".rrbbwwwlww",
    ".rrbysbwwww",
    ".rrbbbbwww.",
    ".rrbbbbbrr.",
    ".rrbbbbbrr.",
    ".srbbbbbrr.",
    "..bbbbbbb..",
    "..bbbbbbb..",
    "..bbbbbbb..",
]
WOMAN_HEAD = [
    "...rrrrr...",
    "..rrrrrrr..",
    "..rrsssrr..",
    "..rsssssr..",
    "..rkssskr..",
    "..rsssssr..",
    "...ssrss...",
    "...rsssr...",
    "....rrr....",
]
WOMAN_BODY = [         # a dress and an apron
    "..mmmmmmm..",
    ".mmmmwmmmm.",
    ".mmwwwwwmm.",
    ".mmwwwwwmm.",
    ".mmwwwwwmm.",
    ".mmwwwwwmm.",
    ".smwwwwwms.",
    "..mwwwwwm..",
    "..mwwwwwm..",
]
OLD_HEAD = [
    "...ddddd...",
    "..ddddddd..",
    ".dddddddd..",
    "..wsssssw..",
    "..sksssks..",
    "..sssssss..",
    "...swwws...",
    "...wwwww...",
    "....www....",
]
OLD_BODY = [           # a brown coat, a scarf
    "..nnrrrnn..",
    ".nnnnrnnnn.",
    ".nnnnknnnn.",
    ".nnnnnnnnn.",
    ".nnnnknnnn.",
    ".nnnnnnnnn.",
    ".nnnnknnnn.",
    ".snnnnnnns.",
    "..nnnnnnn..",
    "..nnnnnnn..",
    "..nnnnnnn..",
]
BOY_HEAD = [
    "...yyyyy...",
    "..yyyyyyy..",
    "..yysssyy..",
    "..ysssssy..",
    "..sksssks..",
    "..sssssss..",
    "...ssrss...",
    "....sss....",
]
BOY_BODY = [
    "..GGGGGGG..",
    ".GGGGGGGGG.",
    ".GGGwwwGGG.",
    ".GGGGGGGGG.",
    ".GGGGGGGGG.",
    ".sGGGGGGGs.",
    "..GGGGGGG..",
]
YOUNG_HEAD = [
    "...kkkkk...",
    "..kkkkkkk..",
    "..kkkkkkk..",
    "..kkssskk..",
    "..sssssss..",
    "..sksssks..",
    "...sssss...",
    "...ssrss...",
    "....sss....",
]
YOUNG_BODY = [         # a red hooded sweater
    "..rrrsrrr..",
    ".rrrrwrrrr.",
    ".rrrrwrrrr.",
    ".rrrrrrrrr.",
    ".rrrrrrrrr.",
    ".rrrkkkrrr.",
    ".rrrrrrrrr.",
    ".srrrrrrrs.",
    "..rrrrrrr..",
    "..rrrrrrr..",
    "..rrrrrrr..",
]
BALD_HEAD = [
    "....sss....",
    "...sssss...",
    "..sssssss..",
    "..sssssss..",
    "..skssskss.",
    "..sssssss..",
    "..shhhhhs..",
    "...hhhhh...",
    "....hhh....",
]
BALD_HEAD[4] = "..sksssks.."
BALD_BODY = [
    "..ddddddd..",
    ".ddddldddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".ddddddddd.",
    ".sddddddds.",
    "..ddddddd..",
    "..ddddddd..",
    "..ddddddd..",
]
ELI_HEAD = [           # the photograph: Eli, some years ago
    "...lllll...",
    "..lllllll..",
    "..llsssll..",
    "..lsssssl..",
    "..kkskskk..",
    "..sssssss..",
    "...ssrss...",
    "...sssss...",
    "....sss....",
]
ELI_BODY = [           # a blue cardigan over a white shirt
    "..bbwwwbb..",
    ".bbbwwwbbb.",
    ".bbbbwbbbb.",
    ".bbbbkbbbb.",
    ".bbbbwbbbb.",
    ".bbbbkbbbb.",
    ".bbbbwbbbb.",
    ".sbbbkbbbs.",
    "..bbbbbbb..",
    "..bbbbbbb..",
    "..bbbbbbb..",
]

PEOPLE = {   # name: (head, body, legs, trousers, shoes)
    "vale": (VALE_HEAD, VALE_BODY, VALE_LEGS, BLUE, BROWN),
    "ana": (ANA_HEAD, ANA_BODY, ANA_LEGS, CYAN, WHITE),
    "farmer": (FARMER_HEAD, FARMER_BODY, LEGS, BLUE, BLACK),
    "woman": (WOMAN_HEAD, WOMAN_BODY, SKIRT, MAGENTA, BLACK),
    "old": (OLD_HEAD, OLD_BODY, LEGS, DGREY, BLACK),
    "boy": (BOY_HEAD, BOY_BODY, SHORT, BLUE, WHITE),
    "young": (YOUNG_HEAD, YOUNG_BODY, LEGS, BLUE, WHITE),
    "bald": (BALD_HEAD, BALD_BODY, LEGS, BROWN, BLACK),
    "eli": (ELI_HEAD, ELI_BODY, LEGS, DGREY, BROWN),
}


def figure(name, frame="stand", head=None, body=None):
    h, b, legs, tr, sh = PEOPLE[name]
    rows = list(head or h) + list(body or b) + legs[frame]
    return rows_cel(rows, {"t": tr, "o": sh})


def walk(name, body=None, head=None):
    return [figure(name, f, head, body) for f in ("left", "stand", "right", "stand")]


def bust(name, n=None, head=None):
    """Head and shoulders: somebody sitting behind a table."""
    h, b, legs, tr, sh = PEOPLE[name]
    rows = list(head or h) + list(b)
    return rows_cel(rows[:n or len(rows)])


def view_vale():
    return [[figure("vale"), figure("vale", head=VALE_TALK)], walk("vale"),
            walk("vale", VALE_SACK)]


def view_ana():
    return [[figure("ana"), figure("ana", head=ANA_TALK)], walk("ana"),
            walk("ana", ANA_BOWLS)]


def view_farmer():
    return [[figure("farmer")], walk("farmer", FARMER_SACK)]


def view_neighbours():
    return [walk("woman"), walk("old"), walk("boy"), walk("young")]


# ------------------------------------------------------------- Mitchell
def _mode(vals):
    vals = [v for v in vals if v is not None]
    return Counter(vals).most_common(1)[0][0] if vals else None


def cel_copy(c):
    n = Cel.__new__(Cel)
    n.pix = [list(r) for r in c.pix]
    n.w, n.h = c.w, c.h
    return n


def face_colours(c):
    """(hair, skin) of one of Mitchell's cels: the hair is what the top row
    is made of, the skin the commonest other colour of his head."""
    hair = _mode(c.pix[0] + c.pix[1])
    head = [p for r in c.pix[2:9] for p in r if p is not None and p != hair and p != BLACK]
    return hair, _mode(head)


def bearded(c, loop):
    """Three months without a razor: the skin of the lower face becomes
    hair, all but the mouth's own row in the middle. (The back view keeps
    its head.)"""
    n = cel_copy(c)
    if loop == 3:
        return n
    hair, skin = face_colours(c)
    if skin is None:
        return n
    # the rows of the head that show skin, top to bottom; the neck is the
    # last one or two (narrower); the beard takes the lower half
    rows = [j for j in range(1, 11) if skin in n.pix[j]]
    if len(rows) < 4:
        return n
    lo = rows[len(rows) // 2 + 1:]
    for j in lo:
        xs = [i for i, p in enumerate(n.pix[j]) if p == skin]
        for i in xs:
            n.pix[j][i] = hair
    # leave him a mouth: one pixel of skin in the first bearded row (front)
    if loop == 2 and lo:
        xs = [i for i, p in enumerate(n.pix[lo[0]]) if p == hair]
        if xs:
            n.pix[lo[0]][xs[len(xs) // 2]] = skin
    return n


def view_mitchell90():
    """Day 90: heroes.day90_loops() when art/heroes.py has it (worn clothes,
    a real beard); else his day clothes with a beard grown on."""
    import heroes
    if hasattr(heroes, "day90_loops"):
        return heroes.day90_loops()
    loops = heroes.mitchell_loops(1)[:4]
    return [[bearded(c, i) for c in cels_] for i, cels_ in enumerate(loops)]


def seated(c, spoon=False):
    """Mitchell on a chair, from his own side view (facing left): his top
    half as drawn, then thighs forward, shins down, shoes."""
    top_n = int(c.h * 0.58)
    legs = [p for r in c.pix[top_n + 2:c.h - 3] for p in r if p is not None and p != BLACK]
    trousers = _mode(legs) or BLUE
    shoe = _mode([p for p in c.pix[c.h - 1] if p is not None]) or BLACK
    pad = 5
    w = c.w + pad
    rows = [[None] * pad + list(r) for r in c.pix[:top_n]]
    # where his body is, on the last row of the top half
    xs = [i for i, p in enumerate(rows[-1]) if p is not None]
    x1, x2 = min(xs), max(xs)
    for _ in range(4):                                  # the thighs
        r = [None] * w
        for i in range(x1 - 4, x2 + 1):
            r[i] = trousers
        rows.append(r)
    rows[-4][x1 - 4] = None
    for _ in range(8):                                  # the shins
        r = [None] * w
        for i in range(x1 - 4, x1 - 1):
            r[i] = trousers
        rows.append(r)
    for k in range(2):                                  # the shoe, toe to the left
        r = [None] * w
        for i in range(x1 - 6 + (1 - k), x1 - 1):
            r[i] = shoe
        rows.append(r)
    if spoon:
        hair, skin = face_colours(c)
        j = 8
        rows[j][max(0, x1 - 1)] = LGREY
        rows[j + 1][max(0, x1 - 1)] = skin or LRED
    n = Cel.__new__(Cel)
    n.pix, n.w, n.h = rows, w, len(rows)
    return n


def view_seated():
    c = kit.mitchell_cel(1, 0)
    return [[seated(c).mirrored(), seated(c, True).mirrored()]]


# --------------------------------------------------------------- Murphy
# Hand-drawn for this chapter (art/heroes.py may bring its own sit and
# sleep: these are the ones the mill needs). Black back, tan face and
# legs, the red bandana. Facing LEFT.
MUR = {"k": BLACK, "n": BROWN, "r": RED, "w": WHITE, "y": YELLOW, "d": DGREY, "o": BROWN}
M_SIT = [
    "..kk.......",
    ".knnk......",
    "nnknn......",
    "knnnn......",
    "..nnrr.....",
    "..nrrkk....",
    "..nnkkkk...",
    "..nnkkkkk..",
    "..nnnkkkk..",
    "..nnnnkkkk.",
    "..nn.nnnkkk",
]
M_SIT2 = M_SIT[:9] + ["..nnnnkkkkk", "..nn.nnnk.."]
M_EAT = [
    "..........k",
    "....rkkkkkk",
    "...rrkkkkkk",
    ".kknrkkkkkk",
    "knnnnkkkknn",
    "nnknn.n..nn",
    "knnn..nn.nn",
    "......nn.nn",
]
M_EAT2 = [
    "..........k",
    "....rkkkkkk",
    "...rrkkkkkk",
    "..knrkkkkkk",
    ".kknnkkkknn",
    "knnnn.n..nn",
    "nnknn.nn.nn",
    "knnn..nn.nn",
]
M_SLEEP = [
    "....kkkkk....",
    "..kkkkkkkkk..",
    ".kkknnkkkkkk.",
    ".knnnknrkkkk.",
    ".nnnnnnrrkkn.",
]
M_SLEEP2 = [
    ".............",
    "..kkkkkkkkk..",
    ".kkknnkkkkkk.",
    ".knnnknrkkkk.",
    ".nnnnnnrrkkn.",
]
M_UP = [
    "..kk....",
    ".knnk...",
    "nnknn...",
    "knnnn...",
    "nnnnrr..",
    "n.nrrk..",
    "..nnkkk.",
    "..nnkkk.",
    "..nnkkk.",
    "..nnkkkk",
    "..nnkkk.",
    "...nn.kk",
    "...nn...",
    "...nn...",
]
M_UP2 = [
    "..kk....",
    ".knnk...",
    "nnknn...",
    "knnnn...",
    ".nnnrr..",
    "nnnrrk..",
    "n.nnkkk.",
    "..nnkkk.",
    "..nnkkk.",
    "..nnkkkk",
    "..nnkkk.",
    "...nn..k",
    "...nn...",
    "...nn...",
]
M_PUP = [                 # the photograph: a puppy, all head and feet
    ".kk....",
    "knnk...",
    "nknnkk.",
    "knnnkkk",
    ".nnkkkk",
    ".n.n.nk",
]


MURPHY_BIG = [            # the close-up: his head, looking up from the shoe
    "......kkk...........",
    ".....kkkkk..........",
    "....kkkkknnn........",
    "...kkkknnnnnnn......",
    "...kkknnnnnnnnn.....",
    "...kknnnwknnnnnnn...",
    "...kknnnnnnnnnnnnkk.",
    "...knnnnnnnnnnnnnkkk",
    "....nnnnnnnnnnnnnnk.",
    "....nnnnnnynnnnnnn..",
    "...rrnnnnyynnnyny...",
    "..rrrrnnnyyynyyy....",
    ".rrrrrrnn.yyyy......",
    ".rrrrrrrkkk.........",
    ".krrrrrkkkkk........",
    ".kkrrrkkkkkkk.......",
    ".kkkkkkkkkkkkk......",
    ".kkkkkkkkkkkkk......",
]
SHOE_BIG = [              # Mitchell's sneaker, toe to the left, and what lies on it
    "..............bbbbbbbbbb",
    "..............bbbbbbbbbb",
    "..............bbbBbbbbbb",
    "..............bbbBbbbbbb",
    "..............bbbbbbbbbb",
    "..............BBBBBBBBBB",
    ".............wwwwwwwwwww",
    "..........wwwdwwwwwwwwww",
    "...nn..wwwwdwwwwwwwwwwww",
    "..nnnwwwwdwwwwwwwwwwwwww",
    "..wwwwwwwwwwwwwwwwwwwwww",
    ".wwwwwwwwwwwwwwwwwwwwwww",
    "oooooooooooooooooooooooo",
    "oooooooooooooooooooooooo",
]


def view_murphy():
    """Murphy's own poses (art/heroes.py view 73), turned the way this
    chapter stages him: loops 0-3 face LEFT."""
    def P(loop, n):
        return [kit.murphy_pose(loop, j) for j in n]
    sit = P(0, (0, 1, 2))
    eat = P(6, (0, 1, 2))
    sleep = P(1, (0, 1))
    up = P(8, (1, 2))
    carry = [cel_copy(kit.murphy_cel(1, j)) for j in (0, 1)]
    return [[x.mirrored() for x in sit], [x.mirrored() for x in eat],
            [x.mirrored() for x in sleep], [x.mirrored() for x in up], sit, carry]


# ----------------------------------------------------------- wheel, water
def view_wheel():
    import ch6
    return [wheel_cels(ch6.WRX, ch6.WRY)]


def view_water():
    import ch6
    x1, x2, top, bot = ch6.RACE42
    n = 6

    def race(k, ph):
        def d(l):
            xa = x2 - (x2 - x1 + 2) * (k + 1) // n
            l.rect(xa, top, x2, top + 1, LBLUE)
            for x in range(xa, x2 + 1):
                if (x + ph * 2) % 6 < 2:
                    l.px(x, top, WHITE)
                if (x + ph * 2 + 3) % 6 < 2:
                    l.px(x, top + 1, LCYAN)
            l.px(xa, top, WHITE)
            l.px(xa, top + 1, WHITE)
        return d
    grow, s_race = cels([race(k, k) for k in range(n)])
    run, _ = cels([race(n - 1, k) for k in range(3)])

    fx, fy = ch6.FALL42

    def fall(ph):
        def d(l):
            for i in range(0, 12):
                y = top + i
                xx = x1 - 2 - i // 3
                l.px(xx, y, LBLUE if (i + ph) % 3 else WHITE)
                l.px(xx - 1, y, LCYAN if (i + ph) % 3 == 1 else LBLUE)
                if i > 3:
                    l.px(xx - 2, y, WHITE if (i + ph) % 3 == 2 else LCYAN)
            # the splash on the buckets
            for dx, dy in ((-7, 11), (-4, 12), (-9, 12), (-1, 12)):
                if (dx + ph) % 2 == 0:
                    l.px(x1 + dx, top + dy, WHITE)
        return d
    falls, s_fall = cels([fall(k) for k in range(3)])

    px_, py_ = ch6.PIT42

    def pit(level, ph):
        def d(l):
            y0 = py_ - level
            l.rect(0, y0, 104, py_, BLUE)
            l.hline(0, 104, y0, LBLUE)
            for x in range(0, 104):
                if (x + ph * 3) % 9 < 3:
                    l.px(x, y0, WHITE)
                if (x * 2 + ph * 5) % 23 < 4 and level > 3:
                    l.px(x, y0 + 2 + (x % 3), LBLUE)
            if level > 3:
                # the churn under the wheel
                for x in range(46, 84, 3):
                    l.px(x + ph % 3, y0 - 1, WHITE)
        return d
    pits, s_pit = cels([pit(2, 0), pit(4, 1), pit(7, 0), pit(7, 1), pit(7, 2)])
    rise, pits = pits[:2], pits[2:]

    gx, gy = ch6.GATE42

    def gate(l):
        l.rect(gx, gy - 17, gx + 11, gy, BROWN)
        for x in (gx + 4, gx + 8):
            l.vline(x, gy - 17, gy, BLACK)
        l.hline(gx, gx + 11, gy - 12, DGREY)
        l.hline(gx, gx + 11, gy - 4, DGREY)
        l.frame(gx, gy - 17, gx + 11, gy, BLACK)
    gates, s_gate = cels([gate])

    cx_, cy_ = ch6.CRANK42

    def crank(k):
        def d(l):
            l.rect(cx_, cy_ - 5, cx_ + 4, cy_ + 1, 255)
            l.rect(cx_ + 1, cy_ - 3, cx_ + 3, cy_ - 1, DGREY)
            l.px(cx_ + 2, cy_ - 2, BLACK)
            if k == 0:
                l.vline(cx_ + 2, cy_ - 8, cy_ - 4, BLACK)
                l.hline(cx_, cx_ + 2, cy_ - 8, BLACK)
            else:
                l.hline(cx_ - 3, cx_ + 1, cy_ - 2, BLACK)
                l.vline(cx_ - 3, cy_ - 2, cy_ + 1, BLACK)
            l.vline(cx_ + 2, cy_ + 4, cy_ + 4, 255)
        return d
    cranks, s_crank = cels([crank(0), crank(1)])

    dx_, dy_ = ch6.DEBRIS42

    def debris(l):
        for (xa, ya, xb, yb) in ((0, 0, 14, -9), (2, -8, 16, -1), (4, -1, 9, -12),
                                 (8, 0, 18, -6), (1, -4, 12, -5)):
            l.line(dx_ + xa, dy_ + ya, dx_ + xb, dy_ + yb, BROWN)
        outline(l)
        for (xa, ya) in ((14, -10), (9, -13), (17, -7), (5, -9), (12, -4)):
            l.rect(dx_ + xa, dy_ + ya, dx_ + xa + 2, dy_ + ya + 1, GREEN)
            l.px(dx_ + xa + 1, dy_ + ya, LGREEN)
    deb, s_deb = cels([debris])

    # room 40 sees the same water from further off
    def race40(ph):
        def d(l):
            for x in range(132, 160):
                l.px(x, 38, WHITE if (x + ph * 2) % 5 < 2 else LBLUE)
            for i in range(6):
                l.px(131 - i // 3, 38 + i, WHITE if (i + ph) % 2 else LBLUE)
        return d
    r40, s_r40 = cels([race40(0), race40(1)])

    def pit40(ph):
        def d(l):
            l.rect(103, 117, 153, 122, BLUE)
            for x in range(103, 154):
                l.px(x, 117, WHITE if (x + ph * 3) % 7 < 3 else LBLUE)
        return d
    p40, s_p40 = cels([pit40(0), pit40(1)])
    spots = {"race": s_race, "fall": s_fall, "pit": s_pit, "gate": s_gate, "crank": s_crank,
             "debris": s_deb, "race40": s_r40, "pit40": s_p40}
    return [grow, run, falls, rise, pits, gates, cranks, deb, r40, p40], spots


# ---------------------------------------------------------- inside the mill
def pitwheel(lay, cx, cy, rx, ry, a, only_tooth=None):
    """The pit wheel: a wooden face gear on the water wheel's axle, 24 cogs
    round the rim, eight arms. only_tooth = k: just that cog's pixels."""
    n_t = 24
    for y in range(cy - ry - 1, cy + ry + 2):
        for x in range(cx - rx - 1, cx + rx + 2):
            u, w_ = (x - cx) / rx, (y - cy) / ry
            r = math.hypot(u, w_)
            if r > 1.03:
                continue
            th = (math.atan2(-w_, u) - a) % (2 * math.pi)
            c = None
            k = int(th / (2 * math.pi / n_t))
            in_tooth = (th % (2 * math.pi / n_t)) < (math.pi / n_t) * 1.05
            if r > 0.84:
                if in_tooth and r < 1.0:
                    c = BROWN
                    if only_tooth is not None and k != only_tooth:
                        c = None
                elif only_tooth is None and r < 0.88:
                    c = BLACK
            elif only_tooth is None:
                if r > 0.80:
                    c = BLACK
                elif r > 0.66:
                    c = BROWN
                elif r > 0.62:
                    c = BLACK
                else:
                    sp = (th + math.pi / 8) % (math.pi / 4) - math.pi / 8
                    d = abs(r * math.sin(sp))
                    if d < 0.06 and r > 0.1:
                        c = BROWN
                    elif d < 0.105 and r > 0.1:
                        c = BLACK
                    if r < 0.24:
                        c = BROWN
                    if 0.2 < r < 0.25:
                        c = BLACK
                    if r < 0.1:
                        c = DGREY
            if c is not None:
                lay.px(x, y, c)


BROKEN_TOOTH = 13


def view_pitwheel():
    import ch6
    cx, cy = ch6.PITWHEEL
    rx, ry = ch6.PRX, ch6.PRY
    box = (cx - rx - 1, cy - ry - 1, cx + rx + 1, cy + ry + 1)
    out = []
    for i in range(9):
        lay = Layer(255)
        pitwheel(lay, cx, cy, rx, ry, i * (math.pi / 4) / 9)
        if i == 0:
            # standing still: the gap where a cog broke out
            t = Layer(255)
            pitwheel(t, cx, cy, rx, ry, 0, only_tooth=BROKEN_TOOTH)
            lay.a[t.a != 255] = 255
        out.append(lay2cel(lay, box))
    # the same first cel, whole (the wheel once it turns)
    lay = Layer(255)
    pitwheel(lay, cx, cy, rx, ry, 0)
    whole = lay2cel(lay, box)
    return [out, [whole] + out[1:]], (box[0], box[3])


def view_millthings():
    import ch6
    cx, cy = ch6.PITWHEEL
    t = Layer(255)
    pitwheel(t, cx, cy, ch6.PRX, ch6.PRY, 0, only_tooth=BROKEN_TOOTH)
    ys, xs = np.nonzero(t.a != 255)
    tx1, tx2, ty1, ty2 = xs.min(), xs.max(), ys.min(), ys.max()

    def broken(l):
        # a splintered stub: the half nearest the rim is left
        for y, x in zip(ys, xs):
            if x > (tx1 + tx2) // 2:
                l.px(x, y, YELLOW if (x + y) % 2 else BROWN)
        l.px(tx1 - 1, ty1, 255)

    def empty(l):
        l.px(tx2, ty2, BLACK)
        l.px(tx2, ty1, BLACK)

    def new(l):
        for y, x in zip(ys, xs):
            l.px(x, y, YELLOW)
        l.px(tx1, ty1, WHITE)
    box = (int(tx1) - 1, int(ty1) - 1, int(tx2) + 1, int(ty2) + 1)
    cogs = []
    for d in (broken, empty, new):
        lay = Layer(255)
        d(lay)
        cogs.append(lay2cel(lay, box))
    s_cog = (box[0], box[3])

    lx, ly = ch6.LANTERN41

    def lantern(ph):
        def d(l):
            l.rect(lx, ly - 13, lx + 11, ly - 12, BROWN)
            l.rect(lx, ly - 1, lx + 11, ly, BROWN)
            l.rect(lx + 4, ly - 11, lx + 7, ly - 2, 255)
            for i in range(4):
                x = lx + 1 + (i * 3 + ph) % 11
                l.vline(x, ly - 11, ly - 2, YELLOW if i % 2 == 0 else BROWN)
            outline(l)
        return d
    lant, s_lant = cels([lantern(k) for k in range(3)])

    bx, by = ch6.BRAKE41

    def brake(on):
        def d(l):
            l.rect(bx, by - 30, bx + 3, by - 26, DGREY)            # the pivot iron
            ex, ey = (bx + 24, by - 8) if on else (bx + 24, by - 34)
            l.line(bx + 2, by - 28, ex, ey, BROWN)
            l.line(bx + 2, by - 27, ex, ey + 1, BROWN)
            l.rect(ex - 1, ey - 1, ex + 1, ey + 2, RED)             # the handle, painted red
            outline(l)
            if on:
                l.line(ex, ey + 3, ex, ey + 8, LGREY)               # the rope that holds it down
                l.px(ex, ey + 9, BLACK)
        return d
    brakes, s_brake = cels([brake(True), brake(False)])

    mx, my = ch6.MALLET41

    def mallet(l):
        l.rect(mx, my - 15, mx + 7, my - 10, BROWN)
        l.vline(mx + 2, my - 15, my - 10, BLACK)
        l.rect(mx + 3, my - 9, mx + 4, my, YELLOW)
        outline(l)
    mal, s_mal = cels([mallet])

    gx, gy = ch6.GREASE41

    def grease(l):
        l.rect(gx, gy - 6, gx + 6, gy - 1, DGREY)
        l.hline(gx, gx + 6, gy - 6, LGREY)
        l.rect(gx + 1, gy - 4, gx + 5, gy - 3, YELLOW)
        outline(l)
    gr, s_gr = cels([grease])
    spots = {"cog": s_cog, "lantern": s_lant, "brake": s_brake, "mallet": s_mal, "grease": s_gr}
    return [cogs, lant, brakes, mal, gr], spots


# -------------------------------------------------------------- the kitchen
def view_kitchen():
    import ch6
    a, b = ch6.CUPB43

    def cup(bowl):
        def d(l):
            # the upper left door stands open: its inside, the shelves
            x1, x2 = a + 2, (a + b) // 2 - 1
            l.rect(x1, 43, x2, 80, BLACK)
            l.hline(x1, x2, 62, BROWN)
            l.hline(x1, x2, 79, BROWN)
            l.rect(x1 + 2, 58, x1 + 4, 61, LGREY)                   # a jar
            l.rect(x1 + 9, 74, x1 + 12, 78, LGREY)
            if bowl:
                l.rect(x1 + 2, 74, x1 + 7, 78, WHITE)               # the enamel bowl, on edge
                l.frame(x1 + 2, 74, x1 + 7, 78, BLUE)
            # the door leaf, swung out to the left
            l.poly([(x1 - 1, 43), (x1 - 7, 46), (x1 - 7, 83), (x1 - 1, 80)], BROWN)
            l.line(x1 - 7, 46, x1 - 7, 83, BLACK)
            l.line(x1 - 1, 43, x1 - 7, 46, BLACK)
            l.line(x1 - 1, 80, x1 - 7, 83, BLACK)
            l.vline(x1 - 1, 43, 80, BLACK)
        return d
    cups, s_cup = cels([cup(True), cup(False)])

    bx, by = ch6.BLANKET43

    def blanket(l):
        l.rect(bx, by - 4, bx + 13, by, BLUE)
        l.hline(bx, bx + 13, by - 2, LBLUE)
        for x in (bx + 3, bx + 9):
            l.vline(x, by - 4, by, LBLUE)
        outline(l)
    bl, s_bl = cels([blanket])

    kx, ky = ch6.BASKET43

    def basket(bed):
        def d(l):
            l.poly([(kx, ky - 6), (kx + 19, ky - 6), (kx + 17, ky), (kx + 2, ky)], YELLOW)
            for x in range(kx + 2, kx + 18, 3):
                l.vline(x, ky - 5, ky - 1, BROWN)
            l.hline(kx + 1, kx + 18, ky - 3, BROWN)
            l.hline(kx, kx + 19, ky - 6, BROWN)
            if bed:
                l.rect(kx + 1, ky - 9, kx + 18, ky - 7, BLUE)
                l.hline(kx + 1, kx + 18, ky - 8, LBLUE)
                l.rect(kx + 15, ky - 7, kx + 19, ky - 4, BLUE)       # a corner hanging over
                l.px(kx + 17, ky - 5, LBLUE)
            outline(l)
        return d
    bas, s_bas = cels([basket(False), basket(True)])

    fx, fy = ch6.FIRE43

    def fire(ph):
        def d(l):
            l.rect(fx, fy - 7, fx + 10, fy, RED)
            for i in range(0, 11):
                h = (2, 5, 3, 6, 4, 7, 3, 5, 6, 2, 4)[(i + ph * 3) % 11]
                l.vline(fx + i, fy - h, fy, LRED)
                if h > 4:
                    l.vline(fx + i, fy - h + 3, fy, YELLOW)
        return d
    fires, s_fire = cels([fire(k) for k in range(3)])

    sx, sy = ch6.STEAM43

    def steam(ph):
        def d(l):
            l.rect(sx, sy - 13, sx + 8, sy, 255)
            for i in range(0, 12, 2):
                x = sx + 2 + int(2.5 * math.sin((i + ph * 2) / 2.0))
                l.px(x, sy - i, WHITE)
                l.px(x + 4, sy - i - 1, LGREY if i % 4 else WHITE)
            l.px(sx, sy - 13, WHITE)
            l.px(sx + 8, sy, WHITE)
        return d
    st, s_st = cels([steam(k) for k in range(3)])

    ox, oy = ch6.BOWL43

    def bowl(full):
        def d(l):
            l.poly([(ox, oy - 3), (ox + 9, oy - 3), (ox + 8, oy), (ox + 1, oy)], WHITE)
            l.hline(ox, ox + 9, oy - 3, BLUE)
            if full:
                l.hline(ox + 2, ox + 7, oy - 4, BROWN)
                l.hline(ox + 3, ox + 6, oy - 5, BROWN)
            outline(l)
            if not full:
                l.px(ox + 4, oy - 5, 255)
        return d
    bowls, s_bowl = cels([bowl(False), bowl(True)])

    px_, py_ = ch6.PHOTO43

    def photo(l):
        l.poly([(px_ + 1, py_ - 3), (px_ + 7, py_ - 3), (px_ + 6, py_), (px_, py_)], WHITE)
        l.hline(px_ + 2, px_ + 5, py_ - 2, LGREY)
        l.hline(px_ + 2, px_ + 4, py_ - 1, BROWN)
        outline(l)
    ph_, s_ph = cels([photo])

    lx, ly = ch6.LAMP43

    def flame(k):
        def d(l):
            l.rect(lx, ly - 8, lx + 1, ly - 4, YELLOW)
            l.px(lx + k, ly - 9, WHITE)
            l.px(lx, ly - 5, WHITE)
            l.px(lx + 1, ly - 10, 255)
        return d
    fl, s_fl = cels([flame(0), flame(1)])

    def kib(l):
        l.rect(80, 80, 81, 80, BROWN)
        l.px(80, 79, YELLOW)
    kb, _ = cels([kib])

    def candle(k):
        def d(l):
            l.rect(80, 80, 81, 84, WHITE)
            l.px(80 + k, 78, YELLOW)
            l.px(80, 79, YELLOW)
            l.px(81, 79, LRED)
            l.px(81, 77, 255)
        return d
    cd, _ = cels([candle(0), candle(1)])
    spots = {"cup": s_cup, "blanket": s_bl, "basket": s_bas, "fire": s_fire, "steam": s_st,
             "bowl": s_bowl, "photo": s_ph, "flame": s_fl}
    return [cups, bl, bas, fires, st, bowls, ph_, fl, kb, cd], spots


# ---------------------------------------------------------------- close-ups
def closeups():
    """The photograph (64 x 58) and the shoe (64 x 44), each in a black
    frame like a picture laid over the screen."""
    # ---- the photo: Doctor Vale, Eli and a puppy at the wheel
    lay = Layer(255)
    x0, y0, w, h = 40, 40, 64, 58
    lay.rect(x0, y0, x0 + w - 1, y0 + h - 1, BLACK)
    lay.rect(x0 + 1, y0 + 1, x0 + w - 2, y0 + h - 2, WHITE)
    ix1, iy1, ix2, iy2 = x0 + 4, y0 + 4, x0 + w - 5, y0 + h - 9
    lay.rect(ix1, iy1, ix2, iy2, LCYAN)
    lay.rect(ix1, iy2 - 9, ix2, iy2, GREEN)
    # the mill's wall and a good part of the wheel behind them
    lay.rect(ix1, iy1, ix1 + 30, iy2 - 10, LGREY)
    lay.hline(ix1, ix1 + 30, iy1 + 12, DGREY)
    lay.hline(ix1 + 4, ix1 + 30, iy1 + 26, DGREY)
    wl = Layer(255)
    wheel(wl, ix1 + 12, iy2 - 22, 22, 36, 0.2)
    m = wl.a != 255
    m[:iy1, :] = False
    m[iy2 - 3:, :] = False
    m[:, :ix1] = False
    m[:, ix2 + 1:] = False
    lay.a[m] = wl.a[m]
    # a tree on the right
    tl = Layer(255)
    tl.ellipse(ix2 - 4, iy1 + 10, 10, 13, GREEN)
    tl.ellipse(ix2 - 8, iy1 + 6, 4, 5, LGREEN)
    tl.rect(ix2 - 5, iy1 + 22, ix2 - 3, iy2 - 9, BROWN)
    m = tl.a != 255
    m[:, ix2 + 1:] = False
    m[:iy1, :] = False
    lay.a[m] = tl.a[m]
    # the two of them, younger; the puppy held between them
    young_vale = ["...hhhhh...", "..hhhhhhh..", "..hhhhhhh..", "..hhssshh..", "..hsssssh..",
                  "..hkssskh..", "...sssss...", "...srrrs...", "....sss...."]
    v_rows = young_vale + VALE_BODY[:13] + VALE_LEGS["stand"]
    e_rows = ELI_HEAD + ELI_BODY + LEGS["stand"]
    fy = iy2 - 2 - len(v_rows) + 1
    put(lay, v_rows, ix1 + 16, fy, dict(CM, t=DGREY, o=BROWN))
    put(lay, e_rows, ix1 + 32, fy, dict(CM, t=DGREY, o=BROWN))
    pup = kit.murphy_pose(9, 0)                  # the puppy, in Eli's arm
    for j, row in enumerate(pup.pix):
        for i, c in enumerate(row):
            if c is not None:
                lay.px(ix1 + 34 + i, fy + 11 + j, c)
    # the white border's foot, a date nobody can read any more
    lay.hline(x0 + 6, x0 + 20, y0 + h - 5, LGREY)
    photo = lay2cel(lay, (x0, y0, x0 + w - 1, y0 + h - 1))

    # ---- the shoe: one piece of kibble on it, and who put it there
    lay = Layer(255)
    w, h = 64, 40
    lay.rect(x0, y0, x0 + w - 1, y0 + h - 1, BLACK)
    lay.rect(x0 + 1, y0 + 1, x0 + w - 2, y0 + h - 2, WHITE)
    lay.rect(x0 + 3, y0 + 3, x0 + w - 4, y0 + h - 4, DGREY)
    fl = y0 + h - 6
    lay.hline(x0 + 3, x0 + w - 4, fl + 1, BLACK)
    sub = Layer(255)
    put(sub, SHOE_BIG, x0 + 31, fl - len(SHOE_BIG) + 1, dict(CM, o=LGREY))
    put(sub, MURPHY_BIG, x0 + 5, fl - len(MURPHY_BIG) + 1, MUR)
    outline(sub)
    m = sub.a != 255
    m[:, :x0 + 3] = False
    m[:, x0 + w - 3:] = False
    lay.a[m] = sub.a[m]
    shoe = lay2cel(lay, (x0, y0, x0 + w - 1, y0 + h - 1))
    return [[photo], [shoe]]


# ------------------------------------------------------------------ smoke
def view_smoke():
    out = []
    for ph in range(4):
        lay = Layer(255)
        lay.px(80, 60, 255)
        lay.px(92, 84, 255)
        for i in range(5):
            y = 84 - ((i * 5 + ph * 5 // 4 * 1) % 25) - ph
            x = 82 + int(3 * math.sin((i + ph) * 1.3)) + (84 - y) // 6
            r = 1 + (84 - y) // 9
            lay.ellipse(x, y, r, max(1, r), LGREY if i % 2 else WHITE)
        out.append(lay2cel(lay, (78, 58, 94, 84)))
    return [out]


# ---------------------------------------------------------- roof and land
def with_tool(cel, pts, left=4, right=4):
    """A figure's cel on a wider canvas with a tool drawn beside it:
    pts = [(x, y, colour)] in the new cel's own coordinates."""
    n = Cel.__new__(Cel)
    n.w, n.h = cel.w + left + right, cel.h
    n.pix = [[None] * left + list(r) + [None] * right for r in cel.pix]
    for x, y, c in pts:
        if 0 <= y < n.h and 0 <= x < n.w:
            n.pix[y][x] = c
    return n


def back_of(name, frame="stand", hat=None):
    """The same figure from behind: the face becomes hair."""
    h, b, legs, tr, sh = PEOPLE[name]
    hair = hat or "k"
    head = [r.replace("s", hair).replace("k", hair).replace("r", hair).replace("l", hair)
            for r in h[:8]] + [h[8]]
    body = [r.replace("w", "g").replace("l", "g").replace("y", "b") for r in b]
    return rows_cel(head + body + legs[frame], {"t": tr, "o": sh})


def line_pts(x1, y1, x2, y2, c):
    n = max(abs(x2 - x1), abs(y2 - y1), 1)
    return [(round(x1 + (x2 - x1) * i / n), round(y1 + (y2 - y1) * i / n), c) for i in range(n + 1)]


def view_roof():
    # kneeling on the slates: head and body, the legs folded under
    h, b, _, _, _ = PEOPLE["young"]
    knees = ["..bbbbbbbbb", "..kkbbbbbkk"]
    base = rows_cel(list(h) + list(b[:9]) + knees)
    k1 = with_tool(base, line_pts(13, 14, 16, 8, BROWN) + [(16, 7, DGREY), (17, 7, DGREY),
                                                        (16, 8, DGREY), (17, 8, DGREY)], 0, 7)
    k2 = with_tool(base, line_pts(13, 15, 17, 18, BROWN) + [(17, 19, DGREY), (18, 19, DGREY),
                                                         (17, 18, DGREY), (18, 18, DGREY)], 0, 7)
    lad = [back_of("farmer", "left", "y"), back_of("farmer", "right", "y")]
    return [[k1, k2], lad]


def view_land():
    w1 = figure("woman")
    hoe_a = line_pts(13, 14, 17, 30, BROWN) + [(16, 31, DGREY), (17, 31, DGREY), (18, 31, DGREY)]
    hoe_b = line_pts(13, 14, 15, 27, BROWN) + [(14, 28, DGREY), (15, 28, DGREY), (16, 28, DGREY)]
    m1 = figure("bald")
    sp_a = line_pts(13, 12, 13, 30, BROWN) + [(12, 31, LGREY), (13, 31, LGREY), (14, 31, LGREY)]
    sp_b = line_pts(13, 9, 13, 26, BROWN) + [(12, 27, LGREY), (13, 27, LGREY), (14, 27, LGREY),
                                             (13, 28, BROWN)]
    return [[with_tool(w1, hoe_a, 0, 8), with_tool(w1, hoe_b, 0, 8)],
            [with_tool(m1, sp_a, 0, 5), with_tool(m1, sp_b, 0, 5)]]


# ----------------------------------------------------------------- sounds
def snd_creak():
    """The wheel takes the weight: a long wooden groan, rising, a knock."""
    notes = [("D2", 6), ("D#2", 4), ("E2", 4), ("F2", 3), ("F#2", 3), ("G2", 2), ("A2", 2),
             ("R", 3), ("C2", 2), ("R", 4), ("E2", 5), ("F2", 4), ("G2", 4), ("A2", 3)]
    ev = [(10, 4 | 3, 9), (10, 4 | 2, 8), (10, 4 | 3, 7), (8, 0, 15), (4, 4 | 1, 2),
          (10, 0, 15), (20, 4 | 3, 8), (20, 4 | 2, 9)]
    return build_sound([tone_voice(notes, 0, 4, vol=3, gap=0), b"\xFF\xFF", b"\xFF\xFF",
                        noise_voice(ev)])


def snd_water():
    ev = [(8, 4 | 0, a) for a in (10, 8, 7, 6, 5, 5, 4, 5, 4, 4, 5, 4, 5, 6, 5, 6, 7, 8, 10, 12)]
    return build_sound([b"\xFF\xFF", b"\xFF\xFF", b"\xFF\xFF", noise_voice(ev)])


def snd_whistle():
    """Two short notes."""
    return build_sound([tone_voice([("E6", 2), ("R", 1), ("A6", 3)], 0, 5, vol=2)])


def snd_end():
    """The end: a slow plain tune, like something hummed at work."""
    mel = [("G4", 2), ("C5", 2), ("E5", 3), ("D5", 1), ("C5", 2), ("A4", 2), ("G4", 4),
           ("A4", 2), ("C5", 2), ("D5", 3), ("E5", 1), ("D5", 4), ("R", 2),
           ("G4", 2), ("C5", 2), ("E5", 3), ("G5", 1), ("F5", 2), ("E5", 2), ("D5", 4),
           ("C5", 2), ("E5", 2), ("D5", 2), ("B4", 2), ("C5", 8)]
    bass = [("C3", 4), ("C3", 4), ("F3", 4), ("C3", 4), ("F3", 4), ("G3", 4), ("G3", 4), ("R", 2),
            ("C3", 4), ("C3", 4), ("F3", 4), ("G3", 4), ("A3", 4), ("G3", 4), ("C3", 8)]
    return build_sound([tone_voice(mel, 0, 12, vol=2), tone_voice(bass, 1, 12, vol=6)])


def snd_hammer():
    ev = [(2, 4 | 1, 1), (10, 0, 15), (2, 4 | 1, 2), (10, 0, 15), (2, 4 | 1, 1), (4, 0, 15)]
    return build_sound([tone_voice([("C4", 1), ("R", 5), ("C4", 1), ("R", 5), ("C4", 1)], 0, 2,
                                   vol=4, gap=0), b"\xFF\xFF", b"\xFF\xFF", noise_voice(ev)])


def build(out_dir, preview_dir=None):
    def save(n, loops):
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            preview_cels([c for l in loops for c in l][:24], f"{preview_dir}/view{n}.png", 3)
    save(150, view_wheel())
    save(151, view_water()[0])
    save(152, view_pitwheel()[0])
    save(153, view_millthings()[0])
    save(154, view_kitchen()[0])
    save(155, closeups())
    save(156, view_murphy())
    save(157, view_seated())
    save(158, view_mitchell90())
    save(159, view_vale())
    save(160, view_ana())
    save(161, view_farmer())
    save(162, view_neighbours())
    save(163, view_smoke())
    save(164, view_roof())
    save(165, view_land())
    for n, fn in ((50, snd_creak), (51, snd_water), (52, snd_whistle), (53, snd_end),
                  (54, snd_hammer)):
        open(f"{out_dir}/sound/{n}.agisound", "wb").write(fn())
