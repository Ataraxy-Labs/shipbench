#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# tests.yml matrix: node 24.x ; packageManager: pnpm@11.23.0 (nodeLinker: hoisted)
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pnpm version follows each commit's packageManager field (HEAD: pnpm@11.23.0), so base..HEAD all install cleanly.
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
# --ignore-scripts skips husky's git-hook install and msw's worker copy; esbuild's binary check is rebuilt.
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild esbuild
