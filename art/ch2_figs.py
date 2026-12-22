"""Blackout, chapter 2: the figures of day 3, drawn by hand, one character a
pixel (no build(): art/ch2.py makes the views and bakes the crowd).

ANA        the nurse of the north harbour: dark hair in a bun, teal scrubs,
           a grey cardigan, a badge on a lanyard, white sneakers, a small
           black portable radio. For other chapters (she returns in ending
           B and the epilogue):
               ana_cel(pose)    pose "stand" (the radio in her hand),
                                "talk" (mouth open), "listen" (the radio at
                                her ear), "plain" (no radio, hands down),
                                "smile" (no radio)
               ANA rows / put(layer, ana_rows(pose), x, top) to bake her
           13 wide, 32 high; position her like any figure (bottom-left).
PEOPLE     tint(BACK / SIDE / FRONT / CHILD, H=, S=, T=, P=, F=): a queue
           of ordinary people in other clothes (side() walks: stride=True)
VOLUNTEER  a man in a yellow vest and a cap (the tanker's tap)
GUNMAN     a small far figure with a rifle (the bridge)
"""
from agi import *          # noqa: F401,F403

CMAP = {"k": BLACK, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED, "m": MAGENTA,
        "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE, "G": LGREEN, "C": LCYAN,
        "R": LRED, "M": LMAGENTA, "y": YELLOW, "w": WHITE}


def check(rows):
    w = len(rows[0])
    assert all(len(r) == w for r in rows), [(j, len(r)) for j, r in enumerate(rows)
                                            if len(r) != w]
    return rows


def cel(rows, swap=None):
    """A Cel from rows; swap = {row number: new row} for an animation cel."""
    rows = list(rows)
    for j, r in (swap or {}).items():
        rows[j] = r
    return Cel(check(rows), CMAP)


