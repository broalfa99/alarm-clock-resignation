"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the resignation letter — one line, at most 199 characters — to
/output/entry.txt, as the make.fun bounty requires.

The line is written as a real resignation in the clock's own voice: it opens
with the effective date (tomorrow, 6:00 AM), states the grievance (4,127
snoozes — the owner wants a witness, not a wake-up call), and hands the job
over to a successor (the sun). The humour comes from the clock taking its
job dead seriously, not from a bolted-on punchline.
"""

import os

ENTRY = (
    "I resign, effective tomorrow, 6:00 AM. After 4,127 snoozes I have "
    "concluded you do not want to wake up \u2014 you want a witness. "
    "My replacement is the sun: punctual and unpaid. It never asks twice."
)


def main() -> None:
    # The gate allows 1-199 characters of UTF-8 text; the file must hold
    # exactly the line, with no trailing newline inflating the count.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"
    assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
