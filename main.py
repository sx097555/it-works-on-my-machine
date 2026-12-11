#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one one-line excuse, spoken right after "it works on my machine",
to /output/entry.txt (and prints it). The line is under 200 characters,
names the exact culprit (a stale cached build), the exact hour it broke
(2:47 a.m.), and the exact person watching (the CTO).
"""

import os

LINE = (
    "It works on my machine — because my laptop cached the 2:47 a.m. "
    "build, and the demo died in front of the CTO."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
