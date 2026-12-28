import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/raw/practice-data (3).csv")
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

# Load original data
df = pd.read_csv(input_file)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Validate required columns
required_columns = ["date", "sku", "units", "promotion"]

if not all(col in df.columns for col in required_columns):
    raise ValueError("Required columns are missing.")

if df[required_columns].isnull().any().any():
    raise ValueError("Missing values found in original data.")

if df.duplicated(subset=["date", "sku"]).any():
    raise ValueError("Duplicate date-SKU records found.")

if (df["units"] < 0).any():
    raise ValueError("Negative demand values found.")

if not df["promotion"].isin([0, 1]).all():
    raise ValueError("Invalid promotion values found.")

# Create complete daily date range
all_dates = pd.date_range(
    df["date"].min(),
    df["date"].max(),
    freq="D"
)

all_skus = sorted(df["sku"].unique())

# Create complete SKU-date combinations
full_index = pd.MultiIndex.from_product(
    [all_dates, all_skus],
    names=["date", "sku"]
)

# Prepare time series
prepared = (
    df.set_index(["date", "sku"])
      .reindex(full_index)
      .reset_index()
)

# Track original observations
prepared["is_observed"] = prepared["units"].notna()

# Sort chronologically
prepared = prepared.sort_values(
    ["sku", "date"]
).reset_index(drop=True)

# Save prepared dataset
output_file = output_dir / "prepared_time_series.csv"
prepared.to_csv(output_file, index=False)

# Save summary
summary = prepared.groupby("sku").agg(
    total_dates=("date", "count"),
    observed_records=("is_observed", "sum"),
    missing_records=("is_observed", lambda x: (~x).sum())
).reset_index()

summary.to_csv(
    output_dir / "coverage_summary.csv",
    index=False
)

print("\n========== TIME SERIES PREPARATION ==========")
print("Original records:", len(df))
print("Prepared records:", len(prepared))
print("Missing combinations:", (~prepared["is_observed"]).sum())

print("\n========== SKU COVERAGE ==========")
print(summary.to_string(index=False))

print("\n========== OUTPUT FILES ==========")
print(output_file)
print(output_dir / "coverage_summary.csv")

print("\nTIME SERIES PREPARATION COMPLETED!")
