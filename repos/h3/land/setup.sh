#!/bin/bash
# RealRepoBench .land/setup.sh for unjs/h3
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends curl xz-utils ca-certificates git >/dev/null
# ci.yml uses unjs/setup-jup with its default node-version `lts` (no project pin) -> the current LTS line is 26.x.
curl -fsSL https://nodejs.org/dist/v26.15.0/node-v26.15.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# No packageManager pin (jup installs its default pnpm): pin pnpm latest as of the window's last commit (2026-12-11);
# every commit's pnpm-lock.yaml is lockfileVersion 9.0.
npm i -g pnpm@12.29.0
# pnpm-workspace.yaml allowBuilds disables every dependency build script; --ignore-scripts keeps the install hermetic.
pnpm install --frozen-lockfile --ignore-scripts
