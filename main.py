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
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail hard instead of silently
    # writing an invalid entry.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate needs 1-199")
    if not ENTRY.strip():
        raise SystemExit("entry is only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    ENTRY.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Verify what was actually written, not just what we meant to write.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("written entry differs from ENTRY")
    if not 1 <= len(written) <= 199 or not written.strip():
        raise SystemExit("written entry fails the 1-199 character gate")


if __name__ == "__main__":
    main()
