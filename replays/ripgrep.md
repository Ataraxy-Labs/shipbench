# BurntSushi/ripgrep (50 Real Consecutive PRs)

Upstream: https://github.com/BurntSushi/ripgrep  
Base commit: `5cc1d69c` (26 test units, full baseline: `92.5s`)

## Highlighted Terminal Replays

### PR #24: `1572a40f` (61.5% skipped)

Commit: [1572a40f](https://github.com/BurntSushi/ripgrep/commit/1572a40f3b678bcd4c021f1b8d67e6e2162e643e) chore: fix typo (#3402)

```text
$ git checkout -b pr-24 1572a40f
$ land merge pr-24 --onto main
landed:  pr-24
tests:   16 carried, 10 ran / 26 total (61.5% skipped)
wall:    2.9s (full suite baseline: 92.5s, 31.9x faster)
```

### PR #40: `6664fc5a` (61.5% skipped)

Commit: [6664fc5a](https://github.com/BurntSushi/ripgrep/commit/6664fc5ac4b604b34b2617e82184e4a9a1cf0267) chore: add git-cliff configuration (#3624)

```text
$ git checkout -b pr-40 6664fc5a
$ land merge pr-40 --onto main
landed:  pr-40
tests:   16 carried, 10 ran / 26 total (61.5% skipped)
wall:    16.0s (full suite baseline: 92.5s, 5.8x faster)
```

### PR #43: `574b2049` (61.5% skipped)

Commit: [574b2049](https://github.com/BurntSushi/ripgrep/commit/574b20493bcf6f20c1aea43d4b3b9952fc3ee17f) chore: fix release (#3625)

```text
$ git checkout -b pr-43 574b2049
$ land merge pr-43 --onto main
landed:  pr-43
tests:   16 carried, 10 ran / 26 total (61.5% skipped)
wall:    16.5s (full suite baseline: 92.5s, 5.6x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`41d3959a`](https://github.com/BurntSushi/ripgrep/commit/41d3959a80570725e8c7ac887099721718ee4bc4) | fix(globset): exclude path separator from character classes (#27 | pass | 9/26 | **34.6%** | 17 | 35.8s | 2.6x | no |
| 2 | [`97059eac`](https://github.com/BurntSushi/ripgrep/commit/97059eacb64e6cd09a11ed362f7d54e7b2a7cd29) | chore: use split_at() in parse_human_readable_size() (#3545) | pass | 12/26 | **46.2%** | 14 | 32.5s | 2.8x | no |
| 3 | [`e2b508de`](https://github.com/BurntSushi/ripgrep/commit/e2b508de363c9f16fff2a6bb50e8692287cba015) | perf: honor custom line terminators in the regex engine (#2832) | pass | 8/26 | **30.8%** | 18 | 30.7s | 3.0x | no |
| 4 | [`9da8cc71`](https://github.com/BurntSushi/ripgrep/commit/9da8cc711efd9deb8eee3718509ed7acd1a132bb) | docs(ignore): document git divergence in matched_path_or_any_par | pass | 15/26 | **57.7%** | 11 | 19.6s | 4.7x | no |
| 5 | [`fe785631`](https://github.com/BurntSushi/ripgrep/commit/fe7856312065079a3fbd996add8e139dd2de370a) | chore: update dependencies | pass | 0/26 | **0.0%** | 26 | 49.0s | 1.9x | yes |
| 6 | [`4e588dd8`](https://github.com/BurntSushi/ripgrep/commit/4e588dd8b27693797984a71ee62aea1a9013c23b) | chore: add ninja type (#3537) | pass | 14/26 | **53.8%** | 12 | 27.8s | 3.3x | no |
| 7 | [`42a4be1c`](https://github.com/BurntSushi/ripgrep/commit/42a4be1cb373deb0683b638ac0de120c2963af14) | fix(ignore): detect symlink loops above the search root (#3534) | pass | 14/26 | **53.8%** | 12 | 21.0s | 4.4x | no |
| 8 | [`ac063229`](https://github.com/BurntSushi/ripgrep/commit/ac063229eb02e50448cc53ed5410ddb4e6002b07) | build: delay-load userenv.dll on Windows MSVC (#3620) | pass | 0/26 | **0.0%** | 26 | 44.4s | 2.1x | no |
| 9 | [`138deed3`](https://github.com/BurntSushi/ripgrep/commit/138deed3a84cb1e2a4fe015cc3963a00633574b1) | fix: don't compare against stdout when it's a pipe on Windows (# | pass | 14/26 | **53.8%** | 12 | 21.1s | 4.4x | no |
| 10 | [`61f43ca6`](https://github.com/BurntSushi/ripgrep/commit/61f43ca6f29e64afc31792e94d855c6800db12dd) | fix: sanitize paths by removing control codes in output (#2958) | pass | 0/26 | **0.0%** | 26 | 42.2s | 2.2x | no |
| 11 | [`a3ae2f42`](https://github.com/BurntSushi/ripgrep/commit/a3ae2f42a5f6cdc45e850d7d8aa75b3d1c294fea) | feat: add new `-G/--glob-not` flag for negating `-g/--glob` (#35 | pass | 16/26 | **61.5%** | 10 | 19.4s | 4.8x | no |
| 12 | [`b466c0b8`](https://github.com/BurntSushi/ripgrep/commit/b466c0b8e53b2f59ca80e611f62f7d5a91a8be5d) | fix: treat lone `!` gitignore line as a no-op (#3527) | pass | 14/26 | **53.8%** | 12 | 22.6s | 4.1x | no |
| 13 | [`02baf1e5`](https://github.com/BurntSushi/ripgrep/commit/02baf1e5bf47526aa9b12a2ee241fdce152ca183) | fix: separate Scheme from Lisp file types (#3484) | pass | 14/26 | **53.8%** | 12 | 23.4s | 4.0x | no |
| 14 | [`203b24c6`](https://github.com/BurntSushi/ripgrep/commit/203b24c62906aa0db9418719b3b12e89694efd93) | docs: emit .TP for each flag entry to generate linkable anchors  | pass | 16/26 | **61.5%** | 10 | 22.9s | 4.0x | no |
| 15 | [`96fbf60f`](https://github.com/BurntSushi/ripgrep/commit/96fbf60f427d206681e013dbadb0cff962460b1d) | chore: erase reader type R behind &mut dyn io::Read in search_re | pass | 10/26 | **38.5%** | 16 | 26.8s | 3.5x | no |
| 16 | [`76b7708a`](https://github.com/BurntSushi/ripgrep/commit/76b7708a797f84a9c8c781854358dadd08ad536b) | fix: detect compressed files by magic number, not just extension | pass | 12/26 | **46.2%** | 14 | 21.4s | 4.3x | no |
| 17 | [`190b87ea`](https://github.com/BurntSushi/ripgrep/commit/190b87ea6c473e844664cb47f5781efc2e396e19) | chore: add more PowerShell file types and aliases (#3512) | pass | 14/26 | **53.8%** | 12 | 26.5s | 3.5x | no |
| 18 | [`8bc7a7a6`](https://github.com/BurntSushi/ripgrep/commit/8bc7a7a6b56038a9d58b15febdf3d8ac6b6f15da) | fix: parse trailing spaces correctly in gitignore patterns (#347 | pass | 14/26 | **53.8%** | 12 | 23.7s | 3.9x | no |
| 19 | [`248ec5d5`](https://github.com/BurntSushi/ripgrep/commit/248ec5d50573f25117ae3a65a74658f1870a6920) | feat: add nushell completions via `--generate complete-nushell`  | pass | 16/26 | **61.5%** | 10 | 25.9s | 3.6x | no |
| 20 | [`8447171e`](https://github.com/BurntSushi/ripgrep/commit/8447171eac5e0ee52078918d0e367a2686bb0a74) | docs: clarify that the `-r/--replace` flag is not recursive sear | pass | 16/26 | **61.5%** | 10 | 25.2s | 3.7x | no |
| 21 | [`4961cab7`](https://github.com/BurntSushi/ripgrep/commit/4961cab7c2b31106e03b1925c1600d3f16582bf8) | chore: add tests for `DecompressionMatcher` in `grep-cli` (#3493 | pass | 12/26 | **46.2%** | 14 | 20.1s | 4.6x | no |
| 22 | [`ec5b0859`](https://github.com/BurntSushi/ripgrep/commit/ec5b085980a704c78b66e2bee88bd943c51db6c7) | docs: remove `$` prompt symbols from README code blocks (#3323) | pass | 0/26 | **0.0%** | 26 | 43.5s | 2.1x | no |
| 23 | [`6a4844c6`](https://github.com/BurntSushi/ripgrep/commit/6a4844c6fcbf4b628946ff99bb1fe389967f1da4) | docs: update guide examples for a more recent release (#3448) | pass | 16/26 | **61.5%** | 10 | 16.5s | 5.6x | no |
| 24 | [`1572a40f`](https://github.com/BurntSushi/ripgrep/commit/1572a40f3b678bcd4c021f1b8d67e6e2162e643e) | chore: fix typo (#3402) | pass | 16/26 | **61.5%** | 10 | 2.9s | 31.9x | no |
| 25 | [`9b90d7c7`](https://github.com/BurntSushi/ripgrep/commit/9b90d7c75615d819b08c182ec05a50384b4d2848) | chore: fix grammar in FAQ (#3388) | pass | 16/26 | **61.5%** | 10 | 18.2s | 5.1x | no |
| 26 | [`f6e76231`](https://github.com/BurntSushi/ripgrep/commit/f6e762317bc2482149f482edfa4175633e169293) | chore: remove stale io_error link (#3383) | pass | 0/26 | **0.0%** | 26 | 39.7s | 2.3x | no |
| 27 | [`704b4f15`](https://github.com/BurntSushi/ripgrep/commit/704b4f15e75d521215711dde9ba22eb98dda632e) | chore: remove unused entry from excluded paths (#3381) | pass | 0/26 | **0.0%** | 26 | 45.2s | 2.0x | yes |
| 28 | [`4fc25435`](https://github.com/BurntSushi/ripgrep/commit/4fc2543538913ca5f912e0c3a4c48267f6296f92) | chore: fix typo (#3365) | pass | 0/26 | **0.0%** | 26 | 2.1s | 44.9x | no |
| 29 | [`a75574de`](https://github.com/BurntSushi/ripgrep/commit/a75574dea43e7d8a9ae8058d186081825dc7d8c9) | chore: match additional lockfiles for lock type (#3362) | pass | 14/26 | **53.8%** | 12 | 28.3s | 3.3x | no |
| 30 | [`3860ead1`](https://github.com/BurntSushi/ripgrep/commit/3860ead1e5b8ea614ef417b28f8e0ab869ab91f4) | fix: `--json` should emit multiple matches in multiline mode (#1 | pass | 12/26 | **46.2%** | 14 | 24.4s | 3.8x | no |
| 31 | [`4065a9e9`](https://github.com/BurntSushi/ripgrep/commit/4065a9e951fd820ef64818d77eb95de7163cbdf0) | fix: separate flags from paths in decompression commands (#3222) | pass | 13/26 | **50.0%** | 13 | 24.5s | 3.8x | no |
| 32 | [`96cc4fb8`](https://github.com/BurntSushi/ripgrep/commit/96cc4fb8018301a75d2bae8dc14859cb12c67873) | feat: add Zed hyperlink alias (#3255) | pass | 12/26 | **46.2%** | 14 | 24.3s | 3.8x | no |
| 33 | [`13e02442`](https://github.com/BurntSushi/ripgrep/commit/13e024427a291fc90c1d7310d00b5f6218fe3aef) | chore: add support for C3 programming language (#3253) | pass | 14/26 | **53.8%** | 12 | 24.9s | 3.7x | no |
| 34 | [`109c4007`](https://github.com/BurntSushi/ripgrep/commit/109c400704e514fdc5cd951011b7354f3ef528a1) | feat: add POSIX character class support in bracket expressions ( | pass | 0/26 | **0.0%** | 26 | 45.3s | 2.0x | no |
| 35 | [`b7ff4054`](https://github.com/BurntSushi/ripgrep/commit/b7ff405419b89bdac46ddaa1a5237287e4356266) | chore: add Toit language support (#3265) | pass | 14/26 | **53.8%** | 12 | 24.1s | 3.8x | no |
| 36 | [`d2253901`](https://github.com/BurntSushi/ripgrep/commit/d225390134dcf45fbf8d928983aca7b4bd04eda5) | chore: replace the link of 1995-watson.pdf due to previous one i | pass | 16/26 | **61.5%** | 10 | 18.8s | 4.9x | no |
| 37 | [`855d9d30`](https://github.com/BurntSushi/ripgrep/commit/855d9d30b551261d82912556897d0df1fe33936e) | chore: address clippy::clone_on_copy and clippy::search_is_some  | pass | 8/26 | **30.8%** | 18 | 23.7s | 3.9x | no |
| 38 | [`5302ffae`](https://github.com/BurntSushi/ripgrep/commit/5302ffaeb2d8b582603f5c88bf352d4c631cf684) | feat: add `--max-bytes` flag to limit bytes per file (#3035) | pass | 10/26 | **38.5%** | 16 | 25.2s | 3.7x | no |
| 39 | [`f831189d`](https://github.com/BurntSushi/ripgrep/commit/f831189dc54701fe93dd8764de2c28723e744293) | feat: add --in/--in0 flags for reading file paths (#273) | pass | 16/26 | **61.5%** | 10 | 20.2s | 4.6x | no |
| 40 | [`6664fc5a`](https://github.com/BurntSushi/ripgrep/commit/6664fc5ac4b604b34b2617e82184e4a9a1cf0267) | chore: add git-cliff configuration (#3624) | pass | 16/26 | **61.5%** | 10 | 16.0s | 5.8x | no |
| 41 | [`d095d52d`](https://github.com/BurntSushi/ripgrep/commit/d095d52d8850cf0ee2afd5ad8fcf23c0e139518c) | chore: remove `push.tags` trigger for crate publishing | pass | 16/26 | **61.5%** | 10 | 18.6s | 5.0x | no |
| 42 | [`8493ee39`](https://github.com/BurntSushi/ripgrep/commit/8493ee39ef5de51e8ecaddd1c1f26532b25111c4) | chore: make it possible to run the release workflow manually | pass | 16/26 | **61.5%** | 10 | 16.6s | 5.6x | no |
| 43 | [`574b2049`](https://github.com/BurntSushi/ripgrep/commit/574b20493bcf6f20c1aea43d4b3b9952fc3ee17f) | chore: fix release (#3625) | pass | 16/26 | **61.5%** | 10 | 16.5s | 5.6x | no |
| 44 | [`9c49a258`](https://github.com/BurntSushi/ripgrep/commit/9c49a258944543082630246983b373525bb9f851) | fix: fall back past MAX_LOOK_AHEAD in multi-line match discovery | pass | 12/26 | **46.2%** | 14 | 24.5s | 3.8x | no |
| 45 | [`0856f397`](https://github.com/BurntSushi/ripgrep/commit/0856f3971e9f0bd987282dfec64494e9e03e860d) | chore: pin `cargo-deb` installation | pass | 16/26 | **61.5%** | 10 | 25.4s | 3.7x | no |
| 46 | [`b6744106`](https://github.com/BurntSushi/ripgrep/commit/b674410666d5aa3fd66c9d4683791ae811fe4fae) | feat: support RIPGREP_THREADS environment variable (#3317) | pass | 16/26 | **61.5%** | 10 | 26.9s | 3.4x | no |
| 47 | [`c4fc789b`](https://github.com/BurntSushi/ripgrep/commit/c4fc789beded6b4ad1232e5b0a66c99ee06dd282) | chore: update dependencies | pass | 0/26 | **0.0%** | 26 | 44.1s | 2.1x | yes |
| 48 | [`669cb4c7`](https://github.com/BurntSushi/ripgrep/commit/669cb4c755db20b26c3af3d923c042ae224c7496) | chore(release): 16.0.0 | pass | 0/26 | **0.0%** | 26 | 45.6s | 2.0x | yes |
| 49 | [`4a51093f`](https://github.com/BurntSushi/ripgrep/commit/4a51093f78bfbef86d89275f4916fd6b6039fe9e) | chore: update homebrew tap | pass | 16/26 | **61.5%** | 10 | 20.9s | 4.4x | no |
| 50 | [`3e85c6c1`](https://github.com/BurntSushi/ripgrep/commit/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f) | fix: clear trailing backgrounds after colored matches (#3630) | pass | 12/26 | **46.2%** | 14 | 28.3s | 3.3x | no |
