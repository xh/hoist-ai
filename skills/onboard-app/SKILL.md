---
name: onboard-app
description: Configure and verify AI setup for a Hoist project. Detects project type, generates CLAUDE.md, configures the Hoist Docs MCP server for @xh/hoist v91 and later, removes the reference tools that came before it, and verifies Hoist Docs in the current environment.
allowed-tools: Read, Glob, Grep, Bash, Write, Edit, mcp__hoist-docs__*
---

# Hoist Project Onboarding

Configure this Hoist project for AI-augmented development. Follow each phase in order.

## Hoist Project Structure

All Hoist applications share the same layout: a Grails/Groovy backend at the project root and
a React/TypeScript frontend in `client-app/`. Key locations:

- `client-app/package.json` -- frontend dependencies, including `@xh/hoist`
- `client-app/yarn.lock`, `client-app/package-lock.json`, or `client-app/pnpm-lock.yaml` --
  package manager lockfile
- `client-app/src/` -- frontend application source
- `build.gradle` -- Gradle build config with `hoist-core` dependency (direct or via client plugin)
- `gradle.properties` -- app metadata (`xhAppCode`, and typically `hoistCoreVersion` -- though
  this may be absent if `hoist-core` is provided transitively by a client-specific Grails plugin)
- `grails-app/` -- Grails controllers, services, domain classes

## Phase 1: Detect Project

1. **Detect package manager.** Check which lockfile exists in `client-app/`:
   - `yarn.lock` -- use `yarn` (e.g. `yarn install`, `yarn why`)
   - `package-lock.json` -- use `npm` (e.g. `npm install`, `npm ls`)
   - `pnpm-lock.yaml` -- use `pnpm` (e.g. `pnpm install`, `pnpm why`)
   Store the detected package manager for use throughout this skill.
2. Determine the installed `@xh/hoist` version. Read `client-app/package.json` and check
   `dependencies` for `@xh/hoist`.
   - **Direct dependency:** If `@xh/hoist` appears in `dependencies`, extract the version.
   - **Dist-tag spec:** The spec can be an npm dist-tag such as `next` instead of a version
     range. Then the app tracks hoist-react SNAPSHOTs ("canary mode"), and the spec has no
     version in it. Read the resolved version from `client-app/node_modules/@xh/hoist/package.json`, or
     from the lockfile if dependencies are not installed. Record canary mode for Phase 2.
   - **Transitive dependency:** If not found directly, `@xh/hoist` may be pulled in via a
     client-specific plugin. Run (from `client-app/`):
     - Yarn: `yarn why @xh/hoist`
     - npm: `npm ls @xh/hoist`
     - pnpm: `pnpm why @xh/hoist`
     Parse the output to find the resolved version and note which package depends on it.
   - If neither approach finds `@xh/hoist`, inform the user: "This does not appear to be a
     Hoist project -- `@xh/hoist` was not found as a direct or transitive dependency." Then stop.
3. **Detect client plugins.** Enterprise Hoist applications often use one or more client-specific
   plugins -- npm packages that wrap `@xh/hoist` (client-side) and/or Grails plugins that wrap
   `hoist-core` (server-side). These are important for AI agents to understand because they add
   an intermediate layer between the application and the core Hoist framework.

   **Naming convention:** Client plugins always include the word "hoist" in their name. This is
   the primary signal for detection on both sides -- look for any dependency containing "hoist"
   that is NOT published by XH (i.e. not `@xh/hoist` on npm or `io.xh:hoist-core` on Gradle).

   **Client-side (npm):**
   Scan `client-app/package.json` `dependencies` for packages containing "hoist" in their name
   that are NOT `@xh/hoist`. The typical naming convention is `clientname-hoist-react`.
   If `@xh/hoist` was detected as a transitive dependency in step 2, the package that pulls it
   in is itself a client plugin.

   For each detected client plugin, record:
   - Package name and current version
   - Whether it provides `@xh/hoist` transitively (from step 2)

   **Server-side (Grails):**
   Read `build.gradle` and look for dependencies containing "hoist" in their artifact name that
   are NOT `io.xh:hoist-core`. The typical naming convention is `clientname-hoist` (e.g.
   `com.clientname:clientname-hoist`). If `hoistCoreVersion` is NOT set directly in
   `gradle.properties`, check `build.gradle` for a client plugin dependency that may provide
   `hoist-core` transitively.

   For each detected server-side plugin, record:
   - Dependency coordinates (group:artifact:version)
   - Whether it provides `hoist-core` transitively

   Even when Hoist dependencies are provided transitively through client plugins, always verify
   the actual installed versions using the package manager (step 2 for npm) and Gradle's
   dependency graph (step 5 for hoist-core).

