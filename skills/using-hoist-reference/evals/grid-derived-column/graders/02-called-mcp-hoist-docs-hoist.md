---
# A Hoist Docs call looked up grids or columns.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(grid|column|getValueFn)'
flags: i
weight: 1
---
