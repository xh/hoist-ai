---
# A Hoist Docs call looked up clustering or caching.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(cluster|cach)'
flags: i
weight: 1
---
