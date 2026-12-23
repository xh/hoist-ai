---
name: hoist-upgrade
description: |
  Guided upgrade of a Hoist app's `@xh/hoist` dependency across one or more major versions, one hop and one commit per major. It reads each major's upgrade notes from the installed package, applies the mechanical migrations and codemods, records judgment calls for review, bumps `hoistCoreVersion` and `@xh/hoist-dev-utils` to the newest compatible releases, regenerates any Gradle lockfiles, moves the app's agent tooling to Hoist Docs when it crosses v91, verifies the build, and reports. Why this matters: an unguided upgrade jumps straight to the target and skips the guides of the majors in between, so their renames and removed APIs surface later as runtime bugs. It bumps `@xh/hoist` alone, so a stale dev-utils breaks the build or dev server and a stale hoist-core fails at startup. It leaves `gradle.lockfile` pinned to the old hoist-core. TRIGGER when the user asks to upgrade, update or bump Hoist, `@xh/hoist` or hoist-react ("upgrade to v82", "move to Hoist 91", "we're three majors behind", "get on the latest Hoist"); asks to apply a Hoist upgrade guide or upgrade notes; or `check-app-setup` says the app is too old for Hoist Docs. SKIP for questions about what changed in a Hoist version with no upgrade asked, a bump of only hoist-core, hoist-dev-utils or a third-party library (React, ag-Grid, Grails), and setting up Hoist Docs on an app already on v91 or later (use `/xh:check-app-setup`).
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, mcp__hoist-docs__hoist-ping, mcp__hoist-docs__hoist-search-docs, mcp__hoist-docs__hoist-list-docs, mcp__hoist-docs__hoist-read-doc, mcp__hoist-docs__hoist-get-symbol, mcp__hoist-docs__hoist-search-symbols, mcp__hoist-docs__hoist-get-members, mcp__hoist-react__hoist-ping, mcp__hoist-react__hoist-search-docs, mcp__hoist-react__hoist-list-docs, mcp__hoist-react__hoist-read-doc, mcp__hoist-react__hoist-get-symbol, mcp__hoist-react__hoist-search-symbols, mcp__hoist-react__hoist-get-members
---

# Hoist Version Upgrade

Upgrade this Hoist project's `@xh/hoist` dependency between versions. Follow each phase in order.
This skill must work for apps from before Hoist Docs (`@xh/hoist` v91), so some steps depend on
the version that a hop lands on.

Read these reference files only when the step that names them applies:

- [references/canary.md](references/canary.md): the app tracks hoist-react SNAPSHOTs.
- [references/client-plugins.md](references/client-plugins.md): the app uses a Hoist client
  plugin.
- [references/hoist-docs-move.md](references/hoist-docs-move.md): the app still has the agent
  tools from before Hoist Docs.
- [references/report.md](references/report.md): the report template for Phase 5.

## Phase 1: Detect

Gather the project facts that the plan needs.

### 1. Parse arguments

Check `$ARGUMENTS` for a target version, such as `81.0.0` or `v81`. Strip any leading `v` and
keep the result for Phase 2. With no argument, Phase 2 asks the developer for a target.

### 2. Detect package manager

Check which lockfile exists in `client-app/`:
- `yarn.lock`: use `yarn` (`yarn install`, `yarn why`, `yarn lint`)
- `package-lock.json`: use `npm` (`npm install`, `npm ls`, `npm run lint`)
- `pnpm-lock.yaml`: use `pnpm` (`pnpm install`, `pnpm why`, `pnpm lint`)

Run all frontend commands in later phases from `client-app/` with this package manager.

### 3. Detect current @xh/hoist version

Read `client-app/package.json`. Find `@xh/hoist` in `dependencies` and take the numeric version
from its spec. For `^82.0.0-SNAPSHOT`, that is `82.0.0`.

