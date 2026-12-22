"""VIEW 65: what the bad fruit does to Stanley (in his uniform).

  0 a Puffplum blew him up like a balloon: a round green ball with his head
    on top and little arms and legs waving (2 cels)
  1 a Meltmelon melted him: he sags, slumps and ends up a puddle (6 cels)
"""

from agi import *
from stanley import FRONT_LEGS, FRONT_TOP, UNIFORM

HEAD = FRONT_TOP[:8]


def balloon(arms_up):
    w = 21
    rows = []
    for r in HEAD:
        rows.append(r.center(w, "."))
    body_h = 26
    for j in range(body_h):
        t = (j - (body_h - 1) / 2) / ((body_h - 1) / 2)
        half = round(9 * (1 - t * t) ** 0.5)
        line = ["."] * w
        for x in range(10 - half, 11 + half):
            line[x] = "g"
        if half > 1:
            line[10 - half] = "d"
            line[10 + half] = "d"
        if j == 9:
            line[6] = "W"
            line[7] = "W"
        if j in (5, 6, 7) and half > 3:
            line[13] = "P"
            line[14] = "P"
        rows.append("".join(line))
    # little arms sticking out at the sides, little legs below
    arm_row = len(HEAD) + (8 if arms_up else 14)
    for side in (0, 20):
        r = list(rows[arm_row])
        r[side] = "s"
        rows[arm_row] = "".join(r)
        r = list(rows[arm_row + 1])
        r[side] = "s"
        rows[arm_row + 1] = "".join(r)
    feet = [".......g...g.........", ".......k...k........."] if arms_up else \
        [".......g.....g.......", "......k.......k......"]
    return [r.ljust(w, ".")[:w] for r in rows + feet]


def stanley_front():
    return FRONT_TOP + FRONT_LEGS["stand"]


def melt(k, n=6):
    """Stanley after k/n of the melting: shorter, wider at the bottom, and
    finally a puddle with his hair floating on top."""
    src = stanley_front()
    h = len(src)
    w = 21
    new_h = max(3, round(h * (1 - k / n)))
    rows = []
    for j in range(new_h):
        sy = min(h - 1, round(j * h / new_h))
        row = src[sy]
        spread = round((j / max(1, new_h - 1)) ** 2 * k * 1.6)
        chars = [c for c in row]
        line = row.center(w, ".")
        if spread:
            # smear each side outwards
            core = row.strip(".")
            line = (core[0] * spread + core + core[-1] * spread).center(w, ".")[:w]
        rows.append(line.ljust(w, ".")[:w])
    puddle = "." * (5 - k // 2) + "g" * (11 + k) + "." * (5 - k // 2)
    rows.append(puddle.center(w, ".")[:w])
    if k == n - 1:
        rows = ["....hhhhh............",
                "...gggggggggggggg....",
                ".ggggssggggggggdggg..",
                "gggggggggggggggggggg."]
    return rows


def view65():
    balloon_cels = pad_cels([Cel(balloon(True), UNIFORM), Cel(balloon(False), UNIFORM)])
    melt_cels = pad_cels([Cel(melt(k), UNIFORM) for k in range(6)], right=False)
    return [balloon_cels, melt_cels]


def build(out_dir, preview_dir=None):
    loops = view65()
    open(f"{out_dir}/view/65.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_fruitdeaths.png",
                     scale=4)
