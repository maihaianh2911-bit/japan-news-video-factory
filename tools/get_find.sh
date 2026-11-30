#!/bin/bash
# Take the files of a story's find folder from the `renders` branch one by one, without fetching the branch (it
# holds every video: a first `git fetch` of it takes minutes and gigabytes).
#
#   tools/get_find.sh <story name> <out dir>              index.json, status.json and every sheet_<k>.jpg
#   tools/get_find.sh <story name> <out dir> 3-2.jpg …    the named files (a picture in full size, a clip, a piece of music)
#   tools/get_find.sh --picks stories/<name>.json <out dir>   index.json, status.json and every file the story picks
#
# The files land in <out dir>/<story name>/find/, the folder `python -m news --story … --pictures <that folder>`
# and `tools/review_picks.py` read. Needs `gh` (REST). REPO=<owner>/<name> when the checkout's remote does not say.
set -e
R=${REPO:-$(git -C "$(dirname "$0")/.." remote get-url origin | sed -E 's#(\.git)?/?$##; s#.*[:/]([^/]+/[^/]+)$#\1#')}
raw() { gh api "repos/$R/contents/$1?ref=renders" -H "Accept: application/vnd.github.raw"; }
if [ "$1" = "--picks" ]; then
  J=$2; N=$(basename "$J" .json); O=$3/$N/find; mkdir -p "$O"
  gh api "repos/$R/contents/$N/find?ref=renders" --jq '.[].name' > "$O/.list"
  picks=$(python3 - "$J" <<'PY'
import json, sys
story = json.load(open(sys.argv[1])); out = set()
def add(p):
    if isinstance(p, str): out.add(p)
    elif isinstance(p, dict) and "pick" in p: out.add(p["pick"])
    elif isinstance(p, list): [add(x) for x in p]
for scene in story["scenes"]:
    add(scene.get("photo")); add(scene.get("product"))
music = story.get("music")
if isinstance(music, dict) and "pick" in music: out.add(music["pick"])
print(" ".join(sorted(out)))
PY
)
  for f in index.json status.json; do raw "$N/find/$f" > "$O/$f"; done
  for p in $picks; do
    for f in $(grep -E "^$p\.[a-z0-9]+$" "$O/.list"); do [ -s "$O/$f" ] || raw "$N/find/$f" > "$O/$f"; done
  done
  rm -f "$O/.list"
else
  N=$1; O=$2/$N/find; shift 2; mkdir -p "$O"
  if [ $# -eq 0 ]; then
    rm -f "$O/index.json" "$O/status.json"
    set -- $(gh api "repos/$R/contents/$N/find?ref=renders" --jq '.[].name' | grep -E '^(index\.json|status\.json|sheet_[0-9]+\.jpg)$')
  fi
  for f in "$@"; do [ -s "$O/$f" ] || raw "$N/find/$f" > "$O/$f"; done
fi
echo "$O: $(ls "$O" | wc -l) files"
