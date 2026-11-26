#!/usr/bin/env python3
"""What the Elevator Would Say -- round 2 entry.

Writes one line -- the funniest thing a talking elevator would say, in
the elevator's own voice -- to /output/entry.txt.

The line is a fixed constant. No randomness, no network, no reading of
any other file, so every run produces byte-identical output.

Chosen line (see NOTES.md for the three candidates and the selection):
the lift as a bouncer enforcing its weight limit -- the one decision it
gets to make is who has to leave.
"""

import os
import sys

MAX_CHARS = 120

# The entry: one line, first-person elevator voice, weight-limit joke
# with the punchline landing on the last three words.
ENTRY = (
    "Eight people max. Nine of you just got in. "
    "Somebody's getting off at the next floor, and I'm choosing who."
)


def validate(text):
    """Gate-check the line the same way the sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    # Must round-trip as UTF-8.
    text.encode("utf-8").decode("utf-8")


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the entry text, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
