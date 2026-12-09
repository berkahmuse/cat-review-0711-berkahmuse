#!/usr/bin/env python3
"""A household audit, delivered from the cardboard box."""

import os
from pathlib import Path


# The accounts, as the resident auditor sees them: money spent,
# partner chosen, and who actually produces dinner.
LEDGER = (
    "You bought a $300 cat tree and picked a girlfriend allergic to me",
    "I sleep in the box, but she sneezes, then feeds me",
    "so she's hired and you're on probation",
)


def review() -> str:
    # Semicolon for the spending, comma for the sneeze, verdict last.
    return f"{LEDGER[0]}; {LEDGER[1]}, {LEDGER[2]}."


def main() -> None:
    line = review()
    assert "\n" not in line
    assert 1 <= len(line) <= 199, len(line)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
