#!/usr/bin/env python3
"""Build ShipBench summary.json, summary.csv, and update README.md tables from submissions/ and data/upstream_ci.json.

Supports multi-provider aggregation across all subdirectories under submissions/<provider>/*.json,
charges compute cost honestly across ALL 50 commits (including failures), and supports `--check`
for CI drift verification.
"""
from __future__ import annotations

import csv
import io
import json
import re
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBS_DIR = ROOT / "submissions"
UPSTREAM_PATH = ROOT / "data" / "upstream_ci.json"
README_PATH = ROOT / "README.md"

SKIP_FILENAMES = {"summary.json", "submission.schema.json"}

# Land Cloud published list rate: 750 2-vCPU-seconds per cent = $0.0008 / 2-vCPU-min = $0.0004 / 1-vCPU-min.
LAND_USD_PER_1VCPU_MIN = 0.0004


def short_stack(eco: str) -> str:
    # Strip parenthetical notes like "(+ Rust napi JSX compiler)" or "(JSDoc)" before matching primary stack.
    head = re.sub(r"\([^)]*\)", "", eco).strip()
    low = head.lower()
    lang = "TypeScript" if "typescript" in low else "JavaScript"
    if low.startswith("rust") or ("rust" in low and "cargo" in low):
        return "Rust / Cargo"
    if "python" in low or "pytest" in low:
        return "Python / pytest"
    if "vitest" in low and "bun" in low:
        return f"{lang} / Vitest + Bun"
    if "bun" in low:
        return f"{lang} / Bun"
    if "node:test" in low:
        return f"{lang} / node:test"
    if "mocha" in low:
        return f"{lang} / Mocha"
    if "jest" in low and "vitest" in low:
        return f"{lang} / Jest + Vitest"
    if "jest" in low:
        return f"{lang} / Jest"
    if "vitest" in low:
        return f"{lang} / Vitest"
    return head[:32] or "Mixed"


def pick_hero(commits: list[dict], base_wall: float | None) -> dict | None:
    cands = [
        c for c in commits
        if c.get("ok") and not c.get("touches_manifest")
        and (c.get("carry_pct") or 0.0) >= 85.0
        and (c.get("units_total") or 0) >= 20
        and (c.get("units_ran") or 0) >= 1
        and (c.get("wall_s") or 0.0) > 0
    ]
    if not cands:
        return None
    cands.sort(key=lambda c: (-(c.get("carry_pct") or 0.0), c.get("wall_s") or 9999.0))
    h = cands[0]
    sp = round(base_wall / h["wall_s"], 1) if (base_wall and h["wall_s"] > 0) else None
    return {
        "index": h["index"],
        "sha": h["sha"],
        "full_sha": h.get("full_sha") or h["sha"],
        "subject": h.get("subject") or "",
        "units_total": h["units_total"],
        "units_carried": h["units_carried"],
        "units_ran": h["units_ran"],
        "carry_pct": round(float(h["carry_pct"]), 1),
        "wall_s": round(float(h["wall_s"]), 1),
        "speedup": sp,
    }


