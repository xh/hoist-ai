---
name: curate-changelog
description: |
  Merge a release's changelog entries into one short, ordered set, for a Hoist app, library or client plugin, npm or Gradle. Why this matters: each pull request writes its own `changelog.d/` fragment, so a release assembles entries that repeat each other, over-explain and log trivial fixes, and readers skim past what they must act on. TRIGGER when the user asks to curate, consolidate, trim, tighten, reorder or clean up a changelog, its fragments or release notes; says the changelog is too long, noisy or bloated; runs `xh-changelog release`, `pnpm changelog release` or `bin/changelog release`; or prepares a release of a repo that has a `changelog.d/` folder. SKIP for writing or rewording one entry (use `clear-writing`), the changelog setup or its CI check, questions about what changed in a version, writing upgrade notes, and a `CHANGELOG.md` that a tool generates from commits.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Changelog Curation

Turn the entries for the next release into one short, ordered entry. Each author wrote for one pull
request. You write for a person who reads the whole release.

A short entry is not a goal in itself. It is what you get when each bullet carries only what its
readers need.

## 1. Learn the repo

**Conventions.** Read `changelog.d/README.md` and the document it names, such as
`docs/changelog-format.md` or a section of `AGENTS.md`. Read `changelog.d/config.json` for the
sections and their order. Then load the `clear-writing` skill for the prose rules. The repo's own
conventions win over this skill, above all on who the readers are.

**Readers.** Decide which kind of repo this is, and read one reference file:

- **Library:** other projects install it as a dependency. This includes a client plugin that
  wraps Hoist, and a Grails plugin. Read [references/library.md](references/library.md).
- **App:** people run it. It usually has a `client-app/` folder and applies the Gradle plugin
  `grails-web`. Read [references/app.md](references/app.md).

A `grails-app/` folder does not decide it, because a Grails plugin such as hoist-core has one too.
Look for `grails-plugin` or `grails-web` in `build.gradle`. If the repo's conventions name different
readers, use the file that fits those readers. For example, a demo app can write for developers. If
it is still not clear, ask.

A repo can hold several packages. If it has more than one changelog, ask which one to curate. Do
one at a time, and run the commands from that package's folder.

**Command.** `xh-changelog`, from `@xh/hoist-dev-utils`, validates and assembles fragments. Use the
first of these that the repo has. This skill writes it as `<changelog>`.

1. The command that `changelog.d/README.md` names, such as `pnpm changelog` or `bin/changelog`.
2. A `changelog` script in `package.json`, at the root or in `client-app/`. Run it from that folder.
3. `npx -y -p @xh/hoist-dev-utils xh-changelog`, from the folder that holds `CHANGELOG.md`. A Gradle
   project needs no `package.json` for this, only Node.

If none of them runs, for example with no Node or no access to the npm registry, work by hand:

- **`preview`:** read the fragments in file name order.
- **`release`:** add a block for the version above the newest release, with the heading format of
  earlier releases. Move the entries into it, then delete the fragments.
- **`check`:** apply the rules in step 4.

Say in the report that the command did not run. Do not add a `package.json` to a Gradle project for
this.

## 2. Find the entries

| What you find | What to curate |
|---|---|
| A new version block in `CHANGELOG.md` that has not shipped, assembled by `<changelog> release` | That block, in place |
| Fragments in `changelog.d/`, not assembled yet | Flow 1 or Flow 2, below |
| No `changelog.d/` folder | The unreleased block at the top of `CHANGELOG.md`, in place |
| No `CHANGELOG.md` | Nothing. Tell the user |

A version has shipped if it has a git tag or a published package. Do not edit a shipped version
unless the user names it.

**Back up first.** Copy `changelog.d/` and `CHANGELOG.md` to a new temporary folder outside the
repo. Both flows below delete the original fragments, and an uncommitted fragment is not in git
history, so the backup can be the only copy.

Fragments that are not assembled yet can take either of two flows. The curation rules are the same.

**Flow 1, at release.** This is the default for a release.

1. Run `<changelog> release <version>`. It assembles the fragments into `CHANGELOG.md`. Use the
   version the user gave, or ask for it.
2. Curate the new block in place.
3. The user commits and releases.

