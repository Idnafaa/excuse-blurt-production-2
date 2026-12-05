#!/usr/bin/env python3.13
"""Write the excuse entry to /output/entry.txt.

The line is the panicked sentence you blurt out in the incident channel
right after a DROP TABLE takes production down with it.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The excuse itself: a DROP that was never meant as a command, and a
# backup server that turned out to be the same person who ran it.
EXCUSE = (
    "I thought DROP was short for 'drop by and say hi to the backup "
    "server.' The backup server, it turns out, was also me."
)


def main() -> None:
    # Sanity-check the gate before writing: 1-140 characters, real text.
    assert 1 <= len(EXCUSE) <= 140, "excuse must fit the 140-char gate"
    assert EXCUSE.strip(), "excuse must not be blank"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
