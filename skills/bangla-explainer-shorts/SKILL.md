---
name: bangla-explainer-shorts
description: 'Make Bangla short videos (9:16) in one of two designs, কার্টুন এক্সপ্লেইনার (cartoon explainer: illustrated 2D scenes, quiz beat) or হোয়াইট কাইনেটিক (white kinetic: large moving words, cards, prompt box, cursor clicks), with subtitles or without, asking both choices first, with CC0 sound design. Use whenever the user gives a video topic or asks for a short, explainer video, promo, launch or showcase video, reel, "ভিডিও বানান", "শর্ট ভিডিও", "স্ক্রিপ্ট দিন", or sends a voice .wav and SRT for such a video, even if they do not name this skill.'
license: MIT
---

# Bangla explainer Shorts

**Sound effects rule (both designs, no exceptions).** Effects come only from the nine packs bundled in `assets/sfx/` (one FLAC file per pack plus `index.json`; setup splits them into single sounds):
Kenney Impact Sounds, RPG Audio, Interface Sounds, UI Audio and Music Jingles, artisticdude's Swishes Sound Pack,
Unicae Games Keyboard Soundpack #1, bosslevelaudio's Wierd Whooshes and rubberduck's water / splash / slime pack
(523 files). Never use a generic, synthesised, AI-generated or model-training stock sound, never
make one with code, never download a substitute. The engines stop with an error on any other name. If a type you need
is not in these packs, leave that moment silent, tell the user which type is missing and ask for another zip.

## First: two questions
Before researching or writing anything, settle two choices. Skip any the user has already stated, and do not ask either
one again later for the same video.

Ask with the AskUserQuestion tool, both in one call. If the tool is not available, ask the same questions as plain text
with numbered options, and wait.

1. কোন ডিজাইনে ভিডিও বানাব?
   - **কার্টুন এক্সপ্লেইনার**: আঁকা 2D সিন, কার্ড আর কুইজ। কোনো বিষয় বোঝানোর জন্য।
   - **হোয়াইট কাইনেটিক**: সাদা ব্যাকগ্রাউন্ড, বড় চলন্ত লেখা, কার্ড, প্রম্পট বক্স। কোনো টুল, রেপো বা প্রোডাক্টের প্রোমোর জন্য।
2. সাবটাইটেল থাকবে?
   - **সাবটাইটেল সহ**: ভয়েসের কথাগুলো স্ক্রিনে লেখা হয়ে আসবে।
   - **সাবটাইটেল ছাড়া**: ভয়েসের কথা লেখা হবে না, সিন পুরো ফ্রেমের মাঝখানে সাজবে।

**কার্টুন এক্সপ্লেইনার** (cartoon explainer): follow the rest of this file.
**হোয়াইট কাইনেটিক** (white kinetic): follow `styles/white-kinetic/STYLE.md` and nothing from the cartoon explainer
workflow below; the rules in `references/user-rules.md` about colour (no purple, light mood), sound and self-review
apply to both.

The subtitle choice is passed to the engine as `SUBTITLES=on` or `SUBTITLES=off` when running `setup.sh`:

| | সাবটাইটেল সহ (`on`) | সাবটাইটেল ছাড়া (`off`) |
|---|---|---|
| কার্টুন এক্সপ্লেইনার | word-highlight caption pill at the bottom; a headline that only repeats the scene's spoken words is left out | no caption; headlines shown; each scene is moved to the middle of the full frame |
| হোয়াইট কাইনেটিক | the spoken words appear as large moving text in the upper third (this design has no second bottom caption) | no spoken words on screen; what each scene shows is centred in the frame |

The voice `.wav` and the SRT are needed with either choice, because every animation is timed from them.

# Cartoon explainer design (কার্টুন এক্সপ্লেইনার)

The engine that made the delivered videos is in `engine/`, one complete video as working code is in `example-window/`,
stills of real videos made with it are in `assets/frames/`.
Reuse them. `<skill>` below means the folder that holds this file. A new video is new scenes and new drawings on the
same engine; the subtitle style, transitions, easing, audio chain and review stay as they are. That is what keeps quality the
same from chat to chat.

