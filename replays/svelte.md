# sveltejs/svelte (50 Real Consecutive PRs)

Upstream: https://github.com/sveltejs/svelte  
Base commit: `229443e4` (54 test units, full baseline: `91.6s`)

## Highlighted Terminal Replays

### PR #21: `653d2d02` (96.4% skipped)

Commit: [653d2d02](https://github.com/sveltejs/svelte/commit/653d2d0216a2c45b61b762421caaf0bd8b8104a4) chore: fix typos in comments (#19589)

```text
$ git checkout -b pr-21 653d2d02
$ land merge pr-21 --onto main
landed:  pr-21
tests:   54 carried, 2 ran / 56 total (96.4% skipped)
wall:    28.4s (full suite baseline: 91.6s, 3.2x faster)
```

### PR #23: `86864b2d` (91.1% skipped)

Commit: [86864b2d](https://github.com/sveltejs/svelte/commit/86864b2d947d6c500b50bff7703fc6807d4d43e8) chore: add regression test for derived re-runs while another batch is pending (#19080)

```text
$ git checkout -b pr-23 86864b2d
$ land merge pr-23 --onto main
landed:  pr-23
tests:   51 carried, 5 ran / 56 total (91.1% skipped)
wall:    25.5s (full suite baseline: 91.6s, 3.6x faster)
```

### PR #6: `c2b38189` (87.0% skipped)

Commit: [c2b38189](https://github.com/sveltejs/svelte/commit/c2b38189887e4c13effb5aa04c2668a7a6246a8e) fix: don't notify `SvelteMap` key trackers when an existing key's value is set (#19543)

```text
$ git checkout -b pr-6 c2b38189
$ land merge pr-6 --onto main
landed:  pr-6
tests:   47 carried, 7 ran / 54 total (87.0% skipped)
wall:    24.7s (full suite baseline: 91.6s, 3.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`ba40277f`](https://github.com/sveltejs/svelte/commit/ba40277f3e8d1500e8d48038c4bb2f877a233eb3) | fix: preserve await block context for synchronous thenables (#19 | pass | 26/54 | **48.1%** | 28 | 161.0s | 0.6x | no |
| 2 | [`801d8cfe`](https://github.com/sveltejs/svelte/commit/801d8cfe7866b6949b68647ee9ab908e7380be1f) | chore: use importNode everywhere (#19561) | pass | 6/54 | **11.1%** | 48 | 139.6s | 0.7x | no |
| 3 | [`74a4958c`](https://github.com/sveltejs/svelte/commit/74a4958cee2f6f9fdea1d3010fc86b98e02c4064) | fix: omit empty each fallback callbacks (#19321) | pass | 22/54 | **40.7%** | 32 | 133.1s | 0.7x | no |
| 4 | [`fa51651e`](https://github.com/sveltejs/svelte/commit/fa51651e92b11d09fb32a0e30e5fe8633edc91d8) | fix: keep clamped progress and meter values in sync (#19164) | pass | 26/54 | **48.1%** | 28 | 102.2s | 0.9x | no |
| 5 | [`cc040910`](https://github.com/sveltejs/svelte/commit/cc0409107f40795f7a012285ac23e8d503939fa0) | fix: exclude inherited properties from object rest destructuring | pass | 5/54 | **9.3%** | 49 | 26.7s | 3.4x | no |
| 6 | [`c2b38189`](https://github.com/sveltejs/svelte/commit/c2b38189887e4c13effb5aa04c2668a7a6246a8e) | fix: don't notify `SvelteMap` key trackers when an existing key' | pass | 47/54 | **87.0%** | 7 | 24.7s | 3.7x | no |
| 7 | [`f46576c9`](https://github.com/sveltejs/svelte/commit/f46576c9a766df5731a25b69aefcc17cd31c3959) | fix: ensure $inspect array deferral is exception-safe and nestin | pass | 18/54 | **33.3%** | 36 | 140.2s | 0.7x | no |
| 8 | [`858196d9`](https://github.com/sveltejs/svelte/commit/858196d93cc34b53bd105f0eb192e6c4626bad04) | fix: remove the closing quote of a quoted `this` when migrating  | pass | 22/54 | **40.7%** | 32 | 141.1s | 0.6x | no |
| 9 | [`d5c2268b`](https://github.com/sveltejs/svelte/commit/d5c2268b710243076f697a9fde16e8a3993ef73b) | fix: avoid connecting deriveds for unrecorded reads (#19228) | pass | 18/54 | **33.3%** | 36 | 25.2s | 3.6x | no |
| 10 | [`3a25a481`](https://github.com/sveltejs/svelte/commit/3a25a481a8aba171e9338b55225eaef10b455deb) | fix: migrate `let:` on a component without default slot content  | pass | 22/54 | **40.7%** | 32 | 25.9s | 3.5x | no |
| 11 | [`11571529`](https://github.com/sveltejs/svelte/commit/11571529cb04926ed801491800ddd380a9a2124c) | fix: validate snippets at runtime in development (#19540) | fail | 0/55 | **0.0%** | 55 | 46.9s | 2.0x | no |
| 12 | [`e01ceac1`](https://github.com/sveltejs/svelte/commit/e01ceac1e1625b0234f598d942c43830456bc9e0) | fix: add a migration task when a `children` prop would clash wit | fail | 23/55 | **41.8%** | 32 | 39.0s | 2.3x | no |
| 13 | [`c6cfa098`](https://github.com/sveltejs/svelte/commit/c6cfa098f117fc5d713b492847da32436afb332b) | fix: unset context before settling async expression deferreds (# | pass | 19/55 | **34.5%** | 36 | 24.5s | 3.7x | no |
| 14 | [`903292c7`](https://github.com/sveltejs/svelte/commit/903292c7ce30bf1e94c823cb9ea5995b1ca06a74) | docs: note that `$:` statements can see bound values before `onM | pass | 55/55 | **100.0%** | 0 | 5.1s | 17.9x | no |
| 15 | [`d7b1b85b`](https://github.com/sveltejs/svelte/commit/d7b1b85b1b27e7a26991b60b951a57bdecf089b5) | Version Packages (#19559) | pass | 0/55 | **0.0%** | 55 | 81.9s | 1.1x | yes |
| 16 | [`f73e5d1d`](https://github.com/sveltejs/svelte/commit/f73e5d1d3e93e45ba0400ae9097fb9a1d77aa521) | chore: remove unused USER_EFFECT flag (#19569) | pass | 19/55 | **34.5%** | 36 | 28.1s | 3.3x | no |
| 17 | [`dbfd31bc`](https://github.com/sveltejs/svelte/commit/dbfd31bc7057ad3a4159d4c1ac73fd877998cc82) | fix: account for private class syntax in browser support (#19201 | pass | 8/56 | **14.3%** | 48 | 24.6s | 3.7x | no |
| 18 | [`bf43070d`](https://github.com/sveltejs/svelte/commit/bf43070d94a8a2e60ab888a231f6b0ab587b78a6) | fix: defer scheduling effects in pending batches until they are  | pass | 20/56 | **35.7%** | 36 | 24.1s | 3.8x | no |
| 19 | [`d68a4013`](https://github.com/sveltejs/svelte/commit/d68a4013a3ebc110d50498f2fe7567b4e1f75572) | feat: read latest values in teardown functions with `$state.eage | fail | 20/56 | **35.7%** | 36 | 66.1s | 1.4x | no |
| 20 | [`fde8db74`](https://github.com/sveltejs/svelte/commit/fde8db7436c3a43eb3fa3f69de4e3cdee7409d62) | fix: prevent reentrant effect teardown during updates (#19577) | fail | 20/56 | **35.7%** | 36 | 45.6s | 2.0x | no |
| 21 | [`653d2d02`](https://github.com/sveltejs/svelte/commit/653d2d0216a2c45b61b762421caaf0bd8b8104a4) | chore: fix typos in comments (#19589) | pass | 54/56 | **96.4%** | 2 | 28.4s | 3.2x | no |
| 22 | [`09b3f114`](https://github.com/sveltejs/svelte/commit/09b3f11425b0f422169e2fa0b6fd77d62fe6a7fa) | fix: scope keyframe names followed by `!important` with no space | pass | 24/56 | **42.9%** | 32 | 35.0s | 2.6x | no |
| 23 | [`86864b2d`](https://github.com/sveltejs/svelte/commit/86864b2d947d6c500b50bff7703fc6807d4d43e8) | chore: add regression test for derived re-runs while another bat | pass | 51/56 | **91.1%** | 5 | 25.5s | 3.6x | no |
| 24 | [`4c184116`](https://github.com/sveltejs/svelte/commit/4c18411600e43aafd4a3d655546980d6a6c77373) | chore: add OSS Scanner configuration (#19607) | pass | 0/56 | **0.0%** | 56 | 76.7s | 1.2x | no |
| 25 | [`4968ce88`](https://github.com/sveltejs/svelte/commit/4968ce8817baac569860bcd970d21f0f33062c18) | chore: allocate batch callback maps lazily (#19603) | pass | 20/56 | **35.7%** | 36 | 32.0s | 2.9x | no |
| 26 | [`7b8e6f53`](https://github.com/sveltejs/svelte/commit/7b8e6f533baa306fc5d9d188b291ff117869de89) | chore: tweak oss scanner instructions (#19609) | pass | 56/56 | **100.0%** | 0 | 6.7s | 13.7x | no |
| 27 | [`52425451`](https://github.com/sveltejs/svelte/commit/52425451ee67c75fe8ea7cf6c073be207749c8ee) | docs: illustrate how to serve unsupported browsers (#19596) | pass | 56/56 | **100.0%** | 0 | 6.6s | 13.8x | no |
| 28 | [`fec930bb`](https://github.com/sveltejs/svelte/commit/fec930bbbf3beb2204f98bc8dcfd30642826c018) | chore: instruct agents not to clutter PRs with lint results etc  | pass | 56/56 | **100.0%** | 0 | 6.5s | 14.1x | no |
| 29 | [`a096d546`](https://github.com/sveltejs/svelte/commit/a096d546d72fc0cb7586a8f111724f3da8b4e6c6) | chore: bump typescript to version 6 (#18843) | pass | 0/56 | **0.0%** | 56 | 87.4s | 1.0x | yes |
| 30 | [`101eb9d8`](https://github.com/sveltejs/svelte/commit/101eb9d8f24012e9c8c9c6362ee25522177f5ce5) | chore: better agent instructions (#19624) | pass | 56/56 | **100.0%** | 0 | 6.6s | 13.8x | no |
| 31 | [`96f318c3`](https://github.com/sveltejs/svelte/commit/96f318c31ff3dbc8f75c3c55e38f12de07937e94) | fix: relax `Bindings` generic in `Component` to prevent giant un | pass | 2/56 | **3.6%** | 54 | 28.9s | 3.2x | yes |
| 32 | [`f8421cc4`](https://github.com/sveltejs/svelte/commit/f8421cc4263516ab253b3d4ebb383763ceee3054) | fix: preserve direct effect self-invalidation alongside deriveds | pass | 20/56 | **35.7%** | 36 | 26.5s | 3.5x | no |
| 33 | [`662c9dd7`](https://github.com/sveltejs/svelte/commit/662c9dd701f8fe42f88850577728f56d5bfc0ece) | docs: clarify the writable store start callback lifecycle (#1964 | pass | 56/56 | **100.0%** | 0 | 5.4s | 17.1x | no |
| 34 | [`b2b4550e`](https://github.com/sveltejs/svelte/commit/b2b4550e26f2f14e24004cabe372812ffa9ac8ca) | chore: ignore `flushSync` in async mode at invalid positions (#1 | pass | 0/57 | **0.0%** | 57 | 25.8s | 3.6x | no |
| 35 | [`9774d543`](https://github.com/sveltejs/svelte/commit/9774d54315906cdb6a607a524b294de1b6314f94) | fix: guard against null batch in schedule_effect (#18863) | pass | 20/57 | **35.1%** | 37 | 192.4s | 0.5x | no |
| 36 | [`4fd868f3`](https://github.com/sveltejs/svelte/commit/4fd868f3c26fe2bd68fb838247b02786ebf0f16f) | chore: warn that `flushSync` will become a no-op in invalid posi | pass | 20/57 | **35.1%** | 37 | 47.3s | 1.9x | no |
| 37 | [`88c259bd`](https://github.com/sveltejs/svelte/commit/88c259bd8929d9021434eb3d4df9f025a494af2d) | fix: avoid false reactivity loss warnings for eager and pending  | pass | 20/57 | **35.1%** | 37 | 27.7s | 3.3x | no |
| 38 | [`eebb426e`](https://github.com/sveltejs/svelte/commit/eebb426e01e6011c142a518f63b76f4812e3d909) | fix: unskip re-selected branches after eager block runs in sync  | pass | 20/57 | **35.1%** | 37 | 177.7s | 0.5x | no |
| 39 | [`9a52a406`](https://github.com/sveltejs/svelte/commit/9a52a406a114a5891784bf120420d421eadc0fa9) | fix: detach nested `$effect.root` when a block effect re-runs (# | pass | 20/57 | **35.1%** | 37 | 28.5s | 3.2x | no |
| 40 | [`f18c37f3`](https://github.com/sveltejs/svelte/commit/f18c37f33687e6bbc96a427c9cb7e6d163d953ea) | fix: preserve unused CSS comment endings after functional global | pass | 25/57 | **43.9%** | 32 | 30.7s | 3.0x | no |
| 41 | [`e1f6fbbd`](https://github.com/sveltejs/svelte/commit/e1f6fbbdc250ca41ae5e6f96a3a9ef326a9c9245) | chore: tell agents to verify without reporting (#19658) | pass | 57/57 | **100.0%** | 0 | 5.8s | 15.9x | no |
| 42 | [`f46274fa`](https://github.com/sveltejs/svelte/commit/f46274fa2c5eaa8e44df6b788a95532114961a7a) | fix: reject `fork().commit()` with `fork_timing` in blocked flus | pass | 20/57 | **35.1%** | 37 | 26.3s | 3.5x | no |
| 43 | [`76c69a4d`](https://github.com/sveltejs/svelte/commit/76c69a4dc7b6a68c2a24b1a31bcbc0e7f087376c) | fix: remove unnecessary spaces from element/component tags when  | pass | 25/57 | **43.9%** | 32 | 25.9s | 3.5x | no |
| 44 | [`d404d7ac`](https://github.com/sveltejs/svelte/commit/d404d7ac04e577cb0c2f8acd44a19c685ce8cb82) | fix: rework branch traversal (#19646) | pass | 20/57 | **35.1%** | 37 | 26.3s | 3.5x | no |
| 45 | [`861c2272`](https://github.com/sveltejs/svelte/commit/861c2272ce9943742d20ea97839b5fde05f30c62) | Version Packages (#19579) | pass | 0/57 | **0.0%** | 57 | 80.9s | 1.1x | yes |
| 46 | [`1850784b`](https://github.com/sveltejs/svelte/commit/1850784b291ccca1dd7b45c17c3fb433477e5ed8) | fix: robustify await pickling (#19570) | fail | 0/58 | **0.0%** | 58 | 44.4s | 2.1x | no |
| 47 | [`a8fbd4e0`](https://github.com/sveltejs/svelte/commit/a8fbd4e0f48e4c48b86933c07ad4c8e3206011e5) | fix: keep offscreen branches selected by a pending batch alive a | fail | 20/58 | **34.5%** | 38 | 42.3s | 2.2x | no |
| 48 | [`2767e7b0`](https://github.com/sveltejs/svelte/commit/2767e7b0033810e78b139628e5f620a44a53af12) | fix: handle flushSync in effect (variant 4) (#19649) | pass | 20/58 | **34.5%** | 38 | 32.6s | 2.8x | no |
| 49 | [`a3bf48c1`](https://github.com/sveltejs/svelte/commit/a3bf48c1cf13f87f5dd43d57fed10cd1e4b9bed6) | fix: let acorn read patterns, types and snippet parameters from  | pass | 25/58 | **43.1%** | 33 | 29.8s | 3.1x | no |
| 50 | [`d45ebd9c`](https://github.com/sveltejs/svelte/commit/d45ebd9cbd32f35fe87addef609491f4a4857cdf) | fix: avoid retaining deriveds that read `$state.eager()` or `$ef | pass | 20/58 | **34.5%** | 38 | 29.3s | 3.1x | no |
