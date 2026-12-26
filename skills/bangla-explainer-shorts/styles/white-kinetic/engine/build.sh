#!/bin/bash
# bash engine/build.sh project/promo.py   -> $PROMO_HOME/promo.mp4
# needs $PROMO_HOME/{voice.wav,words.json} and setup.sh run once
set -e
H="${PROMO_HOME:-/tmp/promo}"; export PROMO_HOME="$H"; P="$1"
export PYTHONPATH="$(cd "$(dirname "$0")" && pwd)${PYTHONPATH:+:$PYTHONPATH}"   # so a copy of promo.py finds the engine
rm -f "$H"/out/part_*.mp4
python3 "$P" sfx
N=$(nproc); pids=(); for k in $(seq 0 $((N-1))); do python3 "$P" part $k $N & pids+=($!); done; for p in "${pids[@]}"; do wait $p; done
: > "$H/out/list.txt"; for f in "$H"/out/part_*.mp4; do echo "file '$f'" >> "$H/out/list.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$H/out/list.txt" -c copy "$H/silent.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$H/silent.mp4")
F="[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,asplit=2[v][key];[1:a]volume=-3dB[s];[s][key]sidechaincompress=threshold=0.05:ratio=2.5:attack=15:release=250[d];[v][d]amix=inputs=2:normalize=0:duration=longest,atrim=0:$D"
M=$(ffmpeg -i "$H/voice.wav" -i "$H/sfx/sfx.wav" -filter_complex "$F,loudnorm=I=-14:TP=-1:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$H/voice.wav" -i "$H/sfx/sfx.wav" -i "$H/silent.mp4" -filter_complex "$F,loudnorm=I=-14:TP=-1:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000[a]" -map 2:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t "$D" "$H/promo.mp4"
rm -rf "$H/review"; mkdir -p "$H/review"; ffmpeg -v error -i "$H/promo.mp4" -vf "fps=2,scale=270:480,tile=9x4:padding=6:color=0x555555" "$H/review/sheet_%d.jpg"
echo "built $H/promo.mp4 ; look at every sheet in $H/review/"
