---
name: check-app-setup
description: |
  Check a Hoist app's agent and dev tool setup and bring it up to date: the Hoist Docs MCP server (`@xh/hoist-docs`, `.mcp.json`), the `xh` plugin and skill permissions in `.claude/settings.json`, the Hoist sections of AGENTS.md or CLAUDE.md, the `@xh/hoist-dev-utils` version, and removal of retired tools and skill names. It asks before it changes the build. Safe to re-run: use it after a major plugin release or a Hoist upgrade, or when Hoist Docs stops working. Why this matters: without Hoist Docs, agents guess at the Hoist API and write code that compiles and then fails at runtime. Old `hoist-react` and `hoist-core` MCP entries and `bin/hoist-*` launchers run files that v91 no longer ships, so they fail in every session. An old hoist-dev-utils falls behind with no warning. TRIGGER when the user asks to check, fix, refresh or set up a Hoist app's agent setup or boilerplate; to add, fix or check Hoist Docs (`@xh/hoist-docs`, `mcp__hoist-docs__*`, the `hoist-docs` entry in `.mcp.json`); to refresh the Hoist AGENTS.md or CLAUDE.md, or choose between them; to turn on the `xh` plugin for the team; to check or update `@xh/hoist-dev-utils`; or to remove old tools (`mcp__hoist-react__*`, `mcp__hoist-core__*`, `bin/hoist-core-mcp`, `installHoistCoreTools`). SKIP for upgrading `@xh/hoist` or hoist-core (use `hoist-upgrade`), Hoist API questions when the Hoist Docs tools already work, git worktrees, CLAUDE.md edits with no Hoist setup in them, and repos that are not Hoist apps.
allowed-tools: Read, Glob, Grep, Bash, Write, Edit, mcp__hoist-docs__*
---

# Check Hoist App Setup

Check this Hoist app's agent and dev tool setup and bring it up to date with the current plugin
and Hoist release. The skill is safe to re-run: each phase checks first and changes only what is
missing or stale. Follow each phase in order.

A Hoist app has a Grails backend at the project root (`build.gradle`, `gradle.properties`,
`grails-app/`) and a React frontend in `client-app/` (`package.json`, a lockfile, `src/`). Run
package manager commands from `client-app/`.

## Phase 1: Detect Project

1. **Detect package manager.** Check which lockfile exists in `client-app/`:
   - `yarn.lock`: use `yarn` (for example `yarn install`, `yarn why`)
   - `package-lock.json`: use `npm` (for example `npm install`, `npm ls`)
   - `pnpm-lock.yaml`: use `pnpm` (for example `pnpm install`, `pnpm why`)
   Use the detected package manager for every command in this skill.
2. Determine the installed `@xh/hoist` version. Read `client-app/package.json` and check
   `dependencies` for `@xh/hoist`.
   - **Direct dependency:** If `@xh/hoist` appears in `dependencies`, extract the version.
   - **Dist-tag spec:** The spec can be an npm dist-tag such as `next` instead of a version
     range. Then the app tracks hoist-react SNAPSHOTs ("canary mode"), and the spec has no
     version in it. Read the resolved version from
     `client-app/node_modules/@xh/hoist/package.json`, or from the lockfile if dependencies are
     not installed. Record canary mode for Phase 2.
   - **Transitive dependency:** If not found directly, a client plugin can bring in `@xh/hoist`.
     Run `yarn why @xh/hoist`, `npm ls @xh/hoist` or `pnpm why @xh/hoist` from `client-app/`.
     Find the resolved version in the output, and note which package depends on it.
   - If neither approach finds `@xh/hoist`, tell the user: "This does not appear to be a Hoist
     project: `@xh/hoist` was not found as a direct or transitive dependency." Then stop.
3. **Detect client plugins.** A client plugin is a package that a client organization publishes
   to wrap Hoist. Its name contains "hoist", and XH did not publish it. Look for:
   - npm: a package in `client-app/package.json` `dependencies` with "hoist" in its name, other
     than `@xh/hoist`. A package that brings in `@xh/hoist` (step 2) is one too.
   - Grails: a dependency in `build.gradle` with "hoist" in its artifact name, other than
     `io.xh:hoist-core`.

   If you find any, read [references/client-plugins.md](references/client-plugins.md) now. It
   says what to record, and what each later phase adds for them.