def summarize_repo(data: dict, upstream: dict | None) -> dict:
    provider = data.get("provider") or "land"
    commits = data.get("commits") or []
    ok_c = [c for c in commits if c.get("ok")]
    nm_c = [c for c in ok_c if not c.get("touches_manifest")]

    all_car = [float(c["carry_pct"]) for c in ok_c if c.get("carry_pct") is not None]
    nm_car = [float(c["carry_pct"]) for c in nm_c if c.get("carry_pct") is not None]
    nm_walls = [float(c["wall_s"]) for c in nm_c if c.get("wall_s") is not None and float(c["wall_s"]) > 0]
    all_walls = [float(c["wall_s"]) for c in ok_c if c.get("wall_s") is not None and float(c["wall_s"]) > 0]

    base = data.get("base") or {}
    base_wall = float(base["wall_s"]) if base.get("wall_s") else None
    med_wall = statistics.median(nm_walls) if nm_walls else (statistics.median(all_walls) if all_walls else None)
    speedup = round(base_wall / med_wall, 1) if (base_wall and med_wall and med_wall > 0) else None

    saved_s = 0.0
    for c in ok_c:
        s = float(c.get("saved_s") or 0.0)
        if s > 0:
            saved_s += s
        elif base_wall and c.get("carry_pct") is not None:
            saved_s += base_wall * (float(c["carry_pct"]) / 100.0)

    # Conservative compute cost estimate across ALL commits (including failures):
    # - For Land: derive full-suite 1-vCPU-sec from recorded saved_s where carry_pct >= 50,
    #   subtract saved_s per commit, floor executed commits by wall_s * 2 vCPU, and bill
    #   pre-discovery failures (units_total == 0) at wall_s * 4 vCPU.
    # - For external providers: if pricing_usd_per_min is provided, bill sum(wall_s)/60 * rate.
    if provider == "land":
        full_ests = [
            float(c["saved_s"]) / (float(c["carry_pct"]) / 100.0)
            for c in ok_c
            if (c.get("saved_s") or 0) > 0 and (c.get("carry_pct") or 0) >= 50.0
        ]
        full_cpu_s = statistics.median(full_ests) if full_ests else (base_wall or 60.0) * 4.0
        warm_cpu_s = 0.0
        for c in commits:
            wall_s = float(c.get("wall_s") or 0.0)
            tot = int(c.get("units_total") or 0)
            if tot == 0:
                warm_cpu_s += wall_s * 4.0
                continue
            s = float(c.get("saved_s") or 0.0)
            carry = float(c.get("carry_pct") or 0.0)
            rem = max(0.0, full_cpu_s - s) if s > 0 else full_cpu_s * max(0.0, 1.0 - carry / 100.0)
            if (c.get("units_ran") or 0) > 0 or not c.get("ok"):
                rem = max(rem, wall_s * 2.0)
            warm_cpu_s += rem
        cost_50: float | None = max(round((warm_cpu_s / 60.0) * LAND_USD_PER_1VCPU_MIN, 2), 0.01)
    elif data.get("pricing_usd_per_min") is not None:
        tot_wall_s = sum(float(c.get("wall_s") or 0.0) for c in commits)
        cost_50 = round((tot_wall_s / 60.0) * float(data["pricing_usd_per_min"]), 2)
    else:
        cost_50 = None

    up_provider = upstream.get("provider") if upstream else None
    up_wall = upstream.get("median_wall_s") if upstream else None
    up_test_wall = upstream.get("median_test_wall_s") if upstream else None
    up_job_min = upstream.get("est_50pr_job_min") if upstream else None
    up_cost_50 = upstream.get("est_50pr_cost_usd") if upstream else None
    up_measured = upstream.get("commits_with_gha") if upstream else 0
    up_speedup = round(up_wall / med_wall, 1) if (up_wall and med_wall and med_wall > 0) else None
    up_cheaper = round(up_cost_50 / cost_50, 1) if (up_cost_50 and cost_50 and cost_50 > 0) else None

    return {
        "provider": provider,
        "slug": data["slug"],
        "display_name": data.get("display_name") or data["slug"],
        "upstream_url": data.get("upstream_url") or "",
        "ecosystem": data.get("ecosystem") or "",
        "stack": short_stack(data.get("ecosystem") or ""),
        "base_sha": data.get("base_sha") or "",
        "units_total": int(base.get("units_total") or (commits[0]["units_total"] if commits else 0)),
        "prs_total": len(commits),
        "prs_passed": len(ok_c),
        "nm_prs": len(nm_c),
        "nm_med_carry": round(statistics.median(nm_car), 1) if nm_car else (round(statistics.median(all_car), 1) if all_car else 0.0),
        "all_med_carry": round(statistics.median(all_car), 1) if all_car else 0.0,
        "mean_carry": round(statistics.mean(all_car), 1) if all_car else 0.0,
        "base_wall_s": round(base_wall, 1) if base_wall else None,
        "med_wall_s": round(med_wall, 1) if med_wall else None,
        "speedup": speedup,
        "saved_hours": round(saved_s / 3600.0, 2),
        "land_cost_50_usd": cost_50,
        "upstream_provider": up_provider,
        "upstream_med_wall_s": up_wall,
        "upstream_test_wall_s": up_test_wall,
        "upstream_50pr_min": up_job_min,
        "upstream_cost_50_usd": up_cost_50,
        "upstream_commits_measured": up_measured,
        "vs_upstream_speedup": up_speedup,
        "vs_upstream_cheaper": up_cheaper,
        "hero": pick_hero(commits, base_wall),
    }


