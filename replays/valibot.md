# fabian-hiller/valibot (50 Real Consecutive PRs)

Upstream: https://github.com/fabian-hiller/valibot  
Base commit: `8d7bd756` (242 test units, full baseline: `96.2s`)

## Highlighted Terminal Replays

### PR #13: `d9ecb591` (99.6% skipped)

Commit: [d9ecb591](https://github.com/fabian-hiller/valibot/commit/d9ecb5914625e2c359c3e29166035c76643cbfb1) fix(zod-to-valibot): keep static call result for chained wrappers (#1768)

```text
$ git checkout -b pr-13 d9ecb591
$ land merge pr-13 --onto main
landed:  pr-13
tests:   241 carried, 1 ran / 242 total (99.6% skipped)
wall:    12.2s (full suite baseline: 96.2s, 7.9x faster)
```

### PR #9: `88c6ea86` (98.3% skipped)

Commit: [88c6ea86](https://github.com/fabian-hiller/valibot/commit/88c6ea86137e2c6eac6d3d4f6323968a555b508e) fix(to-json-schema): stop input conversion before parse_boolean and map_items (#1751)

```text
$ git checkout -b pr-9 88c6ea86
$ land merge pr-9 --onto main
landed:  pr-9
tests:   238 carried, 4 ran / 242 total (98.3% skipped)
wall:    100.4s (full suite baseline: 96.2s, 1.0x faster)
```

### PR #28: `011827f3` (97.5% skipped)

Commit: [011827f3](https://github.com/fabian-hiller/valibot/commit/011827f349f6b7570cbea729cc0d87539f92ff7c) Add blog post on Valibot schemas in AI and developer tooling (#1727)

```text
$ git checkout -b pr-28 011827f3
$ land merge pr-28 --onto main
landed:  pr-28
tests:   236 carried, 6 ran / 242 total (97.5% skipped)
wall:    12.7s (full suite baseline: 96.2s, 7.6x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`f0614f22`](https://github.com/fabian-hiller/valibot/commit/f0614f224bdb9e8c7fd6616908ed5a9610853f87) | fix(ip, ipv6): reject non-ASCII characters accepted by Unicode c | pass | 178/242 | **73.6%** | 64 | 51.9s | 1.9x | no |
| 2 | [`3deca308`](https://github.com/fabian-hiller/valibot/commit/3deca30811f43ae157a985b60e9a7465a54e237a) | Add `valicon` library to ecosystem list (#1736) | pass | 242/242 | **100.0%** | 0 | 5.9s | 16.3x | no |
| 3 | [`a1550349`](https://github.com/fabian-hiller/valibot/commit/a155034956bda4ceeddedc9fb4a0cab7f9f3cb21) | docs: update oRPC links to orpc.dev (#1737) | pass | 242/242 | **100.0%** | 0 | 4.5s | 21.1x | no |
| 4 | [`ea9a1a23`](https://github.com/fabian-hiller/valibot/commit/ea9a1a230af4b53c75ff919d178f10f24fedf08b) | dependabot: bump the github-actions group across 1 directory wit | pass | 242/242 | **100.0%** | 0 | 5.2s | 18.6x | no |
| 5 | [`e1acc430`](https://github.com/fabian-hiller/valibot/commit/e1acc4300884f8c27a8217320a7c48d5f4a5c70b) | docs: show how to validate required integer text (#1748) | pass | 242/242 | **100.0%** | 0 | 4.8s | 20.3x | no |
| 6 | [`ba623e97`](https://github.com/fabian-hiller/valibot/commit/ba623e971d41fd495c3be243792101b88e0a9146) | fix(zod-to-valibot): convert the `.brand()` method (#1560) | pass | 235/242 | **97.1%** | 7 | 276.3s | 0.3x | no |
| 7 | [`a4673475`](https://github.com/fabian-hiller/valibot/commit/a46734756abcbf140e9b73eebe334677c82b2552) | perf(types): reduce object entries to base schema types (#1668) | pass | 242/242 | **100.0%** | 0 | 5.4s | 17.9x | no |
| 8 | [`3d711df6`](https://github.com/fabian-hiller/valibot/commit/3d711df696a0b90ff732ac8e6b8323911142a718) | perf(types): reduce variant object entries to base schema types  | pass | 242/242 | **100.0%** | 0 | 4.6s | 20.8x | no |
| 9 | [`88c6ea86`](https://github.com/fabian-hiller/valibot/commit/88c6ea86137e2c6eac6d3d4f6323968a555b508e) | fix(to-json-schema): stop input conversion before parse_boolean  | pass | 238/242 | **98.3%** | 4 | 100.4s | 1.0x | no |
| 10 | [`d3703feb`](https://github.com/fabian-hiller/valibot/commit/d3703feb96125e9462c24804a32724a9f04440dc) | perf(types): skip MarkOptional for objects without optional keys | pass | 242/242 | **100.0%** | 0 | 5.0s | 19.2x | no |
| 11 | [`85184ac1`](https://github.com/fabian-hiller/valibot/commit/85184ac1059113cc2f5910e58f77355119775f03) | Fix zod-to-valibot codemod: brand validator and static method ca | pass | 235/242 | **97.1%** | 7 | 189.2s | 0.5x | no |
| 12 | [`baa2e752`](https://github.com/fabian-hiller/valibot/commit/baa2e752e3ad1cc112b044bf4be5ba3e812d0bd6) | perf(types): avoid ReadonlyAction variance measurement in object | pass | 242/242 | **100.0%** | 0 | 4.9s | 19.8x | no |
| 13 | [`d9ecb591`](https://github.com/fabian-hiller/valibot/commit/d9ecb5914625e2c359c3e29166035c76643cbfb1) | fix(zod-to-valibot): keep static call result for chained wrapper | pass | 241/242 | **99.6%** | 1 | 12.2s | 7.9x | no |
| 14 | [`2d66fcf1`](https://github.com/fabian-hiller/valibot/commit/2d66fcf18cfc1c15dfbbb18087d2c4540fe2e3f0) | fix(base64): avoid RangeError on long strings in V8 (#1733) | pass | 178/242 | **73.6%** | 64 | 33.5s | 2.9x | no |
| 15 | [`52225006`](https://github.com/fabian-hiller/valibot/commit/52225006b2187077d0eae9eb57949f9000809c8e) | perf(types): add variance annotations to all generic base interf | pass | 242/242 | **100.0%** | 0 | 5.5s | 17.4x | no |
| 16 | [`fa85defe`](https://github.com/fabian-hiller/valibot/commit/fa85defea73ce790cb567432f2267102c54bb6f2) | fix(jwsCompact): avoid RangeError on long strings in V8 (#1774) | pass | 178/242 | **73.6%** | 64 | 18.7s | 5.2x | no |
| 17 | [`dc2b4d60`](https://github.com/fabian-hiller/valibot/commit/dc2b4d6070d826ff7dbead13e17391aeaee81565) | perf(i18n): use subpath patterns in package.json exports (#1770) | pass | 242/242 | **100.0%** | 0 | 40.7s | 2.4x | yes |
| 18 | [`af24c4ca`](https://github.com/fabian-hiller/valibot/commit/af24c4ca42306684e9c10c6f51d559cb2ea49da6) | perf(types): match object schemas structurally in object methods | pass | 218/242 | **90.1%** | 24 | 37.6s | 2.6x | no |
| 19 | [`1dedcd1f`](https://github.com/fabian-hiller/valibot/commit/1dedcd1fa7e77559192f8104756b37cdec6785c1) | fix: preserve empty keys in issue dot paths (#1698) | pass | 43/242 | **17.8%** | 199 | 14.9s | 6.4x | no |
| 20 | [`8bf78616`](https://github.com/fabian-hiller/valibot/commit/8bf78616c34fb9d2fa15eae497f4877f1af8335b) | chore: prepare Valibot v1.6.0 release (#1785) | pass | 0/242 | **0.0%** | 242 | 545.0s | 0.2x | yes |
| 21 | [`a99401e1`](https://github.com/fabian-hiller/valibot/commit/a99401e19d019a8c33eb0800b531b6ddd5b01557) | chore: prepare to-json-schema v1.8.1 release (#1786) | pass | 236/242 | **97.5%** | 6 | 97.0s | 1.0x | yes |
| 22 | [`15f5dcc8`](https://github.com/fabian-hiller/valibot/commit/15f5dcc830df48c25fe10950b2418d7558bd6d17) | chore: prepare zod-to-valibot v0.2.0 release (#1787) | pass | 241/242 | **99.6%** | 1 | 80.3s | 1.2x | yes |
| 23 | [`17ee945c`](https://github.com/fabian-hiller/valibot/commit/17ee945c1eaa2a4ce57b9ff378a8ccfc98081b2c) | chore: prepare i18n v1.4.0 release (#1788) | pass | 242/242 | **100.0%** | 0 | 66.4s | 1.4x | yes |
| 24 | [`9098b7dd`](https://github.com/fabian-hiller/valibot/commit/9098b7dd22983ec6ea3407e05abc2f747cc1c0f7) | ci: publish zod-to-valibot to npm in publish workflow (#1789) | pass | 242/242 | **100.0%** | 0 | 5.5s | 17.5x | no |
| 25 | [`cb53ed4a`](https://github.com/fabian-hiller/valibot/commit/cb53ed4a39212c8ccc10e449848c83368bfe422e) | ci: skip published versions and fail on errors in npm publish jo | pass | 236/242 | **97.5%** | 6 | 12.8s | 7.5x | no |
| 26 | [`39d0ffa2`](https://github.com/fabian-hiller/valibot/commit/39d0ffa23862c47a08429c3ee72f863fff31b2e7) | fix: resolve 404s of legacy website URLs (#1794) | pass | 236/242 | **97.5%** | 6 | 13.8s | 7.0x | no |
| 27 | [`24fd586c`](https://github.com/fabian-hiller/valibot/commit/24fd586cf157de659e60a1b998e90643739a2968) | Valibot v1.6 release notes (#1791) | pass | 236/242 | **97.5%** | 6 | 13.1s | 7.3x | no |
| 28 | [`011827f3`](https://github.com/fabian-hiller/valibot/commit/011827f349f6b7570cbea729cc0d87539f92ff7c) | Add blog post on Valibot schemas in AI and developer tooling (#1 | pass | 236/242 | **97.5%** | 6 | 12.7s | 7.6x | no |
| 29 | [`b9ca45ae`](https://github.com/fabian-hiller/valibot/commit/b9ca45ae278951ccd3416a7bf986695b086e3869) | docs: update bundle size numbers to Zod v4.6.7 and Valibot v1.6. | pass | 242/242 | **100.0%** | 0 | 67.6s | 1.4x | no |
| 30 | [`2e5fd078`](https://github.com/fabian-hiller/valibot/commit/2e5fd07834e050067143cf3cc8d6ba8eb9938f66) | fix(cache): use Number.isFinite in _LruCache (#1773) | pass | 222/242 | **91.7%** | 20 | 44.9s | 2.1x | no |
| 31 | [`b06e5c2c`](https://github.com/fabian-hiller/valibot/commit/b06e5c2c04b78fd672f0b9c94fdcc5b42dd23076) | ci: require release approval before publishing (#1811) | pass | 242/242 | **100.0%** | 0 | 6.9s | 14.0x | no |
| 32 | [`d98f54ed`](https://github.com/fabian-hiller/valibot/commit/d98f54ed37f73ffb332db6f027d8c4dad6250ce3) | fix(arrayAsync): validate empty slots in sparse arrays (#1782) | pass | 190/242 | **78.5%** | 52 | 19.1s | 5.0x | no |
| 33 | [`de5a7be3`](https://github.com/fabian-hiller/valibot/commit/de5a7be34f82239ebf69aac4582b7edee956edc2) | fix(tupleWithRestAsync): validate empty slots in sparse rest ite | pass | 190/242 | **78.5%** | 52 | 452.8s | 0.2x | no |
| 34 | [`08ba23c6`](https://github.com/fabian-hiller/valibot/commit/08ba23c61a13b9cae1a1d8c49debcfa19ba411b5) | chore: remove Vercel leftovers from website (#1795) | pass | 0/242 | **0.0%** | 242 | 86.5s | 1.1x | yes |
| 35 | [`d6f0dcd6`](https://github.com/fabian-hiller/valibot/commit/d6f0dcd630de501aa1e533f42c9cefb4553e498a) | fix(checkItemsAsync): check empty slots in sparse arrays (#1813) | pass | 210/242 | **86.8%** | 32 | 16.3s | 5.9x | no |
| 36 | [`eab10073`](https://github.com/fabian-hiller/valibot/commit/eab100738a3bbb48cd700f5f14c82a7a3d6cc465) | chore: update pnpm to 12.27.0 and fix pnpm scan (#1769) | pass | 0/242 | **0.0%** | 242 | 187.8s | 0.5x | yes |
| 37 | [`a62ae964`](https://github.com/fabian-hiller/valibot/commit/a62ae964081e137d3f745ead95ce581a1a647e45) | refactor(tupleWithRestAsync): align comments and test names with | pass | 190/242 | **78.5%** | 52 | 97.9s | 1.0x | no |
| 38 | [`2b374737`](https://github.com/fabian-hiller/valibot/commit/2b374737b68f76eef60a40e892a063f14ee6b49e) | fix(multipleOf): report an issue for a zero bigint divisor (#169 | pass | 210/242 | **86.8%** | 32 | 13.3s | 7.2x | no |
| 39 | [`e80b8384`](https://github.com/fabian-hiller/valibot/commit/e80b8384ff72249a2859654738a87596ab6798e4) | fix(cache): preserve signed zero in LRU cache keys (#1779) | pass | 222/242 | **91.7%** | 20 | 13.9s | 6.9x | no |
| 40 | [`1ea4098d`](https://github.com/fabian-hiller/valibot/commit/1ea4098db55f211a891dd857f011d5d483f9cc60) | fix(creditCard): reject Mastercard and JCB prefixes outside thei | pass | 210/242 | **86.8%** | 32 | 14.0s | 6.9x | no |
| 41 | [`9c57b92a`](https://github.com/fabian-hiller/valibot/commit/9c57b92a6b42dc88e0279ad2c500c6243b0c051e) | fix(creditCard): accept all JCB ranges and lengths listed by Dis | pass | 210/242 | **86.8%** | 32 | 13.3s | 7.3x | no |
| 42 | [`cadada03`](https://github.com/fabian-hiller/valibot/commit/cadada035c421878c3e88087b291ce642c91c06f) | fix(ip, ipv6): validate fe80 addresses with a zone ID like other | pass | 178/242 | **73.6%** | 64 | 14.1s | 6.8x | no |
| 43 | [`53080664`](https://github.com/fabian-hiller/valibot/commit/530806645d1216e537baadf85b1986263e95d276) | fix(assert): respect the globally configured language (#1798) | pass | 221/242 | **91.3%** | 21 | 135.4s | 0.7x | no |
| 44 | [`7e67218f`](https://github.com/fabian-hiller/valibot/commit/7e67218f28b2b9ddaed8048989514650948ced5e) | dependabot: bump the github-actions group across 1 directory wit | pass | 242/242 | **100.0%** | 0 | 7.3s | 13.1x | no |
| 45 | [`9aea5bdb`](https://github.com/fabian-hiller/valibot/commit/9aea5bdb5748a3c111ad21af463368572f22637d) | docs: fix BaseIssue link on getGlobalConfig page (#1777) | pass | 242/242 | **100.0%** | 0 | 6.1s | 15.9x | no |
| 46 | [`e9458ed1`](https://github.com/fabian-hiller/valibot/commit/e9458ed11ef1c49b860410b58016b2366313e94a) | docs: remove nonexistent TSchema generic from getTitle and getDe | pass | 242/242 | **100.0%** | 0 | 21.5s | 4.5x | no |
| 47 | [`80c4d77a`](https://github.com/fabian-hiller/valibot/commit/80c4d77a0394eae952f5fe29e739bd1d3aabf8ba) | docs: clarify email validation for addresses with = (#1747) | pass | 242/242 | **100.0%** | 0 | 6.7s | 14.4x | no |
| 48 | [`f015bfb1`](https://github.com/fabian-hiller/valibot/commit/f015bfb185ebb52f6c084e630c3c4f5cdd0c6814) | fix(i18n): include expected count in pt and fr words messages (# | pass | 242/242 | **100.0%** | 0 | 6.7s | 14.4x | no |
| 49 | [`027f356f`](https://github.com/fabian-hiller/valibot/commit/027f356f818d03d1d435f220712b65454d8dd96a) | fix(i18n): improve Korean error messages (#1802) | pass | 242/242 | **100.0%** | 0 | 6.8s | 14.1x | no |
| 50 | [`0441a3e7`](https://github.com/fabian-hiller/valibot/commit/0441a3e7e61c6f89188c10b564d9b036ac40ec51) | Support console.clear in playground (#1623) | pass | 242/242 | **100.0%** | 0 | 5.8s | 16.5x | no |
