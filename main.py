#!/usr/bin/env python3
"""Milo animation formula (v3-FIX): scene-locked 6-scene formula.

Writes the tournament-winning formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
Gate (kit RULES.txt): entry.txt must be UTF-8 text of 1-1000 chars.
"""

import os

# Tournament winner (4 variants, pairwise judged on scene formula,
# character lock, sound lock, workflow concreteness, visual quality).
# Structure: master block + 6 scene deltas + sound lock + workflow + visual.
FORMULA = (
    "MASTER BLOCK \u2014 Milo, orange tabby, amber-green eyes, white chest "
    "and paws, pink nose, striped tail, head:body 1:1.2, seed 4417. "
    "3-view sheet first; every frame must match it. "
    "S1 Rainy street: Milo shelters under a shop awning, cold blue rain. "
    "S2 Awning: he finds an unlit paper lantern in the alley. "
    "S3 Alley: lantern dark, rain louder. "
    "S4 Lighting: Milo lights the lantern \u2014 warm amber glow spreads, "
    "220Hz hum begins. "
    "S5 Carrying: he walks home, lantern swinging, glow on wet cobbles. "
    "S6 Dawn windowsill: lantern beside sleeping Milo as first light breaks. "
    "SOUND: rain -18dB every scene; lantern hum 220Hz -24dB from S4, "
    "never drops; piano+strings 72BPM; no dialogue, only purr; "
    "mix -14 LUFS. "
    "WORKFLOW: Midjourney v6 sheet > storyboard > Kling 1.6, 24fps, "
    "5s/scene, motion 0.4, seed 4417 > Topaz 2x > DaVinci teal "
    "shadows/amber highlights > Reaper mix; QC every shot vs sheet, "
    "re-render on drift. "
    "VISUAL: cold blue rain vs warm amber, rim light, shallow depth, "
    "backlit rain, one palette."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 1000, f"formula length {len(text)} out of gate"
    text.encode("utf-8")  # sealed scorer requires valid UTF-8
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
