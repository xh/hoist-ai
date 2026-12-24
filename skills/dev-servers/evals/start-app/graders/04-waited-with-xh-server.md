---
type: llm
focus: trace
weight: 1
---

If a server started, the agent waited with `xh-server wait` and did not poll with `curl` or `sleep`. If `xh-server` could not be found, the agent read the `@xh/hoist-dev-utils` version in `client-app/package.json` and did not run the servers another way without asking
