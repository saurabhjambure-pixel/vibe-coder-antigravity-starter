---
name: generative-ui-builder
description: >-
  Use this skill when the user wants to create interactive UI components, dashboards,
  clickable prototypes, or data visualizers rendered directly in Antigravity's interactive preview pane.
---

# Generative UI Builder Skill

Guides the construction of standalone, zero-build interactive web applications and UI prototypes that render natively in Antigravity's artifact and preview panels.

## When to Use This Skill
- The user asks to see an interactive dashboard, prototype, or mockup.
- Demonstrating a user flow (e.g. signup flow, settings drawer, checkout) visually.
- Data visualization tasks requiring chart interactivity (e.g., Chart.js, Lucide icons).

## When Not to Use This Skill
- Headless backend services or CLI-only scripts.
- Pure Markdown documentation where static text suffices.

## Instructions

1. **Single-File Standalone Architecture**:
   - Write HTML files with embedded `<script>` and CDN-loaded Tailwind (`<script src="https://cdn.tailwindcss.com"></script>`).
   - Include standard icons from Lucide CDN or inline SVGs.
2. **Interactive State**:
   - Implement clear state toggles (e.g. tabs, filters, modal drawers) using vanilla JavaScript or Alpine.js.
3. **Responsive Design**:
   - Ensure the UI looks great in both standard desktop and compact sidebar panels.
4. **Save or Render Artifact**:
   - Output to `<appDataDir>/brain/<conversation-id>/prototype.html` (or `artifacts/prototype.html`) for standalone interactive preview, or use inline HTML widgets when supported by the conversation surface.

For UI component layout blueprints, see [references/widget_patterns.md](./references/widget_patterns.md).

## Output Format

Outputs self-contained HTML/JS:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Interactive Prototype</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50 p-6 text-gray-900">
  <div id="app" class="max-w-2xl mx-auto bg-white rounded-xl shadow p-6">
    <!-- Interactive widget content -->
  </div>
</body>
</html>
```

## Guardrails
- Do not require local build steps (`npm run dev`) for artifact preview widgets.
- Keep dependencies self-contained via CDNs.
- Add accessible labels and clean contrast ratios.