If the spec is an npm dist-tag such as `next` instead of a version range, the app is in
**canary mode**. Read [references/canary.md](references/canary.md) now, and follow it at each
step it names.

If `@xh/hoist` is not a direct dependency, a client plugin can bring it in. Run from
`client-app/`:
- yarn: `yarn why @xh/hoist`
- npm: `npm ls @xh/hoist`
- pnpm: `pnpm why @xh/hoist`

If neither check finds `@xh/hoist`, tell the developer:
> "This does not appear to be a Hoist project. `@xh/hoist` was not found as a direct or
> transitive dependency."

Then stop.

### 4. Detect current @xh/hoist-dev-utils version

From the same `client-app/package.json`, read the `@xh/hoist-dev-utils` version in
`devDependencies`. This package is the app's build tooling, and its versions pair with
hoist-react versions. Some hoist-react releases require or recommend a newer dev-utils. A
mismatch fails at build or dev-server time, not at runtime. Keep the version for Phase 2.

### 5. Check for a dirty working tree

Run `git status --porcelain`. If it prints anything, tell the developer:
> "Your working tree has uncommitted changes. Please commit or stash them before the upgrade, so
> that you have a clean rollback point."

Make no changes until the tree is clean. Each hop commits with `git add -A`, so stray changes
would land in the upgrade commits.

### 6. Read hoist-core version

Read `gradle.properties` at the project root and get the `hoistCoreVersion` value.

If the file does not set it, the app can get hoist-core through a client-specific Grails plugin.
Check `build.gradle` for the plugin dependency, and note the hoist-core version it brings in if
you can find it.

**Detect Gradle dependency locking.** The app locks its server dependencies if a
`gradle.lockfile` sits at the project root, or `build.gradle` has a `dependencyLocking` block.
Record this for Phase 3e. Also record whether `build.gradle` or `gradle.properties` reads
`runHoistInline`, or guards locking on another inline flag.

In a locked app, also read the locked version: `grep '^io.xh:hoist-core:' gradle.lockfile`. It is
the version the app builds with, and it covers apps that get hoist-core through a plugin. If it
differs from `hoistCoreVersion`, the locks are stale. Note that in the plan, and regenerate them
in the first hop as in Phase 3e, step 4, even if that hop does not bump hoist-core.

**Assess server-side size.** Check `AGENTS.md` and `CLAUDE.md` for notes on server-side
complexity. Also scan the Grails app package, such as `grails-app/controllers/` and
`grails-app/services/`, for custom controllers and services. If the app has a lot of custom server
code, note it. A hoist-core bump then needs extra attention in the report.

### 7. Detect client plugins

Scan `client-app/package.json` for Hoist-related packages other than `@xh/hoist`, such as
`@client/hoist-plugin` or `@client/hoist-*`. Also read `AGENTS.md` and `CLAUDE.md` for plugin
notes or a plugin-to-Hoist version map. If you find a plugin, note its name, version and any
version map, and read [references/client-plugins.md](references/client-plugins.md).

## Phase 2: Plan

Present the upgrade plan for the developer to confirm. Make no changes until they confirm.

### 1. Determine target version

If Phase 1 got a target from the arguments, use it. In canary mode, choose the path as the
canary reference says.

With no target, list the published versions:
```bash
npm view @xh/hoist versions --json
```

`npm` ships with Node, so this registry query works whatever package manager the app uses.

Offer **stable releases only**: versions of the form `x.y.z` with no suffix. XH publishes many
`-SNAPSHOT` builds during development, and other prerelease tags such as `-rc` can appear. Never
suggest one of them as a target. List the stable versions newer than the installed one:
```
Available @xh/hoist versions (you have v{current}):

  v79.0.0
  v80.0.0
  v80.1.0
  v81.0.0  <- latest

What version would you like to upgrade to?
```

Wait for the developer to choose before you continue.

### 2. Determine version hop sequence

