#!/bin/bash
# Render one animation of this folder to an mp4 for a story: the clip is then asked for like a picture, with a
# search "file:stories/media/<story>/<name>.mp4" (the find stage keeps a still of its middle for the sheet).
#
#   bash tools/uchu_anim/render.sh <composition id> stories/media/<story>/<name>.mp4 [--props='{"seconds": 3.6}']
#
# "seconds" sets the length of the clip (default 4.5; at most 5): give it the time the picture has on screen plus
# half a second, the time in which the next picture fades in over it (a shorter clip is slowed down, a longer one
# is cut). What the clip tells should be over half a second before its end.
#
# Run `npm install` here once, and `python tools/uchu_anim/prep.py <planet picture>` before it. No sound, H.264.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$(realpath -m "$2")
BROWSER=${REMOTION_BROWSER:-$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | head -1)}
cd "$HERE"
npx remotion render src/index.ts "$1" "$OUT" --codec=h264 --crf=${CRF:-18} --muted --log=warn "${@:3}" \
  ${BROWSER:+--browser-executable="$BROWSER"}
echo "$OUT"
