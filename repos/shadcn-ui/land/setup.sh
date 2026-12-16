#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# test.yml uses setup-node `node-version: 22` (.nvmrc's v20.5.1 is stale); pin the current 22.x LTS.
curl -fsSL https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@10.33.4
printf '[user]\n\tname = shadcn\n\temail = bench@example.com\n[init]\n\tdefaultBranch = main\n' > /etc/gitconfig
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
