"""Write the AI animation video formula to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. No network, no installs, deterministic output.
"""

import os

TEXT = """AI ANIMATION FORMULA \u2014 LOCK CHAR, SOUND, QUALITY
TEMPLATE: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]+[STYLE]; reuse verbatim, vary only ACTION+SETTING.
WORKFLOW: 1) Midjourney v6.1 sheet, seed 4242 \u2192 Milo ref. 2) Runway Gen-4 image-to-video, ref+seed 4242/scene. 3) ElevenLabs: one voice/character, cloned once. 4) CapCut: assemble, mix, export.
CHAR LOCK: "Milo, small orange tabby, big green eyes, blue knitted scarf." Use line+seed 4242+ref in every prompt; reject frames if scarf/eyes change.
SOUND LOCK: soft rain -18dB, piano 72bpm, Milo's warm meow (ElevenLabs "Milo", same clone). One voice/character, never resample.
QUALITY LOCK: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 5/10, slow push-in.
S1: Milo walks alone in rain, lantern unlit, grey-blue light.
S2: lantern lights warm gold, rain turns to sparkles, Milo smiles.
S3: Milo shares light with friends under one umbrella, warm glow.
CHECK: last frame S1 = first frame S2/S3; else regenerate, seed 4242.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)  # grader reads outputs as another user


if __name__ == "__main__":
    main()
