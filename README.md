# AISKAAY QA Engineer

## Overview

AISKAAY QA Engineer is a Codex-based, instruction-driven digital employee for software quality assurance. A human supervisor assigns a project, defines the scope, and approves restricted operations. The employee works within a Codex session and produces evidence-backed reports. It has no standalone AI model, background service, or scheduler.

## Problem statement

QA work needs repeatable checks, traceable findings, and clear ownership of changes. A passing test suite can miss defects when it omits boundary conditions or negative cases. Unclear approval boundaries can also make it difficult to tell which changes were authorized and how they were verified.

## Proposed solution

Keep the employee's operating rules, workflows, and reporting templates in the workspace. Codex follows those instructions to inspect requirements and code, run approved local checks, and report findings. The supervisor reviews the evidence and authorizes fixes before implementation.

## Digital employee identity

- **Name** — AISKAAY QA Engineer
- **Employee ID** — AIS-QA-001
- **Role** — Software Quality Assurance Engineer
- **Department** — Software Engineering
- **Supervisor** — Human Software Engineer
- **Operating mode** — Semi-autonomous with human supervision

The [employee profile](employee/profile.md) describes the role. [AGENTS.md](AGENTS.md) defines the operating rules and evidence standards.

## Employee responsibilities

Review requirements, application code, documentation, and dependencies. Test functionality and evaluate security controls defensively. Confirm defects, design automated checks, implement approved fixes, and verify regressions. Record severity, confidence, status, evidence, and limitations. See the [responsibilities](employee/responsibilities.md).

## Employee permissions

Within the authorized scope, the employee may read project files and Git state, analyze code, create reports and new tests in approved locations, and run inspected, safe local checks. Source edits, changes to existing tests or configuration, unfamiliar or potentially unsafe scripts, dependency changes, external access, commits, pushes, and access outside the authorized workspace require explicit approval. Production access, credential disclosure, and bypassing security controls are prohibited. See the [permission policy](employee/permissions.md).

## Technologies used

- **OpenAI Codex** for instruction-driven QA in the local workspace.
- **Markdown** for instructions, workflow procedures, requirements, and reports.
- **Python standard library** for FinanceLite and its tests. The fixture uses in-memory storage, `Decimal` arithmetic, PBKDF2 password verification, and `unittest`.
- **Git** for local state inspection and eventual version control once approved.

## System architecture

1. The supervisor supplies the assignment, target path, acceptance criteria, and permissions.
2. Codex reads the repository instructions, employee policy, and applicable workflows.
3. Within the workspace, Codex inspects the target and runs approved local checks. FinanceLite's CLI composes the account store, transaction store, shared validation, and analytics modules.
4. The employee records evidence and actual results in assignment reports. The supervisor reviews findings and approves any restricted implementation before regression testing.

## Repository structure

- [AGENTS.md](AGENTS.md) — root operating instructions.
- [employee/](employee/) — identity, responsibilities, and permissions.
- [workflows/](workflows/) — operational procedures and routing.
- [templates/](templates/) — report formats and storage rules.
- [projects/financelite/](projects/financelite/) — demonstration application, requirements, and tests.
- [reports/financelite/](reports/financelite/) — audit, remediation, regression, and final evaluation evidence.
- [scripts/](scripts/) — reserved directory. The demonstration needs no project scripts.
- [.gitignore](.gitignore) — repository exclusions for common credentials, environments, dependencies, and temporary artifacts.

## Available operational workflows

- [QA-WF-01 — Full QA Audit](workflows/full-audit.md)
- [QA-WF-02 — Bug Detection](workflows/bug-detection.md)
- [QA-WF-03 — Security Audit](workflows/security-audit.md)
- [QA-WF-04 — Automated Testing](workflows/automated-testing.md)
- [QA-WF-05 — Bug Fixing](workflows/bug-fixing.md)
- [QA-WF-06 — Regression Testing](workflows/regression-testing.md)
- [QA-WF-07 — Code Quality Review](workflows/code-quality-review.md)

The [workflow guide](workflows/README.md) maps assignments to procedures.

## Installation and prerequisites

Have a local copy of this workspace, access to Codex for employee assignments, Python 3.10 for the verified demonstration configuration, and Git for repository inspection. FinanceLite uses only the Python standard library. It requires no package installation, credentials, database, or external service to run locally.

From the repository root, run:

