#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .github/actions/setup defaults to node 24 (CI matrix: 20/22/24).
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts skips lifecycle scripts that touch .git; pnpm rebuild runs allowed dependency builds.
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
# tests/runtime-browser/{test,initialization.test}.ts launch Playwright chromium (CI: pnpm playwright install chromium).
PLAYWRIGHT_BROWSERS_PATH=/opt/ms-playwright pnpm exec playwright install --with-deps chromium
chmod -R a+rX /opt/ms-playwright
