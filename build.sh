#!/bin/bash
# Generate all art/sound resources, then compile the game with agikit.
set -e
cd "$(dirname "$0")"
mkdir -p src/pic src/view src/sound preview
python3 -I tools/genassets.py
python3 -I tools/gen_all.py
python3 -I tools/genlogic.py
# our own copy of agikit (tools/setup.sh), with VOL files of up to 1 MB
agikit="agikit"
[ -f .agikit/cli/dist/cli.js ] && agikit="node .agikit/cli/dist/cli.js"
rm -f build/VOL.*        # old volumes would linger when there are fewer now
out=$($agikit build . 2>&1) || true   # an agikit crash must still print its error
if echo "$out" | grep -q "ERROR\|Error"; then
  echo "$out" | grep -v "^\[INFO\]  \(Compiling\|Reading\|Writing\)"
  exit 1
fi
echo "Build OK: $(du -sh build | cut -f1)"
