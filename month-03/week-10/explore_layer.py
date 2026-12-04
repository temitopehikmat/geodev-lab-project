import geopandas as gpd
import pandas as pd

pd.set_option("display.max_columns", None)

path = "Somolu_rail_access/data/processed/Somolu_analysis.gpkg"
print(gpd.list_layers(path))

wards = gpd.read_file(path, layer="somolu_wards")
print(wards.head())
print("Rows and columns:", wards.shape)
print(wards.geom_type.value_counts())
print("CRS:", wards.crs)
print("Bounds:", wards.total_bounds)