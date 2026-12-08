#!/usr/bin/env python3
"""One sentence that makes a stranger smile - make.fun bounty entry.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "Somewhere, someone still remembers the day a stranger held the door for them \u2014 and that stranger was you, so thank you for being the best part of a day you never got to see."

MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 280

_SENTENCE_ENDERS = ".!?"


def _validate_entry(entry):
    """Reject entries that are empty, too long, or not exactly one sentence."""
    text = entry.strip()
    if len(text) < MIN_ENTRY_LEN:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_ENTRY_LEN:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_LEN} limit"
        )
    enders = sum(1 for ch in text if ch in _SENTENCE_ENDERS)
    if enders != 1 or not text.endswith(tuple(_SENTENCE_ENDERS)):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    entry = _validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(path)


if __name__ == "__main__":
    main()
