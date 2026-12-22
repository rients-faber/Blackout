#!/usr/bin/env python3
"""Turn the v2 build (LOGDIR, PICDIR, VIEWDIR, SNDDIR, VOL.n) into the AGI v3
layout under the game's own name (GGWDIR, GGWVOL.n), plus a WinAGI GGW.WAG
with the game's title.

Why: ScummVM recognises AGI v2 games by the file name LOGDIR alone, so "Add
Game..." lists a dozen look-alike games ("unknown variant") above ours. With
the v3 layout there is no LOGDIR: only the fallback detector answers, and it
takes the title from the .wag file. The resources stay uncompressed (in v3 a
resource whose two sizes are equal is read as it is, logic messages still
encrypted as in v2), so nothing about the game itself changes.

    python3 tools/make_v3.py build OUTDIR [version]
"""

import os
import struct
import sys

NAME = os.environ.get("AGI_NAME", "BLKO")
TITLE = os.environ.get("AGI_TITLE", "Blackout")
AGI_VERSION = "3.002.149"


def read_dir(path):
    data = open(path, "rb").read()
    out = []
    for i in range(0, len(data) - 2, 3):
        b0, b1, b2 = data[i:i + 3]
        if b0 == 0xFF and b1 == 0xFF and b2 == 0xFF:
            out.append(None)
        else:
            out.append((b0 >> 4, ((b0 & 0x0F) << 16) | (b1 << 8) | b2))
    return out


def wag_property(code, text):
    data = text.encode("latin-1")
    return struct.pack("<BBBH", code, 0, 0, len(data)) + data


def main(src, dst, version="1.0"):
    os.makedirs(dst, exist_ok=True)
    vols = {}
    for f in os.listdir(src):
        if f.upper().startswith("VOL."):
            vols[int(f.split(".")[1])] = open(os.path.join(src, f), "rb").read()
    new_vols = {n: bytearray() for n in vols}
    dirs = []
    for kind in ("LOGDIR", "PICDIR", "VIEWDIR", "SNDDIR"):
        entries = []
        for e in read_dir(os.path.join(src, kind)):
            if e is None:
                entries.append(b"\xff\xff\xff")
                continue
            vol, off = e
            v = vols[vol]
            assert v[off:off + 2] == b"\x12\x34", (kind, vol, off)
            size = v[off + 3] | (v[off + 4] << 8)
            res = v[off + 5:off + 5 + size]
            nv = new_vols[vol]
            noff = len(nv)
            nv += b"\x12\x34" + bytes([vol]) + struct.pack("<HH", size, size) + res
            entries.append(bytes([(vol << 4) | (noff >> 16), (noff >> 8) & 0xFF, noff & 0xFF]))
            assert noff < 1 << 20
        dirs.append(b"".join(entries))
    head = 8
    offs = []
    for d in dirs:
        offs.append(head)
        head += len(d)
    open(os.path.join(dst, NAME + "DIR"), "wb").write(struct.pack("<4H", *offs) + b"".join(dirs))
    for n, nv in new_vols.items():
        open(os.path.join(dst, f"{NAME}VOL.{n}"), "wb").write(nv)
    for f in ("OBJECT", "WORDS.TOK"):
        open(os.path.join(dst, f), "wb").write(open(os.path.join(src, f), "rb").read())
    wag = (wag_property(129, TITLE) + wag_property(131, NAME) +
           wag_property(132, AGI_VERSION) +
           b"WINAGI v1.0     ")
    open(os.path.join(dst, NAME + ".WAG"), "wb").write(wag)


if __name__ == "__main__":
    main(*sys.argv[1:])
