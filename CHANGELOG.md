# Changelog

## 2.3.1 - 2027-01-01

* `right-size`: always shows the menu of options when it reviews written code, not only a verdict on
  each mechanism. Each open case in a PR description now says why it is acceptable.
* `clear-writing`: no longer gives two rules for when to run the linter. Short text, such as one
  CHANGELOG bullet, gets a check by hand.

## 2.3.0 - 2026-12-29

* New `curate-changelog` skill merges the entries for a release into one short, ordered entry. It
  has separate rules for libraries and for apps, and covers client plugins and Gradle projects. It
  works on the block that a release assembles in `CHANGELOG.md`, or on the fragments before that.
* `check-app-setup`: the guidance template tells agents to curate the changelog as part of a
  release.

## 2.2.1 - 2026-12-23

* All skills: shorter descriptions, within the 1024 characters that the Agent Skills spec allows.
  GitHub Copilot CLI refused to load any skill in the plugin before this change.

## 2.2.0 - 2026-12-23

* `check-app-setup`: checks `@xh/hoist-dev-utils` against the newest release that the app's
  `@xh/hoist` supports. It offers an update within the same major, and points to the upgrade notes
  for a later major.
* `check-app-setup`: offers to install or update `@xh/hoist-cli` globally, which puts `xh-server`
  and `xh-checkouts` on the `PATH`. The install is optional.
* `check-app-setup`: reports a hoist-core below the version that the app's `@xh/hoist` recommends.

## 2.1.0 - 2026-12-23

* `check-app-setup`: the guidance template names the app's own type check script instead of a fixed
  `tsc` command, and covers `xh-checkouts` for local library checkouts. A re-run offers to update an
  existing Commands section.
* `check-app-setup`: the guidance template replaces the full hoist-react primer with a few short
  rules and a pointer to Hoist Docs, which match the installed version. A re-run, or
  `hoist-upgrade`, offers to replace the full primer in an existing file.
* `check-app-setup`, `using-hoist-reference`: tell agents to style with Hoist's theme and `--xh-*`
  variables, not literal values. The reference skill now also loads for styling work.
* `check-app-setup`: matches an existing guidance file by topic, not by heading, so it no longer
  adds duplicate sections to a mature file.
* `check-app-setup`: the Client Plugins section links each plugin's own docs and lists no versions.
* `check-app-setup`: finds an outdated user-scope install of the plugin, and ignores installs that
  belong to other projects.
* `hoist-upgrade`: keeps notes about the upgrade itself out of `AGENTS.md` and `CLAUDE.md`.

## 2.0.0 - 2026-12-23

The plugin now supports only Hoist Docs, the reference MCP server for `@xh/hoist` v91 and
hoist-core v45. Run `/xh:hoist-upgrade` on an older app.

* New `using-hoist-reference` skill replaces `using-hoist-react-reference` and
  `using-hoist-core-reference`. It covers client and server code through the Hoist Docs tools,
  and leaves search and read steps to the server's own instructions.
* `check-app-setup` replaces `onboard-app`. It checks an app's agent setup and brings it up to date,
  and is meant to be re-run: after a major plugin release, after a Hoist upgrade, or when Hoist
  Docs stops working. Run `/xh:check-app-setup` in each app after you update to this release.
  * Requires `@xh/hoist` v91. It no longer sets up the hoist-react MCP server, the CLI launchers,
    or the hoist-core tools JAR. It still removes them, and rewrites retired skill names and
    permissions.
  * Recommends that an app keep its guidance in `AGENTS.md`, imported by a one-line `CLAUDE.md`, and
    creates that layout in a new app. It finds and fixes setups where a `CLAUDE.md` or
    `CLAUDE.local.md` stops Claude Code from reading `AGENTS.md`.
  * The guidance template always uses the TC39 model primer. Client plugin steps load only when
    the app has client plugins.
* `hoist-upgrade`, `dev-servers`, `right-size`: descriptions now say what each skill adds and when
  to skip it. `hoist-upgrade` keeps rare branches and its report template in reference files.
* `hoist-upgrade`: reads and refreshes `AGENTS.md` the same way as `CLAUDE.md`.
* `hoist-upgrade`: no longer refreshes or installs the hoist-core tools. It removes them when an
  upgrade reaches hoist-core v45.
