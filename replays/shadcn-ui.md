# shadcn-ui/ui (50 Real Consecutive PRs)

Upstream: https://github.com/shadcn-ui/ui  
Base commit: `1a400b50` (115 test units, full baseline: `283.3s`)

## Highlighted Terminal Replays

### PR #42: `ed5d2da3` (98.3% skipped)

Commit: [ed5d2da3](https://github.com/shadcn-ui/ui/commit/ed5d2da3744dd9f77d1a896f94467fb1a31a4af3) fix(ui-sdk): render SelectItem children that aren't a string (#13045)

```text
$ git checkout -b pr-42 ed5d2da3
$ land merge pr-42 --onto main
landed:  pr-42
tests:   113 carried, 2 ran / 115 total (98.3% skipped)
wall:    14.1s (full suite baseline: 283.3s, 20.0x faster)
```

### PR #44: `1ce6afd3` (98.3% skipped)

Commit: [1ce6afd3](https://github.com/shadcn-ui/ui/commit/1ce6afd323885eb1844bf4812f1555ca9dba01fc) fix(ui-sdk): let a field child keep its own width (#13044)

```text
$ git checkout -b pr-44 1ce6afd3
$ land merge pr-44 --onto main
landed:  pr-44
tests:   113 carried, 2 ran / 115 total (98.3% skipped)
wall:    14.4s (full suite baseline: 283.3s, 19.7x faster)
```

### PR #43: `49ed7f42` (98.3% skipped)

Commit: [49ed7f42](https://github.com/shadcn-ui/ui/commit/49ed7f424c66e13f7e763ea462beaa91f40c39e5) fix(ui-sdk): hide sidebar menu button tooltips while expanded (#13049)

```text
$ git checkout -b pr-43 49ed7f42
$ land merge pr-43 --onto main
landed:  pr-43
tests:   113 carried, 2 ran / 115 total (98.3% skipped)
wall:    16.0s (full suite baseline: 283.3s, 17.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`2e26c7b1`](https://github.com/shadcn-ui/ui/commit/2e26c7b1dfe9b67f2fc8dd6eefdc6d85202138b1) | fix(v4): pin ai to 7.0.0-canary.159 (#12907) | pass | 37/115 | **32.2%** | 78 | 249.5s | 1.1x | yes |
| 2 | [`d35b36a3`](https://github.com/shadcn-ui/ui/commit/d35b36a3372fbea6da3efd33167813bf29491f07) | feat(registry): add community registries (#12914) | pass | 113/115 | **98.3%** | 2 | 79.2s | 3.6x | no |
| 3 | [`05e73464`](https://github.com/shadcn-ui/ui/commit/05e734641b76aec67a1bed32b0ef9fee28a02047) | feat: add UI SDK as a base (#12942) | pass | 10/115 | **8.7%** | 105 | 293.5s | 1.0x | yes |
| 4 | [`70f5a2d7`](https://github.com/shadcn-ui/ui/commit/70f5a2d7de97b6ecaa73e3450cfb16ca67cb39dc) | chore(release): version packages (#12943) | pass | 3/115 | **2.6%** | 112 | 284.9s | 1.0x | yes |
| 5 | [`f4f76b73`](https://github.com/shadcn-ui/ui/commit/f4f76b7312791a89155f562e0ee0670cf7017221) | feat(create): make rhea the default style (#12945) | pass | 113/115 | **98.3%** | 2 | 36.2s | 7.8x | no |
| 6 | [`78502826`](https://github.com/shadcn-ui/ui/commit/785028269797bb650d76465df23536869651bf3b) | feat(create): add copy prompt to new project dialog (#12947) | pass | 113/115 | **98.3%** | 2 | 17.2s | 16.5x | no |
| 7 | [`6d83e152`](https://github.com/shadcn-ui/ui/commit/6d83e152aab22f1dd7b39e7be82f2243a94943c2) | feat(registry): add and update community registries (#12946) | pass | 113/115 | **98.3%** | 2 | 123.8s | 2.3x | no |
| 8 | [`40574533`](https://github.com/shadcn-ui/ui/commit/4057453399be6b9737a1645da46a78acc415c93a) | fix(create): size UI SDK wordmark in mobile base picker (#12957) | pass | 113/115 | **98.3%** | 2 | 25.6s | 11.1x | no |
| 9 | [`a0873ec1`](https://github.com/shadcn-ui/ui/commit/a0873ec15c50ff20e7c207dd1d8b0e8abb834456) | chore(deps): bump the deps group across 1 directory with 8 updat | pass | 113/115 | **98.3%** | 2 | 17.8s | 15.9x | yes |
| 10 | [`7e4fdc6f`](https://github.com/shadcn-ui/ui/commit/7e4fdc6fd6b2113d0585fa22bfb0759abb446846) | chore(deps-dev): bump the deps group across 1 directory with 7 u | pass | 37/115 | **32.2%** | 78 | 114.1s | 2.5x | yes |
| 11 | [`112477f3`](https://github.com/shadcn-ui/ui/commit/112477f35ab536e07cea4524cd3c6a69b284e77c) | chore(deps-dev): bump the deps group across 1 directory with 7 u | pass | 113/115 | **98.3%** | 2 | 21.1s | 13.4x | yes |
| 12 | [`bc0ec3fd`](https://github.com/shadcn-ui/ui/commit/bc0ec3fde6b97dc544f532d70f348a4870faf6bb) | chore(deps): bump the deps group across 1 directory with 11 upda | pass | 113/115 | **98.3%** | 2 | 15.9s | 17.8x | yes |
| 13 | [`13eb7dc7`](https://github.com/shadcn-ui/ui/commit/13eb7dc7f3775a8cad45aaea16d94ec10f11b6e5) | chore(deps): bump the deps group across 1 directory with 11 upda | pass | 113/115 | **98.3%** | 2 | 17.5s | 16.2x | yes |
| 14 | [`3f3e2bed`](https://github.com/shadcn-ui/ui/commit/3f3e2bed67654eae6fc0e682ca7c2449f1ecf4cb) | chore(deps): bump the deps group across 1 directory with 7 updat | pass | 37/115 | **32.2%** | 78 | 136.5s | 2.1x | yes |
| 15 | [`ac12f0ff`](https://github.com/shadcn-ui/ui/commit/ac12f0ffa087d25c0a68bc808904e967fbc3d1da) | chore(deps): bump morgan in /templates/react-router-monorepo (#1 | pass | 113/115 | **98.3%** | 2 | 143.3s | 2.0x | yes |
| 16 | [`875a749b`](https://github.com/shadcn-ui/ui/commit/875a749b68cbba2e94d2c798b4b43bfa0412f50f) | chore(deps): bump ws from 8.21.0 to 8.23.1 in /templates/start-m | pass | 113/115 | **98.3%** | 2 | 14.9s | 19.0x | yes |
| 17 | [`3c134ea6`](https://github.com/shadcn-ui/ui/commit/3c134ea64aaddf7289c0085f0d2e54c91b781326) | chore(deps): bump js-yaml in /templates/start-monorepo (#12852) | pass | 113/115 | **98.3%** | 2 | 15.7s | 18.1x | yes |
| 18 | [`fb51a86b`](https://github.com/shadcn-ui/ui/commit/fb51a86b3741a6eb0e49d994391a0d9293897a85) | chore(deps): bump cross-spawn in /templates/next-monorepo (#1293 | pass | 113/115 | **98.3%** | 2 | 16.9s | 16.8x | yes |
| 19 | [`5d2c7f1d`](https://github.com/shadcn-ui/ui/commit/5d2c7f1d98d6d83cf1c667a2a615ebfbb330ec3b) | chore(deps): bump cross-spawn in /templates/astro-monorepo (#129 | pass | 113/115 | **98.3%** | 2 | 59.3s | 4.8x | yes |
| 20 | [`c8c34f8d`](https://github.com/shadcn-ui/ui/commit/c8c34f8d48725d56922713dfb85554a4a973303b) | chore(deps): bump cross-spawn in /templates/start-monorepo (#129 | pass | 113/115 | **98.3%** | 2 | 16.0s | 17.7x | yes |
| 21 | [`68bf2ffd`](https://github.com/shadcn-ui/ui/commit/68bf2ffd666780a2d6d2380ebf7ae5e02e176beb) | chore(deps): bump baseline-browser-mapping in /templates/astro-m | pass | 113/115 | **98.3%** | 2 | 14.8s | 19.2x | yes |
| 22 | [`3f034932`](https://github.com/shadcn-ui/ui/commit/3f0349323ec9ac5ea334ace69f7bf3e25d7da858) | chore(deps): bump cross-spawn in /templates/vite-monorepo (#1293 | pass | 113/115 | **98.3%** | 2 | 14.3s | 19.8x | yes |
| 23 | [`b57149e9`](https://github.com/shadcn-ui/ui/commit/b57149e99016e99c1e47d5a1016c18e367b2044d) | chore(deps): bump cross-spawn in /templates/react-router-monorep | pass | 113/115 | **98.3%** | 2 | 37.6s | 7.5x | yes |
| 24 | [`be13e8ac`](https://github.com/shadcn-ui/ui/commit/be13e8ac595d37f67317abf972b17ed979adf0e3) | chore(deps): bump baseline-browser-mapping in /templates/start-m | pass | 113/115 | **98.3%** | 2 | 23.0s | 12.3x | yes |
| 25 | [`9c96bbc1`](https://github.com/shadcn-ui/ui/commit/9c96bbc1bbcc076aa14f7cf55af1da479220f8bf) | chore(deps): bump baseline-browser-mapping in /templates/vite-mo | pass | 113/115 | **98.3%** | 2 | 16.2s | 17.4x | yes |
| 26 | [`40533c6e`](https://github.com/shadcn-ui/ui/commit/40533c6e7f8547f2afda01ad18beee3399964d03) | fix(registry): rewrite imports for non-src alias roots (#12964) | pass | 34/115 | **29.6%** | 81 | 101.3s | 2.8x | no |
| 27 | [`a3ba5d44`](https://github.com/shadcn-ui/ui/commit/a3ba5d44947e53034ac124f728e20b3b5b20e53f) | chore(release): version packages (#12965) | pass | 3/115 | **2.6%** | 112 | 297.7s | 1.0x | yes |
| 28 | [`f171c8ff`](https://github.com/shadcn-ui/ui/commit/f171c8ffcd10316e1133fc176d5c67cbe862c03c) | fix(ui-sdk): hold dialog exit animation to stop close flash (#12 | pass | 113/115 | **98.3%** | 2 | 26.7s | 10.6x | no |
| 29 | [`f2d2f686`](https://github.com/shadcn-ui/ui/commit/f2d2f6867848dae765ae95c6e8543136357f4f14) | chore(deps-dev): bump esbuild from 0.27.7 to 0.28.1 (#12962) | pass | 0/115 | **0.0%** | 115 | 330.1s | 0.9x | yes |
| 30 | [`3326b2ba`](https://github.com/shadcn-ui/ui/commit/3326b2ba3e6ba1f6aeaf0406853b9c7931040986) | chore(deps): bump browserslist in /templates/vite-monorepo (#129 | pass | 113/115 | **98.3%** | 2 | 20.2s | 14.0x | yes |
| 31 | [`2882e601`](https://github.com/shadcn-ui/ui/commit/2882e60103163470c1d7fe602a27e21a24633517) | chore(deps): bump browserslist in /templates/start-monorepo (#12 | pass | 113/115 | **98.3%** | 2 | 14.5s | 19.5x | yes |
| 32 | [`4d24aeb8`](https://github.com/shadcn-ui/ui/commit/4d24aeb8a9dac07c559896e45afada3e3209ad8e) | chore(deps): bump browserslist in /templates/astro-monorepo (#12 | pass | 113/115 | **98.3%** | 2 | 103.0s | 2.8x | yes |
| 33 | [`0217552f`](https://github.com/shadcn-ui/ui/commit/0217552f676df3b33e9cd59b7fcfde8365e9aa69) | chore(deps): bump minimatch in /templates/next-monorepo (#12999) | pass | 113/115 | **98.3%** | 2 | 22.3s | 12.7x | yes |
| 34 | [`553dd72e`](https://github.com/shadcn-ui/ui/commit/553dd72ed4aea5cb66c29d5e689e6f646f24b875) | chore(deps): bump minimatch in /templates/react-router-monorepo  | pass | 113/115 | **98.3%** | 2 | 17.9s | 15.8x | yes |
| 35 | [`f0ad1a73`](https://github.com/shadcn-ui/ui/commit/f0ad1a73d04296fef762d55e3ae91ac07c5c7cc8) | chore(deps): bump minimatch in /templates/vite-monorepo (#13001) | pass | 113/115 | **98.3%** | 2 | 21.5s | 13.2x | yes |
| 36 | [`28ec0d7a`](https://github.com/shadcn-ui/ui/commit/28ec0d7ad085fac9a03605318684cc8faa29917b) | chore(deps): bump minimatch in /templates/astro-monorepo (#13002 | pass | 113/115 | **98.3%** | 2 | 17.9s | 15.9x | yes |
| 37 | [`e4734c7c`](https://github.com/shadcn-ui/ui/commit/e4734c7c1a09272e5fad0713cee2b35979eedad4) | chore(deps): bump the deps group across 1 directory with 7 updat | pass | 37/115 | **32.2%** | 78 | 100.8s | 2.8x | yes |
| 38 | [`7035092d`](https://github.com/shadcn-ui/ui/commit/7035092dbb4fd337606d4efefa864f5a1170f72a) | feat(registry): add community registries (#12988) | pass | 113/115 | **98.3%** | 2 | 112.3s | 2.5x | no |
| 39 | [`cd8edec1`](https://github.com/shadcn-ui/ui/commit/cd8edec12aabbc15df84518b907669f574479547) | fix(ui-sdk): let DrawerContent className cap top and bottom draw | pass | 113/115 | **98.3%** | 2 | 52.2s | 5.4x | no |
| 40 | [`c179d03b`](https://github.com/shadcn-ui/ui/commit/c179d03bfdb09b3f8e10eb502b359b0a4eb1e512) | fix(ui-sdk): collapse CommandEmpty padding while the list has re | pass | 113/115 | **98.3%** | 2 | 113.7s | 2.5x | no |
| 41 | [`303451ba`](https://github.com/shadcn-ui/ui/commit/303451ba59e030ac8b8cd387bedad616b0147daf) | fix(ui-sdk): drop combobox chip end padding beside the remove bu | pass | 113/115 | **98.3%** | 2 | 16.9s | 16.7x | no |
| 42 | [`ed5d2da3`](https://github.com/shadcn-ui/ui/commit/ed5d2da3744dd9f77d1a896f94467fb1a31a4af3) | fix(ui-sdk): render SelectItem children that aren't a string (#1 | pass | 113/115 | **98.3%** | 2 | 14.1s | 20.0x | no |
| 43 | [`49ed7f42`](https://github.com/shadcn-ui/ui/commit/49ed7f424c66e13f7e763ea462beaa91f40c39e5) | fix(ui-sdk): hide sidebar menu button tooltips while expanded (# | pass | 113/115 | **98.3%** | 2 | 16.0s | 17.7x | no |
| 44 | [`1ce6afd3`](https://github.com/shadcn-ui/ui/commit/1ce6afd323885eb1844bf4812f1555ca9dba01fc) | fix(ui-sdk): let a field child keep its own width (#13044) | pass | 113/115 | **98.3%** | 2 | 14.4s | 19.7x | no |
| 45 | [`d2c808f1`](https://github.com/shadcn-ui/ui/commit/d2c808f158f93627b651b23d772584f8c919af21) | fix(ui-sdk): show every slider thumb and keep thumbs inside the  | pass | 37/115 | **32.2%** | 78 | 627.7s | 0.5x | yes |
| 46 | [`db0811db`](https://github.com/shadcn-ui/ui/commit/db0811dbe099233011f2329ecbf66bc75698616e) | fix(ui-sdk): keep addon popups from restyling InputGroup or taki | pass | 113/115 | **98.3%** | 2 | 26.5s | 10.7x | no |
| 47 | [`cf3d096f`](https://github.com/shadcn-ui/ui/commit/cf3d096f1426fbafbea9c0564eacb9cd1800c98c) | fix(ui-sdk): align carousel slides after a page turn (#13048) | pass | 113/115 | **98.3%** | 2 | 37.4s | 7.6x | no |
| 48 | [`eb67e232`](https://github.com/shadcn-ui/ui/commit/eb67e232108e581650e3e6c37df42ee346018cb8) | fix(ui-sdk): let the combobox list scroll when it's longer than  | pass | 113/115 | **98.3%** | 2 | 59.0s | 4.8x | no |
| 49 | [`d41934ad`](https://github.com/shadcn-ui/ui/commit/d41934ad4bea605d43d1310219c664b6dbbc2e4b) | fix(ui-sdk): keep the select list from sliding in on its first o | pass | 113/115 | **98.3%** | 2 | 43.7s | 6.5x | no |
| 50 | [`c666d3cf`](https://github.com/shadcn-ui/ui/commit/c666d3cf934de461faf5ebfb24717cf06ab3bbd5) | fix(ui-sdk): stop Tooltip and Popover blinking as they open and  | pass | 113/115 | **98.3%** | 2 | 17.9s | 15.8x | no |
