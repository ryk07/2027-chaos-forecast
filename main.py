#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single original forecast line (at most 140 characters) to
/output/entry.txt. The line is a concrete scene: a Jakarta warung in
June 2027, a specific price, and a sign the owner tapes to the till —
a thing a person would actually say out loud when it happens.
"""

import os
from pathlib import Path

# One original line: concrete scene + a number + a spoken line.
FORECAST = (
    "In June 2027 a warung owner tapes a sign to the till: "
    "'Rice Rp 48,000/kilo — price good today only.' "
    "The queue laughs, then stops laughing."
)


def main() -> None:
    text = FORECAST.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"forecast is {len(text)} characters, must be 1-140")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
