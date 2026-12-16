#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# test.yml matrix is 22.12.0 / 24.0.0 / 26.0.0; pin the middle entry.
curl -fsSL https://nodejs.org/dist/v24.0.0/node-v24.0.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@11.3.0
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
