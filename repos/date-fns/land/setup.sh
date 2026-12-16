#!/bin/bash
# RealRepoBench .land/setup.sh for date-fns/date-fns
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git tzdata >/dev/null
# CI uses jdx/mise-action with mise.toml `node = "26"` (`latest` at the base commit); pin the current 26.x.
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# mise.toml asks for `pnpm = "latest"` and there is no packageManager field: pin pnpm latest as of the window's
# last commit (2026-10-24), which reads the lockfileVersion 9.0 pnpm-lock.yaml of every commit in the window.
npm i -g pnpm@12.15.0
# --ignore-scripts keeps installs hermetic; pnpm rebuild runs the allowBuilds entries (esbuild, @swc/core, ...).
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 pnpm install --no-frozen-lockfile --ignore-scripts
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 pnpm rebuild
