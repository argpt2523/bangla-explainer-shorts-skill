#!/bin/bash
# build the example reel with a silent placeholder voice to check the install. usage: bash engine/demo.sh
set -e
E="$(cd "$(dirname "$0")" && pwd)"; export PROMO_HOME="${PROMO_HOME:-/tmp/promo-demo}"
bash "$E/setup.sh"
cp "$E/../example/words.json" "$PROMO_HOME/"
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=mono -t 52.2 "$PROMO_HOME/voice.wav"
bash "$E/build.sh" "$E/../example/promo.py"
echo "demo video: $PROMO_HOME/promo.mp4"
