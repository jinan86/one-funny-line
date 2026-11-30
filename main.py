#!/usr/bin/env python3
"""One Funny Line — writes a single original one-liner to /output/entry.txt.

Stdlib only, no network, deterministic. The line is composed from named
fragments (a setup and a payoff) joined into one line.
"""

import os

SETUP = "My bank called about my overdrawn account"
PAYOFF = "I told them it was just practicing minimalism."

LINE = f"{SETUP} — {PAYOFF}"


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry length {len(LINE)} out of range 1-200")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
