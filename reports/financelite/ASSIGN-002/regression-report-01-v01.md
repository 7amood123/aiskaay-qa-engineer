# FinanceLite Regression Report

## Report metadata

- **Report ID** — ASSIGN-002-regression-report-01
- **Report title** — FinanceLite Regression Report
- **Employee** — AISKAAY QA Engineer (AIS-QA-001)
- **Target** — FinanceLite
- **Scope** — Eight approved ASSIGN-001 fixes and local regression verification
- **Date** — 2026-12-01
- **Workflows** — Bug Fixing (QA-WF-05) and Regression Testing (QA-WF-06)
- **Execution status** — Completed
- **Version** — v01

## Changes under review

The five application files and six newly added test methods are identified in the [fix report](fix-report-01-v01.md). Both runs used the same workspace and Python 3.10.0 with bytecode writing disabled. There is no committed comparison revision. Pre-edit file hashes identify the inspected baseline.

## Affected functionality

Password registration and verification, ledger ownership and ID uniqueness, transaction validation, date filtering, currency-separated totals, balance, savings rate and CLI output.

## Available baseline results

`python -B -m unittest discover -s tests -v` in FinanceLite exited 1. Of 27 methods, 19 passed, 7 failed assertions, and 1 errored with 2 subtest errors. None were skipped. The 11 original baseline methods passed. Eight of the 16 ASSIGN-001 methods passed. The full pre-fix method-level pass rate was 70.4%. The CLI exited 0 and printed USD 2,532.40 for the balance.

## Current test results

- Focused run — `python -B -m unittest -v tests.test_audit_assign_001 tests.test_regression_assign_002` exited 0 with 22 of 22 passed and no skips.
- Full run — `python -B -m unittest discover -s tests -v` exited 0 with 33 of 33 passed, no failures, errors or skips. The 27 comparable methods all passed, and all six new methods passed.
- CLI — `python -B main.py` exited 0 and printed USD 2,367.60 balance and 96.6% savings rate. A separate test verified N/A formatting when the calculation returns None.
- Scope check — File-hash comparison found the expected five changed source files and one new test file in FinanceLite. Existing tests, requirements, instructions, workflows and ASSIGN-001 reports matched their pre-edit hashes.

## Newly introduced failures

None observed.

## Resolved failures

Seven failing assertions passed after the fixes, covering balance, end-date and single-day filtering, mixed-currency totals, cross-owner duplicate IDs, and rejection of negative amounts at registration and update. The zero-income method passed both formerly errored subcases.

## Unchanged failures

None.

## Regression findings

- **F01** — New account record and authentication assertions passed. Prior verification was source inspection.
- **F02** — New owner-only update and state-preservation assertions passed. Prior verification was source inspection.
- **F03** — Existing mixed-currency totals and new currency-specific derived metrics passed.
- **F04** — Existing expense subtraction, new expense-only balance and CLI balance passed.
- **F05** — Existing cross-owner and new same-owner duplicate checks passed.
- **F06** — Existing creation and update validation checks passed.
- **F07** — Existing date boundary and range-order checks passed.
- **F08** — Existing zero-income subcases and new unmatched-currency and CLI-display checks passed.

All six new methods were first run after the fixes, so they have no executable pre-fix comparison.

## Limitations

Verification was local on Python 3.10.0. Security checks covered password representation, credential verification and the documented ledger caller boundary. Line and branch coverage and performance were not measured. No regression cases remain pending within the assignment.

## Release recommendation

The ASSIGN-001 release hold can be lifted for the verified local scope. All eight fixes have passing verification and no regressions were observed.
