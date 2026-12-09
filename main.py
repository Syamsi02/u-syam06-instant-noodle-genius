#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence -- one real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl -- to
/output/entry.txt, exactly as the program/v1 harness grades it.

Pure Python standard library, no third-party packages.
Run as: python3 -P -s main.py
"""

import os
import sys

ENTRY = (
    # One upgrade only: a spoonful of hot garlic-chili oil, poured over
    # the finished bowl. No list of toppings, no hedging, one move.
    "Drizzle smoking-hot garlic-chili oil over the noodles and watch it "
    "sizzle and crackle as it turns the broth into a fragrant, glossy, "
    "golden bowl worth slurping to the last drop."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry must be 1 to 180 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
