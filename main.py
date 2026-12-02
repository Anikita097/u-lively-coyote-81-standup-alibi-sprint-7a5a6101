#!/usr/bin/env python3
"""Standup Alibi Sprint — one sentence excusing a missed morning standup.

The entry is a single sentence, at most 180 characters: the excuse for
missing the morning standup meeting. The twist is a front door whose
facial recognition refuses its owner before coffee. Runs on python3.13
and writes the line to /output/entry.txt.
"""

import os

# The line. Setup: a smart lock that will not recognise its owner.
# Payoff inside the same sentence: locked out by his own face.
LINE = (
    "Missed standup \u2014 my front door's facial recognition didn't "
    "recognise me before coffee, so I was locked out by my own face."
)


def main() -> None:
    # The gate: /output/entry.txt must hold 1 to 180 characters of UTF-8
    # text, not only whitespace. Fail loudly here rather than shipping
    # an entry the sealed scorer would refuse.
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
