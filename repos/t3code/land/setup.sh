#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils libatomic1 openssh-client procps git \
  pkg-config gcc g++ libc6-dev libsecret-1-dev >/dev/null
curl -fsSL https://nodejs.org/dist/v26.14.0/node-v26.14.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g pnpm@12.26.0
# --ignore-scripts skips root "prepare": "vp config --no-agent" (which reads .git/HEAD);
# pnpm rebuild then builds allowed native deps (esbuild, node-pty, sharp, etc.).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
node "$(find node_modules/.pnpm -path '*/node_modules/electron/install.js' | head -1)"
(cd apps/web && PLAYWRIGHT_BROWSERS_PATH=/opt/ms-playwright pnpm exec playwright install --with-deps chromium)
chmod -R a+rX /opt/ms-playwright
mkdir -p /opt/vp-home
W=/tmp/vp-warm
mkdir -p "$W" && cp package.json "$W/" && ln -sfn "$PWD/node_modules" "$W/node_modules"
printf 'import { expect, test } from "vite-plus/test";\ntest("vp home", () => expect(1).toBe(1));\n' > "$W/warm.test.ts"
(cd "$W" && VP_HOME=/opt/vp-home ./node_modules/.bin/vp test run warm.test.ts)
chmod -R a+rX /opt/vp-home
