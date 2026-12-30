import sys, csv, tempfile, importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("sensor_logic_tester", sys.argv[1])
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
base={"sample_id":"TEST-001","timestamp":"2026-01-01T08:00:00Z","sensor":"voltage","value":"42","threshold":"60","status":"open"}
cases=[]
# T01 normal input
cases.append(("T01","Normal input",base.copy(),[], "Accepted; value 42 <= threshold 60"))
# T02 missing sample identifier (missing sample data)
r=base.copy(); r["sample_id"]=""
cases.append(("T02","Missing sample field",r,["missing_sample_id"],"Rejected because sample_id is blank"))
# T03 out-of-range synthetic value (documented 0..100 test constraint)
r=base.copy(); r["sample_id"]="TEST-003"; r["value"]="105"
cases.append(("T03","Out-of-range value",r,["value_out_of_range_0_to_100"],"Rejected because value 105 is outside 0..100"))
ok=True
for tid,name,row,expected_errors,observed in cases:
    actual=mod.validate_row(row)
    passed=(actual==expected_errors)
    print(f"{tid} | {name} | expected={expected_errors or 'accepted'} | observed={actual or 'accepted'} | {'PASS' if passed else 'FAIL'} | {observed}")
    ok=ok and passed
sys.exit(0 if ok else 1)
