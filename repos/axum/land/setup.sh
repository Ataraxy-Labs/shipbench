#!/bin/bash
# RealRepoBench .land/setup.sh for tokio-rs/axum
# CI test-versions job runs stable (+beta); no root rust-toolchain file (axum-macros/rust-toolchain pins a nightly only for its own dir).
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl ca-certificates git build-essential pkg-config libssl-dev >/dev/null

# Toolchain lives in system paths (tests run as an unprivileged user with a fresh HOME).
export CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup
curl -fsSL https://sh.rustup.rs | sh -s -- -y --no-modify-path --profile minimal \
  --default-toolchain stable --component llvm-tools-preview

# Real LLVM tools (not rustup proxies) so land-runner's RustLlvmCov witness finds them via `which`.
SYSROOT="$(/opt/cargo/bin/rustc +stable --print sysroot)"
ln -sf "$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/llvm-profdata" /usr/local/bin/llvm-profdata
ln -sf "$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/llvm-cov" /usr/local/bin/llvm-cov

# Thin wrappers pin CARGO_HOME/RUSTUP_HOME + offline mode for every build/test unit (identical env
# in build and test units => identical fingerprints => zero recompilation after `after=build-*`).
for tool in cargo rustc rustdoc; do
  printf '#!/bin/sh\nexport CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup CARGO_NET_OFFLINE=true CARGO_INCREMENTAL=0\nexec /opt/cargo/bin/%s "$@"\n' "$tool" > "/usr/local/bin/$tool"
  chmod 755 "/usr/local/bin/$tool"
done

# Pre-fetch every crate so build/test VMs need zero network.
/opt/cargo/bin/cargo fetch --locked
chmod -R a+rX /opt/cargo /opt/rustup