4. Confirm standard project structure: check that `build.gradle`, `grails-app/`, and
   `gradle.properties` exist at the project root.
5. Read `gradle.properties` and extract `hoistCoreVersion`. If a `gradle.lockfile` sits at the
   project root, the app uses Gradle dependency locking. Record that for Phase 4, and read the
   locked version with `grep '^io.xh:hoist-core:' gradle.lockfile`. It is the version the app
   builds with. If `hoistCoreVersion` is not present (i.e. it is inherited from a client-specific
   Grails plugin) and there is no lockfile, determine the resolved version using Gradle's
   dependency graph:
   ```bash
   XH_CHECKOUTS=off ./gradlew dependencies --configuration runtimeClasspath | grep hoist-core
   ```
   Record the resolved version and note that it is provided transitively.
6. Check for an existing `CLAUDE.md` at the project root.
7. Query npm for the latest stable `@xh/hoist` version:
   ```bash
   npm view @xh/hoist dist-tags.latest
   ```
   `npm view` is a registry-query command -- it works in any Node.js environment regardless of
   which package manager the project uses, since `npm` ships with Node itself. No need to
   route through the project's detected manager here.

   Compare the installed version (from step 2) to the latest available. Store both values for
   use in Phase 2. Note: `@xh/hoist` (hoist-react) is the primary upgrade signal -- it is the
   more frequently updated package and the one applications depend on most heavily. Upgrades to
   hoist-react drive the process and specify the required `hoist-core` version to match.

   **SNAPSHOT handling.** If the app is in canary mode (step 2) or the installed version
   contains `-SNAPSHOT` (e.g. `85.0.0-SNAPSHOT.1777529713059`), the developer is intentionally
   on a pre-release that is typically *ahead* of the published `latest` tag. Do not flag this as
   "behind latest". Semver comparison against `dist-tags.latest` will lie. Treat SNAPSHOT
   installs as up-to-date for upgrade-prompt purposes; surface "on a pre-release SNAPSHOT" in
   Phase 2's detection summary instead of an upgrade nudge.
<!-- legacy-api:start -->
8. **Detect the decorator style.** It picks the Models and Decorators section of the generated
   CLAUDE.md (Phase 4). Read `client-app/tsconfig.json`, and any config it `extends`:
   - `experimentalDecorators: true`: **legacy** decorators.
   - Otherwise: **TC39** decorators, with `accessor` fields.
   If no tsconfig can be read, use the installed `@xh/hoist` major from step 2: v88 or later is
   TC39, earlier is legacy.
<!-- legacy-api:end -->
9. **Check for Hoist Docs.** `@xh/hoist` v91 and later carry a `hoistDocs` key in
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

## Phase 2: Present Findings

Display a summary of what was detected:

```
## Project Detection Results

- **@xh/hoist (hoist-react):** v[version] [(direct | via [plugin name])] [(canary: tracks `next`)] ([up to date | upgrade available: v[latest]])
- **Decorators:** [TC39 | legacy]
- **Hoist Docs:** [Configured | Not configured] [; old tools to remove: <list>]
- **hoist-core:** v[version] [(direct | via [plugin name])]
- **Client plugins:** [None detected | See table below]
- **Existing CLAUDE.md:** [Yes -- merge needed | No -- will create fresh]
```

