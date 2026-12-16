#!/bin/bash
# RealRepoBench .land/setup.sh for koajs/koa
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm install --ignore-scripts --include=dev --no-audit --no-fund
npm run build || true
chmod -R a+rX node_modules dist || true
