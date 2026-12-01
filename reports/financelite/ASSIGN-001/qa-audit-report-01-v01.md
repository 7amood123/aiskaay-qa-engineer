# FinanceLite QA Audit — Initial Report

## Report metadata

- **Report ID** — ASSIGN-001-qa-audit-report-01
- **Employee** — AISKAAY QA Engineer (AIS-QA-001)
- **Target project** — FinanceLite
- **Date** — 2026-12-01
- **Workflow** — Full QA Audit (QA-WF-01)
- **Execution status** — Partially completed
- **Version** — v01

## Executive summary

All 11 baseline tests passed. The local demo displayed USD 2,532.40 as the balance for USD 2,450.00 income and USD 82.40 expenses. The documented formula gives USD 2,367.60. Static review also established two security-related requirement violations.

## Audit objectives, project overview, scope and exclusions

Review the local CLI, in-memory account and ledger stores, input validation, analytics, dependencies, maintainability and tests against the documented requirements. The assignment excludes external access, dependency installation and fixes before explicit approval.

## Files inspected

Read FinanceLite's README, requirements, main.py, every module under app/, and every original test under tests/. Checked the complete file inventory for manifests and lockfiles.

## Commands executed and test execution results

From the workspace, Git status and file inventory completed successfully. The project was already reported within an untracked directory. From FinanceLite, Python 3.10.0 ran `python -B -m unittest discover -s tests -v` (11 passed, zero skipped) and `python -B main.py` (exit 0 with the balance discrepancy above). Targeted functional tests pending.

## Functional findings

Confirmed by source inspection, high confidence. Balance also confirmed by the demo.

- ASSIGN-001-F03 (High) — Currency totals include other currencies when the requested currency exists (app/analytics.py:13–20). Filter before summing and verify with mixed-currency fixtures.
- ASSIGN-001-F04 (High) — Balance adds expenses (app/analytics.py:23–25). Subtract expenses and verify with both positive income and expenses.
- ASSIGN-001-F05 (Medium) — Duplicate IDs are appended (app/transactions.py:24–37). Enforce uniqueness across owners and check that a rejection preserves the ledger.
- ASSIGN-001-F06 (Medium) — Negative amounts pass the shared validator (app/utils.py:5–12). Enforce strict positivity and check registration and updates.
- ASSIGN-001-F07 (Medium) — The upper date bound is exclusive (app/analytics.py:7–10). Include it and verify end-date and single-day cases.
- ASSIGN-001-F08 (Medium) — Zero income reaches division (app/analytics.py:28–30). Return None and verify expense-only and empty inputs.

## Security findings

- ASSIGN-001-F01 (High, Confirmed, high confidence) — Raw passwords are stored directly (app/auth.py:9–21). Account-store exposure could disclose passwords. Use a salted password KDF and verify the stored representation and sign-in behavior after remediation.
- ASSIGN-001-F02 (High, Confirmed, high confidence) — The update path omits the owner predicate used in retrieval (app/transactions.py:39–59). This compromises ledger integrity across owners. Scope update lookup by owner and verify the authorization invariant before release.

## Dependency findings

None. The inspected imports use the standard library. No dependency manifest or lockfile exists in the project inventory.

## Code quality findings

The divergent read and update lookup logic directly contributes to ASSIGN-001-F02. No separate finding counted.

## Test coverage assessment

Not measured. Baseline gaps include boundary dates, mixed currencies, balance with expenses, zero income, amount rejection, global ID uniqueness, credential storage and write authorization.

## Findings by severity

Critical 0, High 4, Medium 4, Low 0, Informational 0.

## Prioritized recommendations

Address the credential and ownership requirements first, then currency totals and balance. Follow with ledger validation, date boundaries and zero-income handling.

## Changes made

Initial report only.

## Unresolved issues and limitations

All findings are open. Targeted runs and the full requirement mapping are pending. External advisory checks are outside scope.

## Final conclusion

The baseline suite passes while the demo and source review establish release-blocking discrepancies. Fix implementation awaits explicit supervisor approval.
