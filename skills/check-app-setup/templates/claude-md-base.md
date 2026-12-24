# Hoist Application

This is a Hoist application built on `@xh/hoist` (hoist-react) and `hoist-core`.

## Hoist Framework Documentation - READ THIS FIRST

### hoist-react (client-side)

Read the Architecture Primer below. Then use the Hoist reference tools, described under Hoist Reference Skills, for full documentation on any topic. The `using-hoist-reference` skill loads itself when you write Hoist code and routes you to them.

#### Architecture Primer

A Hoist application has three artifact types:

| Artifact | Base Class | Purpose | Lifecycle |
|----------|------------|---------|-----------|
| **Component** | `hoistCmp.factory` | UI rendering (React) | Transient - mounts and unmounts with views |
| **Model** | `HoistModel` | Observable state + business logic | Varies - linked to a component, or standalone |
| **Service** | `HoistService` | App-wide data access + shared state | Singleton - lives for the app lifetime |

**Element factories over JSX.** Hoist uses element factory functions, not JSX:
```typescript
// ✅ Hoist style
panel({title: 'Users', children: [grid(), button({text: 'Refresh'})]})
```
```tsx
// ❌ Not used in Hoist
<Panel title="Users"><Grid /><Button text="Refresh" /></Panel>
```

Pass child elements with the standard React `children` key. A container component destructures
`children` from its props and passes it on as `children`. `item` and `items` are legacy aliases
for `children`. Do not use them in new code.

**Components.** Create a component with `hoistCmp.factory`. Each component declares its model relationship:
```typescript
export const userList = hoistCmp.factory({
    model: creates(UserListModel),  // Component creates and owns this model
    render({model}) {
        return panel({title: 'Users', children: grid()});
    }
});
```

**Model wiring: `creates()` vs `uses()`**
- `creates(ModelClass)`: the component instantiates, owns, and destroys the model on unmount.
- `uses(ModelClass)`: the component receives the model from a parent, via context or an explicit prop.

**Context-based model lookup** eliminates prop drilling. When a component `creates()` a model,
Hoist publishes that model to React context. A child component that calls `uses(ModelClass)` finds
the nearest matching model in the ancestor tree. The lookup searches all public properties of
ancestor models. If `PanelModel` has a `gridModel: GridModel` property, a child `grid()` call
resolves it.

`@managed` does not affect lookup. It controls cleanup on destroy, and lookup finds a property with
or without it.

When context holds more than one model of the same type, for example two `GridModel` instances,
pass the model explicitly: `grid({model: model.leftGridModel})`.

**`doLoadAsync(loadSpec)`.** Implement this template method to opt into managed data loading.
Trigger a load with `model.loadAsync()` or `model.refreshAsync()`. Never call `doLoadAsync`
directly. A linked model that implements `doLoadAsync` loads on mount.

**HoistService.** Singleton services, installed during app init and accessed through `XH`:
```typescript
XH.fetchJson({url: 'data'});                // FetchService alias. Adds the `/api/` prefix by default
XH.getConf('featureFlag', false);            // ConfigService alias
XH.getPref('pageSize', 50);                  // PrefService alias
XH.<yourCustomService>.<yourMethodAsync>();  // Your app's services, registered during app init
```

**XH singleton.** The top-level API entry point. It gives access to services, data fetching
(`fetchJson`, `postJson`), user interaction (`toast`, `confirm`, `prompt`, `handleException`),
navigation (`navigate`, `appendRoute`), and app state (`appState`, `darkTheme`).

**Critical pitfalls:**
1. **Managing objects you do not own.** Only `@managed` objects your class creates. The provider
   owns objects passed in from outside.
2. **Mutating observables outside actions.** Use `runInAction()`, `@action`, or `@bindable`.
3. **Calling `lookupModel()` too early.** It only works during or after `onLinked()`.
4. **Calling `doLoadAsync()` directly.** Use the `loadAsync()` or `refreshAsync()` entry points.

#### Models and Decorators

This app uses TC39 decorators. Every `@observable`, `@observableRef`, `@bindable`, and
`@bindableRef` field takes the `accessor` keyword.

**HoistModel** is the core state holder:
```typescript
class UserListModel extends HoistModel {
    override persistWith = {localStorageKey: 'userList'};

    @observableRef accessor users: User[] = [];
    @bindable accessor selectedUserId: string = null;
    @bindable @persist accessor showInactive = false;
    @managed detailModel = new UserDetailModel();

    override async doLoadAsync(loadSpec: LoadSpec) {
        const users = await XH.fetchJson({url: 'users'}, {loadSpec});
        runInAction(() => this.users = users);
    }
}
```

