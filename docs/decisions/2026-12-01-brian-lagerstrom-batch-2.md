# 2026-12-01: Brian Lagerstrom, batch 2

Videos 26-75 of the recipe index: 50 videos, 111 recipes (many videos hold
several dishes), 83 new ingredients. All `needs_review`.

## Lead decisions
- **Duplicates dropped:** the Thanksgiving video's turkey and gravy use the same
  written recipes (/recipes/roast-turkey, /recipes/make-ahead-turkey-gravy) as
  the dedicated roast turkey video, so only the dedicated video's versions
  are loaded.
- **Meal-sized servings:** tacos and falafel are counted as meals, not pieces:
  carne asada and birria tacos 4 x 3 tacos, falafel 4 x 4 balls. NY pizza is
  16 servings of 2 slices, as for Joshua Weissman's. Prime rib uses the card's
  10 portions; the chuck eye roast follows it (10, estimated).
- **Pieces stay pieces** for baked goods (cookies, rolls, brownies; rule 15).

## New yields
| Item | Rule | Source |
|---|---|---|
| Whole turkey | edible = as bought less 30% bone | ratio of UK CoFID 'Turkey, whole, raw' with and without bone (via patient.info) |
| Veal shank | 1 lb raw with bone = 194 g cooked | USDA's own yield on the braised record 172569 (same method as beef shank) |
| Chicken drumstick, skinless | 89 g each | USDA 173614 skinless drumstick 122 g less 27% leg bone |
| Leg quarters, whole chicken | 27%, 32% bone | existing SR28 rules |

## Records
- Foundation records for canned black beans and chickpeas have no energy
  value, so SR Legacy proxies are used (cooked black beans with salt; canned
  chickpeas, drained).
- New piece weights from USDA in `extra_portions.csv`: anchovy fillet, pita,
  corn and flour tortilla, tostada. Chipotle in adobo (12 g) is our estimate.

## Open questions for Aiman
- Toppings with no amount (Parmesan on pastas and pizzas, crema) are excluded
  under rule 8, which understates fat and sodium on several dishes.
- Oil given only as a vague pour is counted as an estimate in some recipes and
  left out in others (Steak Diane's wiped-out searing oil).
