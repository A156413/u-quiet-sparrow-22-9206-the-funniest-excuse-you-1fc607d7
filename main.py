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
    """Fail loudly before writing if the line would break the gate."""
    if not LINE.strip() or LINE != LINE.strip():
        raise ValueError("the excuse must not be empty or padded")
    if "\n" in LINE or "\r" in LINE or "\t" in LINE:
        raise ValueError("the excuse must be one clean line")
    if not LINE.endswith((".", "!", "?")):
        raise ValueError("the excuse should end with sentence punctuation")
    if len(LINE) > LIMIT:
        raise ValueError(f"{len(LINE)} chars exceeds the {LIMIT} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
