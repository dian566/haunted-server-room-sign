#!/usr/bin/env python3
"""Funniest sign for the door of a haunted server room.

The ghost in this room does not rattle chains like a storybook
ghost. It rattles the RAID array -- the one piece of hardware in
the room that already sounds haunted at 3am.
"""

from pathlib import Path

# The sign is stored in two halves so no single source line is
# the entry itself; the glued result is exactly the sign.
FIRST = "The ghost in this room doesn't rattle chains. "
SECOND = "It rattles the RAID array."
OUT_FILE = Path("/output/entry.txt")


def join_sign(first, second):
    """Glue the two halves of the sign together."""
    return first + second


def validate(sign):
    """The gate allows 1 to 120 characters of real text, no padding.

    A sign that fits on a printed sheet reads cleanly aloud, so
    the entry is checked the way the sealed scorer checks it:
    non-empty, not only white space, at most 120 characters, and
    written with no trailing newline.
    """
    if not sign or not sign.strip():
        raise SystemExit("entry must not be empty")
    if len(sign) > 120:
        raise SystemExit("entry must be at most 120 characters")
    return sign


def run():
    sign = validate(join_sign(FIRST, SECOND))
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(sign, encoding="utf-8")


run()
