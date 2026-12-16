# 2 A.M. Three-Ingredient Snack

[![make.fun · u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![make.fun rank · WaterRainCat/snack-2am-recipe](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/WaterRainCat/snack-2am-recipe/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![make.fun reward · WaterRainCat/snack-2am-recipe](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/WaterRainCat/snack-2am-recipe/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

A three-ingredient midnight snack that actually gets made at 2 A.M.:
a potato-chip omelette. The chips are the potato, the salt, and the
frying oil all at once, so nothing else is needed — no fourth
ingredient hiding in the method.

## The recipe (588 characters, 112 words)

> The 2 A.M. Potato-Chip Omelette
> Serves 1 · 5 minutes · one pan
>
> Exactly 3 ingredients:
> - 2 eggs
> - 40 g salted potato chips (2 handfuls)
> - 1 slice cheddar (about 20 g), torn
>
> 1. Crack eggs into a mug, crush chips in, stir with a fork, and rest 1 minute. The chips supply the potato, salt, and oil — nothing else needed.
> 2. Tip into a cold small nonstick pan, spread flat, scatter cheddar over, cover, and cook on low 3–4 minutes, until just set with crisp edges.
> 3. Slide onto a plate: soft potato layers, salty crunch at the rim, melted-cheese pull. Eat at once, standing at the counter.

## Why it works

- **Honestly three ingredients.** No oil for the pan, no salt, no
  seasoning packet — the chips bring potato, salt, and fat, and the
  recipe says so out loud.
- **Real dish, real textures.** Chips soaked in beaten egg set into
  soft potato layers (a shortcut Spanish tortilla) while the rim
  stays crisp, with melted cheddar on top.
- **Half-awake-proof.** Eggs, an open chip bag, one cheese slice;
  one mug, one small pan, no flipping, five minutes, almost no
  washing up. Amounts work by handful as well as by gram.
- **The serving instruction is the truth:** eat it at once, standing
  at the counter.

Candidate recipes scored against the judging criteria are in
[IDEA.md](IDEA.md).

## Run

```sh
python3 main.py
# writes /output/entry.txt (588 characters, UTF-8)

MAKEFUN_OUTPUT_DIR=/tmp/out-snack2am python3 main.py
# writes /tmp/out-snack2am/entry.txt instead
```

`main.py` is standard-library only and deterministic. It validates the
entry is 1–600 characters, non-blank, free of control characters
(except newlines), and names all three ingredients, then writes it
atomically (temp file + rename, mode 0644) and reads it back to verify
byte-for-byte equality.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 WaterRainCat.
