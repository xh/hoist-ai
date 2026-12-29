# Library Changelogs

Read this for a package that other projects install: a Hoist library, a client plugin that wraps
Hoist, or any other shared npm package or Grails plugin.

The readers are developers and their agents, upgrading an app. They scan the entry to learn three
things: what they must change, what is new, and what now behaves differently. An agent also searches
it for a name that no longer resolves. How a feature works belongs in the package docs and the doc
comments. Upgrade steps in detail belong in the upgrade notes, if the library writes them.

## Keep

- **Every action an app must take**, under Breaking Changes. Name the old and new identifiers, the
  required version, and any codemod. Agents search for the old names, so keep them exact.
- **Actions outside the code:** a database change, a new config entry, or a new environment variable.
- **The opt-out for a changed default.** Name the option that restores the prior behavior.
- **Headline features.** Name the class, option or method a reader would search for, and say in one
  clause what it does. Link its docs for detail.
- **Visible behavior changes**, such as a new default. Apps may need to check their UI or their data.
- **Fixes a user or developer could notice.** Name the class or component and the symptom.
- **A changed requirement on another library.** For a client plugin, always keep the Hoist version it
  brings in or requires. An app often gets Hoist only through the plugin.

## Also cut

- **API inventories:** a list of every method or option of a new class. Name the class and its main
  use.
- **Minor CSS variables and classes** that apps are unlikely to set or target.
- **Internal visual changes**, such as a restyled admin tab. Keep features that admins use.

## Also consolidate

- **Group single-option additions** in one bullet: "Added `Foo.bar`, `Baz.qux` and `Quux.corge`."
- **Group type renames and removals** in one breaking bullet when none needs its own instruction.
- **Use sub-bullets** only for one breaking change that needs several distinct actions.

## Order

1. **Breaking Changes:** library and tool requirements first, then renames that have a codemod, then
   behavior changes, then removed and renamed APIs.
2. **New Features and Bug Fixes:** the largest or most visible first. Then group by area, in the
   order the repo's conventions give, or by package.
3. **Libraries:** follow the repo's rule on which bumps to list. With no rule, list major and minor
   bumps and leave out patches.

## Upgrade notes

Upgrade notes need the detail that curation cuts. Write them from the original fragments, in the
backup or in git history, not from the curated entry.

## Example

These bullets, from several fragments:

```markdown
* Added `Widget.collapsible`, which shows a toggle in the header. Default false, as before.
* Added `--xh-widget-toggle-size`, default 16px, and the `xh-widget__toggle` class.
* Added `Widget.onToggle`, `Widget.toggleIcon` and `Widget.toggleTooltip`.
* Fixed the new `Widget` toggle not turning in the dark theme.
```

become one:

```markdown
* Added `Widget.collapsible`, which shows a toggle that collapses the widget to its header.
```
