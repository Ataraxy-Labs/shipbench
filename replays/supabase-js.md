# supabase/supabase-js (50 Real Consecutive PRs)

Upstream: https://github.com/supabase/supabase-js  
Base commit: `fd07c4d9` (40 test units, full baseline: `308.9s`)

## Highlighted Terminal Replays

### PR #45: `11831cf7` (97.6% skipped)

Commit: [11831cf7](https://github.com/supabase/supabase-js/commit/11831cf723b4908439bfa1a6491b04ac39176da3) chore(ci): add filtering logic in changelog (#2933)

```text
$ git checkout -b pr-45 11831cf7
$ land merge pr-45 --onto main
landed:  pr-45
tests:   41 carried, 1 ran / 42 total (97.6% skipped)
wall:    68.1s (full suite baseline: 308.9s, 4.5x faster)
```

### PR #25: `f5013780` (97.5% skipped)

Commit: [f5013780](https://github.com/supabase/supabase-js/commit/f5013780c00ae1796922a103f659ded2e2503c00) docs: fix overriden typo in PostgREST type comments (#2832)

```text
$ git checkout -b pr-25 f5013780
$ land merge pr-25 --onto main
landed:  pr-25
tests:   39 carried, 1 ran / 40 total (97.5% skipped)
wall:    12.8s (full suite baseline: 308.9s, 24.2x faster)
```

### PR #36: `f39eb723` (85.0% skipped)

Commit: [f39eb723](https://github.com/supabase/supabase-js/commit/f39eb7232ac7b2ff7f85cc9d5b0ff250e41147af) fix(auth): add missing colon to Resources line in SIWS message (#2790)

```text
$ git checkout -b pr-36 f39eb723
$ land merge pr-36 --onto main
landed:  pr-36
tests:   34 carried, 6 ran / 40 total (85.0% skipped)
wall:    88.7s (full suite baseline: 308.9s, 3.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`6ede0cbf`](https://github.com/supabase/supabase-js/commit/6ede0cbfc8801bee14f61043578d2f3acf7fa831) | feat(storage): add content-encoding support for uploads (#1949) | pass | 1/40 | **2.5%** | 39 | 398.7s | 0.8x | yes |
| 2 | [`e428dfe1`](https://github.com/supabase/supabase-js/commit/e428dfe1a1fcb20ec7c3627e34b6ad5848ff6d23) | chore(release): version 2.118.0 changelogs (#2766) | pass | 27/40 | **67.5%** | 13 | 126.5s | 2.4x | no |
| 3 | [`780a2142`](https://github.com/supabase/supabase-js/commit/780a21428b177f32b31c0e610ed879da8fe0b069) | chore(deps): bump cli and drop storage pin (#2765) | pass | 13/40 | **32.5%** | 27 | 330.5s | 0.9x | yes |
| 4 | [`ebed4112`](https://github.com/supabase/supabase-js/commit/ebed4112e3c90a71b4147be358bb1e6897a5e355) | test(postgrest): expect non-null view columns from postgrest-typ | pass | 40/40 | **100.0%** | 0 | 5.7s | 54.5x | no |
| 5 | [`bb56484b`](https://github.com/supabase/supabase-js/commit/bb56484b0ee0edfe0a707a2e721852b5f19c727b) | feat(postgrest): expose query builder options to .from method -  | pass | 27/40 | **67.5%** | 13 | 86.7s | 3.6x | no |
| 6 | [`fb83b8e7`](https://github.com/supabase/supabase-js/commit/fb83b8e7e144b714043a35738b9c945d31b3eef2) | chore(deps): bump the actions-minor-and-patch group across 1 dir | pass | 40/40 | **100.0%** | 0 | 5.7s | 54.2x | no |
| 7 | [`9a231ef6`](https://github.com/supabase/supabase-js/commit/9a231ef664435bf616f4acf3935f43184bf07d3e) | chore: sync new capability IDs from canonical spec (#2760) | pass | 40/40 | **100.0%** | 0 | 5.1s | 60.6x | no |
| 8 | [`8181a4d1`](https://github.com/supabase/supabase-js/commit/8181a4d1ae01132245e22d7d313d7a157b67ac62) | chore(deps): bump playwright to 1.64.0 (#2777) | pass | 27/40 | **67.5%** | 13 | 181.1s | 1.7x | yes |
| 9 | [`5adfffef`](https://github.com/supabase/supabase-js/commit/5adfffef8aa540eb735196bec0e3ca250cb579a6) | fix(auth): `deleteUser` miscast empty object to `User` (#2773) | pass | 27/40 | **67.5%** | 13 | 96.9s | 3.2x | no |
| 10 | [`db8c3a45`](https://github.com/supabase/supabase-js/commit/db8c3a450e0652bb6fe55eed842b43fd2920a146) | fix(storage): `exists` reports invalid JWT or missing bucket as  | pass | 27/40 | **67.5%** | 13 | 89.5s | 3.5x | no |
| 11 | [`817c2c14`](https://github.com/supabase/supabase-js/commit/817c2c14ac3d80710a3781e37f15b335a84a66a7) | docs(auth): use social sign-in in OAuth comments (#2784) | pass | 27/40 | **67.5%** | 13 | 171.7s | 1.8x | no |
| 12 | [`51816da3`](https://github.com/supabase/supabase-js/commit/51816da3805daf2aed7393870e34d7e3374edb69) | chore(deps): bump next in realtime-js example (#2787) | pass | 39/40 | **97.5%** | 1 | 108.2s | 2.9x | yes |
| 13 | [`5c35cd83`](https://github.com/supabase/supabase-js/commit/5c35cd830e6e0215936e3983e527ba78344aac36) | fix(storage): ignore undefined FileOptions during upload (#2789) | pass | 27/40 | **67.5%** | 13 | 91.0s | 3.4x | no |
| 14 | [`faf6cada`](https://github.com/supabase/supabase-js/commit/faf6cadafcb70537adeefe2068253741aa2464df) | fix(auth): `global` sign out cleared the local session when the  | pass | 27/40 | **67.5%** | 13 | 87.8s | 3.5x | no |
| 15 | [`ecab7fb6`](https://github.com/supabase/supabase-js/commit/ecab7fb696e331b460205f233c76ef94a2e36c85) | docs(misc): document SDK compatibility with Platform Services (# | pass | 27/40 | **67.5%** | 13 | 76.8s | 4.0x | no |
| 16 | [`b65a661e`](https://github.com/supabase/supabase-js/commit/b65a661e3604d988f7d99252da33bb9909c83e00) | feat(realtime): broadcast persistence (#2690) | pass | 6/40 | **15.0%** | 34 | 92.5s | 3.3x | no |
| 17 | [`d2090f31`](https://github.com/supabase/supabase-js/commit/d2090f3101f67f08074b6a1c60affedd0861d54e) | ci(repo): migrate test configs to supabase cli v3 (#2811) | pass | 1/40 | **2.5%** | 39 | 193.0s | 1.6x | yes |
| 18 | [`0479d9fd`](https://github.com/supabase/supabase-js/commit/0479d9fdafb6bc71dc03fb952ea58a8d9a7b9425) | fix(realtime): include vsn in the unsupported serializer error ( | pass | 14/40 | **35.0%** | 26 | 82.8s | 3.7x | no |
| 19 | [`39e997a4`](https://github.com/supabase/supabase-js/commit/39e997a4e35c8f78d7a29def6e73dfea4b5067e1) | chore: rename functions.invocation.set_auth_token to auth_token  | pass | 40/40 | **100.0%** | 0 | 5.6s | 55.2x | no |
| 20 | [`2d242751`](https://github.com/supabase/supabase-js/commit/2d242751523a8181f876ae41ecda690d017a3ee2) | chore(release): version 2.119.0 changelogs (#2821) | pass | 27/40 | **67.5%** | 13 | 77.2s | 4.0x | no |
| 21 | [`417f8568`](https://github.com/supabase/supabase-js/commit/417f8568c9e6b8bd9852225c23f6d8205eef153b) | chore(supabase): check test setup prerequisites (#2818) | pass | 28/40 | **70.0%** | 12 | 79.9s | 3.9x | no |
| 22 | [`0b83a9c1`](https://github.com/supabase/supabase-js/commit/0b83a9c1594af9ee4667fcf32bf1f77a1a12f0db) | chore(ci): wait for NPM to be ready after a release before updat | pass | 40/40 | **100.0%** | 0 | 5.7s | 54.4x | no |
| 23 | [`6964595d`](https://github.com/supabase/supabase-js/commit/6964595de0298d99e25b658fbe20d8582f98796e) | fix(supabase): report runtime, platform and framework in X-Clien | pass | 28/40 | **70.0%** | 12 | 76.3s | 4.0x | no |
| 24 | [`13211d93`](https://github.com/supabase/supabase-js/commit/13211d930a144fc4b0852bf0698a58097ed6e963) | docs(repo): point CLAUDE.md release workflows at publish.yml (#2 | pass | 40/40 | **100.0%** | 0 | 4.8s | 64.1x | no |
| 25 | [`f5013780`](https://github.com/supabase/supabase-js/commit/f5013780c00ae1796922a103f659ded2e2503c00) | docs: fix overriden typo in PostgREST type comments (#2832) | pass | 39/40 | **97.5%** | 1 | 12.8s | 24.2x | no |
| 26 | [`a62754d0`](https://github.com/supabase/supabase-js/commit/a62754d03a9865ab965eb7b7f6f443d6e5fc5d20) | chore(docs): require reasons for @hidden tags (#2846) | pass | 1/40 | **2.5%** | 39 | 168.8s | 1.8x | yes |
| 27 | [`3b8e9242`](https://github.com/supabase/supabase-js/commit/3b8e9242d10b9c6515a57721dbf8ed37edfb517a) | docs(auth): align MFA recovery code reference with feature avail | pass | 27/40 | **67.5%** | 13 | 86.8s | 3.6x | no |
| 28 | [`54025471`](https://github.com/supabase/supabase-js/commit/54025471750a5d3d78cbfbef6af052f4e5f69f98) | ci(storage): reserve Supabase ports before starting test infrast | pass | 40/40 | **100.0%** | 0 | 5.9s | 52.1x | no |
| 29 | [`93ef33bb`](https://github.com/supabase/supabase-js/commit/93ef33bbe0bb8c184da1c99a4e22fce622d3b2ad) | docs: point agents to the SDK engineering principles (#2872) | pass | 40/40 | **100.0%** | 0 | 4.6s | 66.6x | no |
| 30 | [`56f43601`](https://github.com/supabase/supabase-js/commit/56f43601c113eae8b675312b5cee952ebe58b99c) | chore(release): version 2.119.1 changelogs (#2874) | pass | 27/40 | **67.5%** | 13 | 73.7s | 4.2x | no |
| 31 | [`35ae9216`](https://github.com/supabase/supabase-js/commit/35ae9216f3ebb3f7ec8c435b87298322b27c60c4) | ci(ci): wait for npm tarballs before dispatching dogfood (#2875) | pass | 40/40 | **100.0%** | 0 | 6.9s | 44.6x | no |
| 32 | [`02d2e8f1`](https://github.com/supabase/supabase-js/commit/02d2e8f12079955a28901d95e8513846d01a3c3e) | fix(storage): validate object request URL boundaries (#2878) | pass | 27/40 | **67.5%** | 13 | 83.5s | 3.7x | no |
| 33 | [`840843d4`](https://github.com/supabase/supabase-js/commit/840843d4ccd2b96f24fb218898bb90f80ad8b968) | chore(release): version 2.119.2 changelogs (#2881) | pass | 27/40 | **67.5%** | 13 | 74.6s | 4.1x | no |
| 34 | [`ad56f218`](https://github.com/supabase/supabase-js/commit/ad56f218480c05a4f4eadbd4766359f047b827ae) | chore(storage): drop update_namespace_properties from compliance | pass | 40/40 | **100.0%** | 0 | 5.3s | 58.4x | no |
| 35 | [`524555b4`](https://github.com/supabase/supabase-js/commit/524555b4779d390ec740d69b5835a04223fa6b21) | docs: fix broken heading anchors in README and CONTRIBUTING (#29 | pass | 40/40 | **100.0%** | 0 | 5.2s | 60.0x | no |
| 36 | [`f39eb723`](https://github.com/supabase/supabase-js/commit/f39eb7232ac7b2ff7f85cc9d5b0ff250e41147af) | fix(auth): add missing colon to Resources line in SIWS message ( | pass | 34/40 | **85.0%** | 6 | 88.7s | 3.5x | no |
| 37 | [`38c7403e`](https://github.com/supabase/supabase-js/commit/38c7403e4cac721f67b564583130fa2277f65724) | feat(supabase): add global.clientInfo to append parameters to X- | pass | 28/42 | **66.7%** | 14 | 76.9s | 4.0x | no |
| 38 | [`22848dea`](https://github.com/supabase/supabase-js/commit/22848dea377ce413ac00a249ad97e218a1ef68b6) | docs(misc): add cross-links to auth and postgrest reference docs | pass | 27/42 | **64.3%** | 15 | 86.2s | 3.6x | no |
| 39 | [`724276dc`](https://github.com/supabase/supabase-js/commit/724276dc636ba59be030f78fce106700918f5291) | docs(misc): fix typos in Supabase Service Compatibility sections | pass | 42/42 | **100.0%** | 0 | 6.3s | 48.8x | no |
| 40 | [`6bb0d7ca`](https://github.com/supabase/supabase-js/commit/6bb0d7ca723703000aaf61bdba53037933fbe678) | docs(auth): pass userId in the admin listFactors example (#2903) | pass | 27/42 | **64.3%** | 15 | 95.2s | 3.2x | no |
| 41 | [`4e92d78a`](https://github.com/supabase/supabase-js/commit/4e92d78a5a56a081503ab9a656bac00df2455b8e) | docs(repo): fix npm badge URL in README and Node.js requirement  | pass | 42/42 | **100.0%** | 0 | 9.2s | 33.8x | no |
| 42 | [`164e009e`](https://github.com/supabase/supabase-js/commit/164e009e40f1a3e9293ca49af495ed4831e85360) | chore(storage): drop rename_table and register_table from compli | pass | 42/42 | **100.0%** | 0 | 5.6s | 55.2x | no |
| 43 | [`475cda6a`](https://github.com/supabase/supabase-js/commit/475cda6a2d1ed309418afdb5eecdace21082f09d) | chore(release): version 2.120.0 changelogs (#2932) | pass | 27/42 | **64.3%** | 15 | 85.3s | 3.6x | no |
| 44 | [`5ef551a4`](https://github.com/supabase/supabase-js/commit/5ef551a40407c16cb0005f4b2489b0d51e87b360) | fix(realtime): forward an explicit send() timeout of 0 (#2869) | pass | 14/42 | **33.3%** | 28 | 86.3s | 3.6x | no |
| 45 | [`11831cf7`](https://github.com/supabase/supabase-js/commit/11831cf723b4908439bfa1a6491b04ac39176da3) | chore(ci): add filtering logic in changelog (#2933) | pass | 41/42 | **97.6%** | 1 | 68.1s | 4.5x | no |
| 46 | [`4804bc06`](https://github.com/supabase/supabase-js/commit/4804bc062079f6e39e867beb63820ad8a6257bcf) | docs(auth): correct deleteFactor claim that it signs the user ou | pass | 27/42 | **64.3%** | 15 | 90.7s | 3.4x | no |
| 47 | [`a50f6002`](https://github.com/supabase/supabase-js/commit/a50f6002d96c157d54738e5c4e1bfc71c2a4c834) | test(postgrest): expect non-null counts and constants from postg | pass | 42/42 | **100.0%** | 0 | 7.4s | 41.9x | no |
| 48 | [`55f0ccbc`](https://github.com/supabase/supabase-js/commit/55f0ccbcc6053ef2f53b129ff11d5a50e810ea26) | fix(supabase): request gzip responses on Cloudflare Workers (#30 | pass | 28/43 | **65.1%** | 15 | 78.5s | 3.9x | no |
| 49 | [`90df05ed`](https://github.com/supabase/supabase-js/commit/90df05ed27634f6eb8d66ea24f3fdafe09558fa0) | fix(postgrest): replace earlier preferences in maxAffected (#284 | pass | 27/43 | **62.8%** | 16 | 117.2s | 2.6x | no |
| 50 | [`2a9ce6a5`](https://github.com/supabase/supabase-js/commit/2a9ce6a5ff114c4e05fe6da4544bdf4c494e8813) | fix(auth): return AuthInvalidJwtError when a JWT header or paylo | pass | 34/43 | **79.1%** | 9 | 356.3s | 0.9x | no |
