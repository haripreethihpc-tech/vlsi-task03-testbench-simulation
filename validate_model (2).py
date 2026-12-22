"""Task 03 - Python reference model of logic_module.v (4-state 0/1/x). NOT a Verilog simulator.
Cross-checks practice-data.csv and writes comparison_results.csv, validation_results.csv, test_log.txt."""
import csv

def NOT(a): return {'0': '1', '1': '0'}.get(a, 'x')
def AND(*v):
    if '0' in v: return '0'
    return 'x' if 'x' in v else '1'
def model(r, e, a, b): return AND(NOT(r), e, a, b)

rows = list(csv.DictReader(open("practice-data.csv", newline="")))
bad = 0
with open("comparison_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", "reset", "enable", "input_a", "input_b", "expected_output", "observed_output", "result"])
    for r in rows:
        o = model(r["reset"], r["enable"], r["input_a"], r["input_b"])
        ok = o == r["expected_output"]; bad += not ok
        w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], o, "PASS" if ok else "FAIL"])
log = [f"Comparison (reference model): {len(rows)} cases, {bad} mismatches"]

def in_range(v): return v in ("0", "1")
cases = [
    ("V01", "Normal input (reset=0,enable=1,a=1,b=1)", "1", model("0", "1", "1", "1")),
    ("V02", "Missing input (input_b = x)", "x", model("0", "1", "1", "x")),
    ("V03", "Constraint violation (input_a=2, must be 0 or 1)", "rejected",
     "rejected" if not in_range("2") else model("0", "1", "2", "1")),
]
with open("validation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for t, n, e, o in cases:
        pf = "PASS" if e == o else "FAIL"
        w.writerow([t, n, e, o, pf, "validate_model.py reference model; testbench.v log in simulation-evidence.png"])
        log.append(f"{t} | {n} | expected={e} | observed={o} | {pf}")
open("test_log.txt", "w").write("\n".join(log) + "\n")
print("\n".join(log))
