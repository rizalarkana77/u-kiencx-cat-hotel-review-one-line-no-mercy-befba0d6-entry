#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — writes the cat's one-line hotel
review of its human to entry.txt."""

import os

REVIEW = (
    "5 stars: salmon on demand, my bathroom cleaned daily in silence, "
    "the bed is warm and occasionally breathes, and the doorman has "
    "stopped asking questions."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
