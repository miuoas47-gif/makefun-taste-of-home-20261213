#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Prints one line about a home-cooking trick and writes that same line,
followed by a newline, to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or the current working directory when the variable is unset).
"""

import os
import sys

LINE = (
    "Grandma's trick: fry the garlic one second past polite, then rescue "
    "it with cold rice and a runny egg — home tastes like almost-burnt, "
    "saved by love."
)
MAX_CHARS = 180


def validate(line: str) -> None:
    """Raise ValueError unless *line* is a clean single line within the cap."""
    if not line:
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\t" in line:
        raise ValueError("line must not contain tabs")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must be a single line with no control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars; cap is {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
