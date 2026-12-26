#!/bin/bash
# one-time setup: bash engine/setup.sh   (PROMO_HOME defaults to /tmp/promo)
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; S="$K/../../assets/sfx"; H="${PROMO_HOME:-/tmp/promo}"
mkdir -p "$H"/{out,sfx,sfxwav}
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
python3 -c "import cairosvg, numpy, PIL" 2>/dev/null || pip install cairosvg numpy pillow
python3 -c "from PIL import features; assert features.check('raqm'), 'Pillow without raqm: Bengali shaping would break'"
rm -rf "$H/sfxwav"; mkdir -p "$H/sfxwav"
rm -rf "$H/sfxsrc"; mkdir -p "$H/sfxsrc"
for z in "$S"/*.zip; do python3 -m zipfile -e "$z" "$H/sfxsrc"; done
find "$H/sfxsrc" \( -name "*.ogg" -o -name "*.wav" \) | while read -r f; do rel="${f#"$H/sfxsrc/"}"; o="$H/sfxwav/${rel%.*}.wav"; mkdir -p "$(dirname "$o")"; ffmpeg -nostdin -v error -y -i "$f" -ar 48000 "$o"; done
# sample reference cards; replace each folder with numbered frames (001.jpg ...) of your own videos
for f in "$K"/assets/frames/refs/*.jpg; do n="$(basename "${f%.jpg}")"; mkdir -p "$H/clips/$n"; [ -f "$H/clips/$n/001.jpg" ] || cp "$f" "$H/clips/$n/001.jpg"; done
echo "setup done: $H ($(find "$H/sfxwav" -name '*.wav' | wc -l) CC0 sounds)"
