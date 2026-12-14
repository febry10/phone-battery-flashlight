#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes a single deadpan line to /output/entry.txt: a phone battery down to
its last 3%, delivering its verdict on the owner who spent it hunting for
the charger that was in the other hand all along.

Deterministic, no network, no secrets.
"""

import os

LINE = (
    "You used me as a flashlight to find my charger, which was in your "
    "other hand, and now I am at 3%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
