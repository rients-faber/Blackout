"""Asset toolchain for Galaxy Gone Wrong.

Turns Python-drawn bitmaps into AGI PIC resources, ASCII sprites into VIEW
resources, and note lists into PCjr SOUND resources. All output is raw AGI v2
resource data that agikit copies straight into VOL.0.
"""

from collections import deque

import numpy as np
from PIL import Image

W, H = 160, 168

# EGA palette, AGI color numbers 0-15.
EGA = [
    (0x00, 0x00, 0x00), (0x00, 0x00, 0xAA), (0x00, 0xAA, 0x00), (0x00, 0xAA, 0xAA),
    (0xAA, 0x00, 0x00), (0xAA, 0x00, 0xAA), (0xAA, 0x55, 0x00), (0xAA, 0xAA, 0xAA),
    (0x55, 0x55, 0x55), (0x55, 0x55, 0xFF), (0x55, 0xFF, 0x55), (0x55, 0xFF, 0xFF),
    (0xFF, 0x55, 0x55), (0xFF, 0x55, 0xFF), (0xFF, 0xFF, 0x55), (0xFF, 0xFF, 0xFF),
]

BLACK, BLUE, GREEN, CYAN, RED, MAGENTA, BROWN, LGREY = range(8)
DGREY, LBLUE, LGREEN, LCYAN, LRED, LMAGENTA, YELLOW, WHITE = range(8, 16)


