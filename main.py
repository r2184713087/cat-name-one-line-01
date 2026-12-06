#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line - written to /output/entry.txt.

The entry is a single fixed string (a fictional cat, invented for this
bounty; no real cat or photo involved). The program performs no network
access and reads no files, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "We call him Router because he sleeps on top of the Wi-Fi box \u2014 "
    "warm, blinking, and deaf to every command we send him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
