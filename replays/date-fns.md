# date-fns/date-fns (50 Real Consecutive PRs)

Upstream: https://github.com/date-fns/date-fns  
Base commit: `a6bc0217` (265 test units, full baseline: `75.1s`)

## Highlighted Terminal Replays

### PR #48: `91aea247` (99.3% skipped)

Commit: [91aea247](https://github.com/date-fns/date-fns/commit/91aea2477c5c6b3345737aefbc08ebbe012f2c9d) Fix slow test in eachMinuteOfInterval

```text
$ git checkout -b pr-48 91aea247
$ land merge pr-48 --onto main
landed:  pr-48
tests:   266 carried, 2 ran / 268 total (99.3% skipped)
wall:    9.3s (full suite baseline: 75.1s, 8.1x faster)
```

### PR #34: `eefe7840` (99.3% skipped)

Commit: [eefe7840](https://github.com/date-fns/date-fns/commit/eefe78408f59540b1cac8e99adad0813e5d9adec) Fix `set` docs example

```text
$ git checkout -b pr-34 eefe7840
$ land merge pr-34 --onto main
landed:  pr-34
tests:   266 carried, 2 ran / 268 total (99.3% skipped)
wall:    12.8s (full suite baseline: 75.1s, 5.9x faster)
```

### PR #5: `7473497a` (55.8% skipped)

Commit: [7473497a](https://github.com/date-fns/date-fns/commit/7473497aa75da0ba79660af1a61a56449805ac6f) (utc): Update tests, add time zone tests

```text
$ git checkout -b pr-5 7473497a
$ land merge pr-5 --onto main
landed:  pr-5
tests:   148 carried, 117 ran / 265 total (55.8% skipped)
wall:    18.0s (full suite baseline: 75.1s, 4.2x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`261db2c2`](https://github.com/date-fns/date-fns/commit/261db2c2404e78319ce3a367a71bf0ff5047a0fa) | Replace tsx with native Node.js | pass | 15/265 | **5.7%** | 250 | 70.6s | 1.1x | yes |
| 2 | [`14e38daf`](https://github.com/date-fns/date-fns/commit/14e38daf43e9d1c25cdac5b000d21b73000c0795) | Add separate publishConfig to core package.json, consume workspa | pass | 0/265 | **0.0%** | 265 | 48.5s | 1.5x | yes |
| 3 | [`cd8b9fcd`](https://github.com/date-fns/date-fns/commit/cd8b9fcd8dd8756a88cc882dd5aabc2591f94e1d) | Speed up Vitest tests | pass | 15/265 | **5.7%** | 250 | 55.8s | 1.3x | no |
| 4 | [`98170e3b`](https://github.com/date-fns/date-fns/commit/98170e3bf90a6b80783d6378389a1acfa7a3de64) | Rename date-fns-tz-test -> date-fns-test-tz bin | pass | 15/265 | **5.7%** | 250 | 59.2s | 1.3x | yes |
| 5 | [`7473497a`](https://github.com/date-fns/date-fns/commit/7473497aa75da0ba79660af1a61a56449805ac6f) | (utc): Update tests, add time zone tests | pass | 148/265 | **55.8%** | 117 | 18.0s | 4.2x | no |
| 6 | [`4fca707b`](https://github.com/date-fns/date-fns/commit/4fca707b7cca1fcad3980bb0fd08751b217c604a) | (tz): Add more edge tests | pass | 265/265 | **100.0%** | 0 | 4.8s | 15.6x | no |
| 7 | [`ae81dbf6`](https://github.com/date-fns/date-fns/commit/ae81dbf6514c80e28252892ad3d057bc55405350) | (tz): Add Antarctica/Casey edge test | pass | 265/265 | **100.0%** | 0 | 4.8s | 15.6x | no |
| 8 | [`a4460d89`](https://github.com/date-fns/date-fns/commit/a4460d892ae3550b96a81c5d3293c19f473d4e1b) | (tz): Fix DST hour calculations in certain cases | pass | 15/265 | **5.7%** | 250 | 69.6s | 1.1x | yes |
| 9 | [`4bcbc595`](https://github.com/date-fns/date-fns/commit/4bcbc59511c46cc381ac828f8d5e1beba097abab) | (tz): Clean up package.json when building package | pass | 265/265 | **100.0%** | 0 | 10.3s | 7.3x | no |
| 10 | [`923b94f5`](https://github.com/date-fns/date-fns/commit/923b94f518528c2490191283c660c133547fdeef) | Fix locale tests after transitioning from tsx to vanilla Node.js | pass | 265/265 | **100.0%** | 0 | 7.7s | 9.7x | no |
| 11 | [`a1991b14`](https://github.com/date-fns/date-fns/commit/a1991b1455a5fcc5e6091f5e9c6319296bb3f19c) | Fix browser tests workflow by using correct mise task | pass | 265/265 | **100.0%** | 0 | 5.4s | 13.8x | no |
| 12 | [`e5664c51`](https://github.com/date-fns/date-fns/commit/e5664c51e790230342ee590682be582a5fda8bda) | Fix logotype in README | pass | 265/265 | **100.0%** | 0 | 5.4s | 13.9x | no |
| 13 | [`d95aa862`](https://github.com/date-fns/date-fns/commit/d95aa8624d78f7d3dda01396533d671b6c1e74d8) | Fix missing modularized optimization fallback (closes #4193) | pass | 265/265 | **100.0%** | 0 | 5.2s | 14.4x | no |
| 14 | [`051fed01`](https://github.com/date-fns/date-fns/commit/051fed0194cd954f47c8a60dfff09793af012efd) | Add `//pkgs/core:gen/locales/snapshots` task | pass | 265/265 | **100.0%** | 0 | 4.3s | 17.4x | no |
| 15 | [`cd6ebdad`](https://github.com/date-fns/date-fns/commit/cd6ebdade912d652afe3fd1bb1bd83219f0bb8b6) | Add basic `AGENTS.md` | pass | 15/265 | **5.7%** | 250 | 14.3s | 5.2x | no |
| 16 | [`f3f19632`](https://github.com/date-fns/date-fns/commit/f3f19632bd3feb5b77daff8bc1614d5f29e4e499) | Fix pt locale first day of week to be Sunday (#4195) | pass | 265/265 | **100.0%** | 0 | 6.2s | 12.0x | no |
| 17 | [`39d1e142`](https://github.com/date-fns/date-fns/commit/39d1e14200cead9e4be5df88695b5e82082875ed) | Add `pt` fix change log entry (#4195) | pass | 265/265 | **100.0%** | 0 | 5.2s | 14.5x | no |
| 18 | [`b9c5865e`](https://github.com/date-fns/date-fns/commit/b9c5865edb7610c59e6b3694ed1e1691f4807688) | Fix Chinese locale month parsing (#4194) | pass | 15/266 | **5.6%** | 251 | 15.4s | 4.9x | no |
| 19 | [`f8d8fa8c`](https://github.com/date-fns/date-fns/commit/f8d8fa8cb900dba82ce0285db0177a9f1bfa7254) | Split Chinese locale tests (#4194) | pass | 15/268 | **5.6%** | 253 | 15.0s | 5.0x | no |
| 20 | [`da8c5489`](https://github.com/date-fns/date-fns/commit/da8c5489f62446356f4c7eabbc9e166b04b76e2e) | Add change log entry for Chinese locale fix (#4194) | pass | 268/268 | **100.0%** | 0 | 10.5s | 7.1x | no |
| 21 | [`c7ad6eb0`](https://github.com/date-fns/date-fns/commit/c7ad6eb0a0b712a4b4f6ad00a98b6b35a513fffb) | Promote to v4.3.0 | pass | 0/268 | **0.0%** | 268 | 59.4s | 1.3x | yes |
| 22 | [`8aa0373e`](https://github.com/date-fns/date-fns/commit/8aa0373ece55184e7817d4a3bbeee65eab3f267c) | Update docs website secrets location in scripts | pass | 268/268 | **100.0%** | 0 | 7.0s | 10.7x | no |
| 23 | [`baaca111`](https://github.com/date-fns/date-fns/commit/baaca1117e9ec317bb4d188e9cd254df15ce1c8e) | Add `//pkgs/core:release/docs` task | pass | 268/268 | **100.0%** | 0 | 7.6s | 9.9x | no |
| 24 | [`f95bcf18`](https://github.com/date-fns/date-fns/commit/f95bcf18b53e6832b2c575c24c98654a24f52699) | (docs): Add missing `tsx` dependency | pass | 15/268 | **5.6%** | 253 | 69.2s | 1.1x | yes |
| 25 | [`424a783d`](https://github.com/date-fns/date-fns/commit/424a783de1fd974bcdbe907c9c5eb5154e9db29f) | Fix docs release after moving to monorepo setup | pass | 268/268 | **100.0%** | 0 | 6.6s | 11.4x | no |
| 26 | [`b6ad5acc`](https://github.com/date-fns/date-fns/commit/b6ad5acc5ab0b40777a2695ec074c2ffcd982763) | Add flags to control package build script | pass | 268/268 | **100.0%** | 0 | 5.2s | 14.5x | no |
| 27 | [`7bb2842d`](https://github.com/date-fns/date-fns/commit/7bb2842dac3d579f84b2de62f015335fb3ac734a) | Switch `PACKAGE_OUTPUT_PATH` to `--dist` flag in the package bui | pass | 268/268 | **100.0%** | 0 | 4.6s | 16.2x | yes |
| 28 | [`224c1a20`](https://github.com/date-fns/date-fns/commit/224c1a209967dad359a2c2adc9a5b0ef72e4fe7b) | Deprecate type tests as attw hangs on date-fns package | pass | 268/268 | **100.0%** | 0 | 5.3s | 14.2x | no |
| 29 | [`651ead6f`](https://github.com/date-fns/date-fns/commit/651ead6faf331515814803faf457f5b9db7c9729) | Split CDN bundles into separate @date-fns/cdn package | pass | 0/268 | **0.0%** | 268 | 66.7s | 1.1x | yes |
| 30 | [`9f5bdf5d`](https://github.com/date-fns/date-fns/commit/9f5bdf5d5a944772aa9668c4fa6567d89ca01fa9) | Add positional argument to `test/smoke.sh` script | pass | 268/268 | **100.0%** | 0 | 6.0s | 12.4x | no |
| 31 | [`ee65753c`](https://github.com/date-fns/date-fns/commit/ee65753cfc5d73cc9acd43aaa8012b3b233ddf32) | Add root `mise :format` task | pass | 268/268 | **100.0%** | 0 | 5.6s | 13.4x | no |
| 32 | [`d948ec15`](https://github.com/date-fns/date-fns/commit/d948ec151d395096de8a45fbcd9b1e79c26fda25) | Preserve but deprecate CDN versions for v4, set up v5 with polyf | pass | 15/268 | **5.6%** | 253 | 14.4s | 5.2x | yes |
| 33 | [`cd53d253`](https://github.com/date-fns/date-fns/commit/cd53d2538cfa318404eff7ade6449b49bf34562e) | Promote to v4.4.0 | pass | 0/268 | **0.0%** | 268 | 140.3s | 0.5x | yes |
| 34 | [`eefe7840`](https://github.com/date-fns/date-fns/commit/eefe78408f59540b1cac8e99adad0813e5d9adec) | Fix `set` docs example | pass | 266/268 | **99.3%** | 2 | 12.8s | 5.9x | no |
| 35 | [`4098115c`](https://github.com/date-fns/date-fns/commit/4098115cf705e3af7f663d8e5b0686e39a9f478a) | Migrate to Rolldown as the packages builder | pass | 0/268 | **0.0%** | 268 | 62.6s | 1.2x | yes |
| 36 | [`a0a39220`](https://github.com/date-fns/date-fns/commit/a0a39220522ed1228445792c768ed887709aea5f) | Fix `set` docs example | pass | 268/268 | **100.0%** | 0 | 7.5s | 10.0x | no |
| 37 | [`18cbd436`](https://github.com/date-fns/date-fns/commit/18cbd436f1428d0f45f89f710df65f62546c42f0) | Add Temporal docs, tests and code for `addHours`, `addISOWeekYea | pass | 15/268 | **5.6%** | 253 | 14.1s | 5.3x | no |
| 38 | [`fdc14901`](https://github.com/date-fns/date-fns/commit/fdc14901eea527d5e880b7432ab8e522c3e9dd2e) | Add Temporal docs, tests and code for `addSeconds`, `addWeeks`,  | pass | 15/268 | **5.6%** | 253 | 15.7s | 4.8x | no |
| 39 | [`47e45fcf`](https://github.com/date-fns/date-fns/commit/47e45fcf44aa8e2094ecc991db3bca299c92afa7) | Add Temporal docs, tests and code for `closestIndexTo`, `closest | pass | 13/268 | **4.9%** | 255 | 14.1s | 5.3x | no |
| 40 | [`6b20d209`](https://github.com/date-fns/date-fns/commit/6b20d2092dd9a204f378552be65876d8dddf79ef) | Add Temporal docs, tests and code for `differenceInCalendarDays` | pass | 15/268 | **5.6%** | 253 | 105.5s | 0.7x | no |
| 41 | [`a2819a71`](https://github.com/date-fns/date-fns/commit/a2819a71ee225d1414393abb5abc5b70733d57a4) | Add Temporal docs, tests and code for `differenceInISOWeekYears` | pass | 13/268 | **4.9%** | 255 | 15.6s | 4.8x | no |
| 42 | [`21006241`](https://github.com/date-fns/date-fns/commit/21006241cf39789e1ac4671b0f225638ca55c698) | Upgrade dev env | pass | 0/268 | **0.0%** | 268 | 83.5s | 0.9x | yes |
| 43 | [`766dea98`](https://github.com/date-fns/date-fns/commit/766dea98b704f119e221b8365909b44301500ae4) | Fix tpStartOfISOWeekYear to return `Temporal.ZonedDateTime` when | pass | 268/268 | **100.0%** | 0 | 6.2s | 12.0x | no |
| 44 | [`bb87ba5d`](https://github.com/date-fns/date-fns/commit/bb87ba5de482dd46d767d1b317db19032a06a370) | Add Temporal docs, tests and code for `eachWeekendOfInterval`, ` | pass | 15/268 | **5.6%** | 253 | 20.2s | 3.7x | no |
| 45 | [`717ce0a8`](https://github.com/date-fns/date-fns/commit/717ce0a807ea4c6b540d015b5c408723175b2838) | Add Temporal docs, tests and code for `endOfDay`, `endOfDecade`, | pass | 15/268 | **5.6%** | 253 | 15.8s | 4.7x | no |
| 46 | [`f34149bb`](https://github.com/date-fns/date-fns/commit/f34149bb1ba10046453e688207507e0d2c727e00) | Add Temporal docs, tests and code for `endOfQuarter`, `endOfSeco | pass | 15/268 | **5.6%** | 253 | 21.6s | 3.5x | no |
| 47 | [`0ad00742`](https://github.com/date-fns/date-fns/commit/0ad007421d8fcc31ad057fc81dc99328ce594e54) | Upgrade Oxfmt, fix formatting during package build, re-format re | pass | 15/268 | **5.6%** | 253 | 57.7s | 1.3x | yes |
| 48 | [`91aea247`](https://github.com/date-fns/date-fns/commit/91aea2477c5c6b3345737aefbc08ebbe012f2c9d) | Fix slow test in eachMinuteOfInterval | pass | 266/268 | **99.3%** | 2 | 9.3s | 8.1x | no |
| 49 | [`df2af046`](https://github.com/date-fns/date-fns/commit/df2af046e45f0cca0f592fff5b36dc70d00d0f10) | Separate main, temporarily and browser tests, adjust TZ tests to | pass | 15/268 | **5.6%** | 253 | 48.0s | 1.6x | no |
| 50 | [`a9739fb3`](https://github.com/date-fns/date-fns/commit/a9739fb3e5384a810e90d7376446f6d84ecc5029) | Fix dev exports for fp & locale modules | pass | 0/268 | **0.0%** | 268 | 39.9s | 1.9x | yes |
