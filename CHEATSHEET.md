# 🗺 Antigravity Vibe Coder Cheatsheet

One-page reference for building reliable multi-agent systems with Google Antigravity 2.0.

---

## 🤖 The Core Roles & Subagents

| Role | Responsibility | Say this to trigger |
|---|---|---|
| **Planner** | Breaks your goal into ordered tasks | `Plan this: <your goal>` |
| **Architect** | Designs models, schemas, and Mermaid flows | `Design the architecture and data models for <system>` |
| **Product Lead** | Generates structured PRDs and acceptance criteria | `Create a PRD for <feature or product idea>` |
| **Developer** | Implements logic and interactive UI widgets | `Build an interactive prototype for <component>` |
| **Validator / QA** | Runs tests, verifies schemas, emits audit report | `Run automated QA and verify <deliverable>` |

---

## 🛠 Included Skills & Trigger Phrases

| Skill | Primary Trigger Phrase | Deliverable |
|---|---|---|
| **`task-planner`** | *"Plan this: <goal>"* or *"Break down this task"* | `artifacts/tasks.json` |
| **`prd-generator`** | *"Create a PRD for <feature>"* | `artifacts/prd.md` |
| **`architecture-designer`** | *"Design the system architecture for <system>"* | `artifacts/architecture.md` |
| **`qa-auditor`** | *"Run QA audit and verify tests"* | `artifacts/qa-report.json` |
| **`generative-ui-builder`** | *"Build an interactive dashboard/prototype for <widget>"* | `artifacts/prototype.html` |

---

## ⚡ Slash Commands

Use Antigravity's native chat shortcuts:
- `/goal`: Launch a long-running autonomous task with automatic retry and verification.
- `/teamwork`: Coordinate parallel specialist subagents working together.
- `/swarm`: Orchestrate a multi-agent team on a shared message board.
- `/agents`: Open the Agent Manager to inspect and switch custom agents.
- `/boost`: Deep strategic planning with multi-perspective verification.
- `/grill-me`: Interactive alignment interview to resolve design decisions before coding.
- `/learn`: Persist session fixes or conventions into reusable rules or skills.

---

## 🔄 The Standard PDCA Loop

```
1. Plan   → Planner produces artifacts/tasks.json (with dependencies)
2. Do     → Specialists implement features and interactive artifacts
3. Check  → QA Auditor runs tests and outputs artifacts/qa-report.json
4. Act    → Human reviews deliverables and approves merge/deployment
```

---

## 🛡 Security & Lifecycle Hooks

Antigravity natively runs `.agents/hooks.json` to inspect `run_command` calls before execution:
- Safe commands (`git status`, `python -m unittest`, `make test`) are auto-approved.
- Dangerous commands (`sudo`, `rm -rf /`, `curl | bash`) are blocked by `antigravity.yaml`.

---

## 📁 Key File Locations

```
├── AGENTS.md                  ← Project-wide workspace rules
├── antigravity.yaml           ← Security allow/deny permission policy
├── .agents/
│   ├── agents/                ← Native custom agents (planner.md, implementer.md, validator.md)
│   ├── hooks.json             ← Lifecycle hooks configuration
│   ├── hooks/security_guard.py ← PreToolUse hook adapter
│   └── skills/                ← Modular skills directory
├── artifacts/                 ← Structured runtime outputs (JSON, MD, HTML)
└── schema/                    ← Validation schemas for skills & artifacts
```
