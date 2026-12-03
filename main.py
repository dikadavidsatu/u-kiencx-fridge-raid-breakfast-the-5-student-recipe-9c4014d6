#!/usr/bin/env python3
"""The Golden Raid Pancake.

A 10-minute, high-protein student breakfast from a basic fridge:
oats, eggs and yogurt whisked into a batter, pan-fried in one pan
with spinach and cheddar. Writes the recipe to /output/entry.txt.
"""

import os

HEADER = (
    "The Golden Raid Pancake \u2014 a 10-minute, high-protein breakfast "
    "from whatever your fridge holds: crisp edges, gooey middle.\n"
    "\n"
    "Time: 10 minutes | Serves: 1 | Protein: ~33g per serving | "
    "Cost: $2.40 total\n"
)

INGREDIENTS = (
    "\n"
    "Ingredients:\n"
    "- 2 eggs -- $0.60\n"
    "- 40g oats -- $0.15\n"
    "- 100g Greek yogurt -- $0.70\n"
    "- 30g cheddar, grated -- $0.50\n"
    "- 1 handful frozen spinach -- $0.25\n"
    "- 1 tsp butter -- $0.10\n"
    "- Salt, pepper, chilli flakes -- $0.10\n"
    "Total: $2.40\n"
)

STEPS = (
    "\n"
    "Steps:\n"
    "1. Whisk the eggs, yogurt and oats in a mug; rest 1 minute "
    "so the oats soften while the pan heats.\n"
    "2. Melt the butter in one pan on medium heat; tip in the "
    "spinach and cook 1 minute until wilted.\n"
    "3. Pour in the batter and swirl; cook 2 minutes until the "
    "edges set.\n"
    "4. Scatter the cheddar, fold the pancake in half and cook "
    "1 minute more until melted.\n"
    "5. Slide onto a plate, season well and eat hot \u2014 crisp "
    "edges, gooey middle. Frozen peas work too.\n"
)

FOOTER = (
    "\n"
    "One pan, no waste, full till lunch.\n"
)

ENTRY = HEADER + INGREDIENTS + STEPS + FOOTER


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
