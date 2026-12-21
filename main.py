#!/usr/bin/env python3
"""Toddler's one-line negotiation. Writes one line to /output/entry.txt."""

import os

LINE = (
    "I'll eat three peas if you read the dinosaur book twice "
    "and don't skip the roar page."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "chars, limit 120")


if __name__ == "__main__":
    main()
