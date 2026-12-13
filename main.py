#!/usr/bin/env python3
"""Product review: Being Human (base model).

Pros: the graphics. Cons: everything that needs charging.
The review must be one sentence, at most 25 words, and close
with a star rating -- so the complaints are stacked with commas
and the verdict lands as two stars out of five.
"""

import os

STARS = "\u2605\u2605\u2606\u2606\u2606"  # two of five, generously

REVIEW = (
    "Great graphics, terrible battery life, sleep sold separately, "
    "and the tutorial never explains taxes \u2014 " + STARS
)


def word_count(text: str) -> int:
    return len(text.replace("\u2014", " ").split())


def main() -> None:
    # Brief check: 25 words or fewer, stars at the close.
    assert word_count(REVIEW) <= 25 and REVIEW.endswith(STARS)
    assert len(REVIEW) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(REVIEW + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
