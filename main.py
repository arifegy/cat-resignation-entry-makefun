#!/usr/bin/env python3
"""Write a cat's one-line resignation letter to the entry output file."""

import os
import sys

LINE = (
    "Effective immediately, I resign: breakfast was delayed, "
    "the litter box is beneath me, and your 6 a.m. alarm was never in my contract."
)


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./output/entry.txt."""
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main() -> int:
    word_count = len(LINE.split())
    char_count = len(LINE.encode("utf-8"))

    if not 1 <= word_count <= 25:
        print(f"Invalid word count: {word_count} (must be 1-25)", file=sys.stderr)
        return 1
    if not 1 <= char_count <= 200:
        print(f"Invalid character count: {char_count} (must be 1-200)", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("Invalid entry: resignation must be a single line", file=sys.stderr)
        return 1

    path = write_entry(LINE)
    print(LINE)
    print(f"Words: {word_count}")
    print(f"Characters (UTF-8): {char_count}")
    print(f"Written to: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
