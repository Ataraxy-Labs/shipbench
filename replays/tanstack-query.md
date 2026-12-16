# TanStack/query (50 Real Consecutive PRs)

Upstream: https://github.com/TanStack/query  
Base commit: `9cd0abcf` (190 test units, full baseline: `314.3s`)

## Highlighted Terminal Replays

### PR #36: `cdd810d2` (99.5% skipped)

Commit: [cdd810d2](https://github.com/TanStack/query/commit/cdd810d2c6d4a9267dd053733b98ae0eb53730ac) test(query-async-storage-persister/asyncThrottle): assert 'onError' with a spy instead of a swallowed 'expect' (#12796)

```text
$ git checkout -b pr-36 cdd810d2
$ land merge pr-36 --onto main
landed:  pr-36
tests:   189 carried, 1 ran / 190 total (99.5% skipped)
wall:    14.4s (full suite baseline: 314.3s, 21.9x faster)
```

### PR #14: `7e151a7c` (99.5% skipped)

Commit: [7e151a7c](https://github.com/TanStack/query/commit/7e151a7c1bd011481b241a5b4fb2434b30ddd6e7) test(query-core/infiniteQueryBehavior): restore exact 'toHaveBeenNthCalledWith' assertions for the 'queryFn' context (#1

```text
$ git checkout -b pr-14 7e151a7c
$ land merge pr-14 --onto main
landed:  pr-14
tests:   189 carried, 1 ran / 190 total (99.5% skipped)
wall:    47.7s (full suite baseline: 314.3s, 6.6x faster)
```

### PR #47: `f77b5c25` (99.5% skipped)

Commit: [f77b5c25](https://github.com/TanStack/query/commit/f77b5c25f989d9793b36a26090b87373feefd2bf) fix(svelte-query-devtools): skip creating and mounting the devtools when destroyed before '@tanstack/query-devtools' loa

```text
$ git checkout -b pr-47 f77b5c25
$ land merge pr-47 --onto main
landed:  pr-47
tests:   189 carried, 1 ran / 190 total (99.5% skipped)
wall:    57.0s (full suite baseline: 314.3s, 5.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`0d7eed6c`](https://github.com/TanStack/query/commit/0d7eed6c677ea03e1f73eeca003837e1e6f4d95d) | docs(framework/angular/guides): add the 'polling' guide (#12692) | pass | 190/190 | **100.0%** | 0 | 66.5s | 4.7x | no |
| 2 | [`115fdefa`](https://github.com/TanStack/query/commit/115fdefa198170f696b6d040469b7d25ac751906) | chore(knip): rename 'knip.ts' to 'knip.config.ts' to match the o | pass | 0/190 | **0.0%** | 190 | 44.3s | 7.1x | yes |
| 3 | [`7e97304c`](https://github.com/TanStack/query/commit/7e97304c0d719e8a5b45816adf1ca21b7b752d6d) | chore(oxlint.config): update 'oxlint' to v1.95.0 and replace 'vi | pass | 0/190 | **0.0%** | 190 | 345.9s | 0.9x | yes |
| 4 | [`18b1aded`](https://github.com/TanStack/query/commit/18b1aded329058c074cda6b1c1a08aba73fdc914) | fix(query-devtools): wrap query cache clear in 'batch' to update | pass | 188/190 | **98.9%** | 2 | 16.9s | 18.6x | no |
| 5 | [`bee5eb04`](https://github.com/TanStack/query/commit/bee5eb04c355f623b8b66986cf4eace737567249) | fix(query-core/queriesObserver): notify listeners when a query w | pass | 30/190 | **15.8%** | 160 | 44.2s | 7.1x | no |
| 6 | [`635aad6a`](https://github.com/TanStack/query/commit/635aad6a95b08dffc91ba1973c043b219f085cd6) | ci: apply automated fixes | pass | 190/190 | **100.0%** | 0 | 8.2s | 38.4x | no |
| 7 | [`e7916a9e`](https://github.com/TanStack/query/commit/e7916a9e2eb695531fe3aa7bc9983e3bc734889a) | chore(*): replace the 'eslint-plugin-react-hooks' JS plugin with | pass | 0/190 | **0.0%** | 190 | 293.1s | 1.1x | yes |
| 8 | [`72bd5125`](https://github.com/TanStack/query/commit/72bd5125b12707d4d1061ec06c66fb4576f2e08e) | fix(query-devtools): coalesce query and mutation cache events pe | pass | 188/190 | **98.9%** | 2 | 19.9s | 15.8x | no |
| 9 | [`e16fe486`](https://github.com/TanStack/query/commit/e16fe4866992956638f819886b55c1dda30a96f5) | test(angular-query/inject-query): move type assertions from the  | pass | 169/190 | **88.9%** | 21 | 41.2s | 7.6x | no |
| 10 | [`5fb7cb7e`](https://github.com/TanStack/query/commit/5fb7cb7ee51b6356736cdaa7638036a352f0cf06) | test(*): start test titles with 'should' (#12730) | pass | 164/190 | **86.3%** | 26 | 43.4s | 7.3x | no |
| 11 | [`853e2667`](https://github.com/TanStack/query/commit/853e2667d39b878e69938d4c65fd4947255ede90) | test(angular-query/inject-query): restore test for 'enabled' sig | pass | 169/190 | **88.9%** | 21 | 38.6s | 8.1x | no |
| 12 | [`06f545d8`](https://github.com/TanStack/query/commit/06f545d8ee7d52b250222dd91d29d01a9953faec) | test(angular-query): restore 'injectInfiniteQuery' first-fetch e | pass | 169/190 | **88.9%** | 21 | 39.8s | 7.9x | no |
| 13 | [`0e19d4a9`](https://github.com/TanStack/query/commit/0e19d4a90ec13cee1f41d5356d72365fdca4f4ff) | test(angular-query/inject-queries): restore the exact result typ | pass | 169/190 | **88.9%** | 21 | 37.4s | 8.4x | no |
| 14 | [`7e151a7c`](https://github.com/TanStack/query/commit/7e151a7c1bd011481b241a5b4fb2434b30ddd6e7) | test(query-core/infiniteQueryBehavior): restore exact 'toHaveBee | pass | 189/190 | **99.5%** | 1 | 47.7s | 6.6x | no |
| 15 | [`331f45a2`](https://github.com/TanStack/query/commit/331f45a2dedc8d9ba3661e86bacf86cf518facee) | fix(query-core): skip observerOptionsUpdated on MutationObserver | pass | 41/190 | **21.6%** | 149 | 113.3s | 2.8x | no |
| 16 | [`d36ae98f`](https://github.com/TanStack/query/commit/d36ae98f2081f38540f7dcb2e8782ae4bcee5623) | fix(query-persist-client-core): use setTimeout instead of notify | pass | 177/190 | **93.2%** | 13 | 18.9s | 16.6x | no |
| 17 | [`f5df4ac0`](https://github.com/TanStack/query/commit/f5df4ac0ad1b67248765b8eb181aa78818e04417) | test(*): replace loose assertions with exact values, call counts | pass | 154/190 | **81.1%** | 36 | 65.5s | 4.8x | no |
| 18 | [`c7a77c62`](https://github.com/TanStack/query/commit/c7a77c62393d1287326cf2302443094d02805453) | perf: Coalesce cache snapshot reads (#12757) | pass | 20/190 | **10.5%** | 170 | 42.8s | 7.3x | no |
| 19 | [`705e16d2`](https://github.com/TanStack/query/commit/705e16d2ee2b7c5acaf59139562ac2ec01b32e91) | ci: Version Packages (#12701) | pass | 0/190 | **0.0%** | 190 | 299.8s | 1.0x | yes |
| 20 | [`667c880c`](https://github.com/TanStack/query/commit/667c880c3e8ef756c2eed0dcbf1aaffee7d08aaf) | test(*): assert forwarded 'QueryClient' instances by reference i | pass | 181/190 | **95.3%** | 9 | 26.7s | 11.8x | no |
| 21 | [`aece6c59`](https://github.com/TanStack/query/commit/aece6c591563f2eccda3e5f40d9dad8e2328832c) | chore(zizmor) version actions with changesets (#12732) | pass | 190/190 | **100.0%** | 0 | 14.5s | 21.7x | no |
| 22 | [`2b7c9a58`](https://github.com/TanStack/query/commit/2b7c9a586706725162c31417b65bbb5e8f9719cd) | chore: measure the typical React Query bundle size (#12768) | pass | 190/190 | **100.0%** | 0 | 5.2s | 60.3x | no |
| 23 | [`081b78a2`](https://github.com/TanStack/query/commit/081b78a23cb70f63854c7cab9804407efc2306ff) | chore(oxlint): use native Vitest beforeEach padding rule (#12754 | pass | 0/190 | **0.0%** | 190 | 298.1s | 1.1x | yes |
| 24 | [`47bd4ff8`](https://github.com/TanStack/query/commit/47bd4ff83923968eedd5fce84d7a88469d9ce9af) | chore(oxlint.config): use native beforeEach padding for Vitest t | pass | 134/190 | **70.5%** | 56 | 42.0s | 7.5x | no |
| 25 | [`e515fb8e`](https://github.com/TanStack/query/commit/e515fb8e16356d9718139b96930483b2bcb409be) | chore(oxlint.config): switch remaining padding and 15 jsdoc rule | pass | 134/190 | **70.5%** | 56 | 42.1s | 7.5x | no |
| 26 | [`bdfe4845`](https://github.com/TanStack/query/commit/bdfe484520855482daec22e94b23afebe40ba84c) | chore(oxlint.config): restore 'jsdoc-js/no-defaults' since nativ | pass | 134/190 | **70.5%** | 56 | 38.9s | 8.1x | no |
| 27 | [`19618631`](https://github.com/TanStack/query/commit/196186315e6df976e4e4b532b9598372faab8f09) | fix(query-core): accept object literals for nullable query data  | pass | 26/190 | **13.7%** | 164 | 43.1s | 7.3x | no |
| 28 | [`189cf6b3`](https://github.com/TanStack/query/commit/189cf6b3bedb7f243ffe9118604a13dd1efd09f1) | ci: apply automated fixes | pass | 190/190 | **100.0%** | 0 | 9.1s | 34.5x | no |
| 29 | [`d03679b8`](https://github.com/TanStack/query/commit/d03679b8f634106d013b7ebafcfaaa44116a8667) | ci: Version Packages (#12780) | pass | 0/190 | **0.0%** | 190 | 339.1s | 0.9x | yes |
| 30 | [`ff9d9f96`](https://github.com/TanStack/query/commit/ff9d9f96dd6b5ea2605d26b087a55d602823f003) | fix(query-core): schedule snapshot notifications with notifyMana | pass | 30/190 | **15.8%** | 160 | 48.4s | 6.5x | no |
| 31 | [`96e2e6e9`](https://github.com/TanStack/query/commit/96e2e6e9227721f64ec1bfbb234c5cabbf47fe28) | ci: Version Packages (#12791) | pass | 0/190 | **0.0%** | 190 | 317.6s | 1.0x | yes |
| 32 | [`05996272`](https://github.com/TanStack/query/commit/05996272d0219970dc117ad8076aea13db54e2f1) | chore(nx.json): run 'test:types' after the project's own 'build' | pass | 0/190 | **0.0%** | 190 | 315.9s | 1.0x | yes |
| 33 | [`891066f5`](https://github.com/TanStack/query/commit/891066f5bbd6f15fdd44a7899c23efef15842871) | chore(oxlint): disallow focused Vitest tests in the shared confi | pass | 134/190 | **70.5%** | 56 | 42.3s | 7.4x | no |
| 34 | [`e5e5f4d8`](https://github.com/TanStack/query/commit/e5e5f4d807f3a1c47924ad8fc2afa9c0d8207881) | chore(oxlint.config): update 'oxlint' to v1.97.0 and switch 6 js | pass | 0/190 | **0.0%** | 190 | 284.8s | 1.1x | yes |
| 35 | [`d817e18a`](https://github.com/TanStack/query/commit/d817e18a7801a004b945f9d1747184920cfa5443) | chore(oxlint.config): port 'no-undef' and 'react/require-render- | pass | 134/190 | **70.5%** | 56 | 86.3s | 3.6x | no |
| 36 | [`cdd810d2`](https://github.com/TanStack/query/commit/cdd810d2c6d4a9267dd053733b98ae0eb53730ac) | test(query-async-storage-persister/asyncThrottle): assert 'onErr | pass | 189/190 | **99.5%** | 1 | 14.4s | 21.9x | no |
| 37 | [`aa87b5a2`](https://github.com/TanStack/query/commit/aa87b5a233f67ca7fc5ee1ffcbc4e2bbec603868) | test(*): add 'toHaveBeenCalledTimes' where a spy is asserted as  | pass | 186/190 | **97.9%** | 4 | 14.1s | 22.3x | no |
| 38 | [`dae09e45`](https://github.com/TanStack/query/commit/dae09e45d51c40a6c95d4e2f91637a1122b6ccdd) | test(*): assert values by reference instead of 'expect.any' (#12 | pass | 185/190 | **97.4%** | 5 | 21.1s | 14.9x | no |
| 39 | [`4ef9bba2`](https://github.com/TanStack/query/commit/4ef9bba21add2f0211e3b34af0ba4d311a08fd08) | test(*-query-devtools): assert the 'mount' target in solid, vue  | pass | 187/190 | **98.4%** | 3 | 16.4s | 19.1x | no |
| 40 | [`57aa5545`](https://github.com/TanStack/query/commit/57aa55454629cf19508cf91aacb3f8e6408412fe) | test(*): assert 'mount', 'unmount' and 'close' calls in devtools | pass | 187/190 | **98.4%** | 3 | 115.8s | 2.7x | no |
| 41 | [`95d6c5ed`](https://github.com/TanStack/query/commit/95d6c5ed5ab0ba2971ab92848be6669d148cdd3e) | fix(query-devtools): apply query details actions and data explor | pass | 188/190 | **98.9%** | 2 | 16.9s | 18.6x | no |
| 42 | [`52ac2e58`](https://github.com/TanStack/query/commit/52ac2e58b23ee4c81fbf1eb349770f6ce6805cd1) | fix({solid,svelte}-query-devtools): forward 'client' prop change | pass | 187/190 | **98.4%** | 3 | 102.7s | 3.1x | no |
| 43 | [`92d70a95`](https://github.com/TanStack/query/commit/92d70a956173c66bb23379e2b769e41b260b95a1) | fix(vue-query-devtools): fall back to the context 'QueryClient'  | pass | 188/190 | **98.9%** | 2 | 113.2s | 2.8x | no |
| 44 | [`46941055`](https://github.com/TanStack/query/commit/4694105592e18ec96307e73e90f49e90f491aea3) | refactor(preact-query/utils): remove unused 'useSyncExternalStor | pass | 165/190 | **86.8%** | 25 | 121.0s | 2.6x | no |
| 45 | [`fa0f5a98`](https://github.com/TanStack/query/commit/fa0f5a9896ee1c25fa0a8e0f02d10743dea292cb) | test({react,preact,angular}-query-devtools): add tests for falli | pass | 186/190 | **97.9%** | 4 | 17.5s | 18.0x | no |
| 46 | [`56db3b87`](https://github.com/TanStack/query/commit/56db3b870cb63519e3adb17dadbdaeba9bbe2ebb) | chore(package.json): update 'oxfmt' to v0.82.0 (#12698) | pass | 0/190 | **0.0%** | 190 | 277.4s | 1.1x | yes |
| 47 | [`f77b5c25`](https://github.com/TanStack/query/commit/f77b5c25f989d9793b36a26090b87373feefd2bf) | fix(svelte-query-devtools): skip creating and mounting the devto | pass | 189/190 | **99.5%** | 1 | 57.0s | 5.5x | no |
| 48 | [`8ad86406`](https://github.com/TanStack/query/commit/8ad8640617b67ecc0b7a4786683dbc9bf31c2d94) | fix({react,preact,solid}-query-devtools): fall back to the defau | pass | 184/190 | **96.8%** | 6 | 18.7s | 16.8x | no |
| 49 | [`750e7b31`](https://github.com/TanStack/query/commit/750e7b3168be8a943eac41f1ebe44e19b860567f) | test({react,preact,solid}-query-devtools): add tests for forward | pass | 185/190 | **97.4%** | 5 | 15.1s | 20.8x | no |
| 50 | [`d6d7b711`](https://github.com/TanStack/query/commit/d6d7b71140662bfc6e9f5c7ea75028a6e55f4f92) | test(vue-query-devtools/devtoolsPanel): add tests for forwarding | pass | 188/191 | **98.4%** | 3 | 20.1s | 15.7x | no |
