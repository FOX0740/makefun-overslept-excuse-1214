"""Write one funny excuse for oversleeping to /output/entry.txt."""

import os

ENTRY = (
    "I didn't oversleep; my blanket detained me for questioning, "
    "seized my alarm, and released me at 9:47 with zero remorse."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1-120 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise IOError("entry read-back mismatch")


if __name__ == "__main__":
    main()
