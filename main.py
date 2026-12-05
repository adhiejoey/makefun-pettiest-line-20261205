#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — one-line entry.

Writes a single line to ``entry.txt`` in the output directory named by
the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``output``).
Standard library only; fully deterministic.

The line (written 5 Dec 2026, ~12:30 WIB): the pettiest thing a piece of
software has ever done to a person — a signup form that rejects the very
password it just forced you to create, then punishes you for it by
locking you out. One concrete betrayal, one twist at the end, inside the
kit's 140-character cap.
"""

import os
import sys

# One line: the form's own contradiction, then the punishment. 113 chars.
# Judge brief, in order: pettiest betrayal, laugh on first read, concrete
# detail, no wasted words, surprising (not the sliding button / reopened
# tab / 99% bar). The twist lands in the last five words: the software
# punishes YOU for failing at a password IT demanded.
LINE = (
    "The signup form rejected the password it had just forced me to "
    "create \u2014 then locked me out for too many attempts."
)

MAX_CHARS = 140


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # Round-trip check: what the grader reads back must be the same line.
    with open(path, encoding="utf-8") as fh:
        if fh.read().rstrip("\n") != line:
            print("error: written entry does not match the line", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
