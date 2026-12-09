#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line for a missed deadline.

The excuse is a single sentence, kept well inside the 140-character gate:
specific (a cat, a deleted draft, a keyboard), sayable out loud, and it lands
on a sharp turn — the cat blames *me* for the missed deadline.
"""

import os

EXCUSE = (
    "My cat deleted the final draft, sat on the keyboard, and is now "
    "staring at me like I'm the one who missed the deadline."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-140 characters.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, must be 1-140")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
