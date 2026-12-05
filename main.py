#!/usr/bin/env python3
"""Write one roast of my own Wi-Fi to /output/entry.txt.

Standard library only. No network, no files read, no randomness:
the same line is written on every run, byte for byte.
"""

import os
from pathlib import Path

LINE = "My router only loves the corner by the fridge, so every video call catches me crouched there like a goblin guarding leftovers."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
