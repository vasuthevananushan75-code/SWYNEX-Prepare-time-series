import pandas as pd
from pathlib import Path

file_path = Path("data/raw/practice-data (3).csv")

df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nData types:")
print(df.dtypes)

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
print("Exact duplicates:", df.duplicated().sum())
print("Duplicate date-SKU pairs:",
      df.duplicated(subset=["date", "sku"]).sum())

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n========== DATE ANALYSIS ==========")
print("Start date:", df["date"].min())
print("End date:", df["date"].max())
print("Unique dates:", df["date"].nunique())

print("\n========== SKU ANALYSIS ==========")
print("Unique SKUs:", df["sku"].nunique())
print("SKU names:", sorted(df["sku"].dropna().unique()))

print("\nRows per SKU:")
print(df.groupby("sku").size())

print("\n========== DEMAND ANALYSIS ==========")
print(df["units"].describe())

print("\nNegative demand values:", (df["units"] < 0).sum())

print("\n========== PROMOTION ANALYSIS ==========")
print(df["promotion"].value_counts(dropna=False))

print("\n========== DAILY COVERAGE ==========")
daily_counts = df.groupby("date")["sku"].nunique()
print("Minimum SKUs per date:", daily_counts.min())
print("Maximum SKUs per date:", daily_counts.max())

print("\n========== INSPECTION COMPLETED ==========")
