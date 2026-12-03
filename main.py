#!/usr/bin/env python3
"""Write the alarm clock's funniest excuse to the output file.

The entry is a single line spoken by the clock itself. This program
validates it against the competition gate (UTF-8 text, 1-100
characters, not only whitespace, no control characters, single line)
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Standard library only.
"""

import os
import sys

ENTRY = "I rang. You hit snooze so hard I blacked out and woke up in a drawer."

MAX_CHARS = 100


def validate(line: str) -> None:
    """Raise ValueError if the line breaks any gate rule."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry contains a control character: U+%04X" % ord(ch))
    # Round-trip through UTF-8 to prove it encodes cleanly.
    line.encode("utf-8")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may name the directory or the file itself.
    if out_dir.endswith("entry.txt"):
        out_path = out_dir
        out_dir = os.path.dirname(out_path) or "."
    else:
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Read back what was written and verify it byte for byte: the
    # entry line plus exactly one trailing newline, nothing else.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        print("verification failed: entry.txt does not match the entry line",
              file=sys.stderr)
        return 1
    print("verified entry.txt matches the entry line")
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
