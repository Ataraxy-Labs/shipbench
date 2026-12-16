# excalidraw/excalidraw (50 Real Consecutive PRs)

Upstream: https://github.com/excalidraw/excalidraw  
Base commit: `9e9621b8` (151 test units, full baseline: `273.3s`)

## Highlighted Terminal Replays

### PR #22: `9eb7bb7a` (99.4% skipped)

Commit: [9eb7bb7a](https://github.com/excalidraw/excalidraw/commit/9eb7bb7aa89429b2463ac767bae505553d48603d) fix(repo): keep the bundle stats' file names the same across builds (#12794)

```text
$ git checkout -b pr-22 9eb7bb7a
$ land merge pr-22 --onto main
landed:  pr-22
tests:   159 carried, 1 ran / 160 total (99.4% skipped)
wall:    82.1s (full suite baseline: 273.3s, 3.3x faster)
```

### PR #17: `f4e5226a` (98.1% skipped)

Commit: [f4e5226a](https://github.com/excalidraw/excalidraw/commit/f4e5226a3d84d51758e5967c23674f3671c11ea5) fix(editor): memory leak when embedding fonts in an SVG export (#12755)

```text
$ git checkout -b pr-17 f4e5226a
$ land merge pr-17 --onto main
landed:  pr-17
tests:   152 carried, 3 ran / 155 total (98.1% skipped)
wall:    36.4s (full suite baseline: 273.3s, 7.5x faster)
```

## All 50 Commits (In Order)

| # | Commit | Subject | Status | Carried / Total | Skipped | Ran | Wall | Speedup | Manifest |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | [`82190fb2`](https://github.com/excalidraw/excalidraw/commit/82190fb28f58070b34b4017e70c0e2e83701a8e3) | feat(editor): `w` wrap tweaks: frame what's inside the selection | pass | 31/151 | **20.5%** | 120 | 167.6s | 1.6x | no |
| 2 | [`c0a0ca34`](https://github.com/excalidraw/excalidraw/commit/c0a0ca348faa273c768de839a22df113f997c095) | feat(editor): pick the flowchart Alt+arrow target by a single di | pass | 31/151 | **20.5%** | 120 | 166.4s | 1.6x | no |
| 3 | [`680f58cc`](https://github.com/excalidraw/excalidraw/commit/680f58ccfdaa1ae5b7f606ad4568f6df46acacb5) | feat(app): return 404 for unknown paths (#12654) | pass | 0/152 | **0.0%** | 152 | 182.7s | 1.5x | no |
| 4 | [`9fbeaed5`](https://github.com/excalidraw/excalidraw/commit/9fbeaed54aaad8dc06d32ba176a9bc20fb827109) | feat(app): rotate promo banner messages per editor load (#12664) | pass | 46/152 | **30.3%** | 106 | 105.0s | 2.6x | no |
| 5 | [`d732d4f3`](https://github.com/excalidraw/excalidraw/commit/d732d4f3d50e6ac092ec6e86a4e04a40546a9395) | fix(editor): text auto-resize follow-ups (#12672) | pass | 48/152 | **31.6%** | 104 | 198.0s | 1.4x | no |
| 6 | [`894589f3`](https://github.com/excalidraw/excalidraw/commit/894589f39979ef567c46962f32f4cf6ab8b1f926) | feat(editor): keep editing text when the window loses focus (#12 | pass | 0/153 | **0.0%** | 153 | 55.7s | 4.9x | no |
| 7 | [`9fbd8468`](https://github.com/excalidraw/excalidraw/commit/9fbd8468f2719374b0817cdd46b1c51c66757605) | fix(editor): tear down an open text editor when the app unmounts | pass | 48/153 | **31.4%** | 105 | 246.8s | 1.1x | no |
| 8 | [`091bc0e9`](https://github.com/excalidraw/excalidraw/commit/091bc0e9d86fef5727c3f4d148a73e441b064ed1) | chore(editor): Update translations from Crowdin (#12070) | pass | 46/153 | **30.1%** | 107 | 75.8s | 3.6x | no |
| 9 | [`2c3dcc06`](https://github.com/excalidraw/excalidraw/commit/2c3dcc06ec807e81ab9437eceb1a8f7a3c590743) | fix(editor): prevent frame-drag lag when selecting large groups  | pass | 0/154 | **0.0%** | 154 | 59.3s | 4.6x | no |
| 10 | [`9c2e462e`](https://github.com/excalidraw/excalidraw/commit/9c2e462ec23e54c4cf0493328840d6a27191c674) | fix(packages/excalidraw): preserve color picker focus in seconda | pass | 49/154 | **31.8%** | 105 | 58.8s | 4.6x | no |
| 11 | [`542ad76f`](https://github.com/excalidraw/excalidraw/commit/542ad76fa6968b370a48de4ed2491a5b308cdbc0) | fix(editor): keep group intact when dragging a member within the | pass | 49/154 | **31.8%** | 105 | 48.0s | 5.7x | no |
| 12 | [`eaa7fa32`](https://github.com/excalidraw/excalidraw/commit/eaa7fa32a6645ae9da57eda548e838d0e2a024a1) | feat(editor): paste multiline text as a single element, with a t | pass | 0/155 | **0.0%** | 155 | 54.0s | 5.1x | no |
| 13 | [`5681e7d8`](https://github.com/excalidraw/excalidraw/commit/5681e7d8be319092b13979e947afe632d5a4a525) | revert(app): restore simple eplus banner (#12735) | pass | 47/155 | **30.3%** | 108 | 49.5s | 5.5x | no |
| 14 | [`b55c9ee9`](https://github.com/excalidraw/excalidraw/commit/b55c9ee92e0cb81429041871d57fbbf10d1b443a) | feat(editor): remember pasting multiline text split into lines ( | pass | 16/155 | **10.3%** | 139 | 145.0s | 1.9x | no |
| 15 | [`dabd83c4`](https://github.com/excalidraw/excalidraw/commit/dabd83c4aa6b9e42d0dd0a42be62200eb8e3cce9) | fix(editor): keep the split-paste preference in the app state, n | pass | 43/155 | **27.7%** | 112 | 114.3s | 2.4x | no |
| 16 | [`aac07cad`](https://github.com/excalidraw/excalidraw/commit/aac07cad0996d8ea96a202a21f4d679b1d90f2a4) | docs(repo): refresh the README with a new banner and CLI and MCP | pass | 0/155 | **0.0%** | 155 | 195.2s | 1.4x | no |
| 17 | [`f4e5226a`](https://github.com/excalidraw/excalidraw/commit/f4e5226a3d84d51758e5967c23674f3671c11ea5) | fix(editor): memory leak when embedding fonts in an SVG export ( | pass | 152/155 | **98.1%** | 3 | 36.4s | 7.5x | no |
| 18 | [`a0d99e71`](https://github.com/excalidraw/excalidraw/commit/a0d99e7191a5a0c6c08268c7a3742a36bb5c0fe6) | feat(editor): Elbow arrow inline binding on Alt (#12652) | pass | 15/155 | **9.7%** | 140 | 54.5s | 5.0x | no |
| 19 | [`4a12effe`](https://github.com/excalidraw/excalidraw/commit/4a12effe9a774816dcdaf2cd9d40adf3c246c9b5) | feat(editor): inside-bind elbow arrows started inside enclosing  | pass | 32/155 | **20.6%** | 123 | 50.5s | 5.4x | no |
| 20 | [`ea74995a`](https://github.com/excalidraw/excalidraw/commit/ea74995af2260a06eae269a4fc814d7b574dbd71) | feat(packages/excalidraw): Extended fonts support (#11601) | pass | 0/160 | **0.0%** | 160 | 210.4s | 1.3x | yes |
| 21 | [`30a4c631`](https://github.com/excalidraw/excalidraw/commit/30a4c631a5e4ffc1c1f9dab6a54b6dca495bc676) | chore(repo): Move to pnpm (#12655) | pass | 0/160 | **0.0%** | 160 | 164.6s | 1.7x | yes |
| 22 | [`9eb7bb7a`](https://github.com/excalidraw/excalidraw/commit/9eb7bb7aa89429b2463ac767bae505553d48603d) | fix(repo): keep the bundle stats' file names the same across bui | pass | 159/160 | **99.4%** | 1 | 82.1s | 3.3x | no |
| 23 | [`c2fe3798`](https://github.com/excalidraw/excalidraw/commit/c2fe379867cca5c275efa78a443b20fdcf02af0d) | chore(repo): don't install package versions younger than 7 days  | pass | 0/160 | **0.0%** | 160 | 239.0s | 1.1x | yes |
| 24 | [`548eff0c`](https://github.com/excalidraw/excalidraw/commit/548eff0c3dedbee7a1839f66940098e65d9446a2) | feat(packages/excalidraw): [ui] rewrite ui regions (#11787) | pass | 0/161 | **0.0%** | 161 | 181.7s | 1.5x | no |
| 25 | [`b03c3bb2`](https://github.com/excalidraw/excalidraw/commit/b03c3bb2c6ca1022b3149cd7fc39071fdbe8ccf1) | chore(packages/excalidraw): vendor roughjs as @excalidraw/sloppy | pass | 0/163 | **0.0%** | 163 | 175.9s | 1.6x | yes |
| 26 | [`6515c7d2`](https://github.com/excalidraw/excalidraw/commit/6515c7d22aae3a65a3d2906e35896a0e7ad61672) | fix(editor): keep toggled commands as last used in command palet | pass | 0/164 | **0.0%** | 164 | 180.0s | 1.5x | no |
| 27 | [`4372494d`](https://github.com/excalidraw/excalidraw/commit/4372494df0805507ec302026cdc69ae76b9304dc) | feat(editor): offer the display's pixel scale and show output si | pass | 49/164 | **29.9%** | 115 | 156.4s | 1.7x | no |
| 28 | [`597a2c8f`](https://github.com/excalidraw/excalidraw/commit/597a2c8fcbfba4f99d3a4d3b0758c663eb18657c) | fix(editor): retry Mermaid chunks that fail to load before askin | pass | 56/164 | **34.1%** | 108 | 176.5s | 1.5x | no |
| 29 | [`d9c9e1ce`](https://github.com/excalidraw/excalidraw/commit/d9c9e1cedb295af1f2357394464c486fd66be23f) | feat(editor): command palette fixes + more commands (#12837) | pass | 54/164 | **32.9%** | 110 | 181.2s | 1.5x | no |
| 30 | [`4ad1c828`](https://github.com/excalidraw/excalidraw/commit/4ad1c828a43f06a0526ac9c72d8a07031bce9891) | feat(editor): show recently used commands that fit the selection | pass | 57/164 | **34.8%** | 107 | 143.2s | 1.9x | no |
| 31 | [`b368c3bb`](https://github.com/excalidraw/excalidraw/commit/b368c3bb37b29b7dcd583c6daf4e186eb3cb6053) | fix(editor): remove white border around the user list pill in da | pass | 57/164 | **34.8%** | 107 | 142.5s | 1.9x | no |
| 32 | [`55f85911`](https://github.com/excalidraw/excalidraw/commit/55f85911b7c4d6c41a8e3db745026cf6a569de22) | fix(editor): route elbow arrows after their bound elements in mu | pass | 73/164 | **44.5%** | 91 | 158.1s | 1.7x | no |
| 33 | [`feeacb2e`](https://github.com/excalidraw/excalidraw/commit/feeacb2e4417da002efa5eb74caad858514182e1) | test(repo): skip nested worktrees and speed up tests that render | pass | 0/164 | **0.0%** | 164 | 64.3s | 4.3x | no |
| 34 | [`c22fb799`](https://github.com/excalidraw/excalidraw/commit/c22fb7990998bc16cc5643b5e91f071032e25fb2) | fix(editor): detect pasted CSV with quoted cells as a chart (#12 | pass | 55/164 | **33.5%** | 109 | 69.7s | 3.9x | no |
| 35 | [`d5e555a3`](https://github.com/excalidraw/excalidraw/commit/d5e555a3bf6533cc652f6b5e53d68a399968bbf5) | feat(editor): redesign the context menu with submenus and icons  | pass | 54/164 | **32.9%** | 110 | 58.1s | 4.7x | no |
| 36 | [`ea1f017c`](https://github.com/excalidraw/excalidraw/commit/ea1f017c1e374a7207c2bd8083a4d1dfa102b2e3) | refactor(editor): move the context menu logic out of App.tsx (#1 | pass | 0/164 | **0.0%** | 164 | 50.9s | 5.4x | no |
| 37 | [`22683136`](https://github.com/excalidraw/excalidraw/commit/226831368ade0e3af4946ca87c79b00a1bb10b86) | fix(editor): keep the selection when a long-press opens the cont | pass | 57/164 | **34.8%** | 107 | 62.1s | 4.4x | no |
| 38 | [`f50332d5`](https://github.com/excalidraw/excalidraw/commit/f50332d53b64180fa3907308a477120cf9559632) | feat(editor): ellipse arcs (pie wedges) (#12849) | fail | 0/0 | **0.0%** | 0 | 4.7s | 57.6x | no |
| 39 | [`cf895ebf`](https://github.com/excalidraw/excalidraw/commit/cf895ebf57b263d620b587c03b4320af9b5802b9) | fix(editor): open element links on tap in the non-interactive ed | pass | 39/167 | **23.4%** | 128 | 56.1s | 4.9x | no |
| 40 | [`742c8509`](https://github.com/excalidraw/excalidraw/commit/742c8509ae40fcb206978334c0b5cba1b2fff3d9) | fix(packages/utils): ship usable type declarations, refuse to pu | pass | 0/167 | **0.0%** | 167 | 114.2s | 2.4x | yes |
| 41 | [`1052b821`](https://github.com/excalidraw/excalidraw/commit/1052b821692f4d081e1972c82d16819b222a9a48) | test(repo): remove duplicate and low-value tests (#12924) | pass | 0/167 | **0.0%** | 167 | 66.2s | 4.1x | no |
| 42 | [`186b44e2`](https://github.com/excalidraw/excalidraw/commit/186b44e2b8c543bfbf0460e5b8e361f36c3efb29) | feat(app,editor): smoother collab cursors with fewer pointer mes | pass | 0/174 | **0.0%** | 174 | 175.1s | 1.6x | no |
| 43 | [`02fbf77d`](https://github.com/excalidraw/excalidraw/commit/02fbf77ded170d9405ca7c4b94f30c4652d8278a) | fix(editor): fix arrow label hitboxes over overlapping elements  | pass | 44/174 | **25.3%** | 130 | 125.0s | 2.2x | no |
| 44 | [`fc046868`](https://github.com/excalidraw/excalidraw/commit/fc0468688ea26a03a07a5931c2c93015a11635d1) | fix(app,editor): select and copy read-only links on click, dark- | pass | 0/175 | **0.0%** | 175 | 129.2s | 2.1x | no |
| 45 | [`64c8fe01`](https://github.com/excalidraw/excalidraw/commit/64c8fe0159b4aab334336103b588179d5fa00558) | fix(app,editor): one pace for cursors and scene changes, cached  | pass | 0/178 | **0.0%** | 178 | 132.4s | 2.1x | no |
| 46 | [`8c5b32c0`](https://github.com/excalidraw/excalidraw/commit/8c5b32c058c9fe57c4a7bba1fdf8dcf0058764b2) | feat(app,editor): send collab updates in a smaller format where  | pass | 0/180 | **0.0%** | 180 | 171.1s | 1.6x | no |
| 47 | [`1a5b7f4e`](https://github.com/excalidraw/excalidraw/commit/1a5b7f4e99f65895865e79f2aeb9e8d73d3d9518) | feat(app,editor): show the box and lasso selections a collaborat | pass | 0/181 | **0.0%** | 181 | 51.1s | 5.4x | no |
| 48 | [`0d9da45c`](https://github.com/excalidraw/excalidraw/commit/0d9da45cd4662f75a024acaf31d35f4384b1df40) | feat(editor): fold toolbar tools by priority as the editor narro | pass | 62/181 | **34.3%** | 119 | 51.4s | 5.3x | no |
| 49 | [`a0351b80`](https://github.com/excalidraw/excalidraw/commit/a0351b808cc3c41286da8f0f0cc5e746dc7cccca) | fix(editor): calculate shape properties from the current selecti | pass | 63/181 | **34.8%** | 118 | 51.1s | 5.3x | no |
| 50 | [`3eeb6026`](https://github.com/excalidraw/excalidraw/commit/3eeb6026bc7f25884491fbadc1941aaffe0ed104) | feat(app,editor): animate moves, resizes and rotations from coll | pass | 0/183 | **0.0%** | 183 | 160.8s | 1.7x | no |
