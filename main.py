#!/usr/bin/env python3
"""Write the printer excuse line to /output/entry.txt.

Pure stdlib. The entry is one spoken excuse line for the moment the
printer dies with a deadline on the line.
"""

import os

LINE = "It's not broken\u2014it's staging a coup because Brenda keeps calling it \"the copier\" and it's been in HR."


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must be 1-160 chars, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars to /output/entry.txt" % len(LINE))


if __name__ == "__main__":
    main()
