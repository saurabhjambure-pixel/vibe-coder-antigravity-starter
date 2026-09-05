# Mermaid Diagram Syntax Guide for Antigravity

Antigravity natively renders Mermaid diagrams in both Markdown artifacts and chat responses.

### 1. Flowcharts (`graph TD` / `graph LR`)
```mermaid
graph LR
  A[Client Input] --> B{Router}
  B -->|Valid| C[Process Execution]
  B -->|Invalid| D[Return Error]
```

### 2. Sequence Diagrams (`sequenceDiagram`)
```mermaid
sequenceDiagram
  autonumber
  actor User
  participant Planner
  participant Executor
  participant QA
  User->>Planner: Request Goal
  Planner->>Executor: Dispatches tasks.json
  Executor->>QA: Submits output.json
  QA-->>User: Emits qa-report.json
```

### Best Practices
- Avoid raw HTML formatting inside Mermaid labels.
- Use square brackets with quotes for complex labels: `node["Label (Details)"]`.
