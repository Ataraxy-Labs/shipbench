# TanStack/table (50 Real Consecutive PRs)

Upstream: https://github.com/TanStack/table  
Base commit: `ba704b4b` (117 test units, full baseline: `149.6s`)

## Highlighted Terminal Replays

### PR #23: `affb9e1d` (99.2% skipped)

Commit: [affb9e1d](https://github.com/TanStack/table/commit/affb9e1d601affd8e2478c07cf8595fac5d5f554) docs: disable generated page titles (#6588)

```text
$ git checkout -b pr-23 affb9e1d
$ land merge pr-23 --onto main
landed:  pr-23
tests:   118 carried, 1 ran / 119 total (99.2% skipped)
wall:    37.5s (full suite baseline: 149.6s, 4.0x faster)
```

### PR #35: `6fc00058` (99.2% skipped)

Commit: [6fc00058](https://github.com/TanStack/table/commit/6fc00058de45a54547781db668a55c4fc7311d33) fix(examples): Pass octane e2e on octane 0.12 (#6630)

```text
$ git checkout -b pr-35 6fc00058
$ land merge pr-35 --onto main
landed:  pr-35
tests:   120 carried, 1 ran / 121 total (99.2% skipped)
wall:    62.3s (full suite baseline: 149.6s, 2.4x faster)
```

### PR #20: `36733a38` (99.2% skipped)

Commit: [36733a38](https://github.com/TanStack/table/commit/36733a38b6a77878eea616b25012c47a0f93d4da) chore: fix paused smoke tests

```text
$ git checkout -b pr-20 36733a38
$ land merge pr-20 --onto main
landed:  pr-20
tests:   118 carried, 1 ran / 119 total (99.2% skipped)
wall:    123.9s (full suite baseline: 149.6s, 1.2x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`61284a5b`](https://github.com/TanStack/table/commit/61284a5bb8e22a51bf08523a82481756e2202f63) | ci: Version Packages (#6550) | pass | 0/117 | **0.0%** | 117 | 379.6s | 0.4x | yes |
| 2 | [`d003d728`](https://github.com/TanStack/table/commit/d003d72879a49e3713cf22bcaa10d8784c1d5afe) | chore: delete beta issue trackers | pass | 0/117 | **0.0%** | 117 | 467.0s | 0.3x | no |
| 3 | [`faa261b5`](https://github.com/TanStack/table/commit/faa261b54c00ab4758861c1903bfce70a158f1c6) | feat: support latest TanStack Devtools and refresh package versi | pass | 0/118 | **0.0%** | 118 | 404.4s | 0.4x | yes |
| 4 | [`5304f72d`](https://github.com/TanStack/table/commit/5304f72da8dd082aa37fc1ee79b09112b2a8264a) | ci: Version Packages (#6554) | pass | 0/118 | **0.0%** | 118 | 456.6s | 0.3x | yes |
| 5 | [`ac4f1345`](https://github.com/TanStack/table/commit/ac4f1345220649da3c60a24471b7f130fb159ab4) | docs: add react compiler guide | pass | 0/118 | **0.0%** | 118 | 348.7s | 0.4x | yes |
| 6 | [`4533d1f4`](https://github.com/TanStack/table/commit/4533d1f45a9f1552521232d7714c498dab2914c3) | docs: grammar pass | pass | 118/118 | **100.0%** | 0 | 105.7s | 1.4x | no |
| 7 | [`5c210bb3`](https://github.com/TanStack/table/commit/5c210bb3bea1cced0702c77419d1794b3106a90d) | perf(angular-table): improve flexRender reuse and reduce adapter | pass | 0/118 | **0.0%** | 118 | 369.2s | 0.4x | yes |
| 8 | [`9ebf8fc1`](https://github.com/TanStack/table/commit/9ebf8fc1072086c375c6d4ade31f9e6199e8d569) | ci: Version Packages (#6563) | pass | 0/118 | **0.0%** | 118 | 330.5s | 0.5x | yes |
| 9 | [`7dd6d48d`](https://github.com/TanStack/table/commit/7dd6d48db228ee4abebef3cb07c69a203902e028) | chore: remove logs | pass | 118/118 | **100.0%** | 0 | 6.0s | 24.9x | no |
| 10 | [`adfc6c5a`](https://github.com/TanStack/table/commit/adfc6c5adf2995a0485c37ad2032855f86926c4a) | refactor(angular): simplify lazy table initialization (#6560) | pass | 112/118 | **94.9%** | 6 | 63.1s | 2.4x | no |
| 11 | [`d3000515`](https://github.com/TanStack/table/commit/d3000515c7172dc456665fe32ba671132a9d9280) | ci: Version Packages (#6566) | fail | 0/0 | **0.0%** | 0 | 4.4s | 33.7x | yes |
| 12 | [`29e6fda2`](https://github.com/TanStack/table/commit/29e6fda20de74159f213bab928d9663d41012bf1) | docs: clarify contribution guidelines (#6574) | pass | 0/118 | **0.0%** | 118 | 481.5s | 0.3x | no |
| 13 | [`1ce3f8fd`](https://github.com/TanStack/table/commit/1ce3f8fde7b7398cd395cd3b2876226ed8b6ba4d) | ci: complete Changesets v3 migration (#6572) | pass | 118/118 | **100.0%** | 0 | 5.7s | 26.1x | no |
| 14 | [`468f2676`](https://github.com/TanStack/table/commit/468f26768d6f7e31010e14c3363b54696cb6a1eb) | fix(table-core): ensure getFilteredRowModel().flatRows uses pre- | pass | 16/118 | **13.6%** | 102 | 50.4s | 3.0x | no |
| 15 | [`3b946481`](https://github.com/TanStack/table/commit/3b946481795b53a53d6d823cea0ab3e368befec7) | fix(table-core): preserve grouped flatRows preorder (#6576) | pass | 14/119 | **11.8%** | 105 | 51.7s | 2.9x | no |
| 16 | [`3bfc1bf6`](https://github.com/TanStack/table/commit/3bfc1bf60b3f00218394b744939eda4699e9ca2b) | ci: Version Packages (#6575) | fail | 0/0 | **0.0%** | 0 | 4.7s | 32.1x | yes |
| 17 | [`f72e5164`](https://github.com/TanStack/table/commit/f72e5164bcfe749403ec173035c226f8719647fc) | fix: Add realtime (w/ fake data) trading table example (#6561) | fail | 0/119 | **0.0%** | 119 | 451.4s | 0.3x | yes |
| 18 | [`d01c01be`](https://github.com/TanStack/table/commit/d01c01bedbab0ff6c2641f18b2fc9a11545d9bf6) | ci: Version Packages (#6580) | fail | 0/0 | **0.0%** | 0 | 900.5s | 0.2x | yes |
| 19 | [`704f8092`](https://github.com/TanStack/table/commit/704f80924b04c0d5c7c175ed04a4896e58d0691f) | chore: fix benchmark files | fail | 118/119 | **99.2%** | 1 | 61.9s | 2.4x | no |
| 20 | [`36733a38`](https://github.com/TanStack/table/commit/36733a38b6a77878eea616b25012c47a0f93d4da) | chore: fix paused smoke tests | pass | 118/119 | **99.2%** | 1 | 123.9s | 1.2x | no |
| 21 | [`ce123bc6`](https://github.com/TanStack/table/commit/ce123bc6651bcbf188f3198627c6bb0b10588162) | chore: remove e2e parellel for realtime trading | pass | 0/119 | **0.0%** | 119 | 694.3s | 0.2x | yes |
| 22 | [`0bdf588f`](https://github.com/TanStack/table/commit/0bdf588f98e9c2655a8b68947a7aadde4c3893b7) | chore: package upgrades (#6592) | pass | 0/119 | **0.0%** | 119 | 374.9s | 0.4x | yes |
| 23 | [`affb9e1d`](https://github.com/TanStack/table/commit/affb9e1d601affd8e2478c07cf8595fac5d5f554) | docs: disable generated page titles (#6588) | pass | 118/119 | **99.2%** | 1 | 37.5s | 4.0x | no |
| 24 | [`21d713fc`](https://github.com/TanStack/table/commit/21d713fc4947d2a08cc2136bb055889a61412ded) | chore: stabilize example E2E runs in CI (#6593) | pass | 0/119 | **0.0%** | 119 | 422.5s | 0.4x | yes |
| 25 | [`23f21c19`](https://github.com/TanStack/table/commit/23f21c194e6eba2e7f0321e817104d6e118d6141) | chore: refresh Start example dependencies (#6605) | pass | 0/119 | **0.0%** | 119 | 364.4s | 0.4x | yes |
| 26 | [`e9158e7b`](https://github.com/TanStack/table/commit/e9158e7be837525ab99abd78550266d7cdcc58b2) | chore: package upgrades (#6609) | pass | 0/119 | **0.0%** | 119 | 332.1s | 0.5x | yes |
| 27 | [`1257a3f9`](https://github.com/TanStack/table/commit/1257a3f9dd0e2127f11222075d03e026594b44ec) | ci: Version Packages (#6610) | pass | 0/119 | **0.0%** | 119 | 457.4s | 0.3x | yes |
| 28 | [`b9b007fa`](https://github.com/TanStack/table/commit/b9b007fa038328a795d1f3b5e8f80cea8a55a3b4) | fix(skills): Add progressive disclosure to bundled skills (#6611 | pass | 0/119 | **0.0%** | 119 | 420.0s | 0.4x | yes |
| 29 | [`2df4cf36`](https://github.com/TanStack/table/commit/2df4cf3673dc67fb903e5459ffa28ecfa15d88d4) | ci: Version Packages (#6612) | pass | 0/119 | **0.0%** | 119 | 402.8s | 0.4x | yes |
| 30 | [`ce5b45c2`](https://github.com/TanStack/table/commit/ce5b45c2f4f46fd994dd686be20a3b1f3972c220) | fix(adapters): Deprecate Solid and Vue table.Subscribe (#6615) | pass | 112/119 | **94.1%** | 7 | 114.3s | 1.3x | no |
| 31 | [`6aa0d749`](https://github.com/TanStack/table/commit/6aa0d74946b393f4f316085998bb6ec31c2ef593) | ci: Version Packages (#6617) | pass | 0/119 | **0.0%** | 119 | 406.1s | 0.4x | yes |
| 32 | [`f1c3409b`](https://github.com/TanStack/table/commit/f1c3409bb4aae6c07ebb1cb0a0723372ed64223e) | feat(table-core): Improve tree-shaking and show measured bundle  | pass | 0/121 | **0.0%** | 121 | 323.1s | 0.5x | yes |
| 33 | [`d8ae30bc`](https://github.com/TanStack/table/commit/d8ae30bcfe8665ef43d7557f4a492e0caa6f9c40) | ci: Version Packages (#6625) | pass | 0/121 | **0.0%** | 121 | 241.8s | 0.6x | yes |
| 34 | [`47733cb2`](https://github.com/TanStack/table/commit/47733cb2ca56398486d43d8d4724f8ac795666fb) | chore(octane-table): Upgrade to octane 0.12 and octane-store 0.1 | pass | 0/121 | **0.0%** | 121 | 513.1s | 0.3x | yes |
| 35 | [`6fc00058`](https://github.com/TanStack/table/commit/6fc00058de45a54547781db668a55c4fc7311d33) | fix(examples): Pass octane e2e on octane 0.12 (#6630) | pass | 120/121 | **99.2%** | 1 | 62.3s | 2.4x | no |
| 36 | [`1446ddd5`](https://github.com/TanStack/table/commit/1446ddd5ee3926f85e17281e7a53f617865349f9) | chore(preact-table): Support Preact 11 (#6629) | pass | 0/121 | **0.0%** | 121 | 567.3s | 0.3x | yes |
| 37 | [`d7f485b3`](https://github.com/TanStack/table/commit/d7f485b354f7e8fd519a4aff2775e649437e9f29) | ci: Version Packages (#6628) | pass | 0/121 | **0.0%** | 121 | 345.3s | 0.4x | yes |
| 38 | [`87c6bcc5`](https://github.com/TanStack/table/commit/87c6bcc52a5cd614d83d698c76048b4c1c2bb8f7) | feat(table-core): Further improve tree-shaking across features ( | pass | 13/121 | **10.7%** | 108 | 67.1s | 2.2x | no |
| 39 | [`ef60ec59`](https://github.com/TanStack/table/commit/ef60ec599479556db51c99a92d005282bd02afda) | fix(svelte-table): set App* contexts in their own components (#6 | pass | 118/121 | **97.5%** | 3 | 20.7s | 7.2x | no |
| 40 | [`2d5f5b65`](https://github.com/TanStack/table/commit/2d5f5b65a98350949ac9ce7397a29ee9bbe2fd5e) | fix(table-core): add `export {}` to declaration files without an | pass | 114/121 | **94.2%** | 7 | 41.1s | 3.6x | no |
| 41 | [`3d3648f7`](https://github.com/TanStack/table/commit/3d3648f788310465e135c09fd3f803ef25a92c18) | fix(react-table, preact-table): refresh AppTable context under c | pass | 113/121 | **93.4%** | 8 | 20.1s | 7.5x | no |
| 42 | [`e26e988c`](https://github.com/TanStack/table/commit/e26e988cba9864d678994bdabeb352b706a5d685) | Fix outdated repository name in bug report template (#6606) | pass | 121/121 | **100.0%** | 0 | 7.0s | 21.3x | no |
| 43 | [`67e8251a`](https://github.com/TanStack/table/commit/67e8251a34edc96c3d68c3bbba88bf26f9103844) | fix(svelte-table, vue-table): Keep App* wrappers in sync with ne | pass | 113/121 | **93.4%** | 8 | 20.4s | 7.3x | no |
| 44 | [`95c47684`](https://github.com/TanStack/table/commit/95c4768496c07b45b1e65d8e33c3291ac66eae9b) | ci: Version Packages (#6632) | pass | 0/121 | **0.0%** | 121 | 403.6s | 0.4x | yes |
| 45 | [`c14e0221`](https://github.com/TanStack/table/commit/c14e0221b1e656c7bb35e7b3d4cdf188719a3599) | ci: update TanStack config pins for Changesets v3 (#6637) | pass | 121/121 | **100.0%** | 0 | 7.8s | 19.3x | no |
| 46 | [`38ade3a3`](https://github.com/TanStack/table/commit/38ade3a375c782ff3bd264b77b718a31ea9859e9) | chore: Upgrade packages within the release-age window (#6662) | pass | 0/121 | **0.0%** | 121 | 294.1s | 0.5x | yes |
| 47 | [`564a459b`](https://github.com/TanStack/table/commit/564a459b74834c77631e0d6fdba7661383bbc1b4) | ci: Version Packages (#6663) | pass | 0/121 | **0.0%** | 121 | 653.8s | 0.2x | yes |
| 48 | [`1cfb2e57`](https://github.com/TanStack/table/commit/1cfb2e57cbfecf25e3d4ee1bda32fbd65e4e0327) | docs: use stable sponsor image URLs in READMEs (#6664) | pass | 114/121 | **94.2%** | 7 | 285.7s | 0.5x | no |
| 49 | [`6d48b56f`](https://github.com/TanStack/table/commit/6d48b56fa6391526b9e38214e13b46e90d5e9501) | docs: remove CodeRabbit sponsor logo (#6671) | pass | 114/121 | **94.2%** | 7 | 43.1s | 3.5x | no |
| 50 | [`9fd5282b`](https://github.com/TanStack/table/commit/9fd5282b5d7d62401a7b60bcef21e7d0675f49c8) | Refresh Table v9 docs and README (#6694) | pass | 114/121 | **94.2%** | 7 | 249.0s | 0.6x | no |
