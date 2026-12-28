import pandas as pd
from pathlib import Path

INPUT = Path("data/raw/practice-data (3).csv")
OUTPUT = Path("data/processed")
OUTPUT.mkdir(parents=True, exist_ok=True)

REQUIRED = ["date", "sku", "units", "promotion"]

def validate_data(df):

    if df.empty:
        return False, "Dataset is empty"

    if not all(col in df.columns for col in REQUIRED):
        return False, "Required columns missing"

    if df[REQUIRED].isnull().any().any():
        return False, "Missing values found"

    dates = pd.to_datetime(df["date"], errors="coerce")

    if dates.isnull().any():
        return False, "Invalid date values"

    if df.duplicated(["date", "sku"]).any():
        return False, "Duplicate date-SKU records"

    if (df["units"] < 0).any():
        return False, "Negative demand values"

    if not df["promotion"].isin([0, 1]).all():
        return False, "Invalid promotion values"

    return True, "All validation checks passed"


# T01: Normal input
normal = pd.read_csv(INPUT)
result, message = validate_data(normal)

t01 = {
    "test_id": "T01",
    "test_case": "Normal input",
    "expected": "Accepted",
    "observed": "Accepted" if result else "Rejected",
    "pass_fail": "PASS" if result else "FAIL",
    "evidence": message
}

# T02: Empty input
empty = pd.DataFrame(columns=REQUIRED)
result, message = validate_data(empty)

t02 = {
    "test_id": "T02",
    "test_case": "Missing or empty input",
    "expected": "Rejected",
    "observed": "Rejected" if not result else "Accepted",
    "pass_fail": "PASS" if not result else "FAIL",
    "evidence": message
}

# T03: Constraint violation
invalid = normal.head(1).copy()
invalid.loc[invalid.index[0], "units"] = -5

result, message = validate_data(invalid)

t03 = {
    "test_id": "T03",
    "test_case": "Constraint violation",
    "expected": "Rejected",
    "observed": "Rejected" if not result else "Accepted",
    "pass_fail": "PASS" if not result else "FAIL",
    "evidence": message
}

# Save validation results
results = pd.DataFrame([t01, t02, t03])

results.to_csv(
    OUTPUT / "validation_results.csv",
    index=False
)

print("\n========== VALIDATION RESULTS ==========")
print(results.to_string(index=False))

print("\n========== SUMMARY ==========")
print("Total tests:", len(results))
print("Passed:", (results["pass_fail"] == "PASS").sum())
print("Failed:", (results["pass_fail"] == "FAIL").sum())

print("\nSaved: data/processed/validation_results.csv")
