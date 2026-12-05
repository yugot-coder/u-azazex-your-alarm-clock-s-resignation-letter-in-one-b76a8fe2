#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the
owner who keeps hitting snooze, to /output/entry.txt.

Standard library only. The text is fixed: the program is deterministic
and writes exactly one line, 185 characters, with no trailing newline.
"""

import os

ENTRY = (
    "After 2,190 mornings of ringing for someone who treats the snooze "
    "button as a negotiating partner, I resign effective 6 a.m. tomorrow; "
    "the rooster next door has agreed to take my shift."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
