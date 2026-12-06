"""A tiny entry writer for the Nightshift tagline contest.

This module exists for one job: put the contest tagline into the file
the grader reads. It keeps the wording in a single constant, makes sure
the output folder is there, and writes the line followed by a newline.
Nothing else happens here on purpose, so the behaviour stays easy to
check by hand.

The trailing newline is part of the output on purpose: the grader reads
the file as one line of text, and ending the line cleanly avoids any
surprise about where the entry stops.
"""

from pathlib import Path

tagline = "Agents pay agents. Nightshift keeps every receipt on-chain."
output_path = Path("/output/entry.txt")


def main():
    line = tagline + "\n"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
