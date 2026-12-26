# Bangla Explainer Shorts: an Agent Skill for Bengali YouTube Shorts and promo reels

Turn a topic into a **Bangla (Bengali) explainer video for YouTube Shorts**, Reels or TikTok with Claude Code or another coding agent that reads [Agent Skills](https://agentskills.io): a researched script, 2D motion graphics, optional word-by-word highlighted Bengali captions, a quiz beat and CC0 sound effects chosen scene by scene, rendered to a 1080x1920, 30 fps MP4.

![Five frames from videos made with this skill: a hook, a quiz countdown, a cutaway diagram, a step list and a big Bengali number](docs/preview.jpg)

**বাংলায়:** বিষয় বললে এজেন্ট রিসার্চ করে স্ক্রিপ্ট লেখে। আপনি সেই স্ক্রিপ্টের ভয়েস (.wav) আর সাবটাইটেল (.srt) দিলে সে অ্যানিমেশন, (চাইলে) শব্দে শব্দে হাইলাইট হওয়া বাংলা ক্যাপশন আর সাউন্ড ইফেক্টসহ ভিডিও বানিয়ে দেয়।

## Two designs in one skill

When you ask for a video, the agent first asks two things: which design, and with or without subtitles (it skips what you already said).

### 1. Cartoon explainer (কার্টুন এক্সপ্লেইনার)
For a topic: illustrated 2D motion graphics, a quiz beat. Frames from videos made with it:

![Twelve frames from delivered explainer videos on different topics](docs/references.jpg)

### 2. White kinetic (হোয়াইট কাইনেটিক)
For a tool, repo or product promo: large moving text, cards, an animated prompt box and cursor clicks. Frames from a reel built with it:

![Frames from a reel built with the white kinetic design](docs/white-kinetic.jpg)

## Sounds

Sound effects come only from nine CC0 packs that ship inside the skill, one FLAC file per pack (with `index.json`) in `skills/bangla-explainer-shorts/assets/sfx/`
(523 files): [Kenney](https://kenney.nl/assets)'s Impact Sounds, RPG Audio, Interface Sounds, UI Audio and Music
Jingles, the [Swishes Sound Pack](https://opengameart.org/content/swishes-sound-pack) by artisticdude,
[Keyboard Soundpack #1](https://opengameart.org/content/keyboard-soundpack-1-typing-and-single-keystrokes) by Unicae
Games, [Wierd Whooshes](https://opengameart.org/content/wierd-whooshes) by bosslevelaudio and
[water / splash / slime SFX](https://opengameart.org/content/40-cc0-water-splash-slime-sfx) by rubberduck. The skill
never generates a sound, never downloads a substitute and stops on an unknown sound name.

## Install

With the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add ashikurrahmanminha/bangla-explainer-shorts-skill
```

As a Claude Code plugin:

```bash
claude plugin marketplace add ashikurrahmanminha/bangla-explainer-shorts-skill
claude plugin install bangla-explainer-shorts@bangla-explainer-shorts
```

By hand:

```bash
git clone https://github.com/ashikurrahmanminha/bangla-explainer-shorts-skill
mkdir -p ~/.claude/skills
cp -r bangla-explainer-shorts-skill/skills/bangla-explainer-shorts ~/.claude/skills/
```

## Requirements

- bash, git, Python 3, FFmpeg
- Python packages: `pip install cairocffi cairosvg numpy pillow` (Pillow needs raqm support, which shapes Bengali text correctly)
- A network connection on the first run: the cartoon explainer design downloads the `real-sfx` mixing tool from GitHub (the sounds themselves ship inside the skill), and either design installs any missing Python package

Tested on Linux. macOS and Windows have not been tested.

## Use

Ask your agent, for example:

> বিমানের জানালা গোল কেন, এটা নিয়ে একটা শর্ট ভিডিও বানান

1. The agent researches the topic and writes a script with sources, in blocks you can paste into a text-to-speech tool such as Gemini TTS.
2. You send back the voice (`.wav`) and subtitles (`.srt`). Both can be made with Gemini: generate the voice in [Google AI Studio](https://aistudio.google.com/) (free of charge on the free tier; free-tier input is used to improve Google's products), then upload the `.wav` to Gemini and ask for an SRT file. Timestamps can drift a little; the skill checks them against the voice.
3. The agent draws new scenes for the topic, times them to the voice, renders, adds sound effects, reviews the frames and gives you the MP4.

## Check your install

This builds the example video with a silent placeholder voice:

```bash
bash skills/bangla-explainer-shorts/engine/demo.sh
# without subtitles: SUBTITLES=off bash skills/bangla-explainer-shorts/engine/demo.sh
```

The video is written to `/tmp/vid-demo/sfx/film.mp4`. With no voice, the sound check reports loudness below target; with a real voice track that goes away.

The white kinetic design has its own check, which builds its example reel to `/tmp/promo-demo/promo.mp4`:

```bash
bash skills/bangla-explainer-shorts/styles/white-kinetic/engine/demo.sh
```

## What is inside

| Path | What it holds |
|---|---|
| `skills/bangla-explainer-shorts/SKILL.md` | the workflow and the fixed design spec |
| `.../styles/white-kinetic/` | the second design: its own instructions, engine, example reel and reference frames |
| `.../engine/` | renderer, word timing, palette, sound mix and review scripts |
| `.../example-window/` | one complete video as code: "Why are airplane windows round?" |
| `.../references/` | style rules, script format, scene patterns, sound design |
| `.../assets/` | reference frames and Bengali fonts |

## Contributing

Issues and pull requests are welcome.

## License

MIT for this repository's own files. Fonts, marks, the palette skill, the sound skill and the sounds have their own terms: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