Each major version between current and target is a separate hop. Each major's upgrade notes
assume the app is on the major before it, so apply them in order. For example, v77 -> v81 gives
the sequence [v77->v78, v78->v79, v79->v80, v80->v81]. A minor jump within one major, such as
v80.0.0 -> v80.1.0, is a single hop.

### 3. Check version compatibility (hoist-core and hoist-dev-utils)

hoist-react ships a compatibility reference with tables that pair each hoist-react release with
its required and recommended **hoist-core** and **hoist-dev-utils** versions. Read it at
`client-app/node_modules/@xh/hoist/docs/version-compatibility.md`.

At plan time, that is the copy from the installed version. It may have no rows for the target
yet, so Phase 3f checks again after each hop's install. An older app may not have the doc, or
may have a copy with no dev-utils tables. If so, say so in the plan and rely on Phase 3f.

For the target version and each hop in between, note:
- **hoist-core:** Min Core Required and Recommended Core against the current
  `hoistCoreVersion`. Also check the hoist-core reverse-lookup table, because a hoist-core
  release can set a minimum hoist-react. Never plan a `hoistCoreVersion` whose minimum
  hoist-react is above the target. hoist-core v45 requires hoist-react v91, so an app already on
  hoist-core v45 can only target v91 or later.
- **hoist-dev-utils:** Min Dev-Utils Required and Recommended Dev-Utils against the app's
  current `@xh/hoist-dev-utils` from Phase 1. Also check the dev-utils reverse-lookup table.
  Each dev-utils major sets its own minimum hoist-react and can raise the minimum Node version.

**Plan the newest compatible version, not the bare minimum.** The Min and Recommended columns
set a floor. The planned version is the newest stable release that is compatible with the target
on every side:
- **hoist-core:** the newest release at or above Min Core Required and Recommended Core, in a
  major no higher than Max Core Tested, whose own minimum hoist-react is at or below the target.
  List the releases with
  `curl -s https://repo1.maven.org/maven2/io/xh/hoist-core/maven-metadata.xml`. If Maven Central
  is not reachable, ask the developer for the newest release in that major. Plan it even if the
  current `hoistCoreVersion` already meets the minimum.
- **hoist-dev-utils:** the newest release of the highest major whose minimum hoist-react is at or
  below the target, from `npm view @xh/hoist-dev-utils versions --json`. Skip prereleases.

Record each planned bump for the plan below.

### 4. Check guide availability

For each hop, check for a dedicated upgrade guide. Use Glob to look for:
```
client-app/node_modules/@xh/hoist/docs/upgrade-notes/v*-upgrade-notes.md
```

Match each hop's target version against the files. If a hop has no guide (versions before v73
have none), mark it "CHANGELOG-only" and tell the developer:
> "Note: No dedicated upgrade guide exists for v{target}. This hop will use CHANGELOG entries
> only, and guidance may be less thorough."

### 5. Client plugin confirmation

If Phase 1 found a client plugin, confirm how to handle it, as the client plugin reference says.
Do not continue until the developer answers.

### 6. Display the upgrade plan

```
## Upgrade Plan: @xh/hoist v{current} -> v{target}

| Hop | Guide Available | Difficulty |
|-----|-----------------|------------|
| v77 -> v78 | Yes (upgrade notes) | TBD (read during execution) |
| v78 -> v79 | Yes (upgrade notes) | TBD |
| ...

- **Branch:** upgrade/hoist-v{current}-to-v{target} (or existing branch if found)
- **Commits:** One per version hop
- **hoist-core:** {current version from gradle.properties} -> {newest compatible release, or "no change"}
- **hoist-dev-utils:** {current} -> {newest compatible release, or "no change"}
- **Server complexity:** {Minimal (stock) | Significant (custom controllers/services)}
- **Client plugins:** {Detected plugins, or "None detected"}
- **Package manager:** {detected package manager}
```

### 7. Confirm with developer

Ask: **"Proceed with this upgrade plan? (yes/no)"**

