#!/bin/sh
set -eu
FILE=""
for arg in "$@"; do FILE="$arg"; done
if [ -n "$FILE" ] && grep -q "compiled-fixtures" "$FILE" 2>/dev/null; then
  exec ./node_modules/.bin/vitest run --config vitest.config.mts "$@"
else
  exec ./node_modules/.bin/vitest run --config .land/vitest-fast.config.mts "$@"
fi
