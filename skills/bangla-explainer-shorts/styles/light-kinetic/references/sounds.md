# Which sound for what (file names from assets/sfx)

**Sound effects rule (both designs, no exceptions).** Effects come only from the six packs bundled in `assets/sfx/`:
Kenney Impact Sounds, RPG Audio, Interface Sounds and UI Audio, artisticdude's Swishes Sound Pack and Unicae Games
Keyboard Soundpack #1 (387 files). Never use a generic, synthesised, AI-generated or model-training stock sound, never
make one with code, never download a substitute. The engines stop with an error on any other name. If a type you need
is not in these packs, leave that moment silent, tell the user which type is missing and ask for another zip.

- Scene change and sliding cards: `swish-1` to `swish-13`
- Card or icon arriving: `maximize_*`, `drop_*`, `pluck_*`, `bookFlip1..3`, `bookPlace1..3`
- Breaking or rejecting: `impactGlass_heavy_000`, `impactSoft_heavy_001`, `error_*`
- Typing: one `keypress-001..032` per letter, `keypress-008` for a space
- Pointer click: `mouseclick1`, `mouserelease1`
- Progress and time: `scroll_*`, `tick_*`
- Big words: `impactPunch_heavy_000`; success: `confirmation_*`
- Not in the packs: long risers, long whooshes, water, musical stings.

Keep the voice on top: the build ducks effects under speech and masters to about -14 LUFS.
