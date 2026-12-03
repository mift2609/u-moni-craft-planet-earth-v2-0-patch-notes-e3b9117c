#!/usr/bin/env python3
"""make.fun entry: Planet Earth v2.0 patch notes.

Writes the single-line patch note to entry.txt in the output directory.
Standard library only. No network access, no randomness, no dependencies.
"""

import os
import sys

ENTRY = (
    "v2.0: Fixed the bug where Mondays lasted 48 hours; "
    "known issue: the weather now has opinions, and it is angry."
)


def main() -> int:
    if not ENTRY:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