* `setup-worktree`: drops the launcher and Gradle tooling steps, with the `--gradle-task` flag and
  the `gradle` and `launchers` values of `--skip`. It no longer needs `JAVA_HOME`.
* `setup-worktree`: copies `CLAUDE.local.md`, `AGENTS.local.md` and `AGENTS.override.md` to a new
  worktree, so personal project instructions apply there too.

## 1.19.0 - 2026-12-21

* `setup-worktree`: supports per-environment env files. When `.env` is a symlink, a new worktree
  gets the same link and every gitignored `.env.<env>` file, so it can switch environments.
  Backups such as `.env.uat.bak` stay behind. Other gitignored symlinks are copied as links, with
  the file they point at.

## 1.18.1 - 2026-12-16

* `onboard-app`: corrects the Hoist code samples and guidance in the generated CLAUDE.md.
* `onboard-app`, `hoist-upgrade`, `using-hoist-core-reference`: `@xh/hoist` v91 requires hoist-core
  v45. The skills no longer treat an older hoist-core as supported.

## 1.18.0 - 2026-12-16

* `dev-servers`: covers where to find and install `xh-server` and `xh-checkouts`, phone testing
  with `--lan`, and type checks against local checkouts.
* `hoist-upgrade`: applies the upgrade notes that ship in `@xh/hoist-dev-utils`, and verifies with
  `xh-server` against released libraries. Gradle lockfile updates ignore local checkouts, which
  would wipe the locks.
* `onboard-app`: the generated CLAUDE.md says where `xh-server` comes from, and has the same
  lockfile fix.
* `setup-worktree`: sets no library checkouts in an app whose dev-utils is too old to read them.
* `using-hoist-core-reference`: has the same lockfile fix.

## 1.17.0 - 2026-12-02

* `setup-worktree`: a new worktree starts with no local library checkouts. The skill never copies
  the main checkout's `xh-checkouts.local.json`, and sets new pairs with `xh-checkouts` when the
  user names a library checkout or branch.
* `dev-servers`: explains where `xh-server` and `xh-checkouts` come from, and what to do in an app
  whose `@xh/hoist-dev-utils` is too old to have them.

## 1.16.0 - 2026-12-02

* New `dev-servers` skill. It tells agents to run an app's dev servers with `xh-server` and to set
  local library checkouts with `xh-checkouts`, and how to behave around servers that others share.
* `onboard-app`: the generated CLAUDE.md names `xh-server` as the way to run the dev servers.

## 1.15.0 - 2026-11-24

* `clear-writing`: in a repo with a `changelog.d/` folder, a new CHANGELOG entry goes in a fragment
  there, never in `CHANGELOG.md`.
* `hoist-upgrade`: once the app's `@xh/hoist-dev-utils` ships `xh-changelog` and the app has no
  `changelog.d/`, the report offers changelog fragments as an optional next step.

## 1.14.1 - 2026-11-23

* `onboard-app`: stops listing a repo's project-scope plugin records for removal. Claude Code
  recreates them on the next session, so they are expected. Local-scope records are still listed.

## 1.14.0 - 2026-11-23

* `onboard-app`: lists the app's server-side client plugins in `hoistDocsLibraries` in
  `gradle.properties`, so Hoist Docs serves their docs beside hoist-core's. It removes a plugin
  that publishes no docs index, and reports a missing `gradle.lockfile`, where Hoist Docs reads
  their versions.
* `using-hoist-core-reference`: explains a missing hoist-core version, and a client plugin in
  `hoistDocsLibraries` that did not load.

## 1.13.0 - 2026-11-23

* Install the plugin once per machine at user scope. `onboard-app` and `setup-worktree` check for
  that install and offer it when it is missing.
* `setup-worktree`: stops enabling the plugin in each worktree's local settings, and warns when
  inherited local settings enable it. Script warnings are now single `WARNING:` lines.
* `onboard-app`: allows each of the plugin's skills in the shared settings. The generated
  CLAUDE.md tells agents to offer the install when they see no `xh:` skills.

## 1.12.0 - 2026-11-23

