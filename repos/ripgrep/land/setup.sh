#!/bin/bash
# RealRepoBench .land/setup.sh for BurntSushi/ripgrep
set -euo pipefail
export GIT_DIR=/nonexistent
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq --no-install-recommends \
  curl ca-certificates git build-essential pkg-config >/dev/null

export CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup
curl -fsSL https://sh.rustup.rs | sh -s -- -y --no-modify-path --profile minimal \
  --default-toolchain stable --component llvm-tools-preview

SYSROOT="$(/opt/cargo/bin/rustc +stable --print sysroot)"
ln -sf "$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/llvm-profdata" /usr/local/bin/llvm-profdata
ln -sf "$SYSROOT/lib/rustlib/x86_64-unknown-linux-gnu/bin/llvm-cov" /usr/local/bin/llvm-cov

for tool in cargo rustc rustdoc; do
  printf '#!/bin/sh\nexport CARGO_HOME=/opt/cargo RUSTUP_HOME=/opt/rustup CARGO_NET_OFFLINE=true CARGO_INCREMENTAL=0\nexec /opt/cargo/bin/%s "$@"\n' "$tool" > "/usr/local/bin/$tool"
  chmod 755 "/usr/local/bin/$tool"
done

/opt/cargo/bin/cargo fetch --locked
chmod -R a+rX /opt/cargo /opt/rustup
