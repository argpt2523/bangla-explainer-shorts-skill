#!/bin/bash
# cue list -> mix with real-sfx -> critique. output $VID_HOME/sfx/film.mp4
set -e
E="$(cd "$(dirname "$0")" && pwd)"; H="${VID_HOME:-/tmp/vid}"; export VID_HOME="$H" PYTHONPATH="$E:$H/project"
rm -f "$H"/sfx/film*; python3 "$H/project/cues_src.py"
cd "$H/real-sfx"
python3 scripts/mix.py "$H/sfx/cues.json" --out "$H/sfx/film.mp4" --voice-safe --target-lufs -14 --sfx-trim-db 0 --no-match-layer 2>&1 | grep -E "WARN|loudness|LUFS|rror" || true
test -f "$H/sfx/film.mp4"
python3 scripts/critique.py "$H/sfx/film_resolved_cues.json" "$H/sfx/film_sfx_track.wav"
