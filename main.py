"""Entry for "Scene-Locked: The Milo Animation Formula".

Writes the Milo animation formula to /output/entry.txt.
Gate: 1 to 1000 characters of UTF-8 text, not only white space.
"""

HEADER = (
    "MILO FORMULA \u2014 scene-locked animation for Milo the Orange Cat "
    "and the Rain Lantern."
)

CHARACTER_LOCK = (
    "CHARACTER LOCK (repeat verbatim in every scene prompt): Milo, small "
    "orange tabby, round face, amber eyes, cream belly, red scarf; same "
    "proportions, same palette, seed 42, same reference still."
)

TEMPLATE = (
    "TEMPLATE: [Scene N] Milo + [action] + [place], rainy street, warm "
    "paper-lantern glow, cinematic, 24fps, 16:9, soft rim light, "
    "teal-orange grade."
)

SOUND_LOCK = (
    "SOUND LOCK: rain loop -18dB, lantern hum 220Hz sine, gentle piano "
    "motif in C major, no dialogue; same mix every scene."
)

WORKFLOW = (
    "WORKFLOW: 1) storyboard 8 scenes 2) lock character sheet "
    "3) keyframes in Kling/Runway, cfg 7, 5s clips 4) upscale "
    "5) edit in CapCut, 0.5s crossfades, 'lantern-warm' LUT."
)

SCENES = (
    "SCENES: 1 rainy alley, Milo finds lantern 2 lantern lights, rain "
    "eases 3 Milo carries it home 4 glow spreads, street wakes."
)

QUALITY = (
    "QUALITY: check each scene vs the character sheet; re-roll any drift; "
    "final pass keeps light direction from the lantern."
)

ENTRY = " ".join(
    [HEADER, CHARACTER_LOCK, TEMPLATE, SOUND_LOCK, WORKFLOW, SCENES, QUALITY]
)

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
