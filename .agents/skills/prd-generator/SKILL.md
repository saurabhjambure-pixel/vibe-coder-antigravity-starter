---
name: prd-generator
description: >-
  Use this skill when the user wants to convert an initial product idea, vibe prompt, or feature request
  into an actionable, structured Product Requirements Document (PRD) with user stories, technical constraints, and testable acceptance criteria.
---

# PRD Generator Skill

Helps Product Managers and Vibe Coders transform unstructured product concepts into clear, structured specifications that engineering agents can implement without guesswork.

## When to Use This Skill
- The user describes a new app concept or product feature in conversational language.
- The project needs an authoritative spec document before coding starts.
- Alignment is needed on target user personas, core flows, and edge cases.

## When Not to Use This Skill
- Routine bug fixes or single-function refactoring tasks.
- When an agreed-upon PRD already exists and development is underway.

## Instructions

1. **Problem Framing**: Articulate the core user problem and target audience persona.
2. **Value Proposition & Success Metrics**: Define the primary outcomes (KPIs or quantifiable success conditions).
3. **User Journeys & Functional Requirements**:
   - Must Have (P0)
   - Should Have (P1)
   - Out of Scope (Explicit boundaries)
4. **Data Models & Technical Constraints**: Define expected data inputs, storage needs, and third-party APIs.
5. **Acceptance Criteria**: Express criteria in Gherkin syntax (`Given/When/Then`) to enable automated testing by downstream agents.
6. **Generate Artifact**: Tag the document `[DRAFT]`, `[IN-REVIEW]`, `[APPROVED]`, or `[REVISED]` and output to `artifacts/prd.md` (or `<appDataDir>/brain/<conversation-id>/prd.md`) following [references/prd_template.md](./references/prd_template.md).

## Output Format

Produces a structured Markdown document (`artifacts/prd.md`):

```markdown
# Product Requirements Document: [Product Name]

> Status: [DRAFT | IN-REVIEW | APPROVED]  
> Author: [Owner]  
> Date: [YYYY-MM-DD]  

## 1. Executive Summary & Problem Statement
...

## 2. Target Personas & Use Cases
...

## 3. Scope & Feature Prioritization (MoSCoW)
...

## 4. Acceptance Criteria (Given/When/Then)
...
```

## Guardrails
- Never invent business logic or user requirements without flagging assumptions.
- Explicitly document "Out of Scope" to prevent scope creep.
- Every functional requirement must map to at least one testable acceptance criterion.
