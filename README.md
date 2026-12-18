# ShipBench

**Benchmarking CI on what actually matters: how fast 50 consecutive real commits get verified to ship to `main`.**

Most CI benchmarks compare single-core CPU speed on a full suite run. That answers which vendor burns through 1,000 unrelated tests 40% faster. ShipBench measures the whole question: given 50 real, consecutive merged commits on real open-source repositories, how many tests actually needed to run, how long did each commit wait for a verdict, and how many compute hours were wasted re-running untouched code?

Every repository in this benchmark is public, every commit SHA links straight to upstream GitHub, and every provider (GitHub Actions, Blacksmith, Buildkite, Depot, Namespace, WarpBuild, Nx, Turborepo, Bazel, or self-hosted) can submit runs against the exact same commit sequences.

## Headline Numbers (Land)

<!-- STATS:START -->
| Repositories | Real Merged PRs | Median Tests Skipped | Repos at 90%+ Skip | Median Speedup (Same Suite) | Upstream CI vs. Land (2,500 PRs) |
|---:|---:|---:|---:|---:|---:|
| **50** | **2,500** | **93.1%** | **29 / 50** | **5.2x** | **$827.61 -> $9.61 (86x cheaper)** |
<!-- STATS:END -->

> Measured on [Land Cloud](https://useland.dev) across 50 consecutive real upstream commits per repository. Every run executes real unmodified test suites inside disposable Linux microVMs with kernel eBPF read tracing and native coverage witnesses (V8 / LCOV / LLVM). No synthetic test splitting, no manual dependency graphs, no skipped failures.

## Pareto Frontier — Speed vs. 50-PR Cost

<p align="center">
  <a href="https://ataraxy-labs.github.io/shipbench/web/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/pareto-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/pareto-light.svg" />
      <img alt="ShipBench Pareto Frontier: Speed vs. 50-PR Compute Cost across 50 repositories and 2,500 real PRs" src="assets/pareto-light.svg" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <em>Each arrow moves one repository from its real production CI (GitHub Actions, Blacksmith, Namespace, WarpBuild, or GitHub 32-core) to Land on the exact same 50 commits. Click the chart for the <a href="https://ataraxy-labs.github.io/shipbench/web/">interactive Pareto &amp; commit-by-commit explorer</a>.</em>
</p>

---

## Why Runner Microbenchmarks Measure the Wrong Thing

Suppose your repository has 710 test suites (like `tldraw`) or 1,657 test suites (like `vercel/ai`), and a developer changes one function in one package.

```text
Traditional CI / "faster runners" (GitHub Actions, Blacksmith, Depot, WarpBuild):
  push -> spin up runner -> run all 1,657 tests -> 13m 40s (or 7m on a 2x faster CPU)

Verification that knows what each test read (Land):
  push -> check kernel read-sets + coverage -> carry 1,650 passing tests -> run 7 -> 1m 48s
```

Faster CPUs top out around 1.5x to 2x because they still execute 100% of your suite on every push. Knowing which inputs each test actually observed lets you carry 95% to 99.9% of passing tests untouched and run only the affected ones, producing **4x to 20x wall-clock speedups** on real commits.

---

## Real Production CI ("Fast Runners") vs. Land

Several repositories in ShipBench already pay for dedicated high-speed CI runners in production (Blacksmith, Namespace, WarpBuild, and GitHub 32-core larger runners). Even on faster hardware, re-running the full suite on every push loses on both wall time and cost:

<!-- FAST_RUNNERS:START -->
| Repository | Production Runner | Upstream Median Wall | Land Median Wall | Faster | Upstream $ (50 PRs) | Land $ (50 PRs) | Cheaper |
|---|---|---:|---:|---:|---:|---:|---:|
| **[tldraw/tldraw](https://github.com/tldraw/tldraw)** | **GitHub 32-core** | 2319.5s | **47.8s** | **48.5x** | $192.62 | **$0.14** | **1375.9x** |
| **[oxc-project/oxc](https://github.com/oxc-project/oxc)** | **Namespace** | 965.5s | **121.4s** | **8.0x** | $55.67 | **$0.14** | **397.6x** |
| **[DioxusLabs/dioxus](https://github.com/DioxusLabs/dioxus)** | **WarpBuild** | 472.0s | **110.7s** | **4.3x** | $27.99 | **$0.57** | **49.1x** |
| **[anomalyco/opencode](https://github.com/anomalyco/opencode)** | **Blacksmith** | 449.0s | **94.4s** | **4.8x** | $8.28 | **$0.14** | **59.1x** |
| **[pingdotgg/t3code](https://github.com/pingdotgg/t3code)** | **Blacksmith** | 371.0s | **136.1s** | **2.7x** | $4.39 | **$0.58** | **7.6x** |
| **[axios/axios](https://github.com/axios/axios)** | **Namespace** | 56.0s | **74.9s** | **0.7x** | $1.04 | **$0.06** | **17.3x** |
<!-- FAST_RUNNERS:END -->

> Upstream wall times and runner-minutes are measured directly from public GitHub API check runs (`/commits/{sha}/check-runs` and `/actions/runs/{id}/jobs`) on the exact same 50 commits (`scripts/fetch_upstream_ci.py`). Private-repo cost estimates apply published per-minute Linux runner list rates (GitHub Actions `$0.008/min`, Blacksmith 4-vCPU `$0.004/min`, WarpBuild 8x `$0.008/min`, Namespace `$0.008/min`, GitHub 32-core `$0.064/min` blended) vs. Land Cloud (`$0.0008 / 2-vCPU-min`). Upstream workflows often include additional jobs (lint, typecheck, multi-OS matrix, or E2E) alongside unit tests, so the leaderboard below shows **both** same-suite full-baseline speedups and real upstream CI wall/cost figures side by side.

---

## Leaderboard (50 Real Consecutive PRs per Repo)

Ranked by median percentage of tests skipped on non-manifest code commits (`Skipped (Code PRs)`). `Pass` shows commits passing in isolated replay out of 50; `Same-Suite Full` is the wall-clock time to run the identical `.land/tests` suite from scratch; `Land Median` is the median end-to-end wall time per passing code commit (upload, lookup, execution, verdict); `Land $50` sums estimated Land compute across **all 50 commits** (including failures); `Upstream CI (Real)` is the median wall time observed on the repository's actual GitHub Actions workflow across those exact commits.

<!-- LEADERBOARD:START -->
| # | Repository | Stack | Units | Pass | Skipped (Code PRs) | Land Median | Same-Suite Full | Upstream CI (Real) | Land $50 | Upstream $50 | Replay |
|---:|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| 1 | **[pinojs/pino](https://github.com/pinojs/pino)** | JavaScript / node:test | 53 | 50/50 | **100.0%** | **4.8s** | 126.4s | GitHub Actions (131.0s) | **$0.02** | $6.22 | [transcript](replays/pino.md) |
| 2 | **[pmndrs/jotai](https://github.com/pmndrs/jotai)** | TypeScript / Vitest | 49 | 50/50 | **100.0%** | **12.1s** | 249.4s | GitHub Actions (145.0s) | **$0.17** | $15.21 | [transcript](replays/jotai.md) |
| 3 | **[fastify/fastify](https://github.com/fastify/fastify)** | JavaScript / node:test | 198 | 50/50 | **100.0%** | **5.5s** | 75.2s | GitHub Actions (97.5s) | **$0.04** | $8.36 | [transcript](replays/fastify.md) |
| 4 | **[pinojs/pino-pretty](https://github.com/pinojs/pino-pretty)** | JavaScript / node:test | 28 | 50/50 | **100.0%** | **4.0s** | 48.5s | GitHub Actions (49.0s) | **$0.01** | $0.88 | [transcript](replays/pino-pretty.md) |
| 5 | **[date-fns/date-fns](https://github.com/date-fns/date-fns)** | TypeScript / Vitest | 265 | 50/50 | **100.0%** | **8.5s** | 75.1s | GitHub Actions (836.5s) | **$0.10** | $9.14 | [transcript](replays/date-fns.md) |
| 6 | **[expressjs/express](https://github.com/expressjs/express)** | JavaScript / Mocha | 88 | 49/50 | **100.0%** | **3.8s** | 33.3s | GitHub Actions (91.0s) | **$0.01** | $7.14 | [transcript](replays/express.md) |
| 7 | **[pmndrs/zustand](https://github.com/pmndrs/zustand)** | TypeScript / Vitest | 13 | 50/50 | **100.0%** | **3.9s** | 34.0s | GitHub Actions (176.0s) | **$0.01** | $12.23 | [transcript](replays/zustand.md) |
| 8 | **[pmndrs/valtio](https://github.com/pmndrs/valtio)** | TypeScript / Vitest | 16 | 50/50 | **100.0%** | **7.5s** | 43.7s | GitHub Actions (99.0s) | **$0.02** | $8.11 | [transcript](replays/valtio.md) |
| 9 | **[tj/commander.js](https://github.com/tj/commander.js)** | JavaScript / node:test | 104 | 50/50 | **100.0%** | **4.0s** | 22.3s | GitHub Actions (84.0s) | **$0.01** | $4.54 | [transcript](replays/commander.md) |
| 10 | **[ratatui/ratatui](https://github.com/ratatui/ratatui)** | Rust / Cargo | 45 | 50/50 | **100.0%** | **19.2s** | 89.9s | GitHub Actions (774.0s) | **$0.04** | $24.22 | [transcript](replays/ratatui.md) |
| 11 | **[TanStack/router](https://github.com/TanStack/router)** | TypeScript / Vitest | 468 | 48/50 | **99.9%** | **57.8s** | 436.5s | GitHub Actions (997.0s) | **$0.49** | $38.25 | [transcript](replays/tanstack-router.md) |
| 12 | **[vercel/ai](https://github.com/vercel/ai)** | TypeScript / Vitest | 1657 | 44/50 | **99.6%** | **107.8s** | 820.2s | GitHub Actions (257.0s) | **$0.31** | $2.26 | [transcript](replays/vercel-ai.md) |
| 13 | **[earendil-works/pi](https://github.com/earendil-works/pi)** | TypeScript / Vitest | 746 | 22/50 | **99.2%** | **62.0s** | 254.7s | GitHub Actions (415.5s) | **$0.29** | $16.54 | [transcript](replays/pi.md) |
| 14 | **[shadcn-ui/ui](https://github.com/shadcn-ui/ui)** | TypeScript / Vitest | 115 | 50/50 | **98.3%** | **36.2s** | 283.3s | GitHub Actions (217.0s) | **$0.06** | $8.60 | [transcript](replays/shadcn-ui.md) |
| 15 | **[fabian-hiller/valibot](https://github.com/fabian-hiller/valibot)** | TypeScript / Vitest | 242 | 50/50 | **97.5%** | **13.3s** | 96.2s | GitHub Actions (108.5s) | **$0.04** | $4.65 | [transcript](replays/valibot.md) |
| 16 | **[TanStack/query](https://github.com/TanStack/query)** | TypeScript / Vitest | 190 | 50/50 | **97.1%** | **39.3s** | 314.3s | GitHub Actions (128.0s) | **$0.19** | $1.35 | [transcript](replays/tanstack-query.md) |
| 17 | **[axios/axios](https://github.com/axios/axios)** | JavaScript / Vitest | 74 | 49/50 | **96.0%** | **74.9s** | 103.1s | Namespace (56.0s) | **$0.06** | $1.04 | [transcript](replays/axios.md) |
| 18 | **[DioxusLabs/dioxus](https://github.com/DioxusLabs/dioxus)** | Rust / Cargo | 97 | 50/50 | **95.9%** | **110.7s** | 267.1s | WarpBuild (472.0s) | **$0.57** | $27.99 | [transcript](replays/dioxus.md) |
| 19 | **[tldraw/tldraw](https://github.com/tldraw/tldraw)** | TypeScript / Vitest | 710 | 42/50 | **95.4%** | **47.8s** | 344.4s | GitHub 32-core (2319.5s) | **$0.14** | $192.62 | [transcript](replays/tldraw.md) |
| 20 | **[sveltejs/kit](https://github.com/sveltejs/kit)** | JavaScript / Vitest + Bun | 98 | 43/50 | **95.0%** | **34.0s** | 89.6s | GitHub Actions (683.0s) | **$0.07** | $25.35 | [transcript](replays/sveltekit.md) |
| 21 | **[nestjs/nest](https://github.com/nestjs/nest)** | TypeScript / Vitest | 364 | 50/50 | **94.8%** | **14.5s** | 157.3s | GitHub Actions (116.0s) | **$0.11** | $1.70 | [transcript](replays/nestjs.md) |
| 22 | **[honojs/hono](https://github.com/honojs/hono)** | TypeScript / Vitest + Bun | 132 | 50/50 | **94.7%** | **12.4s** | 114.0s | GitHub Actions (96.5s) | **$0.05** | $3.99 | [transcript](replays/hono.md) |
| 23 | **[ariakit/ariakit](https://github.com/ariakit/ariakit)** | TypeScript / Vitest | 442 | 50/50 | **94.3%** | **60.9s** | 233.8s | GitHub Actions (1211.5s) | **$1.05** | $47.21 | [transcript](replays/ariakit.md) |
| 24 | **[TanStack/table](https://github.com/TanStack/table)** | TypeScript / Vitest | 117 | 45/50 | **94.2%** | **51.1s** | 149.6s | GitHub Actions (894.0s) | **$0.20** | $9.06 | [transcript](replays/tanstack-table.md) |
| 25 | **[toss/es-toolkit](https://github.com/toss/es-toolkit)** | TypeScript / Vitest | 718 | 50/50 | **93.3%** | **14.7s** | 107.4s | GitHub Actions (255.0s) | **$0.06** | $11.47 | [transcript](replays/es-toolkit.md) |
| 26 | **[cheeriojs/cheerio](https://github.com/cheeriojs/cheerio)** | TypeScript / Vitest | 14 | 50/50 | **92.9%** | **26.3s** | 57.4s | GitHub Actions (111.5s) | **$0.02** | $2.46 | [transcript](replays/cheerio.md) |
| 27 | **[vuejs/router](https://github.com/vuejs/router)** | TypeScript / Vitest | 97 | 50/50 | **92.8%** | **9.5s** | 254.6s | GitHub Actions (145.0s) | **$0.05** | $2.32 | [transcript](replays/vue-router.md) |
| 28 | **[better-auth/better-auth](https://github.com/better-auth/better-auth)** | TypeScript / Vitest | 331 | 48/50 | **91.9%** | **170.9s** | 394.3s | GitHub Actions (216.0s) | **$0.17** | $12.57 | [transcript](replays/better-auth.md) |
| 29 | **[koajs/koa](https://github.com/koajs/koa)** | JavaScript / node:test | 73 | 50/50 | **90.5%** | **15.9s** | 26.1s | GitHub Actions (59.5s) | **$0.01** | $2.21 | [transcript](replays/koa.md) |
| 30 | **[unjs/unstorage](https://github.com/unjs/unstorage)** | TypeScript / Vitest | 39 | 47/50 | **87.5%** | **13.4s** | 84.6s | GitHub Actions (90.5s) | **$0.02** | $0.73 | [transcript](replays/unstorage.md) |
| 31 | **[anomalyco/opencode](https://github.com/anomalyco/opencode)** | TypeScript / Bun | 931 | 50/50 | **86.8%** | **94.4s** | 273.2s | Blacksmith (449.0s) | **$0.14** | $8.28 | [transcript](replays/opencode.md) |
| 32 | **[Effect-TS/effect](https://github.com/Effect-TS/effect)** | TypeScript / Vitest | 949 | 49/50 | **84.3%** | **84.2s** | 305.2s | GitHub Actions (200.5s) | **$0.96** | $17.93 | [transcript](replays/effect.md) |
| 33 | **[pingdotgg/t3code](https://github.com/pingdotgg/t3code)** | TypeScript / Vitest | 1257 | 50/50 | **81.2%** | **136.1s** | 641.4s | Blacksmith (371.0s) | **$0.58** | $4.39 | [transcript](replays/t3code.md) |
| 34 | **[resend/react-email](https://github.com/resend/react-email)** | TypeScript / Vitest | 127 | 50/50 | **78.6%** | **79.0s** | 232.1s | GitHub Actions (144.0s) | **$0.09** | $6.11 | [transcript](replays/react-email.md) |
| 35 | **[unovue/reka-ui](https://github.com/unovue/reka-ui)** | TypeScript / Vitest | 258 | 50/50 | **76.5%** | **180.6s** | 561.6s | GitHub Actions (2284.0s) | **$0.13** | $8.37 | [transcript](replays/reka-ui.md) |
| 36 | **[websockets/ws](https://github.com/websockets/ws)** | JavaScript / Mocha | 12 | 50/50 | **75.0%** | **5.1s** | 26.6s | GitHub Actions (233.5s) | **$0.01** | $13.08 | [transcript](replays/ws.md) |
| 37 | **[vuejs/core](https://github.com/vuejs/core)** | TypeScript / Vitest | 185 | 48/50 | **74.1%** | **13.3s** | 67.5s | GitHub Actions (112.5s) | **$0.11** | $4.11 | [transcript](replays/vue.md) |
| 38 | **[mitsuhiko/minijinja](https://github.com/mitsuhiko/minijinja)** | Rust / Cargo | 35 | 50/50 | **71.4%** | **28.5s** | 179.0s | GitHub Actions (186.5s) | **$0.12** | $8.17 | [transcript](replays/minijinja.md) |
| 39 | **[supabase/supabase-js](https://github.com/supabase/supabase-js)** | TypeScript / Jest + Vitest | 40 | 50/50 | **67.5%** | **77.0s** | 308.9s | GitHub Actions (415.0s) | **$0.12** | $11.70 | [transcript](replays/supabase-js.md) |
| 40 | **[tokio-rs/axum](https://github.com/tokio-rs/axum)** | Rust / Cargo | 12 | 50/50 | **58.4%** | **42.3s** | 78.3s | GitHub Actions (172.0s) | **$0.04** | $6.78 | [transcript](replays/axum.md) |
| 41 | **[BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep)** | Rust / Cargo | 26 | 50/50 | **53.8%** | **24.2s** | 92.5s | GitHub Actions (387.0s) | **$0.03** | $20.62 | [transcript](replays/ripgrep.md) |
| 42 | **[oxc-project/oxc](https://github.com/oxc-project/oxc)** | Rust / Cargo | 29 | 50/50 | **51.8%** | **121.4s** | 450.1s | Namespace (965.5s) | **$0.14** | $55.67 | [transcript](replays/oxc.md) |
| 43 | **[astral-sh/ruff](https://github.com/astral-sh/ruff)** | Rust / Cargo | 47 | 44/50 | **46.8%** | **452.5s** | 619.6s | GitHub Actions (1121.5s) | **$0.33** | $67.36 | [transcript](replays/ruff.md) |
| 44 | **[solidjs/solid](https://github.com/solidjs/solid)** | TypeScript / Vitest | 850 | 48/50 | **40.0%** | **150.6s** | 628.0s | GitHub Actions (664.0s) | **$0.95** | $24.47 | [transcript](replays/solid.md) |
| 45 | **[reduxjs/redux-toolkit](https://github.com/reduxjs/redux-toolkit)** | TypeScript / Vitest | 74 | 43/50 | **39.0%** | **45.7s** | 243.8s | GitHub Actions (197.0s) | **$0.23** | $12.16 | [transcript](replays/redux-toolkit.md) |
| 46 | **[sveltejs/svelte](https://github.com/sveltejs/svelte)** | JavaScript / Vitest | 54 | 44/50 | **35.7%** | **27.2s** | 91.6s | GitHub Actions (227.5s) | **$0.07** | $8.14 | [transcript](replays/svelte.md) |
| 47 | **[openai/openai-node](https://github.com/openai/openai-node)** | TypeScript / Jest + Vitest | 312 | 50/50 | **32.4%** | **94.8s** | 221.3s | GitHub Actions (749.5s) | **$0.21** | $24.74 | [transcript](replays/openai-node.md) |
| 48 | **[trpc/trpc](https://github.com/trpc/trpc)** | TypeScript / Vitest | 267 | 46/50 | **32.3%** | **45.9s** | 248.7s | GitHub Actions (300.0s) | **$0.27** | $9.53 | [transcript](replays/trpc.md) |
| 49 | **[excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)** | TypeScript / Vitest | 151 | 49/50 | **24.4%** | **109.6s** | 273.3s | GitHub Actions (319.0s) | **$0.49** | $7.09 | [transcript](replays/excalidraw.md) |
| 50 | **[unjs/h3](https://github.com/unjs/h3)** | TypeScript / Vitest | 73 | 43/50 | **20.4%** | **14.2s** | 204.0s | GitHub Actions (66.0s) | **$0.20** | $0.49 | [transcript](replays/h3.md) |
<!-- LEADERBOARD:END -->

Machine-readable exports: [`submissions/summary.json`](submissions/summary.json) · [`submissions/summary.csv`](submissions/summary.csv) · per-commit JSON under [`submissions/land/`](submissions/land/).

---

## Verifiable Real-Commit Spot Checks

Click any commit hash below to inspect the exact upstream diff on GitHub, compare the files changed against the test units that ran, and read the full terminal transcript in [`replays/`](replays/).

<!-- HERO_PRS:START -->
| Repository | Real Commit | Carried / Total | Ran | Land Wall | Full Suite | Speedup |
|---|---|---:|---:|---:|---:|---:|
| **vercel/ai** | [`7a4e9e4e`](https://github.com/vercel/ai/commit/7a4e9e4ed402eda5b0578917c033f3e00387db7a) chore: stop disabling Ultracite's type-awar... | **1656/1657 (99.9%)** | 1 | **12.2s** | 820.2s | **67.2x** |
| **Effect-TS/effect** | [`5a7df870`](https://github.com/Effect-TS/effect/commit/5a7df87056d26cb7721133704e89a037cb3dd60f) Document strict encoding of extra Schema.Cl... | **948/949 (99.9%)** | 1 | **29.9s** | 305.2s | **10.2x** |
| **toss/es-toolkit** | [`a5611b0b`](https://github.com/toss/es-toolkit/commit/a5611b0b617b462afad64ef0eef4515c5b56ccdc) test[compat/debounce]: widen timing margins... | **710/711 (99.9%)** | 1 | **13.4s** | 107.4s | **8.0x** |
| **solidjs/solid** | [`7d4f466f`](https://github.com/solidjs/solid/commit/7d4f466f15c8993ee4c52c05aa06ddc5dbb4dc6d) fix(web): run JSX type formatting on Window... | **850/851 (99.9%)** | 1 | **79.4s** | 628.0s | **7.9x** |
| **TanStack/router** | [`ba33798b`](https://github.com/TanStack/router/commit/ba33798bf51f6b1890451a0d62d47378aafb5577) test(router-plugin): stabilize add-hmr Vite... | **474/475 (99.8%)** | 1 | **17.4s** | 436.5s | **25.1x** |
| **ariakit/ariakit** | [`f440131d`](https://github.com/ariakit/ariakit/commit/f440131d7355fe6f5835c4574aeb7b3b90603c80) Remove the last whole-subtree :has() rules ... | **443/444 (99.8%)** | 1 | **11.4s** | 233.8s | **20.5x** |
| **openai/openai-node** | [`7655362d`](https://github.com/openai/openai-node/commit/7655362d216f87e760f3eeeb589b8746eda61b4f) chore(api): fix the Ruby ChatKit thread del... | **322/323 (99.7%)** | 1 | **15.5s** | 221.3s | **14.3x** |
| **tldraw/tldraw** | [`2dd9d195`](https://github.com/tldraw/tldraw/commit/2dd9d1955258f51f56e9f8632699f7c473e763b0) ci: one-off workflow to copy dotcom staging... | **715/718 (99.6%)** | 3 | **18.7s** | 344.4s | **18.5x** |
| **fabian-hiller/valibot** | [`d9ecb591`](https://github.com/fabian-hiller/valibot/commit/d9ecb5914625e2c359c3e29166035c76643cbfb1) fix(zod-to-valibot): keep static call resul... | **241/242 (99.6%)** | 1 | **12.2s** | 96.2s | **7.9x** |
| **TanStack/query** | [`cdd810d2`](https://github.com/TanStack/query/commit/cdd810d2c6d4a9267dd053733b98ae0eb53730ac) test(query-async-storage-persister/asyncThr... | **189/190 (99.5%)** | 1 | **14.4s** | 314.3s | **21.9x** |
| **fastify/fastify** | [`a0d49ea1`](https://github.com/fastify/fastify/commit/a0d49ea1329ba3e080ece5da81cbd4545211c1fe) docs(request): document that request.url is... | **200/201 (99.5%)** | 1 | **5.3s** | 75.2s | **14.2x** |
| **vuejs/core** | [`c136584b`](https://github.com/vuejs/core/commit/c136584b555e95494eb180cc6865c44fc83a40e3) test(compiler-ssr): update custom element v... | **184/185 (99.5%)** | 1 | **7.8s** | 67.5s | **8.6x** |
<!-- HERO_PRS:END -->

---

## Methodology and Honest Caveats

1. **Real upstream history, in order.** Each repository pins a `base_sha` and 50 consecutive commits in [`repos/<slug>/manifest.json`](repos/). Runs start by establishing a clean full baseline at `base_sha`, then verify commits `1..50` sequentially, advancing the base branch after each passing commit.
2. **Soundness over shortcuts.** A test result is carried only when every file, environment variable, and covered function body that test previously read is bit-for-bit identical in the new tree. Any test that touches `.git/`, reaches the network, or talks to an external socket is never carried and always reruns.
3. **Code PRs vs. manifest/lockfile bumps.** The main leaderboard reports median skip percentage on non-manifest commits (`Skipped (Code PRs)`), while every JSON file in `submissions/land/` and [`submissions/summary.csv`](submissions/summary.csv) also preserves all-commit medians including `package.json`, `pnpm-lock.yaml`, `Cargo.toml`, and `Cargo.lock` bumps.
4. **When nothing skips (and why).** Two classes of real commits legitimately invalidate most or all tests:
   - **Dependency and config bumps** (`pnpm-lock.yaml`, `Cargo.lock`, `tsconfig.json`): reinstalling dependencies or changing compiler settings changes what every test reads, so a sound runner must rerun the suite.
   - **Single-bundle or single-core libraries** (e.g. a monolithic `dist/` bundle imported by every test, or a single-crate runtime whose core entry file is executed by every test): editing that central file genuinely affects every test. ShipBench tracks the multi-package and multi-module repositories where real application and library teams spend their CI budgets; every raw commit result remains auditable in JSON.

---

## Submit Another CI Provider

Want to see how GitHub Actions, Blacksmith, Buildkite, Depot, Namespace, WarpBuild, Nx, Turborepo, or Bazel stack up on the exact same 50-commit sequences?

<!-- PROVIDERS:START -->
| Provider | Repos Submitted | Real PRs | Passed | Median Tests Skipped | Median Wall | Median Speedup |
|---|---:|---:|---:|---:|---:|---:|
| **land** | 50 / 50 | 2,500 | 2,401/2,500 | **93.1%** | 35.1s | 5.2x |
| *Your CI provider* | *1–50* | *50–2,500* | *-* | *Submit via PR* | *-* | *-* |
<!-- PROVIDERS:END -->

Run any repository in under 10 minutes using the zero-dependency harness (`scripts/run_provider.py`) — see [`CONTRIBUTING.md`](CONTRIBUTING.md), [`submissions/TEMPLATE.md`](submissions/TEMPLATE.md), and [`submissions/submission.schema.json`](submissions/submission.schema.json):

```bash
# 1. Replay base_sha + 50 pinned commits and emit submissions/<provider>/<slug>.json
python3 scripts/run_provider.py \
  --repo express \
  --provider your-provider \
  --setup-cmd "npm ci" \
  --cmd "npm test" \
  --runner-spec "4 vCPU x86_64 Linux"

# 2. Validate against repos/<slug>/manifest.json and rebuild tables
python3 scripts/verify_submission.py submissions/your-provider/
python3 scripts/build_scorecard.py
```

Open a pull request with your `submissions/<provider>/` JSON files and reproducible config under `repos/<slug>/<provider>/`. GitHub Actions automatically validates every PR via `verify_submission.py` and `build_scorecard.py --check`.

---

## Formal Proof of Skip Soundness (`proof/CarrySound.antt`)

Speed only matters if skipping is sound. Alongside the empirical 50-repo benchmark, [`proof/CarrySound.antt`](proof/src/CarrySound.antt) formalizes Land's carry-over soundness law (`Observation`, `Fact`, `agrees`, `flaky_on`, `carrier`, `decide`, and all fail-closed conditions) in **AnTT**, the proof assistant from [`anthropics/rattle`](https://github.com/anthropics/rattle), and verifies it with **both** independent kernels (`antt-core --kernel both`, including Anthropic's Aeneas-verified `proved` kernel):

- **43 declarations admitted**, `0` holes, `0` axioms, `0` native extensions (`trust.clean: true`)
- **3,727 items checked** across 36 modules by both `kernel: new` and `kernel: proved` (`passed`)
- Reproduce locally in one command: `./proof/verify.sh` (see [`proof/README.md`](proof/README.md) for the exact trust boundary between the formal decision proof and the Linux eBPF guest recorder).

---

## Interactive Leaderboard & Pareto Chart

Explore the live interactive leaderboard, toggle log/linear Pareto scales, and inspect every commit online at **[ataraxy-labs.github.io/shipbench/web](https://ataraxy-labs.github.io/shipbench/web/)**, or preview [`web/index.html`](web/index.html) locally from the repository root:

```bash
python3 -m http.server 8000
# Open http://localhost:8000/web/
```

---

## Repo Layout

```text
shipbench/
├── README.md                        # Leaderboard, Pareto chart, spot checks, methodology, provider scorecard
├── CONTRIBUTING.md                  # 5-minute quickstart and rules for external CI providers
├── assets/
│   ├── pareto-light.svg             # Auto-generated light-mode Pareto frontier SVG (README)
│   └── pareto-dark.svg              # Auto-generated dark-mode Pareto frontier SVG (README)
├── repos/<slug>/                    # Pinned manifest.json (base_sha + 50 real commits) & provider configs
├── submissions/
│   ├── land/<slug>.json             # Per-commit verified results for Land
│   ├── <provider>/<slug>.json       # External CI provider submissions
│   ├── submission.schema.json       # Formal JSON Schema (Draft 2020-12)
│   ├── summary.json                 # Aggregated multi-provider leaderboard data
│   ├── summary.csv                  # Spreadsheet-ready summary across all providers
│   └── TEMPLATE.md                  # Schema and rules for other CI providers
├── data/upstream_ci.json            # Real historical GitHub Actions / Blacksmith / WarpBuild / Namespace timings + run URLs
├── replays/<slug>.md                # Terminal transcripts of top verifiable code commits + full 50-PR table
├── proof/
│   ├── src/CarrySound.antt          # Machine-checked carry-over soundness proof in Anthropic's AnTT (0 axioms, 0 holes)
│   ├── verify.sh                    # One-command reproducible check (`antt check` + `antt-core --kernel both`)
│   └── README.md                    # Proved theorems, honest eBPF trust boundary, and verified Linux output
├── web/index.html                   # Zero-dependency interactive leaderboard + Faster vs. Cheaper Pareto chart
└── scripts/
    ├── run_provider.py              # Turnkey zero-dependency harness to benchmark any CI provider on any repo
    ├── fetch_upstream_ci.py         # Pulls real historical upstream CI runs via public GitHub API
    ├── verify_submission.py         # Validates SHAs, schema, unit counts, and leak invariants
    └── build_scorecard.py           # Rebuilds summary.json, summary.csv, and README tables (--check in CI)
```

## License

MIT. See [`LICENSE`](LICENSE).
