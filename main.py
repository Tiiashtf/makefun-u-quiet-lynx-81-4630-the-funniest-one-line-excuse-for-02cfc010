#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os

EXCUSE = "Sorry I'm late \u2014 my bed made a counteroffer at 7:03, and honestly, it beat yours."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
