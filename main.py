#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single funny one-line text, at most 120 characters,
to entry.txt inside MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

LINE = "Hi sweetie, it's Mom! I finally learned to text. Call me so I can tell you I texted you."


MAX_CHARACTERS = 120


def validate(line: str) -> None:
    """Enforce the bounty rules: one non-empty line, at most 120 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_CHARACTERS}")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    if written.count("\n") != 1:
        raise RuntimeError("output must contain exactly one line")

    print(LINE)
    print(f"({len(LINE)} characters) -> {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
