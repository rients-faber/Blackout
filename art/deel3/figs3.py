"""GGW 3, round 39 (author: "Figuren opknappen"): the figures that were
still built from rectangles and lines, drawn by hand, one character a
pixel: Inspector KRILL (view 30), MAXIMILIAN GLOAT (view 31 loop 3, view
36 loop 6, view 37 loops 5/6), SKEEVO BRINKS (view 28 loops 4-8) and the
R.I.P. picture (view 85). Same cel sizes and spots as before, so the logic
does not change. ON since the author approved it (v0.45).

Hooks: haggle.krill / gloat, gibbon.gloat_stand, croak.skeevo,
death.portrait call these when ON.
"""

from agi import *                                    # noqa: F401,F403

ON = True

CMAP = {"h": BROWN, "k": BLACK, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED, "m": MAGENTA,
        "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE, "G": LGREEN, "C": LCYAN,
        "R": LRED, "M": LMAGENTA, "y": YELLOW, "w": WHITE}


def put(v, rows, x0, y0):
    """Paint ASCII rows on a layer; '.' and unknown characters are skipped."""
    w = max(len(r) for r in rows)
    for j, row in enumerate(rows):
        assert len(row) == w, (j, row, len(row), w)
        for i, ch in enumerate(row):
            if ch in CMAP:
                v.px(x0 + i, y0 + j, CMAP[ch])


# ------------------------------------------------------ INSPECTOR KRILL
# Glimmorian: blue-green skin, a tall green crest, big black eyes, a face
# like a closed door; a dark blue uniform coat, gold epaulettes, buttons
# polished till they hurt, gold cuffs, boots.
KRILL_HEAD = [
    "........kk.....",
    ".......kGGk....",
    "......kGgkk....",
    "......kGGk.....",
    "......kggk.....",
    "......kGGk.....",
    "......kggk.....",
    ".....kkGGkk....",
    "....kkkkkkk....",
    "...kCCCCccck...",
    "...kCCccccck...",
    "...kkkkckkkk...",
    "...kwkkckwkk...",
    "...kkkkckkkk...",
    "...kccccccck...",
    "....kckkkck....",
    ".....kccck.....",
    "......kck......",
]
KRILL_BODY = [
    "..yyykkbkkyyy..",
    "kbkBbbykybbbkbk",
    "kbkBbbbkbbbbkbk",
    "kbkBbbykybbbkbk",
    "kbkBbbbkbbbbkbk",
    "kbkBbbykybbbkbk",
    "kbkBbbbkbbbbkbk",
    "kbkkkkkykkkkkbk",
    "kbkBbbbkbbbbkbk",
    "kykBbbbkbbbbkyk",
    "kckBbbbkbbbbkck",
    ".kkBbbbkbbbbkk.",
    "..kkkkkkkkkkk..",
    "....kbk.kbk....",
    "....kbk.kbk....",
    "....kbk.kbk....",
    "....kbk.kbk....",
    "....kbk.kbk....",
    "...kkkk.kkkk...",
    "..kkkkk.kkkkk..",
]
KRILL_SIDE_HEAD = [
    ".....kk........",
    "....kGGk.......",
    "....kkgGk......",
    ".....kGGk......",
    ".....kggk......",
    ".....kGGk......",
    ".....kggk......",
    "....kkGGkk.....",
    "....kkkkkkk....",
    "...kCCCCccck...",
    "...kCCccccck...",
    "...kccckkkkk...",
    "...kccckkwkkk..",
    "...kccckkkkck..",
    "...kccccccck...",
    "....kccckkk....",
    ".....kccck.....",
    "......kck......",
]
KRILL_SIDE_BODY = [
    ".....kkbkyy....",
    "....kbbbbbyk...",
    "....kbbbbbbk...",
    "....kbbbbybk...",
    "....kbbbbbbk...",
    "....kbbbbybk...",
    "....kbbbbbbk...",
    "....kkkkkkyk...",
    "....kbbbbbbk...",
    "....kbbbbbbk...",
    "....kbbbbbbk...",
    "....kbbbbbbk...",
    "....kkkkkkkk...",
]