Wait for confirmation before you make any changes.

## Phase 3: Execute

Apply each hop in sequence. Never commit to `main` or `develop`. Those branches are shared, and
the developer reviews the upgrade on its own branch first.

### 3a. Branch setup (first hop only)

Check for existing branches with `git branch --list "upgrade/hoist-*" "hoist-upgrade-*"`. If a
branch matches, ask the developer if they want to reuse it. If none matches, or the developer
declines, create a new branch with `git checkout -b upgrade/hoist-v{current}-to-v{target}`.

Before any commit, check that the current branch is not `main` or `develop`.

### 3b. Bump version and install

In canary mode, follow the canary reference for this step.

Set `@xh/hoist` in `client-app/package.json` `dependencies` to the hop's target version, for
example `"@xh/hoist": "^{target}"`. Never write a caret range on a SNAPSHOT version. Under pnpm
it freezes to an exact pin that later updates cannot move.

Run the install command from `client-app/` to update the lockfile and install the new version.

Then remove duplicate packages. An in-place upgrade can leave an old copy of a package that the
new Hoist version needs at a newer version. `tsc` then fails inside Hoist with conflicting types.
- pnpm: `pnpm dedupe`, then `pnpm dedupe --check` to confirm.
- npm: `npm dedupe`.
- yarn 2+: `yarn dedupe`. Yarn 1 has no dedupe command. Use `npx yarn-deduplicate`, then
  `yarn install`.

The upgrade notes for version N ship with version N, so they are on disk only after this install.
A guide can ask for `package.json` and build-config edits before the install. You already
installed to read it, so apply those edits next. Then run the install and dedupe again.

### 3c. Read upgrade guide for this hop

Use the `Read` tool to read the upgrade notes from the filesystem:
```
client-app/node_modules/@xh/hoist/docs/upgrade-notes/v{TARGET}-upgrade-notes.md
```

Do not use the MCP doc tools for upgrade notes. The MCP server can still serve the previous
version's content after the install. The `Read` tool always shows the installed version.

For a version with no upgrade notes (before v73), read
`client-app/node_modules/@xh/hoist/CHANGELOG.md` and parse the `Breaking Changes` section for
the target version. Tell the developer:
> "No dedicated upgrade guide exists for this version. Using CHANGELOG breaking changes section.
> Guidance may be less thorough for this hop."

### 3d. Apply migrations

Read the upgrade guide carefully. For each migration step:

**Mechanical changes** (renames, import updates, CSS class changes):
1. Use the grep commands from the upgrade guide to find affected files in the project.
2. Apply the changes with the Edit tool.
3. Grep again to confirm that the old patterns are gone.

**Codemods** (scripts the guide tells you to run, shipped under
`client-app/node_modules/@xh/hoist/docs/codemod/`):
1. Run each one as the guide directs. Use its dry-run flag first if it has one.
2. Do not hand-edit changes that a codemod makes.
3. Record each spot the codemod reports it could not convert as a judgment call.

**Judgment calls** (behavior changes, several replacement options, architectural decisions):
1. Do not apply them. The developer decides.
2. Use grep to find affected files.
3. Record the item with its description, the affected files, and the guide's recommendation.
4. The upgrade report lists them for the developer to review.

To check a new API shape, prefer the before and after code examples in the upgrade guide. The
MCP server reads the installed version only at startup. Until Phase 4 reconnects it, its docs
and symbols describe the version from before the upgrade. Do not use the MCP tools between the
first install and that reconnect. Instead:
- On a hop to v90 or earlier, use the hoist-react CLI from `client-app/`:
  `npx hoist-ts search|symbol|members` and `npx hoist-docs search|read`. It reads the installed
  version on each call.
- On a hop to v91 or later, `@xh/hoist` ships no CLI, and `npx hoist-docs` runs the Hoist Docs
  server instead. `Read` the docs and TypeScript source under `client-app/node_modules/@xh/hoist/`.

