"""Plum, the purple monkey from the market, after the front sprite the game's
author drew: shaggy purple fur with a spiky tuft, black outline, big pink
ears, a pink face mask with square black eyes, a pink chest patch, pink
hands and feet, and a brown strap with grey studs and a pouch.

VIEW 60. Loops as for Stanley: 0 right, 1 left (mirror of right), 2 down
(front), 3 up (back), each a 4-frame walk cycle; 4 eating a banana (2 cels). Plum is a bit smaller than
Stanley and walks upright like him, swinging his arms.

Letters in the drawings:
  k black outline, eyes, nose, mouth   m fur   d fur shadow
  s pink (face, ears, chest, hands, feet)   W ear highlight
  b strap and pouch   g studs
"""

from agi import *

CMAP = {"k": BLACK, "m": MAGENTA, "d": BLUE, "s": LMAGENTA, "W": WHITE,
        "b": BROWN, "g": LGREY, "y": YELLOW}
WIDTH = 11

# --- front (facing down) -------------------------------------------------

FRONT_HEAD = [
    "...k.kk....",
    "...kmkmk...",
    "..kmmmmmkk.",
    ".kmmmmmmmk.",
    "kkmmmmmmmkk",
    "ksmmmmmmmsk",
    "ksmsssssmsk",
    "kWmkssskmWk",
    "kkmkssskmkk",
    ".kmsskssmk.",
    ".kdsssssdk.",
    ".kdskkksdk.",
    "..kdsssdk..",
    "..kkdmdkk..",
]

# the torso, 5 wide, between the arms; the strap runs from his left
# shoulder (our right) down to the pouch on his right hip (our left)
FRONT_TORSO = [
    "mmmmb",
    "smmbg",
    "ssbgm",
    "sbgmm",
    "bgmmm",
    "bbmmm",
    "bbmmd",
    "kbmdm",
]

FRONT_LEGS = {
    "stand": [
        "..kmdkdmk..",
        "..kmdkdmk..",
        "..kmdkdmk..",
        ".ksssksssk.",
    ],
    "left": [            # his right leg (our left) lifted
        "..kmdkdmk..",
        "..kmdkdmk..",
        ".kssskdmk..",
        ".....ksssk.",
    ],
    "right": [
        "..kmdkdmk..",
        "..kmdkdmk..",
        "..kmdksssk.",
        ".ksssk.....",
    ],
}


def front_body(left_up, right_up, torso=FRONT_TORSO):
    """Shoulders, torso and arms; a swinging arm ends a row higher."""
    rows = [".kkmmmmmkk."]
    n = len(torso)
    for i, t in enumerate(torso):
        def arm(up):
            end = n - 2 - (1 if up else 0)
            if i < end:
                return "m"
            if i < end + 2:
                return "s"
            return "."
        la, ra = arm(left_up), arm(right_up)
        rows.append(("k" if la != "." else ".") + la + "k" + t + "k" + ra +
                    ("k" if ra != "." else "."))
    return rows


def front_frame(legs, left_up=False, right_up=False):
    return FRONT_HEAD + front_body(left_up, right_up) + FRONT_LEGS[legs]


# --- back (facing up) ----------------------------------------------------

BACK_HEAD = [
    "...k.kk....",
    "...kmkmk...",
    "..kmmmmmkk.",
    ".kmmmmmmmk.",
    "kkmmmmmmmkk",
    "ksmmmmmmmsk",
    "ksmmmmmmmsk",
    "kWmmmmmmmWk",
    "kkmmmmmmmkk",
    ".kmmmmmmmk.",
    ".kdmmmdmdk.",
    ".kmmdmmmdk.",
    "..kdmmmdk..",
    "..kkdmdkk..",
]

# from behind the strap runs the other way; the pouch is out of sight
BACK_TORSO = [
    "bmmmm",
    "gbmmm",
    "mgbmm",
    "mmgbm",
    "mmmgb",
    "mmmmg",
    "mmmmm",
    "mdmkm",
]


def back_frame(legs, left_up=False, right_up=False):
    return BACK_HEAD + front_body(left_up, right_up, BACK_TORSO) + FRONT_LEGS[legs]


# --- side (facing right) -------------------------------------------------

SIDE_HEAD = [
    "...k.kk....",
    "...kmkmk...",
    "..kmmmmmk..",
    ".kmmmmmmmk.",
    ".kmmmmmmssk",
    "kmmkkmmsssk",
    "kmksskmsssk",
    "kmksWkmsksk",
    "kmmkkmmsksk",
    "kmmmmmmsssk",
    ".kmmmmmkkkk",
    ".kdmmmmsssk",
    "..kdmmmkkk.",
    "...kkdmmk..",
]

SIDE_TORSO = [
    "..kmmmmmk..",
    "..kmmmmbk..",
    "..kmmmbgk..",
    "..kmmbgsk..",
    "..kmbgssk..",
    "..kbbmsmk..",
    "..kbbbmmk..",
    "..kkbkmdk..",
    "...kmmdk...",
]

