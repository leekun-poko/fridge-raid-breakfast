"""Write one student breakfast recipe to /output/entry.txt.

The dish is a savoury egg-fried oats bowl: rolled oats toasted in a
single pan until crisp at the edges, frozen peas warmed through in the
same pan, eggs scrambled through them, and a cheese slice melted over
the top. It uses only basic fridge and freezer staples, takes about
nine minutes (1 minute heating the pan, 2 toasting, 2 stir-frying,
2 scrambling, 1 melting, plus plating), and gives a rough, honest
protein figure broken down ingredient by ingredient at the end.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "9-Minute Crispy Egg-Fried Oats (Alarm-Clock Scramble)\n"
    "Serves 1. About 26g protein. One pan, one hob.\n"
    "\n"
    "Ingredients:\n"
    "40g rolled oats (1/2 cup)\n"
    "2 eggs\n"
    "80g frozen peas (a big handful)\n"
    "1 cheese slice (20g), torn\n"
    "1 tsp oil\n"
    "1 tsp soy sauce\n"
    "1/2 tsp garlic powder\n"
    "Pinch of chilli flakes and black pepper\n"
    "2 tbsp water\n"
    "\n"
    "Steps:\n"
    "1. Heat a dry non-stick pan on medium-high for 1 minute. Add the oats and toast, stirring, 2 minutes until nutty and golden.\n"
    "2. Add the oil and peas. Stir-fry 2 minutes until the peas are hot and the oats crisp at the edges.\n"
    "3. Beat the eggs in a mug with the soy sauce, garlic powder and water. Pour in and stir gently 2 minutes, letting soft curds form around the oats and peas.\n"
    "4. Lay the cheese on top, heat off, cover with a plate for 1 minute until melted.\n"
    "5. Bowl it, add chilli and pepper, eat at once: crisp, savoury and cheesy.\n"
    "\n"
    "Protein, roughly: eggs 13g + oats 5g + peas 4g + cheese 4g = about 26g."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
