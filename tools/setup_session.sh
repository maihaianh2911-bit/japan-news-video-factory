#!/usr/bin/env bash
# What a chat session needs before its first preview, in one go (run it once when the chat starts):
#
#   bash tools/setup_session.sh            the fonts and ffmpeg, the Python packages of the preview and of the picture
#                                          effects, the reading dictionary of tools/readings.py, the display typefaces
#                                          (Shippori Mincho B1; Noto Serif JP for the "fushi" frame of channel 14)
#   bash tools/setup_session.sh listen     … and the speech-to-text of tools/listen.py (a source video's words)
#   bash tools/setup_session.sh cut        … and rembg (cutting a person out of a photograph)
#
# Nothing here stops on a failure: each part says "ok" or "MISSING", and the chat goes on with what it has (the
# preview then says what it could not do: flat pictures, faces not checked, the usual typeface).
set -uo pipefail
cd "$(dirname "$0")/.."
say() { printf '%-28s %s\n' "$1" "$2"; }

if bash tools/install_deps.sh >/dev/null 2>&1; then say "fonts and ffmpeg" ok; else say "fonts and ffmpeg" MISSING; fi

if python3 -m pip install -q -r requirements.txt numpy opencv-python-headless onnxruntime pyopenjtalk >/dev/null 2>&1
then say "python packages" ok; else say "python packages" MISSING; fi

FONT=fonts/ShipporiMinchoB1-ExtraBold.ttf
if [[ ! -s $FONT ]]; then
  mkdir -p fonts
  { curl -fsSL --retry 3 --max-time 120 -o "$FONT.part" \
      https://raw.githubusercontent.com/google/fonts/main/ofl/shipporiminchob1/ShipporiMinchoB1-ExtraBold.ttf \
    && mv "$FONT.part" "$FONT"; } || rm -f "$FONT.part"
fi
if [[ -s $FONT ]]; then say "display typeface" ok; else say "display typeface" MISSING; fi

FONT=fonts/NotoSerifJP-wght.ttf   # the typeface of the "fushi" frame (channel 14)
if [[ ! -s $FONT ]]; then
  mkdir -p fonts
  { curl -fsSL --retry 3 --max-time 180 -o "$FONT.part" \
      "https://raw.githubusercontent.com/google/fonts/main/ofl/notoserifjp/NotoSerifJP%5Bwght%5D.ttf" \
    && mv "$FONT.part" "$FONT"; } || rm -f "$FONT.part"
fi
if [[ -s $FONT ]]; then say "fushi typeface" ok; else say "fushi typeface" MISSING; fi

FONT=fonts/MPLUSRounded1c-ExtraBold.ttf   # rounded TV typeface (channels 4 yasei, 9 shoku, 12 2ch)
if [[ ! -s $FONT ]]; then
  mkdir -p fonts
  { curl -fsSL --retry 3 --max-time 120 -o "$FONT.part" \
      https://raw.githubusercontent.com/google/fonts/main/ofl/mplusrounded1c/MPLUSRounded1c-ExtraBold.ttf \
    && mv "$FONT.part" "$FONT"; } || rm -f "$FONT.part"
fi
if [[ -s $FONT ]]; then say "rounded typeface" ok; else say "rounded typeface" MISSING; fi

FONT=fonts/MPLUS1p-Black.ttf   # ultra-bold TV typeface (channel 7 okane)
if [[ ! -s $FONT ]]; then
  mkdir -p fonts
  { curl -fsSL --retry 3 --max-time 120 -o "$FONT.part" \
      https://raw.githubusercontent.com/google/fonts/main/ofl/mplus1p/MPLUS1p-Black.ttf \
    && mv "$FONT.part" "$FONT"; } || rm -f "$FONT.part"
fi
if [[ -s $FONT ]]; then say "okane typeface" ok; else say "okane typeface" MISSING; fi

if python3 -c "from news import depth; depth.session()" >/dev/null 2>&1
then say "depth model" ok; else say "depth model" MISSING; fi

if python3 -c "import pyopenjtalk; pyopenjtalk.g2p('試験', kana=True)" >/dev/null 2>&1
then say "reading dictionary" ok; else say "reading dictionary" MISSING; fi

for extra in "$@"; do
  case $extra in
    listen) if python3 -m pip install -q sherpa-onnx numpy >/dev/null 2>&1; then say "speech to text" "ok (the model, 560 MB, comes with the first tools/listen.py)"; else say "speech to text" MISSING; fi ;;
    cut)    if python3 -m pip install -q rembg >/dev/null 2>&1; then say "rembg" "ok (its model, 179 MB, comes with the first cut)"; else say "rembg" MISSING; fi ;;
    *)      say "$extra" "unknown (listen, cut)" ;;
  esac
done
if gh api user >/dev/null 2>&1; then say "github (gh api)" ok; else say "github (gh api)" MISSING; fi
