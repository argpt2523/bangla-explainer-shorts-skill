#!/bin/bash
# build the example video (with a silent placeholder voice) to check the install. usage: [SUBTITLES=on|off] bash engine/demo.sh
set -e
E="$(cd "$(dirname "$0")" && pwd)"; K="$E/.."; export VID_HOME="${VID_HOME:-/tmp/vid-demo}"
export SUBTITLES="${SUBTITLES:-on}"
bash "$E/setup.sh"
cp "$K"/example-window/project/*.py "$VID_HOME/project/"
cp "$K/example-window/words.json" "$VID_HOME/"; cp "$K/example-window/voice.srt" "$VID_HOME/"
ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=mono -t 70 "$VID_HOME/voice.wav"
PYTHONPATH="$E" python3 "$E/palette.py" spruce=#2F7A66 rasp=#E0396B amber=#FFB01F sky=#2FB4D9 linen=#C9A36B --ink spruce --accent rasp --highlight amber
bash "$E/build.sh"
bash "$E/sfx.sh" || { test -f "$VID_HOME/sfx/film.mp4" || exit 1; echo "sound check wants louder audio: expected with the silent placeholder voice"; }
echo "demo video: $VID_HOME/sfx/film.mp4"
