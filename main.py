#!/usr/bin/env python3
"""Writes one wallet's Yelp review of its owner's spending to entry.txt.

The wallet has watched the same subscription ritual every month:
open the app to cancel, flinch at the price, and call that mindfulness.
"""
import os

LINE = (
    "★★☆☆☆ He pays $14 a month for a meditation app he opens only to cancel it, "
    "panics at the price, and meditates on that instead."
)


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