def summarize_provider(provider: str, rows: list[dict]) -> dict:
    total_repos = len(rows)
    total_prs = sum(r["prs_total"] for r in rows)
    total_passed = sum(r["prs_passed"] for r in rows)
    total_units = sum(r["units_total"] for r in rows)
    total_saved_h = round(sum(r["saved_hours"] for r in rows), 1)
    med_of_meds = round(statistics.median(r["nm_med_carry"] for r in rows), 1) if rows else 0.0
    over_90 = sum(1 for r in rows if r["nm_med_carry"] >= 90.0)
    speedups = [r["speedup"] for r in rows if r["speedup"] is not None]
    med_speedup = round(statistics.median(speedups), 1) if speedups else 0.0
    walls = [r["med_wall_s"] for r in rows if r["med_wall_s"] is not None]
    med_wall = round(statistics.median(walls), 1) if walls else None

    up_rows = [r for r in rows if r.get("upstream_cost_50_usd") is not None]
    up_prs = sum(r["prs_total"] for r in up_rows)
    up_commits_measured = sum(r.get("upstream_commits_measured") or 0 for r in up_rows)
    total_up_cost = round(sum(r["upstream_cost_50_usd"] for r in up_rows), 2)
    cost_rows = [r for r in up_rows if r.get("land_cost_50_usd") is not None]
    total_prov_cost = round(sum(r["land_cost_50_usd"] for r in cost_rows), 2) if cost_rows else None
    total_up_min = round(sum(r["upstream_50pr_min"] or 0.0 for r in up_rows), 0)
    up_speedups = [r["vs_upstream_speedup"] for r in up_rows if r.get("vs_upstream_speedup")]
    med_up_speedup = round(statistics.median(up_speedups), 1) if up_speedups else 0.0
    overall_cheaper = (
        round(total_up_cost / total_prov_cost, 1)
        if (total_prov_cost is not None and total_prov_cost > 0)
        else None
    )

    return {
        "provider": provider,
        "repos": total_repos,
        "prs": total_prs,
        "prs_passed": total_passed,
        "units": total_units,
        "repos_over_90_pct": over_90,
        "median_skip_pct": med_of_meds,
        "median_wall_s": med_wall,
        "median_speedup": med_speedup,
        "compute_saved_hours": total_saved_h,
        "upstream_prs_compared": up_prs,
        "upstream_commits_measured": up_commits_measured,
        "upstream_runner_min": int(total_up_min),
        "upstream_total_cost_usd": total_up_cost,
        "land_total_cost_usd": total_prov_cost,
        "overall_cheaper_x": overall_cheaper,
        "median_vs_upstream_speedup": med_up_speedup,
    }


def fmt_s(v: float | None) -> str:
    return f"{v:.1f}s" if v is not None else "-"


def fmt_x(v: float | None) -> str:
    return f"{v:.1f}x" if v is not None else "-"


def fmt_usd(v: float | None) -> str:
    return f"${v:.2f}" if v is not None else "-"


def replace_block(text: str, marker: str, body: str) -> str:
    pat = re.compile(
        rf"(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)",
        re.DOTALL,
    )
    return pat.sub(rf"\1\n{body}\n\2", text)


