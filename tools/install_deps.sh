#!/usr/bin/env bash
# ffmpeg (with ffprobe) and the Noto CJK fonts of the frames (news/render.py reads
# /usr/share/fonts/opentype/noto/Noto{Sans,Serif}CJK-{Regular,Bold}.ttc) on a GitHub runner.
#
# GitHub's ubuntu-24.04 runners already ship with ffmpeg + ffprobe preinstalled, missing only Noto CJK fonts.
# By checking ffmpeg and Noto CJK separately, runners with ffmpeg already present download the 4 font files
# directly from GitHub in ~3 seconds (skipping slow apt mirrors and nightly-rotated third-party ffmpeg URLs).
#
# bash tools/install_deps.sh      (needs sudo and curl; exits 1 when neither way worked)
set -uo pipefail

FONTS=/usr/share/fonts/opentype/noto
FFMPEG_URLS=(
  "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-n7.1-latest-linux64-gpl-7.1.tar.xz"
  "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz"
  "https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz"
)
NOTO=https://github.com/notofonts/noto-cjk/raw/main
APT_TIMEOUTS=(-o Acquire::Retries=2 -o Acquire::http::Timeout=20)

ffmpeg_ready() {
  ffmpeg -hide_banner -version >/dev/null 2>&1 && ffprobe -hide_banner -version >/dev/null 2>&1
}

fonts_ready() {
  local family weight file
  for family in Sans Serif; do
    for weight in Regular Bold; do
      file=$FONTS/Noto${family}CJK-$weight.ttc
      [[ -s $file && $(stat -c %s "$file") -gt 1000000 ]] || return 1
    done
  done
}

ready() {
  ffmpeg_ready && fonts_ready
}

fonts_from_github() {
  local family weight pids=() ok=0 cache_dir="${HOME:-/tmp}/.cache/noto-cjk"
  sudo mkdir -p "$FONTS"
  mkdir -p "$cache_dir"
  for family in Sans Serif; do
    for weight in Regular Bold; do
      [[ -s $FONTS/Noto${family}CJK-$weight.ttc && $(stat -c %s "$FONTS/Noto${family}CJK-$weight.ttc") -gt 1000000 ]] && continue
      if [[ -s "$cache_dir/Noto${family}CJK-$weight.ttc" && $(stat -c %s "$cache_dir/Noto${family}CJK-$weight.ttc") -gt 1000000 ]]; then
        sudo install -m 644 "$cache_dir/Noto${family}CJK-$weight.ttc" "$FONTS/Noto${family}CJK-$weight.ttc"
        continue
      fi
      (
        tmp_font=$(mktemp)
        if curl -fsSL --retry 3 --max-time 180 -o "$tmp_font" "$NOTO/$family/OTC/Noto${family}CJK-$weight.ttc" \
            && [[ $(stat -c %s "$tmp_font") -gt 1000000 ]]; then
          cp -f "$tmp_font" "$cache_dir/Noto${family}CJK-$weight.ttc" 2>/dev/null || true
          sudo install -m 644 "$tmp_font" "$FONTS/Noto${family}CJK-$weight.ttc"
          rm -f "$tmp_font"
          exit 0
        fi
        rm -f "$tmp_font"
        exit 1
      ) &
      pids+=($!)
    done
  done
  for pid in "${pids[@]}"; do
    wait "$pid" || ok=1
  done
  [[ $ok == 0 ]] || return 1
  sudo fc-cache -f >/dev/null 2>&1 || true
  fonts_ready
}

ffmpeg_from_github() {
  local tmp url bin_ffmpeg bin_ffprobe
  for url in "${FFMPEG_URLS[@]}"; do
    tmp=$(mktemp -d)
    if curl -fsSL --retry 2 --max-time 240 -o "$tmp/ffmpeg.tar.xz" "$url" && tar -xJf "$tmp/ffmpeg.tar.xz" -C "$tmp"; then
      bin_ffmpeg=$(find "$tmp" -type f -name ffmpeg -perm -u+x | head -1)
      bin_ffprobe=$(find "$tmp" -type f -name ffprobe -perm -u+x | head -1)
      if [[ -n "$bin_ffmpeg" && -n "$bin_ffprobe" ]]; then
        sudo install -m 755 "$bin_ffmpeg" "$bin_ffprobe" /usr/local/bin/
        rm -rf "$tmp"
        hash -r
        ffmpeg_ready && return 0
      fi
    fi
    rm -rf "$tmp"
    echo "::warning::ffmpeg fallback URL failed, trying next mirror: $url"
  done
  return 1
}

from_apt() {
  local pkgs=()
  ffmpeg_ready || pkgs+=(ffmpeg)
  fonts_ready || pkgs+=(fonts-noto-cjk)
  [[ ${#pkgs[@]} -eq 0 ]] && return 0
  timeout 90 sudo apt-get update -qq "${APT_TIMEOUTS[@]}" \
    && timeout 240 sudo apt-get install -y -qq "${APT_TIMEOUTS[@]}" "${pkgs[@]}"
}

NOTO_CACHE="${NOTO_CACHE_DIR:-$HOME/.cache/noto-cjk}"

fonts_from_cache() {
  local family weight src
  [[ -d "$NOTO_CACHE" ]] || return 1
  sudo mkdir -p "$FONTS"
  for family in Sans Serif; do
    for weight in Regular Bold; do
      src="$NOTO_CACHE/Noto${family}CJK-$weight.ttc"
      [[ -s "$src" && $(stat -c %s "$src") -gt 1000000 ]] || return 1
      sudo install -m 644 "$src" "$FONTS/Noto${family}CJK-$weight.ttc"
    done
  done
  sudo fc-cache -f >/dev/null 2>&1 || true
  fonts_ready
}

save_fonts_cache() {
  local family weight
  mkdir -p "$NOTO_CACHE" 2>/dev/null || return 0
  for family in Sans Serif; do
    for weight in Regular Bold; do
      [[ -s "$NOTO_CACHE/Noto${family}CJK-$weight.ttc" ]] || cp -f "$FONTS/Noto${family}CJK-$weight.ttc" "$NOTO_CACHE/" 2>/dev/null || true
    done
  done
}

ready && { save_fonts_cache; exit 0; }

if ffmpeg_ready && ! fonts_ready; then
  if fonts_from_cache && ready; then
    exit 0
  fi
  if fonts_from_github && ready; then
    save_fonts_cache
    exit 0
  fi
fi

if from_apt && ready; then
  save_fonts_cache
  exit 0
fi

echo "::warning::apt mirror slow or unavailable: installing missing ffmpeg/Noto CJK from direct mirrors"
ffmpeg_ready || ffmpeg_from_github || true
fonts_ready || fonts_from_cache || fonts_from_github || true
if ready; then
  save_fonts_cache
  echo "ffmpeg and Noto CJK fonts ready"
  exit 0
fi

echo "::error::no ffmpeg, no ffprobe or no Noto CJK fonts: neither direct mirrors nor apt worked"
exit 1
