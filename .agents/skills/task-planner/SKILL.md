---
name: task-planner
description: >-
  Use this skill when the user wants to break down a product goal or complex technical task
  into an ordered, dependency-mapped execution plan with clear subagent roles and required artifacts.
---

# Task Planner Skill

Decompose high-level engineering and product goals into atomic, dependency-aware task breakdowns following the PDCA (Plan-Do-Check-Act) orchestration model.

## When to Use This Skill
- The user provides an ambiguous, multi-step feature request or epic.
- Multiple specialized agent personas (Planner, Implementer, QA) need coordination.
- The project requires an audit trail of decisions and task dependencies.

## When Not to Use This Skill
- Simple, single-file quick fixes or single-command requests.
- When an approved implementation plan is already active and execution is in progress.

## Instructions

1. **Clarify Acceptance Criteria**: Identify the core goal, constraints, and non-negotiables.
2. **Decompose into Atomic Steps**: Break the workflow into 3-7 discrete tasks. Each task must have:
   - Unique ID
   - Responsible Role (matching `.agents/agents/*.md` custom agents such as `planner`, `implementer`, `validator`, or specialized subagent roles)
   - Explicit dependencies (`depends_on: [id]`)
   - Defined target artifact path (e.g., `artifacts/tasks.json` or `artifacts/output.md`)
3. **Map Dependencies & Progress**: Ensure topological ordering so upstream prerequisites complete before downstream dependents, and mirror active checklist state with `update_steps`.
4. **Delegate & Export Artifact**: Write the plan into `artifacts/tasks.json` (or your active artifact directory) following the schema, then dispatch independent subtasks via `invoke_subagent` (or `/teamwork` / `/swarm` for large parallel campaigns; inspect agents via `/agents`).

For advanced orchestration topologies (Pipeline, Broadcast, Validation Loop), see [references/patterns.md](./references/patterns.md).

## Output Format

Outputs must be valid JSON matching `schema/artifacts/tasks.schema.json`:

```json
{
  "status": "APPROVED",
  "version": "1.0",
  "tasks": [
    {
      "id": 1,
      "owner": "Architect",
      "summary": "Design data models and interface contracts",
      "depends_on": [],
      "artifact": "artifacts/spec.json"
    },
    {
      "id": 2,
      "owner": "Developer",
      "summary": "Implement core backend handler",
      "depends_on": [1],
      "artifact": "artifacts/output.json"
    },
    {
      "id": 3,
      "owner": "QA",
      "summary": "Run test suite and verify schema compliance",
      "depends_on": [2],
      "artifact": "artifacts/qa-report.json"
    }
  ]
}
```

## Guardrails
- Never produce tasks with circular dependencies.
- Never assign tasks to unlisted or generic roles.
- Always validate the plan using [scripts/validate_plan.py](./scripts/validate_plan.py).
