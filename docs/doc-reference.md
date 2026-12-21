# Antigravity Documentation Reference

This page maps every convention used in this repo to its official source, and notes where community patterns diverge from the spec.

---

## Official Sources

| Resource | URL | What it covers |
|---|---|---|
| Download & install | [antigravity.google/download](https://antigravity.google/download) | macOS, Windows, Linux installers |
| Official docs home | [antigravity.google/docs/home](https://antigravity.google/docs/home) | Full reference |
| Skills reference | [antigravity.google/docs/skills](https://antigravity.google/docs/skills) | SKILL.md spec, scopes, patterns |
| Getting Started codelab | [codelabs.developers.google.com/getting-started-google-antigravity](https://codelabs.developers.google.com/getting-started-google-antigravity) | Installation, Agent Manager, permissions |
| Authoring Skills codelab | [codelabs.developers.google.com/getting-started-with-antigravity-skills](https://codelabs.developers.google.com/getting-started-with-antigravity-skills) | SKILL.md format, directory structure, patterns |
| Google Developers Blog announcement | [developers.googleblog.com/build-with-google-antigravity](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/) | Platform overview, architecture |

---

## Key Concepts Defined by Official Docs

### What Antigravity Is

Antigravity is an agentic development platform that combines a familiar AI-powered coding experience with a new agent-first interface, allowing you to deploy agents that autonomously plan, execute, and verify complex tasks across your editor, terminal, and browser.

### What Skills Are

Skills are an open standard for extending agent capabilities. A skill is a folder containing a SKILL.md file with instructions that the agent can follow when working on specific tasks.

Skills are **on-demand** — unlike a System Prompt which is always loaded, a Skill is only loaded into the agent's context when the agent determines it is relevant to the user's current request.

### How Skill Triggering Works

Antigravity achieves automatic skill selection through Semantic Triggering, where the agent compares the user's natural language input against the description field in the SKILL.md metadata. You don't invoke skills by name — the agent matches them from your description.

### Skill & Agent Scopes

Customizations can be defined at two scopes: **Workspace Scope**, located in `<workspace-root>/.agents/` (skills, agents, rules, plugins, hooks), available within the specific project; and **Global Scope**, located in `~/.gemini/config/` (e.g., `~/.gemini/config/skills/`, `~/.gemini/config/agents/`, `~/.gemini/config/plugins/`), available across all projects on the user's machine.

### Skill Invocation, Budgets & Slash Commands

- **Slash Commands**: Workspace, user, and plugin skills automatically appear under `/<skill-name>` unless hidden via `user-invocable: false` or `disable-slash-command: true`.
- **Customization Budget**: Active user skills share an aggregate customization budget (20,000 tokens alongside custom subagents and workflows), and individual `SKILL.md` files are capped at 24,000 bytes—use `references/` and `scripts/` for progressive disclosure.

### Permission System

Giving an AI agent access to your terminal and browser is a double-edged sword. Antigravity addresses this through a granular permission system revolving around Terminal Command Auto Execution policies, Allow Lists, and Deny Lists.

---

## Official SKILL.md Format

Based on the official Skills codelab and documentation, the canonical format is:

```markdown
---
name: my-skill-name
description: One sentence describing when the agent should use this skill. This is the semantic trigger — write it as a phrase a user might naturally say.
---

# Skill Title

## Use this skill when
- ...

## Do not use this skill when
- ...

## Instructions
1. Step one
2. Step two

## Guardrails
- Never do X
- Always do Y
```

### Frontmatter Fields

| Field | Required | Notes |
|---|---|---|
| `name` | ✅ Yes | Unique identifier, kebab-case (optional in raw Antigravity if matching folder name) |
| `description` | ✅ Yes | The semantic trigger — the most important field |
| `disable-slash-command` | Optional | When `true`, hides from `/` menu and blocks manual `/<skill-name>` while keeping auto-discovery |
| `user-invocable` | Optional | When `false`, hides the skill from the user's `/` slash menu |
| `allowed-tools` | Optional | Pre-approves listed tool names when the skill is active |

> **Note:** Some tutorials show a `triggers:` list field in frontmatter. This is a community pattern, not part of the official spec. The official mechanism relies entirely on the `description` field for semantic matching. Use `description` as your primary trigger signal.

---

## Official Skill Directory Structure

```
.agents/skills/
└── my-skill/
    ├── SKILL.md          # Required — definition and instructions
    ├── scripts/          # Optional — Python, Bash, or Node scripts
    │   └── run.py
    ├── resources/        # Optional — templates, reference docs
    └── examples/         # Optional — few-shot examples for the agent
```

The design is intentionally simple, relying on widely understood formats like Markdown and YAML, lowering the barrier to entry for developers wishing to extend the IDE's capabilities.

---

## Convention Map: This Repo vs. Official Spec

| Convention used in this repo | Official status | Notes |
|---|---|---|
| `AGENTS.md` (or `GEMINI.md`) | ✅ Canonical | Project-wide workspace rules loaded automatically up the directory hierarchy |
| `.agents/skills/<name>/SKILL.md` | ✅ Canonical | Matches workspace scope path exactly with semantic `description` triggers |
| `.agents/hooks.json` | ✅ Canonical | Native lifecycle hooks (`PreToolUse`, `PostToolUse`, `Stop`) executing shell commands with JSON I/O |
| `.agents/plugins/<name>/plugin.json` | ✅ Canonical | Deployable bundles containing skills, rules, hooks, and MCP servers |
| `.agents/skills.json` | ✅ Canonical | Declarative JSON configuration for skill paths and inclusion/exclusion rules |
| `.agents/agents/<name>.md` (or `<name>/agent.md`) | ✅ Canonical | Native file-based custom agents & subagents with YAML frontmatter (`name`, `description`, `model`, `tools`, `skills`, `mainAgent`, `subagent`, `commandExecutionPolicy`) + Markdown instructions, or registered via `.agents/agents.json`. |
| `.agents/agents/<name>.yaml` | ⚠️ Legacy Blueprint | Earlier community YAML blueprint retained for backward compatibility (`schema/agent.schema.json`). |
| `artifacts/` directory | ✅ Aligned with platform | Native Antigravity Artifacts (Markdown, JSON, interactive HTML Generative UI) |

---

## Enforcing Permissions: Native Hooks vs UI Settings

Antigravity provides two complementary layers of governance:

### 1. UI Settings (Platform Layer)
1. Open **Agent Manager / Settings**
2. Configure **Tool Execution Policy**:
   - `always-proceed` — agent runs commands without asking
   - `request-review` — agent asks before every command
   - `strict` — maximum restrictions
   - `proceed-in-sandbox` — run commands inside isolated sandbox
3. Set **Non-Workspace File Access** and **Internet Access Policy**.

### 2. Lifecycle Hooks (`hooks.json` + `antigravity.yaml`) (Programmatic Layer)
This repository implements Antigravity's native `PreToolUse` hook contract:
- Whenever the agent calls `run_command`, Antigravity sends `{ "toolCall": { "name": "run_command", "args": { "CommandLine": "..." } } }` to `.agents/hooks/security_guard.py`.
- The hook evaluates the command against `antigravity.yaml` allow/deny lists.
- If denied, the hook returns `{"decision": "deny", "reason": "..."}`, blocking execution before it touches the machine.

---

## Further Reading

- [Official Documentation](https://antigravity.google/docs)
- [Antigravity Skills Reference](https://antigravity.google/docs/skills)
- [Antigravity Hooks Guide](https://antigravity.google/docs/hooks)
- [Antigravity Plugins Guide](https://antigravity.google/docs/plugins)

