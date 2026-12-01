# Automated Testing

Workflow ID — QA-WF-04

## Purpose

Create repeatable tests for externally observable behavior and report actual results.

## Trigger conditions

A request to write tests, improve coverage, or test a specific module.

## Required inputs

Authorized project path, behavior or acceptance criteria, target modules, and approved test locations.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

Identify the existing framework, conventions, and inspected local runner. Confirm new test locations before writing.

## Execution procedure

1. Review existing coverage and identify critical functions and behaviors.
2. Design normal, edge, boundary, and invalid-input cases from requirements and observable contracts.
3. Use deterministic fixtures and assert outcomes independently of implementation logic.
4. Create new test files in approved locations and inspect runner commands before executing safe local tests.
5. Record actual passes, failures, skips, and unrun cases with their commands and reasons.

## Permitted operations

Inspect coverage and test conventions, create new tests in approved locations, and run inspected, safe local tests.

## Human approval checkpoints

Obtain explicit approval before modifying existing tests, installing dependencies, changing configuration, or running unfamiliar or potentially unsafe scripts. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

New test files or proposed cases, coverage notes, and actual local execution results. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Each authored case has an expected outcome and a recorded run result or execution limitation.

## Error handling and limitations

If the framework or dependencies are unavailable, document the blocker and prepare cases where feasible. Keep unrun tests marked as unrun.
