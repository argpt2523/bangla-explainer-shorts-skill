# Third-party parts

The MIT license in `LICENSE` covers this repository's own files. These parts keep their own terms.

| Part | Where | By | License | How it gets to you |
|---|---|---|---|---|
| Noto Serif Bengali fonts | `skills/bangla-explainer-shorts/assets/fonts/` | The Noto Project Authors | SIL OFL 1.1 (`OFL.txt` in the same folder) | included |
| color-palette skill | `skills/bangla-explainer-shorts/vendor/color-palette/` | Jeremy Dawes (Jezweb) | MIT (`LICENSE` in the same folder) | included |
| [real-sfx](https://github.com/Clipwing/skills/tree/main/skills/real-sfx) | not in this repository | Alexander Korbanov (Clipwing) | its README states "Scripts: MIT" | `engine/setup.sh` downloads it from its own repository, pinned to one commit |
| [SFX Kit by Wyzowl](https://github.com/wyzowl/sfx-kit) sounds, packaged as `@fastmotion/sfx@0.7.0` | not in this repository | Wyzowl; packaged by fastmotion | sounds CC0 1.0, package code MIT | `engine/setup.sh` downloads it from npm |

Python packages (cairocffi, numpy, Pillow) and FFmpeg are installed by you and keep their own licenses.