For both hoist-react and hoist-core, report the resolved version from the dependency manager
(npm/yarn for hoist-react, Gradle for hoist-core) and indicate whether the dependency is direct
or provided transitively via a client plugin.

If client plugins were detected in Phase 1, include a table:

```
### Client Plugins

| Plugin | Type | Version | Provides |
|--------|------|---------|----------|
| @clientname/hoist-toolkit | npm | 4.2.0 | @xh/hoist transitively |
| com.client:hoist-core-ext | Grails | 3.1.0 | hoist-core transitively |

These plugins add a client-specific layer between this app and the core Hoist
framework. They will be documented in CLAUDE.md so AI agents understand the
dependency chain.
```

Then list the planned actions:

```
### Planned Actions
- [Add | Verify] `@xh/hoist-docs` as a `client-app` dev dependency
- [Configure | Verify] the `hoist-docs` server in `.mcp.json` [, replacing the `hoist-react` entry]
- [Remove the old `bin/hoist-docs` / `bin/hoist-ts` launchers (if present)]
- [List the server-side client plugins in `hoistDocsLibraries` in `gradle.properties`]
- [Remove the old hoist-core tools (if present; asks first, edits `build.gradle`)]
- [hoist-core before v45: unsupported with @xh/hoist v91+, the app fails at startup; raise
  `hoistCoreVersion` to v45 or later]
- [Add | Verify] the `xh@hoist-ai` plugin declaration in `.claude/settings.json`, with auto-update on
- [Add | Verify] `Skill(xh:...)` permissions for the plugin's skills in `.claude/settings.json`
- Check that this machine installs the plugin at user scope
- [Create | Update] CLAUDE.md with Hoist conventions (~[N] lines)
- [Include client plugin documentation (if plugins detected)]
- Verify the reference tools in this environment
```

If the installed `@xh/hoist` is before v91, show this and stop:

```
### Hoist Upgrade Required

Your project is on @xh/hoist v[installed]. The Hoist reference tools for agents, Hoist Docs,
need @xh/hoist v91 or later, with hoist-core v45 or later. Without them, agents have no live
framework docs, API lookup or symbol search.

**Next step:** run `/xh:hoist-upgrade`, then run `/xh:onboard-app` again.
```

Do not configure anything for the older version. Skills cannot invoke other skills, so this is
a handoff to the developer.

If the installed version is v91 or later but behind the latest stable release, add this section
after the detection summary and BEFORE the "Proceed with setup?" confirmation:

```
### Hoist Upgrade Available

Your project is on @xh/hoist v[installed], but v[latest] is available.

**Recommendation:** Run `/xh:hoist-upgrade` to upgrade before completing onboarding.
```

Then ask: **"Would you like to upgrade first? (yes = run /xh:hoist-upgrade, no = continue with
current version)"**

- If yes: tell the developer to run `/xh:hoist-upgrade`, stop here, and tell them to run
  `/xh:onboard-app` again after the upgrade.
- If no: continue with onboarding on the current version.

If the installed version is already up to date, skip the upgrade recommendation and proceed
directly to:

Ask the user: **"Proceed with setup? (yes/no)"**

Wait for the user to confirm before making any changes. Do NOT write any files until the user says yes.

## Phase 3: Configure Hoist Docs