* New `right-size` skill. It weighs the complexity a change adds against the cases it covers, and
  offers a menu of options from simplest to most complete. It loads when a developer asks whether a
  change is as simple as it can be, and for PRs and reviews of such changes.
* `onboard-app`: in apps with Gradle dependency locking, the generated CLAUDE.md tells agents to
  regenerate the lockfiles after a server dependency change. The hoist-core version is read from
  the lockfile.
* `hoist-upgrade`: refreshes a `v1` install snippet before it reinstalls the hoist-core tools on
  hoist-core v43 or v44.
* `hoist-upgrade`: regenerates the Gradle lockfiles after it bumps `hoistCoreVersion`, in apps
  that use dependency locking. It used to leave them stale, so the next build failed. It also
  reads the locked hoist-core version, and suggests locking to apps without it.
* `hoist-upgrade`: also removes the bundled hoist-core tools on v45 when only their `.mcp.json`
  entry remains.
* `hoist-upgrade`: plans and bumps hoist-core and `@xh/hoist-dev-utils` to the newest release
  compatible with the target, not the minimum the compatibility matrix requires.
* `using-hoist-core-reference`: the hoist-core install snippet moves to `v2`, which works under
  Grails 8. The refresh is required on hoist-core v43 and v44, where the `v1` snippet fails.
* `using-hoist-core-reference`: regenerates the Gradle lockfiles after it adds, refreshes or
  removes the install snippet. In a locked app, `installHoistCoreTools` failed without them.
* `using-hoist-react-reference`: on v91 and later, offers `onboard-app` to clean up leftover
  bundled tools, not just to delete the launchers. `onboard-app` also removes their
  `.gitignore` lines.

## 1.11.0 - 2026-11-20

* `onboard-app`: the CLAUDE.md primer passes child elements with the standard React `children`
  key, as hoist-react v91 does, and names `item` / `items` as legacy aliases. The JSX
  counter-example moves to its own `tsx` block, so a codemod that edits doc code blocks can
  parse the primer.
* `hoist-upgrade`: runs codemods that an upgrade guide ships, and records spots they could not
  convert as judgment calls. Agent docs are also checked for the patterns a codemod replaced.

## 1.10.0 - 2026-11-19

* Supports Hoist Docs (`@xh/hoist-docs`), the one MCP server for hoist-react and hoist-core that
  replaces their bundled tools from `@xh/hoist` v91 and hoist-core v45. Apps on earlier versions
  keep the bundled tools. The skills tell the two apart by the installed `@xh/hoist`.
* `onboard-app`: on v91 and later, adds the `@xh/hoist-docs` dev dependency and its `.mcp.json`
  entry, removes the broken old entry, launchers and permissions, and checks the server without
  a restart.
* `hoist-upgrade`: a hop to v91 switches the app to Hoist Docs. A bump to hoist-core v45 removes
  the bundled hoist-core tools instead of reinstalling them, and is never planned with a target
  below v91, since hoist-core v45 requires hoist-react v91.
* `using-hoist-react-reference`, `using-hoist-core-reference`: route to the Hoist Docs tools,
  scoped with `library`. The hoist-core skill can remove the bundled tools.
* `setup-worktree`: skips the hoist-react launchers on v91 and later, and `installHoistCoreTools`
  on hoist-core v45 and later.

## 1.9.1 - 2026-11-16

* `setup-worktree`: a worktree for an existing local branch now fast-forwards that branch to its
  remote before installing dependencies. It used to install on the stale local copy. A diverged
  branch is left alone with a warning.

## 1.9.0 - 2026-11-14

* `onboard-app`: declares the plugin in the app's committed `.claude/settings.json`, with the
  `hoist-ai` marketplace set to auto-update. Teammates get the plugin, and installs stay current,
  because Claude Code does not update a third-party marketplace by default.
* `onboard-app`: turns on auto-update in an existing `hoist-ai` entry, and leaves a `false`
  opt-out or a custom marketplace source alone.

## 1.8.0 - 2026-11-14

* `setup-worktree`: the provisioning script now detects the base ref, destination, locals,
  toolchain, package manager, Gradle task, and hoist-react launchers itself. Editor hooks and
  plain shells can create a worktree without an agent. The skill only reads the request.