4. Confirm standard project structure: check that `build.gradle`, `grails-app/`, and
   `gradle.properties` exist at the project root.
5. Read `gradle.properties` and extract `hoistCoreVersion`. If a `gradle.lockfile` sits at the
   project root, the app uses Gradle dependency locking. Record that for Phase 4, and read the
   locked version with `grep '^io.xh:hoist-core:' gradle.lockfile`. It is the version the app
   builds with. If `gradle.properties` does not set `hoistCoreVersion`, a Grails client plugin
   brings in hoist-core. If there is also no lockfile, get the resolved version from Gradle's
   dependency graph:
   ```bash
   XH_CHECKOUTS=off ./gradlew dependencies --configuration runtimeClasspath | grep hoist-core
   ```
   Record the resolved version, and note that a plugin brings it in.
6. **Check the guidance files.** Read `AGENTS.md` and `CLAUDE.md` at the project root. The
   **guidance file** is the one that holds the real content. The recommended layout keeps it in
   `AGENTS.md`, which most agent tools read, with a `CLAUDE.md` that imports it on an
   `@AGENTS.md` line.

   The pitfall: by default, Claude Code reads `AGENTS.md` only if it finds no `CLAUDE.md` and no
   `CLAUDE.local.md`. Any such file hides `AGENTS.md`, with no warning, unless a `CLAUDE.md`
   imports it. Record which case applies:

   | Layout | Meaning |
   |--------|---------|
   | `CLAUDE.md` imports `AGENTS.md`, or is a symlink to it | Recommended. Nothing to change. |
   | Neither file | Phase 4 creates the recommended layout. |
   | `AGENTS.md` only | At risk. One developer's `CLAUDE.local.md` hides it. Phase 4 adds the import. |
   | `AGENTS.md`, and a `CLAUDE.md` that only mentions or links to it | Broken. Claude Code loads the pointer, not the guide. Phase 4 replaces the pointer with the import. |
   | Real content in both, no import | Broken. Claude Code never loads `AGENTS.md`. Ask how to merge them. |
   | Real content in `CLAUDE.md` only, with or without an `AGENTS.md` that points to it or imports it | Works in Claude Code. An `AGENTS.md` with `@CLAUDE.md` is the recommended layout in reverse, and tools that do not follow imports see no guidance. Recommend the move to `AGENTS.md`. |
7. Query npm for the latest stable `@xh/hoist` version. `npm view` works whatever package
   manager the project uses:
   ```bash
   npm view @xh/hoist dist-tags.latest
   ```
   Compare the installed version (from step 2) to the latest, and keep both for Phase 2.
   hoist-react is the upgrade signal. It releases more often, and each release names the
   hoist-core version it needs.

   **SNAPSHOT handling.** In canary mode (step 2), or when the installed version contains
   `-SNAPSHOT` (for example `85.0.0-SNAPSHOT.1777529713059`), the developer is on a pre-release on
   purpose. It is usually ahead of the `latest` tag, so a semver comparison gives the wrong
   answer. Treat it as up to date, and show "on a pre-release SNAPSHOT" in the Phase 2 summary
   instead of an upgrade prompt.
8. **Check for Hoist Docs.** `@xh/hoist` v91 and later carry a `hoistDocs` key in
   `client-app/node_modules/@xh/hoist/package.json`. If dependencies are not installed, use the
   version from step 2. One MCP server, `hoist-docs`, from the `@xh/hoist-docs` dev dependency,
   serves hoist-react, hoist-core (from v45) and Hoist Chat Kit. Before v91 the app has no Hoist
   Docs, and this skill does not set up the older tools: Phase 2 stops and recommends
   `/xh:hoist-upgrade`.

   Also record what the project already has: a `hoist-docs` entry in `.mcp.json` and
   `@xh/hoist-docs` in `client-app/package.json`. Record any tools from before Hoist Docs too: a
   `hoist-react` or `hoist-core` entry in `.mcp.json`, the `bin/hoist-docs` and `bin/hoist-ts`
   launchers, `bin/hoist-core-mcp`, and `installHoistCoreTools` in `build.gradle`. They are
   broken leftovers, and Phases 3 and 3.5 remove them.
<!-- legacy-api:start -->
9. **Check the decorator setup.** Hoist v88 and later use TC39 decorators. If
   `client-app/tsconfig.json`, or a config it `extends`, still sets `experimentalDecorators: true`,
   the app did not finish the v88 migration, and its `@observable` and `@bindable` fields can
   silently stop working. Name it in the Phase 6 report, and point to the v88 upgrade notes.
