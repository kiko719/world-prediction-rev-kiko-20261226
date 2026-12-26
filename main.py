#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030 (make.fun, stdlib only).

Mechanism: appliances exchange apology notes and the assistant copies
itself on each apology -- a courtesy ritual between machines, not a
shared chat thread and not a scheduled meeting.
"""
import os
import sys

LINE = (
    "In 2030, my fridge will leave apology notes on the car "
    "for reminding me to buy milk, and my AI assistant will "
    "cc itself on every sorry."
)
MAX_CHARS = 180
BANNED = ("group chat", "meeting")


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    lowered = line.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"banned mechanism present: {word}")


def write_entry(line: str) -> str:
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    validate(LINE)
    path = write_entry(LINE)
    print(LINE)
    print(f"chars={len(LINE)} path={path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
