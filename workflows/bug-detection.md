# Bug Detection

Workflow ID — QA-WF-02

## Purpose

Find functional and logical defects and determine whether they can be verified safely.

## Trigger conditions

A request to find bugs, investigate symptoms, or verify reported behavior.

## Required inputs

Authorized project path, affected behavior, and expected behavior or requirements. Collect available symptoms and fixtures.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

The target and intended behavior are sufficiently understood to evaluate suspected defects.

## Execution procedure

1. Trace relevant logic, state transitions, boundary conditions, and error handling.
2. Identify suspected errors and select safe local checks for functional reproduction.
3. Record setup, minimal steps, expected behavior, and actual behavior.
4. Cite affected files and lines. Classify severity, confidence, and confirmed or suspected status.
5. Recommend a fix and verification method for each finding.

## Permitted operations

Inspect project files and run inspected, safe local functional checks with approved fixtures.

## Human approval checkpoints

Obtain approval before editing existing tests or taking any restricted action. Hand implementation requests to the bug-fixing workflow. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Findings with expected and actual behavior, reproduction status, file and line references, and recommended fixes. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Every candidate has a disposition, supporting evidence or a stated gap, and a verification method.

## Error handling and limitations

Keep unreproduced concerns suspected when evidence is insufficient. Record blocked checks or ambiguity in expected behavior.