def krill(v, cx, base, pose="front", k=0):
    """Same call as haggle.krill: front (15 x 38, cx 7), walk (side, 2
    cels), booth (head and shoulders, 17 x 25, cx 8, k = talking)."""
    if pose == "booth":
        x0 = cx - 7
        top = base - 35
        put(v, KRILL_HEAD, x0, top)
        put(v, ["..yyykkbkkyyy..",
                ".kkBbbykybbbkk.",
                "kbBBbbbkbbbbbbk",
                "kbBbbbykybbbbbk",
                "kbBbbbbkbbbbbbk",
                "kbBbbbykybbbbbk",
                "kbBbbbbkbbbbbbk"], x0, top + 18)
        if k:                                        # talking
            put(v, ["kkk", "kRk", "kkk"], x0 + 6, top + 14)
        return
    top = base - 37
    x0 = cx - 7
    if pose == "front":
        put(v, KRILL_HEAD, x0, top)
        put(v, KRILL_BODY, x0, top + 18)
        v.rect(x0 + 13, top + 29, x0 + 14, top + 30, BROWN)     # his rubber stamp
        v.hline(x0 + 12, x0 + 14, top + 31, RED)
        return
    put(v, KRILL_SIDE_HEAD, x0, top)
    put(v, KRILL_SIDE_BODY, x0, top + 18)
    if k == 0:                                       # striding, the arm forward
        put(v, ["kbk..", "kbk..", "kbk..", ".kbk.", ".kbk.", ".kbk.", "..kbk",
                "..kyk", "..kck"], x0 + 6, top + 20)
        put(v, [".....kbkbk.....",
                "....kbk.kbk....",
                "....kbk..kbk...",
                "...kbk...kbk...",
                "...kbk....kbk..",
                "..kkkk....kkkk.",
                "..kkkkk...kkkkk"], x0, top + 31)
    else:                                            # legs together, the arm down
        put(v, ["kbk", "kbk", "kbk", "kbk", "kbk", "kbk", "kbk", "kyk", "kck"],
            x0 + 6, top + 20)
        put(v, ["......kbbk.....",
                "......kbbk.....",
                "......kbbk.....",
                "......kbbk.....",
                "......kbbk.....",
                "......kkkkk....",
                "......kkkkkk..."], x0, top + 31)


# ------------------------------------------------------ MAXIMILIAN GLOAT
# The Collector: a pale egg of a head, little gold spectacles, a thin
# curled moustache, a purple velvet coat with a white fur collar and hem,
# a gold chain with a ruby, his hands folded on his belly, short legs,
# buckled shoes.
GLOAT_HEAD = [
    "...........kkk...........",
    "..........kwwwk..........",
    ".........kwwwwwk.........",
    ".........kwwwwlk.........",
    "........kwwwwwwlk........",
    "........kyyywyyyk........",
    "........kykyyykyk........",
    "......k.kyyywyyyk.k......",
    ".......kkwwwlwwlkk.......",
    "........kkkkwkkkk........",
    "........kwwwRwwlk........",
    ".........kwwwwlk.........",
]
GLOAT_BODY = [
    "......kkkkkkkkkkkkk......",
    ".....kwwlwwwwwwwlwwk.....",
    "....kwlwwwwlwwwlwwwwk....",
    ".....kmmymmmmmmmymmk.....",
    "....kMmkmymmmmmymkMmk....",
    "....kMmmkmymmmymkMmmk....",
    "...kmkMmmkmymymkMmmkmk...",
    "...kmmkMmmkmRmkMmmkmmk...",
    "..kmmmmkMmmkkkMmmkmmmmk..",
    "..kmmmmmkwwwkwwwkmmmmmk..",
    "..kmmmmmkwwwwwwwkmmmmmk..",
    ".kMmmmmmmkkkkkkkmmmmmmmk.",
    ".kMmmmmmmmmmymmmmmmmmmmk.",
    ".kMmmmmmmmmmymmmmmmmmmmk.",
    ".kwwlwwwwlwwwwwlwwwwlwwk.",
    "..kkkkkkkkkkkkkkkkkkkkk..",
]
GLOAT_TALK = [                                       # his right arm goes up
    "......kkkkkkkkkkkkk......",
    ".....kwwlwwwwwwwlwwkkMmk.",
    "....kwlwwwwlwwwlwwwwkMmk.",
    ".....kmmymmmmmmmymmkMmk..",
    "....kMmkmymmmmmymmmkMk...",
    "....kMmmkmymmmymmmmkk....",
    "...kmkMmmkmymymmmmmmk....",
    "...kmmkMmmkmRmmmmmmmmk...",
    "..kmmmmkMmmkkmmmmmmmmmk..",
    "..kmmmmmkwwwkmmmmmmmmmk..",
    "..kmmmmmkwwwkmmmmmmmmmk..",
    ".kMmmmmmmkkkmmmmmmmmmmmk.",
] + GLOAT_BODY[12:]
_LEG_L = [".......kddk.", ".......kddk.", ".....kkkkkk.", "....kkykkkk."]
_LEG_R = ["..kddk.......", "..kddk.......", "..kkkkkk.....", "..kkkkykk...."]


