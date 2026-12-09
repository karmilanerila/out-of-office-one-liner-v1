#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown (make.fun program/v1).

Writes a single out-of-office auto-reply line to entry.txt: a real person
away until Monday whose inbox has been handed to Dave from Accounts -- and
Dave's entire reply vocabulary is one word, delivered twice.

The program is deliberately deterministic: same input, same bytes, every
run. It writes the file directly (no temporary file) so the grader's
collector can read it, and honours MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

LINE = (
    "Away until Monday. Dave from Accounts has my inbox. "
    "He has replied to you twice, both times with 'noted.'"
)


def output_path():
    """Resolve where entry.txt goes: the harness dir, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check_gate(text):
    """Mirror the competition gate before writing: UTF-8, 1-120 chars,
    not only whitespace. Fail loudly instead of emitting an invalid line."""
    if not text.strip():
        raise SystemExit("gate: line is empty or only whitespace")
    if len(text) > 120:
        raise SystemExit("gate: line is %d chars, over the 120 limit" % len(text))
    text.encode("utf-8")  # raises on any non-encodable character
    return text


def main():
    line = check_gate(LINE)
    path = output_path()
    data = line.encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != line:
        raise SystemExit("verify: bytes on disk differ from the line")
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
