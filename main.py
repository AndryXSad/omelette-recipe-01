"""Golden Brown-Butter Omelette - a make.fun program/v1 entry.

The program writes one complete omelette recipe to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the grader).
The recipe is a fixed, original text: exact amounts for the eggs, the
fillings and the extras, step-by-step cooking with times and heat, two
variation ideas and three tips, so it passes the gate (UTF-8, 1-1000
characters) and reads as a delicious, beginner-clear omelette recipe.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

RECIPE = """Golden Brown-Butter Omelette

Whisk 3 large eggs with 1 tbsp crème fraîche, 1/4 tsp fine salt and a pinch of black pepper until just blended (30 seconds). Melt 1 tbsp unsalted butter in a 20 cm non-stick pan over medium heat until it foams and smells nutty, about 1 minute. Pour in the eggs, wait 20 seconds, then drag a spatula slowly through them, pulling the set edges to the centre, for 1 minute. While it is still glossy, scatter over 3 tbsp grated mature Cheddar and 1 tbsp snipped chives. Fold in thirds, slide out and rest 30 seconds. Golden outside, soft and creamy inside; 3 minutes total.

Variations: Spanish — crisp 2 tbsp diced chorizo first, swap in Manchego and a pinch of smoked paprika. Green garden — wilt a handful of baby spinach in the butter, use feta and lemon zest.

Tips: keep the heat medium — fierce heat makes rubber. Stop while the eggs still shine; leftover heat finishes them. Rest 30 seconds so it sets without drying out."""

# Every element the brief requires must survive any edit of the text:
# exact amounts for eggs / fillings / extras, times and heat, two
# variations and three tips.
MUST_CONTAIN = (
    "3 large eggs",          # eggs, exact amount
    "1 tbsp crème fraîche",  # extra, exact amount
    "1 tbsp unsalted butter",  # fat, exact amount
    "3 tbsp grated mature Cheddar",  # filling, exact amount
    "1 tbsp snipped chives",  # filling, exact amount
    "medium heat",           # heat level
    "30 seconds",            # time
    "1 minute",              # time
    "3 minutes total",       # total time
    "Variations:",           # variation section
    "Spanish",               # variation 1
    "Green garden",          # variation 2
    "Tips:",                 # tips section
)


def build_recipe() -> str:
    """Return the recipe, failing loudly if a required element is gone."""
    for phrase in MUST_CONTAIN:
        if phrase not in RECIPE:
            raise ValueError(f"recipe is missing required element: {phrase!r}")
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} chars, gate needs 1-1000")
    if not RECIPE.strip():
        raise ValueError("recipe is only whitespace")
    return RECIPE


def main() -> None:
    text = build_recipe()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
