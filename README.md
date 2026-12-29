# @xh/hoist-ai

Claude Code plugin for AI-augmented Hoist application development, by
[Extremely Heavy Industries](https://xh.io).

## What It Provides

- **MCP Server** - `check-app-setup` adds [Hoist Docs](https://github.com/xh/hoist-docs)
  (`@xh/hoist-docs`) to your project's `.mcp.json`. It gives Claude access to Hoist docs and API
  lookups, for hoist-react and hoist-core.
- **Skills** - app setup checks, version upgrades, worktree setup, dev servers, a house writing
  style, changelog curation, and Hoist API reference for AI agents (see
  [Available Skills](#available-skills) below).
- **Tool Pre-Approval** - each skill pre-approves the MCP tools it calls while it runs. To
  allow them outside the skills, see [Project-Level Setup](#project-level-setup).

## Requirements

- [Claude Code](https://claude.com/code) CLI installed and authenticated.
- `@xh/hoist` v91 or later, with hoist-core v45 or later. `/xh:check-app-setup` adds the
  `@xh/hoist-docs` dev dependency, which provides the MCP server. For an older app, run `/xh:hoist-upgrade`
  first.

## Installation

### 1. Add the Marketplace

```sh
claude plugin marketplace add xh/hoist-ai
```

### 2. Install the Plugin

```sh
claude plugin install xh@hoist-ai --scope user
```

This installs one copy for every project and worktree on this machine. Install it once per
machine. Do not also install it at project or local scope by hand.

On a machine with the plugin installed, Claude Code adds a `project` record by itself when a
session starts in a repo whose committed settings enable the plugin. That record is expected. Leave it alone.

A `local` record comes from an `xh@hoist-ai` entry in a folder's `.claude/settings.local.json`.
To find one, run `claude plugin list --json` and look for an `xh@hoist-ai` record with a `scope`
of `local`. Remove it from its `projectPath`. This also removes the entry:

```sh
claude plugin uninstall xh@hoist-ai --scope local
```

### 3. Turn On Auto-Update

Claude Code does not update a third-party marketplace by default. In a session, run `/plugin`,
open the Marketplaces tab, select `hoist-ai`, and select "Enable auto-update". Projects set up
with `/xh:check-app-setup` also turn it on in their committed settings.

Updates run in the background shortly after startup. A running session keeps the version it
loaded, so run `/reload-plugins` or restart to use the new one. To update by hand:

```sh
claude plugin marketplace update hoist-ai
claude plugin update xh@hoist-ai --scope user
```

Claude Code clones the marketplace over SSH first. Without a GitHub SSH key, for example on a
fresh Linux workstation, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.

### 4. Check the App Setup

In any Hoist project directory, run it once to set the app up, and again after each major
plugin release or Hoist upgrade:

```
/xh:check-app-setup
```

This will:
1. Detect your project and its installed Hoist versions.
2. Show what it found and what it plans to configure.
3. Declare the plugin in `.claude/settings.json`, with auto-update on, so teammates get it. It
   also allows the plugin's skills, and checks that this machine installs it at user scope.
4. Generate an AGENTS.md with Hoist conventions, or merge them into your existing AGENTS.md or
   CLAUDE.md (after your confirmation). It recommends AGENTS.md, imported by a one-line CLAUDE.md.
5. Remove the reference tools that came before Hoist Docs, if the project still has them.
6. Check `@xh/hoist-dev-utils` against the app's `@xh/hoist` version, and offer an update. It also
   offers to install or update `xh-server` and `xh-checkouts` on this machine.
7. Verify Hoist Docs: start it once and list the versions it serves.

## Available Skills

| Skill | Command | Description |
|-------|---------|-------------|
| App setup | `/xh:check-app-setup` | Check a Hoist app's agent and dev tool setup and bring it up to date: Hoist Docs, shared settings, AGENTS.md and CLAUDE.md, the `@xh/hoist-dev-utils` version, and removal of retired tools. Safe to re-run |
| Upgrade | `/xh:hoist-upgrade` | Upgrade `@xh/hoist` across one or more major versions |
| Worktree | `/xh:setup-worktree` | Create a runnable git worktree for a Hoist app |
| Dev Servers | `/xh:dev-servers` | Rules for an app's dev servers and local library checkouts, through `xh-server` and `xh-checkouts` from the `@xh/hoist-cli` npm package. Loads itself when an agent is about to start, stop, restart or check them |
| Clear Writing | `/xh:clear-writing` | House style for CHANGELOG entries, PR descriptions, docs, and comments |
| Curate Changelog | `/xh:curate-changelog` | Merges the entries for a release into one short, ordered entry. At release, run it on the block that `xh-changelog release` assembles in `CHANGELOG.md`. To prepare early, run it on the fragments, and it merges them into one. Works for apps, libraries and client plugins, npm or Gradle |
| Right Size | `/xh:right-size` | Weighs the complexity a change adds against the cases it covers, and offers a menu from simplest to most complete. Loads itself when you ask whether a change is as simple as it can be, or say it feels over-engineered |
| Hoist reference | `/xh:using-hoist-reference` | Routes hoist-react and hoist-core questions to the Hoist Docs tools. Loads itself when you write Hoist code, client or server |

### Worktrees without an agent

The worktree skill runs a script that needs no agent. Editor integrations, git hooks, and plain
shells can call it directly:

```sh
provision-worktree.sh --repo <abs path> --branch <name> [--base <ref> | --existing-branch]
```

The script detects the base ref, the destination, the locals, the toolchain, and the package
manager. On success, stdout holds only the worktree path. Progress goes to stderr. Exit code 3
means the request needs a decision, such as a new branch name that already exists. Run it with
`--help` for the full contract.

Call it from the installed plugin, so it matches the skill. Run `claude plugin list --json`, take
the `xh@hoist-ai` record with `scope` `user`, and append
`skills/setup-worktree/scripts/provision-worktree.sh` to its `installPath`. As a fallback, use
the highest version under `~/.claude/plugins/cache/hoist-ai/xh/`. That layout belongs to Claude
Code and can change. Do not call the copy in `~/.claude/plugins/marketplaces/hoist-ai/`: that
clone tracks `main`, so it can run ahead of the installed version.

The script uses the caller's `PATH`. A hook or editor process often skips the login shell, so set
it before you call the script. Do not capture stdout through an
interactive shell such as `zsh -ilc`: terminal integrations can write escape codes to stdout.

The script works in any git repo. To copy extra gitignored files, add a `.worktreeinclude` file with gitignore
patterns to the repo root.

## Project-Level Setup

`/xh:check-app-setup` adds this block to the project's committed `.claude/settings.json`. To set up a
project by hand, add it yourself:

```json
{
  "extraKnownMarketplaces": {
    "hoist-ai": {
      "source": {
        "source": "github",
        "repo": "xh/hoist-ai"
      },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "xh@hoist-ai": true
  }
}
```

The block registers the marketplace with auto-update on, and turns the plugin on for the
project. Claude Code reads it only after a developer accepts the folder's trust dialog. It does
not install the plugin: each developer installs it once per machine, as in
[Installation](#installation).

`check-app-setup` also adds a `Skill(xh:<name>)` entry to `permissions.allow` for each of the plugin's
skills, such as `Skill(xh:clear-writing)`. Claude Code has no rule that matches every skill of a
plugin, so each skill needs its own entry. Run `/xh:check-app-setup` again after an update that adds a
skill.

A plugin cannot grant permissions. To stop prompts, add the Hoist Docs tools to the same file:

```json
{
  "enabledMcpjsonServers": ["hoist-docs"],
  "permissions": {
    "allow": ["mcp__hoist-docs__*"]
  }
}
```

## MCP Tools

Once `check-app-setup` has configured a project, these MCP tools are available as
`mcp__hoist-docs__*`. They serve hoist-react, hoist-core and Hoist Chat Kit. Pass
`library: "react"`, `"core"` or `"chat-kit"` to scope a call.

| Tool | Description |
|------|-------------|
| `hoist-ping` | Verify MCP server connectivity, and list the Hoist versions served |
| `hoist-search-docs` | Search framework documentation by keyword |
| `hoist-list-docs` | Browse available documentation by category |
| `hoist-read-doc` | Read one document by ID |
| `hoist-search-symbols` | Find classes, interfaces, types and their members |
| `hoist-get-symbol` | Get detailed type signatures and JSDoc |
| `hoist-get-members` | List members of a class or interface |

## License

Apache-2.0
