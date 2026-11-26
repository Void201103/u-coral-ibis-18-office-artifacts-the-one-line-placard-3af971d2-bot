#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes one museum-placard line about a 1998 office shredder to
/output/entry.txt. Fully deterministic: the same bytes on every run,
no network access, no clock, no randomness.
"""

import os

LINE = "Shredder, c. 1998, steel teeth and one red eye. The tribe's confessional: sins went in whole and came out as snow. Gift of Legal, who kept no copies."


def main():
    # The sealed gate accepts 1-180 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "entry out of gate bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