**Flow 2, ahead of the release.** This is optional, for a user who wants to start early.

1. Merge the fragments into one, `changelog.d/00-curated.md`.
2. The user commits that fragment.
3. At release time, `<changelog> release <version>` moves it into `CHANGELOG.md`. If newer fragments
   landed in between, curate the new block as in Flow 1.

If the request does not show which flow the user wants, ask: "Are you releasing now, or preparing
ahead of a release?" Do not run `release` on a guess. No release needs a curated fragment, so never
present Flow 2 as a required step.

Work on the branch that the release starts from. If it is behind its remote, tell the user first.
An open pull request that edits a deleted fragment will conflict. One that adds a new fragment will
not.

## 3. Curate

1. Note the word count and number of bullets of the assembled entries, from the new block or from
   `<changelog> preview`.
2. Read every entry. When a fact looks doubtful, such as an identifier, a default or a version, check
   it against the source or its commit. If it is wrong, fix it and report the fix.
3. Decide if the release needs curation. If it has about five entries or fewer, do not rewrite them
   to make them shorter. Look only for a duplicate, an entry in the wrong section, a wrong fact, or
   an entry that no reader needs. If you find none, change nothing, say so, and stop.
4. Write the curated entry, with the rules below and in your reference file.
5. Account for every original entry. Each one is kept, merged into another bullet, or cut on purpose.
   Check above all that every action a reader must take survives. You can cut its explanation, but
   never the action or the names in it.
6. If you merged fragments into one, delete every file that you folded in. Keep `README.md` and
   `config.json`.

The command reads fragments in name order, so `00-curated.md` stays first. Fragments that merge
later appear below it, which shows what still needs to be folded in. If `00-curated.md` already
exists, fold the newer fragments into it the same way.

### What to cut

- **Rationale and history:** why the old behavior existed, what a change replaces, and phrases such
  as "as before".
- **Mechanism:** how a fix works, or which internal option it sets.
- **Exact values:** sizes, weights and delays, with their before and after. Keep a value that the
  reader must type or that limits what they can do.
- **Things that did not change**, and restated defaults that match the prior behavior.
- **Internal changes** that the readers never see, such as refactors and code reorganization.
- **Fixes to features that are new in this release.** The released feature never had the bug.
- **Fixes nobody would notice.**
- **Duplicates:** the same change under two sections, or a fix that restates a feature.

When in doubt, ask: would one of these readers act on this, or miss it if it were gone? If not, cut
it.

### How to consolidate

- **Merge entries about one feature.** A large feature often arrives as several bullets across
  sections. Write one or two: what it is, and what the reader does with it.
- **Merge fixes in one area** into one bullet when each fix fits in a clause.
- **Put each entry in the right section.** Authors often misfile them. Use only the sections in
  `config.json`, in that order.
- **Merge steps in one library's version** into one bullet, from the last released version to the
  new one.
- **Keep each bullet to one or two lines**, three at most.

Within a section, put first what affects the most readers. Then group the rest by area.

### Release-level content

Some content belongs only in the assembled block: a suffix on a section heading such as an upgrade
difficulty, an upgrade-notes link, and `####` topic groups. In a block, keep the ones it has and add
the ones that the repo's conventions ask for. `check` rejects them in a fragment. Leave them out
there, and tell the user which ones to add after `<changelog> release`.

## 4. Check

- For a fragment, run `<changelog> check`, then `<changelog> preview`. Fix what `check` reports.
- For a block, run `<changelog> check --release <version>`. It checks only that the version is there
  and that no fragments are left. Check the entries by hand: each `###` section is in `config.json`,
  no bullet is empty, and lines stay within `maxLineLength`.
- If the repo has no `config.json`, match the line wrapping of the file's recent releases. Some older
  app builds need each bullet on one line.
- Lint the result as `clear-writing` describes.

## 5. Report

Show the curated entry. Then give:

- The word and bullet counts, before and after.
- What you cut, grouped by reason, with enough detail that the user can restore any entry.
- Facts you corrected, and entries you were not sure about.
- The path of the backup.

Do not commit. The user reviews first. If another skill runs this one as a step, return to it after
the user approves.
