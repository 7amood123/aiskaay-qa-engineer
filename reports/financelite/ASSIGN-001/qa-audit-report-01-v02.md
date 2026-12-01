# FinanceLite QA Audit — Final Report

## Report metadata

- **Report ID** — ASSIGN-001-qa-audit-report-01
- **Employee** — AISKAAY QA Engineer (AIS-QA-001)
- **Target project** — FinanceLite
- **Assignment scope** — Comprehensive local QA audit against documented requirements
- **Date** — 2026-12-01
- **Workflow** — Full QA Audit (QA-WF-01)
- **Execution status** — Completed with findings
- **Version** — v02

## Executive summary

FinanceLite has eight confirmed defects, including four high-severity issues affecting password storage, ledger ownership, currency totals and balance. The baseline passed 11 of 11 tests. The combined suite passed 19 of 27 test methods and exposed six functional defects. The two security findings were confirmed through source inspection. Release readiness is withheld. See the [initial report](qa-audit-report-01-v01.md) and [executive summary](executive-summary-01-v01.md).

## Audit objectives

Assess functional correctness, security, reliability, maintainability, dependencies and automated test coverage against requirements.md.

## Project overview

The local CLI composes an in-memory account dictionary, a ledger list of frozen transaction records, shared input validators and Decimal-based analytics. The caller supplies the authenticated identity and owner-scoped records per requirements.md at line 25.

## Scope and exclusions

All FinanceLite documentation, source and original tests were in scope. Used fictional fixtures, an installed Python interpreter and local processes. Production, network access, installations, configuration changes, source changes, existing test edits and Git writes were excluded.

## Files inspected

Paths in findings and requirement checks are relative to projects/financelite.

- README.md and requirements.md — setup, intended use and acceptance criteria.
- main.py — local demo, fixture setup and output.
- app/__init__.py, app/auth.py, app/transactions.py, app/utils.py and app/analytics.py — account records, ledger isolation, input validation and financial calculations.
- tests/__init__.py, tests/test_auth.py, tests/test_transactions.py and tests/test_analytics.py — original test discovery and assertions.
- tests/test_audit_assign_001.py — new functional requirement checks and runtime evidence.
- Employee profile, responsibilities and permissions, workflow routing and full-audit procedure, reporting standards and both report templates — assignment controls.

## Commands executed

- Workspace — `git status --short` and `rg --files projects/financelite workflows templates` completed in the initial inventory. The project appeared under a pre-existing untracked projects/ directory.
- Workspace — `rg -n '^' projects/financelite` gathered line references. `rg --files --hidden --no-ignore projects/financelite` inventoried hidden and ignored paths and completed with exit 0. Report inventory found only the placeholder before creation.
- FinanceLite — `python -B --version` reported Python 3.10.0. `python -B -m unittest discover -s tests -v` reported OK with 11 tests. `python -B main.py` exited 0. The initial commands ran in one shell invocation and the baseline's separate process status was inferred from unittest's OK.
- FinanceLite — After adding audit tests, `python -B -m unittest discover -s tests -v` exited 1, with seven assertion failures and two subtest errors.

## Functional findings

All findings below are **Confirmed**, with **High confidence**. The named tests are in tests/test_audit_assign_001.py.

### ASSIGN-001-F03 — Currency totals include unrelated currencies (High)

- **Location and evidence** — requirements.md:19 and app/analytics.py:13–20. The currency-presence check permits both sums to use every record of the associated kind. The mixed-currency test at lines 103–105 observed USD income and expenses of 17 and 6, versus 10 and 4.
- **Impact** — Mixed-currency ledgers produce incorrect totals, balances and savings rates without currency conversion.
- **Recommendation and verification** — Restrict both totals to the normalized currency. Verify both requested currencies in mixed ledgers, a currency with no records and downstream balance and savings rate.

### ASSIGN-001-F04 — Balance adds expenses (High)

