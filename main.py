import os

LINE = (
    "Please excuse him: I rang at seven, he slapped me nine times, "
    "and by the sixth I'd defected to the pillow. We're very happy together."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
