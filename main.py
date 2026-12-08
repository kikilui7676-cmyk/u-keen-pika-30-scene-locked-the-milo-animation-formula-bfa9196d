import os

FORMULA = """MILO FORMULA — SCENE-LOCKED.
CHARACTER LOCK (paste verbatim, never reworded): "Milo, small orange tabby, cream belly, white chest patch, big amber eyes, pink nose, short tail, dark tip; head:body 1:1.2; soft 3D Pixar-like; teal-orange grade."
PROMPT = LOCK + SCENE + CAMERA + LIGHT + SOUND
SCENES: 1) Rainy street: Milo trots, shakes water off. 2) Puddle: amber eyes meet his rippling reflection. 3) Shop window: paper lantern flickers. 4) Touch: paw meets lantern, glow blooms. 5) Golden street: rain turns gold in lantern light. 6) Home: warm window, Milo asleep.
CAMERA: 35mm, eye-level, slow dolly, one move per shot. LIGHT: cool rain rim + warm lantern key 1:3, constant from S1 to S6. SOUND: rain loop -18dB, lantern hum 60Hz -24dB, piano C major, no dialogue — same stems, all 6 scenes.
PIPELINE: sheet (3 refs, seed 42 locked) > storyboard > Kling 2.1/Runway Gen-4 (cfg 7, 24fps, 16:9, 4s) > Topaz 2x > DaVinci one LUT > Audacity mix > QC: patch/eyes/tail tip match sheet, else re-render."""

def main():
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"entry length {len(FORMULA)} outside gate 1-1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote {path}: {len(FORMULA)} chars")

if __name__ == "__main__":
    main()
