#!/bin/bash
# render all frames in parallel, join, add the voice. needs $VID_HOME/{voice.wav,words.json,project/}
set -e
E="$(cd "$(dirname "$0")" && pwd)"; H="${VID_HOME:-/tmp/vid}"; export VID_HOME="$H" PYTHONPATH="$E:$H/project"
mkdir -p "$H/out" "$H/sfx"; rm -f "$H"/out/part_*.mp4
N=$(nproc); pids=(); for k in $(seq 0 $((N-1))); do python3 "$E/render.py" part $k $N & pids+=($!); done
for p in "${pids[@]}"; do wait $p; done
: > "$H/out/list.txt"; for i in "$H"/out/part_*.mp4; do echo "file '$i'" >> "$H/out/list.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$H/out/list.txt" -c copy "$H/silent.mp4"
ffmpeg -v error -y -i "$H/silent.mp4" -i "$H/voice.wav" -af "apad,volume=-1.5dB" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest "$H/sfx/voice_only.mp4"
echo "built $H/sfx/voice_only.mp4"
