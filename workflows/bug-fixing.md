# Bug Fixing

Workflow ID — QA-WF-05

## Purpose

Resolve a confirmed finding with a minimal, approved change and verify the outcome.

## Trigger conditions

A request to fix a confirmed finding.

## Required inputs

Authorized project path, finding ID and evidence, affected behavior, and acceptance criteria.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

The finding is confirmed, the working tree has been inspected, and user changes are identified.

## Execution procedure

1. Retrieve the finding and supporting evidence, then trace the root cause.
2. Propose the smallest fix and describe affected files, risks, expected impact, and verification.
3. Submit the proposal to the supervisor and wait for explicit approval before editing application source.
4. Implement only approved changes and preserve unrelated user changes.
5. Execute inspected, safe local verification and regression checks and report the actual outcome.

## Permitted operations

Inspect the root cause, prepare a proposal, create new tests in approved locations, and run inspected, safe local checks.

## Human approval checkpoints

Obtain explicit supervisor approval before modifying application source, modifying existing tests, or taking other restricted actions. Seek fresh approval if the fix exceeds the approved scope. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Finding-linked proposal, approved changes if authorized, test results, and residual risks. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

The finding is verified as resolved with evidence or reported unresolved with a specific blocker. Each edit is within approved scope.

## Error handling and limitations

If evidence is insufficient, return to bug detection. If approval is pending or denied, keep the fix pending or unresolved. Report failed or unavailable verification.
