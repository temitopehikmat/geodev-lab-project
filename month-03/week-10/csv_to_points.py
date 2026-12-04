import geopandas as gpd
import pandas as pd

path = "Somolu_rail_access/data/processed/Somolu_analysis.gpkg"
stations = gpd.read_file(path, layer="lagos_railway_stations")

print(stations["name"].tolist())

red = ["Oyingbo", "Yaba", "Mushin", "Oshodi", "Ikeja", "Agege", "Iju", "Agbado"]
pattern = "|".join(red)
red_stations =stations[stations["name"].str.contains(pattern, case=False, na=False)]
print(len(red_stations), "Red Line stations:", red_stations["name"].tolist())

wgs = red_stations.to_crs("EPSG:4326")
out = pd.DataFrame({"name": wgs["name"].values,
                    "longitude": wgs.geometry.x.values,
                    "latitude" : wgs.geometry.y.values})
out.to_csv("Somolu_rail_access/data/processed/red_line_stations.csv", index=False)

table = pd.read_csv("Somolu_rail_access/data/processed/red_line_stations.csv")
print(table.head())

facilities = gpd.GeoDataFrame(
    table,
    geometry=gpd.points_from_xy(table["longitude"], table['latitude']),
    crs="EPSG:4326",  
)
print(facilities.head(3))
print(facilities.crs)

facilities = facilities.to_crs("EPSG:32631")
gap = red_stations.geometry.reset_index(drop=True).distance(facilities.geometry.reset_index(drop=True))
print("Largest gap vs original (m):", gap.max())

facilities.to_file("Somolu_rail_access/data/processed/red_line_stations.gpkg", layer="red_line_stations", driver="GPKG")
print("Saved", len(facilities), "stations")