def build_artifacts() -> tuple[dict, str, str]:
    upstream_all = {}
    if UPSTREAM_PATH.exists():
        upstream_all = json.loads(UPSTREAM_PATH.read_text(encoding="utf-8")).get("repos", {})

    provider_dirs = sorted(p for p in SUBS_DIR.iterdir() if p.is_dir())
    by_provider: dict[str, list[dict]] = {}
    for pdir in provider_dirs:
        prows = []
        for fp in sorted(pdir.glob("*.json")):
            if fp.name in SKIP_FILENAMES:
                continue
            d = json.loads(fp.read_text(encoding="utf-8"))
            d.setdefault("provider", pdir.name)
            prows.append(summarize_repo(d, upstream_all.get(d["slug"])))
        if prows:
            prows.sort(key=lambda r: (-r["nm_med_carry"], -(r["speedup"] or 0.0), r["slug"]))
            by_provider[pdir.name] = prows

    rows = by_provider.get("land") or next(iter(by_provider.values()), [])
    totals = summarize_provider("land", rows)
    totals_out = {k: v for k, v in totals.items() if k != "provider"}

    # Build multi-provider summaries and head-to-head repo comparisons.
    providers_summary: dict[str, dict] = {}
    by_slug: dict[str, list[dict]] = {}
    for pname, prows in sorted(by_provider.items()):
        pt = summarize_provider(pname, prows)
        providers_summary[pname] = {
            "totals": {k: v for k, v in pt.items() if k != "provider"},
            "repos": prows,
        }
        for r in prows:
            by_slug.setdefault(r["slug"], []).append(r)

    provider_comparisons = []
    for slug, entries in sorted(by_slug.items()):
        if len(entries) > 1:
            entries_sorted = sorted(entries, key=lambda e: (e["med_wall_s"] if e["med_wall_s"] is not None else 1e9))
            provider_comparisons.append({
                "slug": slug,
                "display_name": entries_sorted[0]["display_name"],
                "upstream_url": entries_sorted[0]["upstream_url"],
                "entries": [
                    {
                        "provider": e["provider"],
                        "prs_passed": e["prs_passed"],
                        "prs_total": e["prs_total"],
                        "nm_med_carry": e["nm_med_carry"],
                        "med_wall_s": e["med_wall_s"],
                        "base_wall_s": e["base_wall_s"],
                        "speedup": e["speedup"],
                    }
                    for e in entries_sorted
                ],
            })

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "totals": totals_out,
        "repos": rows,
        "providers": providers_summary,
        "provider_comparisons": provider_comparisons,
    }

    # Build CSV (all providers, Land first then alphabetical).
    csv_buf = io.StringIO()
    w = csv.writer(csv_buf, lineterminator="\n")
    w.writerow([
        "provider", "rank", "slug", "display_name", "ecosystem", "units_total", "prs_total", "prs_passed",
        "nm_med_carry_pct", "all_med_carry_pct", "mean_carry_pct",
        "base_wall_s", "med_wall_s", "speedup", "saved_hours", "land_cost_50_usd",
        "upstream_provider", "upstream_med_wall_s", "upstream_50pr_min", "upstream_cost_50_usd",
        "vs_upstream_speedup", "vs_upstream_cheaper", "upstream_url",
    ])
    ordered_providers = (["land"] if "land" in by_provider else []) + [
        p for p in sorted(by_provider) if p != "land"
    ]
    for pname in ordered_providers:
        for i, r in enumerate(by_provider[pname], 1):
            w.writerow([
                pname, i, r["slug"], r["display_name"], r["ecosystem"], r["units_total"], r["prs_total"],
                r["prs_passed"], r["nm_med_carry"], r["all_med_carry"], r["mean_carry"],
                r["base_wall_s"] if r["base_wall_s"] is not None else "",
                r["med_wall_s"] if r["med_wall_s"] is not None else "",
                r["speedup"] if r["speedup"] is not None else "",
                r["saved_hours"],
                r["land_cost_50_usd"] if r["land_cost_50_usd"] is not None else "",
                r["upstream_provider"] or "",
                r["upstream_med_wall_s"] if r["upstream_med_wall_s"] is not None else "",
                r["upstream_50pr_min"] if r["upstream_50pr_min"] is not None else "",
                r["upstream_cost_50_usd"] if r["upstream_cost_50_usd"] is not None else "",
                r["vs_upstream_speedup"] if r["vs_upstream_speedup"] is not None else "",
                r["vs_upstream_cheaper"] if r["vs_upstream_cheaper"] is not None else "",
                r["upstream_url"],
            ])
    csv_text = csv_buf.getvalue()

    # Build README blocks.
    t = totals_out
    stats_md = (
        f"| Repositories | Real Merged PRs | Median Tests Skipped | Repos at 90%+ Skip | Median Speedup (Same Suite) | Upstream CI vs. Land ({t['upstream_prs_compared']:,} PRs) |\n"
        f"|---:|---:|---:|---:|---:|---:|\n"
        f"| **{t['repos']}** | **{t['prs']:,}** | **{t['median_skip_pct']:.1f}%** | **{t['repos_over_90_pct']} / {t['repos']}** | **{t['median_speedup']:.1f}x** | **${t['upstream_total_cost_usd']:.2f} -> ${t['land_total_cost_usd']:.2f} ({t['overall_cheaper_x']:.0f}x cheaper)** |"
    )

    lb_lines = [
        "| # | Repository | Stack | Units | Pass | Skipped (Code PRs) | Land Median | Same-Suite Full | Upstream CI (Real) | Land $50 | Upstream $50 | Replay |",
        "|---:|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|",
    ]
    for i, r in enumerate(rows, 1):
        name = f"[{r['display_name']}]({r['upstream_url']})" if r["upstream_url"] else r["display_name"]
        replay = f"[transcript](replays/{r['slug']}.md)"
        up_cell = f"{r['upstream_provider']} ({fmt_s(r['upstream_med_wall_s'])})" if r.get("upstream_provider") else "-"
        pass_cell = f"{r['prs_passed']}/{r['prs_total']}"
        lb_lines.append(
            f"| {i} | **{name}** | {r['stack']} | {r['units_total']} | {pass_cell} | **{r['nm_med_carry']:.1f}%** | "
            f"**{fmt_s(r['med_wall_s'])}** | {fmt_s(r['base_wall_s'])} | {up_cell} | "
            f"**{fmt_usd(r['land_cost_50_usd'])}** | {fmt_usd(r['upstream_cost_50_usd'])} | {replay} |"
        )
    lb_md = "\n".join(lb_lines)

    fast_providers = [r for r in rows if r.get("upstream_provider") and r["upstream_provider"] != "GitHub Actions"]
    fast_providers.sort(key=lambda r: -(r.get("upstream_cost_50_usd") or 0.0))
    fp_lines = [
        "| Repository | Production Runner | Upstream Median Wall | Land Median Wall | Faster | Upstream $ (50 PRs) | Land $ (50 PRs) | Cheaper |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in fast_providers:
        name = f"[{r['display_name']}]({r['upstream_url']})"
        fp_lines.append(
            f"| **{name}** | **{r['upstream_provider']}** | {fmt_s(r['upstream_med_wall_s'])} | "
            f"**{fmt_s(r['med_wall_s'])}** | **{fmt_x(r['vs_upstream_speedup'])}** | "
            f"{fmt_usd(r['upstream_cost_50_usd'])} | **{fmt_usd(r['land_cost_50_usd'])}** | **{fmt_x(r['vs_upstream_cheaper'])}** |"
        )
    fp_md = "\n".join(fp_lines)

    heroes = [r for r in rows if r["hero"] and r["hero"]["speedup"] and r["hero"]["speedup"] >= 2.0]
    heroes.sort(key=lambda r: (-r["hero"]["carry_pct"], -(r["hero"]["speedup"] or 0.0)))
    hero_lines = [
        "| Repository | Real Commit | Carried / Total | Ran | Land Wall | Full Suite | Speedup |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in heroes[:12]:
        h = r["hero"]
        sha_link = f"[`{h['sha']}`]({r['upstream_url']}/commit/{h['full_sha']})" if r["upstream_url"] else f"`{h['sha']}`"
        subj = h["subject"].replace("|", "\\|")
        if len(subj) > 46:
            subj = subj[:43] + "..."
        hero_lines.append(
            f"| **{r['display_name']}** | {sha_link} {subj} | **{h['units_carried']}/{h['units_total']} ({h['carry_pct']:.1f}%)** | "
            f"{h['units_ran']} | **{fmt_s(h['wall_s'])}** | {fmt_s(r['base_wall_s'])} | **{fmt_x(h['speedup'])}** |"
        )
    hero_md = "\n".join(hero_lines)

    prov_lines = [
        "| Provider | Repos Submitted | Real PRs | Passed | Median Tests Skipped | Median Wall | Median Speedup |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for pname in ordered_providers:
        pt = providers_summary[pname]["totals"]
        prov_lines.append(
            f"| **{pname}** | {pt['repos']} / {t['repos']} | {pt['prs']:,} | {pt['prs_passed']:,}/{pt['prs']:,} | "
            f"**{pt['median_skip_pct']:.1f}%** | {fmt_s(pt['median_wall_s'])} | {fmt_x(pt['median_speedup'])} |"
        )
    if len(ordered_providers) == 1:
        prov_lines.append("| *Your CI provider* | *1–50* | *50–2,500* | *-* | *Submit via PR* | *-* | *-* |")
    if provider_comparisons:
        prov_lines.append("")
        prov_lines.append("### Head-to-Head Provider Comparisons")
        prov_lines.append("")
        prov_lines.append("| Repository | Provider | Pass | Skipped (Code PRs) | Median Wall | Same-Suite Full | Speedup |")
        prov_lines.append("|---|---|---:|---:|---:|---:|---:|")
        for comp in provider_comparisons:
            rname = f"[{comp['display_name']}]({comp['upstream_url']})" if comp["upstream_url"] else comp["display_name"]
            for e in comp["entries"]:
                prov_lines.append(
                    f"| **{rname}** | `{e['provider']}` | {e['prs_passed']}/{e['prs_total']} | "
                    f"**{e['nm_med_carry']:.1f}%** | **{fmt_s(e['med_wall_s'])}** | {fmt_s(e['base_wall_s'])} | {fmt_x(e['speedup'])} |"
                )
    prov_md = "\n".join(prov_lines)

    readme_text = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
    if readme_text:
        readme_text = replace_block(readme_text, "STATS", stats_md)
        readme_text = replace_block(readme_text, "FAST_RUNNERS", fp_md)
        readme_text = replace_block(readme_text, "LEADERBOARD", lb_md)
        readme_text = replace_block(readme_text, "HERO_PRS", hero_md)
        readme_text = replace_block(readme_text, "PROVIDERS", prov_md)

    return summary, csv_text, readme_text


def strip_generated_at(d: dict) -> dict:
    return {k: v for k, v in d.items() if k != "generated_at"}


def main(argv: list[str]) -> int:
    check_mode = "--check" in argv
    summary, csv_text, readme_text = build_artifacts()

    if check_mode:
        stale: list[str] = []
        sum_path = SUBS_DIR / "summary.json"
        csv_path = SUBS_DIR / "summary.csv"

        if not sum_path.exists():
            stale.append("submissions/summary.json (missing)")
        else:
            existing_sum = json.loads(sum_path.read_text(encoding="utf-8"))
            if strip_generated_at(existing_sum) != strip_generated_at(summary):
                stale.append("submissions/summary.json")

        if not csv_path.exists() or csv_path.read_text(encoding="utf-8") != csv_text:
            stale.append("submissions/summary.csv")

        if README_PATH.exists() and README_PATH.read_text(encoding="utf-8") != readme_text:
            stale.append("README.md")

        if stale:
            print(
                "ERROR: scorecard artifacts are out of date: "
                + ", ".join(stale)
                + ". Run `python3 scripts/build_scorecard.py`.",
                file=sys.stderr,
            )
            return 1
        print("OK: README.md, submissions/summary.json, and submissions/summary.csv are up to date.")
        return 0

    (SUBS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (SUBS_DIR / "summary.csv").write_text(csv_text, encoding="utf-8")
    if README_PATH.exists():
        README_PATH.write_text(readme_text, encoding="utf-8")

    t = summary["totals"]
    print(
        f"Built summary for {t['repos']} repos across {len(summary['providers'])} provider(s) "
        f"({t['prs']} PRs, {t['prs_passed']}/{t['prs']} passed, {t['median_skip_pct']:.1f}% median skip, "
        f"{t['repos_over_90_pct']}/{t['repos']} >=90%, {t['compute_saved_hours']:.1f} h saved, "
        f"upstream ${t['upstream_total_cost_usd']:.2f} vs Land ${t['land_total_cost_usd']:.2f} = "
        f"{t['overall_cheaper_x']:.0f}x cheaper)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
