# OCW build diary – day 40, 2026-12-20

85 commits (36 merges), +13885 / −1140 lines, 460 images, 7 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:14 | `e42b5be8` (merge) | Merge origin/main into merge/text-entry-inplace (spec row 10.90) |
| 00:21 | `a6fad1eb` | Voice launcher tests: retry the fake start with fresh ports when a port was taken meanwhile |
| 01:01 | `2ad2270f` | Other riders on phones: a figure costs its changed meshes, not a whole rider model; 4/2 full on phones, one a frame; guard cuts far plants earlier (spec 10.90) |
| 01:01 | `298cc7be` (merge) | Merge origin/main into iphone-many-riders |
| 01:10 | `e9e5e858` (merge) | Merge remote-tracking branch 'origin/fix/voice-launcher-port-race' into merge/voice-launcher-port-race |
| 01:24 | `b25ab80d` | Console button in the ride's button row and an Open console box on the start page |
| 01:37 | `75566505` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 01:49 | `4072747b` (merge) | Merge origin/iphone-many-riders (spec row renumbered to 10.91) |
| 02:31 | `2dbfff9f` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 02:36 | `532695f9` | Road height solve: checkerboard block order of four colours, each colour's blocks at once within a memory budget (spec row 10.91) |
| 03:12 | `aa835b74` (merge) | Merge origin/main (spec row renumbered to 10.92) |
| 03:52 | `0425c028` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 04:40 | `18ee4ede` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 04:54 | `7180e494` (merge) | Merge origin/workshop-oak-floor (spec row renumbered to 10.94) |
| 06:22 | `37fe76fb` (merge) | Merge remote-tracking branch 'origin/main' into merge/merge-queue-1 |
| 07:09 | `a1b9580e` | One merge lane: every merge check uses marge's merge slot (leela only without marge), so one merge checks at a time (spec 11.2 *One merge lane*) |
| 07:09 | `a2ac6c09` (merge) | Merge origin/main into merge-one-lane |
| 07:21 | `89afc936` | Build dashboard: show each job by what it is (task labels, better fallback summary) |
| 07:22 | `faf6bb6d` | Merge lane: Claims takes the lane function (tests use the former two-machine choice without remote.sh) |
| 07:27 | `982c62ea` | Task label field: keep the checkout label apart |
| 08:07 | `77820d5f` | Spec: version numbers at landing (10.96) |
| 08:08 | `f31fb11a` (merge) | Merge origin/main into merge-one-lane |
| 09:06 | `7e2e53ee` | A tile crossing on a phone adds little and is admitted against the memory guard's budget before it is built (spec row next, 14 Phase 10 B7) |
| 09:37 | `ad434073` | Spec: version numbers at landing (10.97) |
| 10:11 | `3f3a8419` | Silent riders leave the room: drop a rider whose connection sent no message for 30 s |
| 10:34 | `7094a7c6` | Merge queue stage 2: batched merges run by the build dashboard (11.2 *Batched merges*) |
| 10:35 | `d02d4ddf` | Merge queue: steps after the push never send landed branches back (warnings instead) |
| 10:46 | `7f1ad387` (merge) | Merge remote-tracking branch 'origin/ghost-riders' into merge/ghost-riders |
| 10:46 | `0651391b` | Spec: version numbers at landing (10.98) |
| 11:13 | `19a21efb` (merge) | Merge branch 'merge-queue-2' into merge/merge-queue-2 |
| 11:29 | `4fadf68d` | Studio grid tests: no race with the east graph block |
| 11:34 | `956db9d9` | OCW Studio records videos: --capture and studio glide |
| 12:08 | `f54f37c3` | GPX host test: count frames, not frames per wall time |
| 13:24 | `f0d50116` | Spec: version numbers at landing (10.99) |
| 13:25 | `411f011c` | Spec row: next (no number on a branch) |
| 13:25 | `5ea4a77a` (merge) | Merge origin/main into workshop-item-names |
| 13:25 | `3f975a72` (merge) | Merge remote-tracking branch 'origin/main' into workshop-item-names |
| 13:28 | `fd2b3e53` (merge) | Merge iphone-tile-crossing (merge queue, batch 1) |
| 13:29 | `b477b676` (merge) | Merge console-button (merge queue, batch 1) |
| 13:29 | `f990e0b4` (merge) | Merge fix-studio-grid-race (merge queue, batch 1) |
| 13:29 | `3993f71e` | Spec: next rows in queue order (merge queue, batch 1) |
| 13:29 | `2861da03` | Spec: wheel contact row is a next row (numbered at landing) |
| 13:30 | `663f494f` (merge) | Merge origin/main into fix-quest-webgpu-pipeline (spec row as next) |
| 13:30 | `10f821c1` (merge) | Merge origin/main into ocwbuild-machine |
| 13:31 | `934fe691` (merge) | Merge origin/main into always-profile |
| 14:33 | `9e2cfca6` | Spec: version numbers at landing (11.00) |
| 15:01 | `7b61c84f` | Spec: socks fix row as / next / (number at landing); dressing scenes look from behind |
| 15:02 | `24b1cae5` (merge) | Merge remote-tracking branch 'origin/main' into sock-mesh-fix |
| 15:19 | `719c30ad` (merge) | Merge wheel-contact-fast (merge queue, batch 2) |
| 15:20 | `db042789` (merge) | Merge fix-quest-webgpu-pipeline (merge queue, batch 2) |
| 15:20 | `8a10e0e9` (merge) | Merge ocwbuild-machine (merge queue, batch 2) |
| 15:20 | `61ac8f2b` (merge) | Merge always-profile (merge queue, batch 2) |
| 15:20 | `91cbb0df` (merge) | Merge studio-capture-glide (merge queue, batch 2) |
| 15:20 | `6449c6d8` (merge) | Merge workshop-item-names (merge queue, batch 2) |
| 15:20 | `095ecb32` | Spec: next rows in queue order (merge queue, batch 2) |
| 16:02 | `2abfa584` | Spec: version numbers at landing (11.06, 11.05, 11.04, 11.03, 11.02, 11.01) |
| 16:33 | `c0f6980c` (merge) | Merge sock-mesh-fix (merge queue, batch 3) |
| 16:33 | `65776b45` | Spec: next rows in queue order (merge queue, batch 3) |
| 17:05 | `8b79472a` | Spec: version numbers at landing (11.07) |
| 17:32 | `1d1ac481` | Release 0.2.14 |
| 18:14 | `7eb86094` | VR: the sticks control every VR page, the globe on the right stick and the triggers, the left menu button opens the menu (stage 1 of the decision of 2026-12-20; the laser pointer is stage 2) |
| 18:36 | `96ecd91e` | Paths and tracks follow their terrain with no grade limit; every other road class may climb up to 30 % |
| 18:54 | `bc8e4630` (merge) | Merge vr-stick-control (merge queue, batch 4) |
| 18:54 | `c822fa33` | Spec: version numbers at landing (11.08) |
| 19:12 | `5b758a4a` (merge) | Merge paths-no-grade-limit (merge queue, batch 5) |
| 19:12 | `25797c3e` | Spec: next rows in queue order (merge queue, batch 5) |
| 19:25 | `f3027494` | Spec: version numbers at landing (11.09) |
| 19:34 | `1814c2d8` | README: the latest release is v0.2.14 |
| 19:51 | `9d0604f5` | VR: a laser pointer from the right controller selects in the whole menu and turns and picks on the globe (stage 2 of the decision of 2026-12-20) |
| 20:43 | `4a1c537b` (merge) | Merge vr-laser-pointer (merge queue, batch 6) |
| 20:43 | `94850d9f` | Spec: next rows in queue order (merge queue, batch 6) |
| 20:49 | `07389f48` | A room's ride shows its picture: the waiting card hands the screen back once the room is open |
| 20:52 | `2f2034d8` | E4a: forward-compatible world indexes and a minimum app version (min_app) |
| 21:01 | `7518dd9b` | No wall, railing or pillar on a road surface: bridge railings stop at junctions; a build check follows |
| 21:04 | `41004740` | Spec: version numbers at landing (11.10) |
| 21:10 | `dabfd9aa` | Bridge railings: the edge continuing the road past the abutment is not in the way |
| 21:47 | `6b0ccfa1` | The junction way picker: larger, its arms spread apart for touch; left key / button turns the choice counterclockwise, right clockwise |
| 22:30 | `9cbd3dc4` | E4a: the desktop's notices go through the ride notices (they were overwritten in the next frame) |
| 22:38 | `467dbb50` (merge) | Merge bridge-rails-junctions (merge queue, batch 7) |
| 22:38 | `cc309478` | Spec: next rows in queue order (merge queue, batch 7) |
| 23:03 | `9cae1dc7` | Junction picker: 300 x 182 with 92 px arms (room for the photo preview), down arms shortened; fix the glue test's straight check |
| 23:04 | `63928382` | Paths and tracks stay on their terrain in the height solve: no detected gap decks, their own grade and change of grade allowed |
| 23:39 | `5e9c1f90` | Spec: version numbers at landing (11.11) |
| 23:40 | `64b30d54` (merge) | Merge web-room-image-test (merge queue, batch 8) |
| 23:40 | `59520bab` | Spec: next rows in queue order (merge queue, batch 8) |

## Builds and build servers

412 build/test runs on the build machines, 139.4 h in total, 39 failed; 1437 server samples; cargo compiled 147123 crates in 53.0 h, 15.6 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 6% |
| Win11Builder | 2 | 2.3 | 2.1 | 74 | 0.0 | 0 | 98% |
| leela | 151 | 30.0 | 13.5 | 45458 | 1.5 | 8 | 79% |
| macos | 52 | 10.2 | 3.8 | 10107 | 3.3 | 6 | 90% |
| marge | 176 | 60.3 | 30.7 | 86411 | 10.7 | 19 | 100% |
| ocw-ibg-build | 31 | 36.6 | 2.9 | 5073 | 0.0 | 6 | 100% |

Failed runs:

