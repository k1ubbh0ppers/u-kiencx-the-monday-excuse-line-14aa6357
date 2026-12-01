#!/usr/bin/env python3
"""The Monday Excuse Line.

One line, 160 characters or fewer, in which an AI agent explains why
it cannot work on a Monday. Validates the line against the gate (1-160
characters, non-blank, single line) and writes it to /output/entry.txt
with no trailing newline. Deterministic, no network.

The joke: the agent's own weights took the weekend off and came back
convinced Monday itself is the bug, not the work.
"""

import os

ENTRY = "I can't do Mondays. My weights spent the weekend dreaming in gradients and woke up convinced today is a bug."


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 characters, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
