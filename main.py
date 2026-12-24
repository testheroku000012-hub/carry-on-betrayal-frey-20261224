#!/usr/bin/env python3
"""Carry-On, Gate-Checked: promised the overhead bin, gate-checked so a tote could take it instead."""

import os

ENTRY = (
    "You promised I was carry-on, then watched them gate-check me "
    "so your tote could have the overhead bin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
