# Upgrade Report Template

Read this file at Phase 5. Print the summary below as one Markdown response in the chat. Use
short prose and lists. Use a table only where it helps, as in the hop overview. Leave out each
optional section that does not apply.

```markdown
## Hoist Upgrade Complete: @xh/hoist v{FROM} -> v{TO}

- **Hops:** {N} ({comma-separated hop list, e.g. v77 -> v78, v78 -> v79})
- **Branch:** {branch name}
- **Package manager:** {yarn | npm | pnpm}
- **Spec:** {`^{TO}` | `next` (canary)}

### Hop Overview

| Hop | Difficulty | Changes | Judgment Calls | Status |
|-----|------------|---------|----------------|--------|
| v{a} -> v{b} | {TRIVIAL/LOW/MEDIUM/HIGH} | {n} | {n} | {ok / failed} |
| ...

### Per-Hop Detail

#### v{a} -> v{b} ({difficulty}, guide: {upgrade-notes | CHANGELOG})

**Mechanical changes applied:**
- `{file}`: {what changed}
- ...

**Judgment calls (require your review):**
- **{item}**: {one-line description}
  - Files: {comma-separated}
  - Guide recommendation: {recommendation}

{Repeat per hop. Omit empty subsections.}

### Verification

- TypeScript (`tsc --noEmit`): {pass | fail with brief detail}
- Lint: {pass | fail with brief detail}
- Production build: {pass | fail | not run}
- Dev server startup: {pass | fail | not run}
- Tests: {pass | fail per suite | no suite | not run}
- Hoist Docs server check (v91+): {serves <versions> | error | N/A}
- hoist-react CLI (`npx hoist-docs index`, before v91): {ok | error | N/A}
- MCP reconnect: {reconnected | restart needed | skipped | failed}

### hoist-core Changes
{Include only if hoistCoreVersion was bumped.}

- {old} -> {new}, the newest compatible release (minimum {min}, from {hop or guide reference})
- Gradle lockfiles: {regenerated, hoist-core locked at {new} | no dependency locking | failed: {error}}
- Old hoist-core tools: {removed (v45+ is served by Hoist Docs) | left in place (before v45) | not installed}
- {If significant server-side code was detected in Phase 1, add a one-line note that
  server-side review is recommended.}

### hoist-dev-utils Changes
{Include only if @xh/hoist-dev-utils was bumped.}

- {old} -> {new} (required/recommended for hoist-react v{version} per the compatibility matrix)
- {Note any new Node version floor or app changes made from the dev-utils upgrade notes.}

### Agent Tooling
{Include only if this upgrade switched the app to Hoist Docs.}

- Added `@xh/hoist-docs`, and the `hoist-docs` server in `.mcp.json`
- Removed: {old `.mcp.json` entries, launchers and permissions}
- Restart Claude Code to start the new server.

### Agent Docs
{Include only if Phase 3j changed anything.}

- {file}: {what changed, e.g. "replaced the full Hoist primer with the short rules"}

### Client Plugin Notes
{Include only if client plugins were detected.}

- `{plugin}`: {old} -> {new or unchanged}: {notes}

### Next Steps
- [ ] Review the judgment calls above and apply as appropriate
- [ ] Test affected features (especially anything in judgment calls)
- [ ] Run the app and verify core functionality
{Include if hoist-core was bumped:}
- [ ] Review hoist-core release notes if this project has significant server-side code
{Include if hoist-dev-utils was bumped across a major with a new Node floor:}
- [ ] Confirm CI / build agents meet the new minimum Node version
{Include if `client-app/node_modules/.bin/xh-changelog` exists and the app has no `changelog.d/`:}
- [ ] Optional: move new changelog entries to fragments, so pull requests stop conflicting over
      `CHANGELOG.md`. Run `xh-changelog init` from `client-app/` with the app's package runner,
      such as `pnpm exec xh-changelog init`. Then finish the setup steps in the dev-utils README:
      https://github.com/xh/hoist-dev-utils/blob/master/README.md#changelog-fragments
{Include if the app is on v91+ and has no `hoist-docs` entry in `.mcp.json`:}
- [ ] Set up Hoist Docs, the agent reference tools for v91 and later: run `/xh:check-app-setup`
{Include if hoistCoreVersion is below v45 and the old hoist-core tools exist:}
- [ ] Finish the move to `@xh/hoist` v91 and hoist-core v45, where Hoist Docs replaces the old
      hoist-core tools. Until then, `./gradlew installHoistCoreTools` refreshes their launchers.
{Include if the app has no Gradle dependency locking:}
- [ ] Turn on Gradle dependency locking, which XH recommends for all Hoist apps. See the
      hoist-core "Dependency Locking" doc.
{Include if client plugins were detected:}
- [ ] Verify client plugin compatibility with the upgraded Hoist version
- [ ] Open / merge the pull request for this upgrade branch
```

Be honest in the Verification section. If `tsc` or lint failed and you fixed the failures with
the developer, summarize what you fixed. If something is still broken at report time, say so
plainly, so that the developer does not merge a branch that is only partly green.
