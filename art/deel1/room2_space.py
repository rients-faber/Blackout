"""PIC 2: deep space exterior with the planet. VIEW 26: Stanley's little ship."""

from agi import *
from title import ASPECT, starfield


def big_planet(layer, cx, cy, r):
    from cutaway import jungle_color
    for y in range(max(0, cy - r), min(167, cy + r) + 1):
        dy = (y - cy) / r
        half = r * ASPECT * max(0.0, 1 - dy * dy) ** 0.5
        for x in range(max(0, round(cx - half)), min(159, round(cx + half)) + 1):
            nx = (x - cx) / (r * ASPECT)
            layer.px(x, y, jungle_color(nx, dy, x, y))
    # thin atmosphere glow on the lit edge
    for y in range(max(0, cy - r), min(167, cy + r) + 1):
        dy = (y - cy) / r
        half = r * ASPECT * max(0.0, 1 - dy * dy) ** 0.5
        x = round(cx - half) - 1
        if 0 <= x < 160 and dy < 0.6:
            layer.px(x, y, LCYAN if abs(dy) < 0.5 else CYAN)


SHIP = [
    "..........gggg..............",
    "........ggWWWWgg............",
    "..ddd.ggWWWWWWCCCg..........",
    ".dgggggWWWWWWWCCCCgg........",
    "dggWWWWWWWWWWWWWWWWWggg.....",
    "dgWWrWWWWWdWWWWWWWWWWWWgg...",
    "OdgWWWWWWWdWWWWWWWWWWWWWWgg.",
    "YOdgggggggdgggggggggggggggggd",
    "OdddddbddddddddddddbdddddddD.",
    "..dDDd..........dDDd.........",
]

SHIP_MAP = {"g": LGREY, "W": WHITE, "C": LCYAN, "d": DGREY, "D": BLACK,
            "r": BROWN, "b": BROWN, "O": LRED, "Y": YELLOW}


def ship_cels():
    a = Cel(SHIP, SHIP_MAP)
    flicker = [r.replace("Y", "O", 1) if i == 7 else r.replace("O", "Y") for i, r in enumerate(SHIP)]
    b = Cel(flicker, SHIP_MAP)
    # nose-down version: shear each column downward toward the nose
    w = max(len(r) for r in SHIP)
    grid = [r.ljust(w, ".") for r in SHIP]
    h = len(grid) + 6
    tilted = [["."] * w for _ in range(h)]
    for x in range(w):
        dy = x * 6 // w
        for y, row in enumerate(grid):
            if row[x] != ".":
                tilted[y + dy][x] = row[x]
    c = Cel(["".join(r) for r in tilted], SHIP_MAP)
    return [[a, b], [c, c]]


def nebula(layer):
    """A big bluish nebula drifting across the background."""
    import math
    for y in range(0, 120):
        for x in range(0, 160):
            # a diagonal band, broken up into clouds
            band = 1 - abs((x * 0.9 - y * 1.3) - 10) / 45
            if band <= 0:
                continue
            n = (math.sin(x * 0.21 + y * 0.07) + math.sin(y * 0.19 - x * 0.05 + 2.0)
                 + math.sin((x + y) * 0.11 + 4.0)) / 3
            v = band + n * 0.5
            if v > 0.75:
                c = LBLUE
            elif v > 0.55:
                c = LBLUE if (x + y) % 2 else BLUE
            elif v > 0.4:
                c = BLUE
            elif v > 0.28:
                c = BLUE if (x + y) % 2 else BLACK
            else:
                continue
            layer.px(x, y, c)


def ring(layer, cx, cy, rx, ry, front):
    """One half of the planet's ring, a wide band of light and dark stripes:
    the back half is drawn before the planet, the front half after it."""
    import math
    bands = [(1.00, WHITE), (0.96, LGREY), (0.92, LGREY), (0.88, DGREY), (0.84, LGREY),
             (0.80, WHITE), (0.76, LGREY)]
    for scale, c in bands:
        for i in range(900):
            t = 2 * math.pi * i / 900
            if (math.sin(t) > 0) != front:
                continue
            layer.px(round(cx + rx * scale * math.cos(t)), round(cy + ry * scale * math.sin(t)), c)


def moon(layer, cx, cy, r, light, dark):
    rx = max(1, round(r * ASPECT))
    layer.ellipse(cx, cy, rx, r, light)
    for y in range(cy - r, cy + r + 1):
        dy = (y - cy) / r
        half = rx * max(0.0, 1 - dy * dy) ** 0.5
        layer.hline(round(cx + half * 0.3), round(cx + half), y, dark)


def build(out_dir, preview_dir=None):
    p = Picture()
    p.vis.rect(0, 0, 159, 167, BLACK)
    nebula(p.vis)
    starfield(p.vis, 7, n=110)
    cx, cy, r = 118, 116, 42
    ring(p.vis, cx, cy, 70, 12, front=False)
    big_planet(p.vis, cx, cy, r)
    ring(p.vis, cx, cy, 70, 12, front=True)
    moon(p.vis, 36, 128, 6, LGREY, DGREY)
    moon(p.vis, 150, 62, 4, LMAGENTA, MAGENTA)
    p.save(f"{out_dir}/pic/2.agipic")
    loops = ship_cels()
    open(f"{out_dir}/view/26.agiview", "wb").write(build_view(loops))
    if preview_dir:
        p.preview(f"{preview_dir}/pic2.png", scale=2, with_pri=False)
        preview_cels(loops[0] + loops[1], f"{preview_dir}/ship.png", scale=6)
