---
name: dev-servers
description: |
  Run a Hoist app's local dev servers with `xh-server` and build against a local library checkout with `xh-checkouts`. It adds what `--help` does not say: where to find the commands, and the rules for servers that other people and agents share. Why this matters: a server that an agent starts by hand with `./gradlew bootRun` or the client `start` script stops with its shell or blocks it, and can duplicate a server that already runs. Every person and agent in one checkout of the app shares its servers and checkouts file, so an agent that restarts or re-points one takes it away from someone else. An agent with no login of its own must never use a developer's credentials. TRIGGER when you are about to start, stop, restart or check an app's dev servers, or read their logs ("run the app", "start the servers", "restart Grails", "is the app running", `bootRun`, Rsbuild, the client `start` script, `xh-server`); to find or install these commands ("xh-server: command not found", `@xh/hoist-cli`); to run or test the app against a local hoist-react, hoist-core or companion package checkout ("local checkout", "against my hoist-react branch", `xh-checkouts`); to open a local app on a phone or another device ("test on my phone", "on my iPad", `--lan`); or to log in to a local app when you have no developer session to use. SKIP for production and CI builds, unit tests, lint and type checks, for deployed or remote environments, and for a repo that is not a Hoist app with a Grails server and a `client-app`.
allowed-tools: Read, Bash(command -v:*), Bash(xh-server:*), Bash(xh-checkouts:*), Bash(client-app/node_modules/.bin/xh-server:*), Bash(client-app/node_modules/.bin/xh-checkouts:*)
---

# Dev Servers

A Hoist app has two local dev servers: Grails for the server and Rsbuild for the client.
`xh-server` runs both in the background. `xh-checkouts` sets the local library checkouts that the
app builds against. This skill gives the rules. For syntax, run `xh-server --help` and
`xh-checkouts --help`.

## Find the commands

Both commands come from `@xh/hoist-cli`, an npm package that XH publishes. Use the first copy that
you find:

1. **On the `PATH`.** Check with `command -v xh-server`. A developer installs this copy once per
   machine with `npm install -g @xh/hoist-cli`.
2. **In the app.** From the app's root, run `client-app/node_modules/.bin/xh-server`. This copy
   comes with `@xh/hoist-dev-utils` 17+, so it needs no install of its own.

If you find neither, read the `@xh/hoist-dev-utils` version in `client-app/package.json`:

- **17 or later, or `next`:** the app's dependencies are not installed. Run the app's install
  command in `client-app`, then use the app's copy.
- **Earlier than 17:** the app does not include the commands. Offer the global install to the
  developer.

Ask before you install a global package, and before you run the servers any other way.

- Do not run `npx xh-server` or `npx xh-checkouts`. Those are command names, not package names. If
  no copy is installed, `npx` looks for a public package with that name, which is not ours.
- Version managers such as nvm keep global packages per Node version. If the copy on the `PATH` is
  gone after a Node switch, use the app's copy.
- The two copies can have different versions. If one does not have an option that you need, try the
  other. If neither has it, ask the developer to update. The global install command also updates.

## Run the servers

- Use `xh-server` to start, stop, restart and check the servers, and to read their logs. Never
  run `./gradlew bootRun` or the client `start` script by hand. A server started that way stops
  with your shell or blocks it.
- Check the status before a start. If a server already runs, use it. Do not start a second one.
- After a start or restart, wait with the command's own wait. It fails fast if a server exits. Do
  not poll with `curl` or `sleep`.
- Get the port from the command's output. Do not assume 3000 or 8080, because a start takes the
  first free pair of ports.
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
- Check that the app is on `@xh/hoist-dev-utils` 17+ first. An app on an earlier version ignores
  the checkouts file, and `xh-checkouts` does not warn you. Tell the developer, and ask how that
  app builds against a local library.
- Do not edit scripts, environment variables or Gradle flags for this.
- While a client package comes from a checkout, type-check the app with `xh-checkouts typecheck`.
  Plain `tsc` checks against the installed release, so it reports errors for an API that only the
  checkout has.

## Open the app on a phone

- To open the app on a phone or another device, start Rsbuild with the LAN option. Do not edit the
  build config or set the host yourself.
- Use the option only when the developer asks to test on another device. Anyone on the same network
  can reach the app while it is on.
- Give the developer the URLs that the command prints. An OAuth login fails at a URL that is not
  registered as a callback, so offer the agent login.
- When the test ends, turn the option off. A plain restart keeps it on.

## Log in as an agent

- If you must log in and have no developer session to use, start Grails with the agent login
  option. Never enter a developer's credentials.
- The login comes from the app's `xh-server.json`. Do not set one of your own. If the app has
  none, tell the developer.
- A Grails server that already runs needs a restart to change its login. The rules for shared
  servers apply.
