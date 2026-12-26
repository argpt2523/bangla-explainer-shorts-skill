# White kinetic design (হোয়াইট কাইনেটিক)

The white design of this skill: a 35 to 60 second 1080x1920, 30 fps reel for a promo, a tool demo, a launch or a
"type this and get that" video. `<skill>` below is the skill folder, one level above `styles/`. Talk to the user as
`SKILL.md` says. The look is in `references/design.md`, the sound choices in
`references/sounds.md`, and reference frames in `assets/frames/`. `styles/white-kinetic/example/promo.py` is a complete reel as code.

## Steps
1. Ask what is being promoted, for whom, and the one action the viewer should take (for example: comment a keyword).
   Verify every claim the script will make.
2. Write the script: pain in the first line, the product by name, how to use it in three or four steps,
   proof (examples, a real screenshot), then the call to action. Give it to the user for the voice over.
3. Get the voice (`.wav`) and subtitles (`.srt`). Both can be made with Gemini: speech in Google AI Studio, then
   upload the `.wav` to Gemini and ask for SRT. Put them in `$PROMO_HOME` as `voice.wav` and `voice.srt`.
4. `SUBTITLES=on bash <skill>/styles/white-kinetic/engine/setup.sh` (or `off`, as the user chose in `SKILL.md`), then `VID_HOME=$PROMO_HOME python3 <skill>/styles/white-kinetic/engine/align.py` to get word times
   (`words.json`). Listen to or check any line it reports as drifting.
5. Copy `styles/white-kinetic/example/promo.py` next to your work and rewrite the scenes, the word-time references `T(line, word)`,
   the text phases and the cues for the new voice.
6. The showcase uses real work, never invented slides. Cut 2 second excerpts from the user's own delivered videos
   into `$PROMO_HOME/clips/<name>/001.jpg ...` (30 fps, 720x1280), about 12 to 16 of them, and list them in
   `ORDER` and `WALL_ORDER` so two excerpts of one video never sit side by side.
   For the last scene, put a fresh screenshot at `$PROMO_HOME/github.png` and set `PROMO_HOST` (address bar),
   `PROMO_URL` (full address shown large under the card), `PROMO_CREATOR` and, if you have one, `$PROMO_HOME/avatar.png`.
7. `bash <skill>/styles/white-kinetic/engine/build.sh <your promo.py>`.
8. Look at every review sheet. Fix empty screens, blank placeholders, overlaps and off-centre elements,
   then build again. Deliver only after a clean pass.

## Rules
- Light background, no purple, no dark scenes.
- Subtitles on: the spoken words appear as large kinetic text in the upper third (`engine/captions.py`, `PHASES`). Do not
  add a second caption bar, and do not write the same words again elsewhere on screen at that moment.
- Subtitles off: no spoken words on screen. `place()` in `engine/captions.py` centres each scene; when a section draws
  live things that `add()` does not know about, give its top and bottom in `EXTENT` in the reel file.
- Every person in a mock-up has an avatar icon; no grey empty circles.
- Every element that stands alone is centred.
- Sound effects come only from the nine packs in `<skill>/assets/sfx/` (see the rule in `SKILL.md`). Never a generic,
  synthesised, AI-generated or model-training stock sound. If a type is missing, ask the user for another zip.
- A screenshot of a real page is taken fresh, never drawn or edited to show numbers that are not there.

## Extras
- `engine/prompt_box.py` renders the prompt box clip alone: `python3 prompt_box.py out.mp4`. Change `SKILL`, `ASK` and
  `MENU` for another skill. It is a drawn demonstration: do not present it as a recording of a real session.
- `bash <skill>/styles/white-kinetic/engine/demo.sh` builds the example reel with a silent voice to check the install.
- Needs bash, Python 3, FFmpeg, `pip install cairosvg numpy pillow` (Pillow with raqm).
