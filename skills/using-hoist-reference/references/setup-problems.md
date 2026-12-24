# Hoist Docs Setup Problems

Read this when `hoist-ping` lists a library under "Not loaded", or when the project still has
the reference tools that came before Hoist Docs.

## A library is not loaded

`hoist-ping` gives the reason for each library it did not load:

- **A Maven error for hoist-core.** Behind an organization's Maven mirror, set
  `HOIST_DOCS_MAVEN_REPO` and `HOIST_DOCS_MAVEN_SNAPSHOT_REPO` in the `env` of the `hoist-docs`
  entry. If the mirror needs credentials, also set `HOIST_DOCS_MAVEN_USER` and
  `HOIST_DOCS_MAVEN_PASSWORD`. Behind an HTTP proxy, also set `NODE_USE_ENV_PROXY=1`.
- **No hoist-core version found.** hoist-core probably comes through a client plugin, and the
  project has no `gradle.lockfile`, where Hoist Docs reads the version. Recommend dependency
  locking: add `dependencyLocking { lockAllConfigurations() }` to `build.gradle`, run
  `XH_CHECKOUTS=off ./gradlew dependencies --write-locks`, and commit the lockfile. Add
  `-PrunHoistInline=false` if the build reads `runHoistInline`.
- **hoist-core has no docs-index artifact.** hoist-core is before v45, which `@xh/hoist` v91
  does not support. The app fails at startup. Tell the user to raise `hoistCoreVersion`.
- **A `hoistDocsLibraries` plugin did not load.** Usually the plugin publishes no docs index, or
  `HOIST_DOCS_MAVEN_REPO` does not point at the repository that hosts it.

## Old tools are still in the project

The project can still have the tools that came before Hoist Docs: `bin/hoist-docs`,
`bin/hoist-ts`, `bin/hoist-core-*`, a `hoist-react` or `hoist-core` entry in `.mcp.json`, or
`installHoistCoreTools` in `build.gradle`. If it has any of them, offer to run `/xh:check-app-setup`,
which removes them.
