import os
import sys

TEXT = """BROWN-BUTTER CHILLI-CRISP FRIED RICE
Base: 400g cold day-old rice, separated.
SAUCE: 2Tbsp soy, 1tsp dark soy, 1tsp oyster sauce, 1/2tsp sugar, 1/2tsp white pepper, 1tsp sesame oil.
PROTEIN: 150g diced chicken thigh, 1tsp soy, 1/2tsp cornflour.
VEG: 80g peas, 1 carrot diced, 2 spring onions sliced.
EGG: 2 eggs + pinch salt, beaten.
AROMATICS: 3 garlic minced, 1tsp ginger grated, 2Tbsp chilli crisp, 20g butter.
METHOD:
1. Med-high, 1Tbsp oil: fry chicken 4min golden; remove.
2. 1tsp oil: scramble egg 30sec; remove soft.
3. High: brown butter 1min nutty; garlic+ginger 20sec; carrot 1min.
4. Add rice, spread flat 30sec, toss 2min; add peas.
5. Sauce around edges, toss 1min; return chicken+egg, chilli crisp, spring onion, toss 30sec. Rest 1min.
VARIATIONS: 1) 150g prawns + lime zest, swap chicken. 2) Vegan: tofu+shiitake, vegan oyster sauce.
TIPS: 1) Cold day-old rice only - fresh steams soggy. 2) Dry wok, high heat, small batches. 3) Sauce on edges; toss, never mash."""


def main():
    text = TEXT
    if not (1 <= len(text) <= 1000):
        print(f"Invalid length: {len(text)} (must be 1-1000)", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("Invalid: only whitespace", file=sys.stderr)
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as e:
        print(f"Invalid UTF-8: {e}", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
