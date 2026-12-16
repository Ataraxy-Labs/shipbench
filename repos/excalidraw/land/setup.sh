#!/bin/bash
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# test.yml: node-version 22.x (engines >=22.13.0)
curl -fsSL https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# The benchmark window spans "chore(repo): Move to pnpm (#12655)" (commit 21 of 50): base..commit 20 are
# yarn@1.22.22 + yarn.lock, later commits are pnpm + pnpm-lock.yaml. Install with whichever the commit pins.
PM=$(node -p "require('./package.json').packageManager")
if [ -f pnpm-lock.yaml ]; then
  npm i -g "${PM}"
  # --ignore-scripts skips root "prepare": "husky install" (which reads .git/);
  # pnpm rebuild then builds the allowBuilds dependencies (esbuild, core-js, protobufjs, @parcel/watcher).
  pnpm install --frozen-lockfile --ignore-scripts
  pnpm rebuild
else
  npm i -g "${PM}"
  # Same husky skip; esbuild's platform binary arrives via optionalDependencies, so no postinstall is needed.
  yarn install --frozen-lockfile --ignore-scripts --non-interactive
fi
