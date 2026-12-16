# mitsuhiko/minijinja (50 Real Consecutive PRs)

Upstream: https://github.com/mitsuhiko/minijinja  
Base commit: `1a00219e` (35 test units, full baseline: `179.0s`)

## Highlighted Terminal Replays

### PR #15: `9636f7cf` (97.1% skipped)

Commit: [9636f7cf](https://github.com/mitsuhiko/minijinja/commit/9636f7cf5da45cf6f2e480252a267f53d8e09a84) ci: build Apple Silicon release binaries on macos-15

```text
$ git checkout -b pr-15 9636f7cf
$ land merge pr-15 --onto main
landed:  pr-15
tests:   34 carried, 1 ran / 35 total (97.1% skipped)
wall:    12.2s (full suite baseline: 179.0s, 14.7x faster)
```

### PR #11: `713cb010` (88.6% skipped)

Commit: [713cb010](https://github.com/mitsuhiko/minijinja/commit/713cb0103382e69fbd37cb661aa687f01b94b868) fix(go): keep map keys as values in insertion order like Rust (#1022)

```text
$ git checkout -b pr-11 713cb010
$ land merge pr-11 --onto main
landed:  pr-11
tests:   31 carried, 4 ran / 35 total (88.6% skipped)
wall:    7.6s (full suite baseline: 179.0s, 23.4x faster)
```

### PR #26: `add61dcf` (88.6% skipped)

Commit: [add61dcf](https://github.com/mitsuhiko/minijinja/commit/add61dcf0f673889ff0a6c78329bc0b68e451daa) fix(contrib): split lines on all of Python's line boundaries in splitlines (#1039)

```text
$ git checkout -b pr-26 add61dcf
$ land merge pr-26 --onto main
landed:  pr-26
tests:   31 carried, 4 ran / 35 total (88.6% skipped)
wall:    22.7s (full suite baseline: 179.0s, 7.9x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`b5076b34`](https://github.com/mitsuhiko/minijinja/commit/b5076b34ae10cb715625c7f7f1c22c06f7052be3) | perf: speed up the title filter and string concatenation (#1016) | pass | 0/35 | **0.0%** | 35 | 28.6s | 6.3x | no |
| 2 | [`47a87302`](https://github.com/mitsuhiko/minijinja/commit/47a87302165fec40d7c0ffa78d9adddbc1d4d3b8) | Fix reverse of maps and reversible iterables, allow last on maps | pass | 25/35 | **71.4%** | 10 | 25.5s | 7.0x | no |
| 3 | [`3038815c`](https://github.com/mitsuhiko/minijinja/commit/3038815c48f8dce75a1a345b094812efa136dd43) | Repeat strings and sequences zero times for a negative count (#1 | pass | 21/35 | **60.0%** | 14 | 26.8s | 6.7x | no |
| 4 | [`77d2293c`](https://github.com/mitsuhiko/minijinja/commit/77d2293c9f6478ccceacaa05c890e1f83b1739db) | fix(go): compare maps by their key-value pairs like Rust (#1018) | pass | 35/35 | **100.0%** | 0 | 4.5s | 40.2x | no |
| 5 | [`c15e9475`](https://github.com/mitsuhiko/minijinja/commit/c15e9475c1723623ed4335b1f5de8713bae2275c) | fix(go): handle integers outside the 64-bit range in the even, o | pass | 30/35 | **85.7%** | 5 | 24.1s | 7.4x | no |
| 6 | [`cbf2737f`](https://github.com/mitsuhiko/minijinja/commit/cbf2737f5a57b3f9fd248b2037789a27428a9181) | Return the first of equal items from max and label groupby group | pass | 0/35 | **0.0%** | 35 | 25.8s | 6.9x | no |
| 7 | [`0b3884dd`](https://github.com/mitsuhiko/minijinja/commit/0b3884ddf949514887faa1a5fbd296365dec6926) | Escape the unsafe side when concatenating safe strings (#1020) | pass | 0/35 | **0.0%** | 35 | 27.6s | 6.5x | no |
| 8 | [`414ab0f8`](https://github.com/mitsuhiko/minijinja/commit/414ab0f8e68ea23d8794b0fe7a85351776c7edcf) | Align none and undefined handling of sequence filters with Jinja | pass | 0/35 | **0.0%** | 35 | 21.4s | 8.4x | no |
| 9 | [`c8911a42`](https://github.com/mitsuhiko/minijinja/commit/c8911a42229e35cd0b875e96e8647b3a1f93f11d) | Fix final sigma, titlecase and special casing in case filters (# | pass | 26/35 | **74.3%** | 9 | 23.4s | 7.6x | no |
| 10 | [`8267a6dc`](https://github.com/mitsuhiko/minijinja/commit/8267a6dc0af10cfee822d7ac760ddd6aec0a7ac2) | Fix integer math between 2**127 and 2**128, negating the smalles | pass | 0/35 | **0.0%** | 35 | 23.0s | 7.8x | no |
| 11 | [`713cb010`](https://github.com/mitsuhiko/minijinja/commit/713cb0103382e69fbd37cb661aa687f01b94b868) | fix(go): keep map keys as values in insertion order like Rust (# | pass | 31/35 | **88.6%** | 4 | 7.6s | 23.4x | no |
| 12 | [`485e3927`](https://github.com/mitsuhiko/minijinja/commit/485e392765472fdec58ae110da525492e5132c0e) | Compact the unreleased changelog | pass | 35/35 | **100.0%** | 0 | 5.0s | 36.0x | no |
| 13 | [`f488d941`](https://github.com/mitsuhiko/minijinja/commit/f488d941b9cadd9c39c3eb23d8ea238fd50864f5) | Keep the signature of filters::replace | pass | 27/35 | **77.1%** | 8 | 28.1s | 6.4x | no |
| 14 | [`92956d06`](https://github.com/mitsuhiko/minijinja/commit/92956d06cd6a423a7669e87a2401453d3edeade1) | chore(release): 3.1.0 | pass | 0/35 | **0.0%** | 35 | 64.2s | 2.8x | yes |
| 15 | [`9636f7cf`](https://github.com/mitsuhiko/minijinja/commit/9636f7cf5da45cf6f2e480252a267f53d8e09a84) | ci: build Apple Silicon release binaries on macos-15 | pass | 34/35 | **97.1%** | 1 | 12.2s | 14.7x | no |
| 16 | [`cfe14b71`](https://github.com/mitsuhiko/minijinja/commit/cfe14b71827074836dd53fd0a54c621723e28900) | fix(go): reject invalid indent and tojson widths (#1025) | pass | 35/35 | **100.0%** | 0 | 5.7s | 31.6x | no |
| 17 | [`5a4ce7ec`](https://github.com/mitsuhiko/minijinja/commit/5a4ce7ec954ed32e0d3e82e9c3bafa44f01283f1) | fix(py): respect strict undefined behavior in length and count | pass | 0/35 | **0.0%** | 35 | 31.7s | 5.6x | no |
| 18 | [`1adf0fb8`](https://github.com/mitsuhiko/minijinja/commit/1adf0fb87cc64d27ef5b229ed29293353eeea7ec) | fix: match Rust for slice and range integer arguments (#1027) | pass | 0/35 | **0.0%** | 35 | 28.5s | 6.3x | no |
| 19 | [`86e17fee`](https://github.com/mitsuhiko/minijinja/commit/86e17fee3244a8cd6e013b9d85c2f3e0300e85d9) | fix(go): compare none with none and undefined with undefined lik | pass | 35/35 | **100.0%** | 0 | 5.1s | 34.9x | no |
| 20 | [`a372dfbd`](https://github.com/mitsuhiko/minijinja/commit/a372dfbd006133da821dba60399b1c94590f4946) | chore(lint): fix needless_bool clippy lint in lexer | pass | 8/35 | **22.9%** | 27 | 29.3s | 6.1x | no |
| 21 | [`cc1d47f2`](https://github.com/mitsuhiko/minijinja/commit/cc1d47f2bc1ff53a96edc65342d0893a341fb641) | fix: report the length of a string when looping over it (#1037) | pass | 13/35 | **37.1%** | 22 | 25.6s | 7.0x | no |
| 22 | [`1763e1a0`](https://github.com/mitsuhiko/minijinja/commit/1763e1a0d2a0d9c484d9b24e33274dd7fc780171) | fix(contrib): detect comments after unterminated entities in str | pass | 25/35 | **71.4%** | 10 | 24.0s | 7.5x | no |
| 23 | [`707e146e`](https://github.com/mitsuhiko/minijinja/commit/707e146ef83eb134eac1ede4419c28bc5c8298f1) | fix: capture namespaces assigned to in macros (#1038) | pass | 26/35 | **74.3%** | 9 | 28.6s | 6.3x | no |
| 24 | [`e41d166b`](https://github.com/mitsuhiko/minijinja/commit/e41d166bd965e80c279b8988c830816901e4863a) | feat(contrib): accept positional arguments in truncate and wordw | pass | 0/35 | **0.0%** | 35 | 55.8s | 3.2x | no |
| 25 | [`42cab1b3`](https://github.com/mitsuhiko/minijinja/commit/42cab1b3d60bea4157a12afc11a968c39c616fa0) | fix: keep ~ unescaped in the urlencode filter (#1043) | pass | 31/35 | **88.6%** | 4 | 30.5s | 5.9x | no |
| 26 | [`add61dcf`](https://github.com/mitsuhiko/minijinja/commit/add61dcf0f673889ff0a6c78329bc0b68e451daa) | fix(contrib): split lines on all of Python's line boundaries in  | pass | 31/35 | **88.6%** | 4 | 22.7s | 7.9x | no |
| 27 | [`bb8d8136`](https://github.com/mitsuhiko/minijinja/commit/bb8d8136f2e31881725a2b9efd62f204ab8aa3f4) | feat: accept a string as the width of the indent filter (#1044) | pass | 28/35 | **80.0%** | 7 | 37.3s | 4.8x | no |
| 28 | [`856d8933`](https://github.com/mitsuhiko/minijinja/commit/856d89333752cfbd4b64bcbe46ba102e316dad71) | fix: format integers in the format filter like Python (#1042) | pass | 25/35 | **71.4%** | 10 | 35.0s | 5.1x | no |
| 29 | [`26ecba5c`](https://github.com/mitsuhiko/minijinja/commit/26ecba5ca4e735f137bd19f17cfbad9e780faf08) | fix: scope assignments in autoescape, filter and set blocks (#10 | pass | 0/35 | **0.0%** | 35 | 57.5s | 3.1x | no |
| 30 | [`3fca7b79`](https://github.com/mitsuhiko/minijinja/commit/3fca7b794af3fd37d5010b8a02dd91ae3460b71c) | feat: accept positional arguments in sort, dictsort, unique, min | pass | 0/35 | **0.0%** | 35 | 43.0s | 4.2x | no |
| 31 | [`a31c2a06`](https://github.com/mitsuhiko/minijinja/commit/a31c2a06e235534427431b5daf5cad4fb1efee09) | docs: fix typo in readme (#1047) | pass | 35/35 | **100.0%** | 0 | 5.9s | 30.3x | no |
| 32 | [`fd1bb439`](https://github.com/mitsuhiko/minijinja/commit/fd1bb4393abe5a5c0e9f069e5cc871bd7859c137) | fix: evaluate macro argument defaults after binding all argument | pass | 22/35 | **62.9%** | 13 | 40.0s | 4.5x | no |
| 33 | [`faf79368`](https://github.com/mitsuhiko/minijinja/commit/faf79368335d5df81f83a00da764d08e1223fc75) | fix: accept a dict and keyword arguments together in namespace() | pass | 0/35 | **0.0%** | 35 | 44.4s | 4.0x | no |
| 34 | [`7ae5fe42`](https://github.com/mitsuhiko/minijinja/commit/7ae5fe425744d9f18df44cc36eb2c0c6627cd009) | fix: support base 0 in the int filter (#1051) | pass | 30/35 | **85.7%** | 5 | 38.3s | 4.7x | no |
| 35 | [`0b1ab49c`](https://github.com/mitsuhiko/minijinja/commit/0b1ab49c78820fbd3e838e515c99b32d44729942) | fix: accept binary as a keyword argument in filesizeformat (#105 | pass | 0/35 | **0.0%** | 35 | 63.0s | 2.8x | no |
| 36 | [`d1df4dd2`](https://github.com/mitsuhiko/minijinja/commit/d1df4dd2be5e65477acd9afb195ff3985c7e6be6) | fix: keep wordwrap from starting with an empty line after leadin | pass | 25/35 | **71.4%** | 10 | 25.6s | 7.0x | no |
| 37 | [`9565a56a`](https://github.com/mitsuhiko/minijinja/commit/9565a56a9977f23c0fccd4b47f6c3958a73163ea) | fix: take cycler values as arguments and add reset() and current | pass | 0/35 | **0.0%** | 35 | 49.7s | 3.6x | no |
| 38 | [`176da833`](https://github.com/mitsuhiko/minijinja/commit/176da83320f6fe2c11eef28057133aec5864776d) | fix: evaluate with-block assignments against outer scope (#1056) | pass | 10/35 | **28.6%** | 25 | 36.7s | 4.9x | no |
| 39 | [`ba6e98b5`](https://github.com/mitsuhiko/minijinja/commit/ba6e98b532fdfa98c8983e64123c8944a8644d7b) | fix: count characters, not bytes, for the width in format and st | pass | 28/35 | **80.0%** | 7 | 38.7s | 4.6x | no |
| 40 | [`19f6227b`](https://github.com/mitsuhiko/minijinja/commit/19f6227b200026ade01de310100065b1c4e1330e) | fix: fail on loop.cycle() without arguments instead of panicking | pass | 28/35 | **80.0%** | 7 | 39.0s | 4.6x | no |
| 41 | [`1789b2bf`](https://github.com/mitsuhiko/minijinja/commit/1789b2bfcb0994ec748c831d83e8608cf79cb9b6) | perf: compare strings case-insensitively without allocating (#10 | pass | 25/35 | **71.4%** | 10 | 37.7s | 4.7x | no |
| 42 | [`8fcdab5b`](https://github.com/mitsuhiko/minijinja/commit/8fcdab5be1c6aaecacd256bf7ea77d14423b693c) | perf: skip building an error when coercing non-integers (#1061) | pass | 12/35 | **34.3%** | 23 | 41.6s | 4.3x | no |
| 43 | [`04cfd809`](https://github.com/mitsuhiko/minijinja/commit/04cfd809a71d6cb82b2c05ba3a6350cb83694bfb) | fix: accept Unicode whitespace inside blocks (#1083) | pass | 0/35 | **0.0%** | 35 | 74.0s | 2.4x | no |
| 44 | [`11f3b6dc`](https://github.com/mitsuhiko/minijinja/commit/11f3b6dcbb668fd095a8d63741ac3fa4743fbd7d) | fix(go): preserve line breaks in tojson with zero indent (#1082) | pass | 35/35 | **100.0%** | 0 | 6.9s | 26.0x | no |
| 45 | [`be2e333e`](https://github.com/mitsuhiko/minijinja/commit/be2e333e8ea0627e37a35344a6f0f8ef75764f9a) | Match Rust split semantics for empty separators in Go (#1081) | pass | 35/35 | **100.0%** | 0 | 5.8s | 30.7x | no |
| 46 | [`158fe085`](https://github.com/mitsuhiko/minijinja/commit/158fe0854c79469d9aa1d5e60f52aea5fa7deb36) | fix: evaluate any expression in {% do %} (#1072) | pass | 0/35 | **0.0%** | 35 | 46.8s | 3.8x | no |
| 47 | [`6ee33a42`](https://github.com/mitsuhiko/minijinja/commit/6ee33a42da278cbd2a18860d960fa1e56fdd5d65) | fix(go): format floats like Python in the format filter (#1069) | pass | 35/35 | **100.0%** | 0 | 6.4s | 28.0x | no |
| 48 | [`6bbfe4a4`](https://github.com/mitsuhiko/minijinja/commit/6bbfe4a4fda3598974060c8968db430b8bacdd3e) | fix(contrib): keep XorShiftRng::random strictly below 1.0 (#1068 | pass | 31/35 | **88.6%** | 4 | 24.3s | 7.4x | no |
| 49 | [`fc5120af`](https://github.com/mitsuhiko/minijinja/commit/fc5120afa901d58042d638113d3a7b8a3f4e9fe8) | fix: accept whitespace and underscores in the int and float filt | pass | 30/35 | **85.7%** | 5 | 41.7s | 4.3x | no |
| 50 | [`f42734b6`](https://github.com/mitsuhiko/minijinja/commit/f42734b6e4458aa3bfc8c7b8a05ea4eb84f474db) | fix: truncate floats for %d and %i in the format filter (#1066) | pass | 0/35 | **0.0%** | 35 | 54.9s | 3.3x | no |
