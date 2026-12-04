import geopandas as gpd

wards = gpd.read_file("Somolu_rail_access/data/processed/Somolu_analysis.gpkg", layer="somolu_wards")
first = wards.geometry.iloc[0]
print(wards.iloc[0]["ward"])
print(type(first))
print(first)
print("valid:", first.is_valid)
print("Centroid:", first.centroid)
print("Area (sq m):", first.area)