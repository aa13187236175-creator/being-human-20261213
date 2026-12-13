#!/usr/bin/env python3
"""Entry: a one-sentence product review of being human, stars included."""

import os

LINE = (
    "Great graphics, terrible battery life, sleep sold separately, "
    "and the tutorial never explains taxes \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
