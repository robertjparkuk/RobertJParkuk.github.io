"""Build data/dashboards/fruit-veg/crops.json for the fruit and vegetable footprint and nutrition dashboard.

Inputs (in _scripts/dashboards/fruit_veg/):
  cofid_extract.csv   UKHSA/PHE McCance and Widdowson's Composition of Foods Integrated Dataset 2021,
                      sheets 1.3 Proximates, 1.4 Inorganics, 1.5 Vitamins; per 100 g edible portion.
  poore_nemecek.csv   Poore and Nemecek (2018), Science 360:987-992, mean per kg of product,
                      as published by Our World in Data (secondary; primary named).
  rb209_offtake.csv   AHDB Nutrient Management Guide (RB209) 2020 offtake values, kg per tonne fresh weight,
                      as tabulated by the Potash Development Association (secondary; primary named).

Run from the site root:  python3 _scripts/dashboards/fruit_veg_build.py .
"""
import csv, json, sys, os

root = sys.argv[1] if len(sys.argv) > 1 else "."
src = os.path.join(root, "_scripts", "dashboards", "fruit_veg")

# Nutrient reference values for adults: Regulation (EU) No 1169/2011, Annex XIII Part A (retained in UK law
# and applying in NI). Fibre uses the UK SACN 2015 guideline of 30 g a day for adults (not an NRV).
NRV = {"VITC": 80, "FOLT": 200, "VITA": 800, "VITK1": 75, "K": 2000, "FE": 14, "CA": 800, "MG": 375, "FIBRE": 30}
PORTION_G = 80  # NHS "5 A Day": one portion of fruit or vegetables is 80 g

# name, type, family, NI production, Poore category (or None), RB209 key (or None), raw code, cooked code, cooked label
CROPS = [
 ("Potatoes", "Vegetable", "Potatoes", "Main field crop", "Potatoes", "potatoes", "13-489", "13-490", "boiled"),
 ("Carrots", "Vegetable", "Roots", "Grown in NI", "Root Vegetables", "carrots", "13-496", "13-497", "boiled"),
 ("Parsnips", "Vegetable", "Roots", "Grown in NI", "Root Vegetables", None, "13-312", "13-631", "boiled"),
 ("Beetroot", "Vegetable", "Roots", "Small scale", "Root Vegetables", "beetroot", "13-164", None, None),
 ("Swede (\"turnip\" in NI)", "Vegetable", "Roots", "Grown in NI", "Root Vegetables", "swede", "13-359", "13-650", "boiled"),
 ("Turnip (white)", "Vegetable", "Roots", "Small scale", "Root Vegetables", None, "13-389", "13-391", "boiled"),
 ("Salsify", "Vegetable", "Roots", "Niche", "Root Vegetables", None, "13-334", "13-601", "boiled"),
 ("Celeriac", "Vegetable", "Roots", "Small scale", "Root Vegetables", None, "13-219", "13-585", "boiled"),
 ("Cabbage, green", "Vegetable", "Brassicas", "Grown in NI", "Brassicas", "cabbage", "13-510", "13-511", "boiled"),
 ("Cabbage, red", "Vegetable", "Brassicas", "Small scale", "Brassicas", "cabbage", "13-190", "13-540", "boiled"),
 ("Kale, curly", "Vegetable", "Brassicas", "Small scale", "Brassicas", None, "13-234", "13-649", "boiled"),
 ("Brussels sprouts", "Vegetable", "Brassicas", "Grown in NI", "Brassicas", "sprouts", "13-177", "13-630", "boiled"),
 ("Broccoli", "Vegetable", "Brassicas", "Grown in NI", "Brassicas", None, "13-502", "13-504", "steamed"),
 ("Cauliflower", "Vegetable", "Brassicas", "Grown in NI", "Brassicas", "cauliflower", "13-512", "13-513", "boiled"),
 ("Leeks", "Vegetable", "Onions and leeks", "Grown in NI", "Onions & Leeks", None, "13-624", "13-625", "boiled"),
 ("Onions", "Vegetable", "Onions and leeks", "Small scale", "Onions & Leeks", "onions", "13-499", "13-500", "boiled"),
 ("Lettuce", "Vegetable", "Leaves and salads", "Small scale", "Other Vegetables", None, "13-520", None, None),
 ("Spinach", "Vegetable", "Leaves and salads", "Small scale", "Other Vegetables", None, "13-572", "13-573", "boiled"),
 ("Peas, fresh", "Vegetable", "Peas and beans", "Small scale", "Other Vegetables", "peas", "13-438", "13-439", "boiled"),
 ("Broad beans", "Vegetable", "Peas and beans", "Small scale", "Other Vegetables", "broadbeans", "13-064", "13-648", "boiled"),
 ("Runner beans", "Vegetable", "Peas and beans", "Small scale", "Other Vegetables", None, "13-112", "13-654", "boiled"),
 ("Tomatoes", "Vegetable", "Glasshouse", "Small scale, glasshouse", "Tomatoes", None, "13-517", None, None),
 ("Cucumber", "Vegetable", "Glasshouse", "Small scale, glasshouse", "Other Vegetables", None, "13-523", None, None),
 ("Courgette", "Vegetable", "Glasshouse", "Small scale", "Other Vegetables", None, "13-627", "13-628", "boiled"),
 ("Mushrooms, white", "Vegetable", "Mushrooms", "NI's largest horticultural crop by value", None, None, "13-505", "13-506", "stewed"),
 ("Carrageen (Irish moss)", "Vegetable", "Seaweed", "Wild-harvested", None, None, "13-338", None, None),
 ("Apples, eating", "Fruit", "Top fruit", "Small scale", "Apples", None, "14-319", None, None),
 ("Apples, cooking (Bramley)", "Fruit", "Top fruit", "Grown in NI (Armagh)", "Apples", None, None, "14-320", "stewed, no sugar"),
 ("Pears", "Fruit", "Top fruit", "Small scale", "Other Fruit", None, "14-321", "14-368", "stewed, no sugar"),
 ("Plums", "Fruit", "Top fruit", "Small scale", "Other Fruit", None, "14-372", "14-315", "stewed, no sugar"),
 ("Strawberries", "Fruit", "Soft fruit", "Grown in NI", "Berries & Grapes", None, "14-324", None, None),
 ("Raspberries", "Fruit", "Soft fruit", "Small scale", "Berries & Grapes", None, "14-375", "14-246", "stewed, no sugar"),
 ("Blackcurrants", "Fruit", "Soft fruit", "Small scale", "Berries & Grapes", None, "14-053", "14-055", "stewed, no sugar"),
 ("Gooseberries", "Fruit", "Soft fruit", "Niche", "Berries & Grapes", None, "14-100", "14-102", "stewed, no sugar"),
 ("Blackberries", "Fruit", "Soft fruit", "Wild and grown", "Berries & Grapes", None, "14-388", "14-050", "stewed, no sugar"),
 ("Rhubarb", "Fruit", "Soft fruit", "Small scale", "Other Fruit", None, "14-252", "14-389", "stewed, no sugar"),
]

