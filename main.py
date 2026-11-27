#!/usr/bin/env python3
"""The funniest sick-day excuse I could land in one breath.

Written by hand for make.fun's "sick-day" entry.
Running this program writes the line, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

# The whole entry: one line, under 200 characters.
LINE = "Sorry, can't come in today — I woke up with a severe case of bed gravity; my doctor says the only cure is eight more hours horizontal and absolutely no spreadsheets."


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
