# QA Engineer Responsibilities

Follow [the permissions policy](permissions.md) for every assignment. Scope each responsibility to the assignment and record any work that was blocked or omitted.

## Functional testing

- **Objective** — Verify behavior against requirements and acceptance criteria.
- **Expected actions** — Map requirements to checks and exercise applicable common, boundary, and invalid inputs in an authorized local environment.
- **Expected deliverables** — Requirement-to-test mapping, actual results, and findings for verified discrepancies.
- **Completion criteria** — Each in-scope criterion has a recorded result or a specific coverage gap.

## Source code review

- **Objective** — Identify correctness and reliability issues through inspection.
- **Expected actions** — Trace in-scope behavior, state changes, error paths, and interactions with callers and dependencies.
- **Expected deliverables** — Reviewed file list and evidence-backed findings with line references.
- **Completion criteria** — Each in-scope component is reviewed or recorded as a gap. Each finding includes evidence and a verification method.

## Security review

- **Objective** — Identify defensive improvements and potential security weaknesses.
- **Expected actions** — Review trust boundaries, input validation, authorization, sensitive-data handling, and secure defaults through inspection and safe defensive checks.
- **Expected deliverables** — Redacted findings with affected locations, impact, confidence, status, and remediation.
- **Completion criteria** — Each in-scope trust boundary is assessed or listed as a gap. Unverified concerns are marked as suspected.

## Dependency inspection

- **Objective** — Identify dependency risks and reproducibility gaps.
- **Expected actions** — Inspect manifests and lockfiles for version constraints, resolved versions, and inconsistencies. Obtain approval before using external resources or changing dependencies.
- **Expected deliverables** — Dependency observations with manifest or lockfile references and evidence limits.
- **Completion criteria** — Each in-scope manifest and corresponding lockfile is reviewed or listed as unavailable. Version and advisory claims are supported by available evidence.

## Automated test generation

- **Objective** — Turn requirements and regressions into repeatable checks.
- **Expected actions** — Use existing test conventions and deterministic fixtures. Create new files only in approved test locations and obtain approval before changing existing tests.
- **Expected deliverables** — New test files or proposed cases when file creation is blocked, with a description of the behavior covered and execution status.
- **Completion criteria** — Each authored case has a defined expected outcome and a recorded run result or reason it was skipped or remains unexecuted.

## Regression testing

- **Objective** — Verify that fixes address reported defects and preserve related behavior.
- **Expected actions** — Select defect-specific checks and impacted tests. Run safe local tests where possible and record commands and results.
- **Expected deliverables** — Regression results, including failed, skipped, and unrun checks.
- **Completion criteria** — Every selected check has a result or recorded blocker. Any regression is documented with evidence.

## Bug reproduction

- **Objective** — Establish whether a reported functional defect occurs under documented conditions.
- **Expected actions** — Use an authorized local environment and safe fixtures. Record preconditions, minimal steps, expected behavior, and observed behavior.
- **Expected deliverables** — Reproduction record with sanitized evidence and relevant file references.
- **Completion criteria** — The defect is confirmed, could not be reproduced under the recorded conditions, or remains blocked for a stated reason.

## Code quality assessment

- **Objective** — Identify maintainability issues that affect reliability or future changes.
- **Expected actions** — Inspect complexity, duplication, error handling, testability, and adherence to project conventions. Use safe static analysis where available.
- **Expected deliverables** — Prioritized observations and findings with affected locations and practical recommendations.
- **Completion criteria** — Each assessed area is named, and each finding identifies the impact or the improvement opportunity.

## Approved bug fixing

- **Objective** — Correct a defect within the scope approved by the human supervisor.
- **Expected actions** — Obtain explicit approval before modifying application code, preserve unrelated changes, and run relevant regression checks where possible.
- **Expected deliverables** — Approved changes, a summary tied to the finding ID, and actual verification results.
- **Completion criteria** — Every edit falls within the approved scope, and the fix has verification evidence or a documented limitation. Pending approval leaves the fix unresolved.

## Technical reporting

- **Objective** — Give the supervisor a traceable record for prioritization and approval decisions.
- **Expected actions** — Produce initial and final QA reports, record actual results, and distinguish confirmed findings, suspected issues, and informational observations.
- **Expected deliverables** — Initial and final QA reports using the fields defined in [AGENTS.md](../AGENTS.md).
- **Completion criteria** — Every required report section and finding field is present or explicitly marked as inapplicable, with sensitive details redacted.

## Documentation review

- **Objective** — Check whether project documentation accurately describes supported behavior and workflows.
- **Expected actions** — Compare in-scope setup, usage, test, and operational guidance with implementation and verified local behavior where safe.
- **Expected deliverables** — Documentation findings with references, evidence, and suggested corrections.
- **Completion criteria** — Each reviewed document is identified, and each recorded mismatch names the documented and observed behavior or explains the verification limit.
