#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt. Pure standard library only.
"""

import os

LINE = (
    "Restart required. Your 40 unsaved tabs, the report due in an hour, "
    "and your faith in autosave are about to die together. "
    "'Remind me later' just reschedules the funeral by 10 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