def band(y):
    """Priority an object standing with its baseline on row y gets."""
    if y < 48:
        return 4
    return min(14, (y - 48) // 12 + 5)


# ---------------------------------------------------------------------------
# Canvas: a 160x168 layer with simple drawing primitives
# ---------------------------------------------------------------------------

class Layer:
    def __init__(self, fill):
        self.a = np.full((H, W), fill, dtype=np.uint8)

    def px(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.a[y, x] = c

    def rect(self, x1, y1, x2, y2, c):
        """Filled rectangle, inclusive corners."""
        x1, x2 = sorted((x1, x2))
        y1, y2 = sorted((y1, y2))
        if x2 < 0 or y2 < 0 or x1 >= W or y1 >= H:
            return          # wholly off the screen (a negative end would wrap)
        self.a[max(0, y1):min(H, y2 + 1), max(0, x1):min(W, x2 + 1)] = c

    def frame(self, x1, y1, x2, y2, c):
        self.hline(x1, x2, y1, c)
        self.hline(x1, x2, y2, c)
        self.vline(x1, y1, y2, c)
        self.vline(x2, y1, y2, c)

    def hline(self, x1, x2, y, c):
        self.rect(x1, y, x2, y, c)

    def vline(self, x, y1, y2, c):
        self.rect(x, y1, x, y2, c)

    def line(self, x1, y1, x2, y2, c):
        n = max(abs(x2 - x1), abs(y2 - y1), 1)
        for i in range(n + 1):
            self.px(round(x1 + (x2 - x1) * i / n), round(y1 + (y2 - y1) * i / n), c)

    def poly(self, pts, c):
        """Filled polygon (even-odd scanline), pts as [(x, y), ...]."""
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(H - 1, max(ys)) + 1):
            xs = []
            for i in range(len(pts)):
                (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % len(pts)]
                if ya == yb:
                    continue
                if min(ya, yb) <= y + 0.5 < max(ya, yb):
                    xs.append(xa + (y + 0.5 - ya) * (xb - xa) / (yb - ya))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.hline(round(xs[i]), round(xs[i + 1]) - 1, y, c)
        for i in range(len(pts)):
            self.line(*pts[i], *pts[(i + 1) % len(pts)], c)

    def ellipse(self, cx, cy, rx, ry, c):
        for y in range(cy - ry, cy + ry + 1):
            dy = (y - cy) / ry if ry else 0
            if abs(dy) > 1:
                continue
            dx = rx * (1 - dy * dy) ** 0.5
            self.hline(round(cx - dx), round(cx + dx), y, c)

    def dither(self, x1, y1, x2, y2, c1, c2):
        """Checkerboard of two colors."""
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                self.px(x, y, c1 if (x + y) % 2 == 0 else c2)

    def sprite(self, x, y, rows, cmap):
        """Stamp ASCII art; characters missing from cmap are transparent."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in cmap:
                    self.px(x + i, y + j, cmap[ch])


class Picture:
    """A visual layer (default white) plus a priority layer (default 4)."""

    def __init__(self):
        self.vis = Layer(WHITE)
        self.pri = Layer(4)

    def encode(self):
        out = bytearray()
        out += _encode_layer(self.vis.a, WHITE, 0xF0)
        out += b"\xF1"  # visual off
        out += _encode_layer(self.pri.a, 4, 0xF2)
        out += b"\xF3\xFF"
        return bytes(out)

    def save(self, path):
        data = self.encode()
        check = decode_pic(data)
        assert (check[0] == self.vis.a).all(), "visual encode mismatch"
        assert (check[1] == self.pri.a).all(), "priority encode mismatch"
        with open(path, "wb") as f:
            f.write(data)
        return len(data)

    def preview(self, path, scale=4, with_pri=True):
        img = render(self.vis.a, scale)
        if with_pri:
            pimg = render(self.pri.a, scale)
            both = Image.new("RGB", (img.width * 2 + 8, img.height), (40, 40, 40))
            both.paste(img, (0, 0))
            both.paste(pimg, (img.width + 8, 0))
            img = both
        img.save(path)


def render(arr, scale=4):
    """Render a color-index array at AGI aspect (each pixel 2 wide)."""
    pal = np.array(EGA, dtype=np.uint8)
    rgb = pal[arr]
    img = Image.fromarray(rgb, "RGB")
    return img.resize((arr.shape[1] * 2 * scale, arr.shape[0] * scale), Image.NEAREST)


def _components(mask):
    """4-connected components of a boolean mask, as lists of (y, x)."""
    seen = np.zeros_like(mask, dtype=bool)
    comps = []
    ys, xs = np.nonzero(mask)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]:
            continue
        comp = []
        q = deque([(y0, x0)])
        seen[y0, x0] = True
        while q:
            y, x = q.popleft()
            comp.append((y, x))
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        comps.append(comp)
    return comps


def _runs(pixels):
    """Horizontal runs from a set of (y, x) pixels."""
    rows = {}
    for y, x in pixels:
        rows.setdefault(y, []).append(x)
    runs = []
    for y in sorted(rows):
        xs = sorted(rows[y])
        start = prev = xs[0]
        for x in xs[1:]:
            if x != prev + 1:
                runs.append((y, start, prev))
                start = x
            prev = x
        runs.append((y, start, prev))
    return runs


def _encode_layer(arr, default, setcolor):
    """Encode one layer as: per color, border runs as lines + fills for interiors.

    Fill in AGI floods the 4-connected area still at the default color, so a
    region's interior is safely enclosed once its border pixels are drawn.
    """
    out = bytearray()
    for c in range(16):
        if c == default:
            continue
        mask = arr == c
        if not mask.any():
            continue
        out += bytes([setcolor, c])
        fills = []
        for comp in _components(mask):
            cset = set(comp)
            border, interior = [], []
            for y, x in comp:
                if all((ny, nx) in cset for ny, nx in
                       ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1))):
                    interior.append((y, x))
                else:
                    border.append((y, x))
            if len(interior) < 12:
                border += interior
                interior = []
            for y, x1, x2 in _runs(border):
                out += bytes([0xF6, x1, y] + ([x2, y] if x2 != x1 else []))
            if interior:
                iset = set(interior)
                for icomp in _components(_mask_of(iset)):
                    y, x = icomp[0]
                    fills.append((x, y))
        for i in range(0, len(fills), 60):
            out += b"\xF8" + bytes(v for xy in fills[i:i + 60] for v in xy)
    return out


def _mask_of(pixels):
    m = np.zeros((H, W), dtype=bool)
    for y, x in pixels:
        m[y, x] = True
    return m


def decode_pic(data):
    """Minimal PIC interpreter for the subset we emit (lines + fills)."""
    vis = np.full((H, W), WHITE, dtype=np.uint8)
    pri = np.full((H, W), 4, dtype=np.uint8)
    vc = pc = None
    i = 0

    def args():
        nonlocal i
        vals = []
        while i < len(data) and data[i] < 0xF0:
            vals.append(data[i])
            i += 1
        return vals

    def plot(x, y):
        if vc is not None:
            vis[y, x] = vc
        if pc is not None:
            pri[y, x] = pc

    while i < len(data):
        op = data[i]
        i += 1
        if op == 0xFF:
            break
        if op == 0xF0:
            vc = data[i]; i += 1
        elif op == 0xF1:
            vc = None
        elif op == 0xF2:
            pc = data[i]; i += 1
        elif op == 0xF3:
            pc = None
        elif op == 0xF6:
            v = args()
            pts = list(zip(v[0::2], v[1::2]))
            plot(*pts[0])
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                assert y1 == y2
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    plot(x, y1)
        elif op == 0xF8:
            v = args()
            for x, y in zip(v[0::2], v[1::2]):
                if vc is not None:
                    _flood(vis, x, y, WHITE, vc)
                else:
                    _flood(pri, x, y, 4, pc)
        else:
            raise ValueError(f"unexpected opcode {op:#x}")
    return vis, pri


def _flood(arr, x, y, target, c):
    if arr[y, x] != target or c == target:
        return
    q = deque([(y, x)])
    arr[y, x] = c
    while q:
        y, x = q.popleft()
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < H and 0 <= nx < W and arr[ny, nx] == target:
                arr[ny, nx] = c
                q.append((ny, nx))


# ---------------------------------------------------------------------------
# VIEW resources
# ---------------------------------------------------------------------------

class Cel:
    """A sprite frame from ASCII rows; chars not in cmap are transparent."""

    def __init__(self, rows, cmap):
        width = max(len(r) for r in rows)
        self.pix = [[cmap.get(ch) for ch in r.ljust(width)] for r in rows]
        self.w, self.h = width, len(rows)

    def mirrored(self):
        c = Cel.__new__(Cel)
        c.pix = [list(reversed(r)) for r in self.pix]
        c.w, c.h = self.w, self.h
        return c

    def encode(self):
        used = {p for r in self.pix for p in r if p is not None}
        trans = next(c for c in range(16) if c not in used)
        out = bytearray([self.w, self.h, trans])
        for row in self.pix:
            row = [trans if p is None else p for p in row]
            while row and row[-1] == trans:
                row.pop()
            i = 0
            while i < len(row):
                n = 1
                while i + n < len(row) and row[i + n] == row[i] and n < 15:
                    n += 1
                out.append((row[i] << 4) | n)
                i += n
            out.append(0)
        return bytes(out)


def build_view(loops, description=None):
    """loops: list of lists of Cel."""
    header_len = 5 + 2 * len(loops)
    loop_blobs = []
    for cels in loops:
        cel_data = [c.encode() for c in cels]
        off = 1 + 2 * len(cels)
        offs = []
        for d in cel_data:
            offs.append(off)
            off += len(d)
        blob = bytearray([len(cels)])
        for o in offs:
            blob += o.to_bytes(2, "little")
        for d in cel_data:
            blob += d
        loop_blobs.append(bytes(blob))
    out = bytearray([1, 1, len(loops), 0, 0])
    off = header_len
    for b in loop_blobs:
        out += off.to_bytes(2, "little")
        off += len(b)
    for b in loop_blobs:
        out += b
    if description:
        out[3:5] = len(out).to_bytes(2, "little")
        out += description.encode("ascii") + b"\0"
    return bytes(out)


def preview_cels(cels, path, scale=6, bg=(60, 60, 90)):
    pal = EGA
    wsum = sum(c.w * 2 + 2 for c in cels)
    hmax = max(c.h for c in cels)
    img = Image.new("RGB", (wsum, hmax), bg)
    x0 = 0
    for c in cels:
        for y, row in enumerate(c.pix):
            for x, p in enumerate(row):
                if p is not None:
                    img.putpixel((x0 + x * 2, y), pal[p])
                    img.putpixel((x0 + x * 2 + 1, y), pal[p])
        x0 += c.w * 2 + 2
    img.resize((img.width * scale, img.height * scale), Image.NEAREST).save(path)


# ---------------------------------------------------------------------------
# SOUND resources (IBM PCjr, 3 tone voices + noise)
# ---------------------------------------------------------------------------

NOTE_NAMES = {"C": 0, "C#": 1, "DB": 1, "D": 2, "D#": 3, "EB": 3, "E": 4, "F": 5,
              "F#": 6, "GB": 6, "G": 7, "G#": 8, "AB": 8, "A": 9, "A#": 10, "BB": 10, "B": 11}


def note_hz(name):
    """'A4' -> 440.0; 'R' -> None (rest)."""
    if name.upper() == "R":
        return None
    n, octave = name[:-1].upper(), int(name[-1])
    semis = NOTE_NAMES[n] + 12 * (octave + 1) - 69
    return 440.0 * 2 ** (semis / 12)


def tone_voice(notes, chan, ticks_per_unit, vol=2, gap=1):
    """notes: list of (name, units). Each note is followed by a tiny gap so
    repeated notes are articulated."""
    out = bytearray()
    for name, units in notes:
        dur = round(units * ticks_per_unit)
        hz = note_hz(name)
        if hz is None:
            out += _tone(dur, 1, chan, 15)
            continue
        div = max(1, min(1023, round(111860 / hz)))
        g = gap if dur > gap + 1 else 0
        out += _tone(dur - g, div, chan, vol)
        if g:
            out += _tone(g, div, chan, 15)
    return bytes(out) + b"\xFF\xFF"


def _tone(dur, div, chan, att):
    return bytes([dur & 0xFF, dur >> 8, (div >> 4) & 0x3F,
                  0x80 | (chan << 5) | (div & 0x0F), 0x90 | (chan << 5) | att])


def noise_voice(events):
    """events: list of (ticks, kind, att) where kind 0-7 is the noise byte
    (bit 2 = white noise, bits 0-1 = rate) and att 15 = silence."""
    out = bytearray()
    for dur, kind, att in events:
        out += bytes([dur & 0xFF, dur >> 8, 0, 0xE0 | kind, 0xF0 | att])
    return bytes(out) + b"\xFF\xFF"


def build_sound(voices):
    """voices: up to 4 encoded voice blobs (3 tone + noise)."""
    empty = b"\xFF\xFF"
    voices = list(voices) + [empty] * (4 - len(voices))
    out = bytearray(8)
    off = 8
    for i, v in enumerate(voices):
        out[i * 2:i * 2 + 2] = off.to_bytes(2, "little")
        off += len(v)
    for v in voices:
        out += v
    return bytes(out)


def pad_cels(cels, right=True):
    """Pad cels to a common size, aligned bottom-right (or bottom-left), so an
    animation stays anchored when cels have different shapes."""
    w = max(c.w for c in cels)
    h = max(c.h for c in cels)
    out = []
    for c in cels:
        n = Cel.__new__(Cel)
        n.w, n.h = w, h
        pad = [None] * (w - c.w)
        n.pix = [[None] * w for _ in range(h - c.h)]
        n.pix += [(pad + r) if right else (r + pad) for r in c.pix]
        out.append(n)
    return out