**Key decorators:**

| Decorator | Purpose | `accessor`? |
|-----------|---------|-------------|
| `@observable` / `@observableRef` | MobX observable state, deep or reference-only | Yes |
| `@bindable` / `@bindableRef` | Observable + auto-generated action-wrapped setter | Yes |
| `@persist` | Sync property with a persistence provider (requires `persistWith`) | Yes, with the MobX decorator |
| `@managed` | Mark child object for automatic cleanup on `destroy()` | No |
| `@lookup(ModelClass)` | Inject ancestor model (linked models only, available after `onLinked`) | No |
| `@computed` | Cached derived value, on a getter | No |
| `@action` | Mark method as state-modifying | No |

**Decorator pitfalls:**
1. **Forgetting `accessor`.** `tsc` can miss it. A dev build throws when the class loads. A
   production build skips that check, and the field silently stops reacting.
2. **`@persist` before the MobX decorator.** Write `@bindable @persist accessor x`. A reversed
   pair logs a console error and the field stops persisting, with no type error.
3. **Adding MobX setup calls to a constructor.** TC39 decorators register themselves. A
   constructor needs no MobX boilerplate.
4. **Enumerating a model.** `accessor` fields are prototype getters. `Object.keys()`,
   `JSON.stringify()`, and spread do not see them. Read named properties instead.
5. **Passing `loadSpec` inside fetch options.** Pass the load context as the second argument:
   `XH.fetchJson({url}, {loadSpec})`.

### hoist-core (server-side)

- Grails application. The `hoist-core` plugin supplies the server-side framework
- Controllers extend `BaseController`, services extend `BaseService`
- Server configuration lives in `configService` and the Admin UI config entries
- Groovy/Grails conventions: convention-over-configuration, GORM for persistence

For server-side work, use the reference tools described under Hoist Reference Skills, with
`library: "core"`. The hoist-core docs are also on GitHub at https://github.com/xh/hoist-core.

## Hoist Reference Skills

The `xh` Claude Code plugin ships the `using-hoist-reference` skill. It loads itself when you are
about to write Hoist code, client or server, or ask how Hoist works. It routes you to the
reference tools below. You do not need to invoke it.

The shared `.claude/settings.json` enables XH's `xh@hoist-ai` plugin, but enabling does not
install it. Each developer should install it once per machine at user scope, which covers every
repo and worktree and auto-updates. If no `xh:` skills appear in your available skills, tell the
developer the plugin is missing and give them the command
`claude plugin install xh@hoist-ai --scope user`. Offer to run it for them.

The tools come from Hoist Docs: one MCP server, `hoist-docs` in `.mcp.json`, run from the
`@xh/hoist-docs` dev dependency of `client-app`. It answers for the Hoist versions this app has
installed, for hoist-react, hoist-core and any other Hoist library that ships docs. Its tools are
`mcp__hoist-docs__*`. Pass `library: "react"` for client code and `library: "core"` for server
code: some names, such as `Timer`, exist in both. After a Hoist upgrade, restart Claude Code so
the server reads the new versions.

If MCP is blocked or the server is not running, read the docs that ship with hoist-react under
`client-app/node_modules/@xh/hoist/docs/`, and its package READMEs. If the tools are missing, run
`/xh:check-app-setup` to configure them.

## Writing Style

Prose that ships with this code follows the `clear-writing` skill from the `xh` plugin: CHANGELOG
entries, PR descriptions, docs, and code comments. Short active sentences, one idea each, no
semicolons, no em dashes. The skill loads itself when you write a CHANGELOG entry, a PR
description, or a document. It also loads when you review a diff that includes comments. Invoke
`/xh:clear-writing` to apply it to any text.

## Commands

### Dev servers (run from anywhere in the repo)
- Start, stop, restart, check, read logs: `xh-server`. Run `xh-server --help` for the syntax.
- It comes from the npm package `@xh/hoist-cli`. If it is not on the `PATH`, use the app's copy at
  `client-app/node_modules/.bin/xh-server`. If that is missing too, ask the developer to run
  `npm install -g @xh/hoist-cli`.
- Never run `./gradlew bootRun` or the client `start` script by hand. The `dev-servers` skill has
  the full rules.

### Frontend (run from `client-app/`)
- Install: `{{PKG_MGR_INSTALL}}`
- Lint: `{{PKG_MGR_LINT}}`
- Type check: `npx tsc --noEmit`

### Backend (run from project root)
- Production build: `./gradlew war`
{{GRADLE_LOCKS}}
