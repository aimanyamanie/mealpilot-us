# Food Wishes (Chef John), batch 2 (2026-12-02)

This batch adds 50 recipes from Food Wishes recipe videos ranked 51–103 by
views, less 3 with no usable blog recipe (see
`2026-12-02-food-wishes-source.md`). Each video gives one recipe. Food Wishes
is now complete at its cap of 100 recipes.

Database after loading: 488 recipes from 3 chefs and 572 ingredients. All 488
are `needs_review` and none has null macros.

## What was added

- 18 ingredients. Proxies are named in each row's `pick_note`:
  - fresh cranberry beans → cooked cranberry beans (similar water content)
  - epazote and the Italian herb blend → dried oregano
  - pancetta → bacon
  - Reblochon → brie
  - orange blossom water → tap water
  - A calcium-magnesium supplement powder sits on a placeholder record and
    appears only on an excluded line.
- 3 rows in `extra_portions.csv`:
  - ladyfinger: 11 g (USDA 174959)
  - garam masala teaspoon: 2 g, our estimate
  - demi-glace cup: 240 g, our estimate

## Conversions to edible weight

| Item | Removed | Source |
|---|---|---|
| Whole chicken | 32% | NDB 05006 |
| Bone-in thighs | 19% | NDB 05092 |
| Short ribs | 33% | our estimate |
| Mussels in the shell | 70% (30% counted as meat) | our estimate |

## Lead fixes

- Walnut halves use USDA's "shelled (50 halves)" cup: 100 g.
- Herb blends use the `leaves` teaspoon. Ground cloves use the plain
  teaspoon.

## Judgment calls for Aiman

1. **Bread-and-butter pickles.** 50% of the sweet brine is counted as taken
   up. Brian's quick-pickled onions used 25%, and Josh's watermelon rind left
   its brine out entirely, so there is no consistent rule yet.
2. **Quick-cured salmon.** The cure brine is poured off and excluded (rule
   3), so sodium shows only 67 mg per serving.
3. **Clotted cream.** The thin liquid poured off is not subtracted, so a
   2 Tbsp serving reads 202 kcal. That is high for clotted cream.
4. **Served-with items:**
   - Chicken Parmesan counts an estimated cup of marinara and tikka masala
     counts the post's 4 cups of rice.
   - The noodles, rice and polenta served with sloppy joes, Thai basil
     chicken and peposo are left out (no amounts).
5. **Shooter's sandwich.** It uses the 20 oz of steak he cooks on camera
   (the transcript wins). The post calls for 32–36 oz.
6. **Baked stuffed brie.** The 1 lb wheel is our estimate. The post gives
   only "6 to 8 inches", and this one line drives the recipe's nutrition.
