#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to the make.fun output file.

The entry is a single line of 1-139 characters, written as UTF-8 with one
trailing newline to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

# The clock resigns: blanket, cold floor and the 9 a.m. meeting each
# carry one beat of the joke, and the punchline lands on the last word.
ENTRY = (
    "I resign. Five snoozes in, the blanket has custody, the cold floor "
    "remains undefeated, and your 9 a.m. meeting can drag you out itself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, f"entry must be 1-139 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