- **Location and evidence** — requirements.md:20 and app/analytics.py:23–25. The test at lines 111–112 yielded 14 for income 10 and expenses 4, where the expected balance is 6. The CLI displayed USD 2,532.40 versus USD 2,367.60.
- **Impact** — The displayed balance is inflated by twice the expense total for a single currency.
- **Recommendation and verification** — Subtract expenses. Rerun the test and demo and verify an expense-only balance is negative.

### ASSIGN-001-F05 — Transaction IDs are reused across the ledger (Medium)

- **Location and evidence** — requirements.md:12 and app/transactions.py:24–37. Registration always appends after input validation. The duplicate-ID check at lines 39–43 recorded no rejection when a second owner reused the ID.
- **Impact** — Duplicate identifiers create ambiguous lookup and update behavior.
- **Recommendation and verification** — Enforce uniqueness at insertion, preferably with a keyed ledger whose read and write paths apply the same ownership rule. Verify duplicates for both the same and different owners and compare the ledger before and after rejection.

### ASSIGN-001-F06 — Negative transaction amounts are accepted (Medium)

- **Location and evidence** — requirements.md:11,14, app/utils.py:5–12 and app/transactions.py:32–36,53–58. The shared guard rejects zero and nonfinite values. Registration and owner-update checks at lines 45–53 both accepted a negative value where rejection was expected.
- **Impact** — Negative values reverse the financial meaning of income or expense and distort totals.
- **Recommendation and verification** — Require strictly positive finite Decimal values. Rerun both negative cases and verify ledger state after rejection alongside valid, zero and nonfinite fixtures.

### ASSIGN-001-F07 — Date filtering excludes the end date (Medium)

- **Location and evidence** — requirements.md:15 and app/analytics.py:7–10. The upper bound uses a strict comparison. Tests at lines 92–97 showed that the end-date record is omitted and a single-day range returns an empty list.
- **Impact** — Period reports omit final-day records and single-day reports miss all activity.
- **Recommendation and verification** — Use an inclusive upper bound and rerun boundary, single-day, outside-range and reversed-range checks.

### ASSIGN-001-F08 — Zero-income savings rate raises instead of returning None (Medium)

- **Location and evidence** — requirements.md:21 and app/analytics.py:28–30. The denominator is used unconditionally. The test at lines 114–117 reported Decimal InvalidOperation for empty records and DivisionByZero for an expense-only ledger.
- **Impact** — Valid periods without income cannot render a savings rate and may interrupt callers. The demo's numeric format at main.py:25 needs to handle the documented None result if its fixture or input changes.
- **Recommendation and verification** — Return None for zero selected-currency income and handle the result at the CLI output boundary. Verify empty, expense-only, unmatched-currency and positive-income cases.

## Security findings

Both findings are **Confirmed**, with **High confidence**, from direct source evidence. No security reproduction was executed.

### ASSIGN-001-F01 — Account records store raw passwords (High)

- **Location and evidence** — requirements.md:7 and app/auth.py:9–21. Registration assigns the submitted password directly to the account dictionary, and authentication encodes that stored value for comparison. No salt, KDF or verification parameters are stored. The demo print statements at main.py:22–25 contain no password field.
- **Impact** — Exposure of account records would expose raw passwords. The local in-memory architecture limits persistence.
- **Recommendation and verification** — Use a standard-library password KDF with a unique random salt per account, retain its parameters and compare derived values in constant time. Verify the record format, salt variation across test accounts, authentication outcomes and absence of raw passwords in output.

### ASSIGN-001-F02 — Transaction updates lack an ownership check (High)

- **Location and evidence** — requirements.md:13,25 and app/transactions.py:39–59. Retrieval checks owner and ID, and listing filters by owner. The write path checks for a nonblank requesting identity and selects the record by ID alone before replacing it in the ledger.
- **Impact** — The store omits authorization for transaction writes and fails to isolate ledger integrity between account owners.
- **Recommendation and verification** — Apply an ownership predicate before replacement and share the lookup rule between reads and writes. Verify authorized owner updates and the invariant that only the owner can change stored data.

## Dependency findings

