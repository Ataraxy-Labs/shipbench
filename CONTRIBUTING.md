# Contributing to ShipBench

ShipBench is an open, reproducible benchmark comparing CI providers, runner vendors, and build/test tools on **50 consecutive real merged commits** per public open-source repository.

We welcome submissions from every CI provider and build system: GitHub Actions, Blacksmith, Buildkite, Depot, Namespace, WarpBuild, CircleCI, Nx, Turborepo, Bazel, Buck2, and self-hosted setups.

## 5-Minute Quickstart (Turnkey Harness)

ShipBench ships a zero-dependency Python 3.10+ runner (`scripts/run_provider.py`) that clones the upstream repository, checks out the pinned `base_sha` and all 50 `commits[]` from `repos/<slug>/manifest.json`, detects manifest/lockfile changes, times every commit end-to-end, and writes a schema-valid submission JSON.

### 1. Run a benchmark (single repo example)

```bash
python3 scripts/run_provider.py \
  --repo express \
  --provider my-provider \
  --setup-cmd "npm ci" \
  --cmd "npm test" \
  --runner-spec "4 vCPU x86_64 Linux (Ubuntu 24.04)" \
  --methodology-note "Clean full-suite execution on every commit."
```

That writes `submissions/my-provider/express.json` and checkpoints after every commit (add `--resume` to continue an interrupted run, or `--limit 1` to smoke-test your command before running all 50 commits).

### 2. Optional: reporting test skipping / incremental caching

If your CI system or build tool skips unchanged tests (e.g., Nx affected, Turborepo, Bazel remote cache, or custom test impact analysis), print one marker line to stdout at the end of `--cmd`:

```text
SHIPBENCH_UNITS={"total": 88, "ran": 4, "carried": 84}
```

`run_provider.py` automatically parses `SHIPBENCH_UNITS=...` and records `units_total`, `units_ran`, `units_carried`, `carry_pct`, and `saved_s`. Without that marker, it defaults to `units_total=1, units_ran=1, units_carried=0` (full suite run).

### 3. Add your reproducible provider config

Place your workflow or runner config under `repos/<slug>/<provider>/` (for example `repos/express/my-provider/workflow.yml` or `run.sh`) so anyone can reproduce your exact run.

### 4. Validate and rebuild the scorecard

```bash
python3 scripts/verify_submission.py submissions/my-provider/
python3 scripts/build_scorecard.py
```

`verify_submission.py` checks commit SHA parity against `repos/<slug>/manifest.json`, unit-count invariants, schema compliance (`submissions/submission.schema.json`), and guards against accidental local path or secret leaks.

`build_scorecard.py` automatically aggregates **all providers** under `submissions/<provider>/*.json`, updates `submissions/summary.json`, `submissions/summary.csv`, and `README.md`.

### 5. Open a Pull Request

Include:
- `submissions/<provider>/<slug>.json`
- `repos/<slug>/<provider>/...` (reproducible config)
- Updated `submissions/summary.json`, `submissions/summary.csv`, and `README.md`

GitHub Actions (`.github/workflows/verify.yml`) automatically runs `verify_submission.py` and `build_scorecard.py --check` on every PR.

## Rules for Fair Comparison

1. **Exact pinned history.** Run `base_sha` followed by all 50 commits in `repos/<slug>/manifest.json` in chronological order. Partial runs (`--limit`) are for local testing only and will fail `verify_submission.py`.
2. **Same test scope.** Execute the repository's real test suite (matching `scope_note` in `manifest.json`). Do not delete tests or ignore failures.
3. **Honest wall-clock time.** Measure full end-to-end wall time per commit including setup/install/build when triggered.
4. **Honest cost & pass reporting.** Report every commit (`ok: true` and `ok: false`); failing commits are counted in total cost and pass rates.
5. **No private data or credentials.** Never include local filesystem paths (`/Users/...`, `/home/...`), API tokens, or private repository references.
