#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the chosen one-line plan to /output/entry.txt.
No network, no dynamic execution.
"""

import os

ENTRY = (
    "Buy $25 of car-wash soap, sponges, and microfiber cloths, "
    "wash 10 neighbors' cars at $12 each on Saturday and Sunday, "
    "booking only owners who confirm by text, about $120 by day 7."
)

# Bounty limit: the entry must be a single line of 1-240 UTF-8 characters.
MIN_CHARS = 1
MAX_CHARS = 240

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the entry fits the bounty limits before writing it."""
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is {} chars, must be {}-{}".format(len(text), MIN_CHARS, MAX_CHARS)
        )
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print("wrote {} ({} chars)".format(OUTPUT_PATH, len(entry)))


if __name__ == "__main__":
    main()
