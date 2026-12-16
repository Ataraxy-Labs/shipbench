#!/usr/bin/env python3
"""Turnkey ShipBench runner harness for any CI provider or build/test tool.

Clones the upstream repository pinned in repos/<slug>/manifest.json, runs the
cold baseline at base_sha, then replays commits 1..50 sequentially and writes a
schema-valid submission JSON at submissions/<provider>/<slug>.json.

Zero external dependencies (Python 3.10+ standard library only).

Example:
  python3 scripts/run_provider.py \\
    --repo express \\
    --provider github-actions \\
    --setup-cmd "npm ci" \\
    --cmd "npm test" \\
    --runner-spec "GitHub Actions ubuntu-latest (4 vCPU x86_64 Linux)"
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPOS_DIR = ROOT / "repos"
SUBS_DIR = ROOT / "submissions"

MANIFEST_PATTERNS = (
    re.compile(r"(^|/)package\.json$"),
    re.compile(r"(^|/)(pnpm-lock\.yaml|package-lock\.json|yarn\.lock|bun\.lockb?)$"),
    re.compile(r"(^|/)pnpm-workspace\.yaml$"),
    re.compile(r"(^|/)Cargo\.(toml|lock)$"),
    re.compile(r"(^|/)(pyproject\.toml|uv\.lock|poetry\.lock|requirements.*\.txt)$"),
    re.compile(r"(^|/)go\.(mod|sum)$"),
    re.compile(r"(^|/)tsconfig(\.[^/]+)?\.json$"),
    re.compile(r"(^|/)(vitest|jest|playwright)\.config\.[^/]+$"),
)

UNITS_MARKER_RE = re.compile(r"SHIPBENCH_UNITS=(\{[^\n]+\})")


def default_runner_spec() -> str:
    cpus = os.cpu_count() or 1
    return f"{cpus} vCPU {platform.machine()} {platform.system()} ({platform.release()})"


def normalize_url(url: str) -> str:
    u = url.strip().rstrip("/")
    return u[:-4] if u.endswith(".git") else u


def is_manifest_path(path: str) -> bool:
    return any(p.search(path) for p in MANIFEST_PATTERNS)


def git(args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=cwd, text=True, capture_output=True, check=check)


def run_shell(cmd: str, cwd: Path, timeout: int, verbose: bool) -> tuple[int, float, str]:
    t0 = time.monotonic()
    try:
        if verbose:
            proc = subprocess.run(
                cmd,
                cwd=cwd,
                shell=True,
                timeout=timeout,
                text=True,
                stdout=subprocess.PIPE,
                stderr=None,
            )
            out = proc.stdout or ""
            if out:
                sys.stdout.write(out)
                sys.stdout.flush()
            return proc.returncode, round(time.monotonic() - t0, 3), out
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            shell=True,
            timeout=timeout,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        return proc.returncode, round(time.monotonic() - t0, 3), proc.stdout or ""
    except subprocess.TimeoutExpired:
        return 124, round(time.monotonic() - t0, 3), ""


def parse_units(stdout: str, fallback_total: int = 1) -> tuple[int, int, int]:
    """Extract optional SHIPBENCH_UNITS={"total":N,"ran":R,"carried":C} marker from stdout."""
    matches = UNITS_MARKER_RE.findall(stdout)
    if matches:
        try:
            obj = json.loads(matches[-1])
            total = max(0, int(obj.get("total", fallback_total)))
            ran = max(0, int(obj.get("ran", total)))
            carried = max(0, int(obj.get("carried", max(0, total - ran))))
            if total > 0 and ran + carried == total:
                return total, ran, carried
        except Exception:
            pass
    return fallback_total, fallback_total, 0


def ensure_clone(upstream_url: str, repo_dir: Path, required_shas: list[str]) -> None:
    if not (repo_dir / ".git").exists():
        print(f"[shipbench] Cloning {upstream_url} ...", flush=True)
        # Try fast treeless partial clone first (full commit graph, blobs fetched on demand).
        p = subprocess.run(
            ["git", "clone", "--filter=blob:none", "--no-checkout", upstream_url, str(repo_dir)],
            text=True,
            capture_output=True,
        )
        if p.returncode != 0:
            if repo_dir.exists():
                shutil.rmtree(repo_dir)
            subprocess.run(["git", "clone", "--no-checkout", upstream_url, str(repo_dir)], check=True)

    # Verify all required SHAs exist locally; fetch any missing ones explicitly.
    missing = [
        sha for sha in required_shas
        if git(["cat-file", "-e", f"{sha}^{{commit}}"], cwd=repo_dir, check=False).returncode != 0
    ]
    if missing:
        print(f"[shipbench] Fetching {len(missing)} commit(s) from origin...", flush=True)
        git(["fetch", "origin", *missing], cwd=repo_dir, check=False)


def diff_stats(repo_dir: Path, prev_sha: str, cur_sha: str) -> tuple[int, bool]:
    p = git(["diff", "--name-only", prev_sha, cur_sha], cwd=repo_dir, check=False)
    if p.returncode != 0:
        return 0, False
    files = [line.strip() for line in p.stdout.splitlines() if line.strip()]
    return len(files), any(is_manifest_path(f) for f in files)


def write_checkpoint(out_path: Path, payload: dict) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    tmp.replace(out_path)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Run a ShipBench 50-commit benchmark for any CI provider.")
    ap.add_argument("--repo", required=True, help="Repo slug under repos/<slug>/manifest.json (e.g. express)")
    ap.add_argument("--provider", required=True, help="Provider slug (lowercase, e.g. github-actions, blacksmith)")
    ap.add_argument("--cmd", required=True, help="Shell command that executes the repository test suite")
    ap.add_argument("--setup-cmd", default="", help="Optional install/build command run at base and on manifest changes")
    ap.add_argument("--always-setup", action="store_true", help="Run --setup-cmd before every commit")
    ap.add_argument("--clean-each-commit", action="store_true", help="Run `git clean -fdx` before every commit")
    ap.add_argument("--runner-spec", default=default_runner_spec(), help="Hardware/OS/runner description")
    ap.add_argument("--methodology-note", default="", help="Optional explanation of caching or test selection")
    ap.add_argument("--pricing-usd-per-min", type=float, default=None, help="Optional list price in USD/min")
    ap.add_argument("--out", default="", help="Output JSON path (default: submissions/<provider>/<repo>.json)")
    ap.add_argument("--workdir", default="", help="Working directory for git clone (default: temporary directory)")
    ap.add_argument("--keep-workdir", action="store_true", help="Do not delete temporary workdir after completion")
    ap.add_argument("--limit", type=int, default=0, help="Run only the first N commits (smoke-testing only)")
    ap.add_argument("--resume", action="store_true", help="Resume from existing --out checkpoint JSON")
    ap.add_argument("--timeout", type=int, default=1800, help="Per-commit timeout in seconds (default: 1800)")
    ap.add_argument("--verbose", action="store_true", help="Stream command output live")
    args = ap.parse_args(argv)

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.provider):
        print(f"ERROR: --provider must match ^[a-z0-9][a-z0-9-]*$ (got {args.provider!r})", file=sys.stderr)
        return 2

    manifest_path = REPOS_DIR / args.repo / "manifest.json"
    if not manifest_path.exists():
        print(f"ERROR: unknown repo slug {args.repo!r} (missing {manifest_path})", file=sys.stderr)
        return 2

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_path = Path(args.out) if args.out else (SUBS_DIR / args.provider / f"{args.repo}.json")

    commits_plan = manifest["commits"]
    if args.limit > 0:
        commits_plan = commits_plan[: args.limit]
        print(
            f"[shipbench] NOTE: --limit {args.limit} active (smoke test only; full submission requires all "
            f"{len(manifest['commits'])} commits).",
            flush=True,
        )

    created_temp = False
    if args.workdir:
        work_root = Path(args.workdir).resolve()
        work_root.mkdir(parents=True, exist_ok=True)
    else:
        work_root = Path(tempfile.mkdtemp(prefix=f"shipbench-{args.repo}-"))
        created_temp = True

    repo_dir = work_root / "repo"

    try:
        upstream_url = manifest["upstream_url"]
        req_shas = [manifest["base_sha"]] + [c.get("full_sha") or c["sha"] for c in commits_plan]
        ensure_clone(upstream_url, repo_dir, req_shas)

        payload: dict
        if args.resume and out_path.exists():
            payload = json.loads(out_path.read_text(encoding="utf-8"))
            done_indices = {c["index"] for c in payload.get("commits", [])}
            print(f"[shipbench] Resuming {out_path} ({len(done_indices)} commits already recorded).", flush=True)
        else:
            payload = {
                "provider": args.provider,
                "slug": args.repo,
                "display_name": manifest["display_name"],
                "upstream_url": normalize_url(upstream_url),
                "ecosystem": manifest["ecosystem"],
                "base_sha": manifest["base_sha"],
                "runner_spec": args.runner_spec,
                "recorded_at": datetime.now(timezone.utc).isoformat(),
                "base": {"ok": False, "wall_s": 0.0, "units_total": 1},
                "commits": [],
            }
            if args.methodology_note:
                payload["methodology_note"] = args.methodology_note
            if args.pricing_usd_per_min is not None:
                payload["pricing_usd_per_min"] = args.pricing_usd_per_min
            done_indices = set()

        # Phase A: Base commit baseline
        if not (args.resume and payload.get("base", {}).get("wall_s", 0) > 0):
            base_sha = manifest["base_sha"]
            print(f"[shipbench:{args.repo}] Phase A: base commit {base_sha}", flush=True)
            git(["checkout", "--force", base_sha], cwd=repo_dir)
            if args.clean_each_commit:
                git(["clean", "-fdx"], cwd=repo_dir)

            total_wall = 0.0
            setup_ok = True
            if args.setup_cmd:
                rc_s, w_s, _ = run_shell(args.setup_cmd, repo_dir, args.timeout, args.verbose)
                total_wall += w_s
                setup_ok = rc_s == 0
                if not setup_ok:
                    print(f"[shipbench:{args.repo}] WARN: base setup failed (rc={rc_s}, {w_s:.1f}s)", flush=True)

            rc_t, w_t, out_t = (1, 0.0, "") if not setup_ok else run_shell(args.cmd, repo_dir, args.timeout, args.verbose)
            total_wall = round(total_wall + w_t, 3)
            base_units, _, _ = parse_units(out_t, fallback_total=1)
            payload["base"] = {
                "ok": setup_ok and rc_t == 0,
                "wall_s": total_wall,
                "units_total": base_units,
            }
            write_checkpoint(out_path, payload)
            print(
                f"[shipbench:{args.repo}] Base {'OK' if payload['base']['ok'] else 'FAIL'} "
                f"wall={total_wall:.1f}s units={base_units}",
                flush=True,
            )

        base_wall = float(payload["base"].get("wall_s") or 0.0)
        base_units = int(payload["base"].get("units_total") or 1)
        prev_sha = manifest["base_sha"]

        # Phase B: Sequential commit replay
        for c in commits_plan:
            idx = int(c["index"])
            full_sha = c.get("full_sha") or c["sha"]
            short_sha = c["sha"][:8]
            if idx in done_indices:
                prev_sha = full_sha
                continue

            files_changed, touches_manifest = diff_stats(repo_dir, prev_sha, full_sha)
            git(["checkout", "--force", full_sha], cwd=repo_dir)
            if args.clean_each_commit:
                git(["clean", "-fdx"], cwd=repo_dir)

            wall = 0.0
            install_ran = False
            setup_ok = True
            if args.setup_cmd and (args.always_setup or touches_manifest):
                install_ran = True
                rc_s, w_s, _ = run_shell(args.setup_cmd, repo_dir, args.timeout, args.verbose)
                wall += w_s
                setup_ok = rc_s == 0

            rc_t, w_t, out_t = (1, 0.0, "") if not setup_ok else run_shell(args.cmd, repo_dir, args.timeout, args.verbose)
            wall = round(wall + w_t, 3)
            ok = setup_ok and rc_t == 0
            u_tot, u_ran, u_car = parse_units(out_t, fallback_total=base_units)
            carry_pct = round((100.0 * u_car / u_tot), 2) if u_tot > 0 else 0.0
            saved_s = round(max(0.0, base_wall * (carry_pct / 100.0)), 3) if base_wall > 0 else 0.0

            rec = {
                "index": idx,
                "sha": short_sha,
                "full_sha": full_sha,
                "subject": c.get("subject") or "",
                "files_changed": files_changed,
                "touches_manifest": touches_manifest,
                "ok": ok,
                "wall_s": wall,
                "units_total": u_tot,
                "units_ran": u_ran,
                "units_carried": u_car,
                "carry_pct": carry_pct,
                "saved_s": saved_s,
                "install_ran": install_ran,
                "failing": [],
            }
            payload["commits"].append(rec)
            payload["recorded_at"] = datetime.now(timezone.utc).isoformat()
            write_checkpoint(out_path, payload)
            prev_sha = full_sha

            print(
                f"[shipbench:{args.repo}] #{idx:02d}/{len(commits_plan)} {short_sha} "
                f"{'PASS' if ok else 'FAIL'} wall={wall:.1f}s units={u_ran}/{u_tot} "
                f"skip={carry_pct:.1f}% manifest={'yes' if touches_manifest else 'no'}",
                flush=True,
            )

        print(f"\n[shipbench] Wrote {out_path} ({len(payload['commits'])} commits).", flush=True)
        if args.limit == 0:
            print("Next steps:", flush=True)
            print(f"  python3 scripts/verify_submission.py {out_path}", flush=True)
            print("  python3 scripts/build_scorecard.py", flush=True)
        return 0
    finally:
        if created_temp and not args.keep_workdir and work_root.exists():
            shutil.rmtree(work_root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
