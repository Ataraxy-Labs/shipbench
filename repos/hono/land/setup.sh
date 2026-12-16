#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl unzip xz-utils ca-certificates git >/dev/null
# .tool-versions: nodejs 24.21.0, bun 1.2.19, pnpm 12.6.0 (packageManager: pnpm@12.6.0)
curl -fsSL https://nodejs.org/dist/v24.21.0/node-v24.21.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pnpm version follows each commit's packageManager field (HEAD: pnpm@12.6.0), so base..HEAD all install cleanly.
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
curl -fsSL https://github.com/oven-sh/bun/releases/download/bun-v1.2.19/bun-linux-x64-baseline.zip -o /tmp/bun.zip
unzip -q -o /tmp/bun.zip -d /tmp/bun-extract
install -m 755 /tmp/bun-extract/bun-linux-x64-baseline/bun /usr/local/bin/bun
rm -rf /tmp/bun.zip /tmp/bun-extract
# No root lifecycle hooks; pnpm-workspace.yaml allowBuilds disables every dependency build script anyway.
pnpm install --frozen-lockfile --ignore-scripts
# Warm vite-plus's home (used by `vp pack` in the build unit) so build/test VMs need no network.
mkdir -p /opt/vp-home
W=/tmp/vp-warm
mkdir -p "$W" && cp package.json "$W/" && ln -sfn "$PWD/node_modules" "$W/node_modules"
printf 'import { expect, test } from "vite-plus/test";\ntest("vp home", () => expect(1).toBe(1));\n' > "$W/warm.test.ts"
(cd "$W" && VP_HOME=/opt/vp-home ./node_modules/.bin/vp test run warm.test.ts)
rm -rf "$W"
chmod -R a+rX /opt/vp-home
