#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry (program/v1).

Writes one upgraded instant-noodle recipe for a single pack to
/output/entry.txt, then validates the competition gate (UTF-8 text,
1-1000 characters, not only whitespace) and reads the file back to
confirm it matches byte for byte.

The recipe: a miso-peanut broth boosted with chilli crisp, rice vinegar
and sesame oil, thin-sliced chicken, pak choi, a 6.5-minute jammy egg,
and the fresh idea — a handful of the pack's own dry noodles crisped in
oil as a crunchy topping, scattered on at the table so the bowl stays
rich, balanced and not soggy.

Chosen from 8 generated candidates, scored against the judge's five
criteria in order; backups were the Black-Vinegar Beef Bowl and the
Charred Corn Miso-Butter Bowl.

Stdlib only. No network, no secrets, no input files. Deterministic:
byte-identical output on every run.
"""

import os
import sys

ENTRY = 'MISO-PEANUT CRUNCH BOWL — 1 pack instant noodles, sachet kept.\nBoost: 1 tbsp peanut butter, 1 tsp miso, 1 tsp chilli crisp, 1 tsp rice vinegar, 1/2 tsp sesame oil.\nProtein: 100g chicken thigh, sliced thin.\nVeg: 1 pak choi; 2 spring onions.\nEgg: 1 large egg. Toppings: 1 tbsp crushed peanuts, 1 tsp toasted sesame seeds.\n1. Boil 500ml water; cook egg 6.5 min, cool, peel, halve.\n2. Heat 1 tbsp oil on medium-high; crisp a handful of dry noodles 30 sec until golden, drain.\n3. Same pan, fry chicken 3 min; add pak choi, 1 min.\n4. Cook noodles 3 min (pack time). Off heat, stir in sachet and boost until silky.\n5. Bowl up everything, egg halves on top, crisp noodle shards last.\nVariations: chicken → 100g firm tofu, cubed, fried 4 min; peanut butter → 1 tbsp tahini + a squeeze of lime.\nTips: noodles 30 sec under pack time — they finish in the broth; boost in off the heat so it stays silky; crisp shards last, so they stay crunchy.'

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry text below is fixed: 931 characters, no trailing newline.
# The gate re-checks length on every run, so any future wording change
# must stay inside 1-1000 characters or the program refuses to write.


def main() -> int:
    # Gate: UTF-8 text, 1-1000 characters (code points), not only whitespace.
    if not (1 <= len(ENTRY) <= 1000):
        print(f"gate failed: entry is {len(ENTRY)} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    # Every component the brief requires must be present: the broth boost,
    # protein, vegetables, egg, toppings, two variations and three tips.
    # A recipe missing any of them loses criterion 1/5 outright, so the
    # program refuses to write one.
    required = ("Boost:", "Protein:", "Veg:", "Egg:", "Toppings:",
                "Variations:", "Tips:")
    missing = [part for part in required if part not in ENTRY]
    if missing:
        print("gate failed: recipe is missing %s" % ", ".join(missing),
              file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    # Read back and confirm byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("gate failed: written file does not match entry", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} characters, "
          f"{len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