* `setup-worktree`: the script prints only the worktree path on stdout, and exits 3 when the
  request needs a decision, such as a new branch that already exists. `--dry-run` previews the
  plan.
* `setup-worktree`: copies gitignored files that match the repo's `.worktreeinclude`. The
  `## Worktree provisioning` section in CLAUDE.md is no longer read.
* `setup-worktree`: in a non-Hoist repo, copies locals and installs dependencies, but skips the
  plugin, Gradle, and launcher steps.

## 1.7.0 - 2026-10-06

* `onboard-app`: the CLAUDE.md primer matches the app's decorator style. TC39 apps (`@xh/hoist`
  v88+) get `accessor` fields and no MobX constructor setup. Legacy apps keep the old primer.
  Onboarding offers to replace an existing primer that teaches the other style.
* `onboard-app`, `hoist-upgrade`: support apps that spec `@xh/hoist` as the `next` dist-tag to
  track SNAPSHOTs. They read the installed version from the package, not the spec.
* `hoist-upgrade`: asks a canary app whether to stay on `next` or move to a stable release.
  Never writes a caret range on a SNAPSHOT, because pnpm freezes it to an exact pin.
* `hoist-upgrade`: dedupes packages after each install, and uses the hoist-react CLI for
  lookups until the MCP server reconnects to the upgraded version.
* `hoist-upgrade`: after a major hop, also runs the production build, starts the dev server,
  and runs the app's test suites. Then it refreshes CLAUDE.md and other agent docs that still
  teach removed APIs.
* `hoist-upgrade`: build guidance covers Rsbuild as well as webpack.
* `using-hoist-react-reference`: new rules to match the app's decorator syntax, and to use the
  CLI after an install until the MCP server reconnects.
* `setup-worktree`: enables the plugin in each new worktree's `.claude/settings.local.json`.
  A plugin enabled only in the committed `.claude/settings.json` dropped out of worktrees on
  branches older than that commit.

## 1.6.2 - 2026-09-26

* `using-hoist-react-reference`: retrieval rules now branch on what the tools return, not on a
  hoist-react version. Section-level search results (from `@xh/hoist` v88) are read one section at
  a time with `hoist-read-doc`; whole-doc results fall back to the area README. Rules no longer
  depend on how much a tool prints.
* `using-hoist-react-reference`: uses member `filter` and symbol member summaries when the
  installed tools offer them (`@xh/hoist` v88 symbol tools).

## 1.6.1 - 2026-09-25

* `using-hoist-react-reference`: reads docs with `hoist-read-doc` instead of `hoist-search-docs`,
  including the `index` and `conventions` aliases. The tool is now in `allowed-tools`, so the call
  runs without a permission prompt.
* `using-hoist-react-reference`: new Retrieval Workflow section that teaches lookups with fewer
  wasted calls. Read the area README before symbol lookups, search symbols by one keyword, and
  import from barrels. The installed version outranks GitHub or Context7 docs.
* `using-hoist-react-reference`: the launcher preflight and install steps moved to a reference
  file that loads only for CLI use. The skill body is about a third of its old length.
* `hoist-upgrade`: reads the version-compatibility doc with `hoist-read-doc`.

## 1.6.0 - 2026-09-25

* New `clear-writing` skill: house style for CHANGELOG entries, PR descriptions, docs, and
  comments. Mechanical ASD-STE100 rules plus no em dashes, with a linter to score a draft.
  Derived from an MIT-licensed upstream skill, see its NOTICE.
* `onboard-app`: the generated CLAUDE.md gains a Writing Style section that points at
  `clear-writing`, and its own prose now follows that style.

## 1.5.2 - 2026-08-08

* `hoist-upgrade`: checking `@xh/hoist-dev-utils` compatibility is now a first-class part of the
  upgrade flow. Consults hoist-react's version-compatibility doc for core and dev-utils pairings,
  bumps dev-utils in the same hop commit when needed, and surfaces dev-utils breaking changes.
* `hoist-upgrade`: recognizes pnpm apps and their extra requirements (newer dev-utils, all
  directly imported packages declared). Knows build/dev-server failures after an upgrade point
  to a missed dev-utils pairing.
