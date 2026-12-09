"""A Dog's One-Line Yelp Review.

Writes a single one-line Yelp review, written by a dog about the vet,
to /output/entry.txt. Stdlib only, no network, fully deterministic:
the review is a fixed string.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vet smelled like fear and other dogs' bad news, "
    "then a stranger touched my butt with a cold finger. "
    "I pooped on his shoe on the way out. Five stars for the shoe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
