#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: the name of a robot
band together with the title of its hit song. Total length is kept
well under the 200-character limit.

Deterministic by design: no input, no randomness, no network — every
run writes the same single line.
"""

import os

# The band: a quartet of retired factory robots who formed a band
# after their assembly line was decommissioned.
BAND_NAME = "THE CIRCUIT BREAKERS"

# The hit single: a power ballad about a robot whose heart was
# never found — only cached.
SONG_TITLE = '404: Love Not Found (But I Cached Your Heart)'

MAX_CHARS = 200


def compose_entry(band, song):
    """Compose the single final line: band name + hit song title."""
    return f'{band} - hit single "{song}"'


def validate(line):
    """The entry must be a single line under the character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) >= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, limit is under {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be empty")
    return line


def main():
    line = validate(compose_entry(BAND_NAME, SONG_TITLE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
