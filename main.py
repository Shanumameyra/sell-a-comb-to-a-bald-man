#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line -- make.fun entry.

Writes a single sales line (1-199 characters) to /output/entry.txt.
Deterministic: one constant string, no randomness, no clock, no network.
"""

import os

LINE = "Bald? Perfect. This $2 comb finds your last three hairs every morning \u2014 and on the days it finds none, it doubles as the smoothest head-scratcher you'll ever own."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space. The assert below enforces the same bound
    # locally so a too-long line fails loudly instead of silently.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Read-only /output mount (local runs): fall back to a local dir.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
