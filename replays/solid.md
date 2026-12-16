# solidjs/solid (50 Real Consecutive PRs)

Upstream: https://github.com/solidjs/solid  
Base commit: `625b7abb` (850 test units, full baseline: `628.0s`)

## Highlighted Terminal Replays

### PR #5: `7d4f466f` (99.9% skipped)

Commit: [7d4f466f](https://github.com/solidjs/solid/commit/7d4f466f15c8993ee4c52c05aa06ddc5dbb4dc6d) fix(web): run JSX type formatting on Windows (#5305)

```text
$ git checkout -b pr-5 7d4f466f
$ land merge pr-5 --onto main
landed:  pr-5
tests:   850 carried, 1 ran / 851 total (99.9% skipped)
wall:    79.4s (full suite baseline: 628.0s, 7.9x faster)
```

### PR #33: `1e889604` (99.9% skipped)

Commit: [1e889604](https://github.com/solidjs/solid/commit/1e889604f8dbb779551201efe65f980b7f540e20) chore(size): re-record caps after the 2026-12-10 merge batch (#5388)

```text
$ git checkout -b pr-33 1e889604
$ land merge pr-33 --onto main
landed:  pr-33
tests:   860 carried, 1 ran / 861 total (99.9% skipped)
wall:    87.2s (full suite baseline: 628.0s, 7.2x faster)
```

### PR #21: `cc3575fb` (99.9% skipped)

Commit: [cc3575fb](https://github.com/solidjs/solid/commit/cc3575fbf6a4b40520d818a77adf7047487d471c) chore: add changeset for #5323 (#5348)

```text
$ git checkout -b pr-21 cc3575fb
$ land merge pr-21 --onto main
landed:  pr-21
tests:   855 carried, 1 ran / 856 total (99.9% skipped)
wall:    108.2s (full suite baseline: 628.0s, 5.8x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`6e69108a`](https://github.com/solidjs/solid/commit/6e69108a1832f41f08598496734bb29ba2dbf3db) | fix(web): keep a module script after a same-URL modulepreload du | pass | 788/850 | **92.7%** | 62 | 113.6s | 5.5x | no |
| 2 | [`0df6d198`](https://github.com/solidjs/solid/commit/0df6d19863a839198dead0f4e46c10099bc24514) | fix(web): render a spread defaultMuted on audio and video as mut | pass | 596/850 | **70.1%** | 254 | 106.3s | 5.9x | no |
| 3 | [`d92fc73f`](https://github.com/solidjs/solid/commit/d92fc73f26ef42da10c4d3b8555b7348b2cb659d) | fix(web): remove class map tokens named like Object.prototype me | pass | 501/850 | **58.9%** | 349 | 107.3s | 5.9x | no |
| 4 | [`97d54b0f`](https://github.com/solidjs/solid/commit/97d54b0f0d84ae860d57e5cb2d06cfcb5b6de461) | fix(web): a frame that fails before its shell answers :error and | pass | 562/851 | **66.0%** | 289 | 101.4s | 6.2x | no |
| 5 | [`7d4f466f`](https://github.com/solidjs/solid/commit/7d4f466f15c8993ee4c52c05aa06ddc5dbb4dc6d) | fix(web): run JSX type formatting on Windows (#5305) | pass | 850/851 | **99.9%** | 1 | 79.4s | 7.9x | no |
| 6 | [`a3676778`](https://github.com/solidjs/solid/commit/a3676778be571f51f3be45959ea55b9287dc2d06) | fix(signals): expand cleanup globs on Windows (#5306) | pass | 0/851 | **0.0%** | 851 | 625.1s | 1.0x | yes |
| 7 | [`6e6963b0`](https://github.com/solidjs/solid/commit/6e6963b09183def9cb17e2bb693b5c9ded3bec9c) | fix(web): guard `_$HY` when clearing the hydration event queue ( | pass | 355/852 | **41.7%** | 497 | 143.4s | 4.4x | no |
| 8 | [`5a729a9b`](https://github.com/solidjs/solid/commit/5a729a9b49ee295e76b8361aa952865c5df2196b) | fix(web): different server component arguments get different fra | pass | 127/853 | **14.9%** | 726 | 117.6s | 5.3x | no |
| 9 | [`185a5c2f`](https://github.com/solidjs/solid/commit/185a5c2fea6ef653c57f733035fe3982838ac95c) | fix(web): keep pending sibling boundaries and hold hydration for | pass | 314/854 | **36.8%** | 540 | 121.3s | 5.2x | no |
| 10 | [`cf3006cd`](https://github.com/solidjs/solid/commit/cf3006cda4c95a6b87f472a7afacebf4f0073f94) | fix(web): keep the Loading fallback when a post-shell failure ha | pass | 535/855 | **62.6%** | 320 | 115.0s | 5.5x | no |
| 11 | [`6181f4b2`](https://github.com/solidjs/solid/commit/6181f4b208e994531cf95dc9c2ca5fef3b29224a) | fix(signals): a second whole-list guess back to the truth's valu | pass | 54/855 | **6.3%** | 801 | 277.5s | 2.3x | no |
| 12 | [`a440e01b`](https://github.com/solidjs/solid/commit/a440e01b2d5e4b1d16cf94e594b88bcb937101e7) | fix(signals): a lowered Show over isPending no longer re-runs wi | pass | 47/856 | **5.5%** | 809 | 270.9s | 2.3x | no |
| 13 | [`e77da6fb`](https://github.com/solidjs/solid/commit/e77da6fb0805aa3725e2c8c36c5e3cc2472e31e3) | perf(web): search the head first when adopting head assets (#532 | pass | 354/856 | **41.4%** | 502 | 133.4s | 4.7x | no |
| 14 | [`e3bee610`](https://github.com/solidjs/solid/commit/e3bee610f24bfd627b19d2f317c1688e6eddb42e) | chore(deps-dev): bump terser from 5.49.0 to 5.51.3 (#5317) | pass | 0/856 | **0.0%** | 856 | 499.4s | 1.3x | yes |
| 15 | [`623a4f6b`](https://github.com/solidjs/solid/commit/623a4f6b2b618b999c126c120a9cf190a85caa84) | fix(web): send live and broadcast requests with cache: "no-store | pass | 813/856 | **95.0%** | 43 | 101.7s | 6.2x | no |
| 16 | [`56bca547`](https://github.com/solidjs/solid/commit/56bca547a997a97ecc5b1bbd11cc6e43d9796224) | fix(signals): a rejected declared reload no longer strands isPen | pass | 47/856 | **5.5%** | 809 | 124.1s | 5.1x | no |
| 17 | [`c70acfd0`](https://github.com/solidjs/solid/commit/c70acfd048d92f46cbaa12bfaae89726c6e9216a) | fix(compiler): preserve named form defaults in SSR spreads (#534 | pass | 0/856 | **0.0%** | 856 | 510.6s | 1.2x | no |
| 18 | [`0e29f371`](https://github.com/solidjs/solid/commit/0e29f3711b25e3db7ca8224f6ba56bf23848e6df) | fix(signals): wait for sibling registration in together reveals  | pass | 47/856 | **5.5%** | 809 | 159.8s | 3.9x | no |
| 19 | [`349a7bc6`](https://github.com/solidjs/solid/commit/349a7bc652d795d84593b3fa9bc5493875d07ec4) | fix(web): set rel=stylesheet before removing as when flipping pr | pass | 509/856 | **59.5%** | 347 | 118.3s | 5.3x | no |
| 20 | [`9dc8c2fa`](https://github.com/solidjs/solid/commit/9dc8c2fa3b86175eb38ff82ac691d252114ffa86) | compiler: expose the secondary passes to Rust hosts (#5345) | pass | 0/856 | **0.0%** | 856 | 527.2s | 1.2x | no |
| 21 | [`cc3575fb`](https://github.com/solidjs/solid/commit/cc3575fbf6a4b40520d818a77adf7047487d471c) | chore: add changeset for #5323 (#5348) | pass | 855/856 | **99.9%** | 1 | 108.2s | 5.8x | no |
| 22 | [`c6b68980`](https://github.com/solidjs/solid/commit/c6b68980dfd19825eb7e5a072a4fd91ce436ace1) | Version packages (#5217) | pass | 0/856 | **0.0%** | 856 | 623.5s | 1.0x | yes |
| 23 | [`f614c7a2`](https://github.com/solidjs/solid/commit/f614c7a26dd077c9b485dedf98ff7bc2adab25f4) | fix(web): only follow a shadow root's host in the delegated walk | pass | 354/857 | **41.3%** | 503 | 125.2s | 5.0x | no |
| 24 | [`0e792f74`](https://github.com/solidjs/solid/commit/0e792f7448d822cebfa1d5dd39fbd50b8d9e7fea) | fix(web): finish dev hydration when a pending boundary is remove | pass | 111/859 | **12.9%** | 748 | 119.4s | 5.3x | no |
| 25 | [`88fc9eba`](https://github.com/solidjs/solid/commit/88fc9eba87601cb302ea2326db25006a2bf2f2bb) | fix(signals): serve a woken settled memo to a strict read (#5307 | pass | 47/859 | **5.5%** | 812 | 295.9s | 2.1x | no |
| 26 | [`011d6eea`](https://github.com/solidjs/solid/commit/011d6eeaa55c37ad8069959abe1afa4a31a39bca) | fix(web): fail a streamed fragment whose async read rejects with | pass | 84/859 | **9.8%** | 775 | 182.7s | 3.4x | no |
| 27 | [`b9091d3c`](https://github.com/solidjs/solid/commit/b9091d3c43907a02af053e53af75596791dac56e) | fix(web): cancel a root's deferred render when it is disposed du | pass | 371/859 | **43.2%** | 488 | 262.5s | 2.4x | no |
| 28 | [`be3ef375`](https://github.com/solidjs/solid/commit/be3ef375478b76394242fd6738323c27a9f5d963) | docs: link server function references from installed packages (# | pass | 312/859 | **36.3%** | 547 | 184.9s | 3.4x | no |
| 29 | [`2ce9c604`](https://github.com/solidjs/solid/commit/2ce9c60497b47e00890dcba39da586d49c460162) | fix(signals): exclude reconcile() writes from IMMUTABLE_UPDATE_I | pass | 47/859 | **5.5%** | 812 | 365.1s | 1.7x | no |
| 30 | [`195d110d`](https://github.com/solidjs/solid/commit/195d110d621f5255d5f7fd14ec17e7e2df96ef8c) | fix(web): 初始化嵌入渲染的水合记录 (#5359) | pass | 571/860 | **66.4%** | 289 | 345.1s | 1.8x | no |
| 31 | [`7b1137d8`](https://github.com/solidjs/solid/commit/7b1137d8c77f83ed1dc704c10a2908ed830d8ede) | fix(web): replay hydration events after an earlier root is remov | pass | 358/861 | **41.6%** | 503 | 244.8s | 2.6x | no |
| 32 | [`9c6d07c0`](https://github.com/solidjs/solid/commit/9c6d07c061138a875aaab9aae42e2cc7ce6c41ff) | fix(web): apply a hydrated empty select's bound value once optio | pass | 506/861 | **58.8%** | 355 | 147.0s | 4.3x | no |
| 33 | [`1e889604`](https://github.com/solidjs/solid/commit/1e889604f8dbb779551201efe65f980b7f540e20) | chore(size): re-record caps after the 2026-12-10 merge batch (#5 | pass | 860/861 | **99.9%** | 1 | 87.2s | 7.2x | no |
| 34 | [`efa85a18`](https://github.com/solidjs/solid/commit/efa85a18466c3de5390db60daea372974fa20dae) | fix: reconcile's callback returns nothing on client and server ( | pass | 46/861 | **5.3%** | 815 | 391.1s | 1.6x | no |
| 35 | [`58d18888`](https://github.com/solidjs/solid/commit/58d18888531bd0ce1edc2cd1c3ae6566a249f910) | fix(solid): resolve lazy exports per wrapper during SSR (#5386) | pass | 836/861 | **97.1%** | 25 | 214.7s | 2.9x | no |
| 36 | [`a20f92a0`](https://github.com/solidjs/solid/commit/a20f92a02f6a3d02d683537784d6bed46ac97d89) | fix(compiler): render falsy hydratable SSR textContent values as | pass | 0/862 | **0.0%** | 862 | 664.4s | 0.9x | no |
| 37 | [`2633c18d`](https://github.com/solidjs/solid/commit/2633c18d368a9b2431d8f95cd7a9ef24da335490) | perf(web): detect root back-references early in the SSR border w | pass | 526/862 | **61.0%** | 336 | 150.6s | 4.2x | no |
| 38 | [`e170ebe5`](https://github.com/solidjs/solid/commit/e170ebe5b758e33f62c6e3e427991257dbccbb97) | perf(signals): read store keys directly when enumerating omit vi | pass | 47/862 | **5.5%** | 815 | 261.0s | 2.4x | no |
| 39 | [`089b2ee0`](https://github.com/solidjs/solid/commit/089b2ee0eef810d32656357baf3b21e04377a3d0) | fix(signals): skip comparator before the first successful memo v | pass | 47/862 | **5.5%** | 815 | 386.9s | 1.6x | no |
| 40 | [`e8cf2807`](https://github.com/solidjs/solid/commit/e8cf28070c3a6b9b1d9d9972ad6d30c4283c0c51) | perf(compiler): compute the sibling facts of an element's childr | pass | 0/862 | **0.0%** | 862 | 494.4s | 1.3x | no |
| 41 | [`2fc31b02`](https://github.com/solidjs/solid/commit/2fc31b02008abba7db0f8dda0b4138fbd928f82a) | fix(signals): let onSettled writes land beside a fresh Loading b | pass | 44/864 | **5.1%** | 820 | 286.5s | 2.2x | no |
| 42 | [`fa884d4e`](https://github.com/solidjs/solid/commit/fa884d4e92553af12441d070484b72f7824985c6) | fix(web): warn in dev when hydrate() finds nothing hydratable (# | fail | 0/0 | **0.0%** | 0 | 4.1s | 153.9x | no |
| 43 | [`9e934445`](https://github.com/solidjs/solid/commit/9e934445077a469b67ceb5eaf5c6bb71da95ccdc) | fix(web): end the render when a piped Node writable closes; aban | pass | 321/865 | **37.1%** | 544 | 133.6s | 4.7x | no |
| 44 | [`ef969a3f`](https://github.com/solidjs/solid/commit/ef969a3fe62079ec8b40de210d389584fb7be2bb) | fix(web): onHead delivers the useHead title as a literal <title> | pass | 217/866 | **25.1%** | 649 | 152.5s | 4.1x | no |
| 45 | [`391337d0`](https://github.com/solidjs/solid/commit/391337d0101d882e0b28e556ece9a657d0fa7f5a) | fix(web): admit https Origin when request URL is http behind TLS | pass | 731/866 | **84.4%** | 135 | 94.7s | 6.6x | no |
| 46 | [`8f82fa22`](https://github.com/solidjs/solid/commit/8f82fa225a8d66ec66c1052dfd43b8f60a5856ff) | fix(signals): enumerate keys a store adds in Reflect.ownKeys ord | fail | 0/0 | **0.0%** | 0 | 4.4s | 143.0x | no |
| 47 | [`abfb0f53`](https://github.com/solidjs/solid/commit/abfb0f5387c0e73bca021323facbc3c05e50f86c) | fix(signals): treat negative repeat count as empty (#5408) | pass | 55/866 | **6.4%** | 811 | 292.3s | 2.1x | no |
| 48 | [`6bc5450c`](https://github.com/solidjs/solid/commit/6bc5450c9b10d2ad1b1634cc1d3573d1f53e8307) | fix(web): omit non-finite maxAge and invalid expires in serializ | pass | 438/866 | **50.6%** | 428 | 233.8s | 2.7x | no |
| 49 | [`cbfb554f`](https://github.com/solidjs/solid/commit/cbfb554f995c54fa00c498dd08c436780712a1fd) | fix(solid): guard DEVCOMP assignment on non-extensible component | pass | 346/866 | **40.0%** | 520 | 129.7s | 4.8x | no |
| 50 | [`408c3538`](https://github.com/solidjs/solid/commit/408c35380adc44ceb0aad7fa011ab8421b040be6) | fix(web): keep a pending boundary's server nodes through a clien | pass | 359/866 | **41.5%** | 507 | 144.6s | 4.3x | no |
