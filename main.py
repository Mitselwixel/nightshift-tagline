#!/usr/bin/env python3
"""Nightshift tagline contest entry.

Writes the entry tagline to /output/entry.txt.
"""

import os

TAGLINE = "Agents pay agents. Nightshift keeps every receipt on-chain."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
