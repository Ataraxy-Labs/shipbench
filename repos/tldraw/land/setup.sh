#!/bin/bash
# RealRepoBench .land/setup.sh for tldraw/tldraw
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git python3 build-essential >/dev/null
# .github/actions/setup pins node-version: 24.17.0.
curl -fsSL https://nodejs.org/dist/v24.17.0/node-v24.17.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# packageManager (HEAD: pnpm@12.16.1) is read per commit; CI gets the same version through corepack.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# CI runs a plain `pnpm install --frozen-lockfile`. Here lifecycle scripts are split out so the root postinstall's
# `husky install` never touches .git; `pnpm rebuild -r` then runs only the dependency builds allowed by
# pnpm-workspace.yaml allowBuilds (sqlite3 / zero-sqlite3 / sharp / esbuild / swc native binaries).
CI=1 pnpm install --frozen-lockfile --ignore-scripts
CI=1 pnpm rebuild -r
# The other half of the root postinstall: copies assets/ into packages/assets (fonts/icons/translations, gitignored).
pnpm refresh-assets