SIDE_LEGS = {
    "stride": [            # near leg forward, far leg back
        "..kdk.kmk..",
        ".kdk...kmk.",
        ".ksk...ksk.",
        "kssk...kssk",
    ],
    "pass": [
        "...kdmk....",
        "...kdmk....",
        "...kdmk....",
        "...ksssk...",
    ],
    "stride2": [           # far leg forward, near leg back
        "..kmk.kdk..",
        ".kmk...kdk.",
        ".ksk...ksk.",
        "kssk...kssk",
    ],
}

# the near arm as (row in the torso, col, char) overlays
ARM_DOWN = [(1, 4, "k"), (2, 4, "k"), (3, 4, "k"), (4, 4, "k"), (5, 4, "k"),
            (1, 5, "m"), (2, 5, "m"), (3, 5, "m"), (4, 5, "m"), (5, 5, "m"), (6, 5, "s"),
            (7, 5, "s")]
ARM_FWD = [(1, 5, "m"), (2, 6, "m"), (3, 7, "m"), (4, 8, "m"), (3, 8, "k"), (4, 9, "k"),
           (5, 9, "s"), (5, 10, "s"), (6, 9, "k"), (6, 10, "k"), (2, 5, "k"), (3, 6, "k"),
           (4, 7, "k")]
ARM_BACK = [(1, 4, "m"), (2, 3, "m"), (3, 2, "m"), (4, 1, "m"), (3, 1, "k"), (4, 0, "k"),
            (5, 0, "s"), (5, 1, "s"), (6, 0, "k"), (6, 1, "k"), (2, 2, "k")]


def side_frame(legs, arm):
    rows = [list(r) for r in SIDE_HEAD + SIDE_TORSO + SIDE_LEGS[legs]]
    base = len(SIDE_HEAD)
    for r, c, ch in arm:
        rows[base + r][c] = ch
    return ["".join(r) for r in rows]


SIDE_FRAMES = [
    side_frame("stride", ARM_BACK),
    side_frame("pass", ARM_DOWN),
    side_frame("stride2", ARM_FWD),
    side_frame("pass", ARM_DOWN),
]
FRONT_FRAMES = [front_frame("left", False, True), front_frame("stand"),
                front_frame("right", True, False), front_frame("stand")]
BACK_FRAMES = [back_frame("left", False, True), back_frame("stand"),
               back_frame("right", True, False), back_frame("stand")]

for _f in SIDE_FRAMES + FRONT_FRAMES + BACK_FRAMES:
    assert all(len(r) == WIDTH for r in _f), [r for r in _f if len(r) != WIDTH]


def eating(bites):
    """Plum from the front, both hands at his mouth, eating a banana."""
    rows = [list(r) for r in front_frame("stand")]
    banana = [(9, 3), (10, 4), (10, 5), (10, 6), (9, 7)][bites:]
    for y, x in banana:
        rows[y][x] = "y"
    for y, x in ((10, 3), (10, 7), (11, 3), (11, 7)):
        rows[y][x] = "s"
    # the arms come up to the mouth instead of hanging down
    for y in range(17, 23):
        for x in (1, 9):
            if rows[y][x] in "ms":
                rows[y][x] = "."
    return ["".join(r) for r in rows]


def plum_loops():
    side = [Cel(r, CMAP) for r in SIDE_FRAMES]
    return [side, [c.mirrored() for c in side],
            [Cel(r, CMAP) for r in FRONT_FRAMES],
            [Cel(r, CMAP) for r in BACK_FRAMES],
            [Cel(eating(0), CMAP), Cel(eating(2), CMAP)]]


def preview_gif(loops, path, scale=6):
    """An animated preview: the four walk cycles side by side."""
    from PIL import Image
    frames = []
    w = sum(max(c.w for c in l) * 2 + 6 for l in loops)
    h = max(c.h for l in loops for c in l) + 4
    for i in range(4):
        img = Image.new("RGB", (w, h), (90, 100, 110))
        x0 = 3
        for l in loops:
            c = l[i % len(l)]
            for y, row in enumerate(c.pix):
                for x, p in enumerate(row):
                    if p is not None:
                        img.putpixel((x0 + x * 2, h - 2 - c.h + y), EGA[p])
                        img.putpixel((x0 + x * 2 + 1, h - 2 - c.h + y), EGA[p])
            x0 += max(cc.w for cc in l) * 2 + 6
        frames.append(img.resize((w * scale, h * scale), Image.NEAREST))
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=180, loop=0)


def build(out_dir, preview_dir=None):
    loops = plum_loops()
    open(f"{out_dir}/view/60.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for l in loops for c in l], f"{preview_dir}/plum.png", scale=5)
        preview_gif(loops, f"{preview_dir}/plum_walk.gif")
