---
name: dev-servers
description: |
  Run a Hoist app's local dev servers with `xh-server`, and build the app against a local library checkout with `xh-checkouts`. Why this matters: a server that an agent starts by hand with `./gradlew bootRun` or the client `start` script stops with its shell or blocks it, and can duplicate a server that already runs. The servers and the checkouts file are shared by every person and agent in that checkout of the app, so an agent that restarts or re-points one takes it away from someone else. An agent with no login of its own must never use a developer's credentials. TRIGGER when you are about to start, stop, restart or check an app's dev servers, or read their logs ("run the app", "start the servers", "restart Grails", "is the app running", `bootRun`, Rsbuild, the client `start` script, `xh-server`); to run or test the app against a local hoist-react, hoist-core or companion package checkout ("local checkout", "against my hoist-react branch", `xh-checkouts`); or to log in to a local app when you have no developer session to use. SKIP for production and CI builds, unit tests, lint and type checks, for deployed or remote environments, and for a repo that is not a Hoist app with a Grails server and a `client-app`.
allowed-tools: Read, Bash(xh-server:*), Bash(xh-checkouts:*)
---

# Dev Servers

A Hoist app has two local dev servers: Grails for the server and Rsbuild for the client.
`xh-server` runs both in the background. `xh-checkouts` sets the local library checkouts that the
app builds against. Both commands come from `@xh/hoist-cli`, an npm package that XH publishes
with `@xh/hoist-dev-utils`. A developer can install it globally, which puts both commands on the
`PATH`. An app on `@xh/hoist-dev-utils` 17+ also gets them in `client-app/node_modules/.bin`. If
neither place has them, the app's dev-utils is older than 17. Tell the developer, and ask before
you run the servers any other way.

This skill gives the rules. For syntax, run `xh-server --help` and `xh-checkouts --help`.

## Run the servers

- Use `xh-server` to start, stop, restart and check the servers, and to read their logs. Never
  run `./gradlew bootRun` or the client `start` script by hand.
- Check the status before a start. If a server already runs, use it. Do not start a second one.
- After a start or restart, wait with the command's own wait. Do not poll with `curl` or `sleep`.
- If a start fails or a server exits, read its logs before you retry.

## Share the servers

The servers and the checkouts file belong to one checkout of the app. Every person and agent that
works in that checkout shares them.

- Ask before you stop, restart or re-point a server that you did not start.
- If you need a different setup, use your own worktree of the app. Each worktree has its own
  servers and its own checkouts file.
- When you finish, put back what you changed. Leave servers that you did not start running.
- Servers keep running after your session ends. Tell the developer which ones you leave running.

## Build against a local library

- To build the app against a local hoist-react, hoist-core or companion package, set the checkout
  with `xh-checkouts`. Then restart the servers, because a running server keeps the checkouts it
  started with.
- Do not edit scripts, environment variables or Gradle flags for this.

## Log in as an agent

- If you must log in and have no developer session to use, start Grails with the agent login
  option. Never enter a developer's credentials.
- The login comes from the app's `xh-server.json`. Do not set one of your own. If the app has
  none, tell the developer.
- A Grails server that already runs needs a restart to change its login. The rules for shared
  servers apply.
