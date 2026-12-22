#!/bin/bash
# Install everything needed to build and test the game in a fresh container.
# Safe to run more than once.
set -e
cd "$(dirname "$0")/.."
command -v agikit >/dev/null || npm install -g @agikit/cli@0.8.2
# A copy of agikit for this project: agikit fills a VOL file only up to
# 144 KB ("for testing purposes"), and with at most 16 volumes the game no
# longer fits. The copy in .agikit uses the real AGI v2 limit of 1 MB.
if [ ! -f .agikit/cli/dist/cli.js ]; then
  mkdir -p .agikit
  cp -r "$(npm root -g)/@agikit/cli" .agikit/
  sed -i 's|^const MAX_VOLUME_SIZE = 144 \* 1024;.*|const MAX_VOLUME_SIZE = 0xfffff;|' \
    .agikit/cli/node_modules/@agikit/core/dist/Build/WriteResources.js
fi
python3 -c "import numpy" 2>/dev/null || pip install numpy
missing=""
for p in scummvm xvfb xdotool imagemagick zip; do
  dpkg -s "$p" >/dev/null 2>&1 || missing="$missing $p"
done
if [ -n "$missing" ]; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq $missing
fi
echo "Setup OK"
