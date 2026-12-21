# Getting Started with the Starter Template

This guide gets you from zero to a working Planner → Specialist → Validator loop in Google Antigravity.

**Time to first result: ~3 minutes.**

---

## Step 1 — Copy the template into your project

Copy the entire `starter-template/` folder into your Antigravity project workspace. Antigravity automatically discovers:
- `AGENTS.md` (Workspace rules)
- `.agents/hooks.json` (Security guard hooks)
- `.agents/skills/` (Modular capabilities)

```text
your-project/
├── AGENTS.md                  ← Workspace rules loaded automatically
├── .agentconfig               ← Permission allow/deny lists
├── .agents/
│   ├── agents/                ← Native custom agents (planner.md, data-agent.md, validator.md)
│   ├── hooks.json             ← Native lifecycle hooks
│   ├── hooks/security_guard.py
│   └── skills/                ← Reusable skills (SKILL.md)
└── artifacts/                 ← Outputs land here
```

---

## Step 2 — Give the Planner a goal

In chat, prompt the agent:

```
Plan this: Build a customer feedback sentiment summarizer dashboard.
```

The `task-planner` skill activates. The Planner decomposes your goal into ordered, dependency-mapped tasks and writes `artifacts/tasks.json`.

---

## Step 3 — Review and execute tasks

Instruct the agent to proceed through the planned tasks. As each specialist works, they produce structured deliverables:
- Architecture & data schemas (`artifacts/architecture.md`)
- Interactive UI prototype (`artifacts/prototype.html`)

---

## Step 4 — Run QA and validation

Prompt the agent:
```
Run QA audit on the artifacts and verify test compliance.
```

The `qa-auditor` skill executes automated checks and writes `artifacts/qa-report.json` with clear pass/fail evidence.

---

## Step 5 — Verify Governance & Hooks

Test that your security guardrails are active:
- Safe commands (`ls`, `git status`, `python -m unittest`) run smoothly.
- Unsafe commands (`sudo`, `rm -rf /`) are blocked by `.agents/hooks.json` before execution.
