"""Write the line-you-say-to-your-alarm entry to /output/entry.txt."""

import os

ENTRY = (
    "Just snooze once — I'll fold yesterday's laundry, call Mom back, "
    "and never set you for 5 a.m. on a Sunday again."
)
LIMIT = 160


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