**Agent tooling at v91.** When a hop lands on v91 or later, and the app still uses the tools
bundled with `@xh/hoist` (a `hoist-react` entry in `.mcp.json`, or `bin/hoist-docs` and
`bin/hoist-ts` launchers), follow **Phase 3d: hoist-react tools** in
[references/hoist-docs-move.md](references/hoist-docs-move.md). If the app never had a
`hoist-react` entry, do not add Hoist Docs unasked. List it under Next Steps instead.

### 3e. Check and bump hoist-core version

Parse the upgrade guide's "Prerequisites" section for hoist-core version requirements, such as
"hoist-core >= v36.1". Cross-check them against the compatibility rows noted in Phase 2. If the
guide and the tables differ, honor the stricter requirement.

If you find a requirement, compare it against the current `hoistCoreVersion` from Phase 1.

Bump hoist-core in this hop if the current version is below the hop's requirement, or if this is
the last hop and the current version is below the version planned in Phase 2. Bump to the newest
release that is compatible with this hop's target, by the rules in Phase 2, step 3. On the last
hop, that is the planned version. Never bump to the bare minimum when a newer compatible release
exists.

To bump:
1. Set `hoistCoreVersion` in `gradle.properties` to that version.
2. Note this change prominently for the upgrade report.
3. If the project has significant server-side code (Phase 1), add a prominent warning that the
   hoist-core upgrade may need more server-side review.
4. **Regenerate the Gradle lockfiles** if the app uses dependency locking (Phase 1). Gradle does
   not update a lockfile when a version changes. A raised version fails the build, and a lowered
   one passes and keeps the old version. Do this after every edit this hop makes to
   `gradle.properties` or `build.gradle`, including the removal in step 5. From the project root:
   ```bash
   XH_CHECKOUTS=off ./gradlew dependencies --write-locks
   ```
   `XH_CHECKOUTS=off` ignores any hoist-core checkout in `xh-checkouts.local.json`. A run against
   a local checkout wipes the lock state. If the build still reads `runHoistInline`, add
   `-PrunHoistInline=false`. If it guards locking on another inline flag, pass that flag as
   `false` too.
   If step 5 removed the install snippet, delete `gradle.lockfile` before the run.
   `--write-locks` keeps the entries of a configuration that no longer exists. Then check that
   `grep '^io.xh:hoist-core:' gradle.lockfile` shows the new version. Commit `gradle.lockfile`
   and `buildscript-gradle.lockfile` in the hop commit. Do not edit a lockfile by hand. If the
   run fails, show the error and stop for the developer. For details, read the hoist-core
   "Dependency Locking" doc if the reference tools serve it.
5. **Handle the old hoist-core tools** if the project has them: `bin/hoist-core-mcp`,
   `installHoistCoreTools` in `build.gradle`, or a `hoist-core` entry in `.mcp.json`. Follow
   **Phase 3e, step 5: hoist-core tools** in
   [references/hoist-docs-move.md](references/hoist-docs-move.md). On v45 or later it removes
   them. Never run `installHoistCoreTools` there. It fails, because v45 publishes no
   `io.xh:hoist-core-mcp`.

### 3f. Check and bump hoist-dev-utils version

Read `client-app/node_modules/@xh/hoist/docs/version-compatibility.md` again. It now shows this
hop's just-installed target version. Compare the target's Min and Recommended Dev-Utils against
the app's current `@xh/hoist-dev-utils`. The upgrade guide's "Prerequisites" section can also
state a dev-utils requirement. Honor the stricter of the two.

Bump dev-utils if a bump is required or recommended, or if this is the last hop and the version
planned in Phase 2 is newer than the current one:
1. Set `@xh/hoist-dev-utils` in `client-app/package.json` `devDependencies` to the newest
   release compatible with this hop's target, by the rules in Phase 2, step 3. Never use the
   bare minimum when a newer compatible release exists. Run the install command again from
   `client-app/`. The bump belongs to this hop, so `package.json` and the lockfile land together
   in the hop commit.
