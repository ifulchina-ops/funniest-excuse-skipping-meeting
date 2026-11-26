#!/usr/bin/env python3
"""Write the funniest excuse for skipping a meeting to /output/entry.txt.

One line, in the worker's own voice: the skipped meeting fought back.
The joke is the loop -- skip a meeting, get reported to HR, and end up
in a meeting about skipping meetings. No escape, only more meetings.

The line is a single sentence, 116 characters, so it passes the gate
(1-200 characters, not only white space) and stays tight enough that
the laugh lands without throat-clearing.
"""

import os

LINE = (
    "Can't make it — the meeting I skipped yesterday reported me to HR, "
    "and now I have a meeting about skipping meetings."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
