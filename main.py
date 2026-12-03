#!/usr/bin/env python3
"""Write one original office joke to /output/entry.txt."""

from pathlib import Path

JOKE = (
    "AI summarizes our meetings now, so nobody attends, nobody reads "
    "the summary, and somehow everyone still leaves with action items."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged if it meets the one-line gate, else raise."""
    if not 1 <= len(line) <= 200:
        raise ValueError("joke must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if not line.strip():
        raise ValueError("joke must not be only whitespace")
    if line != line.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    return line


def main() -> None:
    line = validate(JOKE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Fixed content and encoding keep every run byte-for-byte identical.
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
