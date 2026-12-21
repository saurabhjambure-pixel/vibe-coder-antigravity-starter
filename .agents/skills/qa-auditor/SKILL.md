---
name: qa-auditor
description: >-
  Use this skill when the user wants to run automated quality assurance checks,
  execute unit tests, validate schemas, or audit generated code and artifacts for regression risks.
---

# QA Auditor Skill

Performs deterministic validation on code changes, test suites, and generated artifacts to guarantee correctness before delivery.

## When to Use This Skill
- Before concluding a feature implementation or refactoring task.
- Validating that output JSON files conform to their declared JSON schema.
- Verifying regression safety by executing the automated test suite.

## When Not to Use This Skill
- Initial brainstorming or planning phases.
- Modifying business logic (auditing should report findings, not rewrite implementation code).

## Instructions

1. **Locate Target Artifacts & Code**: Identify files modified or generated during the turn.
2. **Execute Test Suite & Schema Validation**: Run `python3 -m unittest discover -s tests` (or `pytest`) and `python3 schema/validate.py --verbose` within the project's `antigravity.yaml` permission policy.
3. **Verify Schemas**: Validate structured outputs against schemas under `schema/artifacts/`.
4. **Generate QA Report**: Produce `artifacts/qa-report.json` with detailed pass/fail status and notes using [scripts/run_audit.py](./scripts/run_audit.py).

## Output Format

Outputs structured JSON matching `schema/artifacts/qa-report.schema.json`:

```json
{
  "status": "PASS",
  "checked_artifact": "artifacts/output.json",
  "issues": [],
  "notes": "All automated tests and schema validations passed with zero regressions."
}
```

## Guardrails
- Never mark a report as `PASS` if any automated test or schema check fails or could not be executed.
- Report only file paths, symbols, and command results directly observed in tool output.
- Explicitly log failure traces and failing assertion messages in the `issues` array.
- Run tests in standard sandboxed environment first.