def num(v):
    v = (v or "").strip()
    if v == "Tr":
        return 0.0          # trace: shown as 0
    if v in ("", "N"):
        return None         # N = present but not measured; blank = not analysed
    return float(v)

with open(os.path.join(src, "cofid_extract.csv"), newline="", encoding="utf-8") as f:
    cof = {r["code"]: r for r in csv.DictReader(f)}
with open(os.path.join(src, "poore_nemecek.csv"), newline="", encoding="utf-8") as f:
    poore = {r["category"]: r for r in csv.DictReader(f)}
with open(os.path.join(src, "rb209_offtake.csv"), newline="", encoding="utf-8") as f:
    rb = {r["key"]: r for r in csv.DictReader(f)}

def nutrition(code):
    if not code:
        return None
    r = cof[code]
    fib = num(r["AOACFIB"]) if num(r["AOACFIB"]) is not None else num(r["ENGFIB"])
    car = num(r["CAREQU"])
    trace = [k for k in ("VITC","FOLT","CAREQU","K","FE","CA","MG","VITK1") if (r[k] or "").strip() == "Tr"]
    per100 = {
        "kcal": num(r["KCALS"]), "protein_g": num(r["PROT"]), "carb_g": num(r["CHO"]), "sugars_g": num(r["TOTSUG"]),
        "fibre_g": fib, "fibre_basis": "AOAC" if num(r["AOACFIB"]) is not None else "NSP",
        "fibre_aoac_g": num(r["AOACFIB"]), "fibre_nsp_g": num(r["ENGFIB"]),
        "VITC": num(r["VITC"]), "FOLT": num(r["FOLT"]), "VITK1": num(r["VITK1"]),
        "VITA": None if car is None else round(car / 6, 1),  # retinol equivalent from beta-carotene equivalents
        "K": num(r["K"]), "FE": num(r["FE"]), "CA": num(r["CA"]), "MG": num(r["MG"]),
        "ZN": num(r["ZN"]), "MN": num(r["MN"]), "THIA": num(r["THIA"]), "VITB6": num(r["VITB6"]),
    }
    pct = {}
    for k, ref in NRV.items():
        key = "fibre_g" if k == "FIBRE" else k
        v = per100[key]
        pct[k] = None if v is None else round(v * PORTION_G / 100 / ref * 100, 1)
    return {"cofid_code": code, "cofid_name": r["name"].replace(";", ","), "per100g": per100, "pct_ref_per_80g": pct,
            "trace": ["VITA" if t == "CAREQU" else t for t in trace]}