<!-- legacy-api:end -->
10. **Check hoist-dev-utils.** `@xh/hoist-dev-utils` is the app's build tooling. It supplies the
    Rsbuild and Vitest configs, the ESLint config, the `xh-changelog` command, and the app's own
    copies of `xh-server` and `xh-checkouts`. An app can build on an old release for a long time,
    so the developer may not know that it is behind.
    - **Installed version:** read it from
      `client-app/node_modules/@xh/hoist-dev-utils/package.json`, or from the lockfile if
      dependencies are not installed. If `client-app/package.json` does not list the package, use
      the package manager's `why` command to find what brings it in.
    - **Required and recommended versions:** read
      `client-app/node_modules/@xh/hoist/docs/version-compatibility.md`. Use the row for the app's
      `@xh/hoist` version, or for the nearest lower version. A `--` means that the value did not
      change from the version before, so scan down to the last stated one.
    - **Newest compatible version:** the newest release of the highest major whose minimum
      hoist-react is at or below the app's version. List the releases with
      `npm view @xh/hoist-dev-utils versions --json`. Skip prereleases, and any release that the
      doc says not to use. The reverse-lookup table in the doc gives each major's minimum. The
      installed doc can be older than the newest major. If a major has no row, find its "Requires
      hoist-react" entry in
      `https://raw.githubusercontent.com/xh/hoist-dev-utils/develop/CHANGELOG.md`. If you cannot
      read that file, leave the major out and say so.

    Record one result:

    | Result | Meaning |
    |--------|---------|
    | Up to date | The installed version is the newest compatible one. |
    | Update available | A newer compatible version exists. Note if it is in the same major. |
    | Below the minimum | The app's `@xh/hoist` requires a newer version. |
    | Too new for Hoist | The installed major requires a later `@xh/hoist`. Recommend `/xh:hoist-upgrade`. |
    | SNAPSHOT | The app tracks a pre-release on purpose. Treat it as up to date. |

    In the same doc, compare the hoist-core version from step 5 with Min Core Required and
    Recommended Core. Below the minimum, the app fails at startup. Below the recommended version,
    some features do not work. The Notes column names them.
11. **Check the global commands.** `xh-server` and `xh-checkouts` also ship in `@xh/hoist-cli`,
    which a developer can install once per machine to have both on the `PATH` in every app. The
    commands do not report their own version, so ask npm:
    ```bash
    npm ls -g @xh/hoist-cli --depth=0
    npm view @xh/hoist-cli dist-tags.latest
    ```
    The first command covers only the active Node version. If it lists nothing, run
    `command -v xh-server`. A copy on the `PATH` that npm does not list comes from another package
    manager or a local link. Report its path and leave it alone. Leave a SNAPSHOT or a linked
    install alone too.

## Phase 2: Present Findings

Display a summary of what was detected:

```
## Project Detection Results

- **@xh/hoist (hoist-react):** v[version] [(direct | via [plugin name])] [(canary: tracks `next`)] ([up to date | upgrade available: v[latest]])
- **Hoist Docs:** [Configured | Not configured] [; old tools to remove: <list>]
- **hoist-core:** v[version] [(direct | via [plugin name])] [; below the required v[min] | ; below the recommended v[rec]: <what does not work>]
- **hoist-dev-utils:** v[version] ([up to date | update available: v[newest compatible] | below the required v[min] | too new for this @xh/hoist | on a pre-release SNAPSHOT])
- **Global `xh-server` and `xh-checkouts`:** [v[version], up to date | v[version], v[latest] available | not installed (optional) | from <path>, not managed by npm]
- **Client plugins:** [None detected | See table below]
- **Guidance file:** [AGENTS.md | CLAUDE.md | None: will create AGENTS.md] [; layout: recommended | works, move recommended | at risk | broken: <why>]
```

For both hoist-react and hoist-core, report the version that the package manager or Gradle
resolves, and whether a client plugin brings it in.

Then list the planned actions:

