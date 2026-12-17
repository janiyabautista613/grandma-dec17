# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner — make.fun entry.

Writes one grandma text (at most 120 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

LINE = (
    "Sweetie, I hid emergency money in the Bible. "
    "Your uncle found Jesus three times this month, pray for him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