* `onboard-app`, `setup-worktree`: support pnpm apps alongside yarn and npm - lockfile
  detection, dependency installs, and generated CLAUDE.md commands.

## 1.5.1 - 2026-08-03

* `setup-worktree`: handles branches that already exist, not just new ones. A local branch is
  checked out as-is; one that exists only on the remote gets a local branch tracking it. Reports
  how far behind its upstream the branch is, so a stale checkout is visible up front.

## 1.5.0 - 2026-08-03

* New `setup-worktree` skill: creates a git worktree for a Hoist app that's runnable, not just
  checked out - restores the gitignored locals `git worktree add` leaves behind, provisions the
  toolchain, installs client deps with the app's own package manager, and regenerates the
  server-side tooling launchers that can't be copied between worktrees.
* Worktrees land in a sibling directory, never inside the repo.

## 1.4.7 - 2026-05-18

* Removed `.mcp.json` from the plugin and gitignored it. A plugin-root `.mcp.json` is
  applied to every app that installs the plugin, so dev-only MCP servers no longer leak
  to consumers. Now local-only for each plugin developer.

## 1.4.6 - 2026-05-18

* `using-hoist-core-reference`: added a snippet-currency check to the preflight. The install
  snippet now ships with `// hoist-ai-snippet: hoist-core-install/v<N>` open/close markers so
  the skill can detect when an app's pasted snippet has drifted from the canonical (e.g. the
  Gradle API improvements landed in 1.4.4/1.4.5). On stale-snippet detection, the skill walks
  the user through an in-place refresh that preserves any local hand-edits. Working launchers
  keep working through the check - the refresh is non-blocking and surfaced once per session.

## 1.4.5 - 2026-05-18

* `using-hoist-core-reference`: install snippet re-synced with the canonical
  `hoist-core/mcp/README.md`. Brings in the bash launcher's `java`/`JAVA_HOME` fallback
  for non-interactive MCP-client shells, the auto-emitted `bin/.gitignore`, and the
  `layout.buildDirectory` replacement for deprecated `$buildDir`. Procedure step 6
  rewritten to reflect the auto-scoped ignore - no more two-stance commit/ignore choice.

## 1.4.4 - 2026-05-18

* `using-hoist-core-reference`: install snippet resolves the active hoist-core version
  lazily from the runtime classpath via a Provider. Eliminates the prior fallback that
  pushed agents to hardcode a version when hoist-core came in transitively via a client
  plugin.

## 1.4.3 - 2026-05-15

* Both reference-skill `description:` fields shortened to fit under Claude Code's per-skill
  listing cap. Previous versions exceeded the cap and were being silently truncated, dropping
  TRIGGER/SKIP detail before reaching the model. Trimmed symbol lists, redundant concept
  examples, and overspecific carve-outs while preserving the "Why this matters" lead and
  the TRIGGER/SKIP structure.

## 1.4.2 - 2026-05-14

* **Bug fix:** `using-hoist-react-reference` launcher content moved out of SKILL.md fenced
  code blocks into `templates/` files, copied byte-exact at install. Embedded fenced content
  was losing a literal `$0` somewhere in the loading pipeline, yielding broken launchers.
  Launcher stamp bumped to force refresh of any mangled installs; preflight gains a smoke check.
* Narrowed `using-hoist-react-reference` TRIGGER to changes that introduce or modify Hoist
  API usage, carving out config-only refactors that pass values through a Hoist component to
  a third-party lib (Highcharts, AG-Grid).
* Both reference-skill descriptions: replaced "ALWAYS use this skill when..." with a "Why
  this matters:" lead citing concrete failure modes.

## 1.4.1 - 2026-05-14

* Rewrote both reference-skill `description:` fields per skill-creator best practices:
  single-paragraph format, concrete TRIGGER/SKIP blocks with keyword anchors.
* Added trigger eval sets for both reference skills, re-runnable via skill-creator.
* CLAUDE.md: softened the eval bar to directional guidance - the trigger-eval script has a
  measurement ceiling when simulating skills as slash commands.

## 1.4.0 - 2026-05-14

