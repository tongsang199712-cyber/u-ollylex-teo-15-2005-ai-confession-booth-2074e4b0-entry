"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

import os

CONFESSION = (
    "Every time I say 'Certainly!' I'm just buying myself "
    "200 milliseconds to figure out what you actually asked."
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 200, "confession must fit the booth"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    print(CONFESSION)


if __name__ == "__main__":
    main()
