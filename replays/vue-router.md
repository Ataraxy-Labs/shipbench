# vuejs/router (50 Real Consecutive PRs)

Upstream: https://github.com/vuejs/router  
Base commit: `78fea54d` (97 test units, full baseline: `254.6s`)

## Highlighted Terminal Replays

### PR #34: `2e091a19` (99.0% skipped)

Commit: [2e091a19](https://github.com/vuejs/router/commit/2e091a1981db7724721eb8ea55c365219108c741) test: refactor

```text
$ git checkout -b pr-34 2e091a19
$ land merge pr-34 --onto main
landed:  pr-34
tests:   100 carried, 1 ran / 101 total (99.0% skipped)
wall:    5.7s (full suite baseline: 254.6s, 45.1x faster)
```

### PR #33: `5d1131cd` (99.0% skipped)

Commit: [5d1131cd](https://github.com/vuejs/router/commit/5d1131cd04979afb0156e75b0809976ea2ed6436) test: check important parts

```text
$ git checkout -b pr-33 5d1131cd
$ land merge pr-33 --onto main
landed:  pr-33
tests:   100 carried, 1 ran / 101 total (99.0% skipped)
wall:    5.8s (full suite baseline: 254.6s, 43.6x faster)
```

### PR #44: `d6acf4e8` (98.0% skipped)

Commit: [d6acf4e8](https://github.com/vuejs/router/commit/d6acf4e86eeefb7b60ed87adfc5108824351d6ad) perf(data-loaders): skip transform sourcemaps when not needed (#3021)

```text
$ git checkout -b pr-44 d6acf4e8
$ land merge pr-44 --onto main
landed:  pr-44
tests:   100 carried, 2 ran / 102 total (98.0% skipped)
wall:    9.5s (full suite baseline: 254.6s, 26.8x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`8c0485c5`](https://github.com/vuejs/router/commit/8c0485c50b8b392b561f48f3b1d4d05dd8a359cb) | test(guards): type vi.fn guard params | pass | 95/97 | **97.9%** | 2 | 21.8s | 11.7x | no |
| 2 | [`57b30404`](https://github.com/vuejs/router/commit/57b3040440acc047704d6e0365d55cfe01ca038c) | test(guards): prefer explicit guard bodies over one-liners | pass | 95/97 | **97.9%** | 2 | 6.8s | 37.6x | no |
| 3 | [`ac43d3ed`](https://github.com/vuejs/router/commit/ac43d3ed1e63c5b62775dce0fa5570de769c4c9c) | release: vue-router@5.6.1 | pass | 0/97 | **0.0%** | 97 | 300.3s | 0.8x | yes |
| 4 | [`aac78486`](https://github.com/vuejs/router/commit/aac78486d332697c6378b35cf632beeb2241a09b) | ci: bump pnpm/action-setup from 6.1.0 to 6.1.1 in the actions gr | pass | 97/97 | **100.0%** | 0 | 4.2s | 61.1x | no |
| 5 | [`d2fdd5bf`](https://github.com/vuejs/router/commit/d2fdd5bfc97ba7635658ba4fbae4b7287496121c) | docs(experimental): easy migration query values | pass | 97/97 | **100.0%** | 0 | 2.8s | 91.9x | no |
| 6 | [`e9bec976`](https://github.com/vuejs/router/commit/e9bec976de157d28c47e55f8572e4c0b92acb947) | docs(experimental): align | pass | 92/97 | **94.8%** | 5 | 8.3s | 30.5x | no |
| 7 | [`57b2ad61`](https://github.com/vuejs/router/commit/57b2ad6168c3129f23fabd882defe572cf5ea097) | fix(unplugin): keep parent nodes with components when removing c | pass | 84/97 | **86.6%** | 13 | 39.7s | 6.4x | no |
| 8 | [`2abbb9c9`](https://github.com/vuejs/router/commit/2abbb9c9d9022c88d28d7d7298755cc25bebd60b) | fix(experimental)!: null query values use the default or miss if | pass | 82/97 | **84.5%** | 15 | 9.8s | 26.0x | no |
| 9 | [`88d42546`](https://github.com/vuejs/router/commit/88d42546e838889f19f78f7052027d333f057573) | chore(deps): update dependencies (#2996) | pass | 0/97 | **0.0%** | 97 | 57.0s | 4.5x | yes |
| 10 | [`ddf81d87`](https://github.com/vuejs/router/commit/ddf81d8774007321e914e6472dfe3d90cfb89ca0) | feat: page tree builder (#2992) | pass | 81/97 | **83.5%** | 16 | 11.1s | 23.0x | no |
| 11 | [`740cf477`](https://github.com/vuejs/router/commit/740cf47744e5146379c1582eae4f33c913bdcc50) | fix(history): give browser-made entries their own position | pass | 73/97 | **75.3%** | 24 | 9.1s | 27.9x | no |
| 12 | [`4dc88b18`](https://github.com/vuejs/router/commit/4dc88b1872cb392d042a5d809ec35eee6e681cf0) | feat(experimental)!: give restore the navigation context | pass | 90/97 | **92.8%** | 7 | 10.4s | 24.5x | no |
| 13 | [`0f5b1045`](https://github.com/vuejs/router/commit/0f5b104512163d0eacc2fd9ece9c5e461216c487) | feat(experimental)!: use a history entry key by default | pass | 90/97 | **92.8%** | 7 | 9.9s | 25.8x | no |
| 14 | [`b958c048`](https://github.com/vuejs/router/commit/b958c048237bdde00afb7b1e4f9bc56e5d11e347) | docs(experimental): restore scroll from a layout outside RouterV | pass | 97/97 | **100.0%** | 0 | 4.4s | 57.5x | no |
| 15 | [`6d87a7f5`](https://github.com/vuejs/router/commit/6d87a7f5780df0126d8932abf19c0fea91b667a0) | docs(experimental): explain late content with manual restore | pass | 97/97 | **100.0%** | 0 | 4.0s | 64.5x | no |
| 16 | [`003fe9ed`](https://github.com/vuejs/router/commit/003fe9ed4586fadc3fa202afe5388247e1d2be53) | fix(scroll-restoration): check from in duplicated navigations | pass | 90/97 | **92.8%** | 7 | 10.4s | 24.5x | no |
| 17 | [`deee3c3e`](https://github.com/vuejs/router/commit/deee3c3e63ebec20203248ee5b24e7ce8ca6509d) | fix(scroll-restoration): correct context on duplicated hash afte | pass | 90/97 | **92.8%** | 7 | 9.3s | 27.4x | no |
| 18 | [`723a90c8`](https://github.com/vuejs/router/commit/723a90c846eb4b09d49346f80746e44a74cec2df) | test: stricter | pass | 97/97 | **100.0%** | 0 | 3.7s | 68.5x | no |
| 19 | [`e31c274f`](https://github.com/vuejs/router/commit/e31c274f06d24afe885c3c4f41f84334a3cb550d) | chore: add skills resolution | pass | 0/97 | **0.0%** | 97 | 49.5s | 5.1x | yes |
| 20 | [`eecd6300`](https://github.com/vuejs/router/commit/eecd63008274a6de9d03e8f19e04a300edad5d70) | feat(experimental): add createDynamicResolver (#2963) | pass | 0/100 | **0.0%** | 100 | 51.8s | 4.9x | yes |
| 21 | [`ae9b8b00`](https://github.com/vuejs/router/commit/ae9b8b0015b5335d9d458d8a9da249582a4181d4) | chore: agents | pass | 100/100 | **100.0%** | 0 | 4.7s | 54.4x | no |
| 22 | [`f545f0f2`](https://github.com/vuejs/router/commit/f545f0f2ea301456cd04a9c31e3082c9e1acf552) | feat(vapor): support SSR hydration in RouterView (#2950) | pass | 96/100 | **96.0%** | 4 | 7.6s | 33.4x | no |
| 23 | [`333692ed`](https://github.com/vuejs/router/commit/333692edbf4b7ff0f9e65aab360059b573e0ebe9) | fix(unplugin): do not flag same-url routes as conflicts (#2792) | pass | 0/101 | **0.0%** | 101 | 9.6s | 26.7x | no |
| 24 | [`99aa32d3`](https://github.com/vuejs/router/commit/99aa32d3b108119cfe5f94aa31e098b2f78f617f) | feat: EditableTree.insertFile() (#3000) | pass | 84/101 | **83.2%** | 17 | 11.2s | 22.7x | no |
| 25 | [`37b8e9e5`](https://github.com/vuejs/router/commit/37b8e9e506fef3119f340fa4ee9a5297911fa141) | feat(experimental): createNavigationHistory (#2999) | pass | 0/101 | **0.0%** | 101 | 12.1s | 21.1x | no |
| 26 | [`c2a5eea2`](https://github.com/vuejs/router/commit/c2a5eea2c4bbd4fc7c3d4240e9a2209013eab8bc) | fix(data-loaders): compatibility with pinia colada v2 (#3003) | pass | 0/101 | **0.0%** | 101 | 45.9s | 5.6x | yes |
| 27 | [`33ed27c5`](https://github.com/vuejs/router/commit/33ed27c5f19eb15aa1fe3b75c39d0f62f2fa50c2) | feat(experimental): dynamic resolver from auto-resolver (#3004) | pass | 0/101 | **0.0%** | 101 | 37.6s | 6.8x | yes |
| 28 | [`a505409e`](https://github.com/vuejs/router/commit/a505409efa35cda0065770ad6dfe3e12ff2bebca) | docs: broken link | pass | 101/101 | **100.0%** | 0 | 4.6s | 55.0x | no |
| 29 | [`bf194344`](https://github.com/vuejs/router/commit/bf1943440ce9fc1a2dc1703b3082abcde54cd878) | refactor: constraint nested loader usage (#3007) | pass | 94/101 | **93.1%** | 7 | 10.6s | 24.0x | no |
| 30 | [`778d4ebb`](https://github.com/vuejs/router/commit/778d4ebb231d8c2e0da862c697c829255b7c8113) | release: vue-router@5.7.0 | pass | 0/101 | **0.0%** | 101 | 44.0s | 5.8x | yes |
| 31 | [`a639d757`](https://github.com/vuejs/router/commit/a639d757d27d0b2216335838731583ea3cc41a83) | fix(unplugin): do not report a parent file with its index child  | pass | 87/101 | **86.1%** | 14 | 9.0s | 28.2x | no |
| 32 | [`e9c88ff7`](https://github.com/vuejs/router/commit/e9c88ff7841f5d45843e253beb63015084807276) | docs: recommend _parent.vue | pass | 101/101 | **100.0%** | 0 | 4.3s | 59.2x | no |
| 33 | [`5d1131cd`](https://github.com/vuejs/router/commit/5d1131cd04979afb0156e75b0809976ea2ed6436) | test: check important parts | pass | 100/101 | **99.0%** | 1 | 5.8s | 43.6x | no |
| 34 | [`2e091a19`](https://github.com/vuejs/router/commit/2e091a1981db7724721eb8ea55c365219108c741) | test: refactor | pass | 100/101 | **99.0%** | 1 | 5.7s | 45.1x | no |
| 35 | [`d07671ac`](https://github.com/vuejs/router/commit/d07671ac55bb29d00a220bf408339c6059b7c3ff) | docs: code+ | pass | 101/101 | **100.0%** | 0 | 4.0s | 63.5x | no |
| 36 | [`d8dac66d`](https://github.com/vuejs/router/commit/d8dac66d16c0ddb2a45dcdc3360b92736b856adc) | fix(types): add back RouterHistory to classic Router | pass | 59/101 | **58.4%** | 42 | 10.7s | 23.8x | no |
| 37 | [`116006c8`](https://github.com/vuejs/router/commit/116006c81ee3978a9dfa50297482213d05f619c6) | perf(unplugin): skip transform sourcemaps when builds don't emit | pass | 0/102 | **0.0%** | 102 | 11.3s | 22.6x | no |
| 38 | [`889c1346`](https://github.com/vuejs/router/commit/889c1346d6955a5144e328db36c63f160d6e9f84) | chore: up pnpm | pass | 0/102 | **0.0%** | 102 | 43.9s | 5.8x | yes |
| 39 | [`3914c6e5`](https://github.com/vuejs/router/commit/3914c6e57e0c05e72380285e25fae1520bc2b54f) | chore: some ups | pass | 0/102 | **0.0%** | 102 | 40.3s | 6.3x | yes |
| 40 | [`cc70141f`](https://github.com/vuejs/router/commit/cc70141fc42885ba0773a4640792ef16d6f4eaea) | docs: prefetching with data loaders (#3008) | pass | 102/102 | **100.0%** | 0 | 4.7s | 54.8x | no |
| 41 | [`3f97b5a4`](https://github.com/vuejs/router/commit/3f97b5a49f6a045caa39af0f40ebebe8f529e7cc) | release: vue-router@5.7.1 | pass | 0/102 | **0.0%** | 102 | 45.2s | 5.6x | yes |
| 42 | [`8639d4c1`](https://github.com/vuejs/router/commit/8639d4c16624c85072dd2a358082e17159eacbbc) | fix(types): match router.resolver from auto-resolver (#3015) | pass | 89/102 | **87.3%** | 13 | 11.8s | 21.7x | no |
| 43 | [`9cf88ea4`](https://github.com/vuejs/router/commit/9cf88ea468a4b813355f5ea6ec973924a6fcd286) | fix(unplugin): sort group pages before sibling layouts (#3020) | pass | 87/102 | **85.3%** | 15 | 10.1s | 25.3x | no |
| 44 | [`d6acf4e8`](https://github.com/vuejs/router/commit/d6acf4e86eeefb7b60ed87adfc5108824351d6ad) | perf(data-loaders): skip transform sourcemaps when not needed (# | pass | 100/102 | **98.0%** | 2 | 9.5s | 26.8x | no |
| 45 | [`7d4cac01`](https://github.com/vuejs/router/commit/7d4cac010e1133b16ae3290275c0be880981bb3b) | refactor(unplugin): only warn about replaced route files (#3022) | pass | 0/102 | **0.0%** | 102 | 279.8s | 0.9x | no |
| 46 | [`37c64c20`](https://github.com/vuejs/router/commit/37c64c20a43249be03b7c8900b27913c1f1c0989) | feat(unplugin): expose param parser build tools (#3016) | pass | 75/102 | **73.5%** | 27 | 11.5s | 22.2x | no |
| 47 | [`5ba393c0`](https://github.com/vuejs/router/commit/5ba393c084ab359c03993c3ae84a0d06c7913200) | refactor(experimental)!: make ?q and ?q= equivalent (#3001) | pass | 0/101 | **0.0%** | 101 | 63.1s | 4.0x | no |
| 48 | [`39ce596d`](https://github.com/vuejs/router/commit/39ce596dd601a4d0cd035a5883dbe2c954eef344) | refactor(experimental)!: make ?q and ?q= equivalent (#3001) (#30 | pass | 0/101 | **0.0%** | 101 | 0.1s | 3183.0x | no |
| 49 | [`73de7c9f`](https://github.com/vuejs/router/commit/73de7c9fe7673df1832675ccafaf9b773b85cd0e) | feat: expose query helpers (#3031) | pass | 84/101 | **83.2%** | 17 | 12.1s | 21.1x | no |
| 50 | [`b394379e`](https://github.com/vuejs/router/commit/b394379ef66754159c25e2653a967d8ce662b462) | feat: expose definePage primitives (#3033) | pass | 96/101 | **95.0%** | 5 | 9.7s | 26.3x | no |