Talk to the user in Bangla script (no Banglish) unless they write in another language or ask for one. Code stays in English.

## Before anything: read
1. `references/user-rules.md` (the style rules; the user's own instructions come first)
2. `references/design-language.md` (what each design element is called)
3. Look at every image in `assets/frames/` (that is the quality bar; `REJECTED-*` is what they refused)
4. `references/scene-patterns.md`, then `example-window/project/scenes.py` and `art.py`
5. `references/used-palettes.md`

## Workflow

### 1. Topic to script (stop here and wait)
- Research on the web and open the primary sources. Every claim in the script needs a source you read. A theory is
  called a theory ("একটা জনপ্রিয় ব্যাখ্যা বলছে"). If the topic's popular hook is wrong, say so and turn the truth into
  the surprise (window video: the crack began at the roof antenna window, not a passenger window).
- Write the script in the format of `references/script-format.md`: title line, then Gemini TTS blocks with a
  `STYLE:` (English) and `TEXT:` (Bangla) each. Send it in one code block so it can be copied, list sources under it,
  and ask for the .wav and SRT.
- Tell the user how to get both files with Gemini: make each block in Google AI Studio's speech generator (free of
  charge on the free tier, downloads as .wav), then upload the .wav to Gemini and ask for an SRT file. Gemini's
  timestamps can drift, so step 4 checks them.
- Do not build anything until the .wav and SRT arrive.

### 2. Set up
```bash
export VID_HOME=/tmp/vid          # a new folder per video
SUBTITLES=on bash <skill>/engine/setup.sh   # or off, as the user chose; fonts, real-sfx (bundled copy in vendor/ if present, else needs network once), splits the nine sound packs
cp <voice>.wav $VID_HOME/voice.wav ; cp <subtitles>.srt $VID_HOME/voice.srt   # write SRT pasted in chat to this file
```
Needs bash, git, python3, ffmpeg, and pip packages cairocffi, numpy, pillow (with raqm, for Bengali shaping).
If something is missing and cannot be installed, say so; do not swap in another renderer or sound source.
- Voice speed stays as sent unless the user asks. If they ask: `atempo` (pitch kept), and scale the SRT times too.

### 3. Palette (new every video)
Follow `vendor/color-palette/GUIDE.md` (11-shade scale, WCAG 4.5:1). Pick 4 or 5 brand hexes that are not close to any
set in `references/used-palettes.md`. Light mood, no purple, no dark scenes.
```bash
cd <skill>/engine && PYTHONPATH=. python3 palette.py spruce=#2F7A66 rasp=#E0396B amber=#FFB01F sky=#2FB4D9 linen=#C9A36B \
   --ink spruce --accent rasp --highlight amber
```
`ink` colours text and the subtitle pill, `accent` the warnings, quiz pill and progress bar, `highlight` the spoken-word box.

### 4. Word timing
`PYTHONPATH=. python3 align.py` writes `words.json` from voice + SRT and prints lines whose timing drifted more than
0.3 s from the SRT. Fix those before drawing (spread the words over the SRT span).

### 5. Scenes
Write `$VID_HOME/project/{scenes.py, art.py}`; start by copying the example's and replacing the content. The first lines of its `art.py` name the palette colours (`RA,SK,AM,SR,LN=...`): change them to this video's names. Do not reuse the example's scenes or drawings for another topic.
- `scenes.py` exports `DUR` (voice length, rounded up) and `SCENES=[(start_s, function, transition)]`;
  transition is `None`, `('zoom',)`, `('left',)`, `('up',)` or `('iris',x,y)`.
- Every beat is timed from the voice: `from timing import T`; `T(line, k)` is the start of word k (from 0) of SRT line
  (from 1). Start an element about 0.1 to 0.15 s before its word. Never type guessed seconds for something that is spoken.