def put(v, rows, x0, y0):
    """Paint rows into a picture layer, (x0, y0) = top-left."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in CMAP:
                v.px(x0 + i, y0 + j, CMAP[ch])


def put_base(v, rows, x0, base):
    """The same, (x0, base) = bottom-left like position()."""
    put(v, rows, x0, base - len(rows) + 1)


def flip(rows):
    return [r[::-1] for r in rows]


# ------------------------------------------------------------------- ANA
ANA = check([
    ".....kkk.....",   # 0 the bun
    "....kkkkk....",
    "...kkkkkkk...",   # 2 hair
    "..kkkkkkkkk..",
    "..kkRRRRRkk..",   # 4 forehead
    "..kRkRRRkRk..",   # 5 eyes
    "..kRRRRRRRk..",
    "...RRRrRRR...",   # 7 mouth
    "....RRRRR....",
    ".....RRR.....",   # 9 neck
    "...ddcwcdd...",   # 10 shoulders: cardigan, scrubs, the lanyard
    "..dddcwcddd..",
    ".ddddcwcdddd.",
    ".ddddcccdddd.",
    ".dddcwwwcddd.",   # 14 the badge
    ".dddcwwwcddd.",
    ".dddcccccddd.",
    ".dddcccccddd.",
    ".dddcccccddd.",   # 18
    ".RRdcccccdRR.",   # 19 hands
    ".RR.ccccc.RR.",
    "....ccccc....",   # 21 trousers
    "....cckcc....",
    "....cc.cc....",
    "....cc.cc....",
    "....cc.cc....",
    "....cc.cc....",
    "....cc.cc....",
    "....cc.cc....",
    "....cc.cc....",
    "...www.www...",   # 30 sneakers
    "...www.www...",
])
# the radio in her right hand (the viewer's left), held at her chest
ANA_RADIO = {
    11: ".kdddcwcddd..",
    12: ".kdddcwcdddd.",
    13: ".kdddcccdddd.",
    14: "kkkddwwwcddd.",
    15: "kgkRdwwwcddd.",
    16: "kkkRdcccccdd.",
    17: "kkkddcccccdd.",
    18: ".ddddcccccdd.",
    19: "..ddcccccdRR.",
    20: "....ccccc.RR.",
}
# the radio at her ear, her arm bent up
ANA_EAR = {
    1: ".k..kkkkk....",
    2: ".k.kkkkkkk...",
    3: ".kkkkkkkkkk..",
    4: "kkkkRRRRRkk..",
    5: "kgkRkRRRkRk..",
    6: "kkkRRRRRRRk..",
    7: "kkkRRRrRRR...",
    8: ".RR.RRRRR....",
    9: ".dd..RRR.....",
    10: ".dddccwcdd...",
    11: ".dddccwcddd..",
    12: "..ddccwcdddd.",
    13: "..ddccccdddd.",
    14: "...dcwwwcddd.",
    15: "...dcwwwcddd.",
    16: "...dcccccddd.",
    17: "...dcccccddd.",
    18: "...dcccccddd.",
    19: "...dcccccdRR.",
    20: "....ccccc.RR.",
}
ANA_MOUTH = {7: "...RRRkRRR...", 8: "....RRkRR...."}
ANA_SMILE = {7: "...RrRRRrR...", 8: "....RrrrR...."}


def ana_rows(pose="stand"):
    rows = list(ANA)
    sw = {}
    if pose in ("stand", "talk"):
        sw.update(ANA_RADIO)
    if pose in ("listen", "listen2"):
        sw.update(ANA_EAR)
    if pose == "listen2":
        sw[1] = "k...kkkkk...."
        sw[2] = ".k.kkkkkkk..."
    if pose == "talk":
        sw.update(ANA_MOUTH)
    if pose == "smile":
        sw.update(ANA_SMILE)
    for j, r in sw.items():
        rows[j] = r
    return check(rows)


def ana_cel(pose="stand"):
    """Ana as a Cel: "stand", "talk", "listen", "listen2", "plain", "smile"."""
    return Cel(ana_rows(pose), CMAP)


# ------------------------------------------------------------ the people
# H hair, S skin, T top, t the top's shade, P trousers, F shoes
BACK = check([
    "...HHHHH...",
    "..HHHHHHH..",
    "..HHHHHHH..",
    "..HHHHHHH..",
    "..HHHHHHH..",
    "...HHHHH...",
    "....SSS....",
    "..TTTTTTT..",
    ".TTTTTTTTT.",
    ".TTTTTTTTT.",
    "TTTTTTTTTTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "SS.TTTTT.SS",
    "SS.PPPPP.SS",
    "...PPPPP...",
    "...PPkPP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "..FFF.FFF..",
    "..FFF.FFF..",
])
SIDE = check([
    "...HHHHH...",
    "..HHHHHHH..",
    "..HHHHSSS..",
    "..HHHSSkS..",
    "..HHSSSSSS.",
    "...HSSSSS..",
    "....SSSS...",
    ".....SS....",
    "...TTTTT...",
    "..TTTTTTT..",
    "..TTTTTTT..",
    "..TTtTTTT..",
    "..TTtTTTT..",
    "..TTtTTTT..",
    "..TTtTTTT..",
    "..TTtTTTT..",
    "..TTtTTTT..",
    "..TTSSTTT..",
    "...PSSPP...",
    "...PPPPP...",
    "...PPPPP...",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...PPPP....",
    "...FFFFF...",
    "...FFFFFF..",
])
STRIDE = {
    21: "...PPPPP...",
    22: "..PPP.PPP..",
    23: "..PPP.PPP..",
    24: "..PP...PP..",
    25: ".PPP...PPP.",
    26: ".PP.....PP.",
    27: ".PP.....PP.",
    28: ".PP.....PP.",
    29: ".PP.....PP.",
    30: ".FFF....FFF",
    31: ".FFFF...FFF",
}
FRONT = check([
    "...HHHHH...",
    "..HHHHHHH..",
    "..HHHHHHH..",
    "..HSSSSSH..",
    "..SkSSSkS..",
    "..SSSSSSS..",
    "...SSkSS...",
    "....SSS....",
    "..TTTTTTT..",
    ".TTTTTTTTT.",
    ".TTTTTTTTT.",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "TTtTTTTTtTT",
    "SS.TTTTT.SS",
    "SS.PPPPP.SS",
    "...PPPPP...",
    "...PPkPP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "...PP.PP...",
    "..FFF.FFF..",
    "..FFF.FFF..",
])
CHILD = check([
    "..HHHHH..",
    ".HHHHHHH.",
    ".HSSSSSH.",
    ".SkSSSkS.",
    ".SSSSSSS.",
    "..SSkSS..",
    "...SSS...",
    ".TTTTTTT.",
    "TTTTTTTTT",
    "TtTTTTTtT",
    "TtTTTTTtT",
    "TtTTTTTtT",
    "S.TTTTT.S",
    "..PPPPP..",
    "..PPkPP..",
    "..PP.PP..",
    "..PP.PP..",
    "..PP.PP..",
    "..PP.PP..",
    ".FFF.FFF.",
])
CHILD_SIDE = check([
    "..HHHHH..",
    ".HHHHHHH.",
    ".HHHSSS..",
    ".HHSSkS..",
    ".HHSSSSS.",
    "..HSSSS..",
    "...SSS...",
    "..TTTTT..",
    ".TTTTTTT.",
    ".TTtTTTT.",
    ".TTtTTTT.",
    ".TTtTTTT.",
    ".TTSSTT..",
    "..PPPP...",
    "..PPPP...",
    "..PPPP...",
    "..PPPP...",
    "..PPPP...",
    "..PPPP...",
    "..FFFFF..",
])
CHILD_STRIDE = {
    14: "..PPPPP..",
    15: ".PPP.PP..",
    16: ".PP..PPP.",
    17: ".PP...PP.",
    18: ".PP...PP.",
    19: ".FFF..FFF",
}


def tint(rows, H="k", S="R", T="b", t=None, P="d", F="k", swap=None):
    """A template in somebody's own colours (letters of CMAP)."""
    rows = list(rows)
    for j, r in (swap or {}).items():
        rows[j] = r
    tr = {"H": H, "S": S, "T": T, "t": t or T, "P": P, "F": F}
    return ["".join(tr.get(ch, ch) for ch in r) for r in check(rows)]


