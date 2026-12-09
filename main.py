"""Write the lazy one-liner entry to /output/entry.txt."""

import os

LINE = (
    "I outsourced my laundry to The Chair, my plans to tomorrow, "
    "and my mornings to snooze — delegation is my cardio."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 500:
        raise ValueError(f"entry line too long: {len(line)} characters (max 500)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
