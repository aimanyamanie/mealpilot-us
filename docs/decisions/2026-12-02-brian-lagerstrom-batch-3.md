# Brian Lagerstrom, batch 3 (2026-12-02)

120 recipes from Brian Lagerstrom's channel (classified list rec[75:135], several
videos giving more than one recipe). This is the last Brian batch: from now on, no
more than 6 creators and no more than 100 recipes per creator (Aiman, 2026-12-01).
Brian's 258 recipes and Josh's 130 are kept; the cap applies to new creators.

Database after loading: 388 recipes (Brian 258, Josh 130), 521 ingredients, all
`needs_review`, and no recipe with null macros.

## What was added

- 61 ingredients (`ingredients.csv`). Proxies (written up in each row's `notes`):
  - dried anchovy → raw anchovy
  - bonito flakes → skipjack
  - kombu → kelp
  - curing salt → table salt
  - chili sauce → ketchup
  - everything-bagel seasoning → sesame seeds (sodium understated)
  - sourdough starter → bread flour (energy overstated)
  - Taleggio → brie
  - togarashi → cayenne
  - pork neck bones → spareribs

  Most proxies appear only on lines that are not counted.
- 8 rows in `extra_portions.csv`:
  - orange large: 184 g, borrowed from USDA 169097
  - grapefruit whole: 246 g
  - fennel bulb: 234 g
  - shredded cup of whole-milk low-moisture mozzarella: 113 g, borrowed from part-skim 171244
  - potato large: 369 g
  - cherry tomato: 17 g
  - shallot medium: 35 g, our estimate
  - Calabrian chili tbsp: 15 g, our estimate

## Bone and shell conversions

The lead converted these lines to edible grams, recorded in each line's
`amount_note`.

| Ingredient | Removed | Source |
|---|---|---|
| Pork shoulder (Boston butt) | 24% bone | USDA refuse for Boston blade roast, as reported by CalorieKing |
| Shell-on shrimp | 15% shell | our estimate |
| Lobster tail | 30% shell | our estimate |

Wings, leg quarters, thighs, drumsticks and short ribs used the existing yields.

## Lead changes to helper drafts

- Servings:
  - Baguettes are now a quarter loaf each: good and better 8, best 16.
  - The easy pepperoni pizza is now half a pizza each (8).
  - The brisket enchiladas rojas are now 2 enchiladas each (6).
- Twelve lines had no gram weight. Fixes:
  - Added the portions above.
  - nutmeg: dropped the "ground" qualifier.
  - jalapeño: unit changed to `pepper`.
  - eggs: unit changed to `large`.
  - American cheese: set to 3/4 oz slices.
  - coq au vin thyme sprigs: excluded, since the stems are discarded.

## Judgment calls for Aiman

1. **Steak au poivre salt.** The video says "1 to 1 1/2 tblspoon of salt per steak" for an 8 oz filet. The written recipe gives no amount, so the transcript amount stands (2 1/2 Tbsp for 2 steaks). That is very heavy and may be a teaspoon slip in the video.
2. **Melted pork shoulder salt.** The transcript says 200 g; the card says 100 g. The transcript wins by the rule, which gives 6,592 mg sodium per serving. Most of that rub ends up in the drippings, so the real figure is lower.
3. **Italian wedding-minestrone.** The recipe counts both 75 g of Better Than Bouillon and 2.1 kg of store-bought stock; the card says "stock (or water)". That gives 5,412 mg sodium per serving. With water, it would be roughly half.
4. **Pastrami on rye.** 7,463 mg sodium per serving comes from 5 lb of store corned beef for 4 sandwiches. The amounts are as stated.
5. **Shrimp cocktail.** The cocktail sauce is excluded as a side sauce (rule 1).
