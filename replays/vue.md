# vuejs/core (50 Real Consecutive PRs)

Upstream: https://github.com/vuejs/core  
Base commit: `d71d6be4` (185 test units, full baseline: `67.5s`)

## Highlighted Terminal Replays

### PR #20: `c136584b` (99.5% skipped)

Commit: [c136584b](https://github.com/vuejs/core/commit/c136584b555e95494eb180cc6865c44fc83a40e3) test(compiler-ssr): update custom element v-model assertions

```text
$ git checkout -b pr-20 c136584b
$ land merge pr-20 --onto main
landed:  pr-20
tests:   184 carried, 1 ran / 185 total (99.5% skipped)
wall:    7.8s (full suite baseline: 67.5s, 8.6x faster)
```

### PR #10: `9e36d737` (98.4% skipped)

Commit: [9e36d737](https://github.com/vuejs/core/commit/9e36d73760459d54bb318042cd8d6d059865bdad) fix(compiler-sfc): respect named expression scopes in props destructure (#16195)

```text
$ git checkout -b pr-10 9e36d737
$ land merge pr-10 --onto main
landed:  pr-10
tests:   182 carried, 3 ran / 185 total (98.4% skipped)
wall:    11.3s (full suite baseline: 67.5s, 6.0x faster)
```

### PR #24: `3b4f1e07` (97.3% skipped)

Commit: [3b4f1e07](https://github.com/vuejs/core/commit/3b4f1e07ab0257e1d8125ff345a8181059487f2e) fix(compiler-sfc): skip factory for destructured function defaults of union-typed props (#16104)

```text
$ git checkout -b pr-24 3b4f1e07
$ land merge pr-24 --onto main
landed:  pr-24
tests:   180 carried, 5 ran / 185 total (97.3% skipped)
wall:    8.2s (full suite baseline: 67.5s, 8.3x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`4b1181a2`](https://github.com/vuejs/core/commit/4b1181a256e64fbf3fc697d1da62342525e62aa2) | fix(compiler-ssr): allow keyed children in v-for slots without s | pass | 176/185 | **95.1%** | 9 | 53.1s | 1.3x | no |
| 2 | [`1fdc4382`](https://github.com/vuejs/core/commit/1fdc4382c27e3180d428264df7b67046594bbe10) | fix(compiler-core): keep svg, math and foreignObject as blocks i | pass | 115/185 | **62.2%** | 70 | 83.4s | 0.8x | no |
| 3 | [`0f8bc941`](https://github.com/vuejs/core/commit/0f8bc941937aa1b9c313bc30f5a85ac7ed45999e) | fix(ssr): align template checkbox model handling (#15973) | pass | 137/185 | **74.1%** | 48 | 12.2s | 5.5x | no |
| 4 | [`b62a02c2`](https://github.com/vuejs/core/commit/b62a02c2e21b93fdc805d6209f8a174f264c1f64) | fix(watch): apply numeric deep to each of multiple sources (#159 | pass | 157/185 | **84.9%** | 28 | 11.1s | 6.1x | no |
| 5 | [`7bccac38`](https://github.com/vuejs/core/commit/7bccac3849ebd20ffe2d99f67c5224cdd1d6f4ca) | fix(hydration): continue from the node after a static vnode mism | pass | 180/185 | **97.3%** | 5 | 11.6s | 5.8x | no |
| 6 | [`6c916f4f`](https://github.com/vuejs/core/commit/6c916f4faea707ed80fe655e587115c51ebc69ea) | fix(teleport): mount missing hydration children within target an | pass | 91/185 | **49.2%** | 94 | 15.6s | 4.3x | no |
| 7 | [`a8024ad2`](https://github.com/vuejs/core/commit/a8024ad2b15c7aa43d64ad070f39c5ce6def7e8d) | fix(compiler-ssr): preserve SVG attribute casing (#15986) | pass | 138/185 | **74.6%** | 47 | 13.6s | 5.0x | no |
| 8 | [`43adb163`](https://github.com/vuejs/core/commit/43adb1633aa7584488b3709c17bca3c3cb9bff39) | fix(transition): clean up in-out delayLeave hooks (#16056) | pass | 175/185 | **94.6%** | 10 | 11.6s | 5.8x | no |
| 9 | [`c8a9af5f`](https://github.com/vuejs/core/commit/c8a9af5ff7cca1908ccaa19ad31f4779750b4405) | fix(compiler-sfc): preserve full base URLs in srcset (#16063) | pass | 166/185 | **89.7%** | 19 | 49.1s | 1.4x | no |
| 10 | [`9e36d737`](https://github.com/vuejs/core/commit/9e36d73760459d54bb318042cd8d6d059865bdad) | fix(compiler-sfc): respect named expression scopes in props dest | pass | 182/185 | **98.4%** | 3 | 11.3s | 6.0x | no |
| 11 | [`554ddf17`](https://github.com/vuejs/core/commit/554ddf17896af5f4c339131e6ca584b86a235235) | perf(reactivity): track reactive arrays once in traverse (#16397 | pass | 2/185 | **1.1%** | 183 | 14.5s | 4.6x | no |
| 12 | [`0350e1da`](https://github.com/vuejs/core/commit/0350e1da2a848ebdb9b2136ecb824aa1ec325efb) | fix(runtime-core): release the unmounted owner of a watcher in a | pass | 0/185 | **0.0%** | 185 | 15.3s | 4.4x | no |
| 13 | [`426ec6f3`](https://github.com/vuejs/core/commit/426ec6f3ecebe1ddcab69940342fab3482f7a8b2) | fix(suspense): invalidate the discarded pending cycle on toggle  | pass | 174/185 | **94.1%** | 11 | 12.8s | 5.3x | no |
| 14 | [`1fb9abe2`](https://github.com/vuejs/core/commit/1fb9abe23830e11180886ed287cbc3c0defa34d9) | fix(compiler-sfc): keep defineModel type for custom elements in  | pass | 173/185 | **93.5%** | 12 | 9.4s | 7.2x | no |
| 15 | [`2f2872cf`](https://github.com/vuejs/core/commit/2f2872cfa69c582d31d518e10bbe36b26c070b86) | fix(ssr): render attributes with bigint values (#16185) | pass | 174/185 | **94.1%** | 11 | 14.7s | 4.6x | no |
| 16 | [`e573941c`](https://github.com/vuejs/core/commit/e573941c34cfe073b27ea24a9a427f44279d5e3f) | fix(ssr): treat webkitdirectory as a boolean attribute (#16079) | pass | 2/185 | **1.1%** | 183 | 14.3s | 4.7x | no |
| 17 | [`345b7df1`](https://github.com/vuejs/core/commit/345b7df145632f30c8d83c4b129b40f0a781cbf2) | perf(reactivity): read array flags once per instrumented method  | pass | 2/185 | **1.1%** | 183 | 14.0s | 4.8x | no |
| 18 | [`64accc75`](https://github.com/vuejs/core/commit/64accc752febe08295efabf061fa1a92a8279109) | fix(compiler-ssr): support v-model on custom elements | fail | 157/185 | **84.9%** | 28 | 18.6s | 3.6x | no |
| 19 | [`7824fe4a`](https://github.com/vuejs/core/commit/7824fe4af3b44f5942968ef771fb19ffd80547ac) | fix(compiler-ssr): keep directive content fallback with v-model  | fail | 157/185 | **84.9%** | 28 | 16.6s | 4.1x | no |
| 20 | [`c136584b`](https://github.com/vuejs/core/commit/c136584b555e95494eb180cc6865c44fc83a40e3) | test(compiler-ssr): update custom element v-model assertions | pass | 184/185 | **99.5%** | 1 | 7.8s | 8.6x | no |
| 21 | [`b26f2a10`](https://github.com/vuejs/core/commit/b26f2a109beb7d7a683656c2dcca012124e583b5) | fix(runtime-dom): support .left/.right modifiers on dynamic even | pass | 179/185 | **96.8%** | 6 | 11.2s | 6.1x | no |
| 22 | [`1f38f8c6`](https://github.com/vuejs/core/commit/1f38f8c620f51c0f275f08dee1c8c13f92a4bb47) | fix(compiler-core): reset pre and v-pre state when parsing start | pass | 87/185 | **47.0%** | 98 | 14.5s | 4.7x | no |
| 23 | [`afa671c4`](https://github.com/vuejs/core/commit/afa671c4a9d512c3afbd3401ce48e1a624dbadf7) | fix(KeepAlive): only reset the current child's flags when prunin | pass | 170/185 | **91.9%** | 15 | 13.3s | 5.1x | no |
| 24 | [`3b4f1e07`](https://github.com/vuejs/core/commit/3b4f1e07ab0257e1d8125ff345a8181059487f2e) | fix(compiler-sfc): skip factory for destructured function defaul | pass | 180/185 | **97.3%** | 5 | 8.2s | 8.3x | no |
| 25 | [`e5cb600a`](https://github.com/vuejs/core/commit/e5cb600a7b91f5343dd0cc88a4f2922e752e965c) | chore(deps): update all non-major dependencies (#16408) | pass | 0/185 | **0.0%** | 185 | 54.4s | 1.2x | yes |
| 26 | [`d8cbbf61`](https://github.com/vuejs/core/commit/d8cbbf612069d4587a42f7896661b21b3f93096a) | chore(deps): update lint (#16496) | pass | 0/185 | **0.0%** | 185 | 52.6s | 1.3x | yes |
| 27 | [`abb2049a`](https://github.com/vuejs/core/commit/abb2049a7759d34ecc3bb5a58db67fb833198cb5) | chore(deps): bump glob from 14.0.3 to 14.0.7 (#16516) | pass | 0/185 | **0.0%** | 185 | 46.9s | 1.4x | yes |
| 28 | [`1240d214`](https://github.com/vuejs/core/commit/1240d214bc75c028e0e019985718a7f5096fe75e) | chore(deps): update build (#16406) | pass | 0/185 | **0.0%** | 185 | 59.2s | 1.1x | yes |
| 29 | [`7b43655c`](https://github.com/vuejs/core/commit/7b43655c99b9b6ba654d599b08b7743dc15442db) | chore(deps): update playground (#16407) | pass | 0/185 | **0.0%** | 185 | 53.2s | 1.3x | yes |
| 30 | [`4924d9e9`](https://github.com/vuejs/core/commit/4924d9e97b8145223224fc31d35a65554129a69d) | chore(deps): update test (#15684) | pass | 0/185 | **0.0%** | 185 | 40.5s | 1.7x | yes |
| 31 | [`573b1d0e`](https://github.com/vuejs/core/commit/573b1d0e130d80749af48d2e563326ee9defd605) | chore(deps): bump immutable from 5.1.5 to 5.2.1 (#16543) | pass | 0/185 | **0.0%** | 185 | 55.5s | 1.2x | yes |
| 32 | [`f26ce724`](https://github.com/vuejs/core/commit/f26ce724ea942298d1cabef73b128e51ed494f7c) | chore(deps): bump cross-spawn from 7.0.6 to 7.1.2 (#16542) | pass | 0/185 | **0.0%** | 185 | 223.4s | 0.3x | yes |
| 33 | [`4d464dc8`](https://github.com/vuejs/core/commit/4d464dc86a2861b6bc2aff36c3a5850ccb2d3f7c) | release: v3.5.47 | pass | 0/185 | **0.0%** | 185 | 125.1s | 0.5x | yes |
| 34 | [`ce70d74e`](https://github.com/vuejs/core/commit/ce70d74e973e9a0e48af3d828955d592a0dfb979) | fix(runtime-dom): restore v-show display after hydration (#16548 | pass | 130/185 | **70.3%** | 55 | 77.1s | 0.9x | no |
| 35 | [`ad81e549`](https://github.com/vuejs/core/commit/ad81e5497830228a152df858a5b0516a2e7fc42b) | perf(compiler-core): hoist lowercase tag name out of close-tag s | pass | 77/185 | **41.6%** | 108 | 15.9s | 4.2x | no |
| 36 | [`9d46f013`](https://github.com/vuejs/core/commit/9d46f01312586067436db4344279d54e02fc1356) | fix(suspense): don't warn when the default slot is a null dynami | pass | 91/185 | **49.2%** | 94 | 13.0s | 5.2x | no |
| 37 | [`f9f13b18`](https://github.com/vuejs/core/commit/f9f13b188a27ba43b73ae4d19d64d7ad37bed8b0) | chore(ci): close pull requests from automated accounts (#16579) | pass | 0/185 | **0.0%** | 185 | 13.3s | 5.1x | no |
| 38 | [`5cef53d1`](https://github.com/vuejs/core/commit/5cef53d1a8de26cde91e4d2ee0ac26104875679e) | chore(ci): rescan pull requests labeled agentscan (#16585) | pass | 185/185 | **100.0%** | 0 | 5.8s | 11.7x | no |
| 39 | [`836af0e5`](https://github.com/vuejs/core/commit/836af0e536da43b1ba093a99c99c54674830e970) | fix(hydration): skip re-assigning unchanged innerHTML / textCont | pass | 91/185 | **49.2%** | 94 | 11.9s | 5.7x | no |
| 40 | [`178dad18`](https://github.com/vuejs/core/commit/178dad18ca0e66655f1b10892d6d210db346c5eb) | test(e2e): wait for the end state in the out-in KeepAlive includ | pass | 185/185 | **100.0%** | 0 | 5.7s | 11.8x | no |
| 41 | [`13c67bd8`](https://github.com/vuejs/core/commit/13c67bd85bc1c8205a7c03ac4f2d25d226326596) | fix(suspense): release the dep of an async child unmounted by a  | pass | 166/185 | **89.7%** | 19 | 11.7s | 5.8x | no |
| 42 | [`a077f3af`](https://github.com/vuejs/core/commit/a077f3af44400f1146085215011c2bf2a2bc6c7e) | fix(compat): avoid caching parent and propsData in optionsCache  | pass | 91/185 | **49.2%** | 94 | 13.1s | 5.2x | no |
| 43 | [`d2a06f56`](https://github.com/vuejs/core/commit/d2a06f56356326e10171d6b8cd7aba4b08a2fbce) | fix(types): guard any RawBindings on public instance (#16627) | pass | 91/185 | **49.2%** | 94 | 12.7s | 5.3x | no |
| 44 | [`fc6940a2`](https://github.com/vuejs/core/commit/fc6940a2c4ec009d686bc8757fa6829915d02a31) | fix(runtime-core): scope the scheduler flush during hydration (# | pass | 91/185 | **49.2%** | 94 | 13.6s | 5.0x | no |
| 45 | [`597cc546`](https://github.com/vuejs/core/commit/597cc5461a1fe6156e97a5ec178d8419246516d4) | fix(compiler-core): mark cached single space text vnodes as cach | pass | 146/185 | **78.9%** | 39 | 13.3s | 5.1x | no |
| 46 | [`bfec01b9`](https://github.com/vuejs/core/commit/bfec01b9a410cddb25ad02d61b26b6c1364edd4f) | fix(runtime-core): move stringified static content with its keye | pass | 161/185 | **87.0%** | 24 | 13.5s | 5.0x | no |
| 47 | [`a403872b`](https://github.com/vuejs/core/commit/a403872bf2ca80e0ba82bc61f48f6289118b841f) | fix(hydration): clone cached vnodes when hydrating optimized chi | pass | 91/185 | **49.2%** | 94 | 13.7s | 4.9x | no |
| 48 | [`2fec7d53`](https://github.com/vuejs/core/commit/2fec7d53e6075b00df500c54a60373a27c11cab9) | fix(compat): don't leak listeners into $props in PROPS updates ( | pass | 91/185 | **49.2%** | 94 | 13.1s | 5.2x | no |
| 49 | [`374a046f`](https://github.com/vuejs/core/commit/374a046fd4445af9ab3a7d573f951344c5b84ac9) | fix(runtime-core): track cloned component vnodes whose source is | pass | 102/185 | **55.1%** | 83 | 13.3s | 5.1x | no |
| 50 | [`c38f697f`](https://github.com/vuejs/core/commit/c38f697f17840716c2ce6cdaba26ed7853b1c1e3) | fix(compiler-core): keep the colon before a directive argument i | pass | 77/185 | **41.6%** | 108 | 12.6s | 5.4x | no |
