# One Pack, One Seriously Upgraded Bowl

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rsronihasan5/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rsronihasan5/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

One seriously upgraded recipe for a single pack of instant noodles — an
entry for the
[make.fun "One Pack, One Seriously Upgraded Bowl" bounty](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4).
The fresh idea: a handful of the pack's own dry noodles, crisped in oil
as a crunchy topping, scattered on at the table — over a miso-peanut
broth with chilli crisp, rice vinegar and sesame oil, thin-sliced
chicken, pak choi and a 6.5-minute jammy egg.

## The recipe

> MISO-PEANUT CRUNCH BOWL — 1 pack instant noodles, sachet kept.
> Boost: 1 tbsp peanut butter, 1 tsp miso, 1 tsp chilli crisp, 1 tsp rice vinegar, 1/2 tsp sesame oil.
> Protein: 100g chicken thigh, sliced thin.
> Veg: 1 pak choi; 2 spring onions.
> Egg: 1 large egg. Toppings: 1 tbsp crushed peanuts, 1 tsp toasted sesame seeds.
> 1. Boil 500ml water; cook egg 6.5 min, cool, peel, halve.
> 2. Heat 1 tbsp oil on medium-high; crisp a handful of dry noodles 30 sec until golden, drain.
> 3. Same pan, fry chicken 3 min; add pak choi, 1 min.
> 4. Cook noodles 3 min (pack time). Off heat, stir in sachet and boost until silky.
> 5. Bowl up everything, egg halves on top, crisp noodle shards last.
> Variations: chicken → 100g firm tofu, cubed, fried 4 min; peanut butter → 1 tbsp tahini + a squeeze of lime.
> Tips: noodles 30 sec under pack time — they finish in the broth; boost in off the heat so it stays silky; crisp shards last, so they stay crunchy.

## How it works

`main.py` (Python 3, stdlib only) writes exactly that recipe to
`/output/entry.txt`, validates the competition gate inside the program
(UTF-8 text, 1–1000 characters, not only whitespace), and reads the file
back to confirm it matches byte for byte. No trailing newline, no
network, no secrets, no input files. The recipe was chosen from 8
generated candidates, scored against the judge's five criteria in order;
backups were the Black-Vinegar Beef Bowl and the Charred Corn
Miso-Butter Bowl.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
