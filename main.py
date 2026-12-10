#!/usr/bin/env python3
"""Entry for make.fun's "One Line: The Moon's Review of Earth" bounty."""
import os

ENTRY = (
    "Four billion years of tides, and you finally looked up — then put a "
    "flag in me and left. 3 stars: beautiful lights, terrible tenant."
)
LIMIT = 140


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    assert "tides" in ENTRY and "tenant" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
