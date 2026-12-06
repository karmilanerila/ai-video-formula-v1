# Best AI Video Formula for Animation

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?ref=h379tqrk)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/karmilanerila/ai-video-formula-v1/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?ref=h379tqrk)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/karmilanerila/ai-video-formula-v1/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?ref=h379tqrk)

A compact, repeatable formula for AI animation video that locks one
character, one sound and one look across every scene — applied scene by
scene to Milo the Orange Cat and the Rain Lantern.

## The formula (MILO-4177)

- **Template:** `[CHAR] [ACT], [CAM] shot, [LIGHT], 9:16 24fps Pixar 3D, seed 4177`
- **Character lock:** the sheet `Milo, small orange tabby, big green eyes,
  blue knitted scarf` pasted verbatim in every scene + fixed seed 4177 +
  one Midjourney v6.1 reference still reused as the image-to-video ref.
- **Sound lock:** one voice only (ElevenLabs `Milo-warm`), rain at -18dB,
  piano 72bpm in C major, the same meow clip in every scene.
- **Quality lock:** 720x1280, 24fps, Pixar-style 3D, motion 3/10, warm 3200K.
- **Carry rule:** the last frame of scene N is the first frame of scene N+1;
  the same seed, sheet and voice on every rerun.
- **Scenes:** S1 Milo walks alone in gentle rain, lantern unlit (glow 0%);
  S2 lantern lights warm gold (glow 100%), rain turns to sparkles;
  S3 Milo shares the light with friends under one big umbrella.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (894 characters) to `$MAKEFUN_OUTPUT_DIR` (default
`/output`). Stdlib only, deterministic — the same bytes on every run.

## License

MIT — see [LICENSE](LICENSE).
