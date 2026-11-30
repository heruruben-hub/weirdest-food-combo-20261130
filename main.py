#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a strange food pairing to
/output/entry.txt. The pairing: vanilla ice cream drowned in soy sauce.
The defense rests on flavor logic the judge can taste in its head:
salt and umami amplify sweetness the way salt lifts caramel, so the
"wrong" ingredient makes the vanilla taste more like itself.
"""

import os

ENTRY = (
    "Vanilla ice cream drowned in soy sauce sounds like a dare, but the "
    "salty umami does what salt does to caramel \u2014 it makes the vanilla "
    "taste twice as vanilla, and the dare becomes dessert."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
