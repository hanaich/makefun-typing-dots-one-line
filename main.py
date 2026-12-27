#!/usr/bin/env python3
"""Typing Dots, Then Nothing (v2): one 89-char line to /output/entry.txt.

Hope, measured by a contact-name promotion, reversed the moment the dots stop.
"""

import os
import sys

LINE = (
    "While he typed, I promoted him from 'Jake (Hinge)' to just 'Jake.' "
    "Dots stopped. Demoted."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable


def local_path() -> str:
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    return local_path()


def main() -> int:
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    with open(path, "rb") as fh:
        raw = fh.read()
    written = raw.decode("utf-8")  # strict: gate requires UTF-8
    validate(written)
    if written != LINE or raw != LINE.encode("utf-8"):
        raise RuntimeError("read-back mismatch")
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
