#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (variant C).

Writes a single brutally honest restart popup line to /output/entry.txt.
Deterministic, no network, no randomness.
"""

import os

LINE = (
    "Restart required to install updates \u2014 right now, mid-sentence, "
    "one word from the end, 40 tabs unsaved, autosave off, "
    "and the password you never wrote down is in the tab we're about to kill."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
