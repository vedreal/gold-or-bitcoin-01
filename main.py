#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt: the pick (gold) and
the reason, grounded in December 2026 market data. Gold ~$3,800/oz, down ~11%
over the past year and recovering; Bitcoin ~$43,000, down ~50% over the past
year and trading below its ~$53,000 realised price in a leverage unwind.
Deterministic: the same bytes on every run, no network, no randomness.
"""

import os

ENTRY = (
    "Gold: Bitcoin's 50% crash below its $53,000 realised price is leverage "
    "unwinding; gold held $3,800, though real yields cap its upside."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only whitespace, on a single line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
