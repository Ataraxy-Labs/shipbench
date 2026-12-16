# expressjs/express (50 Real Consecutive PRs)

Upstream: https://github.com/expressjs/express  
Base commit: `e5099198` (88 test units, full baseline: `33.3s`)

## Highlighted Terminal Replays

### PR #47: `1c6f1b0f` (91.0% skipped)

Commit: [1c6f1b0f](https://github.com/expressjs/express/commit/1c6f1b0fe4000977b9a7b4f34097e4d527dd9824) test: expand coverage for request, response and view behavior (#7112)

```text
$ git checkout -b pr-47 1c6f1b0f
$ land merge pr-47 --onto main
landed:  pr-47
tests:   81 carried, 8 ran / 89 total (91.0% skipped)
wall:    5.4s (full suite baseline: 33.3s, 6.1x faster)
```

### PR #13: `90ec6206` (72.7% skipped)

Commit: [90ec6206](https://github.com/expressjs/express/commit/90ec6206d3275fdf2787f2028c6f48a2d92e8042) Improve error logging by logging full error object (#6464)

```text
$ git checkout -b pr-13 90ec6206
$ land merge pr-13 --onto main
landed:  pr-13
tests:   64 carried, 24 ran / 88 total (72.7% skipped)
wall:    4.8s (full suite baseline: 33.3s, 6.9x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`8e022edc`](https://github.com/expressjs/express/commit/8e022edc9185f540a3fcecaf5e56b850d919cdac) | docs: update npm install docs URL in Readme.md (#7159) | pass | 88/88 | **100.0%** | 0 | 3.6s | 9.1x | no |
| 2 | [`e7fd63a3`](https://github.com/expressjs/express/commit/e7fd63a3878596154dd0693e92a8e5e41a45647c) | build(deps): bump actions/download-artifact from 8.0.0 to 8.0.1  | pass | 88/88 | **100.0%** | 0 | 2.3s | 14.6x | no |
| 3 | [`8cc3afa8`](https://github.com/expressjs/express/commit/8cc3afa8e35e1a62ccf48276d456278455eb784d) | build(deps): bump actions/setup-node from 6.2.0 to 6.3.0 (#7149) | pass | 88/88 | **100.0%** | 0 | 3.2s | 10.5x | no |
| 4 | [`6340c1ea`](https://github.com/expressjs/express/commit/6340c1eaaedc0ddcae8be8df2cdb1d2e961cbf2f) | build(deps): bump github/codeql-action from 4.32.4 to 4.35.1 (#7 | pass | 88/88 | **100.0%** | 0 | 3.0s | 11.1x | no |
| 5 | [`f873ac23`](https://github.com/expressjs/express/commit/f873ac23124ffcff8c040b4bd257b32c29828d53) | fixed typo in history.md (#7191) | pass | 88/88 | **100.0%** | 0 | 3.2s | 10.5x | no |
| 6 | [`2eae22b1`](https://github.com/expressjs/express/commit/2eae22b1e12df345e314a4db483052a780e0ba0b) | chore: ensure safe config in the npmrc (#7144) | pass | 0/88 | **0.0%** | 88 | 26.7s | 1.2x | no |
| 7 | [`f5c159b1`](https://github.com/expressjs/express/commit/f5c159b112e8ac6e3b2b022eff03ad727d4ff98a) | ci: build express with node.js v26 (#7218) | pass | 0/88 | **0.0%** | 88 | 25.1s | 1.3x | yes |
| 8 | [`64576bde`](https://github.com/expressjs/express/commit/64576bde91c6fbe8214006207f56cb84e7ab9274) | build(deps): bump actions/setup-node from 6.3.0 to 6.4.0 (#7210) | pass | 88/88 | **100.0%** | 0 | 3.7s | 9.0x | no |
| 9 | [`777001a0`](https://github.com/expressjs/express/commit/777001a0f52aaf761f8b95afc02bee19c87a0158) | build(deps): bump actions/upload-artifact from 7.0.0 to 7.0.1 (# | pass | 88/88 | **100.0%** | 0 | 3.5s | 9.6x | no |
| 10 | [`dae209ae`](https://github.com/expressjs/express/commit/dae209ae6559c29cfca2a1f4414c51d89ea643d5) | build(deps): bump github/codeql-action from 4.35.1 to 4.35.2 (#7 | pass | 88/88 | **100.0%** | 0 | 3.1s | 10.8x | no |
| 11 | [`a08da78e`](https://github.com/expressjs/express/commit/a08da78e64a7fdc610d453fb7771754091d8ed3b) | deps: bump qs minimum to 6.15.2 (#7305) | pass | 0/88 | **0.0%** | 88 | 23.3s | 1.4x | yes |
| 12 | [`cb19f041`](https://github.com/expressjs/express/commit/cb19f04170fc815321d40dcd3bc620ae03c828cd) | Upgrade `content-type` (#7234) | pass | 0/88 | **0.0%** | 88 | 25.4s | 1.3x | yes |
| 13 | [`90ec6206`](https://github.com/expressjs/express/commit/90ec6206d3275fdf2787f2028c6f48a2d92e8042) | Improve error logging by logging full error object (#6464) | pass | 64/88 | **72.7%** | 24 | 4.8s | 6.9x | no |
| 14 | [`9d8223d9`](https://github.com/expressjs/express/commit/9d8223d92ee81137a50a28eb6ad55a096791091d) | fix: replace deprecated trimRight() with trimEnd() (#7265) | pass | 1/88 | **1.1%** | 87 | 5.5s | 6.1x | no |
| 15 | [`b3004cb8`](https://github.com/expressjs/express/commit/b3004cb8c825321279efa48d6ad115d91a6c1b83) | build(deps): bump github/codeql-action from 4.35.2 to 4.36.0 (#7 | pass | 88/88 | **100.0%** | 0 | 2.6s | 12.7x | no |
| 16 | [`59e205a5`](https://github.com/expressjs/express/commit/59e205a57a04fced6bb7b8ec0b5dec29461a9996) | Upgrade `content-disposition` (#7233) | pass | 0/88 | **0.0%** | 88 | 28.5s | 1.2x | yes |
| 17 | [`18e5985b`](https://github.com/expressjs/express/commit/18e5985b8a9d5e8423db0a9121f22bdaecd5b120) | fix(res.send): add Content-Length header only if Transfer-Encodi | pass | 1/88 | **1.1%** | 87 | 5.4s | 6.2x | no |
| 18 | [`66878d3e`](https://github.com/expressjs/express/commit/66878d3e70437ba7b887ec519a3e33edc5bca0c7) | docs: use the new logo (#7316) | pass | 88/88 | **100.0%** | 0 | 3.8s | 8.8x | no |
| 19 | [`5175d2f3`](https://github.com/expressjs/express/commit/5175d2f357e9c6fac998812b3fc22a1a90ead988) | build(deps): bump actions/checkout from 6.0.2 to 7.0.0 (#7345) | pass | 88/88 | **100.0%** | 0 | 4.1s | 8.2x | no |
| 20 | [`ba006766`](https://github.com/expressjs/express/commit/ba006766fb964571723138708eacaba0f55759cd) | build(deps-dev): bump morgan from 1.10.1 to 1.11.0 (#7353) | pass | 0/88 | **0.0%** | 88 | 28.7s | 1.2x | yes |
| 21 | [`ae6dd376`](https://github.com/expressjs/express/commit/ae6dd37680e3a00618d6c8a3e522f0ee4eeba1a4) | feat: allow conditional revalidation for QUERY requests (#7366) | pass | 1/88 | **1.1%** | 87 | 5.5s | 6.0x | no |
| 22 | [`a3714473`](https://github.com/expressjs/express/commit/a3714473feb3d2908add734d340e7755fd85e0a3) | build(deps-dev): bump hbs from 4.2.0 to 4.2.1 (#7152) | pass | 0/88 | **0.0%** | 88 | 27.3s | 1.2x | yes |
| 23 | [`8ba0c07f`](https://github.com/expressjs/express/commit/8ba0c07fdcb3d7931934942afd4ce6a73806af31) | deps: bump body-parser to ^2.3.0 to fix CVE-2026-12590 (#7390) | pass | 0/88 | **0.0%** | 88 | 23.1s | 1.4x | yes |
| 24 | [`28f732e9`](https://github.com/expressjs/express/commit/28f732e98f5414391a4de55081f8c1cf239de9fc) | build(deps): bump actions/checkout from 7.0.0 to 7.0.1 (#7403) | pass | 88/88 | **100.0%** | 0 | 3.8s | 8.8x | no |
| 25 | [`91d333b4`](https://github.com/expressjs/express/commit/91d333b4cfea158c9798d32e6665d36bd8e37c3d) | docs(res.location): clean up deprecated back string references ( | pass | 1/88 | **1.1%** | 87 | 5.6s | 6.0x | no |
| 26 | [`2574a53b`](https://github.com/expressjs/express/commit/2574a53bbc52cbb3c2a68c080a931d8624fdb5c7) | build(deps): bump coverallsapp/github-action from 2.3.7 to 2.3.8 | pass | 88/88 | **100.0%** | 0 | 3.6s | 9.2x | no |
| 27 | [`023767fe`](https://github.com/expressjs/express/commit/023767fe9872e029271df1418f73401bff20ff40) | build(deps): bump github/codeql-action/upload-sarif (#7400) | pass | 88/88 | **100.0%** | 0 | 3.2s | 10.3x | no |
| 28 | [`c35284ee`](https://github.com/expressjs/express/commit/c35284ee7afddb267da747b8c1d66de71982c026) | chore: group github actions updates (#7460) | pass | 88/88 | **100.0%** | 0 | 3.7s | 9.0x | no |
| 29 | [`4fe723da`](https://github.com/expressjs/express/commit/4fe723dad4c93de3a2c37f923563a06798d98db6) | build(deps-dev): bump hbs from 4.2.1 to 4.3.0 (#7450) | pass | 0/88 | **0.0%** | 88 | 26.6s | 1.3x | yes |
| 30 | [`4e65ec98`](https://github.com/expressjs/express/commit/4e65ec983d332edc0dfc0e8b5efb7fa4fbb432d8) | build(deps): bump the github-actions group with 5 updates (#7462 | pass | 88/88 | **100.0%** | 0 | 2.9s | 11.5x | no |
| 31 | [`bed501c6`](https://github.com/expressjs/express/commit/bed501c695a61886399ee622875f3be933c716d8) | build(deps-dev): bump morgan from 1.11.0 to 1.12.0 (#7461) | pass | 0/88 | **0.0%** | 88 | 29.5s | 1.1x | yes |
| 32 | [`53d4a0d6`](https://github.com/expressjs/express/commit/53d4a0d606c0388f764f192b306ce0e90200e7e8) | docs: fix capitalization of GitHub Discussions in Readme (#7426) | pass | 88/88 | **100.0%** | 0 | 4.3s | 7.7x | no |
| 33 | [`3ce6d0eb`](https://github.com/expressjs/express/commit/3ce6d0eb86e9d93529ff3191c6bb5db8ce6e72c8) | ci: add npm staged publication with dist-tag support (#7464) | pass | 88/88 | **100.0%** | 0 | 4.2s | 8.0x | no |
| 34 | [`9a34acf0`](https://github.com/expressjs/express/commit/9a34acf03cb818ff3f8bc40e44176e277a25cbb9) | fix(res.send): preserve ETag generation with Transfer-Encoding ( | pass | 1/88 | **1.1%** | 87 | 6.7s | 5.0x | no |
| 35 | [`98bd4cd9`](https://github.com/expressjs/express/commit/98bd4cd96b250d25e1672c36f49cfc743bc801e7) | deps: proxy-addr@^2.0.8 (#7474) | pass | 0/88 | **0.0%** | 88 | 26.0s | 1.3x | yes |
| 36 | [`3b7e39fe`](https://github.com/expressjs/express/commit/3b7e39fe74371ddabc77fed736dd22aa71c14f5c) | deps: bump qs minimum to 6.16.0 (#7478) | pass | 0/88 | **0.0%** | 88 | 25.5s | 1.3x | yes |
| 37 | [`7ef98448`](https://github.com/expressjs/express/commit/7ef98448f8b38099ab1ded55e458538ad47a51e7) | build(deps-dev): bump morgan from 1.12.0 to 1.12.1 (#7493) | pass | 0/88 | **0.0%** | 88 | 29.5s | 1.1x | yes |
| 38 | [`9169cbe1`](https://github.com/expressjs/express/commit/9169cbe1127ed1f9bc4f80a70b82c412467dd156) | docs: add missing apostrophe in example (#7483) | pass | 1/88 | **1.1%** | 87 | 5.5s | 6.1x | no |
| 39 | [`de777714`](https://github.com/expressjs/express/commit/de777714df3fb1e81ac2d95f509c421478ab1e56) | build(deps-dev): bump hbs from 4.3.0 to 4.3.1 (#7500) | pass | 0/88 | **0.0%** | 88 | 26.9s | 1.2x | yes |
| 40 | [`2717ae3c`](https://github.com/expressjs/express/commit/2717ae3cbf2bdc3f946d22ea6a4e0b5bd438b87b) | build(deps): bump the github-actions group with 3 updates (#7499 | pass | 88/88 | **100.0%** | 0 | 3.5s | 9.6x | no |
| 41 | [`9efc29e2`](https://github.com/expressjs/express/commit/9efc29e280018dafc1f0617f3a3d28f4e463b7be) | docs: fix pass-through typos (#7509) | pass | 1/88 | **1.1%** | 87 | 6.3s | 5.2x | no |
| 42 | [`8c2fcfcb`](https://github.com/expressjs/express/commit/8c2fcfcb7d37c9c2e89363b7b86a092768c3a8a3) | docs: fix typos and a stale API reference in lib comments (#7512 | pass | 1/88 | **1.1%** | 87 | 5.4s | 6.2x | no |
| 43 | [`cf6722bf`](https://github.com/expressjs/express/commit/cf6722bf89a86905281d9160b6482e08166b5ef0) | 5.3.0 (#7468) | pass | 0/88 | **0.0%** | 88 | 25.7s | 1.3x | yes |
| 44 | [`6d2df035`](https://github.com/expressjs/express/commit/6d2df035a95f3d1002be3e29997b7a4bfe976b5f) | build(deps-dev): bump supertest from 6.3.0 to 7.3.0 (#7494) | fail | 0/88 | **0.0%** | 88 | 26.8s | 1.2x | yes |
| 45 | [`a419aa73`](https://github.com/expressjs/express/commit/a419aa7350389a275ab45fde2e849ed1f02449ef) | Revert "build(deps-dev): bump supertest from 6.3.0 to 7.3.0 (#74 | pass | 0/88 | **0.0%** | 88 | 0.1s | 475.3x | yes |
| 46 | [`0dee2c52`](https://github.com/expressjs/express/commit/0dee2c52c7c873498f8ed7d8ee4ddd0a04d3ada8) | docs: correct crossed names in the emeritus triagers list (#7529 | pass | 88/88 | **100.0%** | 0 | 4.1s | 8.1x | no |
| 47 | [`1c6f1b0f`](https://github.com/expressjs/express/commit/1c6f1b0fe4000977b9a7b4f34097e4d527dd9824) | test: expand coverage for request, response and view behavior (# | pass | 81/89 | **91.0%** | 8 | 5.4s | 6.1x | no |
| 48 | [`bcc0551c`](https://github.com/expressjs/express/commit/bcc0551cb7a785b7772f77cb59ce55a2bc94975a) | build(deps-dev): bump hbs from 4.3.1 to 4.4.0 (#7580) | pass | 0/89 | **0.0%** | 89 | 26.9s | 1.2x | yes |
| 49 | [`6389ae5e`](https://github.com/expressjs/express/commit/6389ae5e397acf28dd66765fbcd9c487f7a61e17) | build(deps): bump the github-actions group with 7 updates (#7575 | pass | 89/89 | **100.0%** | 0 | 3.1s | 10.8x | no |
| 50 | [`43fca52d`](https://github.com/expressjs/express/commit/43fca52d28a422c8be48fd489cbd4f2d6152bab6) | deps: body-parser@^2.4.0 (#7563) | pass | 0/89 | **0.0%** | 89 | 26.3s | 1.3x | yes |