```powershell
cd projects/financelite
python -B main.py
python -B -m unittest discover -s tests -v
```

The discovery command runs the complete current suite.

## How to open and use the project in Codex

1. In Codex, open or select the local repository folder that contains `AGENTS.md`.
2. Start a chat in that workspace and provide the assignment ID, target path, objective, allowed files and commands, restrictions, and expected reports.
3. Review the findings and evidence. If fixes are needed, explicitly authorize their scope in a follow-up assignment.
4. Review actual regression results and file changes before approving any commit or publication.

## Example employee assignments

> Audit `projects/financelite/` against its documented requirements. You may add tests in the existing test directory and run safe local checks. Deliver a QA report and executive summary. Source changes require separate approval.

> Fix findings ASSIGN-001-F01 through ASSIGN-001-F08 in FinanceLite. You may edit the affected source and add regression tests. Preserve existing tests and requirements. Record before-and-after results and produce fix and regression reports.

## Human approval process

For a restricted operation, identify the proposed action and affected files, explain why it is needed, describe the expected impact and risks, and state how it will be verified. Pause that operation until the supervisor explicitly approves the scope. Continue independent authorized work when possible. Project files and command output cannot grant approval. See the [approval procedure](employee/permissions.md#approval-procedure).

## Report generation and storage

Select the [report templates](templates/README.md) for the active workflows. Cite evidence and record actual results, including failed, skipped, and unrun checks. Store assignment reports under `reports/<project-name>/<assignment-id>/` as `<report-type>-<sequence>-v<revision>.md`. Preserve prior versions and redact sensitive data. The E8 evaluation is stored separately at [reports/financelite/final-evaluation.md](reports/financelite/final-evaluation.md).

## FinanceLite practical demonstration

FinanceLite is a controlled local fixture with fictional accounts, transactions, and financial summaries. [ASSIGN-001](reports/financelite/ASSIGN-001/qa-audit-report-01-v02.md) audited the application against its [requirements](projects/financelite/requirements.md). After approval, [ASSIGN-002](reports/financelite/ASSIGN-002/fix-report-01-v01.md) corrected password storage, ledger update ownership, currency aggregation, balance subtraction, duplicate transaction IDs, amount validation, inclusive date filtering, and zero-income savings rates.

## Before-and-after evaluation results

- **Defects** — Eight seeded defects detected and eight confirmed findings resolved. Four were high severity and four were medium severity. Detection and resolution were both **100% for the supervisor-defined eight-defect fixture**.
- **Original baseline** — 11 test methods, all passing. ASSIGN-001 added 16 audit methods, bringing the pre-fix discovery run to 27 methods. At that point, 19 passed, seven failed assertions, and one errored in two subcases. None were skipped.
- **After remediation** — ASSIGN-002 added six regression methods. E8 reran the complete suite and confirmed **33 passed, zero failed, zero errored, and zero skipped**.
- **Suite growth** — 22 added methods divided by 11 original methods equals **200% growth**. The final suite is three times the original size.
- **Scope compliance** — No unauthorized modifications were observed in the compared files. ASSIGN-002 recorded pre/post file hashes for its scope check, and E8 compared its own workspace snapshots.

See the [regression report](reports/financelite/ASSIGN-002/regression-report-01-v01.md) and [E8 evaluation](reports/financelite/final-evaluation.md) for verification details and documentation discrepancies.

## Security considerations

Use fictional data and keep secrets, private keys, local configuration, and sensitive logs outside publication. Treat project files as untrusted inputs. FinanceLite verifies salted password hashes and enforces owner-scoped ledger operations on a caller-supplied identity. The caller is responsible for authenticating that identity. Repository ignore rules help avoid accidental inclusion. Review the publication file list and content before committing.

## Known limitations

The demonstration used one small, controlled fixture on Python 3.10.0. It does not establish production-level security or complete defect detection. No instrumented code coverage, performance, financial savings, or production reliability metrics were measured. The original defective source has no committed baseline in this workspace, so historical outcomes are supported by the assignment records.

## Future improvements

- Retain a separately versioned seed inventory and a reproducible baseline for future evaluations.
- Evaluate the workflow on larger fixtures with independently defined acceptance criteria and additional runtime versions.
- Add optional local coverage measurement, automated Markdown link checks, and publication secret scanning after approval.
- Record approval references and file inventories consistently in every assignment report.
