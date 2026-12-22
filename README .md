# Task 03 - Simulate Testbench (VLSI Design Internship)
All data is synthetic (fictional practice case). No credentials or personal data.

## Files (repository root)
- practice-data.csv, data-dictionary.csv - original inputs (unchanged)
- working-copy.csv - separate working copy of the input
- logic_module.v - design under test, carried over from Task 02
- testbench.v - DELIVERABLE: self-checking testbench; applies all 16 practice cases and prints expected vs observed with PASS/FAIL
- validate_model.py - Python reference model used to cross-check and produce the result files
- comparison_results.csv - per-case expected vs observed for the 16 practice cases
- validation_results.csv - 3 validation cases (V01 normal, V02 missing input, V03 constraint violation)
- test_log.txt - log from validate_model.py
- simulation-evidence.png - screenshot of the simulator log (EDA Playground, Icarus Verilog)

## Workflow (original -> output)
practice-data.csv -> working-copy.csv -> testbench.v + logic_module.v (simulation) -> simulator log (simulation-evidence.png)
practice-data.csv -> validate_model.py -> comparison_results.csv + validation_results.csv + test_log.txt

## Tools and how to reproduce
- EDA Playground (edaplayground.com), simulator Icarus Verilog.
- Paste logic_module.v in the design pane and testbench.v in the testbench pane, then Run.
- Expected log ends with "Summary: 16 cases, 0 errors" and "ALL TESTBENCH CASES PASSED".
- Cross-check: `python3 validate_model.py` (Python 3, no packages).

## Assumptions
- Combinational design: output_y = (~reset) & enable & input_a & input_b. Reset is active-high and has priority over enable.
- Each case is applied, then 1 time unit is waited before the output is compared using the case-equality operator (!==), so x/z are never treated as 0 or 1.
- Valid input values are 0 or 1 only. Missing (x) or out-of-range values are never silently replaced.

## Validation
| ID | Case | Expected | Observed |
|---|---|---|---|
| V01 | Normal (reset=0, enable=1, a=1, b=1) | 1 | 1 |
| V02 | input_b = x (missing) | x | x |
| V03 | input_a = 2 (violates 0/1) | rejected | rejected |

## Limitations
- The observed values in the CSV files come from the Python reference model of the same equation. The simulator evidence is the log in simulation-evidence.png. Do not treat a case as passed unless that log shows it.
- Purely combinational; no clock, timing or glitch behaviour is simulated.
- Out-of-range values (V03) cannot exist on a 1-bit port; the testbench checks and rejects them before driving the module.
