# OCW build diary – day 25, 2026-12-05

72 commits (21 merges), +45971 / −2228 lines, 358 images, 7 videos, 0 sounds.

Private hosting repository: 9 commits, 0 test runs (counts only).

## Commits

| Time | Commit | |
|---|---|---|
| 09:45 | `679a611b` | Planned: the Black Forest north extended to Karlsruhe and the Landkreis Karlsruhe; target area decided as the bounding box over the north package and the Landkreis, 48.45-49.30 N, 7.85-8.90 E (spec 4.7.3, v8.15) |
| 09:54 | `89d1f4fe` | Black Forest north to Karlsruhe: one grown north package, Baden-Württemberg only, all six routes, LoD2 3D buildings, the set rebuilt from one new day (decisions 4.7.3 Q1 d, Q2 a, Q3 a, Q4 c, Q6 b; spec 8.16); Q5 explained in full |
| 09:59 | `271a2888` | Black Forest set in a proper map projection: transverse Mercator, exact to 0.1 % across the box (decision 4.7.3 Q5 c; spec 8.17); new milestone KP before the build |
| 10:23 | `43f16088` | The world becomes streamable, and regions can be downloaded beforehand for offline rides: a 3D globe and cascading dropdowns from the country down to districts, "All" first in each (planning; spec 8.18, 4.7.4) |
| 10:33 | `d1eb57e2` | Streaming is the new default and world packages go away – no new packages; the grid in UTM zones now, our own in-game globe, dropdowns to the districts, a 5 GB world cache setting, rides start after 5 km, deploy server now / CDN later, ready-made regions only (decisions 4.7.4 Q1–Q8, Q10; spec 8.19) |
| 10:41 | `5d7cc6df` | Partly built districts are listed with their built share and size, only the built part downloads (decision 4.7.4 Q9 a; spec 8.20) |
| 11:32 | `83b56f72` | Planned: a better world build – one road surface model decided before anything is placed, road heights and junction surfaces solved together, one occupancy map for every placement, sources made consistent first, invariants after every stage, deterministic and tile-local for the grid (spec 4.8.10, v8.21) |
| 11:39 | `76cce2d2` | WIP: S-1 desktop streams world tiles |
| 12:00 | `5daae9df` | The area index of the region picker is built (R-1): world-builder areas-index lists the countries, states and districts today's worlds hold, with outlines, tiles, built shares and sizes, and the ready-made regions (spec 4.7.4, v8.33) |
| 12:14 | `0823cba0` | Embankments up to 4 m as 1:1.5 banks, walls above that and wherever a bank would reach another road, a building or water, bridges over 8 m; banks, cuts and walls as their own stored geometry beside the road (decision 4.8.10 Q5 b with the wall rule; new milestone W4b; spec 8.22) |
| 12:16 | `1c699900` | S-1: stored junctions streamed with the base for both apps; skeleton fetch fix; corridor order; plugin tuple |
| 12:17 | `e8331ed9` | Worlds can be built in UTM: ellipsoidal WGS84 transverse Mercator (Krüger series, within 0.05 mm of PROJ), recorded in a new optional package section, used by the builder, the lint and everything that unprojects (milestone KP built; decision 4.7.4 Q1 a; spec 8.23) |
| 12:19 | `ed0ed4b2` | S-1: fmt |
| 12:26 | `ebd3b560` | Banks, cuts and walls continuous along the road: sides round junctions, limits on the foot's change, no folds, one last stage re-made with neighbours, checked on the drawn meshes (4.8.10 W4b; spec 8.23) |
| 12:32 | `3bfa50da` | The grid's worlds wait for the streaming apps and the new build rules, then every world is built new once, served by the deploy server (decision 4.8.10 Q1 a; spec 8.24) |
| 12:32 | `8592caef` | The main road may give way up to 0.3 m at a junction, as a bound inside the one height solve; the roads are made only once (decision 4.8.10 Q2 b) |
| 12:36 | `3740fef7` | Junction smoothness by road class, safety classes fail the build, quality findings documented with a world quality level of at least 80 %, every placed object stored in its tile (decisions 4.8.10 Q3 c, Q4 a, Q6 b) |
| 12:42 | `e0b2ae90` | S-1: a free ride starting on a neighbour's road primes the neighbours (no error) |
| 12:43 | `177e2a54` | Frame-rate tests (spec 11.4.2 S5 – S11): the frame-time recorder with markers, perf / --perf-log / window.ocw.frames(), the performance graph and Save performance report, make test-perf and test-web-perf with baselines, the soak and its nightly timer (not installed), the dashboard's Smoothness card |
| 12:43 | `28d2864a` (merge) | Merge the frame-rate tests (spec 11.4.2 S5 – S11, v8.27): the frame-time recorder, the performance graph, make test-perf / test-web-perf with baselines, the soak (timer not installed), the dashboard's Smoothness card |
| 12:56 | `7147c500` | S-1: prime the neighbours' first tiles (request them); thread state in the timeout error; two streams at once test |
| 13:02 | `4d6b60f7` | Frame-rate tests never play sound on a real speaker: --no-audio for every perf scene and the soak, --mute-audio for test-web-perf's Chromium (user rule, 2026-12-05) |
| 13:02 | `294bbd85` | stream-memory.sh: never plays sound (--no-audio) |
| 13:35 | `b23570f4` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ab951f375470b8cdb |
| 13:45 | `9d46709b` | Fixed: no water on the land beside a river drawn as an area – a river line's width counts only where no water area covers it; water drawn where OSM has land fails the build (water.on_land, 4.8.10 I10; spec 8.28) |
| 13:45 | `68787ddf` (merge) | Merge the water-on-land fix (spec 8.28, 4.8.10 I10): a river line's width only where no water area covers it; the build check water.on_land |
| 13:52 | `543b698f` | Workshop: every starter bike on the wall from the first frame, Go Ride! 🚴🏻 on the garage door, the Dressing room click tested end to end (spec 4C, 4E, 4O) |
| 13:53 | `0fc2bafb` (merge) | Merge the industrial chimneys and the photo-match lens (camera.fov, camera.aim) (spec 8.29) |
| 13:58 | `dd134648` | Tests and test runs never play sound on a real speaker and never open a real microphone (spec 11.4, v8.28) |
| 14:09 | `f884877d` (merge) | Merge main into the no-sound branch (spec version 8.30) |
| 14:17 | `d90ddb55` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ab951f375470b8cdb |
| 14:24 | `967a1623` | Spec 8.30: S-1 built – the desktop streams its world tiles; both apps draw the junctions built beforehand |
| 14:41 | `5958ccf5` (merge) | Merge S-1: the desktop streams world tiles from its package file; both apps draw the junctions built beforehand (spec 4.7.4, 8.30) |
| 14:43 | `c0bafd35` | Garbled browser test screenshots fixed: the browser sees one GPU, and every screenshot is checked – a mosaic is retaken through the app's own capture or fails the run (spec 11.4.4) |
| 14:43 | `e118c86b` (merge) | Merge the garbled-screenshot fix (spec 11.4.4, v8.31): the test browser sees one GPU; every browser test screenshot is checked, retaken through the app's own capture or fails the run |
| 14:47 | `5edae65f` | World build quality measured (spec 4.8.10 W1, v8.32): junctions without a surface, the cause of every height mismatch, one occupancy map, invariants after every build stage, findings with a quality level per world, the golden set and the World quality panel |
| 14:58 | `e021c241` (merge) | Merge UTM projection for worlds (4.7.3 KP, decision 4.7.4 Q1 a; spec 8.32): UTM zones in ocw_world::geo within 0.05 mm of PROJ, the optional PROJ package section, world-builder --projection and lint --set, the package's projection in every unprojection |
| 15:10 | `a5bd5412` (merge) | Merge main into the no-sound branch (spec version 8.32) |
| 16:06 | `76ad895e` (merge) | Merge R-1: the area index of the region picker – world-builder areas-index, ocw_world::area_index, the measured index of today's worlds (spec 4.7.4, v8.33) |
| 17:39 | `26d76fb3` | Weela becomes a build server: its VR kiosk is stopped and disabled for now (user, 2026-12-05) |
| 18:11 | `849b5da8` | Partly built districts are listed with their built share and size in the region picker (spec 4.7.4 Q9 (a)) |
| 18:11 | `fa70698c` | World → Regions is built (R-2): the region picker's page in both apps – ready-made regions, the country › state › Regierungsbezirk › district dropdowns, download / pause / resume / cancel / update / delete, the selection API for the globe, downloads behind a source / store trait (spec 4.7.4, v8.35) |
| 18:12 | `6d3274c5` | The region picker's globe is built (R-3): Natural Earth's public-domain coasts and borders shipped in both apps, the built tiles, the dropdowns' areas, the selection, partly built areas grey with their built part highlighted (Q9 (a)) and the cached states, turned and zoomed by mouse, keys, pad and touch, picking the deepest area shown, in sync with the dropdowns through RegionSelection (spec 4.7.4, v8.38) |
| 18:16 | `4bfb39a1` | The beta downloads worlds signed with the preview root; a production root before the first release with downloads (spec 4.7.1 Q5 (c)) |
| 18:46 | `5c89646e` | WIP S-2: catalogue, download engine, HTTP range fetch, disk chunk cache, offline stream, preview root in the beta (spec 4.7.1 W1, 4.7.4 S-2) |
| 18:58 | `78b724d4` | Regions: "regions none" when nothing is kept; scenes on time with valid ages (spec 4.7.4 R-2) |
| 19:14 | `9f8824c5` (merge) | Merge origin/main into the W1 branch (UTM projections: findings and plants-check use the package's projection; lint --set kept; spec 8.36) |
| 19:14 | `d5a2771d` (merge) | Merge the world build quality measures (spec 4.8.10 W1, v8.36): junctions without a surface, the cause of every height mismatch, one occupancy map, invariants after every build stage, findings with a quality level per world, the golden set and the dashboard's World quality panel |
| 19:21 | `ed6874c2` | WIP S-2: desktop and browser over HTTP, offline cached area, download on join, catalogue writer, region keep |
| 19:27 | `25e24fd6` (merge) | Merge origin/main into the S-2 branch |
| 19:46 | `968e8cc0` | W2 (spec 4.8.10): the road surface plan – every junction a surface, the plan check, stored surfaces for the ride (work in progress) |
| 19:47 | `41f4b5b6` (merge) | Merge: workshop – every bike on the wall from the first frame, Go Ride! 🚴🏻 on the garage door, the Dressing room click tested end to end (spec 8.37; 4C, 4E, 4O) |
| 20:25 | `4d69a39a` | W2 (spec 4.8.10): union outline drops blocking arms, plan report, wheel contact fixtures for the plan, before / after scenes (work in progress) |
| 20:57 | `9484f86e` | S-2: the site counts as unreachable until it answers, the offline note from the route plan, the E2E with a probe for the edge, clippy and fmt |
| 20:57 | `30bcbe71` (merge) | Merge origin/main into the S-2 branch |
| 20:58 | `2056e545` | Spec 8.38: S-2 and 4.7.1 W1 as built, with the tests, the measured numbers and the switch to a production root |
| 21:22 | `a3a43fda` (merge) | Merge R-3: the region picker's globe – Natural Earth's coasts and borders offline in both apps, the built tiles, the selection, partly built areas grey with their built part highlighted (Q9 (a)), the cached states, picking at two zoom levels, in sync with the dropdowns through RegionSelection (spec 4.7.4, v8.38) |
| 21:50 | `81210cdd` | Web test: the ride starts with the route's first 5 km (the whole test strip) |
| 21:52 | `e332b3d0` | Road heights from one joint solve per graph block (spec 4.8.10 W3, B3): one height per vertex, I5 fails a build, nothing writes a road height after the solve |
| 21:53 | `6a08b70d` (merge) | Merge: tests and test runs never play sound on a real speaker and never open a real microphone (spec 11.4, v8.39) |
| 22:19 | `bde8f0aa` | Spec 8.38: W3 built – the joint height solve, its solver, the test builds before / after and the 3 M-sample benchmark (4.8.10 W3); golden seam cases that remain wait for W2 |
| 22:19 | `417acab7` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a621af6a56ad5b6ed |
| 22:23 | `a7af3089` | Web test: after the teleport the road ahead comes back over the strip |
| 22:54 | `84062812` | Apps launched from the account page sign in with a one-time code (spec 9.2) |
| 23:04 | `d03705d6` | W2 (spec 4.8.10): plan surfaces follow the arms' real centre lines and must cover them, no partial surface with an arm's strip drawn through it, no kerb round a plan surface; tests at the render layer (work in progress) |
| 23:16 | `2e034b08` | World → Download worlds: the region picker docked beside R-3's globe, reached from the World menu, with a Download link on each listed world not kept (spec 4.7.4 R-2, v8.39) |
| 23:17 | `eb582efa` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ae2059f6cef99699d |
| 23:31 | `fcd0adc5` (merge) | Merge origin/main into the S-2 branch (spec version 8.41) |
| 23:32 | `cdf79471` | Regions: the panel docks right only beside the globe (on a phone in portrait it ran off the screen); the browser test checks the pick's answer, not the page text (spec 4.7.4 R-2) |
| 23:34 | `2d30d0d8` | W2 (spec 4.8.10): a plan surface stays within 1 m of its arms' profiles and never covers another road (edge grid) |
| 23:37 | `62a59dca` | W2 (spec 4.8.10): the W1 test of junctions without a surface on the real package again (a 3° fork keeps none) |
| 23:39 | `c4361f72` | E-mail sign-in is offered at every place a rider signs in – only release 0.2.9's apps lacked it; tests guard it (spec 9.1.1, 9.2 H5, v8.41) |

## Builds and build servers

271 build/test runs on the build machines, 90.7 h in total, 11 failed; 1439 server samples; cargo compiled 4805 crates in 5.4 h, 28.7 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 8 | 8.7 | 1.9 | 719 | 1.5 | 0 | 27% |
| Win11Builder | 15 | 21.5 | 0.0 | 0 | 4.0 | 6 | 70% |
| leela | 23 | 3.7 | 0.2 | 7 | 0.0 | 2 | 23% |
| macos | 59 | 5.8 | 0.5 | 135 | 0.7 | 0 | 99% |
| marge | 166 | 51.0 | 2.7 | 3944 | 22.4 | 3 | 71% |

Failed runs:

- 09:34 marge: `source ~/.cargo/env; set -e; make check && cargo clippy --workspace --all-target` (exit 2, log `build-log/093448-marge-826191.log`)
- 09:40 marge: `source ~/.cargo/env; set -e; make check && cargo clippy --workspace --all-target` (exit 101, log `build-log/094055-marge-838632.log`)
- 11:33 leela: `cargo check --workspace --all-targets --message-format short 2>&1 | grep -E "^(e` (exit 255, log `build-log/113345-leela-3111746.log`)
- 11:53 leela: `source ~/.cargo/env; CC=clang-21 CXX=clang++-21 cargo clippy --workspace --all-t` (exit 255, log `build-log/115344-leela-3676247.log`)
- 10:45 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick` (exit 101, log `build-log/104546-Win11Builder-1114264.log`)
- 13:52 marge: `D=.claude/skills/run-ocw/drive.sh; L1=(--at "0.6=character --body b --hair ponyt` (exit 2, log `build-log/135228-marge-4027173.log`)
- 13:31 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "FAILED|pani` (exit 255, log `build-log/133120-Win11Builder-3954981.log`)
- 14:10 Win11Builder: `Write-Output "env OCW_AUDIO=$env:OCW_AUDIO"; cargo test --workspace 2>&1 | Selec` (exit 101, log `build-log/141000-Win11Builder-4139191.log`)
- 13:56 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick` (exit 101, log `build-log/135637-Win11Builder-4067751.log`)
- 19:01 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "test result` (exit 255, log `build-log/190155-Win11Builder-651372.log`)
- 23:17 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "test result|FAILED|panicke` (exit 101, log `build-log/231716-Win11Builder-1425257.log`)

Longest runs:

- 162 min on Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick`
- 145 min on Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick`
- 140 min on Weela: `cargo test --workspace *> r1-win.txt; "WIN-EXIT=$LASTEXITCODE"; Get-Content r1-w`
- 127 min on Weela: `cargo test --workspace --no-fail-fast; "WINTEST $LASTEXITCODE"`
- 127 min on Weela: `cargo test --workspace *> wsfix-win.txt; "WIN-EXIT=$LASTEXITCODE"; Get-Content w`

## Token usage

1.31 B tokens in 5,922 model messages (output 3.5 M, cache reads 1.28 B, cache writes 32.0 M, uncached input 12 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 823.5 M | 2.2 M | 3,648 |
| Riders & bikes | 164.4 M | 405 k | 756 |
| Worlds & terrain | 128.0 M | 415 k | 583 |
| Planning & spec | 60.1 M | 178 k | 291 |
| UI & menus | 57.0 M | 138 k | 256 |
| Audio & voice | 48.0 M | 105 k | 250 |
| Multiplayer & server | 21.8 M | 39 k | 107 |
| Art project | 5.5 M | 6 k | 7 |
| Build, release & infra | 2.6 M | 17 k | 24 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: S-2: streaming over HTTP + W1 | Other | 138.7 M | 369 k |
| agent: R-2: region dropdowns and page | Other | 92.8 M | 272 k |
| agent: W3: joint height solve | Other | 81.5 M | 244 k |
| agent: W2: road surface model | Riders & bikes | 79.6 M | 231 k |
| agent: Fix workshop bikes, dressing room, Go Ride | Riders & bikes | 69.8 M | 157 k |
| agent: Finish S-1 desktop streaming | Other | 69.7 M | 135 k |
| agent: KP: UTM projection in the world | Worlds & terrain | 67.4 M | 182 k |
| agent: Finish frame-rate tests S5–S11 | Other | 61.4 M | 92 k |
| agent: Browser launch uses signed-in account | Planning & spec | 59.7 M | 174 k |
| agent: R-3: the in-game globe | Other | 58.9 M | 187 k |
| agent: W1: findings, quality level, occupancy | Other | 51.6 M | 188 k |
| agent: S-1: desktop streams tiles | Other | 49.8 M | 166 k |
| agent: Fix garbled browser test screenshots | UI & menus | 47.7 M | 120 k |
| agent: Tests never play real audio | Audio & voice | 44.8 M | 93 k |
| agent: Investigate stray water at the Rhine dike | Other | 41.9 M | 101 k |
| agent: R-1: region area index | Other | 39.8 M | 161 k |
| agent: Merge chimneys and camera lens | Other | 33.5 M | 62 k |
| agent: E-mail sign-in shown everywhere | Other | 21.6 M | 55 k |
| coordination: yes, investigate the water issue. in general i think we need to come up with a b… | Worlds & terrain | 12.8 M | 14 k |
| agent: Art days 23 and 24 | Other | 12.0 M | 34 k |
| agent: Plan a better world build | Worlds & terrain | 11.6 M | 55 k |
| coordination: Q1: UTM now, Q2: own ingame, Q3: up to districts for now, Q4: streaming is the n… | Multiplayer & server | 11.1 M | 14 k |
| coordination: scan for unfinished work from another session | Other | 10.6 M | 9 k |
| coordination: Q5: can you create a sketch showing the issue you mention? what could be a solut… | Other | 8.8 M | 9 k |
| coordination: i like you proposal about the map streaming. convert it into a planning. to alig… | Riders & bikes | 8.3 M | 8 k |
| coordination: Q1: d, Q2: a, Q3: a, Q4: c, Q5: elaborate, Q6:b | Other | 7.8 M | 12 k |
| agent: Fix joining the hosted server | Multiplayer & server | 7.7 M | 17 k |
| coordination: whats weird in the rhine dike images is that there is water left and right of th… | Worlds & terrain | 7.0 M | 5 k |
| coordination: i also want to include the region east of Bad Herrenalb, Baden-Baden and so on. … | Worlds & terrain | 6.9 M | 6 k |
| coordination: show me a simple map showing the region now | Other | 6.8 M | 8 k |
| coordination: okay, remove the unneeded OCW-ART worktrees | Other | 6.5 M | 4 k |
| agent: Plan Black Forest north to Karlsruhe | Worlds & terrain | 6.0 M | 72 k |
| coordination: chimney agent: how long, how many tokens do you estimate for the test package? | Art project | 5.2 M | 5 k |
| coordination: archive the pictures first, then delete it | Other | 5.2 M | 4 k |
| coordination: before you continue, this was the status in another session that seems to be los… | UI & menus | 5.1 M | 4 k |
| agent: Plan streamable world and region downloads | Worlds & terrain | 5.0 M | 50 k |
| coordination: in 0.2.9 i only saw login via google, now via e-mail. if thats really missing, a… | Other | 3.7 M | 7 k |
| coordination: just an idea, do not add it anywhere. What about making the map and world entire… | Riders & bikes | 3.3 M | 3 k |
| coordination: the tests you are running send their sound to my sonos speaker. for your teste, … | Audio & voice | 3.2 M | 11 k |
| coordination: why are we changing the hight of terrain instead of changeing the height of the … | Worlds & terrain | 2.8 M | 2 k |

## CO2 footprint (estimate)

**≈ 29 kg CO2e (4.1–183)** – about as much as what a young tree takes up in 4.9 years. 77 kWh (16–407). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 72 | 28 | 3.2–180 |
| Build machines and coordinator | 4.6 | 1.6 | 0.83–3.0 |
| **Total** | 77 | 29 | 4.1–183 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Weela | 4.2 busy | 0.34 | 0.12 |
| Win11Builder | 11.2 busy | 1.5 | 0.50 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 2.6 busy | 0.19 | 0.066 |
| macos | 3.6 busy | 0.11 | 0.037 |
| marge | 12.4 busy | 1.9 | 0.64 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 17 (1.8–111) |
| Riders & bikes | 3.4 (0.37–22) |
| Worlds & terrain | 2.7 (0.33–18) |
| Audio & voice | 1.7 (0.33–8.4) |
| UI & menus | 1.4 (0.22–8.5) |
| Planning & spec | 1.2 (0.13–8.1) |
| Multiplayer & server | 0.44 (0.045–2.9) |
| Art project | 0.088 (0.004–0.67) |
| Build, release & infra | 0.070 (0.011–0.40) |

## Prompts

51 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 09:18 | scan for unfinished work from another session |
| 09:27 | okay, remove the unneeded OCW-ART worktrees |
| 09:28 | before you continue, this was the status in another session that seems to be lost: Nothing else was running, so I started the next planned a |
| 09:30 | archive the pictures first, then delete it |
| 09:31 | whats the status of the cimney camera task? |
| 09:32 | yes, integrate it to main and send some test images using the new features. |
| 09:33 | planning: update the blackforest north region so that it goes seamlessly all the way up to Karlsruhe, including the Landkreis Karlsruhe |
| 09:33 | show me a simple map showing the region now |
| 09:39 | i also want to include the region east of Bad Herrenalb, Baden-Baden and so on. roughly like getting the max. bounding box for Black forest  |
| 09:51 | Q1: d, Q2: a, Q3: a, Q4: c, Q5: elaborate, Q6:b |
| 09:53 | Q5: can you create a sketch showing the issue you mention? what could be a solution? |
| 09:59 | Q5 c |
| 10:03 | workshop bug: since the foldable bike became the only default, the other bikes are quickly shown when the room opens and are then later hidd |
| 10:06 | just an idea, do not add it anywhere. What about making the map and world entirely streamable? you just stream the world tiles in a radius a |
| 10:14 | i like you proposal about the map streaming. convert it into a planning. to align with the once defined core principle "the client downloads |
| 10:32 | Q1: UTM now, Q2: own ingame, Q3: up to districts for now, Q4: streaming is the new default, Q5: make it a config option in settings, use abs |
| 10:41 | Q9 a |
| 10:44 | chimney agent: how long, how many tokens do you estimate for the test package? |
| 10:48 | whats weird in the rhine dike images is that there is water left and right of the road. is that what the OSM data provides? |
| 10:49 | would the world streaming feature be decided and ready to be implemented? |
| 11:13 | start implementing the map feature 4.7.3-4 |
| 11:21 | yes, investigate the water issue. in general i think we need to come up with a better way how the worlds are build bc i see some irregularit |
| 11:44 | why are we changing the hight of terrain instead of changeing the height of the road? |
| 11:48 | /compact |
| 11:53 | Q5: are the proposed values enough to make the road smooth for the worlds under investigation? |
| 11:54 | do not implement a seperate junction creation in the browser, use the same beforehand build as on desktop and just stream and display the ti |
| 12:13 | decision Q5 with (b), plus the wall rule above. but what about "The terrain grid has a point only every 10 m", can you plan for the bank edg |
| 12:24 | does that ensure that the road and banks are continously, i mean smooth and without jumps along the way? even with terrain and junction chan |
| 12:26 | yes, and give me the open questions q1-x |
| 12:32 | Q1: wait till we have the new streaming world and the new rules for building the world. then build every world new. use the deploy server as |
| 12:32 | Q2: b, as long as we keep the rule: do the roads only once. |
| 12:36 | Q3: c, Q4: a, document the kinks and allow to specify a level quality level for the world/map to be accepted. set the min. req. to 80%., Q6: |
| 12:39 | do we need the indivdual water dike fix? it should be done and coverd by the new world rules and builds |
| 13:00 | the tests you are running send their sound to my sonos speaker. for your teste, keep everythin local and self contained. |
| 13:41 | save that for later. lets focus on the world rework. |
| 17:02 | are you using mac and windows for building, too? |
| 17:35 | deactivate the kiosk on weela for now. use weela as build server |
| 18:08 | 4.7.1 Q5 - for b, when would we need the key? |
| 18:10 | 4.7.4 Q9 a |
| 18:12 | can we do the beta with the temporary signing key? |
| 18:14 | can we still do the downloads? |
| 18:15 | 4.7.4 Q5 c |
| 18:16 | start s-2 |
| 20:46 | redeploy the deploy account server |
| 22:09 | link the world download in the world menu. joining rides on the hosted server on deploy does not work. make sure when launching the app thro |
| 22:21 | in 0.2.9 i only saw login via google, now via e-mail. if thats really missing, add it. |
| 22:23 | planning: how about we use a token from the account page or a command line option providing that token from the account page so that the log |
| 22:24 | yes |
| 22:26 | does riding behind a rider give an advantage? tailwind? |
| 22:51 | why were they stopped? |
| 22:53 | yes, resume. #never stop jobs unless I explicitly say so. but not from this "Request interrupted by user for tool use"  message. |

## Features

27 spec versions added, 11 landed by a merge; 1 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 8.15 | Black Forest north extended to Karlsruhe and the Landkreis Karlsruhe | 09:45 `679a611b` | – |
| 8.16 | Black Forest north to Karlsruhe | 09:54 `89d1f4fe` | – |
| 8.17 | Black Forest set in a proper map projection | 09:59 `271a2888` | – |
| 8.18 | The world becomes streamable, and regions can be downloaded beforehand for offline rides | 10:23 `43f16088` | – |
| 8.19 | Streaming is the new default and world packages go away | 10:33 `d1eb57e2` | – |
| 8.20 | Partly built districts are listed with their built share and size, and only the built par… | 10:41 `5d7cc6df` | – |
| 8.21 | A better world build | 11:32 `83b56f72` | – |
| 8.22 | Embankments: the ground may be raised up to 4 m under a road as a 1 | 12:14 `0823cba0` | – |
| 8.23 | Banks, cuts and walls continuous along the road | 12:26 `ebd3b560` | – |
| 8.24 | The grid's worlds wait for the streaming apps and the new build rules, then every world i… | 12:32 `3bfa50da` | – |
| 8.25 | The main road may give way up to 0.3 m at a junction where a side road needs room | 12:32 `8592caef` | – |
| 8.26 | Junction smoothness by road class, the safety classes failing the build, every quality fi… | 12:36 `3740fef7` | – |
| 8.27 | Frame-rate tests | 12:43 `28d2864a` (merge) | – |
| 8.28 | Fixed: no water on the land beside a river drawn as an area | 13:45 `68787ddf` (merge) | – |
| 8.29 | Industrial chimneys in the world packages, and a lens for photo-match scenes | 13:53 `0fc2bafb` (merge) | exit 101 at 09:40, 104 suites, 5094 passed, 0 failed (commit) |
| 8.30 | The desktop streams the world tiles from its package file, and the browser and the deskto… | 14:41 `5958ccf5` (merge) | ok at 12:29 (branch) |
| 8.31 | Garbled browser test screenshots fixed | 14:43 `e118c86b` (merge) | – |
| 8.32 | UTM projection for the worlds built | 14:58 `e021c241` (merge) | ok at 14:58 (commit) |
| 8.33 | The area index of the region picker is built | 16:06 `76ad895e` (merge) | ok at 18:10, 8 suites, 1328 passed, 1 failed (commit) |
| 8.34 | Partly built districts are listed in the region picker with their built share and size, e… | 18:11 `849b5da8` | – |
| 8.35 | The beta downloads worlds signed with the preview root | 18:16 `4bfb39a1` | – |
| 8.36 | World build quality measured | 19:14 `d5a2771d` (merge) | ok at 20:52, 1 suites, 13 passed, 1 failed (commit) |
| 8.37 | Workshop: every bike on the wall from the first frame, *Go Ride! 🚴🏻* on the garage door,… | 19:47 `41f4b5b6` (merge) | ok at 11:53 (branch) |
| 8.38 | The region picker's globe is built | 21:22 `a3a43fda` (merge) | ok at 20:55 (commit) |
| 8.39 | Tests and test runs never play sound on a real speaker and never open a real microphone | 21:53 `6a08b70d` (merge) | ok at 22:56, 1 suites, 0 passed, 1 failed (commit) |
| 8.40 | Apps launched from the account page sign in with a one-time code | 22:54 `84062812` | – |
| 8.41 | E-mail sign-in is offered at every place a rider signs in | 23:39 `c4361f72` | – |

Deploys:

- 19:50 marge: `41f4b5b6` (ok)

## Agent jobs

23 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Art days 23 and 24 (2026-12-03, 2026-12-04) | acb48699 | 09:20 | 10:07 | merged |  | `9d8c6a2 c94951c` |
| Smoothness and frame-rate tests 11.4.2 S5+ | a6fd0520 | 09:28 | 13:29 | merged | 1 | `28d2864a,4d6b60f7` |
| Chimneys and camera lens (rhine-scene) | a9d843e7 | 09:32 | 13:53 | merged |  | `fb007d27 0fc2bafb` |
| Plan: Black Forest north to Karlsruhe | a61fb102 | 09:33 | 09:45 | merged |  | `679a611b` |
| Workshop: all bikes from the start, dressing room button, Go Ride | a27c24e4 | 10:04 | 20:19 | reported |  | `41f4b5b6,543b698f` |
| Plan: streamable world and region downloads | a5d970e8 | 10:15 | 10:23 | merged |  | `43f16088` |
| Fix: garbled browser test screenshots | a03a5974 | 10:38 | 14:44 | merged |  | `c0bafd35 e118c86b` |
| R-1: area index for region downloads (4.7.4) | ad201460 | 11:14 | 21:05 | reported |  | `5daae9df 76ad895e` |
| KP: UTM projection for worlds (4.7.3, 4.7.4 Q1) | aaeaacbc | 11:14 | 19:52 | reported |  | `e021c241,e8331ed9` |
| Fix: water beside the Rhine dike | a0526df5 | 11:22 | 13:45 | merged |  | `9d46709b,68787ddf` |
| Plan: a better world build | ae440bc0 | 11:28 | 11:32 | merged |  | `83b56f72` |
| S-1: the desktop streams world tiles (4.7.4) | ab951f37 | 11:29 | 14:44 | merged |  | `1c699900,ed0ed4b2,e0b2ae90,7147c500,294bbd85,967a1623,5958ccf5` |
| W1: world findings, quality level, occupancy map (4.8.10) | ae9bb1cc | 12:37 | 19:14 | merged |  | `5edae65f,9f8824c5,d5a2771d` |
| Tests never play sound on real speakers | a85e22ee | 13:02 | 22:15 | reported |  | `dd134648,6a08b70d` |
| R-2 region dropdowns and page | ae2059f6 | 17:25 |  | resumed |  |  |
| R-3 in-game globe | adca634c | 17:25 | 21:28 | reported |  | `a3a43fda` |
| S-1 desktop streaming | a7c69686 | 17:25 | 17:25 | reported |  |  |
| S-2 streaming over HTTP with disk cache, 4.7.1 W1 parts | a8b28450 | 18:16 |  | resumed |  |  |
| 4.8.10 W2 road surface model | a1c95c82 | 19:20 |  | resumed |  |  |
| 4.8.10 W3 joint height solve | a621af6a | 19:20 | 00:06 | merged |  | `230b1f1b` |
| Fix joining the hosted server | ae47329d | 22:10 |  | resumed |  |  |
| Browser launch uses the signed-in account | a4e556ba | 22:10 |  | resumed |  |  |
| E-mail sign-in offered everywhere | aa61235c | 22:22 |  | resumed |  |  |

## Incidents

95 collected (disk-full 2, janitor-delete 54, machine-offline 18, machine-online 17, runs-failed 1, unit-failed 3), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:00 | machine-offline | marge | marge unreachable (no route to host) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | machine-offline | Win11Builder | Win11Builder unreachable (no route to host) |
| 04:10 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 06:52 | machine-online | marge | marge back online |
| 06:52 | janitor-delete | marge | janitor delete ~/ocw-release-0.2.6 (1.1 GB) |
| 06:52 | janitor-delete | marge | janitor delete ~/ocw-release-0.2.7 (1.4 GB) |
| 06:57 | machine-online | Win11Builder | Win11Builder back online |
| 06:59 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:03 | machine-online | Win11Builder | Win11Builder back online |
| 07:05 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:06 | machine-online | Win11Builder | Win11Builder back online |
| 07:18 | machine-offline | macos | macos unreachable (no route to host) |
| 07:25 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:26 | machine-online | Win11Builder | Win11Builder back online |
| 07:34 | machine-online | macos | macos back online |
| 07:59 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 08:00 | machine-online | Win11Builder | Win11Builder back online |
| 11:41 | disk-full | Win11Builder | disk C: on Win11Builder at 92 % |
| 11:46 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 11:47 | machine-online | Win11Builder | Win11Builder back online |
| 11:48 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 11:49 | machine-online | Win11Builder | Win11Builder back online |
| 12:01 | machine-online | leela | leela back online |
| 12:15 | janitor-delete | marge | janitor delete OCW/target (4.0 GB) |
| 13:03 | janitor-delete | Win11Builder | janitor delete OCW-merge-h3/target (17.7 GB) |
| 13:03 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a426aabe6beac2d00/target (18.4 GB) |
| 13:05 | janitor-delete | Win11Builder | janitor delete OCW/target (0.0 GB) |
| 13:17 | janitor-delete | marge | janitor delete OCW-fix-fly-dockerignore-vendor-bevy-render/target (1.2 GB) |
| 13:17 | janitor-delete | marge | janitor delete OCW-holes-pics/target (3.4 GB) |
| 13:17 | janitor-delete | marge | janitor delete OCW-rhine-scene/target (0.7 GB) |
| 13:17 | janitor-delete | marge | janitor delete OCW-climb-before/target (13.7 GB) |
| 13:28 | janitor-delete | leela | janitor delete OCW-worktree-agent-a6fd05202415cabcb/target (61.6 GB) |
| 13:28 | janitor-delete | macos | janitor delete OCW-worktree-agent-a6fd05202415cabcb/target (17.7 GB) |
| 13:28 | janitor-delete | marge | janitor delete OCW-worktree-agent-a6fd05202415cabcb/target (53.4 GB) |
| 13:29 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a6fd05202415cabcb/target (21.7 GB) |
| 13:47 | janitor-delete | macos | janitor delete OCW-worktree-agent-a0526df5eae99a493/target (4.1 GB) |
| 13:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-a0526df5eae99a493/target (38.2 GB) |
| 13:50 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a0526df5eae99a493/target (19.1 GB) |
| 13:56 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9d843e769217c3b1/target (8.8 GB) |
| 13:56 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9d843e769217c3b1/target (50.7 GB) |
| 13:56 | janitor-delete | marge | janitor delete OCW-merge-chimneys-lens/target (14.7 GB) |
| 13:58 | janitor-delete | Win11Builder | janitor delete OCW-merge-chimneys-lens/target (19.0 GB) |
| 14:46 | janitor-delete | leela | janitor delete OCW-worktree-agent-a03a5974b14e78452/target (5.0 GB) |
| 14:46 | janitor-delete | marge | janitor delete OCW-worktree-agent-a03a5974b14e78452/target (5.0 GB) |
| 14:53 | janitor-delete | leela | janitor delete OCW-worktree-agent-ab951f375470b8cdb/target (45.6 GB) |
| 14:53 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab951f375470b8cdb/target (20.8 GB) |
| 14:53 | janitor-delete | marge | janitor delete OCW-worktree-agent-ab951f375470b8cdb/target (13.7 GB) |
| 15:48 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 15:49 | machine-online | Win11Builder | Win11Builder back online |
| 16:18 | janitor-delete | marge | janitor delete OCW-t6walk/target (2.7 GB) |
| 17:06 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:08 | machine-online | Win11Builder | Win11Builder back online |
| 17:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:27 | machine-online | Win11Builder | Win11Builder back online |
| 17:32 | machine-offline | leela | leela unreachable (timeout) |
| 17:33 | machine-online | Weela | Weela back online |
| 17:38 | janitor-delete | Weela | janitor delete OCW-agent-vr-x1/target (25.1 GB) |
| 17:42 | janitor-delete | macos | janitor delete OCW-worktree-agent-aaeaacbc1a16f0bcc/target (5.1 GB) |

## Media

| Time | File |
|---|---|
| 00:53:00 | [005300-email-signin-now-account-1-sign-in.png](005300-email-signin-now-account-1-sign-in.png) |
| 00:53:00 | [005300-email-signin-now-account-2-create.png](005300-email-signin-now-account-2-create.png) |
| 00:53:00 | [005300-email-signin-now-account-3-signup.png](005300-email-signin-now-account-3-signup.png) |
| 00:53:00 | [005300-email-signin-now-account-4-sent.png](005300-email-signin-now-account-4-sent.png) |
| 00:53:00 | [005300-email-signin-now-account-5-confirm.png](005300-email-signin-now-account-5-confirm.png) |
| 00:53:00 | [005300-email-signin-now-account-6-ready.png](005300-email-signin-now-account-6-ready.png) |
| 00:53:00 | [005300-email-signin-now-account-7-signed-in.png](005300-email-signin-now-account-7-signed-in.png) |
| 00:53:00 | [005300-email-signin-now-desktop-1-sign-in.png](005300-email-signin-now-desktop-1-sign-in.png) |
| 00:53:00 | [005300-email-signin-now-desktop-2-back.png](005300-email-signin-now-desktop-2-back.png) |
| 00:53:00 | [005300-email-signin-now-kiosk-1-code.png](005300-email-signin-now-kiosk-1-code.png) |
| 00:53:00 | [005300-email-signin-now-kiosk-2-sign-in.png](005300-email-signin-now-kiosk-2-sign-in.png) |
| 00:53:00 | [005300-email-signin-now-kiosk-3-connected.png](005300-email-signin-now-kiosk-3-connected.png) |
| 00:53:00 | [005300-email-signin-now-now-desktop-account-menu.jpg](005300-email-signin-now-now-desktop-account-menu.jpg) |
| 00:53:00 | [005300-email-signin-now-reset-1-ask.png](005300-email-signin-now-reset-1-ask.png) |
| 00:53:00 | [005300-email-signin-now-reset-2-new.png](005300-email-signin-now-reset-2-new.png) |
| 00:53:00 | [005300-email-signin-now-reset-3-done.png](005300-email-signin-now-reset-3-done.png) |
| 00:53:00 | [005300-email-signin-now-web-account-6-ready.png](005300-email-signin-now-web-account-6-ready.png) |
| 00:53:00 | [005300-email-signin-now-web-account-7-signed-in.png](005300-email-signin-now-web-account-7-signed-in.png) |
| 00:53:00 | [005300-email-signin-now-web-kiosk-2-sign-in.png](005300-email-signin-now-web-kiosk-2-sign-in.png) |
| 00:53:00 | [005300-email-signin-now-web-web-1-account-menu.png](005300-email-signin-now-web-web-1-account-menu.png) |
| 00:53:00 | [005300-email-signin-now-web-web-2-sign-in.png](005300-email-signin-now-web-web-2-sign-in.png) |
| 00:53:00 | [005300-email-signin-now-web-web-3-signed-in.png](005300-email-signin-now-web-web-3-signed-in.png) |
| 00:53:00 | [005300-email-signin-v0.2.9-v0.2.9-desktop-account-menu.jpg](005300-email-signin-v0.2.9-v0.2.9-desktop-account-menu.jpg) |
| 00:53:00 | [005300-email-signin-v0.2.9-v0.2.9-web-1-account-menu.png](005300-email-signin-v0.2.9-v0.2.9-web-1-account-menu.png) |
| 00:53:00 | [005300-email-signin-v0.2.9-v0.2.9-web-2-after-first-row.png](005300-email-signin-v0.2.9-v0.2.9-web-2-after-first-row.png) |
| 10:04:42 | [100442-fb007d27-shot-wayland-chim-dike-default.jpg](100442-fb007d27-shot-wayland-chim-dike-default.jpg) |
| 10:11:47 | [101147-fb007d27-shot-wayland-chim-dike-fov75.jpg](101147-fb007d27-shot-wayland-chim-dike-fov75.jpg) |
| 10:12:03 | [101203-fb007d27-shot-wayland-chim-dike-fov25.jpg](101203-fb007d27-shot-wayland-chim-dike-fov25.jpg) |
| 10:12:33 | [101233-fb007d27-shot-wayland-chim-aim-left.jpg](101233-fb007d27-shot-wayland-chim-aim-left.jpg) |
| 10:18:41 | [101841-fb007d27-shot-wayland-chim-aim-right.jpg](101841-fb007d27-shot-wayland-chim-aim-right.jpg) |
| 10:23:26 | [102326-fb007d27-shot-wayland-chim-near-harbour.jpg](102326-fb007d27-shot-wayland-chim-near-harbour.jpg) |
| 10:23:44 | [102344-fb007d27-shot-wayland-chim-near-harbour-lens.jpg](102344-fb007d27-shot-wayland-chim-near-harbour-lens.jpg) |
| 10:25:30 | [102530-fb007d27-shot-wayland-chim-dusk.jpg](102530-fb007d27-shot-wayland-chim-dusk.jpg) |
| 10:30:17 | [103017-chimneys-lens-2026-12-05-06-aim-toward-fov30.jpg](103017-chimneys-lens-2026-12-05-06-aim-toward-fov30.jpg) |
| 10:30:17 | [103017-chimneys-lens-2026-12-05-09-photo-rhine-karlsruhe.jpg](103017-chimneys-lens-2026-12-05-09-photo-rhine-karlsruhe.jpg) |
| 10:41:07 | [104107-workshop-mouse-01-workshop-all-bikes.png](104107-workshop-mouse-01-workshop-all-bikes.png) |
| 10:41:07 | [104107-workshop-mouse-02-dressing-room-by-click.png](104107-workshop-mouse-02-dressing-room-by-click.png) |
| 10:41:07 | [104107-workshop-mouse-03-go-ride-button.png](104107-workshop-mouse-03-go-ride-button.png) |
| 10:41:07 | [104107-workshop-mouse-04-go-ride-focused.png](104107-workshop-mouse-04-go-ride-focused.png) |
| 10:41:07 | [104107-workshop-mouse-05-after-go-ride.png](104107-workshop-mouse-05-after-go-ride.png) |
| 11:17:19 | [111719-perf-2026-12-05-valley-frames.png](111719-perf-2026-12-05-valley-frames.png) |
| 11:17:56 | [111756-perf-2026-12-05-valley-graph.jpg](111756-perf-2026-12-05-valley-graph.jpg) |
| 11:21:23 | [112123-perf-2026-12-05-town-frames.png](112123-perf-2026-12-05-town-frames.png) |
| 11:21:51 | [112151-perf-2026-12-05-town-graph.jpg](112151-perf-2026-12-05-town-graph.jpg) |
| 11:25:45 | [112545-perf-2026-12-05-forest-frames.png](112545-perf-2026-12-05-forest-frames.png) |
| 11:26:22 | [112622-perf-2026-12-05-forest-graph.jpg](112622-perf-2026-12-05-forest-graph.jpg) |
| 11:30:19 | [113019-perf-2026-12-05-pass-fog-frames.png](113019-perf-2026-12-05-pass-fog-frames.png) |
| 11:30:56 | [113056-perf-2026-12-05-pass-fog-graph.jpg](113056-perf-2026-12-05-pass-fog-graph.jpg) |
| 11:34:17 | [113417-perf-2026-12-05-hills-frames.png](113417-perf-2026-12-05-hills-frames.png) |
| 11:34:43 | [113443-perf-2026-12-05-hills-graph.jpg](113443-perf-2026-12-05-hills-graph.jpg) |
| 11:52:24 | [115224-perf-2026-12-05-web-chromium-webgpu-hills-graph-graph.jpg](115224-perf-2026-12-05-web-chromium-webgpu-hills-graph-graph.jpg) |
| 11:52:27 | [115227-perf-2026-12-05-web-chromium-webgpu-hills-graph-report.png](115227-perf-2026-12-05-web-chromium-webgpu-hills-graph-report.png) |
| 11:56:42 | [115642-perf-2026-12-05-web-chromium-webgl2-hills-graph-graph.jpg](115642-perf-2026-12-05-web-chromium-webgl2-hills-graph-graph.jpg) |
| 11:56:45 | [115645-perf-2026-12-05-web-chromium-webgl2-hills-graph-report.png](115645-perf-2026-12-05-web-chromium-webgl2-hills-graph-report.png) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-calendar-select.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-calendar-select.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-calendar.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-calendar.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-console.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-console.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-devices-collapsed.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-devices-collapsed.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-devices-expanded.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-devices-expanded.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-downloads-OCW-2026-12-05-12-2.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-downloads-OCW-2026-12-05-12-2.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-downloads-OCW-2026-12-05-12.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-downloads-OCW-2026-12-05-12.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-gamepad.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-gamepad.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-gps.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-gps.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-delete.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-delete.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-ride-file.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-ride-file.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-ride-map.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-history-ride-map.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-hud.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-hud.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-capture.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-capture.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-junctions.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-junctions.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-swapped.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping-swapped.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-input-mapping.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-join.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-join.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-menu.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-menu.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-pad-camera-after.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-pad-camera-after.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-pad-camera-before.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-pad-camera-before.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-photo-key-preview.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-photo-key-preview.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-photo-preview.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-photo-preview.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-ride.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-ride.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-riders.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-riders.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-settings.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-settings.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-recording-downloaded.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-recording-downloaded.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-recording.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-recording.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-row.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-row.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-steps.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-strava-steps.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-touch-hints.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-touch-hints.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-touch-hold.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-touch-hold.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-weather.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-weather.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-workout-map.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web-workout-map.jpg) |
| 12:13:52 | [121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web.jpg](121352-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgpu-web.jpg) |
| 12:17:31 | [121731-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgl2-web-webgl2.jpg](121731-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus-webgl2-web-webgl2.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-calendar-select.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-calendar-select.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-calendar.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-calendar.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-console.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-console.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-damage-crash.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-damage-crash.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-damage-fresh.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-damage-fresh.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-devices-collapsed.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-devices-collapsed.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-devices-expanded.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-devices-expanded.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-OCW-2026-12-05-12--2.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-OCW-2026-12-05-12--2.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-OCW-2026-12-05-12-.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-OCW-2026-12-05-12-.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-ocw-2026-12-05-12-.webm](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-downloads-ocw-2026-12-05-12-.webm) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-gamepad.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-gamepad.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-gps.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-gps.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-delete.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-delete.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-ride-file.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-ride-file.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-ride-map.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-history-ride-map.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-hud.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-hud.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-capture.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-capture.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-junctions.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-junctions.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-swapped.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping-swapped.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-input-mapping.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-join.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-join.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-menu.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-menu.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-pad-camera-after.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-pad-camera-after.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-pad-camera-before.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-pad-camera-before.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-photo-key-preview.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-photo-key-preview.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-photo-preview.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-photo-preview.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-ride.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-ride.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-riders.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-riders.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-settings.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-settings.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording-downloaded.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording-downloaded.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording-saved-to-fo.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording-saved-to-fo.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-recording.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-row.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-row.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-steps.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-strava-steps.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-touch-hints.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-touch-hints.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-touch-hold.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-touch-hold.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-flight.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-flight.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-inspect.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-inspect.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-menu.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-unicorn-menu.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-weather.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-weather.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-workout-map.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web-workout-map.jpg) |
| 12:17:53 | [121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web.jpg](121753-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgpu-web.jpg) |
| 12:20:35 | [122035-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgl2-web-webgl2.jpg](122035-web-screenshot-fix-2026-12-05-leela-web-fix-onegpu-webgl2-web-webgl2.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-calendar-select.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-calendar-select.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-calendar.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-calendar.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-console.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-console.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-damage-crash.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-damage-crash.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-damage-fresh.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-damage-fresh.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-devices-collapsed.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-devices-collapsed.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-devices-expanded.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-devices-expanded.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-downloads-OCW-2026-12-05-1-2.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-downloads-OCW-2026-12-05-1-2.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-downloads-OCW-2026-12-05-1.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-downloads-OCW-2026-12-05-1.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-gamepad.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-gamepad.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-gps.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-gps.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-delete.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-delete.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-ride-file.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-ride-file.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-ride-map.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-history-ride-map.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-hud.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-hud.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-capture.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-capture.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-junctions.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-junctions.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-swapped.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping-swapped.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-input-mapping.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-join.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-join.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-menu.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-menu.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-pad-camera-after.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-pad-camera-after.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-pad-camera-before.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-pad-camera-before.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-photo-key-preview.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-photo-key-preview.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-photo-preview.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-photo-preview.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-ride.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-ride.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-riders.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-riders.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-settings.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-settings.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording-downloade.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording-downloade.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording-saved-to-.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording-saved-to-.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-recording.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-row.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-row.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-steps.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-strava-steps.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-touch-hints.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-touch-hints.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-touch-hold.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-touch-hold.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-flight.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-flight.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-inspect.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-inspect.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-menu.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-unicorn-menu.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-weather.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-weather.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-workout-map.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web-workout-map.jpg) |
| 12:21:36 | [122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web.jpg](122136-web-screenshot-fix-2026-12-05-leela-web-fix-allgpus2-webgpu-web.jpg) |
| 12:27:26 | [122726-perf-2026-12-05-leela-web-web-chromium-webgpu-hills-graph-report.png](122726-perf-2026-12-05-leela-web-web-chromium-webgpu-hills-graph-report.png) |
| 12:42:45 | [124245-perf-2026-12-05-leela-web-web-chromium-webgl2-hills-graph-report.png](124245-perf-2026-12-05-leela-web-web-chromium-webgl2-hills-graph-report.png) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-junction-north-streamed.jpg](132313-streaming-s1-2026-12-05-junction-north-streamed.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-junction-north-whole.jpg](132313-streaming-s1-2026-12-05-junction-north-whole.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-junction-vaduz-streamed.jpg](132313-streaming-s1-2026-12-05-junction-vaduz-streamed.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-junction-vaduz-whole.jpg](132313-streaming-s1-2026-12-05-junction-vaduz-whole.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-wayland-streamed-north.jpg](132313-streaming-s1-2026-12-05-wayland-streamed-north.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-wayland-streamed-tenerife.jpg](132313-streaming-s1-2026-12-05-wayland-streamed-tenerife.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-wayland-streamed-tenerife.mp4](132313-streaming-s1-2026-12-05-wayland-streamed-tenerife.mp4) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-x11-streamed-north.jpg](132313-streaming-s1-2026-12-05-x11-streamed-north.jpg) |
| 13:23:13 | [132313-streaming-s1-2026-12-05-x11-streamed-north.mp4](132313-streaming-s1-2026-12-05-x11-streamed-north.mp4) |
| 13:53:22 | [135322-workshop-fix-2026-12-05-desktop-x11-click-01-workshop-open.png](135322-workshop-fix-2026-12-05-desktop-x11-click-01-workshop-open.png) |
| 13:53:22 | [135322-workshop-fix-2026-12-05-desktop-x11-click-02-after-dressing-click.png](135322-workshop-fix-2026-12-05-desktop-x11-click-02-after-dressing-click.png) |
| 13:53:22 | [135322-workshop-fix-2026-12-05-desktop-x11-click-04-after-go-ride-click.png](135322-workshop-fix-2026-12-05-desktop-x11-click-04-after-go-ride-click.png) |
| 14:09:02 | [140902-2026-12-05-no-sound-smoke-x11.jpg](140902-2026-12-05-no-sound-smoke-x11.jpg) |
| 14:16:14 | [141614-streaming-s1-2026-12-05-web-web-world-first-loading.jpg](141614-streaming-s1-2026-12-05-web-web-world-first-loading.jpg) |
| 14:16:14 | [141614-streaming-s1-2026-12-05-web-web-world-junction-vaduz.jpg](141614-streaming-s1-2026-12-05-web-web-world-junction-vaduz.jpg) |
| 14:16:14 | [141614-streaming-s1-2026-12-05-web-web-world.jpg](141614-streaming-s1-2026-12-05-web-web-world.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-calendar-select.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-calendar-select.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-calendar.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-calendar.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-console.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-console.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-damage-crash.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-damage-crash.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-damage-fresh.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-damage-fresh.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-devices-collapsed.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-devices-collapsed.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-devices-expanded.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-devices-expanded.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-OCW-2026-12-05-14-1-2.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-OCW-2026-12-05-14-1-2.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-OCW-2026-12-05-14-1.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-OCW-2026-12-05-14-1.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-ocw-2026-12-05-14-1.webm](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-downloads-ocw-2026-12-05-14-1.webm) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-gamepad.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-gamepad.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-gps.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-gps.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-delete.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-delete.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-ride-file.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-ride-file.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-ride-map.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-history-ride-map.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-hud.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-hud.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-capture.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-capture.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-junctions.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-junctions.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-swapped.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping-swapped.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-input-mapping.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-join.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-join.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-menu.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-menu.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-pad-camera-after.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-pad-camera-after.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-pad-camera-before.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-pad-camera-before.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-photo-key-preview.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-photo-key-preview.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-photo-preview.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-photo-preview.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-ride.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-ride.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-riders.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-riders.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-settings.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-settings.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording-downloaded.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording-downloaded.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording-saved-to-fol.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording-saved-to-fol.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-recording.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-row.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-row.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-steps.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-strava-steps.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-touch-hints.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-touch-hints.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-touch-hold.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-touch-hold.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-flight.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-flight.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-inspect.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-inspect.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-menu.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-unicorn-menu.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-weather.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-weather.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-workout-map.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web-workout-map.jpg) |
| 14:17:12 | [141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web.jpg](141712-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgpu-web.jpg) |
| 14:20:07 | [142007-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgl2-web-webgl2.jpg](142007-web-screenshot-fix-2026-12-05-marge-web-fix-marge-webgl2-web-webgl2.jpg) |
| 14:20:33 | [142033-web-screenshot-fix-2026-12-05-marge-web-fix-marge-forced-fallback-web.jpg](142033-web-screenshot-fix-2026-12-05-marge-web-fix-marge-forced-fallback-web.jpg) |
| 14:43:16 | [144316-workshop-fix-2026-12-05-desktop-01-workshop-open-wayland.jpg](144316-workshop-fix-2026-12-05-desktop-01-workshop-open-wayland.jpg) |
| 14:43:19 | [144319-workshop-fix-2026-12-05-desktop-02-workshop-open-x11.jpg](144319-workshop-fix-2026-12-05-desktop-02-workshop-open-x11.jpg) |
| 14:43:23 | [144323-workshop-fix-2026-12-05-desktop-03-dressing-room-wayland.jpg](144323-workshop-fix-2026-12-05-desktop-03-dressing-room-wayland.jpg) |
| 18:04:52 | [180452-76ad895e-dirty-shot-wayland-globe-whole.jpg](180452-76ad895e-dirty-shot-wayland-globe-whole.jpg) |
| 18:06:00 | [180600-76ad895e-dirty-shot-wayland-globe-whole.jpg](180600-76ad895e-dirty-shot-wayland-globe-whole.jpg) |
| 18:06:11 | [180611-76ad895e-dirty-shot-wayland-globe-blackforest.jpg](180611-76ad895e-dirty-shot-wayland-globe-blackforest.jpg) |
| 18:06:37 | [180637-76ad895e-dirty-shot-globe-whole.jpg](180637-76ad895e-dirty-shot-globe-whole.jpg) |
| 18:07:04 | [180704-76ad895e-dirty-shot-globe-blackforest.jpg](180704-76ad895e-dirty-shot-globe-blackforest.jpg) |
| 18:08:53 | [180853-76ad895e-dirty-shot-wayland-globe-whole.jpg](180853-76ad895e-dirty-shot-wayland-globe-whole.jpg) |
| 18:09:04 | [180904-76ad895e-dirty-shot-wayland-globe-blackforest.jpg](180904-76ad895e-dirty-shot-wayland-globe-blackforest.jpg) |
| 18:09:40 | [180940-76ad895e-dirty-shot-globe-whole.jpg](180940-76ad895e-dirty-shot-globe-whole.jpg) |
| 18:10:10 | [181010-76ad895e-dirty-shot-globe-blackforest.jpg](181010-76ad895e-dirty-shot-globe-blackforest.jpg) |
| 18:20:54 | [182054-76ad895e-dirty-shot-wayland-globe-perf-ride.jpg](182054-76ad895e-dirty-shot-wayland-globe-perf-ride.jpg) |
| 18:23:12 | [182312-3c2fcbd8-shot-wayland-globe-perf-ride.jpg](182312-3c2fcbd8-shot-wayland-globe-perf-ride.jpg) |
| 18:31:43 | [183143-b59ab212-shot-wayland-regions-dropdown.jpg](183143-b59ab212-shot-wayland-regions-dropdown.jpg) |
| 18:31:58 | [183158-3c2fcbd8-dirty-shot-wayland-globe-perf-ride.jpg](183158-3c2fcbd8-dirty-shot-wayland-globe-perf-ride.jpg) |
| 18:32:02 | [183202-b59ab212-shot-wayland-regions-district.jpg](183202-b59ab212-shot-wayland-regions-district.jpg) |
| 18:32:16 | [183216-3c2fcbd8-dirty-shot-wayland-globe-perf.jpg](183216-3c2fcbd8-dirty-shot-wayland-globe-perf.jpg) |
| 18:32:25 | [183225-b59ab212-shot-wayland-regions-downloading.jpg](183225-b59ab212-shot-wayland-regions-downloading.jpg) |
| 18:32:46 | [183246-b59ab212-shot-wayland-regions-download-page.jpg](183246-b59ab212-shot-wayland-regions-download-page.jpg) |
| 18:35:42 | [183542-b59ab212-shot-regions-district.jpg](183542-b59ab212-shot-regions-district.jpg) |
| 18:37:19 | [183719-b59ab212-shot-regions-downloading.jpg](183719-b59ab212-shot-regions-downloading.jpg) |
| 18:39:34 | [183934-3c2fcbd8-dirty-shot-wayland-globe-perf-ride.jpg](183934-3c2fcbd8-dirty-shot-wayland-globe-perf-ride.jpg) |
| 18:39:52 | [183952-3c2fcbd8-dirty-shot-wayland-globe-perf.jpg](183952-3c2fcbd8-dirty-shot-wayland-globe-perf.jpg) |
| 18:40:43 | [184043-b59ab212-dirty-shot-wayland-regions-dropdown.jpg](184043-b59ab212-dirty-shot-wayland-regions-dropdown.jpg) |
| 18:41:04 | [184104-b59ab212-dirty-shot-wayland-regions-district.jpg](184104-b59ab212-dirty-shot-wayland-regions-district.jpg) |
| 18:42:48 | [184248-b59ab212-dirty-shot-regions-dropdown.jpg](184248-b59ab212-dirty-shot-regions-dropdown.jpg) |
| 18:43:57 | [184357-b59ab212-dirty-shot-regions-district.jpg](184357-b59ab212-dirty-shot-regions-district.jpg) |
| 18:44:34 | [184434-3c2fcbd8-dirty-shot-wayland-globe-whole.jpg](184434-3c2fcbd8-dirty-shot-wayland-globe-whole.jpg) |
| 18:44:46 | [184446-3c2fcbd8-dirty-shot-wayland-globe-blackforest.jpg](184446-3c2fcbd8-dirty-shot-wayland-globe-blackforest.jpg) |
| 18:45:00 | [184500-web-globe-web-globe-blackforest.jpg](184500-web-globe-web-globe-blackforest.jpg) |
| 18:45:00 | [184500-web-globe-web-globe-whole.jpg](184500-web-globe-web-globe-whole.jpg) |
| 18:45:00 | [184500-web-globe-web.jpg](184500-web-globe-web.jpg) |
| 18:45:29 | [184529-3c2fcbd8-dirty-shot-globe-whole.jpg](184529-3c2fcbd8-dirty-shot-globe-whole.jpg) |
| 18:46:00 | [184600-3c2fcbd8-dirty-shot-globe-blackforest.jpg](184600-3c2fcbd8-dirty-shot-globe-blackforest.jpg) |
| 18:46:25 | [184625-3c2fcbd8-dirty-video-wayland-globe-tour.jpg](184625-3c2fcbd8-dirty-video-wayland-globe-tour.jpg) |
| 18:46:25 | [184625-3c2fcbd8-dirty-video-wayland-globe-tour.mp4](184625-3c2fcbd8-dirty-video-wayland-globe-tour.mp4) |
| 18:52:35 | [185235-22e2bcbf-shot-wayland-globe-whole.jpg](185235-22e2bcbf-shot-wayland-globe-whole.jpg) |
| 18:52:47 | [185247-22e2bcbf-shot-wayland-globe-blackforest.jpg](185247-22e2bcbf-shot-wayland-globe-blackforest.jpg) |
| 18:53:26 | [185326-22e2bcbf-shot-globe-whole.jpg](185326-22e2bcbf-shot-globe-whole.jpg) |
| 18:54:00 | [185400-22e2bcbf-shot-globe-blackforest.jpg](185400-22e2bcbf-shot-globe-blackforest.jpg) |
| 18:55:13 | [185513-22e2bcbf-video-wayland-globe-tour.jpg](185513-22e2bcbf-video-wayland-globe-tour.jpg) |
| 18:55:13 | [185513-22e2bcbf-video-wayland-globe-tour.mp4](185513-22e2bcbf-video-wayland-globe-tour.mp4) |
| 18:57:36 | [185736-web-regions-web-regions-district.jpg](185736-web-regions-web-regions-district.jpg) |
| 18:57:36 | [185736-web-regions-web-regions-dropdown.jpg](185736-web-regions-web-regions-dropdown.jpg) |
| 18:57:36 | [185736-web-regions-web-regions-phone.jpg](185736-web-regions-web-regions-phone.jpg) |
| 18:57:36 | [185736-web-regions-web-regions-ready.jpg](185736-web-regions-web-regions-ready.jpg) |
| 18:57:36 | [185736-web-regions-web-regions-regions.jpg](185736-web-regions-web-regions-regions.jpg) |
| 18:57:36 | [185736-web-regions-web-regions-world.jpg](185736-web-regions-web-regions-world.jpg) |
| 19:06:52 | [190652-web-globe-web-globe-blackforest.jpg](190652-web-globe-web-globe-blackforest.jpg) |
| 19:06:52 | [190652-web-globe-web-globe-whole.jpg](190652-web-globe-web-globe-whole.jpg) |
| 19:06:52 | [190652-web-globe-web.jpg](190652-web-globe-web.jpg) |
| 19:07:30 | [190730-web-globe-web-webgl2-globe-tenerife.jpg](190730-web-globe-web-webgl2-globe-tenerife.jpg) |
| 19:07:30 | [190730-web-globe-web-webgl2.jpg](190730-web-globe-web-webgl2.jpg) |
| 20:12:20 | [201220-web-web-world-cached-loading.jpg](201220-web-web-world-cached-loading.jpg) |
| 20:12:20 | [201220-web-web-world-cached.jpg](201220-web-web-world-cached.jpg) |
| 20:12:20 | [201220-web-web-world-first-loading.jpg](201220-web-web-world-first-loading.jpg) |
| 20:12:20 | [201220-web-web-world-teleport.jpg](201220-web-web-world-teleport.jpg) |
| 20:12:20 | [201220-web-web-world.jpg](201220-web-web-world.jpg) |
| 20:57:28 | [205728-stream-http-offline-region-wayland.jpg](205728-stream-http-offline-region-wayland.jpg) |
| 20:57:28 | [205728-stream-http-offline-region-x11.jpg](205728-stream-http-offline-region-x11.jpg) |
| 20:57:28 | [205728-stream-http-offline-region.jpg](205728-stream-http-offline-region.jpg) |
| 20:57:28 | [205728-stream-http-offline-region.mp4](205728-stream-http-offline-region.mp4) |
| 20:57:28 | [205728-stream-http-online-then-cut.jpg](205728-stream-http-online-then-cut.jpg) |
| 21:08:19 | [210819-d5a2771d-dirty-shot-balzers-vertex-rider-legacy.jpg](210819-d5a2771d-dirty-shot-balzers-vertex-rider-legacy.jpg) |
| 21:08:36 | [210836-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-legacy-wayland.jpg](210836-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-legacy-wayland.jpg) |
| 21:09:05 | [210905-d5a2771d-dirty-shot-balzers-vertex-side-legacy.jpg](210905-d5a2771d-dirty-shot-balzers-vertex-side-legacy.jpg) |
| 21:09:17 | [210917-d5a2771d-dirty-shot-wayland-balzers-vertex-side-legacy-wayland.jpg](210917-d5a2771d-dirty-shot-wayland-balzers-vertex-side-legacy-wayland.jpg) |
| 21:09:36 | [210936-d5a2771d-dirty-shot-balzers-vertex-rider-solve.jpg](210936-d5a2771d-dirty-shot-balzers-vertex-rider-solve.jpg) |
| 21:09:48 | [210948-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-solve-wayland.jpg](210948-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-solve-wayland.jpg) |
| 21:10:04 | [211004-d5a2771d-dirty-shot-balzers-vertex-side-solve.jpg](211004-d5a2771d-dirty-shot-balzers-vertex-side-solve.jpg) |
| 21:10:16 | [211016-d5a2771d-dirty-shot-wayland-balzers-vertex-side-solve-wayland.jpg](211016-d5a2771d-dirty-shot-wayland-balzers-vertex-side-solve-wayland.jpg) |
| 21:10:48 | [211048-d5a2771d-dirty-shot-triesen-bergstrasse-rider-legacy.jpg](211048-d5a2771d-dirty-shot-triesen-bergstrasse-rider-legacy.jpg) |
| 21:11:00 | [211100-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-legacy-wayland.jpg](211100-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-legacy-wayland.jpg) |
| 21:11:18 | [211118-d5a2771d-dirty-shot-triesen-bergstrasse-side-legacy.jpg](211118-d5a2771d-dirty-shot-triesen-bergstrasse-side-legacy.jpg) |
| 21:11:30 | [211130-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-legacy-wayland.jpg](211130-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-legacy-wayland.jpg) |
| 21:11:57 | [211157-d5a2771d-dirty-shot-triesen-bergstrasse-rider-solve.jpg](211157-d5a2771d-dirty-shot-triesen-bergstrasse-rider-solve.jpg) |
| 21:12:09 | [211209-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-solve-wayland.jpg](211209-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-solve-wayland.jpg) |
| 21:12:33 | [211233-d5a2771d-dirty-shot-triesen-bergstrasse-side-solve.jpg](211233-d5a2771d-dirty-shot-triesen-bergstrasse-side-solve.jpg) |
| 21:12:46 | [211246-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-solve-wayland.jpg](211246-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-solve-wayland.jpg) |
| 22:15:28 | [221528-d5a2771d-dirty-shot-balzers-vertex-rider-legacy.jpg](221528-d5a2771d-dirty-shot-balzers-vertex-rider-legacy.jpg) |
| 22:15:40 | [221540-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-legacy-wayland.jpg](221540-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-legacy-wayland.jpg) |
| 22:16:09 | [221609-d5a2771d-dirty-shot-balzers-vertex-side-legacy.jpg](221609-d5a2771d-dirty-shot-balzers-vertex-side-legacy.jpg) |
| 22:16:22 | [221622-d5a2771d-dirty-shot-wayland-balzers-vertex-side-legacy-wayland.jpg](221622-d5a2771d-dirty-shot-wayland-balzers-vertex-side-legacy-wayland.jpg) |
| 22:16:50 | [221650-d5a2771d-dirty-shot-balzers-vertex-rider-solve.jpg](221650-d5a2771d-dirty-shot-balzers-vertex-rider-solve.jpg) |
| 22:17:02 | [221702-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-solve-wayland.jpg](221702-d5a2771d-dirty-shot-wayland-balzers-vertex-rider-solve-wayland.jpg) |
| 22:17:23 | [221723-d5a2771d-dirty-shot-balzers-vertex-side-solve.jpg](221723-d5a2771d-dirty-shot-balzers-vertex-side-solve.jpg) |
| 22:17:35 | [221735-d5a2771d-dirty-shot-wayland-balzers-vertex-side-solve-wayland.jpg](221735-d5a2771d-dirty-shot-wayland-balzers-vertex-side-solve-wayland.jpg) |
| 22:18:11 | [221811-d5a2771d-dirty-shot-triesen-bergstrasse-rider-legacy.jpg](221811-d5a2771d-dirty-shot-triesen-bergstrasse-rider-legacy.jpg) |
| 22:18:24 | [221824-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-legacy-wayland.jpg](221824-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-legacy-wayland.jpg) |
| 22:18:51 | [221851-d5a2771d-dirty-shot-triesen-bergstrasse-side-legacy.jpg](221851-d5a2771d-dirty-shot-triesen-bergstrasse-side-legacy.jpg) |
| 22:19:04 | [221904-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-legacy-wayland.jpg](221904-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-legacy-wayland.jpg) |
| 22:19:30 | [221930-d5a2771d-dirty-shot-triesen-bergstrasse-rider-solve.jpg](221930-d5a2771d-dirty-shot-triesen-bergstrasse-rider-solve.jpg) |
| 22:19:42 | [221942-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-solve-wayland.jpg](221942-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-rider-solve-wayland.jpg) |
| 22:19:59 | [221959-d5a2771d-dirty-shot-triesen-bergstrasse-side-solve.jpg](221959-d5a2771d-dirty-shot-triesen-bergstrasse-side-solve.jpg) |
| 22:20:11 | [222011-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-solve-wayland.jpg](222011-d5a2771d-dirty-shot-wayland-triesen-bergstrasse-side-solve-wayland.jpg) |
| 22:20:37 | [222037-d5a2771d-dirty-shot-bf-vertex-52644-rider-legacy.jpg](222037-d5a2771d-dirty-shot-bf-vertex-52644-rider-legacy.jpg) |
| 22:20:48 | [222048-d5a2771d-dirty-shot-wayland-bf-vertex-52644-rider-legacy-wayland.jpg](222048-d5a2771d-dirty-shot-wayland-bf-vertex-52644-rider-legacy-wayland.jpg) |
| 22:21:10 | [222110-d5a2771d-dirty-shot-bf-vertex-52644-side-legacy.jpg](222110-d5a2771d-dirty-shot-bf-vertex-52644-side-legacy.jpg) |
| 22:21:22 | [222122-d5a2771d-dirty-shot-wayland-bf-vertex-52644-side-legacy-wayland.jpg](222122-d5a2771d-dirty-shot-wayland-bf-vertex-52644-side-legacy-wayland.jpg) |
| 22:21:51 | [222151-d5a2771d-dirty-shot-bf-vertex-52644-rider-solve.jpg](222151-d5a2771d-dirty-shot-bf-vertex-52644-rider-solve.jpg) |
| 22:22:02 | [222202-d5a2771d-dirty-shot-wayland-bf-vertex-52644-rider-solve-wayland.jpg](222202-d5a2771d-dirty-shot-wayland-bf-vertex-52644-rider-solve-wayland.jpg) |
| 22:22:21 | [222221-d5a2771d-dirty-shot-bf-vertex-52644-side-solve.jpg](222221-d5a2771d-dirty-shot-bf-vertex-52644-side-solve.jpg) |
| 22:22:33 | [222233-d5a2771d-dirty-shot-wayland-bf-vertex-52644-side-solve-wayland.jpg](222233-d5a2771d-dirty-shot-wayland-bf-vertex-52644-side-solve-wayland.jpg) |
| 22:23:02 | [222302-d5a2771d-dirty-shot-bf-buehl-kink-rider-legacy.jpg](222302-d5a2771d-dirty-shot-bf-buehl-kink-rider-legacy.jpg) |
| 22:23:14 | [222314-d5a2771d-dirty-shot-wayland-bf-buehl-kink-rider-legacy-wayland.jpg](222314-d5a2771d-dirty-shot-wayland-bf-buehl-kink-rider-legacy-wayland.jpg) |
| 22:23:34 | [222334-d5a2771d-dirty-shot-bf-buehl-kink-side-legacy.jpg](222334-d5a2771d-dirty-shot-bf-buehl-kink-side-legacy.jpg) |
| 22:23:46 | [222346-d5a2771d-dirty-shot-wayland-bf-buehl-kink-side-legacy-wayland.jpg](222346-d5a2771d-dirty-shot-wayland-bf-buehl-kink-side-legacy-wayland.jpg) |
| 22:24:21 | [222421-d5a2771d-dirty-shot-bf-buehl-kink-rider-solve.jpg](222421-d5a2771d-dirty-shot-bf-buehl-kink-rider-solve.jpg) |
| 22:24:32 | [222432-d5a2771d-dirty-shot-wayland-bf-buehl-kink-rider-solve-wayland.jpg](222432-d5a2771d-dirty-shot-wayland-bf-buehl-kink-rider-solve-wayland.jpg) |
| 22:24:52 | [222452-d5a2771d-dirty-shot-bf-buehl-kink-side-solve.jpg](222452-d5a2771d-dirty-shot-bf-buehl-kink-side-solve.jpg) |
| 22:25:04 | [222504-d5a2771d-dirty-shot-wayland-bf-buehl-kink-side-solve-wayland.jpg](222504-d5a2771d-dirty-shot-wayland-bf-buehl-kink-side-solve-wayland.jpg) |
| 22:56:51 | [225651-78b724d4-dirty-shot-wayland-regions-world-entry.jpg](225651-78b724d4-dirty-shot-wayland-regions-world-entry.jpg) |
| 22:58:41 | [225841-78b724d4-dirty-shot-wayland-regions-world-download.jpg](225841-78b724d4-dirty-shot-wayland-regions-world-download.jpg) |
| 22:59:05 | [225905-78b724d4-dirty-shot-wayland-regions-dropdown.jpg](225905-78b724d4-dirty-shot-wayland-regions-dropdown.jpg) |
| 22:59:29 | [225929-78b724d4-dirty-shot-wayland-regions-district.jpg](225929-78b724d4-dirty-shot-wayland-regions-district.jpg) |
| 22:59:53 | [225953-78b724d4-dirty-shot-wayland-regions-downloading.jpg](225953-78b724d4-dirty-shot-wayland-regions-downloading.jpg) |
| 23:00:16 | [230016-78b724d4-dirty-shot-wayland-regions-download-page.jpg](230016-78b724d4-dirty-shot-wayland-regions-download-page.jpg) |
| 23:13:09 | [231309-78b724d4-dirty-shot-regions-world-entry.jpg](231309-78b724d4-dirty-shot-regions-world-entry.jpg) |
| 23:14:59 | [231459-78b724d4-dirty-shot-regions-world-download.jpg](231459-78b724d4-dirty-shot-regions-world-download.jpg) |
| 23:17:23 | [231723-78b724d4-dirty-shot-regions-dropdown.jpg](231723-78b724d4-dirty-shot-regions-dropdown.jpg) |
| 23:19:22 | [231922-78b724d4-dirty-shot-regions-downloading.jpg](231922-78b724d4-dirty-shot-regions-downloading.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-district.jpg](233040-web-regions-web-regions-web-regions-district.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-dropdown.jpg](233040-web-regions-web-regions-web-regions-dropdown.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-phone.jpg](233040-web-regions-web-regions-web-regions-phone.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-ready.jpg](233040-web-regions-web-regions-web-regions-ready.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-regions.jpg](233040-web-regions-web-regions-web-regions-regions.jpg) |
| 23:30:40 | [233040-web-regions-web-regions-web-regions-world.jpg](233040-web-regions-web-regions-web-regions-world.jpg) |
| 23:32:13 | [233213-join-before-desktop.jpg](233213-join-before-desktop.jpg) |
