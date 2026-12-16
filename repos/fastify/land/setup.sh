#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git >/dev/null
# ci.yml test-unit matrix runs Node 24/26 on ubuntu; pin the current 24.x LTS (bundles npm 11.21, which .npmrc needs: >= 11.17).
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# fastify ships no lockfile (.npmrc: package-lock=false), so ci.yml itself runs `npm install --ignore-scripts`.
npm install --ignore-scripts
