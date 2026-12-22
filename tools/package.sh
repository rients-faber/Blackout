#!/bin/bash
# Package the built game for playing in ScummVM.
# usage: tools/package.sh VERSION OUTDIR
# Makes "OUTDIR/Blackout VERSION.zip" with the folder BLACKOUT: the game
# in the AGI v3 layout under its own name (tools/make_v3.py: BLKODIR,
# BLKOVOL.n, BLKO.WAG), so ScummVM's "Add Game..." shows only this game, with
# its title, and none of the look-alike v2 games; and LEESMIJ.txt.
set -e
VER=$1; OUT=$(cd "$2" && pwd)
ROOT=$(cd "$(dirname "$0")/.." && pwd)
TMP=$(mktemp -d)
python3 "$ROOT/tools/make_v3.py" "$ROOT/build" "$TMP/BLACKOUT"
sed -e "s/@VERSION@/$VER/" "$ROOT/tools/LEESMIJ.txt" > "$TMP/BLACKOUT/LEESMIJ.txt"
ZIP="$OUT/Blackout $VER.zip"
rm -f "$ZIP"
(cd "$TMP" && zip -qr "$ZIP" BLACKOUT)
unzip -l "$ZIP"
rm -rf "$TMP"
