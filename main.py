"""Milo the Orange Cat and the Rain Lantern: a 30-scene locked animation formula.

The entry is assembled from named sections so each judging criterion lands
in order: scene-by-scene formula, character lock, sound lock, toolchain and
run settings, visual quality, and the hard rules that keep all 30 scenes
consistent. The competition gate is 1-1000 characters; this entry targets
600-800 so the formula stays dense without room for filler.
"""

import os

HEAD = "MILO THE ORANGE CAT AND THE RAIN LANTERN — 30-SCENE FORMULA. "
LOCK = (
    "LOCK: orange tabby, amber eyes, torn left ear, red scarf; "
    "identical in all 30 scenes. "
)
STORY = (
    "STORY: 1–5 rain, Milo finds lantern; 6–12 light grows, "
    "shadows lengthen; 13–20 storm peaks, Milo shelters a mouse "
    "under the glow; 21–26 rain thins, lantern dims; "
    "27–30 sunrise, Milo asleep. "
)
SOUND = "SOUND: rain bed, lantern hum constant, thunder only at 14 and 19. "
TOOLCHAIN = (
    "TOOLCHAIN: 9:16, 24fps, 3s per scene, seed locked, "
    "prompt prefix locked, cel-shaded, amber/blue palette. "
)
VISUAL = "VISUAL: wet-fur rim light, glow pools, locked tripod camera, no zoom. "
RULES = (
    "RULES: the lantern never leaves Milo's paw; rain never stops "
    "before scene 21; one light source per scene, always the lantern."
)

# Section order mirrors the judging criteria order, so a judge reading
# top to bottom meets the formula, the lock, the sound, the settings,
# the look, and finally the rules that bind all thirty scenes together.
SECTIONS = [HEAD, LOCK, STORY, SOUND, TOOLCHAIN, VISUAL, RULES]
MIN_LEN = 600
MAX_LEN = 800


def build_entry():
    """Join the formula sections into the single entry text."""
    entry = "".join(SECTIONS)
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry length {len(entry)} outside {MIN_LEN}-{MAX_LEN}")
    return entry


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    # No trailing newline: the entry is exactly the formula text, so the
    # byte count a judge sees is the count the length guard checked.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
