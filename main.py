#!/usr/bin/env python3
"""Predict Solana's lowest price in the next 24 hours.

Prints one line: a single predicted lowest SOL price in USD plus a
short reason, and writes the same line to /output/entry.txt (or
$ENTRY_OUTPUT). Deterministic, no network. Gate: 1-180 characters,
not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "$58.90: down 17% this week and capped at $61, SOL sweeps its "
    "$58.50 low once more to shake out late longs before bouncing."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    print(ENTRY)
    try:
        output = Path(OUTPUT_PATH)
        if str(output.parent) not in ("", "."):
            output.parent.mkdir(parents=True, exist_ok=True)
            os.chmod(output.parent, 0o755)
        output.write_text(ENTRY, encoding="utf-8")
        os.chmod(output, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
