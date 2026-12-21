# Remove the Tools from Before Hoist Docs

Before Hoist Docs, `@xh/hoist` shipped its own MCP server and CLI, and hoist-core v39 to v44
shipped theirs in a fat JAR. Apps on `@xh/hoist` v91 and hoist-core v45 have neither, so the old
tools only cause errors. A `hoist-react` entry in `.mcp.json` runs a file that v91 does not ship.
A `bin/hoist-docs` launcher starts the Hoist Docs server instead of answering a query. The
hoist-core launchers run a JAR that `./gradlew clean` deletes, and `installHoistCoreTools` fails
to resolve on v45.

`/xh:check-app-setup` and `/xh:hoist-upgrade` both follow this file. Each section stands alone.

## hoist-react tools

Apply these with the Hoist Docs setup. They touch no build files, so they need no separate
confirmation.

1. **Remove the `hoist-react` entry** from `.mcp.json`. Keep the other entries. If the entry ran
   a script in the project, such as `.claude/start-hoist-react-mcp.sh`, delete that script too.
2. **Remove the launchers.** If `bin/hoist-docs` or `bin/hoist-ts` exist, and their second line
   is `# hoist-ai-launcher: hoist-react/...`, delete them. If either file lacks that stamp, a
   developer wrote it. Leave it and name it in the report. If `.gitignore` lists
   `bin/hoist-docs` or `bin/hoist-ts`, remove those lines.
3. **Update the settings.** In `.claude/settings.json` and `.claude/settings.local.json`, if
   present:
   - In `enabledMcpjsonServers`, replace `hoist-react` with `hoist-docs`.
   - In `permissions.allow`, replace `mcp__hoist-react__*` with `mcp__hoist-docs__*`. Remove
     `Bash(npx hoist-docs:*)`, `Bash(npx hoist-ts:*)`, `Bash(./bin/hoist-docs:*)`,
     `Bash(./bin/hoist-ts:*)`, `Skill(xh:using-hoist-react-reference)` and
     `Skill(xh:using-hoist-core-reference)`.

   Do not add permissions the files did not grant before.

## hoist-core tools

Apply these only when `hoistCoreVersion` is v45 or later. Before v45 the app cannot use Hoist
Docs for hoist-core, and removing the tools leaves it with no hoist-core reference.

The tools are present if the project has any of these: `bin/hoist-core-mcp`, a `hoist-core`
entry in `.mcp.json`, or `installHoistCoreTools` or a `hoistCoreCli` configuration in
`build.gradle`. An older setup can start the server from a script, such as
`.claude/start-hoist-core-mcp.sh` or `mcp/bootstrap.sh`, with its own Gradle configuration and
task to fetch the server JAR. Those are part of the tools too.

1. **Find the install snippet in `build.gradle`.** Look for its markers:

       grep -nE '^// (hoist-ai-snippet|end hoist-ai-snippet)' build.gradle

   The snippet runs from `// hoist-ai-snippet: hoist-core-install/v<N>` to
   `// end hoist-ai-snippet`. If the markers are missing, find its parts: the
   `configurations { hoistCoreCli }` block, any `hoistCoreCli ...` dependency, the
   `configurations.hoistCoreCli.withDependencies` block, and the `installHoistCoreTools` task.
2. **Show the developer what will be removed, and ask before you edit.** The change touches the
   build, so the developer decides:
   - The install snippet in `build.gradle`.
   - The launchers `bin/hoist-core-mcp`, `bin/hoist-core-docs`, `bin/hoist-core-symbols` and
     their `.bat` copies. Also remove their lines from `bin/.gitignore`, and delete that file if
     nothing is left in it.
   - The `hoist-core` entry in `.mcp.json`. Keep the other entries.
   - Any script that entry ran, with the Gradle configuration and task that fetch its JAR.
   - In `.claude/settings.json` and `.claude/settings.local.json`: `hoist-core` in
     `enabledMcpjsonServers`, and the `mcp__hoist-core__*`, `Bash(./bin/hoist-core-*)` and
     `Bash(./gradlew installHoistCoreTools:*)` permissions. If a file allowed them, make sure it
     allows `mcp__hoist-docs__*` and enables `hoist-docs` in their place.
3. **Apply the removal** with Edit, then delete the launchers.
4. **Regenerate the Gradle locks** if a `gradle.lockfile` sits at the project root. Delete
   `gradle.lockfile` first, because `--write-locks` keeps the entries of a configuration that no
   longer exists. Then run, from the project root:

       XH_CHECKOUTS=off ./gradlew dependencies --write-locks

   `XH_CHECKOUTS=off` ignores any local hoist-core checkout, which would wipe the lock state. If
   the build reads `runHoistInline`, add `-PrunHoistInline=false`. Tell the developer to commit
   `gradle.lockfile` and `buildscript-gradle.lockfile` with the `build.gradle` change.

If the developer declines, name the leftovers in the report.

## Agent docs

Text in `CLAUDE.md`, `AGENTS.md` or other agent docs that names the old tools sends agents to
tools that no longer exist. Look for:

- `./bin/hoist-docs`, `./bin/hoist-ts`, `npx hoist-docs` and `npx hoist-ts`
- `mcp__hoist-react__` and `mcp__hoist-core__`
- `./bin/hoist-core-docs`, `./bin/hoist-core-symbols` and `installHoistCoreTools`
- the skill names `using-hoist-react-reference` and `using-hoist-core-reference`, which the
  `using-hoist-reference` skill replaced
- `onboard-app` and `/xh:onboard-app`, which `check-app-setup` replaced

Offer to point each one at the Hoist Docs tools (`mcp__hoist-docs__*`) or the new skill. Keep
the project-specific text around it.
