---
# A Hoist Docs call looked up @bindable, or the coding conventions that cover it.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(bindable|mobx|HoistModel|conventions)'
flags: i
weight: 1
---
