# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mokoooo/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mokoooo/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: one prompt template, one workflow, and three locks — character, sound, and quality — applied scene by scene to "Milo the Orange Cat and the Rain Lantern".

## How it works

Run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) writes the formula text to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Lock summary

- **Character lock:** one character line ("Milo, small orange tabby, big green eyes, blue knitted scarf"), fixed seed 4242, and a Midjourney character-sheet reference image carried into every Runway Gen-4 scene prompt.
- **Sound lock:** one ElevenLabs voice per character (Milo's warm meow, cloned once), soft rain at −18 dB, gentle piano at 72 bpm.
- **Quality lock:** 9:16, 1080×1920, 24 fps, Pixar-style 3D, soft warm light, motion 5/10, slow push-in only — with a last-frame/first-frame continuity check between scenes.
