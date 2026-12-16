# earendil-works/pi (50 Real Consecutive PRs)

Upstream: https://github.com/earendil-works/pi  
Base commit: `cf17cd67` (746 test units, full baseline: `254.7s`)

## Highlighted Terminal Replays

### PR #2: `a7a798eb` (99.2% skipped)

Commit: [a7a798eb](https://github.com/earendil-works/pi/commit/a7a798eb5b100d186f6c0789f7f06cd6c58cbf97) test(p4): the theme test waits for the person's groups before clicking the theme's choice: drawn late above it, they took the click aimed at the trigger (ERNDL-1740)

```text
$ git checkout -b pr-2 a7a798eb
$ land merge pr-2 --onto main
landed:  pr-2
tests:   740 carried, 6 ran / 746 total (99.2% skipped)
wall:    49.8s (full suite baseline: 254.7s, 5.1x faster)
```

### PR #34: `8c7aea3f` (99.2% skipped)

Commit: [8c7aea3f](https://github.com/earendil-works/pi/commit/8c7aea3f5290311dfbaad53a4eef1dd858b6af96) docs(p4): the Files viewers' row points at ERNDL-1659 for what remains; the steps view's, code mode's and built-in cards' bullets and testing.md's Driving it rewrapped

```text
$ git checkout -b pr-34 8c7aea3f
$ land merge pr-34 --onto main
landed:  pr-34
tests:   742 carried, 6 ran / 748 total (99.2% skipped)
wall:    53.4s (full suite baseline: 254.7s, 4.8x faster)
```

### PR #48: `73180a22` (99.2% skipped)

Commit: [73180a22](https://github.com/earendil-works/pi/commit/73180a22aab6da688ef9e6953d225a9293b1c0c6) docs(p4): base.md names the frames log as PageStandIns.frames, a member; stand-in-frames' header at 120 columns (ERNDL-1768 review)

```text
$ git checkout -b pr-48 73180a22
$ land merge pr-48 --onto main
landed:  pr-48
tests:   745 carried, 6 ran / 751 total (99.2% skipped)
wall:    54.2s (full suite baseline: 254.7s, 4.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`90c03134`](https://github.com/earendil-works/pi/commit/90c03134a165b76223ac17848734022777f2aea9) | fix(p4): the repo check's conflicts read once per plugin, the pr | pass | 254/746 | **34.0%** | 492 | 239.1s | 1.1x | no |
| 2 | [`a7a798eb`](https://github.com/earendil-works/pi/commit/a7a798eb5b100d186f6c0789f7f06cd6c58cbf97) | test(p4): the theme test waits for the person's groups before cl | pass | 740/746 | **99.2%** | 6 | 49.8s | 5.1x | no |
| 3 | [`a514508d`](https://github.com/earendil-works/pi/commit/a514508d17d74a8327222a3815ef8defe5085d81) | fix(p4): the running calls are read as each call starts, not whe | pass | 740/746 | **99.2%** | 6 | 90.0s | 2.8x | no |
| 4 | [`a121b4a5`](https://github.com/earendil-works/pi/commit/a121b4a5cc85f3dd2f30f31f2ac842d424a9e618) | feat(p4): Home puts Radius first with a guided sign-in; the Pi's | fail | 115/746 | **15.4%** | 631 | 179.6s | 1.4x | no |
| 5 | [`2c10a7be`](https://github.com/earendil-works/pi/commit/2c10a7befa4a2ecb78be0242b406cda05aeb7913) | Revert "fix(p4): sessions' defaults store contract apart from it | fail | 259/746 | **34.7%** | 487 | 197.5s | 1.3x | no |
| 6 | [`493a59c7`](https://github.com/earendil-works/pi/commit/493a59c7c57d83c50de70b45acc949607ae6d4da) | feat(p4, chord): restore tells backups apart by when each last b | fail | 253/746 | **33.9%** | 493 | 167.2s | 1.5x | no |
| 7 | [`69cc9cfd`](https://github.com/earendil-works/pi/commit/69cc9cfd48c8014a1bbeb65ddbb66df5cee94484) | docs(chord): uuid.ts's header names Chord's own new ids (ERNDL-1 | fail | 203/746 | **27.2%** | 543 | 207.2s | 1.2x | no |
| 8 | [`fc3d954e`](https://github.com/earendil-works/pi/commit/fc3d954ebf0c8de7442e6286dbaadc43d0604263) | Merge remote-tracking branch 'origin/main' into rw-1744 | fail | 202/746 | **27.1%** | 544 | 183.3s | 1.4x | no |
| 9 | [`f6d307a5`](https://github.com/earendil-works/pi/commit/f6d307a53b7ed7ab148bb6455f6360713d9d947d) | fix(p4): env logins: review fixes (#13013) (#13072) | fail | 739/746 | **99.1%** | 7 | 62.3s | 4.1x | no |
| 10 | [`918b67e5`](https://github.com/earendil-works/pi/commit/918b67e55144e0054c075ebb1e830582a9f8896e) | test(p4): the start composer's sign-in case waits for the form's | fail | 739/746 | **99.1%** | 7 | 57.1s | 4.5x | no |
| 11 | [`da778364`](https://github.com/earendil-works/pi/commit/da778364aed6027c9cc072d5ce51e3a789d58085) | fix(p2): stop retrying archived sessions' machine forward cleanu | fail | 739/746 | **99.1%** | 7 | 48.3s | 5.3x | no |
| 12 | [`8577533c`](https://github.com/earendil-works/pi/commit/8577533cf15e093607a5472a9096dcb55b9cf0d4) | fix(tui,coding-agent): larger visibleWidth cache, keep the sessi | fail | 258/747 | **34.5%** | 489 | 159.5s | 1.6x | no |
| 13 | [`661489da`](https://github.com/earendil-works/pi/commit/661489daba03cc8549adb08505a5ccd49fc4af7a) | docs(p4): target-api §21 names appView's settingsPiece (ERNDL-17 | fail | 740/747 | **99.1%** | 7 | 99.8s | 2.6x | no |
| 14 | [`455dd489`](https://github.com/earendil-works/pi/commit/455dd489cd1cd8de06052c64d98243d5635de799) | Merge branch 'rw-1744-mut-2' into rw-1744 | fail | 740/747 | **99.1%** | 7 | 57.9s | 4.4x | no |
| 15 | [`e32e5aba`](https://github.com/earendil-works/pi/commit/e32e5aba9715a287ea01781abbf691ea38abce0b) | Merge branch 'rw-1744-clean' into rw-1744 | fail | 244/747 | **32.7%** | 503 | 205.7s | 1.2x | no |
| 16 | [`fd7752ff`](https://github.com/earendil-works/pi/commit/fd7752ffdf7d5bae8bbac2c57b529484b25c8d4b) | feat(p4): let Global Radius own its sign-in and optionally provi | fail | 740/747 | **99.1%** | 7 | 83.5s | 3.1x | no |
| 17 | [`15ba979c`](https://github.com/earendil-works/pi/commit/15ba979cfb8f4f5fc99f9657d398fac9e157fdf1) | feat(p4): p4 on Windows: named-pipe command channels with a prov | fail | 740/747 | **99.1%** | 7 | 62.5s | 4.1x | no |
| 18 | [`40b07a12`](https://github.com/earendil-works/pi/commit/40b07a12529bba7f74ad932c9de63e4d0db5bdff) | feat(p4): the built-in key vault works on Windows, its key kept  | fail | 255/747 | **34.1%** | 492 | 162.5s | 1.6x | no |
| 19 | [`48218b9e`](https://github.com/earendil-works/pi/commit/48218b9e7e3677286ead236ca39954b02158a2d3) | feat(p4): show the Settings path and stay in Settings across sco | fail | 740/747 | **99.1%** | 7 | 59.7s | 4.3x | no |
| 20 | [`7df308e0`](https://github.com/earendil-works/pi/commit/7df308e0b26aeee4c2ae2f1e9f0ec767b5241890) | houskape@gmail.com | fail | 121/747 | **16.2%** | 626 | 162.8s | 1.6x | no |
| 21 | [`526507a5`](https://github.com/earendil-works/pi/commit/526507a56f2cb2d87bdc3b3c9e18fd6b26aec9e5) | feat(p4): sort Settings by displayed name and show inheritance o | fail | 740/747 | **99.1%** | 7 | 61.1s | 4.2x | no |
| 22 | [`db59616a`](https://github.com/earendil-works/pi/commit/db59616a6ff116e36e8d43dd711b887f04769428) | test(p4): the concurrent pairs run in fixtures, each test select | fail | 740/747 | **99.1%** | 7 | 89.0s | 2.9x | no |
| 23 | [`0e2afac2`](https://github.com/earendil-works/pi/commit/0e2afac2db7fe39f41340af7694a9361eeda302d) | feat(p4-windows): -PiDataDirectory chooses the Pi the app shows, | fail | 740/747 | **99.1%** | 7 | 134.4s | 1.9x | no |
| 24 | [`e89292e2`](https://github.com/earendil-works/pi/commit/e89292e28adaaff5d033bd1e0bbc4d258d65dcc9) | feat(coding-agent): turn off PowerShell 7 telemetry for powershe | fail | 252/747 | **33.7%** | 495 | 161.6s | 1.6x | no |
| 25 | [`d28b92a1`](https://github.com/earendil-works/pi/commit/d28b92a1e4c10afceee2287f541bcd2ff0be1e45) | feat(p4): drop the files plugin's FileLink, which nothing draws  | fail | 255/748 | **34.1%** | 493 | 190.0s | 1.3x | no |
| 26 | [`a9fdc0f7`](https://github.com/earendil-works/pi/commit/a9fdc0f78322171266fa0b560d34b80bbb598e48) | revert(p4): a press that opens something asks its focus after th | fail | 741/748 | **99.1%** | 7 | 61.0s | 4.2x | no |
| 27 | [`d16b92e5`](https://github.com/earendil-works/pi/commit/d16b92e5605cce856db1ed013cb97c3d78ec4d53) | fix(p4): the shell's startup folders' watch tells its folder's o | fail | 741/748 | **99.1%** | 7 | 106.4s | 2.4x | no |
| 28 | [`f6dd8040`](https://github.com/earendil-works/pi/commit/f6dd80407e8ce97ec64fb36c38e92b6b5ecd84b5) | chore(env): build the pi-env daemon with Rust 1.100.1 (#13107) | fail | 741/748 | **99.1%** | 7 | 60.1s | 4.2x | no |
| 29 | [`1b7d55b9`](https://github.com/earendil-works/pi/commit/1b7d55b99f1995d5dc64970abad9d5047ae874be) | fix(p4): a tool step's code keeps its lines whole, scrolling sid | fail | 741/748 | **99.1%** | 7 | 56.7s | 4.5x | no |
| 30 | [`7ca3db4a`](https://github.com/earendil-works/pi/commit/7ca3db4a465dc4a88434770ae9ac27b2fa682575) | fix(env): build:daemon runs cargo from daemon/, so rustup takes  | fail | 257/748 | **34.4%** | 491 | 145.5s | 1.8x | yes |
| 31 | [`39d7b790`](https://github.com/earendil-works/pi/commit/39d7b7900adf6911e4a30ca979d256de51674887) | fix(p4): every built-in open control inside a pane is a link or  | fail | 741/748 | **99.1%** | 7 | 62.0s | 4.1x | no |
| 32 | [`a682bff6`](https://github.com/earendil-works/pi/commit/a682bff640b56368ad0d6bde37e89824b39595f4) | docs(p4): the two new links say how a link goes (the page's one  | pass | 258/748 | **34.5%** | 490 | 169.7s | 1.5x | no |
| 33 | [`256bda3d`](https://github.com/earendil-works/pi/commit/256bda3d90fd4ad11b3cd109fdeda638d6504f36) | feat(p4): the Files text viewer colors a file in the language it | pass | 742/748 | **99.2%** | 6 | 55.2s | 4.6x | no |
| 34 | [`8c7aea3f`](https://github.com/earendil-works/pi/commit/8c7aea3f5290311dfbaad53a4eef1dd858b6af96) | docs(p4): the Files viewers' row points at ERNDL-1659 for what r | pass | 742/748 | **99.2%** | 6 | 53.4s | 4.8x | no |
| 35 | [`5d5ea25a`](https://github.com/earendil-works/pi/commit/5d5ea25ae314b0230218c20dfd1f62057456d14e) | fix(p4): code colors keep a selection in a line past Shiki's lim | pass | 742/748 | **99.2%** | 6 | 88.0s | 2.9x | no |
| 36 | [`283c5a03`](https://github.com/earendil-works/pi/commit/283c5a038b7dfcc63ba010133b1cec18f231f7e6) | fix(p4): live resize of the macOS app no longer restyles the who | pass | 742/748 | **99.2%** | 6 | 55.0s | 4.6x | no |
| 37 | [`e430e809`](https://github.com/earendil-works/pi/commit/e430e8099f6ec41e6572ff51a106481243de3481) | fix(p4): a refused Sign in again of a model provider says why in | pass | 742/748 | **99.2%** | 6 | 55.6s | 4.6x | no |
| 38 | [`e28a2d78`](https://github.com/earendil-works/pi/commit/e28a2d785e31633b70dcef9ff00fba0af9d2168b) | fix(p4): the files mutation for a relative tool path names spot. | pass | 143/750 | **19.1%** | 607 | 167.7s | 1.5x | no |
| 39 | [`08ea79ea`](https://github.com/earendil-works/pi/commit/08ea79ea6c890e5a049aea65efafd4afd8e3e9d2) | fix(p4): German for the transcript's failed-load messages | pass | 744/750 | **99.2%** | 6 | 58.6s | 4.3x | no |
| 40 | [`c0cd79a2`](https://github.com/earendil-works/pi/commit/c0cd79a21a33237d36ccdcc8a1f5ea633c928fd4) | fix(chord): a second lost worker link within a minute fails the  | pass | 251/750 | **33.5%** | 499 | 231.3s | 1.1x | no |
| 41 | [`ce08baac`](https://github.com/earendil-works/pi/commit/ce08baac3655629e0ccc26a4dab2830d2b027c6e) | docs(p4): testing.md's assert-operands coverage names conditions | pass | 744/750 | **99.2%** | 6 | 62.0s | 4.1x | no |
| 42 | [`3b6288d8`](https://github.com/earendil-works/pi/commit/3b6288d8d56ec474adbecdadb2883314bac3b689) | fix(p4): the model provider linked to Global Radius is named Rad | pass | 744/750 | **99.2%** | 6 | 56.4s | 4.5x | no |
| 43 | [`1715e57b`](https://github.com/earendil-works/pi/commit/1715e57b937824e8d892d31a32f45ba526b46f9e) | fix(p4): a shown terminal reconnects across an apply or a restar | pass | 744/750 | **99.2%** | 6 | 86.4s | 2.9x | no |
| 44 | [`0c67f911`](https://github.com/earendil-works/pi/commit/0c67f9118fade7db71508ac7b15ff258e734a5f2) | feat(p4): a place's Settings face folds a kind group open in pla | pass | 147/751 | **19.6%** | 604 | 208.7s | 1.2x | no |
| 45 | [`20b4a900`](https://github.com/earendil-works/pi/commit/20b4a900e32671a55b7623c38bbf88a5814cbc14) | feat(p4): page stand-ins record the frames the page sends, with  | pass | 745/751 | **99.2%** | 6 | 62.1s | 4.1x | no |
| 46 | [`e6298af5`](https://github.com/earendil-works/pi/commit/e6298af51b2240ace2d87edd637a10f045be8ca8) | fix(p4): forwards' followers no longer get every forward again a | pass | 745/751 | **99.2%** | 6 | 61.9s | 4.1x | no |
| 47 | [`42280a84`](https://github.com/earendil-works/pi/commit/42280a84f62d8155dadca6ea3e3c49e2af64c164) | test(p4): drop the page stand-in cases that refuse a call (memor | pass | 745/751 | **99.2%** | 6 | 57.3s | 4.4x | no |
| 48 | [`73180a22`](https://github.com/earendil-works/pi/commit/73180a22aab6da688ef9e6953d225a9293b1c0c6) | docs(p4): base.md names the frames log as PageStandIns.frames, a | pass | 745/751 | **99.2%** | 6 | 54.2s | 4.7x | no |
| 49 | [`9ef428cf`](https://github.com/earendil-works/pi/commit/9ef428cff73a99357445e19296be508f155f8e39) | fix(p4): a thing row the reader isn't let in on opens its Settin | pass | 745/751 | **99.2%** | 6 | 92.2s | 2.8x | no |
| 50 | [`77bd9026`](https://github.com/earendil-works/pi/commit/77bd9026b6c4e48a8fd57c2167b78c8424746d12) | fix(p4-mac): the smoke test reads the payload's code from payloa | pass | 745/751 | **99.2%** | 6 | 62.4s | 4.1x | no |
