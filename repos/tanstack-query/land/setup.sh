#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# Node is pinned by .nvmrc (24.22.1 across the 50-commit window); pnpm by packageManager.
NODE_VERSION="$(tr -d 'v \n' < .nvmrc)"
curl -fsSL "https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz" | tar -xJ -C /usr/local --strip-components=1
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts keeps installs hermetic; pnpm rebuild then runs the allowBuilds list (nx, esbuild, @swc/core).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
# vue-query's test:lib:3 runs `vue-demi-switch 3` before vitest (vue-demi postinstall is disabled in allowBuilds).
(cd packages/vue-query && pnpm exec vue-demi-switch 3)