def same_fibre_basis(raw, cooked):
    """Panel B, 1 Dec 2026: raw and cooked must use one fibre method. AOAC where both have it, else NSP."""
    if not raw or not cooked:
        return
    basis = "AOAC" if raw["per100g"]["fibre_aoac_g"] is not None and cooked["per100g"]["fibre_aoac_g"] is not None else "NSP"
    for n in (raw, cooked):
        v = n["per100g"]["fibre_aoac_g" if basis == "AOAC" else "fibre_nsp_g"]
        n["per100g"]["fibre_g"], n["per100g"]["fibre_basis"] = v, basis
        n["pct_ref_per_80g"]["FIBRE"] = None if v is None else round(v * PORTION_G / 100 / NRV["FIBRE"] * 100, 1)

out = []
for name, typ, fam, ni, pc, rk, raw, cooked, clabel in CROPS:
    p = poore.get(pc) if pc else None
    o = rb.get(rk) if rk else None
    out.append({
        "crop": name, "type": typ, "family": fam, "ni_production": ni,
        "footprint": None if not p else {
            "category": pc,
            "ghg_kgco2e_per_kg": float(p["ghg_kgco2e_per_kg"]),
            "land_m2_per_kg": float(p["land_m2_per_kg"]),
            "eutrophying_gpo4e_per_kg": float(p["eutrophying_gpo4e_per_kg"]),
            "water_l_per_kg": float(p["water_l_per_kg"]),
        },
        "offtake": None if not o else {"as_listed": o["crop_as_listed"], "p2o5_kg_per_t": float(o["p2o5_kg_per_t"]), "k2o_kg_per_t": float(o["k2o_kg_per_t"])},
        "raw": nutrition(raw),
        "cooked": nutrition(cooked), "cooked_method": clabel,
    })
    same_fibre_basis(out[-1]["raw"], out[-1]["cooked"])
    if name.startswith("Carrageen"):
        out[-1]["portion_note"] = "80 g of raw carrageen is not a realistic portion; it is used in small amounts as a thickener. Left out of the portion rankings."

meta = {
    "title": "Fruit and vegetables: footprint and nutrition",
    "checked": "1 December 2026",
    "portion_g": PORTION_G,
    "reference_values": NRV,
    "sources": {
        "nutrition": "UKHSA (formerly PHE), McCance and Widdowson's Composition of Foods Integrated Dataset (CoFID) 2021, published 19 March 2021",
        "footprint": "Poore and Nemecek (2018), Reducing food's environmental impacts through producers and consumers, Science 360:987-992; via Our World in Data (secondary)",
        "offtake": "AHDB Nutrient Management Guide (RB209), 2020; via Potash Development Association table (secondary)",
        "reference_values": "Regulation (EU) No 1169/2011 Annex XIII; SACN Carbohydrates and Health (2015) for fibre",
    },
}
with open(os.path.join(src, "ni_family_food.csv"), newline="", encoding="utf-8") as f:
    trends = [{"code": r["code"], "item": r["item"], "start": float(r["avg_2001_02_to_2003_04_g_pppw"]), "end": float(r["avg_2022_23_to_2024_25_g_pppw"]),
               "pct_change": int(r["pct_change"]), "rse": r["rse_2024_25"]} for r in csv.DictReader(f)]
meta["sources"]["purchases"] = "Defra, Family Food: purchased quantities of household food and drink by region, Northern Ireland sheet (ConsGORHH, released 17 September 2026); grams per person per week, three-year averages"
dest = os.path.join(root, "data", "dashboards", "fruit-veg")
os.makedirs(dest, exist_ok=True)
with open(os.path.join(dest, "crops.json"), "w", encoding="utf-8") as f:
    json.dump({"meta": meta, "crops": out, "ni_purchases": trends}, f, ensure_ascii=False, indent=1)
print(f"{len(out)} crops written to {dest}/crops.json")
