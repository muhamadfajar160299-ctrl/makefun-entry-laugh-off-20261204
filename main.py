#!/usr/bin/env python3
"""The One-Line Laugh-Off entry: writes one original funny line to entry.txt.

Stdlib only, no network, no model calls, no reading other files.
The entry is a single self-contained joke: a smart speaker asked for a
joke answers with the cruellest truth it knows - the owner's bank balance.
"""

import os

ENTRY = "I asked my smart speaker for a joke, so it read my bank balance out loud."
# Entry is exactly 73 characters, 16 words - well inside the 1-200 gate.


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert len(text) == 73, f"entry changed: expected 73 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
