# websockets/ws (50 Real Consecutive PRs)

Upstream: https://github.com/websockets/ws  
Base commit: `2eb3be0b` (12 test units, full baseline: `26.6s`)

## Highlighted Terminal Replays

### PR #22: `73d283c2` (91.7% skipped)

Commit: [73d283c2](https://github.com/websockets/ws/commit/73d283c2e7c91fe4721d0eadfaf876d94d14e55b) [test] Ensure `DuplexSocket`s automatically emit the `'close'` event

```text
$ git checkout -b pr-22 73d283c2
$ land merge pr-22 --onto main
landed:  pr-22
tests:   11 carried, 1 ran / 12 total (91.7% skipped)
wall:    3.4s (full suite baseline: 26.6s, 7.8x faster)
```

### PR #50: `f1d8e068` (91.7% skipped)

Commit: [f1d8e068](https://github.com/websockets/ws/commit/f1d8e06827b23343956aa001998c3037a1e86020) [test] Fix typos

```text
$ git checkout -b pr-50 f1d8e068
$ land merge pr-50 --onto main
landed:  pr-50
tests:   11 carried, 1 ran / 12 total (91.7% skipped)
wall:    5.1s (full suite baseline: 26.6s, 5.2x faster)
```

### PR #12: `aa91518f` (91.7% skipped)

Commit: [aa91518f](https://github.com/websockets/ws/commit/aa91518fd469553358a5a063bf1cd850f0749276) [test] Skip test on Node.js versions where it does not apply (#2340)

```text
$ git checkout -b pr-12 aa91518f
$ land merge pr-12 --onto main
landed:  pr-12
tests:   11 carried, 1 ran / 12 total (91.7% skipped)
wall:    5.8s (full suite baseline: 26.6s, 4.6x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`e4bb8837`](https://github.com/websockets/ws/commit/e4bb883723a0c18452eea10a74139901ae33c61d) | [security] Use GitHub PVR as main reporting channel | pass | 12/12 | **100.0%** | 0 | 3.7s | 7.1x | no |
| 2 | [`b4d62eba`](https://github.com/websockets/ws/commit/b4d62ebad40c3b925c84ff305a47975406015422) | Revert "[ci] Trust Coveralls Homebrew tap" | pass | 12/12 | **100.0%** | 0 | 2.3s | 11.8x | no |
| 3 | [`787ebf22`](https://github.com/websockets/ws/commit/787ebf22ce3d091fb6f931d20b4c7e914ba7cf85) | [dist] 8.21.2 | pass | 0/12 | **0.0%** | 12 | 24.6s | 1.1x | yes |
| 4 | [`e97a20ea`](https://github.com/websockets/ws/commit/e97a20eaa6f2ad7969419eed732a506453251eb9) | [fix] Reject offers with `client_max_window_bits` below config | pass | 8/12 | **66.7%** | 4 | 4.9s | 5.4x | no |
| 5 | [`c791e707`](https://github.com/websockets/ws/commit/c791e707eab3c13dd9a261d2479c3cc4a49a6fed) | [dist] 8.21.3 | pass | 0/12 | **0.0%** | 12 | 21.8s | 1.2x | yes |
| 6 | [`d9b89544`](https://github.com/websockets/ws/commit/d9b89544e627f2a260fb85a6f42c8ecba98d7615) | [fix] Change the ready state after validating the arguments (#23 | pass | 9/12 | **75.0%** | 3 | 4.3s | 6.1x | no |
| 7 | [`73e03eb3`](https://github.com/websockets/ws/commit/73e03eb35b1a84a3b28f906bab6a359231660695) | [ci] Update actions/setup-node action to v7 | pass | 12/12 | **100.0%** | 0 | 4.2s | 6.3x | no |
| 8 | [`8b918b01`](https://github.com/websockets/ws/commit/8b918b01c149c6e4ccb8051bace7f322db94ed8b) | [feature] Introduce the `protocols` option | pass | 9/12 | **75.0%** | 3 | 5.1s | 5.2x | no |
| 9 | [`297202cd`](https://github.com/websockets/ws/commit/297202cdae9b0590629821373b3b679c407f3431) | [dist] 8.22.0 | pass | 0/12 | **0.0%** | 12 | 21.9s | 1.2x | yes |
| 10 | [`85319a72`](https://github.com/websockets/ws/commit/85319a7297318e4c16dd1b0a3c4d8a69b1b55f17) | [minor] Prevent `Sender.frame()` from returning empty chunks | pass | 7/12 | **58.3%** | 5 | 5.6s | 4.7x | no |
| 11 | [`b54ca101`](https://github.com/websockets/ws/commit/b54ca101d1c6927b318f8748523e54c998cdd63e) | [fix] Do not truncate the URL path of IPC URLs at `:` (#2344) | pass | 9/12 | **75.0%** | 3 | 5.1s | 5.2x | no |
| 12 | [`aa91518f`](https://github.com/websockets/ws/commit/aa91518fd469553358a5a063bf1cd850f0749276) | [test] Skip test on Node.js versions where it does not apply (#2 | pass | 11/12 | **91.7%** | 1 | 5.8s | 4.6x | no |
| 13 | [`c9efa883`](https://github.com/websockets/ws/commit/c9efa883a0cd32d2eba7fc34441b012614638103) | [ci] Test on node 27 | pass | 12/12 | **100.0%** | 0 | 3.5s | 7.7x | no |
| 14 | [`2ab3d3e5`](https://github.com/websockets/ws/commit/2ab3d3e5c74f521c41f27da824a06f4e11d28f88) | [minor] Use `http.websocket{M,Unm}ask()` if possible (#2347) | pass | 5/12 | **41.7%** | 7 | 5.9s | 4.5x | no |
| 15 | [`c18a80a1`](https://github.com/websockets/ws/commit/c18a80a10f2769688d90d69c2f96ec7828dfbe62) | [dist] 8.22.1 | pass | 0/12 | **0.0%** | 12 | 20.3s | 1.3x | yes |
| 16 | [`f40ccfff`](https://github.com/websockets/ws/commit/f40ccfff97bbdea2eba574ecd6c1ba88156c73c3) | [doc] Adjust Node.js version requirement in README (#2348) | pass | 12/12 | **100.0%** | 0 | 3.3s | 8.0x | no |
| 17 | [`335a610c`](https://github.com/websockets/ws/commit/335a610c216c982174e746ecec1db448c1a6ec1b) | [perf] Do not retain the read buffer via the frame mask (#2350) | pass | 8/12 | **66.7%** | 4 | 5.2s | 5.1x | no |
| 18 | [`e23d55ee`](https://github.com/websockets/ws/commit/e23d55eebd8ebdbde84be0f9a903b7c4b1880a3b) | [fix] Percent-decode the userinfo of the URL (#2352) | pass | 9/12 | **75.0%** | 3 | 4.5s | 5.8x | no |
| 19 | [`9757c698`](https://github.com/websockets/ws/commit/9757c6987c081780d64c0d115f00dc01fd17b16b) | [fix] Do not modify the `url.URL` object (#2353) | pass | 9/12 | **75.0%** | 3 | 4.5s | 6.0x | no |
| 20 | [`3eec2525`](https://github.com/websockets/ws/commit/3eec2525ab30fe300676d9028d24a3d6028e4fd7) | [perf] Do not retain the read buffer via the close reason (#2354 | pass | 9/12 | **75.0%** | 3 | 6.4s | 4.2x | no |
| 21 | [`2582a67a`](https://github.com/websockets/ws/commit/2582a67a73c040df7859cabbd44d2ddb0e21bb97) | [dist] 8.22.2 | pass | 0/12 | **0.0%** | 12 | 23.3s | 1.1x | yes |
| 22 | [`73d283c2`](https://github.com/websockets/ws/commit/73d283c2e7c91fe4721d0eadfaf876d94d14e55b) | [test] Ensure `DuplexSocket`s automatically emit the `'close'` e | pass | 11/12 | **91.7%** | 1 | 3.4s | 7.8x | no |
| 23 | [`ace7248f`](https://github.com/websockets/ws/commit/ace7248f685b10a87eff882e66c5b37fbee03d63) | [security] Limit automatically sent pending pongs | pass | 9/12 | **75.0%** | 3 | 6.1s | 4.4x | no |
| 24 | [`d3872194`](https://github.com/websockets/ws/commit/d3872194f8f82e30732e6fbd89ea8cd4014b3474) | [dist] 8.23.0 | pass | 0/12 | **0.0%** | 12 | 20.8s | 1.3x | yes |
| 25 | [`6af1b74a`](https://github.com/websockets/ws/commit/6af1b74a4dfc981eb199b1aedbb8f282ab290fd3) | [security] Add latest vulnerability to SECURITY.md | pass | 12/12 | **100.0%** | 0 | 4.1s | 6.5x | no |
| 26 | [`b704a2fe`](https://github.com/websockets/ws/commit/b704a2fee87423055cfdf6f86437a72ad48557aa) | [doc] Add missing parameter names to JSDoc comments (#2356) | pass | 9/12 | **75.0%** | 3 | 6.4s | 4.1x | no |
| 27 | [`0f1aa5db`](https://github.com/websockets/ws/commit/0f1aa5db2c066b77aba6eaf9cd268a37f6f59f91) | [fix] Reject non-decimal window bits values (#2355) | pass | 6/12 | **50.0%** | 6 | 6.5s | 4.1x | no |
| 28 | [`dadc166e`](https://github.com/websockets/ws/commit/dadc166e7c89d36fc919a0f52b485740193f5f98) | [fix] Do not mask a `SharedArrayBuffer` in place (#2358) | pass | 5/12 | **41.7%** | 7 | 5.9s | 4.5x | no |
| 29 | [`fc667e49`](https://github.com/websockets/ws/commit/fc667e495bd63052ac78fc2a149dbf948d1d3d02) | [fix] Emit errors thrown while creating the redirect request (#2 | pass | 9/12 | **75.0%** | 3 | 4.8s | 5.5x | no |
| 30 | [`36b30c05`](https://github.com/websockets/ws/commit/36b30c055303f1d01de71f0486e07798379d40e8) | [doc] Fix typo in permessage-deflate JSDoc (#2363) | pass | 6/12 | **50.0%** | 6 | 6.4s | 4.1x | no |
| 31 | [`0cc91857`](https://github.com/websockets/ws/commit/0cc9185755faa9b92b9efd566a8ee9f65fffd923) | [doc] Clarify that the default masking keys come from a pool (#2 | pass | 12/12 | **100.0%** | 0 | 3.6s | 7.3x | no |
| 32 | [`32e2e01f`](https://github.com/websockets/ws/commit/32e2e01f8725ff40e575040ea6334cc4479b2f09) | [doc] Sort error codes alphabetically | pass | 12/12 | **100.0%** | 0 | 3.6s | 7.3x | no |
| 33 | [`ca20cc80`](https://github.com/websockets/ws/commit/ca20cc80300f97232514132dd4483dc1d9178f73) | [fix] Reject invalid Sec-WebSocket-Version values (#2367) | pass | 9/12 | **75.0%** | 3 | 6.6s | 4.0x | no |
| 34 | [`fe611bf9`](https://github.com/websockets/ws/commit/fe611bf9921a1ec25f39b6de9ec17408deb7eb59) | [perf] Read the first two bytes of a frame in place (#2368) | pass | 8/12 | **66.7%** | 4 | 4.9s | 5.4x | no |
| 35 | [`321d47c8`](https://github.com/websockets/ws/commit/321d47c8ff234a400b55ec606b8aed589328e24b) | [dist] 8.23.1 | pass | 0/12 | **0.0%** | 12 | 22.6s | 1.2x | yes |
| 36 | [`eeb7517a`](https://github.com/websockets/ws/commit/eeb7517a24ab08a4ab990e9bfe3dc842cf4ae2a1) | [ci] Fix linting | pass | 12/12 | **100.0%** | 0 | 3.6s | 7.3x | no |
| 37 | [`a52d1ace`](https://github.com/websockets/ws/commit/a52d1acee9e01de9fae4c15248ea509b6300e91c) | [lint] Fix prettier error | pass | 12/12 | **100.0%** | 0 | 3.6s | 7.3x | no |
| 38 | [`a617d08a`](https://github.com/websockets/ws/commit/a617d08a6502c947efd98daa2a898fff5c010095) | [test] Move istanbul ignore else comments before if blocks | pass | 2/12 | **16.7%** | 10 | 5.8s | 4.6x | no |
| 39 | [`31df89f3`](https://github.com/websockets/ws/commit/31df89f3af335bf9aab5e93e01d953fd34a34992) | [security] Copy non-final fragment payloads into unpooled buffer | pass | 5/12 | **41.7%** | 7 | 5.8s | 4.6x | no |
| 40 | [`3f52e49b`](https://github.com/websockets/ws/commit/3f52e49b796ea15af56bccfd0016e4c694477c19) | [security] Discard any chunk written after an error | pass | 8/12 | **66.7%** | 4 | 6.1s | 4.3x | no |
| 41 | [`b83b6fd7`](https://github.com/websockets/ws/commit/b83b6fd762fb4069b1bc24f8aadf77224c6fef6a) | [dist] 8.23.2 | pass | 0/12 | **0.0%** | 12 | 21.9s | 1.2x | yes |
| 42 | [`67e679fd`](https://github.com/websockets/ws/commit/67e679fdc770370458e865140f60b10603796276) | [security] Add latest vulnerabilities to SECURITY.md | pass | 12/12 | **100.0%** | 0 | 3.0s | 9.0x | no |
| 43 | [`3e5c66ff`](https://github.com/websockets/ws/commit/3e5c66ff84d3115d26374541437f3a12fac8fe1e) | [fix] Send the `Allow` header with the 405 response (#2370) | pass | 9/12 | **75.0%** | 3 | 6.7s | 4.0x | no |
| 44 | [`5bc878c0`](https://github.com/websockets/ws/commit/5bc878c0f03c7af4ec96bdf433c347d35e2a8f54) | [doc] Clarify that enabling `followRedirects` requires caution | pass | 12/12 | **100.0%** | 0 | 3.4s | 7.9x | no |
| 45 | [`56d7ea9b`](https://github.com/websockets/ws/commit/56d7ea9b9dcb2293949cd9a8813572c82aacbf0b) | [fix] Reject invalid extension negotiation responses (#2371) | pass | 6/12 | **50.0%** | 6 | 6.8s | 3.9x | no |
| 46 | [`32a3f0f8`](https://github.com/websockets/ws/commit/32a3f0f8d5f0023b0b0db1d742bdea1382353c8c) | [fix] Abort the handshake on intermediate responses | pass | 9/12 | **75.0%** | 3 | 5.8s | 4.6x | no |
| 47 | [`068aea44`](https://github.com/websockets/ws/commit/068aea44b0a8735fb671a0fc39c0093e1646bfe6) | [fix] Reject multiple extension negotiation responses (#2372) | pass | 6/12 | **50.0%** | 6 | 7.0s | 3.8x | no |
| 48 | [`f0c7ba61`](https://github.com/websockets/ws/commit/f0c7ba61f5733564337178f08b0d99abee406b91) | [fix] Honor `clientNoContextTakeover` even if unacknowledged (#2 | pass | 6/12 | **50.0%** | 6 | 6.1s | 4.4x | no |
| 49 | [`154031a7`](https://github.com/websockets/ws/commit/154031a74978cebe34a43854af90c21187069ce8) | [fix] Send the `Upgrade` header with the 426 response (#2374) | pass | 9/12 | **75.0%** | 3 | 6.5s | 4.1x | no |
| 50 | [`f1d8e068`](https://github.com/websockets/ws/commit/f1d8e06827b23343956aa001998c3037a1e86020) | [test] Fix typos | pass | 11/12 | **91.7%** | 1 | 5.1s | 5.2x | no |
