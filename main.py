"""Entry program for "The Pettiest Line a Program Ever Delivered".

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library only; the output is a fixed line, so repeated runs
are byte-identical.
"""

import os
import sys

LINE = "Spellcheck changed 'meeting at 3' to 'meeting at sea.' Twelve people are now on a boat."

MAX_CHARS = 140


def main():
    text = LINE
    if not text or not text.strip():
        print("entry line must not be blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("entry line exceeds %d characters" % MAX_CHARS, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        print("written entry does not match the expected line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
