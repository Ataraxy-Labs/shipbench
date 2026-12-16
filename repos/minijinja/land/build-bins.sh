#!/bin/sh
set -eu
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"$@" --message-format=json > "$out"
python3 - "$out" <<'PY'
import json, os, sys
from pathlib import Path

deps = Path("target/debug/deps")
deps.mkdir(parents=True, exist_ok=True)
linked = []
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.startswith("{"):
        continue
    m = json.loads(line)
    if m.get("reason") != "compiler-artifact":
        continue
    if not (m.get("profile") or {}).get("test"):
        continue
    exe = m.get("executable")
    if not exe or not Path(exe).is_file():
        continue
    t = m.get("target") or {}
    pid = m.get("package_id") or ""
    if "#" in pid:
        after = pid.split("#", 1)[1]
        pkg = after.split("@", 1)[0] if "@" in after else pid.split("#", 1)[0].rstrip("/").split("/")[-1]
    else:
        pkg = pid.split()[0]
    kinds = t.get("kind") or []
    name = t.get("name", "")
    if "lib" in kinds:
        key = f"land_{pkg}_lib"
    elif "bin" in kinds:
        key = f"land_{pkg}_bin_{name}"
    else:
        key = f"land_{pkg}_{name}"
    dst = deps / key
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    os.link(exe, dst)
    linked.append(key)
print(f"build-bins: linked {len(linked)} test binaries: {', '.join(sorted(linked)[:20])}")
PY
