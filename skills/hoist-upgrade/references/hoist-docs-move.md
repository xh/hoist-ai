# Move to Hoist Docs

Read this file when a hop lands on `@xh/hoist` v91 or later, or bumps `hoistCoreVersion`, and
the app still has the agent tools that came before Hoist Docs. Hoist Docs replaces them at
`@xh/hoist` v91 and hoist-core v45. Both sections below send you to files in the `check-app-setup`
skill, which owns the setup and removal steps.

## Phase 3d: hoist-react tools

The v91 guide's "Switch Agents to Hoist Docs" step applies. Treat it as a mechanical change.

1. `Glob` for `**/check-app-setup/SKILL.md` and apply its Phase 3 from **Add the dependency**
   through **Maven access for hoist-core's docs**. Those steps add `@xh/hoist-docs`, write the
   `hoist-docs` entry, and remove the old entry, launchers and permissions.
2. Ask the Maven question only if `build.gradle` resolves Hoist from a mirror.
3. Fix the agent docs that name the old tools. `Glob` for
   `**/check-app-setup/references/remove-old-tools.md` and follow **Agent docs**.

Leave the bundled hoist-core tools to Phase 3e. Fill in the report's **Agent Tooling** section.

## Phase 3e, step 5: hoist-core tools

The old hoist-core tools are present if `bin/hoist-core-mcp` exists at the project root,
`build.gradle` defines `installHoistCoreTools`, or `.mcp.json` has a `hoist-core` entry.

**New `hoistCoreVersion` v45 or later.** Remove the tools. v45 publishes no
`io.xh:hoist-core-mcp`, so `installHoistCoreTools` fails. Do not run it. `Glob` for
`**/check-app-setup/references/remove-old-tools.md` and follow **hoist-core tools**. It edits
`build.gradle`, so show the developer the change first. Then regenerate the Gradle lockfiles as
in Phase 3e, step 4. Hoist Docs serves hoist-core from v45, once `@xh/hoist` is on v91 or later.
Note the removal in the upgrade report.

**New version before v45.** Leave the tools. Their launchers point at the old version's JAR.
Re-running `./gradlew installHoistCoreTools` refreshes them, but this skill does not maintain
these tools. Note under Next Steps that Hoist Docs replaces them at `@xh/hoist` v91 and
hoist-core v45.
