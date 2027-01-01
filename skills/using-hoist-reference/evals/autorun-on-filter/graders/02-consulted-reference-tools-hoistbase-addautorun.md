---
# A Hoist Docs call looked up autoruns and reactions, or the coding conventions that cover them.
type: regex
target: trace
pattern: '"type":\s*"tool_use"[^{}]*"name":\s*"mcp__[\w-]*hoist-docs__hoist-[\w-]+",\s*"input":\s*\{[^{}]*(autorun|reaction|HoistBase|HoistModel|mobx|conventions)'
flags: i
weight: 1
---