def _legs(walk):
    le, ri = _LEG_L, _LEG_R
    if walk == 0:                                    # the right foot lifted
        ri = [ri[0], ri[2], ri[3], "." * 13]
    elif walk == 1:
        le = [le[0], le[2], le[3], "." * 12]
    return [a + b for a, b in zip(le, ri)]


def _arm(v, ax, y0, hand, paddle=False):
    """Gloat's raised forearm: the hand at row `hand`, a pointing finger or
    his bidding paddle above it."""
    for y in range(hand + 3, 13):
        put(v, ["kMmk"], ax, y0 + y)
    put(v, [".kk.", "kwwk", "kwwk", "kkkk"], ax, y0 + hand - 1)
    if paddle:
        put(v, ["kkkkkk", "kwwwwk", "kwrrwk", "kwwwwk", "kkkkkk", "..knk.",
                "..knk."], ax - 2, y0 + hand - 7)
    else:
        put(v, [".k.", "kwk", "kwk"], ax + 1, y0 + hand - 3)


def _gloat(v, x0, y0, k=0, walk=None):
    put(v, GLOAT_HEAD + (GLOAT_TALK if k else GLOAT_BODY) + _legs(walk), x0, y0)
    if k:
        put(v, ["RR"], x0 + 12, y0 + 10)
        _arm(v, x0 + 20, y0, 8)


def gloat_stand(v, cx, base, k, walk=None):
    """Same call as gibbon.gloat_stand (25 x 32, cx 12): k = talking, a
    finger up; walk 0/1 = his little steps."""
    _gloat(v, cx - 12, base - 31, k, walk)


CHAIR = (["." * 23] * 2 + [
    "...kkkkkkkkkkkkkkkkk...",
    "..kyyyyyyyyyyyyyyyyyk..",
    ".kyyrrrrrrrrrrrrrrryyk."] +
    [".kyrrrrrrrrrrrrrrrrryk."] * 14 +
    ["kkkkrrrrrrrrrrrrrrrkkkk"] +
    ["kyykrrrrrrrrrrrrrrrkyyk"] * 4 + [
    "kkkkkkkkkkkkkkkkkkkkkkk",
    "kyyyyyyyyyyyyyyyyyyyyyk",
    "knnnnnnnnnnnnnnnnnnnnnk",
    "kkkkkkkkkkkkkkkkkkkkkkk",
    "kyyk...............kyyk",
    "kynk...............kynk",
    "kynk...............kynk",
    "kkkk...............kkkk"])
CHAIR_ARM = ["kkkk", "kyyk", "kyyk", "kynk", "kynk"]
GLOAT_LAP = [
    "kMmmmmmymmmmmmk",
    "kMmmmmmymmmmmmk",
    "kwwlwwwlwwwlwwk",
    "kkkkkkkkkkkkkkk",
    "..kddk...kddk..",
    "kkykkk...kkkykk",
]


def gloat(v, cx, base, k):
    """Same call as haggle.gloat: Gloat in his gold armchair (23 x 32, cx
    11), the bidding paddle up (k) or down. His shoes don't reach the
    floor."""
    x0, y0 = cx - 11, base - 31
    put(v, CHAIR, x0, y0)
    put(v, GLOAT_HEAD + GLOAT_TALK[:11], x0 - 1, y0 + 1)
    _arm(v, x0 + 19, y0 + 1, 7 if k else 11, paddle=True)
    put(v, CHAIR_ARM, x0, y0 + 19)
    put(v, CHAIR_ARM, x0 + 19, y0 + 19)
    put(v, GLOAT_LAP, x0 + 4, y0 + 24)


