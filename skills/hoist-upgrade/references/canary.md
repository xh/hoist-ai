# Canary Mode

Read this file when the `@xh/hoist` spec in `client-app/package.json` is an npm dist-tag, such
as `next`, instead of a version range. The app then tracks hoist-react SNAPSHOTs, which publish
under the `next` tag. Each section below replaces or extends the SKILL.md step it names.

## Phase 1, step 3: Read the installed version

The spec has no version to extract. Read the installed version from
`client-app/node_modules/@xh/hoist/package.json`. If dependencies are not installed, use the
lockfile's resolved version. For pnpm, that is `importers` -> `.` -> `dependencies` ->
`'@xh/hoist'` -> `version`. Record canary mode for Phase 2.

## Phase 2, step 1: Choose a path

A dist-tag spec is a deliberate choice to track SNAPSHOTs. Do not treat it as a version string
to bump. Run `npm view @xh/hoist dist-tags` to see where `next` and `latest` point. Then ask the
developer which path they want:

- **Stay on canary:** re-resolve `next` to its current SNAPSHOT and apply the migrations for
  every major it crosses. The spec stays `next`.
- **Move to a stable release:** pick a target as in Phase 2, step 1, of SKILL.md. The spec
  becomes a caret range. If the target is older than the installed SNAPSHOT, warn that this is a
  downgrade.

Wait for the developer to choose. On the stable path, the rest of the upgrade runs as normal.

## Phase 2, step 2: Hops on the canary path

The target is the version `next` resolves to. The tag cannot install the majors in between, so
Phase 3 installs once and applies each hop's guide in order. The installed package carries the
upgrade notes for every earlier major. A SNAPSHOT may ship a partial guide for its own major, or
none yet.

If `next` resolves within the installed major, there is one hop. Read the breaking changes for
that major at the top of the installed `CHANGELOG.md`.

## Phase 3b: Install once

Do Phase 3b for the first hop only. Leave the spec as `next`, and re-resolve it with the package
manager's update command for the package:

- pnpm: `pnpm update @xh/hoist`
- yarn 1: `yarn upgrade @xh/hoist`
- yarn 2+: `yarn up @xh/hoist`
- npm: `npm update @xh/hoist`

Then confirm that `package.json` still reads `next`. If the command rewrote it, restore it. Then
run the install and dedupe as in Phase 3b. Later hops start at Phase 3c.

## Phase 3h: Commit

The first hop's commit carries the `package.json` and lockfile changes. Later hop commits hold
only their migrations.
