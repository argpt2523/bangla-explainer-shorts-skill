#!/bin/bash
# one-time setup of the build folder. usage: bash engine/setup.sh   (VID_HOME defaults to /tmp/vid)
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; H="${VID_HOME:-/tmp/vid}"
mkdir -p "$H"/{project,out,sfx,sfxwav,fonts,kit}
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
python3 -c "import cairocffi, numpy, PIL" 2>/dev/null || pip install cairocffi numpy pillow
python3 -c "from PIL import features; assert features.check('raqm'), 'Pillow without raqm: Bengali shaping would break'"
cp "$K"/assets/fonts/*.ttf "$H/fonts/"
# real-sfx by Alexander Korbanov (Clipwing) is downloaded from its own repository, pinned to a tested commit
REAL_SFX_REF=edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e
if [ ! -f "$H/real-sfx/scripts/mix.py" ]; then
  rm -rf "$H/kit/clipwing"; git init -q "$H/kit/clipwing"
  git -C "$H/kit/clipwing" fetch -q --depth 1 https://github.com/Clipwing/skills "$REAL_SFX_REF"
  git -C "$H/kit/clipwing" checkout -q FETCH_HEAD
  cp -r "$H/kit/clipwing/skills/real-sfx" "$H/real-sfx"
  rm -rf "$H/real-sfx/vendor/node_modules" "$H/real-sfx/evals" "$H/real-sfx/tests"
fi
# every sound ships inside the skill (assets/sfx/), converted to wav once
find "$K/assets/sfx/fastmotion" -name "*.flac" | while read -r f; do o="$H/sfxwav/${f#"$K/assets/sfx/fastmotion/"}"; o="${o%.flac}.wav"; mkdir -p "$(dirname "$o")"; [ -f "$o" ] || ffmpeg -nostdin -v error -y -i "$f" "$o"; done
for f in "$K"/assets/sfx/kenney-*/*.ogg; do o="$H/sfxwav/$(basename "$(dirname "$f")")/$(basename "${f%.ogg}").wav"; mkdir -p "$(dirname "$o")"; [ -f "$o" ] || ffmpeg -nostdin -v error -y -i "$f" "$o"; done
(cd "$H/real-sfx" && python3 scripts/setup.py init --library main="$H/sfxwav" --index >/dev/null && python3 scripts/setup.py check | tail -5)
echo "setup done: $H  ($(find "$H/sfxwav" -name "*.wav" | wc -l) CC0 sounds)"
