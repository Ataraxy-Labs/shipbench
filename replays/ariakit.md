# ariakit/ariakit (50 Real Consecutive PRs)

Upstream: https://github.com/ariakit/ariakit  
Base commit: `3fe0921b` (442 test units, full baseline: `233.8s`)

## Highlighted Terminal Replays

### PR #38: `f440131d` (99.8% skipped)

Commit: [f440131d](https://github.com/ariakit/ariakit/commit/f440131d7355fe6f5835c4574aeb7b3b90603c80) Remove the last whole-subtree :has() rules from Ariakit UI (#8818)

```text
$ git checkout -b pr-38 f440131d
$ land merge pr-38 --onto main
landed:  pr-38
tests:   443 carried, 1 ran / 444 total (99.8% skipped)
wall:    11.4s (full suite baseline: 233.8s, 20.5x faster)
```

### PR #43: `d4eb2cb7` (99.8% skipped)

Commit: [d4eb2cb7](https://github.com/ariakit/ariakit/commit/d4eb2cb72c3c067ca7e94ed50509bcc0bb05a6dc) Wait for preview cards before the site navigation restyle test (#8822)

```text
$ git checkout -b pr-43 d4eb2cb7
$ land merge pr-43 --onto main
landed:  pr-43
tests:   443 carried, 1 ran / 444 total (99.8% skipped)
wall:    15.7s (full suite baseline: 233.8s, 14.9x faster)
```

### PR #21: `ab922754` (99.8% skipped)

Commit: [ab922754](https://github.com/ariakit/ariakit/commit/ab92275405e0fa25f98e3a81fafeb9ae6ef508df) Count the gallery columns without :has() on the shell sidebars (#8798)

```text
$ git checkout -b pr-21 ab922754
$ land merge pr-21 --onto main
landed:  pr-21
tests:   443 carried, 1 ran / 444 total (99.8% skipped)
wall:    16.1s (full suite baseline: 233.8s, 14.6x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`4f22324a`](https://github.com/ariakit/ariakit/commit/4f22324a3ab377d7fd563daa340f54c502752049) | Update dependency vite to v8.4.2 (#8778) | pass | 0/442 | **0.0%** | 442 | 224.5s | 1.0x | yes |
| 2 | [`641b3cae`](https://github.com/ariakit/ariakit/commit/641b3cae30ba1b6a07553164dd62cd921c0c99a2) | Remove obsolete peerDependencyRules from pnpm workspace (#8779) | pass | 0/442 | **0.0%** | 442 | 7.7s | 30.3x | yes |
| 3 | [`78103b1c`](https://github.com/ariakit/ariakit/commit/78103b1ca286c7beec681e8a128d4a0e4470d112) | Update dependency glob to v15.0.3 (#8780) | pass | 0/442 | **0.0%** | 442 | 244.0s | 1.0x | yes |
| 4 | [`4ad05bc0`](https://github.com/ariakit/ariakit/commit/4ad05bc0a00ee4da3202b0d547445817b8871dcb) | Use square page shell corners and the option radius for nav rows | pass | 414/442 | **93.7%** | 28 | 149.8s | 1.6x | no |
| 5 | [`443101f5`](https://github.com/ariakit/ariakit/commit/443101f5ac63216868ecd93910b93cf714b46eb5) | Update dependency stripe to v23.3.0 (#8781) | pass | 0/442 | **0.0%** | 442 | 266.7s | 0.9x | yes |
| 6 | [`d97e549e`](https://github.com/ariakit/ariakit/commit/d97e549e7bce697e40bf6e5d33af28991b0c89bd) | Update dependency wrangler to v4.172.0 (#8783) | pass | 0/442 | **0.0%** | 442 | 336.4s | 0.7x | yes |
| 7 | [`2b2c17ca`](https://github.com/ariakit/ariakit/commit/2b2c17ca605566edc4d6b1fb4908218e1b6cd1ee) | Update dependency @tanstack/react-query to v5.108.7 (#8775) | pass | 0/442 | **0.0%** | 442 | 222.2s | 1.1x | yes |
| 8 | [`289bfaf7`](https://github.com/ariakit/ariakit/commit/289bfaf7f47dc371968f6a710be56dc0c007c476) | Keep the radius of top-level frames at any frame margin (#8784) | pass | 0/442 | **0.0%** | 442 | 76.5s | 3.1x | no |
| 9 | [`3a4ec467`](https://github.com/ariakit/ariakit/commit/3a4ec467f1f212a5e1a76980c123b02f6212b1b6) | Update dependency wrangler to v4.172.1 (#8785) | pass | 0/442 | **0.0%** | 442 | 226.5s | 1.0x | yes |
| 10 | [`d8341b88`](https://github.com/ariakit/ariakit/commit/d8341b8823d5f196f64a1b31b4234e4cd6b2645d) | Add ak-frame-inner to set a frame radius from its items (#8786) | pass | 0/442 | **0.0%** | 442 | 263.6s | 0.9x | no |
| 11 | [`93a00656`](https://github.com/ariakit/ariakit/commit/93a006561387a7b33964cedd799b411de16bb808) | Keep inline examples from stalling sidebar toggles in Chrome (#8 | pass | 0/442 | **0.0%** | 442 | 247.7s | 0.9x | no |
| 12 | [`16e699e6`](https://github.com/ariakit/ariakit/commit/16e699e6581830ec5d99b692670a0d0d2a99800b) | Add FloatingFrame with the look of a popover (#8789) | pass | 0/442 | **0.0%** | 442 | 204.8s | 1.1x | yes |
| 13 | [`94807dba`](https://github.com/ariakit/ariakit/commit/94807dbad5ce1e0c285597bc909e9d3dde36d3fe) | Add $selectedInvert and $selectedLayer for pressed toggle button | pass | 0/444 | **0.0%** | 444 | 163.1s | 1.4x | no |
| 14 | [`774d8368`](https://github.com/ariakit/ariakit/commit/774d83683ad04dc398fc7dd061cbd784e192f83d) | Wait for the article to settle in the gallery tiles test (#8793) | pass | 443/444 | **99.8%** | 1 | 55.2s | 4.2x | no |
| 15 | [`b42667bf`](https://github.com/ariakit/ariakit/commit/b42667bfee08f4a7f17564abefcec51a733785b2) | Check sidebar folds without a layout time limit (#8792) | pass | 0/444 | **0.0%** | 444 | 210.4s | 1.1x | no |
| 16 | [`a451789b`](https://github.com/ariakit/ariakit/commit/a451789bf45e2351a206cd5a5fce0c4b44c91346) | Keep inline examples from stalling the first layout in Chrome (# | pass | 443/444 | **99.8%** | 1 | 17.7s | 13.2x | no |
| 17 | [`822dfa74`](https://github.com/ariakit/ariakit/commit/822dfa74395dc199e402f86267829b670f8c0cea) | Stop filled selected controls in a group from growing in forced  | pass | 271/444 | **61.0%** | 173 | 135.6s | 1.7x | no |
| 18 | [`df4805df`](https://github.com/ariakit/ariakit/commit/df4805dfca30fe64f323818b8d582779ea50a3a7) | Remove leftovers of the stacked merge of #8791 and #8792 (#8796) | pass | 443/444 | **99.8%** | 1 | 22.0s | 10.6x | no |
| 19 | [`8874c5af`](https://github.com/ariakit/ariakit/commit/8874c5afcc535fb90315b1fdd0c21585718ddd5d) | Update dependency react-router to v8.5.4 (#8797) | pass | 0/444 | **0.0%** | 444 | 292.4s | 0.8x | yes |
| 20 | [`b6bf9140`](https://github.com/ariakit/ariakit/commit/b6bf91400f09c9514a0379804e1634ad47026e15) | Render three gallery examples inline again (#8788) | pass | 443/444 | **99.8%** | 1 | 16.8s | 14.0x | no |
| 21 | [`ab922754`](https://github.com/ariakit/ariakit/commit/ab92275405e0fa25f98e3a81fafeb9ae6ef508df) | Count the gallery columns without :has() on the shell sidebars ( | pass | 443/444 | **99.8%** | 1 | 16.1s | 14.6x | no |
| 22 | [`cb1d5727`](https://github.com/ariakit/ariakit/commit/cb1d5727a98bd30829fded8d1e37059debd21312) | Update pnpm to v12.29.0 (#8799) | pass | 0/444 | **0.0%** | 444 | 338.6s | 0.7x | yes |
| 23 | [`7b21f8c1`](https://github.com/ariakit/ariakit/commit/7b21f8c10551b8f941109de388b05b7c226cb2e1) | Add a perf case for the settings dialog (#8803) | pass | 0/444 | **0.0%** | 444 | 180.1s | 1.3x | no |
| 24 | [`3acaeaeb`](https://github.com/ariakit/ariakit/commit/3acaeaeb72366edb87966564bfe5b3f00d5ae4ac) | Update dependency @types/node to v24.19.5 (#8806) | pass | 0/444 | **0.0%** | 444 | 227.7s | 1.0x | yes |
| 25 | [`b5cf5ad9`](https://github.com/ariakit/ariakit/commit/b5cf5ad95e8e73e86adafa800a07f49294a4cdf0) | Wait for WebKit to apply the scroll lock in the dialog-4345 test | pass | 443/444 | **99.8%** | 1 | 17.5s | 13.3x | no |
| 26 | [`5c393850`](https://github.com/ariakit/ariakit/commit/5c393850a866b606660a68d5e9c1b89bbebfe533) | Test Escape outside a non-modal dialog in the dialog-5179 captur | pass | 442/444 | **99.5%** | 2 | 140.4s | 1.7x | no |
| 27 | [`2631db03`](https://github.com/ariakit/ariakit/commit/2631db03b9593123fab2e76712b3a8a63b6cd9d8) | Keep preview frames at their size during sidebar folds (#8802) | pass | 0/444 | **0.0%** | 444 | 143.0s | 1.6x | no |
| 28 | [`c4c559ed`](https://github.com/ariakit/ariakit/commit/c4c559ededc7a335e7de2b881e3f6cbd8e46a559) | Make closing content inert after the first frame (#8804) | pass | 0/444 | **0.0%** | 444 | 133.6s | 1.8x | no |
| 29 | [`b5aa5e13`](https://github.com/ariakit/ariakit/commit/b5aa5e1398d32c167e7f2a65a4cf686be0af6ce0) | Update dependency chokidar to v6.0.1 (#8809) | pass | 0/444 | **0.0%** | 444 | 426.6s | 0.5x | yes |
| 30 | [`efafa64b`](https://github.com/ariakit/ariakit/commit/efafa64be213d283ecc0cc6220a2c97b9851ae5b) | Update astro (#8805) | pass | 0/444 | **0.0%** | 444 | 226.4s | 1.0x | yes |
| 31 | [`53d3fe81`](https://github.com/ariakit/ariakit/commit/53d3fe81d835657537b92a7f897e34869b9610c5) | Stop a closing shell sidebar from restyling its whole panel (#88 | pass | 420/444 | **94.6%** | 24 | 33.3s | 7.0x | no |
| 32 | [`11e6b7c6`](https://github.com/ariakit/ariakit/commit/11e6b7c6a9454eb9f31a608c98401e22f99cebe4) | Take closed content off the page as soon as Ariakit hides it (#8 | pass | 0/444 | **0.0%** | 444 | 66.5s | 3.5x | no |
| 33 | [`5bdeb420`](https://github.com/ariakit/ariakit/commit/5bdeb42079f01f9ceea3dcdf333603a258b41f86) | Update dependency jsdom to v31.1.0 (#8810) | pass | 0/444 | **0.0%** | 444 | 369.5s | 0.6x | yes |
| 34 | [`8522c04d`](https://github.com/ariakit/ariakit/commit/8522c04d91129ddaddaf40ab0641e01c07fb16bb) | Update dependency rolldown to v1.5.0 (#8811) | pass | 0/444 | **0.0%** | 444 | 228.6s | 1.0x | yes |
| 35 | [`19fa5c69`](https://github.com/ariakit/ariakit/commit/19fa5c6921be4ab827fb43046046046b8e1cd1b3) | Update dependency rolldown-plugin-dts to v0.31.0 (#8812) | pass | 0/444 | **0.0%** | 444 | 164.8s | 1.4x | yes |
| 36 | [`edac10d0`](https://github.com/ariakit/ariakit/commit/edac10d0506462a7b80721bae87a25e2669d800e) | Update dependency wrangler to v4.173.1 (#8813) | pass | 0/444 | **0.0%** | 444 | 285.5s | 0.8x | yes |
| 37 | [`8fb81cd4`](https://github.com/ariakit/ariakit/commit/8fb81cd4dd07387efb89bdbd9a33780528c4e653) | Reduce table of contents restyles when the current link moves (# | pass | 418/444 | **94.1%** | 26 | 28.3s | 8.3x | no |
| 38 | [`f440131d`](https://github.com/ariakit/ariakit/commit/f440131d7355fe6f5835c4574aeb7b3b90603c80) | Remove the last whole-subtree :has() rules from Ariakit UI (#881 | pass | 443/444 | **99.8%** | 1 | 11.4s | 20.5x | no |
| 39 | [`1714680f`](https://github.com/ariakit/ariakit/commit/1714680ffa52f3809f00f006c9cc5d59228641ba) | Reduce table of contents restyles from marked parent links (#881 | pass | 436/444 | **98.2%** | 8 | 16.7s | 14.0x | no |
| 40 | [`3082ebfc`](https://github.com/ariakit/ariakit/commit/3082ebfc36d79f35dc8a2417de264b33fb480eae) | Update Playwright to v1.66.0 (#8817) | pass | 0/444 | **0.0%** | 444 | 239.6s | 1.0x | yes |
| 41 | [`2de31265`](https://github.com/ariakit/ariakit/commit/2de31265e570adbe71b4835801b48cc2623f6269) | Remove the Chromium restyle fallback from style tests (#8820) | pass | 443/444 | **99.8%** | 1 | 17.8s | 13.1x | no |
| 42 | [`a92cc110`](https://github.com/ariakit/ariakit/commit/a92cc110f64b3a71309524c3f84db63805ce5906) | Reduce WebKit restyles from shell sidebar toggles (#8821) | pass | 442/444 | **99.5%** | 2 | 16.7s | 14.0x | no |
| 43 | [`d4eb2cb7`](https://github.com/ariakit/ariakit/commit/d4eb2cb72c3c067ca7e94ed50509bcc0bb05a6dc) | Wait for preview cards before the site navigation restyle test ( | pass | 443/444 | **99.8%** | 1 | 15.7s | 14.9x | no |
| 44 | [`737d0937`](https://github.com/ariakit/ariakit/commit/737d0937181033d80878c2e1a2eb7989e5faf52d) | Update dependency jsdom to v31.2.0 (#8823) | pass | 0/444 | **0.0%** | 444 | 328.3s | 0.7x | yes |
| 45 | [`c7702f58`](https://github.com/ariakit/ariakit/commit/c7702f58e24da9662e3efeda84269ea3512a4d0c) | Reduce WebKit restyles from navigation toggles on gallery pages  | pass | 0/444 | **0.0%** | 444 | 201.5s | 1.2x | no |
| 46 | [`5d76c3aa`](https://github.com/ariakit/ariakit/commit/5d76c3aa096fbd0fe389542212cb5e0fec2be0ba) | Reduce the style cost of ak-layer offsets, pushes, and contrast  | pass | 0/444 | **0.0%** | 444 | 73.0s | 3.2x | no |
| 47 | [`ba569d57`](https://github.com/ariakit/ariakit/commit/ba569d57426b10f5b131d1441c27490e15122b42) | Update dependency lucide-react to v1.90.0 (#8827) | pass | 0/444 | **0.0%** | 444 | 249.7s | 0.9x | yes |
| 48 | [`2cd22ce5`](https://github.com/ariakit/ariakit/commit/2cd22ce5323b5d6122272ce299a26d5ac6da2d39) | Update dependency @opennextjs/cloudflare to v1.21.0 (#8828) | pass | 0/444 | **0.0%** | 444 | 237.1s | 1.0x | yes |
| 49 | [`6f8bc881`](https://github.com/ariakit/ariakit/commit/6f8bc881686e128d6da82b8a01490e5cc4a48b86) | Update dependency astro to v7.5.1 (#8829) | pass | 0/444 | **0.0%** | 444 | 238.0s | 1.0x | yes |
| 50 | [`5876d60d`](https://github.com/ariakit/ariakit/commit/5876d60d284700a547ae0589792be1cf1a49438c) | Reduce the style cost of ak-state offsets and pushes (#8831) | pass | 443/444 | **99.8%** | 1 | 27.3s | 8.6x | no |