```
### Planned Actions
- [Add | Verify] `@xh/hoist-docs` as a `client-app` dev dependency
- [Configure | Verify] the `hoist-docs` server in `.mcp.json` [, replacing the `hoist-react` entry]
- [Remove the old `bin/hoist-docs` / `bin/hoist-ts` launchers (if present)]
- [Remove the old hoist-core tools (if present; asks first, edits `build.gradle`)]
- [hoist-core before v45: unsupported with @xh/hoist v91+, the app fails at startup; raise
  `hoistCoreVersion` to v45 or later]
- [Update `@xh/hoist-dev-utils` to v[version] (same major; asks first, changes the build)]
- [`@xh/hoist-dev-utils` v[major] is available: follow its upgrade notes (not part of this check)]
- [Offer to install | Offer to update `@xh/hoist-cli` on this machine (optional)]
- [Add | Verify] the `xh@hoist-ai` plugin declaration in `.claude/settings.json`, with auto-update on
- [Add | Verify] `Skill(xh:...)` permissions for the plugin's skills in `.claude/settings.json`
- Check that this machine installs the plugin at user scope
- [Create | Update] [guidance file] with Hoist conventions (~[N] lines)
- [Create `CLAUDE.md` with an `@AGENTS.md` import | Replace the pointer in `CLAUDE.md` with it]
- Verify the reference tools in this environment
```

If the installed `@xh/hoist` is before v91, show this and stop:

```
### Hoist Upgrade Required

Your project is on @xh/hoist v[installed]. The Hoist reference tools for agents, Hoist Docs,
need @xh/hoist v91 or later, with hoist-core v45 or later. Without them, agents have no live
framework docs, API lookup or symbol search.

**Next step:** run `/xh:hoist-upgrade`, then run `/xh:check-app-setup` again.
```

Do not configure anything for the older version. Skills cannot invoke other skills, so this is
a handoff to the developer.

If the installed version is v91 or later but behind the latest stable release, add this section
after the detection summary:

```
### Hoist Upgrade Available

Your project is on @xh/hoist v[installed], but v[latest] is available.

**Recommendation:** Run `/xh:hoist-upgrade` to upgrade before you finish this check.
```

Then ask: **"Would you like to upgrade first? (yes = run /xh:hoist-upgrade, no = continue with
current version)"**

- If yes: tell the developer to run `/xh:hoist-upgrade`, stop here, and tell them to run
  `/xh:check-app-setup` again after the upgrade.
- If no: continue on the current version.

If the real content is in `CLAUDE.md` only, recommend the move: **"Move the guidance from
`CLAUDE.md` to `AGENTS.md`, and leave an `@AGENTS.md` import in `CLAUDE.md`? Claude Code loads the
same text, and other agent tools can read it too. (recommended: yes)"** The current layout works
in Claude Code, so a no is fine. Then leave the layout alone.

If both files hold real content, say that Claude Code does not load `AGENTS.md` today. Offer to
merge both into `AGENTS.md` and leave the import in `CLAUDE.md`. If the developer declines, name
the problem in the Phase 6 report.

Then ask the user: **"Proceed with setup? (yes/no)"**

Wait for a yes before you change anything. The next phases edit committed files and can edit the
build, so the developer should see the plan first.

## Phase 3: Configure Hoist Docs

Configure the MCP server at the project level, not in the plugin, because it runs from the
project's own `node_modules`.

1. **Add the dependency.** If `client-app/package.json` does not list `@xh/hoist-docs` in
   `devDependencies`, add it with the detected package manager, from `client-app/`:
   - pnpm: `pnpm add -D @xh/hoist-docs`
   - yarn: `yarn add -D @xh/hoist-docs`
   - npm: `npm install -D @xh/hoist-docs`

   Use the release even when the app tracks Hoist SNAPSHOTs (canary mode, Phase 1): each Hoist
   build ships its own docs index, and `@xh/hoist-docs`'s `next` dist-tag is its own unreleased
   next major version. If the install fails because a registry proxy does not carry
   `@xh/hoist-docs`, stop and tell the developer: their organization's npm proxy needs to allow
   it.
2. **Write the `.mcp.json` entry.** Create `.mcp.json` at the project root if it does not exist.
   Add or update the `hoist-docs` entry under `mcpServers`, and keep every other entry:

```json
{
  "mcpServers": {
    "hoist-docs": {
      "type": "stdio",
      "command": "node",
      "args": [
        "client-app/node_modules/@xh/hoist-docs/bin/hoist-docs.mjs"
      ]
    }
  }
}
```

   Point at the package's own launcher, as above, not at `node_modules/.bin/hoist-docs`.
