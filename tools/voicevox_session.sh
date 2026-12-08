#!/usr/bin/env bash
# The voice engine inside a chat session (the file of japan-remix-video-factory, brought here on 8/12/2026):
# VOICEVOX 0.26.1 (the version of the workflow), answering on 127.0.0.1:50021. With it `python tools/readings.py`
# measures the length of a story instead of estimating it. The videos themselves are still voiced on GitHub.
#
#   bash tools/voicevox_session.sh          fetch it once (1.9 GB from its GitHub release, into ~/.cache/voicevox),
#                                           start it if it is not answering, wait until it answers
#   bash tools/voicevox_session.sh stop     stop it
#
# The voice is 青山龍星 (ノーマル) for every video (common rule 21): tools/readings.py asks the engine for it by name.
set -uo pipefail
VERSION=0.26.1
HOME_DIR=${VOICEVOX_HOME:-$HOME/.cache/voicevox}
BASE=https://github.com/VOICEVOX/voicevox_engine/releases/download/$VERSION
NAME=voicevox_engine-linux-cpu-x64-$VERSION
answers() { curl -fs --max-time 3 http://127.0.0.1:50021/version >/dev/null 2>&1; }

if [[ ${1:-} == stop ]]; then
  if ! answers; then echo "voicevox: was not running"; exit 0; fi
  # the engine runs as "./run --host …" (started from its own folder, below); the pattern is anchored so that it
  # never matches the shell that runs this command
  pkill -f "^\./run --host 127.0.0.1 --port 50021"; pkill -f "^$HOME_DIR/.*run --host 127.0.0.1 --port 50021"; sleep 1
  if answers; then echo "voicevox: still answering (stop it by hand)"; exit 1; fi
  echo "voicevox: stopped"; exit 0
fi
if answers; then echo "voicevox: already answering ($(curl -fs http://127.0.0.1:50021/version))"; exit 0; fi

RUN=$(find "$HOME_DIR" -maxdepth 3 -type f -name run 2>/dev/null | head -1)
if [[ -z $RUN ]]; then
  mkdir -p "$HOME_DIR/parts" && cd "$HOME_DIR/parts" || exit 1
  for part in $(curl -fsSL --retry 3 --max-time 60 "$BASE/$NAME.7z.txt"); do
    [[ -s $part ]] || curl -fsSL --retry 3 --max-time 1800 -o "$part.tmp" "$BASE/$part" && mv "$part.tmp" "$part" \
      || { echo "voicevox: could not download $part"; exit 1; }
  done
  python3 -m pip install -q py7zr >/dev/null 2>&1 || { echo "voicevox: could not install py7zr"; exit 1; }
  cat "$NAME".7z.* > "$HOME_DIR/engine.7z" \
    && python3 -c "import py7zr, sys; py7zr.SevenZipFile(sys.argv[1]).extractall(sys.argv[2])" "$HOME_DIR/engine.7z" "$HOME_DIR" \
    || { echo "voicevox: could not unpack the engine"; exit 1; }
  rm -rf "$HOME_DIR/engine.7z" "$HOME_DIR/parts"
  RUN=$(find "$HOME_DIR" -maxdepth 3 -type f -name run | head -1)
  [[ -n $RUN ]] || { echo "voicevox: no 'run' in the unpacked engine"; exit 1; }
  chmod +x "$RUN"
fi
# exec: the engine takes the place of the subshell, so nothing else holds this script's output open (a caller that
# reads it through a pipe would wait for the engine to end)
(cd "$(dirname "$RUN")" && exec nohup ./run --host 127.0.0.1 --port 50021 > "$HOME_DIR/engine.log" 2>&1 < /dev/null) &
for _ in $(seq 60); do
  if answers; then echo "voicevox: answering ($(curl -fs http://127.0.0.1:50021/version))"; exit 0; fi
  sleep 2
done
echo "voicevox: started but not answering after 2 minutes (see $HOME_DIR/engine.log)"; exit 1
