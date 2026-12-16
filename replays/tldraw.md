# tldraw/tldraw (50 Real Consecutive PRs)

Upstream: https://github.com/tldraw/tldraw  
Base commit: `cb7b98f8` (710 test units, full baseline: `344.4s`)

## Highlighted Terminal Replays

### PR #41: `2dd9d195` (99.6% skipped)

Commit: [2dd9d195](https://github.com/tldraw/tldraw/commit/2dd9d1955258f51f56e9f8632699f7c473e763b0) ci: one-off workflow to copy dotcom staging secrets to tldraw-internal (#11912)

```text
$ git checkout -b pr-41 2dd9d195
$ land merge pr-41 --onto main
landed:  pr-41
tests:   715 carried, 3 ran / 718 total (99.6% skipped)
wall:    18.7s (full suite baseline: 344.4s, 18.5x faster)
```

### PR #48: `61a3cc29` (99.6% skipped)

Commit: [61a3cc29](https://github.com/tldraw/tldraw/commit/61a3cc29c08f168906db66a44edfaa6ac09d5b45) chore: remove prettier leftovers (#11938)

```text
$ git checkout -b pr-48 61a3cc29
$ land merge pr-48 --onto main
landed:  pr-48
tests:   718 carried, 3 ran / 721 total (99.6% skipped)
wall:    23.8s (full suite baseline: 344.4s, 14.5x faster)
```

### PR #18: `7c957f4b` (99.6% skipped)

Commit: [7c957f4b](https://github.com/tldraw/tldraw/commit/7c957f4b33d2b932e3a4e87858b5575eb7f77561) docs(releases): update release notes [skip ci] (#11885)

```text
$ git checkout -b pr-18 7c957f4b
$ land merge pr-18 --onto main
landed:  pr-18
tests:   710 carried, 3 ran / 713 total (99.6% skipped)
wall:    25.5s (full suite baseline: 344.4s, 13.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`75171c71`](https://github.com/tldraw/tldraw/commit/75171c711433f769456d8d8313418bc3f52359ef) | fix(i18n): don't let an unsure review of changed English block e | pass | 707/710 | **99.6%** | 3 | 145.6s | 2.4x | no |
| 2 | [`83a790fb`](https://github.com/tldraw/tldraw/commit/83a790fb7356ea28e996794b4d5e91bfcf36ae54) | feat(dotcom): serve the render page from the render worker (#116 | pass | 0/710 | **0.0%** | 710 | 237.9s | 1.4x | yes |
| 3 | [`c4418181`](https://github.com/tldraw/tldraw/commit/c4418181c25d07630fe21b1e22b33d94ee7c5749) | feat(dotcom): bind the headless worker in production for the sha | pass | 689/710 | **97.0%** | 21 | 29.2s | 11.8x | no |
| 4 | [`18a8c5a5`](https://github.com/tldraw/tldraw/commit/18a8c5a50b37aa90c443b994d60162dee14ee721) | feat(dotcom): record what the headless editor's thumbnails lack  | pass | 705/710 | **99.3%** | 5 | 22.1s | 15.6x | no |
| 5 | [`407f5c6c`](https://github.com/tldraw/tldraw/commit/407f5c6c000dcacc5c87611130321ed0ec87f4be) | perf(bench): speed up SDK benchmarks and stabilize selection tim | pass | 705/711 | **99.2%** | 6 | 132.7s | 2.6x | no |
| 6 | [`adb0ae86`](https://github.com/tldraw/tldraw/commit/adb0ae86a71bac27596ca1c1c527e3c789b96095) | refactor(editor): simplify shape reordering (#11874) | pass | 333/711 | **46.8%** | 378 | 161.4s | 2.1x | no |
| 7 | [`4b317a26`](https://github.com/tldraw/tldraw/commit/4b317a26731027d276be1eaf17713dd4a9196f1b) | test(tldraw): cover image crop constraints for all eight handles | pass | 706/711 | **99.3%** | 5 | 29.7s | 11.6x | no |
| 8 | [`68a427f3`](https://github.com/tldraw/tldraw/commit/68a427f3b10cf68f8b580eb9acb0fa53c02d66cc) | refactor(bindings): simplify lifecycle callbacks, indexing, and  | pass | 333/711 | **46.8%** | 378 | 49.2s | 7.0x | no |
| 9 | [`120e7b7b`](https://github.com/tldraw/tldraw/commit/120e7b7b00c70c33303419225e960299eb344903) | refactor(editor): simplify bounds snapping across both axes (#11 | fail | 338/711 | **47.5%** | 373 | 75.9s | 4.5x | no |
| 10 | [`e78193e8`](https://github.com/tldraw/tldraw/commit/e78193e803e8a518ba580929c887571891e4bea8) | refactor(editor): simplify SVG export (#11877) | pass | 337/712 | **47.3%** | 375 | 57.7s | 6.0x | no |
| 11 | [`ae0ca9ff`](https://github.com/tldraw/tldraw/commit/ae0ca9ff4d5e908db3f8d33508e539414f45b45b) | fix(frames): trim leading and trailing whitespace from frame nam | pass | 384/712 | **53.9%** | 328 | 58.1s | 5.9x | no |
| 12 | [`7ab513aa`](https://github.com/tldraw/tldraw/commit/7ab513aa1aa81533d96ca19b2fbb46ba803365f1) | fix(editor): give SvgExportContextProvider a named props interfa | fail | 339/712 | **47.6%** | 373 | 71.5s | 4.8x | no |
| 13 | [`40e2fedd`](https://github.com/tldraw/tldraw/commit/40e2fedd40ec05c731059aa18a577041d6462f47) | fix(editor): drop the summary on SvgExportContextProviderProps ( | pass | 339/712 | **47.6%** | 373 | 65.3s | 5.3x | no |
| 14 | [`57fb587a`](https://github.com/tldraw/tldraw/commit/57fb587a4badc171c521391b82fc9868ae11f923) | refactor(tldraw): simplify clipboard paste handling (#11878) | pass | 558/712 | **78.4%** | 154 | 42.5s | 8.1x | no |
| 15 | [`1b84acb9`](https://github.com/tldraw/tldraw/commit/1b84acb92f83527e0214a78ffcae53d3ac57adb1) | fix(editor): extract CSS URLs correctly during SVG export (#1187 | pass | 337/712 | **47.3%** | 375 | 60.8s | 5.7x | no |
| 16 | [`b6e7638a`](https://github.com/tldraw/tldraw/commit/b6e7638ad65251333d07eeddca5bd4fbba280fad) | perf(shapes): skip bookmark and embed renders during translation | fail | 361/713 | **50.6%** | 352 | 71.9s | 4.8x | no |
| 17 | [`ebd7c4a7`](https://github.com/tldraw/tldraw/commit/ebd7c4a78e28a5d9cf7cd6430389ef593f9ad15f) | fix(arrows): trim leading and trailing whitespace from labels (# | pass | 381/713 | **53.4%** | 332 | 49.2s | 7.0x | no |
| 18 | [`7c957f4b`](https://github.com/tldraw/tldraw/commit/7c957f4b33d2b932e3a4e87858b5575eb7f77561) | docs(releases): update release notes [skip ci] (#11885) | pass | 710/713 | **99.6%** | 3 | 25.5s | 13.5x | no |
| 19 | [`0fadf15a`](https://github.com/tldraw/tldraw/commit/0fadf15ab1fd475fb8e4165e5940c3c6472b5ae2) | fix(tldraw): validate embed hosts and provider URL paths (#11883 | pass | 379/713 | **53.2%** | 334 | 54.7s | 6.3x | no |
| 20 | [`62803c4f`](https://github.com/tldraw/tldraw/commit/62803c4feb5b864fc24a9a801cf6697e44f88add) | perf(editor): reuse path vertices and reduce hit test allocation | pass | 319/713 | **44.7%** | 394 | 66.0s | 5.2x | no |
| 21 | [`0f218c86`](https://github.com/tldraw/tldraw/commit/0f218c86855fb808109bb82cfbc03e1a6eb7e8c5) | AI templates: move to AI SDK 7 and use its reasoning option (#11 | fail | 0/713 | **0.0%** | 713 | 328.1s | 1.0x | yes |
| 22 | [`2806b613`](https://github.com/tldraw/tldraw/commit/2806b61395756a77a1a48b5ac265d17410d837fc) | feat(tldraw): add isAvailable and isEnabled to tool items (#1182 | fail | 360/714 | **50.4%** | 354 | 267.9s | 1.3x | no |
| 23 | [`6e26b22f`](https://github.com/tldraw/tldraw/commit/6e26b22fbf6dec1708e964809fae414f6de7bf44) | feat(grafana): alert when the Codex plugin's boards are refused  | fail | 709/714 | **99.3%** | 5 | 43.7s | 7.9x | no |
| 24 | [`125d4deb`](https://github.com/tldraw/tldraw/commit/125d4deb76a80944beb3c11812aea213fc89344b) | feat(dotcom): record where the headless editor's thumbnails diff | fail | 707/714 | **99.0%** | 7 | 31.8s | 10.8x | no |
| 25 | [`f2591e26`](https://github.com/tldraw/tldraw/commit/f2591e26bbf085398a0c7a4b636666d99c5c08fb) | docs(releases): update release notes [skip ci] (#11899) | pass | 709/714 | **99.3%** | 5 | 38.0s | 9.1x | no |
| 26 | [`ccc171c5`](https://github.com/tldraw/tldraw/commit/ccc171c51abbd7d474ebf5e7e086a7b34e846c9f) | fix(dotcom): enforce the MCP comments rate limit across location | pass | 633/715 | **88.5%** | 82 | 51.6s | 6.7x | no |
| 27 | [`f79a329c`](https://github.com/tldraw/tldraw/commit/f79a329c36d42a78c312c1918b734d890c821dcf) | refactor(arrows): simplify geometry, rendering, and resizing (#1 | pass | 385/715 | **53.8%** | 330 | 80.8s | 4.3x | no |
| 28 | [`6f63b5d0`](https://github.com/tldraw/tldraw/commit/6f63b5d0d96291c6c5c51a61c9442be73024b7f1) | fix(svg): keep pasted styles off the page and correct relative M | fail | 558/715 | **78.0%** | 157 | 61.2s | 5.6x | no |
| 29 | [`ad356ab0`](https://github.com/tldraw/tldraw/commit/ad356ab049d268ffea4c3ee598b40634c5d64a7e) | perf(editor): cache current page bounds incrementally (#11534) | pass | 297/716 | **41.5%** | 419 | 66.0s | 5.2x | no |
| 30 | [`21dd595c`](https://github.com/tldraw/tldraw/commit/21dd595c82d6cb02b994c1fe69e25ab0afdd058d) | test(tldraw): wait for shape renders in the rotation test (#1189 | pass | 711/716 | **99.3%** | 5 | 28.0s | 12.3x | no |
| 31 | [`3fd8ed35`](https://github.com/tldraw/tldraw/commit/3fd8ed357f1671684158da9a98ee67134fea4847) | fix(geo): keep shapes upright when drawing in any direction (#11 | pass | 385/716 | **53.8%** | 331 | 46.4s | 7.4x | no |
| 32 | [`e23e2705`](https://github.com/tldraw/tldraw/commit/e23e2705f19ae32290360e02e54e20cb496dbfa8) | fix(tldraw): keep held tool shortcuts from cancelling a drag (#1 | pass | 654/716 | **91.3%** | 62 | 45.1s | 7.6x | no |
| 33 | [`42c33a97`](https://github.com/tldraw/tldraw/commit/42c33a9735b3e04ec1a9e0dc734ae1390f6712dd) | perf(arrows): share label layout across geometry and rendering ( | pass | 385/716 | **53.8%** | 331 | 53.9s | 6.4x | no |
| 34 | [`4a97b2e5`](https://github.com/tldraw/tldraw/commit/4a97b2e574321cd3cc77101a13a236a7c59559d8) | feat(mcp): option C, order search_boards by updatedAt by default | pass | 692/716 | **96.6%** | 24 | 23.8s | 14.5x | no |
| 35 | [`24daab79`](https://github.com/tldraw/tldraw/commit/24daab794437e4df1e4db98a327df6e51634b168) | fix(libraries): place Browse's group toggles like the panel's se | pass | 712/716 | **99.4%** | 4 | 23.4s | 14.7x | no |
| 36 | [`b2fd7b88`](https://github.com/tldraw/tldraw/commit/b2fd7b88830f06587a91131bf1a00f88142754fc) | feat(libraries): drag shapes and items onto a library in the pan | pass | 661/717 | **92.2%** | 56 | 35.4s | 9.7x | no |
| 37 | [`855c0def`](https://github.com/tldraw/tldraw/commit/855c0def66279dc3ca1994aca8845dea9e1c59fc) | docs(examples): add fill and outline colors and geo stroke width | pass | 711/717 | **99.2%** | 6 | 31.4s | 11.0x | no |
| 38 | [`ad86d0ea`](https://github.com/tldraw/tldraw/commit/ad86d0ea9135bba9a14ae1a31c6c813da12c36ed) | feat(editor): zoom with ctrl + middle-button drag (#11744) | pass | 333/718 | **46.4%** | 385 | 75.8s | 4.5x | no |
| 39 | [`c2edb2ff`](https://github.com/tldraw/tldraw/commit/c2edb2ff733ae96f98d10ee8d0d178d898bbe810) | docs(examples): use three color inputs for geo shapes in the fil | pass | 715/718 | **99.6%** | 3 | 27.6s | 12.5x | no |
| 40 | [`095c92ed`](https://github.com/tldraw/tldraw/commit/095c92ed65166f8612b03958cc85afb59b9c2b83) | feat(analytics): report the landing referrer's hostname to Commo | pass | 709/718 | **98.7%** | 9 | 23.9s | 14.4x | no |
| 41 | [`2dd9d195`](https://github.com/tldraw/tldraw/commit/2dd9d1955258f51f56e9f8632699f7c473e763b0) | ci: one-off workflow to copy dotcom staging secrets to tldraw-in | pass | 715/718 | **99.6%** | 3 | 18.7s | 18.5x | no |
| 42 | [`e51ff980`](https://github.com/tldraw/tldraw/commit/e51ff9807f92406b208234311eaa6ff479ecacc7) | chore(examples): set Vercel framework and Node version in repo c | pass | 0/718 | **0.0%** | 718 | 488.3s | 0.7x | yes |
| 43 | [`eace0da3`](https://github.com/tldraw/tldraw/commit/eace0da379db608346696788b211f9a759a7d8c3) | test(libraries): keep the panel tests on a desktop viewport (#11 | pass | 714/718 | **99.4%** | 4 | 102.0s | 3.4x | no |
| 44 | [`ddf91f82`](https://github.com/tldraw/tldraw/commit/ddf91f822aca7416997bb7d6b44f0176abe884cc) | fix(sync): send unsent changes on pagehide, tab hide and close ( | pass | 683/718 | **95.1%** | 35 | 146.5s | 2.4x | no |
| 45 | [`50b1d141`](https://github.com/tldraw/tldraw/commit/50b1d14180da56e3a6b9c1b24d2f1179ca98955b) | ci: one-off workflow to copy the remaining service secrets to tl | pass | 715/718 | **99.6%** | 3 | 28.2s | 12.2x | no |
| 46 | [`10c7b62e`](https://github.com/tldraw/tldraw/commit/10c7b62ebb1070c6ee24d493451c703d6bfc9490) | feat(editor): add registerPermissionHandler and can (#11844) | pass | 253/721 | **35.1%** | 468 | 368.2s | 0.9x | no |
| 47 | [`56d6c6dd`](https://github.com/tldraw/tldraw/commit/56d6c6dd78396a35c4b02afb46c43d54aaa0225d) | ci: remove one-off workflow that copied service secrets to tldra | pass | 718/721 | **99.6%** | 3 | 32.6s | 10.6x | no |
| 48 | [`61a3cc29`](https://github.com/tldraw/tldraw/commit/61a3cc29c08f168906db66a44edfaa6ac09d5b45) | chore: remove prettier leftovers (#11938) | pass | 718/721 | **99.6%** | 3 | 23.8s | 14.5x | no |
| 49 | [`7d3429e6`](https://github.com/tldraw/tldraw/commit/7d3429e64235b5db7a59f9a29065875770672c76) | fix(worker-shared): allow VS Code webview origins for the MCP ap | pass | 690/721 | **95.7%** | 31 | 129.6s | 2.7x | no |
| 50 | [`4ef85f27`](https://github.com/tldraw/tldraw/commit/4ef85f2787670b6eaaf5e4f94786dac1bac9bd93) | docs(releases): update release notes [skip ci] (#11943) | pass | 718/721 | **99.6%** | 3 | 25.6s | 13.4x | no |
