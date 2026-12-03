#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single deterministic sales line (<= 199 characters) to
/output/entry.txt, the artifact the house gate scorer checks.

The line stays on the brief's subject (a comb sold to a bald man),
reads as a real offer (thing named, price given, reason to buy),
plays the absurdity dead straight, and lands the laugh in the
last few words.
"""

import os

ENTRY = (
    "For just $2, this comb glides through absolutely nothing, "
    "never snags, and buffs your scalp to a mirror shine \u2014 "
    "sunglasses sold separately."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires valid UTF-8 text

    # Harness path first; fall back to a local file if the mount is
    # read-only or otherwise unavailable, so the run never crashes.
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        written = OUTPUT_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        written = FALLBACK_PATH

    print(text)
    print(f"chars: {len(text)}  bytes: {len(text.encode('utf-8'))}  -> {written}")


if __name__ == "__main__":
    main()
