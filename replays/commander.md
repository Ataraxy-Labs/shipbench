# tj/commander.js (50 Real Consecutive PRs)

Upstream: https://github.com/tj/commander.js  
Base commit: `c3ffcfcd` (104 test units, full baseline: `22.3s`)

## Highlighted Terminal Replays

### PR #35: `1536d5bb` (99.0% skipped)

Commit: [1536d5bb](https://github.com/tj/commander.js/commit/1536d5bb9da38d1d94926aedfa31c8ece1f7dce5) Fix option source masking when source is unknown (aka undefined) (#2653)

```text
$ git checkout -b pr-35 1536d5bb
$ land merge pr-35 --onto main
landed:  pr-35
tests:   103 carried, 1 ran / 104 total (99.0% skipped)
wall:    2.6s (full suite baseline: 22.3s, 8.5x faster)
```

### PR #29: `b2be0c76` (99.0% skipped)

Commit: [b2be0c76](https://github.com/tj/commander.js/commit/b2be0c76ceb565c0833aaeba8baed1d546f61bae) Make colour environment variables tests robust again external values (#2640)

```text
$ git checkout -b pr-29 b2be0c76
$ land merge pr-29 --onto main
landed:  pr-29
tests:   103 carried, 1 ran / 104 total (99.0% skipped)
wall:    3.6s (full suite baseline: 22.3s, 6.3x faster)
```

### PR #4: `d12c42f0` (99.0% skipped)

Commit: [d12c42f0](https://github.com/tj/commander.js/commit/d12c42f09a6e962199d12bbe8767c6e00999ca46) Unskip .ts subcommand lookup test now that node 20 is EOL (#2552)

```text
$ git checkout -b pr-4 d12c42f0
$ land merge pr-4 --onto main
landed:  pr-4
tests:   103 carried, 1 ran / 104 total (99.0% skipped)
wall:    4.5s (full suite baseline: 22.3s, 5.0x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`a6bcd2ec`](https://github.com/tj/commander.js/commit/a6bcd2ec188dd684c11076ea74747b46eb32f44c) | fix: accept uppercase E exponent in negative number args (#2544) | pass | 44/104 | **42.3%** | 60 | 5.1s | 4.4x | no |
| 2 | [`fe8d14f9`](https://github.com/tj/commander.js/commit/fe8d14f9acfabca038289c65c4dc3343ec0f168a) | Update action dependencies, and remove unecessary autobuild (#25 | pass | 104/104 | **100.0%** | 0 | 3.1s | 7.1x | no |
| 3 | [`81af7bb9`](https://github.com/tj/commander.js/commit/81af7bb9b02145e168abe12942f4109800772cd6) | Tune updates for @types/node (#2551) | pass | 104/104 | **100.0%** | 0 | 3.1s | 7.1x | no |
| 4 | [`d12c42f0`](https://github.com/tj/commander.js/commit/d12c42f09a6e962199d12bbe8767c6e00999ca46) | Unskip .ts subcommand lookup test now that node 20 is EOL (#2552 | pass | 103/104 | **99.0%** | 1 | 4.5s | 5.0x | no |
| 5 | [`31c8f079`](https://github.com/tj/commander.js/commit/31c8f0791073e7e3845add2061a52efc47f9520b) | Bump actions/setup-node from 6.4.0 to 7.0.0 (#2556) | pass | 104/104 | **100.0%** | 0 | 3.9s | 5.8x | no |
| 6 | [`a9dd9c7a`](https://github.com/tj/commander.js/commit/a9dd9c7aab8fe0fc9aa700ab3c744ae7db5a6f2d) | Bump github/codeql-action/init from 4.37.0 to 4.37.1 (#2554) | pass | 104/104 | **100.0%** | 0 | 3.2s | 7.0x | no |
| 7 | [`f96b2e45`](https://github.com/tj/commander.js/commit/f96b2e4534d033704243c24072820d0338652dea) | Bump github/codeql-action/analyze from 4.37.0 to 4.37.1 (#2555) | pass | 104/104 | **100.0%** | 0 | 2.5s | 9.0x | no |
| 8 | [`234b1452`](https://github.com/tj/commander.js/commit/234b14524324a776230ca7967cbfa2595fc93493) | Improve tests following lint advice from eslint-node-test (#2560 | pass | 0/104 | **0.0%** | 104 | 17.6s | 1.3x | yes |
| 9 | [`832e62a4`](https://github.com/tj/commander.js/commit/832e62a40e1ee466cb1e2fd083d78e6a1a43cda7) | Deprecate storeOptionsAsProperties (#2561) | pass | 104/104 | **100.0%** | 0 | 4.0s | 5.5x | no |
| 10 | [`74a23dd2`](https://github.com/tj/commander.js/commit/74a23dd262cd16e180386dd389ea621bfd113cc1) | Remove stale Tidelift description from README (#2565) | pass | 104/104 | **100.0%** | 0 | 2.3s | 9.6x | no |
| 11 | [`5f8acf20`](https://github.com/tj/commander.js/commit/5f8acf20d94773147401b67ab67b4b2401b91d02) | Group codeql updates as inter-dependent (#2566) | pass | 104/104 | **100.0%** | 0 | 3.1s | 7.1x | no |
| 12 | [`a9bcfdb9`](https://github.com/tj/commander.js/commit/a9bcfdb907f369ac13292641d3e5b32df77be4e5) | Update action versions (#2567) | pass | 104/104 | **100.0%** | 0 | 4.2s | 5.3x | no |
| 13 | [`6ec4deaf`](https://github.com/tj/commander.js/commit/6ec4deafbbf3ab5386f67dff62e6d9ff14f097ac) | Bump eslint from 10.7.0 to 10.8.0 (#2571) | pass | 104/104 | **100.0%** | 0 | 13.7s | 1.6x | yes |
| 14 | [`88b338a9`](https://github.com/tj/commander.js/commit/88b338a92575e08b938969c7d48995af99fe0465) | Bump globals from 17.7.0 to 17.8.0 (#2569) | pass | 104/104 | **100.0%** | 0 | 12.8s | 1.7x | yes |
| 15 | [`32928b59`](https://github.com/tj/commander.js/commit/32928b59cae72af901df0703bc955dfd23188041) | Bump prettier from 3.9.4 to 3.9.6 (#2568) | pass | 104/104 | **100.0%** | 0 | 19.5s | 1.1x | yes |
| 16 | [`2e6d9205`](https://github.com/tj/commander.js/commit/2e6d92054032e10acebcfb63899fd021cfc6f37f) | Use test and subtest for embedded loops (#2574) | pass | 91/104 | **87.5%** | 13 | 6.9s | 3.2x | no |
| 17 | [`d1a29c41`](https://github.com/tj/commander.js/commit/d1a29c4128b562afafdbe02e2639ae456c8bd405) | Update both codeql actions (#2582) | pass | 104/104 | **100.0%** | 0 | 3.3s | 6.7x | no |
| 18 | [`a2be46f5`](https://github.com/tj/commander.js/commit/a2be46f5dbb9024c661e2e3b9b6cddc9f1c4908d) | docs: use node --inspect in the Chinese debugging notes (#2589) | pass | 104/104 | **100.0%** | 0 | 2.7s | 8.2x | no |
| 19 | [`e629667f`](https://github.com/tj/commander.js/commit/e629667f0915bc4565da9db96f02ea6a1893af84) | docs: point inspector debugging link at current Node.js guide (# | pass | 104/104 | **100.0%** | 0 | 3.5s | 6.3x | no |
| 20 | [`96cbb113`](https://github.com/tj/commander.js/commit/96cbb11379b7129621851252c69a2f3acdd0cc31) | Update codeql-actions (#2590) | pass | 104/104 | **100.0%** | 0 | 4.2s | 5.4x | no |
| 21 | [`97411c66`](https://github.com/tj/commander.js/commit/97411c66e29260bff2a0de6c73185336ad6fd7fa) | Update development dependencies (#2601) | pass | 104/104 | **100.0%** | 0 | 23.0s | 1.0x | yes |
| 22 | [`86bb7834`](https://github.com/tj/commander.js/commit/86bb78346e7b446e63064d050234aba38ba557d8) | Update action dependencies (#2601) (#2616) | pass | 104/104 | **100.0%** | 0 | 3.6s | 6.3x | no |
| 23 | [`ae60352a`](https://github.com/tj/commander.js/commit/ae60352af7d216595055ef744111788b97f7416b) | docs: use the declared flag in optional-value examples (#2617) | pass | 104/104 | **100.0%** | 0 | 4.2s | 5.3x | no |
| 24 | [`a9f06ddf`](https://github.com/tj/commander.js/commit/a9f06ddfe1a97c932579370a1b4e727f7fa511a7) | Recognise Unicode variadic option placeholders (#2615) | pass | 22/104 | **21.2%** | 82 | 6.6s | 3.4x | no |
| 25 | [`fca3bb7d`](https://github.com/tj/commander.js/commit/fca3bb7da891a88fc7ca8239253930be512a664f) | Update codeql-action (#2628) | pass | 104/104 | **100.0%** | 0 | 3.0s | 7.5x | no |
| 26 | [`130cf3a9`](https://github.com/tj/commander.js/commit/130cf3a9d0dab501f295674166994b41982546a7) | fix: increment inspector port for --inspect-wait (#2630) | pass | 100/104 | **96.2%** | 4 | 4.7s | 4.8x | no |
| 27 | [`2b51b9a9`](https://github.com/tj/commander.js/commit/2b51b9a9413692c9cf27452a2f2d1783037d7808) | Update dependencies (#2642) | pass | 0/104 | **0.0%** | 104 | 17.7s | 1.3x | yes |
| 28 | [`2c51b5ad`](https://github.com/tj/commander.js/commit/2c51b5ad31652375c9732450c79eff3a2c1a8aea) | Fix example so matches typescript restrictions on default value  | pass | 104/104 | **100.0%** | 0 | 4.3s | 5.2x | no |
| 29 | [`b2be0c76`](https://github.com/tj/commander.js/commit/b2be0c76ceb565c0833aaeba8baed1d546f61bae) | Make colour environment variables tests robust again external va | pass | 103/104 | **99.0%** | 1 | 3.6s | 6.3x | no |
| 30 | [`6320660f`](https://github.com/tj/commander.js/commit/6320660fcbced18d458eac165f992440d45a1ae2) | fix: increment inspector port for IPv6 hosts (#2636) | pass | 100/104 | **96.2%** | 4 | 5.1s | 4.4x | no |
| 31 | [`86a2bae5`](https://github.com/tj/commander.js/commit/86a2bae59114d723fc36bb2bbf44b922a5f586be) | docs: make variadic example accept an operand (#2629) | pass | 104/104 | **100.0%** | 0 | 3.7s | 6.0x | no |
| 32 | [`3b436577`](https://github.com/tj/commander.js/commit/3b4365777fe3df372c67226054b1021279b629cb) | Limit contributions and add AI Policy (#2646) | pass | 104/104 | **100.0%** | 0 | 4.2s | 5.4x | no |
| 33 | [`46c6f6b1`](https://github.com/tj/commander.js/commit/46c6f6b12829496c1bab71ab11fe00f140d4b3ff) | Preserve help option groups when flags conflict (#2637) | pass | 73/104 | **70.2%** | 31 | 5.9s | 3.8x | no |
| 34 | [`c807ce93`](https://github.com/tj/commander.js/commit/c807ce933836d0d99719bac82ee477f3d7eb4268) | Update actions (#2654) | pass | 104/104 | **100.0%** | 0 | 3.1s | 7.1x | no |
| 35 | [`1536d5bb`](https://github.com/tj/commander.js/commit/1536d5bb9da38d1d94926aedfa31c8ece1f7dce5) | Fix option source masking when source is unknown (aka undefined) | pass | 103/104 | **99.0%** | 1 | 2.6s | 8.5x | no |
| 36 | [`580286c9`](https://github.com/tj/commander.js/commit/580286c9f21f72d4b6ff7f3f01fbfb057e94dbe3) | Deprecate combineFlagAndOptionalValue (#2660) | pass | 104/104 | **100.0%** | 0 | 3.8s | 5.9x | no |
| 37 | [`2e76741f`](https://github.com/tj/commander.js/commit/2e76741f46de787518b2ce321d0ab4d02d1501e3) | Undeprecate InvalidOptionArgumentError (#2661) | pass | 1/104 | **1.0%** | 103 | 6.0s | 3.7x | no |
| 38 | [`a09ea496`](https://github.com/tj/commander.js/commit/a09ea496b090135af595ec618ea2215bd84b778a) | Update codeql-action (#2666) | pass | 104/104 | **100.0%** | 0 | 3.6s | 6.2x | no |
| 39 | [`16f4e456`](https://github.com/tj/commander.js/commit/16f4e456f5d48a2d06dd8b7263cf92f1221660ce) | Update CHANGELOG for 15.0.1 (#2670) | pass | 104/104 | **100.0%** | 0 | 3.8s | 5.9x | no |
| 40 | [`85190885`](https://github.com/tj/commander.js/commit/85190885b455eb3e427ddbe8126e7f811d73c0c0) | Bump minor version for next release since includes deprecations  | pass | 104/104 | **100.0%** | 0 | 4.2s | 5.3x | no |
| 41 | [`3431f071`](https://github.com/tj/commander.js/commit/3431f071fa6f829c6c233a130096653ff86f11dc) | Fix compare links in CHANGELOG (#2678) | pass | 104/104 | **100.0%** | 0 | 4.0s | 5.6x | no |
| 42 | [`a5a7dc08`](https://github.com/tj/commander.js/commit/a5a7dc084d4d2b7932e85ca049c5204e50a2c721) | 15.1.0 | pass | 0/104 | **0.0%** | 104 | 17.1s | 1.3x | yes |
| 43 | [`08dc083f`](https://github.com/tj/commander.js/commit/08dc083ffe3ed9ad659bf5a007a7255e791b74d6) | Update dependencies (#2682) | pass | 104/104 | **100.0%** | 0 | 14.1s | 1.6x | yes |
| 44 | [`f9eda238`](https://github.com/tj/commander.js/commit/f9eda2382013543a7d8cf7f2b44a75fbea9f9efa) | docs: use HTTPS for README NPM badge and node.js link (#2689) | pass | 104/104 | **100.0%** | 0 | 4.0s | 5.6x | no |
| 45 | [`ee35226a`](https://github.com/tj/commander.js/commit/ee35226a89490fc6fe5bc17bc47b0438d1948118) | Bump the codeql-actions group with 2 updates (#2692) | pass | 104/104 | **100.0%** | 0 | 3.1s | 7.1x | no |
| 46 | [`84effd13`](https://github.com/tj/commander.js/commit/84effd133d1b08b9d5af36545d7a0175ddb37f25) | Update dependencies including transitive dependencies (#2700) | pass | 104/104 | **100.0%** | 0 | 16.8s | 1.3x | yes |
| 47 | [`791dc0f0`](https://github.com/tj/commander.js/commit/791dc0f056dfa3997b9959801362c93c8c1389d4) | Remove Tidelift and add email security contact (#2701) | pass | 104/104 | **100.0%** | 0 | 4.5s | 4.9x | no |
| 48 | [`bc3408f5`](https://github.com/tj/commander.js/commit/bc3408f54ad2d60542d86e2b28400d86a345054b) | Bump the codeql-actions group with 2 updates (#2703) | pass | 104/104 | **100.0%** | 0 | 4.1s | 5.5x | no |
| 49 | [`1000d999`](https://github.com/tj/commander.js/commit/1000d9999b5390900577a46f7fd51e9f8a1ec9b5) | Harden GitHub actions with persist-credentials:false (#2705) | pass | 104/104 | **100.0%** | 0 | 4.6s | 4.8x | no |
| 50 | [`6d7d1143`](https://github.com/tj/commander.js/commit/6d7d1143f1a681dae2116f216cf255212a6208f8) | Add publish workflow (#2710) | pass | 104/104 | **100.0%** | 0 | 4.6s | 4.8x | no |
