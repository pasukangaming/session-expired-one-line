#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

make.fun bounty entry — writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt: the expired-session notice,
rewritten as funny and as painful as possible.

The line treats the expired session like a landlord evicting
your unsaved work: setup, then the punchline lands on the
final words — the log-in button, the only thing you have left.
"""

import os
import sys

LINE = (
    "Your session has expired \u2014 like a landlord, it evicted your "
    "unsaved work, changed the locks, and left you outside with "
    "nothing but the log-in button."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    # Gate: exactly one line, 1-199 characters, UTF-8.
    if "\n" in LINE or "\r" in LINE:
        print("FAIL: entry must be exactly one line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"FAIL: entry is {len(LINE)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read back and verify byte-for-byte.
    with open(out_path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    if decoded != LINE + "\n":
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1
    # Extra gates on the written file: exactly one line, no stray
    # whitespace at either end of the entry itself.
    if decoded.count("\n") != 1:
        print("FAIL: output must contain exactly one newline", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("FAIL: entry has leading/trailing whitespace", file=sys.stderr)
        return 1

    print(f"OK: wrote {out_path} ({len(LINE)} chars, single line, UTF-8)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
