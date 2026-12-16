# TanStack/router (50 Real Consecutive PRs)

Upstream: https://github.com/TanStack/router  
Base commit: `30aaa94e` (468 test units, full baseline: `436.5s`)

## Highlighted Terminal Replays

### PR #21: `ba33798b` (99.8% skipped)

Commit: [ba33798b](https://github.com/TanStack/router/commit/ba33798bf51f6b1890451a0d62d47378aafb5577) test(router-plugin): stabilize add-hmr Vite dev server test on macOS (#9119)

```text
$ git checkout -b pr-21 ba33798b
$ land merge pr-21 --onto main
landed:  pr-21
tests:   474 carried, 1 ran / 475 total (99.8% skipped)
wall:    17.4s (full suite baseline: 436.5s, 25.1x faster)
```

### PR #15: `430068e4` (99.8% skipped)

Commit: [430068e4](https://github.com/TanStack/router/commit/430068e494b44e5289d40523455f29e2fbd9bd6f) feat(eslint-plugin-router): add React-only no-unselected-router-state rule and React configs (#9077)

```text
$ git checkout -b pr-15 430068e4
$ land merge pr-15 --onto main
landed:  pr-15
tests:   473 carried, 1 ran / 474 total (99.8% skipped)
wall:    52.3s (full suite baseline: 436.5s, 8.3x faster)
```

### PR #8: `982e6263` (98.7% skipped)

Commit: [982e6263](https://github.com/TanStack/router/commit/982e6263335f362d53d21d86116553e9b22c0589) fix(router-devtools): lay out the embedded panel in a fixed-height container (#9028)

```text
$ git checkout -b pr-8 982e6263
$ land merge pr-8 --onto main
landed:  pr-8
tests:   468 carried, 6 ran / 474 total (98.7% skipped)
wall:    227.1s (full suite baseline: 436.5s, 1.9x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`bb11d903`](https://github.com/TanStack/router/commit/bb11d90332edca7d897174546769622826431ee3) | feat(router-devtools): add a trustedTypesPolicy option (#8959) | pass | 0/468 | **0.0%** | 468 | 291.7s | 1.5x | yes |
| 2 | [`ce46b21b`](https://github.com/TanStack/router/commit/ce46b21b901fefbfe629180820860a0116f10c9c) | ci: Version Packages (#8894) | fail | 0/0 | **0.0%** | 0 | 5.1s | 85.6x | yes |
| 3 | [`61d5cdda`](https://github.com/TanStack/router/commit/61d5cdda2fe99f661fdf5a0070294d3fe92f97b1) | docs: remove CodeRabbit sponsor logo (#8980) | pass | 0/468 | **0.0%** | 468 | 191.5s | 2.3x | no |
| 4 | [`10b22c27`](https://github.com/TanStack/router/commit/10b22c276ea785fcc9cc051011a4a1541ec2d0b4) | test(benchmarks): add link-mount client-nav scenario (#8999) | pass | 0/468 | **0.0%** | 468 | 228.4s | 1.9x | yes |
| 5 | [`611b364f`](https://github.com/TanStack/router/commit/611b364f8ddaa42da11f3506c14c5e2521810ba9) | feat(start): run Start's Vite plugin in Vitest test runs (#8965) | pass | 0/474 | **0.0%** | 474 | 348.1s | 1.3x | yes |
| 6 | [`54dfe7ff`](https://github.com/TanStack/router/commit/54dfe7ff714de9ee434491d1a38d4b7625a1a5d6) | ci: Version Packages (#9027) | pass | 0/474 | **0.0%** | 474 | 254.5s | 1.7x | yes |
| 7 | [`75fe8bb8`](https://github.com/TanStack/router/commit/75fe8bb8a62f0096ac933e1ed99523f780a0fadb) | test(benchmarks): bump jsdom to 31.0.1 (#9015) | fail | 0/0 | **0.0%** | 0 | 6.1s | 71.9x | yes |
| 8 | [`982e6263`](https://github.com/TanStack/router/commit/982e6263335f362d53d21d86116553e9b22c0589) | fix(router-devtools): lay out the embedded panel in a fixed-heig | pass | 468/474 | **98.7%** | 6 | 227.1s | 1.9x | no |
| 9 | [`75f1d84f`](https://github.com/TanStack/router/commit/75f1d84f17c92f275cc7c16e9a4c004e1229edc6) | fix(react-router): guard React.use lookup with an `in` check (#9 | pass | 378/474 | **79.7%** | 96 | 336.0s | 1.3x | no |
| 10 | [`a47dc36d`](https://github.com/TanStack/router/commit/a47dc36d03103e3868b97005bab0905c993875ab) | chore: upgrade @tanstack/vite-config to 0.7.1 (#9030) | pass | 0/474 | **0.0%** | 474 | 360.0s | 1.2x | yes |
| 11 | [`7d3d3cac`](https://github.com/TanStack/router/commit/7d3d3cac8c8d89a117a2c9eb879593e0b73c3fbe) | refactor(router): remove the unimplemented preloadIntentProximit | pass | 72/474 | **15.2%** | 402 | 204.0s | 2.1x | no |
| 12 | [`43ade9fe`](https://github.com/TanStack/router/commit/43ade9fe4dd649b629e999e0625611908104b560) | test(benchmarks): stabilize memory benchmark peaks (#9054) | pass | 474/474 | **100.0%** | 0 | 8.6s | 50.8x | no |
| 13 | [`3a96a5b1`](https://github.com/TanStack/router/commit/3a96a5b1f5212c3fa6f4ccac7d8054199f38c97f) | chore(zizmor) version actions with changesets (#9058) | pass | 474/474 | **100.0%** | 0 | 5.5s | 79.7x | no |
| 14 | [`6621955a`](https://github.com/TanStack/router/commit/6621955a6cb8cab1fde9dbd3aae7038595db4986) | test(benchmarks): add local real-browser navigation benchmark ha | pass | 0/474 | **0.0%** | 474 | 386.0s | 1.1x | yes |
| 15 | [`430068e4`](https://github.com/TanStack/router/commit/430068e494b44e5289d40523455f29e2fbd9bd6f) | feat(eslint-plugin-router): add React-only no-unselected-router- | pass | 473/474 | **99.8%** | 1 | 52.3s | 8.3x | no |
| 16 | [`69491384`](https://github.com/TanStack/router/commit/69491384cecd76047854a8c4d30299a5a45efd20) | feat(eslint-plugin-router): add type-aware prefer-structural-sha | pass | 0/474 | **0.0%** | 474 | 284.5s | 1.5x | yes |
| 17 | [`53169f59`](https://github.com/TanStack/router/commit/53169f5942f6b8d4461a95dd34d0f4a73851d078) | feat(react-router): add structuralSharing option to useRouteCont | pass | 265/474 | **55.9%** | 209 | 118.2s | 3.7x | no |
| 18 | [`b8fbe034`](https://github.com/TanStack/router/commit/b8fbe03407df72f2c951a40b66255a47ff70635a) | ci: Version Packages (#9029) | pass | 0/474 | **0.0%** | 474 | 307.3s | 1.4x | yes |
| 19 | [`1d19681b`](https://github.com/TanStack/router/commit/1d19681b89bbbcfcf21d58e32051f9e0ee523faa) | fix(router-core): prevent __proto__ prototype hijacking in searc | pass | 70/474 | **14.8%** | 404 | 224.4s | 1.9x | no |
| 20 | [`cf64f1f3`](https://github.com/TanStack/router/commit/cf64f1f379040f538526fc582363ac52db935076) | fix(router-core): isolate scroll restoration cache keys (#8500) | pass | 62/475 | **13.1%** | 413 | 151.6s | 2.9x | no |
| 21 | [`ba33798b`](https://github.com/TanStack/router/commit/ba33798bf51f6b1890451a0d62d47378aafb5577) | test(router-plugin): stabilize add-hmr Vite dev server test on m | pass | 474/475 | **99.8%** | 1 | 17.4s | 25.1x | no |
| 22 | [`c9e7b4c5`](https://github.com/TanStack/router/commit/c9e7b4c52dd0b889d92378cf6db7e34bdcb0edb0) | fix(router-plugin): pick up new route files in Vite bundled dev  | pass | 437/476 | **91.8%** | 39 | 185.6s | 2.4x | no |
| 23 | [`00406620`](https://github.com/TanStack/router/commit/00406620b20b0cbce778da6bedda6bf2421d6bb3) | chore(deps): bump seroval to ^1.8.3 and seroval-plugins to ^1.8. | pass | 0/476 | **0.0%** | 476 | 511.1s | 0.9x | yes |
| 24 | [`a667296e`](https://github.com/TanStack/router/commit/a667296e3afb0ba52f1d8b4ff3762c83628a99ec) | chore: update Node.js to 26.15.0 (#9050) | pass | 0/476 | **0.0%** | 476 | 392.8s | 1.1x | no |
| 25 | [`aef9cb14`](https://github.com/TanStack/router/commit/aef9cb14e2864aa50e057df8ee7550d2f88d0ac6) | docs(start): expand Railway hosting instructions (#9095) | pass | 476/476 | **100.0%** | 0 | 9.6s | 45.4x | no |
| 26 | [`7c5faf24`](https://github.com/TanStack/router/commit/7c5faf24591be9a53c68c5c53b27d295a7286271) | fix(react-router): route component use warning (#8947) | pass | 379/478 | **79.3%** | 99 | 103.4s | 4.2x | no |
| 27 | [`6c6e2dae`](https://github.com/TanStack/router/commit/6c6e2daee39ffe9517d3055763fe290d1e33ba0c) | chore(benchmarks): add bundle-size attribution and probe tooling | pass | 0/478 | **0.0%** | 478 | 366.7s | 1.2x | yes |
| 28 | [`ec04b1f6`](https://github.com/TanStack/router/commit/ec04b1f65bb3b28ae033d6d8232ec4de90d26eb1) | fix: bump workspace React to 19.3.1 and keep deferred hydration  | pass | 0/479 | **0.0%** | 479 | 368.4s | 1.2x | yes |
| 29 | [`96915305`](https://github.com/TanStack/router/commit/969153053bdb5cf26d22d6b6755e53083f12578f) | fix(benchmarks): match browser navigation timings to the click a | pass | 479/479 | **100.0%** | 0 | 9.8s | 44.8x | yes |
| 30 | [`ea495f69`](https://github.com/TanStack/router/commit/ea495f697bc86fb2cdf98e65c50b384f9d7a29d3) | fix(benchmarks): isolate client navigation samples and release s | pass | 392/479 | **81.8%** | 87 | 751.2s | 0.6x | yes |
| 31 | [`02389a6c`](https://github.com/TanStack/router/commit/02389a6c2af798c441d33803cc952c8419863618) | refactor(benchmarks): remove synthetic work from navigation and  | pass | 479/479 | **100.0%** | 0 | 144.3s | 3.0x | no |
| 32 | [`0f9eb714`](https://github.com/TanStack/router/commit/0f9eb714d261c6793fbde8027e28a90bc4339cd3) | test(benchmarks): add headless router-core microbenchmarks (#916 | pass | 0/479 | **0.0%** | 479 | 403.2s | 1.1x | yes |
| 33 | [`8532d8bc`](https://github.com/TanStack/router/commit/8532d8bcb8802f590ac8186b84b8d01c0f14439c) | ci(benchmarks): simplify CodSpeed checks and isolate manual wall | pass | 0/479 | **0.0%** | 479 | 313.2s | 1.4x | yes |
| 34 | [`6e856094`](https://github.com/TanStack/router/commit/6e856094f533c6746cae4562e45394be96d94bd8) | ci(benchmarks): prevent Wasm startup failures and shard CodSpeed | pass | 479/479 | **100.0%** | 0 | 63.2s | 6.9x | no |
| 35 | [`63709959`](https://github.com/TanStack/router/commit/6370995947efca35f3e5c5934814f29768da3cad) | perf(react-router): skip unused Link handlers and scope preloads | pass | 380/479 | **79.3%** | 99 | 97.4s | 4.5x | no |
| 36 | [`195e8efe`](https://github.com/TanStack/router/commit/195e8efe28da1f7f7d16c3e49761f6af10f7d98f) | chore(pnpm): require explicit installs before running workspace  | pass | 0/479 | **0.0%** | 479 | 231.3s | 1.9x | yes |
| 37 | [`692d144e`](https://github.com/TanStack/router/commit/692d144ec40fe0bb7b6232ecf6561649c88150e6) | chore(scripts): verify deleted TypeScript symbols with --expect- | pass | 479/479 | **100.0%** | 0 | 8.0s | 54.6x | no |
| 38 | [`538121b3`](https://github.com/TanStack/router/commit/538121b37b4dc62adfa22832b4b901acca524d75) | fix(benchmarks): identify browser navigation builds in JSON summ | pass | 479/479 | **100.0%** | 0 | 5.0s | 87.7x | no |
| 39 | [`c2351a10`](https://github.com/TanStack/router/commit/c2351a109fe78fcab167953cc1da15ba70600379) | fix(benchmarks): validate bundle hunk groups before building (#9 | pass | 479/479 | **100.0%** | 0 | 5.3s | 83.0x | no |
| 40 | [`80739fd3`](https://github.com/TanStack/router/commit/80739fd38d0f981b29dd51abc6d6527e8ddf2d46) | ci: isolate Preview from Test’s Nx Cloud run group (#9182) | pass | 479/479 | **100.0%** | 0 | 4.9s | 88.5x | no |
| 41 | [`fb2d96ba`](https://github.com/TanStack/router/commit/fb2d96ba0ede7d6bd88113f0d9c96edd02b0e5e7) | test(react-start): wait for async and defer scripts to execute ( | pass | 479/479 | **100.0%** | 0 | 5.5s | 79.4x | no |
| 42 | [`ebab569c`](https://github.com/TanStack/router/commit/ebab569c7cb6ffa9bd58071388bf9c8b2d35cefa) | test(react-start): count managed script executions in Chromium ( | pass | 479/479 | **100.0%** | 0 | 5.6s | 77.7x | no |
| 43 | [`0e6edd8f`](https://github.com/TanStack/router/commit/0e6edd8f247593fefbe815128a5d59dbfd4f6b9e) | chore(benchmarks): prioritize emitted client JS over compression | pass | 0/479 | **0.0%** | 479 | 291.7s | 1.5x | yes |
| 44 | [`f01b546a`](https://github.com/TanStack/router/commit/f01b546a88b3ce17ad14a409a2e1efb2cb659dfd) | fix(benchmarks): preserve local CPU filters and show Vitest meas | pass | 0/479 | **0.0%** | 479 | 326.4s | 1.3x | yes |
| 45 | [`4a2bdd2c`](https://github.com/TanStack/router/commit/4a2bdd2ca0ebf395dcc5493f534fd250bd2d6045) | feat(benchmarks): coordinate local workloads across checkouts (# | pass | 0/479 | **0.0%** | 479 | 246.8s | 1.8x | yes |
| 46 | [`e77cc079`](https://github.com/TanStack/router/commit/e77cc079da521452f7b0414143670e8cba9a0a0d) | feat(benchmarks): prepare isolated CPU builds for pinned revisio | pass | 0/479 | **0.0%** | 479 | 301.1s | 1.4x | yes |
| 47 | [`4d87504c`](https://github.com/TanStack/router/commit/4d87504c62669b26bbf93c02a971e59c678c7f9a) | feat(benchmarks): compare CPU workloads across paired revisions  | pass | 0/479 | **0.0%** | 479 | 408.0s | 1.1x | yes |
| 48 | [`70b0adc4`](https://github.com/TanStack/router/commit/70b0adc421962057363e22158dab51f48cdc1864) | feat(benchmarks): calibrate paired CPU runs and diagnose local r | pass | 0/479 | **0.0%** | 479 | 243.7s | 1.8x | yes |
| 49 | [`8286e152`](https://github.com/TanStack/router/commit/8286e152dd6c8a04ac3aa3d74e41172da3fbe841) | chore(benchmarks): compare pinned CodSpeed memory runs offline ( | pass | 479/479 | **100.0%** | 0 | 8.0s | 54.4x | no |
| 50 | [`fa877e3b`](https://github.com/TanStack/router/commit/fa877e3b188994d902421407c71db3dca2c65c68) | docs(router): explain early promise rejections during SSR on Nod | pass | 479/479 | **100.0%** | 0 | 5.7s | 77.3x | no |
