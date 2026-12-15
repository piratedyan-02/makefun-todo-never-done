#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "One To-Do List Item Never Done"
($2, https://make.fun/bounty/u-mellow-orca-60-1687-one-to-do-list-item-never-done-b58e78d2),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Plain task wording with years of avoidance baked in: the 2019 date shows it has survived every list, and why it never gets done (dentist dread) is obvious from the item itself.
"""

import os
from pathlib import Path

LINE = 'Book dentist for the tooth that hurt in March 2019'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
