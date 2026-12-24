---
name: using-hoist-reference
description: |
  Authoritative reference for writing, changing, debugging or explaining code that uses Hoist: @xh/hoist on the client or io.xh:hoist-core on the server. It adds what the Hoist Docs tools (`mcp__hoist-docs__*`) do not say: where props live, import and decorator rules, version traps, and server caching pitfalls. Why this matters: Hoist's conventions differ from plain React, MobX, Spring and Grails. Guessing produces code that compiles and then fails at runtime: ignored `*Config` props, persistence that silently does nothing, caches that do not propagate across the cluster, hardcoded colors that break the dark theme. TRIGGER when the user mentions a Hoist symbol (`hoistCmp`, `HoistModel`, `XH`, `GridModel`, `Panel`, `Store`, `*Config`, `BaseService`, `BaseController`, `Cache`, `Timer`, `ClusterService`, `JSONClient`), a Hoist decorator (`@bindable`, `@managed`, `@persist`), or a Hoist concept (persistence, `loadAsync`, autorun, element factory, grid columns, caching, cluster-aware); styling a Hoist app (SCSS, CSS variables, `--xh-*`, colors, theme, dark mode); a change under `client-app/`, `grails-app/` or `src/main/` that uses Hoist APIs; Hoist docs or conventions; "Hoist", "@xh/hoist", "hoist-core", "io.xh.hoist" or "our framework"; or missing Hoist Docs tools. SKIP for TypeScript, React, MobX, Spring or Grails code with no Hoist surface, config-only changes that pass values through a Hoist component to a third-party library (Highcharts, ag-Grid), Liquibase or Flyway migrations, and build-only changes.
allowed-tools: Read, Bash, mcp__hoist-docs__hoist-ping, mcp__hoist-docs__hoist-search-docs, mcp__hoist-docs__hoist-list-docs, mcp__hoist-docs__hoist-read-doc, mcp__hoist-docs__hoist-search-symbols, mcp__hoist-docs__hoist-get-symbol, mcp__hoist-docs__hoist-get-members
---

# Using the Hoist Reference

You are about to write or change code that uses Hoist: `@xh/hoist` (hoist-react) on the client,
or `io.xh:hoist-core` on the server. Look up the API with the Hoist Docs tools before you write
it. The API is large, and names, props and decorators are easy to misremember. A wrong guess
compiles and then fails at runtime.

## The tools

Hoist Docs is one MCP server, `hoist-docs`, run from the app's `@xh/hoist-docs` dev dependency.
It serves the Hoist versions installed in the app: hoist-react, hoist-core, and any other Hoist
library that ships a docs index. Its tools are `mcp__hoist-docs__*`. Its server instructions say
how to search, read and drill into symbols, which `library` to pass for client and server code,
and how doc ids work. Follow them. This skill adds the rules they do not cover.

Before your first change in an area, read the coding conventions for that side of the app:
`hoist-read-doc` with `id: "docs/coding-conventions.md"` and `library: "react"`, or with
`id: "core:docs/coding-conventions.md"`. They hold the patterns that the rest of the codebase
follows, which an API lookup does not show.

## Lookup rules

- **Budget: about six lookups before you write code.** If you pass it while you look up names
  one at a time, stop and read the README for the area, for example `cmp/grid` or
  `core:docs/caching.md`. One README answers several questions.
- **Exact props: members of the config interface.** Call `hoist-get-members` on the Props or
  Config interface, for example `GridConfig`, `PanelProps` or `ColumnSpec`. `GridConfig` holds
  configuration options. `GridModel` holds runtime state. Pick the one that answers the
  question.
- **Inherited props: assume the standard ones.** A Props interface that extends a React type,
  such as `ButtonProps`, does not list the DOM props it inherits, such as `onClick`. Do not
  search for them.
- **Imports: use the package barrel.** If a result shows an import line, use it. Otherwise
  import from the parent package of the file. Never import from a file path or an `impl`
  folder.
  - `cmp/grid/renderers` becomes `@xh/hoist/cmp/grid`
  - `desktop/cmp/panel` becomes `@xh/hoist/desktop/cmp/panel`
- **Decorators: copy the app's form.** Write new fields in the form that the app's models and
  the conventions doc use, for example whether `@observable` and `@bindable` fields take
  `accessor`. Older Hoist code in your training data uses another form. A field in the wrong
  form can compile and still not react.
- **Styles: read the theming doc first.** Read `docs/theming.md` before you write a color, type
  size, spacing or shadow. It says which `--xh-*` variable fits each job, and how an app adds its
  own. A literal color often looks right in one theme and wrong in the other.
- **Version: trust the installed one.** Docs on GitHub and the default Context7 entry can
  describe another major. If they disagree with Hoist Docs, read the upgrade notes for that
  major, for example `hoist-read-doc` with `id: "v91"`.
- **Upgrades in this session: restart first.** The server reads the installed versions when it
  starts. After `@xh/hoist` or `hoistCoreVersion` changes in this session, its answers describe
  the old version until Claude Code restarts or `/mcp` reconnects it. Until then, `Read` the
  docs and source under `client-app/node_modules/@xh/hoist/`.

## Server pitfalls

- **Hand-rolled caching.** hoist-core ships `Cache`, `CachedValue` and `Timer`. Look them up
  before you write your own.
- **Local or distributed.** Some `Cache` and `Timer` configurations run on each instance, and
  some run once across the cluster. Read the caching and clustering docs and pick the right
  form. The wrong form works on one instance and fails under failover.
- **Raw Hazelcast.** Use `ClusterService` and the hoist-core types it wraps. They add
  conventions for monitoring, replication and identity.
- **Raw Grails rendering.** `BaseController` provides `renderJSON`, `renderSuccess`,
  `parseRequestJSON`, exception handling and identity support. Look them up with
  `hoist-get-members` before you use plain Grails `render`.

## When the tools are not available

If no `mcp__hoist-docs__*` tools are in your context:

1. If the project is not a Hoist app, stop and tell the user. Do not write Hoist API calls from
   training data.
2. If `client-app/node_modules/@xh/hoist/package.json` has no `hoistDocs` key, the app is on
   `@xh/hoist` before v91, which has no Hoist Docs. Recommend `/xh:hoist-upgrade`. If older
   `mcp__hoist-react__*` or `mcp__hoist-core__*` tools are in your context, use them the same
   way, without `library`.
3. If `.mcp.json` has no `hoist-docs` entry, offer to run `/xh:check-app-setup`. It adds the
   dependency and the entry. If the entry exists, Claude Code needs a restart, or the
   environment blocks MCP.
4. While the tools are missing, `Read` the docs that ship in the package. They are under
   `client-app/node_modules/@xh/hoist/docs/`, and `docs/README.md` there is the index. For
   hoist-core, read a local hoist-core checkout if there is one, or
   https://github.com/xh/hoist-core at the release tag of the app's version.

If `hoist-ping` lists a library under "Not loaded", or the project still has the tools that came
before Hoist Docs, read [references/setup-problems.md](references/setup-problems.md). Setup
problems are rare, so that guidance lives outside this file.
