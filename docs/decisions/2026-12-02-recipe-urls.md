# 2026-12-02 Recipe links: video_url and written_recipe_url

Aiman asked for a column on `recipes` that shows each recipe's URL, and chose
both links (video and written recipe).

## What changed

- `recipes.video_url`: the YouTube video. It is the same value as `sources.url`;
  the loader writes both from the transcript's `video_id`. Backfilled from
  `sources` for all 588 recipes.
- `recipes.written_recipe_url`: the creator's written recipe page for the dish,
  or null. Backfilled for 562 of 588.
- Both columns are now in `v_recipe_card` (`video_url` was there before, read
  from `sources`; `written_recipe_url` is new). This adds a column to the app
  contract; it does not rename or remove any.
- Recipe files have a new required key, `written_recipe_url` (string or null).
  `load_recipe.py` rejects a missing key, a non-http value, or null when any line
  has `amount_url`. Migration: `migrations/2026-12-02-recipe-urls.sql`.

## How the written page was chosen

In order:

1. **Lines (366 recipes).** Where lines took amounts from a page (`amount_url`),
   the page most lines use.
   - Chicken pot pie: the pie page, not the crust page.
   - Cinnamon rolls: a tie, settled by hand (see below).
2. **Notes (187 recipes).** Where no line needed a page (the transcript gave
   every amount), the one page the notes name as the written recipe.
3. **Hand-picked (9).** Notes that name several pages, settled by hand.
   - 30-minute crispy cookies → `crispy-chocolate-chip-cookie`
   - chocolate cupcakes → `1474-2`
   - chorizo egg tacos → `chorizo-egg-taco`
   - flourless chocolate cake → `flourless-chocolate-cake`
   - fluffy pancakes (Preppy Kitchen) → `pancake-recipe`
   - roast turkey → `roast-turkey`
   - salsa taquera → `salsa-taquera`
   - chicken pot pie → `chicken-pot-pie-recipe`
   - cinnamon rolls → `dulce-de-leche-cinnamon-rolls`. No page matches the
     video. This one uses nearly the same dough; the glaze came from
     `skillet-cinnamon-rolls`.
4. **Null (26).**
   - 16 recipes name no written recipe at all.
   - 10 notes say no page matches the video, and no amounts were taken from one:
     - chicken stock (Josh)
     - chopped cheese
     - cranberry sauce
     - green bean casserole
     - creamy-sesame chili garlic noodles
     - bacon cheddar quiche
     - blender hollandaise
     - blueberry muffins
     - carrot cake
     - big creamy cheesecake

Chef John's Cuban sandwich, French fries and inside-out grilled cheese keep
their blog post even though it gives no amounts: it is his written recipe for
that video.

All 562 pages are on the creator's own site:

| Site | Pages |
|---|---|
| brianlagerstrom.com | 252 |
| joshuaweissman.com | 114 |
| foodwishes.blogspot.com | 100 |
| preppykitchen.com | 96 |

No status or nutrition changed; recipes were not reloaded (an UPDATE backfill
keeps `extracted_at`).
