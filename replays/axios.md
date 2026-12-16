# axios/axios (50 Real Consecutive PRs)

Upstream: https://github.com/axios/axios  
Base commit: `1fcaf82d` (74 test units, full baseline: `103.1s`)

## Highlighted Terminal Replays

### PR #49: `7a148cf6` (96.2% skipped)

Commit: [7a148cf6](https://github.com/axios/axios/commit/7a148cf691d39093bcc64e1203e067fa04c89f59) docs: point the README AngularJS link at docs.angularjs.org (#11546)

```text
$ git checkout -b pr-49 7a148cf6
$ land merge pr-49 --onto main
landed:  pr-49
tests:   75 carried, 3 ran / 78 total (96.2% skipped)
wall:    73.6s (full suite baseline: 103.1s, 1.4x faster)
```

### PR #29: `d174ce9e` (96.2% skipped)

Commit: [d174ce9e](https://github.com/axios/axios/commit/d174ce9e2beb3f4119ec8b2ad7e22baa6b4fe216) chore(deps): bump the github-actions group with 2 updates (#11521)

```text
$ git checkout -b pr-29 d174ce9e
$ land merge pr-29 --onto main
landed:  pr-29
tests:   75 carried, 3 ran / 78 total (96.2% skipped)
wall:    74.3s (full suite baseline: 103.1s, 1.4x faster)
```

### PR #45: `489ea6b8` (96.2% skipped)

Commit: [489ea6b8](https://github.com/axios/axios/commit/489ea6b85641b7b57733c84ccd26551f5b33d893) docs: demonstrate interceptor execution order and explain the FIFO option (#11560)

```text
$ git checkout -b pr-45 489ea6b8
$ land merge pr-45 --onto main
landed:  pr-45
tests:   75 carried, 3 ran / 78 total (96.2% skipped)
wall:    76.7s (full suite baseline: 103.1s, 1.3x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`a42a19a8`](https://github.com/axios/axios/commit/a42a19a80b41705f0fee8ab3cfa979effa439fe9) | docs: add missing error codes to the error tables (#11429) | pass | 71/74 | **95.9%** | 3 | 74.1s | 1.4x | no |
| 2 | [`a81d62a2`](https://github.com/axios/axios/commit/a81d62a22e4b291a05d5b087a89fcc9d16075e83) | test: cover cancellation lifecycle and timeout precedence (#1137 | pass | 0/75 | **0.0%** | 75 | 127.3s | 0.8x | no |
| 3 | [`98156eee`](https://github.com/axios/axios/commit/98156eee6c2cb2565e4d7168f00ca237c63e72f3) | docs: correct request config and AxiosHeaders descriptions (#113 | pass | 72/75 | **96.0%** | 3 | 72.1s | 1.4x | no |
| 4 | [`4f203a92`](https://github.com/axios/axios/commit/4f203a92da3afd6152312e340c1c797a2edea9f1) | docs(i18n): add locale prefix to internal links in es, fr, zh do | pass | 72/75 | **96.0%** | 3 | 72.8s | 1.4x | no |
| 5 | [`f0fcec79`](https://github.com/axios/axios/commit/f0fcec79301559587057d25ef3dd7b99ab058ec2) | test(helpers): cover IDN, CIDR and port edge cases in shouldBypa | pass | 71/75 | **94.7%** | 4 | 71.7s | 1.4x | no |
| 6 | [`c07e9818`](https://github.com/axios/axios/commit/c07e9818f22f0a1a206afbf2e0f27f65e7b66053) | docs: note that FormData parsing has a fixed depth limit (#11430 | pass | 72/75 | **96.0%** | 3 | 75.0s | 1.4x | no |
| 7 | [`335e2f84`](https://github.com/axios/axios/commit/335e2f8464f58a3ab485486b8d6964fea3e3f30a) | chore(release): prepare release 1.21.1 (#11435) | pass | 0/75 | **0.0%** | 75 | 96.2s | 1.1x | yes |
| 8 | [`b628e2fc`](https://github.com/axios/axios/commit/b628e2fcc3d26408bf9148f04dfd57391c1ffd52) | fix(headers): register the Content-Encoding shortcuts and declar | pass | 30/75 | **40.0%** | 45 | 80.7s | 1.3x | no |
| 9 | [`bd3401f1`](https://github.com/axios/axios/commit/bd3401f1c5f9a9922c68f1d42f7ebdc03a4b9533) | fix(core): reject nullish url for dispatched requests (#11237) | pass | 49/75 | **65.3%** | 26 | 74.5s | 1.4x | no |
| 10 | [`5da44cd8`](https://github.com/axios/axios/commit/5da44cd85f16499b7830931e10b7bd516c9ad904) | docs(agents): narrow the validator rule to option type and shape | pass | 72/75 | **96.0%** | 3 | 78.1s | 1.3x | no |
| 11 | [`5ae5976c`](https://github.com/axios/axios/commit/5ae5976c49c7843da50360ea3951a38a69b38e83) | chore(deps): bump zizmorcore/zizmor-action from 0.8.0 to 0.8.1 i | pass | 72/75 | **96.0%** | 3 | 77.0s | 1.3x | no |
| 12 | [`83426bc8`](https://github.com/axios/axios/commit/83426bc8bc03be4cab5396d554d52c4863bd8eff) | chore(deps-dev): bump the development_dependencies group with 6  | pass | 0/75 | **0.0%** | 75 | 96.6s | 1.1x | yes |
| 13 | [`4ee8d46f`](https://github.com/axios/axios/commit/4ee8d46fc463770b8f5da718d5449a5b027b2c08) | fix(fetch): close source streams after size-limit errors (#11239 | pass | 0/77 | **0.0%** | 77 | 72.0s | 1.4x | no |
| 14 | [`530adb0a`](https://github.com/axios/axios/commit/530adb0aa507a927a8c7efc1e129c9561e546bf5) | fix(core): reject nullish url in getUri like dispatched requests | pass | 51/77 | **66.2%** | 26 | 72.9s | 1.4x | no |
| 15 | [`85ffbafa`](https://github.com/axios/axios/commit/85ffbafab1a3f4385b6a4118692a6995ce71d9d8) | fix(fetch): cancel ReadableStream body after response stream cap | pass | 50/77 | **64.9%** | 27 | 74.5s | 1.4x | no |
| 16 | [`c0d4c900`](https://github.com/axios/axios/commit/c0d4c900515a55bd1e258eee16adb25c404d56ed) | fix(http): reject negative timeouts instead of crashing the proc | pass | 50/77 | **64.9%** | 27 | 73.5s | 1.4x | no |
| 17 | [`28ca2267`](https://github.com/axios/axios/commit/28ca2267d477a524d4d38634e9ea64bb0ec7a2f2) | chore(deps-dev): bump the development_dependencies group with 3  | pass | 0/77 | **0.0%** | 77 | 96.8s | 1.1x | yes |
| 18 | [`02e99e07`](https://github.com/axios/axios/commit/02e99e0754ab41dbcd2a9986c7a2c6fb8478b76d) | chore(deps): bump peter-evans/create-pull-request from 8.1.1 to  | pass | 74/77 | **96.1%** | 3 | 74.7s | 1.4x | no |
| 19 | [`9f0f4ddf`](https://github.com/axios/axios/commit/9f0f4ddfe72b4c06afafe1a658e6ee53d35b5760) | chore(deps): bump follow-redirects from 1.16.2 to 1.16.3 in the  | pass | 0/77 | **0.0%** | 77 | 95.7s | 1.1x | yes |
| 20 | [`60d72961`](https://github.com/axios/axios/commit/60d72961a6be3cd9ade30d566a95576b9dd3b2ae) | docs: add @hyper-fetch/axios to ECOSYSTEM.md (#11500) | pass | 74/77 | **96.1%** | 3 | 74.2s | 1.4x | no |
| 21 | [`adad57fe`](https://github.com/axios/axios/commit/adad57fe53e647ce56d9549fa768fe13afb4e825) | chore(deps): bump peter-evans/create-pull-request from 8.1.2 to  | pass | 74/77 | **96.1%** | 3 | 72.0s | 1.4x | no |
| 22 | [`a35e6f4e`](https://github.com/axios/axios/commit/a35e6f4ee55dcdec8c7b6f15218d636754c06c66) | chore(deps-dev): bump the development_dependencies group with 6  | pass | 0/77 | **0.0%** | 77 | 99.1s | 1.0x | yes |
| 23 | [`71c87d50`](https://github.com/axios/axios/commit/71c87d506567e2fe37ba9f6fae6a4fc9411583d0) | docs: remove SAP from README sponsors (#11488) | pass | 74/77 | **96.1%** | 3 | 74.9s | 1.4x | no |
| 24 | [`30761070`](https://github.com/axios/axios/commit/307610704699ba531ded4c3cb22b2806af57f646) | docs: add vlt to install instructions (#11504) | pass | 74/77 | **96.1%** | 3 | 76.0s | 1.4x | no |
| 25 | [`b482ab89`](https://github.com/axios/axios/commit/b482ab89f50bebffbfab863e2df31fec4ebc451a) | docs: clarify timeout error codes by adapter (#11507) | pass | 74/77 | **96.1%** | 3 | 73.5s | 1.4x | no |
| 26 | [`a1383048`](https://github.com/axios/axios/commit/a1383048173f3f790a3ec5d35dccad653b241bd4) | docs: correct Russian locale MDN CORS guide link to canonical UR | pass | 74/77 | **96.1%** | 3 | 71.8s | 1.4x | no |
| 27 | [`7c281d8f`](https://github.com/axios/axios/commit/7c281d8f7a054a5a1527a50cbe444e217599274a) | fix: port recent v0.x fixes to v1.x (#11517) | pass | 0/78 | **0.0%** | 78 | 102.7s | 1.0x | yes |
| 28 | [`c3ce6ee3`](https://github.com/axios/axios/commit/c3ce6ee3de8fe82bed2141f14846e2722021865a) | chore(release): prepare release 1.22.0 (#11520) | pass | 0/78 | **0.0%** | 78 | 94.5s | 1.1x | yes |
| 29 | [`d174ce9e`](https://github.com/axios/axios/commit/d174ce9e2beb3f4119ec8b2ad7e22baa6b4fe216) | chore(deps): bump the github-actions group with 2 updates (#1152 | pass | 75/78 | **96.2%** | 3 | 74.3s | 1.4x | no |
| 30 | [`6ab4e949`](https://github.com/axios/axios/commit/6ab4e949bc645eaeb758fde4d2231a6a61d86c17) | chore(deps-dev): bump the development_dependencies group across  | pass | 0/78 | **0.0%** | 78 | 127.3s | 0.8x | yes |
| 31 | [`ca05e486`](https://github.com/axios/axios/commit/ca05e4869e77a950a10563662bde830b0a578edb) | chore(deps-dev): bump cross-spawn from 7.0.6 to 7.1.2 (#11525) | pass | 0/78 | **0.0%** | 78 | 100.1s | 1.0x | yes |
| 32 | [`769be54a`](https://github.com/axios/axios/commit/769be54ae97760b47d9f6d64825c6624edb5ab5b) | chore(deps-dev): bump terser from 5.51.2 to 5.51.4 (#11526) | pass | 0/78 | **0.0%** | 78 | 101.5s | 1.0x | yes |
| 33 | [`12a1c48f`](https://github.com/axios/axios/commit/12a1c48fd236accf241c5d498a34851d86dc5002) | chore(deps-dev): bump cross-spawn from 7.0.6 to 7.1.2 in /tests/ | pass | 75/78 | **96.2%** | 3 | 75.0s | 1.4x | yes |
| 34 | [`1ac7a189`](https://github.com/axios/axios/commit/1ac7a189c416c7ce37a3d876e3c04c20dcc79627) | chore(deps-dev): bump cross-spawn from 7.0.6 to 7.1.2 in /docs ( | pass | 75/78 | **96.2%** | 3 | 78.0s | 1.3x | yes |
| 35 | [`af2d0b6c`](https://github.com/axios/axios/commit/af2d0b6c6eb89d890fd74f0e974e0404e5cfda6d) | perf(core): avoid copying defaults in mergeConfig and skip forEa | pass | 14/78 | **17.9%** | 64 | 77.1s | 1.3x | no |
| 36 | [`b91e6e4d`](https://github.com/axios/axios/commit/b91e6e4d7700a31f8c0c95afffee2f307cf4a2cc) | ci: run unit tests on Node 22, 24 and 26 (#11539) | fail | 74/78 | **94.9%** | 4 | 75.8s | 1.4x | no |
| 37 | [`61978855`](https://github.com/axios/axios/commit/619788552f66c47798a5ce6c9e9fb6fae0126304) | fix(http): report timeout while the response body is downloading | pass | 50/78 | **64.1%** | 28 | 78.3s | 1.3x | no |
| 38 | [`8ae79011`](https://github.com/axios/axios/commit/8ae790114beaeb936e374cee4efd6f9f1c3b5cb4) | chore(deps-dev): bump minimatch from 11.0.9 to 11.0.10 (#11535) | pass | 0/78 | **0.0%** | 78 | 106.5s | 1.0x | yes |
| 39 | [`2df7452a`](https://github.com/axios/axios/commit/2df7452a703afd1a8e006e95966948391ebe0259) | fix: send a Blob or File body's type as Content-Type in the fetc | pass | 51/78 | **65.4%** | 27 | 79.5s | 1.3x | no |
| 40 | [`f3d3e243`](https://github.com/axios/axios/commit/f3d3e243a08deb5aa1f9c1e8d66ad6db537a8be9) | docs: apply v1.21.1/v1.22.0 release notes and docs, clear pre-re | pass | 75/78 | **96.2%** | 3 | 80.2s | 1.3x | no |
| 41 | [`26fd9fd4`](https://github.com/axios/axios/commit/26fd9fd43a0c8690341a4254abcd60649c27e9c2) | fix(fetch): send native FormData as multipart/form-data in Node. | pass | 50/78 | **64.1%** | 28 | 79.8s | 1.3x | no |
| 42 | [`bf3400ae`](https://github.com/axios/axios/commit/bf3400ae07313c85db6fa2ddcf9546bdd7cb8a33) | chore(deps): bump form-data from 4.0.6 to 4.0.7 in the productio | pass | 0/78 | **0.0%** | 78 | 95.4s | 1.1x | yes |
| 43 | [`54bc57e9`](https://github.com/axios/axios/commit/54bc57e93784a0e2e6be93a4a2f11dd745f1fc6f) | chore(deps): bump actions/setup-node from 7.1.0 to 7.2.0 in the  | pass | 75/78 | **96.2%** | 3 | 77.1s | 1.3x | no |
| 44 | [`61ef5cee`](https://github.com/axios/axios/commit/61ef5ceed1756669e78db1ee8cc638914da65f04) | chore(deps-dev): bump the development_dependencies group across  | pass | 0/78 | **0.0%** | 78 | 102.0s | 1.0x | yes |
| 45 | [`489ea6b8`](https://github.com/axios/axios/commit/489ea6b85641b7b57733c84ccd26551f5b33d893) | docs: demonstrate interceptor execution order and explain the FI | pass | 75/78 | **96.2%** | 3 | 76.7s | 1.3x | no |
| 46 | [`d98d06c6`](https://github.com/axios/axios/commit/d98d06c66cd816fd7d1ee3dfac4a040b33327686) | docs: remove broken README CI badge (#11553) | pass | 75/78 | **96.2%** | 3 | 77.8s | 1.3x | no |
| 47 | [`f85feb06`](https://github.com/axios/axios/commit/f85feb066f2bd70c0b9d9c1b464c3916b314adb2) | docs: show how to opt in to HTTP/2 (#11552) | pass | 75/78 | **96.2%** | 3 | 76.8s | 1.3x | no |
| 48 | [`4cfaea90`](https://github.com/axios/axios/commit/4cfaea9071f122e209abad8622b302fc406bd46a) | docs: clarify validateStatus return values (#11551) | pass | 75/78 | **96.2%** | 3 | 77.0s | 1.3x | no |
| 49 | [`7a148cf6`](https://github.com/axios/axios/commit/7a148cf691d39093bcc64e1203e067fa04c89f59) | docs: point the README AngularJS link at docs.angularjs.org (#11 | pass | 75/78 | **96.2%** | 3 | 73.6s | 1.4x | no |
| 50 | [`d0b4227c`](https://github.com/axios/axios/commit/d0b4227ce75fd93ff069aecda4b45361db4371cb) | fix(core): bound AxiosError.toJSON by labeling agents instead of | pass | 13/78 | **16.7%** | 65 | 78.0s | 1.3x | no |
