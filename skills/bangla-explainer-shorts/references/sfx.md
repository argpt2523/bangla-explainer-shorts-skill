# Sound design

Sounds: two CC0 sources, both installed by `engine/setup.sh` into `$VID_HOME/sfxwav/`:
- SFX Kit by Wyzowl (320 files, synthesised by code): whooshes, swipes, risers, pops, clicks, keyboard, impacts.
- Four Kenney packs (bundled in `assets/sfx/`): Impact Sounds and RPG Audio (glass, material impacts, book pages, cloth,
  latches), Interface Sounds and UI Audio (clicks, pops, success, errors, ticks).

They are placed and mixed by the `real-sfx` skill by Clipwing (installed into `$VID_HOME/real-sfx/`; read its
`SKILL.md`). Use both sources in a video. Do not reach for another library without asking.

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
| crack, break, spark | impactGlass_* for breaking glass; click-snap-*, impact-medium-* (high-passed automatically) |
| paper, card, packet, wood | foley-* of that material; bookFlip*, bookOpen, cloth*, impactWood_* |
| water | props-splash, props-drip |
| rising tension / letting down | riser-*, faller-*, transform-* |

Rules of thumb from the delivered videos: 60 to 90 cues per video, mostly different files (58 to 88 distinct),
gains written -3 to -19 (helper adds +5 and per-sound corrections), one sound per visible event, nothing loud on a
spoken word. `engine/sfx.sh` prints the critique; drop or lower what it flags until PASS.

## Kenney Interface Sounds and UI Audio (assets/sfx/kenney-interface-sounds, kenney-ui-audio)
Use these first for anything a screen does. Keep the Wyzowl kit for whooshes, typing and big hits, which these packs do not have.
- Pointer click: `mouseclick1`, `mouserelease1`; buttons: `click1`, `click2`, `switch1..4`
- Card, pop-up or icon arriving: `maximize_003`, `maximize_006`, `drop_001..004`, `pluck_001`
- Success: `confirmation_001..004`; wrong or refused: `error_001..008`
- Countdown: `tick_001`, `tick_002`; list or bar filling: `scroll_001..005`
- Glass or screen touch: `glass_001..006`; opening a panel: `open_001..004`
