#!/usr/bin/env python3
"""Milo Animation Formula — make.fun bounty entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt. Pure stdlib, no network,
fully deterministic.
"""

import hashlib
import os

ENTRY = (
    "MILO FORMULA - prompt template, copied verbatim into every scene: "
    "'Milo, an orange tabby cat, white chest patch, green eyes, "
    "round ears, blue scarf; [ACTION]; rainy night street, warm "
    "paper-lantern glow; soft cinematic light, teal shadows, amber "
    "highlights; 24fps, 16:9, shallow depth, slow push-in.' "
    "SCENES: 1) Milo finds the lantern glowing in a puddle alley. "
    "2) Rain thickens; Milo shelters the lantern under his scarf. "
    "3) Milo carries it home, lighting dark windows. "
    "4) Dawn: lantern dims, Milo sleeps beside it. "
    "CHARACTER LOCK: reuse the cat clause word-for-word in every "
    "prompt; fixed seed 42, same reference image, never reword. "
    "SOUND LOCK: piano + strings at 72bpm; rain loop -18dB; lantern "
    "hum 220Hz sine -24dB; soft narrator, same mix every scene. "
    "WORKFLOW: storyboard > text-to-image (seed 42) > image-to-video, "
    "5s clips > upscale 1080p > edit, 12-frame crossfades, "
    "'amber-teal' LUT, loudness -16 LUFS. "
    "QC: match cat, hum level and grade on first vs last frame; "
    "fix drift before export."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(text)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
