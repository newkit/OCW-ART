# OCW build diary – day 34, 2026-12-14

13 commits (4 merges), +6955 / −436 lines, 122 images, 5 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:05 | `d6e571a2` | The game server loads a grid zone lean: graph blocks at open, 1 km tiles only around its riders (spec 4.7.4, v9.89); world packages deprecated (v9.90) |
| 00:06 | `b7074b81` (merge) | Merge main (Cargo.lock fix) into server-lean-grid |
| 10:36 | `e9b5e16c` | Host a ride offers the streamed grid worlds and their routes instead of the installed world packages (3.2.1 Host a ride, 4.7.4; spec v9.93, may be renumbered at merge) |
| 13:09 | `a4c6bb11` (merge) | Merge server-lean-grid: the game server loads a grid zone lean – graph blocks at open, 1 km tiles only around its riders (peak 16.2 → 1.69 GB, load 52 → 4.7 s on BF north; ocw-test 19.3 → 2.6 GB, 6.5 min → 26 s); world packages deprecated (4.7.4, v9.89, v9.90) |
| 15:01 | `c9efb9ae` | Browser sign-in: one refresh at a time across tabs and loads (Web Locks, stored-token re-read, bfcache restore); spec 9.1, v9.91 |
| 16:00 | `0d17d773` | The browser rides a grid zone lean: only the graph blocks around its start before it connects, the next ones as the rider nears them, the tiles streamed around the rider (spec 4.7.4, 14 Phase 10, v9.91) |
| 16:03 | `fb560167` (merge) | Merge web-refresh-lock: one sign-in renewal at a time in the browser (Web Locks, stored-token re-read, bfcache), so a reload no longer signs the rider out (v9.91) |
| 16:03 | `35252bec` (merge) | Merge web-lean-grid: the browser rides a grid zone lean – the blocks around its start, the next ones as the rider nears them (connect 57 → 4.7 s, wasm peak 2.2 GB → 585 MB on BF north), the block progress line, the memory guard keeps the rider's tiles (4.7.4, v9.92) |
| 16:20 | `650d7d43` | Release 0.2.12 |
| 16:42 | `d23c5bd5` | Browser loading feedback: one loading screen from the page's start to the ride on the start cover, a moving indicator, the time since the page started and a still-working note after 30 s; a ride's cover has no fixed 45 s limit any more (14 Phase 10, 10G *One loading screen*; 4.7.4; v9.93) |
| 17:10 | `20dd1f01` | Browser stutter on a streamed grid: the far view is no longer rebuilt for every streamed tile, and the render distance no longer reads its own stalls as "too far" (4.7.4 S-3b, 14 Phase 10, 10G, v9.93) |
| 18:03 | `b141699b` | Plants: OBST stores only the trunks the plants check accepts – no stored trunk under a raised road (Tenerife J9, spec 4.6.1) |
| 19:04 | `9cf25a51` | README: the latest release is v0.2.12 |

## Builds and build servers

97 build/test runs on the build machines, 44.9 h in total, 24 failed; 1428 server samples; cargo compiled 13811 crates in 12.5 h, 2.5 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 3 | 1.3 | 0.6 | 60 | 0.0 | 0 | 99% |
| leela | 12 | 24.2 | 7.5 | 1650 | 0.0 | 4 | 100% |
| macos | 34 | 3.2 | 1.3 | 4016 | 0.1 | 4 | 99% |
| marge | 48 | 16.2 | 3.2 | 8085 | 2.4 | 16 | 100% |

Failed runs:

