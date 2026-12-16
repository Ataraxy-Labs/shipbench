#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git build-essential pkg-config >/dev/null
# .nvmrc: 24 ; packageManager: pnpm@11.1.1
curl -fsSL https://nodejs.org/dist/v24.24.0/node-v24.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
# pnpm version follows each commit's packageManager field (HEAD: pnpm@11.1.1), so base..HEAD all install cleanly.
PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1].split('+')[0]")
npm i -g "pnpm@${PNPM_VERSION}"
# --ignore-scripts skips root "preinstall: npx only-allow pnpm" and "postinstall: simple-git-hooks" (.git writes).
pnpm install --frozen-lockfile --ignore-scripts
pnpm rebuild esbuild
# Native Oxc JSX compiler (napi). main-ci.yml builds it with stable Rust before testing because
# @solidjs/vite-plugin (web/element suites) resolves the workspace compiler. It reads only
# packages/compiler/** (touched by 5/50 benchmark commits), so it is built here once instead of
# in the per-commit JS build unit (which would recompile Rust on every commit).
export CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup
curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain stable --no-modify-path
export PATH=/opt/cargo/bin:$PATH
cargo fetch --locked --manifest-path packages/compiler/Cargo.toml
pnpm --filter @solidjs/compiler run build
chmod -R a+rX /opt/cargo /opt/rustup
