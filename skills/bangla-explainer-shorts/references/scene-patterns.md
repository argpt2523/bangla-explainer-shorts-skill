# Scene patterns seen in the delivered videos

Each video mixes these. Look at the frame, then the code. "example" = function in `example-window/project/scenes.py`.

| Job | What happens | Frames in assets/frames | Code |
|---|---|---|---|
| Hook (0 to 5 s) | the real object in motion in the first frame, a short headline, a "you" question; a what-if change on screen or two choice pills pulsing | hook-choice-window, hook-object-pump, hook-whatif-track, hook-warning-quicksand | example `s_hook` |
| Hard fact | calendar cards, year counting up, huge Bengali number with a grid of dots or people, stack of report cards | fact-date-cards, fact-big-number, fact-document-grid, fact-people-grid | `s_comet` |
| How it works | cross-section or cutaway, particles, arrows, gauge or meter, bars compared | mechanism-* , scene-topview | `s_balloon`, `s_stress` |
| Everyday analogy | a familiar object doing the same thing | analogy-chips | `s_stress` + `packet` |
| Quiz (near the middle) | "কুইজ!" pill, question card, options ক/খ(/গ) popping one by one as spoken, countdown ring ৩ ২ ১, faint floating ? marks | quiz-* | `s_quiz` |
| Reveal | camera zooms into the spot, glow, crack or ring draws on; wrong idea gets a cross | reveal-zoom-glow | `s_reveal` |
| Test / story | an experiment acted out step by step | experiment-tank | `s_tank` |
| Compare | two cards, cross on one, tick on the other | compare-cross-check | `s_round` |
| What to do | numbered steps, each ticks as spoken | steps-checklist, steps-on-scene | videos 3 and 5 |
| Ending | like and subscribe buttons pressed with tap ripple on those words, then a callback to the opening object with a warm or playful last line | ending-like-subscribe, ending-hold, ending-callback-scale | `s_end` |

## Habits that made them work
- One clear idea on screen at a time, big, centred, with air around it.
- Without subtitles the headline changes with the sentence and says the key words, not the whole sentence.
- With subtitles the caption already says the words: a headline adds something else (a number, a name, a label) or is left out.
- Characters and objects are drawn specifically for the topic, with outlines or shading, not stick figures.
- Elements enter as their word is spoken (T(line, k)).
- The previous scene is left by a transition, never by everything vanishing.

## Do not repeat
- First short (`REJECTED-first-design-mosha.jpg`): same simple bean-shaped people, sausage arms, 720x1280. Refused as generic.
- Video 2 used dark navy night scenes (ঘুম). The user wants light; keep night subjects light too.
