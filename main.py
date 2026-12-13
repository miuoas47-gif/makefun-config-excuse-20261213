#!/usr/bin/env python3
"""Print a one-line excuse for a 400-line Hello World config file."""

import os
from pathlib import Path

LINE = (
    "It's only one line to print Hello World; the other 399 are feature "
    "flags, locale fallbacks, and a rollback plan in case 'Hello' breaks production."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
# One line of output; zero lines of config were harmed.
