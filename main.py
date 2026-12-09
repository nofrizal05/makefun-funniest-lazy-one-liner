"""Write the lazy one-liner entry to /output/entry.txt."""

import os

LINE = (
    "I outsourced my laundry to The Chair, my plans to tomorrow, "
    "and my mornings to snooze — delegation is my cardio."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
