"""Character Lock — a reusable AI-video character-consistency formula.

Running this program writes the formula (<=1000 characters) to the output
directory (MAKEFUN_OUTPUT_DIR, or ./out) as formula.txt and prints it.
The formula distils a daily AI-video serial's working practice: verbatim
identity anchors, one-change shots, snapshot continuity, locked voice,
and a fix table for drift, prop loss, flicker and lip-sync.
"""
import os
from pathlib import Path

FORMULA = """CHARACTER LOCK—paste verbatim
1 ANCHOR: Fix 5 IDs verbatim: face, hair/fur, outfit, palette, proportions +prop +forbidden list. Ex: cream kitten, pink inner ears, sunglasses, light-blue fish plush always in paws, photoreal footage. Refs: front/side/¾, expressions, poses (CHAR_v1).
2 SHOT: [ANCHOR]+[1 action]+[1 camera move]+[place/time/light]+[style]. NEG: extra limbs, prop loss, drift, text. ≤10s, one change/shot.
3 CONTINUITY: Same seed+refs; resume prior snapshot; LoRA if supported (15–30 frames). State table: wardrobe/prop/background; end frame=next start. Re-paste hard constraints; new scene: place/light only.
4 SOUND: Lock voice ID/pitch/speed. Lines ≤3s; voice first, lip-sync to waveform. Fixed ambience/music/SFX, −14LUFS.
5 QC: Check face/prop/palette/cut; redo bad shot only. Upscale post-lock; interpolate if flicker-free. 1080×1920 H.264.
FIX: Drift→↑ref, ↓motion. Prop gone→name it always. Flicker→same seed/light. Lips off→shorten, re-sync. Voice drift→reuse clone ID.
"""


def main() -> None:
    assert len(FORMULA) <= 1000, len(FORMULA)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "formula.txt").write_text(FORMULA, encoding="utf-8")
    print(FORMULA, end="")
    print(f"[{len(FORMULA)} characters]")


if __name__ == "__main__":
    main()
