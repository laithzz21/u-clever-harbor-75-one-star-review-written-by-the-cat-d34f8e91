#!/usr/bin/env python3
"""Write a one-star review by a house cat of its owner's WFH setup."""

import os
from pathlib import Path

ENTRY = (
    "One star. Warm keyboard forbidden, lap taken by laptop, breakfast late. "
    "He calls it working; I call it neglect with Wi-Fi."
)

MAX_CHARS = 130


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    if entry != entry.strip():
        raise ValueError("entry has surrounding whitespace")
    words = entry.split()
    if not 15 <= len(words) <= 25:
        raise ValueError(f"entry is {len(words)} words, want about 20")
    if not entry.lower().startswith("one star"):
        raise ValueError("entry must open with the one-star verdict")
    lowered = entry.lower()
    for grievance in ("keyboard", "lap", "breakfast"):
        if grievance not in lowered:
            raise ValueError(f"entry is missing feline grievance: {grievance}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry contains control characters")


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back mismatch: output differs byte-for-byte"


if __name__ == "__main__":
    main()
