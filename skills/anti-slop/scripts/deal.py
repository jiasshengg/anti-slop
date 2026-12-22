#!/usr/bin/env python3
"""Deal random starting constraints for visual directions (see references/visual-direction.md).

Models asked to "be different" tend to be different in the same way every time.
Random constraints break that habit. Usage: python3 deal.py [number of hands]
"""
import random
import sys

DECK = {
    "ground": ["white", "tinted light", "mid-tone", "saturated color", "dark"],
    "lead hue": ["red", "orange", "yellow", "olive", "green", "teal", "blue", "violet",
                 "pink", "brown", "no hue: black, white, gray"],
    "headline type": ["grotesque sans", "humanist sans", "geometric sans", "condensed sans",
                      "rounded sans", "slab serif", "old-style serif", "high-contrast serif",
                      "monospace", "same face as body, set by size alone"],
    "composition": ["one dominant image or object", "dense index or list", "strict columns",
                    "large type carries it", "off-center with one heavy side",
                    "horizontal bands of unequal height", "annotated diagram"],
    "strong color covers": ["marks and links only", "one large block", "most of the first screen",
                       "spread across data or categories"],
}

hands = int(sys.argv[1]) if len(sys.argv) > 1 else 2
draws = {k: random.sample(v, min(hands, len(v))) for k, v in DECK.items()}
for i in range(hands):
    print(f"Hand {i + 1}")
    for k, v in draws.items():
        print(f"  {k}: {v[i % len(v)]}")
