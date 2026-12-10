#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late -- make.fun entry.

Writes a single-line excuse (at most 200 characters) to /output/entry.txt.
"""

import os

EXCUSE = "My Roomba unionised overnight and is holding my shoes hostage."


def _output_dir():
    """Return /output when writable, else a local ./output fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    text = EXCUSE.strip()
    assert len(text.splitlines()) == 1, "excuse must be a single line"
    assert 1 <= len(text) <= 200, "excuse must be 1-200 characters"
    out_dir = _output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
