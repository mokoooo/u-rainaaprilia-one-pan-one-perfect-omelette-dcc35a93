"""Write one complete omelette recipe as plain text to entry.txt.

Standard library only, no network. Deterministic: identical bytes on
every run. Output path is $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt when the variable is unset.
"""

import os

RECIPE = """Golden Butter Omelette
3 large eggs, 15g butter, 30g grated Gruyere, 2 tbsp sliced mushrooms, 1 tbsp chopped chives, salt, pepper.
1. Whisk the eggs, salt and pepper for 20 seconds.
2. Melt the butter in a 20cm nonstick pan over medium-low heat; saute the mushrooms for 30 seconds.
3. Pour in the eggs; cook 30 seconds until the edges set.
4. For 1 minute, pull the set edges to the centre, tilting the pan so runny egg fills the gaps.
5. Scatter mushrooms, Gruyere and chives over one half; cook 30 seconds until melted.
6. Fold in half, slide onto a plate and rest 1 minute.
Variations: (1) Smoky Spanish: 30g Manchego instead of Gruyere, plus 2 tbsp chorizo crisped first. (2) Garden green: 30g wilted spinach and 1 tbsp crumbled feta instead of mushrooms.
Tips: (1) Medium-low heat keeps it golden, never brown. (2) Pulling the edges in builds soft, fluffy layers. (3) Take it off while the centre is still glossy; leftover heat finishes it, so it never turns rubbery."""


def main():
    if not RECIPE.strip() or not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(
            "recipe failed gate self-check: "
            f"{len(RECIPE)} characters (must be non-whitespace-only "
            "and 1-1000 characters); writing nothing"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
