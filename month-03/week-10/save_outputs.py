import geopandas as gpd
import pandas as pd

path = "Somolu_rail_access/data/processed/Somolu_analysis.gpkg"
wards = gpd.read_file(path, layer="somolu_wards")
pop = pd.read_csv("Somolu_rail_access/data/processed/somolu_wards.csv")

def clean_name(name):
    return name.strip().upper().replace("-", " ")

wards["join_key"] = wards["ward"].apply(clean_name)
pop["join_key"] = pop["ward"].apply(clean_name)
wards = wards.merge(pop[["join_key", "area_sqkm", "pop_sum"]], on="join_key", how="left")

wards.to_file("data/processed/week10_outputs.gpkg", layer="wards_copy", driver="GPKG")
wards.drop(columns="geometry").to_csv("month-03/week-10/wards_table.csv", index=False)
print(gpd.list_layers("data/processed/week10_outputs.gpkg"))