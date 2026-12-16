# astral-sh/ruff (50 Real Consecutive PRs)

Upstream: https://github.com/astral-sh/ruff  
Base commit: `d63c0e20` (47 test units, full baseline: `619.6s`)

## Highlighted Terminal Replays

### PR #3: `2562244b` (51.1% skipped)

Commit: [2562244b](https://github.com/astral-sh/ruff/commit/2562244b108365db6d66b3f45e897beae095022b) [ty] Solve independent lower bounds with external type variables directly (#31663)

```text
$ git checkout -b pr-3 2562244b
$ land merge pr-3 --onto main
landed:  pr-3
tests:   24 carried, 23 ran / 47 total (51.1% skipped)
wall:    319.2s (full suite baseline: 619.6s, 1.9x faster)
```

### PR #2: `2c06fb1f` (51.1% skipped)

Commit: [2c06fb1f](https://github.com/astral-sh/ruff/commit/2c06fb1ff2a3a16a004e4580507c70674bb3d1ce) [ty] Record `TypedDict` options in the class header (#31684)

```text
$ git checkout -b pr-2 2c06fb1f
$ land merge pr-2 --onto main
landed:  pr-2
tests:   24 carried, 23 ran / 47 total (51.1% skipped)
wall:    345.6s (full suite baseline: 619.6s, 1.8x faster)
```

### PR #7: `8481c126` (51.1% skipped)

Commit: [8481c126](https://github.com/astral-sh/ruff/commit/8481c12682f17bf8415517ac0214e341e3ba502c) [ty] Reuse filtered unions during type inference (#31706)

```text
$ git checkout -b pr-7 8481c126
$ land merge pr-7 --onto main
landed:  pr-7
tests:   24 carried, 23 ran / 47 total (51.1% skipped)
wall:    345.8s (full suite baseline: 619.6s, 1.8x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`837f0775`](https://github.com/astral-sh/ruff/commit/837f0775b208d83ddde56a9c18d143798ac3918c) | [ty] Use CPU simulation for the folding ranges benchmark (#31688 | pass | 0/47 | **0.0%** | 47 | 326.9s | 1.9x | yes |
| 2 | [`2c06fb1f`](https://github.com/astral-sh/ruff/commit/2c06fb1ff2a3a16a004e4580507c70674bb3d1ce) | [ty] Record `TypedDict` options in the class header (#31684) | pass | 24/47 | **51.1%** | 23 | 345.6s | 1.8x | no |
| 3 | [`2562244b`](https://github.com/astral-sh/ruff/commit/2562244b108365db6d66b3f45e897beae095022b) | [ty] Solve independent lower bounds with external type variables | pass | 24/47 | **51.1%** | 23 | 319.2s | 1.9x | no |
| 4 | [`7858a624`](https://github.com/astral-sh/ruff/commit/7858a624e5a404b193bd368436d407c0d118b9e9) | Fix dropped keystrokes in the Ruff playground (#31693) | pass | 24/47 | **51.1%** | 23 | 352.1s | 1.8x | no |
| 5 | [`9cf43b8e`](https://github.com/astral-sh/ruff/commit/9cf43b8e5f04ca115bc9a60162454f2db170cc3a) | [`pycodestyle`] Use the `indent-width` setting in `E111` and `E1 | pass | 10/47 | **21.3%** | 37 | 356.1s | 1.7x | no |
| 6 | [`6d697dd6`](https://github.com/astral-sh/ruff/commit/6d697dd63480e2072b2d5bddbaa56c83d1905427) | [`ruff`] Honor `noqa` suppressions for `needless-else` (`RUF047` | pass | 10/47 | **21.3%** | 37 | 316.3s | 2.0x | no |
| 7 | [`8481c126`](https://github.com/astral-sh/ruff/commit/8481c12682f17bf8415517ac0214e341e3ba502c) | [ty] Reuse filtered unions during type inference (#31706) | pass | 24/47 | **51.1%** | 23 | 345.8s | 1.8x | no |
| 8 | [`2caa5f2b`](https://github.com/astral-sh/ruff/commit/2caa5f2bb33261f007fa8844fbab96961654c831) | [`pylint`] Allow `global` statements that skip an enclosing bind | fail | 0/0 | **0.0%** | 0 | 3.9s | - | no |
| 9 | [`a1c96055`](https://github.com/astral-sh/ruff/commit/a1c960559189ba03636407f4f36a991e480a1737) | [ty] Respect `diagnosticMode` when publishing configuration diag | pass | 24/47 | **51.1%** | 23 | 390.1s | 1.6x | no |
| 10 | [`4d34ce45`](https://github.com/astral-sh/ruff/commit/4d34ce45da25a9b4a740f5453f7d0dc26161e235) | [ty] Skip redundant type normalization during cycle recovery (#3 | pass | 24/47 | **51.1%** | 23 | 370.1s | 1.7x | no |
| 11 | [`75668c7c`](https://github.com/astral-sh/ruff/commit/75668c7c41891fc43e0e041fae96b5f5513fe974) | [ty] Check more collection arguments in Pydantic lax mode (#3171 | pass | 24/47 | **51.1%** | 23 | 872.5s | 0.7x | no |
| 12 | [`5ead3e62`](https://github.com/astral-sh/ruff/commit/5ead3e6289002019d594afe7e379c823b544c835) | [ty] Infer return types for async functions (#31718) | pass | 24/47 | **51.1%** | 23 | 482.6s | 1.3x | no |
| 13 | [`4157836d`](https://github.com/astral-sh/ruff/commit/4157836d5763e54bd9b187874d436a37b0f081d8) | Reuse the Ruff playground workspace across Python edits (#31722) | pass | 24/47 | **51.1%** | 23 | 411.5s | 1.5x | no |
| 14 | [`68ee7e86`](https://github.com/astral-sh/ruff/commit/68ee7e86ace3143d849d0b76b1e62da668a8dc91) | Bump version to 0.17.7 (#31720) | pass | 0/47 | **0.0%** | 47 | 492.0s | 1.3x | yes |
| 15 | [`dcd28a1e`](https://github.com/astral-sh/ruff/commit/dcd28a1ee0c1a52e3a8a9be8733e45535ce3c378) | [ty] Add TOML completions, hovers and validation to the playgrou | pass | 0/47 | **0.0%** | 47 | 550.4s | 1.1x | yes |
| 16 | [`587bee4d`](https://github.com/astral-sh/ruff/commit/587bee4d0c3af055360a83d5e53c91f22ac0229b) | Add ruff.toml completions, hovers and validation to the Ruff pla | pass | 0/47 | **0.0%** | 47 | 472.6s | 1.3x | yes |
| 17 | [`9d55a798`](https://github.com/astral-sh/ruff/commit/9d55a798c9d4befec504ca24840ae571cca393d8) | [ty] Preserve `datetime` subclasses when calling constructors an | pass | 22/47 | **46.8%** | 25 | 438.1s | 1.4x | no |
| 18 | [`6f53a757`](https://github.com/astral-sh/ruff/commit/6f53a7574715a1e69fbe869ee1ab7cd720a38168) | [ty] Detect unused coroutines returned through aliases and `Coro | pass | 22/47 | **46.8%** | 25 | 452.5s | 1.4x | no |
| 19 | [`cc7541cd`](https://github.com/astral-sh/ruff/commit/cc7541cd3743cf7bf3a89ab3154a876d22b3d754) | Fix warnings about unused dependencies and yanked crates in `car | pass | 0/47 | **0.0%** | 47 | 514.1s | 1.2x | yes |
| 20 | [`fb2ae978`](https://github.com/astral-sh/ruff/commit/fb2ae9781c1c9d9643748c34512f0ccd09b656b2) | [ty] Preserve positional types when unpacking aliased tuple unio | pass | 22/47 | **46.8%** | 25 | 498.3s | 1.2x | no |
| 21 | [`f983ef1a`](https://github.com/astral-sh/ruff/commit/f983ef1aee4d7afc4b86dbdec049bf32b6dba8f6) | Share pattern capture lookup across binding and naming checks (# | pass | 0/47 | **0.0%** | 47 | 443.8s | 1.4x | no |
| 22 | [`68579f26`](https://github.com/astral-sh/ruff/commit/68579f262f547bab345090be5fb40b5c26ebc3b9) | Use parser tokens to place comments around a mapping capture (#3 | pass | 3/47 | **6.4%** | 44 | 529.3s | 1.2x | no |
| 23 | [`0b93f1c7`](https://github.com/astral-sh/ruff/commit/0b93f1c7e4ee0e4be7fc719819ae6f92760d7a33) | [ty] Fix signature help before a newline or comment (#31618) | pass | 22/47 | **46.8%** | 25 | 558.9s | 1.1x | no |
| 24 | [`55d44856`](https://github.com/astral-sh/ruff/commit/55d448568dc9048b52bff3909ac0920e1e170916) | [ty] Warm uv's interpreter cache before measuring `simple_script | pass | 22/47 | **46.8%** | 25 | 430.7s | 1.4x | no |
| 25 | [`53b93766`](https://github.com/astral-sh/ruff/commit/53b93766cac231b31494588bee4187d3b20ef03c) | [ty] Fix the display of enum members whose names aren't valid id | pass | 22/47 | **46.8%** | 25 | 534.6s | 1.2x | no |
| 26 | [`4903f3b7`](https://github.com/astral-sh/ruff/commit/4903f3b7d9819939be429201ec417bde982fd806) | [ty] Skip metaclass lookups for names missing from `type` (#3164 | pass | 22/47 | **46.8%** | 25 | 432.1s | 1.4x | no |
| 27 | [`4b56c3a7`](https://github.com/astral-sh/ruff/commit/4b56c3a79e31294b307c0fbce1e64f651d2ed7c2) | Fix build warning when running ty file-watching tests (#31771) | pass | 22/47 | **46.8%** | 25 | 552.9s | 1.1x | no |
| 28 | [`cbeceb98`](https://github.com/astral-sh/ruff/commit/cbeceb98466d91ab09e0a690c3a36f34abaddd44) | [ty] Ignore uv version requirements when generating memory repor | fail | 22/47 | **46.8%** | 25 | 550.8s | - | no |
| 29 | [`caa4acca`](https://github.com/astral-sh/ruff/commit/caa4acca4334411c1fccee39da8d21158b98498b) | [ty] Format the full receiver type once per subscript assignment | pass | 22/47 | **46.8%** | 25 | 518.2s | 1.2x | no |
| 30 | [`b2758cbc`](https://github.com/astral-sh/ruff/commit/b2758cbc6d9bcebb04e5d32ea59ce84c708fe328) | [`flake8-comprehensions`] Split `sum`, `min`, and `max` out of ` | pass | 9/47 | **19.1%** | 38 | 445.5s | 1.4x | no |
| 31 | [`4dad4210`](https://github.com/astral-sh/ruff/commit/4dad4210f3da02cb4b89fecd43d90c64b8616db7) | [`flake8-comprehensions`] Split `reversed(sorted(...))` out of ` | pass | 9/47 | **19.1%** | 38 | 498.6s | 1.2x | no |
| 32 | [`eab264d0`](https://github.com/astral-sh/ruff/commit/eab264d0b1cb40537f1f45ab4ca09e240a2cd60f) | [ty] Skip unrelated scopes when updating lazy snapshots (#31781) | pass | 22/47 | **46.8%** | 25 | 650.9s | 1.0x | no |
| 33 | [`19a26bfd`](https://github.com/astral-sh/ruff/commit/19a26bfd58d1788a70d57f8c4b84ff71f93a56cd) | [ty] Read literal `__all__` without parsing the entire dependenc | pass | 22/47 | **46.8%** | 25 | 658.8s | 0.9x | no |
| 34 | [`5303b3b1`](https://github.com/astral-sh/ruff/commit/5303b3b1efb8a33c1b645f8a4867c0638873bf95) | Move unnecessary collection and sorting rules to `performance` ( | pass | 9/47 | **19.1%** | 38 | 440.2s | 1.4x | no |
| 35 | [`aa767877`](https://github.com/astral-sh/ruff/commit/aa767877ceec82cce3b8359929443b0496303934) | Update the categories of 17 rules (#31690) | fail | 9/47 | **19.1%** | 38 | 502.9s | - | no |
| 36 | [`50e13fc0`](https://github.com/astral-sh/ruff/commit/50e13fc04174c80b253cda9dccdf2aa5ba1a58d1) | [ty] Avoid a stack overflow for a capture after many match cases | pass | 22/47 | **46.8%** | 25 | 519.7s | 1.2x | no |
| 37 | [`93cce734`](https://github.com/astral-sh/ruff/commit/93cce734297dd055b0c5892e463065ae040aaac0) | [ty] Fix attribute completion inside existing names (#30015) | fail | 0/47 | **0.0%** | 47 | 599.2s | - | no |
| 38 | [`e1b133a6`](https://github.com/astral-sh/ruff/commit/e1b133a61edcf51ea7f1f09d984dd92043d7646c) | [ty] Suppress parenthesis completions for enum classes (#30441) | fail | 0/0 | **0.0%** | 0 | 900.5s | - | no |
| 39 | [`d285f54c`](https://github.com/astral-sh/ruff/commit/d285f54c232e6f9e8d10c37f348db309c974cf0b) | [ty] Skip return constraints when argument constraints are unsat | pass | 22/47 | **46.8%** | 25 | 509.5s | 1.2x | no |
| 40 | [`91da9cef`](https://github.com/astral-sh/ruff/commit/91da9cefa4ea5c9582a03ee75846139db9425e34) | [ty] Skip instance attribute inference when ruling out a descrip | pass | 22/47 | **46.8%** | 25 | 472.1s | 1.3x | no |
| 41 | [`4d7145bf`](https://github.com/astral-sh/ruff/commit/4d7145bf00500f7bdb8349464d2b60976dfeadbc) | [ty] Skip speculative calls ruled out by a TypedDict tag (#31802 | pass | 22/47 | **46.8%** | 25 | 674.5s | 0.9x | no |
| 42 | [`5f27e0a4`](https://github.com/astral-sh/ruff/commit/5f27e0a442c9d68a0bbf51c4f2d08c98e8c520f1) | [ty] Reduce memory use for small intersections (#31806) | pass | 22/47 | **46.8%** | 25 | 441.8s | 1.4x | no |
| 43 | [`bab77822`](https://github.com/astral-sh/ruff/commit/bab77822f0922be81b6a7eb80601c5638b75a3aa) | [ty] Reuse generic call solutions when only a fixed operand vari | pass | 22/47 | **46.8%** | 25 | 655.2s | 0.9x | no |
| 44 | [`91fe6ce3`](https://github.com/astral-sh/ruff/commit/91fe6ce3f2c4b0e3a819c0831651e5b279ce93a9) | [ty] Skip specializing parameter types that can't affect argumen | pass | 22/47 | **46.8%** | 25 | 450.9s | 1.4x | no |
| 45 | [`e417be5a`](https://github.com/astral-sh/ruff/commit/e417be5a9cdf2b6c3d938c0af034a9c9dcb3dfa7) | [ty] Fix a language server deadlock when deleting a directory (# | pass | 0/47 | **0.0%** | 47 | 523.7s | 1.2x | no |
| 46 | [`56fa04b1`](https://github.com/astral-sh/ruff/commit/56fa04b14a2e392f63f1e1fc52f45020d5b13ac9) | Discard stale lexer errors when re-lexing a logical line (#31671 | pass | 0/47 | **0.0%** | 47 | 555.6s | 1.1x | no |
| 47 | [`d2d83ab1`](https://github.com/astral-sh/ruff/commit/d2d83ab1b059d55a9e2a9255ed14d1ef5ac19b55) | [`flake8-annotations`] Move missing annotation rules from `pedan | fail | 9/47 | **19.1%** | 38 | 428.0s | - | no |
| 48 | [`6fad35fc`](https://github.com/astral-sh/ruff/commit/6fad35fc4b3919b13f8899615061a3a301aca0ea) | [`flake8-datetimez`] Move seven datetime checks to `restriction` | pass | 9/47 | **19.1%** | 38 | 488.4s | 1.3x | no |
| 49 | [`ce9f029f`](https://github.com/astral-sh/ruff/commit/ce9f029f18878bdec80b33793df232614874b320) | Enable `PLW1514` by default in preview for targets before Python | pass | 9/47 | **19.1%** | 38 | 422.6s | 1.5x | no |
| 50 | [`7155852b`](https://github.com/astral-sh/ruff/commit/7155852bb06a3f85aff7feff7899e28f7ab82cc1) | Move `RUF105` and `RUF201` to `style` (#31701) | pass | 9/47 | **19.1%** | 38 | 415.6s | 1.5x | no |
