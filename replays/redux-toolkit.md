# reduxjs/redux-toolkit (50 Real Consecutive PRs)

Upstream: https://github.com/reduxjs/redux-toolkit  
Base commit: `37ca0907` (74 test units, full baseline: `243.8s`)

## Highlighted Terminal Replays

### PR #37: `8a8f2d39` (96.5% skipped)

Commit: [8a8f2d39](https://github.com/reduxjs/redux-toolkit/commit/8a8f2d394b7d050a3924b351e30c1f3c5072955f) Add RTK Query "Request Behavior" docs page and reorganize cache docs (#5649)

```text
$ git checkout -b pr-37 8a8f2d39
$ land merge pr-37 --onto main
landed:  pr-37
tests:   82 carried, 3 ran / 85 total (96.5% skipped)
wall:    11.6s (full suite baseline: 243.8s, 21.0x faster)
```

### PR #48: `1785ba69` (96.5% skipped)

Commit: [1785ba69](https://github.com/reduxjs/redux-toolkit/commit/1785ba69363a1ffbbe4aa882c01359f67d60356b) Update AI review to DiffLoupe 0.6.0 and link the review viewer (#5682)

```text
$ git checkout -b pr-48 1785ba69
$ land merge pr-48 --onto main
landed:  pr-48
tests:   83 carried, 3 ran / 86 total (96.5% skipped)
wall:    14.8s (full suite baseline: 243.8s, 16.4x faster)
```

### PR #38: `8b52c472` (96.5% skipped)

Commit: [8b52c472](https://github.com/reduxjs/redux-toolkit/commit/8b52c4728269a8e25595a4b17fb8b6d46b20a540) docs: correct `useQueryState` result type signature (#5629)

```text
$ git checkout -b pr-38 8b52c472
$ land merge pr-38 --onto main
landed:  pr-38
tests:   82 carried, 3 ran / 85 total (96.5% skipped)
wall:    16.0s (full suite baseline: 243.8s, 15.3x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`eaf38fcc`](https://github.com/reduxjs/redux-toolkit/commit/eaf38fcca2301973d818f6d4b4a792a5223ab29c) | Add `getState`, `dispatch`, and `fork` to `ForkedTaskAPI` (#5572 | pass | 4/74 | **5.4%** | 70 | 42.8s | 5.7x | no |
| 2 | [`7114787e`](https://github.com/reduxjs/redux-toolkit/commit/7114787e8110819230340c860281f89b240886a1) | Fix public type names shown in editor hovers (#5575) | pass | 0/74 | **0.0%** | 74 | 3.3s | 74.8x | yes |
| 3 | [`243b466d`](https://github.com/reduxjs/redux-toolkit/commit/243b466d2ec9876d936b9384191ed0175f4ac290) | Add `api.util.getMiddlewareState()` and `isSubscribed()` on quer | pass | 70/75 | **93.3%** | 5 | 44.5s | 5.5x | no |
| 4 | [`23002a1c`](https://github.com/reduxjs/redux-toolkit/commit/23002a1c3e8bc92023c7b3796b094ac1f92ab80b) | Track each cache key's request, timers and lifecycle through rec | pass | 4/76 | **5.3%** | 72 | 51.3s | 4.8x | no |
| 5 | [`e8678de0`](https://github.com/reduxjs/redux-toolkit/commit/e8678de02c0d8fa29d8c0c21f0511cbb52b58205) | Resolve `initiate()` promises with their own request result, and | pass | 4/77 | **5.2%** | 73 | 75.1s | 3.2x | no |
| 6 | [`c03783eb`](https://github.com/reduxjs/redux-toolkit/commit/c03783eb0242272841e7d8d9dccb1c7bc4f5aef6) | Settle and abort every running request for a key when its entry  | pass | 34/77 | **44.2%** | 43 | 79.3s | 3.1x | no |
| 7 | [`e8ac02dc`](https://github.com/reduxjs/redux-toolkit/commit/e8ac02dc9c6762fcffb0d5bb50ea107ea08a52e3) | Add named public types so editor hovers stay readable (#5576) | pass | 3/78 | **3.8%** | 75 | 48.1s | 5.1x | no |
| 8 | [`0104199b`](https://github.com/reduxjs/redux-toolkit/commit/0104199b114d682ba0432e47e6505109746b6c4a) | Fix endpoint maxRetries being ignored with a retry() retryCondit | pass | 34/78 | **43.6%** | 44 | 82.4s | 3.0x | no |
| 9 | [`23732522`](https://github.com/reduxjs/redux-toolkit/commit/23732522532ebce8a27d01eb35f69ca2ca8219a1) | Add startReason to BaseQueryApi and query lifecycle APIs (#4757) | pass | 4/79 | **5.1%** | 75 | 43.1s | 5.7x | no |
| 10 | [`d0983825`](https://github.com/reduxjs/redux-toolkit/commit/d09838254551757aadbe37e61742e938054592e6) | Add `endpoint.getRunningQuery` and `initiate` `retainFor` option | pass | 4/80 | **5.0%** | 76 | 47.0s | 5.2x | no |
| 11 | [`80847053`](https://github.com/reduxjs/redux-toolkit/commit/808470538a02247e55eeb3b9e01983a0b9e0a2ea) | Allow `pollingInterval` to be a function of the cache entry (#56 | fail | 3/80 | **3.8%** | 77 | 46.0s | 5.3x | no |
| 12 | [`5a3e6273`](https://github.com/reduxjs/redux-toolkit/commit/5a3e62739878e3fafb109a4bfd3102a62bd6b3f0) | docs: remove duplicated words in JSDoc and test comment (#5616) | pass | 34/80 | **42.5%** | 46 | 47.1s | 5.2x | no |
| 13 | [`615af2fd`](https://github.com/reduxjs/redux-toolkit/commit/615af2fdac287d23f1185d351821af8a26863596) | fix(codegen): escape `*/` in descriptions written to generated c | pass | 77/80 | **96.2%** | 3 | 12.1s | 20.2x | no |
| 14 | [`7aa03bb0`](https://github.com/reduxjs/redux-toolkit/commit/7aa03bb0ebcfb38d7b4c4d0218d7d2391e4cf1f4) | fix(toolkit): keep `prepare` parameter types when wrapping `crea | pass | 4/80 | **5.0%** | 76 | 44.4s | 5.5x | no |
| 15 | [`f1d2de3b`](https://github.com/reduxjs/redux-toolkit/commit/f1d2de3b6572d5b6fff2b0cfbbb29963c85e5ac1) | fix(entityAdapter): keep ids order when an update changes an ent | fail | 4/80 | **5.0%** | 76 | 46.1s | 5.3x | no |
| 16 | [`709ed26d`](https://github.com/reduxjs/redux-toolkit/commit/709ed26df563e772aca50b059c53fbba6349f39a) | fix(toolkit): `fetchBaseQuery` timeouts when a request provides  | pass | 34/80 | **42.5%** | 46 | 44.5s | 5.5x | no |
| 17 | [`eb93773b`](https://github.com/reduxjs/redux-toolkit/commit/eb93773b968bb561cae6c9e2760720f3733ed917) | Fix refetch defaults and shared polling preferences (#5593) | pass | 4/81 | **4.9%** | 77 | 47.5s | 5.1x | no |
| 18 | [`ffc0a44e`](https://github.com/reduxjs/redux-toolkit/commit/ffc0a44e3b077c9b662a18c7415033d46dc6b18c) | fix(toolkit): `retry.fail()` in a `backoff` function nesting the | fail | 34/81 | **42.0%** | 47 | 44.3s | 5.5x | no |
| 19 | [`7da30847`](https://github.com/reduxjs/redux-toolkit/commit/7da30847f6bb3c6578d8203397f5cd85d4d6b5e4) | fix(query): append query parameters before URL fragments (#5598) | pass | 34/81 | **42.0%** | 47 | 47.5s | 5.1x | no |
| 20 | [`1a7d3b52`](https://github.com/reduxjs/redux-toolkit/commit/1a7d3b5251ceda61b77928e357a22086b45aaab1) | docs: correct createAsyncThunk and setupListeners descriptions ( | pass | 34/81 | **42.0%** | 47 | 42.4s | 5.8x | no |
| 21 | [`2a773ed0`](https://github.com/reduxjs/redux-toolkit/commit/2a773ed0c61f074857a712a6e36d22ef3f14bfce) | fix(query): allow boolean/number in headers (#5621) | pass | 34/81 | **42.0%** | 47 | 48.7s | 5.0x | no |
| 22 | [`57e43a14`](https://github.com/reduxjs/redux-toolkit/commit/57e43a142ec67a9eae5b6e1f29ee2f72c069e43c) | docs: pass enhancers as a callback in the `configureStore` warni | pass | 78/81 | **96.3%** | 3 | 13.5s | 18.1x | no |
| 23 | [`75c2d32d`](https://github.com/reduxjs/redux-toolkit/commit/75c2d32d1b423333390be3cc8d8f30c225354162) | Document getCacheEntryRemovedReason (#5622) | pass | 78/81 | **96.3%** | 3 | 11.3s | 21.5x | no |
| 24 | [`45eb0379`](https://github.com/reduxjs/redux-toolkit/commit/45eb0379c719ddfaeee6a39f43222cee01515caa) | Release 2.15.0 | pass | 0/81 | **0.0%** | 81 | 111.9s | 2.2x | yes |
| 25 | [`40b6cc3a`](https://github.com/reduxjs/redux-toolkit/commit/40b6cc3a44e9b6a9a62a6813e0bd6144afcf02b7) | feat(toolkit): add checkCurrent to listener take and condition ( | pass | 4/81 | **4.9%** | 77 | 50.6s | 4.8x | no |
| 26 | [`b6e37973`](https://github.com/reduxjs/redux-toolkit/commit/b6e37973eb43aad7db0ecbe7a8a24af8c066fd4d) | fix(toolkit): report errors from autoJoined listener tasks (#563 | pass | 4/81 | **4.9%** | 77 | 49.2s | 5.0x | no |
| 27 | [`4a3ad9ab`](https://github.com/reduxjs/redux-toolkit/commit/4a3ad9ab235a09420dc923f3325f813b11eecb0c) | AI review: build tilth from crates.io (#5636) | pass | 78/81 | **96.3%** | 3 | 13.0s | 18.7x | no |
| 28 | [`deff1ed2`](https://github.com/reduxjs/redux-toolkit/commit/deff1ed2f633301701898f49b30fe0db7cac597b) | Add `api.util.removeQueryData` (#5632) | pass | 4/82 | **4.9%** | 78 | 50.1s | 4.9x | no |
| 29 | [`4caee98f`](https://github.com/reduxjs/redux-toolkit/commit/4caee98fa10cd63d8c2e8f169a70364469f0b4cb) | Keep a forked task's outcome when its listener finishes after th | pass | 4/82 | **4.9%** | 78 | 42.9s | 5.7x | no |
| 30 | [`d5536c1b`](https://github.com/reduxjs/redux-toolkit/commit/d5536c1bbf9afc6a3357c2fa110cb1c1cfe02260) | Expand listener middleware docs for `checkCurrent`, forked task  | pass | 77/82 | **93.9%** | 5 | 54.0s | 4.5x | no |
| 31 | [`eb07cc7e`](https://github.com/reduxjs/redux-toolkit/commit/eb07cc7edd1f704f78069d65874b3ae61ab22ba1) | Add a seconds value for `refetchOnFocus`/`refetchOnReconnect`, a | pass | 4/82 | **4.9%** | 78 | 49.8s | 4.9x | no |
| 32 | [`b6c7d0d3`](https://github.com/reduxjs/redux-toolkit/commit/b6c7d0d38f3947fd5f1522dd97d2ff047f863790) | Refetch entries invalidated while their request is running under | fail | 34/82 | **41.5%** | 48 | 48.1s | 5.1x | no |
| 33 | [`7bc9f693`](https://github.com/reduxjs/redux-toolkit/commit/7bc9f693308130caaf51d1b3c169718b736f1db6) | feat(query): add guarded undo for optimistic updates (#5599) | pass | 4/83 | **4.8%** | 79 | 43.5s | 5.6x | no |
| 34 | [`d8321859`](https://github.com/reduxjs/redux-toolkit/commit/d8321859f4be41ec2130de953021ab8e95158de3) | Add options argument to `upsertQueryEntries` for in-flight fetch | pass | 4/84 | **4.8%** | 80 | 44.3s | 5.5x | no |
| 35 | [`c57c3ab2`](https://github.com/reduxjs/redux-toolkit/commit/c57c3ab22fff2731087fea48e3c205157cb91b87) | Stop `initiate()` results from keeping the settled store state a | fail | 4/85 | **4.7%** | 81 | 43.7s | 5.6x | no |
| 36 | [`444d7923`](https://github.com/reduxjs/redux-toolkit/commit/444d7923dec1dbefe36cda4b11c915b65bbb475f) | Count retainFor once instead of on every later unsubscribe (#564 | pass | 34/85 | **40.0%** | 51 | 48.2s | 5.1x | no |
| 37 | [`8a8f2d39`](https://github.com/reduxjs/redux-toolkit/commit/8a8f2d394b7d050a3924b351e30c1f3c5072955f) | Add RTK Query "Request Behavior" docs page and reorganize cache  | pass | 82/85 | **96.5%** | 3 | 11.6s | 21.0x | no |
| 38 | [`8b52c472`](https://github.com/reduxjs/redux-toolkit/commit/8b52c4728269a8e25595a4b17fb8b6d46b20a540) | docs: correct `useQueryState` result type signature (#5629) | pass | 82/85 | **96.5%** | 3 | 16.0s | 15.3x | no |
| 39 | [`b87a80fe`](https://github.com/reduxjs/redux-toolkit/commit/b87a80fef61a899161da6be4cb49cbc9ab4ce24c) | fix(types): export WritableNonArrayDraft (#5651) | fail | 4/85 | **4.7%** | 81 | 57.0s | 4.3x | no |
| 40 | [`87f9aa7d`](https://github.com/reduxjs/redux-toolkit/commit/87f9aa7d4aaa3b2ef76822a0f42234ca6b2f2427) | fix(query): release abort listeners after retry backoff (#5657) | pass | 4/86 | **4.7%** | 82 | 43.4s | 5.6x | no |
| 41 | [`37f596f0`](https://github.com/reduxjs/redux-toolkit/commit/37f596f011a93f154333af1f8e72604b2ad0cc9b) | fix(query): don't reuse an object with different keys in copyWit | pass | 33/86 | **38.4%** | 53 | 44.8s | 5.4x | no |
| 42 | [`fcbe8efc`](https://github.com/reduxjs/redux-toolkit/commit/fcbe8efcd3e1f10946fee0d3e7a5cb2bfda0b89d) | fix(toolkit): keep the hook's `initialPageParam` on infinite que | pass | 34/86 | **39.5%** | 52 | 45.5s | 5.4x | no |
| 43 | [`8f324d35`](https://github.com/reduxjs/redux-toolkit/commit/8f324d35bd97467f02a5a417108e798758fbf06f) | fix(query): don't refetch cached pages when upserting an infinit | pass | 34/86 | **39.5%** | 52 | 99.7s | 2.4x | no |
| 44 | [`c885432c`](https://github.com/reduxjs/redux-toolkit/commit/c885432ccd85487f5bee347cf9991ba6bcde7487) | Preserve independent subscriptions during batched notifications  | pass | 4/86 | **4.7%** | 82 | 45.8s | 5.3x | no |
| 45 | [`81c61491`](https://github.com/reduxjs/redux-toolkit/commit/81c614914ac6be60093f6a1079bb86d1a62730bd) | Bump Immer to 11.2.14 to pick up perf improvements (#5662) | pass | 0/86 | **0.0%** | 86 | 111.5s | 2.2x | yes |
| 46 | [`78e9a12f`](https://github.com/reduxjs/redux-toolkit/commit/78e9a12f1176e2eace65731f76f9ef7168e881cb) | Release 2.16.0 | pass | 0/86 | **0.0%** | 86 | 106.1s | 2.3x | yes |
| 47 | [`00c0dc13`](https://github.com/reduxjs/redux-toolkit/commit/00c0dc138a55c46b801cf7287630b887bfb41058) | Speed up key filtering in named hook types (#5679) | pass | 4/86 | **4.7%** | 82 | 49.1s | 5.0x | no |
| 48 | [`1785ba69`](https://github.com/reduxjs/redux-toolkit/commit/1785ba69363a1ffbbe4aa882c01359f67d60356b) | Update AI review to DiffLoupe 0.6.0 and link the review viewer ( | pass | 83/86 | **96.5%** | 3 | 14.8s | 16.4x | no |
| 49 | [`b0ee55c6`](https://github.com/reduxjs/redux-toolkit/commit/b0ee55c638b863028c227683e7672d1a43a6371a) | Add a type-checking cost benchmark (#5688) | pass | 0/86 | **0.0%** | 86 | 108.3s | 2.3x | yes |
| 50 | [`53d701b6`](https://github.com/reduxjs/redux-toolkit/commit/53d701b699b402b5baf1bae740f7c5c82a48f171) | Allow `upsertQueryData` to accept a promise (#5680) | fail | 4/86 | **4.7%** | 82 | 54.3s | 4.5x | no |
