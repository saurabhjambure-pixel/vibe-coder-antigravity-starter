# 🌌 Awesome Antigravity Starter: Multi-Agent & Vibe-Coding Framework

> A battle-tested, structured starter reference for mastering multi-agent workflows in **Google Antigravity**.

[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](Makefile)
[![Antigravity](https://img.shields.io/badge/Antigravity-2.0%20Compatible-blue)](https://antigravity.google)
[![Architecture](https://img.shields.io/badge/architecture-skills%20%7C%20rules%20%7C%20hooks%20%7C%20artifacts-purple)](docs/architecture-guide.md)

I’m a PM learning to vibe code seriously. When experimenting with Antigravity, one realization transformed everything:

> **The model wasn’t the problem. Structure was.**  
> When everything lives in one giant prompt with vague instructions, it works… until it doesn’t.

This repository provides an opinionated, production-grade starter kit embodying the native primitives of Google Antigravity:
- **Workspace Rules (`AGENTS.md`)** for continuous project guidelines
- **Modular Skills (`SKILL.md`)** with progressive disclosure & semantic triggering
- **Native Lifecycle Hooks (`hooks.json`)** for deterministic runtime security & governance
- **Native Subagents & Slash Commands** (`/goal`, `/teamwork`, `/swarm`, `/agents`, `/boost`, `/learn`)
- **First-Class Artifacts & Generative UI** for reviewable, testable outputs

---

## 🧠 The Core Antigravity Mental Model

Instead of writing bigger, messier prompts:

```mermaid
graph LR
  A[Rules: AGENTS.md<br/><i>Continuous Guardrails</i>] --> D[Agent Loop]
  B[Skills: SKILL.md<br/><i>On-Demand Capabilities</i>] --> D
  C[Hooks: hooks.json<br/><i>Pre/Post Tool Enforcement</i>] --> D
  D --> E[Artifacts: Markdown / JSON / HTML<br/><i>Verifiable Evidence</i>]
```

* **Rules define continuous constraints** (what is always true across all turns).
* **Skills define modular capabilities** (what can be done, loaded on-demand semantically).
* **Hooks define active governance** (intercepting tool calls before and after execution).
* **Subagents define scoped roles** (who executes which atomic task).
* **Artifacts produce evidence** (substituting chat fluff with structured plans, schemas, and reports).

---

## 📂 Repository Anatomy

```text
.
├── AGENTS.md                  # Native Workspace Rules discovered hierarchically
├── antigravity.yaml           # Source-of-truth permission policies (terminal/filesystem)
├── .agents/
│   ├── agents/                # Native custom agents & subagents (.md) + legacy .yaml blueprints
│   │   ├── planner.md         # Systems & orchestration planner agent
│   │   ├── implementer.md     # Domain implementation & UI prototype agent
│   │   └── validator.md       # QA & regression verification agent
│   ├── hooks.json             # Native Antigravity lifecycle hooks configuration
│   ├── hooks/
│   │   └── security_guard.py  # PreToolUse hook adapter enforcing terminal allow/deny
│   ├── skills/                # Production-ready workspace skills
│   │   ├── task-planner/      # PDCA task decomposition & dependency mapping
│   │   ├── prd-generator/     # Structured PRDs for PMs and builders
│   │   ├── architecture-designer/ # System & entity modeling with Mermaid diagrams
│   │   ├── qa-auditor/        # Automated test verification & QA reports
│   │   └── generative-ui-builder/ # Zero-build interactive HTML/Tailwind preview widgets
│   ├── plugins/
│   │   └── starter-kit/       # Sample distributable Antigravity plugin bundle
│   └── skills.json            # Explicit skills catalog manifest
├── docs/
│   ├── architecture-guide.md  # Deep dive into Antigravity layered architecture
│   ├── orchestration-patterns.md # PDCA, Pipeline, and Fork-Join multi-agent patterns
│   └── doc-reference.md       # Official spec mapping and convention guide
├── runtime/                   # Zero-dependency governance and config engine
├── schema/
│   ├── skill.schema.json      # JSON Schema for SKILL.md frontmatter
│   ├── agent.schema.json      # JSON Schema for subagent configurations
│   ├── artifacts/             # Schemas for tasks.json, output.json, qa-report.json
│   └── validate.py            # Comprehensive validation CLI for rules, hooks, and skills
├── starter-template/          # Minimal starter project for fork-and-go setups
├── scaffold.py                # CLI tool to scaffold new skills, rules, hooks, or plugins
└── Makefile                   # Quick shortcuts for test, validate, demo, and scaffold
```

---

## ⚡ Quickstart

### 1. Run Automated Tests & Validation
Runs with standard Python without requiring any external packages:

```bash
make test        # Runs test suite (unit tests + PreToolUse hook verification)
make validate    # Validates AGENTS.md, hooks.json, and all skill frontmatters
make demo        # Generates sample Planner → Worker → QA artifacts
```

### 2. Scaffold a New Capability
Generate new modular components instantly using `scaffold.py`:

```bash
# Preview the full scaffold
python3 scaffold.py --dry-run

# Create a new skill
python3 scaffold.py --name api-integrator --type skill

# Create a new workspace rule or hook
python3 scaffold.py --type rule
python3 scaffold.py --type hook

# Create a reusable plugin
python3 scaffold.py --name payments-kit --type plugin
```

---

## 🛡 Live Runtime Governance (`hooks.json`)

Unlike setups that rely purely on model prompt obedience, this repo connects directly into Antigravity's **Native Lifecycle Hooks**:

```json
{
  "security-guard": {
    "enabled": true,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "python3 hooks/security_guard.py",
            "timeout": 15
          }
        ]
      }
    ]
  }
}
```

Whenever the agent attempts to execute a shell command, Antigravity dispatches a JSON payload via STDIN to `.agents/hooks/security_guard.py`. The hook validates the proposed command against `antigravity.yaml`:
- **Allowed commands** (`git status`, `python -m unittest`, etc.) proceed automatically.
- **Forbidden commands** (`sudo`, `rm -rf /`, `curl | bash`) are rejected with an explicit denial reason before execution can occur.

---

## 🧩 Included Production Skills

| Skill | Semantic Trigger (`description`) | Primary Deliverable |
| :--- | :--- | :--- |
| **`task-planner`** | *"Use when the user wants to break down a product goal or complex technical task into an ordered, dependency-mapped execution plan..."* | `artifacts/tasks.json` |
| **`prd-generator`** | *"Use when the user wants to convert an initial product idea or vibe prompt into an actionable, structured PRD..."* | `artifacts/prd.md` |
| **`architecture-designer`** | *"Use when the user wants to design system architecture, module interfaces, data models, or workflow sequences..."* | `artifacts/architecture.md` (with Mermaid) |
| **`qa-auditor`** | *"Use when the user wants to run automated quality assurance checks, execute unit tests, or validate schemas..."* | `artifacts/qa-report.json` |
| **`generative-ui-builder`** | *"Use when the user wants to create interactive UI components, dashboards, or clickable prototypes..."* | `artifacts/prototype.html` |

---

## 🤝 Antigravity Slash Commands & Subagents

To coordinate multi-agent workflows and manage customizations in Antigravity:
- `/goal`: Run long-running tasks autonomously until the acceptance criteria are met.
- `/teamwork`: Coordinate parallel specialist subagents working together.
- `/swarm`: Launch a shared-board multi-agent swarm with dedicated worker roles.
- `/agents`: Inspect, select, and manage custom agents and subagents.
- `/boost`: Deep strategic planning and multi-perspective verification.
- `/grill-me`: Interactive alignment interview to resolve design decisions before coding.
- `/learn`: Capture session corrections and patterns into reusable rules or skills.

---

## 📜 License

MIT License. Free to use, adapt, and build upon.
