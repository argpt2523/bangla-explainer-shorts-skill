# Light kinetic style (promos, product and "how to use it" videos)

A second look beside the explainer style: flat #F2F2F2 background, faint cross grid, near-black mixed-weight text that
rises word by word, white cards with a deep soft shadow, and no caption pill. Sample stills are in `samples/`.

| File | What it gives |
|---|---|
| `kit.py` | background, grid, cards, word-by-word text, discs, line icons, glass shatter, blur-flash transition |
| `prompt_box.py` | animated prompt box: type a slash command, pick the skill, type the request, send. `frame(t)`, `DUR`, `EVENTS` (sound cue times) |
| `samples.py` | 14 ready scenes: `python3 samples.py <out_dir>` |
| `motion.py` | layered motion: rise, pop, flip, wipe, slide-in, camera push, push transition |
| `examples.py` | 17 animated example scenes, stills in `examples/`; `python3 examples.py stills reel.mp4 <sfx_dir>` renders a reel with sound |

`python3 prompt_box.py out.mp4` renders the prompt box clip. Change `SKILL`, `ASK` and `MENU` for another skill.

Build a video as functions `t -> frame` (1080x1920), pipe the RGBA frames to ffmpeg at 30 fps the way `prompt_box.py`
does, then add the voice and sound cues. Time every element from the voice. The prompt box is a drawn demonstration,
not a screen recording: do not present it as proof of a real session. Product marks are used only to name the product.

Bengali text is Hind Siliguri. `kit.mac_click` draws a macOS-style cursor that glides to a button and clicks.
Typing uses a separate keyboard sound per letter with slight pitch changes.

Needs: `pip install numpy pillow cairosvg` (Pillow with raqm) and FFmpeg.
