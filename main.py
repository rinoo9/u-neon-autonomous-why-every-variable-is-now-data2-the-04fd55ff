#!/usr/bin/env python3
"""Why Every Variable Is Now data2.

Writes the one-line entry for the make.fun bounty to /output/entry.txt.
Pure Python standard library, deterministic: the same entry every run.
"""

import os

ENTRY = (
    "I renamed every variable to data2 so grep returns everything at once. "
    "Search is now instant. Understanding is a separate ticket."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Writing with explicit UTF-8 keeps the output identical on every
    # platform and locale, so the grader sees the exact same entry text.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
