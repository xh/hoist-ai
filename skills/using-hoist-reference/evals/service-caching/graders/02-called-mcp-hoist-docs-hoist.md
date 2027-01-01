---
# A Hoist Docs call looked up caching.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(cach)'
flags: i
weight: 1
---
