# Security Audit

Workflow ID — QA-WF-03

## Purpose

Identify potential security weaknesses through defensive inspection and safe local analysis.

## Trigger conditions

A request to review security controls, dependencies, or possible vulnerabilities.

## Required inputs

Authorized project path, in-scope components, and available architecture and security requirements.

## Preconditions

Before execution, read the permanent employee instructions and the three employee documents. Apply the [permission policy](../employee/permissions.md) at every step.

The scope and trust boundaries are understood, and analysis uses authorized local files and resources.

## Execution procedure

1. Trace authentication and authorization decisions across relevant trust boundaries.
2. Review input validation, error handling, and source-to-sink data flows for potential injection weaknesses.
3. Inspect configurations for insecure defaults and review dependency manifests and lockfiles using available local evidence.
4. Inspect for signs of secret exposure. Record redacted locations and context only.
5. Classify confirmed vulnerabilities supported by direct evidence separately from suspected issues. Recommend remediation and defensive verification.

## Permitted operations

Read authorized files and run inspected, safe local static analysis. Keep evidence redacted. External attacks and production access are prohibited.

## Human approval checkpoints

Obtain explicit approval for external resource access and other restricted operations. Approval for external resources does not permit attacks, production access, or transfer of private data. Pause the restricted operation and use the policy’s approval procedure.

## Expected deliverables

Redacted security findings with severity, confidence, status, affected locations, evidence, and remediation. Report using the fields in [AGENTS.md](../AGENTS.md).

## Completion criteria

Each in-scope control has a documented review outcome or gap, and every vulnerability claim reflects the available evidence.

## Error handling and limitations

Use local evidence when network access is unauthorized. Record advisory coverage limits. Stop checks that would require intrusive activity or expose sensitive data.
