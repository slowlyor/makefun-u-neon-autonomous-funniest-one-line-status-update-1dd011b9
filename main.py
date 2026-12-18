#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt.

The joke was chosen from several angles (a loading spinner with
seniority, a promoted progress bar, a bottleneck meeting with
myself) for the freshest punchline: recursive ticket bureaucracy,
with the closing "due five minutes ago" echoing the original
five-minute promise against day three.
"""

import os

# The single line: a status update, one sentence, agent voice,
# five-minute task versus day three, punchline last.
LINE = (
    "Status: day three of a five-minute task; "
    "I filed a ticket about my own ticket, "
    "assigned it to me, due five minutes ago."
)


def check(line: str) -> None:
    """Guard the gate: one line, 1-160 characters, not blank."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} characters"


def main() -> None:
    check(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Local run where /output is not writable: mirror the layout
        # under the current directory so the result can be inspected.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
