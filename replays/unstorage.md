# unjs/unstorage (50 Real Consecutive PRs)

Upstream: https://github.com/unjs/unstorage  
Base commit: `cffa9c58` (39 test units, full baseline: `84.6s`)

## Highlighted Terminal Replays

### PR #25: `2d72e7a3` (95.1% skipped)

Commit: [2d72e7a3](https://github.com/unjs/unstorage/commit/2d72e7a30e588f6b8593335b6a1185e7c1b1d90a) docs: correct stale jest reference in contribution guide (#839)

```text
$ git checkout -b pr-25 2d72e7a3
$ land merge pr-25 --onto main
landed:  pr-25
tests:   39 carried, 2 ran / 41 total (95.1% skipped)
wall:    11.0s (full suite baseline: 84.6s, 7.7x faster)
```

### PR #26: `3f7db233` (95.1% skipped)

Commit: [3f7db233](https://github.com/unjs/unstorage/commit/3f7db23348bd318837e0fef642a941c00dc79017) chore(deps): update codecov/codecov-action digest to 303a32d (#834)

```text
$ git checkout -b pr-26 3f7db233
$ land merge pr-26 --onto main
landed:  pr-26
tests:   39 carried, 2 ran / 41 total (95.1% skipped)
wall:    11.0s (full suite baseline: 84.6s, 7.7x faster)
```

### PR #47: `9b9f9977` (95.1% skipped)

Commit: [9b9f9977](https://github.com/unjs/unstorage/commit/9b9f9977972102cd27fe047ec58f922757c47935) chore(deps): update actions/setup-node digest to 949feb2 (#855)

```text
$ git checkout -b pr-47 9b9f9977
$ land merge pr-47 --onto main
landed:  pr-47
tests:   39 carried, 2 ran / 41 total (95.1% skipped)
wall:    16.6s (full suite baseline: 84.6s, 5.1x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`d72c1e5a`](https://github.com/unjs/unstorage/commit/d72c1e5a5676e7557a507c27416a5235a3721a9e) | feat(fs): opt-in atomic writes via `atomic` option (#798) | pass | 32/39 | **82.1%** | 7 | 14.4s | 5.9x | no |
| 2 | [`590a9ac0`](https://github.com/unjs/unstorage/commit/590a9ac0dd70aaf9381b5417329afb2d75e86062) | refactor(prefixStorage): prefix keys alias (#655) | pass | 3/39 | **7.7%** | 36 | 10.5s | 8.0x | no |
| 3 | [`88f8e43b`](https://github.com/unjs/unstorage/commit/88f8e43b40ea5533a96118770784ecb58d945243) | fix(s3): implement pagination and fix prefix filtering in listOb | pass | 0/40 | **0.0%** | 40 | 13.8s | 6.1x | no |
| 4 | [`c9361afa`](https://github.com/unjs/unstorage/commit/c9361afa5833d601cf262d137f068e3907fd8c9d) | fix(s3): respect prefix parameter and add pagination for getKeys | pass | 35/40 | **87.5%** | 5 | 10.6s | 8.0x | no |
| 5 | [`2392119c`](https://github.com/unjs/unstorage/commit/2392119c3393dea1b332b87213944754d492020b) | docs(azure): complete azure table storage documentation (#682) | pass | 38/40 | **95.0%** | 2 | 9.8s | 8.7x | no |
| 6 | [`a6c4c2e3`](https://github.com/unjs/unstorage/commit/a6c4c2e321b0ea0184b9f34712ea3aafe45b265c) | chore: update undocs | pass | 38/40 | **95.0%** | 2 | 9.7s | 8.8x | yes |
| 7 | [`869bcf89`](https://github.com/unjs/unstorage/commit/869bcf8961824ebd52f812ca64e3537982004edc) | chore: update undocs | pass | 38/40 | **95.0%** | 2 | 9.2s | 9.2x | yes |
| 8 | [`b0016327`](https://github.com/unjs/unstorage/commit/b0016327a26f5d9d07d33917de4cea4cd460a67a) | chore: update deps | fail | 0/40 | **0.0%** | 40 | 87.5s | 1.0x | yes |
| 9 | [`5e8caa80`](https://github.com/unjs/unstorage/commit/5e8caa807bc877530146d6ca6a10b30d0ae6020c) | chore: sync netlify blob dep range | fail | 4/40 | **10.0%** | 36 | 18.1s | 4.7x | no |
| 10 | [`d557b5c1`](https://github.com/unjs/unstorage/commit/d557b5c1796c469a9c8c9e46254a1c5c4e72fa78) | lint | fail | 34/40 | **85.0%** | 6 | 13.8s | 6.2x | no |
| 11 | [`61b2df1e`](https://github.com/unjs/unstorage/commit/61b2df1eeed92717c1873382c2c4fb83f3022635) | refactor(server): rewrite with web apis | pass | 36/40 | **90.0%** | 4 | 12.8s | 6.6x | no |
| 12 | [`6f809961`](https://github.com/unjs/unstorage/commit/6f8099612649c643e54dd8ccb831a6d9f7579691) | build: bundle driver entries | pass | 38/40 | **95.0%** | 2 | 9.5s | 8.9x | no |
| 13 | [`53510a90`](https://github.com/unjs/unstorage/commit/53510a90c80da535b49e940691cd57b4055d6539) | chore: fix cf tests | pass | 35/40 | **87.5%** | 5 | 9.9s | 8.5x | no |
| 14 | [`1e4adfac`](https://github.com/unjs/unstorage/commit/1e4adfac24f42c8e6c1ad68c74f252b9f624d58b) | chore(release): v2.0.0-alpha.8 | pass | 0/40 | **0.0%** | 40 | 67.4s | 1.3x | yes |
| 15 | [`ef4b73c0`](https://github.com/unjs/unstorage/commit/ef4b73c00099333bf9a34ffa4c6e0f2b4af7a2b3) | chore: update release script | pass | 0/40 | **0.0%** | 40 | 47.9s | 1.8x | yes |
| 16 | [`afbb66ec`](https://github.com/unjs/unstorage/commit/afbb66ec266e0cec613cb087b49f75bf4deaaa41) | build: bundle destr | pass | 38/40 | **95.0%** | 2 | 10.2s | 8.3x | no |
| 17 | [`11697161`](https://github.com/unjs/unstorage/commit/116971616dc972d20c99d548251fc17e0a8b56fd) | chore: update release script | pass | 0/40 | **0.0%** | 40 | 55.7s | 1.5x | yes |
| 18 | [`9f957a34`](https://github.com/unjs/unstorage/commit/9f957a3444cd368660377e5edea6fbecd68ed860) | chore(release): v2.0.0-alpha.9 | pass | 0/40 | **0.0%** | 40 | 57.1s | 1.5x | yes |
| 19 | [`057e60be`](https://github.com/unjs/unstorage/commit/057e60be06f93a6e0cc6eadb0f5904ea9d737ff4) | feat(drivers): declare `import` specifier in driver dependencies | pass | 4/40 | **10.0%** | 36 | 16.7s | 5.1x | no |
| 20 | [`51f91ec8`](https://github.com/unjs/unstorage/commit/51f91ec8737251a0f5a3834d4df2cdf980b2e3e2) | chore: update release script | pass | 0/40 | **0.0%** | 40 | 55.0s | 1.5x | yes |
| 21 | [`7f773be1`](https://github.com/unjs/unstorage/commit/7f773be19216ee28790f00ae51c74ba06169c2ec) | chore(release): v2.0.0-alpha.10 | pass | 0/40 | **0.0%** | 40 | 53.3s | 1.6x | yes |
| 22 | [`ccddb868`](https://github.com/unjs/unstorage/commit/ccddb868aaf1fa63c7477c648023a0d2f11eb307) | refactor(cloudflare): remove legacy `globalThis.__env__` | pass | 35/40 | **87.5%** | 5 | 12.7s | 6.6x | no |
| 23 | [`0dfd172e`](https://github.com/unjs/unstorage/commit/0dfd172efbe8d4375ee749b7a528b174111f7881) | feat(cloudflare)!: resolve binding names from `cloudflare:worker | pass | 35/40 | **87.5%** | 5 | 10.1s | 8.4x | no |
| 24 | [`fe5e549b`](https://github.com/unjs/unstorage/commit/fe5e549b7f65f1ca6cdaea55ce2114ff797009fc) | fix(drivers): import optional dependencies without static specif | pass | 0/41 | **0.0%** | 41 | 13.5s | 6.2x | no |
| 25 | [`2d72e7a3`](https://github.com/unjs/unstorage/commit/2d72e7a30e588f6b8593335b6a1185e7c1b1d90a) | docs: correct stale jest reference in contribution guide (#839) | pass | 39/41 | **95.1%** | 2 | 11.0s | 7.7x | no |
| 26 | [`3f7db233`](https://github.com/unjs/unstorage/commit/3f7db23348bd318837e0fef642a941c00dc79017) | chore(deps): update codecov/codecov-action digest to 303a32d (#8 | pass | 39/41 | **95.1%** | 2 | 11.0s | 7.7x | no |
| 27 | [`d2202056`](https://github.com/unjs/unstorage/commit/d2202056e575bad195cf118c28e6e1c60c314234) | chore(deps): update all non-major dependencies (#841) | pass | 0/41 | **0.0%** | 41 | 69.6s | 1.2x | yes |
| 28 | [`d1debd9a`](https://github.com/unjs/unstorage/commit/d1debd9addfabc16b1186f369a1cfbf840f20e02) | feat: support `getItem(key, { type })` (#610) | pass | 4/41 | **9.8%** | 37 | 18.8s | 4.5x | no |
| 29 | [`f36828b4`](https://github.com/unjs/unstorage/commit/f36828b42f799b219522223afebe75392b7db630) | chore: update deps | pass | 0/41 | **0.0%** | 41 | 79.0s | 1.1x | yes |
| 30 | [`bab8ad89`](https://github.com/unjs/unstorage/commit/bab8ad894c24ca997a05a2254160df913b83f792) | chore: apply automated updates | pass | 36/41 | **87.8%** | 5 | 14.6s | 5.8x | no |
| 31 | [`130b5298`](https://github.com/unjs/unstorage/commit/130b529879c0009f2d11759a64c52d9459029193) | chore: update deps | pass | 0/41 | **0.0%** | 41 | 81.1s | 1.0x | yes |
| 32 | [`aba7648b`](https://github.com/unjs/unstorage/commit/aba7648bc6313b776310b05af7b2cd4db87ae463) | chore: lint | pass | 34/41 | **82.9%** | 7 | 15.4s | 5.5x | no |
| 33 | [`86557889`](https://github.com/unjs/unstorage/commit/865578891edb58d27526ce6be07a9e833633bf9f) | fix(http, s3, cloudflare-kv-http): encode key segments in urls | pass | 1/41 | **2.4%** | 40 | 24.9s | 3.4x | no |
| 34 | [`7bb46df1`](https://github.com/unjs/unstorage/commit/7bb46df1acd78a2f42813ff7634a301b1ab2efad) | fix(netlify-blobs, vercel-runtime-cache, redis, upstash): valida | pass | 1/41 | **2.4%** | 40 | 18.8s | 4.5x | no |
| 35 | [`a81c4c1c`](https://github.com/unjs/unstorage/commit/a81c4c1c1182c6b06372222d0996e489265edf2a) | fix(cloudflare-kv-binding, cloudflare-r2-binding, cloudflare-kv- | pass | 34/41 | **82.9%** | 7 | 13.3s | 6.3x | no |
| 36 | [`8595e68f`](https://github.com/unjs/unstorage/commit/8595e68fa36a25302715904d765ab45b2561d95c) | fix(netlify-blobs): reject control characters and leading/traili | pass | 1/41 | **2.4%** | 40 | 13.8s | 6.1x | no |
| 37 | [`e2a6747f`](https://github.com/unjs/unstorage/commit/e2a6747fe0724aa16f2100239f50a00d909dc325) | fix: reject empty keys and dot segments in storage, prefixStorag | pass | 1/41 | **2.4%** | 40 | 16.9s | 5.0x | no |
| 38 | [`f2377ab6`](https://github.com/unjs/unstorage/commit/f2377ab6022a1dba992b45115ba0d56a93e2a891) | fix(prefixStorage): reject bases containing `?` | pass | 9/41 | **22.0%** | 32 | 16.5s | 5.1x | no |
| 39 | [`5ab2f71f`](https://github.com/unjs/unstorage/commit/5ab2f71f5ddfa7b0a5da54806b769e686f05ea03) | fix(server): ignore query for base keys and reject HEAD/PUT on b | pass | 37/41 | **90.2%** | 4 | 12.9s | 6.5x | no |
| 40 | [`884502a9`](https://github.com/unjs/unstorage/commit/884502a9b468612d19f6613cf8282a79fa9ab361) | fix(cloudflare-cache-binding): encode key segments in cache urls | pass | 36/41 | **87.8%** | 5 | 10.2s | 8.3x | no |
| 41 | [`419921ce`](https://github.com/unjs/unstorage/commit/419921cefb352f571ab2d067eb217e5c645b2a6c) | fix(server): decode paths returned by `resolvePath` | pass | 37/41 | **90.2%** | 4 | 12.8s | 6.6x | no |
| 42 | [`09740a85`](https://github.com/unjs/unstorage/commit/09740a85ce7188f271b413eaca05640201be916e) | fix(vercel-runtime-cache): resolve the request cache on every ca | pass | 37/41 | **90.2%** | 4 | 13.7s | 6.2x | no |
| 43 | [`71ce5b42`](https://github.com/unjs/unstorage/commit/71ce5b42dd7af426bc92e5519aa5c89f933957e8) | chore(deps): lock file maintenance (#846) | pass | 0/41 | **0.0%** | 41 | 67.2s | 1.3x | yes |
| 44 | [`2ce0e232`](https://github.com/unjs/unstorage/commit/2ce0e2323c14db2ff4953fd3d456be2dfb56df69) | chore(deps): update all non-major dependencies (#842) | pass | 0/41 | **0.0%** | 41 | 68.5s | 1.2x | yes |
| 45 | [`a69b4d39`](https://github.com/unjs/unstorage/commit/a69b4d39cf72c888b389e68712df71a1af56f59d) | fix(memory): preserve TTLs beyond the native timer limit (#845) | pass | 4/41 | **9.8%** | 37 | 16.4s | 5.1x | no |
| 46 | [`b33715a4`](https://github.com/unjs/unstorage/commit/b33715a431e9aa29d0a46e9ba0f2353821c12272) | chore(release): v2.0.0-alpha.11 | pass | 0/41 | **0.0%** | 41 | 61.8s | 1.4x | yes |
| 47 | [`9b9f9977`](https://github.com/unjs/unstorage/commit/9b9f9977972102cd27fe047ec58f922757c47935) | chore(deps): update actions/setup-node digest to 949feb2 (#855) | pass | 39/41 | **95.1%** | 2 | 16.6s | 5.1x | no |
| 48 | [`5c947b8e`](https://github.com/unjs/unstorage/commit/5c947b8e68a536e784ba81ecdcf49ce77b55fee0) | chore(deps): lock file maintenance (#856) | pass | 0/41 | **0.0%** | 41 | 70.3s | 1.2x | yes |
| 49 | [`7dfbe68f`](https://github.com/unjs/unstorage/commit/7dfbe68f5756e882b854f2154e7f5dfe29adfec2) | chore: prepare for beta | pass | 0/41 | **0.0%** | 41 | 59.6s | 1.4x | yes |
| 50 | [`5781aae9`](https://github.com/unjs/unstorage/commit/5781aae96f7f34820a99e447df29ceead97e9210) | chore(deps): update all non-major dependencies (#851) | pass | 0/41 | **0.0%** | 41 | 67.2s | 1.3x | yes |
