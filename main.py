#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a guest
reviews a hotel stay: food, bed, staff and service, joke inside the line.
Entry is 136 characters, inside the 1-159 gate.
"""

import os

ENTRY = (
    "Food arrived late, bed already occupied by staff, concierge opens "
    "doors with his face at 3am \u2014 still, five stars, would shed here again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