- 00:13 leela: `for i in $(seq 40); do cargo test -p ocw-server --lib voice::launcher::tests::a_` (exit 1, log `build-log/001359-leela-3718866.log`)
- 00:14 leela: `for i in $(seq 60); do cargo test -p ocw-server --lib voice::launcher 2>&1 | gre` (exit 1, log `build-log/001421-leela-3719655.log`)
- 00:16 macos: `cc=$(scripts/find-clang.sh) || exit 1; echo "find-clang: $cc"; env $cc cargo cli` (exit 101, log `build-log/001620-macos-3724003.log`)
- 00:34 macos: `/bin/sh -c 'cc=$(scripts/find-clang.sh) || exit 1; echo "find-clang: $cc"; env $` (exit 101, log `build-log/003455-macos-3763552.log`)
- 00:24 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/002441-leela-3739893.log`)
- 03:47 marge: `OCW_TP_NAME=bf-proof-2pass OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/tw` (exit 2, log `build-log/034742-marge-289917.log`)
- 07:01 macos: `/bin/sh -c "python3 -m unittest scripts/test_merge_check.py 2>&1 | tail -30"` (exit 255, log `build-log/070121-macos-1147372.log`)
- 07:57 macos: `cargo clippy -p ocw-render -p ocw-web --all-targets -- -D warnings && cargo test` (exit 101, log `build-log/075716-macos-1370439.log`)
- 07:51 marge: `mkdir -p test-output/tile-crossing && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/075135-marge-1359263.log`)
- 08:28 marge: `mkdir -p test-output/tile-crossing && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/082838-marge-1496547.log`)
- 08:41 marge: `mkdir -p test-output/tile-crossing && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/084133-marge-1518575.log`)
- 08:54 marge: `mkdir -p test-output/tile-crossing && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/085449-marge-1538742.log`)
- 08:54 macos: `cargo clippy -p ocw-render -p ocw-web --all-targets -- -D warnings && cargo test` (exit 101, log `build-log/085456-macos-1539088.log`)
- 08:55 marge: `mkdir -p test-output/tile-crossing && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/085534-marge-1540329.log`)
- 10:33 leela: `set -e; python3 scripts/test_merge_queue.py 2>&1 | tail -3; python3 tools/build-` (exit 1, log `build-log/103335-leela-1843298.log`)
- 11:16 leela: `cargo clippy -p ocw-studio -p ocw-render -p ocw-desktop --all-targets -- -D warn` (exit 101, log `build-log/111603-leela-2041403.log`)
- 11:18 leela: `cargo clippy -p ocw-studio -p ocw-render -p ocw-desktop --all-targets -- -D warn` (exit 101, log `build-log/111835-leela-2045610.log`)
- 11:06 marge: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/110659-marge-1965328.log`)
- 13:25 marge: `scripts/render-scenes.sh --out test-output/scenes/2026-12-20-132546 --scenes ../` (exit 1, log `build-log/132546-marge-2320795.log`)
- 14:43 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/144343-ocw-ibg-build-2478776.log`)
- 14:45 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/144545-ocw-ibg-build-2481156.log`)
- 14:52 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/145217-ocw-ibg-build-2488574.log`)
- 14:43 marge: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/144344-marge-2478927.log`)
- 14:54 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/145417-ocw-ibg-build-2492481.log`)
- 15:00 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/150019-ocw-ibg-build-2503944.log`)
- 15:02 ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl` (exit 1, log `build-log/150250-ocw-ibg-build-2566656.log`)
- 18:53 leela: `OCW_SHOTS_OUT=$HOME/ocw-two-pass/liechtenstein-nogl-20261220/shots scripts/grid-` (exit 1, log `build-log/185358-leela-3370081.log`)
- 18:36 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/183658-marge-3351272.log`)
- 19:25 leela: `cargo run --release -q -p ocw-render --example walls-on-roads -- $HOME/ocw-two-p` (exit 101, log `build-log/192521-leela-3484813.log`)
- 17:07 marge: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_VERSION=bf-north-20261220-p01 O` (exit 143, log `build-log/170738-marge-3062291.log`)
- 20:30 macos: `cargo fmt --all -- --check; cargo test -p ocw-world --lib grid 2>&1 | tail -40; ` (exit 255, log `build-log/203050-macos-3644987.log`)
- 20:29 marge: `OCW_AUDIO=off python3 scripts/test-web-room-image.py --url https://ocw-test.newk` (exit 1, log `build-log/202946-marge-3643059.log`)
- 20:35 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --en` (exit 1, log `build-log/203510-marge-3655044.log`)
- 20:35 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --en` (exit 1, log `build-log/203515-marge-3655240.log`)
- 20:37 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --en` (exit 1, log `build-log/203723-marge-3660115.log`)
- 20:45 marge: `python3 -m unittest -q scripts/test_web_scripts.py 2>&1 | tail -3; cd scripts &&` (exit 1, log `build-log/204542-marge-3674360.log`)
- 20:46 marge: `python3 scripts/test-web-room-wait.py --out test-output/web-room-wait --only ope` (exit 1, log `build-log/204642-marge-3676347.log`)
- 20:45 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --en` (exit 1, log `build-log/204545-marge-3674621.log`)
- 21:47 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/214720-marge-3814397.log`)

Longest runs:

- 575 min on ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl`
- 157 min on marge: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_VERSION=bf-north-20261220-p01 O`
- 143 min on ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl`
- 139 min on ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl`
- 128 min on ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl`

## Token usage

