#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes the single-line error message to /output/entry.txt.
Deterministic: the same line every run, no input, no network.
"""

import os

ENTRY = "Error: token limit reached. The agent was about to say something brilliant, but—"


def main() -> None:
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-140")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back what was written and confirm it round-trips exactly.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
