#!/bin/bash
# RealRepoBench .land/setup.sh for oxc-project/oxc (Rust / RustLlvmCov).
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl ca-certificates git build-essential pkg-config xz-utils >/dev/null
# Node 26.12.1 (.node-version) + pnpm 12.7.0 (packageManager): oxlint's `--type-aware` CLI tests spawn
# `oxlint-tsgolint` from root node_modules/.bin, exactly like CI's oxc-project/setup-node step.
curl -fsSL https://nodejs.org/dist/v26.12.1/node-v26.12.1-linux-x64.tar.xz | tar -xJ -C /usr/local --strip-components=1
npm i -g --silent pnpm@12.7.0
pnpm install --frozen-lockfile --ignore-scripts --store-dir /opt/pnpm-store --reporter=silent
export CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup
export PATH=/opt/cargo/bin:$PATH
curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain none --no-modify-path
# Install exactly the channel/profile/components/targets pinned by rust-toolchain.toml
# (no-arg `rustup toolchain install` reads the file from the repo root), so the rustup
# proxies never try to download anything inside the offline test VMs.
rustup toolchain install
rustup component add llvm-tools-preview
for b in cargo rustc rustdoc rustup; do ln -sf "/opt/cargo/bin/$b" "/usr/local/bin/$b"; done
# land-runner's RustLlvmCov engine needs the toolchain-matched llvm-profdata / llvm-cov on PATH.
LLVM_BIN="$(rustc --print sysroot)/lib/rustlib/x86_64-unknown-linux-gnu/bin"
ln -sf "$LLVM_BIN/llvm-profdata" /usr/local/bin/llvm-profdata
ln -sf "$LLVM_BIN/llvm-cov" /usr/local/bin/llvm-cov
cargo fetch --locked
# Shared cargo settings for every build/test unit (read from $CARGO_HOME/config.toml), so a
# `keep` build unit and its after= test units can never drift apart and trigger a recompile:
#  - offline: test VMs have no network; every crate was fetched above.
#  - incremental=false: deterministic, smaller kept target/ (upstream CI does the same).
#  - debug=0: coverage maps live in __llvm_covmap, not DWARF; keeps the kept target/ small.
cat > /opt/cargo/config.toml <<'EOF'
[net]
offline = true

[build]
incremental = false

[profile.dev]
debug = 0
EOF
chmod -R a+rX /opt/cargo /opt/rustup
