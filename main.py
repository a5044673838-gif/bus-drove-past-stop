#!/usr/bin/env python3
"""Write the bus's own one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Sorry, I did see you waving, but the lady up front was balancing a "
    "tray of coffees, a toddler, and one very optimistic shopping bag on "
    "my stop bell, and I figured your next bus was cheaper than her "
    "dry-cleaning bill."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280, "entry must be 1-280 characters"
    endings = [ch for ch in SENTENCE if ch in ".!?"]
    assert len(endings) == 1, "entry must be exactly one sentence"
    assert SENTENCE.endswith(endings[0]), "entry must end with its punctuation"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
