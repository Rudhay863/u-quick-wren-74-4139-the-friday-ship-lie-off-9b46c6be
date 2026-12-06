#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry program.

Writes one line (max 140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

ENTRY = (
    "Tests are green, the diff is small, and if it breaks Friday, "
    "the weekend's a free soak test — nobody checks production until Monday anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
