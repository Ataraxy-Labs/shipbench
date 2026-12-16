#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# engines: ^22.13 || ^24 || ^26; CI runs test:node22/24/26 and pins node@24 for its GHA jobs.
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# Read pnpm from packageManager so the pin follows the checked-out commit.
npm i -g "pnpm@$(node -p 'require("./package.json").packageManager.split("@")[1].split("+")[0]')"
# --ignore-scripts skips root "prepare": "husky" (which writes .git/hooks); pnpm rebuild runs allowed dep builds.
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild
