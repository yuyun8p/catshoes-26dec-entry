"""Late, because the cat has claimed both shoes."""

import os

ENTRY = (
    "Running late — my cat is asleep on both warm shoes, purring like a "
    "tiny landlord, and that unblinking stare says the rent is my "
    "punctuality."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
