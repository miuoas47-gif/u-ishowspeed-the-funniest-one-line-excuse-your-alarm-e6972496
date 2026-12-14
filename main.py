#!/usr/bin/env python3
"""The alarm clock's excuse, delivered exactly once and exactly as written.

The grader runs this file with no arguments. It writes a single line to
``output.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to ``./out``),
encoded as explicit UTF-8 bytes with one trailing newline, so every run
produces byte-identical output regardless of locale or platform defaults.
"""

import os
from pathlib import Path

# The entry: one line, in the alarm clock's own apologetic voice.
EXCUSE = (
    "Sorry — you keep hitting snooze like it's a loyalty program, "
    "and I didn't want to be the one to break your streak."
)

OUTPUT_FILENAME = "output.txt"


def output_directory() -> Path:
    """Return the grader's output directory, or ./out for a local run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("./out")


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    payload = f"{EXCUSE}\n".encode("utf-8")
    (destination / OUTPUT_FILENAME).write_bytes(payload)


if __name__ == "__main__":
    main()