3. **Remove the old hoist-react tools** if Phase 1 found any. Follow **hoist-react tools** in
   [references/remove-old-tools.md](references/remove-old-tools.md).
4. **Maven access for hoist-core's docs.** Hoist Docs fetches hoist-core's docs index from Maven
   Central (releases) or Sonatype's snapshot repository (snapshots), once per version. If the
   app's `build.gradle` resolves Hoist from an organization's mirror instead, ask the developer
   for the mirror's URL and add it to the entry's `env`: `HOIST_DOCS_MAVEN_REPO`, and
   `HOIST_DOCS_MAVEN_SNAPSHOT_REPO` for snapshots. Credentials go in `HOIST_DOCS_MAVEN_USER`
   and `HOIST_DOCS_MAVEN_PASSWORD`, set in the developer's environment rather than the
   committed file. Behind an HTTP proxy, add `NODE_USE_ENV_PROXY=1`.
5. **List the Grails client plugins** in `hoistDocsLibraries`, if Phase 1 found any. Follow
   Phase 3 in [references/client-plugins.md](references/client-plugins.md).

Phase 5 checks the server without a restart. Claude Code connects to it after the next restart.

## Phase 3.2: Declare the Plugin

The committed `.claude/settings.json` declares the plugin for the whole team. The declaration
turns the plugin on and keeps it current, but it does not install it. Each developer installs it
once per machine, at user scope, which covers every project and worktree. Claude Code also adds
a project-scope record when a session starts in the repo. That is expected.

The declaration has two parts:

- `extraKnownMarketplaces` registers the `hoist-ai` marketplace. `autoUpdate: true` keeps the
  plugin current, because Claude Code does not update a third-party marketplace by default.
- `enabledPlugins` turns the plugin on for the project.

```json
{
  "extraKnownMarketplaces": {
    "hoist-ai": {
      "source": { "source": "github", "repo": "xh/hoist-ai" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "xh@hoist-ai": true
  }
}
```

1. If `.claude/settings.json` does not exist, create it with the content above.
2. If it exists, merge into it. Keep every other key and entry.
3. If the file already sets `xh@hoist-ai` in `enabledPlugins`, to `true` or `false`, leave the
   value alone. `false` is a team's opt-out.
4. If a `hoist-ai` marketplace entry already exists with this source and lacks `autoUpdate` or
   sets it to `false`, set it to `true`.
5. If a `hoist-ai` entry exists with a different source, such as a branch or a local folder,
   leave it alone and name it in the Phase 6 report.
6. Never write this declaration to `.claude/settings.local.json`. That file is per developer, and
   the point of this phase is a declaration the whole team gets.
7. Add `Skill(xh:<name>)` to `permissions.allow` for each skill the plugin ships, so they run
   without a prompt. The skills are the folders beside this skill's own folder that hold a
   `SKILL.md`. Read the names from those folders, not from a fixed list, so the next run adds a
   new skill. Add the missing entries. Remove a `Skill(xh:<name>)` entry whose skill the plugin
   no longer ships, such as `onboard-app`, which this skill replaced. Keep every other entry.

Tell the developer to commit `.claude/settings.json`.

### Check This Machine's Install

Run `claude plugin list --json`. It lists records for every project on the machine. Keep the ones
with `id` `xh@hoist-ai` that have `scope` `user`, or a `projectPath` in this repo or its worktrees.
Ignore the rest. If `claude` is not on the `PATH`, skip this check and put the install command in
the Phase 6 report.

- **No record with `scope` `user`:** tell the developer the plugin has no user-scope install,
  give them `claude plugin install xh@hoist-ai --scope user`, and offer to run it for them. It
  takes effect in the next session. If they decline, put the command in the Phase 6 report.
- **A `user` record with an older `version` than this plugin's:** read this plugin's version from
  `.claude-plugin/plugin.json`, two folders above this skill's own folder. Tell the developer, and
  offer to run `claude plugin update xh@hoist-ai --scope user`. It takes effect after a restart.
- **Records with `scope` `project`:** expected. Claude Code adds one by itself when a session
  starts in a repo whose committed settings enable the plugin. Do not report them or remove them.
