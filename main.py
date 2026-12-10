#!/usr/bin/env python3
"""Print the houseplant's long-memory entry sentence.

The sentence lives in entry.txt next to this script. This program only
reads that file and prints its single line, byte for byte.
"""

import sys
from pathlib import Path


def load_entry() -> str:
    entry_path = Path(__file__).with_name("entry.txt")
    text = entry_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) != 1 or not lines[0]:
        raise SystemExit("entry.txt must hold exactly one non-empty line")
    return lines[0]


def main() -> int:
    print(load_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
