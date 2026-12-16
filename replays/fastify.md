# fastify/fastify (50 Real Consecutive PRs)

Upstream: https://github.com/fastify/fastify  
Base commit: `36a67047` (198 test units, full baseline: `75.2s`)

## Highlighted Terminal Replays

### PR #39: `a0d49ea1` (99.5% skipped)

Commit: [a0d49ea1](https://github.com/fastify/fastify/commit/a0d49ea1329ba3e080ece5da81cbd4545211c1fe) docs(request): document that request.url is the raw request target (#7338)

```text
$ git checkout -b pr-39 a0d49ea1
$ land merge pr-39 --onto main
landed:  pr-39
tests:   200 carried, 1 ran / 201 total (99.5% skipped)
wall:    5.3s (full suite baseline: 75.2s, 14.2x faster)
```

### PR #32: `92a68f26` (99.5% skipped)

Commit: [92a68f26](https://github.com/fastify/fastify/commit/92a68f2697d453c4e256c95d1f19405f5f7b4d2f) test: cover the coalesced body reader paths (#7327)

```text
$ git checkout -b pr-32 92a68f26
$ land merge pr-32 --onto main
landed:  pr-32
tests:   199 carried, 1 ran / 200 total (99.5% skipped)
wall:    5.7s (full suite baseline: 75.2s, 13.2x faster)
```

### PR #48: `4412a34c` (80.1% skipped)

Commit: [4412a34c](https://github.com/fastify/fastify/commit/4412a34ce3a0993c2680205fa14c8d85e30c5caa) fix(schema): allow `false` as a body content type schema (#7367)

```text
$ git checkout -b pr-48 4412a34c
$ land merge pr-48 --onto main
landed:  pr-48
tests:   161 carried, 40 ran / 201 total (80.1% skipped)
wall:    12.7s (full suite baseline: 75.2s, 5.9x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`825d7722`](https://github.com/fastify/fastify/commit/825d7722e4932a39193729997c76535d0a963b6b) | docs(request): state that runtime-compiled schemas skip header-n | pass | 198/198 | **100.0%** | 0 | 4.6s | 16.5x | no |
| 2 | [`6de5abed`](https://github.com/fastify/fastify/commit/6de5abedb24424f0e8fa3612035d212d580f8d90) | fix: use "URI Too Long" as the error label for FST_ERR_MAX_PARAM | pass | 16/198 | **8.1%** | 182 | 16.2s | 4.6x | no |
| 3 | [`eb087582`](https://github.com/fastify/fastify/commit/eb0875825a3924abc8283cfaaaf8ea7a00cd22a4) | fix(logger): route all internal log lines through LogController  | pass | 10/199 | **5.0%** | 189 | 17.3s | 4.4x | no |
| 4 | [`2ada4bea`](https://github.com/fastify/fastify/commit/2ada4bea78ebeab3aec075cc3d104c2811bb7823) | fix: reject a handlerTimeout above the Node.js timer limit (#721 | pass | 4/199 | **2.0%** | 195 | 20.1s | 3.7x | no |
| 5 | [`ea4311c9`](https://github.com/fastify/fastify/commit/ea4311c9988e585abd697bfd21cdfc06972e2048) | docs(ecosystem): remove deprecated @thecodepace/fastify-http-que | pass | 199/199 | **100.0%** | 0 | 3.3s | 22.9x | no |
| 6 | [`f5757f12`](https://github.com/fastify/fastify/commit/f5757f12298e95210a3e35d81559961b284ad6f1) | docs(ecosystem): remove plugins declared for Fastify ^3 or older | pass | 199/199 | **100.0%** | 0 | 16.4s | 4.6x | no |
| 7 | [`485f1d8e`](https://github.com/fastify/fastify/commit/485f1d8eb2eb315e93bfc433cf92080e1fc380c6) | docs(ecosystem): remove plugins declared for Fastify ^4 only (#7 | pass | 199/199 | **100.0%** | 0 | 3.8s | 20.0x | no |
| 8 | [`a94dc370`](https://github.com/fastify/fastify/commit/a94dc370a08975eeb41597e4aa7f4202bcf8942c) | fix: configure the router with the validated boolean router opti | pass | 14/199 | **7.0%** | 185 | 16.2s | 4.6x | no |
| 9 | [`3b2e9188`](https://github.com/fastify/fastify/commit/3b2e91883bbb6f2b1859c3f84464c275cf835e35) | docs(ecosystem): add validonce | pass | 199/199 | **100.0%** | 0 | 3.8s | 20.1x | no |
| 10 | [`c38830f1`](https://github.com/fastify/fastify/commit/c38830f1c658e11d0599ad15cf226f4f7ace7091) | fix(server): do not crash when the interface list cannot be enum | pass | 84/199 | **42.2%** | 115 | 16.0s | 4.7x | no |
| 11 | [`804b8d60`](https://github.com/fastify/fastify/commit/804b8d601d80aefe844f2a43e020a9c1c7310d7e) | docs: explain favicon route matching pitfall with dynamic routes | pass | 199/199 | **100.0%** | 0 | 3.3s | 22.7x | no |
| 12 | [`a319fa2d`](https://github.com/fastify/fastify/commit/a319fa2dfcfa03452a555c621afb867634946b23) | docs: mention @fastify/autoload in Getting Started (#7077) | pass | 199/199 | **100.0%** | 0 | 4.3s | 17.6x | no |
| 13 | [`34402707`](https://github.com/fastify/fastify/commit/34402707b7743e11e58de0c05f03b455ae7cee41) | fix: key the serialization cache by httpStatus and contentType ( | pass | 11/199 | **5.5%** | 188 | 16.5s | 4.5x | no |
| 14 | [`9af89077`](https://github.com/fastify/fastify/commit/9af89077925be67efad88efb2e2171eeceecb465) | docs: require return reply in async hooks unconditionally (#7271 | pass | 199/199 | **100.0%** | 0 | 3.3s | 22.7x | no |
| 15 | [`45a7975d`](https://github.com/fastify/fastify/commit/45a7975dd39237ec7c129564d6dc5248d3422f08) | docs(ecosystem): remove archived and deleted plugins, update mov | pass | 199/199 | **100.0%** | 0 | 9.0s | 8.3x | no |
| 16 | [`89ec1068`](https://github.com/fastify/fastify/commit/89ec1068e1a4f4e8442c80456bc317a13c77daa2) | feat!: move the ajv option to schemaController.validatorOptions  | pass | 0/199 | **0.0%** | 199 | 63.6s | 1.2x | yes |
| 17 | [`7a9310cd`](https://github.com/fastify/fastify/commit/7a9310cdc6f231587ed79c2e28b82b198fb80ae5) | docs(ecosystem): add @paymos/fastify (#7310) | pass | 199/199 | **100.0%** | 0 | 4.1s | 18.5x | no |
| 18 | [`288dc0d3`](https://github.com/fastify/fastify/commit/288dc0d3a913822f25d29efe46c10b9a51060dc6) | docs(ecosystem): add @agentregistrar/fastify-wag (#7314) | pass | 199/199 | **100.0%** | 0 | 4.2s | 18.0x | no |
| 19 | [`a0bcded7`](https://github.com/fastify/fastify/commit/a0bcded718ba84d7a1f2191340ba251a98ba5092) | docs: fix typos in Routes reference (#7311) | pass | 199/199 | **100.0%** | 0 | 5.0s | 15.1x | no |
| 20 | [`724c9f9b`](https://github.com/fastify/fastify/commit/724c9f9b05a6edd1c700e2cb771bad0505750b7d) | fix(content-type): reject malformed parameter sections (#7295) | pass | 8/199 | **4.0%** | 191 | 17.2s | 4.4x | no |
| 21 | [`558019b1`](https://github.com/fastify/fastify/commit/558019b1d9748113d46a90a1ecdd72875c6987ec) | build(deps-dev): Bump autocannon from 8.0.0 to 9.0.0 in the dev- | pass | 0/199 | **0.0%** | 199 | 73.7s | 1.0x | yes |
| 22 | [`705c3997`](https://github.com/fastify/fastify/commit/705c39972acafec216f3c534ca5629ca8ab0d528) | docs: add @ulisesGascon to security team (#7305) | pass | 199/199 | **100.0%** | 0 | 6.1s | 12.3x | no |
| 23 | [`4d4cf3f7`](https://github.com/fastify/fastify/commit/4d4cf3f727b90ee323280ace61fb86cbc7ab3159) | docs: use querystring for validationContext (#7245) | pass | 199/199 | **100.0%** | 0 | 3.7s | 20.4x | no |
| 24 | [`063db349`](https://github.com/fastify/fastify/commit/063db349c36f04067e281e4ec79050807ccd6fe4) | docs: update contributing guide with v5 and v6 branch references | pass | 199/199 | **100.0%** | 0 | 4.3s | 17.4x | no |
| 25 | [`b7e4b84c`](https://github.com/fastify/fastify/commit/b7e4b84c2da3f90754907ca86f03b5b224214b38) | docs(typescript): fix broken link to @fastify/swagger type defin | pass | 199/199 | **100.0%** | 0 | 4.3s | 17.6x | no |
| 26 | [`54af3f2a`](https://github.com/fastify/fastify/commit/54af3f2ad67ef21a19049837d87d558e00c85c1f) | Merge commit from fork | pass | 11/199 | **5.5%** | 188 | 16.4s | 4.6x | no |
| 27 | [`6866f50c`](https://github.com/fastify/fastify/commit/6866f50c18db58aed40043ae4870076f2581a840) | Merge commit from fork | pass | 13/200 | **6.5%** | 187 | 15.9s | 4.7x | no |
| 28 | [`a92dac38`](https://github.com/fastify/fastify/commit/a92dac38387be27e9bee23108bfaf57738f34e93) | docs: fix typo in Hooks docs (#7322) | pass | 200/200 | **100.0%** | 0 | 4.3s | 17.5x | no |
| 29 | [`38053500`](https://github.com/fastify/fastify/commit/38053500aeeb245ecccbcd8cf2d217353f5c7ceb) | docs(routes): fix host constraint example domain (#7212) | pass | 200/200 | **100.0%** | 0 | 4.3s | 17.3x | no |
| 30 | [`21abb157`](https://github.com/fastify/fastify/commit/21abb157a9c44955255b403cb0f3f195dd6449f0) | docs(server): document named ranges accepted by trustProxy (#722 | pass | 200/200 | **100.0%** | 0 | 5.2s | 14.6x | no |
| 31 | [`ac21a4c8`](https://github.com/fastify/fastify/commit/ac21a4c86d3cb750571918ba0fc7f852dbf0e478) | docs(security): clarify that headers forwarded from a Response a | pass | 200/200 | **100.0%** | 0 | 4.3s | 17.5x | no |
| 32 | [`92a68f26`](https://github.com/fastify/fastify/commit/92a68f2697d453c4e256c95d1f19405f5f7b4d2f) | test: cover the coalesced body reader paths (#7327) | pass | 199/200 | **99.5%** | 1 | 5.7s | 13.2x | no |
| 33 | [`7beeccfb`](https://github.com/fastify/fastify/commit/7beeccfb44f6608aeb21e307e29acbb2a80c8504) | fix(reply): do not forward hop-by-hop and stale framing headers  | pass | 11/201 | **5.5%** | 190 | 16.0s | 4.7x | no |
| 34 | [`a1aa5e0b`](https://github.com/fastify/fastify/commit/a1aa5e0b7586fb746a29708ccc196f210de5577d) | chore(deps): move to the v6 majors of the org dependencies (#731 | pass | 0/201 | **0.0%** | 201 | 73.9s | 1.0x | yes |
| 35 | [`9132a24c`](https://github.com/fastify/fastify/commit/9132a24c558607a6b1f555c857265dcd01e486b1) | Merge commit from fork | pass | 10/201 | **5.0%** | 191 | 18.4s | 4.1x | no |
| 36 | [`237b5e77`](https://github.com/fastify/fastify/commit/237b5e77cbffb1f1ff74a32ff03fe135cc6401a9) | Bumped 6.0.0-alpha.7 | pass | 0/201 | **0.0%** | 201 | 68.0s | 1.1x | yes |
| 37 | [`60a02dc6`](https://github.com/fastify/fastify/commit/60a02dc6f6215cacd232748e1179fff6ac734ac8) | feat!: move the serializerOpts option to schemaController.serial | pass | 4/201 | **2.0%** | 197 | 17.1s | 4.4x | no |
| 38 | [`979444f6`](https://github.com/fastify/fastify/commit/979444f67fc5fc206d9c738e2ab6a3c65c36d56a) | chore(sponsor): remove cloudways (#7331) | pass | 201/201 | **100.0%** | 0 | 3.8s | 20.1x | no |
| 39 | [`a0d49ea1`](https://github.com/fastify/fastify/commit/a0d49ea1329ba3e080ece5da81cbd4545211c1fe) | docs(request): document that request.url is the raw request targ | pass | 200/201 | **99.5%** | 1 | 5.3s | 14.2x | no |
| 40 | [`99693a60`](https://github.com/fastify/fastify/commit/99693a601e85493b50c6589066de7339f6479942) | docs(reply): use lowercase link in the writeEarlyHints example ( | pass | 201/201 | **100.0%** | 0 | 4.4s | 17.1x | no |
| 41 | [`ae078e91`](https://github.com/fastify/fastify/commit/ae078e91aed15d680bdcf6fa61ec1afd3a0bfb0e) | perf: cache the normalized media type on first access (#7358) | pass | 8/201 | **4.0%** | 193 | 16.4s | 4.6x | no |
| 42 | [`4533d76f`](https://github.com/fastify/fastify/commit/4533d76f7ad4ed619a3c135eea8eb6966cc46f3f) | perf(route): batch route initialization in one preReady listener | pass | 16/201 | **8.0%** | 185 | 19.5s | 3.9x | no |
| 43 | [`854a500a`](https://github.com/fastify/fastify/commit/854a500a4c1ff1e525e238566e55682bf59bb069) | perf: keep route contexts on a single hidden class (#7356) | pass | 13/201 | **6.5%** | 188 | 18.2s | 4.1x | no |
| 44 | [`21c4f7d9`](https://github.com/fastify/fastify/commit/21c4f7d9e935e369cb12123f25de1f4bd2b74483) | perf(request): resolve the host once per hostname lookup (#7365) | pass | 10/201 | **5.0%** | 191 | 18.0s | 4.2x | no |
| 45 | [`cb07046b`](https://github.com/fastify/fastify/commit/cb07046b8a75f6ad6708e737e8a5b87b4e9d522d) | perf(reply): reuse payload byte length for HTTP/2 chunking (#736 | pass | 11/201 | **5.5%** | 190 | 16.2s | 4.6x | no |
| 46 | [`e8d54326`](https://github.com/fastify/fastify/commit/e8d543262a2b56e7e03ce892b31a249a99a6da30) | docs(server): correct genReqId default (#7312) | pass | 201/201 | **100.0%** | 0 | 4.3s | 17.3x | no |
| 47 | [`a0df7ee5`](https://github.com/fastify/fastify/commit/a0df7ee5594d4df507220a3a1ba88c5340607bba) | docs: use an absolute URL in the style guide link example (#7185 | pass | 201/201 | **100.0%** | 0 | 4.0s | 18.6x | no |
| 48 | [`4412a34c`](https://github.com/fastify/fastify/commit/4412a34ce3a0993c2680205fa14c8d85e30c5caa) | fix(schema): allow `false` as a body content type schema (#7367) | pass | 161/201 | **80.1%** | 40 | 12.7s | 5.9x | no |
| 49 | [`9b5f08b5`](https://github.com/fastify/fastify/commit/9b5f08b599a9ac319dbfe20fba30364e207f355f) | docs(security): list decoded route params used as paths as out o | pass | 201/201 | **100.0%** | 0 | 4.0s | 19.0x | no |
| 50 | [`7cd35164`](https://github.com/fastify/fastify/commit/7cd35164c1fc71eac0f42178a6ef017dde8383f7) | fix: omit response body for 205 and 304 responses (#7027) | pass | 51/201 | **25.4%** | 150 | 13.2s | 5.7x | no |