- **Records with `scope` `local`:** they come from an `xh@hoist-ai` entry in that folder's
  `.claude/settings.local.json`. Do not remove them
  now, because this session may be running from one. List them in the Phase 6 report, with the
  command to run from each `projectPath`: `claude plugin uninstall xh@hoist-ai --scope local`. It
  also removes the entry.

## Phase 3.5: Remove the Old hoist-core Tools

If `hoistCoreVersion` is before v45, skip this phase. `@xh/hoist` v91 requires hoist-core v45,
and the app fails at startup on an earlier one. Note in Phase 6: "@xh/hoist v91 requires
hoist-core v45: raise `hoistCoreVersion`."

Otherwise, if Phase 1 found the old hoist-core tools, follow **hoist-core tools** in
[references/remove-old-tools.md](references/remove-old-tools.md). It edits `build.gradle`, so it
asks the developer first.

## Phase 3.7: Update the Dev Tools

### hoist-dev-utils

Use the result from Phase 1, step 10. If it is "up to date", "too new for Hoist" or "SNAPSHOT",
change nothing.

**The newest compatible version is in the same major.** Offer the update:

1. Read the `CHANGELOG.md` entry for each release after the installed one, at the GitHub address in
   Phase 1, step 10. A minor or patch release can still need an app change, such as a removed config
   option or a package manager override.
2. Tell the developer what the update brings and which app changes it needs. Then ask: **"Update
   `@xh/hoist-dev-utils` from v[installed] to v[newest]? It changes the build. (yes/no)"**
3. After a yes, set the new version in `client-app/package.json`, in the same range style, and run
   the install command. Make the app changes from step 1.
4. Run the app's type check and its production build. If one fails and the CHANGELOG does not
   explain it, show the error and offer to put the old version back.
5. If the app's dev servers are running, tell the developer that Rsbuild needs a restart to use the
   new version. Do not restart it yourself.

**It is in a later major.** Do not change the version here. A major has its own upgrade steps, and
it can raise the minimum Node version. Give the developer:

- the upgrade notes for each major the update crosses, at
  `https://github.com/xh/hoist-dev-utils/blob/develop/docs/upgrade-notes/v{NN}-upgrade-notes.md`
- the minimum Node version from the reverse-lookup table, and the local one from `node --version`
- the app changes that the notes require, in one or two lines

Offer to follow the notes as a separate task after this check. If the installed version is below
the minimum, say that the app's `@xh/hoist` does not support it, so the update should not wait.

### Global commands

`npm install -g @xh/hoist-cli` puts `xh-server` and `xh-checkouts` on the `PATH`, so they run by
name in every app and worktree. It is optional: an app on hoist-dev-utils 17 or later has its own
copies in `client-app/node_modules/.bin/`. Use the result from Phase 1, step 11:

- **Not installed:** suggest it in one sentence, and offer to run the command.
- **Older than the latest:** offer to run the same command, which also updates.
- **Up to date, or not managed by npm:** change nothing.

Run it only after a yes, because it changes the developer's machine and not the app. It needs the
Node version in `npm view @xh/hoist-cli engines.node`. With a version manager such as nvm, the
install belongs to the active Node version, so tell the developer to repeat it after a switch. If
they decline, do not ask again in this run.

## Phase 4: Update the Guidance File

First fix the layout from Phase 1, step 6, so the Hoist sections land in the right file:

- **Move to `AGENTS.md`** (if the developer agreed): move the content of `CLAUDE.md` to
  `AGENTS.md`, in place of any pointer there. If the title names the file, update it. Text that
  only applies to Claude Code can stay in `CLAUDE.md`, below the import. Other tools may not follow
  `@` imports, so name any that the moved text uses in the Phase 6 report. Then search the repo
  for links to `CLAUDE.md`, and offer to point them at `AGENTS.md`. Check the repo's own rules for
  each file first. An edit to a comment can require more, such as a chart version bump under
  `helm/`. Tell the developer, and let them skip that file.
- **Merge both files** (if the developer agreed): move the text that only `CLAUDE.md` has into
  `AGENTS.md`. Where the two disagree, ask which one is right.
- **Add the import** when the guidance is in `AGENTS.md` and `CLAUDE.md` does not import it. Write
  `CLAUDE.md` with this one line:
  ```
  @AGENTS.md
  ```

Show the developer each change before you write it.

`Glob` for `**/check-app-setup/templates/claude-md-base.md` and read it. It covers both hoist-react
and hoist-core. It names no Hoist versions on purpose: agents read them from the package
manager and Gradle, so the file does not go stale after an upgrade.

