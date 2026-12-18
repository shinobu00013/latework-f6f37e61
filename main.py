#!/usr/bin/env python3
"""One-line excuse for being late to work, written to /output/entry.txt."""

import os

EXCUSE = (
    "My cat sat on my keyboard and resigned on my behalf, "
    "so first I had to get my job back, then I could be late for it."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
