import pandas as pd

df = pd.read_csv("data/raw/practice-data (3).csv")

df["date"] = pd.to_datetime(df["date"])

all_dates = pd.date_range(
    start=df["date"].min(),
    end=df["date"].max(),
    freq="D"
)

all_skus = sorted(df["sku"].unique())

expected = pd.MultiIndex.from_product(
    [all_dates, all_skus],
    names=["date", "sku"]
)

actual = pd.MultiIndex.from_frame(
    df[["date", "sku"]]
)

missing = expected.difference(actual)

print("\n========== MISSING SKU-DATE COMBINATIONS ==========")

if len(missing) == 0:
    print("No missing combinations found.")
else:
    for date, sku in missing:
        print(f"Missing date: {date.date()} | SKU: {sku}")

print("\nExpected records:", len(expected))
print("Actual records:", len(actual))
print("Missing records:", len(missing))

print("\n========== DATE FREQUENCY ==========")
for sku in all_skus:
    sku_dates = df[df["sku"] == sku]["date"].sort_values()
    gaps = sku_dates.diff().dt.days
    print(f"{sku}: {int((gaps > 1).sum())} date gaps")

