# Regression Testing

Workflow ID — QA-WF-06

## Purpose

Determine whether a change broke affected behavior using relevant checks and available baselines.

## Trigger conditions

A request to verify a fix, change, or release candidate for regressions.

## Required inputs

Authorized project path, change or diff reference, affected requirements, and baseline results if available.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

Identify the change and inspect the local test runner and existing test configuration.

## Execution procedure

1. Inspect relevant code changes and identify affected functionality and integration paths.
2. Select and execute existing relevant tests using inspected, safe local commands.
3. Add targeted new regression tests in approved locations where coverage is missing.
4. Compare current results with available comparable baseline results and record material differences in conditions.
5. Report regressions, unresolved failures, and current checks without a comparable baseline.

## Permitted operations

Inspect changes and local Git history, create new tests in approved locations, and run inspected, safe local tests.

## Human approval checkpoints

Obtain explicit approval before editing existing tests, installing dependencies, modifying configuration, or taking other restricted actions. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Change-to-test mapping, actual current and available baseline results, and unresolved failures. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Each affected behavior has a test result or documented gap and each comparison identifies its baseline or lack of one.

## Error handling and limitations

Report missing or incomparable baselines and any blocked tests. Never fabricate baseline or current results.
