"""The instant noodles review their eater: one line, four stars, no mercy."""

import os

REVIEW = (
    "★★★★☆ — I'm the only plan they've actually followed through on "
    "all year, and I take three minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
