# App Changelogs

Read this for an application that people run. Hoist can show an app's `CHANGELOG.md` in the app
itself, as release notes.

Unless the repo's conventions say otherwise, the readers are the app's users. They want to know what
they can do now, what looks or works differently, and whether the problem they reported is fixed.
They do not know the code. The people who deploy and support the app read it too, so a few technical
entries can stay.

## Keep

- **New things users can do.** Name the screen, tab or button as the app's UI names it.
- **Changes to something users already do:** a moved control, a new default, a changed calculation.
  Say what to do now, if that is not clear.
- **Fixes to problems users could see.** Describe the symptom, not the cause.
- **Changes to access:** who can now see or do something, and the role they need.
- **Changes to numbers.** If a total, a rate or a report now gives a different result, always keep
  it and say which one.
- **Lost or reset settings**, such as saved views that users must create again.
- **Actions for the people who deploy the app**, such as a new config entry or a database change.
  Put these under Technical.

## Also cut

- **Code names:** classes, components, endpoints and tables. Rewrite the entry in the words the UI
  uses. If nothing is left to say, cut the entry. Exact names stay in the actions for people who
  deploy the app.
- **Most Technical entries:** refactors, test and build changes, and developer tools.
- **What a Hoist upgrade brings**, unless users will see it. If they will, describe what they see and
  put it under New Features or Bug Fixes.

Check a UI name against the source before you use it. Do not guess what users see from a class name.
If you cannot tell whether users will notice a change, keep the entry and ask.

## Order

1. **New Features and Bug Fixes:** what the most users will notice first. Then group by the app's own
   areas, such as its tabs or modules. If the app's entries start with an area name, such as
   "Invoices: ", keep that form.
2. **Technical:** actions for people who deploy the app first.
3. **Libraries:** follow the repo's rule on which bumps to list. With no rule, list major and minor
   bumps of Hoist and the main libraries.

## Example

These bullets, from several fragments:

```markdown
* Added `InvoiceExportModel` and a new `/invoice/export` endpoint.
* Added an Export button to the Invoices tab toolbar, backed by `InvoiceExportModel`.
* Fixed `InvoiceExportModel` ignoring the grid filter.
* Fixed a race in `ClientStore.loadAsync` that left the client picker empty on a slow connection.
```

become two:

```markdown
### New Features

* Added an Export button to the Invoices tab.

### Bug Fixes

* Fixed the client picker sometimes staying empty on a slow connection.
```
