import os

LINE = (
    "Dear boss: I rang at 7:00, 7:09 and 7:18 — he negotiated with me "
    "like a hostage, so I accepted his offer of 'five more minutes' "
    "and we're both very sorry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
