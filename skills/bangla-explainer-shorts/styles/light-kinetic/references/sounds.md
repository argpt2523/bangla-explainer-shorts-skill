# Which sound for what (names are files in assets/sfx)
- Scene change: `whoosh-*`, `swipe-*`, `swish-medium`, `reverse-whoosh-short-soft`
- Card or icon arriving: `pop-large-in`, `pop-medium-in`, `bookFlip1..3`, `bookPlace1..3`
- Breaking or rejecting: `impactGlass_heavy_000`, `impactSoft_heavy_001`, `notification-error-soft`
- Typing: one `keyboard-letter-*` per letter, `keyboard-space` for spaces
- Pointer click: `click-mouse-firm`, `click-mouse-medium`
- Progress and time: `data-progress-long`, `data-tick`, `riser-1s-soft`
- Big words: `cinematic-drum-big`; success: `notification-success-chime`
Keep the voice on top: the build ducks effects under speech and masters to about -14 LUFS.

## Use the Kenney packs first
`kenney-interface-sounds`, `kenney-ui-audio`, `kenney-impact-sounds` and `kenney-rpg-audio` cover clicks, pops, alerts, paper and breaking.
The `SWAP` table in `example/promo.py` shows one mapping. The Wyzowl kit fills what they lack: whooshes, swipes, typing and big hits.
