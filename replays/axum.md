# tokio-rs/axum (50 Real Consecutive PRs)

Upstream: https://github.com/tokio-rs/axum  
Base commit: `9f1226db` (12 test units, full baseline: `78.3s`)

## Highlighted Terminal Replays

### PR #22: `47399621` (66.7% skipped)

Commit: [47399621](https://github.com/tokio-rs/axum/commit/47399621c4017601ea493cd63c3af581f4fb33e3) axum-extra: reject byte-range specs with leading plus sign or whitespace (#3994)

```text
$ git checkout -b pr-22 47399621
$ land merge pr-22 --onto main
landed:  pr-22
tests:   8 carried, 4 ran / 12 total (66.7% skipped)
wall:    30.6s (full suite baseline: 78.3s, 2.6x faster)
```

### PR #36: `bf4cead8` (66.7% skipped)

Commit: [bf4cead8](https://github.com/tokio-rs/axum/commit/bf4cead873919e7317192b40c6f2b47ba2c5bdff) fix(axum-extra): return 413 when multipart body is limited more than once (#4023)

```text
$ git checkout -b pr-36 bf4cead8
$ land merge pr-36 --onto main
landed:  pr-36
tests:   8 carried, 4 ran / 12 total (66.7% skipped)
wall:    32.0s (full suite baseline: 78.3s, 2.4x faster)
```

### PR #48: `ad697e7a` (66.7% skipped)

Commit: [ad697e7a](https://github.com/tokio-rs/axum/commit/ad697e7a04ae95ea4f25b47189c3b368d3ac683b) pick most specific cookie (#4045)

```text
$ git checkout -b pr-48 ad697e7a
$ land merge pr-48 --onto main
landed:  pr-48
tests:   8 carried, 4 ran / 12 total (66.7% skipped)
wall:    32.6s (full suite baseline: 78.3s, 2.4x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`a000c300`](https://github.com/tokio-rs/axum/commit/a000c300848c0be7ba0f63ebabd5dbe0f6643067) | axum-core: fix body stream size hints (#3925) | pass | 0/12 | **0.0%** | 12 | 40.3s | 1.9x | no |
| 2 | [`61849628`](https://github.com/tokio-rs/axum/commit/618496288c41da835683ec149432c4869722779f) | axum: drop tower-log from the default features (#3928) | pass | 0/12 | **0.0%** | 12 | 86.9s | 0.9x | yes |
| 3 | [`dcfd5e34`](https://github.com/tokio-rs/axum/commit/dcfd5e3442b2a8b021ccc954501157ebd602d2a2) | Update tungstenite version to 0.30.0 (#3935) | pass | 0/12 | **0.0%** | 12 | 72.4s | 1.1x | yes |
| 4 | [`e57b547e`](https://github.com/tokio-rs/axum/commit/e57b547eb95de74b73b34719dd5926254a085634) | axum: Remove framing headers from successful CONNECT responses ( | pass | 0/12 | **0.0%** | 12 | 44.2s | 1.8x | no |
| 5 | [`d8c4780f`](https://github.com/tokio-rs/axum/commit/d8c4780f9630191ffe4bbb7eac9813ed6bc3700f) | chore(deps): bump release-plz/action from 0.5.139 to 0.5.141 (#3 | pass | 12/12 | **100.0%** | 0 | 3.5s | 22.3x | no |
| 6 | [`3e719779`](https://github.com/tokio-rs/axum/commit/3e7197792731a9d263f85693e5d7f42e4e517047) | chore(deps): bump crate-ci/typos from 1.50.3 to 1.51.1 (#3940) | pass | 12/12 | **100.0%** | 0 | 4.0s | 19.4x | no |
| 7 | [`82957678`](https://github.com/tokio-rs/axum/commit/82957678867010f908ac2a5433b920906aecc0d7) | chore(deps): bump dtolnay/rust-toolchain from 7e38f4b43b4db5c8dd | pass | 12/12 | **100.0%** | 0 | 3.6s | 21.4x | no |
| 8 | [`fc78d5bc`](https://github.com/tokio-rs/axum/commit/fc78d5bcdb276bd6fb53cf2db55e91757eabb469) | Revert "chore(deps): bump release-plz/action from 0.5.139 to 0.5 | pass | 12/12 | **100.0%** | 0 | 3.5s | 22.1x | no |
| 9 | [`86aa6153`](https://github.com/tokio-rs/axum/commit/86aa6153e47b7862737acdcfe3a0eb3a162b939a) | axum-macros: use std::futures::ready in typed-path (#3963) | pass | 0/12 | **0.0%** | 12 | 40.2s | 1.9x | no |
| 10 | [`bf368499`](https://github.com/tokio-rs/axum/commit/bf3684991a586fe19a093f493dc07f5d4546ea57) | chore(deps): resolve RustSec advisories in lockfiles (#3977) | pass | 0/12 | **0.0%** | 12 | 84.3s | 0.9x | yes |
| 11 | [`ff653461`](https://github.com/tokio-rs/axum/commit/ff653461168d8fd292bce78d9488d1e30cf9cfa0) | axum-macros: fix debug_handler treating Parts as a body extracto | pass | 0/12 | **0.0%** | 12 | 52.8s | 1.5x | no |
| 12 | [`e70ce80d`](https://github.com/tokio-rs/axum/commit/e70ce80de00167019164c791a7df93f00b3e6fdc) | axum-extra: keep non-ASCII filenames in Attachment (#3978) | pass | 8/12 | **66.7%** | 4 | 84.7s | 0.9x | no |
| 13 | [`bebe175c`](https://github.com/tokio-rs/axum/commit/bebe175c334d2a4154b32cd9e477274c2aab5953) | axum-extra: don't leave a trailing `?` in TypedPath query params | pass | 8/12 | **66.7%** | 4 | 39.4s | 2.0x | no |
| 14 | [`40d061fd`](https://github.com/tokio-rs/axum/commit/40d061fdacd468217c7a609bede16357276b6c40) | feat(axum-extra)!: make Range responses RFC-compliant for FileSt | pass | 0/12 | **0.0%** | 12 | 86.5s | 0.9x | no |
| 15 | [`4cc51a96`](https://github.com/tokio-rs/axum/commit/4cc51a96df444592ec8276738d4ccd1202e6150d) | axum(serve): Set TCP_NODELAY on accepted TCP connections (#3984) | pass | 0/12 | **0.0%** | 12 | 124.0s | 0.6x | no |
| 16 | [`1a25995c`](https://github.com/tokio-rs/axum/commit/1a25995c13a621b627385a9b91c97583b9a6bcb0) | axum,axum-extra: speed up Json response generation by using Vec  | pass | 0/12 | **0.0%** | 12 | 56.6s | 1.4x | no |
| 17 | [`ff31497b`](https://github.com/tokio-rs/axum/commit/ff31497b0739879354018777cfedfa71e96ab14d) | axum: Finalize a served Router once instead of per connection (# | pass | 0/12 | **0.0%** | 12 | 53.3s | 1.5x | no |
| 18 | [`d5fc68dd`](https://github.com/tokio-rs/axum/commit/d5fc68ddf21e91394b5a5bb7699032bbb16f60c1) | chore(deps): bump release-plz/action from 0.5.139 to 0.5.148 (#3 | pass | 12/12 | **100.0%** | 0 | 4.1s | 19.0x | no |
| 19 | [`edf56ea1`](https://github.com/tokio-rs/axum/commit/edf56ea195d87ed44370c64cf2ae5500ef7a990b) | chore(deps): bump crate-ci/typos from 1.51.1 to 1.52.0 (#3996) | pass | 12/12 | **100.0%** | 0 | 4.0s | 19.6x | no |
| 20 | [`85b93722`](https://github.com/tokio-rs/axum/commit/85b937226cc947208289679e2ad57d7411b47552) | docs: fix dead CI badge links and http::Request link (#3995) | pass | 0/12 | **0.0%** | 12 | 60.1s | 1.3x | no |
| 21 | [`05113974`](https://github.com/tokio-rs/axum/commit/0511397412245b9e257f01d5cc9acd17bd1327d8) | axum-extra: only track the error path once deserialization has f | pass | 8/12 | **66.7%** | 4 | 39.2s | 2.0x | no |
| 22 | [`47399621`](https://github.com/tokio-rs/axum/commit/47399621c4017601ea493cd63c3af581f4fb33e3) | axum-extra: reject byte-range specs with leading plus sign or wh | pass | 8/12 | **66.7%** | 4 | 30.6s | 2.6x | no |
| 23 | [`fc9aae61`](https://github.com/tokio-rs/axum/commit/fc9aae614c069ac2114874786fc7381e42fced1b) | docs: point README MSRV sections at rust-version (#3989) | pass | 0/12 | **0.0%** | 12 | 81.0s | 1.0x | no |
| 24 | [`9ef7944f`](https://github.com/tokio-rs/axum/commit/9ef7944fa534eb7aae8048a2a6a514adc1bf8207) | axum-extra: read in 64 KiB chunks in AsyncReadBody (#3991) | pass | 8/12 | **66.7%** | 4 | 33.8s | 2.3x | no |
| 25 | [`3ebdbe68`](https://github.com/tokio-rs/axum/commit/3ebdbe686c3d828dd8daff49c1a0d1516f102a02) | axum: Reduce async 'stack' size of Next::run (#3998) | pass | 0/12 | **0.0%** | 12 | 56.0s | 1.4x | no |
| 26 | [`2449f160`](https://github.com/tokio-rs/axum/commit/2449f1600c6626a9b8b7dbcc3500bf64995968e1) | chore(deps): bump dtolnay/rust-toolchain from e2a55d2ffb04f378e9 | pass | 12/12 | **100.0%** | 0 | 3.9s | 19.9x | no |
| 27 | [`36d38c4c`](https://github.com/tokio-rs/axum/commit/36d38c4cf2766cd7313dd53d808f30546ee36b1e) | chore(deps): bump crate-ci/typos from 1.52.0 to 1.52.2 (#4003) | pass | 12/12 | **100.0%** | 0 | 3.3s | 23.6x | no |
| 28 | [`8d60d69e`](https://github.com/tokio-rs/axum/commit/8d60d69eb195dad2f983926ab11fc91a79b98e06) | axum-extra: use memmem for the multipart boundary check (#3975) | pass | 0/12 | **0.0%** | 12 | 121.8s | 0.6x | yes |
| 29 | [`bfa66864`](https://github.com/tokio-rs/axum/commit/bfa66864176ffc03e508d8a8afd33c2e626ac38d) | axum: Add runtime test for serve with ConnectInfo (#4004) | pass | 0/12 | **0.0%** | 12 | 71.3s | 1.1x | no |
| 30 | [`7baf4258`](https://github.com/tokio-rs/axum/commit/7baf42584a519af50cf4fdb7844b9434e9fe75fa) | fid advisories (#4007) | pass | 0/12 | **0.0%** | 12 | 275.4s | 0.3x | yes |
| 31 | [`8d8944e6`](https://github.com/tokio-rs/axum/commit/8d8944e6db1a74e671e298aa9bbbd98f8c5e7022) | axum-extra: read files in 64 KiB chunks in FileStream (#3973) | pass | 8/12 | **66.7%** | 4 | 130.8s | 0.6x | no |
| 32 | [`14122eab`](https://github.com/tokio-rs/axum/commit/14122eabe0737feae08bce661683bf41b476ab0c) | Fix multipart 500 on nested body limits (#3897) | pass | 6/12 | **50.0%** | 6 | 52.5s | 1.5x | no |
| 33 | [`9e517ad7`](https://github.com/tokio-rs/axum/commit/9e517ad7dfb07013d24fdc2839ad0911aaf11d66) | axum: extract `axum::serve` and friends into new `tower-serve` c | pass | 0/12 | **0.0%** | 12 | 84.6s | 0.9x | yes |
| 34 | [`0936b242`](https://github.com/tokio-rs/axum/commit/0936b2424d6a178010c96ff5e2caa104a9bb151d) | feat: refuse trailing slashes in nest (#3981) | pass | 0/12 | **0.0%** | 12 | 53.9s | 1.5x | no |
| 35 | [`216d1aeb`](https://github.com/tokio-rs/axum/commit/216d1aebdd00e94fcd0ca0af8561dcdc42a899de) | docs: fix typo in changelogs (#4014) | pass | 12/12 | **100.0%** | 0 | 4.1s | 19.2x | no |
| 36 | [`bf4cead8`](https://github.com/tokio-rs/axum/commit/bf4cead873919e7317192b40c6f2b47ba2c5bdff) | fix(axum-extra): return 413 when multipart body is limited more  | pass | 8/12 | **66.7%** | 4 | 32.0s | 2.4x | no |
| 37 | [`5b840d29`](https://github.com/tokio-rs/axum/commit/5b840d2990488f92ad741a670101e6ff85ca45f0) | axum: avoid panics on unsupported nested path values (#3951) | pass | 0/12 | **0.0%** | 12 | 48.5s | 1.6x | no |
| 38 | [`d7d4a363`](https://github.com/tokio-rs/axum/commit/d7d4a363d90f0d47eb3658939bd2c17e25b8ce3d) | Avoid inferring Content-Length for 1xx, 204, and 304 responses ( | pass | 0/12 | **0.0%** | 12 | 70.9s | 1.1x | no |
| 39 | [`b11fc6a4`](https://github.com/tokio-rs/axum/commit/b11fc6a467eec167f229cd245bc0df0de79c31c8) | axum-core: force status on response part errors (#3934) | pass | 0/12 | **0.0%** | 12 | 54.6s | 1.4x | no |
| 40 | [`9d0c417f`](https://github.com/tokio-rs/axum/commit/9d0c417f08036b91174971dab4ed562e15a418c1) | tower-serve: use per-connection cancellation tokens in `axum::se | pass | 0/12 | **0.0%** | 12 | 101.8s | 0.8x | yes |
| 41 | [`42236ec2`](https://github.com/tokio-rs/axum/commit/42236ec2c233195154e22a454ba76af4cf7e35ac) | axum: Share layered route services through an Arc (#3915) | pass | 0/12 | **0.0%** | 12 | 55.4s | 1.4x | no |
| 42 | [`fc420412`](https://github.com/tokio-rs/axum/commit/fc42041259aa0d72320be2ef7b313a3a1fbc648e) | axum: fix MatchedPath for the root route of a nest_service'd rou | pass | 0/12 | **0.0%** | 12 | 52.3s | 1.5x | no |
| 43 | [`ea3c60f4`](https://github.com/tokio-rs/axum/commit/ea3c60f4aea95a36cffb9919274098311cc1f92b) | fix cargo deny (#4036) | pass | 0/12 | **0.0%** | 12 | 94.2s | 0.8x | yes |
| 44 | [`dea772ac`](https://github.com/tokio-rs/axum/commit/dea772ac440eb76b1362eb0c60b6a2b76c6eb383) | chore(deps): bump release-plz/action from 0.5.148 to 0.5.149 (#4 | pass | 12/12 | **100.0%** | 0 | 4.3s | 18.2x | no |
| 45 | [`d88cac27`](https://github.com/tokio-rs/axum/commit/d88cac276b55d3bb168896ed69b7403feeaa822d) | chore(deps): bump crate-ci/typos from 1.52.2 to 1.53.0 (#4034) | pass | 12/12 | **100.0%** | 0 | 3.4s | 23.1x | no |
| 46 | [`7b4c83c9`](https://github.com/tokio-rs/axum/commit/7b4c83c96fd596f61ca787d0b64cc79b542b5b59) | Fix warnings from new cargo lints (#4029) | pass | 0/12 | **0.0%** | 12 | 104.4s | 0.7x | yes |
| 47 | [`9864194e`](https://github.com/tokio-rs/axum/commit/9864194e98bcbbf6452818dfa39ba20f1b6739b1) | examples: Update to axum-server 0.9 (#4028) | pass | 12/12 | **100.0%** | 0 | 10.8s | 7.3x | yes |
| 48 | [`ad697e7a`](https://github.com/tokio-rs/axum/commit/ad697e7a04ae95ea4f25b47189c3b368d3ac683b) | pick most specific cookie (#4045) | pass | 8/12 | **66.7%** | 4 | 32.6s | 2.4x | no |
| 49 | [`ff033a16`](https://github.com/tokio-rs/axum/commit/ff033a165a5455a6545e8aba928b7123987467ef) | examples: Update to minijinja 3 (#4046) | pass | 12/12 | **100.0%** | 0 | 3.8s | 20.4x | yes |
| 50 | [`8e3a1e68`](https://github.com/tokio-rs/axum/commit/8e3a1e68a935692cb951d45da7b32f66b034e93f) | examples: Update to tokio-tungstenite 0.30 (#4048) | pass | 12/12 | **100.0%** | 0 | 4.2s | 18.5x | yes |
