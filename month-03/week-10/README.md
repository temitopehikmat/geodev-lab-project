# Week 10: GeoPandas, layers as tables

## What this folder contains
- explore_pandas.py: first look at the ward area and population table
- filter_sort.py: filters, ranks and totals wards by modelled population
- explore_layer.py: opens the somolu_wards layer and checks layers, shape, CRS and bounds
- geom_props.py: looks inside one ward geometry
- csv_to_points.py: turns the eight Red Line stations into a CSV and back into points
- join_population.py: joins population to ward polygons after cleaning names
- make_map.py: writes facilities_map.png (Red Line stations around Somolu wards)
- save_outputs.py: writes the week10_outputs.gpkg layer and wards_table.csv
- my_explore.py, my_points.py, my_join.py, my_map.png: challenge files

## Where the data lives
The scripts read from Somolu_rail_access/data/processed/ (Somolu_analysis.gpkg,
somolu_wards.csv). The guided scripts use my Somolu data instead of the pack's
teaching data. The points on facilities_map.png are Red Line stations, not
health facilities.

## How to run it
From the repository root:
uv run month-03/week-10/join_population.py

## What I found
The ward layer has 16 MultiPolygon wards in EPSG:32631, so bounds, areas and distances are in metres (X 540,559 to 544,356; Y 721,089 to 724,956, which puts Somolu where I expect). Modelled population totals about 211,850 across the 16 wards, with the largest ward (Apelehin, about 31,431) roughly six times the smallest (Onipanu, about 4,889). Population joined to all 16 wards on the first try, so name cleaning was not needed for my own data. The Red Line filter found exactly the 8 expected stations, and rebuilding them from longitude and latitude moved them by about 1e-10 m. The layer is MultiPolygon, not Polygon as in the pack's example.

## What went wrong and how I fixed it
uv failed to build because the src/geodevlab6 folder was missing from the repo, so I created it. I also hit a "GeoDataFrame is not callable" error because I wrote facilities(...) instead of facilities.to_file(...), and several path and file-name typos (SSomolu, red_line_staions) that I fixed by reading the error's file name and comparing it with ls.