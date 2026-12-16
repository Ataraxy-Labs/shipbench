#!/bin/bash
# RealRepoBench .land/setup.sh for unjs/unstorage
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git build-essential python3 >/dev/null
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild better-sqlite3 workerd || true
chmod -R a+rX node_modules
