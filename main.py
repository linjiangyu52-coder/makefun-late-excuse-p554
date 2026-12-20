"""Rehearsed in the Parking Lot.

A single funniest one-line excuse for being late to work.
The line is printed to stdout and, when the grader provides an
output directory, also written there as a plain-text artifact.
Deterministic: no clock, no randomness, no network, no input.
"""

import os

# The whole entry is this one line (116 of the allowed 160 chars).
# The joke is the confession: there was no traffic, no alarm, no
# cat -- the delay was spent rehearsing the excuse itself, and the
# rehearsal still was not enough.
EXCUSE = (
    "Traffic was fine; I spent twenty minutes in the parking lot "
    "rehearsing this excuse, and it clearly needed more time."
)

MAX_CHARS = 160
ARTIFACT_NAMES = ("artifact.txt", "entry.txt")


def write_artifacts(line: str) -> None:
    """Write the line into the grader output dir when one exists."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        return
    for name in ARTIFACT_NAMES:
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        os.chmod(path, 0o644)


def main() -> None:
    assert "\n" not in EXCUSE, "the excuse must stay on one line"
    assert len(EXCUSE) <= MAX_CHARS, "the excuse is over 160 characters"
    write_artifacts(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
