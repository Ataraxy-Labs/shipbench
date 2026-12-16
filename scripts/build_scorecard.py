#!/usr/bin/env python3
"""Build ShipBench summary.json, summary.csv, and update README.md tables from submissions/ and data/upstream_ci.json.

Supports multi-provider aggregation across all subdirectories under submissions/<provider>/*.json,
charges compute cost honestly across ALL 50 commits (including failures), and supports `--check`
for CI drift verification.
"""
from __future__ import annotations

import csv
import html
import io
import json
import math
import re
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBS_DIR = ROOT / "submissions"
UPSTREAM_PATH = ROOT / "data" / "upstream_ci.json"
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"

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


def fmt_wall_axis(v: float) -> str:
    if v >= 60:
        m = v / 60.0
        return f"{int(m)}m" if abs(m - round(m)) < 0.05 else f"{m:.1f}m"
    return f"{int(v)}s"


def fmt_wall_short(v: float) -> str:
    if v >= 120:
        return f"{v / 60.0:.1f}m"
    return f"{v:.1f}s"


def pareto_step_points(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Return non-dominated (cost, wall) points sorted from lowest cost to highest cost."""
    ordered = sorted(pts, key=lambda p: (p[0], p[1]))
    front: list[tuple[float, float]] = []
    best_w = float("inf")
    for c, w in ordered:
        if w < best_w:
            front.append((c, w))
            best_w = w
    return front


def render_pareto_svg(rows: list[dict], totals: dict, theme: str) -> str:
    """Render a deterministic light or dark Pareto frontier SVG (Speed vs. 50-PR Cost)."""
    repos = [
        r for r in rows
        if (r.get("med_wall_s") or 0) > 0
        and (r.get("upstream_med_wall_s") or 0) > 0
        and (r.get("land_cost_50_usd") or 0) > 0
        and (r.get("upstream_cost_50_usd") or 0) > 0
    ]
    dark = theme == "dark"

    bg = "#0d1117" if dark else "#ffffff"
    panel = "#161b22" if dark else "#f8fafc"
    border = "#30363d" if dark else "#e2e8f0"
    grid = "#21262d" if dark else "#e2e8f0"
    axis_line = "#30363d" if dark else "#cbd5e1"
    fg = "#f0f6fc" if dark else "#0f172a"
    muted = "#8b949e" if dark else "#475569"
    subtle = "#6e7681" if dark else "#64748b"
    dot_stroke = "#0d1117" if dark else "#ffffff"
    zone_fill = "rgba(63,185,80,0.08)" if dark else "rgba(22,163,74,0.06)"
    land_col = "#3fb950" if dark else "#16a34a"
    land_soft = "rgba(63,185,80,0.28)" if dark else "rgba(22,163,74,0.22)"
    up_frontier_col = "#58a6ff" if dark else "#2563eb"
    badge_bg = "#122117" if dark else "#f0fdf4"
    badge_border = "#238636" if dark else "#86efac"
    label_halo = "#0d1117" if dark else "#ffffff"

    prov_color = {
        "Land": land_col,
        "Blacksmith": "#f0883e" if dark else "#ea580c",
        "Namespace": "#bc8cff" if dark else "#7c3aed",
        "WarpBuild": "#d29922" if dark else "#ca8a04",
        "GitHub 32-core": "#f85149" if dark else "#dc2626",
        "GitHub Actions": "#58a6ff" if dark else "#2563eb",
    }
    prov_short = {
        "GitHub Actions": "GHA",
        "GitHub 32-core": "GH 32c",
        "Blacksmith": "Blacksmith",
        "Namespace": "Namespace",
        "WarpBuild": "WarpBuild",
    }

    W, H = 1160, 560
    pad_l, pad_r, pad_t, pad_b = 76, 36, 94, 88
    pw = W - pad_l - pad_r
    ph = H - pad_t - pad_b

    # Log-log bounds covering every single point cleanly with breathing room.
    min_c, max_c = 0.0065, 320.0
    min_w, max_w = 1.9, 3400.0

    def x_of(cost: float) -> float:
        c = max(min_c, min(max_c, cost))
        t = (math.log10(max_c) - math.log10(c)) / (math.log10(max_c) - math.log10(min_c))
        return pad_l + t * pw

    def y_of(wall: float) -> float:
        w = max(min_w, min(max_w, wall))
        t = (math.log10(w) - math.log10(min_w)) / (math.log10(max_w) - math.log10(min_w))
        return pad_t + t * ph

    up_med_c = statistics.median(r["upstream_cost_50_usd"] for r in repos)
    up_med_w = statistics.median(r["upstream_med_wall_s"] for r in repos)
    land_med_c = statistics.median(r["land_cost_50_usd"] for r in repos)
    land_med_w = statistics.median(r["med_wall_s"] for r in repos)
    med_faster = up_med_w / land_med_w
    med_cheaper = up_med_c / land_med_c

    x_ticks = [200.0, 50.0, 10.0, 2.0, 0.5, 0.1, 0.02, 0.01]
    y_ticks = [3.0, 10.0, 30.0, 60.0, 180.0, 600.0, 1800.0]

    font_sans = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    font_mono = "ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, monospace"

    out: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="ShipBench Pareto Frontier: Speed vs. 50-PR Cost">',
        "<defs>",
        f'  <marker id="arr-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{subtle}" fill-opacity="0.45"/></marker>',
        f'  <marker id="arr-hero" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
        f'<path d="M 1 1.2 L 9 5 L 1 8.8 z" fill="{land_col}"/></marker>',
        f'  <marker id="arr-median" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
        f'<path d="M 0.8 1 L 9.2 5 L 0.8 9 z" fill="{land_col}"/></marker>',
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{bg}" stroke="{border}"/>',
        # Header
        f'<text x="{pad_l}" y="34" fill="{fg}" font-family="{font_sans}" font-size="18" font-weight="700" letter-spacing="-0.01em">'
        f'ShipBench Pareto Frontier — Speed vs. 50-PR Compute Cost</text>',
        f'<text x="{pad_l}" y="54" fill="{muted}" font-family="{font_sans}" font-size="12.5">'
        f'{len(repos)} repos × 50 consecutive real merged PRs ({totals["prs"]:,} PRs). Arrows: real production CI → Land.</text>',
        # Median shift summary pill (top right)
        f'<rect x="{W - pad_r - 404}" y="18" width="404" height="44" rx="8" fill="{badge_bg}" stroke="{badge_border}"/>',
        f'<text x="{W - pad_r - 390}" y="36" fill="{land_col}" font-family="{font_mono}" font-size="11" font-weight="700">'
        f'50-REPO MEDIAN SHIFT: {med_faster:.1f}x FASTER · {med_cheaper:.0f}x CHEAPER</text>',
        f'<text x="{W - pad_r - 390}" y="52" fill="{fg}" font-family="{font_mono}" font-size="11">'
        f'Upstream {fmt_wall_short(up_med_w)} · ${up_med_c:.2f}  →  Land {fmt_wall_short(land_med_w)} · ${land_med_c:.2f} / 50 PRs</text>',
        # Plot background
        f'<rect x="{pad_l}" y="{pad_t}" width="{pw}" height="{ph}" rx="6" fill="{panel}" stroke="{border}"/>',
    ]

    # Optimal top-right shaded quadrant relative to Upstream Pareto frontier
    up_front = pareto_step_points([(r["upstream_cost_50_usd"], r["upstream_med_wall_s"]) for r in repos])
    land_front = pareto_step_points([(r["land_cost_50_usd"], r["med_wall_s"]) for r in repos])

    # Shade the "Faster & Cheaper than all 50 repos' upstream CI" zone
    if up_front:
        fx = x_of(up_front[0][0])  # cheapest upstream
        fy = y_of(up_front[-1][1])  # fastest upstream
        out.append(
            f'<rect x="{fx:.1f}" y="{pad_t}" width="{(pad_l + pw) - fx:.1f}" height="{fy - pad_t:.1f}" fill="{zone_fill}" />'
        )
        out.append(
            f'<text x="{pad_l + pw - 12}" y="{pad_t + 20}" text-anchor="end" fill="{land_col}" '
            f'font-family="{font_mono}" font-size="11" font-weight="700">FASTER &amp; CHEAPER ↗</text>'
        )

    # Grid lines + ticks
    for c in x_ticks:
        x = x_of(c)
        out.append(f'<line x1="{x:.1f}" y1="{pad_t}" x2="{x:.1f}" y2="{pad_t + ph}" stroke="{grid}" stroke-dasharray="3,3"/>')
        lbl = f"${int(c)}" if c >= 1 else f"${c:.2f}"
        out.append(
            f'<text x="{x:.1f}" y="{pad_t + ph + 18}" text-anchor="middle" fill="{muted}" '
            f'font-family="{font_mono}" font-size="11">{lbl}</text>'
        )
    for w in y_ticks:
        y = y_of(w)
        out.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{pad_l + pw}" y2="{y:.1f}" stroke="{grid}" stroke-dasharray="3,3"/>')
        out.append(
            f'<text x="{pad_l - 10}" y="{y + 4:.1f}" text-anchor="end" fill="{muted}" '
            f'font-family="{font_mono}" font-size="11">{fmt_wall_axis(w)}</text>'
        )

    # Axis titles
    out.append(
        f'<text x="{pad_l + pw / 2:.1f}" y="{pad_t + ph + 39}" text-anchor="middle" fill="{muted}" '
        f'font-family="{font_sans}" font-size="12" font-weight="600">50-PR Compute Cost (USD, log scale — cheaper →)</text>'
    )
    out.append(
        f'<text x="22" y="{pad_t + ph / 2:.1f}" text-anchor="middle" fill="{muted}" '
        f'font-family="{font_sans}" font-size="12" font-weight="600" transform="rotate(-90 22 {pad_t + ph / 2:.1f})">'
        f'Median Wall Time per PR (log scale — faster ↑)</text>'
    )

    # Draw Upstream CI Pareto Frontier step-curve (best cost/speed envelope across all 50 repos' upstream CI)
    if up_front:
        # Build step polyline from bottom-right (cheapest upstream) up-left to fastest upstream, then left edge
        pts: list[tuple[float, float]] = [(x_of(up_front[0][0]), pad_t + ph)]
        for idx, (c, w) in enumerate(up_front):
            x, y = x_of(c), y_of(w)
            if idx > 0:
                pts.append((x_of(up_front[idx - 1][0]), y))
            pts.append((x, y))
        pts.append((pad_l, y_of(up_front[-1][1])))
        d_attr = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (px, py) in enumerate(pts))
        out.append(
            f'<path d="{d_attr}" fill="none" stroke="{up_frontier_col}" stroke-width="1.6" '
            f'stroke-dasharray="6,4" stroke-opacity="0.7"/>'
        )
        out.append(
            f'<text x="{pad_l + 8}" y="{y_of(up_front[-1][1]) - 6:.1f}" fill="{up_frontier_col}" '
            f'font-family="{font_mono}" font-size="10.5" font-weight="600">Traditional CI Pareto frontier (best of 50 repos)</text>'
        )

    # Draw Land Pareto Frontier step-curve
    if land_front:
        pts_l: list[tuple[float, float]] = [(x_of(land_front[0][0]), pad_t + ph)]
        for idx, (c, w) in enumerate(land_front):
            x, y = x_of(c), y_of(w)
            if idx > 0:
                pts_l.append((x_of(land_front[idx - 1][0]), y))
            pts_l.append((x, y))
        pts_l.append((pad_l, y_of(land_front[-1][1])))
        d_l = " ".join(f"{'M' if i == 0 else 'L'} {px:.1f} {py:.1f}" for i, (px, py) in enumerate(pts_l))
        out.append(
            f'<path d="{d_l}" fill="none" stroke="{land_col}" stroke-width="1.8" '
            f'stroke-dasharray="6,4" stroke-opacity="0.85"/>'
        )
        out.append(
            f'<text x="{pad_l + 8}" y="{y_of(land_front[-1][1]) - 6:.1f}" fill="{land_col}" '
            f'font-family="{font_mono}" font-size="10.5" font-weight="700">Land Pareto frontier (3.8s · $0.01/50 PRs)</text>'
        )

    # Highlighted hero repos (the 5 fast-runner wins + standout GHA repos)
    hero_slugs = {"tldraw", "oxc", "dioxus", "opencode", "t3code", "date-fns", "ratatui", "ariakit"}

    # Subtle displacement arrows for non-hero repos first
    for r in repos:
        if r["slug"] in hero_slugs:
            continue
        x1, y1 = x_of(r["upstream_cost_50_usd"]), y_of(r["upstream_med_wall_s"])
        x2, y2 = x_of(r["land_cost_50_usd"]), y_of(r["med_wall_s"])
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        if dist < 10:
            continue
        sx, sy = x1 + dx * 5.0 / dist, y1 + dy * 5.0 / dist
        ex, ey = x2 - dx * 7.0 / dist, y2 - dy * 7.0 / dist
        out.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{subtle}" stroke-opacity="0.16" stroke-width="1"/>'
        )

    # Crisp highlight arrows for hero repos
    for r in repos:
        if r["slug"] not in hero_slugs:
            continue
        x1, y1 = x_of(r["upstream_cost_50_usd"]), y_of(r["upstream_med_wall_s"])
        x2, y2 = x_of(r["land_cost_50_usd"]), y_of(r["med_wall_s"])
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        if dist < 12:
            continue
        sx, sy = x1 + dx * 6.5 / dist, y1 + dy * 6.5 / dist
        ex, ey = x2 - dx * 9.0 / dist, y2 - dy * 9.0 / dist
        col = prov_color.get(r["upstream_provider"], up_frontier_col)
        out.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{col}" stroke-opacity="0.52" stroke-width="1.6" marker-end="url(#arr-hero)"/>'
        )

    # Bold median-to-median arrow
    mx1, my1 = x_of(up_med_c), y_of(up_med_w)
    mx2, my2 = x_of(land_med_c), y_of(land_med_w)
    mdx, mdy = mx2 - mx1, my2 - my1
    mdist = math.hypot(mdx, mdy)
    if mdist > 20:
        out.append(
            f'<line x1="{mx1 + mdx * 9 / mdist:.1f}" y1="{my1 + mdy * 9 / mdist:.1f}" '
            f'x2="{mx2 - mdx * 12 / mdist:.1f}" y2="{my2 - mdy * 12 / mdist:.1f}" '
            f'stroke="{land_col}" stroke-width="2.6" stroke-dasharray="1,0" marker-end="url(#arr-median)"/>'
        )

    # Upstream CI dots
    for r in repos:
        x, y = x_of(r["upstream_cost_50_usd"]), y_of(r["upstream_med_wall_s"])
        col = prov_color.get(r["upstream_provider"], up_frontier_col)
        rad = 6.0 if r["slug"] in hero_slugs else 4.4
        op = "0.95" if r["slug"] in hero_slugs else "0.72"
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{col}" fill-opacity="{op}" '
            f'stroke="{dot_stroke}" stroke-width="1.3"/>'
        )

    # Land dots
    for r in repos:
        x, y = x_of(r["land_cost_50_usd"]), y_of(r["med_wall_s"])
        rad = 6.0 if r["slug"] in hero_slugs else 4.6
        op = "1.0" if r["slug"] in hero_slugs else "0.86"
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{land_col}" fill-opacity="{op}" '
            f'stroke="{dot_stroke}" stroke-width="1.3"/>'
        )

    # Median diamond markers (Upstream median vs Land median)
    out.append(
        f'<polygon points="{mx1:.1f},{my1 - 8:.1f} {mx1 + 8:.1f},{my1:.1f} {mx1:.1f},{my1 + 8:.1f} {mx1 - 8:.1f},{my1:.1f}" '
        f'fill="{up_frontier_col}" stroke="{dot_stroke}" stroke-width="2"/>'
    )
    out.append(
        f'<polygon points="{mx2:.1f},{my2 - 8.5:.1f} {mx2 + 8.5:.1f},{my2:.1f} {mx2:.1f},{my2 + 8.5:.1f} {mx2 - 8.5:.1f},{my2:.1f}" '
        f'fill="{land_col}" stroke="{dot_stroke}" stroke-width="2"/>'
    )

    # Non-overlapping labels for hero repos + medians
    placed: list[tuple[float, float, float, float]] = [
        # Reserve top-right corner label + frontier labels
        (pad_l + pw - 165, pad_t + 4, pad_l + pw - 4, pad_t + 28),
        (pad_l + 4, y_of(up_front[-1][1]) - 20, pad_l + 320, y_of(up_front[-1][1]) + 2),
        (pad_l + 4, y_of(land_front[-1][1]) - 20, pad_l + 290, y_of(land_front[-1][1]) + 2),
    ]

    def place_label(
        cx: float, cy: float, text: str, color: str, weight: str = "600",
        prefs: list[tuple[float, float, str]] | None = None,
    ) -> None:
        tw = len(text) * 6.4 + 6
        th = 14.0
        candidates = prefs or [
            (9, 4, "start"),
            (-9, 4, "end"),
            (0, -11, "middle"),
            (0, 17, "middle"),
            (9, -9, "start"),
            (-9, -9, "end"),
            (9, 15, "start"),
            (-9, 15, "end"),
        ]
        for dx, dy, anchor in candidates:
            tx, ty = cx + dx, cy + dy
            if anchor == "start":
                x0, x1 = tx, tx + tw
            elif anchor == "end":
                x0, x1 = tx - tw, tx
            else:
                x0, x1 = tx - tw / 2, tx + tw / 2
            y0, y1 = ty - th + 3, ty + 3
            if x0 < pad_l + 4 or x1 > pad_l + pw - 4 or y0 < pad_t + 4 or y1 > pad_t + ph - 4:
                continue
            if any(not (x1 + 3 < bx0 or x0 - 3 > bx1 or y1 + 2 < by0 or y0 - 2 > by1) for bx0, by0, bx1, by1 in placed):
                continue
            placed.append((x0, y0, x1, y1))
            esc = html.escape(text)
            out.append(
                f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" fill="{color}" '
                f'font-family="{font_mono}" font-size="10.5" font-weight="{weight}" '
                f'paint-order="stroke" stroke="{label_halo}" stroke-width="3.5" stroke-linejoin="round">{esc}</text>'
            )
            return

    # Label the two medians first so they always win prime space
    place_label(mx1, my1, f"Upstream median ({fmt_wall_short(up_med_w)}, ${up_med_c:.2f})", up_frontier_col, "700",
                prefs=[(0, 21, "middle"), (12, 18, "start"), (-12, 18, "end")])
    place_label(mx2, my2, f"Land median ({fmt_wall_short(land_med_w)}, ${land_med_c:.2f})", land_col, "700",
                prefs=[(0, -13, "middle"), (12, -10, "start"), (-12, -10, "end")])

    by_slug = {r["slug"]: r for r in repos}
    # Priority-ordered upstream labels (fast runners first, then standout GHA)
    for slug in ["tldraw", "oxc", "dioxus", "opencode", "t3code", "date-fns", "ariakit", "ratatui"]:
        r = by_slug.get(slug)
        if not r:
            continue
        x, y = x_of(r["upstream_cost_50_usd"]), y_of(r["upstream_med_wall_s"])
        col = prov_color.get(r["upstream_provider"], up_frontier_col)
        p_lbl = prov_short.get(r["upstream_provider"], r["upstream_provider"])
        place_label(x, y, f"{slug} ({p_lbl})", col, "600")

    # Priority-ordered Land destination labels
    for slug in ["tldraw", "oxc", "opencode", "date-fns", "ratatui", "express"]:
        r = by_slug.get(slug)
        if not r:
            continue
        x, y = x_of(r["land_cost_50_usd"]), y_of(r["med_wall_s"])
        place_label(x, y, slug, land_col, "600")

    # Legend bar along bottom
    ly = H - 22
    legend_items = [
        ("Land (eBPF + coverage)", land_col),
        ("GitHub Actions", prov_color["GitHub Actions"]),
        ("Blacksmith", prov_color["Blacksmith"]),
        ("Namespace", prov_color["Namespace"]),
        ("WarpBuild", prov_color["WarpBuild"]),
        ("GitHub 32-core", prov_color["GitHub 32-core"]),
    ]
    lx = pad_l
    for label, col in legend_items:
        out.append(f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.8" fill="{col}"/>')
        out.append(
            f'<text x="{lx + 15}" y="{ly}" fill="{muted}" font-family="{font_sans}" font-size="11.5">{html.escape(label)}</text>'
        )
        lx += 28 + len(label) * 6.8
    # Diamond legend entry
    out.append(
        f'<polygon points="{lx + 5},{ly - 9} {lx + 10},{ly - 4} {lx + 5},{ly + 1} {lx},{ly - 4}" fill="{land_col}"/>'
    )
    out.append(
        f'<text x="{lx + 16}" y="{ly}" fill="{muted}" font-family="{font_sans}" font-size="11.5">50-repo median</text>'
    )

    out.append("</svg>\n")
    return "\n".join(out)


def replace_block(text: str, marker: str, body: str) -> str:
    pat = re.compile(
        rf"(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)",
        re.DOTALL,
    )
    return pat.sub(rf"\1\n{body}\n\2", text)


def build_artifacts() -> tuple[dict, str, str, str, str]:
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

    pareto_light = render_pareto_svg(rows, totals_out, "light")
    pareto_dark = render_pareto_svg(rows, totals_out, "dark")

    return summary, csv_text, readme_text, pareto_light, pareto_dark


def strip_generated_at(d: dict) -> dict:
    return {k: v for k, v in d.items() if k != "generated_at"}


def main(argv: list[str]) -> int:
    check_mode = "--check" in argv
    summary, csv_text, readme_text, pareto_light, pareto_dark = build_artifacts()
    pareto_light_path = ASSETS_DIR / "pareto-light.svg"
    pareto_dark_path = ASSETS_DIR / "pareto-dark.svg"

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

        if not pareto_light_path.exists() or pareto_light_path.read_text(encoding="utf-8") != pareto_light:
            stale.append("assets/pareto-light.svg")

        if not pareto_dark_path.exists() or pareto_dark_path.read_text(encoding="utf-8") != pareto_dark:
            stale.append("assets/pareto-dark.svg")

        if stale:
            print(
                "ERROR: scorecard artifacts are out of date: "
                + ", ".join(stale)
                + ". Run `python3 scripts/build_scorecard.py`.",
                file=sys.stderr,
            )
            return 1
        print("OK: README.md, assets/pareto-{light,dark}.svg, submissions/summary.json, and submissions/summary.csv are up to date.")
        return 0

    (SUBS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (SUBS_DIR / "summary.csv").write_text(csv_text, encoding="utf-8")
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    pareto_light_path.write_text(pareto_light, encoding="utf-8")
    pareto_dark_path.write_text(pareto_dark, encoding="utf-8")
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
