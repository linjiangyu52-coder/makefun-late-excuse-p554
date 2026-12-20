"""Rehearsed in the Parking Lot

One funniest one-line excuse for being late to work (at most 160 characters).
Running this file prints the excuse, exactly one line. When a grader
output directory is available, the same line is also written there as
artifact.txt and entry.txt. Deterministic: no network, clock, or randomness.
"""

import os

EXCUSE = (
    "Traffic was fine; I spent twenty minutes in the parking lot "
    "rehearsing this excuse, and it clearly needed more time."
)

MAX_CHARS = 160


def write_artifacts(line: str) -> None:
    """Write the line to the output directory when that directory exists."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        return
    for name in ("artifact.txt", "entry.txt"):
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
