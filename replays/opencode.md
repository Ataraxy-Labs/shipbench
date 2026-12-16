# anomalyco/opencode (50 Real Consecutive PRs)

Upstream: https://github.com/anomalyco/opencode  
Base commit: `1a158cd9` (931 test units, full baseline: `273.2s`)

## Highlighted Terminal Replays

### PR #12: `727d613f` (90.1% skipped)

Commit: [727d613f](https://github.com/anomalyco/opencode/commit/727d613f7c15ef769b86784cfae5baac6c74a75d) refactor(ai-rs): remove dead code and gate feature-only internals (#70241)

```text
$ git checkout -b pr-12 727d613f
$ land merge pr-12 --onto main
landed:  pr-12
tests:   839 carried, 92 ran / 931 total (90.1% skipped)
wall:    91.3s (full suite baseline: 273.2s, 3.0x faster)
```

### PR #41: `44338bd4` (90.0% skipped)

Commit: [44338bd4](https://github.com/anomalyco/opencode/commit/44338bd4487e4ac61694d669d70398fc34074d15) ci(ai): run a lighter CI on catalog refresh PRs (#70296)

```text
$ git checkout -b pr-41 44338bd4
$ land merge pr-41 --onto main
landed:  pr-41
tests:   839 carried, 93 ran / 932 total (90.0% skipped)
wall:    75.8s (full suite baseline: 273.2s, 3.6x faster)
```

### PR #42: `6e3381f2` (90.0% skipped)

Commit: [6e3381f2](https://github.com/anomalyco/opencode/commit/6e3381f210234778d6e0a339b9dc78746cc9bf57) fix(site): skip the docs view transition when leaving /docs (#70331)

```text
$ git checkout -b pr-42 6e3381f2
$ land merge pr-42 --onto main
landed:  pr-42
tests:   839 carried, 93 ran / 932 total (90.0% skipped)
wall:    78.6s (full suite baseline: 273.2s, 3.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`0145b9a9`](https://github.com/anomalyco/opencode/commit/0145b9a97133675b0e43acc9816846a96f254597) | feat(ai): send audio input on OpenAI Responses (#70188) | pass | 502/931 | **53.9%** | 429 | 134.5s | 2.0x | no |
| 2 | [`f4ea3f35`](https://github.com/anomalyco/opencode/commit/f4ea3f357b6ce2751c09f0cc4866747ab35a16e6) | fix(ai): forward body and HTTP query params on media prepare upl | pass | 316/931 | **33.9%** | 615 | 114.5s | 2.4x | no |
| 3 | [`70779bdc`](https://github.com/anomalyco/opencode/commit/70779bdcf4c6d3011536994f70db44e02aeb1d5a) | fix(ai-rs): set MSRV rust-version to 1.88 for let-chains (#70160 | pass | 836/931 | **89.8%** | 95 | 92.6s | 3.0x | yes |
| 4 | [`df5134bd`](https://github.com/anomalyco/opencode/commit/df5134bd551fb7c618f33b00abd51756d5320035) | fix(core): compress and decompress REPL snapshots off the main t | pass | 415/931 | **44.6%** | 516 | 188.7s | 1.4x | yes |
| 5 | [`4e1f6a88`](https://github.com/anomalyco/opencode/commit/4e1f6a887fd94444f66c8b748f5d4f3fee549d4e) | refactor(ai): derive Cohere known events and make addUsage exhau | pass | 316/931 | **33.9%** | 615 | 111.8s | 2.4x | no |
| 6 | [`8d978f58`](https://github.com/anomalyco/opencode/commit/8d978f58c2c1cd28d42c056bbb5ff019dc4ac982) | refactor(ai-rs): remove dead native_keys and native_field lists  | pass | 837/931 | **89.9%** | 94 | 81.8s | 3.3x | no |
| 7 | [`3db2609c`](https://github.com/anomalyco/opencode/commit/3db2609c0ae54ce8df5301ec43bc7d99aa80d17a) | fix(core): keep the saved REPL when one of its blobs can't be re | pass | 638/931 | **68.5%** | 293 | 61.1s | 4.5x | no |
| 8 | [`b2bee70c`](https://github.com/anomalyco/opencode/commit/b2bee70c239c6e6a38ec3c4f8fe09f5d16a661d0) | docs(ai): update changelogs for launch (#70240) | pass | 837/931 | **89.9%** | 94 | 206.6s | 1.3x | no |
| 9 | [`130bb4bd`](https://github.com/anomalyco/opencode/commit/130bb4bd68bc340e931b4c37aa14ddea1d15a98b) | fix(site): publish the theme schemas at the URLs themes name (#6 | pass | 827/931 | **88.8%** | 104 | 254.6s | 1.1x | yes |
| 10 | [`1fecea40`](https://github.com/anomalyco/opencode/commit/1fecea40225fc9fb5914f07e96e275ecaf9103e8) | fix(desktop): give the macOS main executable its own LC_UUID (#6 | pass | 765/931 | **82.2%** | 166 | 148.0s | 1.8x | no |
| 11 | [`eb1a7045`](https://github.com/anomalyco/opencode/commit/eb1a704506a34d95435bc27edcf5cd1511358ac2) | feat(ai): move Muse tool-result audio to a user message (#70234) | pass | 656/931 | **70.5%** | 275 | 89.0s | 3.1x | no |
| 12 | [`727d613f`](https://github.com/anomalyco/opencode/commit/727d613f7c15ef769b86784cfae5baac6c74a75d) | refactor(ai-rs): remove dead code and gate feature-only internal | pass | 839/931 | **90.1%** | 92 | 91.3s | 3.0x | no |
| 13 | [`2bc2d04e`](https://github.com/anomalyco/opencode/commit/2bc2d04ec409231e85474f284e1fd5abaecbd895) | chore(process-daemon): release 0.6.1 (#70245) | pass | 839/931 | **90.1%** | 92 | 80.7s | 3.4x | yes |
| 14 | [`721af07d`](https://github.com/anomalyco/opencode/commit/721af07d7eb96ad1d3359764074401a3c510165a) | fix(core): refuse child sessions in a deleted parent folder (#70 | pass | 562/931 | **60.4%** | 369 | 93.3s | 2.9x | no |
| 15 | [`933a2e31`](https://github.com/anomalyco/opencode/commit/933a2e313f92eb607d6c8bc4b294f20fe7b91a0f) | fix(ai): unwrap array-wrapped Google error bodies (#70259) | pass | 313/931 | **33.6%** | 618 | 96.7s | 2.8x | no |
| 16 | [`0cbe785f`](https://github.com/anomalyco/opencode/commit/0cbe785f4f5087778389265cac782475df9a18fb) | chore(core): refresh models.dev snapshot (#70239) | pass | 726/931 | **78.0%** | 205 | 99.4s | 2.7x | no |
| 17 | [`776e530c`](https://github.com/anomalyco/opencode/commit/776e530c29ba074bcce9f35e903f28a7b59b9ef1) | fix(ai-rs): unwrap array-wrapped Google error bodies (#70258) | pass | 836/931 | **89.8%** | 95 | 83.3s | 3.3x | no |
| 18 | [`cce5bbb7`](https://github.com/anomalyco/opencode/commit/cce5bbb7694a3f99356f95cd7f6e2ea7c3f8f2d2) | fix(core): don't let malformed models.dev pricing crash catalog  | pass | 727/931 | **78.1%** | 204 | 86.6s | 3.2x | no |
| 19 | [`39900f49`](https://github.com/anomalyco/opencode/commit/39900f49edc26738bf0d2f89ce9e32bdbf1cfc51) | chore: bump @opencode/pty to 0.6.1 (#70256) | pass | 24/931 | **2.6%** | 907 | 240.7s | 1.1x | yes |
| 20 | [`63b3fa09`](https://github.com/anomalyco/opencode/commit/63b3fa093b022cc16b9ed0d528ee56633c84e0fd) | docs(ai-rs): date the 0.1.0 changelog entry (#70269) | pass | 836/931 | **89.8%** | 95 | 63.4s | 4.3x | no |
| 21 | [`74caeeb1`](https://github.com/anomalyco/opencode/commit/74caeeb1f1b4e1f784161ce09dd6c4f843ae1264) | feat(ai): support OpenAI's video_read tool (#70277) | pass | 614/932 | **65.9%** | 318 | 165.7s | 1.6x | no |
| 22 | [`7a5e6ab1`](https://github.com/anomalyco/opencode/commit/7a5e6ab1ac1a3465e77ffca05d25bc5725ff2a48) | chore(ai-rs): pin tear-pbt to a fixed commit (#70280) | pass | 839/932 | **90.0%** | 93 | 100.3s | 2.7x | yes |
| 23 | [`0530f796`](https://github.com/anomalyco/opencode/commit/0530f79670873085504d043f068d3cab5b2133ce) | fix(core): recover from a corrupt cached models.dev catalog (#70 | pass | 532/932 | **57.1%** | 400 | 186.8s | 1.5x | no |
| 24 | [`c45f9fc6`](https://github.com/anomalyco/opencode/commit/c45f9fc67cbd73ce30e68cd3e6ffa8ccd9f8e8d6) | fix(ai-rs): include root .gitignore in the publish job's sparse  | pass | 837/932 | **89.8%** | 95 | 100.1s | 2.7x | no |
| 25 | [`6fa486bf`](https://github.com/anomalyco/opencode/commit/6fa486bf67c11209a03037a067bab51069af8e43) | fix(ai-rs): ship the MIT license file in the crate (#70285) | pass | 837/932 | **89.8%** | 95 | 65.4s | 4.2x | no |
| 26 | [`fc84643a`](https://github.com/anomalyco/opencode/commit/fc84643a8af6b9370e703e8787a99958b0fa59fd) | docs(ai-rs): make README quick-start snippets compile as written | pass | 838/932 | **89.9%** | 94 | 94.4s | 2.9x | no |
| 27 | [`f47ea316`](https://github.com/anomalyco/opencode/commit/f47ea316e981dfc4f3952524df40bd12f6b11366) | chore(ai-rs): release 0.1.1 (#70288) | pass | 838/932 | **89.9%** | 94 | 87.2s | 3.1x | yes |
| 28 | [`233559e0`](https://github.com/anomalyco/opencode/commit/233559e0a0e14243f794a4e1dacb51c4b49482ef) | docs(console): add DeepSeek V4.1 Flash Fast to Go (#70292) | pass | 839/932 | **90.0%** | 93 | 87.3s | 3.1x | no |
| 29 | [`d8e8b2ce`](https://github.com/anomalyco/opencode/commit/d8e8b2ce54e447dd33f31e06783966b7d482d9bd) | chore(ai): generate the Rust catalog copies with the TS catalog  | pass | 310/932 | **33.3%** | 622 | 184.3s | 1.5x | yes |
| 30 | [`b42c3f01`](https://github.com/anomalyco/opencode/commit/b42c3f01157be41c53ce9ef3650b153e5ba1c0b2) | fix(core): cap the shell tool's foreground wait at 10 minutes (# | pass | 806/932 | **86.5%** | 126 | 99.0s | 2.8x | no |
| 31 | [`7dfd486f`](https://github.com/anomalyco/opencode/commit/7dfd486f9b67ed75412aeb3cef82862217ca37d4) | ci(ai-rs): run the Rust check when TS catalogs change (#70290) | pass | 838/932 | **89.9%** | 94 | 87.1s | 3.1x | no |
| 32 | [`34a12906`](https://github.com/anomalyco/opencode/commit/34a129067e1b52a27da828d82765c9a88853fbcf) | ci(ai): open a daily models.dev catalog refresh PR (#70293) | pass | 838/932 | **89.9%** | 94 | 103.4s | 2.6x | no |
| 33 | [`39019dbc`](https://github.com/anomalyco/opencode/commit/39019dbcf1f75a28fab8d47a5f26e2684a61b5c2) | fix(ai-rs): send Content-Length: 0 on bodiless POST requests (#7 | pass | 839/932 | **90.0%** | 93 | 82.9s | 3.3x | no |
| 34 | [`d9d9b72a`](https://github.com/anomalyco/opencode/commit/d9d9b72acb4ddef168a34a2b8926eb53744d532c) | fix(ai): cancel queued generation on abort (#70298) | pass | 556/932 | **59.7%** | 376 | 136.0s | 2.0x | no |
| 35 | [`a69d02da`](https://github.com/anomalyco/opencode/commit/a69d02dacf9604a2a3ecfbcf35e87457ab3b62a0) | fix(core): don't retry image generations that start paid backgro | pass | 727/932 | **78.0%** | 205 | 126.6s | 2.2x | no |
| 36 | [`62672f02`](https://github.com/anomalyco/opencode/commit/62672f02effe8a20358777fed90f792e01481b59) | fix(core): save generated images with the extension of their MIM | pass | 809/932 | **86.8%** | 123 | 82.5s | 3.3x | no |
| 37 | [`d994f562`](https://github.com/anomalyco/opencode/commit/d994f562a606aa5c317a6c9039cfd2f869b3f935) | fix(ai-rs): cancel queued generation when poll is dropped (#7030 | pass | 838/932 | **89.9%** | 94 | 99.0s | 2.8x | no |
| 38 | [`7acda5d2`](https://github.com/anomalyco/opencode/commit/7acda5d200d2d884772886adc98ccba9ad0ae7e0) | fix(core): list every saved image format in the generate_image j | pass | 809/932 | **86.8%** | 123 | 87.5s | 3.1x | no |
| 39 | [`e7832c4b`](https://github.com/anomalyco/opencode/commit/e7832c4b9e3b9538e07041e161eaaf35ec524028) | test(core): await first HTTP request before advancing TestClock  | pass | 836/932 | **89.7%** | 96 | 85.4s | 3.2x | no |
| 40 | [`941bcbe3`](https://github.com/anomalyco/opencode/commit/941bcbe34bb3022d0887ae3a38fdd7d1d73ef759) | fix(core): don't retry transcriptions that start paid background | pass | 727/932 | **78.0%** | 205 | 95.6s | 2.9x | no |
| 41 | [`44338bd4`](https://github.com/anomalyco/opencode/commit/44338bd4487e4ac61694d669d70398fc34074d15) | ci(ai): run a lighter CI on catalog refresh PRs (#70296) | pass | 839/932 | **90.0%** | 93 | 75.8s | 3.6x | no |
| 42 | [`6e3381f2`](https://github.com/anomalyco/opencode/commit/6e3381f210234778d6e0a339b9dc78746cc9bf57) | fix(site): skip the docs view transition when leaving /docs (#70 | pass | 839/932 | **90.0%** | 93 | 78.6s | 3.5x | no |
| 43 | [`7255c7a8`](https://github.com/anomalyco/opencode/commit/7255c7a8aa59c198d76da8f0d6ded4bf0b75c289) | docs(ai): add self-contained docs regions to examples (#70332) | pass | 838/932 | **89.9%** | 94 | 98.0s | 2.8x | no |
| 44 | [`07a1a43e`](https://github.com/anomalyco/opencode/commit/07a1a43eb8454276548cb488ce31b852154319b6) | feat(core): re-land the real globalThis in the Code Mode REPL on | pass | 24/932 | **2.6%** | 908 | 267.8s | 1.0x | yes |
| 45 | [`c0f80679`](https://github.com/anomalyco/opencode/commit/c0f80679b017ee1b6d35dca4f8b5d18fc10eedab) | fix(tui): keep the last good config when a reload fails (#70336) | pass | 836/932 | **89.7%** | 96 | 61.8s | 4.4x | no |
| 46 | [`7c90933e`](https://github.com/anomalyco/opencode/commit/7c90933ed70bcd7f17e052d367928f862f98e1f6) | docs(ai): make the Effect docs regions valid as top-level snippe | pass | 837/932 | **89.8%** | 95 | 166.3s | 1.6x | no |
| 47 | [`f690ff30`](https://github.com/anomalyco/opencode/commit/f690ff30c68bbabd616fa80795016a47474e24de) | feat(core): add a wait tool for background work in Code Mode (#6 | pass | 423/933 | **45.3%** | 510 | 97.3s | 2.8x | no |
| 48 | [`81bb96af`](https://github.com/anomalyco/opencode/commit/81bb96af3a75c45f5e2b2feb5623466f7e67b54f) | docs(ai): add a bash tool agent example (#70346) | pass | 648/933 | **69.5%** | 285 | 67.8s | 4.0x | no |
| 49 | [`0f52f58c`](https://github.com/anomalyco/opencode/commit/0f52f58cd783ebd5894b177da632263c95fad8c7) | feat(core): add scope and conciseness prompt for Muse Ember (#70 | pass | 800/933 | **85.7%** | 133 | 165.6s | 1.6x | no |
| 50 | [`09a97b99`](https://github.com/anomalyco/opencode/commit/09a97b9973cd4d9e5fd576d112182e58ec84d090) | fix: check out text files with LF on every platform (#70348) | pass | 836/933 | **89.6%** | 97 | 86.0s | 3.2x | no |
