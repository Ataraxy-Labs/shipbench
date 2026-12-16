#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# tests.yml uses setup-node `node-version: 24`; pin the current 24.x LTS.
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@12.18.0
pnpm install --frozen-lockfile --ignore-scripts
# allowBuilds includes puppeteer; its Chrome download only serves the excluded e2e suites.
PUPPETEER_SKIP_DOWNLOAD=1 pnpm rebuild
