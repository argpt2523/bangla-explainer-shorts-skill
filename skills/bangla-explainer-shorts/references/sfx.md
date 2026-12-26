# Sound design

**Sound effects rule (both designs, no exceptions).** Effects come only from the nine packs bundled in `assets/sfx/` (one FLAC file per pack plus `index.json`; setup splits them into single sounds):
Kenney Impact Sounds, RPG Audio, Interface Sounds, UI Audio and Music Jingles, artisticdude's Swishes Sound Pack,
Unicae Games Keyboard Soundpack #1, bosslevelaudio's Wierd Whooshes and rubberduck's water / splash / slime pack
(523 files). Never use a generic, synthesised, AI-generated or model-training stock sound, never
make one with code, never download a substitute. The engines stop with an error on any other name. If a type you need
is not in these packs, leave that moment silent, tell the user which type is missing and ask for another zip.

`engine/setup.sh` splits them into `$VID_HOME/sfxwav/` (look up sound names there). They are placed and mixed by the `real-sfx` skill by Clipwing
(installed into `$VID_HOME/real-sfx/`; read its `SKILL.md`, or `GUIDE.md` in a bundled copy), used only as a mixer on these files. All packs are CC0.

## cues_src.py
```python
from scenes import T, SCENES, DUR
from sfxlib import add, write
add(T(2,3)-0.1, 'swish-2', -10)                               # time, sound name, gain
add(T(2,8), 'maximize_005', -18, anchor='start')              # anchor start: the sound begins here (default: its peak lands here)
add(4.85, 'scroll_004', -10, anchor='start')
write(DUR)
```
Names are the file names in `$VID_HOME/sfxwav/` without `.wav`. Look there before choosing.

## Matching
| On screen | File names |
|---|---|
| scene transition (put at start + 0.18 s), card sliding | swish-1 to swish-13 (12, 13, 2, 11 are the lightest); a different one each time |
| label, card or icon arriving | maximize_*, drop_*, pluck_* |
| something leaving or shrinking | minimize_*, close_* |
| option or button pressed, mouse | click1, click2, mouseclick1, mouserelease1, switch* |
| typing | one keypress-001 to keypress-032 per letter; human_vel-* for a long burst (trim it) |
| long transition, big reveal | whoosh-01 to whoosh-11 (1 to 2 s) |
| water, liquid | splash_01-15, bubble_01-03, loop_water_01-03, loop_rain, loop_bubbles_*; slime_* only for slimy things |
| title sting, success moment (one or two per video, quietly) | jingles_PIZZI*, jingles_STEEL*, jingles_HIT*; jingles_SAX* for a light joke; jingles_NES* only for a game topic |
| countdown, clock | tick_001, tick_002, tick_004 |
| right / wrong | confirmation_* / error_* |
| number or list filling | scroll_* |
| hit, break, big word | impactPunch_*, impactWood_*, impactPlate_*, impactGlass_* for glass |
| paper, card, cloth, metal | bookFlip*, bookPlace*, cloth*, metalClick, metalLatch |
| writing, drawing | scratch_* |

Not in these packs: rising tension sounds (risers). Leave those moments silent or ask for a zip.

Rules of thumb from the delivered videos: 60 to 90 cues per video, mostly different files, gains written -3 to -19
(the helper adds +8), one sound per visible event, nothing loud on a spoken word. `engine/sfx.sh` prints the critique;
drop or lower what it flags until PASS.
