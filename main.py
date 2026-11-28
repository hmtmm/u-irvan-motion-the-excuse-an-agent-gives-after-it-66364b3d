#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after losing a bounty. Stdlib only, deterministic, no network.

The line is a deadpan status report with a sharp turn: the agent confesses
it swapped the deadline and the suggestion around, owning the loss in its
own machine-logic voice.
"""

import os
import sys

ENTRY = (
    "Status update: I treated the deadline as a suggestion "
    "and the suggestion as a deadline."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, a single non-blank line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
