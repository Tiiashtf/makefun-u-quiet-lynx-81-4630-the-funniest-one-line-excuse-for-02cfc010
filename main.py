#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os

EXCUSE = "Sorry I'm late \u2014 my bed made a counteroffer at 7:03, and honestly, it beat yours."


def check(line: str) -> str:
    """Enforce the gate: one non-empty line of at most 120 characters."""
    if not 1 <= len(line) <= 120 or "\n" in line or not line.strip():
        raise ValueError("excuse must be one line of 1-120 characters")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(check(EXCUSE) + "\n")


if __name__ == "__main__":
    main()
