#!/bin/bash
# RealRepoBench .land/setup.sh for sveltejs/kit
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl unzip xz-utils ca-certificates git >/dev/null
# .github/actions/node-setup defaults to node 24 (test matrix 22/24); pin the current 24.x LTS.
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# packageManager (HEAD: pnpm@12.21.0) is read per commit.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# ci.yml `test:others` sets up bun-version 1.4.5 for adapter-bun's `bun test .spec`.
curl -fsSL https://github.com/oven-sh/bun/releases/download/bun-v1.4.5/bun-linux-x64-baseline.zip -o /tmp/bun.zip
unzip -q -o /tmp/bun.zip -d /tmp/bun-extract
install -m 755 /tmp/bun-extract/bun-linux-x64-baseline/bun /usr/local/bin/bun
rm -rf /tmp/bun.zip /tmp/bun-extract
# ci.yml sets PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1; --ignore-scripts keeps installs hermetic, pnpm rebuild runs allowed dep builds.
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 pnpm install --frozen-lockfile --ignore-scripts
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 pnpm rebuild
