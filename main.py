"""One Line: The Funniest Excuse for Being Late.

A goose, a parking spot, a staring contest lost fair and square.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: 'legally I had to respect the outcome' is the deadpan kicker.
"""

import os

TEXT = "Sorry I'm late — a goose took my parking spot, won the staring contest, and legally I had to respect the outcome."


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
