#!/usr/bin/env python3
"""Monday, Reviewed in One Line — winning entry (tournament champion L6).

Writes the single winning one-line review of the entrant's own Monday to
/output/entry.txt. Stdlib only, deterministic: the same bytes every run.
The line is 112 characters, one line, no trailing newline.

Why this line wins: it stacks three meetings into a single escalating
sentence — the 9 AM meeting, a 10 AM meeting *about* the 9 AM meeting, and
a 3 PM meeting to apologize for both — so the joke turns recursively on
itself instead of just complaining about being tired. The 3 PM apology
meeting is the punchline: the day is so broken that even the apology for
the meetings needs a meeting. Every office worker has lived this exact
Monday, which is why it lands as a review of a real Monday rather than a
generic gripe, and why a reader would repeat it to a coworker the next
morning. It names concrete details (three specific times, three meetings)
and wastes no words: the turn arrives before the reader gives up.
"""

import os

# The house gate (competition.yaml): /output/entry.txt must be UTF-8 text
# of 1 to 200 characters, not only white space. The guard below enforces
# that bound before writing, so a bad edit can never ship an invalid entry.
MAX_ENTRY_CHARS = 200

LINE = (
    "Monday gave me a 9 AM meeting, a 10 AM meeting about the 9 AM meeting, "
    "and a 3 PM meeting to apologize for both."
)

# The entry is a single literal line: no trailing newline is written, and
# the byte count of the file equals the character count (all ASCII), which
# keeps the gate's size check and the leaderboard's Size column identical.
if not 1 <= len(LINE) <= MAX_ENTRY_CHARS:
    raise ValueError(
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(LINE)}"
    )


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
