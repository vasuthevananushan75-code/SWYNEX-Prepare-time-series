# SWYNEX - Prepare Time Series

## Project Information
- Internship: Machine Learning Internship
- Organization: SWYNEX Technologies
- Task: Task 1 - Prepare Time Series
- Project: Demand Forecasting (Simulated)
- Intern: Vasuthevan Anushan

## Project Overview
This project prepares a simulated daily demand dataset
for time-series analysis using Python.

## Dataset Details
- Original records: 160
- SKUs: 3
- Date range: 2026-01-01 to 2026-02-23
- Frequency: Daily
- Features: date, sku, units, promotion

## Data Preparation
- Converted dates to datetime format.
- Preserved SKU identifiers as text.
- Checked missing values and duplicates.
- Created complete daily SKU-date combinations.
- Sorted records chronologically.
- Preserved missing demand values as NaN.

## Key Findings
- Original records: 160
- Prepared records: 162
- Missing combinations: 2
- Duplicate records: 0
- Validation tests passed: 3/3

## Missing Observations
- SKU-02: 2026-02-23
- SKU-03: 2026-02-23

No artificial demand values were created.

## Project Structure
- data/raw: Original datasets
- data/processed: Prepared datasets
- src: Python scripts
- outputs/charts: Visualizations
- assumptions.md: Decisions and limitations

## How to Run

Install dependencies:
pip install -r requirements.txt

Inspect data:
python src/inspect_data.py

Check coverage:
python src/check_coverage.py

Prepare time series:
python src/prepare_time_series.py

Run validation:
python src/validation.py

Generate charts:
python src/visualize.py

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Limitations
This project uses simulated educational data.
Forecasting models and forecast accuracy evaluation
are outside the scope of Task 1.

## Conclusion
The supplied dataset was inspected, validated,
and prepared as daily SKU-level time series data.

## Author
Vasuthevan Anushan
Machine Learning Intern
SWYNEX Technologies
