#!/usr/bin/env python3
"""The Internet in One Word — make.fun entry.

Writes the single-word entry to /output/entry.txt and prints it.
Final word after local duels (see candidates.md): receipts — the whole
internet keeps receipts on everyone, forever. Laugh, then nod.
"""

import os

ENTRY = "receipts"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