def side(stride=False, child=False, **kw):
    if child:
        return tint(CHILD_SIDE, swap=CHILD_STRIDE if stride else None, **kw)
    return tint(SIDE, swap=STRIDE if stride else None, **kw)


# things people carry: put() them beside a figure
JERRYCAN = ["..kkk..", ".kBBBk.", "kBBBBBk", "kBBwBBk", "kBBwBBk", "kBBBBBk", "kkkkkkk"]
BUCKET = [".k...k.", "k.kkk.k", "kllllk.", "klllk..", ".kllk..", ".kkk..."]
BOTTLES = ["C.C", "CCC", "CCC", "CCC"]

# ---------------------------------------------------------- the volunteer
VOLUNTEER = check([
    "...rrrrr...",   # 0 a cap
    "..rrrrrrr..",
    ".rrrrrrrrr.",
    "..kRRRRRk..",
    "..RkRRRkR..",
    "..RRRRRRR..",
    "...RnnnR...",   # 6 a moustache
    "....RRR....",
    "..yywwwyy..",   # 8 the vest over a white shirt
    ".yyywwwyyy.",
    ".yyylwlyyy.",
    "wyyylllyyyw",
    "wyyyyyyyyyw",
    "wylllllllyw",   # 13 the reflecting band
    "wyyyyyyyyyw",
    "wyyyyyyyyyw",
    "wyyyyyyyyyw",
    "RR.yyyyy.RR",
    "RR.bbbbb.RR",
    "...bbbbb...",
    "...bbkbb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "...bb.bb...",
    "..kkk.kkk..",
    "..kkk.kkk..",
])
# his arm up: "back of the line"
VOL_ARM = {
    8: "..yywwwyyRR",
    9: ".yyywwwyyRR",
    10: ".yyylwlyyww",
    11: "wyyylllyyww",
    12: "wyyyyyyyyy.",
    13: "wyllllllly.",
    14: "wyyyyyyyyy.",
    15: "wyyyyyyyyy.",
    16: "wyyyyyyyyy.",
    17: "RR.yyyyy...",
    18: "RR.bbbbb...",
}

# ------------------------------------------------------------- the gunmen
# far away on the bridge: black against the evening sky, 7 x 15
GUNMAN = check([
    "..kk...",
    "..kk...",
    ".kkkk.k",
    ".kkkkk.",
    ".kkkk..",
    "kkkk...",
    ".kkk...",
    ".kkk...",
    ".kkk...",
    ".k.k...",
    ".k.k...",
    ".k.k...",
    ".k.k...",
    ".k.k...",
    "kk.kk..",
])
GUNMAN2 = check([
    "...kk..",
    "...kk..",
    "..kkkk.",
    "kkkkkk.",
    "..kkkk.",
    "..kkk..",
    "..kkk..",
    "..kkk..",
    "..kkk..",
    "..k.k..",
    "..k.k..",
    "..k.k..",
    "..k.k..",
    "..k.k..",
    ".kk.kk.",
])
