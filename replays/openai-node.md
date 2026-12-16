# openai/openai-node (50 Real Consecutive PRs)

Upstream: https://github.com/openai/openai-node  
Base commit: `9e2f97e2` (312 test units, full baseline: `221.3s`)

## Highlighted Terminal Replays

### PR #36: `7655362d` (99.7% skipped)

Commit: [7655362d](https://github.com/openai/openai-node/commit/7655362d216f87e760f3eeeb589b8746eda61b4f) chore(api): fix the Ruby ChatKit thread deletion example (#3257)

```text
$ git checkout -b pr-36 7655362d
$ land merge pr-36 --onto main
landed:  pr-36
tests:   322 carried, 1 ran / 323 total (99.7% skipped)
wall:    15.5s (full suite baseline: 221.3s, 14.3x faster)
```

### PR #3: `e4cee612` (99.7% skipped)

Commit: [e4cee612](https://github.com/openai/openai-node/commit/e4cee6128c9fdd5c6c4ceac86331d742fd340766) fix(responses): accept URL citations in streamed function arguments (#3220)

```text
$ git checkout -b pr-3 e4cee612
$ land merge pr-3 --onto main
landed:  pr-3
tests:   311 carried, 1 ran / 312 total (99.7% skipped)
wall:    17.6s (full suite baseline: 221.3s, 12.6x faster)
```

### PR #22: `94603572` (99.7% skipped)

Commit: [94603572](https://github.com/openai/openai-node/commit/9460357286b421f20f96f51af5a0479d38c6398c) fix(examples): stage offline Node media before verification (#3242)

```text
$ git checkout -b pr-22 94603572
$ land merge pr-22 --onto main
landed:  pr-22
tests:   317 carried, 1 ran / 318 total (99.7% skipped)
wall:    18.4s (full suite baseline: 221.3s, 12.0x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`0741ded9`](https://github.com/openai/openai-node/commit/0741ded93d965add887ec2203f31565ba24355b2) | test(examples): use clearer speech for live translation (#3219) | pass | 308/312 | **98.7%** | 4 | 43.2s | 5.1x | no |
| 2 | [`90125ac9`](https://github.com/openai/openai-node/commit/90125ac92adb67d15253c77d13d6966dfd92f7ab) | release: 7.67.0 (#3212) | pass | 0/312 | **0.0%** | 312 | 4.3s | 51.9x | yes |
| 3 | [`e4cee612`](https://github.com/openai/openai-node/commit/e4cee6128c9fdd5c6c4ceac86331d742fd340766) | fix(responses): accept URL citations in streamed function argume | pass | 311/312 | **99.7%** | 1 | 17.6s | 12.6x | no |
| 4 | [`b2fa002d`](https://github.com/openai/openai-node/commit/b2fa002d66c3748025e72f98e5a30949ec82c7da) | feat(api): allow disabling noise reduction in Realtime sessions  | pass | 102/312 | **32.7%** | 210 | 127.2s | 1.7x | no |
| 5 | [`73819845`](https://github.com/openai/openai-node/commit/7381984531fa48d323e318b04360ead904f1d1d0) | release: 7.68.0 (#3221) | pass | 0/312 | **0.0%** | 312 | 168.1s | 1.3x | yes |
| 6 | [`19bb8961`](https://github.com/openai/openai-node/commit/19bb896127fd7f27890cd6083359791a097bf79b) | chore(api): clarify blocking agent context compaction (#3223) | pass | 102/312 | **32.7%** | 210 | 130.7s | 1.7x | no |
| 7 | [`ffbff2de`](https://github.com/openai/openai-node/commit/ffbff2def8b52f60e081fbc8411b991d22deef29) | chore(api): clarify environment file uploads and model examples  | pass | 102/312 | **32.7%** | 210 | 120.2s | 1.8x | no |
| 8 | [`11ee1482`](https://github.com/openai/openai-node/commit/11ee148240b13f66652bc22e8517bfa40cb55f0e) | feat(api): support monthly spend limits on project API keys (#32 | pass | 102/312 | **32.7%** | 210 | 94.7s | 2.3x | no |
| 9 | [`2609a51c`](https://github.com/openai/openai-node/commit/2609a51c1d663468619248d7e0b6d372939bd29f) | release: 7.69.0 (#3224) | pass | 0/312 | **0.0%** | 312 | 132.5s | 1.7x | yes |
| 10 | [`1799f195`](https://github.com/openai/openai-node/commit/1799f19552d40e49df09d6114ee77a1779bab37c) | feat(api): add model and token category to organization costs (# | pass | 0/313 | **0.0%** | 313 | 122.3s | 1.8x | no |
| 11 | [`bb4b67a7`](https://github.com/openai/openai-node/commit/bb4b67a72a6e3a675c80cff69b555d49791edc3c) | chore(api): clarify agent session deletion (#3229) | pass | 102/313 | **32.6%** | 211 | 92.3s | 2.4x | no |
| 12 | [`cb67f749`](https://github.com/openai/openai-node/commit/cb67f74910fc4f19d026763dab8f91f32aaf5e8d) | perf(agents): skip the idle lookup for known idle sessions (#323 | pass | 102/313 | **32.6%** | 211 | 94.5s | 2.3x | no |
| 13 | [`f5efcde5`](https://github.com/openai/openai-node/commit/f5efcde535fdf8485acdcda5e49968f7b5920e5e) | feat(agents): expose tool call IDs and explicit failure reasons  | pass | 0/314 | **0.0%** | 314 | 90.7s | 2.4x | no |
| 14 | [`0cbc6aca`](https://github.com/openai/openai-node/commit/0cbc6aca173174a4d30f9b741a310ef7ad17f601) | feat(agents): wait for delayed turn usage on demand (#3233) | pass | 0/315 | **0.0%** | 315 | 91.9s | 2.4x | no |
| 15 | [`2e8226ed`](https://github.com/openai/openai-node/commit/2e8226edfcc39806c04852ec1687efa9d35be08c) | docs(agents): Show how to import tool types (#3234) | pass | 311/315 | **98.7%** | 4 | 18.6s | 11.9x | no |
| 16 | [`38f33f5f`](https://github.com/openai/openai-node/commit/38f33f5fe937e8cc031341697e5e33b69fc6af08) | feat(api): add project API key status filters (#3235) | pass | 0/316 | **0.0%** | 316 | 91.9s | 2.4x | no |
| 17 | [`a3e6f23a`](https://github.com/openai/openai-node/commit/a3e6f23aeb1afa8dec70cda4d9015881a6f89ed3) | feat(api): add organization profile and policy management (#3237 | pass | 0/317 | **0.0%** | 317 | 122.0s | 1.8x | no |
| 18 | [`3b367c14`](https://github.com/openai/openai-node/commit/3b367c142ac9ff052b44416fd4957f00a318ecc0) | feat(api)!: support custom HTTPS providers for external storage  | pass | 102/317 | **32.2%** | 215 | 128.6s | 1.7x | no |
| 19 | [`0abe342d`](https://github.com/openai/openai-node/commit/0abe342de2e6e2ddd15dcc382da4552624819bd6) | feat(api): add memory and history to beta agents (#3238) | pass | 0/318 | **0.0%** | 318 | 123.7s | 1.8x | no |
| 20 | [`b253ab2d`](https://github.com/openai/openai-node/commit/b253ab2db4784f4dc79c050e90edda5de1cb36d7) | fix(polling): ignore out-of-range server intervals (#3241) | pass | 102/318 | **32.1%** | 216 | 94.9s | 2.3x | no |
| 21 | [`8e460c57`](https://github.com/openai/openai-node/commit/8e460c5714b0c172306b4ec303f791d53b8f0047) | release: 7.70.0 (#3228) | pass | 0/318 | **0.0%** | 318 | 160.5s | 1.4x | yes |
| 22 | [`94603572`](https://github.com/openai/openai-node/commit/9460357286b421f20f96f51af5a0479d38c6398c) | fix(examples): stage offline Node media before verification (#32 | pass | 317/318 | **99.7%** | 1 | 18.4s | 12.0x | no |
| 23 | [`03107edc`](https://github.com/openai/openai-node/commit/03107edcb6fc81fae0a739d99a95902eafef5b80) | feat(api): group Completions usage and costs by completion windo | pass | 0/319 | **0.0%** | 319 | 160.4s | 1.4x | no |
| 24 | [`25a69e7b`](https://github.com/openai/openai-node/commit/25a69e7b316de4f171dfbd941cb01f0185a74d53) | release: 7.71.0 (#3245) | pass | 0/319 | **0.0%** | 319 | 171.4s | 1.3x | yes |
| 25 | [`83efc422`](https://github.com/openai/openai-node/commit/83efc42218d891a37c36c52558241ea6a6bc3306) | fix(examples): stop logging request bodies in streaming proxies  | pass | 318/319 | **99.7%** | 1 | 19.8s | 11.2x | no |
| 26 | [`390bef2a`](https://github.com/openai/openai-node/commit/390bef2a24921076917b5dd3c1fe1bd173f5f3ad) | feat(api): support cyber access programs on agent sessions (#324 | pass | 0/320 | **0.0%** | 320 | 94.9s | 2.3x | no |
| 27 | [`e84f0bdc`](https://github.com/openai/openai-node/commit/e84f0bdc2344122b3429f855645a556b0551b7e1) | feat(api): add subagent token usage (#3239) | pass | 0/321 | **0.0%** | 321 | 107.9s | 2.1x | no |
| 28 | [`08344394`](https://github.com/openai/openai-node/commit/083443946fde23a429e40f6ac40daf0ccf49b754) | feat(api): add moderation options to image edits (#3249) | pass | 102/321 | **31.8%** | 219 | 110.1s | 2.0x | no |
| 29 | [`348315b6`](https://github.com/openai/openai-node/commit/348315b6a7878134a327316b37b9d37eca3bd403) | fix(deps): bump ws from 8.23.0 to 8.23.1 (#3250) | pass | 0/321 | **0.0%** | 321 | 173.5s | 1.3x | yes |
| 30 | [`91b6ac98`](https://github.com/openai/openai-node/commit/91b6ac9820e17522aa7911e96e98dbdd56f86ec4) | fix(deps): bump undici from 8.12.2 to 8.14.0 (#3251) | pass | 0/321 | **0.0%** | 321 | 138.7s | 1.6x | yes |
| 31 | [`a01873c1`](https://github.com/openai/openai-node/commit/a01873c1c8c6f2496a36462749644454d4ff4bbd) | fix(deps): bump @aws-sdk/credential-provider-node from 3.972.97  | pass | 0/321 | **0.0%** | 321 | 5.2s | 42.5x | yes |
| 32 | [`94770008`](https://github.com/openai/openai-node/commit/94770008d9d58767fe9d9514fe958860453fc36c) | fix(api): include SDK metadata in WebSocket connections (#3255) | pass | 0/323 | **0.0%** | 323 | 220.5s | 1.0x | no |
| 33 | [`6e6fdd36`](https://github.com/openai/openai-node/commit/6e6fdd364aedfcca2339ff710d35dea00de7eabc) | fix(deps-dev): bump oxlint from 1.93.0 to 1.95.0 (#3253) | pass | 0/323 | **0.0%** | 323 | 264.7s | 0.8x | yes |
| 34 | [`750110ef`](https://github.com/openai/openai-node/commit/750110ef118e63bc3dc06f8b37aae3cf65a9b9da) | fix(deps-dev): bump vitest from 5.1.1 to 5.1.2 (#3254) | pass | 0/323 | **0.0%** | 323 | 191.0s | 1.2x | yes |
| 35 | [`d69cffc5`](https://github.com/openai/openai-node/commit/d69cffc5c1fac38cad5b0b62a2a4c67457ab0aaf) | chore(api): mask the signing secret in the external storage exam | pass | 322/323 | **99.7%** | 1 | 21.7s | 10.2x | no |
| 36 | [`7655362d`](https://github.com/openai/openai-node/commit/7655362d216f87e760f3eeeb589b8746eda61b4f) | chore(api): fix the Ruby ChatKit thread deletion example (#3257) | pass | 322/323 | **99.7%** | 1 | 15.5s | 14.3x | no |
| 37 | [`3c392996`](https://github.com/openai/openai-node/commit/3c392996f9f915f3dd9dd1266468f6f4d634a60d) | chore(api): use native constants for fixed schema values (#3258) | pass | 322/323 | **99.7%** | 1 | 20.2s | 11.0x | no |
| 38 | [`92a854a0`](https://github.com/openai/openai-node/commit/92a854a0f444b09f376afdfa7b3fff3963ce1ab7) | chore(api): clarify invite roles and image context compression ( | pass | 102/323 | **31.6%** | 221 | 94.1s | 2.4x | no |
| 39 | [`9f39ec38`](https://github.com/openai/openai-node/commit/9f39ec38558e6b9df003e71915e8fa31e5c8563a) | feat(api): expose image model IDs in responses (#3260) | pass | 102/323 | **31.6%** | 221 | 90.8s | 2.4x | no |
| 40 | [`8164cd9f`](https://github.com/openai/openai-node/commit/8164cd9fb54c004bf17f90824f4d43704ffcbab3) | release: 7.72.0 (#3246) | pass | 0/323 | **0.0%** | 323 | 171.7s | 1.3x | yes |
| 41 | [`6e66b0c6`](https://github.com/openai/openai-node/commit/6e66b0c6f955a6501f77c5b03aacafab53fdb4bd) | feat(api): add organization and project text watermarking settin | pass | 102/323 | **31.6%** | 221 | 99.6s | 2.2x | no |
| 42 | [`2f056f98`](https://github.com/openai/openai-node/commit/2f056f98e42ddc026914be1264c19355615d1d14) | docs(ci): document the Windows Steady bootstrap fallback (#3264) | pass | 321/323 | **99.4%** | 2 | 131.7s | 1.7x | no |
| 43 | [`029eed5c`](https://github.com/openai/openai-node/commit/029eed5cefdd3ede7559ea09dd89f047cc871f78) | chore(api): use native constants for more fixed schema values (# | pass | 322/323 | **99.7%** | 1 | 20.2s | 11.0x | no |
| 44 | [`cd995384`](https://github.com/openai/openai-node/commit/cd995384e274fe852a6ccf1eeb2f18accbca8a64) | feat(api): add GPT-6.3 Astra, media, persistent reasoning and He | pass | 270/326 | **82.8%** | 56 | 304.5s | 0.7x | no |
| 45 | [`df961a2a`](https://github.com/openai/openai-node/commit/df961a2ae97ddb3c832e41c15cef641b8fb24e39) | release: 7.73.0 (#3266) | pass | 0/326 | **0.0%** | 326 | 171.8s | 1.3x | yes |
| 46 | [`50d78b1b`](https://github.com/openai/openai-node/commit/50d78b1bb44fe4686030e14cd8d038c7f75d1bc8) | feat: expose retry waits and call summaries in the TypeScript SD | pass | 0/327 | **0.0%** | 327 | 183.5s | 1.2x | yes |
| 47 | [`befe4b34`](https://github.com/openai/openai-node/commit/befe4b346c34bdc4279259fc72861b79d01d5883) | feat(api): flag mixed query parameters and request options (#327 | pass | 86/327 | **26.3%** | 241 | 96.3s | 2.3x | no |
| 48 | [`e3415956`](https://github.com/openai/openai-node/commit/e3415956878694447b9506c08f8a6e844ab64ede) | feat(api): support agent session expiration (#3271) | pass | 103/327 | **31.5%** | 224 | 97.1s | 2.3x | no |
| 49 | [`c407729b`](https://github.com/openai/openai-node/commit/c407729b6b24a1752ff38ab63407c4bd5703be7d) | release: 7.74.0 (#3269) | pass | 0/327 | **0.0%** | 327 | 165.0s | 1.3x | yes |
| 50 | [`0c58fbe5`](https://github.com/openai/openai-node/commit/0c58fbe5fe7ac11dd4f64cc121ae820a769f9d7c) | chore(api): use native constants for additional fixed schema val | pass | 326/327 | **99.7%** | 1 | 22.0s | 10.1x | no |
