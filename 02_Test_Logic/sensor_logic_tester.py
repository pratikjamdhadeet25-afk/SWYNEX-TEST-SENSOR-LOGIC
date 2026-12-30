#!/usr/bin/env python3
"""Task 03: Test sensor logic using synthetic practice data."""
import csv
import argparse
from datetime import datetime

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUS = {"open", "pending", "closed"}
# Documented project test constraint: fictional numeric values must be in [0, 100].
# The source dictionary does not define physical units or real-world operating limits.
MIN_VALUE, MAX_VALUE = 0, 100

def validate_row(row):
    errors = []
    for field in REQUIRED:
        if row.get(field) is None or str(row.get(field)).strip() == "":
            errors.append("missing_" + field)
    if errors:
        return errors
    if row["sensor"] not in ALLOWED_SENSORS:
        errors.append("unsupported_sensor")
    if row["status"] not in ALLOWED_STATUS:
        errors.append("unsupported_status")
    try:
        datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
    except Exception:
        errors.append("invalid_timestamp")
    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
        if not MIN_VALUE <= value <= MAX_VALUE:
            errors.append("value_out_of_range_0_to_100")
        if not MIN_VALUE <= threshold <= MAX_VALUE:
            errors.append("threshold_out_of_range_0_to_100")
    except Exception:
        errors.append("non_numeric_value_or_threshold")
    return errors

def process(input_path, output_path, rejected_path):
    accepted, rejected = [], []
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing_headers = [x for x in REQUIRED if x not in (reader.fieldnames or [])]
        if missing_headers:
            raise ValueError("Missing CSV headers: " + ", ".join(missing_headers))
        for row in reader:
            errors = validate_row(row)
            if errors:
                rejected.append({"sample_id": row.get("sample_id",""), "errors": ";".join(errors)})
                continue
            value, threshold = float(row["value"]), float(row["threshold"])
            row["quality_state"] = "VALID"
            row["threshold_result"] = "OUT" if value > threshold else "WITHIN"
            row["test_note"] = "Threshold exceeded" if value > threshold else "At or below threshold"
            accepted.append(row)
    fields = REQUIRED + ["quality_state", "threshold_result", "test_note"]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(accepted)
    with open(rejected_path, "w", encoding="utf-8") as f:
        if not rejected: f.write("No rejected records.\\n")
        else:
            for r in rejected: f.write(f'{r["sample_id"]}: {r["errors"]}\\n')
    return len(accepted), rejected

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",default="01_Original_Files/practice-data.csv")
    ap.add_argument("--output",default="04_Output/tested-sensor-results.csv")
    ap.add_argument("--rejected",default="04_Output/rejected-records.txt")
    a=ap.parse_args()
    good,bad=process(a.input,a.output,a.rejected)
    print(f"Input processed. Accepted={good}; Rejected={len(bad)}")
    print(f"Output: {a.output}")
    print(f"Rejected details: {a.rejected}")
if __name__=="__main__": main()
