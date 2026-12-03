import csv, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from policy_engine import classify
bad = 0
for r in csv.DictReader(open(os.path.join(os.path.dirname(__file__), "test_cases.csv"))):
    d = classify(r["customer_message"], float(r["cash_inr"]), bool(int(r["b2b"])), bool(int(r["data_right"])), int(r["credits"]))
    ok = d.action == r["expected_action"] and d.priority == r["expected_priority"]
    bad += not ok; print(("PASS" if ok else "FAIL"), r["id"], d.action, d.priority, "-", r["note"])
print(f"{12-bad}/12 passed"); sys.exit(bad)
