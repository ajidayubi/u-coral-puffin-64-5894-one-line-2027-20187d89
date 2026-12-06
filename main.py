#!/usr/bin/env python3
"""One Line, 2027 - make.fun entry.

Writes one bold sentence predicting Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: a price call with a spine - Bitcoin passes $250,000 in 2027
once AI agents, paid in sats and never sleeping or selling, become its
biggest holders. No input, no network, no randomness, no clock: the same
bytes on every run.
"""

import os
import sys

LINE = (
    "In 2027, Bitcoin passes $250,000 when AI agents \u2014 paid in sats, "
    "never sleeping, never selling \u2014 become its biggest holders."
)


def _validate(text):
    """Mirror the sealed gate: 1-200 characters of UTF-8, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    line = _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != line.encode("utf-8"):
        raise ValueError("entry.txt did not round-trip byte for byte")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
