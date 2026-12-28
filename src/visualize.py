import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

input_file = "data/processed/prepared_time_series.csv"

output_dir = Path("outputs/charts")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)
df["date"] = pd.to_datetime(df["date"])

# Individual SKU demand charts
for sku in sorted(df["sku"].unique()):

    sku_data = df[df["sku"] == sku].sort_values("date")

    plt.figure(figsize=(12, 5))

    plt.plot(
        sku_data["date"],
        sku_data["units"],
        marker="o",
        linewidth=1.8,
        markersize=4,
        label="Daily Demand"
    )

    plt.title(f"Daily Demand Time Series - {sku}")
    plt.xlabel("Date")
    plt.ylabel("Units Sold")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    filename = output_dir / f"{sku}_demand.png"
    plt.savefig(filename, dpi=300)
    plt.close()

    print("Created:", filename)

# Combined demand chart
plt.figure(figsize=(13, 6))

for sku in sorted(df["sku"].unique()):

    sku_data = df[df["sku"] == sku].sort_values("date")

    plt.plot(
        sku_data["date"],
        sku_data["units"],
        marker="o",
        markersize=3,
        linewidth=1.5,
        label=sku
    )

plt.title("Daily Demand Comparison - All SKUs")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.grid(True, alpha=0.3)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    output_dir / "all_skus_demand_comparison.png",
    dpi=300
)

plt.close()

print("\nAll visualizations completed successfully!")
