#!/usr/bin/env python3
"""Cold-Email Subject Line Formula entry."""
import os
from pathlib import Path

ENTRY = """Formula: [Name], [result] in [time] for [company] without [hated cost]?
Example: Maya, 31% fewer no-shows in 30 days for North Dental without extra front-desk calls?"""

CAP = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        target = Path(out_dir) / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
