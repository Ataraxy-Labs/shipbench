#!/bin/bash
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# Node is pinned by .nvmrc (26.3.0); Node 26 ships without corepack, so install pnpm via npm.
NODE_VERSION="$(tr -d 'v \n' < .nvmrc)"
curl -fsSL "https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz" | tar -xJ -C /usr/local --strip-components=1
# packageManager moves (pnpm 11 -> 12) inside the 50-commit window: read it from package.json at setup time.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts keeps installs hermetic; pnpm rebuild then runs the allowBuilds list (nx, esbuild).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
