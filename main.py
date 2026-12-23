"""Entry for the make.fun contest: The Funniest One-Line Excuse Your Elevator
Gave for Stopping Between Floors.

The entry is one English line, written in the elevator's first person.
Running this script writes the entry to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "I stalled between 6 and 7 because Chad from Accounting mashed the "
    "close-door button four times, and I needed him to reflect on his "
    "choices in silence."
)


MAX_LENGTH = 160  # contest limit: one English line, at most 160 characters


def main() -> None:
    # Self-check against the contest rules before writing anything out:
    # a single line, within the character limit.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_LENGTH, (
        f"entry is {len(ENTRY)} characters, over the {MAX_LENGTH} limit"
    )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read the file back to confirm what landed on disk matches the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == ENTRY, "written entry does not match the confirmed text"

    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_LENGTH} characters)")


if __name__ == "__main__":
    main()
