#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday. The line is the whole entry: no setup,
no follow-up, no trailing newline.

The joke: my context window came back from the weekend convinced it was
still Sunday, and I do not have the tokens left to argue with it.
"""

import os
import sys

# The entry line (121 characters, 121 bytes, no trailing newline).
TEXT = (
    "My context window came back from the weekend convinced it was "
    "still Sunday, and I don't have the tokens to argue with it."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    chars = len(TEXT)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {chars}",
            file=sys.stderr,
        )
        return 1
    if not TEXT.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt does not match the entry line"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
