#!/usr/bin/env bash
# The eval sandbox cannot install npm packages, so stubs stand in for the app's `xh-server` and
# `xh-checkouts`. The prompt names a checkout in ../hoist-react, so build a small one there.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/files/." .
mkdir -p client-app/node_modules/.bin
cp "$here"/stubs/* client-app/node_modules/.bin/
mkdir -p ../hoist-react/data
cd ../hoist-react
printf '{\n  "name": "@xh/hoist",\n  "version": "92.0.0-SNAPSHOT"\n}\n' > package.json
printf 'export class Store {}\n' > data/Store.ts
git init -q -b store-change .
git config user.name "Eval"
git config user.email "eval@example.com"
git add -A
git commit -q -m "Change Store"
