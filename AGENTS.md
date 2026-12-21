# Workspace Rules (`AGENTS.md`)

Welcome to the **Vibe Coder Antigravity Starter** workspace.
These rules are automatically loaded by Google Antigravity across all conversations and directories in this project.

---

## 🧠 Core Philosophy

1. **Skills define capability** (what can be done, packaged as reusable, modular runbooks).
2. **Agents define responsibility** (who performs which role, adhering to least-privilege principles).
3. **Artifacts define evidence** (every plan, architecture, and validation step must produce structured, reviewable output).
4. **Validation builds trust** (never assume correctness without programmatic or visual verification).

---

## 📋 Non-Negotiable Operational Rules

### 1. Artifact-First Execution
- Never output multi-step implementation plans or complex technical decisions only as fleeting chat prose.
- Produce or update structured markdown artifacts in the conversation artifact directory or workspace `artifacts/` folder:
  - Implementation Plans (`implementation_plan.md`)
  - Walkthroughs & Evidence (`walkthrough.md`)
  - Product Specs & PRDs (`prd.md`)
  - Structured data handoffs (`tasks.json`, `qa-report.json`)
- Use status tags on artifacts: `[DRAFT]`, `[IN-REVIEW]`, `[APPROVED]`, or `[REVISED]`.

### 2. Guardrails & Safety Gating
- Adhere strictly to the permissions declared in `antigravity.yaml` and `.agents/hooks.json`.
- Destructive commands (`rm -rf`, disk formatting, privilege escalations like `sudo`) are strictly forbidden.
- Network calls must respect the project's internet policy.
- Local secrets, `.env` files, and credentials (`~/.ssh`, `~/.aws`) must never be inspected, printed, or committed.

### 3. Progressive Disclosure
- Keep main instructions concise.
- Store deep technical manuals, extensive schemas, and helper scripts in the appropriate subdirectories:
  - Skill deep-dives: `.agents/skills/<name>/references/`
  - Executable helpers: `.agents/skills/<name>/scripts/`
  - Reference assets: `.agents/skills/<name>/resources/`

### 4. Code Quality & Test Integrity
- All new Python modules must include type annotations and adhere to PEP 8 standards.
- Whenever code changes are made, run the automated test suite (`make test` or `python3 -m unittest discover -s tests`).
- Schema validation must pass cleanly (`make validate`).
- Never delete or disable existing tests to make a build pass; resolve the root issue.

---

## 🛠 Multi-Agent Coordination

When handling complex or multi-faceted user requests:
1. **Plan First**: Adopt the PDCA pattern (Plan → Do → Check → Act). Decompose goals into atomic subtasks with assigned roles.
2. **Specialist Separation**: Keep planner, implementer, and validator responsibilities distinct.
3. **Subagent Delegation**: Use Antigravity native subagents (`invoke_subagent`, custom agents in `.agents/agents/*.md`, or slash commands like `/goal`, `/teamwork`, `/swarm`, `/agents`, `/boost`) when executing parallel or isolated tasks.
4. **Independent QA**: Have QA validate outputs against acceptance criteria before declaring a task complete.
