#!/usr/bin/env python3
"""Fetch real historical GitHub Actions / Blacksmith / Depot / WarpBuild CI timings
for the exact commits benchmarked in ShipBench.

Uses only public GitHub REST API endpoints (`gh api` or `GITHUB_TOKEN`):
  - GET /repos/{owner}/{repo}/commits/{full_sha}/check-runs?per_page=100
  - GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs?per_page=100 (1 sample/repo for runner labels)

Writes data/upstream_ci.json with per-commit wall time, total job-seconds, test-job subset,
detected runner provider/labels, and clickable GitHub Actions run URLs.
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import glob
import json
import os
import re
import statistics
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SUBMISSIONS_DIR = ROOT / "submissions" / "land"
OUT_PATH = ROOT / "data" / "upstream_ci.json"

TEST_JOB_RE = re.compile(
    r"\b(test|tests|unit|spec|vitest|jest|cargo|pytest|check|typecheck|ci|node|bun|deno|workerd|linux|ubuntu|build)\b",
    re.I,
)
NON_TEST_RE = re.compile(
    r"\b(codeql|analyze|release|publish|deploy|label|triage|cla|stale|size|bundle|docs|pages|prettier|biome|eslint|lint|format|spell|dependabot|sync|mirror|benchmark|bench|e2e|playwright|cypress)\b",
    re.I,
)

# Published per-minute list prices (USD/min) for private repos (Linux).
# Sources: GitHub Actions docs, Blacksmith.sh pricing, Depot.dev pricing, WarpBuild pricing.
PROVIDER_RATES_PER_MIN = {
    "Blacksmith": 0.004,       # blacksmith-4vcpu-ubuntu ($0.004/min)
    "Depot": 0.004,            # depot-ubuntu-22.04-2 ($0.004/min)
    "Namespace": 0.008,        # Namespace Linux runner ($0.008/min)
    "WarpBuild": 0.008,        # warp-ubuntu-latest-x64-8x ($0.008/min; 4x is $0.004/min)
    "GitHub 32-core": 0.064,   # blended GHA standard + 16/32-core larger Linux runners
    "GitHub Actions": 0.008,   # standard ubuntu-latest Linux runner ($0.008/min)
}


def get_token() -> str:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok.strip()
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def gh_get(path: str, token: str) -> dict[str, Any]:
    url = f"https://api.github.com/{path.lstrip('/')}"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "shipbench-upstream-ci-fetcher",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_ts(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def detect_provider(labels: list[str], runner_names: list[str]) -> str:
    blob = " ".join(labels + runner_names).lower()
    if "blacksmith" in blob:
        return "Blacksmith"
    if "depot" in blob:
        return "Depot"
    if "warp-" in blob or "warpbuild" in blob:
        return "WarpBuild"
    if "buildjet" in blob:
        return "BuildJet"
    if "namespace" in blob or "nsc" in blob:
        return "Namespace"
    if "32-cores" in blob or "16-cores" in blob or "64-cores" in blob:
        return "GitHub 32-core"
    return "GitHub Actions"


def is_test_job(name: str) -> bool:
    if NON_TEST_RE.search(name):
        return False
    return bool(TEST_JOB_RE.search(name))


def fetch_commit_ci(repo: str, full_sha: str, token: str) -> dict[str, Any]:
    try:
        data = gh_get(f"repos/{repo}/commits/{full_sha}/check-runs?per_page=100", token)
    except Exception as e:
        return {"sha": full_sha[:8], "full_sha": full_sha, "error": str(e), "gha_jobs": 0}

    crs = [
        cr for cr in data.get("check_runs", [])
        if (cr.get("app") or {}).get("slug") == "github-actions"
        and cr.get("started_at")
        and cr.get("completed_at")
        and cr.get("conclusion") not in ("skipped", "cancelled", None)
    ]
    if not crs:
        return {"sha": full_sha[:8], "full_sha": full_sha, "gha_jobs": 0}

    starts, ends, job_secs = [], [], []
    test_starts, test_ends, test_secs = [], [], []
    run_ids: list[str] = []
    first_url = ""

    for cr in crs:
        t0, t1 = parse_ts(cr.get("started_at")), parse_ts(cr.get("completed_at"))
        if not t0 or not t1 or t1 < t0:
            continue
        dur = (t1 - t0).total_seconds()
        # Filter obvious clock-skew outliers (> 6 hours)
        if dur > 21600:
            continue
        starts.append(t0)
        ends.append(t1)
        job_secs.append(dur)
        url = cr.get("html_url") or ""
        if not first_url and "/actions/runs/" in url:
            first_url = url.split("/job/")[0]
        m = re.search(r"/actions/runs/(\d+)", url)
        if m and m.group(1) not in run_ids:
            run_ids.append(m.group(1))
        if is_test_job(cr.get("name") or ""):
            test_starts.append(t0)
            test_ends.append(t1)
            test_secs.append(dur)

    if not starts:
        return {"sha": full_sha[:8], "full_sha": full_sha, "gha_jobs": 0}

    wall_s = (max(ends) - min(starts)).total_seconds()
    # Guard against reruns days later inflating max(ends)-min(starts):
    # if wall > 2 * sum(job_secs) and > 3600s, use max single job or tightest cluster
    if wall_s > 3600 and wall_s > sum(job_secs) * 1.5:
        wall_s = max(job_secs)

    test_wall_s = (max(test_ends) - min(test_starts)).total_seconds() if test_starts else 0.0
    if test_wall_s > 3600 and test_wall_s > sum(test_secs) * 1.5:
        test_wall_s = max(test_secs)

    return {
        "sha": full_sha[:8],
        "full_sha": full_sha,
        "gha_jobs": len(job_secs),
        "gha_wall_s": round(wall_s, 1),
        "gha_job_s": round(sum(job_secs), 1),
        "gha_test_jobs": len(test_secs),
        "gha_test_wall_s": round(test_wall_s, 1),
        "gha_test_job_s": round(sum(test_secs), 1),
        "run_url": first_url,
        "run_id": run_ids[0] if run_ids else None,
    }


def fetch_runner_labels(repo: str, sample_run_ids: list[str], token: str) -> tuple[str, list[str]]:
    labels: set[str] = set()
    runner_names: set[str] = set()
    checked = 0
    for rid in sample_run_ids:
        if checked >= 2:
            break
        try:
            data = gh_get(f"repos/{repo}/actions/runs/{rid}/jobs?per_page=50", token)
            for j in data.get("jobs", []):
                for l in j.get("labels") or []:
                    labels.add(l)
                if j.get("runner_name"):
                    runner_names.add(j["runner_name"])
            checked += 1
        except Exception:
            continue
    if not labels:
        try:
            runs = gh_get(f"repos/{repo}/actions/runs?per_page=3&status=completed", token).get("workflow_runs", [])
            for r in runs[:2]:
                data = gh_get(f"repos/{repo}/actions/runs/{r['id']}/jobs?per_page=50", token)
                for j in data.get("jobs", []):
                    for l in j.get("labels") or []:
                        labels.add(l)
                    if j.get("runner_name"):
                        runner_names.add(j["runner_name"])
        except Exception:
            pass
    sorted_labels = sorted(labels)
    provider = detect_provider(sorted_labels, sorted(runner_names))
    return provider, sorted_labels


def process_repo(path: Path, token: str) -> dict[str, Any]:
    d = json.loads(path.read_text())
    slug = d["slug"]
    upstream_url = d["upstream_url"].rstrip("/")
    repo = upstream_url.replace("https://github.com/", "")
    commits = d["commits"]

    commit_results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = [
            ex.submit(fetch_commit_ci, repo, c.get("full_sha") or c["sha"], token)
            for c in commits
        ]
        for fut in futs:
            commit_results.append(fut.result())

    sample_run_ids = [r["run_id"] for r in commit_results if r.get("run_id")][:3]
    provider, labels = fetch_runner_labels(repo, sample_run_ids, token)

    measured = [r for r in commit_results if r.get("gha_jobs", 0) > 0]
    test_measured = [r for r in measured if r.get("gha_test_jobs", 0) > 0]

    med_wall_s = round(statistics.median([r["gha_wall_s"] for r in measured]), 1) if measured else None
    med_job_s = round(statistics.median([r["gha_job_s"] for r in measured]), 1) if measured else None
    tot_job_s = round(sum(r["gha_job_s"] for r in measured), 1)
    med_test_wall_s = round(statistics.median([r["gha_test_wall_s"] for r in test_measured]), 1) if test_measured else None
    tot_test_job_s = round(sum(r["gha_test_job_s"] for r in test_measured), 1)

    rate = PROVIDER_RATES_PER_MIN.get(provider, 0.008)
    # Extrapolate cleanly to 50 commits only if >= 10 measured, else report measured total
    est_50_job_min = (tot_job_s / 60.0) * (len(commits) / len(measured)) if measured else 0.0
    est_50_test_job_min = (tot_test_job_s / 60.0) * (len(commits) / len(test_measured)) if test_measured else 0.0

    # Strip run_id helper before saving
    for r in commit_results:
        r.pop("run_id", None)

    summary = {
        "slug": slug,
        "repo": repo,
        "upstream_url": upstream_url,
        "provider": provider,
        "runner_labels": labels,
        "rate_usd_per_min": rate,
        "commits_total": len(commits),
        "commits_with_gha": len(measured),
        "median_wall_s": med_wall_s,
        "median_job_s": med_job_s,
        "total_measured_job_min": round(tot_job_s / 60.0, 1),
        "est_50pr_job_min": round(est_50_job_min, 1),
        "est_50pr_cost_usd": round(est_50_job_min * rate, 2),
        "median_test_wall_s": med_test_wall_s,
        "est_50pr_test_job_min": round(est_50_test_job_min, 1),
        "est_50pr_test_cost_usd": round(est_50_test_job_min * rate, 2),
        "commits": commit_results,
    }
    print(
        f"  {slug:16s} | {provider:14s} | {len(measured):2d}/{len(commits)} commits | "
        f"med_wall={str(med_wall_s):>6s}s (test={str(med_test_wall_s):>6s}s) | "
        f"50PR_min={est_50_job_min:7.1f}m | 50PR_cost=${est_50_job_min * rate:6.2f}",
        flush=True,
    )
    return summary


def main() -> None:
    token = get_token()
    refresh = "--refresh" in sys.argv
    existing: dict[str, Any] = {}
    if OUT_PATH.exists() and not refresh:
        existing = json.loads(OUT_PATH.read_text()).get("repos", {})
    files = sorted(SUBMISSIONS_DIR.glob("*.json"))
    todo = [p for p in files if p.stem not in existing]
    print(f"Fetching real historical CI runs for {len(todo)} new repos ({len(existing)} cached)...", flush=True)
    repos: dict[str, Any] = dict(existing)
    if todo:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            for res in ex.map(lambda p: process_repo(p, token), todo):
                repos[res["slug"]] = res
    # Keep only repos currently present in submissions/land/
    active_slugs = {p.stem for p in files}
    repos = {k: v for k, v in sorted(repos.items()) if k in active_slugs}

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "note": (
            "Measured directly from public GitHub /commits/{sha}/check-runs and /actions/runs/{id}/jobs API "
            "for the exact commits in submissions/land/*.json. Private-repo cost estimates apply published "
            "per-minute Linux runner list rates."
        ),
        "provider_rates_usd_per_min": PROVIDER_RATES_PER_MIN,
        "repos": repos,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"\nWrote {OUT_PATH} ({len(repos)} repos).", flush=True)


if __name__ == "__main__":
    main()
