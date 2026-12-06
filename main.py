"""Write one original line to /output/entry.txt for the make.fun bounty."""

import os
from pathlib import Path

LINE = "Did you actually test this, or did you just stare at the diff, whisper \"looks fine to me\", and approve it before lunch?"


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line is empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
