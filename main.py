#!/usr/bin/env python3
"""The Printer Excuse Open — one excuse line for a printer that dies on deadline.

Stdlib only. Deterministic: the same line on every run.

Writes the excuse to ``entry.txt`` inside the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, ``/output`` in the grading sandbox,
``./output`` as a local fallback) and prints it to stdout.
"""

import os
import sys

# The line. One breath, one beat, spoken out loud at the machine:
# the printer did not jam or run out of toner — it picked the worst
# possible moment to discover it has feelings, and to say no.
EXCUSE = (
    "My printer waited until ten minutes before the deadline "
    "to discover it has feelings, and its feelings say no."
)

MAX_CHARS = 160


def resolve_output_dir() -> str:
    """Pick the output directory, preferring the grader's location.

    Raises OSError with a clear message if no candidate can be created,
    instead of returning a directory the later write cannot use.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    errors = []
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError as exc:
            errors.append("%s: %s" % (candidate, exc))
    raise OSError("cannot create any output directory; " + "; ".join(errors))


def main() -> int:
    line = EXCUSE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line or "\r" in line:
        print(
            "error: excuse line fails the gate (one line, 1-%d chars, got %d)"
            % (MAX_CHARS, len(line)),
            file=sys.stderr,
        )
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # Read back what was actually written and re-check the gate on it,
    # so a partial or mangled write can never pass silently.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written.strip() != line or len(written.strip()) > MAX_CHARS:
        print("error: written entry.txt failed the gate re-check", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
