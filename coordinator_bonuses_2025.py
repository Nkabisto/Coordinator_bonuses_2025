import polars as pl

number_of_stocktakers_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="NUMBER OF STOCKTAKERS", drop_empty_rows=True)
#individual_breakdown_of_bonuses_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="Individual Breakdown of Bonuses", drop_empty_rows=True)

print(number_of_stocktakers_df.sort('Beneficiary Number').select(number_of_stocktakers_df.columns[:7]))