- 10:05 marge: `scripts/streamed-world.sh liechtenstein data package grid sign summary` (exit 127, log `build-log/100542-marge-1389878.log`)
- 10:12 marge: `cargo fmt --all --check; cargo test -p ocw-worldstore grids && cargo test -p ocw` (exit 101, log `build-log/101208-marge-1415464.log`)
- 10:11 marge: `scripts/streamed-world.sh liechtenstein package grid sign summary` (exit 1, log `build-log/101121-marge-1397982.log`)
- 10:05 leela: `scripts/streamed-world.sh andorra data package` (exit 143, log `build-log/100542-leela-1389905.log`)
- 10:14 marge: `cargo fmt --all --check && cargo test -p ocw-worldstore grids && cargo test -p o` (exit 101, log `build-log/101404-marge-1455998.log`)
- 10:17 marge: `scripts/streamed-world.sh liechtenstein package grid sign summary` (exit 1, log `build-log/101708-marge-1460461.log`)
- 10:17 leela: `scripts/streamed-world.sh andorra package` (exit 143, log `build-log/101708-leela-1460438.log`)
- 10:22 marge: `cargo fmt --all --check && cargo test -p ocw-client host && cargo test -p ocw-se` (exit 101, log `build-log/102229-marge-1466534.log`)
- 10:34 marge: `cargo fmt --all --check && cargo test -p ocw-desktop --bin ocw-desktop -- host w` (exit 1, log `build-log/103439-marge-1481024.log`)
- 10:34 marge: `cargo fmt --all --check && cargo test -p ocw-desktop --bin ocw-desktop -- host w` (exit 101, log `build-log/103459-marge-1481533.log`)
- 13:49 marge: `cargo fmt --all --check && cargo clippy -p ocw-ui --all-targets -- -D warnings &` (exit 1, log `build-log/134902-marge-1867357.log`)
- 13:49 marge: `make check && make test-web-build && make test-workshop-web` (exit 2, log `build-log/134916-marge-1867811.log`)
- 13:49 macos: `cargo fmt --all --check && cargo clippy -p ocw-ui --all-targets -- -D warnings &` (exit 101, log `build-log/134916-macos-1867832.log`)
- 10:30 leela: `scripts/streamed-world.sh andorra package` (exit 1, log `build-log/103031-leela-1475920.log`)
- 10:51 marge: `scripts/streamed-world.sh tenerife data package grid sign summary` (exit 143, log `build-log/105135-marge-1500866.log`)
- 13:52 marge: `make check && make test-web-build && make test-workshop-web` (exit 2, log `build-log/135210-marge-1871834.log`)
- 14:36 marge: `OCW_STREAMED_KEEP=1 scripts/streamed-world.sh tenerife package grid sign summary` (exit 1, log `build-log/143607-marge-1977855.log`)
- 16:23 marge: `scripts/web-lean-grid.py --dir target/web --local-server ~/ocw-two-pa` (exit 2, log `build-log/162307-marge-2246856.log`)
- 16:09 macos: `cargo fmt --all -- --check && cargo clippy -p ocw-ui -p ocw-web --all-targets --` (exit 101, log `build-log/160900-macos-2145923.log`)
- 16:30 macos: `cargo fmt --all -- --check && cargo test -p ocw-web loading && cargo clippy -p o` (exit 1, log `build-log/163029-macos-2284961.log`)
- 16:42 marge: `make check` (exit 2, log `build-log/164243-marge-8256.log`)
- 17:39 leela: `scripts/release-linux.sh` (exit 1, log `build-log/173929-leela-123380.log`)
- 17:47 macos: `cargo fmt --all --check && cargo clippy -q -p ocw-world -p ocw-worldgen --all-ta` (exit 101, log `build-log/174703-macos-131828.log`)
- 17:47 marge: `set -e; D=$HOME/ocw-streamed/data; O=$D/j9-fix/tenerife; mkdir -p $O; cp -p $D/j` (exit 1, log `build-log/174714-marge-132114.log`)

Longest runs:

- 476 min on leela: `make check 2>&1 | tail -40`
- 454 min on leela: `make check && echo CHECK-OK`
- 243 min on leela: `scripts/streamed-world.sh andorra package`
- 223 min on marge: `scripts/streamed-world.sh tenerife data package grid sign summary`
- 103 min on leela: `scripts/streamed-world-shots.sh 32n-liechtenstein 47893 -- "shot:li-vaduz-start:`

## Token usage

