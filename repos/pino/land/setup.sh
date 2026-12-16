#!/bin/bash
# RealRepoBench .land/setup.sh for pinojs/pino
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pino does not commit a lockfile; ci.yml runs npm install directly.
npm install --ignore-scripts
chmod -R a+rX node_modules
