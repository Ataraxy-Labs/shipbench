# pmndrs/zustand (50 Real Consecutive PRs)

Upstream: https://github.com/pmndrs/zustand  
Base commit: `4e9bcf0c` (13 test units, full baseline: `34.0s`)

## Highlighted Terminal Replays

### PR #1: `8ec2169e` (0.0% skipped)

Commit: [8ec2169e](https://github.com/pmndrs/zustand/commit/8ec2169e85d53899a98007c9d2465d3f11ac1281) chore(deps): update dev dependencies (#3486)

```text
$ git checkout -b pr-1 8ec2169e
$ land merge pr-1 --onto main
landed:  pr-1
tests:   0 carried, 13 ran / 13 total (0.0% skipped)
wall:    39.5s (full suite baseline: 34.0s, 0.9x faster)
```

### PR #2: `6bc451ef` (0.0% skipped)

Commit: [6bc451ef](https://github.com/pmndrs/zustand/commit/6bc451efd5f0d4ef6e7b2c8d6fc6f8340562a31d) 5.0.13

```text
$ git checkout -b pr-2 6bc451ef
$ land merge pr-2 --onto main
landed:  pr-2
tests:   0 carried, 13 ran / 13 total (0.0% skipped)
wall:    49.5s (full suite baseline: 34.0s, 0.7x faster)
```

### PR #3: `7134647e` (100.0% skipped)

Commit: [7134647e](https://github.com/pmndrs/zustand/commit/7134647e1ed29e095c00d424bf225ad22c49940b) docs(react): fix useStore signature in reference docs (#3487)

```text
$ git checkout -b pr-3 7134647e
$ land merge pr-3 --onto main
landed:  pr-3
tests:   13 carried, 0 ran / 13 total (100.0% skipped)
wall:    7.2s (full suite baseline: 34.0s, 4.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`8ec2169e`](https://github.com/pmndrs/zustand/commit/8ec2169e85d53899a98007c9d2465d3f11ac1281) | chore(deps): update dev dependencies (#3486) | pass | 0/13 | **0.0%** | 13 | 39.5s | 0.9x | yes |
| 2 | [`6bc451ef`](https://github.com/pmndrs/zustand/commit/6bc451efd5f0d4ef6e7b2c8d6fc6f8340562a31d) | 5.0.13 | pass | 0/13 | **0.0%** | 13 | 49.5s | 0.7x | yes |
| 3 | [`7134647e`](https://github.com/pmndrs/zustand/commit/7134647e1ed29e095c00d424bf225ad22c49940b) | docs(react): fix useStore signature in reference docs (#3487) | pass | 13/13 | **100.0%** | 0 | 7.2s | 4.7x | no |
| 4 | [`3edacaea`](https://github.com/pmndrs/zustand/commit/3edacaea31bd1f6b3d743e42acc024cca2e7c3e9) | docs(react): fix equalityFn type in useStoreWithEqualityFn signa | pass | 13/13 | **100.0%** | 0 | 3.2s | 10.7x | no |
| 5 | [`3fca8461`](https://github.com/pmndrs/zustand/commit/3fca8461798d4f488315ed2ccafcd364cebba67e) | docs(react): match createWithEqualityFn reference to source sign | pass | 13/13 | **100.0%** | 0 | 3.3s | 10.4x | no |
| 6 | [`f631347b`](https://github.com/pmndrs/zustand/commit/f631347bde6522a8935014b792dcdbca02dd190a) | docs(persist): add U=T default to persist middleware signature ( | pass | 13/13 | **100.0%** | 0 | 3.2s | 10.5x | no |
| 7 | [`889077ce`](https://github.com/pmndrs/zustand/commit/889077ce660f014788a0a843d2e3c0f52ca474a9) | workflow: stricter permissions | pass | 13/13 | **100.0%** | 0 | 3.2s | 10.8x | no |
| 8 | [`465b91fc`](https://github.com/pmndrs/zustand/commit/465b91fc3d9bc60bea2444a15f9b3d25ef753892) | The example contains a TypeScript error. The `create` function r | pass | 13/13 | **100.0%** | 0 | 3.1s | 11.1x | no |
| 9 | [`6784d1e5`](https://github.com/pmndrs/zustand/commit/6784d1e5b8dcdc6e239d9f1e66f3102b0983cd69) | workflow: stricter permissions 2 | pass | 13/13 | **100.0%** | 0 | 3.2s | 10.7x | no |
| 10 | [`efad1693`](https://github.com/pmndrs/zustand/commit/efad16936dd6f648075dc1e86abe9a072746530e) | Update FUNDING.json | pass | 13/13 | **100.0%** | 0 | 3.5s | 9.8x | no |
| 11 | [`60a91b48`](https://github.com/pmndrs/zustand/commit/60a91b480b0d1742584c651cc0ddd58ac9a230ea) | docs(devtools): add missing devtools import to troubleshooting e | pass | 13/13 | **100.0%** | 0 | 2.4s | 14.4x | no |
| 12 | [`038b9386`](https://github.com/pmndrs/zustand/commit/038b93861b232e3b7e15a40d561c0d69fec2f2f1) | docs(updating-state): use curried create form with explicit stat | pass | 13/13 | **100.0%** | 0 | 2.6s | 12.9x | no |
| 13 | [`2ce8226b`](https://github.com/pmndrs/zustand/commit/2ce8226ba4481bec4ab7e1573606d336f4003fba) | docs(immer): fix setPerson updater type in usage examples (#3502 | pass | 13/13 | **100.0%** | 0 | 3.4s | 10.0x | no |
| 14 | [`fd8c6019`](https://github.com/pmndrs/zustand/commit/fd8c60190191c66270ced434196a210f481e9d35) | docs(react): add Action constraint to redux middleware signature | pass | 13/13 | **100.0%** | 0 | 2.6s | 13.0x | no |
| 15 | [`d690ec29`](https://github.com/pmndrs/zustand/commit/d690ec29a923977d7a9091554445d1026dfe4611) | docs(combine): add object constraints to T and U in signature (# | pass | 13/13 | **100.0%** | 0 | 4.1s | 8.3x | no |
| 16 | [`8476d2ca`](https://github.com/pmndrs/zustand/commit/8476d2ca288d787c1ffdd53615f44c85e98f87be) | update pnpm etc (#3512) | pass | 0/13 | **0.0%** | 13 | 40.3s | 0.8x | yes |
| 17 | [`ad77bd3b`](https://github.com/pmndrs/zustand/commit/ad77bd3bb6f7bbd12fea8b458ed5c0673df0793a) | fix(devtools): improve type inference for Devtools initializer ( | pass | 6/13 | **46.2%** | 7 | 8.1s | 4.2x | no |
| 18 | [`62b2aff3`](https://github.com/pmndrs/zustand/commit/62b2aff30c3860a1ad735d61801c6cc379771d24) | chore(deps): update dev dependencies (#3513) | pass | 0/13 | **0.0%** | 13 | 33.5s | 1.0x | yes |
| 19 | [`bfb2a9e7`](https://github.com/pmndrs/zustand/commit/bfb2a9e7ce52608d54d8a077fb87ac9d12e73c58) | 5.0.14 | pass | 0/13 | **0.0%** | 13 | 32.6s | 1.0x | yes |
| 20 | [`04a8487a`](https://github.com/pmndrs/zustand/commit/04a8487aea075b13e71a327cc99b16fb68352c1a) | chore(workflows): remove resolutions (#3514) | pass | 13/13 | **100.0%** | 0 | 3.4s | 9.9x | no |
| 21 | [`4e15c2ed`](https://github.com/pmndrs/zustand/commit/4e15c2ed2f933f21d495013c52a5df4acc7e8920) | docs(use-shallow): add troubleshooting entry for "Maximum update | pass | 13/13 | **100.0%** | 0 | 3.4s | 10.0x | no |
| 22 | [`566b5bf4`](https://github.com/pmndrs/zustand/commit/566b5bf448f4354eb8e35c6243ea3772bdb3be96) | Fix dead link in README.md: update immer guide path (#3519) | pass | 13/13 | **100.0%** | 0 | 3.5s | 9.6x | no |
| 23 | [`07cee619`](https://github.com/pmndrs/zustand/commit/07cee619e41310ad7ee708d2511d5256fad99e3f) | docs: fix missing highlight on setXIsNext line in tic-tac-toe tu | pass | 13/13 | **100.0%** | 0 | 3.7s | 9.1x | no |
| 24 | [`a1f685ca`](https://github.com/pmndrs/zustand/commit/a1f685ca744e56a982b1c5029620e0925c3ee996) | docs: fix missing code highlights in tic-tac-toe tutorial (#3527 | pass | 13/13 | **100.0%** | 0 | 4.3s | 7.8x | no |
| 25 | [`038f4965`](https://github.com/pmndrs/zustand/commit/038f4965272dfae0ddae75cab4beedecab1dfb60) | docs(persist): clarify createJSONStorage behavior and warn about | pass | 13/13 | **100.0%** | 0 | 3.6s | 9.4x | no |
| 26 | [`beca84e6`](https://github.com/pmndrs/zustand/commit/beca84e600e4e250f6b244d22878e72948f331c7) | fix: update broken README links from docs/guides/ to docs/learn/ | pass | 13/13 | **100.0%** | 0 | 3.3s | 10.3x | no |
| 27 | [`f44cecc7`](https://github.com/pmndrs/zustand/commit/f44cecc72a8ec39fbd270fc29e2058806932bf2a) | fix(devtools): correct V8 stack regex when source path contains  | pass | 0/13 | **0.0%** | 13 | 39.6s | 0.9x | yes |
| 28 | [`3febf8c6`](https://github.com/pmndrs/zustand/commit/3febf8c6d4f6670f886cc6b628b01a128d2888bd) | fix(persist): clearStorage() should invalidate concurrent async  | pass | 6/13 | **46.2%** | 7 | 12.0s | 2.8x | no |
| 29 | [`aa6d2a1d`](https://github.com/pmndrs/zustand/commit/aa6d2a1d94dbf49db261393502445601d439f4e5) | docs: add zustand-devtools-bridge (#3559) | pass | 13/13 | **100.0%** | 0 | 4.1s | 8.3x | no |
| 30 | [`1f531ba4`](https://github.com/pmndrs/zustand/commit/1f531ba45f7494f3fcd1de002c44fe55f786172b) | chore(deps): update dev dependencies (#3560) | pass | 0/13 | **0.0%** | 13 | 38.4s | 0.9x | yes |
| 31 | [`2115efb9`](https://github.com/pmndrs/zustand/commit/2115efb9e270e73ad1d3472dfe0e0c7b8c6abcd4) | v5.0.15 | pass | 0/13 | **0.0%** | 13 | 39.3s | 0.9x | yes |
| 32 | [`b126c338`](https://github.com/pmndrs/zustand/commit/b126c338444a328d729f07ca9c192596d003c2cb) | Change CounterStore type from intersection to union (#3565) | pass | 13/13 | **100.0%** | 0 | 4.2s | 8.0x | no |
| 33 | [`ea612a50`](https://github.com/pmndrs/zustand/commit/ea612a500b7dad2c6bf51ea5d8f3e50944da70a1) | docs: fix broken migrating-to-v5 link in README (#3567) | pass | 13/13 | **100.0%** | 0 | 3.5s | 9.7x | no |
| 34 | [`f094eebe`](https://github.com/pmndrs/zustand/commit/f094eebe9bd3b4b0d77b997f69ab1d273f69a877) | ci: build the docs with pmndrs/docs@v4 (#3570) | pass | 13/13 | **100.0%** | 0 | 3.9s | 8.7x | no |
| 35 | [`b57db4f8`](https://github.com/pmndrs/zustand/commit/b57db4f86ef179285da216eeb291266da82c361c) | docs(create): document that state cannot be read during initiali | pass | 13/13 | **100.0%** | 0 | 4.0s | 8.6x | no |
| 36 | [`d7a5583c`](https://github.com/pmndrs/zustand/commit/d7a5583cffd80af515f7dfb69583c95cbdc9e2ce) | Clarify maintainer-guided contribution workflow (#3587) | pass | 13/13 | **100.0%** | 0 | 4.4s | 7.8x | no |
| 37 | [`dac22e1c`](https://github.com/pmndrs/zustand/commit/dac22e1ca73ee37c19228fdadfcf3f3398aaad3d) | perf(react): don't memoize getServerSnapshot in useStore (#3563) | pass | 4/13 | **30.8%** | 9 | 11.3s | 3.0x | no |
| 38 | [`d867e6f2`](https://github.com/pmndrs/zustand/commit/d867e6f22a8fa000216346cf011dc45c2c78aba1) | fix(devtools): apply serialize.reviver when parsing devtools mes | pass | 6/13 | **46.2%** | 7 | 9.9s | 3.4x | no |
| 39 | [`a1fea2e2`](https://github.com/pmndrs/zustand/commit/a1fea2e2a28297afa16d1fe773fd81f7c7bac0c5) | fix(devtools): preserve shared connections during store cleanup  | pass | 6/13 | **46.2%** | 7 | 9.6s | 3.5x | no |
| 40 | [`da2706c3`](https://github.com/pmndrs/zustand/commit/da2706c3ed067679cde1e8fa362e678a8cdea93e) | fix(persist): preserve external devtools action arguments (#3592 | pass | 6/13 | **46.2%** | 7 | 8.4s | 4.0x | no |
| 41 | [`b4883239`](https://github.com/pmndrs/zustand/commit/b4883239492c687244d92cf50bf4fae7125ae5ad) | chore(deps): update dev dependencies (#3593) | pass | 0/13 | **0.0%** | 13 | 40.9s | 0.8x | yes |
| 42 | [`382d29c4`](https://github.com/pmndrs/zustand/commit/382d29c485e67018c06e75ec7235130d0968522c) | v5.0.16 | pass | 0/13 | **0.0%** | 13 | 70.3s | 0.5x | yes |
| 43 | [`e33b194c`](https://github.com/pmndrs/zustand/commit/e33b194cb216f400bd5a54f8e428103d449b1c64) | fix(middleware): persist migration supporting promise-like (#358 | pass | 0/14 | **0.0%** | 14 | 39.5s | 0.9x | no |
| 44 | [`bf6e60aa`](https://github.com/pmndrs/zustand/commit/bf6e60aa0f1813c3a8a7ad570b5710039a052c72) | fix: devtools action dispatching (#3595) | pass | 6/14 | **42.9%** | 8 | 11.2s | 3.0x | no |
| 45 | [`0c8a0b88`](https://github.com/pmndrs/zustand/commit/0c8a0b889e97745d0aabad3edaaed8524ca23e9f) | chore: update dev dependencies (#3597) | pass | 0/14 | **0.0%** | 14 | 41.0s | 0.8x | yes |
| 46 | [`ef483e42`](https://github.com/pmndrs/zustand/commit/ef483e429fd7a6709673c6b93e2e3067c15a8bfe) | remove file added unintentionally | pass | 0/14 | **0.0%** | 14 | 33.8s | 1.0x | yes |
| 47 | [`9fed2eb2`](https://github.com/pmndrs/zustand/commit/9fed2eb2f3af672da9f7bf694b996df3831fc207) | v5.1.0 | pass | 0/14 | **0.0%** | 14 | 33.3s | 1.0x | yes |
| 48 | [`fe7cfcf6`](https://github.com/pmndrs/zustand/commit/fe7cfcf68049658b8029fa36f511ae313886546c) | docs: fix the non-curried create example (#3604) | pass | 14/14 | **100.0%** | 0 | 4.7s | 7.2x | no |
| 49 | [`5d66d53b`](https://github.com/pmndrs/zustand/commit/5d66d53be80363b94491868b41325ea058fd16bb) | Fix Immer middleware documentation example (#3606) | pass | 14/14 | **100.0%** | 0 | 4.1s | 8.3x | no |
| 50 | [`e76346b3`](https://github.com/pmndrs/zustand/commit/e76346b36c1e29e4de747996748fda3b22cda6d9) | docs: remove docs folder in favor of zustand-website (#3611) | pass | 14/14 | **100.0%** | 0 | 4.3s | 8.0x | no |