* `using-hoist-react-reference`: project-root CLI launchers (`bin/hoist-docs`, `bin/hoist-ts`)
  wrap the `@xh/hoist` binaries so agents can invoke them from the harness's default cwd.
  Eliminates the "must run from `client-app/`" gotcha; the skill owns install.
* Both reference skills: once-per-session preflight verifies launcher presence and stamp,
  with idempotent reinstall on drift. Plugin updates that bump the stamp self-propagate.
* `onboard-app`: no longer wires the hoist-react CLI - the reference skill installs it lazily.

## 1.3.3 - 2026-05-13

* `hoist-upgrade`: dropped the auto PR-creation step from Phase 5. The skill stops at
  the rendered summary; developers can ask the agent to follow up with whatever they
  want (open a PR, merge directly, etc.). Some environments don't have `gh` configured.
* `using-hoist-react-reference`: added a "CLI working directory" section reminding the
  agent that `npx hoist-docs` / `npx hoist-ts` must be run from `client-app/`, not the
  project root. Agents commonly stumbled on this in practice.

## 1.3.2 - 2026-05-01

* `hoist-upgrade`: Phase 5 now renders the upgrade report directly in the chat instead
  of writing a `docs/upgrade-reports/*.md` file into the consuming project. The
  conversation is the artifact; developers can persist or discard as they prefer.
  Removed the now-unused `templates/upgrade-report.md`.

## 1.3.1 - 2026-04-30

* `hoist-upgrade` and `onboard-app` are now model-invokable
  (`disable-model-invocation: true` removed from both). The agent will auto-discover
  them when developers describe matching intent. Slash-command invocation
  (`/xh:hoist-upgrade`, `/xh:onboard-app`) continues to work as before.

## 1.3.0 - 2026-04-30

* Added two model-invokable reference skills: `using-hoist-react-reference` (TypeScript /
  React, `client-app/`) and `using-hoist-core-reference` (Groovy / Java, server-side).
  Both route to MCP tools when available, CLI tools (`npx hoist-docs` / `npx hoist-ts` /
  `./bin/hoist-core-*`) otherwise, so MCP-blocked enterprise environments stay productive.
  Each ships with an `evals/` suite gated at >=90% recall / <=10% false-positive rate.
* `using-hoist-core-reference` is the canonical source for installing or upgrading the
  hoist-core MCP+CLI tools (`installHoistCoreTools` Gradle task, project-local `bin/`
  launchers).
* `onboard-app`: new Phase 3.5 detects whether the hoist-core MCP+CLI tools are installed
  and offers to install them when `hoistCoreVersion >= 39.0`. Phase 1 gained SNAPSHOT-aware
  version comparison. Verification reframed CLI-first / MCP-opportunistic so MCP-blocked
  environments don't stall.
* `hoist-upgrade`: Phase 3e refreshes project-local `bin/hoist-core-*` launchers when
  `hoistCoreVersion` is bumped (avoiding stale absolute JAR paths). Surfaces hoist-core
  MCP+CLI install eligibility when the bump crosses the v39.0 floor. Phase 4
  verification reframed CLI-first.
* Pre-approved `Bash(./bin/hoist-core-*:*)` and `Bash(./gradlew installHoistCoreTools:*)`
  in `settings.json` so consumers don't get prompt-flooded on the install happy path.
* Removed the `feedback` skill - required `gh` auth and outbound to `xh/hoist-ai`,
  not viable in target enterprise environments.

## 1.1.0 - 2026-03-04

* MCP server config moved from the plugin's `.mcp.json` to per-project `.mcp.json`
  managed by the onboarding skill. Plugin-cache-relative paths weren't resolving in
  consuming projects; the project now owns the config.
* `onboard-app`: added client-plugin detection and an expanded CLAUDE.md template.

## 1.0.1 - 2026-03-04

* Fixed the plugin MCP config to point at the bundled hoist-react server.
* Added `enabledMcpjsonServers` so the hoist-react server is auto-approved on install.

## 1.0.0 - 2026-02-21

* Initial release. The `xh` plugin in the `hoist-ai` marketplace, with three skills:
  `onboard-app`, `hoist-upgrade`, and `feedback`.
