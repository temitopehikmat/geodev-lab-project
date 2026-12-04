import pandas as pd

pop = pd.read_csv("data/processed/somolu_wards.csv")

big = pop[pop["pop_sum"] > 15000]
print(big)
print("Wards over 15,000:", len(big))

ranked = pop.sort_values("pop_sum", ascending=False)
print(ranked.head(3))

pop["population_thousands"] = pop["pop_sum"] / 1000
print(pop.head(3))
print("Total population:", pop["pop_sum"].sum())