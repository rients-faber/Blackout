"""VIEWs for the busy city streets.

VIEW 67: flying cars, 2 cels each (the thruster flickers).
  0 red sports car (right), 1 the same going left,
  2 yellow taxi (right), 3 left, 4 police cruiser (right), 5 left.
VIEW 68: aliens walking along the sidewalk, 2 cels each.
  0 Blorb (green blob, eye on a stalk) right, 1 left,
  2 Zzyx (tall, cyan, antenna) right, 3 left,
  4 Ploot (little orange alien in a hover chair) right, 5 left.
"""

from agi import *

CAR_MAP = {"k": BLACK, "b": LRED, "B": RED, "w": WHITE, "c": LCYAN, "f": LMAGENTA,
           "y": YELLOW, "Y": BROWN, "u": LBLUE, "U": BLUE, "r": LRED, "g": LGREY}

SPORTS = [
    "......kkkkk......",
    "....kkcccwkk.....",
    ".kkkbbbbbbbbbkk..",
    "kbbbbbbbbbbbbbbk.",
    "kBBBBBBBBBBBBBBBk",
    ".kkkkkkkkkkkkkkk.",
]

TAXI = [
    ".......kkk.......",
    "......kykk.......",
    "....kkcccwkk.....",
    ".kkkyyyyyyyyykk..",
    "kyyykykykykyyyyk.",
    "kYYYYYYYYYYYYYYYk",
    ".kkkkkkkkkkkkkkk.",
]

POLICE = [
    ".......krk.......",
    "....kkkcccwkk....",
    ".kkkuuuuuuuuuukk.",
    "kuuuwwwwwwwwuuuuk",
    "kUUUUUUUUUUUUUUUk",
    ".kkkkkkkkkkkkkkk.",
]


def flame(rows, n):
    """Add a thruster flame at the back (left) and under the car."""
    w = len(rows[0])
    out = [r for r in rows]
    under = "..f.f......f.f..." if n == 0 else "...f.f......f.f.."
    out.append(under[:w].ljust(w, "."))
    return out


def car_loops(rows):
    a = Cel(flame(rows, 0), CAR_MAP)
    b = Cel(flame(rows, 1), CAR_MAP)
    return [[a, b], [a.mirrored(), b.mirrored()]]


ALIEN_MAP = {"k": BLACK, "g": GREEN, "G": LGREEN, "w": WHITE, "y": YELLOW,
             "c": LCYAN, "C": CYAN, "o": LRED, "O": BROWN, "d": DGREY, "l": LGREY,
             "m": LMAGENTA, "b": BLUE}

BLORB = [
    [
        "....kk....",
        "...kwwk...",
        "...kwkk...",
        "....kk....",
        ".....k....",
        ".....k....",
        "...kkkkk..",
        "..kGGGGgk.",
        ".kGGgggggk",
        ".kGgggggGk",
        "kggggggggk",
        "kgggkkgggk",
        "kgggggggggk",
        ".kgggggggk.",
        "..kkkkkkk..",
        "..kgk.kgk..",
        "..kk...kk..",
    ],
    [
        "...kk.....",
        "..kwwk....",
        "..kwkk....",
        "...kk.....",
        "....k.....",
        ".....k....",
        "...kkkkk..",
        "..kGGGGgk.",
        ".kGGgggggk",
        ".kGgggggGk",
        "kggggggggk",
        "kgggkkgggk",
        "kgggggggggk",
        ".kgggggggk.",
        "..kkkkkkk..",
        "...kgkgk...",
        "...kk.kk...",
    ],
]

ZZYX = [
    [
        "....m.....",
        "....k.....",
        "...kck....",
        "..kcccck..",
        "..kckckk..",
        "..kccccck.",
        "...kCCk...",
        "..kcccck..",
        ".kcCcccCk.",
        ".kcCcccCk.",
        ".kcCcccck.",
        "..kcccck..",
        "..kCcccCk.",
        "..kccccck.",
        "...kcCk...",
        "...kckck..",
        "..kck.kck.",
        "..kck..kck",
        ".kck...kck",
        ".kck....kck",
        "kkk.....kkk",
    ],
    [
        ".....m....",
        ".....k....",
        "...kck....",
        "..kcccck..",
        "..kckckk..",
        "..kccccck.",
        "...kCCk...",
        "..kcccck..",
        ".kcCcccCk.",
        ".kcCcccCk.",
        ".kcCcccck.",
        "..kcccck..",
        "..kCcccCk.",
        "..kccccck.",
        "...kcCk...",
        "...kckk...",
        "...kcck...",
        "...kcck...",
        "...kcck...",
        "...kcck...",
        "..kkkkk...",
    ],
]

PLOOT = [
    [
        "...kkkk...",
        "..kooook..",
        ".kowkowk..",
        ".kooooook.",
        "..kokkok..",
        "...kook...",
        ".kkllllkk.",
        "kllooooolk",
        "kllooooolk",
        "kddddddddk",
        ".kddddddk.",
        "..kkkkkk..",
        "...m..m...",
        "..........",
    ],
    [
        "...kkkk...",
        "..kooook..",
        ".kowkowk..",
        ".kooooook.",
        "..kokkok..",
        "...kook...",
        ".kkllllkk.",
        "kllooooolk",
        "kllooooolk",
        "kddddddddk",
        ".kddddddk.",
        "..kkkkkk..",
        "..........",
        "...m..m...",
    ],
]


def alien_loops(frames):
    cels = pad_cels([Cel(f, ALIEN_MAP) for f in frames], right=False)
    return [cels, [c.mirrored() for c in cels]]


def view67():
    return car_loops(SPORTS) + car_loops(TAXI) + car_loops(POLICE)


def view68():
    return alien_loops(BLORB) + alien_loops(ZZYX) + alien_loops(PLOOT)


def build(out_dir, preview_dir=None):
    cars, aliens = view67(), view68()
    open(f"{out_dir}/view/67.agiview", "wb").write(build_view(cars))
    open(f"{out_dir}/view/68.agiview", "wb").write(build_view(aliens))
    if preview_dir:
        preview_cels([c for l in cars + aliens for c in l], f"{preview_dir}/views_streetlife.png",
                     scale=4)
