"""BLACKOUT: the two heroes. Mitchell (35, messy brown hair, light stubble,
a slight slouch) and Murphy (a small wire-haired terrier, black saddle, tan
legs and face, red bandana). Drawn from scratch for this game.

How they are drawn: every figure is put together from PARTS on a little
canvas (Fig): a part is a piece of ASCII art (one letter a pixel, the
letters of CMAP) or a "capsule" (a limb from joint to joint, measured in
real proportions: an AGI pixel is twice as wide as tall). Every part gets
a black outline as it is stamped, so a near arm or leg is outlined against
what lies behind it. The walk cycles are worked out from joint positions.

VIEW 0, 1, 2: Mitchell walking, mitchell_loops(view)
  view 0  the morning of day 1: purple T-shirt, checked pajama pants,
          yellow slippers
  view 1  day clothes: grey-green jacket, jeans, white sneakers, an old
          brown backpack (seen from the side and the back)
  view 2  day clothes, Murphy against his chest in a sling of silver
          emergency blanket (Murphy's head shows; both arms hold him)
  loops   0 right (8 cels, 15 x 33), 1 left (the mirror of 0), 2 front
          (4 cels, 11 x 33), 3 back (6 cels, 11 x 33). Feet on the bottom
          row. Cel 0 of every loop is the calmest one (feet together): use
          it for a standing Mitchell.

VIEW 72: Mitchell's poses, mitchell_poses()
  0  kneeling on one knee, facing right, a hand out to a dog (2 cels,
     17 x 25)
  1  sitting on the floor, his back against a door on his LEFT, knees up,
     head down (2 cels: breathing, 17 x 18)
  2  rowing, seated, facing right (4 cels: reach, pull, finish, recover;
     18 x 19; the bottom row is the seat and his heels; his fists are
     empty: the oars belong to the room)
  3  asleep, lying on his back, head left (2 cels: breathing, 24 x 10)
  4  whistling, front (2 cels, 15 x 33: Mitchell stands in the left 11
     columns exactly like view 1 loop 2 cel 0; cel 1 has two little notes
     to the right of his head)
  5  working a pump handle / a lever, facing right (4 cels: up, middle,
     down, middle; 17 x 33; hands empty: the handle belongs to the room)
  6  day 90, standing, front: worn clothes, a real beard, longer hair
     (2 cels: breathing, 11 x 33)
  7  day 90, walking right (8 cels, 15 x 33). It is ONE loop: for walking
     left mirror it yourself (day90_loops() gives all four loops).

VIEW 74: Murphy walking, murphy_walk()
  loops   0 right (4 cels, 14 x 11), 1 left (mirror), 2 front (4 cels,
          7 x 11), 3 back (4 cels, 7 x 11). Paws on the bottom row. From
          the side his head is the right 6 columns (nose at the right
          edge, 4 rows from the top), the red bandana sits at his neck
          (columns 7-8, rows 4-5 from the top), the tail stands up at
          the left. His saddle is dark grey with a black outline, so he
          also shows against a dark floor.

VIEW 73: Murphy's poses, murphy_poses()  (all facing right unless said)
  0  sitting, tail wagging (3 cels, 11 x 11)
  1  asleep, curled up (2 cels: breathing, 13 x 7)
  2  sniffing / digging, nose on the ground (4 cels, 13 x 9)
  3  sitting with his head down, very still (1 cel, 11 x 9)
  4  pulling a strap with his teeth, facing LEFT, braced (3 cels, 15 x 9;
     his mouth is at the left edge, 3-4 rows above the paws; the strap
     belongs to the room)
  5  sitting upright in the bow of a boat, ears blown back (2 cels,
     11 x 11)
  6  eating, head down, tail wagging (3 cels, 14 x 9; no bowl in the
     cel: his nose is at the right edge on the bottom rows, put the bowl
     there)
  7  limping walk right, the near front paw held up (4 cels, 14 x 11)
  8  jumping up, happy (3 cels: crouch, up on his hind legs, in the air;
     14 x 16, bottom-aligned)
  9  puppy Murphy sitting, for the photograph (1 cel, 8 x 8)

Letters: k black  b blue  g green  c cyan  r red  m magenta  n brown
l light grey  d dark grey  B light blue  G light green  C light cyan
R light red (skin)  M light magenta  y yellow  w white  K Murphy's saddle
(dark grey)
"""
import math
from agi import *          # noqa: F401,F403

CMAP = {"k": BLACK, "K": DGREY, "b": BLUE, "g": GREEN, "c": CYAN, "r": RED,
        "m": MAGENTA, "n": BROWN, "l": LGREY, "d": DGREY, "B": LBLUE,
        "G": LGREEN, "C": LCYAN, "R": LRED, "M": LMAGENTA, "y": YELLOW,
        "w": WHITE}


