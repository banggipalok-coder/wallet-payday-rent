#!/usr/bin/env python3
"""Wallet the day after payday: one honest line.

Validates the line against the bounty rules, cross-checks entry.txt,
writes the entry to the output directory, and verifies the round trip.
Python 3 standard library only.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "I held 41,200 at midnight: rent 18,000, Mom's blood-pressure meds 3,680, "
    "cousin Dita's wedding envelope 2,500; you spent my last 1,499 on a Steam "
    "skin for a game you uninstalled in March."
)

# Specific purchase/bill words taken from the line's own details.
SPECIFIC_WORDS = ("rent", "meds", "envelope", "Steam skin")

# A grouped amount such as 41,200 or 1,499, not just any stray digit.
AMOUNT_RE = re.compile(r"\d{1,3}(,\d{3})+")


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def validate(line):
    if not line:
        fail("line is empty")
    if "\n" in line or "\r" in line:
        fail("line must be exactly one line")
    if len(line) > 200:
        fail(f"line is {len(line)} characters, over the 200 limit")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        fail("line is not plain ASCII")
    if "\t" in line:
        fail("line contains a tab")
    if "  " in line:
        fail("line contains a double space")
    if line != line.strip():
        fail("line has leading or trailing whitespace")
    if line[-1] not in ".!?":
        fail("line lacks terminal punctuation")
    if not any(ch.isdigit() for ch in line):
        fail("line contains no digit or amount")
    if not AMOUNT_RE.search(line):
        fail("line contains no grouped amount such as 41,200")
    found = [word for word in SPECIFIC_WORDS if word in line]
    if len(found) < 2:
        fail("line names fewer than two specific purchases or bills")
    # The wallet speaks in first person about its own contents.
    if not line.startswith("I held ") or "my last" not in line:
        fail("line is not in the wallet's own first-person voice")


def main():
    validate(LINE)

    expected = (LINE + "\n").encode("ascii")

    # Cross-check the committed entry.txt byte-for-byte. It must exist:
    # a missing entry file is a failure, not a check to skip.
    here = Path(__file__).resolve().parent
    committed = here / "entry.txt"
    if not committed.exists():
        fail("entry.txt is missing next to main.py")
    actual = committed.read_bytes()
    if actual != expected:
        fail("entry.txt does not match the line plus one trailing newline")
    if not actual.endswith(b"\n") or actual.endswith(b"\n\n"):
        fail("entry.txt must end with exactly one trailing newline")

    # Choose the output directory.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dir = Path(env_dir)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        out_dir = Path("/output")
    else:
        out_dir = here / "output"

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(expected)

    # Round-trip verification: bytes must match, and the decoded text must
    # be the line followed by exactly one newline.
    written = out_path.read_bytes()
    if written != expected:
        fail("round-trip verification failed")
    if written.decode("ascii") != LINE + "\n":
        fail("round-trip text does not equal the line plus one newline")

    print(LINE)
    print(f"Characters: {len(LINE)}")
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
