# pmndrs/valtio (50 Real Consecutive PRs)

Upstream: https://github.com/pmndrs/valtio  
Base commit: `127a9ff7` (16 test units, full baseline: `43.7s`)

## Highlighted Terminal Replays

### PR #35: `383ccf18` (94.4% skipped)

Commit: [383ccf18](https://github.com/pmndrs/valtio/commit/383ccf185997cd6ec69ea136bcaccece9d6a7eb7) test(proxyMap): add test for non-iterable initial entries error (#1210)

```text
$ git checkout -b pr-35 383ccf18
$ land merge pr-35 --onto main
landed:  pr-35
tests:   17 carried, 1 ran / 18 total (94.4% skipped)
wall:    11.1s (full suite baseline: 43.7s, 3.9x faster)
```

### PR #2: `ec614ada` (93.8% skipped)

Commit: [ec614ada](https://github.com/pmndrs/valtio/commit/ec614ada195a55c5fa105a2f0197ce9687fb8f75) test: add basic optimization test (#1162)

```text
$ git checkout -b pr-2 ec614ada
$ land merge pr-2 --onto main
landed:  pr-2
tests:   15 carried, 1 ran / 16 total (93.8% skipped)
wall:    14.5s (full suite baseline: 43.7s, 3.0x faster)
```

### PR #3: `b2e756de` (87.5% skipped)

Commit: [b2e756de](https://github.com/pmndrs/valtio/commit/b2e756de50aec16dab05ed8d5e84dba259cad31d) chore: strict unused check (#1163)

```text
$ git checkout -b pr-3 b2e756de
$ land merge pr-3 --onto main
landed:  pr-3
tests:   14 carried, 2 ran / 16 total (87.5% skipped)
wall:    140.4s (full suite baseline: 43.7s, 0.3x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`a259bb3c`](https://github.com/pmndrs/valtio/commit/a259bb3c628aee578d841618c369b9dad4b59bd5) | Update how-to-avoid-rerenders-manually.mdx | pass | 16/16 | **100.0%** | 0 | 10.5s | 4.2x | no |
| 2 | [`ec614ada`](https://github.com/pmndrs/valtio/commit/ec614ada195a55c5fa105a2f0197ce9687fb8f75) | test: add basic optimization test (#1162) | pass | 15/16 | **93.8%** | 1 | 14.5s | 3.0x | no |
| 3 | [`b2e756de`](https://github.com/pmndrs/valtio/commit/b2e756de50aec16dab05ed8d5e84dba259cad31d) | chore: strict unused check (#1163) | pass | 14/16 | **87.5%** | 2 | 140.4s | 0.3x | no |
| 4 | [`cadbd8a6`](https://github.com/pmndrs/valtio/commit/cadbd8a65f45c6a9114c26eeaacd77d6a24f6c56) | chore: upgrade pnpm to v10.15.0 (#1164) | pass | 0/16 | **0.0%** | 16 | 155.2s | 0.3x | yes |
| 5 | [`30d837c7`](https://github.com/pmndrs/valtio/commit/30d837c708f121856aaf2af04eb6a3b312cb24a8) | ci(.github/workflows): update 'actions/checkout' and 'actions/se | pass | 16/16 | **100.0%** | 0 | 4.5s | 9.7x | no |
| 6 | [`a1dbe075`](https://github.com/pmndrs/valtio/commit/a1dbe075a8e759917ca18013951ec8724f18e16c) | chore(eslint.config): replace deprecated 'tseslint.config' with  | pass | 0/16 | **0.0%** | 16 | 43.7s | 1.0x | yes |
| 7 | [`8a057d5d`](https://github.com/pmndrs/valtio/commit/8a057d5d628f972329dab8cc892824b86a89ba9e) | changed deepClone back to original and added deepProxy (#1169) | pass | 0/17 | **0.0%** | 17 | 9.5s | 4.6x | no |
| 8 | [`e3e3d2b4`](https://github.com/pmndrs/valtio/commit/e3e3d2b489536e7a2814b3fd57354f1ab7a72e2f) | chore: update dev dependencies (#1170) | pass | 0/17 | **0.0%** | 17 | 45.9s | 1.0x | yes |
| 9 | [`1db66a39`](https://github.com/pmndrs/valtio/commit/1db66a39c7f9112e61698d2562705901964c3cb5) | 2.1.8 | pass | 0/17 | **0.0%** | 17 | 35.3s | 1.2x | yes |
| 10 | [`c1029dcc`](https://github.com/pmndrs/valtio/commit/c1029dcc99eeb97327bcc73a2cda57111f141634) | ci(.github/workflows): update 'actions/setup-node' to v6 (#1172) | pass | 17/17 | **100.0%** | 0 | 6.0s | 7.2x | no |
| 11 | [`ecc51340`](https://github.com/pmndrs/valtio/commit/ecc5134018ce3597fbfe284cb67eaebbc5042d9e) | chore: update dev dependencies (#1173) | pass | 0/17 | **0.0%** | 17 | 33.2s | 1.3x | yes |
| 12 | [`f05bc4bc`](https://github.com/pmndrs/valtio/commit/f05bc4bc6a8408434c30c38509b314bdd39f9b88) | refactor(utils): changes to proxySet for new typescript impl (#1 | pass | 0/17 | **0.0%** | 17 | 11.6s | 3.8x | yes |
| 13 | [`88352d01`](https://github.com/pmndrs/valtio/commit/88352d018a4276bc2a6fa99bb9582947cb9d7146) | refactor(react): avoid eslint exception (#1176) | pass | 0/17 | **0.0%** | 17 | 10.5s | 4.2x | no |
| 14 | [`bae362e4`](https://github.com/pmndrs/valtio/commit/bae362e4b2b6dcaccab9e71ca892bae5f25ba1b4) | chore: update dev dependencies (#1178) | pass | 0/17 | **0.0%** | 17 | 33.1s | 1.3x | yes |
| 15 | [`048e4d90`](https://github.com/pmndrs/valtio/commit/048e4d908e12b87713e18b48abbe4299b871f474) | 2.2.0 | pass | 0/17 | **0.0%** | 17 | 49.9s | 0.9x | yes |
| 16 | [`4b8a5fe3`](https://github.com/pmndrs/valtio/commit/4b8a5fe3c607cd6f6311f3d8f96e90eb34e813ce) | Removed jsdoc types (#1181) | pass | 0/17 | **0.0%** | 17 | 16.6s | 2.6x | no |
| 17 | [`a9c53351`](https://github.com/pmndrs/valtio/commit/a9c53351a8a2f076a283658cc5e742b6a822495c) | docs: add gotcha on controlled inputs and cursor position withou | pass | 17/17 | **100.0%** | 0 | 4.3s | 10.1x | no |
| 18 | [`c40ccde5`](https://github.com/pmndrs/valtio/commit/c40ccde5f5186718c5a0696a0db4cc34431346eb) | chore: bump actions/checkout (#1184) | pass | 17/17 | **100.0%** | 0 | 3.7s | 11.9x | no |
| 19 | [`75a07f7f`](https://github.com/pmndrs/valtio/commit/75a07f7f8af58c0b933ca890309e46d6f2642dca) | chore: publish.yml (#1185) | pass | 17/17 | **100.0%** | 0 | 3.0s | 14.7x | no |
| 20 | [`2fc6d3be`](https://github.com/pmndrs/valtio/commit/2fc6d3befdac97b0178fcf889a75ee82498044b8) | chore: compress-sized workflow (#1186) | pass | 17/17 | **100.0%** | 0 | 4.3s | 10.1x | no |
| 21 | [`9ad5228e`](https://github.com/pmndrs/valtio/commit/9ad5228edb0077825c61ba6c308086f2ed947ed0) | feat(vanilla): make ops callback opt-in with unstable_enableOp ( | pass | 0/17 | **0.0%** | 17 | 13.7s | 3.2x | no |
| 22 | [`ae430bb0`](https://github.com/pmndrs/valtio/commit/ae430bb0968d880f83c8bffa3ebc6582449445e0) | deprecate watch and derive (#1190) | pass | 10/17 | **58.8%** | 7 | 14.1s | 3.1x | no |
| 23 | [`10e24dc2`](https://github.com/pmndrs/valtio/commit/10e24dc2e801541659aefc0fa51a7249b2e809d6) | chore: update dev dependencies (#1191) | pass | 0/17 | **0.0%** | 17 | 344.1s | 0.1x | yes |
| 24 | [`6d34cd62`](https://github.com/pmndrs/valtio/commit/6d34cd62693c7bc6d4571ceb3d5b3fae8e43686e) | 2.3.0 | pass | 0/17 | **0.0%** | 17 | 25.8s | 1.7x | yes |
| 25 | [`61c5422a`](https://github.com/pmndrs/valtio/commit/61c5422a82959224871941c2a02617396483a338) | docs: add how to update values inside arrays (#1193) | pass | 17/17 | **100.0%** | 0 | 6.5s | 6.7x | no |
| 26 | [`b387fa02`](https://github.com/pmndrs/valtio/commit/b387fa02a2bfd24d7b8e734543d5badf181c022f) | docs: fixed broken link, fixes #1194 (#1197) | pass | 17/17 | **100.0%** | 0 | 3.7s | 11.8x | no |
| 27 | [`38f8d1b4`](https://github.com/pmndrs/valtio/commit/38f8d1b4c94c0e42503246c53b575953b5485a57) | chore(eslint.config): use 'globalIgnores' for ignored directorie | pass | 17/17 | **100.0%** | 0 | 3.6s | 12.3x | no |
| 28 | [`503d866b`](https://github.com/pmndrs/valtio/commit/503d866b30ef91cec3dff4735395945eac84cc0c) | feat: Add subscribe-ops documentation, include a Node.js 25+ com | pass | 17/17 | **100.0%** | 0 | 3.4s | 13.0x | no |
| 29 | [`9223dd2d`](https://github.com/pmndrs/valtio/commit/9223dd2dc22c5f8810900750854328983e5afa9e) | docs: fix README build status badge link (#1202) | pass | 17/17 | **100.0%** | 0 | 3.8s | 11.5x | no |
| 30 | [`2622a275`](https://github.com/pmndrs/valtio/commit/2622a2759fa9bc3d066fa74ca0a9715e7652587f) | ci(.github/workflows): pin GitHub Actions to commit hashes (#120 | pass | 17/17 | **100.0%** | 0 | 3.4s | 12.9x | no |
| 31 | [`0d40bfc2`](https://github.com/pmndrs/valtio/commit/0d40bfc298ab382bfc12d09f15103205df9ad376) | fix: regression in #1176 (#1206) | pass | 0/17 | **0.0%** | 17 | 10.4s | 4.2x | no |
| 32 | [`f77daab1`](https://github.com/pmndrs/valtio/commit/f77daab17d52ffaae95804e93288a02bf850a9b4) | chore(deps): update dev dependencies (#1207) | pass | 0/17 | **0.0%** | 17 | 43.0s | 1.0x | yes |
| 33 | [`0f88bf12`](https://github.com/pmndrs/valtio/commit/0f88bf123c3fbe5b8e64301c9d7c276af7b7c511) | 2.3.1 | pass | 0/17 | **0.0%** | 17 | 47.1s | 0.9x | yes |
| 34 | [`975fb17d`](https://github.com/pmndrs/valtio/commit/975fb17d5ebc10b86e957ff815ffaa4625a909b8) | test(useProxy): add tests for read, mutate, nested objects, mult | pass | 0/18 | **0.0%** | 18 | 40.5s | 1.1x | no |
| 35 | [`383ccf18`](https://github.com/pmndrs/valtio/commit/383ccf185997cd6ec69ea136bcaccece9d6a7eb7) | test(proxyMap): add test for non-iterable initial entries error  | pass | 17/18 | **94.4%** | 1 | 11.1s | 3.9x | no |
| 36 | [`2cbc84c5`](https://github.com/pmndrs/valtio/commit/2cbc84c55ee4a34115074a75abadcb6643e0c5a4) | fix(vanilla): remove Object.preventExtensions from createSnapsho | pass | 0/18 | **0.0%** | 18 | 10.0s | 4.4x | no |
| 37 | [`5c63ee14`](https://github.com/pmndrs/valtio/commit/5c63ee14ed22bc5965714ca365a16f5c451e305b) | chore(deps): update dev dependencies (#1224) | pass | 0/18 | **0.0%** | 18 | 48.1s | 0.9x | yes |
| 38 | [`15c64d4d`](https://github.com/pmndrs/valtio/commit/15c64d4d7a7a9bd55d750fa6a317b440978a2b25) | 2.3.2 | pass | 0/18 | **0.0%** | 18 | 42.5s | 1.0x | yes |
| 39 | [`02709697`](https://github.com/pmndrs/valtio/commit/0270969738b8e27766e1319d801be2cd65d7cb6c) | workflow: stricter permissions | pass | 18/18 | **100.0%** | 0 | 5.4s | 8.1x | no |
| 40 | [`706350c2`](https://github.com/pmndrs/valtio/commit/706350c29948eb9f59ff6219b229365737218cd8) | workflow: stricter permissions 2 | pass | 18/18 | **100.0%** | 0 | 4.2s | 10.5x | no |
| 41 | [`e81ae301`](https://github.com/pmndrs/valtio/commit/e81ae301ba20789819a81fec39d443d136690b2e) | fix website deployment (#1221) | pass | 0/18 | **0.0%** | 18 | 97.0s | 0.5x | yes |
| 42 | [`38e9a878`](https://github.com/pmndrs/valtio/commit/38e9a8786dcce2566ae30ddedca83ce99e5c2038) | update pnpm etc (#1228) | pass | 0/18 | **0.0%** | 18 | 114.4s | 0.4x | yes |
| 43 | [`c24a93a1`](https://github.com/pmndrs/valtio/commit/c24a93a1b62d1fb95a7fa78c840d32cf95bef348) | fix(utils): prevent watch context leak across async callbacks (# | pass | 11/18 | **61.1%** | 7 | 80.7s | 0.5x | no |
| 44 | [`18151128`](https://github.com/pmndrs/valtio/commit/181511285803122337ecdcc6ab0065efd5dc2d88) | chore(tests): reorganize (#1231) | pass | 0/24 | **0.0%** | 24 | 40.4s | 1.1x | no |
| 45 | [`670845b6`](https://github.com/pmndrs/valtio/commit/670845b6f7a196cc714b666e4b07ca3379804188) | fix(tests): more coverage (#1232) | pass | 2/33 | **6.1%** | 31 | 8.8s | 5.0x | no |
| 46 | [`a6ad5058`](https://github.com/pmndrs/valtio/commit/a6ad5058579d70fd3bb1d80b36d99fd46d29aec1) | fix(tests): add more test (#1233) | pass | 2/34 | **5.9%** | 32 | 8.6s | 5.1x | no |
| 47 | [`4689e794`](https://github.com/pmndrs/valtio/commit/4689e794def74e02cc23373353df3a8613749aef) | docs: clarify ref semantics for existing proxies (#1234) | pass | 34/34 | **100.0%** | 0 | 5.1s | 8.6x | no |
| 48 | [`0face2ba`](https://github.com/pmndrs/valtio/commit/0face2ba533aa88051399206cfbba6135d8b7fa1) | test: add v2-compatible regression coverage (#1246) | pass | 2/39 | **5.1%** | 37 | 9.5s | 4.6x | no |
| 49 | [`6c4af4ba`](https://github.com/pmndrs/valtio/commit/6c4af4ba642b959e86e698c495176fdce8646c05) | docs: update contributing PR policy (#1255) | pass | 39/39 | **100.0%** | 0 | 5.5s | 8.0x | no |
| 50 | [`26d8ca8c`](https://github.com/pmndrs/valtio/commit/26d8ca8cb6e5bb3b9516d429e50bc5aab1f42e0d) | docs: remove codesandbox demo sections (#1254) | pass | 39/39 | **100.0%** | 0 | 4.9s | 9.0x | no |
