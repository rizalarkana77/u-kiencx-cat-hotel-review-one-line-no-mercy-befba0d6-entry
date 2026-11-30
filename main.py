#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — writes the cat's one-line hotel
review of its human to entry.txt."""

REVIEW = (
    "5 stars: salmon served on demand, housekeeping silently cleans my "
    "bathroom daily, the bed is warm and occasionally breathes, and the "
    "door staff has stopped asking questions."
)


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
