# DioxusLabs/dioxus (50 Real Consecutive PRs)

Upstream: https://github.com/DioxusLabs/dioxus  
Base commit: `7dfd07eb` (97 test units, full baseline: `267.1s`)

## Highlighted Terminal Replays

### PR #1: `17d9a592` (96.9% skipped)

Commit: [17d9a592](https://github.com/DioxusLabs/dioxus/commit/17d9a5924e845e4f37deca3fada6c35d1d836af0) CI: bump stable Rust pin to 1.94.1 (#6070)

```text
$ git checkout -b pr-1 17d9a592
$ land merge pr-1 --onto main
landed:  pr-1
tests:   94 carried, 3 ran / 97 total (96.9% skipped)
wall:    95.2s (full suite baseline: 267.1s, 2.8x faster)
```

### PR #40: `4a6c93f3` (95.9% skipped)

Commit: [4a6c93f3](https://github.com/DioxusLabs/dioxus/commit/4a6c93f353605306ae1441bf6d510231dd657399) desktop: add `with_input_accessory_view_builder` to `Config` and `WindowConfig` on iOS (#6197)

```text
$ git checkout -b pr-40 4a6c93f3
$ land merge pr-40 --onto main
landed:  pr-40
tests:   93 carried, 4 ran / 97 total (95.9% skipped)
wall:    101.5s (full suite baseline: 267.1s, 2.6x faster)
```

### PR #38: `31b0f860` (95.9% skipped)

Commit: [31b0f860](https://github.com/DioxusLabs/dioxus/commit/31b0f8603b4c72839b76452e073aa2c6d955badf) Run the rustc cargo hands the rustc wrapper, not the first rustc on PATH (#6195)

```text
$ git checkout -b pr-38 31b0f860
$ land merge pr-38 --onto main
landed:  pr-38
tests:   93 carried, 4 ran / 97 total (95.9% skipped)
wall:    108.0s (full suite baseline: 267.1s, 2.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`17d9a592`](https://github.com/DioxusLabs/dioxus/commit/17d9a5924e845e4f37deca3fada6c35d1d836af0) | CI: bump stable Rust pin to 1.94.1 (#6070) | pass | 94/97 | **96.9%** | 3 | 95.2s | 2.8x | no |
| 2 | [`97adf791`](https://github.com/DioxusLabs/dioxus/commit/97adf7915e1adfef4e2da436c9bd0b6add0dfa39) | fix(fullstack): bubble Bytes::from_request errors instead of pan | pass | 97/97 | **100.0%** | 0 | 4.7s | 56.7x | no |
| 3 | [`0876d5e3`](https://github.com/DioxusLabs/dioxus/commit/0876d5e3b1ff4790cebb20b66eb53ec60913e102) | Fix FreeBSD/BSD support in dx CLI and dioxus-asset-resolver (#61 | pass | 97/97 | **100.0%** | 0 | 4.5s | 58.8x | no |
| 4 | [`0a7242a2`](https://github.com/DioxusLabs/dioxus/commit/0a7242a2a72b08975584bf8ecb05076a5ee0b9c7) | Fix clippy lints from Rust 1.100 (#6078) | pass | 0/97 | **0.0%** | 97 | 283.7s | 0.9x | no |
| 5 | [`80b7ae90`](https://github.com/DioxusLabs/dioxus/commit/80b7ae907a8161ff6f02c8bbad88c2fca9003748) | Remove redundant homepage fields from Cargo.toml (#6112) | pass | 0/97 | **0.0%** | 97 | 237.1s | 1.1x | yes |
| 6 | [`81fc1b4e`](https://github.com/DioxusLabs/dioxus/commit/81fc1b4ec064a44ba4c628c42fe9534af1bf4787) | Sync Dioxus Native with Blitz 0.3.0-beta.5 (#6114) | pass | 0/97 | **0.0%** | 97 | 246.4s | 1.1x | yes |
| 7 | [`7b93ab5e`](https://github.com/DioxusLabs/dioxus/commit/7b93ab5e68d80facdd8e53a0587a99d2a7976ef4) | feat(html): add swap_event_converter and update_event_converter  | pass | 0/97 | **0.0%** | 97 | 126.7s | 2.1x | no |
| 8 | [`0d633cf4`](https://github.com/DioxusLabs/dioxus/commit/0d633cf4afa4b50babaa3532414bd481da4267c0) | native-dom: sync public event constructors/exports from blitz#17 | pass | 0/97 | **0.0%** | 97 | 396.2s | 0.7x | no |
| 9 | [`bbd95340`](https://github.com/DioxusLabs/dioxus/commit/bbd95340e653d92dbeb4fc29ac5a2fd815f2e685) | Speed up const evaluation of asset link sections (#6111) | pass | 0/97 | **0.0%** | 97 | 242.2s | 1.1x | no |
| 10 | [`b7ad73f0`](https://github.com/DioxusLabs/dioxus/commit/b7ad73f0d321753b884367e6d64d42a18735fb01) | Add mounted pointer capture for web and desktop (#6121) | pass | 0/97 | **0.0%** | 97 | 258.3s | 1.0x | no |
| 11 | [`aa878d59`](https://github.com/DioxusLabs/dioxus/commit/aa878d593051b3441806979f0e9afd0207612209) | Give pen pointers their own pointer ID in Dioxus Native (#6125) | pass | 97/97 | **100.0%** | 0 | 5.8s | 46.0x | no |
| 12 | [`88e2fed5`](https://github.com/DioxusLabs/dioxus/commit/88e2fed52c4d6337de447149eb628252ac00b045) | ci: disable macOS (beta) Playwright job (#6139) | pass | 97/97 | **100.0%** | 0 | 4.4s | 60.3x | no |
| 13 | [`07753c9e`](https://github.com/DioxusLabs/dioxus/commit/07753c9e717c60abcb567f502dd040b5abc2be4a) | dx: Fix cargo fingerprints busting and build dir resolution (#61 | pass | 0/97 | **0.0%** | 97 | 253.9s | 1.1x | yes |
| 14 | [`47969640`](https://github.com/DioxusLabs/dioxus/commit/4796964099f3f3eed50f952e921b92ff2bb0271e) | dx: When using a shared target dir, keep intermediate files sepa | pass | 97/97 | **100.0%** | 0 | 5.5s | 48.7x | no |
| 15 | [`ae32d835`](https://github.com/DioxusLabs/dioxus/commit/ae32d835c65889b53f171811788eea3737bb1b63) | dx: archive fat-link deps from cargo's build dir and skip empty  | pass | 97/97 | **100.0%** | 0 | 4.6s | 57.9x | no |
| 16 | [`c92e8c74`](https://github.com/DioxusLabs/dioxus/commit/c92e8c74454351c3f293eb84e1109a6abce3ea18) | Rename dioxus-const-vec to const-array-vec (#6144) | pass | 0/97 | **0.0%** | 97 | 291.3s | 0.9x | yes |
| 17 | [`1608a470`](https://github.com/DioxusLabs/dioxus/commit/1608a4700fccee3a8d0b995d6aec733605f6d8e7) | notes: document each crate in CRATES.md, grouped by layer (#6143 | pass | 97/97 | **100.0%** | 0 | 7.9s | 34.0x | no |
| 18 | [`afff8a43`](https://github.com/DioxusLabs/dioxus/commit/afff8a4327f4100be30867486f09297112511d11) | notes: add crate counts to each group in CRATES.md (#6145) | pass | 97/97 | **100.0%** | 0 | 4.8s | 55.4x | no |
| 19 | [`22599d90`](https://github.com/DioxusLabs/dioxus/commit/22599d90e8d1f9f0fe90fad1400f65c18478d78a) | notes: add external repository categories to CRATES.md (#6146) | pass | 97/97 | **100.0%** | 0 | 4.7s | 56.8x | no |
| 20 | [`d61dc98e`](https://github.com/DioxusLabs/dioxus/commit/d61dc98e72291e8ef6a42ce8395760694d07358d) | notes: add dioxus-test, docsite and dioxus-template to CRATES.md | pass | 97/97 | **100.0%** | 0 | 4.5s | 59.1x | no |
| 21 | [`60748099`](https://github.com/DioxusLabs/dioxus/commit/60748099db268dfd13a6463bf51d8fa09477178e) | notes: remove docsite from CRATES.md (#6148) | pass | 97/97 | **100.0%** | 0 | 4.0s | 66.3x | no |
| 22 | [`5846aa74`](https://github.com/DioxusLabs/dioxus/commit/5846aa745181f1570ee09cba5f69a04cc9648960) | Use `dioxus-core` rather than `dioxus` in core crate tests (#614 | pass | 0/97 | **0.0%** | 97 | 241.0s | 1.1x | yes |
| 23 | [`99db8514`](https://github.com/DioxusLabs/dioxus/commit/99db8514b02c7f8c707dbcad621babf4d0981e95) | Bump versions for 0.8.0-alpha.4 release (#6150) | pass | 0/97 | **0.0%** | 97 | 216.3s | 1.2x | yes |
| 24 | [`8131250c`](https://github.com/DioxusLabs/dioxus/commit/8131250ca8b43ef1e502d0d751bc13e22d7a999a) | Use path dependencies for internal dev-dependencies | pass | 0/97 | **0.0%** | 97 | 246.1s | 1.1x | yes |
| 25 | [`b884f2a4`](https://github.com/DioxusLabs/dioxus/commit/b884f2a47121618d86146987f268d57cd71b53a8) | Use path dev-dependencies on dioxus in core library crates | pass | 0/97 | **0.0%** | 97 | 229.6s | 1.2x | yes |
| 26 | [`518b0b5d`](https://github.com/DioxusLabs/dioxus/commit/518b0b5d7530b20575c021cee06d56dd606dfe66) | Use path dev-dependencies for all in-repo crates | pass | 0/97 | **0.0%** | 97 | 247.7s | 1.1x | yes |
| 27 | [`9f8a6c3a`](https://github.com/DioxusLabs/dioxus/commit/9f8a6c3aa0b0bbba6e086dc9e714972dd379153c) | Move dioxus-asset-resolver to the base category | pass | 93/97 | **95.9%** | 4 | 145.4s | 1.8x | no |
| 28 | [`5cd99d29`](https://github.com/DioxusLabs/dioxus/commit/5cd99d29d6875e755b5d341a9550a07a368614f6) | Upgrade Blitz to 0.3.0-beta.6 (#6153) | pass | 0/97 | **0.0%** | 97 | 248.2s | 1.1x | yes |
| 29 | [`c5f99113`](https://github.com/DioxusLabs/dioxus/commit/c5f991137e284c31f06a0000458bbf06d7425232) | Implement pointer capture in Dioxus Native (#6135) | pass | 92/97 | **94.8%** | 5 | 162.6s | 1.6x | no |
| 30 | [`765a83a9`](https://github.com/DioxusLabs/dioxus/commit/765a83a91d3c899bc9ed1c989cfb1b0856faf570) | Support onresize in Dioxus Native (#6152) | pass | 93/97 | **95.9%** | 4 | 118.4s | 2.3x | no |
| 31 | [`736f4ae7`](https://github.com/DioxusLabs/dioxus/commit/736f4ae77ab0d940e9c115c415fc7b77c5895226) | Sync Native pointer capture with Blitz (#6154) | pass | 93/97 | **95.9%** | 4 | 118.2s | 2.3x | no |
| 32 | [`75d1c3ac`](https://github.com/DioxusLabs/dioxus/commit/75d1c3ac67851061ad81184d482a43ada3f8ba66) | dx: enable https and ssh features on git2 0.21 (#6161) | pass | 0/97 | **0.0%** | 97 | 210.1s | 1.3x | yes |
| 33 | [`17f91c56`](https://github.com/DioxusLabs/dioxus/commit/17f91c563c736b333fa4eb81258aff40a8fa2524) | Build musl dx binaries with cargo instead of cross (#6158) | pass | 93/97 | **95.9%** | 4 | 122.2s | 2.2x | no |
| 34 | [`96f4e3a0`](https://github.com/DioxusLabs/dioxus/commit/96f4e3a021c34d93d14f12ebdd799e66ce34a112) | Add dioxus-timers (moved from dioxus-sdk-time) (#6162) | pass | 0/97 | **0.0%** | 97 | 206.4s | 1.3x | yes |
| 35 | [`d1d88395`](https://github.com/DioxusLabs/dioxus/commit/d1d883956cb9d762e1f14d1429b03e3ccb4234ac) | dx: vendor OpenSSL in musl builds (#6164) | pass | 0/97 | **0.0%** | 97 | 199.9s | 1.3x | yes |
| 36 | [`53c8f455`](https://github.com/DioxusLabs/dioxus/commit/53c8f4555bcbc1c0869b3d8e5ead760d2ea37743) | native: add use_color_scheme and set_color_scheme (#6169) | pass | 0/97 | **0.0%** | 97 | 245.3s | 1.1x | yes |
| 37 | [`ad16faff`](https://github.com/DioxusLabs/dioxus/commit/ad16faff39b704cc74a7c381748a185fb8a5a825) | chore(dx): bump bundled Tailwind CSS v4 CLI to v4.3.5 (#6202) | pass | 92/97 | **94.8%** | 5 | 103.8s | 2.6x | no |
| 38 | [`31b0f860`](https://github.com/DioxusLabs/dioxus/commit/31b0f8603b4c72839b76452e073aa2c6d955badf) | Run the rustc cargo hands the rustc wrapper, not the first rustc | pass | 93/97 | **95.9%** | 4 | 108.0s | 2.5x | no |
| 39 | [`80d05661`](https://github.com/DioxusLabs/dioxus/commit/80d0566192be9fbd0fd3d161bfebdee91e282639) | Bump MSRV to 1.96.1 (#6207) | pass | 0/97 | **0.0%** | 97 | 229.0s | 1.2x | yes |
| 40 | [`4a6c93f3`](https://github.com/DioxusLabs/dioxus/commit/4a6c93f353605306ae1441bf6d510231dd657399) | desktop: add `with_input_accessory_view_builder` to `Config` and | pass | 93/97 | **95.9%** | 4 | 101.5s | 2.6x | no |
| 41 | [`db54dff3`](https://github.com/DioxusLabs/dioxus/commit/db54dff31d768eb3af007cdd50a3380f1b25b10a) | Fix native DOM attribute namespaces (#6191) | pass | 0/97 | **0.0%** | 97 | 240.1s | 1.1x | no |
| 42 | [`95e13041`](https://github.com/DioxusLabs/dioxus/commit/95e13041a6edd1883663c39fadeb5380c9012162) | dx: size the wasm hot-patch table grow by element segment length | pass | 93/97 | **95.9%** | 4 | 117.8s | 2.3x | no |
| 43 | [`81bba01e`](https://github.com/DioxusLabs/dioxus/commit/81bba01e1a9dbd8339259f05177fe1e3c9d5920d) | Upgrade Blitz to 0.3.0-beta.7 and sync native crates (#6217) | pass | 0/97 | **0.0%** | 97 | 236.5s | 1.1x | yes |
| 44 | [`eda7ffc5`](https://github.com/DioxusLabs/dioxus/commit/eda7ffc5f730abf0257c66eab78ff790aae593e0) | Add await_all_animations to MountedData (#6222) | pass | 0/97 | **0.0%** | 97 | 170.3s | 1.6x | no |
| 45 | [`cc445a16`](https://github.com/DioxusLabs/dioxus/commit/cc445a164ce6ce68b31e53a5399c4a5bb7827823) | dioxus-native: make plain <a href> links work (#6230) | pass | 0/97 | **0.0%** | 97 | 258.2s | 1.0x | yes |
| 46 | [`a95cb5ca`](https://github.com/DioxusLabs/dioxus/commit/a95cb5ca9a8158c24537ce111846439c89cc3cf7) | dx: include the source path in css module asset hashes (#6231) | pass | 93/97 | **95.9%** | 4 | 113.9s | 2.3x | no |
| 47 | [`f160d99f`](https://github.com/DioxusLabs/dioxus/commit/f160d99f4412070730cac8af32a760874e5ff294) | Ignore patch version in dx compatibility check (#6253) | pass | 93/97 | **95.9%** | 4 | 113.5s | 2.4x | no |
| 48 | [`30ad2561`](https://github.com/DioxusLabs/dioxus/commit/30ad25614077dd2b15beac6dd307be6c83072155) | Extract dioxus-check from the CLI (#6255) | pass | 0/97 | **0.0%** | 97 | 217.0s | 1.2x | yes |
| 49 | [`315a9853`](https://github.com/DioxusLabs/dioxus/commit/315a9853201fd168f32ee1d03c0f4ea6d83f9ec3) | Extract dx-bundler crate from packages/dx (#6257) | pass | 0/97 | **0.0%** | 97 | 235.8s | 1.1x | yes |
| 50 | [`901fcfd0`](https://github.com/DioxusLabs/dioxus/commit/901fcfd0289496e60b1c92bae4ff677e8a81a4bf) | Extract dx-asset-optimizer crate from packages/dx (#6256) | pass | 0/97 | **0.0%** | 97 | 408.5s | 0.7x | yes |
