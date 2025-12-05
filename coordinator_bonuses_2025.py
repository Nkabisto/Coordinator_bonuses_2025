import polars as pl

number_of_stocktakers_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="NUMBER OF STOCKTAKERS", drop_empty_rows=True)
#individual_breakdown_of_bonuses_df = pl.read_excel("./Coordinator_Bonuses_2025.xlsx", sheet_name="Individual Breakdown of Bonuses", drop_empty_rows=True)

print(number_of_stocktakers_df.columns)

fines = number_of_stocktakers_df.columns[8:35]

number_of_stocktakers_df = number_of_stocktakers_df.with_columns(
    pl.col(fines).cast(pl.Float64, strict=False),
    pl.sum_horizontal(pl.col(fines)).alias("OVERALLL BONUS")
).sort("Beneficiary Number","DATE of Stock-take")

print(number_of_stocktakers_df.select([*number_of_stocktakers_df.columns[:7],number_of_stocktakers_df[34]]))
