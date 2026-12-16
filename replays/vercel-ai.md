# vercel/ai (50 Real Consecutive PRs)

Upstream: https://github.com/vercel/ai  
Base commit: `5d87b5fc` (1657 test units, full baseline: `820.2s`)

## Highlighted Terminal Replays

### PR #2: `7a4e9e4e` (99.9% skipped)

Commit: [7a4e9e4e](https://github.com/vercel/ai/commit/7a4e9e4ed402eda5b0578917c033f3e00387db7a) chore: stop disabling Ultracite's type-aware lint rules that have no findings (#25917)

```text
$ git checkout -b pr-2 7a4e9e4e
$ land merge pr-2 --onto main
landed:  pr-2
tests:   1656 carried, 1 ran / 1657 total (99.9% skipped)
wall:    12.2s (full suite baseline: 820.2s, 67.2x faster)
```

### PR #6: `acc14909` (99.9% skipped)

Commit: [acc14909](https://github.com/vercel/ai/commit/acc149093037982d33e3a3778d899b68e02532e4) chore: enable lint rules that ultracite enables and have no findings (#26041)

```text
$ git checkout -b pr-6 acc14909
$ land merge pr-6 --onto main
landed:  pr-6
tests:   1656 carried, 1 ran / 1657 total (99.9% skipped)
wall:    15.1s (full suite baseline: 820.2s, 54.4x faster)
```

### PR #44: `82a9358f` (99.9% skipped)

Commit: [82a9358f](https://github.com/vercel/ai/commit/82a9358f9107c90cea07cc80e1a26089de741ad6) docs(contributing): add glossary with AI SDK relevant terminology (#25567)

```text
$ git checkout -b pr-44 82a9358f
$ land merge pr-44 --onto main
landed:  pr-44
tests:   1664 carried, 1 ran / 1665 total (99.9% skipped)
wall:    15.3s (full suite baseline: 820.2s, 53.7x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`7889526a`](https://github.com/vercel/ai/commit/7889526a9f223e0eac13424ddccee2a4e270151b) | fix(otel): map `ai.harness` operationId to `invoke_agent` for `g | pass | 1650/1657 | **99.6%** | 7 | 138.8s | 5.9x | no |
| 2 | [`7a4e9e4e`](https://github.com/vercel/ai/commit/7a4e9e4ed402eda5b0578917c033f3e00387db7a) | chore: stop disabling Ultracite's type-aware lint rules that hav | pass | 1656/1657 | **99.9%** | 1 | 12.2s | 67.2x | no |
| 3 | [`2d7c64fc`](https://github.com/vercel/ai/commit/2d7c64fcf657357af70aa5a3cf6ed0f4044dc636) | fix(harness-opencode): enforce skill and todo approvals in restr | pass | 1654/1657 | **99.8%** | 3 | 62.1s | 13.2x | no |
| 4 | [`95a4aadc`](https://github.com/vercel/ai/commit/95a4aadc083df8ea87325dc5c29d4d44bb5d4d09) | docs: add AI Gateway migrations, Token Pass docs, and GitHub Too | pass | 1656/1657 | **99.9%** | 1 | 16.4s | 50.1x | no |
| 5 | [`6864f546`](https://github.com/vercel/ai/commit/6864f546fd47e10ea4ab3235f70678e22f7ed81e) | fix(langchain): deduplicate reasoning and skip historical values | pass | 1653/1657 | **99.8%** | 4 | 94.0s | 8.7x | no |
| 6 | [`acc14909`](https://github.com/vercel/ai/commit/acc149093037982d33e3a3778d899b68e02532e4) | chore: enable lint rules that ultracite enables and have no find | pass | 1656/1657 | **99.9%** | 1 | 15.1s | 54.4x | no |
| 7 | [`6df3f0b5`](https://github.com/vercel/ai/commit/6df3f0b5f6c07a763d813a2b4fa6b8e45724f447) | chore: remove unnecessary template expressions (#26042) | pass | 1637/1657 | **98.8%** | 20 | 95.3s | 8.6x | no |
| 8 | [`c1656f8d`](https://github.com/vercel/ai/commit/c1656f8dfb7b93596bd54e27466fbaa3f1b3028c) | fix(harness-pi): compare deniedRoots by filesystem identity on c | pass | 1654/1657 | **99.8%** | 3 | 721.0s | 1.1x | yes |
| 9 | [`f8c7da41`](https://github.com/vercel/ai/commit/f8c7da41b65fd473397384dec47013fad0afbdcd) | chore: bump Node.js 26 test runtime to 26.15.0 (#26023) | pass | 1655/1657 | **99.9%** | 2 | 664.9s | 1.2x | yes |
| 10 | [`92d5878f`](https://github.com/vercel/ai/commit/92d5878fd74f2f236e1710398b41b6439227ce9c) | feat(mcp): support incoming notifications and request cancellati | pass | 1617/1657 | **97.6%** | 40 | 693.4s | 1.2x | yes |
| 11 | [`92d16a9b`](https://github.com/vercel/ai/commit/92d16a9b38b09858686ff15c8db375aa8921bed3) | feat(mcp): support progress notifications and timeout reset (#25 | pass | 1617/1657 | **97.6%** | 40 | 608.7s | 1.3x | yes |
| 12 | [`5a21b583`](https://github.com/vercel/ai/commit/5a21b583684150034ef4b8c649cab2ecce1433ee) | feat(mcp): support subscriptions/listen and change notifications | pass | 1617/1657 | **97.6%** | 40 | 520.7s | 1.6x | yes |
| 13 | [`65632b34`](https://github.com/vercel/ai/commit/65632b34e8b04b6ffa82bd4e85f46de882af8783) | ci: ignore Vercel CI fork-approval statuses in Slack failure not | pass | 1656/1657 | **99.9%** | 1 | 73.9s | 11.1x | no |
| 14 | [`8bb09aa0`](https://github.com/vercel/ai/commit/8bb09aa0a224c5a2c90faed384cace4b8024e139) | fix(harness-codex): forward deferLoading on host tools so Codex  | pass | 1608/1657 | **97.0%** | 49 | 116.2s | 7.1x | no |
| 15 | [`653886cf`](https://github.com/vercel/ai/commit/653886cf8a44362bb18c454aae8f36437df11049) | feat(alibaba): add HappyWan video models with audio references,  | pass | 1653/1657 | **99.8%** | 4 | 87.0s | 9.4x | no |
| 16 | [`8d8902bb`](https://github.com/vercel/ai/commit/8d8902bb309438187ef81eacc8b9fbe9c46fc46c) | fix(rsc): avoid quadratic array diffing and OOM in createAI done | pass | 1653/1657 | **99.8%** | 4 | 76.0s | 10.8x | no |
| 17 | [`738d87e7`](https://github.com/vercel/ai/commit/738d87e77c19aa822e591dcbff5f1cd8dc3ed4a6) | perf(provider): make zod imports tree-shakeable in 9 provider pa | pass | 1593/1657 | **96.1%** | 64 | 114.6s | 7.2x | no |
| 18 | [`c04b7542`](https://github.com/vercel/ai/commit/c04b75428e70193be8b3da0c1ead5b3d7ac0a941) | fix(google): replay built-in tool steps and preserve metadata in | fail | 0/0 | **0.0%** | 0 | 4.5s | 180.3x | no |
| 19 | [`b38389cd`](https://github.com/vercel/ai/commit/b38389cdb190ea8091e1dde1e4c578f86409dd3d) | fix(harness-pi): deliver host tool results submitted before Pi e | pass | 1652/1659 | **99.6%** | 7 | 124.6s | 6.6x | no |
| 20 | [`458ada91`](https://github.com/vercel/ai/commit/458ada916682dacb8ffe8b7f31efa3cc73683b2a) | fix(harness-acp): give the first prompt of a session more time t | pass | 1655/1659 | **99.8%** | 4 | 74.7s | 11.0x | no |
| 21 | [`d367b8cf`](https://github.com/vercel/ai/commit/d367b8cf407a93857f003cd4ec048e6720c71233) | fix(otel): serialize binary file data in content tool results as | pass | 1652/1659 | **99.6%** | 7 | 85.7s | 9.6x | no |
| 22 | [`436cef96`](https://github.com/vercel/ai/commit/436cef9694f8b95283225370528698c71a81f3c7) | feat(inworld): add Inworld provider with speech and transcriptio | fail | 0/0 | **0.0%** | 0 | 4.5s | 182.7x | yes |
| 23 | [`05b402fa`](https://github.com/vercel/ai/commit/05b402faca9ba7b1184a29b325c7783952f6ea61) | feat(cohere): return billed units in provider metadata (#26108) | pass | 2/1661 | **0.1%** | 1659 | 421.0s | 1.9x | no |
| 24 | [`ab967c7f`](https://github.com/vercel/ai/commit/ab967c7f0d9248b872f776bb369fe93b25749109) | fix(harness-pi): prevent quadratic CPU usage in grep deniedRoots | pass | 1658/1661 | **99.8%** | 3 | 118.4s | 6.9x | no |
| 25 | [`73405df9`](https://github.com/vercel/ai/commit/73405df977e2a02f363eaec9b004ceff44f49728) | Version Packages (#26030) | fail | 0/0 | **0.0%** | 0 | 901.1s | 0.9x | yes |
| 26 | [`2bb95267`](https://github.com/vercel/ai/commit/2bb952675fb79e7ce97576296f54a4a2236bdf6a) | feat(deepgram): add redactUsage, keyterm lists and streaming ent | pass | 1103/1661 | **66.4%** | 558 | 359.2s | 2.3x | no |
| 27 | [`35d69c3f`](https://github.com/vercel/ai/commit/35d69c3f6a886c011fc21baf4b654f60d58edeb8) | refactor(harness): centralize isRecord type guard across harness | pass | 1561/1663 | **93.9%** | 102 | 101.1s | 8.1x | no |
| 28 | [`768a05e8`](https://github.com/vercel/ai/commit/768a05e8a68fb3b11aea9a2295614e34664180dd) | docs(ai): reframe README, package metadata, and agent skill as d | pass | 1140/1663 | **68.6%** | 523 | 894.2s | 0.9x | yes |
| 29 | [`a0284d4b`](https://github.com/vercel/ai/commit/a0284d4b2846db67b5388eccad50ef0250dd1881) | feat(deepgram): return audio intelligence, entities and speaker  | pass | 1659/1663 | **99.8%** | 4 | 166.9s | 4.9x | no |
| 30 | [`409f5d40`](https://github.com/vercel/ai/commit/409f5d409b25265594b1a56e0947e2d380dc0efd) | feat(deepgram): entity rawValue, a streaming metadata type, and  | pass | 1659/1663 | **99.8%** | 4 | 84.4s | 9.7x | no |
| 31 | [`79c87ff7`](https://github.com/vercel/ai/commit/79c87ff7263c3d067cadb7c569d3c21dd70bb15f) | Version Packages (#26117) | fail | 0/0 | **0.0%** | 0 | 4.3s | 191.6x | yes |
| 32 | [`29f62c43`](https://github.com/vercel/ai/commit/29f62c4306226da970b6a1d0f40bc73a2e300c0d) | chore(provider/gateway): update gateway model settings files (#2 | pass | 1435/1663 | **86.3%** | 228 | 529.5s | 1.5x | no |
| 33 | [`958a7bf1`](https://github.com/vercel/ai/commit/958a7bf14c54414dcb2cd813c0e56b1829b4ba3e) | refactor: consolidate duplicate isRecord type guards (#26136) | pass | 968/1663 | **58.2%** | 695 | 774.2s | 1.1x | yes |
| 34 | [`d18fcc94`](https://github.com/vercel/ai/commit/d18fcc946a91bcaed76ff549b0fe72f2e7e44d5d) | chore(lint): disallow duplicate local isRecord helpers via oxlin | pass | 1393/1663 | **83.8%** | 270 | 142.3s | 5.8x | no |
| 35 | [`9ac87568`](https://github.com/vercel/ai/commit/9ac8756875024da84b000df0cec623c3da44d235) | chore(lint): enable oxc/no-accumulating-spread and clean up exis | pass | 466/1663 | **28.0%** | 1197 | 372.3s | 2.2x | no |
| 36 | [`12d343e8`](https://github.com/vercel/ai/commit/12d343e82e831d715cedeb94a0b52bae89cbdd28) | chore(load-time): raise import time limits for Vercel CI varianc | pass | 1662/1663 | **99.9%** | 1 | 38.1s | 21.5x | no |
| 37 | [`6cba7649`](https://github.com/vercel/ai/commit/6cba764941c8bf80ed7a8c4b4978bec1027c054f) | feat(openai): add GPT-6.3 Astra model support (#26146) | pass | 1582/1663 | **95.1%** | 81 | 84.7s | 9.7x | no |
| 38 | [`2a7964ac`](https://github.com/vercel/ai/commit/2a7964ac7e2c0965a2ed4650c17fc71f2d97446a) | refactor(ai): validate WebSocket chat transport frames with Zod  | pass | 1542/1663 | **92.7%** | 121 | 127.6s | 6.4x | no |
| 39 | [`8f41d40f`](https://github.com/vercel/ai/commit/8f41d40f2be8e3c7ed0471dd7b712d4cc676d419) | fix(ai): retry retryable provider stream errors that arrive befo | pass | 1110/1663 | **66.7%** | 553 | 199.2s | 4.1x | no |
| 40 | [`d3ac4a7a`](https://github.com/vercel/ai/commit/d3ac4a7ada6e3f30ba7f3305a05507e2b12914c1) | feat(meta): add Meta provider with language and image models (#2 | fail | 0/0 | **0.0%** | 0 | 5.8s | 142.1x | yes |
| 41 | [`ade7497b`](https://github.com/vercel/ai/commit/ade7497b94c1f96e33d9afe42d00a11db437575a) | Add playground app where users sign in with Vercel (#25929) | pass | 2/1665 | **0.1%** | 1663 | 762.1s | 1.1x | yes |
| 42 | [`bf24f769`](https://github.com/vercel/ai/commit/bf24f7692b6b458e84ff295cf9dfd8940411e91c) | fix(otel): record Anthropic compaction summaries as marked text  | pass | 1658/1665 | **99.6%** | 7 | 93.1s | 8.8x | no |
| 43 | [`bf976714`](https://github.com/vercel/ai/commit/bf9767143ce98600bffb549a9e1e1f5d1d0cfe74) | refactor(gateway): validate Live provider options with Zod schem | pass | 1396/1665 | **83.8%** | 269 | 419.1s | 2.0x | no |
| 44 | [`82a9358f`](https://github.com/vercel/ai/commit/82a9358f9107c90cea07cc80e1a26089de741ad6) | docs(contributing): add glossary with AI SDK relevant terminolog | pass | 1664/1665 | **99.9%** | 1 | 15.3s | 53.7x | no |
| 45 | [`90191020`](https://github.com/vercel/ai/commit/90191020fcd1a076735b64009e2c9b02893e43df) | feat(openai): add video understanding support for GPT-6.3 Astra  | pass | 1563/1667 | **93.8%** | 104 | 177.2s | 4.6x | no |
| 46 | [`ae3beec5`](https://github.com/vercel/ai/commit/ae3beec5c511d4a5be799058f9eb0bad28d02e86) | feat(openai): add audio understanding support for GPT-6.3 Astra  | pass | 1563/1669 | **93.6%** | 106 | 212.3s | 3.9x | no |
| 47 | [`2c6308e7`](https://github.com/vercel/ai/commit/2c6308e770ace7cbce9d83e953e123571b5119ba) | Version Packages (#26133) | fail | 0/0 | **0.0%** | 0 | 901.8s | 0.9x | yes |
| 48 | [`868e2332`](https://github.com/vercel/ai/commit/868e2332178f089681a1a35bbe238df08d571635) | fix(tools): update konsistent and prevent turbo hang (#26213) | pass | 2/1669 | **0.1%** | 1667 | 487.3s | 1.7x | yes |
| 49 | [`4fd8bd68`](https://github.com/vercel/ai/commit/4fd8bd68cb6368b71dbbaa57d109265db9736e92) | chore(provider/gateway): update gateway model settings files (#2 | pass | 1664/1669 | **99.7%** | 5 | 172.8s | 4.7x | no |
| 50 | [`ab44cc3a`](https://github.com/vercel/ai/commit/ab44cc3a1db074229f71958d90252bceaa58c18f) | chore(code-mode): upgrade run to 3.0.0 (#26221) | pass | 2/1669 | **0.1%** | 1667 | 391.6s | 2.1x | yes |
