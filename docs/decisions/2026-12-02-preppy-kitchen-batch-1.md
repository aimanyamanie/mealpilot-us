# Preppy Kitchen, batch 1 (2026-12-02)

Preppy Kitchen (John Kanell) is the fourth creator. This batch adds 50
recipes, one per video, which takes the catalogue past the 500-recipe goal.

## Video choice and written recipes

- We listed the channel's 240 most-viewed long-form videos (TranscriptAPI,
  sort=popular, 8 credits) with `list_channel_videos.py`. Most of them are
  cakes, cookies, frostings and decorating compilations.
- Agreed with Aiman (2026-12-02):
  - Preppy Kitchen's 100 recipes take the 58 most-viewed savory, bread and
    breakfast dishes first. Duplicate remakes are skipped.
  - The other 42 are the most-viewed desserts.
  - PK1 is the first 50 savory dishes. PK2 is the other 8 savory dishes plus
    the 42 desserts.
  - Lists are in `pipeline/data/pk/pk1_ids.txt` and `pk2_ids.txt`
    (gitignored).
- Written recipes come from the recipe cards on preppykitchen.com. Its
  robots.txt allows them, and they give grams. Helpers found and read each
  card with Claude's web tools.
- An attempt to collect the recipe links automatically from the device
  (reading YouTube pages and the site with a script) was refused as
  unauthorized scraping. It was not retried another way.

## Result

Database after loading: 538 recipes from 4 chefs and 582 ingredients. All 538
are `needs_review` and none has null macros.

## What was added

- 11 ingredients. Honey mustard uses a branded label record, because SR
  Legacy has only the salad dressing.
- 2 rows in `extra_portions.csv`:
  - honey mustard teaspoon: 5 g (label)
  - Kalamata olive cup: 135 g, our estimate

## Conversions to edible weight

| Item | Removed | Source |
|---|---|---|
| Whole chicken | 32% | as before |
| Wings | 38% | as before |
| Whole turkey | 30% | as before |
| Shell-on shrimp | 15% | our estimate |
| Whole butternut squash | 20% (peel and seeds) | our estimate |

## Judgment calls for Aiman

1. **Chicken Alfredo.** Half of the searing fat he drains off is counted. No
   rule covers drained pan fat yet.
2. **Empanadas.** Two-thirds of the filling is counted, because one batch of
   dough makes 12 and he says the filling is enough for 18.
3. **Blueberry muffins.** The streusel counts at 50%, because he tops only
   half the muffins.
4. **Air fryer wings.** The buffalo sauce counts in full, because he spoons
   the rest over the top.
5. **Tea sandwiches.** One recipe covers four sandwich types, as on the card.
   The bread is counted as whole slices although the crusts are trimmed off.
6. **Pizza dough.** It is one 12-inch pizza's dough as 1 serving (1,064 kcal),
   following the card.
