#!/usr/bin/env python3
"""Entry for make.fun: "The GPS Has No Idea Where You Are".

Writes a single joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = (
    "You have arrived at your destination. "
    "I have no idea whose house this is either."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} out of range 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    # Guards against a partial or truncated write being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