1. Fill in the placeholders in the Commands section:
   - `{{PKG_MGR_INSTALL}}`: `yarn install`, `npm install`, or `pnpm install`, for the package
     manager from Phase 1.
   - `{{PKG_MGR_LINT}}`: `yarn lint`, `npm run lint`, or `pnpm lint`.
   - `{{TYPE_CHECK}}`: the app's own script, if `scripts` in `client-app/package.json` has one that
     runs `tsc` against the installed packages. The usual name is `typecheck`. Write it for the
     package manager, for example `pnpm typecheck` or `npm run typecheck`. If there is no such
     script, use `npx tsc --noEmit`.
   - `{{TYPE_CHECK_LOCAL}}`: the app's own script that runs `xh-checkouts typecheck`, if it has one.
     The usual name is `typecheck:local`. If there is no such script, use `xh-checkouts typecheck`.
   - `{{GRADLE_LOCKS}}`: if the app uses Gradle dependency locking (Phase 1, step 5), replace it
     with the line below. Add `-PrunHoistInline=false` to the command if the build reads
     `runHoistInline`. Otherwise delete the line.
   ```
   - After a server dependency or version change: `XH_CHECKOUTS=off ./gradlew dependencies --write-locks`. Keep the `XH_CHECKOUTS=off` prefix, because a run against a local hoist-core checkout wipes the lock state. Commit `gradle.lockfile` and `buildscript-gradle.lockfile` with the change. Never edit a lockfile by hand.
   ```
   Show only the project's own package manager. A "(or X)" alternative reads as a preference.
2. If Phase 1 found client plugins, add their section. Follow Phase 4 in
   [references/client-plugins.md](references/client-plugins.md).
3. If the guidance file exists:
   - Read the existing file.
   - Check which of the template's topics it already covers, under any heading. The template's own
     headings are "hoist-react", "hoist-core", "Hoist Reference Skills", "Writing Style",
     "Commands" and "Client Plugins". Older runs used "MCP Tools" for the reference section. A
     mature file often covers the same topics under its own headings.
   - Append a section only if the file does not cover its topic. The existing text is the team's
     own, so do not overwrite it or add a second copy of a topic.
   - If the file covers a topic under its own heading, compare the two. Offer only the lines that
     add a fact or correct an error, and put them in the team's section. If the two disagree about
     Hoist, check Hoist Docs or the docs in `client-app/node_modules/@xh/hoist/` to see which is
     right.
   - **Exception: the old full primer.** Older runs of this skill wrote a long "Architecture
     Primer" section, some with a "Models and Decorators" section after it. They copy docs that
     Hoist Docs serves for the installed version, so they go stale. Offer to replace both, and any
     line that points to them, with the rules in the template's "hoist-react" section. Keep any
     project-specific text the team added inside them.
   - **Exception: stale tooling text.** Text that names the tools from before Hoist Docs, or the
     old reference skills, is wrong for this app. **Agent docs** in
     [references/remove-old-tools.md](references/remove-old-tools.md) lists what to look for.
     Offer to replace the "Hoist Reference Skills" section with the generated one, and to fix
     each other sentence that names them. Keep project-specific text.
   - **Exception: a stale "Commands" section.** Compare it with the generated one. Offer to add
     the `xh-server` and `xh-checkouts` lines if they are missing, and to replace a plain `tsc`
     command with the app's own type check script. Keep project-specific text.
   - Show the user what will be added or replaced before writing.
4. If neither file existed: write the complete generated template to `./AGENTS.md`, and the import
   to `./CLAUDE.md`.

## Phase 5: Verify Hoist Docs

Check the server in a way that works without a restart, and in environments that block MCP.

1. **Start the server once, without MCP.** `Glob` for `**/check-app-setup/templates/hoist-docs-ping.sh`
   and run it with `bash` from the project root. It starts the project's Hoist Docs server over
   stdio, asks for `hoist-ping`, and prints the answer: the Hoist versions served, and any
   library not loaded, with the reason.
   - **hoist-react listed:** Hoist Docs works.
   - **`core` under "Not loaded"** with "has no docs-index artifact": hoist-core is before v45,
     which `@xh/hoist` v91 does not support. Otherwise the reason names the Maven problem. Behind
     a mirror or proxy, add the settings from the Maven step in Phase 3, and run the script again.
   - **A `hoistDocsLibraries` client plugin:** follow Phase 5 in
     [references/client-plugins.md](references/client-plugins.md).
   - **"Hoist Docs is not installed"**: the `client-app` install did not run. Surface it.
   - **"Hoist Docs did not start"**: surface the error.
