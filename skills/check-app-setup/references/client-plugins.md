# Client Plugins

Read this when Phase 1 finds a client plugin. A client plugin is a package that a client
organization publishes to wrap Hoist: an npm package that wraps `@xh/hoist`, or a Grails plugin
that wraps `hoist-core`. It adds a layer between the app and the framework. Agents need to know
about it, because it can extend, override or restrict Hoist defaults, and it can bring in the
Hoist version the app runs.

Each section below belongs to one phase of `check-app-setup`.

## Phase 1: What to record

**npm.** The plugin name usually follows `clientname-hoist-react`. For each one, record:

- The package name and the installed version.
- Whether it brings in `@xh/hoist` transitively. Phase 1, step 2 found this.

**Grails.** The plugin coordinates usually follow `com.clientname:clientname-hoist`. For each
one, record:

- The coordinates, as `group:artifact:version`.
- Whether it brings in `hoist-core` transitively. If `gradle.properties` does not set
  `hoistCoreVersion`, a Grails plugin is the likely source.

Read the Hoist versions from the package manager and from Gradle, as Phase 1 says, even when a
plugin brings them in. The plugin's own declared range can differ from the resolved version.

## Phase 2: Findings table

Add this table after the detection summary:

```
### Client Plugins

| Plugin | Type | Version | Provides |
|--------|------|---------|----------|
| @clientname/hoist-toolkit | npm | 4.2.0 | @xh/hoist transitively |
| com.client:hoist-core-ext | Grails | 3.1.0 | hoist-core transitively |

These plugins add a client-specific layer between this app and the core Hoist
framework. They will be documented in [guidance file] so AI agents understand the
dependency chain.
```

Add these planned actions:

- List the Grails plugins in `hoistDocsLibraries` in `gradle.properties`.
- Include client plugin documentation in the guidance file.

## Phase 3: List the Grails plugins for Hoist Docs

Hoist Docs serves the docs index of each Grails library listed in `hoistDocsLibraries` in
`gradle.properties`, at the version that `gradle.lockfile` locks. Add the `group:artifact` of
each Grails plugin, with no version, comma-separated. Keep any entries already there:

```properties
hoistDocsLibraries=com.clientname:clientname-hoist
```

Do not list `io.xh:hoist-core`. Hoist Docs finds it without the entry. Phase 5 removes any plugin
that publishes no docs index.

Hoist Docs reads these versions from `gradle.lockfile`. It also reads hoist-core's version there
when a plugin brings hoist-core in. If the project has no `gradle.lockfile` (Phase 1, step 5), do
not change the build. Name it in the Phase 6 report: enable dependency locking in `build.gradle`
(`dependencyLocking { lockAllConfigurations() }`), run
`XH_CHECKOUTS=off ./gradlew dependencies --write-locks`, and commit the lockfile. If the build
reads `runHoistInline`, add `-PrunHoistInline=false`.

## Phase 4: Guidance file section

Read `claude-md-client-plugins.md` from the folder that holds `claude-md-base.md`, and append it
to the generated text. Replace its placeholders:

- `{{PLUGIN_TABLE}}`: one row per plugin, `| name | npm or Grails | what it provides | docs |`. Leave
  out the version, because it goes stale. For the docs cell, find the plugin's main doc:
  - **npm:** look for `docs/README.md` or `README.md` in the installed package. If its
    `package.json` has a `hoistDocs` key, Hoist Docs serves the plugin. Give the doc id, which is
    the key's `id`, a colon and the path, for example `acme:docs/README.md`. Otherwise give the
    path under `client-app/node_modules/`.
  - **Grails:** if Hoist Docs serves the plugin, give the doc id from `hoist-list-docs`.
  - Read the doc to confirm that it exists and is useful. If there is none, write "None".
- `{{PLUGIN_NOTES}}`: for each npm plugin, say whether it brings in `@xh/hoist` transitively, so
  that the app does not depend on `@xh/hoist` directly. For each Grails plugin, say whether it
  brings in `hoist-core`.

## Phase 5: Plugins in the ping result

Read the `hoist-docs-ping.sh` output for each plugin in `hoistDocsLibraries`:

- **Under "Not loaded" with "has no docs-index artifact":** the plugin publishes no docs index.
  Remove it from `hoistDocsLibraries` and name it in the report.
- **Under "Not loaded" for another reason:** keep the entry and surface the reason.
- **Neither listed nor under "Not loaded":** the installed `@xh/hoist-docs` does not read
  `hoistDocsLibraries` yet. Keep the entry. It takes effect when the app updates
  `@xh/hoist-docs`.

## Phase 6: Report lines

```
- **Client plugins:** [N plugin(s) documented]
- **Client plugin docs:** [Listed in `hoistDocsLibraries`: <plugins> | Removed <plugins>: no docs index]
- **gradle.lockfile:** [Present | Missing: enable dependency locking, run `XH_CHECKOUTS=off ./gradlew dependencies --write-locks` (plus `-PrunHoistInline=false` if the build reads `runHoistInline`), and commit the lockfile]
```
