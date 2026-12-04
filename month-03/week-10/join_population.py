import geopandas as gpd
import pandas as pd

base = "Somolu_rail_access/data/processed/"
wards = gpd.read_file(base + "Somolu_analysis.gpkg", layer="somolu_wards")
pop = pd.read_csv(base + "somolu_wards.csv")

first_try = wards.merge(pop, on="ward", how='left')
matched= first_try["pop_sum"].notna().sum()
print("Matched on first try:", matched, "of", len(wards))

def clean_name(name):
    return name.strip().upper().replace("-", " ")

wards["join_key"] = wards["ward"].apply(clean_name)
pop["join_key"] = pop["ward"].apply(clean_name)

joined = wards.merge(pop[["join_key", "area_sqkm", "pop_sum"]], on = "join_key", how = "left", suffixes=("_layer", ""))
matched = joined["pop_sum"].notna().sum()
print("Matched after cleaning:", matched, "of", len(wards))
print("Rows after join", len(joined))
print(joined[["ward", "pop_sum"]])
print("Total population:", joined["pop_sum"].sum())