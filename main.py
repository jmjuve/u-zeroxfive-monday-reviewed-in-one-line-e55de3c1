#!/usr/bin/env python3
"""Write a funny one-line review of Monday to entry.txt.

A single line, under 200 characters, with no title and no explanation.
Deterministic: the same output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "Monday, reviewed: one star — showed up uninvited, brought rain, ate my weekend, and left a meeting at 8am like a tip."
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"review must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("review must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("review must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt did not round-trip after write")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
