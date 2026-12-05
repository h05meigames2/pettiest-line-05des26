#!/usr/bin/env python3
"""Writes the pettiest line a program ever delivered to /output/entry.txt.

Deterministic: the same line every run. No randomness, no network, no clock.
"""

import os

LINE = "My password manager forgot my password, then locked me out for remembering it wrong."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be only whitespace"
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == text, "written file differs from the line"
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
