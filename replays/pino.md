# pinojs/pino (50 Real Consecutive PRs)

Upstream: https://github.com/pinojs/pino  
Base commit: `dc483315` (53 test units, full baseline: `126.4s`)

## Highlighted Terminal Replays

### PR #13: `c4d39d44` (98.1% skipped)

Commit: [c4d39d44](https://github.com/pinojs/pino/commit/c4d39d4416a9bc45d7d285878a22d0f9d8d1b890) test(transport): keep event loop alive while awaiting async flush (#2470)

```text
$ git checkout -b pr-13 c4d39d44
$ land merge pr-13 --onto main
landed:  pr-13
tests:   52 carried, 1 ran / 53 total (98.1% skipped)
wall:    4.6s (full suite baseline: 126.4s, 27.4x faster)
```

### PR #19: `d514a8a1` (79.6% skipped)

Commit: [d514a8a1](https://github.com/pinojs/pino/commit/d514a8a1119fd4fa1d55d80022336c1329f9b292) fix: add setBindings to the browser logger (#2471)

```text
$ git checkout -b pr-19 d514a8a1
$ land merge pr-19 --onto main
landed:  pr-19
tests:   43 carried, 11 ran / 54 total (79.6% skipped)
wall:    4.9s (full suite baseline: 126.4s, 25.6x faster)
```

### PR #46: `a9393934` (78.2% skipped)

Commit: [a9393934](https://github.com/pinojs/pino/commit/a93939344ab976d49fd66d42ca461dafdbd3cd69) fix(browser): support custom levels with numeric value 0 in setLevel and isLevelEnabled (#2560)

```text
$ git checkout -b pr-46 a9393934
$ land merge pr-46 --onto main
landed:  pr-46
tests:   43 carried, 12 ran / 55 total (78.2% skipped)
wall:    4.9s (full suite baseline: 126.4s, 25.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`40cc80c4`](https://github.com/pinojs/pino/commit/40cc80c4f59ae8695a5d25073d032895888ce299) | chore: update license (#2375) | pass | 53/53 | **100.0%** | 0 | 8.7s | 14.5x | no |
| 2 | [`dd0d2de4`](https://github.com/pinojs/pino/commit/dd0d2de4a5f5895de8d1ec8c0a27ec4df980c296) | fix: add named `default` export (#2421) | pass | 53/53 | **100.0%** | 0 | 3.3s | 38.2x | yes |
| 3 | [`eac18013`](https://github.com/pinojs/pino/commit/eac18013e875c1c0c9287cc975c9746782087300) | Update contrib doc (#2424) | pass | 53/53 | **100.0%** | 0 | 2.4s | 53.8x | no |
| 4 | [`7b30138d`](https://github.com/pinojs/pino/commit/7b30138d79435d6ce92497a222fca5121fc1f5cb) | docs: use @hono/structured-logger for Pino with Hono (#2425) | pass | 53/53 | **100.0%** | 0 | 3.1s | 40.5x | no |
| 5 | [`3f86de9d`](https://github.com/pinojs/pino/commit/3f86de9d92b9bf1621af830896b7657c2e7f224e) | chore(deps): remove `pre-commit` (#2423) | pass | 0/53 | **0.0%** | 53 | 167.3s | 0.8x | yes |
| 6 | [`a9bc0144`](https://github.com/pinojs/pino/commit/a9bc0144684377405290494ff492853b52aafa23) | build(deps): bump actions/github-script from 8 to 9 (#2427) | pass | 53/53 | **100.0%** | 0 | 3.5s | 35.7x | no |
| 7 | [`a84f8018`](https://github.com/pinojs/pino/commit/a84f8018db62de628acdf0ba09d9e7cb920bbb4c) | build(deps-dev): bump eslint-plugin-promise from 6.6.0 to 7.3.0  | pass | 0/53 | **0.0%** | 53 | 101.8s | 1.2x | yes |
| 8 | [`5a236d74`](https://github.com/pinojs/pino/commit/5a236d74a0861bba84eb69fdcea2e0e2b87653b2) | build(deps-dev): bump tstyche from 6.2.0 to 7.1.0 (#2429) | pass | 0/53 | **0.0%** | 53 | 181.8s | 0.7x | yes |
| 9 | [`18d0e35d`](https://github.com/pinojs/pino/commit/18d0e35deb3ca25281520587438d116b3f0270c0) | test: fix flaky transport config test (#2434) | pass | 22/53 | **41.5%** | 31 | 7.2s | 17.7x | no |
| 10 | [`0185bd64`](https://github.com/pinojs/pino/commit/0185bd644159b8135ae1401b37b13ac999cd0646) | chore: upgrade typescript to v6.0.2 (#2419) | pass | 0/53 | **0.0%** | 53 | 93.8s | 1.3x | yes |
| 11 | [`ff0dc5c6`](https://github.com/pinojs/pino/commit/ff0dc5c6cd5f18611e8d588e3c528ce703792fea) | docs: fix typo "compatability" → "compatibility" in README (#243 | pass | 53/53 | **100.0%** | 0 | 3.2s | 39.8x | no |
| 12 | [`0a10b332`](https://github.com/pinojs/pino/commit/0a10b332fdc4dc85ea17bddab796ec62425077da) | docs: warn against untrusted top-level log keys (#2450) | pass | 53/53 | **100.0%** | 0 | 3.3s | 37.8x | no |
| 13 | [`c4d39d44`](https://github.com/pinojs/pino/commit/c4d39d4416a9bc45d7d285878a22d0f9d8d1b890) | test(transport): keep event loop alive while awaiting async flus | pass | 52/53 | **98.1%** | 1 | 4.6s | 27.4x | no |
| 14 | [`7b2fee87`](https://github.com/pinojs/pino/commit/7b2fee8700cb4ecab0d55dbe831d60b60fc16929) | docs: clarify Node.js version support policy in LTS doc (#2472) | pass | 53/53 | **100.0%** | 0 | 3.6s | 35.3x | no |
| 15 | [`ea99eee0`](https://github.com/pinojs/pino/commit/ea99eee063c783964f51bf3ac2c2c2815263056e) | fix: honor per-target level filter on single-element `targets` a | pass | 13/53 | **24.5%** | 40 | 15.3s | 8.3x | no |
| 16 | [`98d8fa4d`](https://github.com/pinojs/pino/commit/98d8fa4d95f1c759eb0dd6e4aca496a0eee31e25) | fix(multistream): resolve string level labels in write() (#2474) | pass | 15/53 | **28.3%** | 38 | 14.0s | 9.0x | no |
| 17 | [`44f983e0`](https://github.com/pinojs/pino/commit/44f983e0a52b9867298520246d87da4b21099fa7) | fix: escape child binding keys (#2452) | pass | 15/53 | **28.3%** | 38 | 14.7s | 8.6x | no |
| 18 | [`cefb92aa`](https://github.com/pinojs/pino/commit/cefb92aa955911399f95c20f6d6b6b4960141a92) | docs: clarify stringification limits (#2475) | pass | 53/53 | **100.0%** | 0 | 3.5s | 35.9x | no |
| 19 | [`d514a8a1`](https://github.com/pinojs/pino/commit/d514a8a1119fd4fa1d55d80022336c1329f9b292) | fix: add setBindings to the browser logger (#2471) | pass | 43/54 | **79.6%** | 11 | 4.9s | 25.6x | no |
| 20 | [`26e12a9f`](https://github.com/pinojs/pino/commit/26e12a9f84dbaf703c16db32306533fa09e3644d) | build(deps): bump actions/setup-node from 6 to 7 (#2486) | pass | 54/54 | **100.0%** | 0 | 4.2s | 29.7x | no |
| 21 | [`11c821c6`](https://github.com/pinojs/pino/commit/11c821c61f0df3140bd64b8326a9ec8680571c4d) | build(deps-dev): bump through2 from 4.0.2 to 5.0.10 (#2488) | pass | 0/54 | **0.0%** | 54 | 86.9s | 1.5x | yes |
| 22 | [`48e5a6eb`](https://github.com/pinojs/pino/commit/48e5a6eb1589e38afd281ac902a39f366ab3b670) | build(deps-dev): bump bole from 5.0.29 to 6.0.7 (#2489) | pass | 0/54 | **0.0%** | 54 | 83.7s | 1.5x | yes |
| 23 | [`f7ce274d`](https://github.com/pinojs/pino/commit/f7ce274dea907f62424bf4269f87b8900dc6cf9d) | build(deps-dev): bump eslint-plugin-n from 17.23.2 to 18.2.2 (#2 | pass | 0/54 | **0.0%** | 54 | 85.0s | 1.5x | yes |
| 24 | [`eff2b30e`](https://github.com/pinojs/pino/commit/eff2b30ea52cb73ec683541972ae57b331626bdf) | build(deps): bump actions/checkout from 6.0.2 to 7.0.1 (#2485) | pass | 54/54 | **100.0%** | 0 | 3.6s | 35.1x | no |
| 25 | [`e25dbbb6`](https://github.com/pinojs/pino/commit/e25dbbb65922aab8f4128abec08075e5d86900ed) | fix: build the serializer and stringifier maps without Object.pr | pass | 16/54 | **29.6%** | 38 | 15.4s | 8.2x | no |
| 26 | [`ab18ad9c`](https://github.com/pinojs/pino/commit/ab18ad9c32fa41ba04390f63b4a53e802ae829fb) | fix: build the redaction shape without Object.prototype (#2495) | pass | 16/54 | **29.6%** | 38 | 14.6s | 8.7x | no |
| 27 | [`e63966d0`](https://github.com/pinojs/pino/commit/e63966d01126d4c7d0d5d2f0783ddc7a5fd52451) | ci: add Node.js 26 to test matrix (#2480) | pass | 0/54 | **0.0%** | 54 | 70.7s | 1.8x | yes |
| 28 | [`b394c2c1`](https://github.com/pinojs/pino/commit/b394c2c16ac6a8919cd33d7f5684a01baca1096f) | fix(multistream): fix clone add crash and missing end/remove met | pass | 16/54 | **29.6%** | 38 | 14.7s | 8.6x | no |
| 29 | [`2ffe576a`](https://github.com/pinojs/pino/commit/2ffe576ab7f3a48d80bd59b6177b790c53840606) | ci: check pull requests target main (#2500) | pass | 54/54 | **100.0%** | 0 | 4.6s | 27.2x | no |
| 30 | [`6f5af07f`](https://github.com/pinojs/pino/commit/6f5af07f122a74044afb50b208491b79255a0ef2) | build(deps-dev): bump docsify-cli from 4.4.4 to 5.0.0 (#2513) | pass | 0/54 | **0.0%** | 54 | 52.7s | 2.4x | yes |
| 31 | [`5aa62305`](https://github.com/pinojs/pino/commit/5aa62305c57709ebd6f6b7c328e8830eeb29b297) | build(deps-dev): bump eslint-plugin-n from 18.2.2 to 18.3.0 (#25 | pass | 0/54 | **0.0%** | 54 | 90.1s | 1.4x | yes |
| 32 | [`af2fe10c`](https://github.com/pinojs/pino/commit/af2fe10c73182d63310c61393ecd7ed4031ad1d7) | Delete .github/dependabot.yml (#2517) | pass | 54/54 | **100.0%** | 0 | 4.3s | 29.3x | no |
| 33 | [`1de1212b`](https://github.com/pinojs/pino/commit/1de1212b31f569c50bb14ca11e13a8f8bb2b2407) | docs: document the APIs that are unavailable in the browser (#25 | pass | 54/54 | **100.0%** | 0 | 3.0s | 42.3x | no |
| 34 | [`b557f727`](https://github.com/pinojs/pino/commit/b557f727237ddc4c246b1798c543c35f7bf21ac1) | ci: pin lock-threads to upstream v6.0.2 to fix token validation  | pass | 54/54 | **100.0%** | 0 | 3.5s | 36.6x | no |
| 35 | [`6c71bc98`](https://github.com/pinojs/pino/commit/6c71bc98ff17dfb7b12de18c6b48cd465acfa6fc) | Add bindings method to browser logger (#2504) | pass | 43/55 | **78.2%** | 12 | 6.3s | 20.2x | no |
| 36 | [`6429c14b`](https://github.com/pinojs/pino/commit/6429c14b02ca0253a3a961cfc34ab96790d504f7) | docs: Note that serializers run on child bindings at creation ti | pass | 55/55 | **100.0%** | 0 | 14.1s | 9.0x | no |
| 37 | [`6ba157b1`](https://github.com/pinojs/pino/commit/6ba157b1a6727399f9dc01a584d2e08d5094ea57) | docs: fix the pino-pretty flush explanation after thread-stream# | pass | 55/55 | **100.0%** | 0 | 4.6s | 27.2x | no |
| 38 | [`b29dbe97`](https://github.com/pinojs/pino/commit/b29dbe97820630e7128e464c50263b427965ec99) | Bumped v10.4.0 | pass | 0/55 | **0.0%** | 55 | 74.6s | 1.7x | yes |
| 39 | [`874dd08c`](https://github.com/pinojs/pino/commit/874dd08c19200aa591400e049e00c6b2e0436748) | fix: do not crash on process.exit when destination stream is unr | pass | 17/55 | **30.9%** | 38 | 15.3s | 8.2x | no |
| 40 | [`01b320a1`](https://github.com/pinojs/pino/commit/01b320a1d26f109094b0352418a7455c0cf3ed15) | docs: add Next.js setup and pino-pretty warning to bundling guid | pass | 55/55 | **100.0%** | 0 | 4.3s | 29.5x | no |
| 41 | [`259e80e4`](https://github.com/pinojs/pino/commit/259e80e4ac5f285ea2edb872f2a1ace97ea2d013) | docs(types): mark removed safe and levelVal options as having no | pass | 55/55 | **100.0%** | 0 | 4.0s | 31.5x | no |
| 42 | [`ba0849c7`](https://github.com/pinojs/pino/commit/ba0849c7460fd9fd831696e203d6f62ef2e5e3e2) | fix(types): export namespace types hidden by named default expor | pass | 55/55 | **100.0%** | 0 | 3.7s | 34.0x | no |
| 43 | [`8d6927c2`](https://github.com/pinojs/pino/commit/8d6927c29777882516339d9ccd509869ca3f295e) | fix: omit msg when it serializes to undefined (#2548) | pass | 17/55 | **30.9%** | 38 | 14.8s | 8.5x | no |
| 44 | [`211c61a8`](https://github.com/pinojs/pino/commit/211c61a84eb15fcca4e383696ff3dd7c51c1c1f4) | perf: skip format() when there are no format arguments (#2557) | pass | 17/55 | **30.9%** | 38 | 15.3s | 8.3x | no |
| 45 | [`ad9e3f85`](https://github.com/pinojs/pino/commit/ad9e3f85e464c857a91866a7953f588611f6d4a0) | fix(multistream): guard stream.end() and support dedupe at level | pass | 17/55 | **30.9%** | 38 | 15.5s | 8.2x | no |
| 46 | [`a9393934`](https://github.com/pinojs/pino/commit/a93939344ab976d49fd66d42ca461dafdbd3cd69) | fix(browser): support custom levels with numeric value 0 in setL | pass | 43/55 | **78.2%** | 12 | 4.9s | 25.7x | no |
| 47 | [`3fc33816`](https://github.com/pinojs/pino/commit/3fc33816592ed423e6d9bb889666f1447ce14daf) | fix(child): support numeric level 0 and null-prototype options ( | pass | 17/55 | **30.9%** | 38 | 15.2s | 8.3x | no |
| 48 | [`b5fac264`](https://github.com/pinojs/pino/commit/b5fac264351ca662b0961becc657743a23feb0c4) | docs: update pino-telegram-webhook in transports (#2546) | pass | 55/55 | **100.0%** | 0 | 4.2s | 30.0x | no |
| 49 | [`e63c31af`](https://github.com/pinojs/pino/commit/e63c31af2ea4ff839ea4d31d18f657dc6d2c318c) | fix: avoid source-map parsing in caller() and skip when no trans | pass | 14/55 | **25.5%** | 41 | 14.9s | 8.5x | no |
| 50 | [`8faeddc5`](https://github.com/pinojs/pino/commit/8faeddc588a19343ddd4e901c99de6809d5d4dab) | fix(child): give a child redactor the safe stringifier (#2507) | pass | 16/55 | **29.1%** | 39 | 15.7s | 8.1x | no |
