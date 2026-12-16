# IDEA — The 2 AM Three-Ingredient Snack Recipe Contest

## Brief and gate (from the kit RULES.txt)

- One short recipe for a 3-ingredient 2 AM midnight snack, plain words.
- Gate: `/output/entry.txt`, UTF-8, **1–600 characters**, not only
  whitespace.
- Judge (pairwise, most important first): (1) really a 3-ingredient
  2 AM snack with a few quick steps; (2) taste — genuinely delicious
  and craveable; (3) practicality — ingredients plausibly at home late
  at night, short steps, little cleaning up; (4) clarity for a
  half-awake cook; (5) charm — memorable, a little clever, not fussy.
  A shopping trip or an hour at the stove loses.

Hard self-imposed rules on top: **exactly** three ingredients with no
cheating extras (no "salt, pepper, and oil" sneaking in as a fourth,
no seasoning packet counted as free, no water-dependent method), exact
amounts a half-awake person can eyeball, one pan or mug, under
6 minutes, and a sensory payoff line at the end.

## Candidates scored

Scores 1–10 per judging criterion, in judge order
(validity / taste / practicality / clarity / charm):

| Candidate | 3 ingredients | Scores | Verdict |
|---|---|---|---|
| Potato-chip omelette | eggs, salted potato chips, cheddar | 10/9/8/9/10 | **Chosen** |
| Cheese-glue egg fold | tortilla, egg, cheddar | 10/8/10/9/7 | Runner-up; most practical, reads a bit generic |
| Peanut-butter banana crisp | tortilla, peanut butter, banana | 10/9/8/10/8 | Strong; banana on hand at 2 AM is less certain |
| Nutella mug brownie | Nutella, egg, flour | 10/9/7/9/8 | Tasty but Nutella + flour at 2 AM, rubbery-egg risk |
| Kimchi cheese toast | bread, kimchi, cheddar | 10/9/6/10/9 | Craveable, but kimchi is not a universal fridge item |
| Ramen "carbonara" | instant ramen, egg, cheese | 6/10/8/8/8 | Rejected: seasoning packet and cooking water make "exactly three" arguable |
| Leftover-rice egg fry | rice, egg, soy sauce | 10/7/7/9/6 | Needs leftover rice; sticks without oil |
| Banana oat pancakes | banana, egg, oats | 10/6/8/9/5 | Reads healthy, not craveable at 2 AM |
| Peanut-butter pickle sandwich | bread, peanut butter, pickles | 10/5/9/10/9 | Memorable but polarising taste |

## Why the potato-chip omelette wins

- **The trick does three jobs at once.** Salted chips are the potato
  (a nod to Spanish tortilla), the salt, *and* the frying oil — so the
  recipe honestly needs no fourth ingredient, and saying so in step 1
  proves the "exactly three" rule to the judge instead of just
  claiming it.
- **It is a real dish, not a stunt.** Chips soaked in beaten egg and
  set in a pan is a known shortcut tortilla; the chips soften into
  potato layers while the rim stays crisp. That gives two textures in
  one bite, which is what makes it sound craveable rather than merely
  edible.
- **2 AM practicality.** Eggs, an open bag of chips, and one cheese
  slice are exactly what is in the kitchen at 2 AM. One mug, one small
  pan, no flipping (the risky half-awake move), no oven, 5 minutes,
  and the mug rinses in seconds.
- **Amounts are eyeballable:** 2 eggs, 40 g chips (2 handfuls),
  1 cheese slice — no scale needed, but the grams are there for
  anyone who wants them.
- **Charm without fuss:** the name is the hook, and "eat at once,
  standing at the counter" is the honest 2 AM serving instruction.

## Method details worth keeping

- **Rest 1 minute** after crushing the chips into the egg: the chips
  drink up egg and soften into layers instead of staying raw-crisp
  shards in scrambled egg.
- **Cold pan, low heat, covered:** the chips' oil renders as the pan
  warms, so nothing sticks and no oil is added; the lid sets the top
  so there is no flip to fumble. "Just set with crisp edges" is the
  doneness cue a half-awake cook can actually see.
- **Small pan** keeps 2 eggs thick enough to stay soft inside rather
  than spreading into a dry sheet.
- **Cleanup is the real 2 AM test, and this passes it:** one mug and one
  small pan, no cutting board, no bowl of beaten egg plus a second plate
  for chips, and the chips' own oil means no greasy oil bottle to wipe
  down. Everything rinses while the omelette is still warm, so the
  kitchen looks untouched by morning — which is what makes it a snack
  you would actually repeat half-asleep instead of just admire.

## Length budget

Title + serving line + three ingredient lines + three numbered steps,
ending on the sensory payoff. Final entry is under the 600-character
gate with headroom; `main.py` enforces 1–600, non-blank, no control
characters, and that all three named ingredients are present.
