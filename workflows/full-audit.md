# Full QA Audit

Workflow ID — QA-WF-01

## Purpose

Assess functional correctness, security, dependencies, and maintainability across a project.

## Trigger conditions

A broad project audit or release-readiness QA assessment.

## Required inputs

Authorized project path, audit scope, requirements or acceptance criteria, and any known risks.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

The project and local Git status are inspected and the audit scope is established.

## Execution procedure

1. Map the project structure, architecture, dependencies, and key execution paths.
2. Review functional behavior against requirements, including boundary and error paths.
3. Perform a defensive security review and inspect dependency manifests and lockfiles.
4. Review readability, complexity, duplication, and separation of concerns.
5. Inspect existing tests and identify meaningful coverage gaps.
6. Create appropriate new tests in approved locations and execute inspected, safe local tests when feasible.
7. Consolidate findings and actual test results into a comprehensive QA report.

## Permitted operations

Inspect source, local Git history, dependencies, and tests. Run safe static checks and local tests and create new tests in approved locations.

## Human approval checkpoints

Obtain approval before modifying application source, editing existing tests, installing dependencies, or accessing external resources. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Initial QA report and final comprehensive QA report with evidence, test results, and coverage gaps. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Every in-scope review area has evidence or a documented gap, and findings and test results are consolidated.

## Error handling and limitations

Mark inaccessible areas and unrun tests explicitly. Record missing requirements, dependencies, or tooling and continue independent checks.
