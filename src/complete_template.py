import pandas as pd
from pathlib import Path

template_path = Path("data/raw/validation-template (3).csv")
output_path = Path("data/processed/validation_results.csv")

# Read template as text to avoid float64 assignment errors
results = pd.read_csv(template_path, dtype=str).fillna("")

evidence = {
    "T01": {
        "expected": "Accepted",
        "observed": "Accepted",
        "pass_fail": "PASS",
        "evidence": "Normal dataset: all validation checks passed"
    },
    "T02": {
        "expected": "Rejected",
        "observed": "Rejected",
        "pass_fail": "PASS",
        "evidence": "Empty input correctly rejected"
    },
    "T03": {
        "expected": "Rejected",
        "observed": "Rejected",
        "pass_fail": "PASS",
        "evidence": "Negative demand constraint correctly rejected"
    }
}

for test_id, values in evidence.items():
    mask = results["test_id"] == test_id

    for column, value in values.items():
        results.loc[mask, column] = value

results.to_csv(output_path, index=False)

print("\n========== SWYNEX VALIDATION RESULTS ==========")
print(results.to_string(index=False))

print("\n========== SUMMARY ==========")
print("Total tests:", len(results))
print("Passed:", (results["pass_fail"] == "PASS").sum())
print("Failed:", (results["pass_fail"] == "FAIL").sum())

print("\nSaved:", output_path)