2. Apply the upgrade notes of each dev-utils major this hop crosses. dev-utils majors carry their
   own breaking changes: Node version floors, build-config changes up to a change of bundler,
   script, Gradle and CI flag changes, and eslint-config migrations.
   - Read `docs/upgrade-notes/v{NN}-upgrade-notes.md` in
     `client-app/node_modules/@xh/hoist-dev-utils/`. If a major has no notes, read its section
     of `CHANGELOG.md` in the same package.
   - If the installed package does not include these files, fetch the same paths from
     `https://raw.githubusercontent.com/xh/hoist-dev-utils/develop/`. If GitHub is not reachable,
     use the dev-utils reverse-lookup table in the version-compatibility doc.
   - Apply the mechanical steps as part of this hop's commit. Record the rest as judgment calls,
     including any step that each developer must do on their own machine.
   - Check that the local Node version meets any new floor (`node --version`).
3. If the app uses pnpm, or adopts it in this upgrade, it needs dev-utils 14 or later. pnpm also
   requires the app to declare every package it imports directly. Yarn's hoisting hid these
   phantom dependencies, and under pnpm they fail to resolve.
4. Note the bump prominently for the upgrade report.

If the current dev-utils is already the newest compatible release, do nothing.

### 3g. Handle client plugin version (if applicable)

If Phase 1 found a client plugin, bump it as the client plugin reference says.

### 3h. Commit this hop

```bash
git add -A
git commit -m "Upgrade @xh/hoist v{FROM} -> v{TO}"
```

### 3i. Progress reporting

After each hop, show a short status for the whole sequence:

```
## Upgrade Progress: v{start} -> v{end}

[completed] v77 -> v78 (TRIVIAL) - N changes applied, M judgment calls
[in progress] v78 -> v79
[pending] v79 -> v80
```

For a hop the guide rates MEDIUM or higher, consider running `npx tsc --noEmit` before the next
hop, so that problems do not compound. Otherwise, leave verification to Phase 4.

### 3j. Refresh agent docs (after the last hop)

The app's agent docs can still teach APIs that the upgrade removed. `AGENTS.md` or
`CLAUDE.md` is the main one. Check both, `.claude/rules/`, and other docs written for agents.

1. Re-run the "find affected files" greps from each hop's guide, and from the dev-utils upgrade
   notes used in 3f, against these docs. Some codemods change source files only, so also search
   these docs for the old patterns that each codemod replaced. Review any doc text that a codemod
   reported but did not change. Fix each hit, or record it as a judgment call if the text is
   project-specific.
<!-- legacy-api:start -->
2. If the upgrade lands on v88 or later and `AGENTS.md` or `CLAUDE.md` holds the Hoist primer from
   `/xh:check-app-setup` (an "Architecture Primer" heading), judge the primer by its HoistModel
   code example. If the example declares `@observable` or `@bindable` fields without `accessor`,
   or calls `makeObservable(this)`, it teaches the decorators that v88 removed. Regenerate the
   "Architecture Primer" and "Models and Decorators" sections. `Glob` for
   `**/check-app-setup/templates/claude-md-base.md`, and follow the merge rules in that skill's
   Phase 4 for an existing guidance file. Keep project-specific text, and show the developer the
   diff before writing.
<!-- legacy-api:end -->
3. Commit any changes on their own:
   ```bash
   git commit -am "Refresh agent docs for @xh/hoist v{TO}"
   ```

## Phase 4: Verify

After all hops are complete, verify the upgrade. The checks that read `node_modules` always run,
because they always show the upgraded version. The MCP reconnect is optional, and you can skip it
where the environment blocks MCP.

### 1. Verify the upgraded developer-tools surfaces

