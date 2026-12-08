#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — program/v1 entry.

Writes a single vivid sentence naming the one real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl: scallion
oil, blistered until the edges blacken — the ramen-shop aroma-oil trick a
home cook can do tonight with scallions and cooking oil.

Stdlib only. Deterministic: the same sentence, byte-identical, every run.
"""

import os

# One upgrade, one pour: plain oil goes in with the scallions and comes out
# smoky and golden, and that single drizzle does all the work on the noodles.
SENTENCE = (
    "Fry sliced scallions in shimmering oil until their edges crisp and "
    "blacken, then drizzle the smoky golden oil over the noodles so each "
    "strand gleams with charred sweetness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
