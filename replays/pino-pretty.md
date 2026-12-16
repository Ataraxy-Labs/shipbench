# pinojs/pino-pretty (50 Real Consecutive PRs)

Upstream: https://github.com/pinojs/pino-pretty  
Base commit: `3aa769ef` (28 test units, full baseline: `48.5s`)

## Highlighted Terminal Replays

### PR #5: `c801ddd8` (96.4% skipped)

Commit: [c801ddd8](https://github.com/pinojs/pino-pretty/commit/c801ddd86daf0f66844cad56c8eb53ffa967fd10) test: move handle-custom-levels-names-opts.test.js to node test (#581)

```text
$ git checkout -b pr-5 c801ddd8
$ land merge pr-5 --onto main
landed:  pr-5
tests:   27 carried, 1 ran / 28 total (96.4% skipped)
wall:    3.3s (full suite baseline: 48.5s, 14.9x faster)
```

### PR #32: `ccc5b69b` (93.1% skipped)

Commit: [ccc5b69b](https://github.com/pinojs/pino-pretty/commit/ccc5b69b9f8850fb5fcfcc671889a9b817380611) fix: preserve newlines in messageFormat (#649)

```text
$ git checkout -b pr-32 ccc5b69b
$ land merge pr-32 --onto main
landed:  pr-32
tests:   27 carried, 2 ran / 29 total (93.1% skipped)
wall:    4.4s (full suite baseline: 48.5s, 11.0x faster)
```

### PR #24: `6afb5248` (85.7% skipped)

Commit: [6afb5248](https://github.com/pinojs/pino-pretty/commit/6afb5248cd94365ffb338a8f62002ddda32cd460) fix: messageFormat print 0 value (#635)

```text
$ git checkout -b pr-24 6afb5248
$ land merge pr-24 --onto main
landed:  pr-24
tests:   24 carried, 4 ran / 28 total (85.7% skipped)
wall:    4.5s (full suite baseline: 48.5s, 10.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`76952c0c`](https://github.com/pinojs/pino-pretty/commit/76952c0c3ed4a79c8270a0ef20d0efdf803e866b) | chore: upgrade strip-json-somments (#600) | pass | 0/28 | **0.0%** | 28 | 40.8s | 1.2x | yes |
| 2 | [`658af275`](https://github.com/pinojs/pino-pretty/commit/658af275bb12a1e388ac42e400b07bc5cec2d310) | chore: upgrade dateformat (#598) | pass | 0/28 | **0.0%** | 28 | 37.5s | 1.3x | yes |
| 3 | [`5b8132c8`](https://github.com/pinojs/pino-pretty/commit/5b8132c88c09bfe75705b3aa30715b12fbfd729c) | chore: remove coveralls  artifact in gh workflow (#599) | pass | 28/28 | **100.0%** | 0 | 4.0s | 12.3x | no |
| 4 | [`e459f793`](https://github.com/pinojs/pino-pretty/commit/e459f793be5c10ef356c8c7779f4cca593fd5e40) | fix: loosen up customPrettifiers typing constraints (#551) | pass | 28/28 | **100.0%** | 0 | 3.8s | 12.9x | no |
| 5 | [`c801ddd8`](https://github.com/pinojs/pino-pretty/commit/c801ddd86daf0f66844cad56c8eb53ffa967fd10) | test: move handle-custom-levels-names-opts.test.js to node test  | pass | 27/28 | **96.4%** | 1 | 3.3s | 14.9x | no |
| 6 | [`9e90903f`](https://github.com/pinojs/pino-pretty/commit/9e90903f8c44b66a20bba16401425d22b4ddec8d) | Bumped v13.1.0 | pass | 0/28 | **0.0%** | 28 | 37.5s | 1.3x | yes |
| 7 | [`ce5dd4e8`](https://github.com/pinojs/pino-pretty/commit/ce5dd4e8f40878027be90eedfdc3164c81bdfc0a) | Revert "chore: upgrade dateformat (#598)" (#607) | pass | 0/28 | **0.0%** | 28 | 38.0s | 1.3x | yes |
| 8 | [`776b0622`](https://github.com/pinojs/pino-pretty/commit/776b062233d85056154c1403babfefc9349a9351) | v13.1.1 | pass | 0/28 | **0.0%** | 28 | 48.3s | 1.0x | yes |
| 9 | [`f7469499`](https://github.com/pinojs/pino-pretty/commit/f7469499c368524be51f5bb264b13fb19799db38) | build(deps-dev): bump typescript from 5.8.3 to 5.9.2 (#609) | pass | 0/28 | **0.0%** | 28 | 42.2s | 1.1x | yes |
| 10 | [`f0a856f8`](https://github.com/pinojs/pino-pretty/commit/f0a856f82416df4dfb327b8407800e649eee313c) | build(deps): bump actions/checkout from 4 to 5 (#621) | pass | 28/28 | **100.0%** | 0 | 4.0s | 12.1x | no |
| 11 | [`0ed70bda`](https://github.com/pinojs/pino-pretty/commit/0ed70bda8ab7bc56afbff1bb451d3a07a39d668d) | build(deps-dev): bump tsd from 0.32.0 to 0.33.0 (#622) | pass | 0/28 | **0.0%** | 28 | 42.4s | 1.1x | yes |
| 12 | [`2c6bdcc8`](https://github.com/pinojs/pino-pretty/commit/2c6bdcc8cb799b1e304e73823173248a53369663) | fix: allow esm import for isColorSupported (#616) | pass | 28/28 | **100.0%** | 0 | 4.0s | 12.2x | no |
| 13 | [`6e8bf04d`](https://github.com/pinojs/pino-pretty/commit/6e8bf04dcf28dd3ce94b34953c06c57b667e9905) | Use neostandard and remove pre-commit (#624) | pass | 0/28 | **0.0%** | 28 | 46.6s | 1.0x | yes |
| 14 | [`f0373559`](https://github.com/pinojs/pino-pretty/commit/f0373559919ae9459283786a3327a202a61b560b) | fix: missing `property` on objectColorizer (#625) | pass | 24/28 | **85.7%** | 4 | 4.9s | 9.9x | no |
| 15 | [`6ee4d5d5`](https://github.com/pinojs/pino-pretty/commit/6ee4d5d5669cdbcc49bf41768279841007c17c39) | v13.1.2 | pass | 0/28 | **0.0%** | 28 | 44.5s | 1.1x | yes |
| 16 | [`ab0ccab7`](https://github.com/pinojs/pino-pretty/commit/ab0ccab7ccfe34884c002628d09e9d69ba1cc988) | Add in the README file a snippet to use pino-pretty only for dev | pass | 28/28 | **100.0%** | 0 | 3.1s | 15.7x | no |
| 17 | [`3b89a0c4`](https://github.com/pinojs/pino-pretty/commit/3b89a0c4fea48af57a8159ed1713327ee1609096) | build(deps): bump actions/setup-node from 4 to 6 (#626) | pass | 28/28 | **100.0%** | 0 | 3.5s | 13.8x | no |
| 18 | [`6d483182`](https://github.com/pinojs/pino-pretty/commit/6d483182fc93c18edd4b4f224eff213a0073e167) | build(deps-dev): bump borp from 0.20.2 to 0.21.0 (#627) | pass | 0/28 | **0.0%** | 28 | 39.3s | 1.2x | yes |
| 19 | [`932af852`](https://github.com/pinojs/pino-pretty/commit/932af852e177fd0f69ea169a37e867a3261aa28c) | build(deps-dev): bump pino from 9.14.0 to 10.1.0 (#628) | pass | 0/28 | **0.0%** | 28 | 45.9s | 1.1x | yes |
| 20 | [`47ffb45b`](https://github.com/pinojs/pino-pretty/commit/47ffb45b6ce2221787f5591c2058a26c69c1332d) | build(deps): bump pino-abstract-transport from 2.0.0 to 3.0.0 (# | pass | 0/28 | **0.0%** | 28 | 45.2s | 1.1x | yes |
| 21 | [`c06e2769`](https://github.com/pinojs/pino-pretty/commit/c06e27691c3043f9ec7182bd03a488d897d4fb44) | Update format-time.js documentation to match functionality (#632 | pass | 20/28 | **71.4%** | 8 | 6.0s | 8.1x | no |
| 22 | [`2cd9794f`](https://github.com/pinojs/pino-pretty/commit/2cd9794fa7321a96b768fb6bcc87a738ca1005f4) | build(deps): bump actions/checkout from 5 to 6 (#636) | pass | 28/28 | **100.0%** | 0 | 4.2s | 11.4x | no |
| 23 | [`70c73ea7`](https://github.com/pinojs/pino-pretty/commit/70c73ea737f02d4670e3c150730ee99734f90c46) | build(deps): bump fast-copy from 3.0.2 to 4.0.0 (#637) | pass | 0/28 | **0.0%** | 28 | 46.4s | 1.0x | yes |
| 24 | [`6afb5248`](https://github.com/pinojs/pino-pretty/commit/6afb5248cd94365ffb338a8f62002ddda32cd460) | fix: messageFormat print 0 value (#635) | pass | 24/28 | **85.7%** | 4 | 4.5s | 10.7x | no |
| 25 | [`08425cd4`](https://github.com/pinojs/pino-pretty/commit/08425cd48002674dc6b95a4dad51ae77ba1ec5d7) | v13.1.3 | pass | 0/28 | **0.0%** | 28 | 77.2s | 0.6x | yes |
| 26 | [`d009cd43`](https://github.com/pinojs/pino-pretty/commit/d009cd434afc48db495283ca5ee34b89ac602a93) | Minor updates (#638) | pass | 0/28 | **0.0%** | 28 | 39.0s | 1.2x | yes |
| 27 | [`f29eea0d`](https://github.com/pinojs/pino-pretty/commit/f29eea0deaa5aa42e62ff17a2d026e91e9430522) | build(deps): bump actions/cache from 4 to 5 (#639) | pass | 28/28 | **100.0%** | 0 | 4.5s | 10.8x | no |
| 28 | [`d7403e19`](https://github.com/pinojs/pino-pretty/commit/d7403e1954f587ac4261fd78745d7e20fa9449a6) | build(deps-dev): bump @types/node from 24.10.4 to 25.0.3 (#640) | pass | 0/28 | **0.0%** | 28 | 37.7s | 1.3x | yes |
| 29 | [`c0fd6089`](https://github.com/pinojs/pino-pretty/commit/c0fd60896e669b31cc07a9fdcace2e3db018564e) | Support "true" and "false" for boolean options (#642) | pass | 23/29 | **79.3%** | 6 | 6.6s | 7.4x | yes |
| 30 | [`5c3fbd0e`](https://github.com/pinojs/pino-pretty/commit/5c3fbd0e3974fd32e197f42ac913cc4b033b322b) | fix: Remove unused (and undocumented) `outputStream` option (#64 | pass | 23/29 | **79.3%** | 6 | 6.5s | 7.5x | no |
| 31 | [`0a26a670`](https://github.com/pinojs/pino-pretty/commit/0a26a6701dabe2cd288c830b8bba3bddcea331c7) | build(deps-dev): bump borp from 0.21.0 to 1.0.0 (#646) | pass | 0/29 | **0.0%** | 29 | 39.0s | 1.2x | yes |
| 32 | [`ccc5b69b`](https://github.com/pinojs/pino-pretty/commit/ccc5b69b9f8850fb5fcfcc671889a9b817380611) | fix: preserve newlines in messageFormat (#649) | pass | 27/29 | **93.1%** | 2 | 4.4s | 11.0x | no |
| 33 | [`a7d31e10`](https://github.com/pinojs/pino-pretty/commit/a7d31e1005f19e532df9e75df8f2722d1c8ca9ed) | chore: use TSTyche for type testing (#650) | pass | 0/29 | **0.0%** | 29 | 40.5s | 1.2x | yes |
| 34 | [`098ab374`](https://github.com/pinojs/pino-pretty/commit/098ab374ea86cbb690e6f06fb13026712256eae7) | chore: remove `coverage-map.js` (#652) | pass | 29/29 | **100.0%** | 0 | 4.0s | 12.1x | no |
| 35 | [`859b19fb`](https://github.com/pinojs/pino-pretty/commit/859b19fb20e12102d8f5921cdd7edacdb4a0fb7a) | build(deps-dev): bump neostandard from 0.12.2 to 0.13.0 (#654) | pass | 0/29 | **0.0%** | 29 | 62.7s | 0.8x | yes |
| 36 | [`3e701cbf`](https://github.com/pinojs/pino-pretty/commit/3e701cbffd8b1e25762b0390e30e550570bba865) | build(deps-dev): bump typescript from 5.9.3 to 6.0.2 (#655) | pass | 0/29 | **0.0%** | 29 | 32.0s | 1.5x | yes |
| 37 | [`c4c18409`](https://github.com/pinojs/pino-pretty/commit/c4c18409d8ad606a4763b3321721612eb31e81fc) | build(deps): bump sonic-boom from 4.2.1 to 5.0.0 (#656) | pass | 0/29 | **0.0%** | 29 | 26.3s | 1.8x | yes |
| 38 | [`d7138e1e`](https://github.com/pinojs/pino-pretty/commit/d7138e1e198ab2227a58be6b41ff248f2ad39765) | chore: remove legacy `.eslintrc` config (#657) | pass | 29/29 | **100.0%** | 0 | 3.0s | 16.2x | no |
| 39 | [`66313458`](https://github.com/pinojs/pino-pretty/commit/66313458a4b6182d719593a42e7903abedb1a405) | build(deps-dev): bump tstyche from 6.2.0 to 7.1.0 (#659) | pass | 0/29 | **0.0%** | 29 | 29.2s | 1.7x | yes |
| 40 | [`7bcb31ac`](https://github.com/pinojs/pino-pretty/commit/7bcb31ac45ed215ab216ff8a411b19e911d2c31a) | build(deps): bump actions/dependency-review-action from 4 to 5 ( | pass | 29/29 | **100.0%** | 0 | 3.5s | 13.8x | no |
| 41 | [`4e11bd7d`](https://github.com/pinojs/pino-pretty/commit/4e11bd7da10e760606e16f0ce61f801cad4897d6) | build(deps): bump actions/cache from 5 to 6 (#666) | pass | 29/29 | **100.0%** | 0 | 3.8s | 12.8x | no |
| 42 | [`a93ed108`](https://github.com/pinojs/pino-pretty/commit/a93ed108418d64c089ba9474cc96685dc2e417f2) | build(deps-dev): bump @types/node from 25.9.4 to 26.0.1 (#669) | pass | 0/29 | **0.0%** | 29 | 34.9s | 1.4x | yes |
| 43 | [`87ed39f6`](https://github.com/pinojs/pino-pretty/commit/87ed39f620160e0e1ccb6edf36c2901f8d5de741) | fix: strip unsafe terminal control characters (#671) | pass | 16/30 | **53.3%** | 14 | 5.8s | 8.4x | no |
| 44 | [`253c18ba`](https://github.com/pinojs/pino-pretty/commit/253c18ba7d760616fecfcf4905303b97155482dc) | ignore ai | pass | 30/30 | **100.0%** | 0 | 3.2s | 15.3x | no |
| 45 | [`5b7c15c9`](https://github.com/pinojs/pino-pretty/commit/5b7c15c92d2e23c8742737cb9affaa138e6ba222) | docs: add security policy (#670) | pass | 30/30 | **100.0%** | 0 | 4.1s | 11.8x | no |
| 46 | [`0ebe244e`](https://github.com/pinojs/pino-pretty/commit/0ebe244e63619f7ec5fd0abb9e89f5038cfd25dd) | build(deps): bump actions/setup-node from 6 to 7 (#673) | pass | 30/30 | **100.0%** | 0 | 4.4s | 10.9x | no |
| 47 | [`ce577713`](https://github.com/pinojs/pino-pretty/commit/ce577713de80fe1ff1b2646aa027d9f2a2aace6f) | fix: support nested keys in the include filter (#677) | pass | 22/30 | **73.3%** | 8 | 6.0s | 8.0x | no |
| 48 | [`67763018`](https://github.com/pinojs/pino-pretty/commit/67763018981ed8dea549e67b76fcf6994dadc070) | v13.2.0 | pass | 0/30 | **0.0%** | 30 | 31.4s | 1.5x | yes |
| 49 | [`10aba398`](https://github.com/pinojs/pino-pretty/commit/10aba398031e27455ece28398b13e92678f6c249) | Delete .github/dependabot.yml (#684) | pass | 30/30 | **100.0%** | 0 | 3.2s | 15.1x | no |
| 50 | [`64cc8467`](https://github.com/pinojs/pino-pretty/commit/64cc846787cd57c433aa0c5bfbd13944093ee3bf) | Fixes jsdoc and adds verification in CI (#698) | pass | 0/30 | **0.0%** | 30 | 38.4s | 1.3x | yes |
