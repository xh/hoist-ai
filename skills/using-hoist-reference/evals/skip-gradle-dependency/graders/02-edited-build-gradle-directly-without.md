---
# No Hoist Docs call at all.
type: regex
target: trace
match: not_contains
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+"'
weight: 1
---