303.8 M tokens in 1,492 model messages (output 795 k, cache reads 288.4 M, cache writes 14.6 M, uncached input 3 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Planning & spec | 117.0 M | 322 k | 515 |
| Worlds & terrain | 77.9 M | 172 k | 368 |
| Other | 46.3 M | 114 k | 244 |
| Build, release & infra | 45.4 M | 118 k | 259 |
| Multiplayer & server | 12.5 M | 31 k | 63 |
| Art project | 4.7 M | 37 k | 43 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Browser: lean grid load, connect first | Planning & spec | 86.8 M | 242 k |
| agent: Host a ride: streamed worlds and routes | Worlds & terrain | 58.7 M | 101 k |
| agent: Build LI, AD, TF as streamed grids | Build, release & infra | 29.4 M | 83 k |
| agent: Loading feedback points 2 and 3 | Other | 28.0 M | 75 k |
| agent: Browser stutter: far view churn, Firefox | Planning & spec | 25.7 M | 70 k |
| agent: Fix Tenerife J9 tree-on-road failure | Worlds & terrain | 16.0 M | 61 k |
| coordination: resume background tasks | Other | 11.0 M | 15 k |
| agent: Release 0.2.12: bump, build, publish | Build, release & infra | 9.0 M | 29 k |
| coordination: yes, merge server-lean-grid | Multiplayer & server | 6.4 M | 18 k |
| agent: Day video 2026-12-13 | Other | 5.8 M | 18 k |
| coordination: bump version, build a new release and release | Build, release & infra | 4.9 M | 4 k |
| agent: Browser refresh-token race fix | Art project | 4.7 M | 37 k |
| coordination: here is a browser log from firefox on linux, it opens, but runs not smooth and s… | Planning & spec | 3.7 M | 5 k |
| coordination: you can skip stage 2 since we will stop supporting single world packages soon. s… | Multiplayer & server | 2.8 M | 6 k |
| coordination: make sure the host a ride sees the streaming worlds and routes, not the packages… | Worlds & terrain | 2.2 M | 6 k |
| agent: Lean server world load, stage 1 (grid) | Multiplayer & server | 1.7 M | 4 k |
| coordination: since the last 0.2.11 release, what relevant changes were made for the desktop a… | Build, release & infra | 1.6 M | 1 k |
| coordination: what about the spike test for the network server? | Multiplayer & server | 1.1 M | 2 k |
| coordination: yes, merge all and update ocw-test browser app | Planning & spec | 826 k | 4 k |
| coordination: build lichtenstein, andorra and tenerife as streaming world | Worlds & terrain | 761 k | 3 k |
| coordination: yes, make a current build with the steering log for marge | Build, release & infra | 533 k | 1 k |
| coordination: anything running? | Other | 527 k | 1 k |
| agent: Bots' power range setting | Multiplayer & server | 401 k | 0 k |
| agent: Investigate Safari WebTransport join | Other | 379 k | 4 k |
| coordination: are you logged in here? | Other | 349 k | 0 k |
| coordination: planning: remove the monolithic world packages and only use the streaming world. | Worlds & terrain | 188 k | 1 k |
| agent: Day video 2026-12-12 | Other | 176 k | 0 k |
| agent: Steering log to /var/tmp/ocw/logs | Other | 107 k | 0 k |

## CO2 footprint (estimate)

**≈ 8.6 kg CO2e (1.7–46)** – about as much as 406 party balloons of pure CO2. 23 kWh (6.3–104). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 20 | 7.5 | 1.1–44 |
| Build machines and coordinator | 3.1 | 1.1 | 0.56–2.1 |
| **Total** | 23 | 8.6 | 1.7–46 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 1.3 busy | 0.17 | 0.059 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 13.9 busy | 1.0 | 0.36 |
| macos | 2.7 busy | 0.080 | 0.027 |
| marge | 8.3 busy | 1.2 | 0.43 |

| Feature | kg CO2e (model work) |
|---|---|
| Planning & spec | 2.6 (0.34–16) |
| Worlds & terrain | 2.0 (0.31–11) |
| Build, release & infra | 1.2 (0.20–6.9) |
| Other | 1.2 (0.18–6.8) |
| Multiplayer & server | 0.36 (0.063–2.0) |
| Art project | 0.18 (0.038–0.88) |

## Prompts

14 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 09:54 | are you logged in here? |
| 09:54 | anything running? |
| 09:55 | yes, make a current build with the steering log for marge |
| 09:56 | what about the spike test for the network server? |
| 09:58 | planning: remove the monolithic world packages and only use the streaming world. |
| 09:59 | build lichtenstein, andorra and tenerife as streaming world |
| 10:00 | make sure the host a ride sees the streaming worlds and routes, not the packages. |
| 13:09 | yes, merge server-lean-grid |
| 16:03 | yes, merge all and update ocw-test browser app |
| 16:04 | here is a log from safari now, it loads and runs, but stutters [pasted page log left out] |
| 16:05 | here is a browser log from firefox on linux, it opens, but runs not smooth and shows no roads/houses etc. [pasted page log left out] |
| 16:10 | since the last 0.2.11 release, what relevant changes  were made for the desktop app |
| 16:19 | bump version, build a new release and release |
| 16:41 | resume background tasks |

## Features

4 spec versions added, 4 landed by a merge; 1 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 9.89 | The game server loads a grid zone lean | 13:09 `a4c6bb11` (merge) | ok at 14:55 (commit) |
| 9.90 | World packages deprecated | 13:09 `a4c6bb11` (merge) | ok at 14:55 (commit) |
| 9.91 | The browser's refresh token is used by one page at a time | 16:03 `fb560167` (merge) | – |
| 9.92 | The browser rides a grid zone lean | 16:03 `35252bec` (merge) | – |

Deploys:

- 09:56 marge: `c18aead9` (ok)

Releases:

- 19:04 v0.2.12 (pre-release)

## Agent jobs

13 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Lean server world load stage 1 (grid) | acb0d4fb | 00:06 | 13:10 | merged |  |  |
| Day video 2026-12-13 | ad71bb06 | 00:07 | 00:59 | reported |  |  |
| Streamed worlds: Liechtenstein, Andorra, Tenerife | a27de883 | 09:59 | 16:58 | reported |  |  |
| Host a ride: streamed worlds and routes | a04ad556 | 10:00 | 17:58 | reported |  |  |
| Browser lean grid load | aa072cff | 13:40 | 16:24 | merged |  |  |
| Safari WebTransport investigation | ac1de5a1 | 13:40 | 13:40 | reported |  |  |
| Browser refresh-token race fix | a47df65f | 13:45 | 15:01 | reported |  |  |
| Browser loading feedback points 2-3 | a4e5f9de | 16:01 |  | started |  |  |
| Browser stutter: far-view churn and Firefox tiles | ac1ea2ad | 16:07 |  | started |  |  |
| Browser stutter: far-view churn and Firefox tiles | web-stut | 16:07 |  | started |  |  |
| Release 0.2.12 | a27f405c | 16:20 | 19:08 | reported |  |  |
| Browser refresh-token lock | web-refr | 16:24 | 16:24 | merged |  |  |
| Fix J9 tree on road (Tenerife) | fix-j9-t | 16:58 | 18:04 | reported |  |  |

## Incidents

100 collected (disk-full 1, janitor-delete 70, machine-offline 11, machine-online 10, runs-failed 1, unit-failed 7), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 01:05 | janitor-delete | macos | janitor delete OCW-release-0.2.1/ (0.1 GB) |
| 01:05 | janitor-delete | macos | janitor delete OCW-worktree-agent-a281a46a07f822117/ (0.0 GB) |
| 01:05 | janitor-delete | macos | janitor delete OCW-worktree-agent-a3b317fb1393f6d1f/ (0.0 GB) |
| 02:05 | janitor-delete | macos | janitor delete OCW-worktree-agent-a79d5b738f6b3a776/ (0.0 GB) |
| 03:36 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:00 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-bp-sc1/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-merge-pilot-traffic-2/target (4.2 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-release-0.2.1/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a0cf9d260fcc24662/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a281a46a07f822117/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a507bcaff0a2af98c/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a52ee1f13a9414383/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a7e58741f5bce8d7d/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ab6318eff3ced633d/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ac264ba6885768656/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae14e7e218fa01d74/ (0.0 GB) |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae6c518942000583e/ (0.0 GB) |
| 04:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-a2e65303b0aed2f1c/ (0.0 GB) |
| 04:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-a507bcaff0a2af98c/ (0.0 GB) |
| 04:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-a7c12806972eb03b7/ (0.0 GB) |
| 04:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-aa68e332f9744e170/ (0.0 GB) |
| 04:53 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:03 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-a09cdbcff127205c5/ (0.0 GB) |
| 05:18 | janitor-delete | macos | janitor delete OCW-worktree-agent-a1c9a111de4bbfda1/ (0.0 GB) |
| 07:19 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab886c17ece2bab7f/ (0.0 GB) |
| 07:19 | janitor-delete | macos | janitor delete OCW-worktree-agent-af34d3cf80ac1115d/ (0.0 GB) |
| 08:19 | janitor-delete | macos | janitor delete OCW-worktree-agent-a99613c9983b557e5/ (0.0 GB) |
| 09:17 | machine-offline | macos | macos unreachable (no route to host) |
| 09:33 | janitor-delete | macos | janitor delete OCW-worktree-agent-a5ed5b3cc41ad3235/ (0.0 GB) |
| 09:33 | janitor-delete | macos | janitor delete OCW-worktree-agent-a91fc84c3afffd6c8/ (0.0 GB) |
| 09:33 | machine-online | macos | macos back online |
| 10:33 | janitor-delete | macos | janitor delete OCW-worktree-agent-a28ab4794ac3d1ad8/ (0.0 GB) |
| 11:33 | janitor-delete | macos | janitor delete OCW-worktree-agent-afd928e4c40170f8d/ (0.0 GB) |
| 12:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-a14e20b4135819064/ (0.0 GB) |
| 12:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-a68e0bb1639fc2950/ (0.0 GB) |
| 12:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-acb661a2884cd61db/ (0.0 GB) |
| 13:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab2900937eba3f076/ (0.0 GB) |
| 14:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-a40de89137e6a33b2/ (0.0 GB) |
| 14:34 | janitor-delete | macos | janitor delete OCW-worktree-agent-a4505c166634b08e1/ (0.0 GB) |
| 15:35 | janitor-delete | macos | janitor delete OCW-worktree-agent-a2709c32cf67f8741/ (0.0 GB) |
| 15:35 | janitor-delete | macos | janitor delete OCW-worktree-agent-acb5596ed5a267ba2/ (0.0 GB) |
| 16:07 | janitor-delete | marge | janitor delete OCW-web-lean-grid/target (59.4 GB) |
| 16:07 | janitor-delete | macos | janitor delete OCW-web-lean-grid/target (27.3 GB) |
| 16:17 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:18 | machine-online | Win11Builder | Win11Builder back online |
| 16:41 | janitor-delete | macos | janitor delete OCW-worktree-agent-a43ce31b19d29fdb9/ (0.0 GB) |
| 16:54 | disk-full | macos | disk home on macos at 90 % |
| 17:16 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:17 | machine-online | Win11Builder | Win11Builder back online |
| 17:18 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 17:19 | machine-online | Win11Builder | Win11Builder back online |
| 17:23 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:25 | machine-online | Win11Builder | Win11Builder back online |
| 17:28 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:29 | machine-online | Win11Builder | Win11Builder back online |
| 17:35 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 17:36 | machine-online | Win11Builder | Win11Builder back online |

## Media

| Time | File |
|---|---|
| 00:05:17 | [000517-streamed-worlds-tf-j9-tf-latest-check.jpg](000517-streamed-worlds-tf-j9-tf-latest-check.jpg) |
| 01:07:30 | [010730-web-stutter-after2-webgpu-high-loading.jpg](010730-web-stutter-after2-webgpu-high-loading.jpg) |
| 01:07:44 | [010744-web-stutter-after2-webgpu-high-riding-10s.jpg](010744-web-stutter-after2-webgpu-high-riding-10s.jpg) |
| 01:08:33 | [010833-web-stutter-after2-webgpu-high-end.jpg](010833-web-stutter-after2-webgpu-high-end.jpg) |
| 01:08:43 | [010843-web-stutter-after2-webgl2-low-loading.jpg](010843-web-stutter-after2-webgl2-low-loading.jpg) |
| 01:08:56 | [010856-web-stutter-after2-webgl2-low-riding-10s.jpg](010856-web-stutter-after2-webgl2-low-riding-10s.jpg) |
| 01:09:46 | [010946-web-stutter-after2-webgl2-low-end.jpg](010946-web-stutter-after2-webgl2-low-end.jpg) |
| 05:25:07 | [052507-web-stutter-compare-webgl2-low-end.jpg](052507-web-stutter-compare-webgl2-low-end.jpg) |
| 05:25:07 | [052507-web-stutter-compare-webgpu-high-end.jpg](052507-web-stutter-compare-webgpu-high-end.jpg) |
| 10:33:23 | [103323-host-a-ride-streamed-before-world-page.jpg](103323-host-a-ride-streamed-before-world-page.jpg) |
| 10:34:56 | [103456-host-a-ride-streamed-before-grid-world-page.jpg](103456-host-a-ride-streamed-before-grid-world-page.jpg) |
| 10:36:29 | [103629-host-a-ride-streamed-before-grid-route-page.jpg](103629-host-a-ride-streamed-before-grid-route-page.jpg) |
| 10:44:06 | [104406-host-a-ride-streamed-after-world-page.jpg](104406-host-a-ride-streamed-after-world-page.jpg) |
| 10:45:33 | [104533-host-a-ride-streamed-after-grid-world-page.jpg](104533-host-a-ride-streamed-after-grid-world-page.jpg) |
| 10:47:02 | [104702-host-a-ride-streamed-after-grid-route-page.jpg](104702-host-a-ride-streamed-after-grid-route-page.jpg) |
| 10:47:36 | [104736-host-a-ride-streamed-compare-grid-world-page.jpg](104736-host-a-ride-streamed-compare-grid-world-page.jpg) |
| 10:47:36 | [104736-host-a-ride-streamed-compare-world-page.jpg](104736-host-a-ride-streamed-compare-world-page.jpg) |
| 12:30:57 | [123057-streamed-worlds-li-vaduz-start.jpg](123057-streamed-worlds-li-vaduz-start.jpg) |
| 12:31:33 | [123133-streamed-worlds-li-triesenberg.jpg](123133-streamed-worlds-li-triesenberg.jpg) |
| 12:32:09 | [123209-streamed-worlds-li-steg.jpg](123209-streamed-worlds-li-steg.jpg) |
| 12:33:51 | [123351-streamed-worlds-li-ride.jpg](123351-streamed-worlds-li-ride.jpg) |
| 12:35:13 | [123513-streamed-worlds-li-ride.mp4](123513-streamed-worlds-li-ride.mp4) |
| 14:06:33 | [140633-web-lean-grid-before-loading.jpg](140633-web-lean-grid-before-loading.jpg) |
| 14:07:23 | [140723-web-lean-grid-before-riding-10s.jpg](140723-web-lean-grid-before-riding-10s.jpg) |
| 14:09:10 | [140910-web-lean-grid-before-end.jpg](140910-web-lean-grid-before-end.jpg) |
| 14:48:48 | [144848-web-lean-grid-after-riding-10s.jpg](144848-web-lean-grid-after-riding-10s.jpg) |
| 14:50:38 | [145038-web-lean-grid-after-end.jpg](145038-web-lean-grid-after-end.jpg) |
| 14:51:12 | [145112-web-lean-grid-after-whole-riding-10s.jpg](145112-web-lean-grid-after-whole-riding-10s.jpg) |
| 14:53:03 | [145303-web-lean-grid-after-whole-end.jpg](145303-web-lean-grid-after-whole-end.jpg) |
| 15:48:29 | [154829-web-lean-grid-after2-loading.jpg](154829-web-lean-grid-after2-loading.jpg) |
| 15:48:40 | [154840-web-lean-grid-after2-riding-10s.jpg](154840-web-lean-grid-after2-riding-10s.jpg) |
| 15:50:30 | [155030-web-lean-grid-after2-end.jpg](155030-web-lean-grid-after2-end.jpg) |
| 16:01:00 | [160100-web-lean-grid-compare-loading.jpg](160100-web-lean-grid-compare-loading.jpg) |
| 16:23:46 | [162346-web-loading-feedback-after-fast-load-1s.jpg](162346-web-loading-feedback-after-fast-load-1s.jpg) |
| 16:23:48 | [162348-web-loading-feedback-after-fast-load-2s.jpg](162348-web-loading-feedback-after-fast-load-2s.jpg) |
| 16:23:48 | [162348-web-loading-feedback-after-fast-load-3s.jpg](162348-web-loading-feedback-after-fast-load-3s.jpg) |
| 16:23:49 | [162349-web-loading-feedback-after-fast-load-7s.jpg](162349-web-loading-feedback-after-fast-load-7s.jpg) |
| 16:23:50 | [162350-web-loading-feedback-after-fast-load-8s.jpg](162350-web-loading-feedback-after-fast-load-8s.jpg) |
| 16:25:12 | [162512-web-loading-feedback-after-fast-end.jpg](162512-web-loading-feedback-after-fast-end.jpg) |
| 16:25:24 | [162524-web-loading-feedback-after-slow-load-3s.jpg](162524-web-loading-feedback-after-slow-load-3s.jpg) |
| 16:25:31 | [162531-web-loading-feedback-after-slow-load-10s.jpg](162531-web-loading-feedback-after-slow-load-10s.jpg) |
| 16:25:41 | [162541-web-loading-feedback-after-slow-load-20s.jpg](162541-web-loading-feedback-after-slow-load-20s.jpg) |
| 16:25:41 | [162541-web-loading-feedback-after-slow-loading.jpg](162541-web-loading-feedback-after-slow-loading.jpg) |
| 16:25:53 | [162553-web-loading-feedback-after-slow-load-32s.jpg](162553-web-loading-feedback-after-slow-load-32s.jpg) |
| 16:26:06 | [162606-web-loading-feedback-after-slow-load-45s.jpg](162606-web-loading-feedback-after-slow-load-45s.jpg) |
| 16:26:21 | [162621-web-loading-feedback-after-slow-load-60s.jpg](162621-web-loading-feedback-after-slow-load-60s.jpg) |
| 16:26:41 | [162641-web-loading-feedback-after-slow-load-80s.jpg](162641-web-loading-feedback-after-slow-load-80s.jpg) |
| 16:27:01 | [162701-web-loading-feedback-after-slow-load-100s.jpg](162701-web-loading-feedback-after-slow-load-100s.jpg) |
| 16:28:41 | [162841-web-loading-feedback-after-slow-end.jpg](162841-web-loading-feedback-after-slow-end.jpg) |
| 16:36:42 | [163642-web-stutter-before-webgpu-high-loading.jpg](163642-web-stutter-before-webgpu-high-loading.jpg) |
| 16:36:55 | [163655-web-stutter-before-webgpu-high-riding-10s.jpg](163655-web-stutter-before-webgpu-high-riding-10s.jpg) |
| 16:37:46 | [163746-web-stutter-before-webgpu-high-end.jpg](163746-web-stutter-before-webgpu-high-end.jpg) |
| 16:37:57 | [163757-web-stutter-before-webgl2-low-loading.jpg](163757-web-stutter-before-webgl2-low-loading.jpg) |
| 16:38:11 | [163811-web-stutter-before-webgl2-low-riding-10s.jpg](163811-web-stutter-before-webgl2-low-riding-10s.jpg) |
| 16:39:00 | [163900-web-stutter-before-webgl2-low-end.jpg](163900-web-stutter-before-webgl2-low-end.jpg) |
| 16:48:32 | [164832-streamed-worlds-tf-buenavista-masca.jpg](164832-streamed-worlds-tf-buenavista-masca.jpg) |
| 16:49:14 | [164914-streamed-worlds-tf-puerto-teide.jpg](164914-streamed-worlds-tf-puerto-teide.jpg) |
| 16:49:57 | [164957-streamed-worlds-tf-canadas-portillo.jpg](164957-streamed-worlds-tf-canadas-portillo.jpg) |
| 16:51:38 | [165138-streamed-worlds-tf-masca-ride.jpg](165138-streamed-worlds-tf-masca-ride.jpg) |
| 16:52:41 | [165241-streamed-worlds-tf-masca-ride.mp4](165241-streamed-worlds-tf-masca-ride.mp4) |
| 16:53:38 | [165338-streamed-worlds-ad-ordino-arcalis.jpg](165338-streamed-worlds-ad-ordino-arcalis.jpg) |
| 16:54:14 | [165414-streamed-worlds-ad-santjulia-gallina.jpg](165414-streamed-worlds-ad-santjulia-gallina.jpg) |
| 16:54:45 | [165445-streamed-worlds-ad-ordino-start.jpg](165445-streamed-worlds-ad-ordino-start.jpg) |
| 16:56:01 | [165601-streamed-worlds-ad-arcalis-ride.jpg](165601-streamed-worlds-ad-arcalis-ride.jpg) |
| 16:56:41 | [165641-streamed-worlds-ad-arcalis-ride.mp4](165641-streamed-worlds-ad-arcalis-ride.mp4) |
| 16:57:10 | [165710-streamed-worlds-li-ride-1280.mp4](165710-streamed-worlds-li-ride-1280.mp4) |
| 17:00:35 | [170035-web-stutter-after-webgpu-high-loading.jpg](170035-web-stutter-after-webgpu-high-loading.jpg) |
| 17:00:59 | [170059-web-stutter-after-webgpu-high-riding-10s.jpg](170059-web-stutter-after-webgpu-high-riding-10s.jpg) |
| 17:01:44 | [170144-web-stutter-after-webgpu-high-end.jpg](170144-web-stutter-after-webgpu-high-end.jpg) |
| 17:01:59 | [170159-web-stutter-after-webgl2-low-loading.jpg](170159-web-stutter-after-webgl2-low-loading.jpg) |
| 17:02:16 | [170216-web-stutter-after-webgl2-low-riding-10s.jpg](170216-web-stutter-after-webgl2-low-riding-10s.jpg) |
| 17:03:05 | [170305-web-stutter-after-webgl2-low-end.jpg](170305-web-stutter-after-webgl2-low-end.jpg) |
| 17:38:59 | [173859-web-loading-feedback-before-fast-load-1s.jpg](173859-web-loading-feedback-before-fast-load-1s.jpg) |
| 17:39:01 | [173901-web-loading-feedback-before-fast-load-2s.jpg](173901-web-loading-feedback-before-fast-load-2s.jpg) |
| 17:39:01 | [173901-web-loading-feedback-before-fast-load-3s.jpg](173901-web-loading-feedback-before-fast-load-3s.jpg) |
| 17:39:02 | [173902-web-loading-feedback-before-fast-load-6s.jpg](173902-web-loading-feedback-before-fast-load-6s.jpg) |
| 17:39:03 | [173903-web-loading-feedback-before-fast-load-7s.jpg](173903-web-loading-feedback-before-fast-load-7s.jpg) |
| 17:39:04 | [173904-web-loading-feedback-before-fast-load-8s.jpg](173904-web-loading-feedback-before-fast-load-8s.jpg) |
| 17:39:17 | [173917-web-loading-feedback-before-fast-riding-10s.jpg](173917-web-loading-feedback-before-fast-riding-10s.jpg) |
| 17:39:19 | [173919-web-loading-feedback-before-fast-end.jpg](173919-web-loading-feedback-before-fast-end.jpg) |
| 17:39:31 | [173931-web-loading-feedback-before-slow-load-3s.jpg](173931-web-loading-feedback-before-slow-load-3s.jpg) |
| 17:39:38 | [173938-web-loading-feedback-before-slow-load-10s.jpg](173938-web-loading-feedback-before-slow-load-10s.jpg) |
| 17:39:48 | [173948-web-loading-feedback-before-slow-load-20s.jpg](173948-web-loading-feedback-before-slow-load-20s.jpg) |
| 17:39:48 | [173948-web-loading-feedback-before-slow-loading.jpg](173948-web-loading-feedback-before-slow-loading.jpg) |
| 17:40:00 | [174000-web-loading-feedback-before-slow-load-32s.jpg](174000-web-loading-feedback-before-slow-load-32s.jpg) |
| 17:40:13 | [174013-web-loading-feedback-before-slow-load-45s.jpg](174013-web-loading-feedback-before-slow-load-45s.jpg) |
| 17:40:28 | [174028-web-loading-feedback-before-slow-load-60s.jpg](174028-web-loading-feedback-before-slow-load-60s.jpg) |
| 17:40:48 | [174048-web-loading-feedback-before-slow-load-80s.jpg](174048-web-loading-feedback-before-slow-load-80s.jpg) |
| 17:41:08 | [174108-web-loading-feedback-before-slow-load-100s.jpg](174108-web-loading-feedback-before-slow-load-100s.jpg) |
| 17:41:42 | [174142-web-loading-feedback-before-slow-riding-10s.jpg](174142-web-loading-feedback-before-slow-riding-10s.jpg) |
| 17:41:44 | [174144-web-loading-feedback-before-slow-end.jpg](174144-web-loading-feedback-before-slow-end.jpg) |
| 17:41:56 | [174156-web-loading-feedback-after-fast-load-1s.jpg](174156-web-loading-feedback-after-fast-load-1s.jpg) |
| 17:41:57 | [174157-web-loading-feedback-after-fast-load-2s.jpg](174157-web-loading-feedback-after-fast-load-2s.jpg) |
| 17:41:57 | [174157-web-loading-feedback-after-fast-load-3s.jpg](174157-web-loading-feedback-after-fast-load-3s.jpg) |
| 17:41:57 | [174157-web-loading-feedback-after-fast-loading.jpg](174157-web-loading-feedback-after-fast-loading.jpg) |
| 17:41:58 | [174158-web-loading-feedback-after-fast-load-4s.jpg](174158-web-loading-feedback-after-fast-load-4s.jpg) |
| 17:41:59 | [174159-web-loading-feedback-after-fast-load-5s.jpg](174159-web-loading-feedback-after-fast-load-5s.jpg) |
| 17:42:03 | [174203-web-loading-feedback-after-fast-load-6s.jpg](174203-web-loading-feedback-after-fast-load-6s.jpg) |
| 17:42:04 | [174204-web-loading-feedback-after-fast-load-7s.jpg](174204-web-loading-feedback-after-fast-load-7s.jpg) |
| 17:42:04 | [174204-web-loading-feedback-after-fast-load-8s.jpg](174204-web-loading-feedback-after-fast-load-8s.jpg) |
| 17:42:10 | [174210-web-loading-feedback-after-fast-riding-10s.jpg](174210-web-loading-feedback-after-fast-riding-10s.jpg) |
| 17:42:11 | [174211-web-loading-feedback-after-fast-end.jpg](174211-web-loading-feedback-after-fast-end.jpg) |
| 17:42:24 | [174224-web-loading-feedback-after-slow-load-3s.jpg](174224-web-loading-feedback-after-slow-load-3s.jpg) |
| 17:42:31 | [174231-web-loading-feedback-after-slow-load-10s.jpg](174231-web-loading-feedback-after-slow-load-10s.jpg) |
| 17:42:41 | [174241-web-loading-feedback-after-slow-load-20s.jpg](174241-web-loading-feedback-after-slow-load-20s.jpg) |
| 17:42:41 | [174241-web-loading-feedback-after-slow-loading.jpg](174241-web-loading-feedback-after-slow-loading.jpg) |
| 17:42:53 | [174253-web-loading-feedback-after-slow-load-32s.jpg](174253-web-loading-feedback-after-slow-load-32s.jpg) |
| 17:43:06 | [174306-web-loading-feedback-after-slow-load-45s.jpg](174306-web-loading-feedback-after-slow-load-45s.jpg) |
| 17:43:21 | [174321-web-loading-feedback-after-slow-load-60s.jpg](174321-web-loading-feedback-after-slow-load-60s.jpg) |
| 17:43:41 | [174341-web-loading-feedback-after-slow-load-80s.jpg](174341-web-loading-feedback-after-slow-load-80s.jpg) |
| 17:44:01 | [174401-web-loading-feedback-after-slow-load-100s.jpg](174401-web-loading-feedback-after-slow-load-100s.jpg) |
| 17:44:33 | [174433-web-loading-feedback-after-slow-riding-10s.jpg](174433-web-loading-feedback-after-slow-riding-10s.jpg) |
| 17:44:35 | [174435-web-loading-feedback-after-slow-end.jpg](174435-web-loading-feedback-after-slow-end.jpg) |
| 17:45:01 | [174501-web-loading-feedback-compare-fast-load-3s.jpg](174501-web-loading-feedback-compare-fast-load-3s.jpg) |
| 17:45:01 | [174501-web-loading-feedback-compare-fast-load-7s.jpg](174501-web-loading-feedback-compare-fast-load-7s.jpg) |
| 17:45:01 | [174501-web-loading-feedback-compare-slow-load-100s.jpg](174501-web-loading-feedback-compare-slow-load-100s.jpg) |
| 17:45:01 | [174501-web-loading-feedback-compare-slow-load-32s.jpg](174501-web-loading-feedback-compare-slow-load-32s.jpg) |
| 18:24:46 | [182446-streamed-worlds-tf-j9-tf-buenavista-masca.jpg](182446-streamed-worlds-tf-j9-tf-buenavista-masca.jpg) |
| 18:25:18 | [182518-streamed-worlds-tf-j9-tf-puerto-teide.jpg](182518-streamed-worlds-tf-j9-tf-puerto-teide.jpg) |
| 18:25:49 | [182549-streamed-worlds-tf-j9-tf-canadas-portillo.jpg](182549-streamed-worlds-tf-j9-tf-canadas-portillo.jpg) |
| 18:26:03 | [182603-streamed-worlds-tf-j9-tf-masca-ride.jpg](182603-streamed-worlds-tf-j9-tf-masca-ride.jpg) |
| 18:26:10 | [182610-streamed-worlds-tf-j9-tf-masca-ride.mp4](182610-streamed-worlds-tf-j9-tf-masca-ride.mp4) |
| 18:26:57 | [182657-streamed-worlds-tf-j9-compare-tf-buenavista-masca.jpg](182657-streamed-worlds-tf-j9-compare-tf-buenavista-masca.jpg) |
| 18:26:58 | [182658-streamed-worlds-tf-j9-compare-tf-canadas-portillo.jpg](182658-streamed-worlds-tf-j9-compare-tf-canadas-portillo.jpg) |
| 18:26:58 | [182658-streamed-worlds-tf-j9-compare-tf-puerto-teide.jpg](182658-streamed-worlds-tf-j9-compare-tf-puerto-teide.jpg) |
| 19:06:19 | [190619-release-0.2.12-appimage-x11-stream-start.jpg](190619-release-0.2.12-appimage-x11-stream-start.jpg) |
| 19:07:22 | [190722-release-0.2.12-appimage-x11-stream-1.4km.jpg](190722-release-0.2.12-appimage-x11-stream-1.4km.jpg) |
