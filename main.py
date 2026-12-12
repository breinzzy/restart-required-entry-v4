#!/usr/bin/env python3
"""
Restart Required to Update: The Honest One-Line Popup — v3 entry.

Round 2 evidence: v2 ("move one button three pixels... apology...
will not be restored") ranked #410 of 5,360 with a 599,346 win rate,
up from v1 at #1,722 of 3,590 (506,149). The trivial-reason plus
specific-loss framing clearly worked, but it was still three slow
sentences built from crowded furniture: a countdown, a grayed-out
"Remind me later", and tabs that will not come back. Hundreds of
entries live in that same room, so v3 changes the angle entirely
instead of polishing v2.

The new angle is timing sadism, confessed out loud. The popup admits
it ignored three idle hours — the long stretch when a restart would
have cost nothing — and chose this exact moment instead. That is the
painful realism everyone recognizes: updates never arrive while you
are idle, they arrive mid-sentence. The losses are then named fast
and concrete: 40 tabs, a half-written resignation (a sentence you
cannot rewrite the same way twice, and a decision with a deadline
of its own), and a one-time code expiring (scarcity with a clock on
it — miss it and it is gone, not postponed). The closer, "'Later'
was decorative", lands the helplessness in three words instead of
explaining the grayed-out button everyone already knows.

Structure: countdown for urgency, confession for wit, two specific
irreversible losses for stakes, short punchline for timing. At 161
characters it reads in one breath, which matters in a pairwise
judge that rewards the quicker laugh.

The program writes exactly this one line plus a trailing newline to
/output/entry.txt, validates it (1-199 characters, single line,
trimmed), then reads it back and checks it matches.
"""

import os
import sys

LINE = (
    "Restart required in 10 seconds. We ignored 3 idle hours and "
    "chose now: 40 tabs, a half-written resignation, and a one-time "
    "code expiring. 'Later' was decorative."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line length {len(line)} outside 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must be trimmed")
    if "Restart required" not in line:
        raise ValueError("line must contain 'Restart required'")
    if "40 tabs" not in line:
        raise ValueError("line must contain '40 tabs'")
    if "idle hours" not in line:
        raise ValueError("line must keep the idle-hours confession")
    if not line.endswith("decorative."):
        raise ValueError("line must end on the decorative punchline")


def main() -> int:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()

    if written != LINE + "\n":
        print("read-back check failed", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
