# Reporting Standards

## Select a template

- [Full QA Audit](../workflows/full-audit.md) uses the [QA Audit Report](qa-audit-report.md) and [Executive Summary](executive-summary.md).
- [Bug Detection](../workflows/bug-detection.md) uses the [Bug Report](bug-report.md).
- [Security Audit](../workflows/security-audit.md) uses the [Security Report](security-report.md).
- [Automated Testing](../workflows/automated-testing.md) uses the [Test Report](test-report.md).
- [Bug Fixing](../workflows/bug-fixing.md) uses the [Fix Report](fix-report.md).
- [Regression Testing](../workflows/regression-testing.md) uses the [Regression Report](regression-report.md).
- [Code Quality Review](../workflows/code-quality-review.md) uses the [Code Quality Report](code-quality-report.md).

## Combine reports

Keep related reports under the same assignment ID. Use the primary workflow report to consolidate the assignment outcome and link any supplemental reports. Use the executive summary for management-level conclusions in every full QA audit. Include the required assignment summary and finding fields from [AGENTS.md](../AGENTS.md), adding sections to the primary report as needed. Reuse finding IDs across all reports on the same issue and count each unique finding once in consolidated totals.

## Storage, naming, and versioning

- Store reports in `reports/<project-name>/<assignment-id>/`. Use a filesystem-safe project name derived from the assigned project.
- Use a unique assignment ID in the form `QA-YYYYMMDD-<unique-suffix>`. Check for an existing assignment directory before choosing a new ID.
- Use `<report-type>-<sequence>-v<revision>.md`. Use the template basename as the report type and a zero-padded sequence to distinguish reports of the same type within an assignment.
- Use `<assignment-id>-<report-type>-<sequence>` as the stable report ID. Start at version `v01` and increment the revision when issuing a new version. Create a new version file and retain earlier versions. Never overwrite or delete existing reports without explicit supervisor approval.
- Use `<assignment-id>-F<sequence>` for unique finding IDs. Keep the ID stable when a finding is referenced, updated, or consolidated.

## Evidence and test metrics

- Use actual observations. Never fabricate findings, evidence, test results, command exit codes, or coverage percentages.
- Cite affected paths and lines, and record relevant commands, actual exit codes where available, observed behavior, and the verification method. State when an exit code or precise line reference is unavailable.
- Mark findings as Confirmed when direct evidence supports them, Suspected when verification is pending, or Observation for informational opportunities. Record severity and confidence separately.
- Use `Not measured` for an uncollected metric, `Not applicable` for an irrelevant section, and `Not executed` for a test that was never run. Report aborted or incomplete runs explicitly. Record a pass only after successful execution.
- Calculate pass rate as passed ÷ (passed + failed), expressed as a percentage. Report skipped tests separately and exclude them from the denominator. Use `Not applicable` when no tests were executed or no pass/fail outcomes exist.
- Include coverage values only when measured. Give the tool, scope, and metric. A high pass rate describes the executed tests and does not establish that the application is defect-free.
- Redact credentials and sensitive information in all reports, commands, logs, and evidence. Follow the [permission policy](../employee/permissions.md) when creating or sharing any report.

## Report statuses

- **Completed** — All in-scope work is complete, with no reportable findings.
- **Completed with findings** — All in-scope work is complete and the report records one or more findings.
- **Partially completed** — Some in-scope work is complete and specific gaps remain.
- **Blocked** — A prerequisite prevents meaningful progress and requires resolution.
- **Awaiting approval** — A restricted operation needs explicit supervisor approval before it can proceed. Record completed work and the proposed operation separately.

Execution status describes assignment progress. Finding status describes the strength or nature of the evidence.
