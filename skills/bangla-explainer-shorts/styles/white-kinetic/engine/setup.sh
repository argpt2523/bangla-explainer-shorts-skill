#!/bin/bash
# one-time setup: bash engine/setup.sh   (PROMO_HOME defaults to /tmp/promo)
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; S="$K/../../assets/sfx"; H="${PROMO_HOME:-/tmp/promo}"
mkdir -p "$H"/{out,sfx,sfxwav}
case "${SUBTITLES:-}" in
  on|off) echo "$SUBTITLES" > "$H/subtitles.txt" ;;
  *) [ -f "$H/subtitles.txt" ] && [ -z "${SUBTITLES:-}" ] || { echo "ask the user: with subtitles or without? then: SUBTITLES=on|off bash setup.sh"; exit 1; } ;;
esac
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
python3 -c "import cairosvg, numpy, PIL" 2>/dev/null || pip install cairosvg numpy pillow
python3 -c "from PIL import features; assert features.check('raqm'), 'Pillow without raqm: Bengali shaping would break'"
rm -rf "$H/sfxwav"; mkdir -p "$H/sfxwav"
python3 "$K/../../engine/unpack_sfx.py" "$S" "$H/sfxwav"
# sample reference cards; replace each folder with numbered frames (001.jpg ...) of your own videos
for f in "$K"/assets/frames/refs/*.jpg; do n="$(basename "${f%.jpg}")"; mkdir -p "$H/clips/$n"; [ -f "$H/clips/$n/001.jpg" ] || cp "$f" "$H/clips/$n/001.jpg"; done
echo "setup done: $H ($(find "$H/sfxwav" -name '*.wav' | wc -l) CC0 sounds)"
