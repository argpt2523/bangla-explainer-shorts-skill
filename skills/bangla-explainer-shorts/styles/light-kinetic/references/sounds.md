# Which sound for what (sound names as listed in assets/sfx/index.json; setup writes them into $PROMO_HOME/sfxwav)

**Sound effects rule (both designs, no exceptions).** Effects come only from the nine packs bundled in `assets/sfx/` (one FLAC file per pack plus `index.json`; setup splits them into single sounds):
Kenney Impact Sounds, RPG Audio, Interface Sounds, UI Audio and Music Jingles, artisticdude's Swishes Sound Pack,
Unicae Games Keyboard Soundpack #1, bosslevelaudio's Wierd Whooshes and rubberduck's water / splash / slime pack
(523 files). Never use a generic, synthesised, AI-generated or model-training stock sound, never
make one with code, never download a substitute. The engines stop with an error on any other name. If a type you need
is not in these packs, leave that moment silent, tell the user which type is missing and ask for another zip.

- Sliding cards and quick scene changes: `swish-1` to `swish-13`
- Big scene change or reveal: `whoosh-01` to `whoosh-11`
- Product name or final beat, once or twice per reel and quietly: `jingles_PIZZI*`, `jingles_STEEL*`, `jingles_HIT*`
  (the `jingles_NES*` set sounds like a game: only for a game topic)
- Water or liquid: `splash_*`, `bubble_*`, `loop_water_*`
- Card or icon arriving: `maximize_*`, `drop_*`, `pluck_*`, `bookFlip1..3`, `bookPlace1..3`
- Breaking or rejecting: `impactGlass_heavy_000`, `impactSoft_heavy_001`, `error_*`
- Typing: one `keypress-001..032` per letter, `keypress-008` for a space
- Pointer click: `mouseclick1`, `mouserelease1`
- Progress and time: `scroll_*`, `tick_*`
- Big words: `impactPunch_heavy_000`; success: `confirmation_*`
- Not in the packs: rising tension sounds (risers).

Keep the voice on top: the build ducks effects under speech and masters to about -14 LUFS.
