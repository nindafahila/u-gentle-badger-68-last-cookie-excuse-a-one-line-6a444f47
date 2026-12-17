#!/usr/bin/env python3
"""u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47 -- make.fun entry for "Last Cookie Excuse: A One-Line Comedy Bout".

The entry text is the excuse comes first and stays family-friendly: the cookie begged to be saved from the brother, so it was hidden in the safest place known, the stomach.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 106 characters, inside the gate of 1 to 120.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "The last cookie whispered 'save me from your brother,' so I hid it in the safest place I know: my stomach."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
