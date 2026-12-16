# sveltejs/kit (50 Real Consecutive PRs)

Upstream: https://github.com/sveltejs/kit  
Base commit: `70192073` (98 test units, full baseline: `89.6s`)

## Highlighted Terminal Replays

### PR #20: `d27a0f51` (99.0% skipped)

Commit: [d27a0f51](https://github.com/sveltejs/kit/commit/d27a0f51dea44fd65b1e091f5ea994cd55f69795) fix: write adapter-netlify server files to .netlify/v1/sveltekit (#17931)

```text
$ git checkout -b pr-20 d27a0f51
$ land merge pr-20 --onto main
landed:  pr-20
tests:   100 carried, 1 ran / 101 total (99.0% skipped)
wall:    6.8s (full suite baseline: 89.6s, 13.2x faster)
```

### PR #10: `6281a83d` (99.0% skipped)

Commit: [6281a83d](https://github.com/sveltejs/kit/commit/6281a83d9e2dc9c8a92f3ca79521754199370058) test: make the non-regular sourcemap fixture portable (#17873)

```text
$ git checkout -b pr-10 6281a83d
$ land merge pr-10 --onto main
landed:  pr-10
tests:   99 carried, 1 ran / 100 total (99.0% skipped)
wall:    8.0s (full suite baseline: 89.6s, 11.2x faster)
```

### PR #47: `7fc7ee18` (99.0% skipped)

Commit: [7fc7ee18](https://github.com/sveltejs/kit/commit/7fc7ee18c372d10488760a63f760c02a056da574) docs: clarify the redirect status code during client-side navigation (#17995)

```text
$ git checkout -b pr-47 7fc7ee18
$ land merge pr-47 --onto main
landed:  pr-47
tests:   102 carried, 1 ran / 103 total (99.0% skipped)
wall:    36.7s (full suite baseline: 89.6s, 2.4x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`1648ec35`](https://github.com/sveltejs/kit/commit/1648ec35d898e29e0e531c8bda4b0c4098ecf01c) | Merge commit from fork | pass | 92/98 | **93.9%** | 6 | 11.9s | 7.5x | no |
| 2 | [`5d611c62`](https://github.com/sveltejs/kit/commit/5d611c623012d7afc4407ea542d224c9717db608) | Merge commit from fork | pass | 93/98 | **94.9%** | 5 | 14.9s | 6.0x | no |
| 3 | [`3a5d9670`](https://github.com/sveltejs/kit/commit/3a5d967042a7de4b748e6410082bb5fc609e20c0) | Merge commit from fork | pass | 96/98 | **98.0%** | 2 | 7.5s | 12.0x | no |
| 4 | [`023d0e57`](https://github.com/sveltejs/kit/commit/023d0e570e25de09386bc3b36c41d2cd6100cb55) | Merge commit from fork | pass | 18/99 | **18.2%** | 81 | 15.4s | 5.8x | no |
| 5 | [`aa525f14`](https://github.com/sveltejs/kit/commit/aa525f148eea75d6ded689ab58c438533936f267) | Merge commit from fork | pass | 16/99 | **16.2%** | 83 | 31.3s | 2.9x | no |
| 6 | [`062fff65`](https://github.com/sveltejs/kit/commit/062fff65f4873be67b5af454d105d15a178dbf25) | Merge commit from fork | pass | 60/99 | **60.6%** | 39 | 40.5s | 2.2x | no |
| 7 | [`0b98daea`](https://github.com/sveltejs/kit/commit/0b98daea3c2bcac184905c6c9244332016909b24) | Merge commit from fork | pass | 17/100 | **17.0%** | 83 | 40.4s | 2.2x | no |
| 8 | [`8f2e8818`](https://github.com/sveltejs/kit/commit/8f2e8818ee4e4997c8d30df85707d4f13a7f63a4) | Merge commit from fork | pass | 75/100 | **75.0%** | 25 | 39.1s | 2.3x | no |
| 9 | [`1c27a1e1`](https://github.com/sveltejs/kit/commit/1c27a1e1961d8852583113023411d2dc3d6f216b) | Merge commit from fork | pass | 78/100 | **78.0%** | 22 | 32.3s | 2.8x | no |
| 10 | [`6281a83d`](https://github.com/sveltejs/kit/commit/6281a83d9e2dc9c8a92f3ca79521754199370058) | test: make the non-regular sourcemap fixture portable (#17873) | pass | 99/100 | **99.0%** | 1 | 8.0s | 11.2x | no |
| 11 | [`5516e7f6`](https://github.com/sveltejs/kit/commit/5516e7f69a81f02f4516b3144e592a970b78bcf9) | chore: bump `svelte` to `5.59.2` (#17879) | pass | 5/100 | **5.0%** | 95 | 81.3s | 1.1x | yes |
| 12 | [`db565677`](https://github.com/sveltejs/kit/commit/db56567747038a090496808d2428181d9eb85f39) | Version Packages (#17815) | pass | 0/100 | **0.0%** | 100 | 70.5s | 1.3x | yes |
| 13 | [`eca36e94`](https://github.com/sveltejs/kit/commit/eca36e941edf5eece3f9cb7965c53cd5760855fb) | chore: accept aliased `env` import in service worker test (#1788 | pass | 100/100 | **100.0%** | 0 | 4.7s | 19.2x | no |
| 14 | [`cc9f767c`](https://github.com/sveltejs/kit/commit/cc9f767c505d50609bc40fd8c4a09795d5111a01) | fix: stop the false `window.fetch` warning for remote functions  | pass | 94/100 | **94.0%** | 6 | 18.2s | 4.9x | no |
| 15 | [`ceaa5b76`](https://github.com/sveltejs/kit/commit/ceaa5b7667f383c9f623856f02cd8e2ac081a536) | fix: include a statically imported chunk and its CSS in a page's | pass | 95/100 | **95.0%** | 5 | 30.1s | 3.0x | no |
| 16 | [`b4244412`](https://github.com/sveltejs/kit/commit/b4244412e2b1e87d5d231f249190e8e8965c4abf) | chore: bump devalue to 6.0.4 (#17869) | pass | 5/100 | **5.0%** | 95 | 82.9s | 1.1x | yes |
| 17 | [`148b6482`](https://github.com/sveltejs/kit/commit/148b6482aaa552093f3bf531d23bd7a0081eaacd) | docs: remove `sideEffects` section from packaging docs (#17902) | pass | 100/100 | **100.0%** | 0 | 4.4s | 20.4x | no |
| 18 | [`fc8b9cee`](https://github.com/sveltejs/kit/commit/fc8b9cee843228a20ad4778472ded3a785f69ece) | feat: support TypeScript 7.1+ type generation and config validat | pass | 5/101 | **5.0%** | 96 | 157.4s | 0.6x | yes |
| 19 | [`dab7fc5b`](https://github.com/sveltejs/kit/commit/dab7fc5bd1e131c43e29f53143fdb64d3b3083b2) | test: use compiled Svelte fixtures for notify_version async test | pass | 19/101 | **18.8%** | 82 | 100.2s | 0.9x | no |
| 20 | [`d27a0f51`](https://github.com/sveltejs/kit/commit/d27a0f51dea44fd65b1e091f5ea994cd55f69795) | fix: write adapter-netlify server files to .netlify/v1/sveltekit | pass | 100/101 | **99.0%** | 1 | 6.8s | 13.2x | no |
| 21 | [`e05a2ac5`](https://github.com/sveltejs/kit/commit/e05a2ac5fcbbd5450def62678f7b1748d769f50c) | Version Packages (#17889) | pass | 5/101 | **5.0%** | 96 | 115.9s | 0.8x | yes |
| 22 | [`8e7c87c2`](https://github.com/sveltejs/kit/commit/8e7c87c2b234cb4d560f5c11f0ae3083b53e2671) | chore: fix typos in comments (#17947) | pass | 96/101 | **95.0%** | 5 | 14.0s | 6.4x | no |
| 23 | [`5aca8235`](https://github.com/sveltejs/kit/commit/5aca8235cb1d6b96af30c9bd1b6e3d036101ab1a) | chore: build the MIME type table in one place (#17956) | pass | 18/102 | **17.6%** | 84 | 43.2s | 2.1x | no |
| 24 | [`609abc71`](https://github.com/sveltejs/kit/commit/609abc71d41248dac713f4f934019bf7018c55e3) | docs: show a grouped route in `$app/types` and clarify `resolve` | pass | 100/102 | **98.0%** | 2 | 19.7s | 4.6x | no |
| 25 | [`3736e7d0`](https://github.com/sveltejs/kit/commit/3736e7d044b51f0f2545f332192cc21aa82117cc) | fix: send the right content type for server assets (#17957) | pass | 89/102 | **87.3%** | 13 | 39.0s | 2.3x | no |
| 26 | [`9112d2f3`](https://github.com/sveltejs/kit/commit/9112d2f3f2c2d3f8f3eff09088dcdbc34fcff38b) | perf: serve small static files without a stream (#17951) | pass | 99/102 | **97.1%** | 3 | 11.0s | 8.1x | no |
| 27 | [`982cb4e7`](https://github.com/sveltejs/kit/commit/982cb4e7c8b45bb12b968c92a3a47796286c406c) | feat: run `vite preview` in workerd with the Cloudflare Vite plu | pass | 5/102 | **4.9%** | 97 | 79.8s | 1.1x | yes |
| 28 | [`0ba97b74`](https://github.com/sveltejs/kit/commit/0ba97b7480884c539a4c7e47a6440ea3742fac07) | Version Packages (#17960) | pass | 5/102 | **4.9%** | 97 | 133.1s | 0.7x | yes |
| 29 | [`5dfaafa5`](https://github.com/sveltejs/kit/commit/5dfaafa57517f5b5ffd326964985c6bb1880e20c) | breaking: require `@sveltejs/kit` 3.4.0 and bump `wrangler` (#17 | pass | 5/102 | **4.9%** | 97 | 67.3s | 1.3x | yes |
| 30 | [`8aae07da`](https://github.com/sveltejs/kit/commit/8aae07dab9e8bbb49cdb6170713d56208ce2418a) | chore: move tests (#17961) | fail | 97/103 | **94.2%** | 6 | 43.2s | 2.1x | yes |
| 31 | [`b80aee24`](https://github.com/sveltejs/kit/commit/b80aee24fe2e7ce2c599c088bc35a3066149dc39) | fix: handle early streamed rejections (#17833) | pass | 94/103 | **91.3%** | 9 | 39.9s | 2.2x | no |
| 32 | [`e709d060`](https://github.com/sveltejs/kit/commit/e709d060710053e5805e0515c094d145cf92f22e) | breaking: persist local bindings data the same in dev and previe | pass | 98/103 | **95.1%** | 5 | 36.1s | 2.5x | no |
| 33 | [`ae12ffa7`](https://github.com/sveltejs/kit/commit/ae12ffa7c113a7ebd7b704c5b2dcba0b91fc45db) | breaking: upgrade to `@cloudflare/vite-plugin` v2 (#17707) | pass | 5/103 | **4.9%** | 98 | 179.2s | 0.5x | yes |
| 34 | [`cbf554bb`](https://github.com/sveltejs/kit/commit/cbf554bb42af8f9d1c8505b025ad0bfd51434695) | Version Packages (#17963) | pass | 5/103 | **4.9%** | 98 | 158.8s | 0.6x | yes |
| 35 | [`a81bd9b2`](https://github.com/sveltejs/kit/commit/a81bd9b2a64821820dadee6fcb915ba471002de1) | fix: don't throw when a focused remote form field is removed (#1 | pass | 100/103 | **97.1%** | 3 | 45.0s | 2.0x | no |
| 36 | [`d98e8e63`](https://github.com/sveltejs/kit/commit/d98e8e63e15086d860e99a91b7275f7c677b7f9a) | fix: defer Cloudflare adapter's Wrangler imports (#17954) | pass | 99/103 | **96.1%** | 4 | 40.0s | 2.2x | no |
| 37 | [`18a346a6`](https://github.com/sveltejs/kit/commit/18a346a639024d2e36a14cdead38fa8162b59ab9) | chore(deps): bump tar from 7.5.22 to 7.5.24 in the npm_and_yarn  | pass | 5/103 | **4.9%** | 98 | 104.0s | 0.9x | yes |
| 38 | [`0b0dae0e`](https://github.com/sveltejs/kit/commit/0b0dae0e978e060a57c4af498335616e5f77fc02) | chore(deps): update dependency @changesets/changelog-github to v | fail | 5/103 | **4.9%** | 98 | 103.3s | 0.9x | yes |
| 39 | [`6f5e7ffa`](https://github.com/sveltejs/kit/commit/6f5e7ffaf9b97752900a6b3176bb799180f093a8) | docs: clarify default SSR and CSR rendering in glossary (#17937) | pass | 102/103 | **99.0%** | 1 | 37.7s | 2.4x | no |
| 40 | [`6834b8ac`](https://github.com/sveltejs/kit/commit/6834b8acfba4820104f93423c97f21788a0837f4) | fix: initialize missing history records during traversal (#17501 | pass | 96/103 | **93.2%** | 7 | 50.1s | 1.8x | no |
| 41 | [`d49f2fcf`](https://github.com/sveltejs/kit/commit/d49f2fcf28fa8c22e0f2b8f737435f3bcd149963) | fix: avoid false cookie path warnings for matching scopes (#1796 | pass | 98/103 | **95.1%** | 5 | 44.1s | 2.0x | no |
| 42 | [`e8758014`](https://github.com/sveltejs/kit/commit/e87580147c8ae76451e36c25acd4c33d064c1590) | fix: validate compiled params during builds (#17443) | fail | 100/103 | **97.1%** | 3 | 57.9s | 1.5x | no |
| 43 | [`511d63f7`](https://github.com/sveltejs/kit/commit/511d63f7b944d0af73de2cd1567385c4a683d960) | fix: respect `--mode` during sync, analysis and prerendering (#1 | pass | 5/103 | **4.9%** | 98 | 89.7s | 1.0x | yes |
| 44 | [`ba8c2bf6`](https://github.com/sveltejs/kit/commit/ba8c2bf6a260d73d511c8e55a937960956f092c6) | fix: handle root chunk failures during client startup (#17894) | pass | 96/103 | **93.2%** | 7 | 35.8s | 2.5x | no |
| 45 | [`664ff38b`](https://github.com/sveltejs/kit/commit/664ff38bbabf43b4d56ac85b4d37148ccd608b11) | fix: avoid waiting for `+error.svelte` before hydrating or navig | fail | 94/103 | **91.3%** | 9 | 50.8s | 1.8x | no |
| 46 | [`c6136f22`](https://github.com/sveltejs/kit/commit/c6136f22e421c7d04dfb9d1c540f53b0c3e7fc9e) | fix: respect a `root` passed to `vite build` during analysis and | fail | 5/103 | **4.9%** | 98 | 114.7s | 0.8x | yes |
| 47 | [`7fc7ee18`](https://github.com/sveltejs/kit/commit/7fc7ee18c372d10488760a63f760c02a056da574) | docs: clarify the redirect status code during client-side naviga | pass | 102/103 | **99.0%** | 1 | 36.7s | 2.4x | no |
| 48 | [`d15a9e57`](https://github.com/sveltejs/kit/commit/d15a9e575698088fb320fd1f1f1df590c5c2cff2) | fix: restart the Cloudflare platform proxy during development wh | fail | 99/103 | **96.1%** | 4 | 53.8s | 1.7x | no |
| 49 | [`b7148c5c`](https://github.com/sveltejs/kit/commit/b7148c5cafb8540304dee66bd9c8032f4990afa5) | Version Packages (#17974) | pass | 5/103 | **4.9%** | 98 | 74.5s | 1.2x | yes |
| 50 | [`e93df7d4`](https://github.com/sveltejs/kit/commit/e93df7d40f8a3448c437363f9a1e8edf38649492) | docs: remove docs for `@sveltejs/adapter-cloudflare-workers` (#1 | fail | 102/103 | **99.0%** | 1 | 50.5s | 1.8x | no |
