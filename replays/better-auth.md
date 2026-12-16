# better-auth/better-auth (50 Real Consecutive PRs)

Upstream: https://github.com/better-auth/better-auth  
Base commit: `0df0b557` (331 test units, full baseline: `394.3s`)

## Highlighted Terminal Replays

### PR #50: `85bcfe3c` (97.9% skipped)

Commit: [85bcfe3c](https://github.com/better-auth/better-auth/commit/85bcfe3cf6bd96c2f8731895cb38c1c84e927d68) docs(oauth-provider): explain where authorization errors are shown (#13423)

```text
$ git checkout -b pr-50 85bcfe3c
$ land merge pr-50 --onto main
landed:  pr-50
tests:   325 carried, 7 ran / 332 total (97.9% skipped)
wall:    24.6s (full suite baseline: 394.3s, 16.0x faster)
```

### PR #8: `c084dcfa` (97.6% skipped)

Commit: [c084dcfa](https://github.com/better-auth/better-auth/commit/c084dcfa1821d1387c427fbd42bedda55c23cb2c) docs: explain the server runtime requirement for request isolation (#13360)

```text
$ git checkout -b pr-8 c084dcfa
$ land merge pr-8 --onto main
landed:  pr-8
tests:   323 carried, 8 ran / 331 total (97.6% skipped)
wall:    15.1s (full suite baseline: 394.3s, 26.1x faster)
```

### PR #1: `a2d8601b` (97.6% skipped)

Commit: [a2d8601b](https://github.com/better-auth/better-auth/commit/a2d8601be3941a7fb4788e9afaff047748cf0091) docs: codify recurring review rules for contributors, agents, and bots (#13336)

```text
$ git checkout -b pr-1 a2d8601b
$ land merge pr-1 --onto main
landed:  pr-1
tests:   323 carried, 8 ran / 331 total (97.6% skipped)
wall:    20.0s (full suite baseline: 394.3s, 19.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`a2d8601b`](https://github.com/better-auth/better-auth/commit/a2d8601be3941a7fb4788e9afaff047748cf0091) | docs: codify recurring review rules for contributors, agents, an | pass | 323/331 | **97.6%** | 8 | 20.0s | 19.7x | no |
| 2 | [`32686156`](https://github.com/better-auth/better-auth/commit/326861568f3697795ff56bb15feb8dd89403ea94) | fix(organization): filter returned: false fields at the response | pass | 204/331 | **61.6%** | 127 | 246.2s | 1.6x | no |
| 3 | [`7e310584`](https://github.com/better-auth/better-auth/commit/7e3105849ab972384e428c058d30e51d0da55079) | revert(stripe): revert unreleased webhook and customer changes ( | pass | 312/331 | **94.3%** | 19 | 122.3s | 3.2x | no |
| 4 | [`d5895a57`](https://github.com/better-auth/better-auth/commit/d5895a573fe954d10d7dcf4a3a3da81f03c4d88d) | fix(auth): keep opaque sign-up and change-email responses on hoo | pass | 132/331 | **39.9%** | 199 | 170.9s | 2.3x | no |
| 5 | [`4395701c`](https://github.com/better-auth/better-auth/commit/4395701cf9ba7da154df048eab68d526863b63db) | fix(electron): enforce /sign-in/social rate limit on OAuth proxy | pass | 138/331 | **41.7%** | 193 | 166.2s | 2.4x | no |
| 6 | [`bba717b9`](https://github.com/better-auth/better-auth/commit/bba717b92e0f93711ca9240660a2f5c8aff77224) | fix(organization): rename roles atomically and clean up duplicat | pass | 197/331 | **59.5%** | 134 | 214.2s | 1.8x | no |
| 7 | [`bc0051c3`](https://github.com/better-auth/better-auth/commit/bc0051c34bc25a0aab121b98a39264009f776dd7) | docs: explain when to create a client per SSR request (#13359) | pass | 323/331 | **97.6%** | 8 | 73.6s | 5.4x | no |
| 8 | [`c084dcfa`](https://github.com/better-auth/better-auth/commit/c084dcfa1821d1387c427fbd42bedda55c23cb2c) | docs: explain the server runtime requirement for request isolati | pass | 323/331 | **97.6%** | 8 | 15.1s | 26.1x | no |
| 9 | [`648f2e15`](https://github.com/better-auth/better-auth/commit/648f2e157d0ed955e756354ba054ae8e52e4d89d) | fix(client): refresh connectivity when a session client remounts | pass | 177/331 | **53.5%** | 154 | 176.2s | 2.2x | no |
| 10 | [`2290e3b6`](https://github.com/better-auth/better-auth/commit/2290e3b64fa12d655272d9e34591b4f0fc7d2e91) | fix(captcha): derive base path from resolved baseURL (#13343) | pass | 214/331 | **64.7%** | 117 | 162.2s | 2.4x | no |
| 11 | [`f9b3403c`](https://github.com/better-auth/better-auth/commit/f9b3403cdc80c3719fff2701227fd69e5ad341f5) | fix(session): preserve exact user IDs and tokens in secondary st | pass | 138/331 | **41.7%** | 193 | 174.4s | 2.3x | no |
| 12 | [`14b6a8cd`](https://github.com/better-auth/better-auth/commit/14b6a8cd6b947e9067de5289dc18cfc19ab01a10) | fix(session): preserve unrelated entries in secondary storage (# | pass | 139/331 | **42.0%** | 192 | 173.0s | 2.3x | no |
| 13 | [`0178e602`](https://github.com/better-auth/better-auth/commit/0178e602978ed7ed43c96b281bd847a93e0c729f) | fix(node): finish oversized uploads before reusing the connectio | pass | 0/332 | **0.0%** | 332 | 438.8s | 0.9x | no |
| 14 | [`4c597ee1`](https://github.com/better-auth/better-auth/commit/4c597ee113e3cf6db6b0a7f114f22030f4f6c894) | fix(scim): return a SCIM error for oversized HTTP bodies (#13384 | pass | 291/332 | **87.7%** | 41 | 173.9s | 2.3x | no |
| 15 | [`caf7da2c`](https://github.com/better-auth/better-auth/commit/caf7da2ccfc0f5fbd7c269647cdbfb791194acd4) | fix(core): preserve classical client assertion option types (#13 | pass | 112/332 | **33.7%** | 220 | 178.8s | 2.2x | no |
| 16 | [`e242d99a`](https://github.com/better-auth/better-auth/commit/e242d99a02f3d169c20b85e6f35a680844a751d7) | fix(passkey): keep static RP ID types and check dynamic options  | pass | 310/332 | **93.4%** | 22 | 258.1s | 1.5x | no |
| 17 | [`ed98f1ce`](https://github.com/better-auth/better-auth/commit/ed98f1cea04a9efb4f0eb6283723517acb4879ec) | docs(oauth): explain key limits and pairwise client migrations ( | pass | 324/332 | **97.6%** | 8 | 204.6s | 1.9x | no |
| 18 | [`3dc2ea18`](https://github.com/better-auth/better-auth/commit/3dc2ea18caef77983ffccbad15a092c0051ad539) | test(haveibeenpwned): run password checks offline (#13388) | pass | 322/332 | **97.0%** | 10 | 142.0s | 2.8x | no |
| 19 | [`fbcff210`](https://github.com/better-auth/better-auth/commit/fbcff2104fe8170db855fd2c102b13cad1451fb0) | test(prisma-adapter): cover counter retries after concurrent wri | pass | 323/332 | **97.3%** | 9 | 124.0s | 3.2x | no |
| 20 | [`ec5755ab`](https://github.com/better-auth/better-auth/commit/ec5755ab0304d606bcc8ae200092d5d779d10b67) | test(email-otp): share verification storage and comparison fixtu | pass | 0/332 | **0.0%** | 332 | 369.2s | 1.1x | no |
| 21 | [`860bbb17`](https://github.com/better-auth/better-auth/commit/860bbb178291743c56d9bfc4149b9d577ac2f0a6) | test(otp): reuse verification fixtures across phone and two-fact | pass | 320/332 | **96.4%** | 12 | 130.3s | 3.0x | no |
| 22 | [`06633cf9`](https://github.com/better-auth/better-auth/commit/06633cf9f471210fa28008864014f2f714ac8f31) | test(organization): check team seats after repeated admissions ( | pass | 323/332 | **97.3%** | 9 | 332.7s | 1.2x | no |
| 23 | [`dfe76eb0`](https://github.com/better-auth/better-auth/commit/dfe76eb08386ac5dd632e12a0d422fa19ee6f8ac) | test(organization): share membership and role fixtures (#13394) | pass | 323/332 | **97.3%** | 9 | 383.6s | 1.0x | no |
| 24 | [`d229cc55`](https://github.com/better-auth/better-auth/commit/d229cc55ded74ecfc75b4465cfe336423d81c8d2) | test(electron): share OAuth and desktop storage fixtures (#13395 | pass | 324/332 | **97.6%** | 8 | 115.7s | 3.4x | no |
| 25 | [`3ecd026f`](https://github.com/better-auth/better-auth/commit/3ecd026f976c35cefdd8a1bb505fef999d429fc4) | test(sso): isolate the mock OIDC server in each suite (#13397) | pass | 324/332 | **97.6%** | 8 | 223.8s | 1.8x | no |
| 26 | [`941af7a0`](https://github.com/better-auth/better-auth/commit/941af7a00f48d7837c33e5e6092a0c9739269fda) | test(oauth-provider): use the bound port for logout requests (#1 | pass | 324/332 | **97.6%** | 8 | 341.1s | 1.2x | no |
| 27 | [`439ff78c`](https://github.com/better-auth/better-auth/commit/439ff78cb5a8632fc2e37551c2af757baa1eb8c4) | test(generic-oauth): clear unused UserInfo mocks after each test | pass | 322/332 | **97.0%** | 10 | 334.0s | 1.2x | no |
| 28 | [`20417480`](https://github.com/better-auth/better-auth/commit/20417480d8bef6505fdd01046ddc63f03c9bb01f) | fix(auth): keep internal helpers out of public entry points (#13 | pass | 0/332 | **0.0%** | 332 | 610.7s | 0.6x | yes |
| 29 | [`5ed7c145`](https://github.com/better-auth/better-auth/commit/5ed7c145ce575fbfde3cc9f96e15779bdac078bc) | test(auth): isolate sign-up and account linking fixtures (#13401 | pass | 320/332 | **96.4%** | 12 | 275.8s | 1.4x | no |
| 30 | [`d1e1e01a`](https://github.com/better-auth/better-auth/commit/d1e1e01ac7cd3c5684e52180ac7e2f86eb917325) | refactor(oauth-provider): simplify client key algorithm checks ( | pass | 305/332 | **91.9%** | 27 | 132.2s | 3.0x | no |
| 31 | [`535993b1`](https://github.com/better-auth/better-auth/commit/535993b1ddd083ffe3b73b281856ebb714a980e5) | refactor(organization): share role lookup and permission checks  | pass | 205/332 | **61.7%** | 127 | 169.3s | 2.3x | no |
| 32 | [`713280f4`](https://github.com/better-auth/better-auth/commit/713280f4992eca777a6bc79fc00db29005654dc4) | refactor(auth): share account linking checks (#13404) | pass | 138/332 | **41.6%** | 194 | 248.7s | 1.6x | no |
| 33 | [`398678f7`](https://github.com/better-auth/better-auth/commit/398678f78a0db316ba4dc2a9bb4975986b649d74) | refactor(scim): share PATCH request preparation (#13407) | pass | 292/332 | **88.0%** | 40 | 127.4s | 3.1x | no |
| 34 | [`296fce7a`](https://github.com/better-auth/better-auth/commit/296fce7a857003971e61f687311b0388f1352310) | refactor(auth): share cache decisions for session reads (#13409) | pass | 139/332 | **41.9%** | 193 | 229.4s | 1.7x | no |
| 35 | [`951775aa`](https://github.com/better-auth/better-auth/commit/951775aa53903ccee8901a755249378d158448e4) | refactor(organization): share member and owner lookups (#13408) | pass | 205/332 | **61.7%** | 127 | 239.2s | 1.6x | no |
| 36 | [`3e3bf16f`](https://github.com/better-auth/better-auth/commit/3e3bf16f888aeb70cf4240017f3637500ea1a025) | refactor(passkey): share origin and challenge checks (#13406) | pass | 313/332 | **94.3%** | 19 | 139.7s | 2.8x | no |
| 37 | [`c8f9bbc3`](https://github.com/better-auth/better-auth/commit/c8f9bbc30f217effc64a31a41fdfdafd5bbb9a93) | refactor(drizzle): share SQL filters and driver result handling  | pass | 0/332 | **0.0%** | 332 | 335.6s | 1.2x | no |
| 38 | [`50439e5a`](https://github.com/better-auth/better-auth/commit/50439e5a123c8ecbe4c572c6050c87a22cfddd1e) | refactor(scim): simplify attribute filters and PATCH paths (#134 | pass | 289/332 | **87.0%** | 43 | 127.9s | 3.1x | no |
| 39 | [`b5969e74`](https://github.com/better-auth/better-auth/commit/b5969e74e00158794a0479f7f145d37b763d3adf) | refactor(oauth-provider): share client listing and redaction (#1 | pass | 305/332 | **91.9%** | 27 | 130.2s | 3.0x | no |
| 40 | [`45a0e1cc`](https://github.com/better-auth/better-auth/commit/45a0e1cc10dfe04e4607224f5cd470c6941c66d6) | refactor(scim): share user lookup and PATCH evaluation (#13411) | pass | 292/332 | **88.0%** | 40 | 127.5s | 3.1x | no |
| 41 | [`4bc61a0d`](https://github.com/better-auth/better-auth/commit/4bc61a0da58750755cbe96b2e0b5ae14fac7cd10) | refactor(core): keep configured origins private to their matcher | fail | 0/0 | **0.0%** | 0 | 5.9s | 66.6x | no |
| 42 | [`bb18b471`](https://github.com/better-auth/better-auth/commit/bb18b4712e1c1eddef597174a3efd894f5ddd90d) | refactor(auth): share verification record lookups (#13415) | pass | 137/332 | **41.3%** | 195 | 169.9s | 2.3x | no |
| 43 | [`2b013d1c`](https://github.com/better-auth/better-auth/commit/2b013d1c44764d22c34d0f44fd98cefe4dfd0db7) | refactor(oauth-provider): share discovery method defaults (#1341 | pass | 305/332 | **91.9%** | 27 | 140.6s | 2.8x | no |
| 44 | [`86c1d396`](https://github.com/better-auth/better-auth/commit/86c1d396f70e4d6e922b1a61d6e82f9f33fbf723) | test(organization): isolate owner role changes (#13416) | pass | 323/332 | **97.3%** | 9 | 121.5s | 3.2x | no |
| 45 | [`de6ee0ea`](https://github.com/better-auth/better-auth/commit/de6ee0eabc5e85c613986b31dfbbae9be0180132) | test(sso): give each mock OIDC issuer its own port (#13417) | fail | 0/0 | **0.0%** | 0 | 6.5s | 61.1x | no |
| 46 | [`027a5e9b`](https://github.com/better-auth/better-auth/commit/027a5e9bb6ed87a8b2b4a54a30f8ba1963437fb4) | fix(oauth-provider): skip post-logout redirect when id_token_hin | pass | 305/332 | **91.9%** | 27 | 384.8s | 1.0x | no |
| 47 | [`054ac0ed`](https://github.com/better-auth/better-auth/commit/054ac0ed9d56efc91af165bb866f2687b39ec968) | fix(oauth-provider): let confirmed logouts redirect in Chromium  | pass | 305/332 | **91.9%** | 27 | 249.7s | 1.6x | no |
| 48 | [`63bfa363`](https://github.com/better-auth/better-auth/commit/63bfa3637371f29dd0dde0e8ff084edac08789c0) | fix(oauth-provider): drop implicit grant from registration error | pass | 305/332 | **91.9%** | 27 | 127.9s | 3.1x | no |
| 49 | [`c39714b7`](https://github.com/better-auth/better-auth/commit/c39714b7537becd95438459c55054eca1006bdb5) | fix(oauth-provider): say when an authorization request omits red | pass | 305/332 | **91.9%** | 27 | 114.0s | 3.5x | no |
| 50 | [`85bcfe3c`](https://github.com/better-auth/better-auth/commit/85bcfe3cf6bd96c2f8731895cb38c1c84e927d68) | docs(oauth-provider): explain where authorization errors are sho | pass | 325/332 | **97.9%** | 7 | 24.6s | 16.0x | no |