- One scene per script block (9 to 10 per video), and inside it something visibly changes every 1.5 to 2.5 s.
- Draw this topic's objects anew in `art.py` with cairo vector shapes. `engine/fx.py` and `helpers.py` hold the shared
  parts (background, clouds, headline pill, glow, crack draw-on, arrow, cross, check, badge).
- Keep everything that matters between y≈80 and y≈1000 (of 1280 logical) with either subtitle choice. With subtitles the
  caption sits at y=1096; without, the engine moves the scene down to the middle of the frame by itself.
- Write headlines with `headline()` from `lib.py` (do not define your own). With subtitles on it leaves out a headline
  that only repeats words spoken in that scene, so a headline must add something (a number, a name, a short label), and
  no scene may depend on a headline to avoid being empty. Do not write the narration as other on-screen text either.
- Stills: `PYTHONPATH=.:$VID_HOME/project VID_HOME=$VID_HOME python3 render.py still 1.0 7.5 22`. Look at them before
  the full render.

### 6. Render and sound
```bash
bash <skill>/engine/build.sh      # 720x1280 layout rendered at 1080x1920, 30 fps, voice at -1.5 dB
# write $VID_HOME/project/cues_src.py (see references/sfx.md and the example), then:
bash <skill>/engine/sfx.sh        # mixes with real-sfx, -14 LUFS, then critique; output $VID_HOME/sfx/film.mp4
```

### 7. Review, then deliver
`python3 <skill>/engine/sheet.py $VID_HOME/sfx/film.mp4 /tmp/review 1.0`, then open **every** sheet. Also open
full-size frames of the hook, the quiz, each transition midpoint and the ending. Checklist:
- Each frame matches what is being said at that second.
- No text clipped, overlapping, tiny, or covered by another element; nothing behind the subtitle; no words written twice (headline and caption).
- Without subtitles: no spoken words as captions, and no empty band at the bottom or crowding at the edges.
- Hands and fingers correct wherever drawn (or not drawn); faces and bodies not generic.
- No purple, no dark scene, no empty or frozen stretch, no leftover element from the previous scene.
- With subtitles: the words highlight in step with the voice.
- SFX critique says PASS (every axis 8 or more); each sound suits its picture.
- Duration, 1080x1920, 30 fps, about -14 LUFS (`ffprobe`, cue report).
Fix and re-render until clean. Then send the MP4 with 2 or 3 short Bangla lines: length, anything you changed, and that
you checked frames and sound levels but **cannot hear**, so they should listen once on headphones before uploading.
After delivery add the new palette to `references/used-palettes.md` or project memory.

## Fixed design spec (measured in the engine; logical 720x1280, output x1.5)

| Element | Spec |
|---|---|
| Font | Noto Serif Bengali (in `assets/fonts/`, SIL OFL 1.1), ExtraBold/Black for headings and captions |
| Progress bar | 8 px at the very top, accent 500 over 12% ink track |
| Headline | full-round pill, ink or accent fill, white text 40 to 72 px, soft shadow, pops with back ease 0.34 s |
| Cards | white, radius 30 to 52, soft blurred shadow offset down |
| Subtitle pill (subtitles on) | centre y=1096, height 72, radius 22, ink 950 at 93% opacity, soft shadow |
| Subtitle text | 40 px ExtraBold, at most 4 words from one SRT line, split at punctuation, max width 640, gap 13 |
| Current word | ink text on a highlight-400 box (height 54, radius 12), box pops 0.85 to 1 in 0.14 s |
| Spoken / upcoming words | white / white at 48% |
| Caption entrance | pill scales 0.92 to 1 in 0.16 s |
| Scene push-in | 1.00 to 1.025 over each scene |
| Transitions | 0.45 s: zoom through, push left, push up, iris wipe with white ring; vary them, never a hard cut or a fade-only slide show |
| Easing | ease-out quart for moves, ease-out back for pops (small single overshoot) |

The subtitle and transition code is `engine/render.py`. Change it only if the user asks.
