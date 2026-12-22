#!/bin/bash
# Run the built game headless in ScummVM and take screenshots.
# usage: runshot.sh <gamedir> <outprefix> <scriptfile>
# script lines: "wait SECONDS" | "key KEYS" | "type TEXT" | "shot NAME"
GAME=$1; OUT=$2; SCRIPT=$3
export SDL_AUDIODRIVER=dummy DISPLAY=:${XDISP:-99}
Xvfb :${XDISP:-99} -screen 0 1024x768x24 >/dev/null 2>&1 &
XPID=$!
sleep 1
SAVES=${SAVES:-/tmp/scummvm-saves-${XDISP:-99}}; mkdir -p "$SAVES"
/usr/games/scummvm --gfx-mode=opengl --no-fullscreen --window-size=640,400 \
  --savepath="$SAVES" --path="$GAME" --auto-detect >/tmp/scummvm-run-${XDISP:-99}.log 2>&1 &
SPID=$!
WIN=""
for i in $(seq 1 30); do
  sleep 1
  WIN=$(xdotool search --onlyvisible --name "AGI" 2>/dev/null | tail -1)
  [ -n "$WIN" ] && break
done
sleep 1
xdotool mousemove 1000 760
xdotool windowfocus "$WIN" 2>/dev/null
while IFS= read -r line; do
  cmd=${line%% *}; arg=${line#* }
  case $cmd in
    wait) sleep "$arg";;
    key) for k in $arg; do xdotool keydown $k; sleep 0.15; xdotool keyup $k; sleep 0.25; done;;
    type) xdotool type --delay 60 "$arg";;
    shot) timeout 10 import -window "$WIN" "${OUT}_${arg}.png";;
  esac
done < "$SCRIPT"
kill $SPID 2>/dev/null; sleep 0.5; kill $XPID 2>/dev/null
