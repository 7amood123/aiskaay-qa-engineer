# FinanceLite Fix Report

## Report metadata

- **Report ID** — ASSIGN-002-fix-report-01
- **Report title** — FinanceLite Fix Report
- **Employee** — AISKAAY QA Engineer (AIS-QA-001)
- **Target** — FinanceLite
- **Scope** — Eight approved ASSIGN-001 fixes and local regression verification
- **Date** — 2026-12-01
- **Workflows** — Bug Fixing (QA-WF-05) and Regression Testing (QA-WF-06)
- **Execution status** — Completed
- **Version** — v01

## Executive summary

All eight approved findings are resolved with local verification. The full suite went from 19 of 27 test methods passing to 33 of 33. See the [regression report](regression-report-01-v01.md) for the comparable results and the [executive summary](executive-summary-01-v01.md) for the release recommendation.

## Associated finding IDs

ASSIGN-001-F01 through ASSIGN-001-F08. Original severity, evidence and impact are recorded in the [final ASSIGN-001 audit](../ASSIGN-001/qa-audit-report-01-v02.md).

## Human approval reference

The Human Supervisor's ASSIGN-002 message explicitly authorized all eight fixes and new verification tests for FinanceLite.

## Approved scope

FinanceLite application source, new tests, safe local verification and this assignment's reports.

## Original defects, confirmed root causes, implemented changes and verification

Application paths are relative to projects/financelite. All eight findings have high confidence in the observed local results. ASSIGN-001 tests are in tests/test_audit_assign_001.py. New tests are in tests/test_regression_assign_002.py.

### ASSIGN-001-F01 — Raw password storage (High, Resolved)

- **Before and root cause** — Registration retained the submitted password directly in the in-memory record.
- **After** — app/auth.py:2–34 uses standard-library PBKDF2-HMAC-SHA256, 600,000 iterations and a fresh 16-byte random salt per registration. Records contain salt, iterations and digest. Authentication recomputes the candidate and uses constant-time digest comparison. A duplicate registration cannot overwrite the stored record.
- **Verification** — The test at tests/test_regression_assign_002.py:18 independently rederived the digests, verified different salts and digests for the same fictional password, and checked successful and unsuccessful authentication. Existing invalid-registration, duplicate-account and unknown-user tests passed. Source inspection verified the random salt call and constant-time comparison. The CLI output contained only the demo identity and financial metrics.

### ASSIGN-001-F02 — Ownership missing from ledger updates (High, Resolved)

- **Before and root cause** — Update matched records by ID before replacement without confirming ownership.
- **After** — app/transactions.py:50–62 requires the requester and owner to match before validating or replacing the record. Unavailable records follow the existing KeyError path.
- **Verification** — The test at tests/test_regression_assign_002.py:53 verified denial, preserved owner state, and successful owner changes to both amount and description. Existing owner retrieval and listing checks also passed.

### ASSIGN-001-F03 — Mixed-currency totals (High, Resolved)

- **Before and root cause** — The presence of the requested currency enabled aggregation of all currencies. The USD fixture returned income 17 and expenses 6 instead of 10 and 4.
- **After** — app/analytics.py:13–22 aggregates only records matching the normalized code in a single pass and retains zero totals for unmatched currencies.
- **Verification** — Audit tests at lines 103–109 passed. The new test at line 70 verified different expected balances and savings rates for USD and EUR, using iterators as input.

### ASSIGN-001-F04 — Balance adds expenses (High, Resolved)

- **Before and root cause** — Addition returned 14 for income 10 and expenses 4.
- **After** — app/analytics.py:25–27 subtracts expenses and returned 6 for that fixture.
- **Verification** — Audit test at line 111 and new expense-only test at line 85 passed. The documented CLI fixture moved from USD 2,532.40 to USD 2,367.60.

### ASSIGN-001-F05 — Duplicate transaction IDs (Medium, Resolved)

- **Before and root cause** — Registration appended a record with an already stored ID.
- **After** — app/transactions.py:24–39 checks for the ID across the ledger before appending and raises ValueError on a duplicate.
- **Verification** — The cross-owner audit check at line 39 and the same-owner new check at line 63 both verified rejection and preserved records.

### ASSIGN-001-F06 — Negative transaction amounts (Medium, Resolved)

- **Before and root cause** — The shared amount validator rejected zero and nonfinite values but accepted finite negatives.
- **After** — app/utils.py:5–12 requires finite, strictly positive amounts. Registration and owner updates both use the validator.
- **Verification** — Audit tests at lines 45–67 verified rejection of negatives, zero, NaN, infinity and malformed values without mutation and acceptance of a valid owner update.

### ASSIGN-001-F07 — Exclusive upper date bound (Medium, Resolved)

- **Before and root cause** — The strict upper comparison excluded records on the end date, and single-day ranges returned empty.
- **After** — app/analytics.py:7–10 includes both dates and still rejects reversed ranges.
- **Verification** — Audit tests at lines 92–101 verified start and end inclusion with outside-range records, same-day inclusion, and reversed-range rejection.

### ASSIGN-001-F08 — Zero-income savings rate raises (Medium, Resolved)

- **Before and root cause** — Savings rate divided by zero for empty and expense-only records.
- **After** — app/analytics.py:30–35 returns None when selected-currency income is zero. main.py:25–27 renders N/A for that value and retains percentage output for defined rates.
- **Verification** — Audit test at line 114 passed for empty and expense-only records. The new checks at lines 70 and 90 verified the unmatched-currency return value, positive-income calculations and CLI formatting for an undefined rate.

## Files modified

- app/auth.py, app/transactions.py, app/utils.py, app/analytics.py and main.py.
- Added tests/test_regression_assign_002.py and the three ASSIGN-002 reports.

## Files inspected

Read the final ASSIGN-001 audit, FinanceLite README and requirements, application modules and all original and audit tests. Consulted the employee instructions, permission policy, workflow procedures and report templates. Reviewed the new test file and modified code before execution.

## Commands executed and regression test results

- Workspace — Read policies and files with Get-Content and rg, inspected Git status, and compared Get-FileHash snapshots. The five listed source files were the only changed files among the inventoried existing paths. Existing project tests, requirements, workflows, employee instructions and ASSIGN-001 reports matched their pre-edit hashes.
- FinanceLite — Python 3.10.0. Pre-fix `python -B -m unittest discover -s tests -v` exited 1 with 19 passing methods, 7 assertion failures, and 1 method with 2 subtest errors.
- FinanceLite — Post-fix `python -B -m unittest -v tests.test_audit_assign_001 tests.test_regression_assign_002` exited 0 with 22 passing methods. Full discovery then exited 0 with 33 passing methods. No skips.
- FinanceLite — `python -B main.py` exited 0 before and after and printed the balance values reported under F04.

## Remaining risks and limitations

The documented caller supplies the authenticated identity and scoped records. Verification covered the local demo on Python 3.10.0 only. Concurrent ledger operations, load and authentication latency were not benchmarked. Line and branch coverage were not measured. Credential records have no persistent migration because the store lives only for a process lifetime.

## Final resolution status and recommendations

All eight findings are resolved in the verified local scope. There are no unresolved findings, known regression failures or pending approvals for this assignment. The local release gate described in ASSIGN-001 is satisfied.
