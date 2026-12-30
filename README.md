# SWYNEX Internship – Task 03: Test Sensor Logic

## Objective
Test missing samples and out-of-range values in a fictional simulated sensor-monitor dataset. The supplied practice input contains 24 records and six fields.

## Folder guide
- `01_Original_Files/` – unchanged supplied CSV/JSON practice files and data dictionary.
- `02_Test_Logic/` – Python validation logic and repeatable test runner.
- `03_Test_Results/` – three test cases with expected/observed results and evidence references.
- `04_Output/` – processed baseline output, summary, and rejected-record report.
- `05_Evidence/` – console logs from the executed baseline and validation tests.

## Requirements and assumptions
Required fields: sample_id, timestamp, sensor, value, threshold, status.
Allowed sensor labels: voltage, current, temperature. Allowed status labels: open, pending, closed. Timestamps must be ISO date/time. Numeric `value` and `threshold` use a documented synthetic test constraint of 0..100. This range is an exercise assumption only: the supplied dictionary does not define units or real operating limits.

## Run
From this project root:
```bash
python 02_Test_Logic/sensor_logic_tester.py
python 02_Test_Logic/run_validation_tests.py 02_Test_Logic/sensor_logic_tester.py
```
Python 3 is required; no third-party packages are needed.

## Baseline result
The supplied 24-row practice file was processed: 24 accepted, 0 rejected. Each valid row is labeled `VALID`; threshold result is `OUT` when value > threshold, otherwise `WITHIN`.

## Validation
See `03_Test_Results/validation-results.csv` and `05_Evidence/validation-test-log.txt`. T01 tests a normal row, T02 tests a missing sample identifier, and T03 tests a synthetic value of 105 outside the documented 0..100 exercise range.

## Limitations
This is software-only testing with synthetic practice data, not physical sensor testing. No units or real-world safe operating ranges are supplied. Threshold `OUT` indicates a comparison result, not a confirmed hardware fault.
