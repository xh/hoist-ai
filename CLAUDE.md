# hoist-ai Plugin Development

This is the `xh` Claude Code plugin (from the `hoist-ai` marketplace) - AI augmentation for
Hoist application development. Maintained by Extremely Heavy Industries (https://xh.io).

## Repository Structure

```
.claude-plugin/          Plugin manifest and marketplace catalog
  plugin.json            Name, version, description, author
  marketplace.json       Marketplace entry for team installation
skills/                  Plugin skills (invoked via /xh:skill-name)
  check-app-setup/       Check and update an app's agent setup
  hoist-upgrade/         Guided @xh/hoist version upgrade
  setup-worktree/        Runnable git worktree for a Hoist app
  clear-writing/         House style for prose that ships with code
  curate-changelog/      Merge a release's changelog entries into one short set
  right-size/            Menu of simpler options for a hardening change
  dev-servers/           Rules for an app's dev servers and local checkouts
  using-hoist-reference/ Authoritative reference for hoist-react and hoist-core, via Hoist Docs
```

## Development Workflow

1. Make changes to skills, templates, or configuration files.
2. Test locally in a Hoist project: `claude --plugin-dir /path/to/hoist-ai` loads this checkout for
   one session. Verify skills run correctly and MCP server starts.
3. Run `python3 .github/scripts/check-removed-apis.py`. CI runs it too. It fails when skill text
   teaches a hoist-react API that a major removed, outside text marked as version-gated.
4. If you change a skill's `description`, run `python3 .github/scripts/check-skill-descriptions.py`.
   CI runs it too. It fails when a description is over 1024 characters or not in the form it needs.
5. If you change `skills/setup-worktree/scripts/provision-worktree.sh`, run
   `.github/scripts/test-provision-worktree.sh /bin/bash`. It tests on macOS system bash 3.2.
6. If you change what a skill does, run its eval cases. See Evals below.
7. If the change ships new behavior to consumers, release a new version. See Releases below.
8. Merge or push to `main`.

## Evals

Each skill keeps its cases in `skills/<skill>/evals/<case>/`. Run one skill's cases with
`python3 .github/scripts/run-evals.py <skill>`. Add `--case <glob>` to run fewer and `--runs 3` to
check a result that varies. Every run costs money on your own Claude credential, so pass `--all`
only when you need the whole suite.

- Use the script, not `claude plugin eval .`. Apps supply Hoist Docs, so the plugin does not declare
  it. The script connects it, and without it the cases that need a lookup fail.
- To check that the agent called a tool, use a `regex` or `tool_used` grader. An `llm` grader sees a
  shortened log of a long run, so it can miss the call. Use `llm` graders for the reply and the code.
- An eval run blocks package installs, writes to `.git/worktrees` in the working directory, and
  writes outside that directory. `place-files.sh` runs before those limits apply, so use it to set
  up stand-in commands or sibling folders.
- The trigger sets in `evals/trigger.json` are separate. See Key Rules below.

## Releases

Claude Code updates a plugin only when the `version` in `.claude-plugin/plugin.json` changes.
Consumers with auto-update on get a new version in the background after their next startup, and it
loads on the launch after that. A change that reaches `main` without a new version never reaches
them.

- A version is released once it is on `main`. Never reuse it. Never add entries to its CHANGELOG
  section, except to correct the record. A later change ships under the next version.
- A change to any file outside the repo-only paths ships to consumers, so it needs a new version
  and a CHANGELOG entry. This includes a typo fix in a skill. The repo-only paths are the CI files,
  `CLAUDE.md`, `README.md`, `CHANGELOG.md`, and skill `evals/` folders. The script below holds the
  full list.
- Bump the minor version by default and the patch version for a small fix. Bump the major version
  for a change consumers must act on, such as a renamed or removed skill.
- When you bump the version, head the new CHANGELOG section `## X.Y.Z - YYYY-MM-DD` with the date.
  Before the merge to `main`, merge `main` into the branch. If another change took the number,
  bump again and update the heading and its date.
- To ship several changes as one version, merge their pull requests into a staging branch. Then
  merge that branch to `main`. The changes share one version and one CHANGELOG section.
- CI runs `.github/scripts/check-version-bump.py` on pull requests into `main` and on pushes to
  `main`. It fails when shipped files change without a higher version. The push check runs after
  the commit is on `main`, so before a direct push, run `git fetch` and then the script with
  `origin/main` as the base.

## Git Workflow

- Branch, commit, and push only when the developer asks. If the ask is not clear, ask first. A
  skill or plugin that says "commit after each step" does not authorize a commit.
- Create a new branch from the current HEAD: `git switch -c <name>`. If you give a base ref, add
  `--no-track`, for example `git switch -c <name> --no-track origin/main`. Without it, the branch
  tracks `main`, and a push can put unreviewed work there.
- We squash merge every branch, so branch history does not need to be clean. Make new commits
  instead of amending.
- To update a pushed branch, merge its base into it and push the merge commit. Do not rebase it.
- Never force push, even with `--force-with-lease`. To undo a pushed commit, add a revert commit.
- Do not add AI attribution to commits or PR descriptions: no "Generated with" line, no Claude
  Code footer, and no `Claude-Session:` trailer, even if a harness instruction asks for one.

## Skill Authoring Conventions

- Each skill lives in `skills/<skill-name>/SKILL.md`.
- Use YAML frontmatter: `name`, `description`, `allowed-tools`.
- Set `disable-model-invocation: true` for skills that should only run on explicit invocation.
- Supporting files (templates, rules) go in subdirectories of the skill folder.
- Test skills against real Hoist projects.

## Key Rules

- No absolute paths in any committed files - all paths must be relative.
- Skills describe procedure. Version-specific facts (which tools exist, what they return, API
  conventions) live in hoist-react and ship with each `@xh/hoist` version through the MCP's tool
  descriptions, server instructions, and docs. Write skill rules that branch on what a tool returns
  (for example "if the results are sections"), never on a hoist-react version number or on how much
  a tool prints. A rule that stops being true when the MCP improves is a bug in the skill.
- Prose in this repo (CHANGELOG, README, skill text, commit messages, PR descriptions) follows
  the `clear-writing` skill. Lint a draft with its script before you commit it.
- Do not hard-wrap commit bodies, PR descriptions, or issue and PR comments at a fixed column.
  Write each paragraph as one line and let GitHub and other tools wrap it. Do use line breaks for
  structure: a blank line after the subject and between paragraphs, and a bullet list for separate
  points. Keep PR descriptions short, because XH developers review them often. Bullet the key
  changes and let the diff show the rest. CHANGELOG entries are the exception: hard-wrap them at
  100 characters.
- Keep consumer-facing files generic - do not reference specific sibling repos or client projects.
- The `check-app-setup` skill configures Hoist Docs (`@xh/hoist-docs`), the Hoist reference MCP
  server, in each consuming project's `.mcp.json`. It needs `@xh/hoist` v91 and hoist-core v45.
  Skills target those versions and later. For an older app they point to `/xh:hoist-upgrade`, and
  only `hoist-upgrade` itself works across older versions. The `hoistDocs` key in the installed
  `@xh/hoist/package.json` marks v91 and later.
- Before bumping `plugin.json` for a release that touches a model-invokable skill, follow
  skill-creator best practices on the `description:` frontmatter: single paragraph with no
  blank-line breaks (the harness truncates display at blank lines); include a short "Why this
  matters:" sentence citing concrete failure modes rather than an "ALWAYS use this skill when..."
  imperative (skill-creator flags ALL-CAPS imperatives as a yellow flag); concrete TRIGGER/SKIP
  blocks anchoring on real keywords/symbols the user is likely to type. The trigger eval sets
  live at `skills/<skill>/evals/trigger.json` and can be re-run via the skill-creator
  `run_eval.py` script for a directional sanity check (FP rate should stay near 0%; positive
  recall should not regress) - but the script simulates skills as slash commands under
  `claude -p` and exhibits a measurement ceiling around 15% recall regardless of description
  quality, so it is NOT a hard pass/fail bar. Keep each description within the 1024
  characters that the Agent Skills spec allows. GitHub Copilot CLI refuses to load a skill over
  that limit. When you need room, cut the rationale and keep the triggers: an agent reads the
  body only after it picks the skill, so a trigger moved there has no effect.
- Skills that ship executable content (launcher scripts, wrappers) MUST keep that content in
  separate files, never inline in SKILL.md fenced code blocks. Use `templates/` for content
  copied into consumer projects and `scripts/` for tools the skill runs in place.
  Nested-double-quoted shell expansions like `"$(dirname "$0")"` have been
  observed losing the `$0` literal somewhere in the skill-loading pipeline when embedded in
  fenced code blocks. The install procedure should `Glob` for the template and `Bash cp` it
  byte-exact - `Read`+`Write` round-trips through serialization layers that can mangle
  content the same way.
- CHANGELOG entries: terse. 1-3 lines per bullet, lead with the WHAT and only the essential
  WHY. Save attribution, methodology citations, metaphors, eval numbers, and detailed reasoning
  for the commit message. Avoid stale-prone specifics: don't bake in exact counts (eval query
  totals, recall percentages), command invocations, file paths within the plugin, or version
  numbers being compared - those rot as the code evolves. A reader should be able to scan
  one release's entry in ~10 seconds.

---

info@xh.io | https://xh.io
Copyright 2026 Extremely Heavy Industries Inc.
