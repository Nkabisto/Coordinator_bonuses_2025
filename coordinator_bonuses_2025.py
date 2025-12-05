import polars as pl

coordinator_list_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="Coordinator list")
number_of_stocktakers_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="NUMBER OF STOCKTAKERS")
#individual_breakdown_of_bonuses_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="Individual Breakdown of Bonuses")

print(coordinator_list_df)
print(number_of_stocktakers_df)

