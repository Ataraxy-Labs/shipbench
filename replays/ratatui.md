# ratatui/ratatui (50 Real Consecutive PRs)

Upstream: https://github.com/ratatui/ratatui  
Base commit: `b7a577c8` (45 test units, full baseline: `89.9s`)

## Highlighted Terminal Replays

### PR #1: `0e6e2990` (100.0% skipped)

Commit: [0e6e2990](https://github.com/ratatui/ratatui/commit/0e6e299004ff50d92f5fca75f062911b39aa6c93) build(deps): bump tombi-toml/setup-tombi from 1.11.2 to 1.11.3 (#2953)

```text
$ git checkout -b pr-1 0e6e2990
$ land merge pr-1 --onto main
landed:  pr-1
tests:   45 carried, 0 ran / 45 total (100.0% skipped)
wall:    6.5s (full suite baseline: 89.9s, 13.9x faster)
```

### PR #2: `ae8c0e08` (0.0% skipped)

Commit: [ae8c0e08](https://github.com/ratatui/ratatui/commit/ae8c0e088c605b6cc3ab09df7dccbb5481bda8a0) fix(examples): use fallback colors in the constraints example without truecolor (#2915)

```text
$ git checkout -b pr-2 ae8c0e08
$ land merge pr-2 --onto main
landed:  pr-2
tests:   0 carried, 45 ran / 45 total (0.0% skipped)
wall:    65.4s (full suite baseline: 89.9s, 1.4x faster)
```

### PR #3: `87417f36` (0.0% skipped)

Commit: [87417f36](https://github.com/ratatui/ratatui/commit/87417f360e497cad3fe517a6013675ca81d9c295) fix(crossterm): make the crossterm_0_28 feature select only crossterm 0.28 (#2963)

```text
$ git checkout -b pr-3 87417f36
$ land merge pr-3 --onto main
landed:  pr-3
tests:   0 carried, 45 ran / 45 total (0.0% skipped)
wall:    76.9s (full suite baseline: 89.9s, 1.2x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`0e6e2990`](https://github.com/ratatui/ratatui/commit/0e6e299004ff50d92f5fca75f062911b39aa6c93) | build(deps): bump tombi-toml/setup-tombi from 1.11.2 to 1.11.3 ( | pass | 45/45 | **100.0%** | 0 | 6.5s | 13.9x | no |
| 2 | [`ae8c0e08`](https://github.com/ratatui/ratatui/commit/ae8c0e088c605b6cc3ab09df7dccbb5481bda8a0) | fix(examples): use fallback colors in the constraints example wi | pass | 0/45 | **0.0%** | 45 | 65.4s | 1.4x | no |
| 3 | [`87417f36`](https://github.com/ratatui/ratatui/commit/87417f360e497cad3fe517a6013675ca81d9c295) | fix(crossterm): make the crossterm_0_28 feature select only cros | pass | 0/45 | **0.0%** | 45 | 76.9s | 1.2x | yes |
| 4 | [`b4e278f7`](https://github.com/ratatui/ratatui/commit/b4e278f7077b22f71beb4e08fccc6d13d7e0cacf) | feat(paragraph)!: make scroll accept usize offsets (#2803) | pass | 0/45 | **0.0%** | 45 | 65.9s | 1.4x | no |
| 5 | [`ecfd84e2`](https://github.com/ratatui/ratatui/commit/ecfd84e22aef9862a2d43940daa40dbd49b4085e) | feat(ScrollbarState): add getter for viewport_content_length (#2 | pass | 11/45 | **24.4%** | 34 | 59.6s | 1.5x | no |
| 6 | [`0b1cb636`](https://github.com/ratatui/ratatui/commit/0b1cb6364dc76f8e827b2c417a43a3411c38dcd2) | fix(list)!: keep ListState navigation within the rendered item c | pass | 0/45 | **0.0%** | 45 | 81.0s | 1.1x | no |
| 7 | [`f3edeb9b`](https://github.com/ratatui/ratatui/commit/f3edeb9bb2ac275b97e26b0f28348e0a64351d29) | feat(list): add ListState::follow_last for lists that grow at th | pass | 11/45 | **24.4%** | 34 | 69.6s | 1.3x | no |
| 8 | [`988f5a44`](https://github.com/ratatui/ratatui/commit/988f5a44cf11bfe7ee1a45f6fd56808d975da406) | fix(examples): use a consistent scrollbar color in the table exa | pass | 0/45 | **0.0%** | 45 | 97.4s | 0.9x | no |
| 9 | [`3513d4d1`](https://github.com/ratatui/ratatui/commit/3513d4d13fa84360fa868eebf6ba1374092ef489) | build(deps): bump DavidAnson/markdownlint-cli2-action from 25.0. | pass | 45/45 | **100.0%** | 0 | 3.4s | 26.2x | no |
| 10 | [`afef6087`](https://github.com/ratatui/ratatui/commit/afef6087226f05bb784e89ce8357bfaa0ef89136) | build(deps): bump taiki-e/install-action from 2.90.6 to 2.90.11  | pass | 45/45 | **100.0%** | 0 | 3.8s | 23.9x | no |
| 11 | [`2bf957ad`](https://github.com/ratatui/ratatui/commit/2bf957ad33316827c98b433b09959c335eac1766) | build(deps): bump hashbrown from 0.17.1 to 0.17.2 (#2974) | pass | 0/45 | **0.0%** | 45 | 86.9s | 1.0x | yes |
| 12 | [`44cc7665`](https://github.com/ratatui/ratatui/commit/44cc766574b6e7a8da8ba74e0097eb095b493905) | build(deps): bump jiff from 1.0.2 to 1.0.3 (#2976) | pass | 0/45 | **0.0%** | 45 | 82.5s | 1.1x | yes |
| 13 | [`2da30c21`](https://github.com/ratatui/ratatui/commit/2da30c2155955d2111c8a3324d4d6632b785e399) | build(deps): bump zizmorcore/zizmor-action from 0.8.1 to 0.9.2 ( | pass | 45/45 | **100.0%** | 0 | 4.4s | 20.6x | no |
| 14 | [`39022fe9`](https://github.com/ratatui/ratatui/commit/39022fe93fd14e0e451fb542c2e9987f0ecb06e8) | build(deps): bump rstest from 0.28.0 to 0.29.0 (#2975) | pass | 0/45 | **0.0%** | 45 | 5.0s | 18.2x | yes |
| 15 | [`0b3fc3c7`](https://github.com/ratatui/ratatui/commit/0b3fc3c7361305ed83960e00f01ee3ffeca6975d) | build(deps): bump clap from 4.6.9 to 4.6.10 (#2977) | pass | 0/45 | **0.0%** | 45 | 158.7s | 0.6x | yes |
| 16 | [`906f2352`](https://github.com/ratatui/ratatui/commit/906f2352695b353aab7490f98b6ca19d260637d3) | build(deps): bump lru from 0.19.0 to 0.19.2 (#2978) | pass | 0/45 | **0.0%** | 45 | 79.8s | 1.1x | yes |
| 17 | [`fc1964b7`](https://github.com/ratatui/ratatui/commit/fc1964b70ba5a1f8d5037e33b0b4715215fd4204) | ci: fail zizmor when a workflow can't be parsed (#2980) | pass | 45/45 | **100.0%** | 0 | 19.2s | 4.7x | no |
| 18 | [`955d53d6`](https://github.com/ratatui/ratatui/commit/955d53d6f30cb9ebaadb285a29b2ecaf7f37fa3e) | refactor: use itertools array_windows instead of tuple_windows ( | pass | 0/45 | **0.0%** | 45 | 53.0s | 1.7x | no |
| 19 | [`661d5bb4`](https://github.com/ratatui/ratatui/commit/661d5bb4389634d91e515217b5b852dc075acf85) | build(deps): bump amannn/action-semantic-pull-request from 6.1.2 | pass | 45/45 | **100.0%** | 0 | 9.5s | 9.4x | no |
| 20 | [`3fff3f8c`](https://github.com/ratatui/ratatui/commit/3fff3f8cdecf4f7541de60f69aeb4495843a874b) | build(deps): bump EmbarkStudios/cargo-deny-action from 2.1.3 to  | pass | 45/45 | **100.0%** | 0 | 8.4s | 10.7x | no |
| 21 | [`9ecdde77`](https://github.com/ratatui/ratatui/commit/9ecdde77b658b899a447c076c264f9011df2d8a6) | ci(deny): check direct deps for std replacements (#2979) | pass | 45/45 | **100.0%** | 0 | 8.1s | 11.1x | no |
| 22 | [`c5f453a1`](https://github.com/ratatui/ratatui/commit/c5f453a11fb61694122e8a08e2b1e52e47b1159b) | build(deps): bump obi1kenobi/cargo-semver-checks-action from 2.9 | pass | 45/45 | **100.0%** | 0 | 7.7s | 11.8x | no |
| 23 | [`82507938`](https://github.com/ratatui/ratatui/commit/825079381201b802d55946b3230ccaddf9ed3bcf) | build(deps): bump crate-ci/typos from 1.52.2 to 1.53.0 (#2990) | pass | 45/45 | **100.0%** | 0 | 8.8s | 10.2x | no |
| 24 | [`7e47abb6`](https://github.com/ratatui/ratatui/commit/7e47abb63903d23ac0c9892d9873b894b589d32e) | build(deps): bump EmbarkStudios/cargo-deny-action from 2.1.4 to  | pass | 45/45 | **100.0%** | 0 | 5.8s | 15.5x | no |
| 25 | [`5f456209`](https://github.com/ratatui/ratatui/commit/5f4562095de3c8bae5430cbc10238b6d74b0aeaa) | build(deps): bump tombi-toml/setup-tombi from 1.11.3 to 1.11.4 ( | pass | 45/45 | **100.0%** | 0 | 4.8s | 18.8x | no |
| 26 | [`63e1f6ae`](https://github.com/ratatui/ratatui/commit/63e1f6aee85e78380baedcdf615468c198d4754a) | build(deps): bump release-plz/action from 0.5.148 to 0.5.149 (#2 | pass | 45/45 | **100.0%** | 0 | 4.3s | 20.7x | no |
| 27 | [`39ff4330`](https://github.com/ratatui/ratatui/commit/39ff433074702d46a03d1bc7cd1d7ae21c1c9d19) | build(deps): bump taiki-e/install-action from 2.90.11 to 2.90.13 | pass | 45/45 | **100.0%** | 0 | 3.4s | 26.5x | no |
| 28 | [`9b633f3b`](https://github.com/ratatui/ratatui/commit/9b633f3b311a248c7b08d6e5c05f3bc0aed06d65) | build(deps): bump octocrab from 0.54.9 to 0.55.0 (#2996) | pass | 0/45 | **0.0%** | 45 | 77.2s | 1.2x | yes |
| 29 | [`fd09ebd8`](https://github.com/ratatui/ratatui/commit/fd09ebd8fba8e865695ff74a871d1b791b394ca4) | build(deps): bump trybuild from 1.0.125 to 1.0.126 (#2997) | pass | 0/45 | **0.0%** | 45 | 188.6s | 0.5x | yes |
| 30 | [`4804c907`](https://github.com/ratatui/ratatui/commit/4804c907424d695043c63231f51ad81b07471a0b) | build(deps): bump jiff from 1.0.3 to 1.1.0 (#2998) | pass | 0/45 | **0.0%** | 45 | 149.8s | 0.6x | yes |
| 31 | [`236efccd`](https://github.com/ratatui/ratatui/commit/236efccd7a467a6aacbb37dacb64acea6cc65821) | build(deps): bump anstyle from 1.0.14 to 1.0.15 (#2995) | pass | 0/45 | **0.0%** | 45 | 73.3s | 1.2x | yes |
| 32 | [`9998415a`](https://github.com/ratatui/ratatui/commit/9998415ad5459aec3a461b4478f5c25c4edc4a4f) | test(tabs): add benchmarks for tabs (#3001) | pass | 45/45 | **100.0%** | 0 | 5.1s | 17.7x | no |
| 33 | [`a1fe0a68`](https://github.com/ratatui/ratatui/commit/a1fe0a68db73a12fdaa6dd2efd33b8f5ad3d26eb) | fix(examples): use fallback colors in the todo-list example with | pass | 0/45 | **0.0%** | 45 | 80.8s | 1.1x | no |
| 34 | [`395e7c79`](https://github.com/ratatui/ratatui/commit/395e7c7989a50871073d21f254269ac1467bc866) | build(deps): update serde_json and replace yanked crates (#3021) | pass | 0/45 | **0.0%** | 45 | 73.2s | 1.2x | yes |
| 35 | [`fed851dd`](https://github.com/ratatui/ratatui/commit/fed851ddcde2f8c89b5b86f8bd69984a2317af76) | fix(layout): saturate spacing magnitudes above i16::MAX (#3022) | pass | 0/45 | **0.0%** | 45 | 64.9s | 1.4x | no |
| 36 | [`2013c881`](https://github.com/ratatui/ratatui/commit/2013c881437f3e113da96713e6d09a337f1112b9) | fix(mascot): clip rendering near the end of the u16 range (#3019 | pass | 11/45 | **24.4%** | 34 | 55.7s | 1.6x | no |
| 37 | [`a6658a76`](https://github.com/ratatui/ratatui/commit/a6658a760963dc71d0e1224cdc18604b4d324807) | fix(paragraph): keep wrapped wide words within the width limit ( | pass | 11/45 | **24.4%** | 34 | 47.8s | 1.9x | no |
| 38 | [`6d8ac7b8`](https://github.com/ratatui/ratatui/commit/6d8ac7b8ea03c18e7f0b0a0a61c0bd45f8a3ee9a) | fix(scrollbar): avoid arithmetic overflow for extreme state valu | pass | 11/45 | **24.4%** | 34 | 63.7s | 1.4x | no |
| 39 | [`977941c9`](https://github.com/ratatui/ratatui/commit/977941c9f740eae2c417302a142cd1a5593d81eb) | fix(buffer): repaint overhanging cells when overwriting wide gly | pass | 0/45 | **0.0%** | 45 | 47.0s | 1.9x | no |
| 40 | [`db244147`](https://github.com/ratatui/ratatui/commit/db244147532220b61bf046c82285dd6df3353940) | fix(barchart): keep labels within the render area (#3011) | pass | 11/45 | **24.4%** | 34 | 50.0s | 1.8x | no |
| 41 | [`7b22dce5`](https://github.com/ratatui/ratatui/commit/7b22dce5e11bd01411c3295fd442e660790fbb54) | fix(widgets): keep a wide highlight symbol inside List and Table | pass | 11/45 | **24.4%** | 34 | 45.6s | 2.0x | no |
| 42 | [`f7111721`](https://github.com/ratatui/ratatui/commit/f71117211185dc0116bbf69f1ae1fb3b2a6b0c0a) | fix(gauge): avoid overwriting cells after the filled area (#3015 | pass | 11/45 | **24.4%** | 34 | 55.6s | 1.6x | no |
| 43 | [`40dc87ac`](https://github.com/ratatui/ratatui/commit/40dc87ac2ea6b90aa84e37448fbb3d0fe48a339e) | build(deps): bump serde from 1.0.228 to 1.0.230 (#3034) | pass | 0/45 | **0.0%** | 45 | 98.7s | 0.9x | yes |
| 44 | [`b0d8b1d4`](https://github.com/ratatui/ratatui/commit/b0d8b1d492d52c37af60bbd0e4a44436962b6c5c) | build(deps): bump chrono from 0.4.45 to 0.4.46 (#3035) | pass | 0/45 | **0.0%** | 45 | 179.0s | 0.5x | yes |
| 45 | [`5687fbcb`](https://github.com/ratatui/ratatui/commit/5687fbcb7be8529b3abb33af06b14ee8e2bada32) | build(deps): bump jiff from 1.1.0 to 1.1.1 (#3033) | pass | 0/45 | **0.0%** | 45 | 97.4s | 0.9x | yes |
| 46 | [`5f7f64c7`](https://github.com/ratatui/ratatui/commit/5f7f64c7468fa022673a6ed9b9426694ea69bc40) | build(deps): bump marocchino/sticky-pull-request-comment from 3. | pass | 45/45 | **100.0%** | 0 | 23.8s | 3.8x | no |
| 47 | [`98f063a8`](https://github.com/ratatui/ratatui/commit/98f063a8cce0074584f54388db99915f5c1471d4) | build(deps): bump dtolnay/rust-toolchain from 683b588c487a69d01f | pass | 45/45 | **100.0%** | 0 | 4.4s | 20.4x | no |
| 48 | [`e1de822a`](https://github.com/ratatui/ratatui/commit/e1de822a4de0110219c7fd7f0e3836f6ffb2a0ac) | build(deps): bump octocrab from 0.55.0 to 0.55.5 (#3030) | pass | 0/45 | **0.0%** | 45 | 101.2s | 0.9x | yes |
| 49 | [`aa438f25`](https://github.com/ratatui/ratatui/commit/aa438f25621d8fc0275496ab39925863af5471d4) | build(deps): bump tombi-toml/setup-tombi from 1.11.4 to 1.12.0 ( | pass | 45/45 | **100.0%** | 0 | 5.1s | 17.7x | no |
| 50 | [`2fef8c34`](https://github.com/ratatui/ratatui/commit/2fef8c34caeef967f837c2ab099bf96e47fbef96) | build(deps): bump taiki-e/install-action from 2.90.13 to 2.91.0  | pass | 45/45 | **100.0%** | 0 | 4.5s | 19.9x | no |
