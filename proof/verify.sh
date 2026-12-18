#!/usr/bin/env bash
set -euo pipefail

# Verify Land's carry-over soundness proof (`src/CarrySound.antt`) with Anthropic's
# AnTT proof assistant (`https://github.com/anthropics/rattle`).
#
# Usage:
#   ./proof/verify.sh                      # clones anthropics/rattle into a temp dir and builds antt + antt-core
#   RATTLE_DIR=/path/to/rattle ./proof/verify.sh
#   RATTLE_DIR=/path/to/rattle ANTT=/path/to/antt ANTT_CORE=/path/to/antt-core ./proof/verify.sh

PROOF_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT

RATTLE_DIR="${RATTLE_DIR:-}"
if [[ -z "$RATTLE_DIR" ]]; then
  echo "== Cloning anthropics/rattle (shallow) =="
  git clone --depth 1 https://github.com/anthropics/rattle.git "$WORK_DIR/rattle"
  RATTLE_DIR="$WORK_DIR/rattle"
fi
RATTLE_DIR="$(cd "$RATTLE_DIR" && pwd)"

ANTT="${ANTT:-}"
ANTT_CORE="${ANTT_CORE:-}"
if [[ -z "$ANTT" || -z "$ANTT_CORE" ]]; then
  echo "== Building antt and antt-core from $RATTLE_DIR/antt =="
  CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$WORK_DIR/antt-target}" \
    cargo build --manifest-path "$RATTLE_DIR/antt/Cargo.toml" --bin antt --bin antt-core
  TARGET_DIR="${CARGO_TARGET_DIR:-$WORK_DIR/antt-target}"
  ANTT="${ANTT:-$TARGET_DIR/debug/antt}"
  ANTT_CORE="${ANTT_CORE:-$TARGET_DIR/debug/antt-core}"
fi

# Stage project with absolute std mount so verification works from any clone path.
mkdir -p "$WORK_DIR/proj/src"
cp "$PROOF_DIR/src/Lib.antt" "$PROOF_DIR/src/CarrySound.antt" "$WORK_DIR/proj/src/"
cat > "$WORK_DIR/proj/antt-project.json" <<JSON
{
  "name": "land",
  "mounts": {
    "std": "$RATTLE_DIR/antt/lib"
  }
}
JSON

cd "$WORK_DIR/proj"

echo "== 1. Format check =="
"$ANTT" fmt --check src/Lib.antt src/CarrySound.antt

echo "== 2. Typecheck (no cache, zero axioms, zero native extensions) =="
"$ANTT" check --no-cache src

echo "== 3. Trust report =="
"$ANTT" report --no-cache src/CarrySound.antt | python3 -c '
import json, sys
r = json.load(sys.stdin)
print("verdict:", r["verdict"])
print("trust:", json.dumps(r["trust"]))
print("counters:", json.dumps(r["counters"]))
assert r["verdict"] == "accepted", f"unexpected verdict: {r}"
assert r["trust"]["clean"] is True, f"unclean trust report: {r}"
assert not r["trust"]["assumed"] and not r["trust"]["native_extensions"], f"non-empty trust assumptions: {r}"
'

echo "== 4. Independent kernel check (antt-core) =="
if [[ "$(uname -s)" == "Linux" ]]; then
  CACHE_DIR="$WORK_DIR/cache"
  mkdir -p "$CACHE_DIR"
  ANTT_CACHE_DIR="$CACHE_DIR" "$ANTT" check src
  "$ANTT_CORE" --kernel both \
    --show land.CarrySound.carry_sound \
    --show land.CarrySound.decide_sound \
    "$CACHE_DIR"
else
  "$ANTT" print --standalone --no-cache src/CarrySound.antt > CarrySound.standalone.core.antt
  python3 -c '
txt = open("CarrySound.standalone.core.antt").read()
blocks = txt.split("\n\n")
out = [b for b in blocks if not (b.startswith("data \"Prim.") or b.startswith("record \"Prim.") or b.startswith("\"Prim."))]
open("CarrySound.noprim.core.antt", "w").write("\n\n".join(out) + "\n")
'
  "$ANTT_CORE" --kernel new \
    --show land.CarrySound.carry_sound \
    --show land.CarrySound.decide_sound \
    CarrySound.noprim.core.antt | tail -n 16
  echo "(Note: antt-core --kernel proved runs on Linux x86-64 only; run this script on Linux to cross-check with --kernel both.)"
fi
