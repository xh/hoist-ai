
## Client Plugins

This application uses client-specific plugins that wrap core Hoist dependencies, adding an
intermediate layer between the app and the Hoist framework.

| Plugin | Type | Provides | Docs |
|--------|------|----------|------|
{{PLUGIN_TABLE}}

{{PLUGIN_NOTES}}

Read a plugin's docs before you change code that uses its APIs. If the table lists none, read its
source. A plugin can extend, override or restrict Hoist defaults. A plugin can also bring in
`@xh/hoist` or `hoist-core`, so read their installed versions from the package manager and Gradle,
not only from this app's own dependency declarations.
