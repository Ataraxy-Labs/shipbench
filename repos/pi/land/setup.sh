#!/bin/bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl xz-utils ca-certificates git fd-find ripgrep \
  build-essential pkg-config cmake perl >/dev/null
ln -sf "$(which fdfind)" /usr/local/bin/fd
curl -fsSL https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
export CARGO_HOME=/opt/cargo
export RUSTUP_HOME=/opt/rustup
curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain stable --no-modify-path
ln -sf /opt/cargo/bin/cargo /usr/local/bin/cargo
ln -sf /opt/cargo/bin/rustc /usr/local/bin/rustc
# Pre-fetch Rust crates for packages/env/daemon using Cargo.toml/Cargo.lock only (no daemon/src reads).
cargo fetch --manifest-path packages/env/daemon/Cargo.toml --config packages/env/daemon/.cargo/config.toml --locked
chmod -R a+rX /opt/cargo /opt/rustup
printf '[user]\n\tname = pi\n\temail = pi@earendil.com\n' > /etc/gitconfig
# --ignore-scripts matches ci.yml verbatim and skips husky's prepare hook (.git reads).
npm ci --ignore-scripts
npm run hydrate:model-data
npm run build:offline