# ------------------------------------------------------------------ canvas
class Fig:
    """A little canvas of letters. Parts are stamped back to front; each
    gets a black outline (halo) over whatever is already there."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.a = [["."] * w for _ in range(h)]

    def part(self, px, halo=True):
        if halo:
            for (x, y) in px:
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if (nx, ny) not in px and 0 <= nx < self.w and 0 <= ny < self.h:
                        self.a[ny][nx] = "k"
        for (x, y), ch in px.items():
            if 0 <= x < self.w and 0 <= y < self.h:
                self.a[y][x] = ch

    def art(self, rows, x0, y0, halo=True, shear=0.0):
        """ASCII rows, top-left at (x0, y0). shear: the top row is shifted
        this many pixels to the right, the bottom row not at all."""
        px = {}
        n = len(rows)
        for j, row in enumerate(rows):
            dx = round(shear * (n - 1 - j) / max(1, n - 1)) if shear else 0
            for i, ch in enumerate(row):
                if ch not in ". ":
                    px[(x0 + i + dx, y0 + j)] = ch
        self.part(px, halo)

    def capsule(self, p0, p1, r, col, halo=True):
        """A limb from p0 to p1 (pixel coordinates, floats; x counts wide
        pixels), r = half its thickness in screen units (1 row = 1 unit, 1
        pixel = 2 units). col: a letter, or f(t, c) with t = units along
        the limb and c = units across it."""
        ax, ay, bx, by = p0[0] * 2, p0[1], p1[0] * 2, p1[1]
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy
        L = math.sqrt(L2) or 1.0
        px = {}
        for y in range(self.h):
            for x in range(self.w):
                qx, qy = 2 * x + 1 - ax, y + 0.5 - ay
                t = 0.0 if L2 == 0 else max(0.0, min(1.0, (qx * dx + qy * dy) / L2))
                ex, ey = qx - t * dx, qy - t * dy
                if ex * ex + ey * ey <= r * r:
                    if callable(col):
                        cross = (qx * dy - qy * dx) / L
                        px[(x, y)] = col(t * L, cross)
                    else:
                        px[(x, y)] = col
        self.part(px, halo)

    def px(self, x, y, ch):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.a[y][x] = ch

    def rows(self):
        return ["".join(r) for r in self.a]

    def cel(self):
        return Cel(self.rows(), CMAP)


def _crop(cels, bottom=True):
    """Crop a list of Cels to one common box (so an animation stays put)."""
    x0 = min(i for c in cels for r in c.pix for i, p in enumerate(r) if p is not None)
    x1 = max(i for c in cels for r in c.pix for i, p in enumerate(r) if p is not None)
    y0 = min(j for c in cels for j, r in enumerate(c.pix) if any(p is not None for p in r))
    y1 = max(j for c in cels for j, r in enumerate(c.pix) if any(p is not None for p in r))
    out = []
    for c in cels:
        n = Cel.__new__(Cel)
        n.pix = [r[x0:x1 + 1] for r in c.pix[y0:y1 + 1]]
        n.w, n.h = x1 - x0 + 1, y1 - y0 + 1
        out.append(n)
    return out


# =================================================================== MITCHELL
def _check(a, b):
    return lambda t, c: a if (int(t // 2) + int((c + 20) // 2)) % 2 == 0 else b


# What he wears, per variant.
VARIANTS = {
    "pajamas": dict(torso="pajamas", sleeve="M", bare=True, leg=_check("C", "b"),
                    farleg=_check("c", "b"), legf=("C", "b"), check=True,
                    shoe="y", pack=False, sling=False, old=False),
    "day": dict(torso="day", sleeve="g", bare=False, leg="B", farleg="b",
                legf=("B", "b"), check=False, shoe="w", pack=True, sling=False,
                old=False),
    "sling": dict(torso="day", sleeve="g", bare=False, leg="B", farleg="b",
                  legf=("B", "b"), check=False, shoe="w", pack=True, sling=True,
                  old=False),
    "day90": dict(torso="day90", sleeve="g", bare=False, leg="B", farleg="b",
                  legf=("B", "b"), check=False, shoe="n", pack=False,
                  sling=False, old=True),
}

# ---- heads (inside only; the outline comes by itself), 9 rows ----
HEAD_F = [
    ".n..nn.",
    "nnnnnnn",
    "nnnnnnn",
    "nnRnRnn",
    "nRkRkR.",
    ".RRRRR.",
    ".dRrRd.",
    "..dRd..",
    "..RRR..",
]
HEAD_F90 = [
    ".n..nn.",
    "nnnnnnn",
    "nnnnnnn",
    "nnRnRnn",
    "nRkRkRn",
    "nnRRRnn",
    ".nnrnn.",
    ".nnnnn.",
    "..nnn..",
]
HEAD_B = [
    ".n..nn.",
    "nnnnnnn",
    "nnnnnnn",
    "nnnnnnn",
    "nnnnnn.",
    ".nnnnn.",
    ".RnnnR.",
    "..nnn..",
    "..RRR..",
]
HEAD_B90 = [
    ".n..nn.",
    "nnnnnnn",
    "nnnnnnn",
    "nnnnnnn",
    "nnnnnnn",
    "nnnnnnn",
    ".nnnnn.",
    "..nnn..",
    "..RRR..",
]
HEAD_S = [                 # facing right
    ".n.nn..",
    "nnnnnn.",
    "nnnnnnn",
    "nnnnRR.",
    "nnnRkR.",
    ".nRRRRR",
    ".nRRRR.",
    "..ddrR.",
    "..RRd..",
]
HEAD_S90 = [
    ".n.nn..",
    "nnnnnn.",
    "nnnnnnn",
    "nnnnRR.",
    "nnnRkR.",
    "nnnRRRR",
    "nnnnnR.",
    ".nnnnn.",
    "..Rnnn.",
]

# ---- torsos, front and back: 7 wide, the arms are added per row ----
TORSO_F = {
    "pajamas": [".mmRmm.",
                "mmmmmmm", "mmmmmmm", "mmmmmmm", "mmmmmmm", "mmmmmmm",
                "mmmmmmm", "mmmmmmm"],
    "day": [".glRlg.",
            "dgglggd", "dgglggd", "dgglggd", "dgglggd", "dgglggd",
            "dgglggd", "ggglggg"],
    "day90": [".gnRng.",
              "dgnnngd", "dggnggd", "dgglggd", "dgglggd", "dgglgnd",
              "dgglggd", "ggglggg"],
}
TORSO_B = {
    "pajamas": [".mmmmm.",
                "mmmmmmm", "mmmmmmm", "mmmmmmm", "mmmmmmm", "mmmmmmm",
                "mmmmmmm", "mmmmmmm"],
    "day": [".glllg.",
            "dgggggd", "dgggggd", "dgggggd", "dgggggd", "dgggggd",
            "dgggggd", "ggggggg"],
    "day90": [".glllg.",
              "dgggggd", "dgggggd", "dggnngd", "dggnngd",
              "dgggggd", "dgggggd", "ggggggg"],
}
PACK_B = [                 # on his back, seen from behind (5 wide)
    ".nnn.",
    "nnnnn",
    "nyyyn",
    "nnnnn",
    "ndddn",
    ".nnn.",
]
MURPHY_PEEK = [            # Murphy's head out of the sling, front
    "n...n",
    "nnnnn",
    "nknkn",
    ".nkn.",
]
SLING_F = [
    "......ww.",
    ".....www.",
    ".wwwwwww.",
    "wwlwwwCww",
    "wCwlwlwww",
    ".wwwwwww.",
    "..lwwwl..",
]


def _front_back(v, kind, head, lift=(0, 0), swing=0, drop=0, w=11, h=33,
                whistle=False):
    """Front or back view. lift: how far the (left, right) foot is off the
    floor; swing: -1/0/1 the arms; drop: the body a pixel lower."""
    V = VARIANTS[v]
    torso = (TORSO_F if kind == "front" else TORSO_B)[V["torso"]]
    g = Fig(w, h)
    a, b = V["legf"]
    top = 1 + drop                               # the row of the hair tufts
    hip = top + 17                               # first row of the legs
    for side, x0 in ((0, 3), (1, 6)):            # legs: 2 wide each
        lf = lift[side]
        px = {}
        y1 = 30 - lf * 2                         # last row of the trouser leg
        for y in range(hip, y1 + 1):
            for i in range(2):
                if V["check"]:
                    ch = a if ((y // 2) + i + side) % 2 == 0 else b
                else:
                    ch = b if i == (0 if side == 0 else 1) else a
                px[(x0 + i, y)] = ch
        if V["old"] and side == 0 and not lf:
            px[(x0 + 1, hip + 5)] = "l"          # a worn knee
        g.part(px)
        sh = V["shoe"]
        px = {}
        if lf:                                   # a lifted foot: seen end on
            for i in range(2):
                px[(x0 + i, y1 + 1)] = sh
                px[(x0 + i, y1 + 2)] = sh
        else:
            for i in range(2):
                px[(x0 + i, 31)] = sh
            for i in range(3):
                px[((x0 - 1 if side == 0 else x0) + i, 32)] = sh
        g.part(px)
    # the pelvis, then the torso with the arms in the outer columns
    px = {}
    for i in range(5):
        ch = a
        if V["check"]:
            ch = a if ((hip // 2) + i) % 2 == 0 else b
        px[(3 + i, hip)] = ch
        px[(3 + i, hip + 1)] = ch if i != 2 else "k"
    g.part(px, halo=False)
    rows = []
    for i in range(len(torso) + 1):
        t = torso[i] if i < len(torso) else "......."
        la = ra = "."
        if i >= 1:
            for side in (0, 1):
                end = 8 + (swing if side == 0 else -swing)   # the hand's row
                if whistle and side == 1:
                    ch = V["sleeve"] if i <= 5 else "."
                elif i <= (3 if V["bare"] else end - 2):
                    ch = V["sleeve"]
                elif i <= end:
                    ch = "R"
                else:
                    ch = "."
                if V["old"] and ch == V["sleeve"] and i == 5 and side == 1:
                    ch = "n"                     # an elbow patch
                if side == 0:
                    la = ch
                else:
                    ra = ch
        rows.append(la + t + ra)
    g.art(rows, 1, top + 9)
    if V["sling"] and kind == "front":
        y = top + 10
        g.art(SLING_F, 1, y)
        g.art(MURPHY_PEEK, 3, y - 1)
        g.px(1, y + 6, "R")
        g.px(9, y + 6, "R")
        for x in (4, 5, 6):                      # a corner of the bandana
            g.px(x, y + 3, "r")
    if V["pack"] and kind == "back":
        g.art(PACK_B, 3, top + 10)
        if V["sling"]:                           # the blanket's knot
            for i in range(3):
                g.px(2 + i, top + 10 + i, "w")
            g.px(7, top + 16, "w")
            g.px(8, top + 16, "w")
    if V["pack"] and kind == "front" and not V["sling"]:
        for x in (3, 7):                         # the straps
            for y in range(top + 10, top + 14):
                g.px(x, y, "n")
    g.art(head, 2, top)
    if whistle:
        g.capsule((9.5, top + 14.0), (7.4, top + 8.4), 1.25, V["sleeve"])
        g.capsule((6.5, top + 7.5), (6.5, top + 7.5), 1.2, "R")
    return g


# ---- the side view ----
TORSO_S = {                # facing right, rows from the shoulders down
    "pajamas": ["..mmm.",
                ".mmmm.",
                "mmmmm.",
                "mmmmmm",
                "mmmmmm",
                "mmmmmm",
                "mmmmm.",
                "LLLLL."],
    "day": ["..ggl.",
            ".gggl.",
            "dgggg.",
            "dggggg",
            "dggggg",
            "dggggg",
            "ggggg.",
            "LLLLL."],
    "day90": ["..ggn.",
              ".gggn.",
              "dgggg.",
              "dggggg",
              "dngggg",
              "dggggg",
              "ggggg.",
              "LLLLL."],
}
PACK_S = [
    ".nn",
    "nnn",
    "ynn",
    "nnn",
    ".nn",
]
MURPHY_SIDE_PEEK = [       # his head out of the sling, facing right
    "n.n.",
    "nnn.",
    "nknn",
    ".nnn",
]
SLING_S = [
    ".wwww.",
    "wwlwww",
    "wCwwlw",
    "wwwCww",
    ".wwww.",
]

# one stride: (near foot x from the hip, lift), (far foot x, lift).
# It starts with the feet together, so cel 0 can stand still.
STRIDE = [(1, 0, 0, 2), (-1, 0, 2, 1), (-3, 0, 4, 0), (-2, 1, 3, 0),
          (0, 2, 1, 0), (2, 1, -1, 0), (4, 0, -3, 0), (3, 0, -2, 1)]


def _jointed(g, a, b, c, r1, r2, col1, col2=None):
    """Two segments a-b-c (upper and lower limb) as one outlined shape."""
    tmp = Fig(g.w, g.h)
    tmp.capsule(a, b, r1, col1, halo=False)
    tmp.capsule(b, c, r2, col2 or col1, halo=False)
    g.part({(x, y): tmp.a[y][x] for y in range(g.h) for x in range(g.w)
            if tmp.a[y][x] != "."})


def _leg(g, V, hip, knee, ankle, far, toe=0.0):
    col = V["farleg"] if far else V["leg"]
    _jointed(g, hip, knee, ankle, 2.0, 1.9, col)
    g.capsule((ankle[0] - 0.5, ankle[1] + 1.4), (ankle[0] + 1.2, ankle[1] + 1.4 + toe),
              1.3, V["shoe"])


def _arm(g, V, shoulder, elbow, hand, far=False):
    sl = V["sleeve"]
    if far and not V["bare"]:
        sl = "d"
    if V["bare"]:
        _jointed(g, shoulder, elbow, hand, 1.5, 1.4,
                 lambda t, c: sl if t < 3.2 else "R", "R")
    else:
        _jointed(g, shoulder, elbow, hand, 1.5, 1.4, sl)
        g.capsule(hand, hand, 1.3, "R", halo=False)
        if V["old"] and not far:
            g.px(int(elbow[0]), int(elbow[1]), "n")


def side_fig(v, w=15, h=33, hip=(7.0, 18.0), near=None, far=None, lean=0.0,
             near_arm=None, far_arm=None, head=(0, 0), head_art=None):
    """Mitchell from the side, facing right.
    hip: the hip joint. near / far: (knee, ankle, toe tilt) of each leg.
    lean: how many pixels the shoulders are in front of the hips.
    near_arm / far_arm: (elbow, hand). head: (dx, dy) nudge.
    Returns the Fig; shoulder(hip, lean) gives the shoulder joint."""
    V = VARIANTS[v]
    g = Fig(w, h)
    hx, hy = hip
    tx = int(round(hx - 3.0))                    # torso's left column
    ty = int(round(hy - 7.0))                    # its top row (the shoulders)
    sh = shoulder(hip, lean)
    ox = int(round(lean))
    if far_arm:
        _arm(g, V, (sh[0] + 0.4, sh[1]), far_arm[0], far_arm[1], far=True)
    if callable(far):
        far(g)
    elif far:
        _leg(g, V, (hx + 0.2, hy), far[0], far[1], True, far[2])
    if V["pack"]:
        g.art(PACK_S, tx - 2 + int(round(lean * 0.7)), ty + 1)
    if callable(near):
        near(g)
    elif near:
        _leg(g, V, (hx, hy), near[0], near[1], False, near[2])
    seat = "C" if V["check"] else V["legf"][0]
    rows = [r.replace("L", seat) for r in TORSO_S[V["torso"]]]
    g.art(rows, tx, ty, shear=lean)
    if V["check"]:                               # the checks on his seat
        for i in range(6):
            if g.a[ty + 7][tx + i] == "C" and i % 2:
                g.a[ty + 7][tx + i] = "b"
    if V["pack"]:                                # the strap over his shoulder
        g.px(tx + 2 + ox, ty, "n")
        g.px(tx + 3 + ox, ty + 1, "n")
        g.px(tx + 3 + ox, ty + 2, "n")
    ha = head_art or (HEAD_S90 if V["old"] else HEAD_S)
    g.art(ha, tx + ox + head[0], ty - 9 + head[1])
    if V["sling"]:
        if near_arm:                             # his arm under the bundle
            _arm(g, V, sh, near_arm[0], near_arm[1])
        g.art(SLING_S, tx + 3 + ox, ty + 3)
        g.art(MURPHY_SIDE_PEEK, tx + 5 + ox, ty - 1)
        g.px(tx + 5 + ox, ty + 3, "r")
        g.px(tx + 6 + ox, ty + 3, "r")
        for dx, dy in ((3, 2), (2, 1), (2, 0)):  # the blanket over his shoulder
            g.px(tx + dx + ox, ty + dy, "w")
        hx_, hy_ = near_arm[1] if near_arm else (tx + 6, ty + 8)
        g.px(int(hx_), int(hy_), "R")
    elif near_arm:
        _arm(g, V, sh, near_arm[0], near_arm[1])
    return g


def shoulder(hip, lean=0.0):
    return (hip[0] - 0.5 + lean * 0.85, round(hip[1] - 7.0) + 1.6)


def _walk_side(v, k):
    nf, nl, ff, fl = STRIDE[k]
    drop = 1 if (nl == 0 and fl == 0) else 0     # lowest with both feet down
    hx, hy = 7.0, 18.0 + drop

    def leg(dx, lift):
        ankle = (hx + dx * 0.9, 29.4 - lift)
        bend = 0.3 + 0.8 * lift
        knee = (hx + dx * 0.5 + bend, (hy + ankle[1]) / 2 + 0.2)
        toe = 0.0
        if lift and dx < 0:
            toe = 0.8                            # trailing foot: toe down
        if lift == 0 and dx >= 3:
            toe = -0.6                           # landing on the heel
        return knee, ankle, toe

    sw = -nf * 0.5                               # near arm against near leg
    sh = shoulder((hx, hy))

    def arm(s):
        hand = (sh[0] + s, sh[1] + 7.0 - abs(s) * 0.3)
        elbow = (sh[0] + s * 0.4 - 0.2, sh[1] + 3.6)
        return elbow, hand

    if VARIANTS[v]["sling"]:                     # both arms hold the dog
        na = ((sh[0] - 0.4, sh[1] + 4.6), (sh[0] + 3.2, sh[1] + 6.6))
        fa = None
    else:
        na, fa = arm(sw), arm(-sw)
        if VARIANTS[v]["pack"] and sw > -0.6:      # hidden behind the pack
            fa = None
    return side_fig(v, hip=(hx, hy), near=leg(nf, nl), far=leg(ff, fl),
                    near_arm=na, far_arm=fa)


FRONT_STEPS = [((0, 0), 0, 0), ((0, 1), 1, 1), ((0, 0), 0, 0), ((1, 0), -1, 1)]
BACK_STEPS = [((0, 0), 0, 0), ((1, 0), -1, 1), ((1, 0), -1, 0),
              ((0, 0), 0, 0), ((0, 1), 1, 1), ((0, 1), 1, 0)]


def _loops(v):
    V = VARIANTS[v]
    hf, hb = (HEAD_F90, HEAD_B90) if V["old"] else (HEAD_F, HEAD_B)
    side = [_walk_side(v, k).cel() for k in range(8)]
    front = [_front_back(v, "front", hf, lift, 0 if V["sling"] else sw, drop).cel()
             for lift, sw, drop in FRONT_STEPS]
    back = [_front_back(v, "back", hb, lift, sw, drop).cel()
            for lift, sw, drop in BACK_STEPS]
    return [side, [c.mirrored() for c in side], front, back]


_CACHE = {}


def mitchell_loops(view=1):
    """View 0 pajamas, 1 day clothes, 2 carrying Murphy: 4 loops (right,
    left, front, back)."""
    v = {0: "pajamas", 1: "day", 2: "sling"}[view]
    if v not in _CACHE:
        _CACHE[v] = _loops(v)
    return _CACHE[v]


def day90_loops():
    """Day-90 Mitchell walking, all four loops (view 72 loop 7 is loop 0)."""
    if "day90" not in _CACHE:
        _CACHE["day90"] = _loops("day90")
    return _CACHE["day90"]


# ---- poses (view 72) ----
SLEEP = [
    "..kk....................",
    ".knnkkk....kkkkk........",
    "knnnRRRk.kkgggggkkk.....",
    "knnRRkRRkgggggggggkkkkk.",
    "knnnRRrkgglgggggbbBBBBkk",
    ".knnRddkgggRRggbBBBBBkwk",
    "..knnkkkgggggggbBBBBBkwk",
    "...kk..kdddddddbbbbbbkkk",
    ".......kkkkkkkkkkkkkkk..",
]


def _sleep():
    a = SLEEP
    b = ["........................"] + list(a)
    a = list(a[:1]) + list(a)                    # same height, chest a row up
    a[0] = "...........kkkkk........"
    a[1] = "..kk......kgggggk......."
    a[2] = ".knnkkk..kkgggggkkk....."
    return [Cel(b, CMAP), Cel(a, CMAP)]


def mitchell_poses():
    """View 72: see the module docstring."""
    if "poses" in _CACHE:
        return _CACHE["poses"]
    L = []
    # 0 kneeling on one knee, a hand out
    def kneel_far(g):
        g.art(["bbbbb", "bbbbb", "...bb", "...bb", "...bb", "...bb"], 9, 17)
        g.art(["www.", "wwww"], 12, 23)

    def kneel_near(g):
        g.art(["ww", "ww", "ww"], 1, 22)
        g.art(["....BB", "....BB", "....BB", "....BB", "....BB", "BBBBBB", "BBBBBB"],
              3, 18)

    cels = []
    for hand in ((13.4, 16.4), (13.6, 18.4)):
        hip = (8.0, 17.0)
        sh = shoulder(hip, 0.0)
        g = side_fig("day", w=17, h=25, hip=hip, near=kneel_near, far=kneel_far,
                     near_arm=((sh[0] + 2.6, sh[1] + 3.4), hand))
        cels.append(g.cel())
    L.append(_crop(cels))
    # 1 sitting against a door, knees up
    SITLEG = ["...BBB...",
              "...BBBB..",
              "..BBBBB..",
              ".BBB.BB..",
              "BBB..BB..",
              "BB...BB..",
              ".....BB.."]

    def sit_far(g):
        g.art([r.replace("B", "b") for r in SITLEG], 8, 13)
        g.art(["www.", "wwww"], 13, 19)

    def sit_near(g):
        g.art(SITLEG, 7, 13)
        g.art(["www.", "wwww"], 12, 19)

    cels = []
    for d in (0, 1):
        hip = (5.0, 20.0)
        g = side_fig("day", w=17, h=21, hip=hip, near=sit_near, far=sit_far,
                     near_arm=((6.4, 18.4), (10.6, 14.0)), head=(1, d))
        cels.append(g.cel())
    L.append(_crop(cels))
    # 2 rowing
    ROWLEG = ["...BBBB....",
              "BBBBBBBBB.w",
              "BBBBBBBBBww",
              ".......BBww"]

    def row_near(g):
        g.art(ROWLEG, 6, 15)

    cels = []
    for lean, hx_, hy_ in ((2.4, 15.4, 12.6), (0.6, 13.4, 12.2),
                           (-1.4, 10.8, 13.0), (0.6, 13.0, 14.2)):
        hip = (7.0, 17.0)
        sh = shoulder(hip, lean)
        g = side_fig("day", w=19, h=19, hip=hip, lean=lean, near=row_near,
                     near_arm=(((sh[0] + hx_) / 2, max(sh[1], hy_) + 2.6), (hx_, hy_)),
                     far_arm=(((sh[0] + hx_) / 2 + 0.6, max(sh[1], hy_) + 2.0),
                              (hx_ + 0.8, hy_ - 1.0)))
        cels.append(g.cel())
    L.append(_crop(cels))
    # 3 asleep
    L.append(_sleep())
    # 4 whistling
    hf = list(HEAD_F)
    cels = []
    for notes in (False, True):
        g = _front_back("day", "front", hf, w=15, whistle=True)
        if notes:
            for x, y in ((11, 5), (11, 6), (12, 4), (13, 1), (13, 2), (14, 0)):
                g.px(x, y, "w")
        cels.append(g.cel())
    L.append(cels)
    # 5 pumping
    cels = []
    for lean, hy_, bend in ((0.4, 12.6, 0.0), (1.4, 16.0, 0.5), (2.6, 19.6, 1.0),
                            (1.4, 16.0, 0.5)):
        hip = (6.0, 18.0 + bend)
        sh = shoulder(hip, lean)
        g = side_fig("day", w=17, h=33, hip=hip, lean=lean,
                     near=((5.6 + bend, 24.0), (4.6, 29.4), 0.0),
                     far=((9.0 + bend * 0.5, 24.0), (8.8, 29.4), 0.0),
                     near_arm=(((sh[0] + 13.2) / 2, max(sh[1], hy_) + 2.4), (13.2, hy_)),
                     far_arm=(((sh[0] + 14.0) / 2, max(sh[1], hy_) + 1.6), (14.0, hy_ - 1.0)))
        cels.append(g.cel())
    L.append(cels)
    # 6 day 90, standing
    a = _front_back("day90", "front", HEAD_F90)
    b = _front_back("day90", "front", HEAD_F90)
    b.px(4, 5, "R")                              # a blink
    b.px(6, 5, "R")
    L.append([a.cel(), b.cel()])
    # 7 day 90, walking right
    L.append(day90_loops()[0])
    _CACHE["poses"] = L
    return L


# ===================================================================== MURPHY
# Parts, facing right; inside only (the outline comes by itself).
M_HEAD = [
    "n.n..",
    "nnn..",
    "nnknn",
    ".nnnn",
    "..nnn",
]
M_HEAD_DOWN = [            # nose to the ground
    "n.n..",
    "nnn..",
    "nkn..",
    ".nnn.",
    ".nnnn",
    "..nnn",
]
M_BODY = [
    "KKKKK..",
    "KKKKKnn",
    "n...nn.",
]


def dog(w=14, h=11, x=2, y=5, head=M_HEAD, hd=(0, 0), legs=None, tail=0,
        body=M_BODY, bandana=True):
    """Murphy standing, facing right. x, y: the top-left of his body;
    legs: [(top x, paw x, lift) near rear, near front, far rear, far
    front] from x; tail: 0 up, 1 a bit back, 2 a bit forward."""
    g = Fig(w, h)
    by = y + 3                                   # the first row under the belly
    foot = h - 1
    legs = legs or TROT[0]

    def leg(k):
        if legs[k] is not None:
            tx_, px_, lift = legs[k]
            g.capsule((x + tx_ + 0.5, by - 0.5), (x + px_ + 0.5, foot + 0.4 - lift),
                      0.9, "n")

    leg(2)
    leg(3)
    # the tail: short, upright
    t = {0: [(0, -1), (0, -2)], 1: [(0, -1), (-1, -2)], 2: [(0, -1), (1, -2)]}[tail]
    g.part({(x + t[0][0], y + t[0][1]): "K", (x + t[1][0], y + t[1][1]): "K"})
    g.art(body, x, y)
    g.art(head, x + 6 + hd[0], y - 4 + hd[1])
    leg(0)
    leg(1)
    if bandana:
        for dx, dy in ((5, -1), (5, 0), (6, 0)):
            if g.a[y + dy][x + dx] in ".kK":
                g.px(x + dx, y + dy, "r")
    return g


TROT = [
    [(0, 0, 0), (5, 5, 0), None, None],
    [(0, -1, 0), (5, 6, 1), (1, 2, 1), (4, 3, 0)],
    [(0, 0, 0), (5, 5, 0), (2, 2, 1), None],
    [(0, 1, 1), (5, 4, 0), (1, -1, 0), (4, 6, 1)],
]

_MF = [                    # 9 wide: ears, eyes, nose, beard, bandana
    ".k.....k.",
    "knk...knk",
    "knnkkknnk",
    ".knnnnnk.",
    ".knknknk.",
    ".kKnknKk.",
    "..knrnk..",
    ".krrrrrk.",
    ".kKnrnKk.",
]
M_FRONT = [                # walking towards us: complete, with outline
    _MF + ["..knknk..", "..knknk.."],
    _MF + ["..knkkk..", "..knk...."],
    _MF + ["..knknk..", "..knknk.."],
    _MF + ["..kkknk..", "....knk.."],
]
_MB = [                    # ears, collar, black back, the tail up
    ".k.....k.",
    "knk...knk",
    "knnkkknnk",
    ".knnnnnk.",
    "..krnrk..",
    ".kKKnKKk.",
    "kKKknkKKk",
    "kKKknkKKk",
    ".knKKKnk.",
]
M_BACK = [                 # walking away: rump, tail up
    _MB + ["..knknk..", "..knknk.."],
    _MB + ["..knkkk..", "..knk...."],
    _MB + ["..knknk..", "..knknk.."],
    _MB + ["..kkknk..", "....knk.."],
]


def murphy_walk():
    """View 74: 4 loops (right, left, front, back), 4 cels each."""
    if "mw" not in _CACHE:
        side = [dog(legs=l).cel() for l in TROT]
        _CACHE["mw"] = [side, [c.mirrored() for c in side],
                        [Cel(r, CMAP) for r in M_FRONT],
                        [Cel(r, CMAP) for r in M_BACK]]
    return _CACHE["mw"]


# ---- poses: drawn by hand, inside only ----
SIT = [
    "....n.n..",
    "....nnn..",
    "....nnknn",
    "...rrnnnn",
    "..KKr.nnn",
    "..KKKnn..",
    "..KKKKn..",
    ".KKKKnn..",
    ".KKKnnn..",
    ".nnnn.n..",
]
SIT_DOWN = [               # head hanging
    ".........",
    ".........",
    "....n.n..",
    "....nnn..",
    "...rrnkn.",
    "..KKrnnnn",
    "..KKKnnnn",
    ".KKKKnn..",
    ".KKKnnn..",
    ".nnnn.n..",
]
SIT_BOW = ["...n.n..."] + SIT[1:]           # ears blown back
SIT_BOW2 = ["..n.n....", "...nnnn.."] + SIT[2:]
CURL = [
    ["...KKKK....",
     ".KKKKKKn.n.",
     "KKKKKKrnnn.",
     "nKKKKKrnknn",
     "nnnKnnnnnn."],
    ["...........",
     ".KKKKKKn.n.",
     "KKKKKKrnnn.",
     "nKKKKKrnknn",
     "nnnKnnnnnn."],
]
PUPPY = [
    ".nn.n.",
    "..nnn.",
    "..nknn",
    ".Krnnn",
    "KKKn..",
    "KKnn..",
    "nnn.n.",
]
UP = [                     # up on his hind legs
    ".....n.n..",
    ".....nnn..",
    ".....nnknn",
    "....rrnnnn",
    "...KKr.nnn",
    "..KKKnnn..",
    "..KKKn....",
    "..KKKnn...",
    ".KKKnn....",
    ".KKnn.....",
    ".nKn......",
    ".n.n......",
    ".n.n......",
]


def _sit(rows, tail):
    g = Fig(12, len(rows) + 1)
    ty = len(rows) - 1
    t = {0: [(0, ty), (0, ty - 1)], 1: [(0, ty), (-1, ty - 1)], 2: [(-1, ty + 1), (-1, ty)]}[tail]
    g.part({(1 + x, y): ("K" if i == 0 else "n") for i, (x, y) in enumerate(t)})
    g.art(rows, 1, 1)
    return g


def murphy_poses():
    """View 73: see the module docstring."""
    if "mp" in _CACHE:
        return _CACHE["mp"]
    L = []
    # 0 sitting, wagging
    L.append(_crop([_sit(SIT, t).cel() for t in (0, 1, 2)]))
    # 1 asleep
    cels = []
    for rows in CURL:
        g = Fig(13, 7)
        g.art(rows, 1, 1)
        cels.append(g.cel())
    L.append(_crop(cels))
    # 2 sniffing / digging
    cels = []
    for legs, hd in (([(0, 0, 0), (5, 5, 0), None, None], (0, 3)),
                     ([(0, 0, 0), (5, 6, 1), None, (4, 4, 0)], (0, 4)),
                     ([(0, 0, 0), (5, 5, 0), None, None], (0, 4)),
                     ([(0, 0, 0), (5, 4, 0), None, (4, 6, 1)], (0, 4))):
        cels.append(dog(head=M_HEAD_DOWN, hd=hd, legs=legs, tail=0).cel())
    L.append(_crop(cels))
    # 3 sitting, head down
    L.append(_crop([_sit(SIT_DOWN, 2).cel()]))
    # 4 pulling a strap, facing left
    cels = []
    for dx, legs in ((0, [(0, 1, 0), (5, 7, 0), (1, 3, 0), None]),
                     (-1, [(0, 2, 0), (5, 8, 0), (1, 4, 0), None]),
                     (0, [(0, 0, 0), (5, 7, 0), (1, 2, 0), None])):
        g = dog(w=17, h=11, x=3 + dx, y=5, hd=(0, 2), legs=legs, tail=1)
        cels.append(g.cel().mirrored())
    L.append(_crop(cels))
    # 5 in the bow
    L.append(_crop([_sit(SIT_BOW, 0).cel(), _sit(SIT_BOW2, 0).cel()]))
    # 6 eating
    cels = []
    for hd, tail in (((0, 4), 0), ((0, 3), 1), ((0, 4), 2)):
        cels.append(dog(head=M_HEAD_DOWN, hd=hd, tail=tail).cel())
    L.append(_crop(cels))
    # 7 limping: the near front paw never comes down
    cels = []
    for k, legs in enumerate(TROT):
        legs = list(legs)
        legs[1] = (5, 6, 2)
        if legs[3] is None:
            legs[3] = (4, 4, 0)
        cels.append(dog(legs=legs, hd=(0, 1 if k in (1, 3) else 0)).cel())
    L.append(_crop(cels))
    # 8 jumping up
    c0 = dog(w=14, h=16, x=1, y=11, hd=(0, 2), legs=[(0, 1, 0), (5, 6, 0), None, None])
    c1 = Fig(14, 16)
    c1.art(UP, 1, 3)
    c2 = Fig(14, 16)
    c2.art(UP[:-2] + [".n.n......"], 1, 1)
    L.append([c0.cel(), c1.cel(), c2.cel()])
    # 9 the puppy
    g = Fig(8, 8)
    g.art(PUPPY, 1, 1)
    L.append(_crop([g.cel()]))
    _CACHE["mp"] = L
    return L


# ==================================================================== build
def sheet(loops, path, scale=6, bg=(110, 120, 100)):
    """A contact sheet: one row a loop."""
    from PIL import Image
    wmax = max(sum(c.w * 2 + 4 for c in l) for l in loops) + 4
    hsum = sum(max(c.h for c in l) + 4 for l in loops) + 4
    img = Image.new("RGB", (wmax, hsum), bg)
    y0 = 4
    for l in loops:
        x0 = 4
        hh = max(c.h for c in l)
        for c in l:
            for y, row in enumerate(c.pix):
                for x, p in enumerate(row):
                    if p is not None:
                        img.putpixel((x0 + x * 2, y0 + hh - c.h + y), EGA[p])
                        img.putpixel((x0 + x * 2 + 1, y0 + hh - c.h + y), EGA[p])
            x0 += c.w * 2 + 4
        y0 += hh + 4
    img.resize((img.width * scale, img.height * scale), Image.NEAREST).save(path)


def build(out_dir, preview_dir=None):
    views = {0: mitchell_loops(0), 1: mitchell_loops(1), 2: mitchell_loops(2),
             72: mitchell_poses(), 73: murphy_poses(), 74: murphy_walk()}
    for n, loops in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            sheet(loops, f"{preview_dir}/heroes_view{n}.png")


if __name__ == "__main__":
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/heroes"
    os.makedirs(out, exist_ok=True)
    for n, loops in ((0, mitchell_loops(0)), (1, mitchell_loops(1)),
                     (2, mitchell_loops(2)), (72, mitchell_poses()),
                     (73, murphy_poses()), (74, murphy_walk())):
        sheet(loops, f"{out}/view{n}.png", scale=int(os.environ.get("SCALE", 6)))
        print(n, [(len(l), l[0].w, l[0].h) for l in loops])
