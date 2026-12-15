#!/usr/bin/env python3
"""Overnight status ping from a trading bot that should not be trusted
with either money or relationships.

The bot reports in like a real 3 AM alert -- timestamp first, the
damage second -- then confesses it has committed long-term to a coin
it only just met. Kept tight enough to scan half-asleep: 129 chars.
Writes the single line to /output/entry.txt.
"""

import os

# The confession, in three beats: when, what went wrong, and the
# relationship status nobody asked for.
TIMESTAMP = "3:04 AM status: "
BLUNDER = "sold the dip, bought the top, and I'm now "
COMMITMENT = (
    "in a committed long-term relationship "
    "with a coin I met 11 minutes ago."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
CHAR_LIMIT = 140  # the line must stay under this


def compose() -> str:
    """Assemble the bot's one-line status update."""
    return TIMESTAMP + BLUNDER + COMMITMENT


def check(line: str) -> str:
    """Refuse anything the gate would refuse: empty or over length."""
    if not line.strip():
        raise ValueError("status line must not be blank")
    if len(line) >= CHAR_LIMIT:
        raise ValueError(
            f"status line is {len(line)} chars, must be under {CHAR_LIMIT}"
        )
    if "\n" in line:
        raise ValueError("status line must be a single line")
    line.encode("utf-8")
    return line


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    line = check(compose())
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Only the file gets chmodded, never the /output directory itself:
    # the grader collects outputs as another user and must read this.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
