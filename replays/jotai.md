# pmndrs/jotai (50 Real Consecutive PRs)

Upstream: https://github.com/pmndrs/jotai  
Base commit: `8758ee99` (49 test units, full baseline: `249.4s`)

## Highlighted Terminal Replays

### PR #8: `024ec4f8` (98.0% skipped)

Commit: [024ec4f8](https://github.com/pmndrs/jotai/commit/024ec4f8172e443803b94f242cb64f86e7d6cfcb) chore(test): add onMount test with sibling deps (#3329)

```text
$ git checkout -b pr-8 024ec4f8
$ land merge pr-8 --onto main
landed:  pr-8
tests:   48 carried, 1 ran / 49 total (98.0% skipped)
wall:    11.6s (full suite baseline: 249.4s, 21.5x faster)
```

### PR #44: `facce0d4` (97.7% skipped)

Commit: [facce0d4](https://github.com/pmndrs/jotai/commit/facce0d4dda47a1ebb36a04266aee546efc55bd0) docs: discourage using store methods in the write function (#3398)

```text
$ git checkout -b pr-44 facce0d4
$ land merge pr-44 --onto main
landed:  pr-44
tests:   42 carried, 1 ran / 43 total (97.7% skipped)
wall:    11.0s (full suite baseline: 249.4s, 22.6x faster)
```

### PR #38: `eb81bc40` (56.8% skipped)

Commit: [eb81bc40](https://github.com/pmndrs/jotai/commit/eb81bc40d8b923ab740d7f9826bf03cadbea1b8c) fix(utils): handle circular references and typed arrays in freezeAtom (#3383)

```text
$ git checkout -b pr-38 eb81bc40
$ land merge pr-38 --onto main
landed:  pr-38
tests:   25 carried, 19 ran / 44 total (56.8% skipped)
wall:    14.3s (full suite baseline: 249.4s, 17.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`ae160f77`](https://github.com/pmndrs/jotai/commit/ae160f7711e69f03255377a606e2fcc344757e6d) | docs: update bunja docs for v3 api changes (#3319) | pass | 49/49 | **100.0%** | 0 | 149.0s | 1.7x | no |
| 2 | [`59cbf2fb`](https://github.com/pmndrs/jotai/commit/59cbf2fb49d5882381f469a9af78eb1b3e36e505) | workflow: stricter permissions 2 | pass | 49/49 | **100.0%** | 0 | 4.8s | 52.5x | no |
| 3 | [`a3ae40ac`](https://github.com/pmndrs/jotai/commit/a3ae40ac3ceda041526fff52db08d2258dae25d0) | docs: clarify browser storage in Next.js (#3321) | pass | 49/49 | **100.0%** | 0 | 4.4s | 56.5x | no |
| 4 | [`d0df35bf`](https://github.com/pmndrs/jotai/commit/d0df35bfba4e21764653c93d9d26acb9399fcd0b) | update pnpm etc (#3323) | pass | 0/49 | **0.0%** | 49 | 225.3s | 1.1x | yes |
| 5 | [`d20c2fe6`](https://github.com/pmndrs/jotai/commit/d20c2fe689fb886db067c5982599598e9534c6bc) | docs: update "derive" docs to match the new eager APIs (#3325) | pass | 49/49 | **100.0%** | 0 | 45.0s | 5.5x | no |
| 6 | [`802c27ee`](https://github.com/pmndrs/jotai/commit/802c27ee372317a7a0d7f4ba6eac821443ca9993) | feat(website): update Vite guide for Vite 8 (#3327) | pass | 49/49 | **100.0%** | 0 | 41.3s | 6.0x | no |
| 7 | [`48284a31`](https://github.com/pmndrs/jotai/commit/48284a3103558209eb28b04f24e028aa771bcf25) | feat(website): add `jotai-rolldown` (#3328) | pass | 49/49 | **100.0%** | 0 | 4.5s | 54.8x | no |
| 8 | [`024ec4f8`](https://github.com/pmndrs/jotai/commit/024ec4f8172e443803b94f242cb64f86e7d6cfcb) | chore(test): add onMount test with sibling deps (#3329) | pass | 48/49 | **98.0%** | 1 | 11.6s | 21.5x | no |
| 9 | [`22ae5637`](https://github.com/pmndrs/jotai/commit/22ae5637687d6c14b784293cc9e2f60b57b6b364) | docs(storage): fix unbalanced parenthesis in RESET example (#333 | pass | 49/49 | **100.0%** | 0 | 4.7s | 53.3x | no |
| 10 | [`563f0590`](https://github.com/pmndrs/jotai/commit/563f0590c244891921ebd134be0bab95281d9845) | fix(vanilla/utils/atomWithStorage): apply reviver when parsing s | pass | 26/49 | **53.1%** | 23 | 41.1s | 6.1x | no |
| 11 | [`32708c88`](https://github.com/pmndrs/jotai/commit/32708c88440ed16fc164a90096ef32b8e3091202) | fix(internals): throw stackoverflow errors synchronously (#3330) | pass | 3/49 | **6.1%** | 46 | 113.4s | 2.2x | no |
| 12 | [`2f233f98`](https://github.com/pmndrs/jotai/commit/2f233f98bbd5e2e99778be7c545ffae52e631e07) | chore(docs): note about stack overflow (#3332) | pass | 49/49 | **100.0%** | 0 | 5.2s | 48.0x | no |
| 13 | [`241225ce`](https://github.com/pmndrs/jotai/commit/241225ce613d4dbc52c1da3f4b9589539321afad) | chore(deps): update dev dependencies (#3335) | pass | 0/49 | **0.0%** | 49 | 125.9s | 2.0x | yes |
| 14 | [`ddd36007`](https://github.com/pmndrs/jotai/commit/ddd36007f99903a2258ee47bcd4490ad4589602e) | v2.20.1 | pass | 0/49 | **0.0%** | 49 | 75.3s | 3.3x | yes |
| 15 | [`937d0486`](https://github.com/pmndrs/jotai/commit/937d048639c897cb25af1d1d78736dea5791d897) | fix(ci): pin downlevel-dts typescript to fix build failure (#335 | pass | 0/49 | **0.0%** | 49 | 185.6s | 1.3x | yes |
| 16 | [`d8ed488c`](https://github.com/pmndrs/jotai/commit/d8ed488ce2c2e67aecb853f73aab4ae34e0fa63d) | fix(workflow): ecosystem-ci (#3356) | pass | 49/49 | **100.0%** | 0 | 6.3s | 39.8x | no |
| 17 | [`bc273fd1`](https://github.com/pmndrs/jotai/commit/bc273fd1044d8010b95a2df5a1e9571bb1bd735c) | fix(vanilla): subscriber not notified after nested store.set and | pass | 3/49 | **6.1%** | 46 | 14.4s | 17.3x | no |
| 18 | [`5c4ca26b`](https://github.com/pmndrs/jotai/commit/5c4ca26b0db5571114be58393e17854a771f7790) | v2.20.2 | pass | 0/49 | **0.0%** | 49 | 154.9s | 1.6x | yes |
| 19 | [`8fc1b3d2`](https://github.com/pmndrs/jotai/commit/8fc1b3d2fef7cd9b4d90d2a845365a6c36ea6e2b) | set publish tag next | pass | 49/49 | **100.0%** | 0 | 5.4s | 46.0x | no |
| 20 | [`86e74bd5`](https://github.com/pmndrs/jotai/commit/86e74bd5789489801fe1d9f7d550bc4211268fe7) | Revert "set publish tag next" | pass | 49/49 | **100.0%** | 0 | 5.7s | 43.7x | no |
| 21 | [`56a9cc51`](https://github.com/pmndrs/jotai/commit/56a9cc51de8a5dd762b95a145820f12589cc47c9) | use node 24 | pass | 49/49 | **100.0%** | 0 | 6.0s | 41.5x | no |
| 22 | [`76bc2e8f`](https://github.com/pmndrs/jotai/commit/76bc2e8f86333d57b30e5fc3fab5d52a5cc2e1b4) | docs: add Jotai skill documentation (#3361) | pass | 49/49 | **100.0%** | 0 | 5.7s | 43.4x | no |
| 23 | [`5f5c844c`](https://github.com/pmndrs/jotai/commit/5f5c844c503dd37e5e4d14e3e742cfd9b3f5aa17) | fix(unwrap): prevent infinite microtask loop on rejected source  | pass | 26/49 | **53.1%** | 23 | 13.3s | 18.7x | no |
| 24 | [`3e0b9ffa`](https://github.com/pmndrs/jotai/commit/3e0b9ffad54b2fbedf2165a82d06ae6bcf1ebd67) | v2.20.3 | pass | 0/49 | **0.0%** | 49 | 217.3s | 1.1x | yes |
| 25 | [`8d5724bf`](https://github.com/pmndrs/jotai/commit/8d5724bfeb7fc973db9f8333a8a86cb5a2255903) | Clarify that effects run after the triggering write completes. ( | pass | 49/49 | **100.0%** | 0 | 6.7s | 37.2x | no |
| 26 | [`0adc6c63`](https://github.com/pmndrs/jotai/commit/0adc6c63e5ec7a0b15294c530bc62a4acde90f88) | v3 (#3337) | pass | 0/44 | **0.0%** | 44 | 79.7s | 3.1x | yes |
| 27 | [`a52e4268`](https://github.com/pmndrs/jotai/commit/a52e4268e9ee29de2fbafd1d72aa5ede5c74827a) | chore(deps): update dev dependencies (breaking for v3: drop node | pass | 0/44 | **0.0%** | 44 | 79.2s | 3.2x | yes |
| 28 | [`89d4fddd`](https://github.com/pmndrs/jotai/commit/89d4fddd1949628e50952fc8ac1b09786248dfca) | v3.0.0 | pass | 0/44 | **0.0%** | 44 | 112.8s | 2.2x | yes |
| 29 | [`5a613709`](https://github.com/pmndrs/jotai/commit/5a613709773ffcce1abd8ce97bb1b060e48b441a) | docs: clarify fork branch contribution flow (#3372) | pass | 44/44 | **100.0%** | 0 | 8.5s | 29.4x | no |
| 30 | [`0c23f15a`](https://github.com/pmndrs/jotai/commit/0c23f15ab895be1d2b1df985a104fbb77cb9a845) | fix(vanilla): export store type (#3370) | pass | 0/44 | **0.0%** | 44 | 16.6s | 15.0x | no |
| 31 | [`85aa9519`](https://github.com/pmndrs/jotai/commit/85aa951942dc57493297d67108203662ca799b22) | fix #3371 (#3373) | pass | 14/44 | **31.8%** | 30 | 16.1s | 15.4x | no |
| 32 | [`5ea9573b`](https://github.com/pmndrs/jotai/commit/5ea9573b5ff91ce26510088d2807af6539b79167) | chore(deps): update dev dependencies (#3374) | pass | 0/44 | **0.0%** | 44 | 92.6s | 2.7x | yes |
| 33 | [`6abd0ae3`](https://github.com/pmndrs/jotai/commit/6abd0ae3365e02ab432fba4b6e8e6f00aafbf508) | v3.0.1 | pass | 0/44 | **0.0%** | 44 | 70.8s | 3.5x | yes |
| 34 | [`01a71c37`](https://github.com/pmndrs/jotai/commit/01a71c37b15c5c837137b47802352f2a4bb35756) | empty commit | pass | 44/44 | **100.0%** | 0 | 5.6s | 44.5x | no |
| 35 | [`dceab087`](https://github.com/pmndrs/jotai/commit/dceab08751320d2bfd707e7a54a880db73d7a069) | Document debounce vs async cancellation caveat (#3376) | pass | 44/44 | **100.0%** | 0 | 7.5s | 33.5x | no |
| 36 | [`cf02a7f8`](https://github.com/pmndrs/jotai/commit/cf02a7f81cd9b0cf7d10a7c625046631001c9c8f) | docs: update documentation for Jotai v3 (#3377) | pass | 44/44 | **100.0%** | 0 | 5.9s | 42.1x | no |
| 37 | [`e5971ba4`](https://github.com/pmndrs/jotai/commit/e5971ba44866d070564a0a30187f6976fee0e350) | docs: align website and examples with Jotai v3 (#3378) | pass | 44/44 | **100.0%** | 0 | 121.1s | 2.1x | yes |
| 38 | [`eb81bc40`](https://github.com/pmndrs/jotai/commit/eb81bc40d8b923ab740d7f9826bf03cadbea1b8c) | fix(utils): handle circular references and typed arrays in freez | pass | 25/44 | **56.8%** | 19 | 14.3s | 17.5x | no |
| 39 | [`c4e3bc34`](https://github.com/pmndrs/jotai/commit/c4e3bc34c4e53fb331cfc68c94b2b7a8ad7aa465) | fix(internals): unmount the last dependency when it is removed ( | pass | 0/44 | **0.0%** | 44 | 15.2s | 16.4x | no |
| 40 | [`61623dd1`](https://github.com/pmndrs/jotai/commit/61623dd12e8c2f98502ce9b618332d0c39f2f7f1) | chore(deps): update dev dependencies (#3388) | pass | 0/44 | **0.0%** | 44 | 124.7s | 2.0x | yes |
| 41 | [`9de9377d`](https://github.com/pmndrs/jotai/commit/9de9377d10a5ac01388764b89458e2d7091d29d4) | v3.0.2 | pass | 0/44 | **0.0%** | 44 | 119.9s | 2.1x | yes |
| 42 | [`9f4992c2`](https://github.com/pmndrs/jotai/commit/9f4992c2e6368f3121694a9330f92c75d45ee602) | fix(internals): do not prune dependencies when a superseded prom | pass | 0/44 | **0.0%** | 44 | 17.4s | 14.3x | no |
| 43 | [`5fe0e825`](https://github.com/pmndrs/jotai/commit/5fe0e825f9674b16162e6952c0a1afea01c1485f) | Remove the remaining deprecated utilities (#3379) | pass | 0/43 | **0.0%** | 43 | 14.9s | 16.7x | no |
| 44 | [`facce0d4`](https://github.com/pmndrs/jotai/commit/facce0d4dda47a1ebb36a04266aee546efc55bd0) | docs: discourage using store methods in the write function (#339 | pass | 42/43 | **97.7%** | 1 | 11.0s | 22.6x | no |
| 45 | [`49d91d54`](https://github.com/pmndrs/jotai/commit/49d91d544a228d8210c92c99b741f293645b6356) | fix(internals): detect a change in store.set by the store epoch  | pass | 0/43 | **0.0%** | 43 | 14.5s | 17.1x | no |
| 46 | [`86b4b0cc`](https://github.com/pmndrs/jotai/commit/86b4b0ccde1098c28ca796c2bfde89e3ee3f7b8c) | docs: useAtomValueRaw picks up a change made before it subscribe | pass | 43/43 | **100.0%** | 0 | 46.9s | 5.3x | no |
| 47 | [`8a0d6181`](https://github.com/pmndrs/jotai/commit/8a0d618172650c1fb63db9afa1b9f6701734cda4) | feat(internals): unreconciled atoms (#3396) | pass | 0/43 | **0.0%** | 43 | 12.5s | 19.9x | no |
| 48 | [`6d1093bd`](https://github.com/pmndrs/jotai/commit/6d1093bd200be6aa05976a85287bd3f3b9b98f3f) | fix(react): show a value set while hidden in Activity (#3403) | pass | 14/43 | **32.6%** | 29 | 14.6s | 17.1x | no |
| 49 | [`038e5bcd`](https://github.com/pmndrs/jotai/commit/038e5bcddc7a190a6b19ec194f1061d5539208ba) | chore(deps): update dev dependencies (#3404) | pass | 0/43 | **0.0%** | 43 | 181.5s | 1.4x | yes |
| 50 | [`cee57633`](https://github.com/pmndrs/jotai/commit/cee57633e01e301cf5a60226f073f9de37544d39) | v3.1.0 | pass | 0/43 | **0.0%** | 43 | 191.7s | 1.3x | yes |
