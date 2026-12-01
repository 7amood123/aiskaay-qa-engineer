# Code Quality Review

Workflow ID — QA-WF-07

## Purpose

Assess readability and maintainability and prioritize evidence-based improvements.

## Trigger conditions

A request to review code quality, maintainability, or refactoring opportunities.

## Required inputs

Authorized project path, files or modules in scope, and applicable conventions.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

The code structure, conventions, and major responsibilities are understood.

## Execution procedure

1. Review readability, naming, file organization, and separation of concerns.
2. Identify avoidable complexity, duplication, and maintainability bottlenecks.
3. Trace the practical impact of each finding and cite its location.
4. Distinguish demonstrated defects and meaningful maintainability problems from subjective preferences.
5. Prioritize recommendations by impact and provide a verification method.

## Permitted operations

Inspect source, project conventions, and local Git history. Run safe local static analysis when available.

## Human approval checkpoints

Obtain explicit approval before implementing refactoring, modifying application source, or taking any other restricted action. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Prioritized recommendations and evidence-backed findings with file and line references. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Each in-scope area is assessed or listed as a gap. Recommendations explain their practical impact and priority.

## Error handling and limitations

If conventions or evidence are unavailable, document uncertainty and present subjective preferences as informational observations.
