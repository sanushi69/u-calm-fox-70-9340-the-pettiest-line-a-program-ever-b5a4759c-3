#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — entry 3 (total reset).

Writes one line, at most 140 characters, naming the pettiest thing a piece
of software has ever done to a person, to /output/entry.txt.
"""

import os

LINE = "My phone made a cheerful slideshow called 'Best of 2023' out of my breakup photos."


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
