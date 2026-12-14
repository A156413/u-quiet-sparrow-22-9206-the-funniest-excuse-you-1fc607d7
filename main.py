"""The Funniest Excuse You Overslept With entry.

The gate allows 1 to 120 characters in /output/entry.txt, so the
oversleeping excuse below is kept short and on a single line.
"""

import os

LIMIT = 120

LINE = (
    "My five alarms held a vote at 6 a.m. and unanimously decided "
    "I looked too peaceful to disturb."
)


def main() -> None:
    if not LINE.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the excuse must be one line")
    if len(LINE) > LIMIT:
        raise ValueError(f"{len(LINE)} chars exceeds the {LIMIT} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
