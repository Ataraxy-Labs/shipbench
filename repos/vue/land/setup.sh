#!/bin/bash
# RealRepoBench .land/setup.sh for vuejs/core
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .node-version: lts/* (test.yml uses node-version-file) -> the current LTS line is 26.x; pin it.
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# packageManager (HEAD: pnpm@12.25.1) is read per commit, so every commit in the window installs with its own pnpm.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts skips `preinstall: npx only-allow pnpm` (network), simple-git-hooks (.git writes) and
# puppeteer's Chromium download (e2e only, out of scope). The unit projects need no dependency build scripts.
PUPPETEER_SKIP_DOWNLOAD=true pnpm install --frozen-lockfile --ignore-scripts
