# cheeriojs/cheerio (50 Real Consecutive PRs)

Upstream: https://github.com/cheeriojs/cheerio  
Base commit: `8f434954` (14 test units, full baseline: `57.4s`)

## Highlighted Terminal Replays

### PR #26: `7015898f` (92.9% skipped)

Commit: [7015898f](https://github.com/cheeriojs/cheerio/commit/7015898f0763c44083056e50691e9289f90d35ae) fix(sponsors): restore GitHub Sponsors listings (#5835)

```text
$ git checkout -b pr-26 7015898f
$ land merge pr-26 --onto main
landed:  pr-26
tests:   13 carried, 1 ran / 14 total (92.9% skipped)
wall:    26.3s (full suite baseline: 57.4s, 2.2x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`dd39f437`](https://github.com/cheeriojs/cheerio/commit/dd39f43700ba54fe89a8d666e58eeff46bb9d3f2) | build(deps-dev): bump tinybench from 6.2.3 to 6.2.4 (#5807) | pass | 0/14 | **0.0%** | 14 | 42.8s | 1.3x | yes |
| 2 | [`9f0669fe`](https://github.com/cheeriojs/cheerio/commit/9f0669fea263069c70c9ab0457fee9b38282a76f) | build(deps): bump astro from 7.4.12 to 7.4.13 in /website (#5809 | pass | 14/14 | **100.0%** | 0 | 5.0s | 11.5x | yes |
| 3 | [`3a6b1ea5`](https://github.com/cheeriojs/cheerio/commit/3a6b1ea548893882b27f993944b2c2d585ca2c71) | build(deps-dev): bump @astrojs/markdown-remark in /website (#580 | pass | 14/14 | **100.0%** | 0 | 4.0s | 14.5x | yes |
| 4 | [`64d6c522`](https://github.com/cheeriojs/cheerio/commit/64d6c5229f463a132f670c4cd10556707f844004) | build(deps): bump ossf/scorecard-action from 2.5.0 to 2.6.0 (#58 | pass | 14/14 | **100.0%** | 0 | 4.0s | 14.5x | no |
| 5 | [`f693befe`](https://github.com/cheeriojs/cheerio/commit/f693befe6632ac4802ec31672669febdd878dc48) | build(deps): bump @lucide/astro from 1.75.0 to 1.76.0 in /websit | pass | 14/14 | **100.0%** | 0 | 3.3s | 17.2x | yes |
| 6 | [`9a8dd608`](https://github.com/cheeriojs/cheerio/commit/9a8dd608236a0e63c1046f6b93ab06a128648750) | build(deps): bump @astrojs/sitemap from 3.7.5 to 3.7.6 in /websi | pass | 14/14 | **100.0%** | 0 | 2.4s | 23.6x | yes |
| 7 | [`225ce184`](https://github.com/cheeriojs/cheerio/commit/225ce1841fa9f137b335309ca720813f42c8f070) | build(deps-dev): bump jsdom from 30.1.3 to 31.0.1 (#5793) | pass | 0/14 | **0.0%** | 14 | 40.3s | 1.4x | yes |
| 8 | [`5ce1acd3`](https://github.com/cheeriojs/cheerio/commit/5ce1acd3f24ae719b17158bc42bba2e26a8b0d8c) | build(deps): bump the codeql-action group with 3 updates (#5813) | pass | 14/14 | **100.0%** | 0 | 4.0s | 14.4x | no |
| 9 | [`d204f827`](https://github.com/cheeriojs/cheerio/commit/d204f8279478d1e5ae1f3f7ea52ee05bddd2c456) | build(deps): bump zizmorcore/zizmor-action from 0.8.1 to 0.9.2 ( | pass | 14/14 | **100.0%** | 0 | 3.1s | 18.4x | no |
| 10 | [`33909b33`](https://github.com/cheeriojs/cheerio/commit/33909b33df5516e3bfed7bfe64eca17369950273) | build(deps): bump @lucide/astro from 1.76.0 to 1.77.0 in /websit | pass | 14/14 | **100.0%** | 0 | 3.1s | 18.2x | yes |
| 11 | [`5c6dfc5d`](https://github.com/cheeriojs/cheerio/commit/5c6dfc5d850f8d961b21649b2a55526b4a393378) | build(deps-dev): bump lint-staged from 17.6.1 to 17.6.2 (#5816) | pass | 0/14 | **0.0%** | 14 | 34.7s | 1.7x | yes |
| 12 | [`348080b7`](https://github.com/cheeriojs/cheerio/commit/348080b7a0f1ea2a3200ea097db9bd0f65c673a0) | build(deps): bump undici from 8.12.4 to 8.13.1 (#5815) | pass | 0/14 | **0.0%** | 14 | 39.8s | 1.4x | yes |
| 13 | [`92f246fd`](https://github.com/cheeriojs/cheerio/commit/92f246fd2acf72b2072c0251f7d552e75379f2e2) | build(deps): bump marked from 18.2.1 to 18.3.0 in /website (#582 | pass | 14/14 | **100.0%** | 0 | 2.8s | 20.4x | yes |
| 14 | [`ac22408c`](https://github.com/cheeriojs/cheerio/commit/ac22408ce055b64a4af4de373893e66b4d441aed) | build(deps-dev): bump tinybench from 6.2.4 to 6.2.5 (#5819) | pass | 0/14 | **0.0%** | 14 | 36.7s | 1.6x | yes |
| 15 | [`94809f6e`](https://github.com/cheeriojs/cheerio/commit/94809f6ed95ed69ca051ea0390a13e7eedc9a00e) | build(deps-dev): bump typescript-eslint from 8.73.0 to 8.74.0 (# | pass | 0/14 | **0.0%** | 14 | 42.7s | 1.3x | yes |
| 16 | [`26c603b1`](https://github.com/cheeriojs/cheerio/commit/26c603b15ae1c7d27ca382dc1e18e1353f5888bc) | build(deps): bump @lucide/astro from 1.77.0 to 1.78.0 in /websit | pass | 14/14 | **100.0%** | 0 | 2.9s | 20.1x | yes |
| 17 | [`50af143a`](https://github.com/cheeriojs/cheerio/commit/50af143a28d2bc8bf92eaa1d98321b114c3c0b69) | build(deps-dev): bump cross-spawn from 7.0.6 to 7.1.2 (#5824) | pass | 0/14 | **0.0%** | 14 | 34.7s | 1.7x | yes |
| 18 | [`7129de90`](https://github.com/cheeriojs/cheerio/commit/7129de906bab0b63ae7e2fdd5595137cf0c61dbc) | build(deps-dev): bump glob from 14.0.3 to 14.0.7 (#5823) | pass | 0/14 | **0.0%** | 14 | 41.1s | 1.4x | yes |
| 19 | [`a600203b`](https://github.com/cheeriojs/cheerio/commit/a600203bf8a2d17756569e2d1b2e6210f2da0b2d) | docs(security): note that only `html()` parses strings in the ta | pass | 14/14 | **100.0%** | 0 | 4.3s | 13.4x | no |
| 20 | [`9749389f`](https://github.com/cheeriojs/cheerio/commit/9749389f533fc583cf2a879671ea2b943f2fc0e0) | build(deps-dev): bump @types/node from 26.6.6 to 26.6.7 (#5829) | pass | 0/14 | **0.0%** | 14 | 47.5s | 1.2x | yes |
| 21 | [`ccc51f39`](https://github.com/cheeriojs/cheerio/commit/ccc51f39b6a988c6b91b83f140cd8d87c769184f) | build(deps): bump the codeql-action group with 3 updates (#5828) | pass | 14/14 | **100.0%** | 0 | 3.5s | 16.6x | no |
| 22 | [`708ab7de`](https://github.com/cheeriojs/cheerio/commit/708ab7de622e6e567d32c854b2cfbf7dd9675187) | build(deps-dev): bump @biomejs/biome from 2.6.8 to 2.6.9 (#5830) | pass | 0/14 | **0.0%** | 14 | 49.4s | 1.2x | yes |
| 23 | [`722d8e3d`](https://github.com/cheeriojs/cheerio/commit/722d8e3d8718f7cbc266a9b6ec5d02d7ca014b0d) | build(deps-dev): bump @types/react from 19.3.0 to 19.3.1 in /web | pass | 14/14 | **100.0%** | 0 | 3.0s | 18.9x | yes |
| 24 | [`183eed45`](https://github.com/cheeriojs/cheerio/commit/183eed450562535b24201e17dcf6e57305878809) | build(deps): bump @lucide/astro from 1.78.0 to 1.79.0 in /websit | pass | 14/14 | **100.0%** | 0 | 4.5s | 12.7x | yes |
| 25 | [`302777b8`](https://github.com/cheeriojs/cheerio/commit/302777b884402274dddad28c886bb27e9e642e4c) | build(deps): bump fast-xml-parser from 5.12.0 to 5.12.1 in /webs | pass | 14/14 | **100.0%** | 0 | 3.7s | 15.5x | yes |
| 26 | [`7015898f`](https://github.com/cheeriojs/cheerio/commit/7015898f0763c44083056e50691e9289f90d35ae) | fix(sponsors): restore GitHub Sponsors listings (#5835) | pass | 13/14 | **92.9%** | 1 | 26.3s | 2.2x | no |
| 27 | [`3a1993ac`](https://github.com/cheeriojs/cheerio/commit/3a1993ac71f52222a06c5cd3c38b541304f1a42b) | docs(readme): Update Sponsors (#5834) | pass | 14/14 | **100.0%** | 0 | 3.7s | 15.6x | no |
| 28 | [`e56efb75`](https://github.com/cheeriojs/cheerio/commit/e56efb750f3f644e5e8776ee14b9a301cbbb02b1) | fix(attributes): read values from the first matched control (#56 | pass | 2/14 | **14.3%** | 12 | 27.5s | 2.1x | no |
| 29 | [`c64ee59f`](https://github.com/cheeriojs/cheerio/commit/c64ee59facbad372d3ca80e99ac30afa80b9359a) | fix(attributes): return option values, not text, from val() on a | pass | 2/14 | **14.3%** | 12 | 26.8s | 2.1x | no |
| 30 | [`8eaa0ebc`](https://github.com/cheeriojs/cheerio/commit/8eaa0ebc1e690ae2dc37de4a74bf6c12aeabe947) | fix(manipulation): wrap removed elements (#5563) | pass | 2/14 | **14.3%** | 12 | 29.0s | 2.0x | no |
| 31 | [`12f42743`](https://github.com/cheeriojs/cheerio/commit/12f427430c0c1645146ec2e666a743dd7311b272) | build(deps): bump actions/setup-node from 7.1.0 to 7.2.0 (#5855) | pass | 14/14 | **100.0%** | 0 | 4.2s | 13.6x | no |
| 32 | [`c901687c`](https://github.com/cheeriojs/cheerio/commit/c901687cbe18398eeb8012294b727f62288026c2) | build(deps-dev): bump globals from 17.14.0 to 17.15.0 (#5854) | pass | 0/14 | **0.0%** | 14 | 40.8s | 1.4x | yes |
| 33 | [`164a0c49`](https://github.com/cheeriojs/cheerio/commit/164a0c49b429b16d02f36596b4fc26fabe0af3e0) | build(deps): bump undici from 8.13.1 to 8.14.0 (#5849) | pass | 0/14 | **0.0%** | 14 | 77.9s | 0.7x | yes |
| 34 | [`53be2993`](https://github.com/cheeriojs/cheerio/commit/53be2993a181a078be0f67dd42b6ca5594932b05) | build(deps-dev): bump lint-staged from 17.6.2 to 17.6.3 (#5848) | pass | 0/14 | **0.0%** | 14 | 47.1s | 1.2x | yes |
| 35 | [`9d7f3fb9`](https://github.com/cheeriojs/cheerio/commit/9d7f3fb9266681024e556cd5cb0210acf2f7eb4a) | build(deps-dev): bump eslint from 10.15.0 to 10.16.0 (#5847) | pass | 0/14 | **0.0%** | 14 | 44.5s | 1.3x | yes |
| 36 | [`df8ceefb`](https://github.com/cheeriojs/cheerio/commit/df8ceefb15ef4bbd86bcad1ed4cdae51d207c84d) | build(deps-dev): bump minimatch from 11.0.9 to 11.0.10 (#5846) | pass | 0/14 | **0.0%** | 14 | 44.7s | 1.3x | yes |
| 37 | [`fc7d5831`](https://github.com/cheeriojs/cheerio/commit/fc7d583118315a096581d58d15a3cdbaea5187d9) | build(deps-dev): bump @octokit/graphql from 9.0.5 to 9.0.6 (#584 | pass | 0/14 | **0.0%** | 14 | 37.1s | 1.5x | yes |
| 38 | [`2f20f834`](https://github.com/cheeriojs/cheerio/commit/2f20f834d5fef66ae4e5e0d336daec9ef1ca4394) | docs(options): state that `pseudos` functions must be pure (#585 | pass | 2/14 | **14.3%** | 12 | 28.5s | 2.0x | no |
| 39 | [`2ad4e923`](https://github.com/cheeriojs/cheerio/commit/2ad4e9234d1ae07b5968a20d30a0f8a1321502c4) | build(deps-dev): bump the vitest group across 1 directory with 2 | pass | 0/14 | **0.0%** | 14 | 41.3s | 1.4x | yes |
| 40 | [`027c58ce`](https://github.com/cheeriojs/cheerio/commit/027c58ce5942eb00ddf2820e13f56596720e268d) | build(deps): bump marked from 18.3.0 to 18.4.0 in /website (#585 | pass | 14/14 | **100.0%** | 0 | 4.6s | 12.5x | yes |
| 41 | [`d6bff4e3`](https://github.com/cheeriojs/cheerio/commit/d6bff4e3af7d5f293b3f0f280fa04bce583469ba) | build(deps-dev): bump @types/react from 19.3.1 to 19.3.3 in /web | pass | 14/14 | **100.0%** | 0 | 4.7s | 12.1x | yes |
| 42 | [`cf6d1fe5`](https://github.com/cheeriojs/cheerio/commit/cf6d1fe56eb013b7cf3a0dad4e3d186bf15da10d) | build(deps): bump @lucide/astro from 1.79.0 to 1.86.0 in /websit | pass | 14/14 | **100.0%** | 0 | 4.1s | 13.9x | yes |
| 43 | [`d2fb777f`](https://github.com/cheeriojs/cheerio/commit/d2fb777f6fd5feab3bb30f124d76d263127a545f) | build(deps-dev): bump @types/node from 26.6.7 to 26.6.11 (#5837) | pass | 0/14 | **0.0%** | 14 | 44.7s | 1.3x | yes |
| 44 | [`14fcb2b6`](https://github.com/cheeriojs/cheerio/commit/14fcb2b609a36f3c7921a4eb5c70e0bcaac88b24) | fix(manipulation): link cloned nodes so sibling traversal and :f | pass | 2/14 | **14.3%** | 12 | 28.9s | 2.0x | no |
| 45 | [`aa952cd0`](https://github.com/cheeriojs/cheerio/commit/aa952cd0ad3773b701d0687262b068c794f2a2c9) | fix(css): do not return inherited Object.prototype members (#577 | pass | 2/14 | **14.3%** | 12 | 29.7s | 1.9x | no |
| 46 | [`2a597941`](https://github.com/cheeriojs/cheerio/commit/2a597941b80480707c9bee56c12090b9c4882ebf) | fix(traversing): keep the end() stack frame in first(), last() a | pass | 2/14 | **14.3%** | 12 | 26.7s | 2.2x | no |
| 47 | [`8d6a3a8d`](https://github.com/cheeriojs/cheerio/commit/8d6a3a8d3e079175552550b06d8335131b449786) | build(deps): bump dom-serializer from 3.1.1 to 3.2.0 (#5864) | pass | 0/14 | **0.0%** | 14 | 49.2s | 1.2x | yes |
| 48 | [`81f347bd`](https://github.com/cheeriojs/cheerio/commit/81f347bdfb89626094a355360aadb16ca819c8b4) | build(deps): bump domutils from 4.0.2 to 4.1.1 (#5863) | pass | 0/14 | **0.0%** | 14 | 43.1s | 1.3x | yes |
| 49 | [`46fb8606`](https://github.com/cheeriojs/cheerio/commit/46fb8606efbbc6a64b45277835785113b98e41f2) | docs(readme): Update Sponsors (#5866) | pass | 14/14 | **100.0%** | 0 | 4.5s | 12.8x | no |
| 50 | [`05acefb3`](https://github.com/cheeriojs/cheerio/commit/05acefb31cad2dba1d02690e93cd881f0cab8f6b) | fix(forms): respect form ownership inside the selected form (#56 | pass | 2/14 | **14.3%** | 12 | 30.7s | 1.9x | no |
