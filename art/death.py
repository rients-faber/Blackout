"""VIEW 85: the picture shown next to the message when Stanley dies: a
little framed scene with a tombstone (R.I.P.) on a mound, and Stanley's
ghost with a halo floating above it, looking rather surprised."""

from agi import *
from droid import G

CMAP = {"k": BLACK, "w": WHITE, "W": WHITE, "g": LGREY, "d": DGREY, "b": BLUE,
        "B": LBLUE, "h": BROWN, "y": YELLOW, "G": GREEN, "c": LCYAN}


def portrait():
    g = G(34, 46)
    g.rect(0, 0, 33, 45, "k")
    g.rect(1, 1, 32, 44, "W")
    g.rect(3, 3, 30, 42, "b")
    # a few stars
    for x, y in ((6, 6), (25, 8), (28, 18), (8, 20), (16, 5)):
        g.px(x, y, "w")
    # the ghost: a pale round head with a tuft of hair, a wispy tail,
    # surprised eyes, a halo
    g.rect(13, 4, 20, 4, "y")
    g.px(12, 5, "y")
    g.px(21, 5, "y")
    g.rect(13, 6, 20, 6, "y")
    g.rect(12, 8, 21, 16, "c")
    g.rect(13, 7, 20, 7, "c")
    g.rect(13, 8, 19, 9, "h")                 # his hair, still messy
    g.px(20, 8, "h")
    g.px(14, 11, "k")
    g.px(18, 11, "k")
    g.rect(15, 14, 16, 15, "k")               # "oh!"
    g.rect(11, 17, 22, 21, "c")
    g.rect(12, 22, 21, 23, "c")
    g.rect(14, 24, 19, 25, "c")
    g.px(16, 26, "c")
    g.px(17, 27, "c")
    g.px(9, 18, "c")                          # little waving arms
    g.px(10, 17, "c")
    g.px(23, 18, "c")
    g.px(24, 17, "c")
    # the mound and the stone
    g.rect(3, 38, 30, 42, "G")
    g.rect(6, 36, 27, 37, "G")
    g.rect(11, 27, 22, 37, "g")
    g.rect(12, 26, 21, 26, "g")
    g.rect(14, 25, 19, 25, "g")
    for x in (11, 22):
        g.rect(x, 27, x, 37, "d")
    g.rect(13, 29, 13, 33, "k")               # R
    g.px(14, 29, "k")
    g.px(15, 30, "k")
    g.px(14, 31, "k")
    g.px(15, 32, "k")
    g.px(15, 33, "k")
    g.rect(17, 29, 17, 33, "k")               # I
    g.rect(19, 29, 19, 33, "k")               # P
    g.px(20, 29, "k")
    g.px(21, 30, "k")
    g.px(20, 31, "k")
    return g.rows()


def build(out_dir, preview_dir=None):
    loops = [[Cel(portrait(), CMAP)]]
    import figs3
    if figs3.ON:
        loops = [[figs3.rip_cel()]]
    open(f"{out_dir}/view/85.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels(loops[0], f"{preview_dir}/view85.png", scale=8)
