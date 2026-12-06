#!/usr/bin/env python3
"""Write the competition entry: one funny line about 47 tabs and one typo."""
import os

LINE = "I opened 47 tabs to fix one typo because the typo turned out to be load-bearing, and I needed 46 second opinions before touching it."

def main():
    # Gate: entry must be 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry out of gate bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
