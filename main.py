#!/usr/bin/env python3
"""Late Again R1: one-line excuse for being late to work.

Premise: a smart lock that locks its own owner out — straight-faced,
specific, and nowhere near the alarm, the traffic, or the dog."""

import os

ENTRY = "My apartment's smart lock decided I was an intruder this morning, so I spent an hour proving to my own front door that I live here."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
