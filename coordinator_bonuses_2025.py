import polars as pl

df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx")
print(df.describe())
