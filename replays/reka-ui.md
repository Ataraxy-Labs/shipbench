# unovue/reka-ui (50 Real Consecutive PRs)

Upstream: https://github.com/unovue/reka-ui  
Base commit: `19df40fb` (258 test units, full baseline: `561.6s`)

## Highlighted Terminal Replays

### PR #24: `5ee5cc77` (94.6% skipped)

Commit: [5ee5cc77](https://github.com/unovue/reka-ui/commit/5ee5cc77cda198ccd350f6d49f33a2ce7a5b5495) fix(docs): preserve undefined in event payload types (#3560)

```text
$ git checkout -b pr-24 5ee5cc77
$ land merge pr-24 --onto main
landed:  pr-24
tests:   245 carried, 14 ran / 259 total (94.6% skipped)
wall:    12.2s (full suite baseline: 561.6s, 45.9x faster)
```

### PR #23: `af29d185` (94.6% skipped)

Commit: [af29d185](https://github.com/unovue/reka-ui/commit/af29d1857ed27dbd840214c38b41226f87d63c21) fix(docs): include imported example packages in sandbox exports (#3573)

```text
$ git checkout -b pr-23 af29d185
$ land merge pr-23 --onto main
landed:  pr-23
tests:   245 carried, 14 ran / 259 total (94.6% skipped)
wall:    12.7s (full suite baseline: 561.6s, 44.4x faster)
```

### PR #25: `ff49232f` (94.6% skipped)

Commit: [ff49232f](https://github.com/unovue/reka-ui/commit/ff49232f81148c766358a0645a765437696b457b) docs(showcase): reword the Knovum entry and use the showcase image (#3543)

```text
$ git checkout -b pr-25 ff49232f
$ land merge pr-25 --onto main
landed:  pr-25
tests:   245 carried, 14 ran / 259 total (94.6% skipped)
wall:    13.6s (full suite baseline: 561.6s, 41.4x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`cd80fa2c`](https://github.com/unovue/reka-ui/commit/cd80fa2cce08164deaabf4779f9be163dce2397f) | chore(docs): update contributors and sponsors | pass | 244/258 | **94.6%** | 14 | 71.2s | 7.9x | no |
| 2 | [`a2d64f51`](https://github.com/unovue/reka-ui/commit/a2d64f51555b7c6e53b38ff51fcca3cf1f0cbf9e) | fix(Slider): honor fractional minimum gaps between thumbs (#3581 | pass | 195/258 | **75.6%** | 63 | 176.3s | 3.2x | no |
| 3 | [`5914b8f0`](https://github.com/unovue/reka-ui/commit/5914b8f0716022d3b5ba13305506d1859b3e1641) | fix(PinInput): preserve disabled digits during paste and backspa | pass | 198/258 | **76.7%** | 60 | 181.4s | 3.1x | no |
| 4 | [`09d5361f`](https://github.com/unovue/reka-ui/commit/09d5361f3b9943abc41f2d88dc91fb33263405da) | fix(ColorField): refresh the input when the channel changes (#35 | pass | 198/258 | **76.7%** | 60 | 181.4s | 3.1x | no |
| 5 | [`dc81f2a9`](https://github.com/unovue/reka-ui/commit/dc81f2a99c6a6a4b45a4660369e80f27802150fc) | ci(docs): build the documentation site for affected pull request | pass | 244/258 | **94.6%** | 14 | 14.0s | 40.0x | no |
| 6 | [`1c306dfd`](https://github.com/unovue/reka-ui/commit/1c306dfded80e96f8af5353c4fe5b3ee0f87986d) | ci: check the standalone Nuxt playground lockfile (#3592) | pass | 244/258 | **94.6%** | 14 | 14.9s | 37.8x | no |
| 7 | [`87f1266f`](https://github.com/unovue/reka-ui/commit/87f1266ff2a74f0eb418bdc18ad1e3f0b1df685d) | fix(bench): preserve results for extensionless output paths (#35 | pass | 244/258 | **94.6%** | 14 | 14.9s | 37.6x | no |
| 8 | [`3a10f8ba`](https://github.com/unovue/reka-ui/commit/3a10f8bafbc4bc031ea828f0f423ac46cd0a9ebb) | fix(bench): include paint timings in benchmark comparisons (#356 | pass | 244/258 | **94.6%** | 14 | 16.8s | 33.5x | no |
| 9 | [`1139790a`](https://github.com/unovue/reka-ui/commit/1139790ac36ca5447f627669926ed8ba489d38ab) | fix(Menu): honor canceled Escape in submenus (#3575) | pass | 196/258 | **76.0%** | 62 | 197.8s | 2.8x | no |
| 10 | [`0596ad30`](https://github.com/unovue/reka-ui/commit/0596ad3050a7f0f104330e69f66a92488de0f6d8) | fix(FocusScope): skip inert subtrees when finding tab stops (#35 | pass | 180/258 | **69.8%** | 78 | 178.5s | 3.1x | no |
| 11 | [`0fa5ed75`](https://github.com/unovue/reka-ui/commit/0fa5ed75cf4cf1d1f7e93e39570a47316c21ce98) | fix(Calendar): keep an eligible day in the tab order at the mini | pass | 198/258 | **76.7%** | 60 | 174.2s | 3.2x | no |
| 12 | [`59f315e6`](https://github.com/unovue/reka-ui/commit/59f315e6a6286b3b59b369f327e56f32d2e38717) | fix(DateField): serialize native form dates in the Gregorian cal | pass | 189/258 | **73.3%** | 69 | 177.8s | 3.2x | no |
| 13 | [`f72a3780`](https://github.com/unovue/reka-ui/commit/f72a37800c862044d354343cf63c6930ff85c96d) | fix(Listbox): lay out virtual options on the horizontal axis (#3 | pass | 199/258 | **77.1%** | 59 | 238.6s | 2.4x | no |
| 14 | [`5a12b68f`](https://github.com/unovue/reka-ui/commit/5a12b68f40824f367695f18d9de47a673da5cf7c) | fix(Combobox): display a selected numeric zero in the input (#35 | pass | 199/258 | **77.1%** | 59 | 174.8s | 3.2x | no |
| 15 | [`589c2711`](https://github.com/unovue/reka-ui/commit/589c2711bd89486672a567559cd3d8beb62d43ed) | fix(Tree): skip key lookup for an empty selection (#3556) | pass | 198/258 | **76.7%** | 60 | 260.2s | 2.2x | no |
| 16 | [`4945b902`](https://github.com/unovue/reka-ui/commit/4945b9023c90973435965e6f5eea4c6a6cf1a528) | fix(Tabs): use the current activation mode on focus (#3584) | pass | 192/258 | **74.4%** | 66 | 196.5s | 2.9x | no |
| 17 | [`8a3eb389`](https://github.com/unovue/reka-ui/commit/8a3eb389960158dbce889ea61adaaad4dc148871) | fix(Stepper): activate triggers on click (#3505) | pass | 80/259 | **30.9%** | 179 | 310.8s | 1.8x | no |
| 18 | [`5c79d7f6`](https://github.com/unovue/reka-ui/commit/5c79d7f64b2fea065e703d7d462dd7385927b0f5) | fix(Primitive): follow changes to the rendering mode (#3580) | pass | 119/259 | **45.9%** | 140 | 382.1s | 1.5x | no |
| 19 | [`bf135514`](https://github.com/unovue/reka-ui/commit/bf13551455a32102479d896342928ba60837072a) | fix(vapor): preserve false on adopted enumerated attributes (#35 | pass | 245/259 | **94.6%** | 14 | 14.5s | 38.6x | no |
| 20 | [`d3d993ea`](https://github.com/unovue/reka-ui/commit/d3d993ea85ddcb0fefd94ff6e6f49c1e1e24267e) | fix(vapor): preserve priority on adopted inline styles (#3589) | pass | 245/259 | **94.6%** | 14 | 15.9s | 35.3x | no |
| 21 | [`a75b16a3`](https://github.com/unovue/reka-ui/commit/a75b16a3f70c6b7ed3b65aef7ca508964d20c09c) | fix(agent): scope native radio groups to their DOM tree (#3558) | pass | 234/259 | **90.3%** | 25 | 190.2s | 3.0x | no |
| 22 | [`53be7a37`](https://github.com/unovue/reka-ui/commit/53be7a371d545b6a2da867e4fb0fcc6d8931cd53) | fix(agent): refresh native controls when their input type change | pass | 234/259 | **90.3%** | 25 | 182.0s | 3.1x | no |
| 23 | [`af29d185`](https://github.com/unovue/reka-ui/commit/af29d1857ed27dbd840214c38b41226f87d63c21) | fix(docs): include imported example packages in sandbox exports  | pass | 245/259 | **94.6%** | 14 | 12.7s | 44.4x | no |
| 24 | [`5ee5cc77`](https://github.com/unovue/reka-ui/commit/5ee5cc77cda198ccd350f6d49f33a2ce7a5b5495) | fix(docs): preserve undefined in event payload types (#3560) | pass | 245/259 | **94.6%** | 14 | 12.2s | 45.9x | no |
| 25 | [`ff49232f`](https://github.com/unovue/reka-ui/commit/ff49232f81148c766358a0645a765437696b457b) | docs(showcase): reword the Knovum entry and use the showcase ima | pass | 245/259 | **94.6%** | 14 | 13.6s | 41.4x | no |
| 26 | [`b63faf19`](https://github.com/unovue/reka-ui/commit/b63faf1986823f4875886183dbb0b0ae013ea1bd) | fix(AlertDialog): honor canceled opening autofocus (#3559) | pass | 198/259 | **76.4%** | 61 | 187.6s | 3.0x | no |
| 27 | [`a11fc8cd`](https://github.com/unovue/reka-ui/commit/a11fc8cd59437dac4dc85bba771e4d7328e52db5) | fix(package): ship the sources referenced by JavaScript maps (#3 | pass | 81/259 | **31.3%** | 178 | 257.2s | 2.2x | yes |
| 28 | [`a7806194`](https://github.com/unovue/reka-ui/commit/a7806194ebb6a5e435cbc5d57fd7fa9b4f0b75d3) | chore: raise the full library size limit to 196 kB (#3632) | pass | 245/259 | **94.6%** | 14 | 651.9s | 0.9x | no |
| 29 | [`5a1cba76`](https://github.com/unovue/reka-ui/commit/5a1cba7682034d2535fecd9c9bf92cee50c8387b) | fix(ScrollArea): restore styles when scrollbar dragging ends (#3 | pass | 198/259 | **76.4%** | 61 | 176.3s | 3.2x | no |
| 30 | [`c991bed4`](https://github.com/unovue/reka-ui/commit/c991bed4dc6f2892ff0779fa0dac536f9fca8e23) | fix(Tooltip): ignore its own open notification (#3588) | pass | 198/259 | **76.4%** | 61 | 180.1s | 3.1x | no |
| 31 | [`0c65597b`](https://github.com/unovue/reka-ui/commit/0c65597b58b55eabfe8ca7fee9c048269e008df9) | fix(Tooltip): update the accessible description when slot text c | pass | 198/259 | **76.4%** | 61 | 219.1s | 2.6x | no |
| 32 | [`cdf442c7`](https://github.com/unovue/reka-ui/commit/cdf442c725b846080dd527c2f05aca59778d41c3) | fix(Toast): ignore results from superseded toast promises (#3587 | pass | 198/259 | **76.4%** | 61 | 193.1s | 2.9x | no |
| 33 | [`84a242ec`](https://github.com/unovue/reka-ui/commit/84a242ec3470324a883c3e04f3ad3b7eac8bf558) | fix(Toast): preserve hover pause when focus leaves the viewport  | pass | 198/259 | **76.4%** | 61 | 174.8s | 3.2x | no |
| 34 | [`8ebd62c6`](https://github.com/unovue/reka-ui/commit/8ebd62c60cbe674cd30a200fde3a7a70b3b5cb8f) | fix(DismissableLayer): scope layer ordering to its document (#35 | pass | 177/259 | **68.3%** | 82 | 391.6s | 1.4x | no |
| 35 | [`05a4aacd`](https://github.com/unovue/reka-ui/commit/05a4aacd0b5611dfb257de6463743b7296a553cd) | fix(Calendar): update date matchers when callbacks change (#3565 | pass | 199/259 | **76.8%** | 60 | 180.6s | 3.1x | no |
| 36 | [`463da900`](https://github.com/unovue/reka-ui/commit/463da9003adce7a8047c5173cf2af2f118c1671c) | fix(docs): name the icon-only header controls (#3569) | pass | 245/259 | **94.6%** | 14 | 15.6s | 36.0x | no |
| 37 | [`7f55c77f`](https://github.com/unovue/reka-ui/commit/7f55c77ff6b8365de304da5a988fcb014f45a793) | fix(DateField): refresh focusable segments when granularity chan | pass | 191/259 | **73.7%** | 68 | 179.2s | 3.1x | no |
| 38 | [`8816ce9e`](https://github.com/unovue/reka-ui/commit/8816ce9e67f0f492ca1d5ca9657b7bf7a5fda6c7) | fix(DismissableLayer): prevent default on the Escape it dismisse | pass | 81/260 | **31.2%** | 179 | 388.9s | 1.4x | no |
| 39 | [`ae2a0543`](https://github.com/unovue/reka-ui/commit/ae2a0543e311e35917949793f1b2a48a18f81921) | fix(release): keep same-major backports off the latest tag (#355 | pass | 246/260 | **94.6%** | 14 | 18.0s | 31.1x | no |
| 40 | [`ac13a3df`](https://github.com/unovue/reka-ui/commit/ac13a3df9706247df762e2726b2943360e1e9dfd) | feat(NumberField): register the numeric control with its field ( | pass | 82/260 | **31.5%** | 178 | 187.5s | 3.0x | no |
| 41 | [`5a776be8`](https://github.com/unovue/reka-ui/commit/5a776be8be2bb4d8c87fe99285f36b6ec108ce57) | fix(DateField): handle read-only era segments during navigation  | pass | 192/260 | **73.8%** | 68 | 194.7s | 2.9x | no |
| 42 | [`ef2cd7de`](https://github.com/unovue/reka-ui/commit/ef2cd7deecfdde8f72473962cc2a1f6fc94559b2) | fix(RangeCalendar): validate bounded selections across unavailab | pass | 199/260 | **76.5%** | 61 | 180.6s | 3.1x | no |
| 43 | [`fe445feb`](https://github.com/unovue/reka-ui/commit/fe445febb90fef3c7393d19ad7b982c02a360bb3) | fix(Menubar): type the model update as a menu value (#3576) | pass | 82/260 | **31.5%** | 178 | 331.4s | 1.7x | no |
| 44 | [`0f2ae1cb`](https://github.com/unovue/reka-ui/commit/0f2ae1cb1f1f4567967bd62c6488a48dfedda9b4) | fix(ScrollArea): honour deltaX when wheeling a horizontal scroll | pass | 199/260 | **76.5%** | 61 | 181.7s | 3.1x | no |
| 45 | [`9ff8f3bd`](https://github.com/unovue/reka-ui/commit/9ff8f3bd839b4c3cfb3922e6122ac18b84298233) | fix(Color): clamp negative channels and wrap negative hue in par | pass | 194/260 | **74.6%** | 66 | 199.9s | 2.8x | no |
| 46 | [`719dbbd4`](https://github.com/unovue/reka-ui/commit/719dbbd4f205d54875628a2f89b60537a886e775) | fix(ScrollArea): keep a type="scroll" scrollbar mounted while ho | pass | 199/260 | **76.5%** | 61 | 289.1s | 1.9x | no |
| 47 | [`2efd5e8e`](https://github.com/unovue/reka-ui/commit/2efd5e8e36c419c4abfe0a01646d46c53e5cbd62) | fix(shared): hide the root overflow too when html or body has co | pass | 113/260 | **43.5%** | 147 | 190.5s | 2.9x | no |
| 48 | [`da152add`](https://github.com/unovue/reka-ui/commit/da152addf1a2232b70445fe722e9512d4d5f4d58) | fix(Splitter): re-initialize px layout when the group is first m | pass | 82/261 | **31.4%** | 179 | 179.6s | 3.1x | no |
| 49 | [`72faec72`](https://github.com/unovue/reka-ui/commit/72faec72de24729d45e1188489afd7933540e248) | feat(DateField): add `autocomplete` prop for the hidden native i | pass | 200/261 | **76.6%** | 61 | 221.6s | 2.5x | no |
| 50 | [`bd582a15`](https://github.com/unovue/reka-ui/commit/bd582a15a1fad67df6ee46204e3a47aa23cfba99) | chore: raise the Vapor full entry size limit to 123 kB and the f | pass | 247/261 | **94.6%** | 14 | 23.1s | 24.4x | no |
