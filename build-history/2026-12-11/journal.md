# OCW build diary – day 31, 2026-12-11

79 commits (29 merges), +22034 / −2530 lines, 763 images, 29 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:06 | `ef306e89` | Weela / leela: the weak charger is fixed; the battery watch stays |
| 00:39 | `50edcf21` | WebXR: the picture goes into the headset through a projection layer, the XRWebGLLayer framebuffer as fallback, and the page checks the headset's own target (spec 14I, v9.10) |
| 01:45 | `20688271` | The page's log is readable inside the headset: a panel in the VR view, held right stick click or the menu; the VR site loads the WebXR build without xr=1 (spec 14I, v9.10) |
| 03:04 | `1aea8819` | WebXR: the VR app profiles itself into the page log – frame times, CPU time per part, GPU time per pass, draw calls and visible meshes by category, switches for parts of the scene and an A/B sweep (spec 14I, v9.11) |
| 03:57 | `f646382b` | Atmospheric fog: the distance fades into blue and the haze glows towards the sun (spec 4.6.4) |
| 05:46 | `1d07dbc0` (merge) | Merge remote-tracking branch 'origin/xr-black-quest3' into webxr-quest-combined |
| 05:47 | `f6336349` (merge) | Merge remote-tracking branch 'origin/vr-profiling' into webxr-quest-combined |
| 05:47 | `a39d7c2e` (merge) | Merge remote-tracking branch 'origin/atmospheric-fog' into webxr-quest-combined |
| 05:47 | `d3a34bc6` (merge) | Merge origin/atmospheric-fog: atmospheric fog included as it is, on by default (spec 4.6.4, v9.11) |
| 06:01 | `9bf8464b` (merge) | Merge origin/junction-heights: touching roads are levelled in the height solve, bounded by the solve without them (spec 4.8.10 W2c, v9.16) |
| 06:01 | `d9c15ada` (merge) | Merge origin/road-hole-td1: a place's mouth row in line with a way split no longer takes the next edge's height (spec 4.8.10 W2c, v9.17) |
| 06:02 | `672a2807` | Junction heights and the road hole fix merged (decision from the chat, 2026-12-11; spec 4.8.10 W2c, v9.16, v9.17) |
| 06:12 | `8e558e03` | Before every merge: before / after pictures, then ask the user whether to merge |
| 07:17 | `ccde6243` | Place diagnostics: pass the lamp's level to the lamp space (the lamp levels of v9.10 came in after the junction heights branched) |
| 07:17 | `b23a6d37` (merge) | Merge origin/main into merge/junction-heights |
| 07:24 | `f5c613a3` | WebXR test: the log panel's made-up lines are written with the panel open, so newer status and profile lines cannot push them out of view |
| 07:33 | `79559606` (merge) | Merge origin/main into merge/atmospheric-fog |
| 07:50 | `64cbf61a` | Very clear weather has no atmospheric fog: only a narrow fade just before the map's end is left (spec 4.6.4, v9.15) |
| 08:25 | `69c3b44c` (merge) | Merge origin/main into merge/junction-heights (atmospheric fog) |
| 09:12 | `9fc0053d` | Map border scenes: the normal flight camera (the first-person horn covered the view) |
| 09:13 | `212215ab` (merge) | Merge origin/main into desktop-profiling (every spec version row kept) |
| 09:37 | `3d540006` (merge) | Merge origin/fog-very-clear into merge/fog-very-clear |
| 11:06 | `b7d2d163` | The frame profile is in every version: the desktop writes the same prof lines as the browser, flat and in PC VR (spec 14I, v9.22) |
| 11:07 | `6b72ffaa` (merge) | Merge remote-tracking branch 'origin/main' into desktop-vr-log |
| 12:01 | `5612dee8` | The log is readable in the headset in PC VR too: the browser's log panel in the desktop app, fed from its own log (spec 14I, v9.23) |
| 12:19 | `7857b59d` | WebXR test: the log panel's made-up lines are written again when a profile report lands right after them |
| 14:35 | `7eda65f3` | Open question 4.7.3 Q7: building a large region in pieces that each fit in a build machine's memory (spec v9.18) |
| 14:36 | `c30cd6a7` | 4.7.3 Q7: point to the parallel branches (wb-memory-cut for the memory savings, bf-pieces for the measured piece build) |
| 14:41 | `6c74fcfd` | Pieces of a large region must join absolutely seamlessly (spec 4.7.3 Q7 requirement) |
| 14:58 | `41c77c4e` | Large regions are built in two passes: one road graph, the ground in pieces (decision 4.7.3 Q7 C, spec 9.19); the border measuring tool seam.rs with unit tests |
| 15:15 | `91872fac` | World builder memory: the DTM parked on disk with a bounded tile cache, raw OSM areas and the DEM freed after their last use (spec 4.7) |
| 15:15 | `19141281` | World builder: jemalloc on Linux, so memory freed by a stage goes back to the OS (spec 4.7) |
| 16:20 | `1f379785` | Rooms in the game server (spec 6.2 Rooms, M4 stage 1): Hello.room (field 14, absent = main), connections bound to their room's game at the first message, an unknown room refused with Reject; --room ID=WORLD[#ROUTE] and --max-rooms, a RoomControl hook in Extras and Observer::rooms; each room its own GameServer with its own connection ids and LiveKit room; /join.json lists rooms[] and answers ?room=ID; join links carry room=; the client names its room in the Hello |
| 16:23 | `457d75dd` | WIP two-pass build (spec 4.7.3 Q7 (C)) |
| 16:23 | `9cd6fed5` (merge) | Merge origin/main into bf-two-pass |
| 16:41 | `8210adba` | Rooms in the apps (spec 6.2 Rooms, M4 stage 2): the browser page's room= (the room's join info, its Hello), the desktop's join link room in every hello, ocw-bot --room; the room id check shared in ocw_protocol::join; spec 6.2 Rooms and a 9.xx row |
| 16:50 | `156440a7` | Large regions build in two passes, stage 1: pieces on one solved road graph join without a seam (spec 4.7.3 Q7 (C), v9.20) |
| 16:57 | `c32ee332` | World builder memory: each OSM extract's areas thinned as it is read, the exact cut after the merge (spec 4.7) |
| 17:05 | `38c0cdcb` (merge) | Merge desktop-vr-log: Quest 3 black-picture fix, in-VR log panel, VR and desktop frame profiling, desktop VR log window |
| 17:07 | `029bde8a` | WebXR test: --measure LABEL, one measured VR ride in the emulated Quest 3 for before / after numbers |
| 18:55 | `484cba5c` | Two-pass build stage 2: the pieces join into exactly the whole package – bus stops, lines, car parks and aerodromes from the roads pass, river ribbon parts off the tiles left out (spec 4.7.3 Q7 (C), v9.21) |
| 18:58 | `0d6d27a5` | Two-pass build, stage 3: the grid cut from a region's roads file and its pieces is the whole region's grid (spec 4.7.3 Q7 (C)) |
| 19:02 | `9a836cfc` | A `headset` quality level for standalone headsets (the `standalone` level renamed and cut further): no shadow maps, 2.4 km view (3 x 3 near tiles), roads simplified beyond 1.1 km, 4 riders; chosen in VR also in place of a flat level such as the start page's quality=low (xrquality= overrides); the flat HUD put away in VR; Enter VR waits for the warm-up ("Preparing the headset view ...") (spec 14I) |
| 19:30 | `c6ccdd57` | Spec 9.24: the headset quality level (14I The headset level), its measured numbers in the emulated Quest 3 |
| 19:47 | `543ad523` | Elite Sterzo Smart steers the bike: the protocol, the steering core and both apps' glue (decision of 2026-12-11; spec 3.4.3, v9.20) |
| 19:50 | `e58be78c` | One Devices menu: trainer, heart rate, steering and ANT+ in one place (decision of 2026-12-11; spec 3.2.1 Devices, v9.20) |
| 20:31 | `02386d20` | Height solve (B3): blocks run on all cores where their footprints do not meet, same bits as the fixed order (spec 4.8.10 B3) |
| 20:31 | `4de1248e` (merge) | Merge origin/main (bf-two-pass, 9.20) into merge/desktop-vr-log; VR rows renumbered again to 9.21-9.27, header 9.27 |
| 20:31 | `cc6ec4d6` (merge) | Merge remote-tracking branch 'origin/main' into wb-memory-cut |
| 20:32 | `a6060633` (merge) | Merge bf-two-pass-c2 |
| 20:32 | `08e22ee3` (merge) | Merge bf-two-pass-c3: the grid cut from a roads file and its pieces (spec 9.22) |
| 20:33 | `777d5430` | World builder roads pass: the DTM parked and the raw OSM areas freed as in package (spec 4.7) |
| 20:49 | `45a52285` | Web devices test: the bridge row is on Devices -> Trainer |
| 20:53 | `b68e8d92` (merge) | Merge origin/sterzo into devices-menu; Devices -> Steering drives the steering plate (spec 3.2.1 Devices, 3.4.3, v9.21) |
| 21:08 | `fa7e9bbe` | Steering page test: borrow the rows before running their line |
| 21:14 | `ac69524f` | Steering page test: the bool setting steps to on |
| 21:15 | `1bc4eaaf` | Steering page: the calibration prompt only in the status line (the row's value wrapped) |
| 21:17 | `ddc58b8b` | Spec 9.22: grid from roads + pieces is 516 of 516 files byte-identical with stage 2 |
| 21:21 | `f8423cf3` | The setting net.server = production or testing picks the server the desktop's defaults name: testing makes default mean the test server ocw-test.newk.it for the ride server and the sign-in together; explicit URLs and flags still win (v9.xx) |
| 21:55 | `f13e0d8c` | Dead ends: realistic turning places planned as a future improvement, forest roads with gravel turning circles and log-storage clearings (decision 2026-12-11; spec 4.8.14, v9.28) |
| 21:56 | `1cda5dc8` (merge) | Merge xr-headset-quality (VR headset level); spec row 9.24 renumbered to 9.28 |
| 21:56 | `26026067` | Platform-independent checks run on the Mac too: fmt, clippy, crate tests, the wasm check and the spec lint go to macos when it is free (user rule, 2026-12-11) |
| 21:56 | `cfa9917f` (merge) | Merge devices-menu (unified Devices menu, Elite Sterzo); spec rows 9.20/9.21 renumbered to 9.29/9.30 |
| 21:57 | `e573f8c7` (merge) | Merge origin/main into merge/vr-devices |
| 22:08 | `c25bf8e8` (merge) | Merge remote-tracking branch 'origin/main' into wb-memory-cut |
| 22:09 | `b608be42` | World builds need less than half the memory, with byte-identical packages: trial-city box 9.13 → 4.00 GB (spec 4.7 Build memory, v9.28) |
| 22:10 | `07d29273` | Dead ends: the log piles are generated and turned into model files (decision 2026-12-11; spec 4.8.14 Q4, v9.29) |
| 22:23 | `1d4bedec` | Dead ends: farm-yard track ends get a gravel turning circle that shrinks to fit, then a hammer, then a fade-out (decision 2026-12-11; spec 4.8.14 Q6, v9.30) |
| 22:25 | `ad5a629a` | Dead ends: fitted turning places at residential dead ends over 60 m, driveway and footpath stubs, once round the circle, forest from OSM or Copernicus 40 % (decision 2026-12-11; spec 4.8.14 Q1-Q3, Q5, v9.31) |
| 22:26 | `7b9cf3d9` (merge) | Merge dead-ends-spec: dead ends as a future improvement in the world build, all questions decided (spec 4.8.14, v9.28-9.31) |
| 22:27 | `d4c3bc43` (merge) | Merge origin/main (dead ends, 9.28-9.31) into merge/vr-devices; VR and devices rows renumbered 9.32-9.34, header 9.34 |
| 22:27 | `45e4285d` (merge) | Merge origin/main (9.31) into merge/two-pass-c2c3: two-pass stages 2 and 3 numbered 9.32 and 9.33 |
| 22:28 | `4e9e845c` | Dead ends end round: a round cap on every dead-end strip end, unpaved tracks fade into the ground over 10 m (dead-end plan step 1, spec 4.8.3 Dead ends, v9.28) |
| 22:39 | `388302b4` | OSM trees on road surfaces get what a town builds round a street tree: pits, kerb build-outs, islands, lifted crowns (decision 2026-12-11; spec 4.6.5, v9.32) |
| 22:40 | `70cd7e2c` (merge) | Merge tree-boundaries-spec: OSM trees on road surfaces get pits, kerb build-outs, islands and lifted crowns (spec 4.6.5, v9.32) |
| 22:40 | `40666885` | App version 0.2.10; deploy-test.sh also builds and installs ocw-studio, world-builder, ocw-bot, ocw-portrait |
| 22:40 | `eeb63d33` (merge) | Merge remote-tracking branch 'origin/main' into version-0.2.10 |
| 23:20 | `d91be1bd` | Dead ends: spread the fade's noise so the track gives way over the whole 10 m |
| 23:27 | `f4b9dfa5` (merge) | Merge origin/main (9.32) into merge/two-pass-c2c3: two-pass stages 2 and 3 numbered 9.33 and 9.34 |

## Builds and build servers

190 build/test runs on the build machines, 93.3 h in total, 24 failed; 1438 server samples; cargo compiled 40609 crates in 28.2 h, 15.1 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 1 | 0.3 | 0.3 | 15 | 0.0 | 0 | 13% |
| Win11Builder | 16 | 14.5 | 9.6 | 6176 | 0.0 | 7 | 99% |
| leela | 61 | 20.7 | 7.4 | 13214 | 2.6 | 6 | 58% |
| macos | 15 | 1.6 | 0.3 | 963 | 0.3 | 0 | 98% |
| marge | 97 | 56.2 | 10.6 | 20241 | 12.3 | 11 | 99% |

Failed runs:

- 02:16 marge: `mkdir -p target/af; make check > target/af/check.log 2>&1; r=$?; echo "make chec` (exit 2, log `build-log/021601-marge-2851556.log`)
- 03:15 marge: `OCW_CAP_GB=16 scripts/build-karlsruhe.sh forest && OCW_CAP_GB=16 scripts/build-k` (exit 1, log `build-log/031513-marge-2967397.log`)
- 05:47 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/054742-Win11Builder-3210942.log`)
- 06:02 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/060221-Win11Builder-3229399.log`)
- 09:31 marge: `cargo test -p ocw-ui profile > ~/ocw-prof-ui.log 2>&1; r=$?; tail -30` (exit 2, log `build-log/093142-marge-3843113.log`)
- 04:03 marge: `OCW_CAP_GB=16 scripts/build-karlsruhe.sh forest && OCW_CAP_GB=16 scripts/build-k` (exit 4, log `build-log/040306-marge-3012549.log`)
- 10:10 marge: `OCW_CAP_GB=13 OCW_NEED_GB=12 OCW_WAIT_S=14400 scripts/build-karlsruhe.sh trial` (exit 143, log `build-log/101059-marge-3934084.log`)
- 10:35 marge: `OCW_CAP_GB=11 OCW_NEED_GB=11 OCW_WAIT_S=7200 OCW_TRIAL_NAME=trial-quarter OCW_TR` (exit 143, log `build-log/103552-marge-3960666.log`)
- 10:45 marge: `OCW_CAP_GB=11 OCW_NEED_GB=9 OCW_WAIT_S=7200 OCW_TRIAL_NAME=trial-city OCW_TRIAL_` (exit 143, log `build-log/104539-marge-4018490.log`)
- 12:01 leela: `make test-web-xr` (exit 2, log `build-log/120123-leela-4194195.log`)
- 14:38 marge: `OCW_CAP_GB=20 OCW_NEED_GB=20 OCW_PIECES=b2 scripts/build-karlsruhe.sh pieces` (exit 143, log `build-log/143808-marge-368294.log`)
- 14:31 marge: `cargo build -q --release -p world-builder && mkdir -p ../wbpar && cp target/rele` (exit 255, log `build-log/143114-marge-355569.log`)
- 14:37 marge: `scripts/world-profile.sh --data ~/src/OCW/data --out test-output/world-profile/w` (exit 255, log `build-log/143734-marge-367462.log`)
- 16:37 leela: `scripts/render-scenes.sh --out test-output/scenes/2026-12-11-163735 --world whol` (exit 1, log `build-log/163735-leela-602030.log`)
- 18:22 leela: `cargo fmt --all --check && cargo clippy -q -p ocw-world -p world-builder --all-t` (exit 101, log `build-log/182219-leela-821131.log`)
- 18:23 leela: `set -e; cargo fmt --all --check && cargo clippy -q -p ocw-world -p world-builder` (exit 1, log `build-log/182341-leela-822642.log`)
- 18:36 leela: `scripts/render-scenes.sh --out test-output/scenes/2026-12-11-183604 --world /hom` (exit 1, log `build-log/183604-leela-835557.log`)
- 18:37 leela: `scripts/render-scenes.sh --out test-output/scenes/2026-12-11-183708 --world /hom` (exit 1, log `build-log/183708-leela-836914.log`)
- 18:12 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/181227-Win11Builder-809243.log`)
- 19:18 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/191849-Win11Builder-939450.log`)
- 18:43 Win11Builder: `cargo test --workspace; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; cargo c` (exit 101, log `build-log/184325-Win11Builder-846742.log`)
- 19:23 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/192331-Win11Builder-944597.log`)
- 19:23 Win11Builder: `cargo test --workspace; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; cargo c` (exit 101, log `build-log/192319-Win11Builder-944209.log`)
- 19:09 marge: `bash shots-devmenu.sh after test-output/devices-menu` (exit 1, log `build-log/190921-marge-901552.log`)

Longest runs:

- 366 min on marge: `OCW_CAP_GB=16 scripts/build-karlsruhe.sh forest && OCW_CAP_GB=16 scripts/build-k`
- 216 min on Win11Builder: `cargo test --workspace`
- 145 min on Win11Builder: `cargo test --workspace`
- 117 min on marge: `make check`
- 110 min on marge: `make check > /tmp/vrprof-check.log 2>&1; c=$?; echo CHECK_EXIT $c; grep -a "^err`

