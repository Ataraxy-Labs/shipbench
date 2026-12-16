#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# .github/workflows/setup uses `node-version-file: package.json` -> devEngines.runtime 26.15.0.
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@12.29.0
# LEFTHOOK=0 matches the CI setup action; --ignore-scripts also skips the lefthook install hook (.git reads).
LEFTHOOK=0 pnpm install --frozen-lockfile --ignore-scripts
LEFTHOOK=0 pnpm rebuild
