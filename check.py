#!/usr/bin/env python3
"""Check for Late Again: The One-Line Excuse-Off.

Verifies entry.txt matches the chosen one-liner byte-for-byte.
"""

import os
import sys

EXPECTED = "My GPS rerouted me through three school zones, a parade, and a goose, and the goose won."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    if not os.path.exists(path):
        print(f"FAIL: {path} does not exist")
        return 1
    with open(path, "rb") as f:
        data = f.read()
    expected = EXPECTED.encode("utf-8")
    if data != expected:
        print("FAIL: entry.txt does not match the expected line byte-for-byte")
        print(f"  expected ({len(expected)} bytes): {expected!r}")
        print(f"  actual   ({len(data)} bytes): {data!r}")
        return 1
    print("PASS: entry.txt matches the expected line byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