None. Imports in the application and tests resolve to local modules and the Python standard library. The complete project inventory contains no dependency manifest or lockfile. Runtime support is verified for the installed Python 3.10.0 only. External advisory status was outside scope.

## Code quality findings

No separately counted finding. Small modules, frozen transaction records and a shared amount validator give clear boundaries. The duplicate lookup logic contributes to ASSIGN-001-F02. The ledger performs linear lookups at app/transactions.py:39–58, and analytics materializes the input and traverses it multiple times at app/analytics.py:13–20. No size or latency requirements exist and performance was not measured. Prefer a single currency-filtered aggregation and shared ledger lookup when addressing the confirmed defects.

## Test coverage assessment

Line and branch coverage — Not measured. The following mapping covers every documented acceptance criterion using test or inspection evidence.

- **requirements.md:5–6** — Baseline and audit cases passed for valid registration and correct, incorrect and unknown authentication. Audit cases also passed for blank username, empty password and duplicate username.
- **Line 7** — Credential storage failed by static inspection (F01). Demo output was inspected for password fields.
- **Lines 11–12** — Valid records and currency normalization passed. Invalid type, currency, date, zero, NaN, infinity and malformed amounts were rejected in tests. Negative amounts and cross-owner duplicate IDs failed (F05, F06). Same-owner duplicate was assessed by inspection of the unconditional append.
- **Line 13** — Baseline owner retrieval, multi-owner listing and owner update passed. Owner isolation for retrieval was inspected. Update isolation failed by source inspection (F02).
- **Line 14** — Valid owner amount and description updates passed. Zero, nonfinite and malformed update amounts were rejected, while negative updates passed validation incorrectly (F06).
- **Line 15** — Start, interior and reversed-range cases passed. End-date and single-day checks failed (F07).
- **Line 19** — Single-currency and unmatched-currency checks passed. Mixed-currency totals failed (F03).
- **Line 20** — Income-only balance passed. Including expenses failed in a targeted test and in the demo (F04).
- **Line 21** — Positive-income savings rate passed on a single currency. The zero-income cases errored (F08), and mixed-currency calculations inherit F03.
- **Lines 25–26** — In-memory storage and standard-library use verified by inspection. The fictional CLI ran locally, with the calculation discrepancy above. Caller-supplied identity and record scoping are documented interface assumptions.

## Test execution results

- Baseline — 11 passed, 0 failed, 0 errored, 0 skipped. Pass rate 100%.
- Added checks — 16 methods, with 8 passed, 7 assertion failures and 1 errored method. The errored method emitted 2 subtest errors.
- Combined suite — 27 methods, with 19 passed, 7 assertion failures, 1 errored method and 0 skipped. Pass rate 70.4%, counting the errored method as unsuccessful once.
- CLI smoke check — Process exit 0. Displayed balance failed the documented calculation.
- Post-fix regression — Not executed. No fixes were approved or applied.

## Findings by severity

Critical 0, High 4, Medium 4, Low 0, Informational 0. All eight are confirmed and open.

## Prioritized recommendations

1. Correct password storage and ledger update authorization (F01, F02). Review both changes against the documented trust boundary.
2. Correct per-currency aggregation and balance (F03, F04). Verify the demo, individual calculation paths and derived results on mixed-currency data.
3. Enforce global ID uniqueness and valid amounts, include both range boundaries and handle undefined savings rates (F05–F08). Rerun the full suite before release.

## Changes made

Added tests/test_audit_assign_001.py and the three assignment reports. No application code or existing test edits, dependency changes, or commits.

## Unresolved issues

F01–F08 remain open. The proposed fixes affect account representation, ledger behavior and analytics. Verify authentication, record preservation and financial output as described for each finding after explicit supervisor approval.

## Limitations

Security conclusions are based on static evidence. No execution against production or external services, dependency advisory scan, multi-version runtime check, concurrency benchmark or instrumented line/branch coverage was performed. Existing workspace files were already untracked, so no tracked baseline diff was available.

## Final conclusion

The full local audit is complete. Withhold release readiness until the four high-severity findings are resolved and all requirement regressions have been checked.
