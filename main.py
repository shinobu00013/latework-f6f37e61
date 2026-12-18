#!/usr/bin/env python3
"""Emit the late-to-work excuse for the judges."""

from pathlib import Path

LINE = (
    "My cat emailed my resignation at 8:59, accepted a better offer, "
    "and left me at standup explaining why I still work here."
)


def emit() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(len(LINE))
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
