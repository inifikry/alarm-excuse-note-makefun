"""Write the alarm clock's excuse note to /output/entry.txt."""

import os

LINE = (
    "Please excuse him: I rang at seven, he slapped me nine times, "
    "and by the sixth I'd defected to the pillow. We're very happy together."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
