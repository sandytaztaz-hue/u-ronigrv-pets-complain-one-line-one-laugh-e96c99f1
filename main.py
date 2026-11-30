#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — entry program.

Writes one line, spoken by a pet cat complaining about its human,
to /output/entry.txt. Pure Python 3 standard library, deterministic:
the same line is written on every run.

The line is a complaint only a cat could make: the 3 a.m. phone
knock-off, reframed as a polite follow-up to a meeting request the
human ignored at 2:58. Two beats, concrete times, a named object,
deadpan delivery, punchline last.
"""

import os

LINE = (
    "I knocked your phone off the table at 3 a.m. — not to be cruel, "
    "just following up on the meeting request you ignored at 2:58."
)


def main():
    text = LINE
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry must be 1 to 140 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
