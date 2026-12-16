# trpc/trpc (50 Real Consecutive PRs)

Upstream: https://github.com/trpc/trpc  
Base commit: `bc21c79b` (267 test units, full baseline: `248.7s`)

## Highlighted Terminal Replays

### PR #8: `4b08e853` (99.3% skipped)

Commit: [4b08e853](https://github.com/trpc/trpc/commit/4b08e853dcc243402f6f890a3b6e737c2ab28429) docs: add trpc-otel to awesome tRPC extensions (#8252)

```text
$ git checkout -b pr-8 4b08e853
$ land merge pr-8 --onto main
landed:  pr-8
tests:   266 carried, 2 ran / 268 total (99.3% skipped)
wall:    32.4s (full suite baseline: 248.7s, 7.7x faster)
```

### PR #7: `ebd91533` (99.3% skipped)

Commit: [ebd91533](https://github.com/trpc/trpc/commit/ebd9153308da5d49bf812d7933501c71de9432e2) ci: block merging while a PR body has the agent callout (#8241)

```text
$ git checkout -b pr-7 ebd91533
$ land merge pr-7 --onto main
landed:  pr-7
tests:   266 carried, 2 ran / 268 total (99.3% skipped)
wall:    34.6s (full suite baseline: 248.7s, 7.2x faster)
```

### PR #31: `b640e369` (98.5% skipped)

Commit: [b640e369](https://github.com/trpc/trpc/commit/b640e3690393e24f6e3ba4bdca9fa33915a5c471) fix(react-query): pass the cursor to RSC prefetchInfinite (#8278)

```text
$ git checkout -b pr-31 b640e369
$ land merge pr-31 --onto main
landed:  pr-31
tests:   264 carried, 4 ran / 268 total (98.5% skipped)
wall:    92.0s (full suite baseline: 248.7s, 2.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`488c2833`](https://github.com/trpc/trpc/commit/488c2833253fb3ae83ddbd1e885d2a6b08da051c) | feat(tanstack-react-query): type `trpc.context` from the client' | pass | 0/268 | **0.0%** | 268 | 70.2s | 3.5x | no |
| 2 | [`1b1708a6`](https://github.com/trpc/trpc/commit/1b1708a6c7a098b7669cfc530ef342011015ade4) | feat(client): deprecate `createTRPCClient<AppRouter>()` (#8225) | pass | 86/268 | **32.1%** | 182 | 40.4s | 6.2x | no |
| 3 | [`5b8ac2f6`](https://github.com/trpc/trpc/commit/5b8ac2f6322053743311f3f21588f99f3ae15e16) | chore: release v11.35.0 | pass | 0/268 | **0.0%** | 268 | 262.9s | 0.9x | yes |
| 4 | [`9a7da6c9`](https://github.com/trpc/trpc/commit/9a7da6c9f8b3deb9ea5eb7c983889cb49b936f19) | fix(server): accept a trailing slash in the express adapter (#82 | pass | 241/268 | **89.9%** | 27 | 69.0s | 3.6x | no |
| 5 | [`f322de5a`](https://github.com/trpc/trpc/commit/f322de5ace4d3f42a08c9919b71bfb83d8d5ec89) | perf(server): count open jsonl controllers instead of rescanning | pass | 25/268 | **9.3%** | 243 | 61.6s | 4.0x | no |
| 6 | [`19c9de0b`](https://github.com/trpc/trpc/commit/19c9de0b4ad68509e27f565da014797ffe328f06) | chore: release v11.35.1 | pass | 0/268 | **0.0%** | 268 | 220.9s | 1.1x | yes |
| 7 | [`ebd91533`](https://github.com/trpc/trpc/commit/ebd9153308da5d49bf812d7933501c71de9432e2) | ci: block merging while a PR body has the agent callout (#8241) | pass | 266/268 | **99.3%** | 2 | 34.6s | 7.2x | no |
| 8 | [`4b08e853`](https://github.com/trpc/trpc/commit/4b08e853dcc243402f6f890a3b6e737c2ab28429) | docs: add trpc-otel to awesome tRPC extensions (#8252) | pass | 266/268 | **99.3%** | 2 | 32.4s | 7.7x | no |
| 9 | [`d45d5527`](https://github.com/trpc/trpc/commit/d45d552763723bb5557a0da0eb6c197ff7d3458c) | fix(client): report subscription errors to onError with their or | pass | 87/268 | **32.5%** | 181 | 37.7s | 6.6x | no |
| 10 | [`1ef09d27`](https://github.com/trpc/trpc/commit/1ef09d2730e44df3df8281cb2a2ba5273e457a4d) | chore: release v11.35.2 | pass | 0/268 | **0.0%** | 268 | 201.8s | 1.2x | yes |
| 11 | [`1cfd02b7`](https://github.com/trpc/trpc/commit/1cfd02b77e3e4788b0377458d806c712c724fd2b) | feat(server): allow per-subscription SSE options (#8245) | fail | 22/268 | **8.2%** | 246 | 89.3s | 2.8x | no |
| 12 | [`05ad118f`](https://github.com/trpc/trpc/commit/05ad118fd697c28a596690cb6b071b6d5cb6dbd5) | chore: release v11.36.0 | pass | 0/268 | **0.0%** | 268 | 198.8s | 1.3x | yes |
| 13 | [`5d35203e`](https://github.com/trpc/trpc/commit/5d35203eca1247656a5514c022f2f89fca53c53f) | fix(server): accept a trailing slash in the AWS Lambda adapter ( | pass | 247/268 | **92.2%** | 21 | 36.8s | 6.8x | no |
| 14 | [`abf54202`](https://github.com/trpc/trpc/commit/abf542026680b244285c967f3a8850138df789ad) | chore: release v11.36.1 | fail | 0/268 | **0.0%** | 268 | 218.7s | 1.1x | yes |
| 15 | [`2cb0bb7d`](https://github.com/trpc/trpc/commit/2cb0bb7da861a2d93f2ef06df6a55e039ce9b00a) | test(openapi): give every test router an openapi.json snapshot a | pass | 0/268 | **0.0%** | 268 | 41.4s | 6.0x | no |
| 16 | [`90c2e4ee`](https://github.com/trpc/trpc/commit/90c2e4ee326527ee86c5ffeb6a29130aa670af84) | fix(openapi): allow null for undefined array and tuple elements  | pass | 248/268 | **92.5%** | 20 | 34.8s | 7.1x | no |
| 17 | [`fd9ad38a`](https://github.com/trpc/trpc/commit/fd9ad38ae5d7677e4e614de341bda936e429a072) | chore: release v11.36.2 | pass | 0/268 | **0.0%** | 268 | 194.4s | 1.3x | yes |
| 18 | [`04cf0abc`](https://github.com/trpc/trpc/commit/04cf0abc3b060fb4e29c558c83192eb65aeb2fa9) | fix(client): leave out headers whose value is undefined (#8262) | pass | 89/268 | **33.2%** | 179 | 35.5s | 7.0x | no |
| 19 | [`08b8596e`](https://github.com/trpc/trpc/commit/08b8596e38b0ca50b40d366d997a3f6ba442232b) | chore: release v11.36.3 | pass | 0/268 | **0.0%** | 268 | 292.2s | 0.9x | yes |
| 20 | [`32cc48d6`](https://github.com/trpc/trpc/commit/32cc48d6ed6aa0fd791273082347fcf1865d51d1) | fix(server): keep success headers off an error from serializing  | pass | 41/268 | **15.3%** | 227 | 129.0s | 1.9x | no |
| 21 | [`b11b5f88`](https://github.com/trpc/trpc/commit/b11b5f88c1dfceb343d8d3a26eb883b7e4f89a4c) | fix(server): read the procedure from a trailing path parameter i | pass | 247/268 | **92.2%** | 21 | 112.4s | 2.2x | no |
| 22 | [`b0e21b1b`](https://github.com/trpc/trpc/commit/b0e21b1b82acbccba3e8cc4a5efd10ae0b6eae6b) | chore: release v11.36.4 | pass | 0/268 | **0.0%** | 268 | 298.4s | 0.8x | yes |
| 23 | [`a7696598`](https://github.com/trpc/trpc/commit/a7696598d2d01cef8bf55b0ebfb8d1ca0e07c30b) | refactor(openapi): pass the procedure to the success envelope he | pass | 248/268 | **92.5%** | 20 | 35.2s | 7.1x | no |
| 24 | [`1aea2ef6`](https://github.com/trpc/trpc/commit/1aea2ef66ac36ceda27d9463058d7b0ee5587f28) | chore: release v11.36.5 | pass | 0/268 | **0.0%** | 268 | 322.6s | 0.8x | yes |
| 25 | [`8b1010f6`](https://github.com/trpc/trpc/commit/8b1010f6a8426183cd3fa8f83a5494b52d8ba373) | fix(server): report lazy router load errors to createCaller's on | pass | 22/268 | **8.2%** | 246 | 129.2s | 1.9x | no |
| 26 | [`c2ea990c`](https://github.com/trpc/trpc/commit/c2ea990c35360a12a4349f9793c90f05f9eb97f2) | chore: release v11.36.6 | pass | 0/268 | **0.0%** | 268 | 395.3s | 0.6x | yes |
| 27 | [`be943d5c`](https://github.com/trpc/trpc/commit/be943d5c97571fe01311353538cb27e3302ce889) | fix(server): settle nodeHTTPRequestHandler when the client disco | pass | 85/268 | **31.7%** | 183 | 136.2s | 1.8x | no |
| 28 | [`e28ed88d`](https://github.com/trpc/trpc/commit/e28ed88d7bfd2597e06a1ccb33431470f2810027) | chore: release v11.36.7 | pass | 0/268 | **0.0%** | 268 | 454.1s | 0.5x | yes |
| 29 | [`9023b4bb`](https://github.com/trpc/trpc/commit/9023b4bbdc508cf1df914d8b02ef9dc4a986d754) | fix(react-query): pass reset()'s options to resetQueries (#8276) | pass | 206/268 | **76.9%** | 62 | 37.7s | 6.6x | no |
| 30 | [`482067a9`](https://github.com/trpc/trpc/commit/482067a92bb3820e298506f1abe669e923a99cfc) | chore: release v11.36.8 | pass | 0/268 | **0.0%** | 268 | 463.3s | 0.5x | yes |
| 31 | [`b640e369`](https://github.com/trpc/trpc/commit/b640e3690393e24f6e3ba4bdca9fa33915a5c471) | fix(react-query): pass the cursor to RSC prefetchInfinite (#8278 | pass | 264/268 | **98.5%** | 4 | 92.0s | 2.7x | no |
| 32 | [`80333c98`](https://github.com/trpc/trpc/commit/80333c98a6bd55ad8cb9e9ec0bc1105d20b5cffd) | fix(server): keep the status a procedure sets on the Fastify rep | pass | 244/268 | **91.0%** | 24 | 33.8s | 7.3x | no |
| 33 | [`036bb10a`](https://github.com/trpc/trpc/commit/036bb10ae6d17f0f7dcc5447baac755cc5f22d93) | fix(server): keep a Vary: * a middleware set (#8277) | pass | 82/268 | **30.6%** | 186 | 108.1s | 2.3x | no |
| 34 | [`bde65728`](https://github.com/trpc/trpc/commit/bde65728fd35d6d3cb21bc8cb7485798ea6b2316) | chore: release v11.36.9 | pass | 0/268 | **0.0%** | 268 | 394.3s | 0.6x | yes |
| 35 | [`d267a4d8`](https://github.com/trpc/trpc/commit/d267a4d8aadde0ad210ea94d4f416405785bd096) | fix(openapi): describe what toJSON() returns for output types (# | pass | 0/269 | **0.0%** | 269 | 134.2s | 1.9x | no |
| 36 | [`1b3c6cb1`](https://github.com/trpc/trpc/commit/1b3c6cb100f0201f6aafbcb4ceec36e52169f314) | chore: release v11.36.10 | pass | 0/269 | **0.0%** | 269 | 238.5s | 1.0x | yes |
| 37 | [`17184e7f`](https://github.com/trpc/trpc/commit/17184e7f8f4030e8ed07ef7ba1233137fcf475fc) | perf(server): split only the new chunk when reading jsonl lines  | pass | 25/269 | **9.3%** | 244 | 125.1s | 2.0x | no |
| 38 | [`65cfaadc`](https://github.com/trpc/trpc/commit/65cfaadc7694abb5da5adbd9d4a182bcd087508d) | fix(server): skip cancelled SSE reconnects after async setup (#8 | pass | 25/269 | **9.3%** | 244 | 47.1s | 5.3x | no |
| 39 | [`f4b56ecf`](https://github.com/trpc/trpc/commit/f4b56ecfa2d0c7039b742949ac24195b5baadfdb) | fix(next): serialize experimental_nextCacheLink results with the | pass | 0/270 | **0.0%** | 270 | 46.7s | 5.3x | no |
| 40 | [`9ca380f2`](https://github.com/trpc/trpc/commit/9ca380f2e4825f3dcfa6563afc90b62757a29ef5) | chore: release v11.36.11 | pass | 0/270 | **0.0%** | 270 | 379.2s | 0.7x | yes |
| 41 | [`7b475176`](https://github.com/trpc/trpc/commit/7b47517648d40991e7ee37a733d53470d3b4b526) | test(openapi): rewrite the test suite as colocated correctness a | pass | 0/281 | **0.0%** | 281 | 305.6s | 0.8x | yes |
| 42 | [`bd514613`](https://github.com/trpc/trpc/commit/bd514613a3b4be6a46e7b885b1f515d079eb45d0) | fix(openapi): document FormData and octet inputs by content type | pass | 0/282 | **0.0%** | 282 | 135.5s | 1.8x | no |
| 43 | [`414a9079`](https://github.com/trpc/trpc/commit/414a90797dc72ee38237dcafb6d37a04c8447e56) | chore: release v11.36.12 | pass | 0/282 | **0.0%** | 282 | 348.8s | 0.7x | yes |
| 44 | [`7f4b7d55`](https://github.com/trpc/trpc/commit/7f4b7d556dd29e82e0e21491ae9579773e9cec6b) | fix(openapi): keep the JSON content type on bodyless hey-api POS | fail | 249/282 | **88.3%** | 33 | 38.1s | 6.5x | no |
| 45 | [`a2f63c83`](https://github.com/trpc/trpc/commit/a2f63c833a6a7cd448a795cdf0c159ac99d801db) | chore: release v11.36.13 | pass | 0/282 | **0.0%** | 282 | 217.1s | 1.1x | yes |
| 46 | [`72a41fc8`](https://github.com/trpc/trpc/commit/72a41fc8f328d21e4a63575ca07100486000cdb4) | fix(openapi): leave any/unknown output properties optional (#825 | pass | 249/282 | **88.3%** | 33 | 44.6s | 5.6x | no |
| 47 | [`a226cdbe`](https://github.com/trpc/trpc/commit/a226cdbe8c8bdff2618c27453e0593ed54df3597) | chore: release v11.36.14 | pass | 0/282 | **0.0%** | 282 | 192.9s | 1.3x | yes |
| 48 | [`2a1241ed`](https://github.com/trpc/trpc/commit/2a1241ed6ec8359255347658d7e40aae8bb2bff1) | fix(tanstack-react-query): reset useSubscription to idle when it | pass | 259/282 | **91.8%** | 23 | 34.7s | 7.2x | no |
| 49 | [`f73eade6`](https://github.com/trpc/trpc/commit/f73eade62e0c5c4ae5d4c01211a142ec3677a069) | docs: add a Custom links page and list the links like v12 does ( | pass | 18/282 | **6.4%** | 264 | 45.2s | 5.5x | no |
| 50 | [`5f78df5d`](https://github.com/trpc/trpc/commit/5f78df5dc8a689833d593c1fad25422e1b9914b0) | chore: release v11.36.15 | fail | 0/0 | **0.0%** | 0 | 5.9s | 42.0x | yes |
