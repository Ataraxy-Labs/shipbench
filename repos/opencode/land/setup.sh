#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl unzip xz-utils ca-certificates git ripgrep \
  python3 python3-setuptools gcc g++ make pkg-config libc6-dev >/dev/null
curl -fsSL https://nodejs.org/dist/v24.15.0/node-v24.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
curl -fsSL https://github.com/oven-sh/bun/releases/download/bun-v1.4.4/bun-linux-x64-baseline.zip -o /tmp/bun.zip
unzip -q -o /tmp/bun.zip -d /tmp/bun-extract
install -m 755 /tmp/bun-extract/bun-linux-x64-baseline/bun /usr/local/bin/bun
ln -sf /usr/local/bin/bun /usr/local/bin/bunx
rm -rf /tmp/bun.zip /tmp/bun-extract
printf '[user]\n\tname = opencode\n\temail = bot@opencode.ai\n' > /etc/gitconfig
# --ignore-scripts skips husky's prepare hook (which reads .git/HEAD); we run fix-node-pty & electron install explicitly.
bun install --frozen-lockfile --ignore-scripts
bun run --cwd packages/core fix-node-pty
ELECTRON_INSTALL="$(find node_modules/.bun -path '*/node_modules/electron/install.js' | head -1)"
if [ -n "$ELECTRON_INSTALL" ]; then node "$ELECTRON_INSTALL"; fi
