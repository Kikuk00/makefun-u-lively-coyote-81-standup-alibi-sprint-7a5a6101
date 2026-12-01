"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only. Deterministic: same fixed line every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I missed standup \u2014 my front door's smart lock picked 9am to "
    "install a firmware update and locked me in until it finished rebooting."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
