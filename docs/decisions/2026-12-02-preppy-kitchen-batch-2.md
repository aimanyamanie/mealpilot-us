# Preppy Kitchen, batch 2 (2026-12-02)

This batch adds 50 recipes: the last 8 of Preppy Kitchen's 58 most-viewed
savory dishes, plus its 42 most-viewed desserts (selection in
`2026-12-02-preppy-kitchen-batch-1.md`). Preppy Kitchen is now complete at its
cap of 100.

Database after loading: 588 recipes from 4 chefs and 601 ingredients. All 588
are `needs_review` and none has null macros.

## What was added

- 19 ingredients. Proxies are named in each row's `pick_note`:
  - brioche → egg bread
  - candy melts → white chocolate
  - sprinkles → hard candy
  - box cake mix → USDA pudding-type white cake mix
- 2 rows in `extra_portions.csv`:
  - Oreo-style cookie: 12 g (USDA 172718, 3 cookies = 36 g)
  - sprinkles tablespoon: 12 g, our estimate
- New helper rule 27 for desserts:
  - A frosting or filling counts in full when he makes it in the video, unless
    he says some is left over.
  - Decoration with no amount is excluded.

## Conversions to edible weight

| Item | Removed | Source |
|---|---|---|
| Shell-on shrimp | 15% | our estimate |
| Whole roasted sweet potatoes | 20% (skin and ends) | our estimate |

## Lead changes

- **Mini pumpkin cakes.** Changed to 18 servings, one mini bundt each, instead
  of 9. He says each stacked pumpkin serves two. This takes the cakes from
  1,508 to 754 kcal per serving.
- Cinnamon qualifiers were dropped, so the plain teaspoon and tablespoon
  portions apply.

## Judgment calls for Aiman

1. **Frostings counted in full.** Several layer cakes count the whole
   frosting batch: carrot cake (900 kcal per slice), devil's food (915), lemon
   blueberry (932). This follows rule 27, but on the carrot cake only about a
   dozen piped carrots use the carrot buttercream, so it is likely
   overstated.
2. **Fillings made off camera.** The macarons and the vanilla cake count a
   filling or frosting he made off camera, using his website's recipe.
3. **Alcohol.** Tiramisu counts its rum, which he adds and the card lists as
   a normal ingredient. The Black Forest kirsch is excluded as optional
   alcohol, although he adds it.
4. **Topping shares.** Churros count their cinnamon sugar at 25%, like a dry
   dredge. Glazed donuts count their glaze at 50% (rule 10).
5. **Lemon curd and lemon tart.** The zest is excluded, because he strains it
   out.
