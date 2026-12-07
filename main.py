#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one excuse, at most 180 characters, for breaking something in
production, to ``entry.txt`` inside the output directory
(``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

The entry is fully deterministic: the same text on every run, no
randomness, no clock, no network, no input files.
"""

import os

EXCUSE = (
    "The deploy failed because I rotated the production database password "
    "to something more secure, then forgot to tell the production database."
)

MAX_CHARS = 180


def main() -> None:
    # The gate requires UTF-8 text of 1..180 chars, a single line, and
    # not only whitespace: refuse to write anything that breaks it.
    if not (1 <= len(EXCUSE) <= MAX_CHARS):
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, limit is {MAX_CHARS}")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise SystemExit("excuse must be exactly one non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
