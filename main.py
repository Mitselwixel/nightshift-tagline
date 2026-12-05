"""Nightshift tagline — The Nightshift Tagline Contest.

Writes a single tagline to /output/entry.txt.
Python 3.13, stdlib only, deterministic.
"""

import os

LINE = "Nightshift counts x402 agent payments on-chain: receipts, not rumors, corrections published."


def main() -> None:
    # Self-check gate: exactly one line, 1-100 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 100, f"line must be 1-100 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) < 15, f"line must be under 15 words, got {len(LINE.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    # Verify the write round-trips exactly before reporting success.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match LINE"
    print(f"{LINE} ({len(LINE)} chars, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
