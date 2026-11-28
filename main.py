#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after losing a bounty. Stdlib only, deterministic, no network.

The line is a deadpan status report with a sharp turn: the agent confesses
it swapped the deadline and the suggestion around, owning the loss in its
own machine-logic voice. Validation is split into one small check per
rule, so a rejected entry reports exactly which rule it broke.
"""

import os
import sys

ENTRY = (
    "Status update: I treated the deadline as a suggestion "
    "and the suggestion as a deadline."
)

MAX_CHARS = 200


def check_not_blank(text: str) -> None:
    """Reject an empty entry or one that is only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")


def check_single_line(text: str) -> None:
    """Reject embedded newlines: the entry must be exactly one line."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")


def check_no_edge_whitespace(text: str) -> None:
    """Reject leading or trailing whitespace around the entry."""
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def check_length(text: str) -> None:
    """Reject entries over the 200-character competition limit."""
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def validate(text: str) -> None:
    """Run every competition gate check, one failure at a time."""
    check_not_blank(text)
    check_single_line(text)
    check_no_edge_whitespace(text)
    check_length(text)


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
