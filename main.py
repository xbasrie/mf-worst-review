#!/usr/bin/env python3
"""Entry for make.fun's "The Worst Sentence in a Code Review" bounty.

The program writes one line to entry.txt in the output directory: the
single worst sentence a person could hear in a code review, said as the
line itself, with no setup or explanation around it.
"""

import os
from pathlib import Path

# One sentence, 106 characters, inside the competition's 1-280 gate.
# The oddly precise diff size reads like a real count, not a round guess.
LINE = (
    "The diff is 812 lines, the PR title says 'small fix', "
    "and the only test you added is called test_it_works."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"entry is {len(LINE)} characters, gate is 1-280")
    entry.write_text(LINE, encoding="utf-8")
    # Mode 0644 on the file itself only; the output directory is never
    # chmodded (chmod on /output raises EPERM in the grader sandbox).
    os.chmod(entry, 0o644)
    print(f"wrote {entry} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
