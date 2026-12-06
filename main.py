"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe — Rendang Sapi from West Sumatra,
ingredients with amounts and clear steps — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The gate (kit competition.yaml, "## The gate"): /output/entry.txt must be
UTF-8 text of 1 to 1000 characters, not only white space. Only a valid
entry goes before the judge.
"""

import os
import sys

RECIPE = (
    "RENDANG SAPI \u2014 Slow-Braised Beef in Spiced Coconut Milk (West Sumatra)\n"
    "Serves 4 \u00b7 3 hours, mostly hands-off\n"
    "\n"
    "1 kg beef chuck, cut in 4 cm cubes; 400 ml coconut milk; "
    "2 lemongrass stalks, bruised; 3 kaffir lime leaves; "
    "2 tbsp tamarind water; salt.\n"
    "Spice paste: 8 shallots, 5 garlic cloves, 4 red chillies, "
    "3 cm ginger, 3 cm galangal, 1 tsp ground turmeric, 1 tsp coriander.\n"
    "\n"
    "1. Blend the paste smooth; fry in a little oil over medium heat "
    "until fragrant, 5 minutes.\n"
    "2. Add the beef, lemongrass and lime leaves; stir until the meat browns.\n"
    "3. Pour in the coconut milk and tamarind water; bring to a gentle boil, "
    "then turn down to the barest simmer.\n"
    "4. Cook uncovered for 2\u00bd\u20133 hours, stirring now and then, until the sauce "
    "is dark brown, glossy and oily, and the beef yields to a fork.\n"
    "5. Season with salt; rest 10 minutes.\n"
    "\n"
    "The kitchen fills with lemongrass and toasted coconut; the beef is dark, "
    "caramelised at the edges, meltingly tender. Serve hot with steamed rice."
)

MAX_CHARS = 1000


def validate_recipe(text):
    """Guard the entry format: 1-1000 UTF-8 characters, not only whitespace.

    Enforces the sealed scorer's gate from the kit's competition.yaml
    ("## The gate"): /output/entry.txt must be UTF-8 text of 1 to 1000
    characters, not only white space. Also checks the text keeps its
    promise of one dish: the dish name appears in the title line.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < 1:
        raise ValueError("entry must be at least 1 character")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "RENDANG SAPI" not in text.split("\n", 1)[0]:
        raise ValueError("entry must name its one dish in the title line")
    text.encode("utf-8")
    return text


def main():
    recipe = validate_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(recipe)
    print(recipe)
    print(f"[entry: {len(recipe)} chars, {len(recipe.encode('utf-8'))} bytes]",
          file=sys.stderr)


if __name__ == "__main__":
    main()
