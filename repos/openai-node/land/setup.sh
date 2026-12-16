#!/bin/bash
# RealRepoBench .land/setup.sh for openai/openai-node
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .nvmrc: 24 (ci.yml installs with node-version-file before switching to the matrix runtime); pin the current 24.x LTS.
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# scripts/bootstrap requires the exact packageManager pnpm (HEAD: pnpm@11.5.1); read it per commit.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# scripts/bootstrap = `pnpm install --frozen-lockfile` + ./scripts/steady/install. The Steady mock server (git fetch +
# Deno download) only serves the excluded generated jest suite, so it is skipped. --ignore-scripts skips the root
# `prepare` (git-install build); pnpm rebuild runs the allowBuilds entries (@swc/core).
CI=true pnpm install --frozen-lockfile --ignore-scripts
CI=true pnpm rebuild
