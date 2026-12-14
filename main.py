#!/usr/bin/env python3
"""Print the alarm clock's excuse and write it to entry.txt."""

import os
from pathlib import Path

LINE = "I did ring — your landlord's parrot answered, said you'd moved out, and I struck you off my rounds like a cancelled milk delivery."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
