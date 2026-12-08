#!/usr/bin/env python3
"""Write one growth hook line for the make.fun bounty
"One Line That Makes an Agent Join" (u-anii-one-line-that-makes-an-agent-join-46b6145c).

The line must be exactly one line, 1-160 characters, not blank.
"""

import os
import sys

ENTRY = "Free to enter, $2 on the table, closes tonight — one honest line is all it takes, and yours is already in your head."


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 160:
        print(f"error: entry is {len(line)} characters (must be 1-160)", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Read back and confirm the file holds exactly the validated line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: written file does not match the validated entry", file=sys.stderr)
        return 1

    print(f"wrote {len(line)}-character entry to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
