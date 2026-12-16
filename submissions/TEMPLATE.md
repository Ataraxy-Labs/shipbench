# Submitting a CI Provider Run to ShipBench

ShipBench measures how fast a CI system verifies **50 consecutive real merged commits** on real open-source repositories, starting from each repository's pinned `base_sha` in `repos/<slug>/manifest.json`.

Any CI provider, runner vendor, or build/test tool (GitHub Actions, Blacksmith, Buildkite, Depot, Namespace, WarpBuild, Nx, Turborepo, Bazel, Buck2, or a self-hosted setup) can submit results against the exact same commit sequences.

> **Fastest path:** Use the zero-dependency runner harness `scripts/run_provider.py` (see [`CONTRIBUTING.md`](../CONTRIBUTING.md)) to execute all 50 commits and generate a schema-valid submission JSON automatically.

## Rules

1. **Same commits, same order.** Start from `base_sha` in `repos/<slug>/manifest.json` and run all 50 commits in `commits[]` sequentially, advancing the base branch after each passing commit.
2. **Real test execution, no test deletion.** Run the test suite defined for the repository (matching `scope_note` in `manifest.json`). Do not skip failing tests or drop suites to inflate speed.
3. **Honest wall-clock time.** Measure end-to-end wall time per commit from submission (push / check start) to final verdict, including setup, dependency install, build, and test execution.
4. **Honest skipping.** If your system skips unchanged tests or caches task outputs, report `units_total`, `units_carried`, and `units_ran` per commit (`units_ran + units_carried == units_total`), plus how soundness is preserved in `methodology_note`.
5. **Reproducible config.** Include your provider config under `repos/<slug>/<provider>/` (for example `.github/workflows/` or runner script) so anyone can re-run the exact same benchmark.

## Quickstart via Harness

```bash
python3 scripts/run_provider.py \
  --repo express \
  --provider your-provider \
  --setup-cmd "npm ci" \
  --cmd "npm test" \
  --runner-spec "4 vCPU x86_64 Linux"
```

## Submission Format

Formal JSON Schema: [`submissions/submission.schema.json`](submission.schema.json).

Add one JSON file per repository at `submissions/<provider>/<slug>.json`:

```json
{
  "provider": "your-provider",
  "slug": "vercel-ai",
  "display_name": "vercel/ai",
  "upstream_url": "https://github.com/vercel/ai",
  "ecosystem": "TypeScript / Vitest pnpm monorepo (AI SDK core + ~85 provider/framework packages)",
  "base_sha": "16d3ef47",
  "runner_spec": "e.g. 4 vCPU x86_64 Linux",
  "methodology_note": "How tests are scheduled and cached.",
  "base": {
    "ok": true,
    "wall_s": 820.2,
    "units_total": 1657
  },
  "commits": [
    {
      "index": 1,
      "sha": "12345678",
      "full_sha": "1234567890abcdef1234567890abcdef12345678",
      "subject": "fix(openai): ...",
      "files_changed": 2,
      "touches_manifest": false,
      "ok": true,
      "wall_s": 14.2,
      "units_total": 1657,
      "units_ran": 2,
      "units_carried": 1655,
      "carry_pct": 99.88,
      "saved_s": 806.0
    }
  ]
}
```

## Validate and Open a PR

```bash
python3 scripts/verify_submission.py submissions/<provider>/
python3 scripts/build_scorecard.py
```

Open a pull request with your `submissions/<provider>/` JSON files, updated `README.md` / `submissions/summary.json` / `submissions/summary.csv`, and your provider config under `repos/<slug>/<provider>/`.
