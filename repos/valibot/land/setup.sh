#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .github/actions/environment: node-version 24 ; packageManager: pnpm@12.27.0
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pnpm version follows each commit's packageManager field (HEAD: pnpm@12.27.0), so base..HEAD all install cleanly.
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
# No root lifecycle hooks; --ignore-scripts skips dependency postinstalls (sharp/workerd/@ast-grep are website/lint-only).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild esbuild
