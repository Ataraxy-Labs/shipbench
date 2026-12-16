# pingdotgg/t3code (50 Real Consecutive PRs)

Upstream: https://github.com/pingdotgg/t3code  
Base commit: `62de746e` (1257 test units, full baseline: `641.4s`)

## Highlighted Terminal Replays

### PR #5: `80f22363` (99.0% skipped)

Commit: [80f22363](https://github.com/pingdotgg/t3code/commit/80f223636541c7bd67ff4cbbb92d0908115c4493) fix(mobile-nitro): saving the review scope no longer chains on the synchronous preferences load (#53989)

```text
$ git checkout -b pr-5 80f22363
$ land merge pr-5 --onto main
landed:  pr-5
tests:   1244 carried, 13 ran / 1257 total (99.0% skipped)
wall:    73.0s (full suite baseline: 641.4s, 8.8x faster)
```

### PR #44: `249c01bb` (98.7% skipped)

Commit: [249c01bb](https://github.com/pingdotgg/t3code/commit/249c01bb1e295117f0a95259c545c54c78935dd8) feat(mobile): blur content progressively under iOS top bars (#54003)

```text
$ git checkout -b pr-44 249c01bb
$ land merge pr-44 --onto main
landed:  pr-44
tests:   1243 carried, 16 ran / 1259 total (98.7% skipped)
wall:    199.6s (full suite baseline: 641.4s, 3.2x faster)
```

### PR #10: `2aebaf37` (98.6% skipped)

Commit: [2aebaf37](https://github.com/pingdotgg/t3code/commit/2aebaf3766a8eec73f4df6d8c1c5217c5d2d2437) fix(mobile): polish Android layout, search bar, toggles, and archive state (#52144)

```text
$ git checkout -b pr-10 2aebaf37
$ land merge pr-10 --onto main
landed:  pr-10
tests:   1239 carried, 18 ran / 1257 total (98.6% skipped)
wall:    162.5s (full suite baseline: 641.4s, 3.9x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`357270ad`](https://github.com/pingdotgg/t3code/commit/357270ad7bdae7eff99ed0a55371b237f83b06ca) | feat(web): diff panel opens on the scope you picked last (#53158 | pass | 1011/1257 | **80.4%** | 246 | 226.1s | 2.8x | no |
| 2 | [`ee6286e1`](https://github.com/pingdotgg/t3code/commit/ee6286e18df441e3fc75fd36ab99754ce62c28e4) | fix(web): the highlighted surface in an empty right panel shows  | pass | 1023/1257 | **81.4%** | 234 | 139.1s | 4.6x | no |
| 3 | [`36697b50`](https://github.com/pingdotgg/t3code/commit/36697b5046fb6d6e2079a514dd18f91b2b2c3fe7) | feat(web): find text in the terminal with Cmd+F (Ctrl+Shift+F of | pass | 657/1257 | **52.3%** | 600 | 136.3s | 4.7x | no |
| 4 | [`9780455a`](https://github.com/pingdotgg/t3code/commit/9780455a83927684976abc1f74983e0f9c368a68) | feat(cli): change a thread's provider and model with t3 thread c | pass | 1167/1257 | **92.8%** | 90 | 111.2s | 5.8x | no |
| 5 | [`80f22363`](https://github.com/pingdotgg/t3code/commit/80f223636541c7bd67ff4cbbb92d0908115c4493) | fix(mobile-nitro): saving the review scope no longer chains on t | pass | 1244/1257 | **99.0%** | 13 | 73.0s | 8.8x | no |
| 6 | [`e941ec9f`](https://github.com/pingdotgg/t3code/commit/e941ec9f41787eabae570e77562176e69493485f) | feat(mobile): add project filter to Issues view (#52120) | pass | 1237/1257 | **98.4%** | 20 | 199.9s | 3.2x | no |
| 7 | [`c9412447`](https://github.com/pingdotgg/t3code/commit/c9412447f04b72161aa7342f6db8601a16fe587e) | feat(providers): add background compaction for Pi and OpenCode 1 | pass | 605/1257 | **48.1%** | 652 | 178.0s | 3.6x | no |
| 8 | [`9188b052`](https://github.com/pingdotgg/t3code/commit/9188b0524ef6c48bea1a28f89faa9b2633a25faa) | fix(web): the highlighted stashed prompt shows in high contrast  | pass | 1024/1257 | **81.5%** | 233 | 123.5s | 5.2x | no |
| 9 | [`28b10a3a`](https://github.com/pingdotgg/t3code/commit/28b10a3a4944b89d5d51e64a98a6688bb62cabbe) | fix(server): delegated children start on your starred model, not | pass | 1215/1257 | **96.7%** | 42 | 77.4s | 8.3x | no |
| 10 | [`2aebaf37`](https://github.com/pingdotgg/t3code/commit/2aebaf3766a8eec73f4df6d8c1c5217c5d2d2437) | fix(mobile): polish Android layout, search bar, toggles, and arc | pass | 1239/1257 | **98.6%** | 18 | 162.5s | 3.9x | no |
| 11 | [`a5199e2c`](https://github.com/pingdotgg/t3code/commit/a5199e2c6ed8907841ae3c0d98292e3ee8daeeeb) | fix(web): dragging a sweep out of the list no longer settles or  | pass | 1024/1257 | **81.5%** | 233 | 134.9s | 4.8x | no |
| 12 | [`a307085d`](https://github.com/pingdotgg/t3code/commit/a307085db28ed951f7d803d83a8259cbba188bcb) | fix(server,web): prevent worktree cleanup git output overflows a | pass | 840/1257 | **66.8%** | 417 | 108.6s | 5.9x | no |
| 13 | [`c22e61f7`](https://github.com/pingdotgg/t3code/commit/c22e61f7a7813eff12c970945ea3f42bc49361a6) | fix(web): separate the microphone and send buttons (#53995) | pass | 1022/1257 | **81.3%** | 235 | 126.4s | 5.1x | no |
| 14 | [`665d77d6`](https://github.com/pingdotgg/t3code/commit/665d77d6acc9957a3ebe1226e3f5b45e1646ad73) | fix(server): reject out-of-range t3_thread_wait timeouts and tri | pass | 1162/1257 | **92.4%** | 95 | 82.9s | 7.7x | no |
| 15 | [`2ba6274b`](https://github.com/pingdotgg/t3code/commit/2ba6274be69f56ed2bedaf3ce005ea4dcb9bb724) | fix(server): linked-environment task results report their option | pass | 1215/1257 | **96.7%** | 42 | 81.9s | 7.8x | no |
| 16 | [`a91ed384`](https://github.com/pingdotgg/t3code/commit/a91ed384afe4d3f00cc1e12651cabc7999b2e812) | fix(web): image annotation stroke colours show in high contrast  | pass | 1022/1257 | **81.3%** | 235 | 173.5s | 3.7x | no |
| 17 | [`033ddadc`](https://github.com/pingdotgg/t3code/commit/033ddadca9252b6d2d19fa55b7c9d30ec6c3f18b) | fix(server): a resumed native subagent's thread un-settles while | pass | 677/1257 | **53.9%** | 580 | 106.9s | 6.0x | no |
| 18 | [`90e275a0`](https://github.com/pingdotgg/t3code/commit/90e275a07a0a19b55e5340ef1e17333d08b59e3e) | feat: pasting a pull request URL into pull request search opens  | pass | 983/1257 | **78.2%** | 274 | 202.0s | 3.2x | no |
| 19 | [`31a79a56`](https://github.com/pingdotgg/t3code/commit/31a79a56dc9d418a654c26b94ea83f936b9c8524) | fix(web): lay stack layer titles out by their text direction (#5 | pass | 657/1258 | **52.2%** | 601 | 123.9s | 5.2x | no |
| 20 | [`aeb638c8`](https://github.com/pingdotgg/t3code/commit/aeb638c8ccbe4b74a6305627612ae2eecd4e3fa8) | fix(web): colour pickers show their colours in high contrast mod | pass | 1023/1258 | **81.3%** | 235 | 99.8s | 6.4x | no |
| 21 | [`47ea2011`](https://github.com/pingdotgg/t3code/commit/47ea20114e272efa7710beb7e07254eda0e43fd0) | fix(web): Find in rendered Markdown starts on the first visible  | pass | 1022/1258 | **81.2%** | 236 | 109.7s | 5.8x | no |
| 22 | [`b202ad0b`](https://github.com/pingdotgg/t3code/commit/b202ad0b2a3b985b03d719d38d7f2c4184b81c9a) | fix(desktop): dev app no longer respawns in a loop and steals fo | pass | 1226/1258 | **97.5%** | 32 | 74.4s | 8.6x | no |
| 23 | [`1e7b9f46`](https://github.com/pingdotgg/t3code/commit/1e7b9f4637ccee54d5607b154c3fa1077da62cb8) | fix(web): count each provider once across machines (#53973) | pass | 1013/1258 | **80.5%** | 245 | 126.8s | 5.1x | no |
| 24 | [`4da26d01`](https://github.com/pingdotgg/t3code/commit/4da26d0149174ac253bac3b517562617c78a73cd) | fix(web): an issue title in the detail panel reads right to left | pass | 1020/1258 | **81.1%** | 238 | 110.9s | 5.8x | no |
| 25 | [`80995084`](https://github.com/pingdotgg/t3code/commit/8099508415384bedfa95227c042657424ba62386) | fix(shared): preview XML external entity attachments as text (#5 | pass | 855/1258 | **68.0%** | 403 | 133.8s | 4.8x | no |
| 26 | [`f301016c`](https://github.com/pingdotgg/t3code/commit/f301016c743c7e586fd17c2fed7f6655ab3172c5) | feat(web): thread pop-outs open files, diffs and the terminal in | pass | 0/1258 | **0.0%** | 1258 | 568.0s | 1.1x | no |
| 27 | [`59f7df54`](https://github.com/pingdotgg/t3code/commit/59f7df5494f471b0fba3736fc6e430faba11d50c) | fix(web): provider accent colours show in high contrast mode (#5 | pass | 1022/1258 | **81.2%** | 236 | 156.7s | 4.1x | no |
| 28 | [`7c0420f2`](https://github.com/pingdotgg/t3code/commit/7c0420f2971e9b03c42923674ea5e4bb1963dd0a) | fix(pi): whitespace-only text blocks no longer show as "(empty r | pass | 1231/1258 | **97.8%** | 27 | 73.5s | 8.7x | no |
| 29 | [`7fb43516`](https://github.com/pingdotgg/t3code/commit/7fb43516ad2b6876ce1c31d1c187d9bb74961052) | fix(shared): licence and copying file attachments preview as tex | pass | 855/1258 | **68.0%** | 403 | 183.7s | 3.5x | no |
| 30 | [`b053e816`](https://github.com/pingdotgg/t3code/commit/b053e816960bdec6f23bb7ab85c34ee13cd68b10) | fix(server): block competing starts during legacy service update | pass | 703/1258 | **55.9%** | 555 | 112.2s | 5.7x | no |
| 31 | [`3cc5aa27`](https://github.com/pingdotgg/t3code/commit/3cc5aa270d81899ec1b9820df9de7791886d0f6f) | fix(web): the open draft stays marked in the sidebar in high con | pass | 1023/1258 | **81.3%** | 235 | 142.6s | 4.5x | no |
| 32 | [`e4eacd79`](https://github.com/pingdotgg/t3code/commit/e4eacd797dc5af00aa5e700bf3a1a25057444da2) | fix(web): the open sheet tab in spreadsheet previews shows in hi | pass | 1023/1258 | **81.3%** | 235 | 132.8s | 4.8x | no |
| 33 | [`7289d324`](https://github.com/pingdotgg/t3code/commit/7289d3243567d0331fe58805db17135e15070b1a) | fix(shared): preview desktop entry attachments as text on Linux  | pass | 855/1258 | **68.0%** | 403 | 157.2s | 4.1x | no |
| 34 | [`4ce65c3f`](https://github.com/pingdotgg/t3code/commit/4ce65c3f726bb88961e1f56fdfd5120d34fd48a3) | fix(client-runtime): a moved thread's copy stays hidden when its | pass | 916/1258 | **72.8%** | 342 | 176.3s | 3.6x | no |
| 35 | [`43280ec6`](https://github.com/pingdotgg/t3code/commit/43280ec66b020376d7cb9e32d1157b25cbc19b1c) | fix(provider-core): offer Update now behind Omarchy's account di | pass | 957/1258 | **76.1%** | 301 | 93.4s | 6.9x | no |
| 36 | [`934147c8`](https://github.com/pingdotgg/t3code/commit/934147c857d2bf7aec4c92269e14048254176684) | fix(web): menu and list separators show in high contrast mode (# | pass | 899/1258 | **71.5%** | 359 | 213.9s | 3.0x | no |
| 37 | [`229314ac`](https://github.com/pingdotgg/t3code/commit/229314ac0ed92f2902d24118c0005d8d988b2786) | fix(provider-core): update the Bun install that owns the provide | pass | 957/1258 | **76.1%** | 301 | 86.7s | 7.4x | no |
| 38 | [`67ca9ea7`](https://github.com/pingdotgg/t3code/commit/67ca9ea7d3c6cda710fc4298285b0e7201b11ec4) | fix(server): failed turns keep their checkpoint and Edit from he | pass | 1104/1258 | **87.8%** | 154 | 89.2s | 7.2x | no |
| 39 | [`709781de`](https://github.com/pingdotgg/t3code/commit/709781de6aece68e8bc6b0737843f27e02d4a204) | fix(client-runtime): work-log commands show \u and \U escapes as | pass | 882/1258 | **70.1%** | 376 | 121.3s | 5.3x | no |
| 40 | [`c7d0a595`](https://github.com/pingdotgg/t3code/commit/c7d0a59533078c443dee41f4f5132fff169548f1) | fix(web): the selected pull request and issue rows show in high  | pass | 1023/1258 | **81.3%** | 235 | 263.3s | 2.4x | no |
| 41 | [`8f44ca3e`](https://github.com/pingdotgg/t3code/commit/8f44ca3e5680dc758bfdc4f40d703c77855196c5) | fix(web): trackpad pinch zooms the PDF preview (#54041) | pass | 1022/1258 | **81.2%** | 236 | 232.3s | 2.8x | no |
| 42 | [`3377e2b4`](https://github.com/pingdotgg/t3code/commit/3377e2b448c2ac0d5b5152aa45c2699dc996aae7) | fix(web): the current pull request guide stop shows in high cont | pass | 1023/1258 | **81.3%** | 235 | 160.4s | 4.0x | no |
| 43 | [`76e30113`](https://github.com/pingdotgg/t3code/commit/76e301134511cbdeb6853b00bab3c954e634e276) | fix(web): a right-to-left linked issue title reads right to left | pass | 657/1259 | **52.2%** | 602 | 169.4s | 3.8x | no |
| 44 | [`249c01bb`](https://github.com/pingdotgg/t3code/commit/249c01bb1e295117f0a95259c545c54c78935dd8) | feat(mobile): blur content progressively under iOS top bars (#54 | pass | 1243/1259 | **98.7%** | 16 | 199.6s | 3.2x | no |
| 45 | [`16e3e964`](https://github.com/pingdotgg/t3code/commit/16e3e96445d6d49ad3d95f57a4142d39f9851a07) | test(web): drop the flaky unsaved-comment-edit Timeline browser  | pass | 1025/1259 | **81.4%** | 234 | 160.6s | 4.0x | no |
| 46 | [`f52be6fa`](https://github.com/pingdotgg/t3code/commit/f52be6faaafbfeeb1d2eec0f018a61027a34afbb) | fix(web): the chosen connection type in Add environment shows in | pass | 1023/1259 | **81.2%** | 236 | 233.5s | 2.7x | no |
| 47 | [`2e0447e8`](https://github.com/pingdotgg/t3code/commit/2e0447e88a9d3f0529adca146104f1cf6b56311f) | fix(web): the chosen speed and Ultracode show in high contrast m | pass | 1023/1259 | **81.2%** | 236 | 147.3s | 4.4x | no |
| 48 | [`50ab01eb`](https://github.com/pingdotgg/t3code/commit/50ab01ebad2226ba6d43642758c72c26960b7f1c) | fix(web): keep unchanged image previews loaded during agent comm | pass | 1023/1259 | **81.2%** | 236 | 182.3s | 3.5x | no |
| 49 | [`eecdc4ac`](https://github.com/pingdotgg/t3code/commit/eecdc4ac0b11934cd64f65eb6b3d16b3c9fd1e0b) | fix(web): the current Workflows inbox row shows in high contrast | pass | 1023/1259 | **81.2%** | 236 | 136.0s | 4.7x | no |
| 50 | [`7da7ba43`](https://github.com/pingdotgg/t3code/commit/7da7ba434228a41a5d7e37ee70e0000707891e23) | fix(shared): preview GNUmakefile, Pipfile, Podfile, Caddyfile an | pass | 855/1259 | **67.9%** | 404 | 154.0s | 4.2x | no |
