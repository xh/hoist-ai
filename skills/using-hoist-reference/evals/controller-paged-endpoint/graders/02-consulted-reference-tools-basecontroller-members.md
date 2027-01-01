---
# A Hoist Docs call looked up controllers or their render methods.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(controller|render|paged|paging|base-classes|conventions)'
flags: i
weight: 1
---
