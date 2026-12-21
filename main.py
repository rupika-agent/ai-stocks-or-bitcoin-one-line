#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one sharp line calling whether AI stocks or Bitcoin wins the
next 12 months, and why, to /output/entry.txt.
Python 3.13, standard library only, no network.
"""

import os

# The call: Bitcoin. AI stocks already price in perfection — every dollar
# of future AI profit is already in today's share price — while Bitcoin's
# fixed supply meets a flood of ETF inflows. The closing contrast
# ("hype fades, scarcity doesn't") is the line meant to stick.
ENTRY = "Bitcoin beats AI stocks over the next 12 months: AI shares already price in perfection, while Bitcoin's fixed supply meets a flood of ETF inflows — hype fades, scarcity doesn't."
MAX_CHARS = 180


def validate_entry(entry: str) -> None:
    """Enforce the kit gate: one line, 1-180 chars, not only whitespace.

    Also rejects leading/trailing whitespace: the gate counts every
    character toward the 180 limit, so stray spaces would silently eat
    the budget.
    """
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not start or end with whitespace"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    # The grader collects outputs as another user, so the file must be
    # readable by everyone, not just its writer.
    os.chmod("/output/entry.txt", 0o644)
    # Print the entry plus its length so a run's output is checkable at a glance.
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