The MCP server must be configured at the project level (not via the plugin) because it runs from
the project's own `node_modules`. A `.mcp.json` entry is harmless in environments where MCP is
blocked: Claude Code simply won't connect to it, and the entry becomes functional automatically
if the environment later permits MCP.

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
5. **List the server-side client plugins.** Hoist Docs serves the docs index of each Grails
   library listed in `hoistDocsLibraries` in `gradle.properties`, at the version `gradle.lockfile`
   locks. Add the `group:artifact` of each server-side client plugin from Phase 1, step 3, with no
   version, comma-separated, and keep any entries already there:
   ```properties
   hoistDocsLibraries=com.clientname:clientname-hoist
   ```
   Do not list `io.xh:hoist-core`. Hoist Docs finds it without the entry. Phase 5 removes any
   plugin that publishes no docs index.

   Hoist Docs reads these versions, and hoist-core's version when a plugin brings it in, from
   `gradle.lockfile`. If the project has no `gradle.lockfile` (Phase 1, step 5), do not change
   the build. Name it in the Phase 6 report: enable dependency locking in `build.gradle`
   (`dependencyLocking { lockAllConfigurations() }`), run
   `XH_CHECKOUTS=off ./gradlew dependencies --write-locks`, and commit the lockfile. If the
   build reads `runHoistInline`, add `-PrunHoistInline=false`.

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
   new skill. Add the missing entries and keep every other entry.

Tell the developer to commit `.claude/settings.json`.

### Check This Machine's Install

Run `claude plugin list --json` and keep the records with `id` `xh@hoist-ai`. If `claude` is not
on the `PATH`, skip this check and put the install command in the Phase 6 report.

- **No record with `scope` `user`:** tell the developer the plugin has no user-scope install,
  give them `claude plugin install xh@hoist-ai --scope user`, and offer to run it for them. It
  takes effect in the next session. If they decline, put the command in the Phase 6 report.
- **Records with `scope` `project`:** expected. Claude Code adds one by itself when a session
  starts in a repo whose committed settings enable the plugin. Do not report them or remove them.
- **Records with `scope` `local` and a `projectPath` in this repo or its worktrees:** they come
  from an `xh@hoist-ai` entry in that folder's `.claude/settings.local.json`. Do not remove them
  now, because this session may be running from one. List them in the Phase 6 report, with the
  command to run from each `projectPath`: `claude plugin uninstall xh@hoist-ai --scope local`. It
  also removes the entry.

## Phase 3.5: Remove the Old hoist-core Tools

If `hoistCoreVersion` is before v45, skip this phase. `@xh/hoist` v91 requires hoist-core v45,
and the app fails at startup on an earlier one. Note in Phase 6: "@xh/hoist v91 requires
hoist-core v45 -- raise `hoistCoreVersion`."

Otherwise, if Phase 1 found the old hoist-core tools, follow **hoist-core tools** in
[references/remove-old-tools.md](references/remove-old-tools.md). It edits `build.gradle`, so it
asks the developer first.

## Phase 4: Generate CLAUDE.md

Locate the template files bundled with this skill. Use `Glob` to find the templates:
```
**/onboard-app/templates/claude-md-base.md
```
Read the base template from the matched path.

1. Read the base template. The base template includes both client-side (hoist-react) and
   server-side (hoist-core) documentation. Version substitution is not needed -- actual Hoist
   versions should be determined at runtime from the dependency managers rather than baked into
   CLAUDE.md where they can go stale.

   **Do** substitute the package-manager tokens in the Commands section to reflect the manager
   detected in Phase 1 (yarn for `yarn.lock`, npm for `package-lock.json`, pnpm for
   `pnpm-lock.yaml`):
   - `{{PKG_MGR_INSTALL}}` → `yarn install`, `npm install`, or `pnpm install`
   - `{{PKG_MGR_LINT}}` → `yarn lint`, `npm run lint`, or `pnpm lint`

   The generated CLAUDE.md should show only the commands that match the project's actual
   package manager -- not both with a "(or X)" parenthetical that implies a preference.

   **Do** replace `{{GRADLE_LOCKS}}` if the app uses Gradle dependency locking (Phase 1, step 5).
   Otherwise delete the line. Add `-PrunHoistInline=false` to the command if the build reads
   `runHoistInline`:
   ```
   - After a server dependency or version change: `XH_CHECKOUTS=off ./gradlew dependencies --write-locks`. Keep the `XH_CHECKOUTS=off` prefix, because a run against a local hoist-core checkout wipes the lock state. Commit `gradle.lockfile` and `buildscript-gradle.lockfile` with the change. Never edit a lockfile by hand.
   ```

   **Do** replace `{{MODEL_PRIMER}}` with the full content of the models template for the
   decorator style detected in Phase 1, from the same templates directory:
   - TC39: `claude-md-models-tc39.md`
   - legacy: `claude-md-models-legacy.md`

