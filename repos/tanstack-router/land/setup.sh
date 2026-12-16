#!/bin/bash
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .nvmrc moves (26.12.1 -> 26.15.0) inside the 50-commit window: read it at setup time.
# Node 26 ships without corepack, so install pnpm (packageManager) via npm.
NODE_VERSION="$(tr -d 'v \n' < .nvmrc)"
curl -fsSL "https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz" | tar -xJ -C /usr/local --strip-components=1
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts keeps installs hermetic; pnpm rebuild then runs the allowBuilds list (@swc/core, nx, esbuild).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
