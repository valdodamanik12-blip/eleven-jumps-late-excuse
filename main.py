#!/usr/bin/env python3
"""Write the one-line excuse for being late to the output file."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: a toddler made me watch her jump off the same step "
    "eleven times; leaving mid-performance felt illegal."
)


def main() -> None:
    # Gate: exactly one line, 1-120 characters, not only whitespace.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120 and EXCUSE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
