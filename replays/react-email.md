# resend/react-email (50 Real Consecutive PRs)

Upstream: https://github.com/resend/react-email  
Base commit: `c901746d` (127 test units, full baseline: `232.1s`)

## Highlighted Terminal Replays

### PR #35: `5281e8b5` (98.4% skipped)

Commit: [5281e8b5](https://github.com/resend/react-email/commit/5281e8b5af2ba4c887219f20753d3b0897205c8a) chore(react-email): add changeset for the next 16.5.0 bump (#3965)

```text
$ git checkout -b pr-35 5281e8b5
$ land merge pr-35 --onto main
landed:  pr-35
tests:   127 carried, 2 ran / 129 total (98.4% skipped)
wall:    60.7s (full suite baseline: 232.1s, 3.8x faster)
```

### PR #37: `19525159` (97.7% skipped)

Commit: [19525159](https://github.com/resend/react-email/commit/1952515961956dcb5f9fa5ea7d644459f65e87b9) fix(ui): stop flagging relative images as broken in built previews (#3966)

```text
$ git checkout -b pr-37 19525159
$ land merge pr-37 --onto main
landed:  pr-37
tests:   126 carried, 3 ran / 129 total (97.7% skipped)
wall:    14.0s (full suite baseline: 232.1s, 16.6x faster)
```

### PR #9: `a9123f31` (96.1% skipped)

Commit: [a9123f31](https://github.com/resend/react-email/commit/a9123f315e3fb32bfc7e906c9fce43c49809a7a7) fix(editor): keep bubble menu styles in production builds (#3905)

```text
$ git checkout -b pr-9 a9123f31
$ land merge pr-9 --onto main
landed:  pr-9
tests:   123 carried, 5 ran / 128 total (96.1% skipped)
wall:    75.7s (full suite baseline: 232.1s, 3.1x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`2c18e3ed`](https://github.com/resend/react-email/commit/2c18e3ed5108a83cf6bda396b5ac1fc169ea6d0d) | chore(root): bump pnpm to 12.18.0 (#3899) | pass | 0/127 | **0.0%** | 127 | 143.0s | 1.6x | yes |
| 2 | [`ca0e6cbf`](https://github.com/resend/react-email/commit/ca0e6cbf7396bbd1fbcb1c0b3624711616c3511c) | chore(ci): pin workflow images and delay new dependency versions | pass | 0/127 | **0.0%** | 127 | 167.7s | 1.4x | yes |
| 3 | [`a5e19fdb`](https://github.com/resend/react-email/commit/a5e19fdb6c221142880b2bf3e7bbbd4ac60b343e) | chore(ci): split the release job so the npm token never runs dep | pass | 0/128 | **0.0%** | 128 | 138.4s | 1.7x | yes |
| 4 | [`071b65a0`](https://github.com/resend/react-email/commit/071b65a08e6940a74f7ada0660d90d4d80c33777) | chore(root): version packages (#3894) | pass | 15/128 | **11.7%** | 113 | 164.6s | 1.4x | yes |
| 5 | [`494c43fd`](https://github.com/resend/react-email/commit/494c43fdb700189f71ff9cf635506b11b8fc643b) | chore(ci): pin the build and publish job images (#3902) | pass | 128/128 | **100.0%** | 0 | 35.8s | 6.5x | no |
| 6 | [`c2b937f6`](https://github.com/resend/react-email/commit/c2b937f66dd2d68222f9d17046c0d3d01b1fba89) | fix(react-email): nested CSS from <Tailwind> variants makes Gmai | pass | 101/128 | **78.9%** | 27 | 98.1s | 2.4x | no |
| 7 | [`bd2ca021`](https://github.com/resend/react-email/commit/bd2ca021c506ce64c0c12978879815914c450a06) | fix(react-email): convert border radius and max width to px in p | pass | 102/128 | **79.7%** | 26 | 93.1s | 2.5x | no |
| 8 | [`1c0a117c`](https://github.com/resend/react-email/commit/1c0a117c6e9153c716d3648892cb3faff6202632) | fix(editor): add uppercase mark to inspector text panel (#3850) | pass | 87/128 | **68.0%** | 41 | 81.2s | 2.9x | no |
| 9 | [`a9123f31`](https://github.com/resend/react-email/commit/a9123f315e3fb32bfc7e906c9fce43c49809a7a7) | fix(editor): keep bubble menu styles in production builds (#3905 | pass | 123/128 | **96.1%** | 5 | 75.7s | 3.1x | no |
| 10 | [`7d275555`](https://github.com/resend/react-email/commit/7d27555545ce493f961511662602f7b75464acfa) | chore(root): version packages (#3903) | pass | 15/128 | **11.7%** | 113 | 123.0s | 1.9x | yes |
| 11 | [`bd19ba3c`](https://github.com/resend/react-email/commit/bd19ba3c6bf5b0f955f9c864611f924133bdcf34) | chore(root): improving AI contribution guidelines (#3906) | pass | 1/128 | **0.8%** | 127 | 73.4s | 3.2x | no |
| 12 | [`f27d9e20`](https://github.com/resend/react-email/commit/f27d9e20825233cf7152053590b8dbd9bcf848ad) | chore(root): simplify external contributor section in AGENTS.md  | pass | 128/128 | **100.0%** | 0 | 4.1s | 56.3x | no |
| 13 | [`a560d38b`](https://github.com/resend/react-email/commit/a560d38bc90d8494e6a9ebdee90358edbb91d70c) | fix(react-email): email export overwrites templates with the sam | pass | 77/129 | **59.7%** | 52 | 30.1s | 7.7x | no |
| 14 | [`b56d7abe`](https://github.com/resend/react-email/commit/b56d7abe7efd0edde8ff0aac9fec2c441a8279a9) | chore(root): version packages (#3915) | pass | 15/129 | **11.6%** | 114 | 159.6s | 1.5x | yes |
| 15 | [`63a03dce`](https://github.com/resend/react-email/commit/63a03dce3e78f40ea424212f9cd0fa501f125c0c) | chore(create-email): replace ora with picospinner (#3891) | pass | 0/129 | **0.0%** | 129 | 154.6s | 1.5x | yes |
| 16 | [`07931a7c`](https://github.com/resend/react-email/commit/07931a7c3aa3b63efec9ef74f417f344273b9b2c) | chore(react-email): remove glob dependency and update export log | pass | 56/129 | **43.4%** | 73 | 143.4s | 1.6x | yes |
| 17 | [`f8849fdf`](https://github.com/resend/react-email/commit/f8849fdf57640b11628b84a5a0841d37a3f88f2b) | chore(docs): link to eusend in the eusend setup step (#3914) | pass | 129/129 | **100.0%** | 0 | 4.9s | 47.5x | no |
| 18 | [`72fd75e2`](https://github.com/resend/react-email/commit/72fd75e27169b18fb202610a78de47e5fe0fe849) | chore(root): version packages (#3917) | pass | 15/129 | **11.6%** | 114 | 207.0s | 1.1x | yes |
| 19 | [`95301c43`](https://github.com/resend/react-email/commit/95301c437f162083d5bcdc027c9694a257771ed7) | chore(ui): bump next to 16.4.6 (#3918) | pass | 0/129 | **0.0%** | 129 | 222.9s | 1.0x | yes |
| 20 | [`beda35bb`](https://github.com/resend/react-email/commit/beda35bb12cad36c202534601591cc98c651c8c9) | chore(root): version packages (#3919) | pass | 15/129 | **11.6%** | 114 | 142.7s | 1.6x | yes |
| 21 | [`9372b893`](https://github.com/resend/react-email/commit/9372b893dd4689462ca7a7a69f731bf83fb36083) | feat(integrations): add Rasket docs and example (#3927) | pass | 127/129 | **98.4%** | 2 | 7.7s | 30.0x | yes |
| 22 | [`20695c66`](https://github.com/resend/react-email/commit/20695c660ac06422ccdf5450d4f8977fb4ea2f87) | fix(editor): even out nested list item spacing (#3879) | pass | 113/129 | **87.6%** | 16 | 86.0s | 2.7x | no |
| 23 | [`4d5e4a1e`](https://github.com/resend/react-email/commit/4d5e4a1e52fe6c3c6d624dd89ee30945a70d65ca) | chore(root): version packages (#3934) | pass | 90/129 | **69.8%** | 39 | 124.4s | 1.9x | yes |
| 24 | [`742923e7`](https://github.com/resend/react-email/commit/742923e73b0440902d092a956b2a7e60022a05a8) | fix(button): keep calc and var padding instead of writing 0 (#39 | pass | 101/129 | **78.3%** | 28 | 79.4s | 2.9x | no |
| 25 | [`ec221a59`](https://github.com/resend/react-email/commit/ec221a599c8c4eaf5e394d1c097a3757d6d8613c) | fix(heading): keep units and auto in margin shortcut props (#393 | pass | 101/129 | **78.3%** | 28 | 82.0s | 2.8x | no |
| 26 | [`e1c0044a`](https://github.com/resend/react-email/commit/e1c0044ade09030902730f4bc504ad755fc68ad9) | chore(root): version packages (#3935) | pass | 17/129 | **13.2%** | 112 | 188.2s | 1.2x | yes |
| 27 | [`f468f95e`](https://github.com/resend/react-email/commit/f468f95e531a6facc7064c0a62e46f32d06578d7) | fix(react-email): export Tailwind templates to an outDir outside | pass | 73/129 | **56.6%** | 56 | 130.7s | 1.8x | yes |
| 28 | [`e77461cb`](https://github.com/resend/react-email/commit/e77461cb89cf3c1a1d72a109214b13b71a3d791d) | fix(editor): resolve theme font sizes against the parent size (# | pass | 88/129 | **68.2%** | 41 | 82.2s | 2.8x | no |
| 29 | [`5c5b476e`](https://github.com/resend/react-email/commit/5c5b476e2540cae0e5d5cbab432d8c58e1442923) | chore(root): version packages (#3952) | pass | 15/129 | **11.6%** | 114 | 324.5s | 0.7x | yes |
| 30 | [`16c633f4`](https://github.com/resend/react-email/commit/16c633f42235858381b611415d36aa9bd6a4a7aa) | fix(editor): forward appendTo and options from BubbleMenu.Root ( | pass | 124/129 | **96.1%** | 5 | 108.7s | 2.1x | no |
| 31 | [`02cbb444`](https://github.com/resend/react-email/commit/02cbb444c3a8ba1d338ea20ad82fdfada0852b46) | chore(root): version packages (#3957) | pass | 90/129 | **69.8%** | 39 | 260.2s | 0.9x | yes |
| 32 | [`2781ba89`](https://github.com/resend/react-email/commit/2781ba89467324a3d52d8e8b4f33f938f781b064) | chore(editor): remove hast-util-from-html dependency (#3922) | pass | 83/129 | **64.3%** | 46 | 217.9s | 1.1x | yes |
| 33 | [`378f75ee`](https://github.com/resend/react-email/commit/378f75ee5014a0af88104f5800abc748d6b0dc7c) | feat(integrations): add Sendora docs and example (#3928) | pass | 127/129 | **98.4%** | 2 | 112.2s | 2.1x | yes |
| 34 | [`5615c4df`](https://github.com/resend/react-email/commit/5615c4df277659ba98c18f7f2c44b0a5624b26ed) | chore(ui): bump next to 16.5.0 (#3964) | pass | 0/129 | **0.0%** | 129 | 330.0s | 0.7x | yes |
| 35 | [`5281e8b5`](https://github.com/resend/react-email/commit/5281e8b5af2ba4c887219f20753d3b0897205c8a) | chore(react-email): add changeset for the next 16.5.0 bump (#396 | pass | 127/129 | **98.4%** | 2 | 60.7s | 3.8x | no |
| 36 | [`2c466877`](https://github.com/resend/react-email/commit/2c4668778403c8b2f99593a27098d9a415cfc73b) | chore(root): version packages (#3961) | pass | 15/129 | **11.6%** | 114 | 194.9s | 1.2x | yes |
| 37 | [`19525159`](https://github.com/resend/react-email/commit/1952515961956dcb5f9fa5ea7d644459f65e87b9) | fix(ui): stop flagging relative images as broken in built previe | pass | 126/129 | **97.7%** | 3 | 14.0s | 16.6x | no |
| 38 | [`f1b90ce0`](https://github.com/resend/react-email/commit/f1b90ce0fc59800ac7cd8a6c30c417e3a30c406e) | chore(root): ask for short changeset summaries (#3968) | pass | 129/129 | **100.0%** | 0 | 16.3s | 14.2x | no |
| 39 | [`49632067`](https://github.com/resend/react-email/commit/4963206780b3d747beec86d0c8d4f97fe5187d95) | fix(text): keep CSS functions intact in the margin shorthand (#3 | pass | 102/129 | **79.1%** | 27 | 85.3s | 2.7x | no |
| 40 | [`48e223b8`](https://github.com/resend/react-email/commit/48e223b8f86483e3b11a28241039873eef7f045d) | fix(tailwind): keep nested selector variants out of inline style | pass | 99/129 | **76.7%** | 30 | 78.6s | 3.0x | no |
| 41 | [`7ca4be4c`](https://github.com/resend/react-email/commit/7ca4be4ce38f2e9c8446ad5241772f9c2abe3bc2) | fix(tailwind): parse nested variant rules that do not start with | pass | 56/129 | **43.4%** | 73 | 78.3s | 3.0x | no |
| 42 | [`98723e44`](https://github.com/resend/react-email/commit/98723e444d47df16583f76a8b48d25044bb0310c) | fix(tailwind): inline shadow colors with an opacity as a plain r | pass | 98/129 | **76.0%** | 31 | 174.0s | 1.3x | no |
| 43 | [`efafe187`](https://github.com/resend/react-email/commit/efafe187e6f8534021e804cff7ffe5cde733ed39) | fix(tailwind): use a value another class defines instead of the  | pass | 98/129 | **76.0%** | 31 | 74.2s | 3.1x | no |
| 44 | [`aa766657`](https://github.com/resend/react-email/commit/aa766657850b4c0c7cca8d5d36b5723699a7ccaa) | fix(tailwind): resolve var(--tw-*) fallbacks in <style> rules (# | pass | 101/129 | **78.3%** | 28 | 148.6s | 1.6x | no |
| 45 | [`12bc64ce`](https://github.com/resend/react-email/commit/12bc64ce8f9b6952708e5015f2441a8df0ba1cac) | fix(render): leave the <title> out of plain text (#3946) | pass | 78/129 | **60.5%** | 51 | 93.8s | 2.5x | no |
| 46 | [`da5924f3`](https://github.com/resend/react-email/commit/da5924f34a87a3a10fe30e71dab74da26a8d0908) | fix(hr): apply a custom borderColor to the divider (#3942) | pass | 102/129 | **79.1%** | 27 | 72.9s | 3.2x | no |
| 47 | [`135f817a`](https://github.com/resend/react-email/commit/135f817a820d271ef4ed4e112ebb21b405720afd) | fix(editor): name Inspector controls (#3959) | pass | 88/129 | **68.2%** | 41 | 100.4s | 2.3x | no |
| 48 | [`d36b4f47`](https://github.com/resend/react-email/commit/d36b4f479df554e60d112bd3a786b50b698d2c6c) | chore(root): link workspace packages so the version bump can ins | pass | 0/129 | **0.0%** | 129 | 165.6s | 1.4x | yes |
| 49 | [`bc25053d`](https://github.com/resend/react-email/commit/bc25053d1a304a5bb959871c634e04f8d58882fb) | chore(root): version packages (#3967) | pass | 6/129 | **4.7%** | 123 | 215.9s | 1.1x | yes |
| 50 | [`923ea5c7`](https://github.com/resend/react-email/commit/923ea5c71b5b7917027d2ac8cbdbc09d17e88b53) | chore(deps): bump vite to 7.3.8 (#3980) | pass | 0/129 | **0.0%** | 129 | 241.5s | 1.0x | yes |
