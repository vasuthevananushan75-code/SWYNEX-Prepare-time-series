# Assumptions and Decisions

## 1. Project Overview
Project: Demand Forecasting (Simulated)
Task: Prepare Time Series
Dataset: Supplied SWYNEX Practice Data

## 2. Dataset Information
- Original records: 160
- Products: 3 SKUs
- Date range: 2026-01-01 to 2026-02-23
- Frequency: Daily
- Demand field: units
- Promotion field: promotion

## 3. Data Preparation Decisions
- Dates were converted to datetime format.
- SKU identifiers were preserved as text.
- Records were checked for duplicates.
- Data was sorted chronologically by SKU and date.
- A complete daily SKU-date index was created.

## 4. Missing Observations
Two SKU-date combinations were missing:
- SKU-02 on 2026-02-23
- SKU-03 on 2026-02-23

Missing demand values were retained as NaN.
No zero values or estimated demand values were invented.

## 5. Validation
- T01: Normal input - PASS
- T02: Empty input - PASS
- T03: Constraint violation - PASS

## 6. Limitations
- The dataset contains simulated demand values.
- Only three SKUs are available.
- The dataset covers 54 calendar days.
- Two observations are missing.
- No real-world demand conclusions can be made.
- Forecast accuracy has not yet been evaluated.

## 7. Reproducibility
The original dataset is preserved in data/raw.
Python scripts are stored in src.
Prepared datasets are stored in data/processed.
Visualizations are stored in outputs/charts.

## 8. Conclusion
The supplied dataset was inspected, validated,
and prepared as daily SKU-level time series data.
Missing observations were identified and documented
without inventing replacement demand values.
