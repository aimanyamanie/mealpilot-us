# Food Wishes (Chef John), batch 1 (2026-12-02)

This batch adds 50 recipes from the 50 most-viewed Food Wishes recipe videos
(FW1). How the videos were chosen and where the written recipes come from
(Chef John's blog posts, not Allrecipes) is in
`2026-12-02-food-wishes-source.md`.

Database after loading: 438 recipes from 3 chefs and 553 ingredients. All 438
are `needs_review` and none has null macros. Chef John's recipes have 88%
stated amounts.

## What was added

- 32 ingredients. Proxies are named in each row's `pick_note`:
  - fresh oregano and fresh marjoram → fresh basil
  - herbes de Provence → dried thyme
  - chipotle powder → cayenne
  - caper brine → canned capers
  - pickle brine → dill pickles
  - lavash → pita
  - linguiça → smoked pork link sausage
  - homemade all-butter pie dough → USDA's shortening pie crust
  - sparkling cider → apple juice
  - pizza dough → a branded label record
- 9 rows in `extra_portions.csv`:
  - medium russet: 213 g
  - marinara cup: 264 g
  - shredded cup of cheddar and gouda: 113 g, borrowed from mozzarella 171244
  - shredded tablespoon of cheddar
  - diced ham cup: 140 g, our estimate
  - Greek yogurt cup and tablespoon: borrowed from plain whole-milk yogurt 171284
  - whole wheat flour cup: 120 g, from SR 168944

## Conversions to edible weight

| Item | Removed | Source |
|---|---|---|
| Whole chicken | 32% | NDB 05006 |
| Wings | 38% | NDB 05100 |
| Whole turkey | 30% | as in earlier batches |
| Bone-in prime rib | 20% | our reading of Lobel's 1 1/4 lb bone-in vs 1 lb boneless per serving |
| 7-bone chuck roast | 15% | our estimate |
| Whole eggplant (flesh only) | 20% | our estimate, on USDA's 548 g eggplant |

## Lead changes to helper drafts

- **Beef jerky.** The marinade now counts at 50%, as absorbed. Rule 3
  excludes a poured-off marinade, but jerky soaks overnight and dries with it,
  so excluding it showed almost no sodium. Result: 1,185 mg per 2 oz serving.
- **Lines with no gram weight:**
  - Egg, cumin, coriander and cinnamon lines got units or qualifiers.
  - A yeast "package" became 7 g.
  - The bay leaf and thyme sprigs are now excluded (removed or discarded).
- Two notes I deleted by mistake while editing were rewritten: the baba
  ghanoush eggplant line and the falafel cumin line.

## Judgment calls for Aiman

1. **Marinades.** Nashville hot chicken counts its marinade at 50% as the wet
   layer of a double dredge. Buttermilk fried chicken excludes its marinade
   (rule 3). Jerky counts 50% (above).
2. **Served-with items.** Nashville hot chicken counts the white bread and
   pickles (our estimates). Beef stroganoff leaves out the egg noodles, which
   have no amount, so it is the stroganoff alone (555 kcal).
3. **Patatas bravas.** The aioli counts in full (1 cup mayo for 4), and the
   spice blend counts at 25% because it "makes lots extra". Total 757 kcal per
   side serving.
4. **French fries and inside-out grilled cheese.** Neither the video nor the
   post gives amounts, so these are all our estimates.
5. **Irish shepherd's pie.** "Salt to taste" is not counted, so sodium shows
   only 264 mg per serving.
6. **Fondant potatoes.** 25% trim loss counted. The searing oil is blotted
   out; 25% of it is counted as kept by the potatoes.
