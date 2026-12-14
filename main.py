#!/usr/bin/env python3
"""Write one late excuse to /output/entry.txt.

The joke is timing, not chaos: everyone rehearses for a late bus,
nobody rehearses for a punctual one. That honest freeze is it.
"""

import os, stat, sys

EXCUSE = (
    "Sorry I'm late — my bus arrived on time for once and I "
    "stood there watching it leave, too stunned to get on."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check_line(text):
    """Return the character count, or raise if the line is unfit."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"excuse is {count} chars, outside 1-140")
    return count


def write_entry(text, path=OUTPUT_PATH):
    """Write text as UTF-8 with mode 0644, creating its folder."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    count = check_line(EXCUSE)
    write_entry(EXCUSE)
    # Read the file back so a truncated or re-encoded write fails here,
    # in our own run, rather than silently at the gate.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        if handle.read() != EXCUSE:
            raise IOError("written entry does not match the excuse")
    print(EXCUSE)
    print(f"({count} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
