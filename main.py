#!/usr/bin/env python3
"""Midnight Cinnamon-Sugar Churro Toast.

Writes one toast recipe to /output/entry.txt: one slice of bread and
four ordinary pantry ingredients (butter, brown sugar, cinnamon, vanilla
extract), with exact quantities and steps. The twist is caramelising the
cinnamon-sugar coating sugar-side down in a dry pan, so plain toast comes
out like a churro. Deterministic, standard library only.
"""

import os

RECIPE = (
    "Midnight Cinnamon-Sugar Churro Toast\n"
    "\n"
    "Take 1 thick slice of white bread. Mix 1 tbsp brown sugar with "
    "1/2 tsp cinnamon in a small bowl. Spread 1 tbsp soft butter edge "
    "to edge, then brush on a few drops of vanilla extract. Press the "
    "buttered side into the cinnamon sugar until thickly coated. Toast "
    "sugar-side down in a dry pan over medium heat for 2 minutes until "
    "the sugar melts into a crackling caramel crust, then flip and toast "
    "1 more minute. Crunchy, buttery and warmly spiced \u2014 a churro in "
    "toast form, ready in 3 minutes."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
