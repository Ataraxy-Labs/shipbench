# Effect-TS/effect (50 Real Consecutive PRs)

Upstream: https://github.com/Effect-TS/effect  
Base commit: `87f3a8f7` (949 test units, full baseline: `305.2s`)

## Highlighted Terminal Replays

### PR #13: `5a7df870` (99.9% skipped)

Commit: [5a7df870](https://github.com/Effect-TS/effect/commit/5a7df87056d26cb7721133704e89a037cb3dd60f) Document strict encoding of extra Schema.Class fields (#11754)

```text
$ git checkout -b pr-13 5a7df870
$ land merge pr-13 --onto main
landed:  pr-13
tests:   948 carried, 1 ran / 949 total (99.9% skipped)
wall:    29.9s (full suite baseline: 305.2s, 10.2x faster)
```

### PR #45: `c663c3a8` (99.9% skipped)

Commit: [c663c3a8](https://github.com/Effect-TS/effect/commit/c663c3a8fcb96faf98e40fb19845f7d6c559fdfd) docs(ui): use AsyncResult.builder to match typed query errors (#11836)

```text
$ git checkout -b pr-45 c663c3a8
$ land merge pr-45 --onto main
landed:  pr-45
tests:   953 carried, 1 ran / 954 total (99.9% skipped)
wall:    31.9s (full suite baseline: 305.2s, 9.6x faster)
```

### PR #47: `bbe54717` (99.9% skipped)

Commit: [bbe54717](https://github.com/Effect-TS/effect/commit/bbe54717a270391f7a84cb82866cfa1275e11820) Update v3 migration guidance through 0029d511f3 (#11805)

```text
$ git checkout -b pr-47 bbe54717
$ land merge pr-47 --onto main
landed:  pr-47
tests:   953 carried, 1 ran / 954 total (99.9% skipped)
wall:    46.8s (full suite baseline: 305.2s, 6.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`13d641d4`](https://github.com/Effect-TS/effect/commit/13d641d4a6d9199bc4427124313b4501295b1052) | Fail oversized RPC messages loudly instead of dropping them (#11 | pass | 770/949 | **81.1%** | 179 | 123.4s | 2.5x | no |
| 2 | [`07f1307f`](https://github.com/Effect-TS/effect/commit/07f1307f53d3586518ab5bab54587c712149697f) | Add Query.invalidate to invalidate queries, entries or a tag fro | pass | 677/949 | **71.3%** | 272 | 306.6s | 1.0x | no |
| 3 | [`c9289cdf`](https://github.com/Effect-TS/effect/commit/c9289cdf401700d9e7fa9118c7a85afb1cede288) | Run a WithTransaction entity request again after a transient sto | pass | 899/949 | **94.7%** | 50 | 107.7s | 2.8x | no |
| 4 | [`cbd66c33`](https://github.com/Effect-TS/effect/commit/cbd66c330c81c6dfb09c38f5c6ccf496cee26366) | Keep Markdown parser stress tests within their timeouts on loade | pass | 767/949 | **80.8%** | 182 | 69.9s | 4.4x | no |
| 5 | [`fc8c5443`](https://github.com/Effect-TS/effect/commit/fc8c54436e6cc7ceb7dfa7ff44de81100c2953c5) | fix(ui): avoid Stream.switchMap in TrackToast and use settling t | pass | 838/949 | **88.3%** | 111 | 33.4s | 9.2x | no |
| 6 | [`ebc948b9`](https://github.com/Effect-TS/effect/commit/ebc948b9b1d6ed42dc5558ce109a5a0c347e63a3) | Add toBeEnabled() matcher to HtmlScene and HtmlPlay expectations | pass | 865/949 | **91.1%** | 84 | 32.0s | 9.5x | no |
| 7 | [`790127d9`](https://github.com/Effect-TS/effect/commit/790127d9605cc9ab8e4168c189e5a00902763ad2) | Use exit code 2 for CLI parse errors (#11716) | pass | 930/949 | **98.0%** | 19 | 27.6s | 11.0x | no |
| 8 | [`73a82bd7`](https://github.com/Effect-TS/effect/commit/73a82bd7390b42e0be84e52f4995db25c2192b54) | Accept URL targets in Headers.formatLink (#11736) | pass | 7/949 | **0.7%** | 942 | 164.5s | 1.9x | no |
| 9 | [`382d0c7c`](https://github.com/Effect-TS/effect/commit/382d0c7c06850e5a90942599561408dd8c38e76d) | perf(effect): close empty child scopes and synchronous Exit fina | pass | 7/949 | **0.7%** | 942 | 87.6s | 3.5x | no |
| 10 | [`7a090651`](https://github.com/Effect-TS/effect/commit/7a090651bf8731243fbfbb985ba7666cce4f573b) | Fix VirtualList scroll drift as offscreen rows grow (#11739) | pass | 833/949 | **87.8%** | 116 | 143.5s | 2.1x | no |
| 11 | [`e7585d87`](https://github.com/Effect-TS/effect/commit/e7585d87a3d699969f5700040394dc698fd21fb7) | Release Router.blocked as its Subscription stops (#11696) | pass | 687/949 | **72.4%** | 262 | 151.3s | 2.0x | no |
| 12 | [`e9c5f235`](https://github.com/Effect-TS/effect/commit/e9c5f23545b6f5e583fd238e789525a6d5659ed3) | Expose declared provider reads in effect/ui head callbacks (#117 | pass | 681/949 | **71.8%** | 268 | 60.9s | 5.0x | no |
| 13 | [`5a7df870`](https://github.com/Effect-TS/effect/commit/5a7df87056d26cb7721133704e89a037cb3dd60f) | Document strict encoding of extra Schema.Class fields (#11754) | pass | 948/949 | **99.9%** | 1 | 29.9s | 10.2x | no |
| 14 | [`a8ce4959`](https://github.com/Effect-TS/effect/commit/a8ce4959dbcee3e23c09d990744beec1f571957c) | Reject cyclic values in schema form encoding (#11765) | pass | 7/949 | **0.7%** | 942 | 126.7s | 2.4x | no |
| 15 | [`d27e18c1`](https://github.com/Effect-TS/effect/commit/d27e18c1f93564876075e532f6cea20c5a9f62c0) | Fix orphaned and slow-failing Node child process workers (#11730 | pass | 0/949 | **0.0%** | 949 | 272.7s | 1.1x | no |
| 16 | [`ff0a479f`](https://github.com/Effect-TS/effect/commit/ff0a479f20610d3af85a7715846b3f662c766153) | fix(ui): cache h.lazy calls by full argument tuple (#11752) | pass | 677/949 | **71.3%** | 272 | 81.2s | 3.8x | no |
| 17 | [`26c92a9d`](https://github.com/Effect-TS/effect/commit/26c92a9d4269feb91491ca143b97a5f708a066a5) | Reject ambiguous property names when constructing schemas (#1176 | pass | 7/949 | **0.7%** | 942 | 83.4s | 3.7x | no |
| 18 | [`f387c41d`](https://github.com/Effect-TS/effect/commit/f387c41d9c347e34b091de4ab0ef66dfe3a6313e) | fix(ui): skip unavailable days for Calendar unfocused tab stop ( | pass | 838/949 | **88.3%** | 111 | 43.7s | 7.0x | no |
| 19 | [`aacfa763`](https://github.com/Effect-TS/effect/commit/aacfa7631aa74c62b85757df8ab58d2c73bd10d1) | Fix HttpApi payload errors for a single payload schema (#11757) | pass | 850/949 | **89.6%** | 99 | 34.9s | 8.7x | no |
| 20 | [`486dbf28`](https://github.com/Effect-TS/effect/commit/486dbf284289c7bca170e2d6c3af58448bd68fef) | fix(ui): keep VirtualList following end across delayed events an | pass | 833/949 | **87.8%** | 116 | 39.3s | 7.8x | no |
| 21 | [`2b352eba`](https://github.com/Effect-TS/effect/commit/2b352ebae986e1a0f98d6191418ca6867646dcb7) | Support stateless legacy Streamable HTTP on layerHttp and layerH | pass | 893/949 | **94.1%** | 56 | 32.6s | 9.4x | no |
| 22 | [`4ea48187`](https://github.com/Effect-TS/effect/commit/4ea4818769c4e5824fbbe92b1b8f275dcbea1493) | Fix Bash and Zsh completions for renamed executables (#11599) | pass | 930/949 | **98.0%** | 19 | 29.4s | 10.4x | no |
| 23 | [`6419b35c`](https://github.com/Effect-TS/effect/commit/6419b35c338c71511692471a9d55ff2818ab582d) | fix(reactivity): unref AtomRegistry idle sweep timers (#11775) | pass | 723/949 | **76.2%** | 226 | 140.1s | 2.2x | no |
| 24 | [`5d0d6083`](https://github.com/Effect-TS/effect/commit/5d0d6083b897502043b3f79d05dcfe136c4866e4) | fix(ui): keep ToastProvider timers running while focus is in an  | pass | 759/949 | **80.0%** | 190 | 107.0s | 2.9x | no |
| 25 | [`ecfdb07e`](https://github.com/Effect-TS/effect/commit/ecfdb07e2d28dcd926153460ee92ed62e8a47bb3) | perf(effect): avoid internalCall fallback in map/match continuat | fail | 0/0 | **0.0%** | 0 | 4.3s | 71.6x | no |
| 26 | [`fb9df7ae`](https://github.com/Effect-TS/effect/commit/fb9df7ae08aa49a8288a669c6f1019829c12d41d) | Port Foldkit weather example to Effect UI (#11750) | pass | 0/951 | **0.0%** | 951 | 383.4s | 0.8x | yes |
| 27 | [`63db1874`](https://github.com/Effect-TS/effect/commit/63db1874268b63297cba0a34e4a9a7d85cfd6250) | fix(ui): close hoverable popups when pointer enters an outside i | pass | 837/951 | **88.0%** | 114 | 201.1s | 1.5x | no |
| 28 | [`79bd1dfb`](https://github.com/Effect-TS/effect/commit/79bd1dfb70d6d522904f72cf45caff3afd965c2e) | Recover WithTransaction entity requests from failed BEGIN, COMMI | pass | 901/951 | **94.7%** | 50 | 180.0s | 1.7x | no |
| 29 | [`40a4493d`](https://github.com/Effect-TS/effect/commit/40a4493d2eeff5919052d946d0f107da66c70991) | fix(effect): honor captureStackTrace in data-last withSpan and p | pass | 946/951 | **99.5%** | 5 | 735.6s | 0.4x | no |
| 30 | [`df2e9f65`](https://github.com/Effect-TS/effect/commit/df2e9f6518888100dd7d5045a3c1b79683f1bfe7) | Speed up SqlRunnerStorage integration tests (#11778) | pass | 950/951 | **99.9%** | 1 | 171.8s | 1.8x | no |
| 31 | [`5f62cf98`](https://github.com/Effect-TS/effect/commit/5f62cf98d4f247ffe9f049489dfa533a95b7371e) | test(schema): trim redundant codegen tests and batch module impo | pass | 949/951 | **99.8%** | 2 | 59.8s | 5.1x | no |
| 32 | [`7fb1b1f4`](https://github.com/Effect-TS/effect/commit/7fb1b1f4d138fb2c9f72ffa1512a1c240352c940) | Update v3 migration guidance through fc8c54436e (#11722) | pass | 949/951 | **99.8%** | 2 | 31.4s | 9.7x | no |
| 33 | [`f02224ce`](https://github.com/Effect-TS/effect/commit/f02224ce90261d9c76daf743f57ac3c8fa9cc7bf) | Avoid cold-transforming effect graph in HtmlServerVite tests (#1 | pass | 949/951 | **99.8%** | 2 | 85.0s | 3.6x | no |
| 34 | [`717fb660`](https://github.com/Effect-TS/effect/commit/717fb6605a0a55f7af0714f22354ba364e6e47b0) | Isolate LazyQuery.test.ts instead of resetting modules per test  | pass | 0/951 | **0.0%** | 951 | 109.2s | 2.8x | no |
| 35 | [`6b622dd0`](https://github.com/Effect-TS/effect/commit/6b622dd04543fb3a52dca37b008ae463528a6679) | Disconnect Node WebSocket peers that do not answer the close fra | pass | 931/951 | **97.9%** | 20 | 137.2s | 2.2x | no |
| 36 | [`2d3e9bbf`](https://github.com/Effect-TS/effect/commit/2d3e9bbf04e92b2cffa7e27fa27570ab9b4bcecb) | perf(effect): optimize Context.make, Context.merge, and catchCau | pass | 7/951 | **0.7%** | 944 | 379.4s | 0.8x | no |
| 37 | [`93e471a6`](https://github.com/Effect-TS/effect/commit/93e471a642e99cee5c87cb9e01381dd61c4f2b38) | Cache Persistable.exitSchema and exit codecs by schema descripto | pass | 0/952 | **0.0%** | 952 | 157.3s | 1.9x | no |
| 38 | [`6e6e0560`](https://github.com/Effect-TS/effect/commit/6e6e0560155eedf2f961716b21e02e68c1c04a27) | Add idleTimeout to RpcServer socket protocols (#11699) | pass | 834/952 | **87.6%** | 118 | 80.2s | 3.8x | no |
| 39 | [`677c11ac`](https://github.com/Effect-TS/effect/commit/677c11ac9ac8a158d243503aef97a003adc50346) | Keep cluster runners stable when lock storage is slow (#11756) | pass | 902/952 | **94.7%** | 50 | 38.3s | 8.0x | no |
| 40 | [`da59b209`](https://github.com/Effect-TS/effect/commit/da59b209dbfd8e74d5090066a07800a0ddda35d9) | fix(ui): return decoded frontmatter and typed parse failures fro | pass | 767/952 | **80.6%** | 185 | 49.7s | 6.1x | no |
| 41 | [`b40bfaa4`](https://github.com/Effect-TS/effect/commit/b40bfaa4819c2122374fa6512882973e306abcc9) | Bound MessageLog.socket's backlog when the DevTools server falls | pass | 728/952 | **76.5%** | 224 | 48.0s | 6.4x | no |
| 42 | [`0029d511`](https://github.com/Effect-TS/effect/commit/0029d511f3135e7c5f35d574de0b8efd325fcb48) | feat(encoding): add Crc32 and Crc32c checksum modules (#11793) | pass | 0/954 | **0.0%** | 954 | 247.0s | 1.2x | no |
| 43 | [`72179d23`](https://github.com/Effect-TS/effect/commit/72179d2333140db9e6d007089929c2fc51818ab7) | Fix Equal and Hash for web form values, headers, and sparse arra | pass | 7/954 | **0.7%** | 947 | 152.9s | 2.0x | no |
| 44 | [`e7406b87`](https://github.com/Effect-TS/effect/commit/e7406b8757e41e4c08088388e0143a2447b4a29d) | perf(schema): optimize generated validators using check represen | pass | 7/954 | **0.7%** | 947 | 71.7s | 4.3x | no |
| 45 | [`c663c3a8`](https://github.com/Effect-TS/effect/commit/c663c3a8fcb96faf98e40fb19845f7d6c559fdfd) | docs(ui): use AsyncResult.builder to match typed query errors (# | pass | 953/954 | **99.9%** | 1 | 31.9s | 9.6x | no |
| 46 | [`7e44af16`](https://github.com/Effect-TS/effect/commit/7e44af16a18e3cf107b567ccf0849d54f75493b9) | Build only effect for stable bundle comparisons (#11838) | pass | 0/954 | **0.0%** | 954 | 43.9s | 6.9x | no |
| 47 | [`bbe54717`](https://github.com/Effect-TS/effect/commit/bbe54717a270391f7a84cb82866cfa1275e11820) | Update v3 migration guidance through 0029d511f3 (#11805) | pass | 953/954 | **99.9%** | 1 | 46.8s | 6.5x | no |
| 48 | [`9dac99a6`](https://github.com/Effect-TS/effect/commit/9dac99a69093c60096014bc400316fd6fa023baa) | Stream non-Blob FileLike responses on Bun and Deno (#11896) | pass | 953/954 | **99.9%** | 1 | 110.6s | 2.8x | no |
| 49 | [`4f2ab188`](https://github.com/Effect-TS/effect/commit/4f2ab18876d3dfe9cc2de12bd559b837ba495a37) | Preserve the first Safari stack frame in Cause.prettyErrors (#11 | pass | 14/954 | **1.5%** | 940 | 59.4s | 5.1x | no |
| 50 | [`0132785f`](https://github.com/Effect-TS/effect/commit/0132785f54243a10e8893c9b252c8dafa3d9c95e) | Speed up Effect Schema construction and reduce retained memory ( | pass | 7/954 | **0.7%** | 947 | 173.9s | 1.8x | no |