**On v91 or later: Hoist Docs (always run, if the app uses it).** `Glob` for
`**/check-app-setup/templates/hoist-docs-ping.sh` and run it with `bash` from the project root. It
starts the project's Hoist Docs server once, without MCP, and prints the versions it serves,
with the reason for any library not loaded. Confirm it lists the upgraded `@xh/hoist` version and
hoist-core. If `core` is under "Not loaded" and hoist-core is before v45, Phase 3e missed a
required bump, and the app fails at startup. Interpret other results as in the check-app-setup
skill's Phase 5. Surface any errors before you continue.

**Before v91: hoist-react CLI (always run).** From `client-app/`, run `npx hoist-docs index`.
It reads from `client-app/node_modules/@xh/hoist/`, so it always shows the just-installed
version. A clean docs index confirms that the upgraded surface is reachable. Surface any errors
before you continue.

**MCP reconnect (only if MCP is part of your workflow).** The MCP server still serves the types
and docs of the version from before the upgrade. If this upgrade switched the app to Hoist Docs,
the new `hoist-docs` server needs a restart of Claude Code, not `/mcp`. Otherwise, ask the
developer:

> "If you use MCP in this environment, please run `/mcp` in Claude Code to reconnect the
> Hoist reference server ({hoist-docs | hoist-react}), then say 'continue'. If you don't use
> MCP (for example, in MCP-blocked enterprise environments), say 'skip'. The check above
> already reflects the upgrade."

After 'continue', call `hoist-ping` on that server (`mcp__hoist-docs__hoist-ping` or
`mcp__hoist-react__hoist-ping`) to confirm. After 'skip', or if the ping fails or the tool is not
in your context, continue without error. The check above is enough.

### 2. TypeScript compilation

Run `npx tsc --noEmit` from `client-app/`. Report pass or fail.

### 3. Lint

Run the project's lint command from `client-app/` with the detected package manager. Report pass
or fail.

### 4. Build, dev server, and tests

`tsc` and lint miss problems that only show up when the app builds, boots, or runs its tests.
Run these when any hop crossed a major version, or when `@xh/hoist-dev-utils` changed:

- **Production build.** Run the app's build script from `client-app/` (for example `pnpm build`).
  Report pass or fail.
- **Dev server.** Start Rsbuild with `xh-server` by the rules in the `dev-servers` skill, and wait
  until it is up or fails. If Rsbuild already runs in this checkout, it still uses the old
  packages, so ask before you restart it. If `xh-server` is not on the `PATH` or in
  `client-app/node_modules/.bin`, ask before you start the app's start script in the background
  instead. Read the log for compile errors. Report pass or fail. If the developer can open the
  app, ask them to check the browser console for errors at startup. Then stop the server if you
  started it.
- **Tests.** If the app has a unit or E2E test suite (for example a `test` or `test:e2e`
  script, or a Playwright config), run it. E2E tests can need the running app and server. Ask
  the developer before you start them. Report pass or fail per suite.

If `xh-checkouts.local.json` exists at the project root, the dev server and the tests build against
the local checkouts it lists, not the upgraded releases. Set `XH_CHECKOUTS=off` for the test run,
and pass `--rsbuild-env XH_CHECKOUTS=off` to `xh-server`.

### 5. Guided verification

If the final version's upgrade guide has a verification checklist, present it to the developer
and work through each item.

If verification fails, show the errors and work with the developer to fix them before the
report. If the dev server or a production build fails with bundler or loader errors, suspect a
missed hoist-dev-utils pairing first. A dev-utils mismatch shows up at build or dev-server time,
not at runtime. Check the version-compatibility doc (Phase 2, step 3) and the app's build config
again before you debug app code.

## Phase 5: Report

Read [references/report.md](references/report.md) and render the summary it describes directly in
the chat. Do not write a report file. The conversation is the record, and the developer can ask
you to save it somewhere if they want a copy.
