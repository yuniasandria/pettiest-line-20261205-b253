"""Entry program for "The Pettiest Line a Program Ever Delivered".

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library only; the output is a fixed line, so repeated runs
are byte-identical.
"""

import os
import sys

LINE = "Maps rerouted me past my ex's house three times. The third time it said 'You have arrived.'"

MAX_CHARS = 140


def main():
    text = LINE
    if not text or not text.strip():
        print("entry line must not be blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("entry line exceeds %d characters" % MAX_CHARS, file=sys.stderr)
        return 1
def write_entry(text):
    candidates = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidates.append(entry_out)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    candidates.append(os.path.join(out_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    seen = set()
    written_paths = []
    for path in candidates:
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            with open(path, "r", encoding="utf-8", newline="") as handle:
                if handle.read() != text:
                    continue
            written_paths.append(path)
        except OSError:
            continue
    return written_paths


def main():
    text = LINE
    if not text or not text.strip():
        print("entry line must not be blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("entry line exceeds %d characters" % MAX_CHARS, file=sys.stderr)
        return 1
    written = write_entry(text)
    if not written:
        print("could not write entry to any output location", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
