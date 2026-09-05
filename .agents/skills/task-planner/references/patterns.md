# Orchestration Patterns Reference

When authoring a task breakdown, select the pattern that best matches the workload:

### 1. Sequential Pipeline
Tasks run strictly in series: `Plan → Implement → Verify`.
Use when each stage depends entirely on the previous artifact.

### 2. Fork-Join (Fan-Out / Fan-In)
A planner dispatches tasks to parallel specialist agents (e.g., Frontend Specialist and Backend Specialist concurrently), then converges at an integration/QA step.

### 3. Verification Loop (PDCA)
The QA step can route failed artifacts back to the implementing specialist with structured feedback (`qa-report.json`) until passing criteria are met.
