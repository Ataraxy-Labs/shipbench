# honojs/hono (50 Real Consecutive PRs)

Upstream: https://github.com/honojs/hono  
Base commit: `8cf08ffa` (132 test units, full baseline: `114.0s`)

## Highlighted Terminal Replays

### PR #41: `e15d4f63` (98.3% skipped)

Commit: [e15d4f63](https://github.com/honojs/hono/commit/e15d4f63d2335a62be249f9e5c315047ff5ac5dc) fix(serve-static): check the path returned by rewriteRequestPath (#5756)

```text
$ git checkout -b pr-41 e15d4f63
$ land merge pr-41 --onto main
landed:  pr-41
tests:   116 carried, 2 ran / 118 total (98.3% skipped)
wall:    11.2s (full suite baseline: 114.0s, 10.2x faster)
```

### PR #30: `ee089794` (98.3% skipped)

Commit: [ee089794](https://github.com/honojs/hono/commit/ee089794347e66f4925db1419c1ee0844ffe33e0) fix(method-override): compare the Content-Type media type without regard to case (#5740)

```text
$ git checkout -b pr-30 ee089794
$ land merge pr-30 --onto main
landed:  pr-30
tests:   116 carried, 2 ran / 118 total (98.3% skipped)
wall:    12.3s (full suite baseline: 114.0s, 9.2x faster)
```

### PR #26: `e04b4f2f` (97.5% skipped)

Commit: [e04b4f2f](https://github.com/honojs/hono/commit/e04b4f2fd72bf9f91b124ad6d422bc7eee39a074) fix(linear-router): reject a literal suffix after a regex parameter (#5736)

```text
$ git checkout -b pr-26 e04b4f2f
$ land merge pr-26 --onto main
landed:  pr-26
tests:   115 carried, 3 ran / 118 total (97.5% skipped)
wall:    7.1s (full suite baseline: 114.0s, 16.1x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`2bd851c8`](https://github.com/honojs/hono/commit/2bd851c8489d80f6f03412217793cbcfd9450c86) | ci: pass a token to editorconfig-checker (#5671) | pass | 132/132 | **100.0%** | 0 | 0.1s | 1424.5x | no |
| 2 | [`7d3fc310`](https://github.com/honojs/hono/commit/7d3fc31045e95ed01b4aa02bd0514175436f5d02) | fix(client): remove trailing slashes of the base URL without a r | pass | 122/132 | **92.4%** | 10 | 24.6s | 4.6x | no |
| 3 | [`c59d3dda`](https://github.com/honojs/hono/commit/c59d3ddad4dc07ac16e3fb796d511ee29be0c98b) | fix(jwt): accept only the canonical encoding of a signature (#56 | pass | 126/132 | **95.5%** | 6 | 21.3s | 5.3x | no |
| 4 | [`9075031e`](https://github.com/honojs/hono/commit/9075031ea46533ae3b6e5b6c11f8333d67a7d6c2) | 4.13.21 | pass | 0/132 | **0.0%** | 132 | 81.5s | 1.4x | yes |
| 5 | [`5704c751`](https://github.com/honojs/hono/commit/5704c751370ebbdbb7d34587db0696277982274e) | fix(mount): keep the malformed path guard in the built output (# | pass | 71/132 | **53.8%** | 61 | 14.1s | 8.1x | no |
| 6 | [`dd30c11e`](https://github.com/honojs/hono/commit/dd30c11ee00db2c4712735de9f31287a92d4b852) | fix(basic-auth): throw an error if the username or the password  | pass | 128/132 | **97.0%** | 4 | 10.9s | 10.5x | no |
| 7 | [`979ebdfd`](https://github.com/honojs/hono/commit/979ebdfd7a62000fabfdd7aafd5e1901a700d2aa) | fix(utils/mime): return undefined for an extension that is an in | pass | 125/132 | **94.7%** | 7 | 11.9s | 9.6x | no |
| 8 | [`a4b4e934`](https://github.com/honojs/hono/commit/a4b4e9344f54afec23e9b653807485d4418e0731) | fix(jsx): do not treat a plain object child as an array (#5678) | pass | 108/132 | **81.8%** | 24 | 17.3s | 6.6x | no |
| 9 | [`79f23af6`](https://github.com/honojs/hono/commit/79f23af6080ad49f35f9e4fd1a4d9becb63c552f) | fix(sse): reject line breaks in `retry` (#5679) | pass | 125/132 | **94.7%** | 7 | 11.8s | 9.6x | no |
| 10 | [`d867b9de`](https://github.com/honojs/hono/commit/d867b9deb6a75907e57651fe8d615a8789355ce5) | fix(streaming): accept a sync onError callback (#5680) | pass | 125/132 | **94.7%** | 7 | 14.4s | 7.9x | no |
| 11 | [`a325a491`](https://github.com/honojs/hono/commit/a325a49160682f5ada172f9f02a96627eef3987c) | fix(utils/body): skip keys with `constructor.prototype` in `pars | pass | 53/132 | **40.2%** | 79 | 11.8s | 9.7x | no |
| 12 | [`9c2f2948`](https://github.com/honojs/hono/commit/9c2f2948498434506f9ebc77a213bf67a2da5603) | 4.13.22 | pass | 0/132 | **0.0%** | 132 | 90.0s | 1.3x | yes |
| 13 | [`d6e48048`](https://github.com/honojs/hono/commit/d6e480481384a04ae2404a40243caebb5b2344ab) | Merge commit from fork | pass | 69/132 | **52.3%** | 63 | 12.4s | 9.2x | no |
| 14 | [`0c91d4e7`](https://github.com/honojs/hono/commit/0c91d4e72099e5698a04a105b790c6250f23acd9) | Merge commit from fork | pass | 47/132 | **35.6%** | 85 | 13.6s | 8.4x | no |
| 15 | [`19069e71`](https://github.com/honojs/hono/commit/19069e711d0411a36595526234ad1c57a3f9b00d) | Merge commit from fork | pass | 47/132 | **35.6%** | 85 | 13.6s | 8.4x | no |
| 16 | [`717dc17c`](https://github.com/honojs/hono/commit/717dc17cb80bff270ddc557614fe3c3e1b916a1f) | 4.13.23 | pass | 0/132 | **0.0%** | 132 | 77.5s | 1.5x | yes |
| 17 | [`78e7667f`](https://github.com/honojs/hono/commit/78e7667fc4d10599b5bdcb513a9f8039fdb80be9) | fix(utils/types): end a recursive type of `JSONParsed` with a st | pass | 127/132 | **96.2%** | 5 | 24.5s | 4.6x | no |
| 18 | [`2b188b91`](https://github.com/honojs/hono/commit/2b188b91c732fd347cb05708d7f0002cf316c80f) | 4.13.24 | pass | 0/132 | **0.0%** | 132 | 87.5s | 1.3x | yes |
| 19 | [`ade16fef`](https://github.com/honojs/hono/commit/ade16fef0ec849049ccb44bd07d6df16e65b0441) | Merge pull request #5708 from honojs/v5 | pass | 0/118 | **0.0%** | 118 | 67.3s | 1.7x | no |
| 20 | [`f2d18687`](https://github.com/honojs/hono/commit/f2d18687692ee6300620f80f392f9eaea2c1ab29) | 5.0.0 | pass | 0/118 | **0.0%** | 118 | 78.4s | 1.5x | yes |
| 21 | [`ef4f6637`](https://github.com/honojs/hono/commit/ef4f663760e353fe3695bda08199e05bea5947c2) | fix(linear-router): do not throw on an optional regex parameter  | pass | 115/118 | **97.5%** | 3 | 19.7s | 5.8x | no |
| 22 | [`1821a1c1`](https://github.com/honojs/hono/commit/1821a1c1624d177dd2fc1e371dec00af0e2ded48) | fix(jsx/dom): take only a function returned by a ref callback as | pass | 95/118 | **80.5%** | 23 | 19.5s | 5.8x | no |
| 23 | [`79bd2775`](https://github.com/honojs/hono/commit/79bd2775db214be949e258783caed80ac1e11d06) | fix(linear-router): match a regex parameter with a lazy quantifi | pass | 115/118 | **97.5%** | 3 | 10.4s | 10.9x | no |
| 24 | [`26084dbd`](https://github.com/honojs/hono/commit/26084dbd0522fbd3dcaba550b8f345254e504e74) | fix(middleware): resolve the module augmentation of middleware u | pass | 2/118 | **1.7%** | 116 | 30.1s | 3.8x | yes |
| 25 | [`397574c1`](https://github.com/honojs/hono/commit/397574c1a3839429e322e489f9ef4a7b4e4b2fa5) | fix(linear-router): match a regex parameter that matches zero ch | pass | 115/118 | **97.5%** | 3 | 12.3s | 9.2x | no |
| 26 | [`e04b4f2f`](https://github.com/honojs/hono/commit/e04b4f2fd72bf9f91b124ad6d422bc7eee39a074) | fix(linear-router): reject a literal suffix after a regex parame | pass | 115/118 | **97.5%** | 3 | 7.1s | 16.1x | no |
| 27 | [`408dd6b2`](https://github.com/honojs/hono/commit/408dd6b24538c3d4c58b25d8a1ce4347de6bc675) | fix(router): pass the route path to UnsupportedPathError in Line | pass | 112/118 | **94.9%** | 6 | 11.3s | 10.0x | no |
| 28 | [`3df015d5`](https://github.com/honojs/hono/commit/3df015d5a915268135baa95f744fa07c8a0ac2d7) | fix(router): reject a regex parameter that starts with ^ in RegE | pass | 59/118 | **50.0%** | 59 | 14.0s | 8.1x | no |
| 29 | [`528c479b`](https://github.com/honojs/hono/commit/528c479b63adac93f403633915be864ea9a80626) | fix(client): escape the parameter name in replaceUrlParam (#5739 | pass | 106/118 | **89.8%** | 12 | 11.5s | 9.9x | no |
| 30 | [`ee089794`](https://github.com/honojs/hono/commit/ee089794347e66f4925db1419c1ee0844ffe33e0) | fix(method-override): compare the Content-Type media type withou | pass | 116/118 | **98.3%** | 2 | 12.3s | 9.2x | no |
| 31 | [`4768f666`](https://github.com/honojs/hono/commit/4768f6665e5f5d3ed9c6dfe6ed80760669305fcc) | 5.0.1 | pass | 0/118 | **0.0%** | 118 | 72.8s | 1.6x | yes |
| 32 | [`03358245`](https://github.com/honojs/hono/commit/03358245b7398ee121e9262d4df60465358ff85c) | fix(router): reject a regex parameter with a backreference or a  | pass | 59/118 | **50.0%** | 59 | 13.8s | 8.3x | no |
| 33 | [`9ead0de6`](https://github.com/honojs/hono/commit/9ead0de624652381b9d2ecb2826f645b3bae3970) | fix(router): reject a parameter named __proto__ in all routers ( | pass | 54/118 | **45.8%** | 64 | 13.9s | 8.2x | no |
| 34 | [`292f7462`](https://github.com/honojs/hono/commit/292f7462a2e2e4469110469f2428227413eaafa5) | fix(jwk): add jwtPayload to ContextVariableMap (#5747) | pass | 2/118 | **1.7%** | 116 | 25.4s | 4.5x | yes |
| 35 | [`499d7950`](https://github.com/honojs/hono/commit/499d795013ff1c10fdd033d1a1c09a0b13796686) | fix(aws-lambda,lambda-edge): base64 encode a body with a charset | pass | 118/118 | **100.0%** | 0 | 5.1s | 22.3x | no |
| 36 | [`60b63c79`](https://github.com/honojs/hono/commit/60b63c794efef0f87824e4d8d00480df3010b01d) | fix(aws-lambda): cancel the response body when the destination f | pass | 118/118 | **100.0%** | 0 | 4.5s | 25.2x | no |
| 37 | [`dac2420f`](https://github.com/honojs/hono/commit/dac2420fa00e7fdc586e739b9e31ad7ad0267896) | Merge commit from fork | pass | 118/118 | **100.0%** | 0 | 4.4s | 26.1x | no |
| 38 | [`884c270f`](https://github.com/honojs/hono/commit/884c270f41759b5712b8adfd11d9634413642bb9) | chore(adapters): release @hono/aws-lambda@1.0.3 | pass | 2/118 | **1.7%** | 116 | 85.0s | 1.3x | yes |
| 39 | [`748682ce`](https://github.com/honojs/hono/commit/748682ce2b1dfbb7df56951dd6610e860d2b5243) | chore(adapters): release @hono/lambda-edge@1.0.3 | pass | 2/118 | **1.7%** | 116 | 84.3s | 1.4x | yes |
| 40 | [`f6e5ce14`](https://github.com/honojs/hono/commit/f6e5ce1473781ffa1fa245c78c4767a78988515c) | 5.0.2 | pass | 0/118 | **0.0%** | 118 | 87.9s | 1.3x | yes |
| 41 | [`e15d4f63`](https://github.com/honojs/hono/commit/e15d4f63d2335a62be249f9e5c315047ff5ac5dc) | fix(serve-static): check the path returned by rewriteRequestPath | pass | 116/118 | **98.3%** | 2 | 11.2s | 10.2x | no |
| 42 | [`958f00c0`](https://github.com/honojs/hono/commit/958f00c0e328142117b438905275e9d4e23b0892) | fix(ssg): do not write through a symlink that points outside the | pass | 115/118 | **97.5%** | 3 | 8.9s | 12.8x | no |
| 43 | [`05239fd2`](https://github.com/honojs/hono/commit/05239fd2e7e457281601164603ae5454541b5de7) | Merge commit from fork | pass | 47/118 | **39.8%** | 71 | 18.0s | 6.3x | no |
| 44 | [`dd26925b`](https://github.com/honojs/hono/commit/dd26925bd633b32a93ef6bb194e5fa89e5b8244e) | Merge commit from fork | pass | 110/118 | **93.2%** | 8 | 12.9s | 8.8x | no |
| 45 | [`04660060`](https://github.com/honojs/hono/commit/046600606d8022e313104beba4afcc04a25ec2d3) | 5.0.3 | pass | 0/118 | **0.0%** | 118 | 66.9s | 1.7x | yes |
| 46 | [`3f592ceb`](https://github.com/honojs/hono/commit/3f592cebbc0762d81bb8ae27ae06ba9603d02740) | chore(adapters): release @hono/bun@1.0.2 | pass | 2/118 | **1.7%** | 116 | 77.0s | 1.5x | yes |
| 47 | [`8dbc02ab`](https://github.com/honojs/hono/commit/8dbc02ab9cd4979290198c863ee9de905b69fce3) | chore(adapters): release @hono/deno@1.0.4 | pass | 2/118 | **1.7%** | 116 | 86.2s | 1.3x | yes |
| 48 | [`0c906aa1`](https://github.com/honojs/hono/commit/0c906aa1e4c7de9a72f77181f7b7ddbe66ed8fe9) | chore(adapters): release @hono/ant@1.0.1 | pass | 2/118 | **1.7%** | 116 | 77.7s | 1.5x | yes |
| 49 | [`1ed37d25`](https://github.com/honojs/hono/commit/1ed37d254f61f8023ff49efd54b6a53cd2db615b) | fix(deno): type-check realpath in denoFileSystemModule with hono | pass | 118/118 | **100.0%** | 0 | 5.3s | 21.6x | no |
| 50 | [`aa9467bc`](https://github.com/honojs/hono/commit/aa9467bcdbb4fc82e2b94c12d6d7cf2692c432d6) | chore(adapters): release @hono/deno@1.0.5 | pass | 2/118 | **1.7%** | 116 | 81.6s | 1.4x | yes |
