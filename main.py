"""Milo scene-locked animation formula entrypoint.

Writes the v3 formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no file reads outside this module.
"""

import os
import sys

ENTRY = """MILO SCENE-LOCKED FORMULA. MASTER BLOCK — every scene prompt starts verbatim: "Milo, small orange tabby cat, amber-green eyes, white chest and paws, pink nose, ringed tail, head:body 1:1.2, seed 4417, 3-view sheet." Then only: S1 Rainy street, night — wide, trots through puddles. S2 Awning — close-up, shakes off rain. S3 Alley — low angle, brass lantern unlit. S4 Ignition — amber glow blooms on fur, push-in, lantern the warm key light. S5 Carrying lantern — tracking shot, rain easing. S6 Dawn — windowsill, lantern lit, asleep, pull-back. SOUND LOCK: rain loop -18dB every scene; lantern hum 220Hz -24dB from S4, never drops; piano + strings 72BPM; no dialogue, purr only; mix -14 LUFS. WORKFLOW: Midjourney v6 sheet > storyboard > Kling 1.6 (24fps, 5s/scene, motion 0.4, seed 4417) > Topaz 2x > DaVinci (teal shadows, amber highlights) > Reaper mix, QC vs sheet, re-render drift. VISUAL: cold blue rain vs warm amber, rim light, shallow depth, backlit rain, one palette."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
