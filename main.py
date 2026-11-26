#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes one line to /output/entry.txt: a funny new name for a planet
of our solar system, plus the why, in a single breath.

The joke: Jupiter is the solar system's group-project workhorse. It is
more massive than all the other planets combined, so its gravity does
the heavy lifting — sweeping up comets and asteroids that would
otherwise hit the inner planets — while the other seven coast along
and still get the A. The name earns itself from Jupiter's own trait:
its gravity, not a pun on its real name.
"""

import os
from pathlib import Path

ENTRY = (
    "Jupiter is now 'The Group Project' \u2014 it does all the gravity "
    "work and the other seven planets still get the A."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """The gate: 1-200 characters, one line, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
