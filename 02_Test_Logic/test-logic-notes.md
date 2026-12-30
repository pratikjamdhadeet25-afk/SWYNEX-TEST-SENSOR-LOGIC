# Test logic and assumptions

## Checks
- Required fields: sample_id, timestamp, sensor, value, threshold, status.
- Timestamp must parse as ISO date/time.
- sensor must be voltage, current, or temperature.
- status must be open, pending, or closed.
- value and threshold must be numeric and within the documented synthetic test range 0..100.

## Threshold behavior
For each valid row, value > threshold is labeled OUT; otherwise WITHIN. OUT is a threshold result, not a data-quality rejection.

## Important limitation
The supplied data dictionary calls values fictional practice values and does not specify physical units or real-world operating limits. The 0..100 range is an explicit test assumption used only to demonstrate out-of-range validation; it is not an engineering specification.
