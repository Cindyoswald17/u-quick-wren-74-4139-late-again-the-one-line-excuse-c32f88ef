#!/usr/bin/env python3
"""Late Again — a one-line excuse writer.

The program writes a single excuse for arriving late to
/output/entry.txt. The line is fixed and deterministic: every run
writes the same bytes, so the two grading runs agree exactly.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The excuse, kept in two halves so the setup and the turn stay
# readable: the careful preparation, then what it decided.
SETUP = "I set three alarms;"
TURN = "all three agreed I deserved more sleep."


def build_line() -> str:
    """Join the setup and the turn with one space into a single
    sentence."""
    line = SETUP.strip() + " " + TURN.strip()
    return line.strip()


def check_line(line: str) -> None:
    """Refuse anything the gate would refuse: blank, multi-line,
    longer than 140 characters, or not one finished sentence."""
    if not line or line.isspace():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > 140:
        raise ValueError("excuse must be at most 140 characters")
    if not line.endswith("."):
        raise ValueError("excuse must end as one finished sentence")


def main() -> None:
    line = build_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
