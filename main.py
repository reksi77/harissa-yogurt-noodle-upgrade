# SPDX-License-Identifier: MIT
"""Write the one-sentence instant-noodle upgrade to /output/entry.txt."""

import os

SENTENCE = (
    "Swirl a spoonful of harissa folded into thick yogurt over the steaming "
    "noodles, so the first springy slurp is cool, creamy and tangy before "
    "smoky, rose-warm chili blooms."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