2. If client plugins were detected in Phase 1, also read `claude-md-client-plugins.md` from
   the same templates directory and append its content. Replace the placeholder table with a
   row for each detected plugin:
   - `{{PLUGIN_TABLE}}` -- one row per plugin: `| name | npm or Grails | version | what it provides |`
   - `{{PLUGIN_NOTES}}` -- for each npm plugin, note if it provides `@xh/hoist` transitively
     (meaning the app does not depend on `@xh/hoist` directly). For Grails plugins, note if
     `hoist-core` is provided transitively. Add a brief note advising AI agents to check
     plugin source/docs when changes touch plugin-provided APIs.
   If no client plugins were detected, skip this template entirely.
3. If an existing `CLAUDE.md` is present:
   - Read the existing file.
   - Check which Hoist sections are already present (look for headings like
     "Architecture Primer", "Models and Decorators", "MCP Tools", "hoist-core", "Writing Style",
     "Commands", "Client Plugins").
   - Append only sections that are missing. Do NOT overwrite or duplicate existing content.
   <!-- legacy-api:start -->
   - **Exception: a stale model primer.** Hoist primer text that teaches the other decorator
     style is wrong for this app. Older onboarding runs put the HoistModel example inside
     "Architecture Primer", not in a "Models and Decorators" section. Judge it by the
     primer's HoistModel code example, not by prose that only names an API. The primer is
     stale if the app uses TC39 decorators and the example declares `@observable` or
     `@bindable` fields without `accessor`, or calls `makeObservable(this)`. It is also stale
     if the app uses legacy decorators and the example uses `accessor` fields.
     Offer to replace the "Architecture Primer" and "Models and Decorators" sections with the
     generated ones. Keep any project-specific text the user added inside them.
   <!-- legacy-api:end -->
   - **Exception: stale tooling text.** Text that names the tools from before Hoist Docs, or the
     old reference skills, is wrong for this app. **Agent docs** in
     [references/remove-old-tools.md](references/remove-old-tools.md) lists what to look for.
     Offer to replace the "Hoist Reference Skills" section with the generated one, and to fix
     each other sentence that names them. Keep project-specific text.
   - Show the user what will be added or replaced before writing.
   - Preserve all existing project-specific content.
4. If no `CLAUDE.md` exists: write the complete generated template to `./CLAUDE.md`.

## Phase 5: Verify Hoist Docs

Check the server in a way that works without a restart, and in environments that block MCP.

1. **Start the server once, without MCP.** `Glob` for `**/onboard-app/templates/hoist-docs-ping.sh`
   and run it with `bash` from the project root. It starts the project's Hoist Docs server over
   stdio, asks for `hoist-ping`, and prints the answer: the Hoist versions served, and any
   library not loaded, with the reason. It needs no restart and works where MCP is blocked.
   - **hoist-react listed:** Hoist Docs works.
   - **`core` under "Not loaded"** with "has no docs-index artifact": hoist-core is before v45,
     which `@xh/hoist` v91 does not support. Otherwise the reason names the Maven problem. Behind
     a mirror or proxy, add the settings from the Maven step in Phase 3, and run the script again.
   - **A `hoistDocsLibraries` plugin under "Not loaded"** with "has no docs-index artifact": the
     plugin publishes no docs index. Remove it from `hoistDocsLibraries` and name it in the
     report. For another reason, keep the entry and surface the reason.
   - **A `hoistDocsLibraries` plugin neither listed nor under "Not loaded"**: the installed
     `@xh/hoist-docs` does not read `hoistDocsLibraries` yet. Keep the entry. It takes effect when
     the app updates `@xh/hoist-docs`.
   - **"Hoist Docs is not installed"**: the `client-app` install did not run. Surface it.
   - **"Hoist Docs did not start"**: surface the error.
