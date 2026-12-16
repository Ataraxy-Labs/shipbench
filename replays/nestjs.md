# nestjs/nest (50 Real Consecutive PRs)

Upstream: https://github.com/nestjs/nest  
Base commit: `56058959` (364 test units, full baseline: `157.3s`)

## Highlighted Terminal Replays

### PR #49: `b3b48182` (99.2% skipped)

Commit: [b3b48182](https://github.com/nestjs/nest/commit/b3b4818260d1ee4c0f240099c99d8c5f7c81396a) ci: run the pr content guard through workflow_run (#18892)

```text
$ git checkout -b pr-49 b3b48182
$ land merge pr-49 --onto main
landed:  pr-49
tests:   362 carried, 3 ran / 365 total (99.2% skipped)
wall:    9.3s (full suite baseline: 157.3s, 16.8x faster)
```

### PR #50: `f939ae87` (99.2% skipped)

Commit: [f939ae87](https://github.com/nestjs/nest/commit/f939ae87fc4eaf736017c7a7386d8dcc953f1447) ci: sweep open pull requests the content guard has not scanned (#18896)

```text
$ git checkout -b pr-50 f939ae87
$ land merge pr-50 --onto main
landed:  pr-50
tests:   362 carried, 3 ran / 365 total (99.2% skipped)
wall:    10.9s (full suite baseline: 157.3s, 14.5x faster)
```

### PR #37: `18326f41` (99.2% skipped)

Commit: [18326f41](https://github.com/nestjs/nest/commit/18326f418519b732805a8fbea0974fabf5189bf3) test(core): cap sockets of the other overlapping scope requests (#18847)

```text
$ git checkout -b pr-37 18326f41
$ land merge pr-37 --onto main
landed:  pr-37
tests:   361 carried, 3 ran / 364 total (99.2% skipped)
wall:    10.9s (full suite baseline: 157.3s, 14.4x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`53fbd876`](https://github.com/nestjs/nest/commit/53fbd8761444da5cb2504a4c2fc7fe709d883299) | chore(deps): update dependency prettier to v3.10.1 (#18718) | pass | 361/364 | **99.2%** | 3 | 25.3s | 6.2x | yes |
| 2 | [`174f1831`](https://github.com/nestjs/nest/commit/174f1831ae4b81d7840e60daf313b4500fc9ef58) | chore(deps): update dependency @types/node to v26.6.11 (#18734) | pass | 0/364 | **0.0%** | 364 | 162.5s | 1.0x | yes |
| 3 | [`0a57a1d3`](https://github.com/nestjs/nest/commit/0a57a1d3999d59c2831966c154c6397b0f08c252) | fix(fastify): listen with a backlog after the host (#18736) | pass | 355/364 | **97.5%** | 9 | 20.0s | 7.9x | no |
| 4 | [`3b0848ea`](https://github.com/nestjs/nest/commit/3b0848ea3ffcb3413e1125824ffee89ee583e8dc) | chore(deps): update dependency redis to v6.4.0 (#18738) | pass | 0/364 | **0.0%** | 364 | 177.8s | 0.9x | yes |
| 5 | [`43ca9266`](https://github.com/nestjs/nest/commit/43ca9266fb31c756a006087d7046084d95069aa3) | chore(deps): update dependency amqplib to v2.4.2 (#18735) | pass | 0/364 | **0.0%** | 364 | 136.9s | 1.1x | yes |
| 6 | [`8929e5a9`](https://github.com/nestjs/nest/commit/8929e5a9a376bb7d2f660770bfd5bf81a7062376) | fix(deps): update graphql-tools monorepo (#18737) | pass | 361/364 | **99.2%** | 3 | 14.5s | 10.8x | yes |
| 7 | [`e48d7589`](https://github.com/nestjs/nest/commit/e48d75898de7a8a386faa674676735f3e05f8c9b) | feat(testing): accept the instrument option in testing modules ( | pass | 323/364 | **88.7%** | 41 | 13.6s | 11.5x | no |
| 8 | [`c7e875b6`](https://github.com/nestjs/nest/commit/c7e875b6970d7ca1f709b882aac1109337e8ce89) | fix(websockets): handle each disconnect once when a hook kicks c | pass | 354/364 | **97.3%** | 10 | 13.4s | 11.7x | no |
| 9 | [`b05385b1`](https://github.com/nestjs/nest/commit/b05385b100593e55a5a40c26803675eb701e0b7c) | chore(release): publish v12.6.3 release | pass | 0/364 | **0.0%** | 364 | 82.2s | 1.9x | yes |
| 10 | [`a4c2a51a`](https://github.com/nestjs/nest/commit/a4c2a51ae9e206a21da27a6af565180a33daa809) | refactor: use the native own property check everywhere (#18748) | pass | 120/364 | **33.0%** | 244 | 14.6s | 10.8x | no |
| 11 | [`69a6e280`](https://github.com/nestjs/nest/commit/69a6e28067e8beab95c0747d0f7c45abc98cdfc2) | fix(websockets): deduplicate falsy custom-adapter client disconn | pass | 354/364 | **97.3%** | 10 | 14.0s | 11.2x | no |
| 12 | [`3794a06a`](https://github.com/nestjs/nest/commit/3794a06a744a3e0f3abfeccf55bf1a4d11f8cd96) | fix(node): honor the highest quality of duplicate redirect types | pass | 356/364 | **97.8%** | 8 | 11.8s | 13.4x | no |
| 13 | [`201dfc80`](https://github.com/nestjs/nest/commit/201dfc8080e140fe3165430eb06d773563c7018a) | fix(express,fastify,node): serve neutral routes with no custom v | pass | 348/364 | **95.6%** | 16 | 14.8s | 10.6x | no |
| 14 | [`5667dfe6`](https://github.com/nestjs/nest/commit/5667dfe67fb45f32af478a7a05647b12f9063b40) | fix(node,express): answer a streamable file destroyed before the | pass | 353/364 | **97.0%** | 11 | 11.5s | 13.7x | no |
| 15 | [`dec74929`](https://github.com/nestjs/nest/commit/dec7492922d9b0556d75355cd58dc591ebfa5a86) | fix(testing): forward provided modules to the base instance load | pass | 355/364 | **97.5%** | 9 | 11.9s | 13.2x | no |
| 16 | [`3b04bb20`](https://github.com/nestjs/nest/commit/3b04bb20de0620c0f3a7dfed89d97d84afe29972) | fix(common): keep a zero message in HttpException.createBody (#1 | pass | 145/364 | **39.8%** | 219 | 15.4s | 10.2x | no |
| 17 | [`d9a54609`](https://github.com/nestjs/nest/commit/d9a546092b326e52d36fb57593f8ef29399b98ad) | build(core): declare the standard schema types dependency (#1875 | pass | 0/364 | **0.0%** | 364 | 112.5s | 1.4x | yes |
| 18 | [`50e2c192`](https://github.com/nestjs/nest/commit/50e2c19281fdcd2667d2667dfc4b907b376b851b) | fix(common): return the converted value when transform options a | pass | 171/364 | **47.0%** | 193 | 15.7s | 10.0x | no |
| 19 | [`764f49fe`](https://github.com/nestjs/nest/commit/764f49fe0707370699b51428b965f5bae6aedf89) | fix(microservices): keep the name of a grpc stream method handle | pass | 346/364 | **95.1%** | 18 | 14.7s | 10.7x | no |
| 20 | [`0130b183`](https://github.com/nestjs/nest/commit/0130b183a83e58599cf8d6834ef5380249f5c6a1) | fix(microservices): send a mongoose document over kafka as its j | pass | 344/364 | **94.5%** | 20 | 12.9s | 12.2x | no |
| 21 | [`6f228cba`](https://github.com/nestjs/nest/commit/6f228cba698022eb331d80cb1de2e6acc7f6e6ea) | fix(fastify): fail streamed multipart parsing when client discon | pass | 353/364 | **97.0%** | 11 | 12.8s | 12.3x | no |
| 22 | [`bdd16758`](https://github.com/nestjs/nest/commit/bdd16758bd5e36b2142cd312d822a82313ee35e2) | fix(microservices): use the default value of an option set to un | pass | 330/364 | **90.7%** | 34 | 17.3s | 9.1x | no |
| 23 | [`19e2cee1`](https://github.com/nestjs/nest/commit/19e2cee1605d9f62601bdcc73cc5c5c03dd9041f) | fix(core): convert the last wildcard in legacy route paths (#187 | pass | 266/364 | **73.1%** | 98 | 12.9s | 12.2x | no |
| 24 | [`9004881c`](https://github.com/nestjs/nest/commit/9004881c0fe18762b7c6c2c1a3c146465445ef5d) | fix(microservices): send as json a kafka value with no to-string | pass | 344/364 | **94.5%** | 20 | 14.2s | 11.1x | no |
| 25 | [`48cae9f4`](https://github.com/nestjs/nest/commit/48cae9f4515923fd06bf9e95f4108aec08c5dbc6) | build: load the gulp tasks with tsx instead of ts-node (#18799) | pass | 0/364 | **0.0%** | 364 | 89.3s | 1.8x | yes |
| 26 | [`44e4f36e`](https://github.com/nestjs/nest/commit/44e4f36ef72f40b6a0a517b2095464493ba3932f) | fix(express): close kept-alive connections while the app shuts d | pass | 354/364 | **97.3%** | 10 | 15.4s | 10.2x | no |
| 27 | [`247d87f6`](https://github.com/nestjs/nest/commit/247d87f6c7adec8fc06403a150c40ae0c616fce1) | fix(fastify): close kept-alive connections while the app shuts d | pass | 355/364 | **97.5%** | 9 | 16.1s | 9.8x | no |
| 28 | [`cc26a1d3`](https://github.com/nestjs/nest/commit/cc26a1d34fbf12ad74c69c011101b7c43bb973d1) | fix(core): convert earlier (.*) segments in legacy route paths ( | pass | 266/364 | **73.1%** | 98 | 13.9s | 11.3x | no |
| 29 | [`61580e2b`](https://github.com/nestjs/nest/commit/61580e2bd747fe8af8679443c27d856863701d25) | fix(core): resolve falsy values from scoped factories (#18825) | pass | 233/364 | **64.0%** | 131 | 47.9s | 3.3x | no |
| 30 | [`fc611e9c`](https://github.com/nestjs/nest/commit/fc611e9cdf7c09758ec694e1b01b82313e8cd166) | fix(fastify): use nest's version constraint on a passed-in insta | pass | 355/364 | **97.5%** | 9 | 12.6s | 12.5x | no |
| 31 | [`5fd6ad09`](https://github.com/nestjs/nest/commit/5fd6ad098e0bf2178cd0347ab9667e5667878803) | refactor(websockets): drop the non-null assertion on the preview | pass | 324/364 | **89.0%** | 40 | 153.0s | 1.0x | no |
| 32 | [`6fa79cb2`](https://github.com/nestjs/nest/commit/6fa79cb2dabe1e2b46ea92bf8534a918c49022b9) | style: format the files that drifted from prettier (#18838) | pass | 98/364 | **26.9%** | 266 | 98.1s | 1.6x | no |
| 33 | [`95b4985a`](https://github.com/nestjs/nest/commit/95b4985a5bfa77a722545913e25181abbc210c34) | fix(common): return the incoming value with only transform optio | pass | 171/364 | **47.0%** | 193 | 101.9s | 1.5x | no |
| 34 | [`bf18b12f`](https://github.com/nestjs/nest/commit/bf18b12f17562bc08cac5ea0d27bd3cf8992eef8) | fix(common): validate each file of each field in the parse file  | pass | 173/364 | **47.5%** | 191 | 15.6s | 10.1x | no |
| 35 | [`1d4240ea`](https://github.com/nestjs/nest/commit/1d4240ead2bfd5535ed7b16c62303db80cc0eeaa) | fix(core): deny access when a guard's observable completes empty | pass | 232/364 | **63.7%** | 132 | 15.7s | 10.1x | no |
| 36 | [`7d45d6ac`](https://github.com/nestjs/nest/commit/7d45d6ac24d63fab2af5b5c9b58a37f22ceec770) | fix(microservices): nack rmq messages the deserializer fails on  | pass | 350/364 | **96.2%** | 14 | 14.8s | 10.6x | no |
| 37 | [`18326f41`](https://github.com/nestjs/nest/commit/18326f418519b732805a8fbea0974fabf5189bf3) | test(core): cap sockets of the other overlapping scope requests  | pass | 361/364 | **99.2%** | 3 | 10.9s | 14.4x | no |
| 38 | [`03e9f78a`](https://github.com/nestjs/nest/commit/03e9f78a57e611a74ea9000a056b4870324629e8) | fix(common): redact the values of symbol keys in logs (#18853) | pass | 121/364 | **33.2%** | 243 | 14.5s | 10.9x | no |
| 39 | [`83d65dc5`](https://github.com/nestjs/nest/commit/83d65dc57a82d81e640626e235bec280e2c791aa) | fix(core): take the scope of the factory in useFactory() overrid | pass | 230/364 | **63.2%** | 134 | 15.2s | 10.4x | no |
| 40 | [`910b0c70`](https://github.com/nestjs/nest/commit/910b0c709bd0c599589ae946d1b27cc906ec62b8) | refactor(core): extract the duplicate isThenable guard into a he | pass | 0/364 | **0.0%** | 364 | 16.6s | 9.5x | no |
| 41 | [`b60a70f0`](https://github.com/nestjs/nest/commit/b60a70f089f6b783205f6ffd3a0e6e82c2de1ef3) | fix(core): call lifecycle hooks of a shared instance once (#1886 | pass | 318/364 | **87.4%** | 46 | 15.1s | 10.4x | no |
| 42 | [`41d2d064`](https://github.com/nestjs/nest/commit/41d2d064e13c48999ef71f60cbefd6e549b88012) | fix(microservices): answer async grpc stream handlers after stre | pass | 351/364 | **96.4%** | 13 | 14.6s | 10.8x | no |
| 43 | [`448ece85`](https://github.com/nestjs/nest/commit/448ece8592450f30c12b2f3e6566f42c449dfbd1) | fix(microservices): drain the nats subscriptions on graceful shu | pass | 0/365 | **0.0%** | 365 | 16.1s | 9.8x | no |
| 44 | [`6c2562d9`](https://github.com/nestjs/nest/commit/6c2562d998c2ccecc3c76806ffa343864f701323) | fix(microservices): include return buffers option in redis optio | pass | 349/365 | **95.6%** | 16 | 13.6s | 11.6x | no |
| 45 | [`a4cb4de9`](https://github.com/nestjs/nest/commit/a4cb4de99829767b3aac169e7cbb481f94c65500) | fix(microservices): complete connection$ and unsubscribe on rmq  | pass | 349/365 | **95.6%** | 16 | 13.2s | 11.9x | no |
| 46 | [`bfebc758`](https://github.com/nestjs/nest/commit/bfebc75880b4b90f7e869a3bf3e691a6a1986783) | fix(node): do not take a redirect status code that is not a numb | pass | 357/365 | **97.8%** | 8 | 12.1s | 13.1x | no |
| 47 | [`8e6420b7`](https://github.com/nestjs/nest/commit/8e6420b7c16f70412951452bf24411ae261288e1) | fix(core): decorate value overrides with the instrument (#18889) | pass | 237/365 | **64.9%** | 128 | 12.8s | 12.2x | no |
| 48 | [`f4ec6fd9`](https://github.com/nestjs/nest/commit/f4ec6fd9ff3881a2d8cc724b1c99de6be27048d3) | fix(node): send ArrayBuffer bodies as binary instead of a json d | pass | 357/365 | **97.8%** | 8 | 14.2s | 11.1x | no |
| 49 | [`b3b48182`](https://github.com/nestjs/nest/commit/b3b4818260d1ee4c0f240099c99d8c5f7c81396a) | ci: run the pr content guard through workflow_run (#18892) | pass | 362/365 | **99.2%** | 3 | 9.3s | 16.8x | no |
| 50 | [`f939ae87`](https://github.com/nestjs/nest/commit/f939ae87fc4eaf736017c7a7386d8dcc953f1447) | ci: sweep open pull requests the content guard has not scanned ( | pass | 362/365 | **99.2%** | 3 | 10.9s | 14.5x | no |
