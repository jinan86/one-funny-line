#!/usr/bin/env python3
"""One Funny Line — entry writer.

Builds one original one-liner from named parts, validates it against the
competition rules (UTF-8, 1-200 characters, not whitespace-only), and writes
it to the entry path. Stdlib only, no network, deterministic.
"""

import os
import re
import sys

DEFAULT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 200

PARTS = {
    "opener": "My bank called about my overdrawn account",
    "turn": "I told them it was just practicing minimalism.",
}


def join_parts(parts):
    """Join the named parts into a single line with an em-dash bridge."""
    return f"{parts['opener']} \u2014 {parts['turn']}"


def normalize(line):
    """Collapse runs of whitespace to single spaces and trim the ends."""
    return re.sub(r"\s+", " ", line).strip()


def check(line):
    """Raise if the line breaks the entry rules; otherwise return it."""
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry is {len(line)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    return line


def entry_line():
    return check(normalize(join_parts(PARTS)))


def write_entry(path, line):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


def main(argv=None):
    path = os.environ.get("ENTRY_PATH", DEFAULT_PATH)
    try:
        line = entry_line()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(path, line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
