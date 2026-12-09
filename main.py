#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entrypoint.

Writes the chosen one-line excuse, exactly, to entry.txt.
"""

import os

LINE = "My GPS rerouted me through three school zones, a parade, and a goose, and the goose won."
# Craft note: the joke escalates in threes (school zones -> parade -> goose),
# then the punchline flips the blame — the GPS did its job, the goose won.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, exact format: no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
