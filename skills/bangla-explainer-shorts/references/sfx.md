# Sound design

Sounds: only real recordings from the CC0 "SFX Kit by Wyzowl" (320 files, installed by `engine/setup.sh`), placed and
mixed by the `real-sfx` skill by Clipwing (installed by `engine/setup.sh` into `$VID_HOME/real-sfx/`; read its `SKILL.md`). Never synthesize, never reach for another
library without asking.

## cues_src.py
```python
from scenes import T, SCENES, DUR
from sfxlib import add, write
add(T(2,3)-0.1, 'whoosh-fast-soft', -10)                      # time, sound name, gain
add(T(2,8), 'transform-inflate', -18, anchor='start')         # anchor start: the sound begins here (default: its peak lands here)
add(4.85, 'data-countup-short', -10, anchor='start', fit_dur=1.0)
write(DUR)
```
Names are the file names in `$VID_HOME/sfxwav/` without `.wav`. Look there before choosing.

## Matching
| On screen | Family |
|---|---|
| scene transition (put at start + 0.18 s) | whoosh-*, swipe-*, move-zoom-in/out, reverse-whoosh-* ; a different one each time |
| label or card pops | pop-*-in / bubble |
| option or button pressed | click-button-*, click-mouse-* |
| countdown ৩ ২ ১ | tone-step-1, tone-step-3, tone-step-5, with time-clock-fast under it |
| right / wrong | notification-success-* / notification-error-*, -failure-* |
| number counting | data-countup-*, data-number-land |
| crack, break, spark | click-snap-*, impact-medium-* (high-passed automatically), foley-glass-* |
| paper, card, packet, wood | foley-* of that material |
| water | props-splash, props-drip |
| rising tension / letting down | riser-*, faller-*, transform-* |

Rules of thumb from the delivered videos: 60 to 90 cues per video, mostly different files (58 to 88 distinct),
gains written -3 to -19 (helper adds +5 and per-sound corrections), one sound per visible event, nothing loud on a
spoken word. `engine/sfx.sh` prints the critique; drop or lower what it flags until PASS.
