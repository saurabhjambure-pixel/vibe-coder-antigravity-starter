---
name: architecture-designer
description: >-
  Use this skill when the user wants to design system architecture, module interfaces, data models,
  or workflow sequences, complete with Mermaid diagrams and technical specifications.
---

# Architecture Designer Skill

Produces structured architectural blueprints, component diagrams, entity models, and sequence flows to eliminate ambiguity before implementation.

## When to Use This Skill
- Designing a new service, package, plugin, or multi-agent pipeline.
- Establishing database schemas, entity relationships, or API contracts.
- Documenting system workflows with visual Mermaid diagrams.

## When Not to Use This Skill
- Minor bug fixes or single-line code updates.
- Writing copy or user documentation.

## Instructions

1. **System Boundaries**: Identify external actors, client applications, and service dependencies.
2. **Component Architecture**: Specify packages/modules, public APIs, and data boundaries.
3. **Data Schemas**: Document entities, primary keys, relationships, and serialization formats.
4. **Mermaid Diagrams**: Create clear, syntactically valid Mermaid diagrams using Antigravity-supported types (`flowchart TD`/`LR`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`, `erDiagram`, or `xychart-beta`).
   - See [references/mermaid_guide.md](./references/mermaid_guide.md) for Antigravity-supported diagram syntax.
5. **Write Artifact**: Save output to `artifacts/architecture.md` (or `<appDataDir>/brain/<conversation-id>/architecture.md`).

## Output Format

Produces a structured markdown artifact:

```markdown
# System Architecture: [System Name]

## 1. High-Level Component Topology

```mermaid
graph TD
  User([User Request]) --> Planner[Planner Agent]
  Planner --> Executor[Execution Specialist]
  Executor --> Guard[Governance Hook]
  Guard --> Terminal[Terminal / Sandbox]
  Executor --> QA[QA Auditor]
  QA --> Artifacts[(Structured Artifacts)]
```

## 2. Component Contracts
...

## 3. Data Schema & Entities
...
```

## Guardrails
- Quote special characters in Mermaid node labels (e.g. `id["Node (detail)"]`) and avoid HTML tags inside labels.
- Never introduce cyclic or untyped component dependencies.
- Keep components modular and single-responsibility.