## Token usage

617.2 M tokens in 3,442 model messages (output 2.3 M, cache reads 574.6 M, cache writes 40.3 M, uncached input 8 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 246.6 M | 922 k | 1,412 |
| Planning & spec | 159.6 M | 625 k | 860 |
| Worlds & terrain | 71.6 M | 286 k | 457 |
| UI & menus | 61.7 M | 143 k | 255 |
| Build, release & infra | 53.1 M | 231 k | 302 |
| Art project | 11.4 M | 39 k | 57 |
| Sky, time & weather | 9.9 M | 64 k | 74 |
| Multiplayer & server | 2.2 M | 16 k | 16 |
| Riders & bikes | 624 k | 7 k | 6 |
| Materials & look | 520 k | 1 k | 3 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Unify Devices menu | UI & menus | 56.5 M | 129 k |
| agent: VR headset quality level | Planning & spec | 42.7 M | 117 k |
| agent: Option C stage 1: roads pass | Other | 41.6 M | 141 k |
| agent: Cut world build memory | Worlds & terrain | 40.2 M | 109 k |
| agent: W2c (3): kerbs, sidewalks, islands | Other | 37.6 M | 131 k |
| agent: Sterzo: spec, device, steering core | Planning & spec | 35.3 M | 135 k |
| agent: Plant final step: spec + stage 1 | Planning & spec | 22.5 M | 75 k |
| agent: Two-pass stage: grid over pieces | Other | 21.5 M | 75 k |
| agent: Build touching-roads rules | Build, release & infra | 19.2 M | 134 k |
| agent: Plan: realistic road dead ends | Planning & spec | 18.5 M | 95 k |
| agent: Parallelize road graph stages | Other | 17.2 M | 67 k |
| agent: Dead ends step 1: rounded ends | Other | 15.5 M | 76 k |
| agent: Two-pass stage: bus lines, airfields | Other | 14.9 M | 52 k |
| agent: Atmospheric fog on all platforms | Other | 14.7 M | 47 k |
| agent: Merge two-pass stages 2 and 3 | Other | 12.2 M | 27 k |
| agent: Art project day video 2026-12-10 | Art project | 11.4 M | 39 k |
| agent: Add profiling to desktop app | Other | 10.3 M | 68 k |
| agent: Two-pass run script for Black Forest | Worlds & terrain | 9.9 M | 54 k |
| agent: Build and deploy VR black fix | Build, release & infra | 8.8 M | 30 k |
| agent: Add log window to desktop VR | Planning & spec | 7.7 M | 42 k |
| agent: Fog off in very clear weather | Sky, time & weather | 7.5 M | 52 k |
| agent: Build Karlsruhe map on marge | Build, release & infra | 6.6 M | 19 k |
| agent: Profiling for the VR app | Planning & spec | 6.6 M | 20 k |
| agent: Plan: one final plants-on-road check | Planning & spec | 6.2 M | 45 k |
| agent: Plan tree pits/guards for OSM trees on roads | Worlds & terrain | 6.2 M | 52 k |
| coordination: could some of the waiting builds go to mac? | Build, release & infra | 6.0 M | 6 k |
| agent: Junction heights: final-height pass | Other | 5.7 M | 12 k |
| coordination: leela is back, do your podman test there wi | Other | 5.6 M | 16 k |
| agent: Build Black Forest in pieces | Worlds & terrain | 5.6 M | 32 k |
| agent: Merge junction heights and hole fix | Other | 5.3 M | 19 k |
| coordination: build the map on marge | Build, release & infra | 5.3 M | 20 k |
| agent: Investigate region splitting | Other | 4.9 M | 44 k |
| agent: Log window inside the VR view | Planning & spec | 4.7 M | 5 k |
| coordination: Yeah, what about the world builds? Are we ready to implement the next stages and… | Worlds & terrain | 4.4 M | 14 k |
| agent: Merge VR branch into main | Planning & spec | 3.9 M | 16 k |
| agent: Seam tool + Q7 decision merge | Other | 2.9 M | 14 k |
| coordination: do also relase 0.2.10 on gh and on the test homepage | Other | 2.8 M | 4 k |
| coordination: planning: the ocw-studio needs an "About" menu entry, that shows the versions. I… | UI & menus | 2.6 M | 6 k |
| agent: Plan forest ends, record dead ends in spec | Planning & spec | 2.6 M | 29 k |
| coordination: yes | Other | 2.6 M | 7 k |

## CO2 footprint (estimate)

**≈ 18 kg CO2e (3.7–91)** – about as much as 107 km by car. 46 kWh (14–203). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 41 | 16 | 2.6–87 |
| Build machines and coordinator | 5.7 | 2.0 | 1.1–3.8 |
| **Total** | 46 | 18 | 3.7–91 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Weela | 0.3 busy | 0.026 | 0.009 |
| Win11Builder | 10.3 busy | 1.3 | 0.46 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 10.0 busy | 0.75 | 0.26 |
| macos | 0.8 busy | 0.025 | 0.009 |
| marge | 20.1 busy | 3.0 | 1.0 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 6.0 (0.99–34) |
| Planning & spec | 4.2 (0.75–23) |
| Worlds & terrain | 1.8 (0.30–9.8) |
| Build, release & infra | 1.5 (0.29–7.9) |
| UI & menus | 1.4 (0.21–8.1) |
| Sky, time & weather | 0.36 (0.079–1.7) |
| Art project | 0.33 (0.065–1.7) |
| Multiplayer & server | 0.073 (0.015–0.36) |
| Riders & bikes | 0.025 (0.006–0.11) |
| Materials & look | 0.007 (0.000–0.056) |

## Prompts

74 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 05:45 | build the black picture fix and deploy it to the VR page on ocw-test |
| 05:46 | include all the other VR fixes into the running build. |
| 05:46 | I like the atmospheric fog the way it is now, so include it as is. |
| 05:47 | Yeah, one question regarding the atmospheric fog. Is it always on, or if the weather is really clear or super clear, I think you made a new  |
| 05:49 | Yeah, I think in very clear weather, the atmospheric fog should be almost off or entirely off, because I mean, what's the point in having a  |
| 05:50 | and about what you mentioned about hiding the map borders. I mean, why don't we add the classical fog for that? But I mean, we haven't seen  |
| 05:51 | I assume the VR app on Wheeler is ready and so on. |
| 05:52 | Yeah, well, I think the profiling and having the option to turn on the log would also help for the desktop VR version. In general, the profi |
| 05:54 | By the way, do we keep the junction fix branch? I'm just asking to make sure that the janitor task does not clear that up eventually. Is it  |
| 05:55 | regarding the world updates W2B, W2C, and W4, and so on. Where are we there? What's next steps? What's merged? What's held back? Give me an  |
| 05:58 | I mean, what does the road hole fix exactly do? I remember we were doing some comparison before and after, and it didn't really look convinc |
| 06:00 | Okay, then include the road hole fix, merge it. And also merge the junction heights. |
| 06:01 | So about the touching rule, I think you were doing some counting on how many real junctions we have in all the worlds versus I don't know ho |
| 06:05 | Yeah, I like your 3 proposals. What about the addition of lowering this 1 meter rule to maybe 30 centimeters? So roads that are 30 centimete |
| 06:07 | yes |
| 06:12 | let's record a rule that whenever there is something to merge, you create before and after images and you ask me if I want to merge it or no |
| 09:37 | option a for the map border, merge it |
| 10:17 | leela is back, do your podman test there wi |
| 14:02 | About the forest data, did you initially get the block forest data from the same server, or is it a new server you're trying to query for th |
| 14:03 | Can you do an investigation regarding the map building if we can reduce the memory amount by some optimization? Just do a quick check if you |
| 14:28 | which processes are occupying the most memory on March. I could maybe just stop them and we have more memory available. The road check, you  |
| 14:33 | Okay, so I logged out of all the desktop sessions on March. I hope the memory consumption is better now. Can you check? |
| 14:35 | Okay, can you start building the map with smaller segments that now fit into margin memory? And in parallel, in a second task, can you creat |
| 14:41 | Question 1, what's the road speed you're working on? And question B, no better said a statement. So it is super critical that all the separa |
| 14:43 | Actually, we can then terminate the piece build, right? I mean, what insight do we gain from something we don't use because we're going to d |
| 14:46 | Yeah, go for it. Do option C and also recover and reuse and test and merge the pieces. Border measurement tool. |
| 15:01 | What happened to Marge? |
| 15:09 | So I think Marge went to sleep apparently when I'm not logged into the desktop session. It thinks that it can sleep. So do you have an idea  |
| 15:11 | done, and I think Marge is back, and I also still see the jobs running, so everything should be fine. |
| 16:07 | So what's the status about the VR branch? I hear it's still unmerged. Is this the one with the log and so on? |
| 16:09 | Let's wait until I've tested the VR changes. |
| 16:11 | planning: i bought a elite sterzo smart. do all the required planning steps so i can use it to steer. |
| 16:14 | yeah, the steering should feel as realistic as possible. So I think it would be answer B to your first question. Regarding the second questi |
| 16:50 | So the good news is the XR/VR version on the Oculus 3 in the Hills Ride did work now. It's a bit slow and it stutters, but finally I have an |
| 16:53 | https://ocw-test:44433/ride/xr/?world=europe/spain/tenerife&route=puerto-de-la-cruz-teide&xr=1&gpu=webgl2&quality=low |
| 16:58 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/ce874ed1-ocw-log-2026-12-11-15-56-22.txt" |
| 17:04 | Yes, merge the fix into main and then start an additional agent working on the headset quality with your proposed changes. |
| 17:24 | ernesto@marge:~/tmp/sterzo-probe$ python3 sterzo_probe.py scan    0.004  sterzo_probe scan  python 3.13.5  linux    0.005  scanning 8 s ...  |
| 17:26 | ernesto@marge:~/tmp/sterzo-probe$ python3 sterzo_probe.py run --address ED:D2:BB:61:8B:63    0.004  sterzo_probe run  python 3.13.5  linux   |
| 17:29 | ernesto@marge:~/tmp/sterzo-probe$ python3 sterzo_probe.py run --address ED:D2:BB:61:8B:63    0.006  sterzo_probe run  python 3.13.5  linux   |
| 17:35 | i have an iphone, but there is only the upgrado app from elite. i can check on android. should i upgrade the FW or wait? |
| 17:37 | can you check which FW we have and whats the latest available? which one is needed for mywoosh support? |
| 17:37 | does phone only do the BT sniffing and could the app be run elsewhere or does it have to run on the same device |
| 18:11 | yes |
| 18:21 | i think the sterzo works, here is a log. what about the BT disconnect in the end?  ernesto@marge:~/tmp/sterzo-probe$ python3 sterzo_probe.py |
| 18:23 | whats the license of pycycling? |
| 18:24 | okay, then (a), lets include with a license entry. include unifying the devices (HR, Trainer, Elite Sterzo) under one item in the menu. Deta |
| 18:41 | Yes, record the plan in Spec and start developing. |
| 19:35 | could some of the waiting builds go to mac? |
| 20:27 | regarding the last video, what about the fact, that the road stops all of a sudden? |
| 20:29 | Yes, do some planning for building the dead ends realistically. I mean, you're right. Typically, they have a place to turn the vehicles. The |
| 20:30 | About your 3 suggested steps, yes, merge stages 2 and 3 into main. Then second, start the run script and then the real block forest north bu |
| 20:37 | Yeah, what about the world builds? Are we ready to implement the next stages and steps there? |
| 21:51 | yes, implement the quick fix (step 1). for forest/gravel, plan for the log-storage and turning circles. after that, write it to spec as a fu |
| 21:51 | more details about plant step 2 |
| 21:55 | yes,  merge VT, Devices and Sterzio |
| 21:56 | do platform independent checks also on macos, record this as a rule |
| 22:10 | <!-- attach --> > ravel turning place at  Q4: generate but turn into models |
| 22:10 | Q6: elaborate with a sketch |
| 22:11 | yes, publish the new browser app including the headset level (what is that actually?) and the previosly done headset fixes are included as w |
| 22:13 | whats 3. plant step? elaborate |
| 22:19 | P1: stop with an error, but exclude the trees from OSM P2: If OSM data says there is a tree, place it exactly there. |
| 22:23 | q6: b, but fadeing out is also an option. make a mix, if there is enough space do a full circle, reduce the size until it fits if there is n |
| 22:24 | Regarding the trees in the road: okay if it's an OSM tree, then make some kind of boundary around it. it can be a hole in the road (e.g. wit |
| 22:25 | q1-q5 as you proposed, record in spec |
| 22:26 | yes |
| 22:26 | whats currently running? |
| 22:32 | planning: the ocw-studio needs an "About" menu entry, that shows the versions. I noticed that when planning a route, the moving the view fun |
| 22:36 | I've tried an outdated version 0.2.2. Lets first get an uptodate version. Therefore bump version, build the entire app with all binaries and |
| 22:38 | record the tree boundary proposals |
| 23:03 | is w4 already started? |
| 23:05 | is w2b finished? |
| 23:05 | yes, do w2c3-7 |
| 23:07 | do also relase 0.2.10 on gh and on the test homepage |

## Features

18 spec versions added, 14 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 9.11 | Atmospheric fog merged as it is and on by default | 08:25 `69c3b44c` (merge) | ok at 08:25, 103 suites, 5473 passed, 0 failed (commit) |
| 9.15 | Very clear weather has no atmospheric fog | 09:37 `3d540006` (merge) | ok at 16:13, 19 suites, 1013 passed, 0 failed (commit) |
| 9.16 | Junction heights merged | 06:02 `672a2807` | – |
| 9.17 | Road hole fix merged | 06:02 `672a2807` | – |
| 9.18 | Open question 4.7.3 Q7 | 14:35 `7eda65f3` | – |
| 9.19 | Large regions are built in two passes | 14:58 `41c77c4e` | – |
| 9.20 | Two-pass build, stage 1 built | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.21 | WebXR on the Quest 3 | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.22 | Atmospheric fog recorded as a feature of its own | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.23 | The page's log is readable inside the headset | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.24 | WebXR: the picture goes into the headset through a WebXR Layers projection layer where th… | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.25 | The VR app profiles itself into the page log | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.26 | The frame profile is in every version | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.27 | The log is readable in the headset in PC VR too | 20:31 `4de1248e` (merge) | ok at 20:31, 103 suites, 5523 passed, 0 failed (commit) |
| 9.28 | Dead ends | 22:27 `d4c3bc43` (merge) | – |
| 9.29 | Dead ends | 22:27 `d4c3bc43` (merge) | – |
| 9.30 | Dead ends | 22:27 `d4c3bc43` (merge) | – |
| 9.31 | Dead ends | 22:27 `d4c3bc43` (merge) | – |

## Agent jobs

43 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| merge-lamp-levels | merge/la | 00:05 | 00:05 | merged |  | `d5e5d336` |
| art-day-2026-12-10 | art-day | 00:12 | 01:12 | reported |  |  |
| xr-black-quest3 | xr-black | 00:39 | 00:39 | reported |  |  |
| vr-log-window | webxr-qu | 01:45 | 01:45 | reported |  |  |
| vr-profiling | vr-profi | 03:04 | 03:04 | reported |  |  |
| VR profiling | a43c478f | 03:05 | 03:05 | reported |  |  |
| agent-a74347982e72f333e | junction | 03:07 | 09:20 | merged |  | `69c3b44c` |
| junction heights v2 | a7434798 | 03:07 | 03:07 | reported |  |  |
| atmospheric-fog | atmosphe | 03:57 | 07:41 | merged |  | `79559606` |
| deploy VR black picture fix | deploy-x | 05:45 |  | started |  |  |
| merge atmospheric fog | a7376e3d | 05:47 |  | started |  |  |
| fog off in very clear weather | fog-very | 05:49 |  | started |  |  |
| merge junction heights and road hole | merge-jh | 06:01 |  | started |  |  |
| touching roads rule | touching | 06:07 |  | started |  |  |
| deploy-xr-black | ace55c47 | 09:01 | 09:01 | reported |  |  |
| desktop-profiling | af0ae8f7 | 09:10 | 11:07 | reported |  |  |
| fog-very-clear | a9c59344 | 09:13 | 09:13 | reported |  |  |
| merge-fog-very-clear | a92f5b62 | 09:37 | 11:03 | merged |  |  |
| merge-jh | a6c36480 | 09:37 | 09:37 | reported |  |  |
| touching-rule | a5843984 | 10:29 | 10:29 | reported |  |  |
| desktop-vr-log | abaabb07 | 11:07 | 12:38 | reported |  |  |
| karlsruhe-k1 | bf-karls | 12:20 | 12:20 | reported |  |  |
| bf-karlsruhe-k1 | a30e7c6c | 12:20 | 12:20 | reported |  |  |
| wb-parallel-roads | pending | 14:29 |  | started |  |  |
| wb-split-regions | a18a9bd7 | 14:37 | 14:37 | reported |  |  |
| bf-pieces | a978ec60 | 14:44 | 14:44 | abandoned |  |  |
| seam-tool-merge | abeadc79 | 16:20 | 16:20 | merged |  |  |
| bf-two-pass-c1 | a79fdc2d | 17:39 | 17:39 | reported |  |  |
| two-pass grid over pieces (Q7 C stage 3) | bf-two-p | 18:12 | 20:24 | reported |  |  |
| merge-bf-two-pass | ad64601d | 20:02 | 20:02 | merged |  |  |
| c2-bus-aero | aa958299 | 20:03 | 20:03 | reported |  |  |
| c3-grid-pieces | a5108a48 | 20:24 | 20:24 | reported |  |  |
| plants-check-plan | a7908f9a | 20:38 | 20:38 | reported |  |  |
| xr-headset-quality | a1ddec43 | 20:42 | 20:42 | reported |  |  |
| sterzo | a1ae3245 | 20:49 | 20:49 | reported |  |  |
| dead-ends-plan | acea011c | 21:44 | 21:44 | reported |  |  |
| devices-menu | a786d9d2 | 21:48 | 21:48 | reported |  |  |
| merge-desktop-vr-log | a8dcab5d | 21:52 | 21:52 | merged |  |  |
| dead-ends-forest-spec | acd0f019 | 21:55 | 22:26 | merged |  |  |
| tree-pits-plan | a6b9776d | 22:34 | 22:34 | reported |  |  |
| tree-boundaries-spec | aa5e96b1 | 22:40 | 22:40 | merged |  |  |
| wb-memory-cut | ae604289 | 23:31 | 23:31 | reported |  |  |
| merge-two-pass-c2c3 | a8ac908f | 23:43 | 23:43 | merged |  |  |

## Incidents

86 collected (disk-full 3, janitor-delete 49, machine-offline 13, machine-online 12, runs-failed 1, unit-failed 8), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:00 | disk-full | marge | disk home on marge at 91 % |
| 00:04 | janitor-delete | marge | janitor delete OCW-merge-lamp-levels/target (51.3 GB) |
| 00:05 | janitor-delete | Win11Builder | janitor delete OCW-merge-lamp-levels/target (20.8 GB) |
| 00:05 | janitor-delete | marge | janitor delete OCW-lamp-levels/target (61.7 GB) |
| 01:35 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 01:44 | disk-full | marge | disk home on marge at 90 % |
| 02:31 | janitor-delete | marge | janitor alert  (0.0 GB) |
| 03:14 | machine-offline | Weela | Weela unreachable (timeout) |
| 03:16 | janitor-delete | marge | janitor delete OCW-atmospheric-fog/target (69.8 GB) |
| 03:30 | janitor-delete | marge | janitor alert  (0.0 GB) |
| 03:45 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:48 | machine-online | Win11Builder | Win11Builder back online |
| 03:58 | janitor-delete | marge | janitor delete OCW-vr-log-window/target (62.1 GB) |
| 03:58 | janitor-delete | marge | janitor delete OCW-jh-v2/target (62.9 GB) |
| 04:31 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:41 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:51 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 06:32 | janitor-delete | marge | janitor alert  (0.0 GB) |
| 07:32 | janitor-delete | marge | janitor alert  (0.0 GB) |
| 07:34 | machine-offline | macos | macos unreachable (timeout) |
| 07:36 | janitor-delete | marge | janitor delete OCW-atmospheric-fog/target (15.8 GB) |
| 07:36 | janitor-delete | marge | janitor delete OCW-merge-atmospheric-fog/target (51.3 GB) |
| 07:38 | janitor-delete | Win11Builder | janitor delete OCW-merge-atmospheric-fog/target (20.8 GB) |
| 07:42 | janitor-delete | marge | janitor delete OCW-xr-black-quest3/target (54.8 GB) |
| 07:42 | janitor-delete | marge | janitor delete OCW-vr-profiling/target (70.6 GB) |
| 07:42 | janitor-delete | marge | janitor delete OCW-touch-vs-junction/target (61.2 GB) |
| 07:51 | machine-online | macos | macos back online |
| 09:14 | janitor-delete | marge | janitor delete OCW-junction-heights/target (61.2 GB) |
| 09:14 | janitor-delete | marge | janitor delete OCW-road-hole-td1/target (67.1 GB) |
| 09:14 | janitor-delete | marge | janitor delete OCW-merge-junction-heights/target (65.1 GB) |
| 09:15 | janitor-delete | Win11Builder | janitor delete OCW-merge-junction-heights/target (21.7 GB) |
| 09:56 | machine-online | leela | leela back online |
| 09:56 | janitor-delete | leela | janitor delete OCW-merge-ocw-home/target (35.6 GB) |
| 09:56 | janitor-delete | leela | janitor delete OCW-webxr-black/target (56.3 GB) |
| 10:12 | machine-offline | leela | leela unreachable (no route to host) |
| 10:16 | machine-online | leela | leela back online |
| 11:02 | janitor-delete | marge | janitor delete OCW-fog-very-clear/target (59.3 GB) |
| 11:02 | janitor-delete | marge | janitor delete OCW-merge-fog-very-clear/target (51.4 GB) |
| 11:03 | janitor-delete | Win11Builder | janitor delete OCW-merge-fog-very-clear/target (20.8 GB) |
| 14:49 | machine-offline | marge | marge unreachable (no route to host) |
| 15:09 | machine-online | marge | marge back online |
| 16:20 | janitor-delete | leela | janitor delete OCW-merge-seam-tool-q7/target (60.0 GB) |
| 17:37 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:41 | machine-online | Win11Builder | Win11Builder back online |
| 17:42 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:44 | machine-online | Win11Builder | Win11Builder back online |
| 17:45 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:47 | machine-online | Win11Builder | Win11Builder back online |
| 18:15 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 18:16 | machine-online | Win11Builder | Win11Builder back online |
| 19:09 | runs-failed | Win11Builder, leela, marge | 24 failed remote.sh runs (Win11Builder 7, leela 6, marge 11) |
| 19:22 | janitor-delete | leela | janitor delete OCW/target (0.4 GB) |
| 20:00 | janitor-delete | leela | janitor delete OCW-merge-bf-two-pass/target (51.5 GB) |
| 20:01 | janitor-delete | Win11Builder | janitor delete OCW-merge-bf-two-pass/target (20.9 GB) |
| 20:02 | janitor-delete | leela | janitor delete OCW-bf-two-pass/target (69.1 GB) |
| 20:02 | machine-offline | macos | macos unreachable (no route to host) |
| 20:13 | machine-online | macos | macos back online |
| 21:03 | janitor-delete | marge | janitor delete OCW/target (3.5 GB) |
| 21:10 | unit-failed | deb | ocw-art-gather.service failed (timeout) |

## Media

| Time | File |
|---|---|
| 00:37:40 | [003740-atmospheric-fog-r1-af-teide-west-noon-before.jpg](003740-atmospheric-fog-r1-af-teide-west-noon-before.jpg) |
| 00:38:05 | [003805-atmospheric-fog-r1-af-teide-west-noon-after.jpg](003805-atmospheric-fog-r1-af-teide-west-noon-after.jpg) |
| 00:38:29 | [003829-atmospheric-fog-r1-af-teide-west-sunset-before.jpg](003829-atmospheric-fog-r1-af-teide-west-sunset-before.jpg) |
| 00:38:55 | [003855-atmospheric-fog-r1-af-teide-west-sunset-after.jpg](003855-atmospheric-fog-r1-af-teide-west-sunset-after.jpg) |
| 00:39:25 | [003925-atmospheric-fog-r1-af-feldberg-south-noon-before.jpg](003925-atmospheric-fog-r1-af-feldberg-south-noon-before.jpg) |
| 00:39:56 | [003956-atmospheric-fog-r1-af-feldberg-south-noon-after.jpg](003956-atmospheric-fog-r1-af-feldberg-south-noon-after.jpg) |
| 00:40:27 | [004027-atmospheric-fog-r1-af-feldberg-evening-towards-sun-before.jpg](004027-atmospheric-fog-r1-af-feldberg-evening-towards-sun-before.jpg) |
| 00:40:57 | [004057-atmospheric-fog-r1-af-feldberg-evening-towards-sun-after.jpg](004057-atmospheric-fog-r1-af-feldberg-evening-towards-sun-after.jpg) |
| 00:41:26 | [004126-atmospheric-fog-r1-af-feldberg-evening-away-from-sun-before.jpg](004126-atmospheric-fog-r1-af-feldberg-evening-away-from-sun-before.jpg) |
| 00:41:57 | [004157-atmospheric-fog-r1-af-feldberg-evening-away-from-sun-after.jpg](004157-atmospheric-fog-r1-af-feldberg-evening-away-from-sun-after.jpg) |
| 00:42:14 | [004214-atmospheric-fog-r1-af-andorra-envalira-ride-before.jpg](004214-atmospheric-fog-r1-af-andorra-envalira-ride-before.jpg) |
| 00:42:31 | [004231-atmospheric-fog-r1-af-andorra-envalira-ride-after.jpg](004231-atmospheric-fog-r1-af-andorra-envalira-ride-after.jpg) |
| 00:43:02 | [004302-atmospheric-fog-r1-af-teide-road-noon-before.jpg](004302-atmospheric-fog-r1-af-teide-road-noon-before.jpg) |
| 00:43:32 | [004332-atmospheric-fog-r1-af-teide-road-noon-after.jpg](004332-atmospheric-fog-r1-af-teide-road-noon-after.jpg) |
| 00:43:49 | [004349-atmospheric-fog-r1-af-malbun-evening-ride-before.jpg](004349-atmospheric-fog-r1-af-malbun-evening-ride-before.jpg) |
| 00:44:06 | [004406-atmospheric-fog-r1-af-malbun-evening-ride-after.jpg](004406-atmospheric-fog-r1-af-malbun-evening-ride-after.jpg) |
| 00:44:28 | [004428-atmospheric-fog-r1-af-schauinsland-rain-before.jpg](004428-atmospheric-fog-r1-af-schauinsland-rain-before.jpg) |
| 00:44:48 | [004448-atmospheric-fog-r1-af-schauinsland-rain-after.jpg](004448-atmospheric-fog-r1-af-schauinsland-rain-after.jpg) |
| 00:45:16 | [004516-atmospheric-fog-r1-af-feldberg-rain-far-before.jpg](004516-atmospheric-fog-r1-af-feldberg-rain-far-before.jpg) |
| 00:45:45 | [004545-atmospheric-fog-r1-af-feldberg-rain-far-after.jpg](004545-atmospheric-fog-r1-af-feldberg-rain-far-after.jpg) |
| 00:46:15 | [004615-atmospheric-fog-r1-af-feldberg-night-before.jpg](004615-atmospheric-fog-r1-af-feldberg-night-before.jpg) |
| 00:46:42 | [004642-atmospheric-fog-r1-af-feldberg-night-after.jpg](004642-atmospheric-fog-r1-af-feldberg-night-after.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-after.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-after.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg) |
| 00:53:47 | [005347-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg](005347-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg) |
| 01:15:21 | [011521-atmospheric-fog-r2-af-teide-west-noon-before.jpg](011521-atmospheric-fog-r2-af-teide-west-noon-before.jpg) |
| 01:15:47 | [011547-atmospheric-fog-r2-af-teide-west-noon-after.jpg](011547-atmospheric-fog-r2-af-teide-west-noon-after.jpg) |
| 01:16:12 | [011612-atmospheric-fog-r2-af-teide-west-sunset-before.jpg](011612-atmospheric-fog-r2-af-teide-west-sunset-before.jpg) |
| 01:16:37 | [011637-atmospheric-fog-r2-af-teide-west-sunset-after.jpg](011637-atmospheric-fog-r2-af-teide-west-sunset-after.jpg) |
| 01:17:08 | [011708-atmospheric-fog-r2-af-feldberg-south-noon-before.jpg](011708-atmospheric-fog-r2-af-feldberg-south-noon-before.jpg) |
| 01:17:39 | [011739-atmospheric-fog-r2-af-feldberg-south-noon-after.jpg](011739-atmospheric-fog-r2-af-feldberg-south-noon-after.jpg) |
| 01:18:07 | [011807-atmospheric-fog-r2-af-feldberg-evening-towards-sun-before.jpg](011807-atmospheric-fog-r2-af-feldberg-evening-towards-sun-before.jpg) |
| 01:18:36 | [011836-atmospheric-fog-r2-af-feldberg-evening-towards-sun-after.jpg](011836-atmospheric-fog-r2-af-feldberg-evening-towards-sun-after.jpg) |
| 01:19:06 | [011906-atmospheric-fog-r2-af-feldberg-evening-away-from-sun-before.jpg](011906-atmospheric-fog-r2-af-feldberg-evening-away-from-sun-before.jpg) |
| 01:19:35 | [011935-atmospheric-fog-r2-af-feldberg-evening-away-from-sun-after.jpg](011935-atmospheric-fog-r2-af-feldberg-evening-away-from-sun-after.jpg) |
| 01:19:50 | [011950-atmospheric-fog-r2-af-andorra-envalira-ride-before.jpg](011950-atmospheric-fog-r2-af-andorra-envalira-ride-before.jpg) |
| 01:19:52 | [011952-atmospheric-fog-r2-af-andorra-envalira-ride-before.mp4](011952-atmospheric-fog-r2-af-andorra-envalira-ride-before.mp4) |
| 01:20:07 | [012007-atmospheric-fog-r2-af-andorra-envalira-ride-after.jpg](012007-atmospheric-fog-r2-af-andorra-envalira-ride-after.jpg) |
| 01:20:09 | [012009-atmospheric-fog-r2-af-andorra-envalira-ride-after.mp4](012009-atmospheric-fog-r2-af-andorra-envalira-ride-after.mp4) |
| 01:20:41 | [012041-atmospheric-fog-r2-af-teide-road-noon-before.jpg](012041-atmospheric-fog-r2-af-teide-road-noon-before.jpg) |
| 01:20:43 | [012043-atmospheric-fog-r2-af-teide-road-noon-before.mp4](012043-atmospheric-fog-r2-af-teide-road-noon-before.mp4) |
| 01:21:15 | [012115-atmospheric-fog-r2-af-teide-road-noon-after.jpg](012115-atmospheric-fog-r2-af-teide-road-noon-after.jpg) |
| 01:21:17 | [012117-atmospheric-fog-r2-af-teide-road-noon-after.mp4](012117-atmospheric-fog-r2-af-teide-road-noon-after.mp4) |
| 01:21:32 | [012132-atmospheric-fog-r2-af-malbun-evening-ride-before.jpg](012132-atmospheric-fog-r2-af-malbun-evening-ride-before.jpg) |
| 01:21:34 | [012134-atmospheric-fog-r2-af-malbun-evening-ride-before.mp4](012134-atmospheric-fog-r2-af-malbun-evening-ride-before.mp4) |
| 01:21:42 | [012142-atmospheric-fog-r2-af-malbun-evening-ride-after.jpg](012142-atmospheric-fog-r2-af-malbun-evening-ride-after.jpg) |
| 01:21:43 | [012143-atmospheric-fog-r2-af-malbun-evening-ride-after.mp4](012143-atmospheric-fog-r2-af-malbun-evening-ride-after.mp4) |
| 01:21:54 | [012154-atmospheric-fog-r2-af-schauinsland-rain-before.jpg](012154-atmospheric-fog-r2-af-schauinsland-rain-before.jpg) |
| 01:21:55 | [012155-atmospheric-fog-r2-af-schauinsland-rain-before.mp4](012155-atmospheric-fog-r2-af-schauinsland-rain-before.mp4) |
| 01:22:10 | [012210-atmospheric-fog-r2-af-schauinsland-rain-after.jpg](012210-atmospheric-fog-r2-af-schauinsland-rain-after.jpg) |
| 01:22:11 | [012211-atmospheric-fog-r2-af-schauinsland-rain-after.mp4](012211-atmospheric-fog-r2-af-schauinsland-rain-after.mp4) |
| 01:22:39 | [012239-atmospheric-fog-r2-af-feldberg-rain-far-before.jpg](012239-atmospheric-fog-r2-af-feldberg-rain-far-before.jpg) |
| 01:23:09 | [012309-atmospheric-fog-r2-af-feldberg-rain-far-after.jpg](012309-atmospheric-fog-r2-af-feldberg-rain-far-after.jpg) |
| 01:23:38 | [012338-atmospheric-fog-r2-af-feldberg-night-before.jpg](012338-atmospheric-fog-r2-af-feldberg-night-before.jpg) |
| 01:24:06 | [012406-atmospheric-fog-r2-af-feldberg-night-after.jpg](012406-atmospheric-fog-r2-af-feldberg-night-after.jpg) |
| 01:24:18 | [012418-atmospheric-fog-r2-af-vr-andorra-envalira-before.jpg](012418-atmospheric-fog-r2-af-vr-andorra-envalira-before.jpg) |
| 01:24:19 | [012419-atmospheric-fog-r2-af-vr-andorra-envalira-before.mp4](012419-atmospheric-fog-r2-af-vr-andorra-envalira-before.mp4) |
| 01:24:33 | [012433-atmospheric-fog-r2-af-vr-andorra-envalira-after.jpg](012433-atmospheric-fog-r2-af-vr-andorra-envalira-after.jpg) |
| 01:24:34 | [012434-atmospheric-fog-r2-af-vr-andorra-envalira-after.mp4](012434-atmospheric-fog-r2-af-vr-andorra-envalira-after.mp4) |
| 01:25:04 | [012504-atmospheric-fog-r2-af-vr-teide-road-before.jpg](012504-atmospheric-fog-r2-af-vr-teide-road-before.jpg) |
| 01:25:06 | [012506-atmospheric-fog-r2-af-vr-teide-road-before.mp4](012506-atmospheric-fog-r2-af-vr-teide-road-before.mp4) |
| 01:25:40 | [012540-atmospheric-fog-r2-af-vr-teide-road-after.jpg](012540-atmospheric-fog-r2-af-vr-teide-road-after.jpg) |
| 01:25:40 | [012540-atmospheric-fog-r2-af-vr-teide-road-after.mp4](012540-atmospheric-fog-r2-af-vr-teide-road-after.mp4) |
| 01:26:09 | [012609-atmospheric-fog-r2-af-vr-feldberg-evening-before.jpg](012609-atmospheric-fog-r2-af-vr-feldberg-evening-before.jpg) |
| 01:26:37 | [012637-atmospheric-fog-r2-af-vr-feldberg-evening-after.jpg](012637-atmospheric-fog-r2-af-vr-feldberg-evening-after.jpg) |
| 01:27:48 | [012748-atmospheric-fog-r3-af-vr-teide-sunset-before.jpg](012748-atmospheric-fog-r3-af-vr-teide-sunset-before.jpg) |
| 01:27:50 | [012750-atmospheric-fog-r3-af-vr-teide-sunset-before.mp4](012750-atmospheric-fog-r3-af-vr-teide-sunset-before.mp4) |
| 01:28:10 | [012810-atmospheric-fog-r3-af-vr-teide-sunset-after.jpg](012810-atmospheric-fog-r3-af-vr-teide-sunset-after.jpg) |
| 01:28:11 | [012811-atmospheric-fog-r3-af-vr-teide-sunset-after.mp4](012811-atmospheric-fog-r3-af-vr-teide-sunset-after.mp4) |
| 01:55:45 | [015545-atmospheric-fog-web-web-webgl2-rhine-valley-noon-before.png](015545-atmospheric-fog-web-web-webgl2-rhine-valley-noon-before.png) |
| 01:56:00 | [015600-atmospheric-fog-web-web-webgl2-rhine-valley-noon-after.png](015600-atmospheric-fog-web-web-webgl2-rhine-valley-noon-after.png) |
| 01:56:40 | [015640-atmospheric-fog-web-web-webgl2-rhine-valley-evening-before.png](015640-atmospheric-fog-web-web-webgl2-rhine-valley-evening-before.png) |
| 01:56:54 | [015654-atmospheric-fog-web-web-webgl2-rhine-valley-evening-after.png](015654-atmospheric-fog-web-web-webgl2-rhine-valley-evening-after.png) |
| 02:04:44 | [020444-junction-heights-v2-lA-eye-compare.jpg](020444-junction-heights-v2-lA-eye-compare.jpg) |
| 02:04:44 | [020444-junction-heights-v2-lA-eye-jh2.jpg](020444-junction-heights-v2-lA-eye-jh2.jpg) |
| 02:04:44 | [020444-junction-heights-v2-lA-eye-v1v2.jpg](020444-junction-heights-v2-lA-eye-v1v2.jpg) |
| 02:04:44 | [020444-junction-heights-v2-lA-top-compare.jpg](020444-junction-heights-v2-lA-top-compare.jpg) |
| 02:04:44 | [020444-junction-heights-v2-lA-top-jh2.jpg](020444-junction-heights-v2-lA-top-jh2.jpg) |
| 02:04:44 | [020444-junction-heights-v2-lA-top-v1v2.jpg](020444-junction-heights-v2-lA-top-v1v2.jpg) |
| 02:04:44 | [020444-junction-heights-v2-tA-top-compare.jpg](020444-junction-heights-v2-tA-top-compare.jpg) |
| 02:04:44 | [020444-junction-heights-v2-tA-top-jh2.jpg](020444-junction-heights-v2-tA-top-jh2.jpg) |
| 02:04:44 | [020444-junction-heights-v2-tA-top-v1v2.jpg](020444-junction-heights-v2-tA-top-v1v2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tA-eye-compare.jpg](020445-junction-heights-v2-tA-eye-compare.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tA-eye-jh2.jpg](020445-junction-heights-v2-tA-eye-jh2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tA-eye-v1v2.jpg](020445-junction-heights-v2-tA-eye-v1v2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-eye-compare.jpg](020445-junction-heights-v2-tC-eye-compare.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-eye-jh2.jpg](020445-junction-heights-v2-tC-eye-jh2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-eye-v1v2.jpg](020445-junction-heights-v2-tC-eye-v1v2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-top-compare.jpg](020445-junction-heights-v2-tC-top-compare.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-top-jh2.jpg](020445-junction-heights-v2-tC-top-jh2.jpg) |
| 02:04:45 | [020445-junction-heights-v2-tC-top-v1v2.jpg](020445-junction-heights-v2-tC-top-v1v2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-eye-compare.jpg](020446-junction-heights-v2-tD-eye-compare.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-eye-jh2.jpg](020446-junction-heights-v2-tD-eye-jh2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-eye-v1v2.jpg](020446-junction-heights-v2-tD-eye-v1v2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-top-compare.jpg](020446-junction-heights-v2-tD-top-compare.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-top-jh2.jpg](020446-junction-heights-v2-tD-top-jh2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tD-top-v1v2.jpg](020446-junction-heights-v2-tD-top-v1v2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tF-top-compare.jpg](020446-junction-heights-v2-tF-top-compare.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tF-top-jh2.jpg](020446-junction-heights-v2-tF-top-jh2.jpg) |
| 02:04:46 | [020446-junction-heights-v2-tF-top-v1v2.jpg](020446-junction-heights-v2-tF-top-v1v2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-eye-compare.jpg](020447-junction-heights-v2-t2359-eye-compare.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-eye-jh2.jpg](020447-junction-heights-v2-t2359-eye-jh2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-eye-v1v2.jpg](020447-junction-heights-v2-t2359-eye-v1v2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-top-compare.jpg](020447-junction-heights-v2-t2359-top-compare.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-top-jh2.jpg](020447-junction-heights-v2-t2359-top-jh2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-t2359-top-v1v2.jpg](020447-junction-heights-v2-t2359-top-v1v2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-tF-eye-compare.jpg](020447-junction-heights-v2-tF-eye-compare.jpg) |
| 02:04:47 | [020447-junction-heights-v2-tF-eye-jh2.jpg](020447-junction-heights-v2-tF-eye-jh2.jpg) |
| 02:04:47 | [020447-junction-heights-v2-tF-eye-v1v2.jpg](020447-junction-heights-v2-tF-eye-v1v2.jpg) |
| 02:05:25 | [020525-atmospheric-fog-15-webgl2-liechtenstein-noon-before.png](020525-atmospheric-fog-15-webgl2-liechtenstein-noon-before.png) |
| 02:05:40 | [020540-atmospheric-fog-15-webgl2-liechtenstein-noon-after.png](020540-atmospheric-fog-15-webgl2-liechtenstein-noon-after.png) |
| 02:06:20 | [020620-atmospheric-fog-16-webgl2-liechtenstein-evening-before.png](020620-atmospheric-fog-16-webgl2-liechtenstein-evening-before.png) |
| 02:06:35 | [020635-atmospheric-fog-16-webgl2-liechtenstein-evening-after.png](020635-atmospheric-fog-16-webgl2-liechtenstein-evening-after.png) |
| 02:07:15 | [020715-atmospheric-fog-01-desktop-feldberg-noon-compare.jpg](020715-atmospheric-fog-01-desktop-feldberg-noon-compare.jpg) |
| 02:07:15 | [020715-atmospheric-fog-02-desktop-feldberg-evening-into-sun-compare.jpg](020715-atmospheric-fog-02-desktop-feldberg-evening-into-sun-compare.jpg) |
| 02:07:15 | [020715-atmospheric-fog-03-desktop-feldberg-evening-away-compare.jpg](020715-atmospheric-fog-03-desktop-feldberg-evening-away-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-04-desktop-teide-noon-compare.jpg](020716-atmospheric-fog-04-desktop-teide-noon-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-05-desktop-teide-sunset-compare.jpg](020716-atmospheric-fog-05-desktop-teide-sunset-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-06-desktop-andorra-ride-compare.jpg](020716-atmospheric-fog-06-desktop-andorra-ride-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-07-desktop-liechtenstein-ride-compare.jpg](020716-atmospheric-fog-07-desktop-liechtenstein-ride-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-08-desktop-teide-road-compare.jpg](020716-atmospheric-fog-08-desktop-teide-road-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-09-desktop-rain-ride-compare.jpg](020716-atmospheric-fog-09-desktop-rain-ride-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-10-desktop-rain-from-above-compare.jpg](020716-atmospheric-fog-10-desktop-rain-from-above-compare.jpg) |
| 02:07:16 | [020716-atmospheric-fog-11-desktop-night-compare.jpg](020716-atmospheric-fog-11-desktop-night-compare.jpg) |
| 02:07:17 | [020717-atmospheric-fog-12-vr-andorra-compare.jpg](020717-atmospheric-fog-12-vr-andorra-compare.jpg) |
| 02:07:17 | [020717-atmospheric-fog-13-vr-teide-road-compare.jpg](020717-atmospheric-fog-13-vr-teide-road-compare.jpg) |
| 02:07:17 | [020717-atmospheric-fog-14-vr-teide-evening-compare.jpg](020717-atmospheric-fog-14-vr-teide-evening-compare.jpg) |
| 02:07:17 | [020717-atmospheric-fog-15-webgl2-liechtenstein-noon-compare.jpg](020717-atmospheric-fog-15-webgl2-liechtenstein-noon-compare.jpg) |
| 02:07:17 | [020717-atmospheric-fog-16-webgl2-liechtenstein-evening-compare.jpg](020717-atmospheric-fog-16-webgl2-liechtenstein-evening-compare.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-after.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-after.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg) |
| 02:55:57 | [025557-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg](025557-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg) |
| 02:59:07 | [025907-2026-12-11-vr-profiling-web-xr-sweep-vr.jpg](025907-2026-12-11-vr-profiling-web-xr-sweep-vr.jpg) |
| 03:01:24 | [030124-2026-12-11-vr-profiling-web-xr-sweep-flat.jpg](030124-2026-12-11-vr-profiling-web-xr-sweep-flat.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-after.jpg](080002-2026-12-11-webxr-combined-web-xr-after.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-blit-stopped.jpg](080002-2026-12-11-webxr-combined-web-xr-blit-stopped.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-flat.jpg](080002-2026-12-11-webxr-combined-web-xr-flat.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-headset-broken-layers.png](080002-2026-12-11-webxr-combined-web-xr-headset-broken-layers.png) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-headset-opaque.png](080002-2026-12-11-webxr-combined-web-xr-headset-opaque.png) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-headset-quest3-layers.png](080002-2026-12-11-webxr-combined-web-xr-headset-quest3-layers.png) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-headset-quest3-switch.png](080002-2026-12-11-webxr-combined-web-xr-headset-quest3-switch.png) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-lit-errors.jpg](080002-2026-12-11-webxr-combined-web-xr-lit-errors.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-page-broken-layers.jpg](080002-2026-12-11-webxr-combined-web-xr-page-broken-layers.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-page-opaque.jpg](080002-2026-12-11-webxr-combined-web-xr-page-opaque.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-page-quest3-layers.jpg](080002-2026-12-11-webxr-combined-web-xr-page-quest3-layers.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-page-quest3-no-layers.jpg](080002-2026-12-11-webxr-combined-web-xr-page-quest3-no-layers.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-page-quest3-switch.jpg](080002-2026-12-11-webxr-combined-web-xr-page-quest3-switch.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-pair.jpg](080002-2026-12-11-webxr-combined-web-xr-pair.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-quest3-half-no-plants.jpg](080002-2026-12-11-webxr-combined-web-xr-quest3-half-no-plants.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-quest3-left.jpg](080002-2026-12-11-webxr-combined-web-xr-quest3-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-quest3.jpg](080002-2026-12-11-webxr-combined-web-xr-quest3.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-unsupported.jpg](080002-2026-12-11-webxr-combined-web-xr-unsupported.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-vr-site-without-xr.jpg](080002-2026-12-11-webxr-combined-web-xr-vr-site-without-xr.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-beacon-shot.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-beacon-shot.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-computer-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-computer-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-computer-right.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-computer-right.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-computer.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-computer.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-copy.png](080002-2026-12-11-webxr-combined-web-xr-xr-copy.png) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-down.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-down.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-log-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-log-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-log-scrolled-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-log-scrolled-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-log.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-log.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-menu-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-menu-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-right.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-right.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-standing-left.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-standing-left.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-standing.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-standing.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-000.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-000.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-001.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-001.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-002.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-002.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-003.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-003.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-004.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-004.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-005.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-005.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-006.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-006.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-007.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-007.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-008.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-008.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-009.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-009.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-010.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-010.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-011.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-011.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-012.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-012.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-013.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-013.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-014.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-014.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-015.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-015.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-016.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-016.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-017.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-017.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-018.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-018.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-019.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-019.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-020.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-020.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-021.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-021.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-022.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-022.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-023.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-023.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-024.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-024.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-025.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-025.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-026.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-026.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-027.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-027.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-028.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-028.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-029.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-029.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-030.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-030.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-031.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-031.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-032.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-032.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-033.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-033.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-034.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-034.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-035.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-035.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-036.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-036.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-037.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-037.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-038.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-038.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-039.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-039.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-040.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-040.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-041.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-041.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-042.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-042.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-043.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-043.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-044.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-044.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-045.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-045.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-046.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-046.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep-047.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-sweep-047.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-sweep.mp4](080002-2026-12-11-webxr-combined-web-xr-xr-sweep.mp4) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-turned.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-turned.jpg) |
| 08:00:02 | [080002-2026-12-11-webxr-combined-web-xr-xr-view.jpg](080002-2026-12-11-webxr-combined-web-xr-xr-view.jpg) |
| 08:40:08 | [084008-fog-very-clear-before-vc-teide-west.jpg](084008-fog-very-clear-before-vc-teide-west.jpg) |
| 08:40:36 | [084036-fog-very-clear-before-vc-feldberg-south.jpg](084036-fog-very-clear-before-vc-feldberg-south.jpg) |
| 08:40:46 | [084046-fog-very-clear-before-vc-andorra-envalira.jpg](084046-fog-very-clear-before-vc-andorra-envalira.jpg) |
| 08:40:46 | [084046-fog-very-clear-before-vc-andorra-envalira.mp4](084046-fog-very-clear-before-vc-andorra-envalira.mp4) |
| 08:40:53 | [084053-fog-very-clear-before-vc-malbun-evening.jpg](084053-fog-very-clear-before-vc-malbun-evening.jpg) |
| 08:40:54 | [084054-fog-very-clear-before-vc-malbun-evening.mp4](084054-fog-very-clear-before-vc-malbun-evening.mp4) |
| 08:41:19 | [084119-fog-very-clear-after-vc-teide-west.jpg](084119-fog-very-clear-after-vc-teide-west.jpg) |
| 08:41:48 | [084148-fog-very-clear-after-vc-feldberg-south.jpg](084148-fog-very-clear-after-vc-feldberg-south.jpg) |
| 08:41:56 | [084156-fog-very-clear-after-vc-andorra-envalira.jpg](084156-fog-very-clear-after-vc-andorra-envalira.jpg) |
| 08:41:57 | [084157-fog-very-clear-after-vc-andorra-envalira.mp4](084157-fog-very-clear-after-vc-andorra-envalira.mp4) |
| 08:42:04 | [084204-fog-very-clear-after-vc-malbun-evening.jpg](084204-fog-very-clear-after-vc-malbun-evening.jpg) |
| 08:42:05 | [084205-fog-very-clear-after-vc-malbun-evening.mp4](084205-fog-very-clear-after-vc-malbun-evening.mp4) |
| 08:42:34 | [084234-fog-map-border-border-andorra-west-rider-classic.jpg](084234-fog-map-border-border-andorra-west-rider-classic.jpg) |
| 08:43:04 | [084304-fog-map-border-border-andorra-west-rider-atmospheric.jpg](084304-fog-map-border-border-andorra-west-rider-atmospheric.jpg) |
| 08:43:33 | [084333-fog-map-border-border-andorra-west-rider-veryclear.jpg](084333-fog-map-border-border-andorra-west-rider-veryclear.jpg) |
| 08:44:03 | [084403-fog-map-border-border-andorra-west-above-classic.jpg](084403-fog-map-border-border-andorra-west-above-classic.jpg) |
| 08:44:33 | [084433-fog-map-border-border-andorra-west-above-atmospheric.jpg](084433-fog-map-border-border-andorra-west-above-atmospheric.jpg) |
| 08:45:03 | [084503-fog-map-border-border-andorra-west-above-veryclear.jpg](084503-fog-map-border-border-andorra-west-above-veryclear.jpg) |
| 08:45:38 | [084538-fog-map-border-border-blackforest-west-rider-classic.jpg](084538-fog-map-border-border-blackforest-west-rider-classic.jpg) |
| 08:46:13 | [084613-fog-map-border-border-blackforest-west-rider-atmospheric.jpg](084613-fog-map-border-border-blackforest-west-rider-atmospheric.jpg) |
| 08:46:50 | [084650-fog-map-border-border-blackforest-west-rider-veryclear.jpg](084650-fog-map-border-border-blackforest-west-rider-veryclear.jpg) |
| 08:47:26 | [084726-fog-map-border-border-blackforest-west-above-classic.jpg](084726-fog-map-border-border-blackforest-west-above-classic.jpg) |
| 08:48:02 | [084802-fog-map-border-border-blackforest-west-above-atmospheric.jpg](084802-fog-map-border-border-blackforest-west-above-atmospheric.jpg) |
| 08:48:39 | [084839-fog-map-border-border-blackforest-west-above-veryclear.jpg](084839-fog-map-border-border-blackforest-west-above-veryclear.jpg) |
| 08:49:15 | [084915-fog-map-border-border-blackforest-east-above-classic.jpg](084915-fog-map-border-border-blackforest-east-above-classic.jpg) |
| 08:49:50 | [084950-fog-map-border-border-blackforest-east-above-atmospheric.jpg](084950-fog-map-border-border-blackforest-east-above-atmospheric.jpg) |
| 08:50:24 | [085024-fog-map-border-border-blackforest-east-above-veryclear.jpg](085024-fog-map-border-border-blackforest-east-above-veryclear.jpg) |
| 08:50:54 | [085054-fog-map-border-border-liechtenstein-south-above-classic.jpg](085054-fog-map-border-border-liechtenstein-south-above-classic.jpg) |
| 08:51:19 | [085119-touching-rule-liechtenstein-path1-top-before.jpg](085119-touching-rule-liechtenstein-path1-top-before.jpg) |
| 08:51:24 | [085124-fog-map-border-border-liechtenstein-south-above-atmospheric.jpg](085124-fog-map-border-border-liechtenstein-south-above-atmospheric.jpg) |
| 08:51:39 | [085139-touching-rule-liechtenstein-path1-top-after.jpg](085139-touching-rule-liechtenstein-path1-top-after.jpg) |
| 08:51:39 | [085139-touching-rule-liechtenstein-path1-top-compare.jpg](085139-touching-rule-liechtenstein-path1-top-compare.jpg) |
| 08:51:53 | [085153-fog-map-border-border-liechtenstein-south-above-veryclear.jpg](085153-fog-map-border-border-liechtenstein-south-above-veryclear.jpg) |
| 08:51:58 | [085158-touching-rule-liechtenstein-path1-eye-before.jpg](085158-touching-rule-liechtenstein-path1-eye-before.jpg) |
| 08:52:05 | [085205-fog-very-clear-compare-vc-teide-west.jpg](085205-fog-very-clear-compare-vc-teide-west.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-andorra-west-above.jpg](085206-fog-map-border-compare-andorra-west-above.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-andorra-west-rider.jpg](085206-fog-map-border-compare-andorra-west-rider.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-blackforest-east-above.jpg](085206-fog-map-border-compare-blackforest-east-above.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-blackforest-west-above.jpg](085206-fog-map-border-compare-blackforest-west-above.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-blackforest-west-rider.jpg](085206-fog-map-border-compare-blackforest-west-rider.jpg) |
| 08:52:06 | [085206-fog-map-border-compare-liechtenstein-south-above.jpg](085206-fog-map-border-compare-liechtenstein-south-above.jpg) |
| 08:52:06 | [085206-fog-very-clear-compare-vc-andorra-envalira.jpg](085206-fog-very-clear-compare-vc-andorra-envalira.jpg) |
| 08:52:06 | [085206-fog-very-clear-compare-vc-feldberg-south.jpg](085206-fog-very-clear-compare-vc-feldberg-south.jpg) |
| 08:52:06 | [085206-fog-very-clear-compare-vc-malbun-evening.jpg](085206-fog-very-clear-compare-vc-malbun-evening.jpg) |
| 08:52:18 | [085218-touching-rule-liechtenstein-path1-eye-after.jpg](085218-touching-rule-liechtenstein-path1-eye-after.jpg) |
| 08:52:18 | [085218-touching-rule-liechtenstein-path1-eye-compare.jpg](085218-touching-rule-liechtenstein-path1-eye-compare.jpg) |
| 08:52:37 | [085237-touching-rule-liechtenstein-path2-top-before.jpg](085237-touching-rule-liechtenstein-path2-top-before.jpg) |
| 08:52:56 | [085256-touching-rule-liechtenstein-path2-top-after.jpg](085256-touching-rule-liechtenstein-path2-top-after.jpg) |
| 08:52:57 | [085257-touching-rule-liechtenstein-path2-top-compare.jpg](085257-touching-rule-liechtenstein-path2-top-compare.jpg) |
| 08:53:16 | [085316-touching-rule-liechtenstein-path2-eye-before.jpg](085316-touching-rule-liechtenstein-path2-eye-before.jpg) |
| 08:53:36 | [085336-touching-rule-liechtenstein-path2-eye-after.jpg](085336-touching-rule-liechtenstein-path2-eye-after.jpg) |
| 08:53:37 | [085337-touching-rule-liechtenstein-path2-eye-compare.jpg](085337-touching-rule-liechtenstein-path2-eye-compare.jpg) |
| 08:53:57 | [085357-touching-rule-liechtenstein-dual1-top-before.jpg](085357-touching-rule-liechtenstein-dual1-top-before.jpg) |
| 08:54:16 | [085416-touching-rule-liechtenstein-dual1-top-after.jpg](085416-touching-rule-liechtenstein-dual1-top-after.jpg) |
| 08:54:17 | [085417-touching-rule-liechtenstein-dual1-top-compare.jpg](085417-touching-rule-liechtenstein-dual1-top-compare.jpg) |
| 08:54:36 | [085436-touching-rule-liechtenstein-dual1-eye-before.jpg](085436-touching-rule-liechtenstein-dual1-eye-before.jpg) |
| 08:54:56 | [085456-touching-rule-liechtenstein-dual1-eye-after.jpg](085456-touching-rule-liechtenstein-dual1-eye-after.jpg) |
| 08:54:57 | [085457-touching-rule-liechtenstein-dual1-eye-compare.jpg](085457-touching-rule-liechtenstein-dual1-eye-compare.jpg) |
| 08:55:16 | [085516-touching-rule-liechtenstein-dual2-top-before.jpg](085516-touching-rule-liechtenstein-dual2-top-before.jpg) |
| 08:55:36 | [085536-touching-rule-liechtenstein-dual2-top-after.jpg](085536-touching-rule-liechtenstein-dual2-top-after.jpg) |
| 08:55:36 | [085536-touching-rule-liechtenstein-dual2-top-compare.jpg](085536-touching-rule-liechtenstein-dual2-top-compare.jpg) |
| 08:55:55 | [085555-touching-rule-liechtenstein-dual2-eye-before.jpg](085555-touching-rule-liechtenstein-dual2-eye-before.jpg) |
| 08:56:15 | [085615-touching-rule-liechtenstein-dual2-eye-after.jpg](085615-touching-rule-liechtenstein-dual2-eye-after.jpg) |
| 08:56:15 | [085615-touching-rule-liechtenstein-dual2-eye-compare.jpg](085615-touching-rule-liechtenstein-dual2-eye-compare.jpg) |
| 08:56:34 | [085634-touching-rule-liechtenstein-gap1-top-before.jpg](085634-touching-rule-liechtenstein-gap1-top-before.jpg) |
| 08:56:53 | [085653-touching-rule-liechtenstein-gap1-top-after.jpg](085653-touching-rule-liechtenstein-gap1-top-after.jpg) |
| 08:56:54 | [085654-touching-rule-liechtenstein-gap1-top-compare.jpg](085654-touching-rule-liechtenstein-gap1-top-compare.jpg) |
| 08:57:13 | [085713-touching-rule-liechtenstein-gap1-eye-before.jpg](085713-touching-rule-liechtenstein-gap1-eye-before.jpg) |
| 08:57:32 | [085732-touching-rule-liechtenstein-gap1-eye-after.jpg](085732-touching-rule-liechtenstein-gap1-eye-after.jpg) |
| 08:57:32 | [085732-touching-rule-liechtenstein-gap1-eye-compare.jpg](085732-touching-rule-liechtenstein-gap1-eye-compare.jpg) |
| 08:57:51 | [085751-touching-rule-liechtenstein-gap2-top-before.jpg](085751-touching-rule-liechtenstein-gap2-top-before.jpg) |
| 08:58:11 | [085811-touching-rule-liechtenstein-gap2-top-after.jpg](085811-touching-rule-liechtenstein-gap2-top-after.jpg) |
| 08:58:11 | [085811-touching-rule-liechtenstein-gap2-top-compare.jpg](085811-touching-rule-liechtenstein-gap2-top-compare.jpg) |
| 08:58:30 | [085830-touching-rule-liechtenstein-gap2-eye-before.jpg](085830-touching-rule-liechtenstein-gap2-eye-before.jpg) |
| 08:58:49 | [085849-touching-rule-liechtenstein-gap2-eye-after.jpg](085849-touching-rule-liechtenstein-gap2-eye-after.jpg) |
| 08:58:50 | [085850-touching-rule-liechtenstein-gap2-eye-compare.jpg](085850-touching-rule-liechtenstein-gap2-eye-compare.jpg) |
| 09:00:41 | [090041-2026-12-11-webxr-combined-live-headset-projection-layer.png](090041-2026-12-11-webxr-combined-live-headset-projection-layer.png) |
| 09:00:41 | [090041-2026-12-11-webxr-combined-live-headset-webgl-layer.png](090041-2026-12-11-webxr-combined-live-headset-webgl-layer.png) |
| 09:02:34 | [090234-fog-map-border-border-andorra-west-rider-classic.jpg](090234-fog-map-border-border-andorra-west-rider-classic.jpg) |
| 09:03:04 | [090304-fog-map-border-border-andorra-west-rider-atmospheric.jpg](090304-fog-map-border-border-andorra-west-rider-atmospheric.jpg) |
| 09:03:34 | [090334-fog-map-border-border-andorra-west-rider-veryclear.jpg](090334-fog-map-border-border-andorra-west-rider-veryclear.jpg) |
| 09:04:03 | [090403-fog-map-border-border-andorra-west-above-classic.jpg](090403-fog-map-border-border-andorra-west-above-classic.jpg) |
| 09:04:33 | [090433-fog-map-border-border-andorra-west-above-atmospheric.jpg](090433-fog-map-border-border-andorra-west-above-atmospheric.jpg) |
| 09:05:02 | [090502-fog-map-border-border-andorra-west-above-veryclear.jpg](090502-fog-map-border-border-andorra-west-above-veryclear.jpg) |
| 09:05:40 | [090540-fog-map-border-border-blackforest-west-rider-classic.jpg](090540-fog-map-border-border-blackforest-west-rider-classic.jpg) |
| 09:06:14 | [090614-fog-map-border-border-blackforest-west-rider-atmospheric.jpg](090614-fog-map-border-border-blackforest-west-rider-atmospheric.jpg) |
| 09:06:50 | [090650-fog-map-border-border-blackforest-west-rider-veryclear.jpg](090650-fog-map-border-border-blackforest-west-rider-veryclear.jpg) |
| 09:07:24 | [090724-fog-map-border-border-blackforest-west-above-classic.jpg](090724-fog-map-border-border-blackforest-west-above-classic.jpg) |
| 09:08:01 | [090801-fog-map-border-border-blackforest-west-above-atmospheric.jpg](090801-fog-map-border-border-blackforest-west-above-atmospheric.jpg) |
| 09:08:36 | [090836-fog-map-border-border-blackforest-west-above-veryclear.jpg](090836-fog-map-border-border-blackforest-west-above-veryclear.jpg) |
| 09:09:09 | [090909-fog-map-border-border-blackforest-east-above-classic.jpg](090909-fog-map-border-border-blackforest-east-above-classic.jpg) |
| 09:09:45 | [090945-fog-map-border-border-blackforest-east-above-atmospheric.jpg](090945-fog-map-border-border-blackforest-east-above-atmospheric.jpg) |
| 09:10:22 | [091022-fog-map-border-border-blackforest-east-above-veryclear.jpg](091022-fog-map-border-border-blackforest-east-above-veryclear.jpg) |
| 09:10:51 | [091051-fog-map-border-border-liechtenstein-south-above-classic.jpg](091051-fog-map-border-border-liechtenstein-south-above-classic.jpg) |
| 09:11:21 | [091121-fog-map-border-border-liechtenstein-south-above-atmospheric.jpg](091121-fog-map-border-border-liechtenstein-south-above-atmospheric.jpg) |
| 09:11:51 | [091151-fog-map-border-border-liechtenstein-south-above-veryclear.jpg](091151-fog-map-border-border-liechtenstein-south-above-veryclear.jpg) |
| 09:11:56 | [091156-fog-map-border-compare-andorra-west-above.jpg](091156-fog-map-border-compare-andorra-west-above.jpg) |
| 09:11:56 | [091156-fog-map-border-compare-andorra-west-rider.jpg](091156-fog-map-border-compare-andorra-west-rider.jpg) |
| 09:11:56 | [091156-fog-map-border-compare-blackforest-west-rider.jpg](091156-fog-map-border-compare-blackforest-west-rider.jpg) |
| 09:11:57 | [091157-fog-map-border-compare-blackforest-west-above.jpg](091157-fog-map-border-compare-blackforest-west-above.jpg) |
| 09:11:58 | [091158-fog-map-border-compare-blackforest-east-above.jpg](091158-fog-map-border-compare-blackforest-east-above.jpg) |
| 09:11:58 | [091158-fog-map-border-compare-liechtenstein-south-above.jpg](091158-fog-map-border-compare-liechtenstein-south-above.jpg) |
| 09:18:40 | [091840-touching-rule-liechtenstein-path1-top-before.jpg](091840-touching-rule-liechtenstein-path1-top-before.jpg) |
| 09:18:59 | [091859-touching-rule-liechtenstein-path1-top-after.jpg](091859-touching-rule-liechtenstein-path1-top-after.jpg) |
| 09:18:59 | [091859-touching-rule-liechtenstein-path1-top-compare.jpg](091859-touching-rule-liechtenstein-path1-top-compare.jpg) |
| 09:19:19 | [091919-touching-rule-liechtenstein-path1-eye-before.jpg](091919-touching-rule-liechtenstein-path1-eye-before.jpg) |
| 09:19:38 | [091938-touching-rule-liechtenstein-path1-eye-after.jpg](091938-touching-rule-liechtenstein-path1-eye-after.jpg) |
| 09:19:39 | [091939-touching-rule-liechtenstein-path1-eye-compare.jpg](091939-touching-rule-liechtenstein-path1-eye-compare.jpg) |
| 09:19:58 | [091958-touching-rule-liechtenstein-path2-top-before.jpg](091958-touching-rule-liechtenstein-path2-top-before.jpg) |
| 09:20:18 | [092018-touching-rule-liechtenstein-path2-top-after.jpg](092018-touching-rule-liechtenstein-path2-top-after.jpg) |
| 09:20:18 | [092018-touching-rule-liechtenstein-path2-top-compare.jpg](092018-touching-rule-liechtenstein-path2-top-compare.jpg) |
| 09:20:37 | [092037-touching-rule-liechtenstein-path2-eye-before.jpg](092037-touching-rule-liechtenstein-path2-eye-before.jpg) |
| 09:20:57 | [092057-touching-rule-liechtenstein-path2-eye-after.jpg](092057-touching-rule-liechtenstein-path2-eye-after.jpg) |
| 09:20:58 | [092058-touching-rule-liechtenstein-path2-eye-compare.jpg](092058-touching-rule-liechtenstein-path2-eye-compare.jpg) |
| 09:21:17 | [092117-touching-rule-liechtenstein-dual1-top-before.jpg](092117-touching-rule-liechtenstein-dual1-top-before.jpg) |
| 09:21:36 | [092136-touching-rule-liechtenstein-dual1-top-after.jpg](092136-touching-rule-liechtenstein-dual1-top-after.jpg) |
| 09:21:37 | [092137-touching-rule-liechtenstein-dual1-top-compare.jpg](092137-touching-rule-liechtenstein-dual1-top-compare.jpg) |
| 09:21:56 | [092156-touching-rule-liechtenstein-dual1-eye-before.jpg](092156-touching-rule-liechtenstein-dual1-eye-before.jpg) |
| 09:22:16 | [092216-touching-rule-liechtenstein-dual1-eye-after.jpg](092216-touching-rule-liechtenstein-dual1-eye-after.jpg) |
| 09:22:17 | [092217-touching-rule-liechtenstein-dual1-eye-compare.jpg](092217-touching-rule-liechtenstein-dual1-eye-compare.jpg) |
| 09:22:36 | [092236-touching-rule-liechtenstein-dual2-top-before.jpg](092236-touching-rule-liechtenstein-dual2-top-before.jpg) |
| 09:22:55 | [092255-touching-rule-liechtenstein-dual2-top-after.jpg](092255-touching-rule-liechtenstein-dual2-top-after.jpg) |
| 09:22:56 | [092256-touching-rule-liechtenstein-dual2-top-compare.jpg](092256-touching-rule-liechtenstein-dual2-top-compare.jpg) |
| 09:23:15 | [092315-touching-rule-liechtenstein-dual2-eye-before.jpg](092315-touching-rule-liechtenstein-dual2-eye-before.jpg) |
| 09:23:34 | [092334-touching-rule-liechtenstein-dual2-eye-after.jpg](092334-touching-rule-liechtenstein-dual2-eye-after.jpg) |
| 09:23:35 | [092335-touching-rule-liechtenstein-dual2-eye-compare.jpg](092335-touching-rule-liechtenstein-dual2-eye-compare.jpg) |
| 09:23:54 | [092354-touching-rule-liechtenstein-gap1-top-before.jpg](092354-touching-rule-liechtenstein-gap1-top-before.jpg) |
| 09:24:14 | [092414-touching-rule-liechtenstein-gap1-top-after.jpg](092414-touching-rule-liechtenstein-gap1-top-after.jpg) |
| 09:24:14 | [092414-touching-rule-liechtenstein-gap1-top-compare.jpg](092414-touching-rule-liechtenstein-gap1-top-compare.jpg) |
| 09:24:34 | [092434-touching-rule-liechtenstein-gap1-eye-before.jpg](092434-touching-rule-liechtenstein-gap1-eye-before.jpg) |
| 09:24:54 | [092454-touching-rule-liechtenstein-gap1-eye-after.jpg](092454-touching-rule-liechtenstein-gap1-eye-after.jpg) |
| 09:24:54 | [092454-touching-rule-liechtenstein-gap1-eye-compare.jpg](092454-touching-rule-liechtenstein-gap1-eye-compare.jpg) |
| 09:25:13 | [092513-touching-rule-liechtenstein-gap2-top-before.jpg](092513-touching-rule-liechtenstein-gap2-top-before.jpg) |
| 09:25:33 | [092533-touching-rule-liechtenstein-gap2-top-after.jpg](092533-touching-rule-liechtenstein-gap2-top-after.jpg) |
| 09:25:34 | [092534-touching-rule-liechtenstein-gap2-top-compare.jpg](092534-touching-rule-liechtenstein-gap2-top-compare.jpg) |
| 09:25:53 | [092553-touching-rule-liechtenstein-gap2-eye-before.jpg](092553-touching-rule-liechtenstein-gap2-eye-before.jpg) |
| 09:26:13 | [092613-touching-rule-liechtenstein-gap2-eye-after.jpg](092613-touching-rule-liechtenstein-gap2-eye-after.jpg) |
| 09:26:13 | [092613-touching-rule-liechtenstein-gap2-eye-compare.jpg](092613-touching-rule-liechtenstein-gap2-eye-compare.jpg) |
| 11:06:22 | [110622-212215ab-dirty-shot-wayland-desktop-profile.jpg](110622-212215ab-dirty-shot-wayland-desktop-profile.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-after.jpg](121249-vr-log-webxr-web-xr-after.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-blit-stopped.jpg](121249-vr-log-webxr-web-xr-blit-stopped.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-flat.jpg](121249-vr-log-webxr-web-xr-flat.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-headset-broken-layers.png](121249-vr-log-webxr-web-xr-headset-broken-layers.png) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-headset-opaque.png](121249-vr-log-webxr-web-xr-headset-opaque.png) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-headset-quest3-layers.png](121249-vr-log-webxr-web-xr-headset-quest3-layers.png) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-headset-quest3-switch.png](121249-vr-log-webxr-web-xr-headset-quest3-switch.png) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-lit-errors.jpg](121249-vr-log-webxr-web-xr-lit-errors.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-page-broken-layers.jpg](121249-vr-log-webxr-web-xr-page-broken-layers.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-page-opaque.jpg](121249-vr-log-webxr-web-xr-page-opaque.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-page-quest3-layers.jpg](121249-vr-log-webxr-web-xr-page-quest3-layers.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-page-quest3-no-layers.jpg](121249-vr-log-webxr-web-xr-page-quest3-no-layers.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-page-quest3-switch.jpg](121249-vr-log-webxr-web-xr-page-quest3-switch.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-pair.jpg](121249-vr-log-webxr-web-xr-pair.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-quest3-half-no-plants.jpg](121249-vr-log-webxr-web-xr-quest3-half-no-plants.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-quest3-left.jpg](121249-vr-log-webxr-web-xr-quest3-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-quest3.jpg](121249-vr-log-webxr-web-xr-quest3.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-unsupported.jpg](121249-vr-log-webxr-web-xr-unsupported.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-vr-site-without-xr.jpg](121249-vr-log-webxr-web-xr-vr-site-without-xr.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-beacon-shot.jpg](121249-vr-log-webxr-web-xr-xr-beacon-shot.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-computer-left.jpg](121249-vr-log-webxr-web-xr-xr-computer-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-computer-right.jpg](121249-vr-log-webxr-web-xr-xr-computer-right.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-computer.jpg](121249-vr-log-webxr-web-xr-xr-computer.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-copy.png](121249-vr-log-webxr-web-xr-xr-copy.png) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-down.jpg](121249-vr-log-webxr-web-xr-xr-down.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-left.jpg](121249-vr-log-webxr-web-xr-xr-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-log-left.jpg](121249-vr-log-webxr-web-xr-xr-log-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-log-scrolled-left.jpg](121249-vr-log-webxr-web-xr-xr-log-scrolled-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-log.jpg](121249-vr-log-webxr-web-xr-xr-log.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-menu-left.jpg](121249-vr-log-webxr-web-xr-xr-menu-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-right.jpg](121249-vr-log-webxr-web-xr-xr-right.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-standing-left.jpg](121249-vr-log-webxr-web-xr-xr-standing-left.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-standing.jpg](121249-vr-log-webxr-web-xr-xr-standing.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-000.jpg](121249-vr-log-webxr-web-xr-xr-sweep-000.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-001.jpg](121249-vr-log-webxr-web-xr-xr-sweep-001.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-002.jpg](121249-vr-log-webxr-web-xr-xr-sweep-002.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-003.jpg](121249-vr-log-webxr-web-xr-xr-sweep-003.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-004.jpg](121249-vr-log-webxr-web-xr-xr-sweep-004.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-005.jpg](121249-vr-log-webxr-web-xr-xr-sweep-005.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-006.jpg](121249-vr-log-webxr-web-xr-xr-sweep-006.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-007.jpg](121249-vr-log-webxr-web-xr-xr-sweep-007.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-008.jpg](121249-vr-log-webxr-web-xr-xr-sweep-008.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-009.jpg](121249-vr-log-webxr-web-xr-xr-sweep-009.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-010.jpg](121249-vr-log-webxr-web-xr-xr-sweep-010.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-011.jpg](121249-vr-log-webxr-web-xr-xr-sweep-011.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-012.jpg](121249-vr-log-webxr-web-xr-xr-sweep-012.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-013.jpg](121249-vr-log-webxr-web-xr-xr-sweep-013.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-014.jpg](121249-vr-log-webxr-web-xr-xr-sweep-014.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-015.jpg](121249-vr-log-webxr-web-xr-xr-sweep-015.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-016.jpg](121249-vr-log-webxr-web-xr-xr-sweep-016.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-017.jpg](121249-vr-log-webxr-web-xr-xr-sweep-017.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-018.jpg](121249-vr-log-webxr-web-xr-xr-sweep-018.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-019.jpg](121249-vr-log-webxr-web-xr-xr-sweep-019.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-020.jpg](121249-vr-log-webxr-web-xr-xr-sweep-020.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-021.jpg](121249-vr-log-webxr-web-xr-xr-sweep-021.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-022.jpg](121249-vr-log-webxr-web-xr-xr-sweep-022.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-023.jpg](121249-vr-log-webxr-web-xr-xr-sweep-023.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-024.jpg](121249-vr-log-webxr-web-xr-xr-sweep-024.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-025.jpg](121249-vr-log-webxr-web-xr-xr-sweep-025.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-026.jpg](121249-vr-log-webxr-web-xr-xr-sweep-026.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-027.jpg](121249-vr-log-webxr-web-xr-xr-sweep-027.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-028.jpg](121249-vr-log-webxr-web-xr-xr-sweep-028.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-029.jpg](121249-vr-log-webxr-web-xr-xr-sweep-029.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-030.jpg](121249-vr-log-webxr-web-xr-xr-sweep-030.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-031.jpg](121249-vr-log-webxr-web-xr-xr-sweep-031.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-032.jpg](121249-vr-log-webxr-web-xr-xr-sweep-032.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-033.jpg](121249-vr-log-webxr-web-xr-xr-sweep-033.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-034.jpg](121249-vr-log-webxr-web-xr-xr-sweep-034.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-035.jpg](121249-vr-log-webxr-web-xr-xr-sweep-035.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-036.jpg](121249-vr-log-webxr-web-xr-xr-sweep-036.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-037.jpg](121249-vr-log-webxr-web-xr-xr-sweep-037.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-038.jpg](121249-vr-log-webxr-web-xr-xr-sweep-038.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-039.jpg](121249-vr-log-webxr-web-xr-xr-sweep-039.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-040.jpg](121249-vr-log-webxr-web-xr-xr-sweep-040.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-041.jpg](121249-vr-log-webxr-web-xr-xr-sweep-041.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-042.jpg](121249-vr-log-webxr-web-xr-xr-sweep-042.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-043.jpg](121249-vr-log-webxr-web-xr-xr-sweep-043.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-044.jpg](121249-vr-log-webxr-web-xr-xr-sweep-044.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-045.jpg](121249-vr-log-webxr-web-xr-xr-sweep-045.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-046.jpg](121249-vr-log-webxr-web-xr-xr-sweep-046.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep-047.jpg](121249-vr-log-webxr-web-xr-xr-sweep-047.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-sweep.mp4](121249-vr-log-webxr-web-xr-xr-sweep.mp4) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-turned.jpg](121249-vr-log-webxr-web-xr-xr-turned.jpg) |
| 12:12:49 | [121249-vr-log-webxr-web-xr-xr-view.jpg](121249-vr-log-webxr-web-xr-xr-view.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-after.jpg](122251-vr-log-webxr-web-xr-after.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-blit-stopped.jpg](122251-vr-log-webxr-web-xr-blit-stopped.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-flat.jpg](122251-vr-log-webxr-web-xr-flat.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-headset-broken-layers.png](122251-vr-log-webxr-web-xr-headset-broken-layers.png) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-headset-opaque.png](122251-vr-log-webxr-web-xr-headset-opaque.png) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-headset-quest3-layers.png](122251-vr-log-webxr-web-xr-headset-quest3-layers.png) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-headset-quest3-switch.png](122251-vr-log-webxr-web-xr-headset-quest3-switch.png) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-lit-errors.jpg](122251-vr-log-webxr-web-xr-lit-errors.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-page-broken-layers.jpg](122251-vr-log-webxr-web-xr-page-broken-layers.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-page-opaque.jpg](122251-vr-log-webxr-web-xr-page-opaque.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-page-quest3-layers.jpg](122251-vr-log-webxr-web-xr-page-quest3-layers.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-page-quest3-no-layers.jpg](122251-vr-log-webxr-web-xr-page-quest3-no-layers.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-page-quest3-switch.jpg](122251-vr-log-webxr-web-xr-page-quest3-switch.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-pair.jpg](122251-vr-log-webxr-web-xr-pair.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-quest3-half-no-plants.jpg](122251-vr-log-webxr-web-xr-quest3-half-no-plants.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-quest3-left.jpg](122251-vr-log-webxr-web-xr-quest3-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-quest3.jpg](122251-vr-log-webxr-web-xr-quest3.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-unsupported.jpg](122251-vr-log-webxr-web-xr-unsupported.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-vr-site-without-xr.jpg](122251-vr-log-webxr-web-xr-vr-site-without-xr.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-beacon-shot.jpg](122251-vr-log-webxr-web-xr-xr-beacon-shot.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-computer-left.jpg](122251-vr-log-webxr-web-xr-xr-computer-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-computer-right.jpg](122251-vr-log-webxr-web-xr-xr-computer-right.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-computer.jpg](122251-vr-log-webxr-web-xr-xr-computer.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-copy.png](122251-vr-log-webxr-web-xr-xr-copy.png) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-down.jpg](122251-vr-log-webxr-web-xr-xr-down.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-left.jpg](122251-vr-log-webxr-web-xr-xr-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-log-left.jpg](122251-vr-log-webxr-web-xr-xr-log-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-log-scrolled-left.jpg](122251-vr-log-webxr-web-xr-xr-log-scrolled-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-log.jpg](122251-vr-log-webxr-web-xr-xr-log.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-menu-left.jpg](122251-vr-log-webxr-web-xr-xr-menu-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-right.jpg](122251-vr-log-webxr-web-xr-xr-right.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-standing-left.jpg](122251-vr-log-webxr-web-xr-xr-standing-left.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-standing.jpg](122251-vr-log-webxr-web-xr-xr-standing.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-000.jpg](122251-vr-log-webxr-web-xr-xr-sweep-000.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-001.jpg](122251-vr-log-webxr-web-xr-xr-sweep-001.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-002.jpg](122251-vr-log-webxr-web-xr-xr-sweep-002.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-003.jpg](122251-vr-log-webxr-web-xr-xr-sweep-003.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-004.jpg](122251-vr-log-webxr-web-xr-xr-sweep-004.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-005.jpg](122251-vr-log-webxr-web-xr-xr-sweep-005.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-006.jpg](122251-vr-log-webxr-web-xr-xr-sweep-006.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-007.jpg](122251-vr-log-webxr-web-xr-xr-sweep-007.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-008.jpg](122251-vr-log-webxr-web-xr-xr-sweep-008.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-009.jpg](122251-vr-log-webxr-web-xr-xr-sweep-009.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-010.jpg](122251-vr-log-webxr-web-xr-xr-sweep-010.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-011.jpg](122251-vr-log-webxr-web-xr-xr-sweep-011.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-012.jpg](122251-vr-log-webxr-web-xr-xr-sweep-012.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-013.jpg](122251-vr-log-webxr-web-xr-xr-sweep-013.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-014.jpg](122251-vr-log-webxr-web-xr-xr-sweep-014.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-015.jpg](122251-vr-log-webxr-web-xr-xr-sweep-015.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-016.jpg](122251-vr-log-webxr-web-xr-xr-sweep-016.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-017.jpg](122251-vr-log-webxr-web-xr-xr-sweep-017.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-018.jpg](122251-vr-log-webxr-web-xr-xr-sweep-018.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-019.jpg](122251-vr-log-webxr-web-xr-xr-sweep-019.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-020.jpg](122251-vr-log-webxr-web-xr-xr-sweep-020.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-021.jpg](122251-vr-log-webxr-web-xr-xr-sweep-021.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-022.jpg](122251-vr-log-webxr-web-xr-xr-sweep-022.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-023.jpg](122251-vr-log-webxr-web-xr-xr-sweep-023.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-024.jpg](122251-vr-log-webxr-web-xr-xr-sweep-024.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-025.jpg](122251-vr-log-webxr-web-xr-xr-sweep-025.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-026.jpg](122251-vr-log-webxr-web-xr-xr-sweep-026.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-027.jpg](122251-vr-log-webxr-web-xr-xr-sweep-027.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-028.jpg](122251-vr-log-webxr-web-xr-xr-sweep-028.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-029.jpg](122251-vr-log-webxr-web-xr-xr-sweep-029.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-030.jpg](122251-vr-log-webxr-web-xr-xr-sweep-030.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-031.jpg](122251-vr-log-webxr-web-xr-xr-sweep-031.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-032.jpg](122251-vr-log-webxr-web-xr-xr-sweep-032.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-033.jpg](122251-vr-log-webxr-web-xr-xr-sweep-033.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-034.jpg](122251-vr-log-webxr-web-xr-xr-sweep-034.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-035.jpg](122251-vr-log-webxr-web-xr-xr-sweep-035.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-036.jpg](122251-vr-log-webxr-web-xr-xr-sweep-036.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-037.jpg](122251-vr-log-webxr-web-xr-xr-sweep-037.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-038.jpg](122251-vr-log-webxr-web-xr-xr-sweep-038.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-039.jpg](122251-vr-log-webxr-web-xr-xr-sweep-039.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-040.jpg](122251-vr-log-webxr-web-xr-xr-sweep-040.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-041.jpg](122251-vr-log-webxr-web-xr-xr-sweep-041.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-042.jpg](122251-vr-log-webxr-web-xr-xr-sweep-042.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-043.jpg](122251-vr-log-webxr-web-xr-xr-sweep-043.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-044.jpg](122251-vr-log-webxr-web-xr-xr-sweep-044.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-045.jpg](122251-vr-log-webxr-web-xr-xr-sweep-045.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-046.jpg](122251-vr-log-webxr-web-xr-xr-sweep-046.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep-047.jpg](122251-vr-log-webxr-web-xr-xr-sweep-047.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-sweep.mp4](122251-vr-log-webxr-web-xr-xr-sweep.mp4) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-turned.jpg](122251-vr-log-webxr-web-xr-xr-turned.jpg) |
| 12:22:51 | [122251-vr-log-webxr-web-xr-xr-view.jpg](122251-vr-log-webxr-web-xr-xr-view.jpg) |
| 12:35:37 | [123537-desktop-vr-log-closed.jpg](123537-desktop-vr-log-closed.jpg) |
| 12:36:03 | [123603-desktop-vr-log-open.jpg](123603-desktop-vr-log-open.jpg) |
| 12:36:29 | [123629-desktop-vr-log-scrolled.jpg](123629-desktop-vr-log-scrolled.jpg) |
| 12:36:55 | [123655-desktop-vr-log-both-eyes.jpg](123655-desktop-vr-log-both-eyes.jpg) |
| 12:37:40 | [123740-desktop-vr-log-errors.jpg](123740-desktop-vr-log-errors.jpg) |
| 12:38:21 | [123821-desktop-vr-log-compare.jpg](123821-desktop-vr-log-compare.jpg) |
| 16:47:42 | [164742-9cd6fed5-dirty-shot-wayland-two-pass-border-rider.jpg](164742-9cd6fed5-dirty-shot-wayland-two-pass-border-rider.jpg) |
| 16:48:12 | [164812-9cd6fed5-dirty-shot-wayland-two-pass-border-above.jpg](164812-9cd6fed5-dirty-shot-wayland-two-pass-border-above.jpg) |
| 16:48:38 | [164838-9cd6fed5-dirty-shot-wayland-two-pass-border-rider.jpg](164838-9cd6fed5-dirty-shot-wayland-two-pass-border-rider.jpg) |
| 16:49:07 | [164907-9cd6fed5-dirty-shot-wayland-two-pass-border-above.jpg](164907-9cd6fed5-dirty-shot-wayland-two-pass-border-above.jpg) |
| 16:49:20 | [164920-bf-two-pass-border-rider-before-after.jpg](164920-bf-two-pass-border-rider-before-after.jpg) |
| 16:49:21 | [164921-bf-two-pass-border-above-before-after.jpg](164921-bf-two-pass-border-above-before-after.jpg) |
| 17:46:12 | [174612-xr-headset-quality-web-xr-before-low-left.jpg](174612-xr-headset-quality-web-xr-before-low-left.jpg) |
| 17:46:12 | [174612-xr-headset-quality-web-xr-before-low-view.jpg](174612-xr-headset-quality-web-xr-before-low-view.jpg) |
| 17:47:34 | [174734-xr-headset-quality-web-xr-before-standalone-left.jpg](174734-xr-headset-quality-web-xr-before-standalone-left.jpg) |
| 17:47:34 | [174734-xr-headset-quality-web-xr-before-standalone-view.jpg](174734-xr-headset-quality-web-xr-before-standalone-view.jpg) |
| 18:52:53 | [185253-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg](185253-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg) |
| 18:53:20 | [185320-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg](185320-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg) |
| 18:53:20 | [185320-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4](185320-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4) |
| 18:54:05 | [185405-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg](185405-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg) |
| 18:54:39 | [185439-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg](185439-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg) |
| 18:54:39 | [185439-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4](185439-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4) |
| 18:55:43 | [185543-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg](185543-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg) |
| 18:56:37 | [185637-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg](185637-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg) |
| 18:56:37 | [185637-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4](185637-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4) |
| 18:56:52 | [185652-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg](185652-156440a7-dirty-shot-wayland-two-pass-grid-cut.jpg) |
| 18:57:54 | [185754-xr-headset-quality-web-xr-after-headset-left.jpg](185754-xr-headset-quality-web-xr-after-headset-left.jpg) |
| 18:57:54 | [185754-xr-headset-quality-web-xr-after-headset-view.jpg](185754-xr-headset-quality-web-xr-after-headset-view.jpg) |
| 18:57:58 | [185758-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg](185758-156440a7-dirty-video-wayland-two-pass-grid-ride.jpg) |
| 18:57:58 | [185758-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4](185758-156440a7-dirty-video-wayland-two-pass-grid-ride.mp4) |
| 18:58:30 | [185830-bf-two-pass-c3-at-cut-after-pieces-grid.jpg](185830-bf-two-pass-c3-at-cut-after-pieces-grid.jpg) |
| 18:58:30 | [185830-bf-two-pass-c3-at-cut-before-after.jpg](185830-bf-two-pass-c3-at-cut-before-after.jpg) |
| 18:58:30 | [185830-bf-two-pass-c3-at-cut-before-whole-grid.jpg](185830-bf-two-pass-c3-at-cut-before-whole-grid.jpg) |
| 18:59:48 | [185948-xr-headset-quality-web-xr-after-xrquality-low-left.jpg](185948-xr-headset-quality-web-xr-after-xrquality-low-left.jpg) |
| 18:59:48 | [185948-xr-headset-quality-web-xr-after-xrquality-low-view.jpg](185948-xr-headset-quality-web-xr-after-xrquality-low-view.jpg) |
| 19:24:57 | [192457-xr-headset-quality-web-xr-pinned-low-left.jpg](192457-xr-headset-quality-web-xr-pinned-low-left.jpg) |
| 19:24:57 | [192457-xr-headset-quality-web-xr-pinned-low-view.jpg](192457-xr-headset-quality-web-xr-pinned-low-view.jpg) |
| 19:26:50 | [192650-xr-headset-quality-web-xr-pinned-headset-left.jpg](192650-xr-headset-quality-web-xr-pinned-headset-left.jpg) |
| 19:26:50 | [192650-xr-headset-quality-web-xr-pinned-headset-view.jpg](192650-xr-headset-quality-web-xr-pinned-headset-view.jpg) |
| 19:29:19 | [192919-xr-headset-quality-compare-low-vs-headset-left.jpg](192919-xr-headset-quality-compare-low-vs-headset-left.jpg) |
| 19:30:14 | [193014-devices-menu-before-1-settings.png](193014-devices-menu-before-1-settings.png) |
| 19:30:20 | [193020-devices-menu-before-2-settings-focus.png](193020-devices-menu-before-2-settings-focus.png) |
| 19:30:25 | [193025-devices-menu-before-3-trainer.png](193025-devices-menu-before-3-trainer.png) |
| 19:30:33 | [193033-devices-menu-before-4-trainer-devices.png](193033-devices-menu-before-4-trainer-devices.png) |
| 19:30:40 | [193040-devices-menu-before-5-heart-rate-sensor.png](193040-devices-menu-before-5-heart-rate-sensor.png) |
| 19:30:47 | [193047-devices-menu-before-6-ant.png](193047-devices-menu-before-6-ant.png) |
| 19:31:24 | [193124-devices-menu-before-end.jpg](193124-devices-menu-before-end.jpg) |
| 19:41:24 | [194124-devices-menu-after-1-settings.png](194124-devices-menu-after-1-settings.png) |
| 19:41:29 | [194129-devices-menu-after-2-settings-focus.png](194129-devices-menu-after-2-settings-focus.png) |
| 19:41:33 | [194133-devices-menu-after-3-devices.png](194133-devices-menu-after-3-devices.png) |
| 19:41:37 | [194137-devices-menu-after-4-trainer.png](194137-devices-menu-after-4-trainer.png) |
| 19:41:43 | [194143-devices-menu-after-5-heart-rate.png](194143-devices-menu-after-5-heart-rate.png) |
| 19:41:48 | [194148-devices-menu-after-6-steering.png](194148-devices-menu-after-6-steering.png) |
| 19:41:54 | [194154-devices-menu-after-7-search-for-devices.png](194154-devices-menu-after-7-search-for-devices.png) |
| 19:41:58 | [194158-devices-menu-after-8-ant.png](194158-devices-menu-after-8-ant.png) |
| 19:43:12 | [194312-devices-menu-after-end.jpg](194312-devices-menu-after-end.jpg) |
| 19:43:41 | [194341-devices-menu-compare-trainer-vs-devices.png](194341-devices-menu-compare-trainer-vs-devices.png) |
| 19:43:42 | [194342-devices-menu-compare-devices-list-vs-search.png](194342-devices-menu-compare-devices-list-vs-search.png) |
| 19:43:42 | [194342-devices-menu-compare-heart-rate.png](194342-devices-menu-compare-heart-rate.png) |
| 20:52:00 | [205200-dead-ends-plan-shapes.png](205200-dead-ends-plan-shapes.png) |
| 21:06:32 | [210632-dead-ends-plan-peek-dead-end-tanzplatz-rider.jpg](210632-dead-ends-plan-peek-dead-end-tanzplatz-rider.jpg) |
| 21:06:51 | [210651-156440a7-shot-wayland-dead-end-tanzplatz-above.jpg](210651-156440a7-shot-wayland-dead-end-tanzplatz-above.jpg) |
| 21:09:03 | [210903-156440a7-shot-wayland-dead-end-tanzplatz-rider.jpg](210903-156440a7-shot-wayland-dead-end-tanzplatz-rider.jpg) |
| 21:14:27 | [211427-156440a7-shot-wayland-dead-end-tanzplatz-rider.jpg](211427-156440a7-shot-wayland-dead-end-tanzplatz-rider.jpg) |
| 21:14:46 | [211446-156440a7-shot-wayland-dead-end-cul-de-sac-turning-circle-rider.jpg](211446-156440a7-shot-wayland-dead-end-cul-de-sac-turning-circle-rider.jpg) |
| 21:15:04 | [211504-156440a7-shot-wayland-dead-end-cul-de-sac-tight-rider.jpg](211504-156440a7-shot-wayland-dead-end-cul-de-sac-tight-rider.jpg) |
| 21:15:22 | [211522-156440a7-shot-wayland-dead-end-farm-track-rider.jpg](211522-156440a7-shot-wayland-dead-end-farm-track-rider.jpg) |
| 21:15:34 | [211534-devices-menu-after-10-steering-plate.png](211534-devices-menu-after-10-steering-plate.png) |
| 21:15:34 | [211534-devices-menu-after-11-steering-calibrating.png](211534-devices-menu-after-11-steering-calibrating.png) |
| 21:15:34 | [211534-devices-menu-after-9-devices-with-plate.png](211534-devices-menu-after-9-devices-with-plate.png) |
| 21:15:41 | [211541-156440a7-shot-wayland-dead-end-forest-track-rider.jpg](211541-156440a7-shot-wayland-dead-end-forest-track-rider.jpg) |
| 21:16:00 | [211600-156440a7-shot-wayland-dead-end-private-drive-rider.jpg](211600-156440a7-shot-wayland-dead-end-private-drive-rider.jpg) |
| 21:16:26 | [211626-scenes-f14.jpg](211626-scenes-f14.jpg) |
| 21:16:26 | [211626-scenes-f20.jpg](211626-scenes-f20.jpg) |
| 21:16:26 | [211626-scenes-f26.jpg](211626-scenes-f26.jpg) |
| 21:16:26 | [211626-scenes-f8.jpg](211626-scenes-f8.jpg) |
| 21:43:19 | [214319-156440a7-video-wayland-dead-end-tanzplatz-uturn-video.jpg](214319-156440a7-video-wayland-dead-end-tanzplatz-uturn-video.jpg) |
| 21:43:19 | [214319-156440a7-video-wayland-dead-end-tanzplatz-uturn-video.mp4](214319-156440a7-video-wayland-dead-end-tanzplatz-uturn-video.mp4) |
| 21:43:58 | [214358-dead-ends-plan-before-cul-de-sac-tight-above.jpg](214358-dead-ends-plan-before-cul-de-sac-tight-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-cul-de-sac-turning-circle-above.jpg](214358-dead-ends-plan-before-cul-de-sac-turning-circle-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-farm-track-above.jpg](214358-dead-ends-plan-before-farm-track-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-forest-track-above.jpg](214358-dead-ends-plan-before-forest-track-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-private-drive-above.jpg](214358-dead-ends-plan-before-private-drive-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-tanzplatz-above.jpg](214358-dead-ends-plan-before-tanzplatz-above.jpg) |
| 21:43:58 | [214358-dead-ends-plan-before-tanzplatz-uturn.mp4](214358-dead-ends-plan-before-tanzplatz-uturn.mp4) |
| 21:52:55 | [215255-dead-ends-plan-forest-ends.png](215255-dead-ends-plan-forest-ends.png) |
| 22:14:17 | [221417-dead-ends-plan-q6-farm-yard.png](221417-dead-ends-plan-q6-farm-yard.png) |
| 22:29:40 | [222940-tree-pits-plan-refs-01-grate-and-guard-bretten-de.jpg](222940-tree-pits-plan-refs-01-grate-and-guard-bretten-de.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-02-hoop-guard-parking-lane-berlin-de.jpg](222940-tree-pits-plan-refs-02-hoop-guard-parking-lane-berlin-de.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-03-hoop-guards-kerb-side-berlin-de.jpg](222940-tree-pits-plan-refs-03-hoop-guards-kerb-side-berlin-de.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-04-square-grate-setts-bruck-at.jpg](222940-tree-pits-plan-refs-04-square-grate-setts-bruck-at.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-05-round-grate-alcorque-barcelona-es.jpg](222940-tree-pits-plan-refs-05-round-grate-alcorque-barcelona-es.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-06-round-pit-steel-edge-barcelona-es.jpg](222940-tree-pits-plan-refs-06-round-pit-steel-edge-barcelona-es.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-07-kerb-buildout-beacons-metzingen-de.jpg](222940-tree-pits-plan-refs-07-kerb-buildout-beacons-metzingen-de.jpg) |
| 22:29:40 | [222940-tree-pits-plan-refs-08-landscaped-kerb-extension-ca.jpg](222940-tree-pits-plan-refs-08-landscaped-kerb-extension-ca.jpg) |
| 22:32:24 | [223224-tree-pits-plan-treatments.png](223224-tree-pits-plan-treatments.png) |
| 23:14:31 | [231431-4e9e845c-shot-wayland-dead-end-tanzplatz-rider.jpg](231431-4e9e845c-shot-wayland-dead-end-tanzplatz-rider.jpg) |
| 23:14:49 | [231449-4e9e845c-shot-wayland-dead-end-tanzplatz-above.jpg](231449-4e9e845c-shot-wayland-dead-end-tanzplatz-above.jpg) |
| 23:15:07 | [231507-4e9e845c-shot-wayland-dead-end-cul-de-sac-turning-circle-rider.jpg](231507-4e9e845c-shot-wayland-dead-end-cul-de-sac-turning-circle-rider.jpg) |
| 23:15:25 | [231525-4e9e845c-shot-wayland-dead-end-cul-de-sac-turning-circle-above.jpg](231525-4e9e845c-shot-wayland-dead-end-cul-de-sac-turning-circle-above.jpg) |
| 23:15:43 | [231543-4e9e845c-shot-wayland-dead-end-cul-de-sac-tight-rider.jpg](231543-4e9e845c-shot-wayland-dead-end-cul-de-sac-tight-rider.jpg) |
| 23:16:01 | [231601-4e9e845c-shot-wayland-dead-end-cul-de-sac-tight-above.jpg](231601-4e9e845c-shot-wayland-dead-end-cul-de-sac-tight-above.jpg) |
| 23:16:19 | [231619-4e9e845c-shot-wayland-dead-end-farm-track-rider.jpg](231619-4e9e845c-shot-wayland-dead-end-farm-track-rider.jpg) |
| 23:16:37 | [231637-4e9e845c-shot-wayland-dead-end-farm-track-above.jpg](231637-4e9e845c-shot-wayland-dead-end-farm-track-above.jpg) |
| 23:16:55 | [231655-4e9e845c-shot-wayland-dead-end-forest-track-rider.jpg](231655-4e9e845c-shot-wayland-dead-end-forest-track-rider.jpg) |
| 23:17:13 | [231713-4e9e845c-shot-wayland-dead-end-forest-track-above.jpg](231713-4e9e845c-shot-wayland-dead-end-forest-track-above.jpg) |
| 23:17:31 | [231731-4e9e845c-shot-wayland-dead-end-private-drive-rider.jpg](231731-4e9e845c-shot-wayland-dead-end-private-drive-rider.jpg) |
| 23:17:50 | [231750-4e9e845c-shot-wayland-dead-end-private-drive-above.jpg](231750-4e9e845c-shot-wayland-dead-end-private-drive-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-after-farm-track-above.jpg](232112-dead-ends-c1-after-farm-track-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-after-farm-track-rider.jpg](232112-dead-ends-c1-after-farm-track-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-after-forest-track-above.jpg](232112-dead-ends-c1-after-forest-track-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-after-forest-track-rider.jpg](232112-dead-ends-c1-after-forest-track-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-cul-de-sac-tight-above.jpg](232112-dead-ends-c1-compare-cul-de-sac-tight-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-cul-de-sac-tight-rider.jpg](232112-dead-ends-c1-compare-cul-de-sac-tight-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-cul-de-sac-turning-circle-above.jpg](232112-dead-ends-c1-compare-cul-de-sac-turning-circle-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-cul-de-sac-turning-circle-rider.jpg](232112-dead-ends-c1-compare-cul-de-sac-turning-circle-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-farm-track-above.jpg](232112-dead-ends-c1-compare-farm-track-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-farm-track-rider.jpg](232112-dead-ends-c1-compare-farm-track-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-forest-track-above.jpg](232112-dead-ends-c1-compare-forest-track-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-forest-track-rider.jpg](232112-dead-ends-c1-compare-forest-track-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-private-drive-above.jpg](232112-dead-ends-c1-compare-private-drive-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-private-drive-rider.jpg](232112-dead-ends-c1-compare-private-drive-rider.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-tanzplatz-above.jpg](232112-dead-ends-c1-compare-tanzplatz-above.jpg) |
| 23:21:12 | [232112-dead-ends-c1-compare-tanzplatz-rider.jpg](232112-dead-ends-c1-compare-tanzplatz-rider.jpg) |
| 23:56:09 | [235609-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg](235609-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg) |
| 23:56:37 | [235637-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg](235637-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg) |
| 23:57:05 | [235705-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg](235705-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg) |
| 23:57:33 | [235733-plants-final-s1-plants-s1-after-osm-trees-secondary-road.jpg](235733-plants-final-s1-plants-s1-after-osm-trees-secondary-road.jpg) |
| 23:58:43 | [235843-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg](235843-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg) |
| 23:59:11 | [235911-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg](235911-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg) |
| 23:59:39 | [235939-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg](235939-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg) |
