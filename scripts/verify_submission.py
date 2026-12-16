#!/usr/bin/env python3
"""Validate ShipBench provider submissions against pinned repo manifests and schema invariants."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPOS_DIR = ROOT / "repos"
SUBS_DIR = ROOT / "submissions"

SKIP_FILENAMES = {"summary.json", "submission.schema.json"}
LOCAL_PATH_RE = re.compile(r"(/Users/|/home/[A-Za-z0-9._-]+/|C:\\\\Users\\\\)")
SECRET_RE = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|Bearer\s+[A-Za-z0-9._-]{20,})"
)
REQUIRED_TOP_KEYS = (
    "provider",
    "slug",
    "display_name",
    "upstream_url",
    "ecosystem",
    "base_sha",
    "runner_spec",
    "base",
    "commits",
)


def normalize_url(url: str) -> str:
    u = url.strip().rstrip("/")
    if u.endswith(".git"):
        u = u[:-4]
    return u


def verify_file(path: Path) -> list[str]:
    errs: list[str] = []
    raw = path.read_text(encoding="utf-8")
    if m := LOCAL_PATH_RE.search(raw):
        errs.append(f"{path}: local filesystem path leak {m.group(0)!r}")
    if m := SECRET_RE.search(raw):
        errs.append(f"{path}: potential secret/token leak matching {m.group(0)[:12]!r}...")

    try:
        data = json.loads(raw)
    except Exception as exc:
        return [f"{path}: invalid JSON ({exc})"]

    if not isinstance(data, dict):
        return [f"{path}: root JSON value must be an object"]

    for key in REQUIRED_TOP_KEYS:
        if key not in data or data[key] in (None, ""):
            errs.append(f"{path}: missing required top-level key {key!r}")

    slug = str(data.get("slug") or path.stem)
    if data.get("slug") and data["slug"] != path.stem:
        errs.append(f"{path}: slug {data['slug']!r} != filename stem {path.stem!r}")

    try:
        rel = path.resolve().relative_to(SUBS_DIR.resolve())
        if len(rel.parts) == 2:
            dir_provider = rel.parts[0]
            if data.get("provider") and data["provider"] != dir_provider:
                errs.append(f"{path}: provider {data['provider']!r} != directory {dir_provider!r}")
    except ValueError:
        pass

    manifest_path = REPOS_DIR / slug / "manifest.json"
    if not manifest_path.exists():
        errs.append(f"{path}: unknown repo slug {slug!r} (missing {manifest_path.relative_to(ROOT)})")
        return errs

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    # Check base_sha and upstream_url parity against pinned manifest.
    sub_base_sha = str(data.get("base_sha") or "")
    man_base_sha = str(manifest.get("base_sha") or "")
    if sub_base_sha and man_base_sha and sub_base_sha[:8] != man_base_sha[:8]:
        errs.append(f"{path}: base_sha {sub_base_sha[:8]!r} != manifest {man_base_sha[:8]!r}")

    sub_url = normalize_url(str(data.get("upstream_url") or ""))
    man_url = normalize_url(str(manifest.get("upstream_url") or ""))
    if sub_url and man_url and sub_url != man_url:
        errs.append(f"{path}: upstream_url {sub_url!r} != manifest {man_url!r}")

    base = data.get("base")
    if isinstance(base, dict):
        if "ok" not in base or not isinstance(base["ok"], bool):
            errs.append(f"{path}: base.ok must be a boolean")
        bw = base.get("wall_s")
        if bw is not None and float(bw) < 0:
            errs.append(f"{path}: negative base.wall_s ({bw})")
        bu = base.get("units_total")
        if bu is None or int(bu) < 0:
            errs.append(f"{path}: invalid base.units_total ({bu!r})")
    else:
        errs.append(f"{path}: 'base' must be an object")

    expected_shas = [
        (c["sha"] if isinstance(c, dict) else str(c))[:8]
        for c in manifest.get("commits", [])
    ]
    commits = data.get("commits")
    if not isinstance(commits, list):
        errs.append(f"{path}: 'commits' must be a list")
        return errs

    if len(commits) != len(expected_shas):
        errs.append(f"{path}: expected {len(expected_shas)} commits, got {len(commits)}")

    for i, c in enumerate(commits):
        if not isinstance(c, dict):
            errs.append(f"{path}: commit[{i}] must be an object")
            continue
        sha = str(c.get("sha") or "")[:8]
        if i < len(expected_shas) and sha != expected_shas[i]:
            errs.append(f"{path}: commit[{i}] sha {sha!r} != manifest {expected_shas[i]!r}")
        tot = int(c.get("units_total") or 0)
        ran = int(c.get("units_ran") or 0)
        car = int(c.get("units_carried") or 0)
        if tot < 0 or ran < 0 or car < 0:
            errs.append(f"{path}: commit[{i}] negative unit count")
        if tot > 0 and car > tot:
            errs.append(f"{path}: commit[{i}] units_carried ({car}) > units_total ({tot})")
        if tot > 0 and (ran + car) != tot:
            errs.append(f"{path}: commit[{i}] units_ran ({ran}) + units_carried ({car}) != units_total ({tot})")
        cp = c.get("carry_pct")
        if cp is not None and (float(cp) < 0.0 or float(cp) > 100.0):
            errs.append(f"{path}: commit[{i}] carry_pct out of range [0, 100] ({cp})")
        wall = c.get("wall_s")
        if wall is not None and float(wall) < 0:
            errs.append(f"{path}: commit[{i}] negative wall_s ({wall})")
        saved = c.get("saved_s")
        if saved is not None and float(saved) < 0:
            errs.append(f"{path}: commit[{i}] negative saved_s ({saved})")

    return errs


def main(argv: list[str]) -> int:
    targets = [Path(a) for a in argv[1:]] if len(argv) > 1 else [SUBS_DIR]
    files: list[Path] = []
    for t in targets:
        if t.is_dir():
            files.extend(
                p for p in sorted(t.rglob("*.json"))
                if p.name not in SKIP_FILENAMES
            )
        elif t.is_file():
            files.append(t)

    if not files:
        print("verify_submission: no submission JSON files found", file=sys.stderr)
        return 1

    all_errs: list[str] = []
    for f in files:
        all_errs.extend(verify_file(f))

    if all_errs:
        for e in all_errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"OK: verified {len(files)} submission file(s) with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
