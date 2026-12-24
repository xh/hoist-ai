# Client Plugins

Read this file when Phase 1 finds a Hoist client plugin: a package other than `@xh/hoist` that
builds on Hoist, such as `@client/hoist-plugin`. A plugin often pins its own Hoist version, so
the developer must decide how it moves with the upgrade.

## Phase 2, step 5: Confirm the approach

Show what Phase 1 found, with any version map from `AGENTS.md` or `CLAUDE.md`:

```
### Client Plugins Detected

| Plugin | Current Version | Hoist Version Mapping |
|--------|----------------|----------------------|
| {plugin name} | {version} | {mapping from AGENTS.md or CLAUDE.md, or "No mapping found"} |

How should I handle the plugin version during this upgrade?
- Bump to a specific version?
- Leave unchanged?
- Other guidance?
```

Do not go on until the developer confirms the approach. Show the result in the plan's
**Client plugins** line.

## Phase 3g: Bump the plugin

In each hop where the confirmed approach calls for it:

1. Bump the plugin version in `client-app/package.json`.
2. Run the install command again from `client-app/`.

## Phase 5: Report

Fill in the report's **Client Plugin Notes** section, and keep its Next Steps item on plugin
compatibility.
