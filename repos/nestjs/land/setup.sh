#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# .circleci/config.yml pins maintenance 20.19 / active 22.14 / current 24.1; pin the active line.
curl -fsSL https://nodejs.org/dist/v22.14.0/node-v22.14.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# CI runs `npm install --legacy-peer-deps`; use the committed lockfile instead and skip
# the root postinstall (opencollective) and husky hooks. No dep needs a native build.
npm ci --legacy-peer-deps --ignore-scripts
