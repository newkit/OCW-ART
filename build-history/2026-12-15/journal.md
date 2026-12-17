# OCW build diary – day 35, 2026-12-15

32 commits (10 merges), +7271 / −396 lines, 43 images, 1 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:04 | `b61f984a` (merge) | Merge host-ride-streamed: the host rides streamed worlds |
| 00:04 | `11a3544a` (merge) | Merge fix-j9-tree-on-road: no collision trunk under a raised road |
| 00:04 | `edf14904` | Spec 9.94: stored trunks only where the plants check accepts them |
| 00:46 | `b43a2fd8` | Build dashboard: a build priority setting per machine, applied to new and running jobs (spec 11.2, v9.93, dashboard 1.18.0) |
| 00:52 | `20c4dfca` | Far plant meshes only within the tree range: with a limited tree range (Low, Medium, the render distance's) a chunk's far mesh is built from its recipes near the camera and dropped behind it, instead of uploaded for every resident tile (14 Phase 10, 10G, v9.93) |
| 00:52 | `dd8aadf4` | Dashboard 1.18.0: priority control styling, --build-machines / --token-file and OCW_BUILD_MACHINES for scratch instances |
| 00:52 | `ef0ec4fd` | test-remote: the source-line check cuts at the right length |
| 00:56 | `12005437` | OCW Studio opens streamed grid worlds lean: blocks near the camera, tiles streamed around it, map, routes and info on the loaded graph; read-only until 16H Q25 (spec 14 Phase 16, 4.7.4; v9.96, may be renumbered at merge) |
| 01:10 | `5516fbd8` | Spec 9.93: the far plants only within the tree range, measured numbers, what stays open |
| 01:13 | `f6b6f6cd` | Studio on grids: a grid's route into blocks not loaded yet loads them first, then opens; the block channel's type named (clippy) |
| 01:23 | `ee45e43b` (merge) | Merge web-loading-feedback: one loading screen in the browser app (spec 9.95) |
| 03:24 | `248bf9b6` | Spec 9.97: grid roots list their routes; one shared grid world id |
| 04:22 | `5889abbd` | grid-routes-pictures: serve the grid over loopback for the desktop, retry the browser's route page |
| 05:28 | `417b3183` | Pipelines compiled after the start cover: count and variants in window.ocw.startCover() and web-lean-grid.py (14 Phase 10, 10G) |
| 05:43 | `332f2f1d` | Compile list: every compile with its pipeline state, published while compiles come (10G) |
| 06:26 | `f6683130` | Pipeline warm-up under the start cover: specimens of the houses, water, far plants, vertex-coloured layouts and weather particles in front of the camera; the ride's cover waits until no pipeline is waiting (14 Phase 10, 10G) |
| 06:43 | `4ef5a48f` | Spec 9.96: pipelines under the cover, measured; Q12 fewer shader variants on WebGL 2 (open) |
| 10:17 | `2037908c` (merge) | Merge web-stutter: streamed grids no longer rebuild the far view; steadier render distance (spec 9.96) |
| 10:18 | `033685b2` (merge) | Merge webgl-pipeline-warmup: pipelines are compiled under the start cover; the cover waits for them (spec 9.97) |
| 10:21 | `fe9d2a9d` | step_cover: allow clippy too_many_arguments after the merge (system parameters) |
| 11:52 | `5de7dbfe` (merge) | Merge dashboard-build-priority: build priority per machine in the build dashboard (spec 9.98) |
| 11:53 | `78306e69` (merge) | Merge grid-route-list: route list in the grid root.json, one grid world id, route-index over several worlds (spec 9.99); Q14 decided: grid worlds are named by zone and area, shared rides also carry the version (spec 10.00) |
| 12:00 | `9b784708` | Spec 10.01: WebGL 2 keeps the bikes' clear coat and brushed metal (Phase 10 Q12 (a) decided) |
| 12:15 | `4ffc90c9` | Streamed grids take no world patches: map fixes go to OpenStreetMap and reach everyone with the next grid version (16H Q25 (c), spec 9.97) |
| 12:19 | `617f6105` | studio signing tests: unique temp folder per test (a shared folder made the key test see the corrupt-key test's file on macOS) |
| 16:31 | `da186424` | Faster merges: a warm merge checkout per machine, the check split across machines, Windows once a day after the push (spec 11.2) |
| 20:48 | `30dbaace` | Spec 10.02: Faster merges: a warm merge checkout per machine, the check split across machines, Windows once a day after the push (decided 2026-12-15; 11.2, measured) |
| 21:27 | `25d0e426` (merge) | Merge studio-streamed-grid: OCW Studio opens the streamed grid worlds; no world patches on grids (spec 10.02, 10.03) |
| 21:27 | `5a25438d` (merge) | Merge fix-studio-signing-test-mac: the studio signing tests get their own temp folders |
| 21:30 | `3cfc8c0c` | Fix the merged signed_tests: open_lean takes the near point as an Option |
| 23:22 | `eadcbd94` | Every saved ride also gets a GPX file next to its FIT (spec 10.02) |
| 23:37 | `202386e3` (merge) | Merge faster-merge-checks: warm merge checkout per machine, the check split across machines, Windows once a day after the push (spec 10.04) |

## Builds and build servers

119 build/test runs on the build machines, 47.0 h in total, 11 failed; 1436 server samples; cargo compiled 24538 crates in 28.3 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 6 | 7.9 | 6.0 | 3152 | 0.0 | 0 | 99% |
| leela | 8 | 23.1 | 16.4 | 4844 | 0.0 | 1 | 100% |
| macos | 30 | 2.5 | 1.0 | 2786 | 0.0 | 3 | 100% |
| marge | 75 | 13.4 | 4.9 | 13756 | 0.0 | 7 | 100% |

Failed runs:

- 03:24 marge: `make check > test-output/make-check-grid-route-list.log 2>&1; echo "make check e` (exit 1, log `build-log/032432-marge-1430966.log`)
- 10:18 marge: `make check` (exit 2, log `build-log/101818-marge-2248312.log`)
- 10:18 marge: `make check` (exit 2, log `build-log/101828-marge-2248726.log`)
- 10:21 marge: `make check` (exit 2, log `build-log/102112-marge-2251875.log`)
- 12:01 macos: `cargo fmt --all --check && cargo clippy -p ocw-studio --all-targets -- -D warnin` (exit 101, log `build-log/120109-macos-2418613.log`)
- 13:42 marge: `CARGO_PROFILE_RELEASE_DEBUG=line-tables-only cargo build --release -p ocw-deskto` (exit 2, log `build-log/134217-marge-2644876.log`)
- 21:27 marge: `make check` (exit 2, log `build-log/212735-marge-3627350.log`)
- 23:01 marge: `cargo fmt --all --check && cargo test -p ocw-client -p ocw-desktop -p ocw-web 2>` (exit 1, log `build-log/230147-marge-3780264.log`)
- 23:01 macos: `cargo fmt --all --check && cargo clippy -p ocw-client --all-targets -- -D warnin` (exit 1, log `build-log/230147-macos-3780266.log`)
- 23:08 macos: `cargo fmt --all --check && cargo clippy -p ocw-client --all-targets -- -D warnin` (exit 101, log `build-log/230837-macos-3793212.log`)
- 23:38 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/233814-leela-3953399.log`)

Longest runs:

- 564 min on leela: `make check`
- 229 min on leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`
- 156 min on leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s`
- 152 min on leela: `cargo test -p ocw-desktop --bin ocw-desktop gpx 2>&1 | grep -v "^\s*Compiling" |`
- 132 min on leela: `make check > /tmp/web-stutter-check.txt 2>&1; echo EXIT=$?; grep -E "^error|FAIL`

## Token usage

308.0 M tokens in 1,707 model messages (output 1.0 M, cache reads 294.0 M, cache writes 13.1 M, uncached input 4 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 203.3 M | 671 k | 1,172 |
| Worlds & terrain | 55.1 M | 181 k | 273 |
| Planning & spec | 28.4 M | 46 k | 90 |
| UI & menus | 16.8 M | 88 k | 130 |
| Build, release & infra | 3.0 M | 11 k | 31 |
| Multiplayer & server | 1.4 M | 10 k | 11 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Desktop BF perf + OOM | Other | 61.9 M | 147 k |
| agent: Grid route list in root.json | Worlds & terrain | 46.7 M | 139 k |
| agent: OCW Studio on streamed grids | Other | 38.7 M | 115 k |
| agent: Browser stutter: far view churn, Firefox | Planning & spec | 26.4 M | 41 k |
| agent: WebGL2 pipeline warm-up | Other | 20.6 M | 86 k |
| agent: Save ridden track as GPX | Other | 17.5 M | 36 k |
| agent: GPX import core on grids | Other | 17.4 M | 96 k |
| agent: Faster merge checks 1-6 | Other | 17.0 M | 92 k |
| agent: Dashboard: build priority setting | UI & menus | 9.7 M | 56 k |
| coordination: Add a setting to the build dashboard where we can select the priority of the bui… | UI & menus | 5.2 M | 21 k |
| agent: Concept: one world, no maps | Worlds & terrain | 3.2 M | 28 k |
| coordination: automerge on | Other | 2.8 M | 4 k |
| coordination: yes | Other | 2.5 M | 6 k |
| coordination: yes, do all 1.-6. now | Other | 2.2 M | 8 k |
| coordination: elaborate: Should I start the GPX features, with a GPX that leaves the world cut… | Worlds & terrain | 1.8 M | 3 k |
| agent: Day video 2026-12-14 | Other | 1.8 M | 7 k |
| agent: Merge web-stutter + pipeline warm-up | Other | 1.7 M | 8 k |
| coordination: q25: c, Q12: a | Other | 1.7 M | 6 k |
| agent: Merge dashboard priority + grid routes | UI & menus | 1.7 M | 8 k |
| agent: Merge host-ride + J9 fix | Other | 1.6 M | 7 k |
| coordination: yes, and release it then on ocw-test | Build, release & infra | 1.5 M | 4 k |
| coordination: add the feature to upload a gpx in the browser when creating a hosted ride there… | Planning & spec | 1.4 M | 3 k |
| coordination: what was the idea to break up the big road tiles/blocks? | Other | 1.4 M | 2 k |
| coordination: how to switch the dekstop app to ocw-test | Other | 1.4 M | 2 k |
| coordination: is it now possible to upload a GPX when hosting a ride? | Other | 1.3 M | 2 k |
| agent: Record Q25 (c) on studio branch | Other | 1.3 M | 6 k |
| agent: Merge studio grid + signing fix | Other | 1.3 M | 6 k |
| agent: Merge faster-merge-checks | Other | 1.2 M | 6 k |
| coordination: yes, merge both branches and release the streaming maps on the ocw-test server | Multiplayer & server | 1.2 M | 9 k |
| agent: Fix Tenerife J9 tree-on-road failure | Worlds & terrain | 1.2 M | 3 k |
| coordination: G3: a, g4: as proposed, G5: b, plus a general behavior to save the ridden track … | Other | 1.1 M | 3 k |
| coordination: merge: faster-merge-checks | Other | 1.0 M | 3 k |
| coordination: i ran the official release build OpenCyclingWorld-0.2.12-650d7d43-linux-x86_64 o… | Worlds & terrain | 938 k | 3 k |
| agent: Loading feedback points 2 and 3 | Other | 779 k | 3 k |
| agent: Mac studio signing test failure | Build, release & infra | 766 k | 4 k |
| coordination: i've tried the ocw-desktop app on linux (leela) in the black forest. there is a … | Worlds & terrain | 713 k | 3 k |
| coordination: is there a way we could speed up build and merges buy running the checks more ef… | Build, release & infra | 670 k | 3 k |
| coordination: elaborate Q25 and Q10 | Other | 611 k | 2 k |
| coordination: do more planning for that feature | Planning & spec | 594 k | 3 k |
| coordination: here is the log i before forgot [pasted page log left out] | Other | 509 k | 3 k |

## CO2 footprint (estimate)

**≈ 8.7 kg CO2e (1.8–46)** – about as much as 0.70 beef burgers. 23 kWh (6.8–103). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 19 | 7.2 | 1.1–43 |
| Build machines and coordinator | 4.4 | 1.5 | 0.78–2.9 |
| **Total** | 23 | 8.7 | 1.8–46 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 6.6 busy | 0.85 | 0.29 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 16.5 busy | 1.2 | 0.42 |
| macos | 2.4 busy | 0.071 | 0.025 |
| marge | 10.6 busy | 1.6 | 0.55 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 4.6 (0.66–28) |
| Worlds & terrain | 1.2 (0.17–7.5) |
| Planning & spec | 0.78 (0.14–4.3) |
| UI & menus | 0.41 (0.063–2.4) |
| Build, release & infra | 0.10 (0.021–0.50) |
| Multiplayer & server | 0.046 (0.009–0.24) |

## Prompts

37 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:03 | yes, merge both branches and release the  streaming maps on the ocw-test server |
| 00:25 | yes |
| 00:26 | here a super slow web log from firefox on leelq linux |
| 00:29 | make ocw-studio work on th streaming map |
| 00:31 | here is the log i before forgot [pasted page log left out] |
| 00:31 | how to switch the dekstop app to ocw-test |
| 00:37 | Add a setting to the build dashboard where we can select the priority of the build job or the build jobs running on that build machine. So r |
| 10:17 | yes, and release it then on ocw-test |
| 11:49 | whats grid-route-list about? |
| 11:51 | yes, merge dashboard-build-priority and grid-route-list and Q14: a plus b |
| 11:52 | elaborate Q25 and Q10 |
| 12:00 | q25: c, Q12: a |
| 12:39 | yes |
| 12:42 | i've tried the ocw-desktop app on linux (leela) in the black forest. there is a severe performance impact now, the app does not run fluently |
| 13:23 | i ran the official release build OpenCyclingWorld-0.2.12-650d7d43-linux-x86_64 on leela |
| 16:11 | is there a way we could speed up build and merges buy running the checks more efficiently? |
| 16:15 | yes, do all 1.-6. now |
| 22:11 | is it now possible to upload a GPX when hosting a ride? |
| 22:48 | do more planning for that feature |
| 22:50 | add the feature to upload a gpx in the browser when creating a hosted ride there. |
| 22:53 | the calendar has a formatting bug btw in which the first colum has the width of the headline, but it should be decoupled from that. |
| 22:54 | G1: b, |
| 22:55 | g2: what would be needed to make ride across worlds possible? Actually, plan for a concept to get rid of a map concept. there is one world a |
| 22:58 | G3: a, g4: as proposed, G5: b, plus a general behavior to save the ridden track as gpx next to the strava file |
| 23:00 | g6: a, g7: b |
| 23:02 | what was the idea to break up the big road tiles/blocks? |
| 23:11 | W1: a, W2: a, W3: a, W4: c, W5: c, W6: b, W7: elaborate, W8: a |
| 23:15 | W7: about c, how can a ride have an index if he is streaming the map from the server? |
| 23:19 | what was the simpler idea about breaking road tiles? |
| 23:22 | more details about the quad tree |
| 23:26 | what about the hysteresis? how do we implement the height pinning? |
| 23:35 | lets do uniform 8km blocks for now |
| 23:36 | w7: c |
| 23:36 | merge: faster-merge-checks |
| 23:37 | elaborate: Should I start the GPX features, with a GPX that leaves the world cut at the edge for now? |
| 23:39 | yes |
| 23:48 | automerge on |

## Features

12 spec versions added, 10 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 9.93 | Host a ride offers the streamed grid worlds and their routes instead of the installed wor… | 00:04 `b61f984a` (merge) | – |
| 9.94 | Plants: stored trunks only where the plants check accepts them | 00:04 `edf14904` | – |
| 9.95 | The browser's loading screen is one screen from the page's start to the ride, on the star… | 01:23 `ee45e43b` (merge) | ok at 03:23, 1 suites, 0 passed, 1 failed (commit) |
| 9.96 | The browser's stutter on a streamed grid fixed | 10:17 `2037908c` (merge) | – |
| 9.97 | The browser compiles the ride's render pipelines under the start cover | 10:18 `033685b2` (merge) | exit 2 at 10:21 (commit) |
| 9.98 | The build priority is chosen in the build dashboard, per machine, and can be applied to r… | 11:52 `5de7dbfe` (merge) | – |
| 9.99 | Grid worlds | 11:53 `78306e69` (merge) | – |
| 10.00 | Grid worlds are named by zone and area | 11:53 `78306e69` (merge) | – |
| 10.01 | WebGL 2 keeps the bikes' clear coat and brushed metal | 12:00 `9b784708` | – |
| 10.02 | OCW Studio opens the streamed grid worlds | 21:27 `25d0e426` (merge) | – |
| 10.03 | Streamed grids take no world patches | 21:27 `25d0e426` (merge) | – |
| 10.04 | Faster merges | 23:37 `202386e3` (merge) | ok at 23:38, 18 suites, 6 passed, 0 failed (commit) |

## Agent jobs

24 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| merge host-ride+j9 | merge-a5 | 00:04 | 02:40 | merged |  |  |
| day video 2026-12-14 | artday-1 | 00:04 | 00:55 | reported |  |  |
| Loading feedback points 2 and 3 | a4e5f9de | 00:17 | 00:17 | reported |  |  |
| Studio on streamed grids | agent-ab | 00:30 | 02:02 | reported |  |  |
| Dashboard build priority setting | ac616b8e | 00:38 | 00:52 | reported |  |  |
| Grid route list + shared world id | agent-a0 | 02:49 | 04:29 | reported |  |  |
| Browser stutter: far-view churn and Firefox tiles | web-stut | 05:24 | 05:24 | reported |  |  |
| webgl-pipeline-warmup | a6ad84c8 | 05:25 |  | started |  |  |
| webgl-pipeline-warmup | agent-a6 | 05:25 | 07:23 | reported |  |  |
| merge-web-stutter-warmup | a5e5a8af | 10:17 |  | started |  |  |
| web-stutter | merge-we | 11:40 | 11:40 | merged |  |  |
| merge-dashboard-grid-routes | ac7ecf70 | 11:52 |  | started |  |  |
| studio-q25 | q25 | 12:00 | 12:15 | reported |  |  |
| studio-signing-mac | ad31aa1a | 12:16 | 12:29 | reported |  |  |
| desktop-bf-perf-oom | a4f78068 | 12:43 |  | started |  |  |
| desktop-bf-perf-oom | agent-a4 | 12:43 | 20:48 | started |  |  |
| faster-merge-checks | a42d2ea3 | 16:16 |  | started |  |  |
| dashboard-build-priority | merge-da | 21:26 | 21:26 | merged |  |  |
| merge-studio-grid-signing | ae9f24c9 | 21:26 |  | started |  |  |
| ride-gpx-export | af81502f | 22:59 |  | started |  |  |
| ride-gpx-export | gpx1 | 22:59 |  | started |  |  |
| studio-streamed-grid | merge-st | 23:05 | 23:05 | merged |  |  |
| merge-faster-merge-checks | a09b1798 | 23:37 |  | started |  |  |
| gpx-grid-import | a43299d5 | 23:39 |  | started |  |  |

## Incidents

104 collected (disk-full 2, janitor-delete 65, machine-offline 14, machine-online 13, runs-failed 1, unit-failed 9), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 96 % |
| 00:21 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a09cdbcff127205c5/ (0.0 GB) |
| 00:21 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a99613c9983b557e5/ (0.0 GB) |
| 00:21 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ab886c17ece2bab7f/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW/target (19.7 GB) |
| 00:52 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 00:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-a0eb3b759feb13978/ (0.0 GB) |
| 00:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-a3bffa51d30d0cfa2/ (0.0 GB) |
| 00:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-a47df65f2f6d3e64f/target (9.3 GB) |
| 00:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-aca12fe4f3f6386c9/ (0.0 GB) |
| 01:21 | janitor-delete | marge | janitor delete OCW-merge-host-ride-j9/target (54.0 GB) |
| 01:23 | janitor-delete | Win11Builder | janitor delete OCW-merge-host-ride-j9/target (21.9 GB) |
| 01:23 | janitor-delete | marge | janitor delete OCW-host-ride-streamed/target (60.1 GB) |
| 01:23 | janitor-delete | macos | janitor delete OCW-host-ride-streamed/target (14.9 GB) |
| 01:23 | janitor-delete | leela | janitor delete OCW-host-ride-streamed/target (44.1 GB) |
| 01:23 | janitor-delete | marge | janitor delete OCW-fix-j9-tree-on-road/target (9.9 GB) |
| 01:23 | janitor-delete | macos | janitor delete OCW-fix-j9-tree-on-road/target (6.3 GB) |
| 02:38 | janitor-delete | marge | janitor delete OCW-merge-web-loading-feedback/target (54.0 GB) |
| 02:40 | janitor-delete | marge | janitor delete OCW-web-loading-feedback/target (7.5 GB) |
| 02:40 | janitor-delete | macos | janitor delete OCW-web-loading-feedback/target (23.0 GB) |
| 02:40 | janitor-delete | leela | janitor delete OCW-web-loading-feedback/target (54.4 GB) |
| 03:28 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:29 | machine-online | Win11Builder | Win11Builder back online |
| 03:31 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:37 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 03:38 | machine-online | Win11Builder | Win11Builder back online |
| 04:32 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:42 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:52 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:37 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 08:55 | janitor-delete | macos | janitor delete OCW-worktree-agent-a3b9cf0b40cbf0ccc/ (0.0 GB) |
| 08:55 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9236ac646995a021/ (0.0 GB) |
| 08:55 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab18479c7c2ff5bd4/ (0.0 GB) |
| 08:55 | janitor-delete | macos | janitor delete OCW-worktree-agent-add2bafdd6a4b0c43/ (0.0 GB) |
| 11:18 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 11:21 | machine-online | Win11Builder | Win11Builder back online |
| 11:38 | janitor-delete | marge | janitor delete OCW-web-stutter/target (6.4 GB) |
| 11:38 | janitor-delete | macos | janitor delete OCW-web-stutter/target (35.9 GB) |
| 11:39 | janitor-delete | leela | janitor delete OCW-web-stutter/target (67.5 GB) |
| 11:39 | janitor-delete | marge | janitor delete OCW-webgl-pipeline-warmup/target (58.3 GB) |
| 11:39 | janitor-delete | macos | janitor delete OCW-webgl-pipeline-warmup/target (12.7 GB) |
| 11:39 | janitor-delete | marge | janitor delete OCW-merge-web-stutter-warmup/target (54.1 GB) |
| 11:40 | janitor-delete | Win11Builder | janitor delete OCW-merge-web-stutter-warmup/target (22.0 GB) |
| 11:56 | janitor-delete | macos | janitor delete OCW-worktree-agent-a61e55158bce4740b/ (0.0 GB) |
| 12:47 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 12:48 | machine-online | Win11Builder | Win11Builder back online |
| 12:56 | janitor-delete | macos | janitor delete OCW-worktree-agent-aa822ba7b91d3a262/ (0.0 GB) |
| 13:51 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 13:52 | machine-online | Win11Builder | Win11Builder back online |
| 13:55 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 13:56 | machine-online | Win11Builder | Win11Builder back online |
| 13:58 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 14:00 | machine-online | Win11Builder | Win11Builder back online |
| 16:42 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:44 | machine-online | Win11Builder | Win11Builder back online |
| 16:45 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:48 | machine-online | Win11Builder | Win11Builder back online |
| 16:53 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:54 | machine-online | Win11Builder | Win11Builder back online |

## Media

| Time | File |
|---|---|
| 00:47:21 | [004721-dashboard-priority-before-cards.png](004721-dashboard-priority-before-cards.png) |
| 00:51:02 | [005102-dashboard-priority-after-cards.png](005102-dashboard-priority-after-cards.png) |
| 01:13:24 | [011324-studio-grid-after-grid-routes-vaduz-malbun.jpg](011324-studio-grid-after-grid-routes-vaduz-malbun.jpg) |
| 01:13:24 | [011324-studio-grid-before-grid-folder.jpg](011324-studio-grid-before-grid-folder.jpg) |
| 04:12:16 | [041216-grid-route-list-after-desktop-host-grid-world-after.jpg](041216-grid-route-list-after-desktop-host-grid-world-after.jpg) |
| 04:15:40 | [041540-grid-route-list-after-desktop-host-grid-routes-after.jpg](041540-grid-route-list-after-desktop-host-grid-routes-after.jpg) |
| 04:21:36 | [042136-grid-route-list-after-web-routes-after.jpg](042136-grid-route-list-after-web-routes-after.jpg) |
| 04:22:19 | [042219-grid-route-list-after-desktop-desktop-host-grid-world-after.jpg](042219-grid-route-list-after-desktop-desktop-host-grid-world-after.jpg) |
| 04:22:19 | [042219-grid-route-list-before2-desktop-host-grid-world-before.jpg](042219-grid-route-list-before2-desktop-host-grid-world-before.jpg) |
| 04:22:27 | [042227-grid-route-list-after-desktop-desktop-host-grid-routes-after.jpg](042227-grid-route-list-after-desktop-desktop-host-grid-routes-after.jpg) |
| 04:22:27 | [042227-grid-route-list-before2-desktop-host-grid-routes-before.jpg](042227-grid-route-list-before2-desktop-host-grid-routes-before.jpg) |
| 04:28:23 | [042823-grid-route-list-before2-web-routes-before.jpg](042823-grid-route-list-before2-web-routes-before.jpg) |
| 04:29:12 | [042912-grid-route-list-final-host-grid-routes-compare.jpg](042912-grid-route-list-final-host-grid-routes-compare.jpg) |
| 04:29:12 | [042912-grid-route-list-final-web-routes-compare.jpg](042912-grid-route-list-final-web-routes-compare.jpg) |
| 05:38:52 | [053852-webgl-pipeline-warmup-before-webgl2-low-loading.jpg](053852-webgl-pipeline-warmup-before-webgl2-low-loading.jpg) |
| 05:39:05 | [053905-webgl-pipeline-warmup-before-webgl2-low-riding-10s.jpg](053905-webgl-pipeline-warmup-before-webgl2-low-riding-10s.jpg) |
| 05:39:55 | [053955-webgl-pipeline-warmup-before-webgl2-low-end.jpg](053955-webgl-pipeline-warmup-before-webgl2-low-end.jpg) |
| 05:40:06 | [054006-webgl-pipeline-warmup-before-webgl2-high-loading.jpg](054006-webgl-pipeline-warmup-before-webgl2-high-loading.jpg) |
| 05:40:18 | [054018-webgl-pipeline-warmup-before-webgl2-high-riding-10s.jpg](054018-webgl-pipeline-warmup-before-webgl2-high-riding-10s.jpg) |
| 05:41:10 | [054110-webgl-pipeline-warmup-before-webgl2-high-end.jpg](054110-webgl-pipeline-warmup-before-webgl2-high-end.jpg) |
| 05:48:41 | [054841-webgl-pipeline-warmup-inventory-webgl2-low-riding-10s.jpg](054841-webgl-pipeline-warmup-inventory-webgl2-low-riding-10s.jpg) |
| 05:52:31 | [055231-webgl-pipeline-warmup-inventory-webgl2-low-end.jpg](055231-webgl-pipeline-warmup-inventory-webgl2-low-end.jpg) |
| 05:52:40 | [055240-webgl-pipeline-warmup-inventory-webgl2-high-loading.jpg](055240-webgl-pipeline-warmup-inventory-webgl2-high-loading.jpg) |
| 05:52:53 | [055253-webgl-pipeline-warmup-inventory-webgl2-high-riding-10s.jpg](055253-webgl-pipeline-warmup-inventory-webgl2-high-riding-10s.jpg) |
| 05:56:44 | [055644-webgl-pipeline-warmup-inventory-webgl2-high-end.jpg](055644-webgl-pipeline-warmup-inventory-webgl2-high-end.jpg) |
| 05:57:45 | [055745-webgl-pipeline-warmup-list-webgl2-low-riding-10s.jpg](055745-webgl-pipeline-warmup-list-webgl2-low-riding-10s.jpg) |
| 05:57:54 | [055754-webgl-pipeline-warmup-list-webgl2-low-end.jpg](055754-webgl-pipeline-warmup-list-webgl2-low-end.jpg) |
| 06:32:07 | [063207-webgl-pipeline-warmup-after-webgl2-low-riding-10s.jpg](063207-webgl-pipeline-warmup-after-webgl2-low-riding-10s.jpg) |
| 06:32:57 | [063257-webgl-pipeline-warmup-after-webgl2-low-end.jpg](063257-webgl-pipeline-warmup-after-webgl2-low-end.jpg) |
| 06:33:20 | [063320-webgl-pipeline-warmup-after-webgl2-high-riding-10s.jpg](063320-webgl-pipeline-warmup-after-webgl2-high-riding-10s.jpg) |
| 06:34:12 | [063412-webgl-pipeline-warmup-after-webgl2-high-end.jpg](063412-webgl-pipeline-warmup-after-webgl2-high-end.jpg) |
| 06:34:23 | [063423-webgl-pipeline-warmup-after-long-webgl2-low-loading.jpg](063423-webgl-pipeline-warmup-after-long-webgl2-low-loading.jpg) |
| 06:34:36 | [063436-webgl-pipeline-warmup-after-long-webgl2-low-riding-10s.jpg](063436-webgl-pipeline-warmup-after-long-webgl2-low-riding-10s.jpg) |
| 06:38:26 | [063826-webgl-pipeline-warmup-after-long-webgl2-low-end.jpg](063826-webgl-pipeline-warmup-after-long-webgl2-low-end.jpg) |
| 06:38:36 | [063836-webgl-pipeline-warmup-after-long-webgl2-high-loading.jpg](063836-webgl-pipeline-warmup-after-long-webgl2-high-loading.jpg) |
| 06:38:50 | [063850-webgl-pipeline-warmup-after-long-webgl2-high-riding-10s.jpg](063850-webgl-pipeline-warmup-after-long-webgl2-high-riding-10s.jpg) |
| 06:42:40 | [064240-webgl-pipeline-warmup-after-long-webgl2-high-end.jpg](064240-webgl-pipeline-warmup-after-long-webgl2-high-end.jpg) |
| 07:24:12 | [072412-webgl-pipeline-warmup-compare-webgl2-low-end.jpg](072412-webgl-pipeline-warmup-compare-webgl2-low-end.jpg) |
| 07:24:12 | [072412-webgl-pipeline-warmup-compare-webgl2-low-loading.jpg](072412-webgl-pipeline-warmup-compare-webgl2-low-loading.jpg) |
| 14:44:31 | [144431-desktop-bf-perf-oom-after-bf-perf-shot.jpg](144431-desktop-bf-perf-oom-after-bf-perf-shot.jpg) |
| 14:44:31 | [144431-desktop-bf-perf-oom-before-bf-perf-shot.jpg](144431-desktop-bf-perf-oom-before-bf-perf-shot.jpg) |
| 14:44:32 | [144432-desktop-bf-perf-oom-after-bf-perf-ride.jpg](144432-desktop-bf-perf-oom-after-bf-perf-ride.jpg) |
| 14:44:32 | [144432-desktop-bf-perf-oom-after-bf-perf-ride.mp4](144432-desktop-bf-perf-oom-after-bf-perf-ride.mp4) |
| 14:44:39 | [144439-desktop-bf-perf-oom-before-after-bf-perf-shot.jpg](144439-desktop-bf-perf-oom-before-after-bf-perf-shot.jpg) |
