import pandas as pd

pop = pd.read_csv("Somolu_rail_access/data/processed/somolu_wards.csv")

print(pop.head)
print("Shape:", pop.shape)
print("Columns:", list(pop.columns))
print(pop.dtypes)
print(pop["pop_sum"].describe())
