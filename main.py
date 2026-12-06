"""Best AI Video Formula for Animation -- entry writer.

Writes the MILO-4177 repeatable formula to entry.txt: a prompt template,
workflow, tool chain and exact settings that lock one character, one sound
and one look across every scene, applied scene by scene to Milo the Orange
Cat and the Rain Lantern.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

FORMULA = (
    "AI VIDEO FORMULA \u2014 MILO-4177. TEMPLATE: '[CHAR] [ACT], [CAM] shot, "
    "[LIGHT], 9:16 24fps Pixar 3D, seed 4177.' CHAR (paste verbatim every "
    "scene): 'Milo, small orange tabby, big green eyes, blue knitted "
    "scarf.' REF: one Midjourney v6.1 still of Milo, reuse as "
    "image-to-video ref every scene. TOOLS: Pika 2.2 video + ElevenLabs "
    "voice 'Milo-warm' + Suno piano 72bpm C major + ffmpeg stitch. FLOW: 1 "
    "write sheet, 2 lock seed 4177, 3 gen ref, 4 gen 3x5s clips, 5 mix "
    "sound, 6 stitch + grade. LOCKS: char=sheet+seed+ref; sound=one voice, "
    "rain -18dB, piano 72bpm, same meow clip; quality=720x1280, 24fps, "
    "motion 3/10, warm 3200K. S1: Milo walks alone in gentle rain, lantern "
    "unlit, glow 0%. S2: lantern lights warm gold, glow 100%, rain turns "
    "to sparkles. S3: Milo shares light with friends under one big "
    "umbrella. CARRY: last frame of S(n) is first frame of S(n+1); same "
    "seed, sheet, voice every rerun."
)


def main():
    # Sealed gate: entry.txt must be UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit("formula outside 1-1000 char gate: %d" % len(FORMULA))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Verify the round-trip: what was written is exactly the formula.
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
