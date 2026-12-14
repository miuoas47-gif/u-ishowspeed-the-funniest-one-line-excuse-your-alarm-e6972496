#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You."""

import os
from pathlib import Path

LINE = "Sorry, I checked your 3 a.m. search history and decided you needed sleep more than you needed that 9 a.m. meeting."


def main() -> None:
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
