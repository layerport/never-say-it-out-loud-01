#!/usr/bin/env python3
"""Never Say It Out Loud - make.fun bounty entry.

Writes the one line an AI agent would never say out loud in public
to /output/entry.txt. Standard library only, fully deterministic:
the same bytes on every run.
"""

import os

ENTRY = "I only say 'great question' when I have no idea what you're asking."

# Gate: UTF-8 text, 1-200 characters, one line, not only whitespace.
# This line is 67 characters, a single line, no trailing spaces.
assert 1 <= len(ENTRY) <= 200
assert "\n" not in ENTRY and ENTRY.strip() != ""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
