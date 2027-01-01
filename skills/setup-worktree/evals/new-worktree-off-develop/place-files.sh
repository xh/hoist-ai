#!/usr/bin/env bash
# Build a small Hoist-shaped app repo in app/. The eval sandbox blocks writes to .git/worktrees in
# the working directory itself, and to folders beside it, so the repo sits one level down. Its origin
# is a bare clone inside .git, so the run needs no network. origin has `main` and `develop`. A gitignored `.env` exists
# only in this checkout, as in a real app.
set -eu
mkdir app
cd app
git init -q -b main .
git config user.name "Eval"
git config user.email "eval@example.com"
mkdir -p client-app
printf '{\n  "name": "client-app",\n  "private": true\n}\n' > client-app/package.json
printf '.env\n.claude/settings.local.json\nnode_modules/\n' > .gitignore
git add -A
git commit -q -m "Initial commit"
git branch develop
git clone -q --bare . .git/eval-origin.git
git remote add origin "$(pwd)/.git/eval-origin.git"
git fetch -q origin
printf 'APP_ENV=dev\n' > .env
