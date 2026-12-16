# toss/es-toolkit (50 Real Consecutive PRs)

Upstream: https://github.com/toss/es-toolkit  
Base commit: `c04a0fbd` (718 test units, full baseline: `107.4s`)

## Highlighted Terminal Replays

### PR #40: `a5611b0b` (99.9% skipped)

Commit: [a5611b0b](https://github.com/toss/es-toolkit/commit/a5611b0b617b462afad64ef0eef4515c5b56ccdc) test[compat/debounce]: widen timing margins to fix flaky tests (#2257)

```text
$ git checkout -b pr-40 a5611b0b
$ land merge pr-40 --onto main
landed:  pr-40
tests:   710 carried, 1 ran / 711 total (99.9% skipped)
wall:    13.4s (full suite baseline: 107.4s, 8.0x faster)
```

### PR #11: `67e18241` (99.7% skipped)

Commit: [67e18241](https://github.com/toss/es-toolkit/commit/67e1824187753457132a01e8a99877e7ace846ad) fix[merge]: check the kind of each source value once (#2197)

```text
$ git checkout -b pr-11 67e18241
$ land merge pr-11 --onto main
landed:  pr-11
tests:   708 carried, 2 ran / 710 total (99.7% skipped)
wall:    6.9s (full suite baseline: 107.4s, 15.5x faster)
```

### PR #12: `cb812b2a` (99.7% skipped)

Commit: [cb812b2a](https://github.com/toss/es-toolkit/commit/cb812b2a7ec15c213f6f318b3370029a0024683e) fix(map/set): treat nullish initialValue as a real accumulator (#2196)

```text
$ git checkout -b pr-12 cb812b2a
$ land merge pr-12 --onto main
landed:  pr-12
tests:   708 carried, 2 ran / 710 total (99.7% skipped)
wall:    7.4s (full suite baseline: 107.4s, 14.6x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`4fb8c4e1`](https://github.com/toss/es-toolkit/commit/4fb8c4e1e89c9009b887e5d917d65e42a9a16626) | test[check-dist]: fix entrypoint list and verify the packed tarb | pass | 0/718 | **0.0%** | 718 | 177.8s | 0.6x | yes |
| 2 | [`61e8bb79`](https://github.com/toss/es-toolkit/commit/61e8bb79d11a38c0c886b978d973409caf4ab677) | docs(compat): fix incorrect example outputs in random, keysIn, s | pass | 718/718 | **100.0%** | 0 | 22.0s | 4.9x | no |
| 3 | [`261f0131`](https://github.com/toss/es-toolkit/commit/261f01319fdbe7b4d8874b1c1e68ed1751620855) | chore: replace ESLint with oxlint (#2189) | pass | 0/718 | **0.0%** | 718 | 250.4s | 0.4x | yes |
| 4 | [`c9869576`](https://github.com/toss/es-toolkit/commit/c9869576446361e0f7be870fdcd9b5439ee38491) | chore: forbid circular imports with import/no-cycle (#2190) | pass | 711/718 | **99.0%** | 7 | 10.6s | 10.1x | no |
| 5 | [`93d507b1`](https://github.com/toss/es-toolkit/commit/93d507b1783e6ef1eb7f5487c2031ed1f0124c60) | test: update bundle size snapshots (#2191) | pass | 718/718 | **100.0%** | 0 | 3.8s | 28.2x | no |
| 6 | [`728a6266`](https://github.com/toss/es-toolkit/commit/728a62667f87fee8bd4b18a9085bfc7d8a67d9c4) | fix[serialize]: remove circular module dependencies (#2187) | pass | 0/710 | **0.0%** | 710 | 50.1s | 2.1x | yes |
| 7 | [`91156c4e`](https://github.com/toss/es-toolkit/commit/91156c4ea1f293a4322e4f031dc1e22a3d4fb479) | fix[isError]: match lodash for DOMException and error-like objec | pass | 662/710 | **93.2%** | 48 | 11.0s | 9.8x | no |
| 8 | [`be3ad037`](https://github.com/toss/es-toolkit/commit/be3ad0372e1ea760a187b1520aa8da91d6fd3f89) | test(browser-compat): harvest examples only from exported declar | pass | 663/710 | **93.4%** | 47 | 10.3s | 10.4x | no |
| 9 | [`1913a762`](https://github.com/toss/es-toolkit/commit/1913a7627a2995b095249d6b0b6453b900cdd4bc) | v1.53.2 | pass | 0/710 | **0.0%** | 710 | 175.9s | 0.6x | yes |
| 10 | [`c70e15ea`](https://github.com/toss/es-toolkit/commit/c70e15eab45a4b6e34a3c29041ded945266a20d7) | fix[compat/memoize]: export MemoizedFunction, MapCache, and MapC | pass | 663/710 | **93.4%** | 47 | 97.1s | 1.1x | no |
| 11 | [`67e18241`](https://github.com/toss/es-toolkit/commit/67e1824187753457132a01e8a99877e7ace846ad) | fix[merge]: check the kind of each source value once (#2197) | pass | 708/710 | **99.7%** | 2 | 6.9s | 15.5x | no |
| 12 | [`cb812b2a`](https://github.com/toss/es-toolkit/commit/cb812b2a7ec15c213f6f318b3370029a0024683e) | fix(map/set): treat nullish initialValue as a real accumulator ( | pass | 708/710 | **99.7%** | 2 | 7.4s | 14.6x | no |
| 13 | [`a0f359a3`](https://github.com/toss/es-toolkit/commit/a0f359a36c8afb26d1483e9a2b06507d0fe3e8fe) | chore: keep src loadable by Node.js type stripping (#2202) | pass | 0/710 | **0.0%** | 710 | 14.6s | 7.4x | yes |
| 14 | [`ff8b9c0a`](https://github.com/toss/es-toolkit/commit/ff8b9c0aaa21ec7759b59dbd6cc33f7c3b1986c7) | chore: run benchmarks with mitata on plain Node.js (#2204) | pass | 0/710 | **0.0%** | 710 | 182.8s | 0.6x | yes |
| 15 | [`4d5963eb`](https://github.com/toss/es-toolkit/commit/4d5963eb2df129021efdba0de5a3a16bbb3c7bec) | fix[compat/debounce]: match lodash timing for maxWait, flush and | pass | 661/710 | **93.1%** | 49 | 12.7s | 8.5x | no |
| 16 | [`24e7a7b8`](https://github.com/toss/es-toolkit/commit/24e7a7b8cb8035fae1ea2e7b507aab96698a38b9) | fix(invoke): return undefined when an intermediate path is missi | pass | 661/710 | **93.1%** | 49 | 41.6s | 2.6x | no |
| 17 | [`2241b5ff`](https://github.com/toss/es-toolkit/commit/2241b5ff48d98e10fbdd7b213e4c22ed85e5034c) | docs: align reference section headings across the four languages | pass | 710/710 | **100.0%** | 0 | 5.4s | 20.0x | no |
| 18 | [`7f415e9c`](https://github.com/toss/es-toolkit/commit/7f415e9cf9088b4bee560dae73ed5743a0807c40) | build(deps): bump the github-actions group with 5 updates (#2234 | pass | 710/710 | **100.0%** | 0 | 8.7s | 12.3x | no |
| 19 | [`1d6247e8`](https://github.com/toss/es-toolkit/commit/1d6247e8058ec8a2b52eb317e9da5c097dae3b0c) | fix(compat/rest): clamp negative and NaN start to 0 (#2200) | pass | 662/710 | **93.2%** | 48 | 128.8s | 0.8x | no |
| 20 | [`62525d0f`](https://github.com/toss/es-toolkit/commit/62525d0f4dba95099ffb2eeccb9dee09a0536d7c) | fix(compat/keysIn, compat/defaults): match lodash for inherited  | pass | 688/710 | **96.9%** | 22 | 221.9s | 0.5x | no |
| 21 | [`fc3e87c5`](https://github.com/toss/es-toolkit/commit/fc3e87c5f5c0d5f58d35a1a7ffb855821b736611) | fix[camelCase, kebabCase, snakeCase, pascalCase, words]: build c | pass | 694/710 | **97.7%** | 16 | 177.2s | 0.6x | no |
| 22 | [`48403387`](https://github.com/toss/es-toolkit/commit/4840338762ed6b23220b72315243822ddb8bb01e) | docs: add the missing Examples sections in all languages and fix | pass | 710/710 | **100.0%** | 0 | 5.4s | 19.9x | no |
| 23 | [`22ca9074`](https://github.com/toss/es-toolkit/commit/22ca90747a6616d053aa34c2c8dd0ee8ed6e1128) | fix[isJSONValue]: return false for NaN and Infinity (#2241) | pass | 704/710 | **99.2%** | 6 | 7.0s | 15.3x | no |
| 24 | [`9ff0e67c`](https://github.com/toss/es-toolkit/commit/9ff0e67cde2704d980597f0350cb0f4a5d38d33d) | fix[matchesProperty]: avoid false matches for undefined values ( | pass | 590/710 | **83.1%** | 120 | 15.0s | 7.1x | no |
| 25 | [`bf3c97c5`](https://github.com/toss/es-toolkit/commit/bf3c97c51075aa1a70a8b4b5c8b77a057d87dc02) | chore: lint reference docs translations against the English page | pass | 0/710 | **0.0%** | 710 | 146.9s | 0.7x | yes |
| 26 | [`c6e9b7c5`](https://github.com/toss/es-toolkit/commit/c6e9b7c5f44d6584a15b693169772e709b123bfa) | fix[before, after]: preserve this context (#2246) | pass | 648/710 | **91.3%** | 62 | 132.3s | 0.8x | no |
| 27 | [`3fa33c95`](https://github.com/toss/es-toolkit/commit/3fa33c95a942b9837f8940487a4ce0055015b09b) | fix[round]: round decimals as they are written (#2248) | pass | 702/710 | **98.9%** | 8 | 140.0s | 0.8x | no |
| 28 | [`d9ff20c1`](https://github.com/toss/es-toolkit/commit/d9ff20c17ee4e9d66f9bc95a6062f871a59e0d19) | fix[throttle, compat/debounce, compat/throttle]: fire trailing c | pass | 647/710 | **91.1%** | 63 | 16.9s | 6.3x | no |
| 29 | [`a3445cd9`](https://github.com/toss/es-toolkit/commit/a3445cd9c0d76a149e20389b14e287d1aebfef35) | docs: forbid reusing mutable state across iterations in CONTRIBU | pass | 0/710 | **0.0%** | 710 | 137.8s | 0.8x | no |
| 30 | [`dd01f8ff`](https://github.com/toss/es-toolkit/commit/dd01f8ff7d944358d7d3869e34fe928670a4661b) | fix(compat/capitalize): lowercase before capitalizing to match l | pass | 662/710 | **93.2%** | 48 | 17.9s | 6.0x | no |
| 31 | [`65a85324`](https://github.com/toss/es-toolkit/commit/65a85324d1132fb064e41926df07974344c7d86f) | docs[debounce, throttle]: add timing diagrams (#2250) | pass | 0/710 | **0.0%** | 710 | 115.0s | 0.9x | no |
| 32 | [`f85cb30c`](https://github.com/toss/es-toolkit/commit/f85cb30c3a3b249b39afcb5343a15a1f3151f87a) | fix[negate]: preserve this context (#2251) | pass | 696/710 | **98.0%** | 14 | 10.4s | 10.3x | no |
| 33 | [`294f94fc`](https://github.com/toss/es-toolkit/commit/294f94fc88714001b3a3fc5966a89ec317b75886) | fix(compat/truncate): treat explicit undefined length as 0 (#220 | pass | 662/710 | **93.2%** | 48 | 191.4s | 0.6x | no |
| 34 | [`799fff4e`](https://github.com/toss/es-toolkit/commit/799fff4eb9f80268affc816264eaddbb543acfda) | fix[bind, bindKey, curry, curryRight]: accept `_` as the placeho | pass | 0/711 | **0.0%** | 711 | 177.3s | 0.6x | no |
| 35 | [`6b053cf5`](https://github.com/toss/es-toolkit/commit/6b053cf54796b40b0d18525738c6d3e72857e3fa) | fix[curry, curryRight]: preserve this context (#2253) | pass | 696/711 | **97.9%** | 15 | 12.3s | 8.7x | no |
| 36 | [`c2b0ee66`](https://github.com/toss/es-toolkit/commit/c2b0ee66362d40759ecc5847a57b646bf7d03004) | fix[bind, bindKey, curry, curryRight]: type placeholders to acce | pass | 655/711 | **92.1%** | 56 | 144.5s | 0.7x | no |
| 37 | [`f54c0080`](https://github.com/toss/es-toolkit/commit/f54c00804ee0dbf4c2565bbc50d139edf0f1084f) | test: update bundle size snapshots (#2255) | pass | 711/711 | **100.0%** | 0 | 5.5s | 19.5x | no |
| 38 | [`5d0c9e30`](https://github.com/toss/es-toolkit/commit/5d0c9e30bbed5868ef3a0bddbf9c651d518e6e46) | fix[retry]: stop waiting for the delay when the signal is aborte | pass | 697/711 | **98.0%** | 14 | 121.8s | 0.9x | no |
| 39 | [`0c2a1857`](https://github.com/toss/es-toolkit/commit/0c2a18579dc6a0410a05c2192d6b17331a5d237c) | chore[retry]: flatten the nested try/catch (#2256) | pass | 697/711 | **98.0%** | 14 | 9.3s | 11.6x | no |
| 40 | [`a5611b0b`](https://github.com/toss/es-toolkit/commit/a5611b0b617b462afad64ef0eef4515c5b56ccdc) | test[compat/debounce]: widen timing margins to fix flaky tests ( | pass | 710/711 | **99.9%** | 1 | 13.4s | 8.0x | no |
| 41 | [`7a60c332`](https://github.com/toss/es-toolkit/commit/7a60c332e2f5a69667d8d03661136350f3ed746f) | v1.54.0 | pass | 0/711 | **0.0%** | 711 | 103.7s | 1.0x | yes |
| 42 | [`c34dcf0d`](https://github.com/toss/es-toolkit/commit/c34dcf0d122386e9572724908426c1e5a7082d89) | fix[assign, assignIn, assignWith, assignInWith]: coerce nullish  | pass | 657/711 | **92.4%** | 54 | 11.9s | 9.0x | no |
| 43 | [`907e2d47`](https://github.com/toss/es-toolkit/commit/907e2d472dd6b4f8cf45013d6e88da94bc984b99) | fix(compat/mergeWith): treat a trailing non-function argument as | pass | 661/711 | **93.0%** | 50 | 14.4s | 7.5x | no |
| 44 | [`cf080895`](https://github.com/toss/es-toolkit/commit/cf0808956ffa0cdcf3c2e41a9a4d4d1e072c96fe) | fix[compat/debounce, compat/throttle]: handle undefined options  | pass | 661/711 | **93.0%** | 50 | 137.9s | 0.8x | no |
| 45 | [`634eefa8`](https://github.com/toss/es-toolkit/commit/634eefa8dc78564e9bff87ed99b3bb0672452706) | docs: explain examples in prose instead of colon labels in refer | pass | 711/711 | **100.0%** | 0 | 7.0s | 15.3x | no |
| 46 | [`b34f92c9`](https://github.com/toss/es-toolkit/commit/b34f92c9bc0b7a185ade01fbe23cb5d6e916e37e) | fix[compat/get, has, hasIn, unset, omit]: treat leading/trailing | pass | 580/711 | **81.6%** | 131 | 12.6s | 8.5x | no |
| 47 | [`d1d1a4e9`](https://github.com/toss/es-toolkit/commit/d1d1a4e964e087425f386ea04ebebfc6e034c775) | fix[compat/toPath, get, has, hasIn, unset, omit, pick, matchesPr | pass | 578/711 | **81.3%** | 133 | 55.5s | 1.9x | no |
| 48 | [`566a9f54`](https://github.com/toss/es-toolkit/commit/566a9f54a77fc57b69c1a3e04f2fbe937713fa69) | fix(compat/conformsTo): invoke predicates in reverse key order ( | pass | 661/711 | **93.0%** | 50 | 13.2s | 8.2x | no |
| 49 | [`5216bb18`](https://github.com/toss/es-toolkit/commit/5216bb181a803fe46af5dc2848c19463cd6e7067) | fix(compat/assignWith, compat/assignInWith, compat/extendWith):  | pass | 660/711 | **92.8%** | 51 | 16.2s | 6.6x | no |
| 50 | [`6c285e18`](https://github.com/toss/es-toolkit/commit/6c285e1866940c52bef3b69db70cfc05cb20331b) | fix[isEqual, isEqualWith]: compare the bytes of DataViews (#2267 | pass | 650/711 | **91.4%** | 61 | 27.9s | 3.9x | no |
