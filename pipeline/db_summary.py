"""Database summary for the MealPilot US catalogue -> JSON on stdout (read-only).

    python db_summary.py > data/db_summary.json

Used to refresh the "MealPilot US - Recipe Database Summary" doc after each batch.
"""
import json
from decimal import Decimal
from db import connect

Q = {
 "totals": """select (select count(*) from recipes) recipes, (select count(*) from chefs) chefs,
     (select count(*) from ingredients) ingredients, (select count(*) from recipe_ingredients) lines,
     (select count(*) from sources) sources""",
 "status": "select status, count(*) from recipes group by 1 order by 2 desc",
 "by_chef_course": """select chef, course, count(*) from v_recipe_card group by 1,2 order by 1,3 desc""",
 "by_chef": """select chef, count(*), round(avg(stated_share)::numeric,2) from v_recipe_card group by 1 order by 2 desc""",
 "basis": "select quantity_basis, count(*) from recipe_ingredients group by 1 order by 2 desc",
 "amount_source": "select coalesce(amount_source,'(to_taste)'), count(*) from recipe_ingredients group by 1 order by 2 desc",
 "counted": "select count(*) filter (where in_nutrition), count(*) filter (where not in_nutrition) from recipe_ingredients",
 "nutrition": """select course, count(*),
     percentile_cont(0.5) within group (order by kcal), percentile_cont(0.5) within group (order by protein_g),
     percentile_cont(0.5) within group (order by fat_g), percentile_cont(0.5) within group (order by carb_g),
     percentile_cont(0.5) within group (order by sodium_mg)
   from v_recipe_card where course<>'component' group by 1 order by 2 desc""",
 "null_macros": "select count(*) from v_recipe_card where kcal is null or protein_g is null or fat_g is null or carb_g is null or sodium_mg is null",
 "top_kcal": "select title, chef, kcal, sodium_mg from v_recipe_card where course<>'component' order by kcal desc limit 5",
 "top_sodium": "select title, chef, sodium_mg, kcal from v_recipe_card where course<>'component' order by sodium_mg desc limit 5",
 "kcal_bands": """select case when kcal<300 then 'under 300' when kcal<600 then '300-599' when kcal<900 then '600-899'
     when kcal<1200 then '900-1,199' else '1,200+' end band, count(*) from v_recipe_card where course<>'component'
     group by 1 order by min(kcal)""",
 "fdc_type": "select fdc_data_type, count(*) from ingredients group by 1 order by 2 desc",
 "food_group": "select food_group, count(*) from ingredients group by 1 order by 2 desc",
 "allergens": "select allergen, count(*) from ingredient_allergens group by 1 order by 2 desc",
 "diet_tags": "select t, count(*) from v_recipe_card, unnest(diet_tags) t group by 1 order by 2 desc",
 "reviewed": "select count(*) filter (where reviewed_by is not null), count(*) from ingredients",
}
def conv(v):
    if isinstance(v, Decimal): return float(v)
    return v
out = {}
with connect() as conn, conn.cursor() as cur:
    for k, q in Q.items():
        try:
            cur.execute(q); out[k] = [[conv(x) for x in r] for r in cur.fetchall()]
        except Exception as e:
            conn.rollback(); out[k] = f"ERROR {type(e).__name__}: {e}"
print(json.dumps(out, indent=1, default=str))
