"""All views of GGW 2 (most built from GGW 1's drawings):

 0  Stanley in his green jumpsuit (ego): 0 right, 1 left, 2 front, 3 back
 1  Rients walking (rients.loops, 5 loops incl. sitting from behind)
 2  Stanley sitting on the bench, from the front (aboard, room 2)
 3  Plum hanging upside down from the pipe, swaying (2 cels)
 4  Binny standing, front: 0 dim eyes, 1 eyes on (aboard); 2/3 the same
    juggling a ball from claw to claw (8 cels, 3 px left and 9 up of 0)
 5  the sound waves on Vex's green screen (3 cels, room 3)
 6  Vex's ship at the flat's scale: 0 coming down (lights), 1 landed
 7  Rients in close-up at his desk: 0 typing (2 cels), 1 startled
 8  Vex Malloc in close-up, striding in (2 cels)
 9  the cursor on the screen (room 6)
10  the patched Finders Keepers flying across the title (2 cels)
11  a lamp gone dark (the shop's lamps flicker until the fuse is fixed)
12  Old Murgle behind his counter (0 standing, 1 crying with joy)
13  the fuse box open: 0 a burnt fuse, 1 the ring-pull in its place
14  the patched Finders Keepers flying to Earth, four sizes (2 cels each)
15  the Finders Keepers coming down over the town, legs out, lights on
60  Plum (GGW 1)     74  Binny rolling (GGW 1)     85  the R.I.P. picture
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402

TRANS = 16


def layer_cel(draw, w, h, ox=0, oy=0):
    """Draw with Layer primitives into an empty w x h area and make a cel;
    draw(layer, ox, oy) uses picture coordinates shifted by (ox, oy)."""
    lay = Layer(0)
    lay.a = lay.a.astype("int16")
    lay.a[:] = TRANS
    draw(lay, ox, oy)
    c = Cel.__new__(Cel)
    c.w, c.h = w, h
    c.pix = [[None if lay.a[y, x] == TRANS else int(lay.a[y, x]) for x in range(w)]
             for y in range(h)]
    return c


def view0():
    import stanley
    return stanley.ego_loops("uniform")


def view2():
    import stanley
    import aboard
    return [[Cel(stanley.FRONT_TOP + aboard.SIT_LEGS, stanley.UNIFORM)]]


def view3():
    import plum
    hang = list(reversed(plum.FRONT_FRAMES[1]))
    sway = [" " + r[:-1] for r in hang]
    sway = [r if i < 3 else r for i, r in enumerate(sway)]
    return [[Cel(hang, plum.CMAP), Cel([hang[0], hang[1], hang[2]] + [r for r in sway[3:]], plum.CMAP)]]


def juggle_cels(eyes):
    """Binny bored in the lounge: arms bent up, a ball flying from one
    claw to the other and back (8 cels)."""
    import droid
    ox, oy = 3, 9
    cels = []
    for t in (0, .25, .5, .75, 1, .75, .5, .25):
        g = droid.G(23, 40)
        droid.head(g, ox + 3, oy, "front", eyes)
        g.rect(ox + 7, oy + 10, ox + 9, oy + 10, "d")
        droid.torso(g, ox + 4, oy + 11)
        g.rect(ox + 7, oy + 20, ox + 9, oy + 21, "d")
        droid.wheel(g, ox + 8, oy + 25)
        for side in (-1, 1):
            sx = ox + 2 if side < 0 else ox + 13
            g.rect(sx, oy + 12, sx + 1, oy + 13, "o")                 # shoulder
            ex = sx - 3 if side < 0 else sx + 3                       # elbow
            g.rect(min(sx, ex) + (0 if side < 0 else 2), oy + 13,
                   max(sx, ex) - (2 if side < 0 else 0) + 1, oy + 14, "d")
            g.rect(ex, oy + 12, ex + 1, oy + 14, "c")
            g.rect(ex, oy + 8, ex + 1, oy + 11, "d")                  # forearm up
            g.px(ex - 1, oy + 7, "d")
            g.px(ex + 2, oy + 7, "d")
        lx, rx = ox - 1 + 0.5, ox + 16 + 0.5
        bx = int(round(lx + (rx - lx) * t))
        by = int(round(oy + 5 - 44 * t * (1 - t)))
        g.rect(bx, by, bx + 1, by + 1, "R")
        g.px(bx, by, "c")
        cels.append(Cel(g.rows(), droid.CMAP))
    return cels


def view4():
    import droid
    return [[Cel(droid.front(eyes="E"), droid.CMAP)], [Cel(droid.front(), droid.CMAP)],
            juggle_cels("E"), juggle_cels("e")]


def view5():
    cels = []
    for k in range(3):
        def d(v, ox, oy, k=k):
            v.rect(0, 0, 12, 14, GREEN)
            hs = (2, 6, 3, 9, 4, 1, 7, 3, 5, 2, 8, 4, 2)
            for i in range(13):
                h = hs[(i + k * 4) % 13]
                v.vline(i, 7 - h // 2, 7 + h // 2, LGREEN)
        cels.append(layer_cel(d, 13, 15))
    return [cels]


def view6():
    import flat
    loops = []
    for landed in (False, True):
        cels = []
        for fl in ((0, 1, 2, 1) if not landed else (0,)):   # the beams flicker
            def d(v, ox, oy, landed=landed, fl=fl):
                flat.vex_ship(v, 2, 30, landed, fl)
            h = 58 if not landed else 38
            cels.append(layer_cel(d, 46, h))
        loops.append(cels)
    return loops


def view7():
    import rients
    calm = rients.SIT_BIG
    typing = [r for r in calm]
    typing[19] = typing[19][:14] + "pp.s"           # the hand lifts
    typing[20] = typing[20][:15] + "..."
    return [[Cel(calm, rients.CMAP), Cel(typing, rients.CMAP)],
            [Cel(rients.SIT_BIG_SCARED, rients.CMAP)]]


def view8():
    import flat
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            flat.vex_big(v, 0, 60, stride=k)
        cels.append(layer_cel(d, 27, 61))
    return [cels]


def view9():
    def d(v, ox, oy):
        v.rect(0, 0, 4, 6, WHITE)
    return [[layer_cel(d, 5, 7)]]


def view10():
    """The Finders Keepers as she is now: patched up with the old grey
    plates and the dented grey nose (GGW 1, the end of part 3), half size,
    engines firing."""
    from room23_parking import SHIP_MAP, ship_rows
    from part3_ship import patch_rows
    return [[Cel(patch_rows(ship_rows(0.5, f, legs=False), 0.5), SHIP_MAP) for f in (1, 2)]]


def view11():
    def d(v, ox, oy):
        v.hline(0, 6, 0, DGREY)
    return [[layer_cel(d, 7, 1)]]


def view12():
    import shop
    happy = [r for r in shop.MURGLE_TOP]
    happy[5] = ".kGkkGkkGk."                 # eyes shut tight
    happy[6] = ".kCGGGGGCk."                 # tears
    happy[8] = "..kGrrrGk.."
    cm = dict(shop.MURGLE, C=LCYAN)
    return [[Cel(shop.MURGLE_TOP, shop.MURGLE)], [Cel(happy, cm)]]


def view13():
    """The open fuse box (on the shop wall at x 78..88, y 86..100): its door
    swung open to the left, three fuses inside."""
    loops = []
    for fixed in (False, True):
        def d(v, ox, oy, fixed=fixed):
            v.rect(5, 0, 15, 14, BLACK)                  # the box, open
            v.rect(6, 1, 14, 13, DGREY)
            for fx in (7, 10, 13):                       # three fuses
                v.rect(fx, 3, fx + 1, 10, LGREY)
                v.px(fx, 3, WHITE)
            if fixed:                                    # the ring-pull
                v.rect(10, 3, 11, 10, DGREY)
                v.rect(9, 4, 12, 7, LGREY)
                v.rect(10, 5, 11, 6, DGREY)
                v.vline(10, 8, 10, LGREY)
            else:                                        # burnt black
                v.rect(10, 3, 11, 10, BLACK)
                v.px(11, 5, RED)
            v.poly([(0, 2), (4, 0), (4, 14), (0, 12)], LGREY)   # the door
            v.line(0, 2, 4, 0, BLACK)
            v.line(0, 12, 4, 14, BLACK)
            v.vline(0, 2, 12, BLACK)
            v.px(2, 7, YELLOW)
        loops.append([layer_cel(d, 16, 15)])
    return loops


def view14():
    import flight
    return flight.ship_cels()


def view15():
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rows = patch_rows(ship_rows(0.6, 0, legs=True), 0.6)
    h = len(rows)
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            stamp(v, 0, h - 1, rows, SHIP_MAP)
            for lx in (8, 32):                       # landing lights
                for i in range(1, 15):
                    for dx in range(-i // 3, i // 3 + 1):
                        if (lx + dx + i + k) % 2 == 0:
                            v.px(lx + dx, h - 2 + i, YELLOW)
        cels.append(layer_cel(d, len(rows[0]), h + 14))
    return [cels]


def build(out_dir, preview_dir=None):
    import rients
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    views = {0: view0(), 1: rients.loops(), 2: view2(), 3: view3(), 4: view4(),
             5: view5(), 6: view6(), 7: view7(), 8: view8(), 9: view9(),
             10: view10(), 11: view11(), 12: view12(), 13: view13(),
             14: view14(), 15: view15()}
    for num, loops in views.items():
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(loops))
    import plum
    import droid
    import death
    plum.build(out_dir)
    droid.build(out_dir)
    death.build(out_dir)
    os.remove(f"{out_dir}/view/73.agiview")
    if preview_dir:
        cels = [c for n in (2, 3, 4, 5, 6, 7, 8, 10) for l in views[n] for c in l]
        preview_cels(cels, f"{preview_dir}/views.png", scale=4)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