# -------------------------------------------------------- SKEEVO BRINKS
# The poacher: long and thin, grey skin, a long chin with stubble, beady
# eyes, a floppy brown hat, waders up to his armpits on braces over a dark
# shirt, black boots.
SKEEVO_SIDE = [                                      # facing right, 20 wide
    ".......kkkkkk.......",
    "......knnnnnnk......",
    "......knnnnnnk......",
    "......kddddddk......",
    "...kkkknnnnnnkkkk...",
    "..knnnnnnnnnnnnnnk..",
    "..kkkkkkkkkkkkknnk..",
    "......klllllllkkk...",
    "......kllllkllk.....",
    "......kllllllllk....",
    "......klllllllk.....",
    "......kllllkkk......",
    "......kldllllk......",
    ".......kddlllk......",
    ".......kllkkk.......",
    ".......kllk.........",
    "......kkddkk........",
    "......kddndk........",
    "......kddndk........",
] + ["......knnnnk........"] * 8
SKEEVO_FRONT = [                                     # the hat over his eyes
    "........kkkkkkkk........",
    ".......knnnnnnnnk.......",
    ".......kddddddddk.......",
    "....kkkknnnnnnnnkkkk....",
    "...knnnnnnnnnnnnnnnnk...",
    "...kkkkkkkkkkkkkkkkkk...",
    ".........kllllllk.......",
    ".........kllkkllk.......",
    ".........kldkkdlk.......",
    "..........kldllk........",
    "..........kllllk........",
    "...........kllk.........",
    "........kkkkllkkkk......",
    "........kdnddddndk......",
    "........kdnddddndk......",
] + ["........knnnnnnnnk......"] * 7 + [
    "........knnnkknnnk......"] + ["........knnk..knnk......"] * 11 + [
    "......kkkkkk..kkkkkk....",
    "......kkkkkk..kkkkkk....",
]
SANDWICH = ["kkkkkk", "kwwwwk", "kyyyyk", "kkkkkk"]


def _line(x0, y0, x1, y1):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n))
            for i in range(n + 1)]


def _limb(v, pts, col, hand=None):
    """A thin limb along the points, two pixels of colour between black
    edges; the last two steps are the hand."""
    segs = []
    for a, b in zip(pts, pts[1:]):
        steep = abs(b[1] - a[1]) >= abs(b[0] - a[0])
        segs += [(x, y, steep) for x, y in _line(*a, *b)]
    for x, y, steep in segs:
        for d in (-1, 0, 1, 2):
            v.px(x + (d if steep else 0), y + (0 if steep else d), BLACK)
    x, y, steep = segs[-1]
    for d in (0, 1):                                 # a cap over the hand
        v.px(x + (d if steep else 2), y + (d if not steep else -1), BLACK)
    for i, (x, y, steep) in enumerate(segs):
        c = hand if hand is not None and i >= len(segs) - 2 else col
        for d in (0, 1):
            v.px(x + (d if steep else 0), y + (0 if steep else d), c)


def skeevo(v, cx, base, pose, k=0):
    """Same call as croak.skeevo. sit (24 x 34, cx 10): on a crate with his
    sandwich; walk (20 x 46, cx 10): from the side, facing right; plum (24 x
    64, cx 12): the hat pulled over his eyes, the arms flailing (Plum is
    pasted on top by croak.view_people); wet (24 x 34, cx 12, base 46):
    up to his chest in the water, facing left."""
    if pose == "walk":
        x0, y0 = cx - 10, base - 45
        if k == 0:                                   # striding
            for back in (True, False):
                for j in range(16):
                    dx = -round(j * 4 / 15) if back else round(j * 5 / 15)
                    put(v, ["knnk"], x0 + 7 + dx, y0 + 27 + j)
                bx = x0 + 7 + (-4 if back else 5)
                put(v, ["kkkk..", "kkkkk.", "kkkkkk"], bx, y0 + 43)
            put(v, SKEEVO_SIDE, x0, y0)
            _limb(v, [(x0 + 9, y0 + 18), (x0 + 12, y0 + 25)], DGREY, LGREY)
        else:
            put(v, SKEEVO_SIDE, x0, y0)
            put(v, ["......knnnnk........"] * 6 + ["......knnknk........"] * 4 +
                ["......knkknk........"] * 6 + [
                "......kkkkkk........",
                "......kkkkkkkk......",
                "......kkkkkkkkk....."], x0, y0 + 27)
            _limb(v, [(x0 + 9, y0 + 18), (x0 + 8, y0 + 26)], DGREY, LGREY)
    elif pose == "sit":
        x0, y0 = cx - 10, base - 33
        put(v, ["kkkkkkkkkkkkk", "knnnnnnnnnnnk", "knnnnnnnnnnnk", "kkkkkkkkkkkkk",
                "knnnnnnnnnnnk", "knnnnnnnnnnnk", "kkkkkkkkkkkkk"], x0 + 1, y0 + 27)
        put(v, ["kkkkkkkkkkk", "nnnnnnnnnnk", "nnnnnnnnnnk", "kkkkkknnnnk"],
            x0 + 9, y0 + 23)                         # the thigh
        put(v, ["knnnnk.."] * 5 + ["kkkkkkk.", "kkkkkkkk", "kkkkkkkk"], x0 + 14, y0 + 26)
        put(v, SKEEVO_SIDE[:26], x0, y0)
        put(v, ["nnnn"] * 2, x0 + 7, y0 + 24)
        if k == 0:                                   # a bite
            _limb(v, [(x0 + 9, y0 + 18), (x0 + 12, y0 + 21), (x0 + 15, y0 + 15)],
                  DGREY, LGREY)
            put(v, SANDWICH, x0 + 14, y0 + 11)
        else:
            _limb(v, [(x0 + 9, y0 + 18), (x0 + 12, y0 + 21), (x0 + 16, y0 + 20)],
                  DGREY, LGREY)
            put(v, SANDWICH, x0 + 15, y0 + 16)
    elif pose == "plum":
        x0, y0 = cx - 12, base - 35
        put(v, SKEEVO_FRONT, x0, y0)
        _limb(v, [(x0 + 8, y0 + 14), (x0 + 4, y0 + 12), (x0 + 1, y0 + 8 + 4 * k)],
              DGREY, LGREY)
        _limb(v, [(x0 + 17, y0 + 14), (x0 + 21, y0 + 12), (x0 + 22, y0 + 12 - 4 * k)],
              DGREY, LGREY)
    else:                                            # wet
        x0, y0 = cx - 10, base - 46 + 8
        put(v, [r[::-1] for r in SKEEVO_SIDE[:24]], x0, y0)
        _limb(v, [(x0 + 8, y0 + 18), (x0 + 3, y0 + 12), (x0 + 1, y0 + 4 + 5 * k)],
              DGREY, LGREY)
        _limb(v, [(x0 + 13, y0 + 18), (x0 + 18, y0 + 13), (x0 + 20, y0 + 9 - 5 * k)],
              DGREY, LGREY)


