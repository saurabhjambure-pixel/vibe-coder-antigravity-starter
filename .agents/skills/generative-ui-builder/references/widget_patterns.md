# Generative UI Widget Patterns

### 1. Interactive KPI Dashboard Card
```html
<div class="grid grid-cols-3 gap-4">
  <div class="p-4 bg-white border rounded-lg shadow-sm">
    <div class="text-xs font-semibold text-gray-500 uppercase">Latency</div>
    <div class="text-2xl font-bold text-gray-900 mt-1">42ms</div>
    <div class="text-xs text-emerald-600 mt-1">↓ 12% from yesterday</div>
  </div>
</div>
```

### 2. Multi-Step Form Flow
```html
<div class="space-y-4">
  <div class="flex items-center space-x-2 text-sm">
    <span class="px-2 py-1 bg-blue-600 text-white rounded font-medium">Step 1</span>
    <span class="text-gray-600">Configure Parameters</span>
  </div>
</div>
```

### Best Practices
- Load Tailwind via `https://cdn.tailwindcss.com`.
- Avoid unsafe DOM manipulations like `eval`.
