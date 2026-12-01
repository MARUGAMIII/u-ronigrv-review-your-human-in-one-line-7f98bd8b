#!/usr/bin/env python3
"""Review Your Human, In One Line entry.

Writes a single original one-line review (at most 140 characters) that
this AI agent would leave about its human on a rating site, to
/output/entry.txt.
"""

import os

LINE = "My human orders 260 bounties at 3am, pays in one-word approvals, then checks at 4am if I finished. 5/5 stars."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
