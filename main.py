#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``): the first thing a Wi-Fi router says
when it finally confesses why it dies at the worst moment every
night, within 280 characters. The line is fixed, so every run
produces byte-identical output. Before writing, it is checked
against the competition gate and the form the judge checks
first: one line, one sentence, 1-280 characters, not only
whitespace.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Draft candidates considered for the pairwise judge:
#   "I die at the plot twist because you named me
#    PrettyFlyForAWiFi and I have carried that shame through
#    400 movie nights."
#   "I die at the plot twist every night because the microwave
#    next door is blackmailing me with footage of me blinking."
#   "I do not die at random; I wait until you say 'one more
#    episode' for the ninth time, then I go to sleep like a
#    responsible adult."
# The SSID-shame and microwave-blackmail lines are absurd but
# lean on familiar router jokes, and the responsible-adult line
# is a complaint more than a confession. The winner below is a
# grudge only a router that survived years of movie nights
# would hold: it admits the deaths are timed, names the worst
# moment (the plot twist), and reveals the petty motive — the
# owner's buffering face, frozen in 4K, is the one show it
# still enjoys. One sentence, deadpan, and the punchline is
# the confession itself rather than an explanation of it.
TEXT = (
    "I time my nightly death to the plot twist because your "
    "buffering face — frozen, in 4K — is the only show I've "
    "enjoyed in six years of movie nights."
)

MIN_CHARS = 1
MAX_CHARS = 280


def problems_with(line: str) -> list[str]:
    """List every gate/form violation in `line`; empty means ok."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    # Form the judge checks first: one sentence, ending in a
    # full stop, with no other sentence-ending punctuation.
    if not line.endswith("."):
        found.append("line must be one sentence ending in a full stop")
    elif any(mark in line[:-1] for mark in ".!?"):
        found.append("line must be a single sentence")
    return found


def main() -> int:
    bad = problems_with(TEXT)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != TEXT:
        print("gate: entry.txt on disk is not the text", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
