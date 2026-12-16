# koajs/koa (50 Real Consecutive PRs)

Upstream: https://github.com/koajs/koa  
Base commit: `4b12945e` (73 test units, full baseline: `26.1s`)

## Highlighted Terminal Replays

### PR #41: `45895a40` (98.6% skipped)

Commit: [45895a40](https://github.com/koajs/koa/commit/45895a40ad2672b549450723d597ef26b68e0193) docs: distinguish the Origin header from the request URL origin (#2091)

```text
$ git checkout -b pr-41 45895a40
$ land merge pr-41 --onto main
landed:  pr-41
tests:   73 carried, 1 ran / 74 total (98.6% skipped)
wall:    4.2s (full suite baseline: 26.1s, 6.2x faster)
```

### PR #19: `2ad3617e` (98.6% skipped)

Commit: [2ad3617e](https://github.com/koajs/koa/commit/2ad3617e50d9ea5aa3b705b2dd855900c1d1ae08) fix: ignore a single trailing root dot in request.subdomains (#2037)

```text
$ git checkout -b pr-19 2ad3617e
$ land merge pr-19 --onto main
landed:  pr-19
tests:   72 carried, 1 ran / 73 total (98.6% skipped)
wall:    15.4s (full suite baseline: 26.1s, 1.7x faster)
```

### PR #39: `34896fd9` (98.6% skipped)

Commit: [34896fd9](https://github.com/koajs/koa/commit/34896fd9661cfca1046ad8081e272b9611601ff0) fix: preserve numeric zero when appending response headers (#2087)

```text
$ git checkout -b pr-39 34896fd9
$ land merge pr-39 --onto main
landed:  pr-39
tests:   73 carried, 1 ran / 74 total (98.6% skipped)
wall:    15.6s (full suite baseline: 26.1s, 1.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`480a4f06`](https://github.com/koajs/koa/commit/480a4f064a4e8edb9e09be39355b3228ae4f4f9e) | fix: response content-type value amount as one with testcase (#1 | pass | 41/73 | **56.2%** | 32 | 17.6s | 1.5x | no |
| 2 | [`78efdc87`](https://github.com/koajs/koa/commit/78efdc87df1f8d49a494f313d478814d67c3f00f) | docs: fix app.currentContext example (read the getter, don't ass | pass | 73/73 | **100.0%** | 0 | 3.1s | 8.5x | no |
| 3 | [`52d5e8ff`](https://github.com/koajs/koa/commit/52d5e8ff5ac79f2479463b53df2999900ae95115) | build(deps): bump codecov/codecov-action from 6 to 7 (#1979) | pass | 73/73 | **100.0%** | 0 | 3.0s | 8.6x | no |
| 4 | [`e145325b`](https://github.com/koajs/koa/commit/e145325bec7399e3359414badae4a248e7ae1c3b) | docs: improve JSDoc parameter descriptions for `Application` con | pass | 1/73 | **1.4%** | 72 | 17.5s | 1.5x | no |
| 5 | [`9c202e00`](https://github.com/koajs/koa/commit/9c202e0077f4e314795222aff1be0da0bf9b2493) | feat: re-export http-errors utilities (#1991) | pass | 1/73 | **1.4%** | 72 | 16.1s | 1.6x | no |
| 6 | [`4a191b1f`](https://github.com/koajs/koa/commit/4a191b1fb7bc999ebbe4bc822e4f315bb752006e) | ci: bump node versions to 22-26 (#1972) | pass | 0/73 | **0.0%** | 73 | 18.9s | 1.4x | yes |
| 7 | [`10617764`](https://github.com/koajs/koa/commit/10617764ac2b9160edf84b8eb2bdc8646c233b75) | patch: make ctx.assert errors instanceof HttpError (#1998) | pass | 1/73 | **1.4%** | 72 | 44.9s | 0.6x | no |
| 8 | [`571938d1`](https://github.com/koajs/koa/commit/571938d1b42d5bbfbc4f203202e1095a63003f7e) | fix: parse absolute-form request targets in request.URL (#1999) | pass | 71/73 | **97.3%** | 2 | 22.2s | 1.2x | no |
| 9 | [`c3c14b69`](https://github.com/koajs/koa/commit/c3c14b6979d313b567afa78f591b1dfe47a85eb0) | docs: point request.hostname URL link at current Node.js docs (# | pass | 73/73 | **100.0%** | 0 | 3.0s | 8.7x | no |
| 10 | [`824c1cf8`](https://github.com/koajs/koa/commit/824c1cf8de9a91a2941973b25dc8a3d3029b9e4f) | fix(response): keep the Blob content type instead of forcing oct | pass | 55/73 | **75.3%** | 18 | 21.5s | 1.2x | no |
| 11 | [`2fecd029`](https://github.com/koajs/koa/commit/2fecd029c6ce6b79d65158d28a76538f7f6b0378) | fix: reject multiple values for singleton response headers (#201 | pass | 1/73 | **1.4%** | 72 | 20.7s | 1.3x | no |
| 12 | [`a82feec3`](https://github.com/koajs/koa/commit/a82feec38a7c28e14f4db7525b8f500801214a76) | fix: preserve booleans when assigning query parameters (#2013) | pass | 71/73 | **97.3%** | 2 | 15.5s | 1.7x | no |
| 13 | [`1e31d655`](https://github.com/koajs/koa/commit/1e31d6550a616e8c4abc91bd36dc1506f4e8e92e) | fix: prevent prototype mutation when parsing query parameters (# | pass | 69/73 | **94.5%** | 4 | 19.2s | 1.4x | no |
| 14 | [`b786e7b4`](https://github.com/koajs/koa/commit/b786e7b456782c2cff1d6549cd4c8dba3feeb262) | fix: keep prototype-based HttpError instanceof checks (#2025) | pass | 1/73 | **1.4%** | 72 | 19.5s | 1.3x | no |
| 15 | [`927e9eba`](https://github.com/koajs/koa/commit/927e9eba38d3c04e8f3aa84a23f1e0e8e0b23ac3) | chore: minor release bump (#2031) | pass | 0/73 | **0.0%** | 73 | 20.8s | 1.3x | yes |
| 16 | [`f2ec5f16`](https://github.com/koajs/koa/commit/f2ec5f1607cda5dc87d0df6c435b386180b1b45e) | fix: preserve HttpError subclass instance checks (#2033) | pass | 1/73 | **1.4%** | 72 | 18.7s | 1.4x | no |
| 17 | [`e812c8da`](https://github.com/koajs/koa/commit/e812c8da176f4b405c4c3eb40f6b6394919155e7) | fix: lowercase X-Forwarded-Proto in request.protocol (#2029) | pass | 66/73 | **90.4%** | 7 | 19.6s | 1.3x | no |
| 18 | [`b7ead6f7`](https://github.com/koajs/koa/commit/b7ead6f7a2bb56e2948b1c5e1cca77483e89c885) | fix: parse IPv6 hostname from request.host (#2034) | pass | 1/73 | **1.4%** | 72 | 16.3s | 1.6x | no |
| 19 | [`2ad3617e`](https://github.com/koajs/koa/commit/2ad3617e50d9ea5aa3b705b2dd855900c1d1ae08) | fix: ignore a single trailing root dot in request.subdomains (#2 | pass | 72/73 | **98.6%** | 1 | 15.4s | 1.7x | no |
| 20 | [`b21f1954`](https://github.com/koajs/koa/commit/b21f195469cc3ca801a650fbd9aa2b8c949262d2) | docs: add missing ctx aliases to the context API list (#2039) | pass | 73/73 | **100.0%** | 0 | 3.5s | 7.5x | no |
| 21 | [`7c6bfe77`](https://github.com/koajs/koa/commit/7c6bfe7744bbeaf021c2e17c0556f26c36a7d690) | fix: preserve a zero subdomainOffset option (#2040) | pass | 2/73 | **2.7%** | 71 | 16.8s | 1.6x | no |
| 22 | [`93f81e7e`](https://github.com/koajs/koa/commit/93f81e7eda189f76e72ef2400ffd6f1cbf149400) | fix: handle non-JSON-serializable thrown values (#2041) | pass | 1/73 | **1.4%** | 72 | 18.9s | 1.4x | no |
| 23 | [`c951f428`](https://github.com/koajs/koa/commit/c951f42830e1c13278cba653418989f67c587c15) | perf: parse query parameters in a single pass (#2043) | pass | 69/73 | **94.5%** | 4 | 16.9s | 1.5x | no |
| 24 | [`9dbf0123`](https://github.com/koajs/koa/commit/9dbf0123632d8dafae89ec6695bf5b797a180688) | fix: avoid guessing stream response lengths (#2044) | pass | 1/73 | **1.4%** | 72 | 15.9s | 1.6x | no |
| 25 | [`e586b1a4`](https://github.com/koajs/koa/commit/e586b1a408b9b994cd7eb0eb662ff805bb91882e) | fix: preserve explicit response lengths and prevent conflicting  | pass | 38/73 | **52.1%** | 35 | 14.3s | 1.8x | no |
| 26 | [`b71b1c7a`](https://github.com/koajs/koa/commit/b71b1c7aaf76906b1fec65f8cc98f6886d9b942f) | fix: handle nullish middleware rejections (#2047) | pass | 55/74 | **74.3%** | 19 | 28.5s | 0.9x | no |
| 27 | [`a0702b92`](https://github.com/koajs/koa/commit/a0702b923eee7e7473ae0f49aacc82759817bc1d) | docs: replace dead Gitter and Freenode links with Discussions (# | pass | 74/74 | **100.0%** | 0 | 3.4s | 7.6x | no |
| 28 | [`cd3fc698`](https://github.com/koajs/koa/commit/cd3fc6984312ead5526ad09efd83e14a25ab12f8) | test: move unit tests and helpers to tests/ (#2057) | pass | 0/74 | **0.0%** | 74 | 6.2s | 4.2x | no |
| 29 | [`b22416f9`](https://github.com/koajs/koa/commit/b22416f966ce453a35725fcd168096d7c5da9b09) | chore: clean up unit test ci + dead file (#2058) | pass | 0/74 | **0.0%** | 74 | 17.8s | 1.5x | yes |
| 30 | [`98a19bc3`](https://github.com/koajs/koa/commit/98a19bc3e4e0670bc9b98dfd923170e649d0248a) | test: adds bench tests which compares against master (#2059) | pass | 0/74 | **0.0%** | 74 | 18.0s | 1.4x | yes |
| 31 | [`86b9b9db`](https://github.com/koajs/koa/commit/86b9b9dbe8ebcfa11ffb3693f68062f917a53508) | fix: stabilize and parallelize benchmark CI (#2061) | pass | 74/74 | **100.0%** | 0 | 3.7s | 7.0x | no |
| 32 | [`22eb9fa6`](https://github.com/koajs/koa/commit/22eb9fa6262c33a2083d64b5de0271aa6948bb92) | test: adds CPU per benchmark stat (#2062) | pass | 74/74 | **100.0%** | 0 | 4.3s | 6.0x | no |
| 33 | [`7557eda3`](https://github.com/koajs/koa/commit/7557eda3f658cdc3ee40eff0dd9222433c495cf8) | docs: note asyncLocalStorage is a constructor-only option (#2063 | pass | 74/74 | **100.0%** | 0 | 4.2s | 6.3x | no |
| 34 | [`2862e789`](https://github.com/koajs/koa/commit/2862e789fc20232aa7ee30a4c99a71862cc8f580) | chore(deps): refresh dependencies (#2068) | pass | 0/74 | **0.0%** | 74 | 21.9s | 1.2x | yes |
| 35 | [`d1800869`](https://github.com/koajs/koa/commit/d18008690898d60b11ee23951bb0cac219d61d08) | build(deps-dev): bump supertest from 7.2.2 to 7.3.2 (#2083) | pass | 57/74 | **77.0%** | 17 | 19.1s | 1.4x | yes |
| 36 | [`3cc82774`](https://github.com/koajs/koa/commit/3cc827742cd6ee765a9a5c7379cf337fda6964fb) | build(deps): bump actions/setup-node from 6.4.0 to 7.1.0 (#2077) | pass | 74/74 | **100.0%** | 0 | 3.5s | 7.6x | no |
| 37 | [`07f1fa47`](https://github.com/koajs/koa/commit/07f1fa471c9569a6fce6b1d17cdf3936299fa35e) | build(deps): bump actions/checkout from 6.0.2 to 7.0.1 (#2076) | pass | 74/74 | **100.0%** | 0 | 3.5s | 7.4x | no |
| 38 | [`d8751c71`](https://github.com/koajs/koa/commit/d8751c71593f6900dad7cbf4c80adca6e908e26f) | build(deps-dev): bump ajv from 6.15.0 to 8.20.0 (#2072) | pass | 0/74 | **0.0%** | 74 | 20.7s | 1.3x | yes |
| 39 | [`34896fd9`](https://github.com/koajs/koa/commit/34896fd9661cfca1046ad8081e272b9611601ff0) | fix: preserve numeric zero when appending response headers (#208 | pass | 73/74 | **98.6%** | 1 | 15.6s | 1.7x | no |
| 40 | [`93b5e3a1`](https://github.com/koajs/koa/commit/93b5e3a1f1c14d18881c7d12aa50e9a8777559ad) | docs: clarify the request charset fallback (#2080) | pass | 1/74 | **1.4%** | 73 | 16.2s | 1.6x | no |
| 41 | [`45895a40`](https://github.com/koajs/koa/commit/45895a40ad2672b549450723d597ef26b68e0193) | docs: distinguish the Origin header from the request URL origin  | pass | 73/74 | **98.6%** | 1 | 4.2s | 6.2x | no |
| 42 | [`329d69c9`](https://github.com/koajs/koa/commit/329d69c93f2506a4d6aa72c48ecbc9d9988e2aa8) | fix: clean up JSON streams replaced by null (#2014) | pass | 54/74 | **73.0%** | 20 | 16.6s | 1.6x | no |
| 43 | [`21c51af0`](https://github.com/koajs/koa/commit/21c51af0baced17b0b283393cc0784753d0909b7) | fix: use Blob size when the response length header is absent (#2 | pass | 71/74 | **95.9%** | 3 | 15.8s | 1.7x | no |
| 44 | [`b217a69d`](https://github.com/koajs/koa/commit/b217a69d45c96f976e23f734e7fc0927f37a4150) | fix: keep Set-Cookie headers separate when body is a Response (# | pass | 54/74 | **73.0%** | 20 | 18.5s | 1.4x | no |
| 45 | [`cac592cc`](https://github.com/koajs/koa/commit/cac592cce0becb9ac6566897cbb63122c951773d) | fix: keep BigInt values when assigning ctx.query (#2081) | pass | 0/74 | **0.0%** | 74 | 19.1s | 1.4x | no |
| 46 | [`382d7f93`](https://github.com/koajs/koa/commit/382d7f93584bc1aab51dbbd7211544e182dfa6fa) | fix: avoid reading the native status message on HTTP/2 (#2096) | pass | 64/74 | **86.5%** | 10 | 17.9s | 1.5x | no |
| 47 | [`2d5f7172`](https://github.com/koajs/koa/commit/2d5f71722bb266bc31cdc287c78ea455c6227381) | fix(response): compare normalized URL hosts in ctx.back() (#2086 | pass | 73/74 | **98.6%** | 1 | 15.8s | 1.6x | no |
| 48 | [`d3a6848d`](https://github.com/koajs/koa/commit/d3a6848dfc1a304c350c8cc82b5d9800f98c52c0) | build(deps): bump actions/setup-node from 7.1.0 to 7.2.0 (#2097) | pass | 74/74 | **100.0%** | 0 | 4.4s | 5.9x | no |
| 49 | [`0fdc58f6`](https://github.com/koajs/koa/commit/0fdc58f62c9d060d62bcc965741811ca018cf12a) | fix: only return http or https from request.protocol (#2105) | pass | 67/74 | **90.5%** | 7 | 15.2s | 1.7x | no |
| 50 | [`f01ca569`](https://github.com/koajs/koa/commit/f01ca56999f09c0a1e1dd2b9be089f39a54a8e33) | fix: skip native status message writes on HTTP/2 (#2106) | pass | 72/74 | **97.3%** | 2 | 15.7s | 1.7x | no |
