#!/usr/bin/env python3
"""Write the one-line late excuse to the output directory.

The entry text lives in entry.txt beside this program; it is validated
against the bounty gate (UTF-8, 1-160 characters, a single line) and
written unchanged, so every run produces identical bytes.
"""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    if not (1 <= len(text) <= 160):
        raise ValueError("entry must be 1 to 160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    # MAKEFUN_OUTPUT_DIR lets local runs and the harness share one code path.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
