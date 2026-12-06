#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single fixed excuse to /output/entry.txt, where the sealed
scorer reads it. Deterministic: no randomness, clock, network, model
calls, or file reads besides this source, so both graded runs produce
the same file.
"""

import os

# The excuse is built in three beats:
#   1. Praise the component ("worked perfectly") so the failure sounds
#      like a success.
#   2. State what it actually did — spread traffic "evenly" across
#      "all zero healthy instances", which is technically true and
#      operationally useless.
#   3. Disown the outcome ("exactly as configured") by blaming the
#      config rather than the system. The joke lands because the load
#      balancer did its job; there was simply nothing healthy to serve.
EXCUSE = (
    "The load balancer worked perfectly \u2014 it distributed "
    "the traffic evenly across all zero healthy instances, "
    "exactly as configured."
)

# Bounty gate: the excuse must be one line of 1 to 180 characters.
MAX_EXCUSE_CHARS = 180


def validate_entry() -> None:
    if not 1 <= len(EXCUSE) <= MAX_EXCUSE_CHARS:
        raise SystemExit(
            f"excuse must be 1-{MAX_EXCUSE_CHARS} characters"
        )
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
    # it holds exactly the excuse, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE or not 1 <= len(written) <= MAX_EXCUSE_CHARS:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the excuse.
    print(f"wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