2. **Opportunistic MCP ping.** Call `mcp__hoist-docs__hoist-ping` if the tool is in your
   context. Success means "MCP active". If the tool is not present, report "MCP entry written,
   will activate on next Claude Code restart (or remain dormant in MCP-blocked environments)".
   That is not an error.

## Phase 6: Report

Display a final summary that separates what works now from what waits for a restart:

```
## App Setup Check Complete

### Configuration
- **[Guidance file]:** [Created | Updated (added N sections) | Already up to date]
- **Guidance layout:** [`AGENTS.md`, imported by `CLAUDE.md` | Moved to that layout | `CLAUDE.md` only: move to `AGENTS.md` recommended | Broken: Claude Code does not load `AGENTS.md`]
- **`.mcp.json`:** [Created | Updated (added entries: <list>) | Already configured]
- **Plugin declaration:** [Added to `.claude/settings.json`: commit it | Turned on auto-update | Already present | Left alone: `hoist-ai` points at <source>]
- **Skill permissions:** [Added `Skill(xh:...)` for <names> | Already present]
- **Plugin install:** [User scope, version <v> | User scope, version <v> is older than <v>: run `claude plugin update xh@hoist-ai --scope user` | Installed at user scope: restart to load it | Not installed at user scope: run `claude plugin install xh@hoist-ai --scope user`]
- **Local installs:** [None | <projectPath>, version <v>: remove with `claude plugin uninstall xh@hoist-ai --scope local` from that folder]
- **Client plugins:** [None detected | the lines from Phase 6 in references/client-plugins.md]

### Dev Tools
- **hoist-dev-utils:** [v<v>, up to date | Updated from v<v> to v<v>: type check and build pass | v<v>, v<v> available: <upgrade notes link> | Below the v<v> that @xh/hoist v<v> requires: <upgrade notes link> | Requires a later @xh/hoist: run `/xh:hoist-upgrade` | Pre-release SNAPSHOT]
- **Global commands:** [`@xh/hoist-cli` v<v>, up to date | Installed v<v> | Updated to v<v> | v<v>, v<v> available: run `npm install -g @xh/hoist-cli` | Not installed: optional, run `npm install -g @xh/hoist-cli` | From <path>: left alone]

### Hoist Docs
- **Dependency:** [Added `@xh/hoist-docs` to `client-app` devDependencies | Already present]
- **MCP entry:** [Written | Already present] [; replaced the `hoist-react` entry]
- **Server check:** [Serves <libraries and versions from the ping script> | Failed: <reason>]
- **Not loaded:** [None | <library and reason>]
- **MCP runtime:** [Active (verified via ping) | Will activate on Claude Code restart, or remain dormant if the environment blocks MCP]
- **Removed:** [<old launchers, entries and settings removed> | Nothing to remove]
- **Old hoist-core tools:** [Removed, locks regenerated | Left in place at the developer's request: <list> | None]
- **hoist-core:** [Served by Hoist Docs | Unsupported version: @xh/hoist v91 requires hoist-core v45, raise `hoistCoreVersion`] [; below the recommended v<v>: <what does not work>]
- **Decorators:** [TC39 | v88 decorator migration unfinished: see the v88 upgrade notes]

### Reference skill
The `using-hoist-reference` skill, shipped by the `xh` plugin, loads itself when an agent writes
Hoist code or asks how Hoist works. No manual invocation needed.

### MCP-blocked environments
Hoist Docs has no CLI. If your environment blocks MCP traffic, agents read the docs that ship in
`client-app/node_modules/@xh/hoist/docs/`. The `.mcp.json` entry is harmless in this state and
works if MCP is allowed later.

### Next steps
{If @xh/hoist-docs was added:} Commit `client-app/package.json`, the lockfile and `.mcp.json`.
{If hoist-dev-utils was updated:} Commit `client-app/package.json`, the lockfile and any app changes.
Restart Claude Code to pick up new `.mcp.json` entries (skip if MCP is blocked in your
environment). Then start coding: the reference skill routes agents to framework docs and API
lookups.
```
