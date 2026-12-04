import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("Somolu_rail_access/data/processed/Somolu_analysis.gpkg", layer="somolu_wards")
stations = gpd.read_file("Somolu_rail_access/data/processed/red_line_stations.gpkg", layer="red_line_stations")

fig, ax = plt.subplots(figsize=(7, 8))
wards.plot(ax=ax, color="#E6F2F3", edgecolor="#037E8E")
stations.plot(ax=ax, color="#094923", markersize=18)

minx, miny, maxx, maxy = wards.total_bounds
ax.set_xlim(minx - 8000, maxx + 8000)
ax.set_ylim(miny - 8000, maxy + 8000)
ax.set_title("Red Line stations near Somolu wards")
ax.set_axis_off()

fig.savefig("month-03/week-10/facilities_map.png", dpi=150, bbox_inches="tight")
print("Map saved")