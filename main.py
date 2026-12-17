#!/usr/bin/env python3
"""Pillow's alibi: one funny line."""

import os
from pathlib import Path


LINE = "I didn't hold you down; you were lying on me. I have feathers, not a forklift."


def resolve_target():
    """Return the entry file, honoring MAKEFUN_OUTPUT_DIR when set."""
    base = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(base) if base else Path("/output")
    return folder.joinpath("entry.txt")


def emit(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
        handle.write("\n")
    return destination


def main():
    written = emit(resolve_target())
    print(written.read_text(encoding="utf-8").rstrip("\n"))


if __name__ == "__main__":
    main()
