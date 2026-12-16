#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# .nvmrc pins major 22 (ci-core.yml uses node-version-file); pin the current 22.x LTS.
curl -fsSL https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@11.1.2
# --ignore-scripts skips husky's prepare hook (.git reads).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
