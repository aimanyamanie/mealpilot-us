# 2026-12-01: Brian Lagerstrom, batch 1

Second creator. Source list: the Google Sheet "Brian Lagerstrom Recipes – Verified
YouTube Video Index (Nov 2026)" (409 uploads, 371 recipe videos, 38 excluded),
built from TranscriptAPI's channel listing on 2026-11-28. Batch 1 is the 25
newest recipe videos: 27 recipes (one video has 3 salsas), all `needs_review`.

## What is different from Joshua Weissman
- Brian's written recipes (brianlagerstrom.com/recipes/...) give most amounts
  in grams. Where the video gives no amount, the card's amount is used as
  `stated` + `creator_recipe`; the video wins where it states one.
- Many transcripts are auto-captions (`asr-en`); evidence quotes them as they are.
- Cooking alcohol that is part of the dish (wine, cognac, stout) counts as
  stated. Optional alcohol stays excluded (pot pie white wine: he calls it the
  one ingredient to skip).

## New yields and records
| Item | Rule | Source |
|---|---|---|
| Pork spareribs, bone-in | edible = as bought less 30% bone | refuse for USDA's raw spareribs record (NDB 10088) as reported by CalorieKing |
| Blue mussels in shell | meat = 30% of in-shell weight | our estimate; no USDA refuse figure found to check |
| Better Than Bouillon pastes | branded records 2626312 (beef), 2019075 (chicken) | not the dry bouillon powders, which are saltier per gram |
| Calabrian chilies in oil | branded 2429115 | the chopped record 2368363 has no carbohydrate value |

## Judgment calls to review
- Chili oil wontons: he says the oil batch is about 50% more than needed, so 2/3
  of it is counted (stated share), about 44 g oil per serving.
- French dip: the jus is a dipping sauce, so excluded (served on the side).
- Carnitas: tortillas have no count anywhere; 3 per serving is our estimate.
- BBQ ribs: rib weight is not stated; 2 racks x 3 lb is our estimate.
- Steak and ale pie: the full filling is counted though he plates 6 x 200 g,
  so per-serving numbers are high.

## Tooling
`load_ingredients.py --only <slug> ...` reloads just those ingredients. A full
reload of 377 ingredients now takes about 160 s.
