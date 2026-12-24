#!/usr/bin/env python3
"""Write the one-line entry naming Santa's backup reindeer.

Deterministic, stdlib only. Writes entry.txt into OUTPUT_DIR if set,
otherwise /output. Clears only the contents of the output directory,
never the directory itself.
"""

import os
import sys

LINE = "Subordinate Clause, Santa's backup reindeer — can't stand alone."


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'“”‘’":
        raise ValueError("line must not be wrapped in surrounding quotes")
    line.encode("utf-8")  # must be UTF-8 encodable for the gate


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    payload = (LINE + "\n").encode("utf-8")
    with open(tmp, "wb") as fh:
        fh.write(payload)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, target)
    with open(target, "rb") as fh:
        if fh.read() != payload:
            raise ValueError("round-trip check failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
