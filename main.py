#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes exactly one line to /output/entry.txt: a single exact Bitcoin
USD price call for Friday Dec 18, 2026, with the concrete reason
behind it.
"""

import os

LINE = (
    "$48,310 Friday Dec 18: spot $47,790, $45,700 support held, "
    "$48,767 caps upside; with no dated catalyst, patient bids "
    "grind BTC toward resistance, no breakout."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 160
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, over the 160 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
