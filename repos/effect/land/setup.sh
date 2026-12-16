#!/bin/bash
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .github/actions/setup/action.yaml pins node 26.12.1 (no corepack in Node >= 25, so install pnpm via npm).
curl -fsSL https://nodejs.org/dist/v26.12.1/node-v26.12.1-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts skips root "prepare" (AGENTS.md symlink + effect-tsgo patch; typecheck-only, not needed for vitest).
# pnpm rebuild then runs the dependency build scripts allowed by pnpm-workspace.yaml allowBuilds.
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
