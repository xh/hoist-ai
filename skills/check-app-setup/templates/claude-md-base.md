# Hoist Application

This is a Hoist application built on `@xh/hoist` (hoist-react) and `hoist-core`.

## Hoist Framework Documentation - READ THIS FIRST

### hoist-react (client-side)

- **Look it up first.** Hoist's conventions differ from plain React and MobX. Before you write Hoist
  code, look up the API in Hoist Docs, described under Hoist Reference Skills. For a new area, start
  with `docs/README.md`, the docs index, and `docs/coding-conventions.md`.
- **Use element factories, not JSX.** Write `panel({title: 'Users', children: [grid()]})`, not
  `<Panel title="Users"><Grid /></Panel>`.
- **Never call `doLoadAsync()` directly.** Implement it to load data. Trigger a load with
  `loadAsync()` or `refreshAsync()`.
- **Style with Hoist's theme.** Use component props such as `intent`, and the `--xh-*` CSS variables
  for color, type, spacing and shadows, not literal values. Read `docs/theming.md` to pick the right
  one. If nothing fits, define a variable with the app's own prefix, based on a Hoist one where you
  can.

### hoist-core (server-side)

- Grails application. The `hoist-core` plugin supplies the server-side framework
- Controllers extend `BaseController`, services extend `BaseService`
- Server configuration lives in `configService` and the Admin UI config entries
- Groovy/Grails conventions: convention-over-configuration, GORM for persistence

For server-side work, use the reference tools described under Hoist Reference Skills, with
`library: "core"`. The hoist-core docs are also on GitHub at https://github.com/xh/hoist-core.

## Hoist Reference Skills

The `xh` Claude Code plugin ships the `using-hoist-reference` skill. It loads itself when you are
about to write Hoist code, client or server, or ask how Hoist works. It routes you to the
reference tools below. You do not need to invoke it.

The shared `.claude/settings.json` enables XH's `xh@hoist-ai` plugin, but enabling does not
install it. Each developer should install it once per machine at user scope, which covers every
repo and worktree and auto-updates. If no `xh:` skills appear in your available skills, tell the
developer the plugin is missing and give them the command
`claude plugin install xh@hoist-ai --scope user`. Offer to run it for them.

The tools come from Hoist Docs: one MCP server, `hoist-docs` in `.mcp.json`, run from the
`@xh/hoist-docs` dev dependency of `client-app`. It answers for the Hoist versions this app has
installed, for hoist-react, hoist-core and any other Hoist library that ships docs. Its tools are
`mcp__hoist-docs__*`. Pass `library: "react"` for client code and `library: "core"` for server
code: some names, such as `Timer`, exist in both. After a Hoist upgrade, restart Claude Code so
the server reads the new versions.

If MCP is blocked or the server is not running, read the docs that ship with hoist-react under
`client-app/node_modules/@xh/hoist/docs/`, and its package READMEs. If the tools are missing, run
`/xh:check-app-setup` to configure them.

## Writing Style

Prose that ships with this code follows the `clear-writing` skill from the `xh` plugin: CHANGELOG
entries, PR descriptions, docs, and code comments. Short active sentences, one idea each, no
semicolons, no em dashes. The skill loads itself when you write a CHANGELOG entry, a PR
description, or a document. It also loads when you review a diff that includes comments. Invoke
`/xh:clear-writing` to apply it to any text.

When you release, assemble the changelog fragments, then run `/xh:curate-changelog` on the result.
It merges the entries into one short set. Do this before you commit the release.

## Commands

### Dev servers and local checkouts (run from anywhere in the repo)
- Start, stop, restart, check, read logs: `xh-server`. Run `xh-server --help` for the syntax.
- Build against a local hoist-react, hoist-core or other library checkout: `xh-checkouts`. Run
  `xh-checkouts --help` for the syntax. Restart the servers after a change.
- Both come from the npm package `@xh/hoist-cli`. If they are not on the `PATH`, use the app's
  copies in `client-app/node_modules/.bin/`. If those are missing too, ask the developer to run
  `npm install -g @xh/hoist-cli`.
- Never run `./gradlew bootRun` or the client `start` script by hand. The `dev-servers` skill has
  the full rules for both commands.

### Frontend (run from `client-app/`)
- Install: `{{PKG_MGR_INSTALL}}`
- Lint: `{{PKG_MGR_LINT}}`
- Type check: `{{TYPE_CHECK}}`
- Type check against local checkouts: `{{TYPE_CHECK_LOCAL}}`

### Backend (run from project root)
- Production build: `./gradlew war`
{{GRADLE_LOCKS}}
