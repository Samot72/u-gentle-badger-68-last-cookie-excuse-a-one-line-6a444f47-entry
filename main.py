import os

ENTRY = (
    "Sorry, I had to eat the last Christmas cookie; "
    "it witnessed the first eleven and was about to tell Grandma."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