632.1 M tokens in 3,612 model messages (output 1.8 M, cache reads 594.5 M, cache writes 35.8 M, uncached input 8 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 369.7 M | 1.0 M | 2,098 |
| Worlds & terrain | 79.0 M | 265 k | 433 |
| Build, release & infra | 76.2 M | 204 k | 450 |
| Planning & spec | 56.0 M | 196 k | 249 |
| Riders & bikes | 32.0 M | 100 k | 193 |
| Art project | 6.3 M | 25 k | 51 |
| UI & menus | 6.1 M | 24 k | 58 |
| Materials & look | 5.2 M | 13 k | 52 |
| Audio & voice | 1.8 M | 10 k | 28 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| coordination: [{'text': "Now when all three are done and we have also photos for that places a… | Other | 40.2 M | 93 k |
| agent: VR laser pointer (stage 2) | Planning & spec | 35.5 M | 133 k |
| agent: iPhone tile-crossing memory spike | Other | 33.4 M | 93 k |
| agent: Los Batanes paths lifted 57 m | Other | 31.3 M | 77 k |
| agent: Bridge railings cut back at junctions | Worlds & terrain | 30.9 M | 101 k |
| agent: Junction way picker: touch + rotate keys | Other | 30.7 M | 118 k |
| agent: Paths: no grade limit in solve | Other | 28.3 M | 76 k |
| coordination: [{'text': 'about our conversation earlier, firther optimizing the region buildin… | Build, release & infra | 26.7 M | 64 k |
| agent: Invisible paths after the fix | Other | 22.0 M | 57 k |
| agent: E4a: forward-compatible world format | Worlds & terrain | 21.7 M | 69 k |
| coordination: [{'text': 'whats the hostname of the mac and which command should i run to move … | Build, release & infra | 21.5 M | 40 k |
| agent: VR stick control everywhere (stage 1) | Planning & spec | 20.5 M | 64 k |
| agent: Rooms on ocw-test: no image | Other | 17.7 M | 45 k |
| agent: Tenerife two-pass test build | Worlds & terrain | 17.6 M | 55 k |
| coordination: [{'text': 'i dont see the paths. you have to take the image from an angle so tha… | Other | 17.2 M | 29 k |
| agent: Andorra roundabout walls: investigate | Other | 16.0 M | 53 k |
| agent: Studio video: east-west flight | Other | 15.4 M | 51 k |
| agent: Server drops ghost riders | Riders & bikes | 15.2 M | 58 k |
| agent: iPhone crash with 40 riders | Riders & bikes | 14.9 M | 35 k |
| agent: Day video 2026-12-19 | Other | 14.3 M | 28 k |
| agent: Fix holes at the sock tops | Other | 10.9 M | 17 k |
| agent: Merge queue stage 2a: batches | Other | 10.3 M | 72 k |
| agent: Merge always-profile | Other | 9.4 M | 22 k |
| agent: Andorra two-pass test build | Build, release & infra | 8.4 M | 40 k |
| agent: Liechtenstein two-pass test build | Worlds & terrain | 8.2 M | 38 k |
| agent: Name every workshop item | Other | 6.9 M | 8 k |
| coordination: [{'text': 'can u show me the build and merge times table again?', 'type': 'text'… | Build, release & infra | 6.7 M | 20 k |
| agent: Merge ocwbuild-machine | Build, release & infra | 6.6 M | 15 k |
| coordination | Art project | 6.3 M | 25 k |
| coordination: [{'text': 'what would the merge queue 1 change now and do we still need it?', 't… | Other | 5.9 M | 12 k |
| agent: Merge fix-quest-webgpu-pipeline | Other | 5.7 M | 12 k |
| agent: Dashboard: readable task labels | UI & menus | 5.7 M | 22 k |
| agent: Merge console-button | Other | 5.4 M | 13 k |
| agent: Merge wheel-contact-fast | Materials & look | 5.2 M | 13 k |
| coordination: [{'text': 'can you recird the video of the studio flying east to west?', 'type':… | Other | 5.1 M | 10 k |
| agent: Merge text-entry-inplace | Other | 5.0 M | 10 k |
| agent: Checkerboard height solve | Other | 4.5 M | 13 k |
| coordination: create pictures of the paths that are 19 or 20 meters away from the on height pr… | Other | 4.5 M | 10 k |
| agent: bf-proof trial with checkerboard | Other | 4.4 M | 17 k |
| agent: Console button and open-console option | Other | 3.8 M | 6 k |

## CO2 footprint (estimate)

**≈ 18 kg CO2e (3.8–96)** – about as much as what a young tree takes up in 3.1 years. 49 kWh (14–214). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 41 | 16 | 2.4–90 |
| Build machines and coordinator | 8.1 | 2.8 | 1.4–5.8 |
| **Total** | 49 | 18 | 3.8–96 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 1.9 busy | 0.25 | 0.086 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 17.6 busy | 1.3 | 0.45 |
| macos | 6.7 busy | 0.20 | 0.069 |
| marge | 23.6 busy | 3.5 | 1.2 |
| ocw-ibg-build | 22.0 busy | 2.2 | 0.76 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 9.1 (1.5–52) |
| Worlds & terrain | 2.1 (0.35–11) |
| Build, release & infra | 1.7 (0.26–10) |
| Planning & spec | 1.3 (0.18–7.6) |
| Riders & bikes | 0.82 (0.14–4.6) |
| Materials & look | 0.22 (0.052–1.00) |
| UI & menus | 0.17 (0.030–0.91) |
| Art project | 0.15 (0.022–0.86) |
| Audio & voice | 0.073 (0.017–0.33) |

## Prompts

10 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:05 | [{'text': 'whats the hostname of the mac and which command should i run to move the old c++ headers?', 'type': 'text'}] |
| 06:20 | [{'text': 'can u show me the build and merge times table again?', 'type': 'text'}] |
| 06:51 | [{'text': 'what would the merge queue 1 change now and do we still need it?', 'type': 'text'}] |
| 07:16 | [{'text': 'about our conversation earlier, firther optimizing the region building, ist the more potential?', 'type': 'text'}] |
| 11:09 | [{'text': 'can you recird the video of the studio flying east to west?', 'type': 'text'}] |
| 13:17 | What's the status of the Black Forest map build? |
| 13:21 | create pictures of the paths that are 19 or 20 meters away from the on height profile. |
| 17:04 | [{'text': "Now when all three are done and we have also photos for that places and pictures, and also investigate the biggest deviations. On |
| 20:26 | [{'type': 'text', 'text': '<pasted_content id="1119">\ndocument:\n[pasted page log left out] |
| 20:29 | [{'text': 'i dont see the paths. you have to take the image from an angle so that the camera points to the path from above and it euns theou |

## Features

22 spec versions added, 7 landed by a merge; 0 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 10.90 | Text fields are typed in place | 01:37 `75566505` (merge) | – |
| 10.91 | The road height solve runs its 16 km blocks as a checkerboard of four colours, all blocks… | 03:52 `0425c028` (merge) | – |
| 10.92 | Other riders on phones | 04:40 `18ee4ede` (merge) | – |
| 10.93 | ocw-portrait serve no longer renders frames while it has no job | 04:40 `18ee4ede` (merge) | – |
| 10.94 | The workshop has a wooden oak floor | 04:54 `7180e494` (merge) | – |
| 10.95 | The merge queue, stage 1 | 07:09 `a2ac6c09` (merge) | – |
| 10.96 | The build dashboard shows each job by what it is | 08:08 `f31fb11a` (merge) | – |
| 10.97 | One merge lane | 09:37 `ad434073` | – |
| 10.98 | Silent riders leave the room | 10:46 `0651391b` | – |
| 10.99 | The merge queue, stage 2 | 13:24 `f0d50116` | – |
| 11.00 | A tile crossing on a phone adds little and is admitted against the memory guard's budget… | 14:33 `9e2cfca6` | – |
| 11.01 | Slow tests are profiled and split | 16:02 `2abfa584` | – |
| 11.02 | A WebGPU pipeline that fails in the GPU driver no longer stops the browser ride's picture | 16:02 `2abfa584` | – |
| 11.03 | A third Linux build machine, ocw-ibg-build | 16:02 `2abfa584` | – |
| 11.04 | Every build and test run records its profile | 16:02 `2abfa584` | – |
| 11.05 | OCW Studio records videos | 16:02 `2abfa584` | – |
| 11.06 | Every item of the workshop and the dressing room shows a name on its tile | 16:02 `2abfa584` | – |
| 11.07 | Socks are closed and round all the way up to their top edge | 17:05 `8b79472a` | – |
| 11.08 | VR: a laser pointer for the whole menu, the sticks control every VR page, the globe on th… | 18:54 `c822fa33` | – |
| 11.09 | Paths and tracks follow their terrain with no grade limit | 19:25 `f3027494` | – |
| 11.10 | VR: a laser pointer from the right controller selects in the whole menu and turns and pic… | 21:04 `41004740` | – |
| 11.11 | No wall, railing or pillar on a road surface | 23:39 `5e9c1f90` | – |

Releases:

- 19:34 v0.2.14 (pre-release)

## Agent jobs

48 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Fix flaky voice launcher port test | ab09abe4 | 00:08 | 01:54 | merged |  |  |
| Split and profile the junction test | a1eeb70c | 00:32 | 00:32 | reported |  |  |
| Merge wheel-contact-fast | ac8d410d | 00:32 | 13:30 | reported |  |  |
| Merge voice-launcher-port-race | a7ef9f7b | 01:10 | 01:54 | merged |  |  |
| Merge text-entry-inplace | a2711614 | 01:15 | 01:15 | merged |  |  |
| Console button and open-console option | a8bf6248 | 01:39 | 01:39 | reported |  |  |
| Merge console-button | a4c7049c | 01:39 |  | started |  |  |
| iPhone crash with 40 riders | a546ae08 | 01:49 | 01:49 | reported |  |  |
| Merge iphone-many-riders | a19b98f8 | 01:49 | 05:02 | merged |  | `aa835b74` |
| Checkerboard height solve | a1a9f513 | 02:58 | 02:59 | merged |  |  |
| Merge checkerboard-solve | a02eb809 | 02:58 | 02:59 | merged |  |  |
| bf-proof trial build with checkerboard solve | a881f078 | 02:59 | 04:39 | reported |  |  |
| BF north rebuild (step 4) | a5d312f9 | 04:39 | 20:01 | reported |  |  |
| Day video 2026-12-19 | a6d8b6dd | 04:40 | 06:52 | reported |  |  |
| Oak wood floor in the workshop | a8b7f89d | 04:53 | 04:53 | reported |  |  |
| Merge workshop-oak-floor | a47f23a4 | 04:53 | 05:52 | merged |  | `7180e494` |
| Merge portrait-idle-cpu | ab23411e | 05:19 | 05:19 | merged |  | `18ee4ede` |
| Merge merge-queue-1 | afadbcef | 07:09 | 07:09 | merged |  | `37fe76fb` |
| Dashboard: readable task labels | ac194b9b | 07:15 | 08:07 | reported |  |  |
| iPhone tile-crossing memory spike | a5091afb | 07:45 | 09:38 | reported |  |  |
| Merge dashboard-task-labels | af8f2636 | 08:07 | 08:08 | merged |  | `77820d5f` |
| one merge lane | coordina | 09:37 | 09:37 | merged |  |  |
| merge iphone-tile-crossing | a370d1e6 | 09:38 |  | started |  |  |
| ghost riders liveness | a47e8901 | 09:50 | 10:46 | reported |  |  |
| merge queue stage 2a: batched merges | a35b1cf0 | 10:23 | 13:26 | merged |  |  |
| merge ghost-riders | a49ac6d6 | 10:46 | 10:50 | merged |  |  |
| Studio video: east-west flight (capture + glide) | a02cf4d3 | 11:10 | 14:59 | reported |  |  |
| Merge fix-quest-webgpu-pipeline | aa78b0a0 | 13:30 | 13:30 | reported |  |  |
| Merge ocwbuild-machine | a1278915 | 13:31 | 13:31 | reported |  |  |
| Merge always-profile | a933c899 | 13:31 | 13:31 | reported |  |  |
| Name every workshop item | adfea43b | 15:01 | 15:01 | reported |  |  |
| Fix holes at the sock tops | a6f4ac3d | 15:50 | 15:50 | reported |  |  |
| Liechtenstein two-pass test build | a6f8542a | 17:05 | 17:53 | reported |  |  |
| Release 0.2.14 | a7e534aa | 17:32 | 19:35 | reported |  |  |
| VR stick control everywhere (stage 1) | ad880002 | 17:42 | 19:12 | merged |  |  |
| Andorra two-pass test build | ab465553 | 17:53 | 19:04 | reported |  |  |
| Paths: no grade limit in solve | ae47a398 | 18:07 | 19:49 | merged |  |  |
| Tenerife two-pass test build | a2ca5b41 | 19:04 | 22:38 | reported |  |  |
| VR laser pointer (stage 2) | a936a896 | 19:12 | 21:29 | merged |  |  |
| Andorra roundabout walls: investigate | a1005800 | 19:19 | 20:28 | reported |  |  |
| Invisible paths after the fix | a7a7a053 | 19:23 | 20:23 | reported |  |  |
| Re-sign LI/AD grids for ocw-test | a91e23c7 | 19:49 | 20:03 | reported |  |  |
| E4a: forward-compatible world format | a6fbcaaf | 20:21 | 23:58 | reported |  |  |
| Sign relaxed LI/AD for ocw-test | ac74a7de | 20:29 | 20:33 | reported |  |  |
| Bridge railings cut back at junctions | a1f58ef8 | 20:32 | 22:38 | reported |  |  |
| Junction way picker: touch + rotate keys | ac720a2b | 20:35 | 23:42 | reported |  |  |
| Rooms on ocw-test: no image | a01887a0 | 21:50 | 21:50 | reported |  |  |
| Los Batanes paths lifted 57 m | ab228fb5 | 22:39 |  | started |  |  |

## Incidents

159 collected (disk-full 5, janitor-delete 100, machine-offline 21, machine-online 20, runs-failed 1, unit-failed 12), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | disk-full | leela | disk home on leela at 94 % |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:08 | janitor-delete | marge | janitor delete OCW-fix-ios-ride-memory/target (4.8 GB) |
| 00:29 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 00:29 | janitor-delete | leela | janitor delete OCW-iosmem-before/target (4.8 GB) |
| 00:29 | janitor-delete | leela | janitor delete OCW-worktree-agent-a935b7ea6b2571a43/target (6.1 GB) |
| 00:29 | janitor-delete | leela | janitor delete OCW-sock-mesh-fix/target (80.8 GB) |
| 00:29 | janitor-delete | leela | janitor delete OCW-workshop-item-names/target (67.6 GB) |
| 00:41 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 00:42 | machine-online | Win11Builder | Win11Builder back online |
| 01:09 | janitor-delete | marge | janitor delete OCW-janitor-one-hour/target (36.8 GB) |
| 01:09 | janitor-delete | marge | janitor delete OCW-text-entry-inplace/target (36.5 GB) |
| 01:11 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 01:14 | disk-full | leela | disk home on leela at 90 % |
| 01:14 | machine-online | Win11Builder | Win11Builder back online |
| 01:17 | machine-offline | macos | macos unreachable (no route to host) |
| 01:24 | janitor-delete | marge | janitor copy OCW-text-entry-inplace (0.0 GB) |
| 01:29 | janitor-delete | leela | janitor delete OCW-janitor-one-hour/target (3.4 GB) |
| 01:29 | janitor-delete | leela | janitor delete OCW-text-entry-inplace/target (49.0 GB) |
| 01:29 | janitor-delete | leela | janitor delete OCW-fix-quest-webgpu-pipeline/target (53.1 GB) |
| 01:31 | machine-online | macos | macos back online |
| 01:32 | janitor-delete | leela | janitor delete OCW-text-entry-inplace (0.1 GB) |
| 01:32 | janitor-delete | marge | janitor delete OCW-text-entry-inplace (0.1 GB) |
| 01:34 | machine-offline | macos | macos unreachable (no route to host) |
| 01:49 | machine-online | macos | macos back online |
| 01:50 | janitor-delete | macos | janitor failed OCW-text-entry-inplace/target (23.0 GB) |
| 01:50 | janitor-delete | macos | janitor delete OCW/target (2.9 GB) |
| 01:53 | janitor-delete | leela | janitor delete OCW-fix-voice-launcher-port-race (47.4 GB) |
| 01:53 | janitor-delete | marge | janitor delete OCW-fix-voice-launcher-port-race (23.2 GB) |
| 01:53 | janitor-delete | macos | janitor delete OCW-fix-voice-launcher-port-race (0.8 GB) |
| 01:53 | machine-offline | macos | macos unreachable (timeout) |
| 02:09 | janitor-delete | marge | janitor delete OCW/target (3.9 GB) |
| 02:09 | machine-online | macos | macos back online |
| 02:44 | machine-offline | macos | macos unreachable (no route to host) |
| 02:58 | janitor-delete | ocw-ibg-build | janitor delete OCW-checkerboard-solve (3.3 GB) |
| 02:59 | machine-online | macos | macos back online |
| 03:09 | janitor-delete | marge | janitor delete OCW/target (0.9 GB) |
| 03:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:32 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:35 | machine-online | Win11Builder | Win11Builder back online |
| 03:42 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:52 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:57 | janitor-delete | macos | janitor delete OCW-text-entry-inplace/target.ocw-gc.7455 (0.0 GB) |
| 04:02 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:24 | janitor-delete | marge | janitor copy OCW-iphone-many-riders (0.0 GB) |
| 04:33 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:57 | janitor-delete | macos | janitor delete OCW-checkerboard-solve/target (5.5 GB) |
| 04:57 | janitor-delete | macos | janitor failed OCW-iphone-many-riders/target (16.8 GB) |
| 05:02 | janitor-delete | leela | janitor delete OCW-iphone-many-riders (48.8 GB) |
| 05:02 | janitor-delete | marge | janitor delete OCW-iphone-many-riders (26.8 GB) |
| 05:02 | janitor-delete | macos | janitor delete OCW-iphone-many-riders (0.1 GB) |
| 05:10 | janitor-delete | marge | janitor delete OCW-checkerboard-solve/target (3.4 GB) |
| 05:18 | janitor-delete | leela | janitor delete OCW-merge-portrait-idle-cpu (3.5 GB) |
| 05:29 | janitor-delete | leela | janitor delete OCW-checkerboard-solve/target (39.5 GB) |
| 06:10 | janitor-delete | marge | janitor delete OCW-workshop-oak-floor/target (57.9 GB) |
| 06:10 | janitor-delete | marge | janitor delete OCW/target (0.0 GB) |
| 06:30 | janitor-delete | leela | janitor delete OCW-workshop-oak-floor/target (29.0 GB) |
| 06:31 | janitor-delete | leela | janitor copy OCW-workshop-oak-floor (0.0 GB) |
| 06:31 | janitor-delete | marge | janitor copy OCW-workshop-oak-floor (0.0 GB) |
| 06:47 | machine-offline | macos | macos unreachable (no route to host) |

## Media

| Time | File |
|---|---|
| 00:23:22 | [002322-web-console-web-console-desktop-panel.png](002322-web-console-web-console-desktop-panel.png) |
| 00:23:22 | [002322-web-console-web-console-desktop-row.png](002322-web-console-web-console-desktop-row.png) |
| 00:23:22 | [002322-web-console-web-console-desktop-start.png](002322-web-console-web-console-desktop-start.png) |
| 00:23:22 | [002322-web-console-web-console-phone-panel.png](002322-web-console-web-console-phone-panel.png) |
| 00:23:22 | [002322-web-console-web-console-phone-row.png](002322-web-console-web-console-phone-row.png) |
| 00:23:22 | [002322-web-console-web-console-phone-start.png](002322-web-console-web-console-phone-start.png) |
| 00:47:36 | [004736-riders-memory-riders-memory-webkit-10.jpg](004736-riders-memory-riders-memory-webkit-10.jpg) |
| 00:47:36 | [004736-riders-memory-riders-memory-webkit-20.jpg](004736-riders-memory-riders-memory-webkit-20.jpg) |
| 00:47:36 | [004736-riders-memory-riders-memory-webkit-40.jpg](004736-riders-memory-riders-memory-webkit-40.jpg) |
| 00:50:42 | [005042-riders-memory-riders-memory-webkit-10.jpg](005042-riders-memory-riders-memory-webkit-10.jpg) |
| 00:50:42 | [005042-riders-memory-riders-memory-webkit-20.jpg](005042-riders-memory-riders-memory-webkit-20.jpg) |
| 00:50:42 | [005042-riders-memory-riders-memory-webkit-40.jpg](005042-riders-memory-riders-memory-webkit-40.jpg) |
| 00:53:59 | [005359-riders-memory-riders-memory-chromium-10.jpg](005359-riders-memory-riders-memory-chromium-10.jpg) |
| 00:53:59 | [005359-riders-memory-riders-memory-chromium-20.jpg](005359-riders-memory-riders-memory-chromium-20.jpg) |
| 00:53:59 | [005359-riders-memory-riders-memory-chromium-40.jpg](005359-riders-memory-riders-memory-chromium-40.jpg) |
| 01:00:30 | [010030-riders-pictures-riders-memory-webkit-1-40.jpg](010030-riders-pictures-riders-memory-webkit-1-40.jpg) |
| 04:30:54 | [043054-2026-12-20-bf-proof-checkerboard-bp-herrenalb.jpg](043054-2026-12-20-bf-proof-checkerboard-bp-herrenalb.jpg) |
| 04:31:08 | [043108-2026-12-20-bf-proof-checkerboard-bp-dobel.jpg](043108-2026-12-20-bf-proof-checkerboard-bp-dobel.jpg) |
| 04:31:21 | [043121-2026-12-20-bf-proof-checkerboard-bp-hairpin-dobel.jpg](043121-2026-12-20-bf-proof-checkerboard-bp-hairpin-dobel.jpg) |
| 04:31:35 | [043135-2026-12-20-bf-proof-checkerboard-bp-hairpin-east.jpg](043135-2026-12-20-bf-proof-checkerboard-bp-hairpin-east.jpg) |
| 04:31:49 | [043149-2026-12-20-bf-proof-checkerboard-bp-hairpin-west.jpg](043149-2026-12-20-bf-proof-checkerboard-bp-hairpin-west.jpg) |
| 04:32:03 | [043203-2026-12-20-bf-proof-checkerboard-bp-cut-lat48.80-lon8.46.jpg](043203-2026-12-20-bf-proof-checkerboard-bp-cut-lat48.80-lon8.46.jpg) |
| 04:32:16 | [043216-2026-12-20-bf-proof-checkerboard-bp-junction-near-cut.jpg](043216-2026-12-20-bf-proof-checkerboard-bp-junction-near-cut.jpg) |
| 04:32:30 | [043230-2026-12-20-bf-proof-checkerboard-bp-blockline-x4000.jpg](043230-2026-12-20-bf-proof-checkerboard-bp-blockline-x4000.jpg) |
| 04:32:43 | [043243-2026-12-20-bf-proof-checkerboard-bp-blockline-x-4000.jpg](043243-2026-12-20-bf-proof-checkerboard-bp-blockline-x-4000.jpg) |
| 04:32:57 | [043257-2026-12-20-bf-proof-checkerboard-bp-blockline-z5000.jpg](043257-2026-12-20-bf-proof-checkerboard-bp-blockline-z5000.jpg) |
| 04:33:11 | [043311-2026-12-20-bf-proof-checkerboard-bp-blockline-z-3000.jpg](043311-2026-12-20-bf-proof-checkerboard-bp-blockline-z-3000.jpg) |
| 04:33:46 | [043346-2026-12-20-bf-proof-checkerboard-bp-ride-over-cut.jpg](043346-2026-12-20-bf-proof-checkerboard-bp-ride-over-cut.jpg) |
| 04:34:06 | [043406-2026-12-20-bf-proof-checkerboard-bp-ride-over-cut.mp4](043406-2026-12-20-bf-proof-checkerboard-bp-ride-over-cut.mp4) |
| 04:34:57 | [043457-2026-12-20-bf-proof-checkerboard-noon-bp-herrenalb.jpg](043457-2026-12-20-bf-proof-checkerboard-noon-bp-herrenalb.jpg) |
| 04:35:11 | [043511-2026-12-20-bf-proof-checkerboard-noon-bp-dobel.jpg](043511-2026-12-20-bf-proof-checkerboard-noon-bp-dobel.jpg) |
| 04:35:25 | [043525-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-dobel.jpg](043525-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-dobel.jpg) |
| 04:35:39 | [043539-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-east.jpg](043539-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-east.jpg) |
| 04:35:53 | [043553-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-west.jpg](043553-2026-12-20-bf-proof-checkerboard-noon-bp-hairpin-west.jpg) |
| 04:36:07 | [043607-2026-12-20-bf-proof-checkerboard-noon-bp-cut-lat48.80-lon8.46.jpg](043607-2026-12-20-bf-proof-checkerboard-noon-bp-cut-lat48.80-lon8.46.jpg) |
| 04:36:21 | [043621-2026-12-20-bf-proof-checkerboard-noon-bp-junction-near-cut.jpg](043621-2026-12-20-bf-proof-checkerboard-noon-bp-junction-near-cut.jpg) |
| 04:36:34 | [043634-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-x4000.jpg](043634-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-x4000.jpg) |
| 04:36:47 | [043647-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-x-4000.jpg](043647-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-x-4000.jpg) |
| 04:37:01 | [043701-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-z5000.jpg](043701-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-z5000.jpg) |
| 04:37:14 | [043714-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-z-3000.jpg](043714-2026-12-20-bf-proof-checkerboard-noon-bp-blockline-z-3000.jpg) |
| 04:37:48 | [043748-2026-12-20-bf-proof-checkerboard-noon-bp-ride-over-cut.jpg](043748-2026-12-20-bf-proof-checkerboard-noon-bp-ride-over-cut.jpg) |
| 04:38:09 | [043809-2026-12-20-bf-proof-checkerboard-noon-bp-ride-over-cut.mp4](043809-2026-12-20-bf-proof-checkerboard-noon-bp-ride-over-cut.mp4) |
| 04:49:17 | [044917-981398d2-shot-wayland-workshop-oak-stand.jpg](044917-981398d2-shot-wayland-workshop-oak-stand.jpg) |
| 04:49:29 | [044929-981398d2-shot-wayland-workshop-oak-overview.jpg](044929-981398d2-shot-wayland-workshop-oak-overview.jpg) |
| 04:49:44 | [044944-981398d2-shot-wayland-workshop-oak-dressing.jpg](044944-981398d2-shot-wayland-workshop-oak-dressing.jpg) |
| 04:50:23 | [045023-oak-floor-compare-desktop-dressing-before-after.jpg](045023-oak-floor-compare-desktop-dressing-before-after.jpg) |
| 04:50:23 | [045023-oak-floor-compare-desktop-overview-before-after.jpg](045023-oak-floor-compare-desktop-overview-before-after.jpg) |
| 04:50:23 | [045023-oak-floor-compare-desktop-stand-before-after.jpg](045023-oak-floor-compare-desktop-stand-before-after.jpg) |
| 04:50:23 | [045023-oak-floor-compare-phone390-webgpu-dressing-room-before-after.jpg](045023-oak-floor-compare-phone390-webgpu-dressing-room-before-after.jpg) |
| 04:50:23 | [045023-oak-floor-compare-phone390-webgpu-workshop-before-after.jpg](045023-oak-floor-compare-phone390-webgpu-workshop-before-after.jpg) |
| 04:50:24 | [045024-oak-floor-compare-phone390-webgl2-dressing-room-before-after.jpg](045024-oak-floor-compare-phone390-webgl2-dressing-room-before-after.jpg) |
| 04:50:24 | [045024-oak-floor-compare-phone390-webgl2-workshop-before-after.jpg](045024-oak-floor-compare-phone390-webgl2-workshop-before-after.jpg) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-1min.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-1min.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-2min.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-2min.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-3min.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-3min.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-4min.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-4min.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-5min.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-5min.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-end.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-end.png) |
| 08:04:25 | [080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-start.png](080425-marge-OCW-iphone-tile-crossing-tile-crossing-before-start.png) |
| 08:22:09 | [082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-1min.png](082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-1min.png) |
| 08:22:09 | [082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-2min.png](082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-2min.png) |
| 08:22:09 | [082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-3min.png](082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-3min.png) |
| 08:22:09 | [082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-4min.png](082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-4min.png) |
| 08:22:09 | [082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-5min.png](082209-marge-OCW-iphone-tile-crossing-tile-crossing-before-5min.png) |
| 08:22:09 | [082209-marge-iphone-tile-crossing-before-crossing1.png](082209-marge-iphone-tile-crossing-before-crossing1.png) |
| 08:22:09 | [082209-marge-iphone-tile-crossing-before-crossing2.png](082209-marge-iphone-tile-crossing-before-crossing2.png) |
| 08:22:09 | [082209-marge-iphone-tile-crossing-before-crossing3.png](082209-marge-iphone-tile-crossing-before-crossing3.png) |
| 08:22:09 | [082209-marge-iphone-tile-crossing-before-end.png](082209-marge-iphone-tile-crossing-before-end.png) |
| 08:22:09 | [082209-marge-iphone-tile-crossing-before-start.png](082209-marge-iphone-tile-crossing-before-start.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-1min.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-1min.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-2min.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-2min.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-3min.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-3min.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-4min.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-4min.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-5min.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-5min.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing1.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing1.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing2.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing2.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing3.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-crossing3.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-end.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-end.png) |
| 08:34:22 | [083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-start.png](083422-marge-OCW-iphone-tile-crossing-tile-crossing-after-start.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-1min.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-1min.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-2min.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-2min.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-3min.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-3min.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-4min.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-4min.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-5min.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-5min.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-crossing1.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-crossing1.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-crossing2.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-crossing2.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-end.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-end.png) |
| 08:47:32 | [084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-start.png](084732-marge-OCW-iphone-tile-crossing-tile-crossing-after2-start.png) |
| 09:00:10 | [090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-1min.png](090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-1min.png) |
| 09:00:10 | [090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-2min.png](090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-2min.png) |
| 09:00:10 | [090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-3min.png](090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-3min.png) |
| 09:00:10 | [090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-4min.png](090010-marge-OCW-iphone-tile-crossing-tile-crossing-after3-4min.png) |
| 09:00:10 | [090010-marge-iphone-tile-crossing-after3-crossing1.png](090010-marge-iphone-tile-crossing-after3-crossing1.png) |
| 09:00:10 | [090010-marge-iphone-tile-crossing-after3-crossing2.png](090010-marge-iphone-tile-crossing-after3-crossing2.png) |
| 09:00:10 | [090010-marge-iphone-tile-crossing-after3-crossing3.png](090010-marge-iphone-tile-crossing-after3-crossing3.png) |
| 09:00:10 | [090010-marge-iphone-tile-crossing-after3-end.png](090010-marge-iphone-tile-crossing-after3-end.png) |
| 09:00:10 | [090010-marge-iphone-tile-crossing-after3-start.png](090010-marge-iphone-tile-crossing-after3-start.png) |
| 09:05:58 | [090558-marge-iphone-tile-crossing-crossing1-before-after.png](090558-marge-iphone-tile-crossing-crossing1-before-after.png) |
| 13:28:15 | [132815-studio-glide-check.jpg](132815-studio-glide-check.jpg) |
| 13:28:15 | [132815-studio-glide-studio-glide-bf-north-1280.mp4](132815-studio-glide-studio-glide-bf-north-1280.mp4) |
| 13:28:15 | [132815-studio-glide-studio-glide-bf-north.jpg](132815-studio-glide-studio-glide-bf-north.jpg) |
| 13:28:15 | [132815-studio-glide-studio-glide-bf-north.mp4](132815-studio-glide-studio-glide-bf-north.mp4) |
| 13:29:14 | [132914-346b5df2-dirty-shot-wayland-socks-dressing-back-a-tall.jpg](132914-346b5df2-dirty-shot-wayland-socks-dressing-back-a-tall.jpg) |
| 13:29:42 | [132942-346b5df2-dirty-shot-wayland-socks-dressing-back-b-standard.jpg](132942-346b5df2-dirty-shot-wayland-socks-dressing-back-b-standard.jpg) |
| 13:30:11 | [133011-346b5df2-dirty-shot-wayland-socks-dressing-back-b-aero.jpg](133011-346b5df2-dirty-shot-wayland-socks-dressing-back-b-aero.jpg) |
| 14:43:27 | [144327-3f975a72-shot-wayland-names-hair-phone.jpg](144327-3f975a72-shot-wayland-names-hair-phone.jpg) |
| 14:43:38 | [144338-3f975a72-shot-wayland-names-body-phone.jpg](144338-3f975a72-shot-wayland-names-body-phone.jpg) |
| 14:43:49 | [144349-3f975a72-shot-wayland-names-skin-phone.jpg](144349-3f975a72-shot-wayland-names-skin-phone.jpg) |
| 14:44:00 | [144400-3f975a72-shot-wayland-names-shoes-phone.jpg](144400-3f975a72-shot-wayland-names-shoes-phone.jpg) |
| 14:44:13 | [144413-3f975a72-shot-wayland-names-paint-phone.jpg](144413-3f975a72-shot-wayland-names-paint-phone.jpg) |
| 14:44:24 | [144424-3f975a72-shot-wayland-names-hair-desktop.jpg](144424-3f975a72-shot-wayland-names-hair-desktop.jpg) |
| 14:44:35 | [144435-3f975a72-shot-wayland-names-body-desktop.jpg](144435-3f975a72-shot-wayland-names-body-desktop.jpg) |
| 14:44:46 | [144446-3f975a72-shot-wayland-names-skin-desktop.jpg](144446-3f975a72-shot-wayland-names-skin-desktop.jpg) |
| 14:44:57 | [144457-3f975a72-shot-wayland-names-shoes-desktop.jpg](144457-3f975a72-shot-wayland-names-shoes-desktop.jpg) |
| 14:45:11 | [144511-3f975a72-shot-wayland-names-paint-desktop.jpg](144511-3f975a72-shot-wayland-names-paint-desktop.jpg) |
| 14:58:32 | [145832-3f975a72-shot-wayland-names-hair-phone.jpg](145832-3f975a72-shot-wayland-names-hair-phone.jpg) |
| 14:58:43 | [145843-3f975a72-shot-wayland-names-body-phone.jpg](145843-3f975a72-shot-wayland-names-body-phone.jpg) |
| 14:58:54 | [145854-3f975a72-shot-wayland-names-skin-phone.jpg](145854-3f975a72-shot-wayland-names-skin-phone.jpg) |
| 14:59:05 | [145905-3f975a72-shot-wayland-names-shoes-phone.jpg](145905-3f975a72-shot-wayland-names-shoes-phone.jpg) |
| 14:59:16 | [145916-3f975a72-shot-wayland-names-hair-desktop.jpg](145916-3f975a72-shot-wayland-names-hair-desktop.jpg) |
| 14:59:27 | [145927-3f975a72-shot-wayland-names-body-desktop.jpg](145927-3f975a72-shot-wayland-names-body-desktop.jpg) |
| 14:59:37 | [145937-3f975a72-shot-wayland-names-skin-desktop.jpg](145937-3f975a72-shot-wayland-names-skin-desktop.jpg) |
| 14:59:48 | [145948-3f975a72-shot-wayland-names-shoes-desktop.jpg](145948-3f975a72-shot-wayland-names-shoes-desktop.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-after-socks-ride-back-a-aero.jpg](150231-socks-compare-2026-12-20-after-socks-ride-back-a-aero.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-after-socks-ride-back-a-standard.jpg](150231-socks-compare-2026-12-20-after-socks-ride-back-a-standard.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-after-socks-ride-back-a-tall.jpg](150231-socks-compare-2026-12-20-after-socks-ride-back-a-tall.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-before-socks-ride-back-a-aero.jpg](150231-socks-compare-2026-12-20-before-socks-ride-back-a-aero.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-before-socks-ride-back-a-standard.jpg](150231-socks-compare-2026-12-20-before-socks-ride-back-a-standard.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-before-socks-ride-back-a-tall.jpg](150231-socks-compare-2026-12-20-before-socks-ride-back-a-tall.jpg) |
| 15:02:31 | [150231-socks-compare-2026-12-20-before-socks-ride-back-b-standard.jpg](150231-socks-compare-2026-12-20-before-socks-ride-back-b-standard.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-back-b-aero.jpg](150232-socks-compare-2026-12-20-after-socks-ride-back-b-aero.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-back-b-standard.jpg](150232-socks-compare-2026-12-20-after-socks-ride-back-b-standard.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-back-b-tall.jpg](150232-socks-compare-2026-12-20-after-socks-ride-back-b-tall.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-left-a-standard.jpg](150232-socks-compare-2026-12-20-after-socks-ride-left-a-standard.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-left-b-tall.jpg](150232-socks-compare-2026-12-20-after-socks-ride-left-b-tall.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-after-socks-ride-right-a-standard.jpg](150232-socks-compare-2026-12-20-after-socks-ride-right-a-standard.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-before-socks-ride-back-b-aero.jpg](150232-socks-compare-2026-12-20-before-socks-ride-back-b-aero.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-before-socks-ride-back-b-tall.jpg](150232-socks-compare-2026-12-20-before-socks-ride-back-b-tall.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-before-socks-ride-left-a-standard.jpg](150232-socks-compare-2026-12-20-before-socks-ride-left-a-standard.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-before-socks-ride-left-b-tall.jpg](150232-socks-compare-2026-12-20-before-socks-ride-left-b-tall.jpg) |
| 15:02:32 | [150232-socks-compare-2026-12-20-before-socks-ride-right-a-standard.jpg](150232-socks-compare-2026-12-20-before-socks-ride-right-a-standard.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-after-socks-ride-right-b-tall.jpg](150233-socks-compare-2026-12-20-after-socks-ride-right-b-tall.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-before-socks-dressing-back-a-tall.jpg](150233-socks-compare-2026-12-20-before-socks-dressing-back-a-tall.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-before-socks-dressing-back-b-aero.jpg](150233-socks-compare-2026-12-20-before-socks-dressing-back-b-aero.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-before-socks-dressing-back-b-standard.jpg](150233-socks-compare-2026-12-20-before-socks-dressing-back-b-standard.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-before-socks-ride-right-b-tall.jpg](150233-socks-compare-2026-12-20-before-socks-ride-right-b-tall.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-socks-dressing-back-a-tall-before-after.jpg](150233-socks-compare-2026-12-20-socks-dressing-back-a-tall-before-after.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-socks-dressing-back-b-aero-before-after.jpg](150233-socks-compare-2026-12-20-socks-dressing-back-b-aero-before-after.jpg) |
| 15:02:33 | [150233-socks-compare-2026-12-20-socks-dressing-back-b-standard-before-after.jpg](150233-socks-compare-2026-12-20-socks-dressing-back-b-standard-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-a-aero-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-a-aero-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-a-standard-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-a-standard-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-a-tall-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-a-tall-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-b-aero-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-b-aero-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-b-standard-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-b-standard-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-back-b-tall-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-back-b-tall-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-left-a-standard-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-left-a-standard-before-after.jpg) |
| 15:02:34 | [150234-socks-compare-2026-12-20-socks-ride-left-b-tall-before-after.jpg](150234-socks-compare-2026-12-20-socks-ride-left-b-tall-before-after.jpg) |
| 15:02:35 | [150235-socks-compare-2026-12-20-socks-ride-right-a-standard-before-after.jpg](150235-socks-compare-2026-12-20-socks-ride-right-a-standard-before-after.jpg) |
| 15:02:35 | [150235-socks-compare-2026-12-20-socks-ride-right-b-tall-before-after.jpg](150235-socks-compare-2026-12-20-socks-ride-right-b-tall-before-after.jpg) |
| 17:36:09 | [173609-2026-12-20-liechtenstein-cb-li-vaduz-malbun.jpg](173609-2026-12-20-liechtenstein-cb-li-vaduz-malbun.jpg) |
| 17:36:24 | [173624-2026-12-20-liechtenstein-cb-li-free-ride.jpg](173624-2026-12-20-liechtenstein-cb-li-free-ride.jpg) |
| 17:36:42 | [173642-2026-12-20-liechtenstein-cb-li-vaduz-malbun-ride.jpg](173642-2026-12-20-liechtenstein-cb-li-vaduz-malbun-ride.jpg) |
| 17:36:50 | [173650-2026-12-20-liechtenstein-cb-li-vaduz-malbun-ride.mp4](173650-2026-12-20-liechtenstein-cb-li-vaduz-malbun-ride.mp4) |
| 17:37:32 | [173732-2026-12-20-liechtenstein-cb-moved74-path-47.16370-9.55659-n.jpg](173732-2026-12-20-liechtenstein-cb-moved74-path-47.16370-9.55659-n.jpg) |
| 17:38:13 | [173813-2026-12-20-liechtenstein-cb-moved52-path-47.11464-9.62464-n.jpg](173813-2026-12-20-liechtenstein-cb-moved52-path-47.11464-9.62464-n.jpg) |
| 17:38:54 | [173854-2026-12-20-liechtenstein-cb-moved48-track-malbun-bridge-47.11205-9.58341-n.jpg](173854-2026-12-20-liechtenstein-cb-moved48-track-malbun-bridge-47.11205-9.58341-n.jpg) |
| 17:39:36 | [173936-2026-12-20-liechtenstein-cb-moved48-track-malbun-bridge-47.11205-9.58341-e.jpg](173936-2026-12-20-liechtenstein-cb-moved48-track-malbun-bridge-47.11205-9.58341-e.jpg) |
| 17:40:17 | [174017-2026-12-20-liechtenstein-cb-moved45-path-saegaweiherweg-47.19353-9.55074-n.jpg](174017-2026-12-20-liechtenstein-cb-moved45-path-saegaweiherweg-47.19353-9.55074-n.jpg) |
| 17:40:58 | [174058-2026-12-20-liechtenstein-cb-moved33-path-47.05557-9.58909-n.jpg](174058-2026-12-20-liechtenstein-cb-moved33-path-47.05557-9.58909-n.jpg) |
| 17:41:39 | [174139-2026-12-20-liechtenstein-cb-moved28-path-paulahuette-47.20054-9.56428-n.jpg](174139-2026-12-20-liechtenstein-cb-moved28-path-paulahuette-47.20054-9.56428-n.jpg) |
| 17:42:20 | [174220-2026-12-20-liechtenstein-cb-moved24-track-akmein-47.17793-9.54506-n.jpg](174220-2026-12-20-liechtenstein-cb-moved24-track-akmein-47.17793-9.54506-n.jpg) |
| 17:43:01 | [174301-2026-12-20-liechtenstein-cb-moved20-track-47.18423-9.55985-n.jpg](174301-2026-12-20-liechtenstein-cb-moved20-track-47.18423-9.55985-n.jpg) |
| 17:44:51 | [174451-2026-12-20-liechtenstein-cb-day-moved74-path-47.16370-9.55659-n.jpg](174451-2026-12-20-liechtenstein-cb-day-moved74-path-47.16370-9.55659-n.jpg) |
| 17:45:32 | [174532-2026-12-20-liechtenstein-cb-day-moved52-path-47.11464-9.62464-n.jpg](174532-2026-12-20-liechtenstein-cb-day-moved52-path-47.11464-9.62464-n.jpg) |
| 17:46:13 | [174613-2026-12-20-liechtenstein-cb-day-moved48-track-malbun-bridge-47.11205-9.58341-n.jpg](174613-2026-12-20-liechtenstein-cb-day-moved48-track-malbun-bridge-47.11205-9.58341-n.jpg) |
| 17:46:54 | [174654-2026-12-20-liechtenstein-cb-day-moved48-track-malbun-bridge-47.11205-9.58341-e.jpg](174654-2026-12-20-liechtenstein-cb-day-moved48-track-malbun-bridge-47.11205-9.58341-e.jpg) |
| 17:47:35 | [174735-2026-12-20-liechtenstein-cb-day-moved45-path-saegaweiherweg-47.19353-9.55074-n.jpg](174735-2026-12-20-liechtenstein-cb-day-moved45-path-saegaweiherweg-47.19353-9.55074-n.jpg) |
| 17:48:16 | [174816-2026-12-20-liechtenstein-cb-day-moved33-path-47.05557-9.58909-n.jpg](174816-2026-12-20-liechtenstein-cb-day-moved33-path-47.05557-9.58909-n.jpg) |
| 17:48:58 | [174858-2026-12-20-liechtenstein-cb-day-moved28-path-paulahuette-47.20054-9.56428-n.jpg](174858-2026-12-20-liechtenstein-cb-day-moved28-path-paulahuette-47.20054-9.56428-n.jpg) |
| 17:49:39 | [174939-2026-12-20-liechtenstein-cb-day-moved24-track-akmein-47.17793-9.54506-n.jpg](174939-2026-12-20-liechtenstein-cb-day-moved24-track-akmein-47.17793-9.54506-n.jpg) |
| 17:50:20 | [175020-2026-12-20-liechtenstein-cb-day-moved20-track-47.18423-9.55985-n.jpg](175020-2026-12-20-liechtenstein-cb-day-moved20-track-47.18423-9.55985-n.jpg) |
| 17:51:01 | [175101-2026-12-20-liechtenstein-cb-day-moved74-path-47.16370-9.55659-high-e.jpg](175101-2026-12-20-liechtenstein-cb-day-moved74-path-47.16370-9.55659-high-e.jpg) |
| 18:32:04 | [183204-2026-12-20-andorra-cb-ad-envalira.jpg](183204-2026-12-20-andorra-cb-ad-envalira.jpg) |
| 18:32:39 | [183239-2026-12-20-andorra-cb-ad-arcalis.jpg](183239-2026-12-20-andorra-cb-ad-arcalis.jpg) |
| 18:33:10 | [183310-2026-12-20-andorra-cb-ad-gallina.jpg](183310-2026-12-20-andorra-cb-ad-gallina.jpg) |
| 18:33:46 | [183346-2026-12-20-andorra-cb-ad-coll-ordino-ride.jpg](183346-2026-12-20-andorra-cb-ad-coll-ordino-ride.jpg) |
| 18:34:25 | [183425-2026-12-20-andorra-cb-ad-coll-ordino-ride.mp4](183425-2026-12-20-andorra-cb-ad-coll-ordino-ride.mp4) |
| 18:53:45 | [185345-2026-12-20-andorra-cb-moved109-path-42.57252-1.50551-n.jpg](185345-2026-12-20-andorra-cb-moved109-path-42.57252-1.50551-n.jpg) |
| 18:54:26 | [185426-2026-12-20-andorra-cb-moved109-path-42.57252-1.50551-e.jpg](185426-2026-12-20-andorra-cb-moved109-path-42.57252-1.50551-e.jpg) |
| 18:55:07 | [185507-2026-12-20-andorra-cb-moved27-residential-junction-of-path109-42.57222-1.51833-n.jpg](185507-2026-12-20-andorra-cb-moved27-residential-junction-of-path109-42.57222-1.51833-n.jpg) |
| 18:55:50 | [185550-2026-12-20-andorra-cb-moved27-residential-junction-of-path109-42.57222-1.51833-w.jpg](185550-2026-12-20-andorra-cb-moved27-residential-junction-of-path109-42.57222-1.51833-w.jpg) |
| 18:56:31 | [185631-2026-12-20-andorra-cb-moved94-path-42.50694-1.49458-n.jpg](185631-2026-12-20-andorra-cb-moved94-path-42.50694-1.49458-n.jpg) |
| 18:57:15 | [185715-2026-12-20-andorra-cb-moved91-path-42.58818-1.49670-n.jpg](185715-2026-12-20-andorra-cb-moved91-path-42.58818-1.49670-n.jpg) |
| 18:57:59 | [185759-2026-12-20-andorra-cb-moved42-footway-42.49080-1.49676-n.jpg](185759-2026-12-20-andorra-cb-moved42-footway-42.49080-1.49676-n.jpg) |
| 18:58:40 | [185840-2026-12-20-andorra-cb-moved33-residential-nagol-42.47451-1.50506-n.jpg](185840-2026-12-20-andorra-cb-moved33-residential-nagol-42.47451-1.50506-n.jpg) |
| 18:59:21 | [185921-2026-12-20-andorra-cb-moved33-residential-nagol-42.47451-1.50506-e.jpg](185921-2026-12-20-andorra-cb-moved33-residential-nagol-42.47451-1.50506-e.jpg) |
| 19:00:02 | [190002-2026-12-20-andorra-cb-moved19-residential-gavernera-42.51351-1.54253-n.jpg](190002-2026-12-20-andorra-cb-moved19-residential-gavernera-42.51351-1.54253-n.jpg) |
| 19:00:43 | [190043-2026-12-20-andorra-cb-moved22-residential-encamp-42.53194-1.58195-n.jpg](190043-2026-12-20-andorra-cb-moved22-residential-encamp-42.53194-1.58195-n.jpg) |
| 19:01:24 | [190124-2026-12-20-andorra-cb-moved21-residential-serradal-42.53083-1.56603-n.jpg](190124-2026-12-20-andorra-cb-moved21-residential-serradal-42.53083-1.56603-n.jpg) |
| 19:02:52 | [190252-2026-12-20-liechtenstein-no-grade-limit-after-track-akmein-47.17793-9.54506-n.jpg](190252-2026-12-20-liechtenstein-no-grade-limit-after-track-akmein-47.17793-9.54506-n.jpg) |
| 19:03:48 | [190348-2026-12-20-liechtenstein-no-grade-limit-after-path-47.16370-9.55659-n.jpg](190348-2026-12-20-liechtenstein-no-grade-limit-after-path-47.16370-9.55659-n.jpg) |
| 19:04:29 | [190429-2026-12-20-liechtenstein-no-grade-limit-after-track-malbun-bridge-47.11205-9.58341-n.jpg](190429-2026-12-20-liechtenstein-no-grade-limit-after-track-malbun-bridge-47.11205-9.58341-n.jpg) |
| 19:04:51 | [190451-2026-12-20-liechtenstein-no-grade-limit-compare-path-47.16370-9.55659-n.jpg](190451-2026-12-20-liechtenstein-no-grade-limit-compare-path-47.16370-9.55659-n.jpg) |
| 19:04:52 | [190452-2026-12-20-liechtenstein-no-grade-limit-compare-track-akmein-47.17793-9.54506-n.jpg](190452-2026-12-20-liechtenstein-no-grade-limit-compare-track-akmein-47.17793-9.54506-n.jpg) |
| 19:04:52 | [190452-2026-12-20-liechtenstein-no-grade-limit-compare-track-malbun-bridge-47.11205-9.58341-n.jpg](190452-2026-12-20-liechtenstein-no-grade-limit-compare-track-malbun-bridge-47.11205-9.58341-n.jpg) |
| 19:51:44 | [195144-vr-laser-2026-12-20-vr-laser-menu-row.jpg](195144-vr-laser-2026-12-20-vr-laser-menu-row.jpg) |
| 19:52:30 | [195230-vr-laser-2026-12-20-vr-laser-globe.jpg](195230-vr-laser-2026-12-20-vr-laser-globe.jpg) |
| 20:00:13 | [200013-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-n.jpg](200013-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-n.jpg) |
| 20:00:14 | [200014-2026-12-20-invisible-paths-after-path-47.16370-9.55659-user-45m-n.jpg](200014-2026-12-20-invisible-paths-after-path-47.16370-9.55659-user-45m-n.jpg) |
| 20:00:54 | [200054-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-down.jpg](200054-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-down.jpg) |
| 20:00:56 | [200056-2026-12-20-invisible-paths-after-path-47.16370-9.55659-top-45m.jpg](200056-2026-12-20-invisible-paths-after-path-47.16370-9.55659-top-45m.jpg) |
| 20:01:35 | [200135-2026-12-20-invisible-paths-after-path-47.16370-9.55659-5m-close.jpg](200135-2026-12-20-invisible-paths-after-path-47.16370-9.55659-5m-close.jpg) |
| 20:01:37 | [200137-2026-12-20-invisible-paths-after-path-47.16370-9.55659-first-2m-along.jpg](200137-2026-12-20-invisible-paths-after-path-47.16370-9.55659-first-2m-along.jpg) |
| 20:02:17 | [200217-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-n.jpg](200217-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-n.jpg) |
| 20:02:18 | [200218-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-n.jpg](200218-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-n.jpg) |
| 20:03:00 | [200300-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-down.jpg](200300-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-down.jpg) |
| 20:03:02 | [200302-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-e.jpg](200302-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-e.jpg) |
| 20:03:29 | [200329-2026-12-20-ocwtest-grids-li-ocwtest.jpg](200329-2026-12-20-ocwtest-grids-li-ocwtest.jpg) |
| 20:03:30 | [200330-2026-12-20-ocwtest-grids-ad-ocwtest.jpg](200330-2026-12-20-ocwtest-grids-ad-ocwtest.jpg) |
| 20:03:44 | [200344-2026-12-20-invisible-paths-after-track-47.11205-9.58341-5m-close.jpg](200344-2026-12-20-invisible-paths-after-track-47.11205-9.58341-5m-close.jpg) |
| 20:03:46 | [200346-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-s.jpg](200346-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-s.jpg) |
| 20:04:34 | [200434-2026-12-20-invisible-paths-before-path-47.16370-9.55659-user-45m-n.jpg](200434-2026-12-20-invisible-paths-before-path-47.16370-9.55659-user-45m-n.jpg) |
| 20:05:17 | [200517-2026-12-20-invisible-paths-before-path-47.16370-9.55659-top-45m.jpg](200517-2026-12-20-invisible-paths-before-path-47.16370-9.55659-top-45m.jpg) |
| 20:06:00 | [200600-2026-12-20-invisible-paths-before-path-47.16370-9.55659-first-2m-along.jpg](200600-2026-12-20-invisible-paths-before-path-47.16370-9.55659-first-2m-along.jpg) |
| 20:06:43 | [200643-2026-12-20-invisible-paths-before-track-47.11205-9.58341-user-45m-n.jpg](200643-2026-12-20-invisible-paths-before-track-47.11205-9.58341-user-45m-n.jpg) |
| 20:07:25 | [200725-2026-12-20-invisible-paths-before-track-47.11205-9.58341-top-45m.jpg](200725-2026-12-20-invisible-paths-before-track-47.11205-9.58341-top-45m.jpg) |
| 20:08:07 | [200807-2026-12-20-invisible-paths-before-track-47.11205-9.58341-first-2m-along.jpg](200807-2026-12-20-invisible-paths-before-track-47.11205-9.58341-first-2m-along.jpg) |
| 20:16:57 | [201657-2026-12-20-andorra-walls-before-rb-user-view-42.57222-1.51833-n.jpg](201657-2026-12-20-andorra-walls-before-rb-user-view-42.57222-1.51833-n.jpg) |
| 20:17:12 | [201712-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-w.jpg](201712-2026-12-20-invisible-paths-after-path-47.16370-9.55659-45m-look-w.jpg) |
| 20:17:39 | [201739-2026-12-20-andorra-walls-before-rb-cg3-42.57300-1.51850-n.jpg](201739-2026-12-20-andorra-walls-before-rb-cg3-42.57300-1.51850-n.jpg) |
| 20:17:54 | [201754-2026-12-20-invisible-paths-after-track-47.11205-9.58341-user-45m-n.jpg](201754-2026-12-20-invisible-paths-after-track-47.11205-9.58341-user-45m-n.jpg) |
| 20:18:20 | [201820-2026-12-20-andorra-walls-before-rb-small-42.57150-1.51880-n.jpg](201820-2026-12-20-andorra-walls-before-rb-small-42.57150-1.51880-n.jpg) |
| 20:18:35 | [201835-2026-12-20-invisible-paths-after-track-47.11205-9.58341-top-45m.jpg](201835-2026-12-20-invisible-paths-after-track-47.11205-9.58341-top-45m.jpg) |
| 20:19:01 | [201901-2026-12-20-andorra-walls-before-footway-santjulia-42.49080-1.49676-n-low.jpg](201901-2026-12-20-andorra-walls-before-footway-santjulia-42.49080-1.49676-n-low.jpg) |
| 20:19:16 | [201916-2026-12-20-invisible-paths-after-track-47.11205-9.58341-first-2m-along.jpg](201916-2026-12-20-invisible-paths-after-track-47.11205-9.58341-first-2m-along.jpg) |
| 20:19:42 | [201942-2026-12-20-andorra-walls-before-footway-santjulia-42.49080-1.49676-n-high.jpg](201942-2026-12-20-andorra-walls-before-footway-santjulia-42.49080-1.49676-n-high.jpg) |
| 20:19:57 | [201957-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-n.jpg](201957-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-n.jpg) |
| 20:20:23 | [202023-2026-12-20-andorra-walls-before-gavernera-42.51351-1.54253-n.jpg](202023-2026-12-20-andorra-walls-before-gavernera-42.51351-1.54253-n.jpg) |
| 20:20:38 | [202038-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-e.jpg](202038-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-e.jpg) |
| 20:21:20 | [202120-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-s.jpg](202120-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-s.jpg) |
| 20:21:24 | [202124-2026-12-20-andorra-walls-after-rb-user-view-42.57222-1.51833-n.jpg](202124-2026-12-20-andorra-walls-after-rb-user-view-42.57222-1.51833-n.jpg) |
| 20:22:01 | [202201-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-w.jpg](202201-2026-12-20-invisible-paths-after-track-47.11205-9.58341-45m-look-w.jpg) |
| 20:22:06 | [202206-2026-12-20-andorra-walls-after-rb-cg3-42.57300-1.51850-n.jpg](202206-2026-12-20-andorra-walls-after-rb-cg3-42.57300-1.51850-n.jpg) |
| 20:22:47 | [202247-2026-12-20-andorra-walls-after-rb-small-42.57150-1.51880-n.jpg](202247-2026-12-20-andorra-walls-after-rb-small-42.57150-1.51880-n.jpg) |
| 20:23:28 | [202328-2026-12-20-andorra-walls-after-footway-santjulia-42.49080-1.49676-n-low.jpg](202328-2026-12-20-andorra-walls-after-footway-santjulia-42.49080-1.49676-n-low.jpg) |
| 20:24:10 | [202410-2026-12-20-andorra-walls-after-footway-santjulia-42.49080-1.49676-n-high.jpg](202410-2026-12-20-andorra-walls-after-footway-santjulia-42.49080-1.49676-n-high.jpg) |
| 20:24:51 | [202451-2026-12-20-andorra-walls-after-gavernera-42.51351-1.54253-n.jpg](202451-2026-12-20-andorra-walls-after-gavernera-42.51351-1.54253-n.jpg) |
| 20:25:32 | [202532-2026-12-20-andorra-walls-after-rem-tagged-bridge-roundabout-42.51835-1.55563-n.jpg](202532-2026-12-20-andorra-walls-after-rem-tagged-bridge-roundabout-42.51835-1.55563-n.jpg) |
| 20:26:13 | [202613-2026-12-20-andorra-walls-after-rem-dress-walls-cg3-cycleways-42.59098-1.52449-n.jpg](202613-2026-12-20-andorra-walls-after-rem-dress-walls-cg3-cycleways-42.59098-1.52449-n.jpg) |
| 20:26:55 | [202655-2026-12-20-andorra-walls-after-rem-dress-walls-santantoni-42.54131-1.51862-n.jpg](202655-2026-12-20-andorra-walls-after-rem-dress-walls-santantoni-42.54131-1.51862-n.jpg) |
| 20:27:56 | [202756-2026-12-20-andorra-walls-compare-rb-cg3-42.57300-1.51850-n-before-after.jpg](202756-2026-12-20-andorra-walls-compare-rb-cg3-42.57300-1.51850-n-before-after.jpg) |
| 20:27:57 | [202757-2026-12-20-andorra-walls-compare-footway-santjulia-42.49080-1.49676-n-high-before-after.jpg](202757-2026-12-20-andorra-walls-compare-footway-santjulia-42.49080-1.49676-n-high-before-after.jpg) |
| 20:27:57 | [202757-2026-12-20-andorra-walls-compare-footway-santjulia-42.49080-1.49676-n-low-before-after.jpg](202757-2026-12-20-andorra-walls-compare-footway-santjulia-42.49080-1.49676-n-low-before-after.jpg) |
| 20:27:57 | [202757-2026-12-20-andorra-walls-compare-gavernera-42.51351-1.54253-n-before-after.jpg](202757-2026-12-20-andorra-walls-compare-gavernera-42.51351-1.54253-n-before-after.jpg) |
| 20:27:57 | [202757-2026-12-20-andorra-walls-compare-rb-user-view-42.57222-1.51833-n-before-after.jpg](202757-2026-12-20-andorra-walls-compare-rb-user-view-42.57222-1.51833-n-before-after.jpg) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-10s-canvas.png](202949-web-room-image-webkit-andorra-10s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-10s.png](202949-web-room-image-webkit-andorra-10s.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-20s-canvas.png](202949-web-room-image-webkit-andorra-20s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-40s-canvas.png](202949-web-room-image-webkit-andorra-40s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-5s-canvas.png](202949-web-room-image-webkit-andorra-5s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-60s-canvas.png](202949-web-room-image-webkit-andorra-60s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-andorra-60s.png](202949-web-room-image-webkit-andorra-60s.png) |
| 20:29:49 | [202949-web-room-image-webkit-bf-north-new-10s-canvas.png](202949-web-room-image-webkit-bf-north-new-10s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-bf-north-new-20s-canvas.png](202949-web-room-image-webkit-bf-north-new-20s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-bf-north-new-40s-canvas.png](202949-web-room-image-webkit-bf-north-new-40s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-bf-north-new-5s-canvas.png](202949-web-room-image-webkit-bf-north-new-5s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-bf-north-new-60s-canvas.png](202949-web-room-image-webkit-bf-north-new-60s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-liechtenstein-10s-canvas.png](202949-web-room-image-webkit-liechtenstein-10s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-liechtenstein-20s-canvas.png](202949-web-room-image-webkit-liechtenstein-20s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-liechtenstein-40s-canvas.png](202949-web-room-image-webkit-liechtenstein-40s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-liechtenstein-5s-canvas.png](202949-web-room-image-webkit-liechtenstein-5s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-liechtenstein-60s-canvas.png](202949-web-room-image-webkit-liechtenstein-60s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-10s-canvas.png](202949-web-room-image-webkit-main-10s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-10s.png](202949-web-room-image-webkit-main-10s.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-20s-canvas.png](202949-web-room-image-webkit-main-20s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-20s.png](202949-web-room-image-webkit-main-20s.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-40s-canvas.png](202949-web-room-image-webkit-main-40s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-40s.png](202949-web-room-image-webkit-main-40s.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-5s-canvas.png](202949-web-room-image-webkit-main-5s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-5s.png](202949-web-room-image-webkit-main-5s.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-60s-canvas.png](202949-web-room-image-webkit-main-60s-canvas.png) |
| 20:29:49 | [202949-web-room-image-webkit-main-60s.png](202949-web-room-image-webkit-main-60s.png) |
| 20:33:34 | [203334-2026-12-20-ocwtest-grids-nogl-ad-andorra-nogl.jpg](203334-2026-12-20-ocwtest-grids-nogl-ad-andorra-nogl.jpg) |
| 20:33:34 | [203334-2026-12-20-ocwtest-grids-nogl-li-vaduz-nogl.jpg](203334-2026-12-20-ocwtest-grids-nogl-li-vaduz-nogl.jpg) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-andorra-10s-canvas.png](203715-web-room-image-chromium-webgl2-andorra-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-andorra-10s.png](203715-web-room-image-chromium-webgl2-andorra-10s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-andorra-20s-canvas.png](203715-web-room-image-chromium-webgl2-andorra-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-andorra-40s-canvas.png](203715-web-room-image-chromium-webgl2-andorra-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-bf-north-new-10s-canvas.png](203715-web-room-image-chromium-webgl2-bf-north-new-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-bf-north-new-20s-canvas.png](203715-web-room-image-chromium-webgl2-bf-north-new-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-bf-north-new-40s-canvas.png](203715-web-room-image-chromium-webgl2-bf-north-new-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png](203715-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png](203715-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png](203715-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-10s-canvas.png](203715-web-room-image-chromium-webgl2-main-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-10s.png](203715-web-room-image-chromium-webgl2-main-10s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-20s-canvas.png](203715-web-room-image-chromium-webgl2-main-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-20s.png](203715-web-room-image-chromium-webgl2-main-20s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-40s-canvas.png](203715-web-room-image-chromium-webgl2-main-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgl2-main-40s.png](203715-web-room-image-chromium-webgl2-main-40s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-andorra-10s-canvas.png](203715-web-room-image-chromium-webgpu-andorra-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-andorra-20s-canvas.png](203715-web-room-image-chromium-webgpu-andorra-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-andorra-40s-canvas.png](203715-web-room-image-chromium-webgpu-andorra-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-bf-north-new-10s-canvas.png](203715-web-room-image-chromium-webgpu-bf-north-new-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-bf-north-new-20s-canvas.png](203715-web-room-image-chromium-webgpu-bf-north-new-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-bf-north-new-40s-canvas.png](203715-web-room-image-chromium-webgpu-bf-north-new-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-liechtenstein-10s-canvas.png](203715-web-room-image-chromium-webgpu-liechtenstein-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-liechtenstein-20s-canvas.png](203715-web-room-image-chromium-webgpu-liechtenstein-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-liechtenstein-40s-canvas.png](203715-web-room-image-chromium-webgpu-liechtenstein-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-10s-canvas.png](203715-web-room-image-chromium-webgpu-main-10s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-10s.png](203715-web-room-image-chromium-webgpu-main-10s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-20s-canvas.png](203715-web-room-image-chromium-webgpu-main-20s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-20s.png](203715-web-room-image-chromium-webgpu-main-20s.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-40s-canvas.png](203715-web-room-image-chromium-webgpu-main-40s-canvas.png) |
| 20:37:15 | [203715-web-room-image-chromium-webgpu-main-40s.png](203715-web-room-image-chromium-webgpu-main-40s.png) |
| 20:38:00 | [203800-2026-12-20-invisible-paths-after-path-along-off12-p60.jpg](203800-2026-12-20-invisible-paths-after-path-along-off12-p60.jpg) |
| 20:38:41 | [203841-2026-12-20-invisible-paths-after-path-along-off18-p70.jpg](203841-2026-12-20-invisible-paths-after-path-along-off18-p70.jpg) |
| 20:39:22 | [203922-2026-12-20-invisible-paths-after-track-along-off12-p60.jpg](203922-2026-12-20-invisible-paths-after-track-along-off12-p60.jpg) |
| 20:40:03 | [204003-2026-12-20-invisible-paths-after-track-along-off18-p70.jpg](204003-2026-12-20-invisible-paths-after-track-along-off18-p70.jpg) |
| 20:40:45 | [204045-2026-12-20-invisible-paths-before-path-along-off12-p60.jpg](204045-2026-12-20-invisible-paths-before-path-along-off12-p60.jpg) |
| 20:41:26 | [204126-2026-12-20-invisible-paths-before-path-along-off18-p70.jpg](204126-2026-12-20-invisible-paths-before-path-along-off18-p70.jpg) |
| 20:42:08 | [204208-2026-12-20-invisible-paths-before-track-along-off12-p60.jpg](204208-2026-12-20-invisible-paths-before-track-along-off12-p60.jpg) |
| 20:42:49 | [204249-2026-12-20-invisible-paths-before-track-along-off18-p70.jpg](204249-2026-12-20-invisible-paths-before-track-along-off18-p70.jpg) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-10s-canvas.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-10s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-10s.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-10s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-20s-canvas.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-20s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-20s.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-20s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-40s-canvas.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-40s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-40s.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-40s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-60s-canvas.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-60s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-60s.png](204249-web-room-image-webkit-solo-blackforest-north-2pass-32N-17615-27881-60s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-10s-canvas.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-10s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-10s.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-10s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-20s-canvas.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-20s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-20s.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-20s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-40s-canvas.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-40s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-40s.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-40s.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-60s-canvas.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-60s-canvas.png) |
| 20:42:49 | [204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-60s.png](204249-web-room-image-webkit-solo-liechtenstein-cb-20261220-32N-837-4844-60s.png) |
| 20:44:19 | [204419-2026-12-20-invisible-paths-before-path-along-off18-p70-h60.jpg](204419-2026-12-20-invisible-paths-before-path-along-off18-p70-h60.jpg) |
| 20:45:00 | [204500-2026-12-20-invisible-paths-before-path-along-off18-p70-h90.jpg](204500-2026-12-20-invisible-paths-before-path-along-off18-p70-h90.jpg) |
| 20:45:41 | [204541-2026-12-20-invisible-paths-before-track-along-off18-p70-h60.jpg](204541-2026-12-20-invisible-paths-before-track-along-off18-p70-h60.jpg) |
| 20:45:47 | [204547-web-room-wait-room-wait-webgl2-live.jpg](204547-web-room-wait-room-wait-webgl2-live.jpg) |
| 20:45:47 | [204547-web-room-wait-room-wait-webgl2-opens-countdown.jpg](204547-web-room-wait-room-wait-webgl2-opens-countdown.jpg) |
| 20:45:47 | [204547-web-room-wait-room-wait-webgl2-opens.jpg](204547-web-room-wait-room-wait-webgl2-opens.jpg) |
| 20:45:47 | [204547-web-room-wait-room-wait-webgpu-opens-countdown.jpg](204547-web-room-wait-room-wait-webgpu-opens-countdown.jpg) |
| 20:45:47 | [204547-web-room-wait-room-wait-webgpu-opens.jpg](204547-web-room-wait-room-wait-webgpu-opens.jpg) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png](204613-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png](204613-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png](204613-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-liechtenstein-60s-canvas.png](204613-web-room-image-chromium-webgl2-liechtenstein-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-liechtenstein-60s.png](204613-web-room-image-chromium-webgl2-liechtenstein-60s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-10s-canvas.png](204613-web-room-image-chromium-webgl2-main-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-10s.png](204613-web-room-image-chromium-webgl2-main-10s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-20s-canvas.png](204613-web-room-image-chromium-webgl2-main-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-20s.png](204613-web-room-image-chromium-webgl2-main-20s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-40s-canvas.png](204613-web-room-image-chromium-webgl2-main-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-40s.png](204613-web-room-image-chromium-webgl2-main-40s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-60s-canvas.png](204613-web-room-image-chromium-webgl2-main-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-main-60s.png](204613-web-room-image-chromium-webgl2-main-60s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-10s-canvas.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-10s.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-10s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-20s-canvas.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-20s.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-20s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-40s-canvas.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-40s.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-40s.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-60s-canvas.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-60s.png](204613-web-room-image-chromium-webgl2-solo-andorra-cb-20261220-31N-10767-12-60s.png) |
| 20:46:13 | [204613-web-room-image-webkit-liechtenstein-10s-canvas.png](204613-web-room-image-webkit-liechtenstein-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-liechtenstein-20s-canvas.png](204613-web-room-image-webkit-liechtenstein-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-liechtenstein-40s-canvas.png](204613-web-room-image-webkit-liechtenstein-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-liechtenstein-60s-canvas.png](204613-web-room-image-webkit-liechtenstein-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-10s-canvas.png](204613-web-room-image-webkit-main-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-10s.png](204613-web-room-image-webkit-main-10s.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-20s-canvas.png](204613-web-room-image-webkit-main-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-20s.png](204613-web-room-image-webkit-main-20s.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-40s-canvas.png](204613-web-room-image-webkit-main-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-40s.png](204613-web-room-image-webkit-main-40s.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-60s-canvas.png](204613-web-room-image-webkit-main-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-main-60s.png](204613-web-room-image-webkit-main-60s.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-10s-canvas.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-10s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-10s.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-10s.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-20s-canvas.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-20s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-20s.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-20s.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-40s-canvas.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-40s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-40s.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-40s.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-60s-canvas.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-60s-canvas.png) |
| 20:46:13 | [204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-60s.png](204613-web-room-image-webkit-solo-andorra-cb-20261220-31N-10767-12-60s.png) |
| 20:46:24 | [204624-2026-12-20-invisible-paths-before-track-along-off18-p70-h90.jpg](204624-2026-12-20-invisible-paths-before-track-along-off18-p70-h90.jpg) |
| 20:46:44 | [204644-web-room-wait-room-wait-webgl2-opens.jpg](204644-web-room-wait-room-wait-webgl2-opens.jpg) |
| 20:46:44 | [204644-web-room-wait-room-wait-webgpu-opens.jpg](204644-web-room-wait-room-wait-webgpu-opens.jpg) |
| 20:46:55 | [204655-2026-12-20-invisible-paths-compare-path-along.jpg](204655-2026-12-20-invisible-paths-compare-path-along.jpg) |
| 20:46:55 | [204655-2026-12-20-invisible-paths-compare-track-along.jpg](204655-2026-12-20-invisible-paths-compare-track-along.jpg) |
| 20:47:01 | [204701-web-room-wait-room-wait-webgl2-opens-countdown.jpg](204701-web-room-wait-room-wait-webgl2-opens-countdown.jpg) |
| 20:47:01 | [204701-web-room-wait-room-wait-webgl2-opens.jpg](204701-web-room-wait-room-wait-webgl2-opens.jpg) |
| 20:47:01 | [204701-web-room-wait-room-wait-webgpu-opens.jpg](204701-web-room-wait-room-wait-webgpu-opens.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-cancelled.jpg](204749-web-room-wait-room-wait-webgl2-cancelled.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-ended.jpg](204749-web-room-wait-room-wait-webgl2-ended.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-failed.jpg](204749-web-room-wait-room-wait-webgl2-failed.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-far.jpg](204749-web-room-wait-room-wait-webgl2-far.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-legacy.jpg](204749-web-room-wait-room-wait-webgl2-legacy.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-live.jpg](204749-web-room-wait-room-wait-webgl2-live.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-opens-countdown.jpg](204749-web-room-wait-room-wait-webgl2-opens-countdown.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-opens.jpg](204749-web-room-wait-room-wait-webgl2-opens.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-unknown.jpg](204749-web-room-wait-room-wait-webgl2-unknown.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgl2-unreachable.jpg](204749-web-room-wait-room-wait-webgl2-unreachable.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgpu-live.jpg](204749-web-room-wait-room-wait-webgpu-live.jpg) |
| 20:47:49 | [204749-web-room-wait-room-wait-webgpu-opens.jpg](204749-web-room-wait-room-wait-webgpu-opens.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved26-residential-guanches-28.41469-16.49403-n.jpg](210833-2026-12-20-tenerife-cb-moved26-residential-guanches-28.41469-16.49403-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved29-service-secondary-28.36273-16.65037-n.jpg](210833-2026-12-20-tenerife-cb-moved29-service-secondary-28.36273-16.65037-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved32-residential-guimar-28.33968-16.42605-n.jpg](210833-2026-12-20-tenerife-cb-moved32-residential-guimar-28.33968-16.42605-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved33-path-teide-2360m-28.24719-16.67798-n.jpg](210833-2026-12-20-tenerife-cb-moved33-path-teide-2360m-28.24719-16.67798-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved36-track-fuente-vieja-28.36878-16.54668-n.jpg](210833-2026-12-20-tenerife-cb-moved36-track-fuente-vieja-28.36878-16.54668-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved37-path-anaga-fajana-28.57105-16.27503-n.jpg](210833-2026-12-20-tenerife-cb-moved37-path-anaga-fajana-28.57105-16.27503-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved38-path-almaciga-28.56962-16.19633-n.jpg](210833-2026-12-20-tenerife-cb-moved38-path-almaciga-28.56962-16.19633-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved41-residential-chasna-28.37808-16.52783-n.jpg](210833-2026-12-20-tenerife-cb-moved41-residential-chasna-28.37808-16.52783-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved41-residential-chasna-28.37808-16.52783-w.jpg](210833-2026-12-20-tenerife-cb-moved41-residential-chasna-28.37808-16.52783-w.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved45-track-margenes-28.39221-16.38827-e.jpg](210833-2026-12-20-tenerife-cb-moved45-track-margenes-28.39221-16.38827-e.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-moved45-track-margenes-28.39221-16.38827-n.jpg](210833-2026-12-20-tenerife-cb-moved45-track-margenes-28.39221-16.38827-n.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-anaga.jpg](210833-2026-12-20-tenerife-cb-tf-anaga.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-canadas-portillo-ride.jpg](210833-2026-12-20-tenerife-cb-tf-canadas-portillo-ride.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-canadas-portillo-ride.mp4](210833-2026-12-20-tenerife-cb-tf-canadas-portillo-ride.mp4) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-canadas.jpg](210833-2026-12-20-tenerife-cb-tf-canadas.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-masca.jpg](210833-2026-12-20-tenerife-cb-tf-masca.jpg) |
| 21:08:33 | [210833-2026-12-20-tenerife-cb-tf-puerto-teide.jpg](210833-2026-12-20-tenerife-cb-tf-puerto-teide.jpg) |
| 21:10:53 | [211053-2026-12-20-tenerife-cb-moved32-residential-guimar-28.33968-16.42605-w-high.jpg](211053-2026-12-20-tenerife-cb-moved32-residential-guimar-28.33968-16.42605-w-high.jpg) |
| 21:10:53 | [211053-2026-12-20-tenerife-cb-moved33-path-teide-2360m-28.24719-16.67798-n-high.jpg](211053-2026-12-20-tenerife-cb-moved33-path-teide-2360m-28.24719-16.67798-n-high.jpg) |
| 21:29:28 | [212928-2026-12-20-bridge-rails-before-escaldes-ring-40m-before.jpg](212928-2026-12-20-bridge-rails-before-escaldes-ring-40m-before.jpg) |
| 21:30:10 | [213010-2026-12-20-bridge-rails-before-escaldes-ring-top-before.jpg](213010-2026-12-20-bridge-rails-before-escaldes-ring-top-before.jpg) |
| 21:30:54 | [213054-2026-12-20-bridge-rails-after-escaldes-ring-40m-after.jpg](213054-2026-12-20-bridge-rails-after-escaldes-ring-40m-after.jpg) |
| 21:31:37 | [213137-2026-12-20-bridge-rails-after-escaldes-ring-top-after.jpg](213137-2026-12-20-bridge-rails-after-escaldes-ring-top-after.jpg) |
| 21:32:05 | [213205-2026-12-20-bridge-rails-compare-escaldes-ring-40m-before-after.jpg](213205-2026-12-20-bridge-rails-compare-escaldes-ring-40m-before-after.jpg) |
| 21:32:05 | [213205-2026-12-20-bridge-rails-compare-escaldes-ring-top-before-after.jpg](213205-2026-12-20-bridge-rails-compare-escaldes-ring-top-before-after.jpg) |
| 21:40:48 | [214048-web-web-update-notice.jpg](214048-web-web-update-notice.jpg) |
| 21:50:24 | [215024-e4a-desktop-update.jpg](215024-e4a-desktop-update.jpg) |
| 22:06:33 | [220633-6b0ccfa1-shot-wayland-freeride-junction-picker.jpg](220633-6b0ccfa1-shot-wayland-freeride-junction-picker.jpg) |
| 22:06:50 | [220650-6b0ccfa1-shot-wayland-freeride-junction-picker-phone.jpg](220650-6b0ccfa1-shot-wayland-freeride-junction-picker-phone.jpg) |
| 22:07:10 | [220710-junction-picker-before-desktop.jpg](220710-junction-picker-before-desktop.jpg) |
| 22:07:10 | [220710-junction-picker-before-phone.jpg](220710-junction-picker-before-phone.jpg) |
| 22:07:20 | [220720-junction-picker-compare-desktop-fan.jpg](220720-junction-picker-compare-desktop-fan.jpg) |
| 22:07:20 | [220720-junction-picker-compare-phone.jpg](220720-junction-picker-compare-phone.jpg) |
| 22:29:31 | [222931-e4a-desktop-update.jpg](222931-e4a-desktop-update.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved11-pedestrian-santa-cruz-port-28.46984-16.24709-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved11-pedestrian-santa-cruz-port-28.46984-16.24709-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved135-tunnel-ditch-path-teno-28.27273-16.84389-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved135-tunnel-ditch-path-teno-28.27273-16.84389-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved26-residential-guanches-28.41469-16.49403-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved26-residential-guanches-28.41469-16.49403-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved29-service-secondary-28.36273-16.65037-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved29-service-secondary-28.36273-16.65037-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved32-residential-guimar-28.33968-16.42605-w-high.jpg](223550-2026-12-20-tenerife-cb-nogl-moved32-residential-guimar-28.33968-16.42605-w-high.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved33-path-teide-2360m-28.24719-16.67798-n-high.jpg](223550-2026-12-20-tenerife-cb-nogl-moved33-path-teide-2360m-28.24719-16.67798-n-high.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved36-track-fuente-vieja-28.36878-16.54668-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved36-track-fuente-vieja-28.36878-16.54668-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved37-path-anaga-fajana-28.57105-16.27503-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved37-path-anaga-fajana-28.57105-16.27503-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved38-path-almaciga-28.56962-16.19633-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved38-path-almaciga-28.56962-16.19633-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved41-residential-chasna-28.37808-16.52783-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved41-residential-chasna-28.37808-16.52783-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved41-residential-chasna-28.37808-16.52783-w.jpg](223550-2026-12-20-tenerife-cb-nogl-moved41-residential-chasna-28.37808-16.52783-w.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved45-track-margenes-28.39221-16.38827-e.jpg](223550-2026-12-20-tenerife-cb-nogl-moved45-track-margenes-28.39221-16.38827-e.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved45-track-margenes-28.39221-16.38827-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved45-track-margenes-28.39221-16.38827-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved52-path-between-tunnels-arafo-28.30074-16.45368-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved52-path-between-tunnels-arafo-28.30074-16.45368-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved57-path-batan-28.54804-16.29715-n.jpg](223550-2026-12-20-tenerife-cb-nogl-moved57-path-batan-28.54804-16.29715-n.jpg) |
| 22:35:50 | [223550-2026-12-20-tenerife-cb-nogl-moved57-path-batan-28.54804-16.29715-w.jpg](223550-2026-12-20-tenerife-cb-nogl-moved57-path-batan-28.54804-16.29715-w.jpg) |
| 23:23:22 | [232322-2026-12-20-paths-follow-dem-before-batan-down.jpg](232322-2026-12-20-paths-follow-dem-before-batan-down.jpg) |
| 23:24:17 | [232417-2026-12-20-paths-follow-dem-before-batan-down-oblique.jpg](232417-2026-12-20-paths-follow-dem-before-batan-down-oblique.jpg) |
| 23:27:39 | [232739-2026-12-20-paths-follow-dem-before-arafo-down.jpg](232739-2026-12-20-paths-follow-dem-before-arafo-down.jpg) |
| 23:28:34 | [232834-2026-12-20-paths-follow-dem-before-arafo-down-oblique.jpg](232834-2026-12-20-paths-follow-dem-before-arafo-down-oblique.jpg) |
| 23:30:35 | [233035-2026-12-20-paths-follow-dem-before-arafo-down.jpg](233035-2026-12-20-paths-follow-dem-before-arafo-down.jpg) |
| 23:40:55 | [234055-9cae1dc7-shot-wayland-freeride-junction-picker.jpg](234055-9cae1dc7-shot-wayland-freeride-junction-picker.jpg) |
| 23:41:13 | [234113-9cae1dc7-shot-wayland-freeride-junction-picker-phone.jpg](234113-9cae1dc7-shot-wayland-freeride-junction-picker-phone.jpg) |
| 23:41:24 | [234124-junction-picker-compare-desktop-fan.jpg](234124-junction-picker-compare-desktop-fan.jpg) |
| 23:41:25 | [234125-junction-picker-compare-phone.jpg](234125-junction-picker-compare-phone.jpg) |