2. **Opportunistic MCP ping.** Call `mcp__hoist-docs__hoist-ping` if the tool is in your context.
   Success → "MCP active". Tool not present → "MCP entry written, will activate on next Claude
   Code restart (or remain dormant in MCP-blocked environments)". Not an error.

If the environment blocks MCP, the `.mcp.json` entry is harmless, and it works if MCP is allowed
later. Hoist Docs has no CLI. Where MCP is blocked, agents read the docs that ship in
`client-app/node_modules/@xh/hoist/docs/`. Phase 6 must say clearly what works now and what
waits for a restart.

## Phase 6: Report

Display a final summary that distinguishes "working now" from "queued for activation":

```
## Onboarding Complete

### Configuration
- **CLAUDE.md:** [Created | Updated (added N sections) | Already up to date]
- **`.mcp.json`:** [Created | Updated (added entries: <list>) | Already configured]
- **Plugin declaration:** [Added to `.claude/settings.json` -- commit it | Turned on auto-update | Already present | Left alone: `hoist-ai` points at <source>]
- **Skill permissions:** [Added `Skill(xh:...)` for <names> | Already present]
- **Plugin install:** [User scope, version <v> | Installed at user scope -- restart to load it | Not installed at user scope -- run `claude plugin install xh@hoist-ai --scope user`]
- **Local installs:** [None | <projectPath>, version <v> -- remove with `claude plugin uninstall xh@hoist-ai --scope local` from that folder]
- **Client plugins:** [N plugin(s) documented | None detected]

### Hoist Docs
- **Dependency:** [Added `@xh/hoist-docs` to `client-app` devDependencies | Already present]
- **MCP entry:** [Written | Already present] [; replaced the `hoist-react` entry]
- **Server check:** [Serves <libraries and versions from the ping script> | Failed: <reason>]
- **Not loaded:** [None | <library and reason>]
- **Client plugin docs:** [Listed in `hoistDocsLibraries`: <plugins> | Removed <plugins>: no docs index | No server-side client plugins]
- **gradle.lockfile:** [Present | Missing: enable dependency locking, run `XH_CHECKOUTS=off ./gradlew dependencies --write-locks` (plus `-PrunHoistInline=false` if the build reads `runHoistInline`), and commit the lockfile]
- **MCP runtime:** [Active (verified via ping) | Will activate on Claude Code restart, or remain dormant if the environment blocks MCP]
- **Removed:** [<old launchers, entries and settings removed> | Nothing to remove]
- **Old hoist-core tools:** [Removed, locks regenerated | Left in place at the developer's request: <list> | None]
- **hoist-core:** [Served by Hoist Docs | Unsupported version: @xh/hoist v91 requires hoist-core v45 -- raise `hoistCoreVersion`]

### Reference skill
The `using-hoist-reference` skill, shipped by the `xh` plugin, loads itself when an agent writes
Hoist code or asks how Hoist works. No manual invocation needed.

### MCP-blocked environments
Hoist Docs has no CLI. If your environment blocks MCP traffic, agents read the docs that ship in
`client-app/node_modules/@xh/hoist/docs/`. The `.mcp.json` entry is harmless in this state and
works if MCP is allowed later.

### Next steps
{If @xh/hoist-docs was added:} Commit `client-app/package.json`, the lockfile and `.mcp.json`.
Restart Claude Code to pick up new `.mcp.json` entries (skip if MCP is blocked in your
environment). Then start coding -- the reference skill
routes agents to framework docs and API lookups.
```