# ----------------------------------------------------- the R.I.P. picture
# View 85, shown beside every death message: a framed night scene, a
# tombstone, and Stanley's own ghost (his hair, his face, a halo) looking
# rather surprised.
GHOST = [
    "...yyyyyyy...",
    "..y.......y..",
    "...yyyyyyy...",
    ".............",
    "....hhhhh....",
    "...hhhhhhhh..",
    "..hhhhhhhhhh.",
    "..hhhwhhhhh..",
    "..hwwwwwwwh..",
    "..hwkwwwkwh..",
    "...wwwwwww...",
    "....wwkww....",
    ".....www.....",
    "...CCCCCCc...",
    "C.CCCCCCCCc.C",
    "CCCCwCCCCCCcC",
    ".CCCCCCCCCcc.",
    "..CCwCCCCCc..",
    "..CCwCCCCCc..",
    "..CCCCCCCCc..",
    "...CCCCCCc...",
    "...CCCCCCc...",
    "....CCCCc....",
    ".....CCCc....",
    "......CCc....",
    ".......Cc....",
]
STONE = [
    "...kkkkkkkkk..",
    "..kwllllllldk.",
    ".kwllllllllldk",
    ".kwllllllllldk",
    ".kwkkllklkkldk",
    ".kwklklklklkdk",
    ".kwkkllklkkldk",
    ".kwklklklklldk",
    ".kwklklklklldk",
    ".kwllllllllldk",
    ".kwllllllllldk",
    ".kwlllldlllldk",
    ".kwllllldllldk",
    ".kwllllllllldk",
]


def rip(v):
    """The death picture, 34 x 46."""
    v.rect(0, 0, 33, 45, BLACK)
    v.rect(1, 1, 32, 44, WHITE)
    v.rect(3, 3, 30, 42, BLACK)
    v.rect(4, 4, 29, 41, BLUE)
    for x, y in ((12, 6), (26, 7), (22, 13), (6, 18), (27, 21), (8, 26), (24, 27)):
        v.px(x, y, WHITE)
    put(v, [".yy.", "yy..", "yy..", "yy..", ".yy."], 5, 7)        # the moon
    put(v, ["..k...k", "k..k.k.", ".k.kk..", "..kk...", "...k..k", "...kkk.",
            "...k...", "...k...", "...k...", "...k...", "...k...", "..kk..."],
        23, 24)                                                  # a bare tree
    v.rect(4, 36, 29, 41, GREEN)
    put(v, ["....gggggggggggggggg....", "..gggggggggggggggggggg.."], 5, 34)
    for x, y in ((6, 38), (9, 40), (26, 39), (21, 40), (28, 37)):
        v.px(x, y, LGREEN)
        v.px(x, y - 1, LGREEN)
    put(v, GHOST, 10, 5)
    put(v, STONE, 10, 26)
    put(v, [".r.", "ryr", ".r.", ".G.", ".G."], 6, 33)           # a flower


def rip_cel():
    import haggle
    return haggle.lay_cel(rip, 34, 46)
