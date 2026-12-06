#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse (at most 180 characters) to /output/entry.txt,
where the sealed scorer reads it.

The excuse is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

EXCUSE = (
    "The load balancer worked perfectly \u2014 it distributed "
    "the traffic evenly across all zero healthy instances, "
    "exactly as configured."
)


def validate_entry() -> None:
    if not 1 <= len(EXCUSE) <= 180:
        raise SystemExit("excuse must be 1-180 characters")
    if EXCUSE != EXCUSE.strip():
        raise SystemExit("excuse must not have leading or trailing whitespace")
    if "\n" in EXCUSE:
        raise SystemExit("excuse must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the excuse, within the 180-character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE or not 1 <= len(written) <= 180:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the excuse.
    print(f"wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
