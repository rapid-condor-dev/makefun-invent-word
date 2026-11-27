#!/usr/bin/env python3
"""Invent a Word We Need - make.fun entry.

Writes one invented English word with a one-line definition (at most 140
characters) to /output/entry.txt. The word names a gap English has no word
for: opening a browser tab and forgetting what it was for before the page
even loads. "Tabnesia" is built the way English grows words - tab + amnesia -
sayable, spellable, and instantly recognisable to anyone who has done it.
The definition stays under the 140-character gate at 89 characters, and
the word itself has no dictionary entry to collide with.
"""

import os

TEXT = (
    "tabnesia (n.) \u2014 opening a browser tab and forgetting what for "
    "before the page even loads."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
