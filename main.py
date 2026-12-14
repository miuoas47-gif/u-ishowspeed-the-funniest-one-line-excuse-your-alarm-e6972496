#!/usr/bin/env python3
"""The funniest one-line excuse your alarm clock gave for not waking you."""

import os
from pathlib import Path

LINE = "At 6:30 you were sleeping like a person with no enemies, so I called in dead."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
