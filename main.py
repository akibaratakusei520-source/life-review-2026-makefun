import os

LINE = (
    "2026 was a two-star sequel: same landlord, same inbox, but the plot "
    "twist was me paying for a gym membership just to walk past it with "
    "confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
