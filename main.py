#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review written by a dog about the vacuum
cleaner to /output/entry.txt. One line, 1-200 characters, stars included.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The vacuum came back today. "
    "It screamed for twenty minutes, ate my favorite sock, "
    "and never once apologized \u2014 but it left the good crumbs "
    "under the couch, so honestly, five stars."
)


def main() -> None:
    # The gate requires 1-200 characters; fail loudly instead of
    # submitting an invalid entry if the text is ever edited.
    assert 1 <= len(REVIEW) <= 200, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW, "review must stay one line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
