# Changelog

## 74.0.0-SNAPSHOT - unreleased

### 🎁 New Features

* `GridModel` exports now include column group headers in Excel output.

### 🐞 Bug Fixes

* Fixed an issue where, when a user had previously configured a custom column ordering via the column chooser and then subsequently reloaded the application, the persisted column state was being incorrectly ignored by `GridModel` — this was caused by a race between the persistence provider initialization and the initial `loadAsync()` call; the fix leverages a new internal `persistenceReady` promise to ensure columns are only restored once the provider has fully initialized.

## 73.2.0 - 2026-11-04

### 🐞 Bug Fixes

* `DateInput` no longer loses focus on mobile when its picker closes.
