# Workspace Rules (`AGENTS.md`) — Starter Template

These rules are automatically loaded by Google Antigravity across all conversations in this project.

## Core Operational Rules
1. **Artifact-First**: Never output plans or execution steps only as chat text. Always produce structured Markdown or JSON artifacts.
2. **Deterministic Validation**: Always verify code changes with tests or schema validation before concluding.
3. **Least Privilege**: Adhere to the declared permissions in `.agentconfig` and `.agents/hooks.json`.
4. **Role Separation**: Planners decompose; specialists implement; QA audits.
