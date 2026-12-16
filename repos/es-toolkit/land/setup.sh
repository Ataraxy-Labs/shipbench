#!/bin/bash
# RealRepoBench .land/setup.sh for toss/es-toolkit
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# .nvmrc pins 24.13.0 (ci.yml uses actions/setup-node with node-version-file: .nvmrc).
curl -fsSL https://nodejs.org/dist/v24.13.0/node-v24.13.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# Repo checks in Yarn 4.12.0 at .yarn/releases/yarn-4.12.0.cjs; install with node-modules linker
# so ./node_modules/.bin/vitest runs directly without PnP overhead and skips lifecycle scripts.
YARN_PATH=$(node -p 'require("fs").readFileSync(".yarnrc.yml","utf8").match(/yarnPath:\s*(\S+)/)[1]')
YARN_NODE_LINKER=node-modules node "${YARN_PATH}" install --immutable --mode=skip-build
# Minimal vitest config that inlines self-imports on demand instead of eagerly pre-bundling all of src/.
cat > /etc/vitest.config.mjs <<'EOF'
export default {
  test: {
    watch: false,
    server: {
      deps: {
        inline: [/^es-toolkit(\/.*)?$/],
      },
    },
  },
};
EOF
