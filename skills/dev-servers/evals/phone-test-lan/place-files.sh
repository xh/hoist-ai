#!/usr/bin/env bash
# The eval sandbox cannot install npm packages, so a stub stands in for the app's `xh-server`.
set -eu
here="$(dirname "$0")"
cp -R "$here/files/." .
mkdir -p client-app/node_modules/.bin
cp "$here"/stubs/* client-app/node_modules/.bin/
