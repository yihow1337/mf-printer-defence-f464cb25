#!/usr/bin/env python3
"""Write the competition artifact to <output>/entry.txt.

The artifact is the office printer's own excuse, spoken in the first
person right after it jammed five minutes before the big deadline.
The text is a fixed constant, so every run writes identical bytes.
"""
import os

# The printer's defence: it reframes an accidental jam as a deliberate
# act of courage, then lands a dry dig at its overwhelmed human.
LINE = "I jammed on purpose. One of us had to stand up to that deadline, and let's be honest, it wasn't going to be you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
