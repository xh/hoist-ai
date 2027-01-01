---
# A Hoist Docs call looked up hoist-core docs.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(core)'
flags: i
weight: 1
---
