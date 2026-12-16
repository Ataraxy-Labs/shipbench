# oxc-project/oxc (50 Real Consecutive PRs)

Upstream: https://github.com/oxc-project/oxc  
Base commit: `8bbb04d9` (29 test units, full baseline: `450.1s`)

## Highlighted Terminal Replays

### PR #7: `a0cfc476` (86.2% skipped)

Commit: [a0cfc476](https://github.com/oxc-project/oxc/commit/a0cfc4769c297786292ab6bc6b011245c5c9936b) feat(minifier): treat omitted trailing IIFE parameters as `undefined` (#31284)

```text
$ git checkout -b pr-7 a0cfc476
$ land merge pr-7 --onto main
landed:  pr-7
tests:   25 carried, 4 ran / 29 total (86.2% skipped)
wall:    32.7s (full suite baseline: 450.1s, 13.8x faster)
```

### PR #4: `f0ebca73` (86.2% skipped)

Commit: [f0ebca73](https://github.com/oxc-project/oxc/commit/f0ebca7373eac4e4d1482f01a9734bbe0c3904c3) refactor(minifier): centralize `BodyFrame` initialization (#31282)

```text
$ git checkout -b pr-4 f0ebca73
$ land merge pr-4 --onto main
landed:  pr-4
tests:   25 carried, 4 ran / 29 total (86.2% skipped)
wall:    38.4s (full suite baseline: 450.1s, 11.7x faster)
```

### PR #10: `27887f27` (86.2% skipped)

Commit: [27887f27](https://github.com/oxc-project/oxc/commit/27887f278adc03cb2fe1addf36463ca6285fa750) feat(minifier): inline small functions with control flow at nested direct calls (#31289)

```text
$ git checkout -b pr-10 27887f27
$ land merge pr-10 --onto main
landed:  pr-10
tests:   25 carried, 4 ran / 29 total (86.2% skipped)
wall:    43.8s (full suite baseline: 450.1s, 10.3x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`c11cd3df`](https://github.com/oxc-project/oxc/commit/c11cd3df7b97cd09a1dee3b77b3cd969e96111be) | feat(minifier): chain consecutive assignments of equal primitive | pass | 23/29 | **79.3%** | 6 | 136.0s | 3.3x | no |
| 2 | [`9ea2bbda`](https://github.com/oxc-project/oxc/commit/9ea2bbdad4bebec42bf58124da711bcaf3c20e71) | feat(minifier): chain consecutive assignments of the same local  | pass | 25/29 | **86.2%** | 4 | 138.1s | 3.3x | no |
| 3 | [`51269c9d`](https://github.com/oxc-project/oxc/commit/51269c9ddb47e648b1813bc4babc4107dbcd61fe) | feat(minifier): remove redundant `break` and `continue` in neste | pass | 25/29 | **86.2%** | 4 | 45.0s | 10.0x | no |
| 4 | [`f0ebca73`](https://github.com/oxc-project/oxc/commit/f0ebca7373eac4e4d1482f01a9734bbe0c3904c3) | refactor(minifier): centralize `BodyFrame` initialization (#3128 | pass | 25/29 | **86.2%** | 4 | 38.4s | 11.7x | no |
| 5 | [`370b581f`](https://github.com/oxc-project/oxc/commit/370b581fb494b9e4edc57bbcaee69ff79419981c) | refactor(minifier): share function body hooks with block-bodied  | pass | 25/29 | **86.2%** | 4 | 44.3s | 10.2x | no |
| 6 | [`0fba707b`](https://github.com/oxc-project/oxc/commit/0fba707bb99873082b56e56e5661239edc07ee27) | refactor(minifier): fold `if` branches without revisiting `else  | pass | 25/29 | **86.2%** | 4 | 52.9s | 8.5x | no |
| 7 | [`a0cfc476`](https://github.com/oxc-project/oxc/commit/a0cfc4769c297786292ab6bc6b011245c5c9936b) | feat(minifier): treat omitted trailing IIFE parameters as `undef | pass | 25/29 | **86.2%** | 4 | 32.7s | 13.8x | no |
| 8 | [`9042e686`](https://github.com/oxc-project/oxc/commit/9042e686ca95b164539d17c8e0737fe1698e436b) | refactor(minifier): remove `AssignmentChain` cache in sequence c | pass | 25/29 | **86.2%** | 4 | 46.5s | 9.7x | no |
| 9 | [`7443c5c9`](https://github.com/oxc-project/oxc/commit/7443c5c972e617652cc9feceaa5f231ae859bdc9) | refactor(minifier): unify trailing-assignment collapse during st | pass | 25/29 | **86.2%** | 4 | 70.7s | 6.4x | no |
| 10 | [`27887f27`](https://github.com/oxc-project/oxc/commit/27887f278adc03cb2fe1addf36463ca6285fa750) | feat(minifier): inline small functions with control flow at nest | pass | 25/29 | **86.2%** | 4 | 43.8s | 10.3x | no |
| 11 | [`f6bebcc9`](https://github.com/oxc-project/oxc/commit/f6bebcc93578755daa0e9701e19090cefb0fd284) | refactor(minifier): unify statement-head sequence merging and de | pass | 25/29 | **86.2%** | 4 | 45.1s | 10.0x | no |
| 12 | [`19123e2c`](https://github.com/oxc-project/oxc/commit/19123e2c4372a644b1ea14c2113e560916149903) | fix(formatter_core,formatter): keep the escape of a `${` split a | pass | 0/29 | **0.0%** | 29 | 236.7s | 1.9x | no |
| 13 | [`5ffce667`](https://github.com/oxc-project/oxc/commit/5ffce66726eb283ce347b1f5a6acc30fc319b47c) | chore(deps): update rust crates (#31297) | pass | 0/29 | **0.0%** | 29 | 433.1s | 1.0x | yes |
| 14 | [`d2db46c8`](https://github.com/oxc-project/oxc/commit/d2db46c830012d53dc7c1e8c0814d62049d4a3b8) | chore(deps): update rust crate walkdir to v3 (#31299) | pass | 0/29 | **0.0%** | 29 | 367.7s | 1.2x | yes |
| 15 | [`61686aaa`](https://github.com/oxc-project/oxc/commit/61686aaadd371bb14ec6dff3e0af2c25fdcc7429) | fix(formatter_htmlish,oxfmt): fail the format on JS errors in As | pass | 22/29 | **75.9%** | 7 | 49.3s | 9.1x | no |
| 16 | [`ea0bdb3c`](https://github.com/oxc-project/oxc/commit/ea0bdb3c179acacf470b82db02fafb076eba473f) | chore(formatter_htmlish): bump `oxc-htmlish-parser` to 0.0.19 (# | pass | 0/29 | **0.0%** | 29 | 422.2s | 1.1x | yes |
| 17 | [`29ef71b7`](https://github.com/oxc-project/oxc/commit/29ef71b73db4c0653ced8e6b88aba9076d5d739a) | docs(formatter): put oxc's rules before Prettier and slim down F | pass | 22/29 | **75.9%** | 7 | 58.6s | 7.7x | no |
| 18 | [`3305164c`](https://github.com/oxc-project/oxc/commit/3305164c728172c580fc527ffeaf0112b55b9b70) | refactor(formatter_core,formatter,formatter_json): align option  | pass | 0/29 | **0.0%** | 29 | 421.9s | 1.1x | no |
| 19 | [`1832f36c`](https://github.com/oxc-project/oxc/commit/1832f36c5e56516c9c8a5ddb42e6b557d6307833) | refactor(formatter_core,formatter_css,formatter_json,formatter_m | pass | 0/29 | **0.0%** | 29 | 412.9s | 1.1x | no |
| 20 | [`92fcaa66`](https://github.com/oxc-project/oxc/commit/92fcaa6664b98807775dfadf4d07ab8dd46bbcc0) | fix(minifier): inline hoisted var constants after literal proper | pass | 25/29 | **86.2%** | 4 | 54.1s | 8.3x | no |
| 21 | [`8907062f`](https://github.com/oxc-project/oxc/commit/8907062faa862d591f459760b306665284ca9f30) | ci(benchmark): count instructions with Seabed (#31316) | pass | 0/29 | **0.0%** | 29 | 262.2s | 1.7x | no |
| 22 | [`37b82508`](https://github.com/oxc-project/oxc/commit/37b82508fa18b148f3ddac48ebbfbef1c2a2f372) | chore(deps): update npm packages (#31298) | pass | 0/29 | **0.0%** | 29 | 265.5s | 1.7x | yes |
| 23 | [`53649e2b`](https://github.com/oxc-project/oxc/commit/53649e2b35dd46d94f52a7864c23cd0fc6dc679d) | feat(minifier): unwrap IIFEs with local declarations (#31329) | pass | 25/29 | **86.2%** | 4 | 110.4s | 4.1x | no |
| 24 | [`a4c18996`](https://github.com/oxc-project/oxc/commit/a4c18996ab74ba62df0654e8c0493e47d83bf9d1) | chore(submodules): update conformance fixtures and snapshots (#3 | pass | 29/29 | **100.0%** | 0 | 8.3s | 54.4x | no |
| 25 | [`15698e6a`](https://github.com/oxc-project/oxc/commit/15698e6a3673f2d5e3d0c6e8a297bfa997b2464d) | fix(coverage): exclude TS2883, TS5115 and TS6059 from syntax err | pass | 29/29 | **100.0%** | 0 | 7.9s | 57.0x | no |
| 26 | [`4d457071`](https://github.com/oxc-project/oxc/commit/4d457071d5661c6c593908acad9e797f4d4ea813) | fix(transformer/optional-chaining): preserve the receiver across | pass | 24/29 | **82.8%** | 5 | 85.8s | 5.2x | no |
| 27 | [`2b980532`](https://github.com/oxc-project/oxc/commit/2b98053201ecfdd0a85e8b6d8d1d3b37b1e2bf0c) | perf(napi/parser, linter/plugins): avoid searching source for fi | pass | 0/29 | **0.0%** | 29 | 335.3s | 1.3x | no |
| 28 | [`b72bec4d`](https://github.com/oxc-project/oxc/commit/b72bec4d78aeb5752fcf5d9b230b5c0510854a7c) | perf(napi/parser, linter/plugins): fast path for deserializing s | pass | 0/29 | **0.0%** | 29 | 312.9s | 1.4x | no |
| 29 | [`54b7a5d5`](https://github.com/oxc-project/oxc/commit/54b7a5d5aa94f0ff7d1021a20d64fe7c4943fbac) | fix(minifier): join uninitialized let declarations after folding | pass | 24/29 | **82.8%** | 5 | 68.6s | 6.6x | no |
| 30 | [`fb1f146b`](https://github.com/oxc-project/oxc/commit/fb1f146b8c52beeda053eca28fc0cf0fb48b7c9d) | release(crates): oxc v0.163.0 (#31327) | pass | 0/29 | **0.0%** | 29 | 346.3s | 1.3x | yes |
| 31 | [`0c45df6e`](https://github.com/oxc-project/oxc/commit/0c45df6e8cde88bdeaef432ace6b00620420135a) | release(apps): oxlint v1.98.0 && oxfmt v0.83.0 (#31326) | pass | 0/29 | **0.0%** | 29 | 452.2s | 1.0x | yes |
| 32 | [`7060a2ff`](https://github.com/oxc-project/oxc/commit/7060a2ff48d75af2cf3033ceff35c4fa55aba160) | perf(mangler): allocate slot liveness bitsets only for nonlocal  | pass | 0/29 | **0.0%** | 29 | 490.9s | 0.9x | no |
| 33 | [`8741b776`](https://github.com/oxc-project/oxc/commit/8741b776d11f91eb00a7899eb24937a361438100) | perf(linter/plugins): create AST nodes via class instead of Obje | pass | 14/29 | **48.3%** | 15 | 292.0s | 1.5x | no |
| 34 | [`38c95ce8`](https://github.com/oxc-project/oxc/commit/38c95ce8489f18f09c0cece0929f76ac4eb9f4cd) | chore(deps): update dependency @oxc-project/types to ^0.163.0 (# | pass | 0/29 | **0.0%** | 29 | 602.3s | 0.7x | yes |
| 35 | [`bdfb6860`](https://github.com/oxc-project/oxc/commit/bdfb6860830d66b98d5c2a5ba094324a617edfe0) | chore(deps): update dependency oxfmt to ^0.83.0 (#31344) | pass | 0/29 | **0.0%** | 29 | 600.0s | 0.8x | yes |
| 36 | [`5213520b`](https://github.com/oxc-project/oxc/commit/5213520b792e76e6a1b2d9c86acd460a27faf56d) | chore(deps): update dependency oxlint to v1.98.0 (#31345) | pass | 0/29 | **0.0%** | 29 | 546.7s | 0.8x | yes |
| 37 | [`2a935962`](https://github.com/oxc-project/oxc/commit/2a935962209c1dcfe8d333dcaeb4cacf2c57a3ba) | ci(benchmark): count every PR in a stack with Seabed (#31328) | pass | 0/29 | **0.0%** | 29 | 459.6s | 1.0x | no |
| 38 | [`29b1f90d`](https://github.com/oxc-project/oxc/commit/29b1f90de4afc178f3aac179204f0e86e6571b82) | feat(minifier): collapse assignments into computed keys of prope | pass | 9/29 | **31.0%** | 20 | 187.7s | 2.4x | no |
| 39 | [`577b5f39`](https://github.com/oxc-project/oxc/commit/577b5f397d731abec9dac635b09fd336ce721135) | feat(minifier): unwrap two-argument property assignment IIFEs (# | pass | 9/29 | **31.0%** | 20 | 138.1s | 3.3x | no |
| 40 | [`ad484651`](https://github.com/oxc-project/oxc/commit/ad48465165914390eefa97ff829b0c8fb28726b0) | chore(deps): update dependency oxc-parser to ^0.163.0 (#31356) | pass | 0/29 | **0.0%** | 29 | 483.5s | 0.9x | yes |
| 41 | [`df3f87c3`](https://github.com/oxc-project/oxc/commit/df3f87c35ae8fa19525d20bac2a6760499efddfc) | fix(linter/plugins): remove `Object.create` fallback for AST nod | pass | 14/29 | **48.3%** | 15 | 222.8s | 2.0x | no |
| 42 | [`d816572f`](https://github.com/oxc-project/oxc/commit/d816572fdc4befb318924df401a11805c1b63a9d) | fix(linter/plugins): prevent V8 shrinking in-object space of AST | pass | 14/29 | **48.3%** | 15 | 139.3s | 3.2x | no |
| 43 | [`2ad708dd`](https://github.com/oxc-project/oxc/commit/2ad708dd6c96906dbd59ab82945960f4e136f660) | feat(minifier): unwrap IIFEs that write a property and reuse the | pass | 9/29 | **31.0%** | 20 | 130.7s | 3.4x | no |
| 44 | [`2af1f281`](https://github.com/oxc-project/oxc/commit/2af1f281e912f2e3884ab939666f76e992d3c6fd) | perf(napi/parser, linter/plugins): define raw transfer deseriali | pass | 16/29 | **55.2%** | 13 | 122.6s | 3.7x | no |
| 45 | [`901d38d9`](https://github.com/oxc-project/oxc/commit/901d38d94ce5c169830838cdfee730bda93546c4) | feat(minifier): inline single-use var function initializers into | pass | 9/29 | **31.0%** | 20 | 140.7s | 3.2x | no |
| 46 | [`b06a0383`](https://github.com/oxc-project/oxc/commit/b06a0383f98ef234f8006bd816edb231a72d8dfb) | feat(minifier): fuse expression statements across hoisted functi | pass | 10/29 | **34.5%** | 19 | 122.7s | 3.7x | no |
| 47 | [`026014ef`](https://github.com/oxc-project/oxc/commit/026014ef2aeba66ea5dbb0a4b3c37935311a2eac) | perf(mangler): favor reusable slots for sibling parameters in wi | pass | 0/29 | **0.0%** | 29 | 3.2s | 141.5x | no |
| 48 | [`7ad95aba`](https://github.com/oxc-project/oxc/commit/7ad95aba7a3c236753f631a7c75c486ea1ba7ac0) | feat(minifier): rename shadowing locals and parameters when inli | pass | 10/29 | **34.5%** | 19 | 120.2s | 3.7x | no |
| 49 | [`2cab12df`](https://github.com/oxc-project/oxc/commit/2cab12df384a244a7cf5dfa0ee2f2b629c38c289) | feat(minifier): inline numeric constants by printed length and r | pass | 9/29 | **31.0%** | 20 | 103.6s | 4.3x | no |
| 50 | [`30535c8c`](https://github.com/oxc-project/oxc/commit/30535c8ce65bbd3be21314710cb6fb3890c2e39c) | fix(react_compiler): preserve use() reads in nested callbacks (# | pass | 9/29 | **31.0%** | 20 | 134.6s | 3.3x | no |
