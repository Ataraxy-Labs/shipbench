#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git python3 build-essential >/dev/null
# .nvmrc: 26 (ci.yml test matrix 22.x/24.x/26.x) ; packageManager: pnpm@12.23.0
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pnpm version follows each commit's packageManager field (HEAD: pnpm@12.23.0), so base..HEAD all install cleanly.
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
# --ignore-scripts skips lefthook's git-hook install (.git writes) and docs/demo postinstalls.
pnpm install --frozen-lockfile --ignore-scripts
# ci.yml: "Rebuild native bindings for matrix node" (sqlite-backed test instances).
pnpm -r rebuild better-sqlite3
pnpm rebuild esbuild
