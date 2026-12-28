# OCW build diary – day 41, 2026-12-21

140 commits (38 merges), +32758 / −2608 lines, 946 images, 23 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:16 | `83c93af4` | Spec: version numbers at landing (11.12) |
| 00:21 | `3c2f999c` | Junction exits stay changeable until the last moment: an exit that needs no slow-down locks 12 m before the junction, a turn that slows the rider down at its braking point, and an exit locked early may still change to one whose own lock point is ahead |
| 00:26 | `f59c9019` (merge) | Merge junction-picker-touch (merge queue, batch 9) |
| 00:26 | `cf5a803d` | Spec: next rows in queue order (merge queue, batch 9) |
| 00:32 | `f5621dc1` | Scene: a late exit change at the Vaduz junction (spec 2.2.1) |
| 01:12 | `185d2d6f` | Spec: version numbers at landing (11.13) |
| 01:19 | `ad9f9e37` (merge) | Merge origin/main into e4a-forward-compatible |
| 01:24 | `dd8187fc` (merge) | Merge junction-late-lock (merge queue, batch 10) |
| 01:24 | `c4f2a297` | Spec: next rows in queue order (merge queue, batch 10) |
| 02:11 | `9a193e39` | Spec: version numbers at landing (11.15, 11.14) |
| 02:12 | `a18c684f` (merge) | Merge e4a-forward-compatible (merge queue, batch 11) |
| 02:12 | `e5cc8b17` | Spec: next rows in queue order (merge queue, batch 11) |
| 02:21 | `0938c9b3` | Build rule: no wall, railing or pillar on a road surface – walls-check fails the build |
| 02:22 | `dd650b79` | With collisions and damage on, the HUD shows the bike's and the rider's status |
| 02:59 | `510bb6b4` | Room picture test: wait for the start cover, skip rooms a browser cannot join |
| 03:11 | `7ec74d31` | Spec: version numbers at landing (11.16) |
| 03:14 | `9f46a054` | walls-check: known post step in the two-pass config test; drop unused is_empty |
| 03:34 | `6ecd5309` | Roads pass: counts per step, the hidden steps timed, block rows/QP split (spec 4.7) |
| 04:12 | `19bd7e04` | HUD damage status: clippy is_multiple_of |
| 04:15 | `38c6df8a` (merge) | Merge walls-check (merge queue, batch 12) |
| 04:16 | `9c3a7d81` (merge) | Merge roads-step-timing (merge queue, batch 12) |
| 04:16 | `5f221464` (merge) | Merge web-room-image-fix (merge queue, batch 12) |
| 04:16 | `a08fe291` | Spec: next rows in queue order (merge queue, batch 12) |
| 04:54 | `8d611720` | Spec: the whole Tenerife rebuild of paths-follow-dem compared with v11.09's; gully test formatted |
| 05:02 | `328f7a7a` | Spec: version numbers at landing (11.19, 11.18, 11.17) |
| 05:16 | `7ff1d5d8` | The earth root's format, merge and signature (E4b) |
| 05:25 | `b02c3144` (merge) | Merge hud-damage-status (merge queue, batch 13) |
| 05:25 | `d710b730` (merge) | Merge paths-follow-dem (merge queue, batch 13) |
| 05:25 | `8c13f3ee` | Spec: next rows in queue order (merge queue, batch 13) |
| 05:56 | `9d969b2d` | Spec: version numbers at landing (11.21, 11.20) |
| 06:27 | `82be3fc8` (merge) | Merge e4b-earth-root (merge queue, batch 14) |
| 06:27 | `0d204fc0` | Spec: next rows in queue order (merge queue, batch 14) |
| 06:59 | `853be379` | Spec: version numbers at landing (11.22) |
| 07:32 | `697ad028` | A join the server refuses ends the browser's start with the reason |
| 08:05 | `59a5a817` (merge) | Merge web-room-name-taken (merge queue, batch 15) |
| 08:05 | `188551c4` | Spec: version numbers at landing (11.23) |
| 08:39 | `bba4d9c4` | Per-step memory caps for the big region build: package 28 GB, tunnels 24 GB, the other piece steps 14 GB (spec row next) |
| 08:54 | `2c5de457` | CLAUDE.md: a production release updates server, maps, web page, ride page and workshop app together |
| 08:54 | `aa2e2522` (merge) | Merge release-rule-prod (merge queue, batch 16) |
| 08:56 | `8732c60c` | Release 0.2.15 |
| 09:02 | `fdde3164` (merge) | Merge two-pass-caps (merge queue, batch 17) |
| 09:12 | `4d649572` | The temperature comes from the place, date, hour and altitude, not a fixed 18 °C |
| 09:17 | `a1bcd2bd` | The preset grid names the preset at the place's temperature; tests follow |
| 09:41 | `f11bfe60` | Spec: version numbers at landing (11.24) |
| 09:42 | `0619befc` | No concrete on a road surface: bridge decks settle under the surfaces drawn on them |
| 09:51 | `044a02b9` (merge) | Merge origin/main into the 0.2.15 release commit |
| 10:05 | `c5f520b2` | README: the latest release is v0.2.15 |
| 10:06 | `8b7a334a` | README: download the app from the 0.2.15 release, worlds stream from the server |
| 10:10 | `149930f2` | Hairline cracks between junction surfaces and road strips closed: the seams share their vertices |
| 10:12 | `3f6bc760` | The 'missed the turn' notice shows only when the server did not take the rider's choice; the server logs every refusal |
| 10:21 | `59c1c0f2` | Key control: a soft lock at 0 W – down stops at 0 W, a second press brakes, a third press while standing reverses; up from reverse rides forward |
| 10:29 | `2b98c7da` | CLAUDE.md: production installs the release's published files, never rebuilds them |
| 10:32 | `848adbf2` (merge) | Merge docs-release-0.2.15 (merge queue, batch 18) |
| 10:34 | `2d773510` | Every release publishes the browser site zip and ocw-portrait (scripts/release-site.sh) |
| 10:55 | `d01e63f8` | Tests at the place's temperature; the snow test checks when a place turns white |
| 11:02 | `1dd18269` | A bridge deck also settles onto its own road where that road is drawn lower |
| 11:10 | `ab7e95d5` (merge) | Merge release-rule-assets (merge queue, batch 19) |
| 11:12 | `fb4e3cbc` | road_seams: type aliases, fmt |
| 11:34 | `45908ac6` | The HUD is rebuilt as one status line with icons (HUD rework H1, decided in chat 2026-12-21) |
| 11:40 | `e6fccf79` | Both apps ride from the earth root and pin its version (E4c, W7) |
| 11:45 | `cc94e3ac` | Merge queue notes each landed merge for the Windows catch-up; release web zip bundles no world by default |
| 11:45 | `f647ce27` (merge) | Merge release-site-portrait (merge queue, batch 20) |
| 11:45 | `349b6771` (merge) | Merge turn-mismatch-log (merge queue, batch 20) |
| 11:45 | `3f113cd4` (merge) | Merge soft-lock-zero-watts (merge queue, batch 20) |
| 11:45 | `3286adb0` (merge) | Merge road-seam-cracks (merge queue, batch 20) |
| 11:46 | `7d5d5022` | Spec: next rows in queue order (merge queue, batch 20) |
| 11:46 | `ecb6cc51` | Easing to the place's temperature keeps the other weather fields exact |
| 12:18 | `5b34ad69` | Ramps tagged incline onto a bridge deck fall from it; decks carry no main-road cap; same-layer bridges get the clearance |
| 12:42 | `469b26c3` | Red fedora: a free felt hat in the helmet selection, a look only |
| 12:46 | `cd26e0c5` | A reached weather shows its target's temperature exactly; the menu test at the place's temperature |
| 12:56 | `eb8d5482` | Spec: version numbers at landing (11.28, 11.27, 11.26, 11.25) |
| 12:59 | `db130a17` (merge) | Merge no-concrete-on-road (merge queue, batch 21) |
| 12:59 | `48255860` (merge) | Merge fix-catchup-webzip (merge queue, batch 21) |
| 12:59 | `7b0a5c9e` | Spec: next rows in queue order (merge queue, batch 21) |
| 13:00 | `86a70129` | The damage status test follows the H1 status line: icons with RideView::damage, details with the HUD details |
| 13:02 | `bb827d96` | Red fedora: doc comment for clippy |
| 13:25 | `e418f502` | The version and the commit on the browser site's pages, in the workshop app and in the server's page data (v-next) |
| 13:40 | `beacbfb1` | A preset's temperature is the place's air plus a fixed offset per preset (9H Q15 (c)) |
| 13:40 | `fd393aa2` | Scene: snowfall on the Envalira at the place's temperature |
| 13:40 | `f4cf02ff` | Offsets test: the storm's rain holds +1 °C, so check mist instead |
| 13:51 | `40653f79` | Christmas hat: a free Santa hat with the "newk it" logo in the helmet selection, a look only |
| 13:58 | `25992ed9` | Spec: version numbers at landing (11.30, 11.29) |
| 13:59 | `32ea584c` (merge) | Merge e4c-apps-read-earth (merge queue, batch 22) |
| 13:59 | `e9c9918e` | Spec: next rows in queue order (merge queue, batch 22) |
| 14:00 | `1cb01cf3` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a745c21fb1516fb1e |
| 14:14 | `58dc5ec2` | Plants and rider no longer flash into the sun in the mountains' shadow: a new terrain-shadow grid keeps the casters until its lines come; flash check for test videos (spec 4.5, 11.4) |
| 14:20 | `58b4d7d8` | Flash check: real cells of the Comella ride before (found) and after the fix (clean); spec numbers of the check |
| 14:29 | `993d26ad` (merge) | Merge remote-tracking branch 'origin/main' into regional-weather |
| 14:29 | `a293b550` | fmt |
| 14:45 | `17856711` | Spec: version numbers at landing (11.31) |
| 14:46 | `31e4f9f4` (merge) | Merge temperature-by-place (merge queue, batch 23) |
| 14:46 | `f27ebb02` (merge) | Merge bridge-crossing-clearance (merge queue, batch 23) |
| 14:46 | `07069959` | Spec: next rows in queue order (merge queue, batch 23) |
| 14:48 | `e0747844` | The status line is centred at the top (user, 2026-12-21: "center the top level HUD") |
| 15:21 | `5e7c102c` | Detailed close plant models from the TreeGen Studio generator, in our low-poly look (T1) |
| 15:37 | `5de29026` | Weather by region: a preset holds for the whole room, real and simulated weather per 25 km cell at each rider's place |
| 15:40 | `5035ac3d` | E4d: the game server rides the earth root and names it; earth publish and GC |
| 15:47 | `09577fb7` | E4d: box Notice::WorldChange (WorldGridId grew a field) |
| 15:47 | `92ca3f17` (merge) | Merge remote-tracking branch 'origin/main' into regional-weather |
| 15:52 | `977291a8` | E4d: the real check on leela in the spec; quiet probe |
| 15:59 | `dd91e0a4` | Spec: version numbers at landing (11.33, 11.32) |
| 16:00 | `20e4bdc1` (merge) | Merge red-fedora (merge queue, batch 24) |
| 16:00 | `aa14bb68` (merge) | Merge plant-flash-fix (merge queue, batch 24) |
| 16:00 | `063febce` (merge) | Merge version-on-pages (merge queue, batch 24) |
| 16:00 | `73c4a5ec` (merge) | Merge hud-h1-status-line (merge queue, batch 24) |
| 16:00 | `52deeb23` | Spec: next rows in queue order (merge queue, batch 24) |
| 16:44 | `72a514db` | E4d: the desktop test's WorldGridId names earth |
| 17:07 | `3c480e1e` | Close plant level in the renderer (T2, WIP) |
| 17:07 | `23c03c24` | Spec: version numbers at landing (11.37, 11.36, 11.35, 11.34) |
| 17:14 | `ef57ebab` | Close plants: the dither test counts pixels |
| 17:42 | `59147895` (merge) | Merge e4d-server-earth (merge queue, batch 25) |
| 17:42 | `5ea3e270` | Spec: next rows in queue order (merge queue, batch 25) |
| 18:09 | `c572ae82` | WIP: a path crosses a road without a junction by dipping under it |
| 18:15 | `50528bf1` | A way ending on a road meets it and does not dip; one crossing at a polyline point counts once; spec row |
| 18:15 | `fee1592d` (merge) | Merge origin/main into paths-under-roads |
| 18:24 | `325d4353` | Spec: version numbers at landing (11.38) |
| 18:30 | `2e83ea8e` | The price of a short dip is 4,000 per metre: the upper main road stays near its cap |
| 19:26 | `65dcf374` | The price of a short dip is 1,000 per metre: a main road stays within 0.15 m of its cap where the headroom cannot be reached |
| 19:27 | `5d5dd3c9` (merge) | Merge remote-tracking branch 'origin/main' into regional-weather |
| 20:15 | `b52be404` | E4e: four regions on one earth: far view, routes, names and the connected region (work in progress) |
| 20:18 | `9cc59a47` (merge) | Merge regional-weather (merge queue, batch 26) |
| 20:18 | `7266bf65` | Spec: version numbers at landing (11.39) |
| 20:22 | `10e5f3dc` | The detailed close plant models are drawn near the camera on the desktop (T2) |
| 20:40 | `146c89a8` | The "newk it" down tube word is whole again far from a world's origin; the bike's hubs entirely green, its spokes black |
| 20:56 | `41572658` | E4e: tests of four regions on one earth |
| 21:00 | `79fea5c6` | Weather: no sun through a closed deck, strikes with one identity in every cell, each client only the cells near its rider |
| 21:00 | `23dd36ea` (merge) | Merge remote-tracking branch 'origin/main' into regional-weather-2 |
| 21:36 | `8e411a84` | Close Norway spruces get a real conifer crown: tiers of drooping branch whorls on the basic model's cone |
| 21:42 | `d59b72b9` | Regional weather follow-up: older apps in the host's cell keep the room's message, tests read directed snapshots, spec row |
| 22:10 | `952fe03b` | Fixed: riders and cars stand on the road that is drawn |
| 22:22 | `33e8b629` | WIP note (deb restart): running at the restart – merge-check of d59b72b9 (log ~/tmp/rw2-mergecheck.log) and the after pictures on marge (rain-light-after); left: rerun both, before/after comparison, push, merge-queue add |
| 22:22 | `64881b79` | Andorra trial config for the paths-under-roads builds (marge's data copy) |
| 22:22 | `2f3742bc` | E4e: state before the deb restart (no code change) |
| 23:15 | `8ad35e11` | A dip its ramps cannot reach (the ways share a vertex a few metres away) gets no rows and is listed short |
| 23:19 | `6ab13f3f` | Fix the fixture of the unreachable dip test (one crossing) |
| 23:21 | `ccc5cbc7` | Close plants: the flash check's ride as a shot list |
| 23:23 | `8586318a` | Docs: a distilled, current-state summary of the spec |
| 23:33 | `f84b7e62` (merge) | Merge spec-distilled (merge queue, batch 27) |
| 23:43 | `e365d6b1` | Release 0.2.16 |
| 23:51 | `be434e93` | Shot list for the Andorra path dip |

## Builds and build servers

602 build/test runs on the build machines, 186.4 h in total, 88 failed; 1376 server samples; cargo compiled 118847 crates in 69.0 h, 43.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 3 | 2.1 | 1.9 | 50 | 0.0 | 1 | 74% |
| leela | 170 | 47.4 | 15.3 | 32968 | 8.9 | 22 | 99% |
| macos | 122 | 16.7 | 3.1 | 6939 | 7.3 | 19 | 100% |
| marge | 227 | 79.2 | 26.0 | 47911 | 24.3 | 30 | 100% |
| ocw-ibg-build | 80 | 41.0 | 22.8 | 30979 | 2.4 | 16 | 100% |

Failed runs:

- 00:38 leela: `bash walls-before-build.sh` (exit 127, log `build-log/003844-leela-158944.log`)
- 01:58 marge: `OCW_TP_NAME=liechtenstein-2pass OCW_TP_DATA=$HOME/src/OCW/data/pilot scripts/two` (exit 101, log `build-log/015828-marge-321408.log`)
- 02:24 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/022413-marge-412179.log`)
- 02:43 marge: `make test-web-room-image ROOM_IMAGE_URL=https://ocw-test.newk.it/ride/` (exit 2, log `build-log/024330-marge-432600.log`)
- 02:24 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/022413-leela-412178.log`)
- 02:43 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --ro` (exit 1, log `build-log/024349-marge-433089.log`)
- 02:21 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/022141-leela-408771.log`)
- 02:21 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/022141-ocw-ibg-build-408772.log`)
- 02:54 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/025437-ocw-ibg-build-443936.log`)
- 03:49 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/034912-leela-575303.log`)
- 03:49 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/034912-marge-575302.log`)
- 04:20 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/042009-leela-669794.log`)
- 04:20 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/042009-marge-669793.log`)
- 00:11 leela: `OCW_TP_NAME=tenerife-fix-20261220 OCW_TP_VERSION=tenerife-fix-20261220 OCW_TP_DA` (exit 143, log `build-log/001145-leela-4187343.log`)
- 07:16 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --ro` (exit 1, log `build-log/071603-marge-1226437.log`)
- 07:18 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --ro` (exit 1, log `build-log/071853-marge-1286192.log`)
- 04:51 marge: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_VERSION=bf-north-20261220-p13 O` (exit 4, log `build-log/045137-marge-763825.log`)
- 08:07 marge: `python3 scripts/test-web-room-image.py --url https://ocw-test.newk.it/ride/ --ro` (exit 1, log `build-log/080702-marge-1348758.log`)
- 08:39 marge: `OCW_SHOTS_OUT=test-output/bridge-crossing/before scripts/grid-world-shots.sh ocw` (exit 1, log `build-log/083944-marge-1451236.log`)
- 08:39 leela: `set -e D=test-output/2026-12-21-no-concrete-on-road; mkdir -p $D L=$HOME/ocw-two` (exit 101, log `build-log/083935-leela-1450929.log`)
- 08:52 macos: `cargo fmt --all --check && cargo test -p ocw-sky -p ocw-weather -p ocw-protocol ` (exit 1, log `build-log/085255-macos-1471524.log`)
- 09:30 macos: `cargo clippy -p ocw-world -p ocw-sim -p ocw-server -p ocw-client --all-targets -` (exit 101, log `build-log/093015-macos-1586912.log`)
- 08:56 marge: `OCW_SHA=8732c60c scripts/release-web.sh` (exit 2, log `build-log/085648-marge-1481247.log`)
- 09:52 leela: `cargo test -p ocw-ui -p ocw-desktop -p ocw-web > /tmp/ocw-softlock-t.log 2>&1; r` (exit 101, log `build-log/095226-leela-1615890.log`)
- 10:00 leela: `cargo test --no-fail-fast -p ocw-ui -p ocw-desktop -p ocw-web > /tmp/ocw-softloc` (exit 101, log `build-log/100014-leela-1623259.log`)
- 10:01 leela: `cargo test --no-fail-fast -p ocw-client -p ocw-desktop -p ocw-web > /tmp/ocw-sof` (exit 101, log `build-log/100139-leela-1624843.log`)
- 09:12 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/091229-ocw-ibg-build-1505683.log`)
- 10:40 leela: `bash e4c-real-check.sh` (exit 101, log `build-log/104028-leela-1744970.log`)
- 10:10 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/101045-ocw-ibg-build-1640905.log`)
- 11:11 leela: `bash e4c-real-check.sh` (exit 1, log `build-log/111120-leela-1783471.log`)
- 10:55 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/105520-ocw-ibg-build-1763649.log`)
- 11:28 leela: `bash e4c-real-check.sh` (exit 1, log `build-log/112822-leela-1863012.log`)
- 11:46 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/114622-marge-1895487.log`)
- 11:34 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/113405-ocw-ibg-build-1871403.log`)
- 13:25 macos: `python3 scripts/test_flash_detect.py Synthetic` (exit 1, log `build-log/132553-macos-2155274.log`)
- 13:26 macos: `python3 scripts/test_flash_detect.py Synthetic` (exit 1, log `build-log/132620-macos-2155902.log`)
- 13:21 leela: `OCW_SHOTS_OUT=test-output/plant-flash/2026-12-21 scripts/grid-world-shots.sh ocw` (exit 1, log `build-log/132142-leela-2148772.log`)
- 13:25 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/132526-marge-2154104.log`)
- 14:05 macos: `python3 scripts/test_flash_detect.py Synthetic` (exit 1, log `build-log/140522-macos-2207766.log`)
- 14:05 macos: `python3 scripts/test_flash_detect.py Synthetic` (exit 1, log `build-log/140553-macos-2210325.log`)
- 15:12 leela: `scripts/hats-snow-forest.sh shot t1 14 -12902,30167` (exit 1, log `build-log/151254-leela-2372504.log`)
- 15:47 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/154729-ocw-ibg-build-2478289.log`)
- 15:47 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/154729-marge-2478288.log`)
- 16:50 macos: `cd tools/plantgen && (test -d node_modules/threejs-tree-gen || ~/.local/bin/npm ` (exit 1, log `build-log/165019-macos-2609384.log`)
- 15:47 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/154734-marge-2478903.log`)
- 17:03 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 101, log `build-log/170326-macos-2634370.log`)
- 17:07 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 101, log `build-log/170719-macos-2640424.log`)
- 17:07 macos: `cargo fmt --all --check && cargo clippy -p ocw-render --all-targets -- -D warnin` (exit 101, log `build-log/170730-macos-2640964.log`)
- 18:10 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 1, log `build-log/181025-macos-37981.log`)
- 18:24 marge: `ocw_rc=0; ocw_s=$(date +%s); ( python3 tools/build-dashboard/spec_questions.py l` (exit 1, log `build-log/182458-marge-121055.log`)
- 18:21 macos: `cargo test -p ocw-worldstore -p ocw-client --lib 2>&1 | tail -150` (exit 255, log `build-log/182135-macos-116565.log`)
- 18:36 marge: `scripts/hats-probe.sh tenerife-main-20261221 Las+Cañadas+(TF-21) 14; scripts/hat` (exit 2, log `build-log/183621-marge-138374.log`)
- 18:32 leela: `set -o pipefail; mkdir -p ~/ocw-height-probe; cargo build -p ocw-render --releas` (exit 255, log `build-log/183247-leela-129938.log`)
- 18:32 marge: `cargo test -p ocw-render -p ocw-client -p ocw-ui -p ocw-web -p ocw-desktop --lib` (exit 255, log `build-log/183247-marge-129917.log`)
- 18:36 marge: `scripts/hats-probe-run.sh` (exit 1, log `build-log/183629-marge-138593.log`)
- 18:17 marge: `scripts/forest-perf-matrix.sh --machine marge --allow-kiosk` (exit 255, log `build-log/181713-marge-111007.log`)
- 18:10 leela: `set -e; cargo build --release -p ocw-desktop; M="scripts/forest-perf-matrix.sh -` (exit 255, log `build-log/181025-leela-38005.log`)
- 18:11 marge: `cargo build -p ocw-desktop && make web && git log --oneline -1 2>/dev/null; ls -` (exit 255, log `build-log/181135-marge-44360.log`)
- 18:31 ocw-ibg-build: `cargo clippy -p ocw-worldgen -p ocw-world -p world-builder --all-targets -- -D w` (exit 255, log `build-log/183101-ocw-ibg-build-127998.log`)
- 18:29 ocw-ibg-build: `cargo clippy -p ocw-world -p ocw-sim -p ocw-render -p ocw-client -p world-builde` (exit 255, log `build-log/182957-ocw-ibg-build-126602.log`)
- 18:23 ocw-ibg-build: `cargo check --workspace --all-targets 2>&1 | grep -v "^ *\(Compiling\|Checking\|` (exit 255, log `build-log/182311-ocw-ibg-build-118640.log`)
- 18:37 marge: `scripts/hats-probe-run.sh` (exit 1, log `build-log/183759-marge-141240.log`)
- 18:38 leela: `set -o pipefail; mkdir -p ~/ocw-height-probe; cargo build -p ocw-render --releas` (exit 1, log `build-log/183844-leela-142906.log`)
- 18:38 marge: `scripts/test-web-where-to-ride.py --dir ~/ocw-wtr-before/web --label before --ca` (exit 1, log `build-log/183854-marge-143193.log`)
- 18:39 marge: `command -v import xdotool Xvfb; scripts/where-to-ride-x11.sh ~/ocw-wtr-before/oc` (exit 127, log `build-log/183918-marge-144123.log`)
- 18:54 leela: `set -o pipefail; mkdir -p ~/ocw-height-probe; cargo build -p ocw-render --releas` (exit 1, log `build-log/185458-leela-173093.log`)
- 18:54 ocw-ibg-build: `set -o pipefail; mkdir -p ~/ocw-height-probe; cargo build -p ocw-render --releas` (exit 1, log `build-log/185458-ocw-ibg-build-173092.log`)
- 18:52 ocw-ibg-build: `cargo clippy -p ocw-world -p ocw-sim -p ocw-render -p ocw-client -p world-builde` (exit 127, log `build-log/185232-ocw-ibg-build-170141.log`)
- 19:19 leela: `bash ~/ocw-height-probe/run.sh before 47931` (exit 1, log `build-log/191933-leela-264065.log`)
- 19:40 macos: `cargo test -q -p ocw-world --lib grid && cargo test -q -p ocw-worldstore && carg` (exit 101, log `build-log/194034-macos-299043.log`)
- 18:55 ocw-ibg-build: `set -o pipefail; mkdir -p ~/ocw-height-probe; cargo build -p ocw-render --releas` (exit 1, log `build-log/185539-ocw-ibg-build-173978.log`)
- 19:42 marge: `scripts/render-scenes.sh --out test-output/scenes/2026-12-21-194235 --only 'navi` (exit 1, log `build-log/194235-marge-301429.log`)
- 20:04 marge: `cargo test -p ocw-render --lib navi` (exit 101, log `build-log/200458-marge-327498.log`)
- 19:39 leela: `bash ~/ocw-height-probe/run.sh before 47931; bash ~/ocw-height-probe/duo.sh befo` (exit 1, log `build-log/193916-leela-297208.log`)
- 19:47 macos: `cargo test -q -p ocw-world --lib grid::tests && cargo test -q -p ocw-worldstore ` (exit 101, log `build-log/194727-macos-307954.log`)
- 19:07 ocw-ibg-build: `set -o pipefail; cargo check --workspace --all-targets 2>&1 | tail -40; cargo te` (exit 101, log `build-log/190731-ocw-ibg-build-190570.log`)
- 20:16 ocw-ibg-build: `cargo clippy -p ocw-sim -p world-builder -p ocw-render -p ocw-client --all-targe` (exit 101, log `build-log/201623-ocw-ibg-build-344620.log`)
- 19:43 marge: `O=test-output/2026-12-21; C="andorra-mouse blackforest-mouse blackforest-keys"; ` (exit 1, log `build-log/194312-marge-302395.log`)
- 20:15 macos: `cargo test -q -p world-builder earth && cargo test -q -p ocw-ui --lib far_view &` (exit 101, log `build-log/201551-macos-343810.log`)
- 20:31 macos: `cargo test -q -p world-builder earth && cargo test -q -p ocw-ui --lib far_view &` (exit 101, log `build-log/203136-macos-428328.log`)
- 20:37 macos: `cargo test -q -p world-builder earth && cargo test -q -p ocw-ui --lib far_view &` (exit 101, log `build-log/203728-macos-435221.log`)
- 20:41 macos: `cargo test -q -p world-builder earth && cargo test -q -p ocw-ui --lib far_view &` (exit 101, log `build-log/204104-macos-440203.log`)
- 20:39 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/203946-marge-438446.log`)
- 20:44 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/204401-marge-445379.log`)
- 23:16 macos: `cargo fmt --all --check && cargo clippy -p ocw-render --all-targets -- -D warnin` (exit 1, log `build-log/231655-macos-45868.log`)
- 23:11 leela: `cargo build -q --release -p world-builder 2>&1 | tail -3; for f in ~/ocw-two-pas` (exit 2, log `build-log/231111-leela-15966.log`)
- 23:32 ocw-ibg-build: `cargo build --release -p world-builder && for w in liechtenstein-nogl-20261220 a` (exit 101, log `build-log/233225-ocw-ibg-build-70472.log`)
- 23:44 Win11Builder: `cargo build --release -p ocw-desktop -p ocw-server -p world-builder -p ocw-studi` (exit 1, log `build-log/234458-Win11Builder-173775.log`)

Longest runs:

- 276 min on leela: `OCW_TP_NAME=tenerife-fix-20261220 OCW_TP_VERSION=tenerife-fix-20261220 OCW_TP_DA`
- 180 min on marge: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_VERSION=bf-north-20261220-p13 O`
- 109 min on Win11Builder: `cargo test --workspace`
- 92 min on ocw-ibg-build: `OCW_TP_NAME=blackforest-north-cb-20261220 OCW_TP_DATA=$HOME/ocw-two-pass/data/bl`
- 92 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s`

## Token usage

1.23 B tokens in 6,033 model messages (output 3.8 M, cache reads 1.15 B, cache writes 74.4 M, uncached input 13 k). Full breakdown: [tokens.json](tokens.json).

This day's video still shows the old numbers, which were too low: 1,189 million tokens and 35 kg CO2e.

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 506.3 M | 1.6 M | 2,418 |
| Planning & spec | 156.6 M | 498 k | 822 |
| UI & menus | 148.4 M | 477 k | 724 |
| Build, release & infra | 82.6 M | 186 k | 506 |
| Sky, time & weather | 71.3 M | 217 k | 291 |
| Riders & bikes | 61.9 M | 200 k | 257 |
| Materials & look | 61.1 M | 226 k | 291 |
| Worlds & terrain | 57.7 M | 154 k | 307 |
| Multiplayer & server | 56.4 M | 174 k | 269 |
| Art project | 24.4 M | 60 k | 148 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Concrete showing on road surfaces | Other | 55.6 M | 137 k |
| agent: Riders and cars bump on flat road | Riders & bikes | 55.3 M | 188 k |
| agent: Regional weather in 25 km cells | Sky, time & weather | 54.5 M | 186 k |
| agent: HUD H1: new status line + spec plan | UI & menus | 54.1 M | 164 k |
| agent: Fix flashing plants in earth ride | Planning & spec | 52.6 M | 117 k |
| agent: Red fedora in helmet selection | Other | 47.9 M | 143 k |
| agent: walls-check: no wall on a road | Other | 40.6 M | 112 k |
| agent: E4d: server, join info, publishing | Multiplayer & server | 39.3 M | 108 k |
| agent: Paths dip under roads rule | Other | 37.6 M | 140 k |
| agent: HUD temperature vs snow mismatch | UI & menus | 37.5 M | 90 k |
| agent: Where to ride: pick start, live map list | Other | 34.6 M | 172 k |
| agent: Plants T2: close level in renderer | Planning & spec | 33.4 M | 125 k |
| agent: Plants T1: ProcThreeTree trial | Planning & spec | 33.0 M | 104 k |
| agent: Bridge crossing road at grade (LI) | Worlds & terrain | 32.7 M | 101 k |
| agent: Forest performance test (separate) | Other | 32.2 M | 103 k |
| agent: HUD H2: navi screens + N cycling | UI & menus | 31.4 M | 137 k |
| agent: Hairline gaps at junction seams | Other | 30.9 M | 84 k |
| agent: E4c: apps read earth root, pin | Other | 30.7 M | 96 k |
| agent: Soft lock at 0 W (keys) | Other | 28.4 M | 92 k |
| coordination: [{'text': "By the way, the hubs of the NewKid bike, they're entirely green. Chec… | Materials & look | 27.7 M | 43 k |
| agent: Fix newk it down tube lettering | Other | 24.5 M | 77 k |
| agent: HUD bike + rider status with damage | UI & menus | 22.9 M | 80 k |
| agent: Parked cars stand on all wheels | Materials & look | 20.3 M | 110 k |
| coordination: [{'text': 'i dont see the paths. you have to take the image from an angle so tha… | Other | 18.7 M | 27 k |
| coordination | Art project | 16.9 M | 45 k |
| agent: Los Batanes paths lifted 57 m | Other | 16.7 M | 25 k |
| agent: S0: time each roads-build step | Build, release & infra | 16.0 M | 39 k |
| agent: E4e: four regions as one earth | Other | 15.9 M | 73 k |
| agent: Rooms on ocw-test: no image | Other | 15.5 M | 29 k |
| agent: Version + commit on site pages, workshop | Build, release & infra | 14.0 M | 37 k |
| agent: Release 0.2.15 (build + GitHub) | Build, release & infra | 13.9 M | 36 k |
| agent: Iconic hat shots in sunny landscapes | Other | 12.5 M | 40 k |
| coordination: spec 4.7.5, E6: if the host selects a preset, the preset is valid for the entire… | Sky, time & weather | 12.1 M | 23 k |
| coordination: Update the status line: "32.4 km/h 245 W │ ⛰ 7.3 % ⟳ 88 ♥ 142 ⏱ 1:12:05 │ ↑ 812 … | Worlds & terrain | 11.7 M | 14 k |
| agent: BF north rebuild (step 4) | Build, release & infra | 11.1 M | 27 k |
| agent: Plants: better close spruce crown | Planning & spec | 10.8 M | 49 k |
| agent: audit:spec-decisions | Planning & spec | 10.7 M | 27 k |
| coordination: can you create a distilled version of the specifications.md? structure it logica… | Build, release & infra | 10.4 M | 12 k |
| agent: E4b: earth root format, merge, sign | Other | 9.9 M | 82 k |
| agent: Honest missed-turn notice + server log | Multiplayer & server | 9.9 M | 54 k |

## CO2 footprint (estimate)

**≈ 36 kg CO2e (6.8–192)** – about as much as 3,470 hours of a laptop. 94 kWh (26–428). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 87 | 33 | 5.5–187 |
| Build machines and coordinator | 7.6 | 2.6 | 1.3–5.4 |
| **Total** | 94 | 36 | 6.8–192 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 1.8 busy | 0.24 | 0.082 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 19.6 busy | 1.5 | 0.51 |
| macos | 9.1 busy | 0.27 | 0.094 |
| marge | 22.2 busy | 3.3 | 1.1 |
| ocw-ibg-build | 17.2 busy | 1.7 | 0.59 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 14 (2.3–77) |
| UI & menus | 4.3 (0.76–23) |
| Planning & spec | 3.9 (0.58–23) |
| Build, release & infra | 2.2 (0.37–13) |
| Sky, time & weather | 1.8 (0.29–11) |
| Materials & look | 1.8 (0.33–9.8) |
| Riders & bikes | 1.8 (0.31–9.7) |
| Worlds & terrain | 1.7 (0.32–9.3) |
| Multiplayer & server | 1.4 (0.21–8.2) |
| Art project | 0.54 (0.069–3.4) |

## Prompts

46 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 08:16 | 4.8.6 Q1: a bridge can also be a freestanding structure (by the law of statics/physics). another option would be a small tunnel or underpass |
| 08:20 | pulling them apart sideways is not a good idea, or? |
| 08:29 | is there a limit for the height solve? |
| 08:42 | note that the weather is showing 18 degrees in the HUD whereas the world used some real time weather and put snow there, |
| 08:48 | planning: the HUD became quite cluttered. clean up an restructure, also an even cleaner/leaner version for mobile. You can use an icon for t |
| 08:50 | if we release the app and world maps to prod, would the desktop app use the right prod server for game stats and maps? |
| 08:53 | release the 0.2.15 build and maps to prod. update the documentation and website accordingly. make it a rule, that whenever we release to pro |
| 08:58 | planning: from a key control perspective, there should be a soft lock at 0 watts. this means you can keep pressing down until you are at 0 w |
| 09:00 | i agree to your two proposals: It also has two questions:  * (a) Which world for production's main room? Today it's Tenerife. Proposal: like |
| 09:02 | Answers to your questions:  1. Symmetric for up? From reverse, up goes back to 0 W and stops there; you release and press again to ride forw |
| 09:03 | i noticed a message when riding wild that the server has taken a different junction. does that mean the server also does take junctions? why |
| 09:13 | for b), what do you mean with every input? |
| 09:21 | okay, lets start with c and then keep an eye on it. can you log it on the server side if such a missmatch happens? |
| 09:22 | what are the open questions? |
| 09:26 | HUD/ Navi: grade, cadence, heart rate and time go also to the status line, but in a compact form, e.g. a logo and a number as heartrate toda |
| 09:26 | record an build the soft lock 0W |
| 09:27 | yes, keep the elevation profile |
| 09:27 | elaborate: Automatic screen switching after a crash or at a climb? |
| 09:30 | yes, let's implement the two usecases for Automatic screen switching after a crash or at a climb as you suggested. |
| 09:33 | Update the status line: "32.4 km/h   245 W  │  ⛰ 7.3 %  ⟳ 88  ♥ 142  ⏱ 1:12:05  │  ↑ 812 m  ↔ 48.3 km  │  Route de l'Envalira /  🧍🚲  / ☀ 4°  |
| 10:50 | show the version and build number, I mean the git commit, on the both test website and the production website. Is it also check also that it |
| 12:19 | Instead of a helmet, a writer can put on a red hat, similar to what the company Red Hat has as their logo. Take that as an inspiration and a |
| 13:08 | So which are the tagging errors in OpenStreetMap you refer to? |
| 13:16 | [{'text': "also add a unit test that checks for that behavior if there is anything flashing in the video that shouldn't be there.", 'type':  |
| 13:38 | Yeah, about the open question 9HQ15. So C would make the most sense. I mean, are there any online weather services included now we could que |
| 13:40 | Yeah, switch the weather to real for the test and public server. My question is the weather a room or world global setting, or is it also re |
| 13:53 | Yeah, center the top level HUD. |
| 13:54 | Do you have an estimation what's our render budget for the desktop version in terms of how many triangles we can put in there without breaki |
| 14:02 | here is a cool project to generate plants: https://github.com/SamG-Coder/ProcThreeTree?tab=MIT-1-ov-file live app: samg-coder.github.io/Proc |
| 14:26 | Q1: a, Q2,3: yes, as you propose. |
| 14:29 | spec 4.7.5, E6: if the host selects a preset, the preset is valid for the entire room, e.g. all cells/world. Besides from that, start implem |
| 16:48 | [{'text': 'but keep the test seperate, do not merge it yet', 'type': 'text'}] |
| 17:10 | [{'text': "create a couple of more iconic shots of writers wearing either a fedora or the Christmas hat in a beautiful landscape. So the wri |
| 17:12 | [{'text': "By the way, the hubs of the NewKid bike, they're entirely green. Check the imagery I sent you a while ago, if you have it still a |
| 20:58 | whats running? |
| 21:02 | if i restart deb real quick, would that be a problem for the other agents? |
| 22:21 | is the forest test done? |
| 22:21 | can you tell me when i can restart deb? |
| 23:09 | "continue". I've noted where each agent stopped in ~/tmp/restart-resume-2026-12-21.md and will wake them all from there. |
| 23:12 | can you create a distilled version of the specifications.md? structure it logically and remove loops, in the sense that something was decide |
| 23:40 | make the graphics photorealistic and physics realistic. pay attention to the lighting and shadows. be aware whats possible on the different  |
| 23:40 | are the fedora and christmas hat in main? |
| 23:41 | then create a new release and roll it out into production. |
| 23:50 | i want to reduce memory on deb to 12GB, i have to reboot, prepare for that and save status |
| 23:51 | when is a good time |
| 23:51 | i can wait a bit |

## Features

28 spec versions added, 1 landed by a merge; 0 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 11.12 | A room's ride shows its picture | 00:16 `83c93af4` | – |
| 11.13 | The junction way picker | 01:12 `185d2d6f` | – |
| 11.14 | The junction way picker | 02:11 `9a193e39` | – |
| 11.15 | Junction exits stay changeable until the last moment | 02:11 `9a193e39` | – |
| 11.16 | The earth root is built in five stages E4a | 03:11 `7ec74d31` | – |
| 11.17 | Build rule | 05:02 `328f7a7a` | – |
| 11.18 | The roads pass reports every step with its counts | 05:02 `328f7a7a` | – |
| 11.19 | The room picture test waits for the start cover and skips rooms a browser cannot join | 05:02 `328f7a7a` | – |
| 11.20 | With collisions and damage on, the HUD shows the bike's and the rider's status | 05:56 `9d969b2d` | – |
| 11.21 | Paths and tracks without a grade limit stay on their terrain in the height solve | 05:56 `9d969b2d` | – |
| 11.22 | The earth root's format, merge and signature are built | 06:59 `853be379` | – |
| 11.23 | A join the server refuses ends the browser's start with the reason instead of a cover tha… | 08:05 `188551c4` | – |
| 11.24 | The big region build has its own memory caps per step | 09:51 `044a02b9` (merge) | – |
| 11.25 | Every release publishes the browser site zip and the portrait worker | 12:56 `eb8d5482` | – |
| 11.26 | The 'missed the turn' notice shows only when the server did not take the rider's choice,… | 12:56 `eb8d5482` | – |
| 11.27 | Key control | 12:56 `eb8d5482` | – |
| 11.28 | Hairline cracks between the junction surfaces and the road strips closed | 12:56 `eb8d5482` | – |
| 11.29 | No concrete on a road surface | 13:58 `25992ed9` | – |
| 11.30 | The merge queue notes every landed merge for the Windows catch-up, and the release web zi… | 13:58 `25992ed9` | – |
| 11.31 | Both apps ride from the earth root and pin its version | 14:45 `17856711` | – |
| 11.32 | A preset's temperature is the place's air plus a fixed offset per preset | 15:59 `dd91e0a4` | – |
| 11.33 | Ramps tagged incline onto a bridge deck fall from it, and two bridges on one layer that c… | 15:59 `dd91e0a4` | – |
| 11.34 | Two free hats in the helmet selection, looks only | 17:07 `23c03c24` | – |
| 11.35 | Fixed: the plants and the rider no longer flash into the sun for two frames every second… | 17:07 `23c03c24` | – |
| 11.36 | The version and the commit are shown on the browser site's pages and in the workshop app | 17:07 `23c03c24` | – |
| 11.37 | The HUD is rebuilt as one status line with icons, and the navi gets bike-computer screens… | 17:07 `23c03c24` | – |
| 11.38 | The game server rides the earth root and names it | 18:24 `325d4353` | – |
| 11.39 | Weather by region | 20:18 `7266bf65` | – |

Releases:

- 10:05 v0.2.15 (pre-release)

## Agent jobs

51 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Day video 2026-12-20 | a784b304 | 00:17 | 01:27 | reported |  |  |
| Bridge railings cut back at junctions | a1f58ef8 | 00:25 | 00:25 | merged |  |  |
| Rooms on ocw-test: no image | a01887a0 | 00:25 | 18:51 | reported |  |  |
| walls-check: no wall on a road | ab73e18a | 00:25 | 06:09 | merged |  |  |
| Day video 2026-12-19 | a6d8b6dd | 00:34 | 00:34 | reported |  |  |
| Junction way picker: touch + rotate keys | ac720a2b | 01:19 | 02:56 | merged |  |  |
| HUD bike + rider status with damage | ae5d2ebd | 01:35 | 06:10 | merged |  |  |
| S0: time each roads-build step | af866481 | 01:50 | 06:10 | merged |  |  |
| E4a: forward-compatible world format | a6fbcaaf | 04:47 | 04:47 | merged |  |  |
| E4b: earth root format, merge, sign | a05fe37f | 04:47 | 10:27 | merged |  |  |
| Los Batanes paths lifted 57 m | ab228fb5 | 05:15 | 08:01 | reported |  |  |
| Concrete showing on road surfaces | a12b45f9 | 07:49 | 14:26 | merged |  |  |
| Bridge crossing road at grade (LI) | a745c21f | 07:50 | 16:54 | merged |  |  |
| Hairline gaps at junction seams | af344a2e | 08:41 | 13:07 | merged |  |  |
| HUD temperature vs snow mismatch | acdad63d | 08:42 | 16:54 | merged |  |  |
| Release 0.2.15 | a2942e0c | 08:55 | 18:51 | reported |  |  |
| BF north rebuild (step 4) | a5d312f9 | 09:02 | 10:27 | merged |  |  |
| Honest missed-turn notice + server log | a21a7ec0 | 09:22 | 13:07 | merged |  |  |
| Soft lock at 0 W | a66849fc | 09:27 | 18:51 | merged |  |  |
| HUD H1: new status line | a326610b | 10:05 | 17:11 | merged |  |  |
| E4c: apps read earth root, pin | aeb40df4 | 10:28 | 14:51 | merged |  |  |
| Version + commit on site pages, workshop | ac9eeebb | 10:51 | 17:11 | merged |  |  |
| Fix catch-up noting + web zip worlds | a0605b6c | 11:43 | 14:26 | merged |  |  |
| Red fedora in helmet selection | ac05abf9 | 12:20 | 17:11 | merged |  |  |
| Fix flashing plants | a86b8ceb | 13:16 | 17:11 | merged |  |  |
| Plants T1: TreeGen trial | a24e80fc | 14:26 | 16:21 | reported |  |  |
| Regional weather in 25 km cells | a13139b7 | 14:29 | 21:00 | merged |  |  |
| E4d: server, join info, publishing | ae73b754 | 14:52 | 18:51 | merged |  |  |
| Video: two hats in snowy Black Forest | a0a2ac8c | 15:11 | 15:30 | reported |  |  |
| Plants T2: close level | afa55842 | 16:49 |  | started |  |  |
| Plants: conifer crowns | ad7d2af4 | 16:49 |  | started |  |  |
| Forest performance test | a5a0c65b | 16:53 | 23:13 | reported |  |  |
| Paths dip under roads rule | a3294fdc | 16:55 |  | started |  |  |
| Fix newk it down tube lettering | a68eb9ba | 17:10 |  | started |  |  |
| Red fedora + Christmas hat | a7f0f5b0 | 17:11 | 17:11 | merged |  |  |
| Iconic hat shots | a249ca24 | 17:11 | 19:28 | reported |  |  |
| HUD H2: navi screens | a2a5d828 | 17:12 |  | started |  |  |
| Where to ride: pick start, live map list | a2fd3cce | 18:10 |  | started |  |  |
| Riders and cars bump on flat road | ac63240c | 18:10 |  | started |  |  |
| Parked cars stand on all wheels | a5c9f435 | 18:11 |  | started |  |  |
| Tenerife two-pass test build | a2ca5b41 | 18:51 | 18:51 | reported |  |  |
| Andorra roundabout walls: investigate | a1005800 | 18:52 | 18:52 | merged |  |  |
| E4e: four regions as one earth | a5a4a5c1 | 19:29 |  | started |  |  |
| Distil spec part B | aaa33252 | 23:13 | 23:15 | reported |  |  |
| Distil spec part F | aa30f91c | 23:13 | 23:14 | reported |  |  |
| Distil spec part E | a707d7dc | 23:14 | 23:16 | reported |  |  |
| Distil spec part C | a89f10e4 | 23:15 | 23:16 | reported |  |  |
| Distil spec part D | adebbab4 | 23:16 | 23:18 | reported |  |  |
| Distil spec part A | acbbbae0 | 23:16 | 23:18 | reported |  |  |
| Distilled spec: merge parts | aac25bce | 23:18 | 23:32 | reported |  |  |
| Release 0.2.16: build and publish | a009dfd4 | 23:42 |  | started |  |  |

## Incidents

207 collected (disk-full 15, janitor-delete 156, machine-offline 11, machine-online 10, runs-failed 1, unit-failed 14), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | Win11Builder | disk B: on Win11Builder at 92 % |
| 00:16 | janitor-delete | marge | janitor copy OCW-web-room-image-test (0.0 GB) |
| 00:21 | janitor-delete | macos | janitor delete OCW-web-room-image-test/target (21.0 GB) |
| 00:21 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab228fb597d2a968e/target (1.2 GB) |
| 00:26 | janitor-delete | marge | janitor delete OCW-web-room-image-test (53.2 GB) |
| 00:26 | janitor-delete | macos | janitor delete OCW-web-room-image-test (0.1 GB) |
| 01:00 | janitor-delete | marge | janitor delete OCW/target (0.5 GB) |
| 01:46 | disk-full | marge | disk home on marge at 90 % |
| 01:56 | janitor-delete | macos | janitor delete OCW-worktree-agent-ac720a2b747eeb09e/target (42.0 GB) |
| 02:07 | janitor-delete | marge | janitor delete OCW-worktree-agent-ac720a2b747eeb09e/target (68.1 GB) |
| 02:07 | janitor-delete | marge | janitor delete OCW-globe-roads-shots/target (4.1 GB) |
| 02:07 | janitor-delete | marge | janitor delete OCW-wro2-before/target (9.2 GB) |
| 02:07 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9e348483c5f7e285/target (51.5 GB) |
| 02:07 | janitor-delete | marge | janitor delete OCW/target (0.6 GB) |
| 02:12 | janitor-delete | leela | janitor delete OCW-junction-late-lock (50.0 GB) |
| 02:12 | janitor-delete | macos | janitor failed OCW-junction-late-lock (0.0 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-andorra-nogl-rebuild/target (7.2 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-fix-invisible-paths/target (7.3 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-paths-no-grade-limit/target (6.0 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-vr-stick-control/target (49.1 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-worktree-agent-a1f58ef8229f7b0c4/target (15.8 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-worktree-agent-ab228fb597d2a968e/target (3.2 GB) |
| 02:41 | janitor-delete | leela | janitor delete OCW-worktree-agent-af8664818d57ecfb9/target (3.2 GB) |
| 03:07 | janitor-delete | marge | janitor delete OCW-junction-late-lock/target (32.3 GB) |
| 03:07 | janitor-delete | marge | janitor delete OCW-worktree-agent-af8664818d57ecfb9/target (3.2 GB) |
| 03:27 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:30 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:38 | machine-online | Win11Builder | Win11Builder back online |
| 03:40 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:43 | janitor-delete | marge | janitor copy OCW-e4a-forward-compatible (0.0 GB) |
| 03:50 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:15 | janitor-delete | marge | janitor delete OCW-e4a-forward-compatible (54.1 GB) |
| 04:15 | janitor-delete | marge | janitor delete OCW-e4a-forward-compatible/target (108.9 GB) |
| 04:15 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae5d2ebd8b09f177e/target (9.4 GB) |
| 04:15 | janitor-delete | marge | janitor delete OCW/target (0.0 GB) |
| 04:35 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:45 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:03 | janitor-delete | leela | janitor delete OCW-walls-check (51.1 GB) |
| 05:03 | janitor-delete | ocw-ibg-build | janitor delete OCW-walls-check (23.5 GB) |
| 05:03 | janitor-delete | leela | janitor delete OCW-roads-step-timing (44.4 GB) |
| 05:03 | janitor-delete | marge | janitor delete OCW-roads-step-timing (6.8 GB) |
| 05:03 | janitor-delete | ocw-ibg-build | janitor delete OCW-roads-step-timing (48.6 GB) |
| 05:04 | janitor-delete | marge | janitor copy OCW-web-room-image-fix (0.0 GB) |
| 05:15 | janitor-delete | marge | janitor delete OCW-web-room-image-fix/target (53.2 GB) |
| 05:25 | janitor-delete | marge | janitor delete OCW-web-room-image-fix (0.1 GB) |
| 05:25 | janitor-delete | macos | janitor delete OCW-web-room-image-fix (21.1 GB) |
| 05:56 | janitor-delete | marge | janitor copy OCW-hud-damage-status (0.0 GB) |
| 06:11 | janitor-delete | leela | janitor delete OCW-hud-damage-status (23.4 GB) |
| 06:11 | janitor-delete | marge | janitor delete OCW-hud-damage-status (64.7 GB) |
| 06:11 | janitor-delete | leela | janitor copy OCW-paths-follow-dem (0.0 GB) |
| 06:15 | janitor-delete | marge | janitor delete OCW-paths-follow-dem/target (40.0 GB) |
| 06:15 | janitor-delete | marge | janitor delete tmp/appimage_extracted_fc41551e8543821636b0b0d5a8d2cdd1 (0.0 GB) |
| 06:27 | janitor-delete | leela | janitor delete OCW-paths-follow-dem (48.7 GB) |
| 06:27 | janitor-delete | marge | janitor delete OCW-paths-follow-dem (0.1 GB) |
| 06:27 | janitor-delete | ocw-ibg-build | janitor delete OCW-paths-follow-dem (3.5 GB) |
| 06:59 | janitor-delete | leela | janitor delete OCW-e4b-earth-root (50.4 GB) |
| 06:59 | janitor-delete | ocw-ibg-build | janitor delete OCW-e4b-earth-root (23.6 GB) |
| 08:03 | machine-offline | marge | marge unreachable (timeout) |
| 08:04 | machine-online | marge | marge back online |

## Media

| Time | File |
|---|---|
| 00:32:02 | [003202-3c2f999c-dirty-shot-wayland-probe-junction-start.jpg](003202-3c2f999c-dirty-shot-wayland-probe-junction-start.jpg) |
| 00:36:09 | [003609-where-to-ride-web-new2-blackforest-touch-globe.png](003609-where-to-ride-web-new2-blackforest-touch-globe.png) |
| 00:36:10 | [003610-where-to-ride-web-new2-blackforest-touch-ask.png](003610-where-to-ride-web-new2-blackforest-touch-ask.png) |
| 00:36:10 | [003610-where-to-ride-web-new2-blackforest-touch-pick.png](003610-where-to-ride-web-new2-blackforest-touch-pick.png) |
| 00:36:12 | [003612-where-to-ride-web-new2-blackforest-touch-after.png](003612-where-to-ride-web-new2-blackforest-touch-after.png) |
| 00:36:34 | [003634-where-to-ride-web-new2-blackforest-touch-ride.png](003634-where-to-ride-web-new2-blackforest-touch-ride.png) |
| 00:36:35 | [003635-where-to-ride-web-new2-blackforest-touch-about.png](003635-where-to-ride-web-new2-blackforest-touch-about.png) |
| 00:37:00 | [003700-where-to-ride-web-new2-andorra-mouse-globe.png](003700-where-to-ride-web-new2-andorra-mouse-globe.png) |
| 00:37:01 | [003701-where-to-ride-web-new2-andorra-mouse-pick.png](003701-where-to-ride-web-new2-andorra-mouse-pick.png) |
| 00:37:02 | [003702-where-to-ride-web-new2-andorra-mouse-ask.png](003702-where-to-ride-web-new2-andorra-mouse-ask.png) |
| 00:37:04 | [003704-where-to-ride-web-new2-andorra-mouse-after.png](003704-where-to-ride-web-new2-andorra-mouse-after.png) |
| 00:37:30 | [003730-where-to-ride-web-new2-andorra-mouse-ride.png](003730-where-to-ride-web-new2-andorra-mouse-ride.png) |
| 00:37:31 | [003731-where-to-ride-web-new2-andorra-mouse-about.png](003731-where-to-ride-web-new2-andorra-mouse-about.png) |
| 00:37:57 | [003757-where-to-ride-web-new2-blackforest-keys-globe.png](003757-where-to-ride-web-new2-blackforest-keys-globe.png) |
| 00:37:58 | [003758-where-to-ride-web-new2-blackforest-keys-pick.png](003758-where-to-ride-web-new2-blackforest-keys-pick.png) |
| 00:37:59 | [003759-where-to-ride-web-new2-blackforest-keys-after.png](003759-where-to-ride-web-new2-blackforest-keys-after.png) |
| 00:37:59 | [003759-where-to-ride-web-new2-blackforest-keys-ask.png](003759-where-to-ride-web-new2-blackforest-keys-ask.png) |
| 00:38:49 | [003849-where-to-ride-web-new2-blackforest-keys-ride.png](003849-where-to-ride-web-new2-blackforest-keys-ride.png) |
| 00:38:51 | [003851-where-to-ride-web-new2-blackforest-keys-about.png](003851-where-to-ride-web-new2-blackforest-keys-about.png) |
| 01:14:09 | [011409-f5621dc1-shot-wayland-freeride-junction-late-change.jpg](011409-f5621dc1-shot-wayland-freeride-junction-late-change.jpg) |
| 01:14:28 | [011428-junction-late-lock-before.jpg](011428-junction-late-lock-before.jpg) |
| 01:14:28 | [011428-junction-late-lock-compare-fan.jpg](011428-junction-late-lock-compare-fan.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-ad-abutment-on-junction.jpg](022126-2026-12-21-walls-check-after-ad-abutment-on-junction.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-ad-arinsal-rail-on-square.jpg](022126-2026-12-21-walls-check-after-ad-arinsal-rail-on-square.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-ad-escaldes-ring.jpg](022126-2026-12-21-walls-check-after-ad-escaldes-ring.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-ad-suspension-towers.jpg](022126-2026-12-21-walls-check-after-ad-suspension-towers.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-li-rail-on-square-2.jpg](022126-2026-12-21-walls-check-after-li-rail-on-square-2.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-after-li-rail-on-square.jpg](022126-2026-12-21-walls-check-after-li-rail-on-square.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-ad-abutment-on-junction.jpg](022126-2026-12-21-walls-check-before-ad-abutment-on-junction.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-ad-arinsal-rail-on-square.jpg](022126-2026-12-21-walls-check-before-ad-arinsal-rail-on-square.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-ad-escaldes-ring.jpg](022126-2026-12-21-walls-check-before-ad-escaldes-ring.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-ad-suspension-towers.jpg](022126-2026-12-21-walls-check-before-ad-suspension-towers.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-li-rail-on-square-2.jpg](022126-2026-12-21-walls-check-before-li-rail-on-square-2.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-before-li-rail-on-square.jpg](022126-2026-12-21-walls-check-before-li-rail-on-square.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-ad-abutment-on-junction-before-after.jpg](022126-2026-12-21-walls-check-compare-ad-abutment-on-junction-before-after.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-ad-arinsal-rail-on-square-before-after.jpg](022126-2026-12-21-walls-check-compare-ad-arinsal-rail-on-square-before-after.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-ad-escaldes-ring-before-after.jpg](022126-2026-12-21-walls-check-compare-ad-escaldes-ring-before-after.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-ad-suspension-towers-before-after.jpg](022126-2026-12-21-walls-check-compare-ad-suspension-towers-before-after.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-li-rail-on-square-2-before-after.jpg](022126-2026-12-21-walls-check-compare-li-rail-on-square-2-before-after.jpg) |
| 02:21:26 | [022126-2026-12-21-walls-check-compare-li-rail-on-square-before-after.jpg](022126-2026-12-21-walls-check-compare-li-rail-on-square-before-after.jpg) |
| 02:27:14 | [022714-scenes-hud-damage-before-hud-damage-status.jpg](022714-scenes-hud-damage-before-hud-damage-status.jpg) |
| 02:27:31 | [022731-scenes-hud-damage-before-hud-damage-status-hit.jpg](022731-scenes-hud-damage-before-hud-damage-status-hit.jpg) |
| 02:27:45 | [022745-scenes-hud-damage-before-hud-damage-status-phone.jpg](022745-scenes-hud-damage-before-hud-damage-status-phone.jpg) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-10s-canvas.png](024351-web-room-image-chromium-webgl2-andorra-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-10s.png](024351-web-room-image-chromium-webgl2-andorra-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-20s-canvas.png](024351-web-room-image-chromium-webgl2-andorra-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-20s.png](024351-web-room-image-chromium-webgl2-andorra-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-40s-canvas.png](024351-web-room-image-chromium-webgl2-andorra-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-andorra-40s.png](024351-web-room-image-chromium-webgl2-andorra-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-10s-canvas.png](024351-web-room-image-chromium-webgl2-bf-north-new-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-10s.png](024351-web-room-image-chromium-webgl2-bf-north-new-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-20s-canvas.png](024351-web-room-image-chromium-webgl2-bf-north-new-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-20s.png](024351-web-room-image-chromium-webgl2-bf-north-new-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-40s-canvas.png](024351-web-room-image-chromium-webgl2-bf-north-new-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-bf-north-new-40s.png](024351-web-room-image-chromium-webgl2-bf-north-new-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png](024351-web-room-image-chromium-webgl2-liechtenstein-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-10s.png](024351-web-room-image-chromium-webgl2-liechtenstein-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png](024351-web-room-image-chromium-webgl2-liechtenstein-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-20s.png](024351-web-room-image-chromium-webgl2-liechtenstein-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png](024351-web-room-image-chromium-webgl2-liechtenstein-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-liechtenstein-40s.png](024351-web-room-image-chromium-webgl2-liechtenstein-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-10s-canvas.png](024351-web-room-image-chromium-webgl2-main-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-10s.png](024351-web-room-image-chromium-webgl2-main-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-20s-canvas.png](024351-web-room-image-chromium-webgl2-main-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-20s.png](024351-web-room-image-chromium-webgl2-main-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-40s-canvas.png](024351-web-room-image-chromium-webgl2-main-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-main-40s.png](024351-web-room-image-chromium-webgl2-main-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-10s-canvas.png](024351-web-room-image-chromium-webgl2-tenerife-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-10s.png](024351-web-room-image-chromium-webgl2-tenerife-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-20s-canvas.png](024351-web-room-image-chromium-webgl2-tenerife-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-20s.png](024351-web-room-image-chromium-webgl2-tenerife-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-40s-canvas.png](024351-web-room-image-chromium-webgl2-tenerife-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgl2-tenerife-40s.png](024351-web-room-image-chromium-webgl2-tenerife-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-10s-canvas.png](024351-web-room-image-chromium-webgpu-andorra-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-10s.png](024351-web-room-image-chromium-webgpu-andorra-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-20s-canvas.png](024351-web-room-image-chromium-webgpu-andorra-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-20s.png](024351-web-room-image-chromium-webgpu-andorra-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-40s-canvas.png](024351-web-room-image-chromium-webgpu-andorra-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-andorra-40s.png](024351-web-room-image-chromium-webgpu-andorra-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-10s-canvas.png](024351-web-room-image-chromium-webgpu-bf-north-new-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-10s.png](024351-web-room-image-chromium-webgpu-bf-north-new-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-20s-canvas.png](024351-web-room-image-chromium-webgpu-bf-north-new-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-20s.png](024351-web-room-image-chromium-webgpu-bf-north-new-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-40s-canvas.png](024351-web-room-image-chromium-webgpu-bf-north-new-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-bf-north-new-40s.png](024351-web-room-image-chromium-webgpu-bf-north-new-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-10s-canvas.png](024351-web-room-image-chromium-webgpu-liechtenstein-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-10s.png](024351-web-room-image-chromium-webgpu-liechtenstein-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-20s-canvas.png](024351-web-room-image-chromium-webgpu-liechtenstein-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-20s.png](024351-web-room-image-chromium-webgpu-liechtenstein-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-40s-canvas.png](024351-web-room-image-chromium-webgpu-liechtenstein-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-liechtenstein-40s.png](024351-web-room-image-chromium-webgpu-liechtenstein-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-10s-canvas.png](024351-web-room-image-chromium-webgpu-main-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-10s.png](024351-web-room-image-chromium-webgpu-main-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-20s-canvas.png](024351-web-room-image-chromium-webgpu-main-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-20s.png](024351-web-room-image-chromium-webgpu-main-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-40s-canvas.png](024351-web-room-image-chromium-webgpu-main-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-main-40s.png](024351-web-room-image-chromium-webgpu-main-40s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-10s-canvas.png](024351-web-room-image-chromium-webgpu-tenerife-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-10s.png](024351-web-room-image-chromium-webgpu-tenerife-10s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-20s-canvas.png](024351-web-room-image-chromium-webgpu-tenerife-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-20s.png](024351-web-room-image-chromium-webgpu-tenerife-20s.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-40s-canvas.png](024351-web-room-image-chromium-webgpu-tenerife-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-chromium-webgpu-tenerife-40s.png](024351-web-room-image-chromium-webgpu-tenerife-40s.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-10s-canvas.png](024351-web-room-image-webkit-andorra-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-10s.png](024351-web-room-image-webkit-andorra-10s.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-20s-canvas.png](024351-web-room-image-webkit-andorra-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-20s.png](024351-web-room-image-webkit-andorra-20s.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-40s-canvas.png](024351-web-room-image-webkit-andorra-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-andorra-40s.png](024351-web-room-image-webkit-andorra-40s.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-10s-canvas.png](024351-web-room-image-webkit-bf-north-new-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-10s.png](024351-web-room-image-webkit-bf-north-new-10s.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-20s-canvas.png](024351-web-room-image-webkit-bf-north-new-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-20s.png](024351-web-room-image-webkit-bf-north-new-20s.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-40s-canvas.png](024351-web-room-image-webkit-bf-north-new-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-bf-north-new-40s.png](024351-web-room-image-webkit-bf-north-new-40s.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-10s-canvas.png](024351-web-room-image-webkit-liechtenstein-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-10s.png](024351-web-room-image-webkit-liechtenstein-10s.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-20s-canvas.png](024351-web-room-image-webkit-liechtenstein-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-20s.png](024351-web-room-image-webkit-liechtenstein-20s.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-40s-canvas.png](024351-web-room-image-webkit-liechtenstein-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-liechtenstein-40s.png](024351-web-room-image-webkit-liechtenstein-40s.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-10s-canvas.png](024351-web-room-image-webkit-main-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-10s.png](024351-web-room-image-webkit-main-10s.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-20s-canvas.png](024351-web-room-image-webkit-main-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-20s.png](024351-web-room-image-webkit-main-20s.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-40s-canvas.png](024351-web-room-image-webkit-main-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-main-40s.png](024351-web-room-image-webkit-main-40s.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-10s-canvas.png](024351-web-room-image-webkit-tenerife-10s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-10s.png](024351-web-room-image-webkit-tenerife-10s.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-20s-canvas.png](024351-web-room-image-webkit-tenerife-20s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-20s.png](024351-web-room-image-webkit-tenerife-20s.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-40s-canvas.png](024351-web-room-image-webkit-tenerife-40s-canvas.png) |
| 02:43:51 | [024351-web-room-image-webkit-tenerife-40s.png](024351-web-room-image-webkit-tenerife-40s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-36.1s-canvas.png](025620-web-room-image-chromium-webgl2-liechtenstein-36.1s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-36.1s.png](025620-web-room-image-chromium-webgl2-liechtenstein-36.1s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-44.1s-canvas.png](025620-web-room-image-chromium-webgl2-liechtenstein-44.1s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-44.1s.png](025620-web-room-image-chromium-webgl2-liechtenstein-44.1s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-54.1s-canvas.png](025620-web-room-image-chromium-webgl2-liechtenstein-54.1s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-liechtenstein-54.1s.png](025620-web-room-image-chromium-webgl2-liechtenstein-54.1s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-34.8s-canvas.png](025620-web-room-image-chromium-webgl2-tenerife-34.8s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-34.8s.png](025620-web-room-image-chromium-webgl2-tenerife-34.8s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-42.8s-canvas.png](025620-web-room-image-chromium-webgl2-tenerife-42.8s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-42.8s.png](025620-web-room-image-chromium-webgl2-tenerife-42.8s.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-52.8s-canvas.png](025620-web-room-image-chromium-webgl2-tenerife-52.8s-canvas.png) |
| 02:56:20 | [025620-web-room-image-chromium-webgl2-tenerife-52.8s.png](025620-web-room-image-chromium-webgl2-tenerife-52.8s.png) |
| 03:48:16 | [034816-dd650b79-shot-wayland-hud-damage-status.jpg](034816-dd650b79-shot-wayland-hud-damage-status.jpg) |
| 03:48:31 | [034831-dd650b79-shot-wayland-hud-damage-status-hit.jpg](034831-dd650b79-shot-wayland-hud-damage-status-hit.jpg) |
| 03:48:44 | [034844-dd650b79-shot-wayland-hud-damage-status-phone.jpg](034844-dd650b79-shot-wayland-hud-damage-status-phone.jpg) |
| 03:49:06 | [034906-hud-damage-status-hud-damage-status-before-after.jpg](034906-hud-damage-status-hud-damage-status-before-after.jpg) |
| 03:49:06 | [034906-hud-damage-status-hud-damage-status-hit-before-after.jpg](034906-hud-damage-status-hud-damage-status-hit-before-after.jpg) |
| 03:49:06 | [034906-hud-damage-status-hud-damage-status-phone-before-after.jpg](034906-hud-damage-status-hud-damage-status-phone-before-after.jpg) |
| 04:55:22 | [045522-2026-12-20-paths-follow-dem-after-batan-down.jpg](045522-2026-12-20-paths-follow-dem-after-batan-down.jpg) |
| 04:56:16 | [045616-2026-12-20-paths-follow-dem-after-batan-down-oblique.jpg](045616-2026-12-20-paths-follow-dem-after-batan-down-oblique.jpg) |
| 04:57:11 | [045711-2026-12-20-paths-follow-dem-after-arafo-down.jpg](045711-2026-12-20-paths-follow-dem-after-arafo-down.jpg) |
| 04:58:05 | [045805-2026-12-20-paths-follow-dem-after-arafo-down-oblique.jpg](045805-2026-12-20-paths-follow-dem-after-arafo-down-oblique.jpg) |
| 05:15:19 | [051519-2026-12-20-paths-follow-dem-compare-batan-down-before-after.jpg](051519-2026-12-20-paths-follow-dem-compare-batan-down-before-after.jpg) |
| 05:15:20 | [051520-2026-12-20-paths-follow-dem-compare-arafo-down-oblique-before-after.jpg](051520-2026-12-20-paths-follow-dem-compare-arafo-down-oblique-before-after.jpg) |
| 05:15:20 | [051520-2026-12-20-paths-follow-dem-compare-batan-down-oblique-before-after.jpg](051520-2026-12-20-paths-follow-dem-compare-batan-down-oblique-before-after.jpg) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-26.5s-canvas.png](071604-web-room-image-chromium-webgl2-tenerife-26.5s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-26.5s.png](071604-web-room-image-chromium-webgl2-tenerife-26.5s.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-34.5s-canvas.png](071604-web-room-image-chromium-webgl2-tenerife-34.5s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-34.5s.png](071604-web-room-image-chromium-webgl2-tenerife-34.5s.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-44.5s-canvas.png](071604-web-room-image-chromium-webgl2-tenerife-44.5s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgl2-tenerife-44.5s.png](071604-web-room-image-chromium-webgl2-tenerife-44.5s.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-100.2s-canvas.png](071604-web-room-image-chromium-webgpu-tenerife-100.2s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-100.2s.png](071604-web-room-image-chromium-webgpu-tenerife-100.2s.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-110.2s-canvas.png](071604-web-room-image-chromium-webgpu-tenerife-110.2s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-110.2s.png](071604-web-room-image-chromium-webgpu-tenerife-110.2s.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-92.2s-canvas.png](071604-web-room-image-chromium-webgpu-tenerife-92.2s-canvas.png) |
| 07:16:04 | [071604-web-room-image-chromium-webgpu-tenerife-92.2s.png](071604-web-room-image-chromium-webgpu-tenerife-92.2s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-25.5s-canvas.png](071854-web-room-image-chromium-webgl2-tenerife-25.5s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-25.5s.png](071854-web-room-image-chromium-webgl2-tenerife-25.5s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-33.5s-canvas.png](071854-web-room-image-chromium-webgl2-tenerife-33.5s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-33.5s.png](071854-web-room-image-chromium-webgl2-tenerife-33.5s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-43.5s-canvas.png](071854-web-room-image-chromium-webgl2-tenerife-43.5s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgl2-tenerife-43.5s.png](071854-web-room-image-chromium-webgl2-tenerife-43.5s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-100.2s-canvas.png](071854-web-room-image-chromium-webgpu-tenerife-100.2s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-100.2s.png](071854-web-room-image-chromium-webgpu-tenerife-100.2s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-110.2s-canvas.png](071854-web-room-image-chromium-webgpu-tenerife-110.2s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-110.2s.png](071854-web-room-image-chromium-webgpu-tenerife-110.2s.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-92.2s-canvas.png](071854-web-room-image-chromium-webgpu-tenerife-92.2s-canvas.png) |
| 07:18:54 | [071854-web-room-image-chromium-webgpu-tenerife-92.2s.png](071854-web-room-image-chromium-webgpu-tenerife-92.2s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-22.4s-canvas.png](072532-web-room-image-chromium-webgl2-andorra-22.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-22.4s.png](072532-web-room-image-chromium-webgl2-andorra-22.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-30.4s-canvas.png](072532-web-room-image-chromium-webgl2-andorra-30.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-30.4s.png](072532-web-room-image-chromium-webgl2-andorra-30.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-40.4s-canvas.png](072532-web-room-image-chromium-webgl2-andorra-40.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-andorra-40.4s.png](072532-web-room-image-chromium-webgl2-andorra-40.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-41.4s-canvas.png](072532-web-room-image-chromium-webgl2-bf-north-new-41.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-41.4s.png](072532-web-room-image-chromium-webgl2-bf-north-new-41.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-49.4s-canvas.png](072532-web-room-image-chromium-webgl2-bf-north-new-49.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-49.4s.png](072532-web-room-image-chromium-webgl2-bf-north-new-49.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-59.4s-canvas.png](072532-web-room-image-chromium-webgl2-bf-north-new-59.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-bf-north-new-59.4s.png](072532-web-room-image-chromium-webgl2-bf-north-new-59.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-28.5s-canvas.png](072532-web-room-image-chromium-webgl2-liechtenstein-28.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-28.5s.png](072532-web-room-image-chromium-webgl2-liechtenstein-28.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-36.5s-canvas.png](072532-web-room-image-chromium-webgl2-liechtenstein-36.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-36.5s.png](072532-web-room-image-chromium-webgl2-liechtenstein-36.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-46.5s-canvas.png](072532-web-room-image-chromium-webgl2-liechtenstein-46.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-liechtenstein-46.5s.png](072532-web-room-image-chromium-webgl2-liechtenstein-46.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-28.5s-canvas.png](072532-web-room-image-chromium-webgl2-main-28.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-28.5s.png](072532-web-room-image-chromium-webgl2-main-28.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-36.5s-canvas.png](072532-web-room-image-chromium-webgl2-main-36.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-36.5s.png](072532-web-room-image-chromium-webgl2-main-36.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-46.5s-canvas.png](072532-web-room-image-chromium-webgl2-main-46.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-main-46.5s.png](072532-web-room-image-chromium-webgl2-main-46.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-40.0s-canvas.png](072532-web-room-image-chromium-webgl2-tenerife-40.0s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-40.0s.png](072532-web-room-image-chromium-webgl2-tenerife-40.0s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-48.0s-canvas.png](072532-web-room-image-chromium-webgl2-tenerife-48.0s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-48.0s.png](072532-web-room-image-chromium-webgl2-tenerife-48.0s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-58.0s-canvas.png](072532-web-room-image-chromium-webgl2-tenerife-58.0s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgl2-tenerife-58.0s.png](072532-web-room-image-chromium-webgl2-tenerife-58.0s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-23.1s-canvas.png](072532-web-room-image-chromium-webgpu-andorra-23.1s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-23.1s.png](072532-web-room-image-chromium-webgpu-andorra-23.1s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-31.1s-canvas.png](072532-web-room-image-chromium-webgpu-andorra-31.1s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-31.1s.png](072532-web-room-image-chromium-webgpu-andorra-31.1s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-41.1s-canvas.png](072532-web-room-image-chromium-webgpu-andorra-41.1s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-andorra-41.1s.png](072532-web-room-image-chromium-webgpu-andorra-41.1s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-42.4s-canvas.png](072532-web-room-image-chromium-webgpu-bf-north-new-42.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-42.4s.png](072532-web-room-image-chromium-webgpu-bf-north-new-42.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-50.4s-canvas.png](072532-web-room-image-chromium-webgpu-bf-north-new-50.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-50.4s.png](072532-web-room-image-chromium-webgpu-bf-north-new-50.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-60.4s-canvas.png](072532-web-room-image-chromium-webgpu-bf-north-new-60.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-bf-north-new-60.4s.png](072532-web-room-image-chromium-webgpu-bf-north-new-60.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-32.4s-canvas.png](072532-web-room-image-chromium-webgpu-liechtenstein-32.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-32.4s.png](072532-web-room-image-chromium-webgpu-liechtenstein-32.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-40.4s-canvas.png](072532-web-room-image-chromium-webgpu-liechtenstein-40.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-40.4s.png](072532-web-room-image-chromium-webgpu-liechtenstein-40.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-50.4s-canvas.png](072532-web-room-image-chromium-webgpu-liechtenstein-50.4s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-liechtenstein-50.4s.png](072532-web-room-image-chromium-webgpu-liechtenstein-50.4s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-29.9s-canvas.png](072532-web-room-image-chromium-webgpu-main-29.9s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-29.9s.png](072532-web-room-image-chromium-webgpu-main-29.9s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-37.9s-canvas.png](072532-web-room-image-chromium-webgpu-main-37.9s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-37.9s.png](072532-web-room-image-chromium-webgpu-main-37.9s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-47.9s-canvas.png](072532-web-room-image-chromium-webgpu-main-47.9s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-main-47.9s.png](072532-web-room-image-chromium-webgpu-main-47.9s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-30.5s-canvas.png](072532-web-room-image-chromium-webgpu-tenerife-30.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-30.5s.png](072532-web-room-image-chromium-webgpu-tenerife-30.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-38.5s-canvas.png](072532-web-room-image-chromium-webgpu-tenerife-38.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-38.5s.png](072532-web-room-image-chromium-webgpu-tenerife-38.5s.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-48.5s-canvas.png](072532-web-room-image-chromium-webgpu-tenerife-48.5s-canvas.png) |
| 07:25:32 | [072532-web-room-image-chromium-webgpu-tenerife-48.5s.png](072532-web-room-image-chromium-webgpu-tenerife-48.5s.png) |
| 08:29:11 | [082911-2026-12-20-bf-north-checkerboard-cb-karlsruhe.jpg](082911-2026-12-20-bf-north-checkerboard-cb-karlsruhe.jpg) |
| 08:30:04 | [083004-2026-12-20-bf-north-checkerboard-cb-bad-herrenalb.jpg](083004-2026-12-20-bf-north-checkerboard-cb-bad-herrenalb.jpg) |
| 08:30:56 | [083056-2026-12-20-bf-north-checkerboard-cb-dobel-hairpins.jpg](083056-2026-12-20-bf-north-checkerboard-cb-dobel-hairpins.jpg) |
| 08:31:48 | [083148-2026-12-20-bf-north-checkerboard-cb-baden-baden.jpg](083148-2026-12-20-bf-north-checkerboard-cb-baden-baden.jpg) |
| 08:32:40 | [083240-2026-12-20-bf-north-checkerboard-cb-block-line-16km.jpg](083240-2026-12-20-bf-north-checkerboard-cb-block-line-16km.jpg) |
| 08:33:32 | [083332-2026-12-20-bf-north-checkerboard-cb-cut-lat-48.67936.jpg](083332-2026-12-20-bf-north-checkerboard-cb-cut-lat-48.67936.jpg) |
| 08:34:23 | [083423-2026-12-20-bf-north-checkerboard-cb-cut-lon-8.07266.jpg](083423-2026-12-20-bf-north-checkerboard-cb-cut-lon-8.07266.jpg) |
| 08:35:15 | [083515-2026-12-20-bf-north-checkerboard-cb-cut-corner-r1c1.jpg](083515-2026-12-20-bf-north-checkerboard-cb-cut-corner-r1c1.jpg) |
| 08:36:07 | [083607-2026-12-20-bf-north-checkerboard-cb-pforzheim.jpg](083607-2026-12-20-bf-north-checkerboard-cb-pforzheim.jpg) |
| 08:36:59 | [083659-2026-12-20-bf-north-checkerboard-cb-freudenstadt.jpg](083659-2026-12-20-bf-north-checkerboard-cb-freudenstadt.jpg) |
| 08:49:08 | [084908-bridge-crossing-before-top.jpg](084908-bridge-crossing-before-top.jpg) |
| 08:49:26 | [084926-bridge-crossing-before-oblique.jpg](084926-bridge-crossing-before-oblique.jpg) |
| 08:53:56 | [085356-2026-12-21-no-concrete-on-road-before-ncr-roundabout-30m.jpg](085356-2026-12-21-no-concrete-on-road-before-ncr-roundabout-30m.jpg) |
| 08:54:13 | [085413-2026-12-21-no-concrete-on-road-before-ncr-roundabout-oblique.jpg](085413-2026-12-21-no-concrete-on-road-before-ncr-roundabout-oblique.jpg) |
| 08:54:32 | [085432-2026-12-21-no-concrete-on-road-before-ncr-pont-de-madrid-30m.jpg](085432-2026-12-21-no-concrete-on-road-before-ncr-pont-de-madrid-30m.jpg) |
| 08:54:50 | [085450-2026-12-21-no-concrete-on-road-before-ncr-pont-de-madrid-oblique.jpg](085450-2026-12-21-no-concrete-on-road-before-ncr-pont-de-madrid-oblique.jpg) |
| 09:05:34 | [090534-2026-12-21-no-concrete-on-road-after-ncr-roundabout-30m.jpg](090534-2026-12-21-no-concrete-on-road-after-ncr-roundabout-30m.jpg) |
| 09:05:51 | [090551-2026-12-21-no-concrete-on-road-after-ncr-roundabout-oblique.jpg](090551-2026-12-21-no-concrete-on-road-after-ncr-roundabout-oblique.jpg) |
| 09:06:06 | [090606-2026-12-21-no-concrete-on-road-after-ncr-pont-de-madrid-30m.jpg](090606-2026-12-21-no-concrete-on-road-after-ncr-pont-de-madrid-30m.jpg) |
| 09:06:23 | [090623-2026-12-21-no-concrete-on-road-after-ncr-pont-de-madrid-oblique.jpg](090623-2026-12-21-no-concrete-on-road-after-ncr-pont-de-madrid-oblique.jpg) |
| 09:06:54 | [090654-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-30m.jpg](090654-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-30m.jpg) |
| 09:06:54 | [090654-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-oblique.jpg](090654-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-oblique.jpg) |
| 09:06:54 | [090654-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-30m.jpg](090654-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-30m.jpg) |
| 09:06:54 | [090654-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-oblique.jpg](090654-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-oblique.jpg) |
| 09:36:13 | [093613-road-seams-before-seam-chase-near.jpg](093613-road-seams-before-seam-chase-near.jpg) |
| 09:36:33 | [093633-road-seams-before-seam-chase-far.jpg](093633-road-seams-before-seam-chase-far.jpg) |
| 09:36:52 | [093652-road-seams-before-seam-top.jpg](093652-road-seams-before-seam-top.jpg) |
| 09:44:17 | [094417-188551c4-dirty-shot-wayland-temperature-envalira-december.jpg](094417-188551c4-dirty-shot-wayland-temperature-envalira-december.jpg) |
| 09:44:37 | [094437-188551c4-dirty-shot-wayland-temperature-vaduz-july.jpg](094437-188551c4-dirty-shot-wayland-temperature-vaduz-july.jpg) |
| 09:45:02 | [094502-2026-12-21-temperature-by-place-before-envalira-december.jpg](094502-2026-12-21-temperature-by-place-before-envalira-december.jpg) |
| 09:45:02 | [094502-2026-12-21-temperature-by-place-before-vaduz-july.jpg](094502-2026-12-21-temperature-by-place-before-vaduz-july.jpg) |
| 09:45:08 | [094508-2026-12-21-temperature-by-place-compare-envalira-december.jpg](094508-2026-12-21-temperature-by-place-compare-envalira-december.jpg) |
| 09:45:08 | [094508-2026-12-21-temperature-by-place-compare-vaduz-july.jpg](094508-2026-12-21-temperature-by-place-compare-vaduz-july.jpg) |
| 09:47:09 | [094709-road-seams-before-seam-chase-near.jpg](094709-road-seams-before-seam-chase-near.jpg) |
| 09:47:17 | [094717-road-seams-before-seam-chase-far.jpg](094717-road-seams-before-seam-chase-far.jpg) |
| 09:47:25 | [094725-road-seams-before-seam-top.jpg](094725-road-seams-before-seam-top.jpg) |
| 10:09:38 | [100938-road-seams-after-seam-chase-near.jpg](100938-road-seams-after-seam-chase-near.jpg) |
| 10:09:45 | [100945-road-seams-after-seam-chase-far.jpg](100945-road-seams-after-seam-chase-far.jpg) |
| 10:09:52 | [100952-road-seams-after-seam-top.jpg](100952-road-seams-after-seam-top.jpg) |
| 10:10:26 | [101026-road-seams-compare-seam-chase-far.jpg](101026-road-seams-compare-seam-chase-far.jpg) |
| 10:10:26 | [101026-road-seams-compare-seam-chase-near.jpg](101026-road-seams-compare-seam-chase-near.jpg) |
| 10:10:26 | [101026-road-seams-compare-seam-top-crop-x3.jpg](101026-road-seams-compare-seam-top-crop-x3.jpg) |
| 10:10:26 | [101026-road-seams-compare-seam-top.jpg](101026-road-seams-compare-seam-top.jpg) |
| 10:18:20 | [101820-aa2e2522-dirty-shot-wayland-soft-lock-hint.jpg](101820-aa2e2522-dirty-shot-wayland-soft-lock-hint.jpg) |
| 10:18:40 | [101840-aa2e2522-dirty-shot-wayland-soft-lock-standing-hint.jpg](101840-aa2e2522-dirty-shot-wayland-soft-lock-standing-hint.jpg) |
| 10:19:04 | [101904-aa2e2522-dirty-shot-wayland-soft-lock-reverse-posture.jpg](101904-aa2e2522-dirty-shot-wayland-soft-lock-reverse-posture.jpg) |
| 10:21:00 | [102100-aa2e2522-dirty-video-wayland-soft-lock-sequence.jpg](102100-aa2e2522-dirty-video-wayland-soft-lock-sequence.jpg) |
| 10:21:00 | [102100-aa2e2522-dirty-video-wayland-soft-lock-sequence.mp4](102100-aa2e2522-dirty-video-wayland-soft-lock-sequence.mp4) |
| 10:33:08 | [103308-2026-12-21-no-concrete-on-road-after2-ncr-roundabout-30m.jpg](103308-2026-12-21-no-concrete-on-road-after2-ncr-roundabout-30m.jpg) |
| 10:33:25 | [103325-2026-12-21-no-concrete-on-road-after2-ncr-roundabout-oblique.jpg](103325-2026-12-21-no-concrete-on-road-after2-ncr-roundabout-oblique.jpg) |
| 10:33:43 | [103343-2026-12-21-no-concrete-on-road-after2-ncr-pont-de-madrid-30m.jpg](103343-2026-12-21-no-concrete-on-road-after2-ncr-pont-de-madrid-30m.jpg) |
| 10:34:01 | [103401-2026-12-21-no-concrete-on-road-after2-ncr-pont-de-madrid-oblique.jpg](103401-2026-12-21-no-concrete-on-road-after2-ncr-pont-de-madrid-oblique.jpg) |
| 11:02:31 | [110231-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-30m.jpg](110231-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-30m.jpg) |
| 11:02:31 | [110231-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-oblique.jpg](110231-2026-12-21-no-concrete-on-road-compare-ncr-pont-de-madrid-oblique.jpg) |
| 11:02:31 | [110231-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-30m.jpg](110231-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-30m.jpg) |
| 11:02:31 | [110231-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-oblique.jpg](110231-2026-12-21-no-concrete-on-road-compare-ncr-roundabout-oblique.jpg) |
| 11:15:01 | [111501-044a02b9-dirty-shot-wayland-hud-h1-route.jpg](111501-044a02b9-dirty-shot-wayland-hud-h1-route.jpg) |
| 11:15:09 | [111509-044a02b9-dirty-shot-wayland-hud-h1-route-keys.jpg](111509-044a02b9-dirty-shot-wayland-hud-h1-route-keys.jpg) |
| 11:15:33 | [111533-044a02b9-dirty-shot-wayland-hud-h1-free.jpg](111533-044a02b9-dirty-shot-wayland-hud-h1-free.jpg) |
| 11:15:52 | [111552-044a02b9-dirty-shot-wayland-hud-h1-crash.jpg](111552-044a02b9-dirty-shot-wayland-hud-h1-crash.jpg) |
| 11:16:15 | [111615-044a02b9-dirty-shot-wayland-hud-h1-phone.jpg](111615-044a02b9-dirty-shot-wayland-hud-h1-phone.jpg) |
| 11:16:37 | [111637-044a02b9-dirty-shot-wayland-hud-h1-phone-narrow.jpg](111637-044a02b9-dirty-shot-wayland-hud-h1-phone-narrow.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-crash-before.jpg](112105-hud-h1-2026-12-21-crash-before.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-free-before.jpg](112105-hud-h1-2026-12-21-free-before.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-phone-before.jpg](112105-hud-h1-2026-12-21-phone-before.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-phone-narrow-before.jpg](112105-hud-h1-2026-12-21-phone-narrow-before.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-route-before.jpg](112105-hud-h1-2026-12-21-route-before.jpg) |
| 11:21:05 | [112105-hud-h1-2026-12-21-route-keys-before.jpg](112105-hud-h1-2026-12-21-route-keys-before.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-crash-compare.jpg](112110-hud-h1-2026-12-21-crash-compare.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-free-compare.jpg](112110-hud-h1-2026-12-21-free-compare.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-phone-compare.jpg](112110-hud-h1-2026-12-21-phone-compare.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-phone-narrow-compare.jpg](112110-hud-h1-2026-12-21-phone-narrow-compare.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-route-compare.jpg](112110-hud-h1-2026-12-21-route-compare.jpg) |
| 11:21:10 | [112110-hud-h1-2026-12-21-route-keys-compare.jpg](112110-hud-h1-2026-12-21-route-keys-compare.jpg) |
| 11:38:18 | [113818-e4c-earth-2026-12-21-earth-vaduz-free-ride.jpg](113818-e4c-earth-2026-12-21-earth-vaduz-free-ride.jpg) |
| 11:38:41 | [113841-e4c-earth-2026-12-21-earth-andorra-free-ride.jpg](113841-e4c-earth-2026-12-21-earth-andorra-free-ride.jpg) |
| 11:39:08 | [113908-e4c-earth-2026-12-21-earth-pinned-v1-vaduz.jpg](113908-e4c-earth-2026-12-21-earth-pinned-v1-vaduz.jpg) |
| 11:39:38 | [113938-e4c-earth-2026-12-21-earth-andorra-ride.jpg](113938-e4c-earth-2026-12-21-earth-andorra-ride.jpg) |
| 11:39:48 | [113948-e4c-earth-2026-12-21-earth-andorra-ride.mp4](113948-e4c-earth-2026-12-21-earth-andorra-ride.mp4) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-dressing-room.jpg](120753-workshop-web-workshop-web-webgl2-dressing-room.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-from-account-mirror.jpg](120753-workshop-web-workshop-web-webgl2-from-account-mirror.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-garage.jpg](120753-workshop-web-workshop-web-webgl2-garage.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-go-ride-door.jpg](120753-workshop-web-workshop-web-webgl2-go-ride-door.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-jersey-designer.jpg](120753-workshop-web-workshop-web-webgl2-jersey-designer.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg](120753-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-signed-in-stand.jpg](120753-workshop-web-workshop-web-webgl2-signed-in-stand.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgl2-workshop.jpg](120753-workshop-web-workshop-web-webgl2-workshop.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-dressing-room.jpg](120753-workshop-web-workshop-web-webgpu-dressing-room.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-from-account-mirror.jpg](120753-workshop-web-workshop-web-webgpu-from-account-mirror.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-garage.jpg](120753-workshop-web-workshop-web-webgpu-garage.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-go-ride-door.jpg](120753-workshop-web-workshop-web-webgpu-go-ride-door.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-jersey-designer.jpg](120753-workshop-web-workshop-web-webgpu-jersey-designer.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg](120753-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-signed-in-stand.jpg](120753-workshop-web-workshop-web-webgpu-signed-in-stand.jpg) |
| 12:07:53 | [120753-workshop-web-workshop-web-webgpu-workshop.jpg](120753-workshop-web-workshop-web-webgpu-workshop.jpg) |
| 12:11:47 | [121147-workshop-web-phone-workshop-web-webgl2-dressing-room.jpg](121147-workshop-web-phone-workshop-web-webgl2-dressing-room.jpg) |
| 12:11:47 | [121147-workshop-web-phone-workshop-web-webgl2-garage.jpg](121147-workshop-web-phone-workshop-web-webgl2-garage.jpg) |
| 12:11:47 | [121147-workshop-web-phone-workshop-web-webgl2-go-ride-door.jpg](121147-workshop-web-phone-workshop-web-webgl2-go-ride-door.jpg) |
| 12:11:47 | [121147-workshop-web-phone-workshop-web-webgl2-jersey-designer.jpg](121147-workshop-web-phone-workshop-web-webgl2-jersey-designer.jpg) |
| 12:11:47 | [121147-workshop-web-phone-workshop-web-webgl2-workshop.jpg](121147-workshop-web-phone-workshop-web-webgl2-workshop.jpg) |
| 12:17:19 | [121719-bridge-crossing-after-top.jpg](121719-bridge-crossing-after-top.jpg) |
| 12:17:38 | [121738-bridge-crossing-after-oblique.jpg](121738-bridge-crossing-after-oblique.jpg) |
| 12:17:55 | [121755-bridge-crossing-top-before-after.jpg](121755-bridge-crossing-top-before-after.jpg) |
| 12:17:56 | [121756-bridge-crossing-oblique-before-after.jpg](121756-bridge-crossing-oblique-before-after.jpg) |
| 12:46:36 | [124636-workshop-web-marge-workshop-web-webgl2-dressing-room.jpg](124636-workshop-web-marge-workshop-web-webgl2-dressing-room.jpg) |
| 12:46:36 | [124636-workshop-web-marge-workshop-web-webgl2-garage.jpg](124636-workshop-web-marge-workshop-web-webgl2-garage.jpg) |
| 12:46:36 | [124636-workshop-web-marge-workshop-web-webgl2-go-ride-door.jpg](124636-workshop-web-marge-workshop-web-webgl2-go-ride-door.jpg) |
| 12:46:36 | [124636-workshop-web-marge-workshop-web-webgl2-jersey-designer.jpg](124636-workshop-web-marge-workshop-web-webgl2-jersey-designer.jpg) |
| 12:46:36 | [124636-workshop-web-marge-workshop-web-webgl2-workshop.jpg](124636-workshop-web-marge-workshop-web-webgl2-workshop.jpg) |
| 12:47:09 | [124709-workshop-web-marge-phone-workshop-web-webgl2-dressing-room.jpg](124709-workshop-web-marge-phone-workshop-web-webgl2-dressing-room.jpg) |
| 12:47:09 | [124709-workshop-web-marge-phone-workshop-web-webgl2-garage.jpg](124709-workshop-web-marge-phone-workshop-web-webgl2-garage.jpg) |
| 12:47:09 | [124709-workshop-web-marge-phone-workshop-web-webgl2-go-ride-door.jpg](124709-workshop-web-marge-phone-workshop-web-webgl2-go-ride-door.jpg) |
| 12:47:09 | [124709-workshop-web-marge-phone-workshop-web-webgl2-jersey-designer.jpg](124709-workshop-web-marge-phone-workshop-web-webgl2-jersey-designer.jpg) |
| 12:47:09 | [124709-workshop-web-marge-phone-workshop-web-webgl2-workshop.jpg](124709-workshop-web-marge-phone-workshop-web-webgl2-workshop.jpg) |
| 12:53:53 | [125353-workshop-web-v2-workshop-web-webgl2-dressing-room.jpg](125353-workshop-web-v2-workshop-web-webgl2-dressing-room.jpg) |
| 12:53:53 | [125353-workshop-web-v2-workshop-web-webgl2-jersey-designer.jpg](125353-workshop-web-v2-workshop-web-webgl2-jersey-designer.jpg) |
| 12:54:27 | [125427-workshop-web-v2-phone-workshop-web-webgl2-dressing-room.jpg](125427-workshop-web-v2-phone-workshop-web-webgl2-dressing-room.jpg) |
| 12:54:27 | [125427-workshop-web-v2-phone-workshop-web-webgl2-jersey-designer.jpg](125427-workshop-web-v2-phone-workshop-web-webgl2-jersey-designer.jpg) |
| 13:07:17 | [130717-workshop-web-v3-workshop-web-webgl2-dressing-room.jpg](130717-workshop-web-v3-workshop-web-webgl2-dressing-room.jpg) |
| 13:07:17 | [130717-workshop-web-v3-workshop-web-webgl2-garage.jpg](130717-workshop-web-v3-workshop-web-webgl2-garage.jpg) |
| 13:07:17 | [130717-workshop-web-v3-workshop-web-webgl2-go-ride-door.jpg](130717-workshop-web-v3-workshop-web-webgl2-go-ride-door.jpg) |
| 13:07:17 | [130717-workshop-web-v3-workshop-web-webgl2-jersey-designer.jpg](130717-workshop-web-v3-workshop-web-webgl2-jersey-designer.jpg) |
| 13:07:17 | [130717-workshop-web-v3-workshop-web-webgl2-workshop.jpg](130717-workshop-web-v3-workshop-web-webgl2-workshop.jpg) |
| 13:07:55 | [130755-workshop-web-v3-phone-workshop-web-webgl2-dressing-room.jpg](130755-workshop-web-v3-phone-workshop-web-webgl2-dressing-room.jpg) |
| 13:07:55 | [130755-workshop-web-v3-phone-workshop-web-webgl2-garage.jpg](130755-workshop-web-v3-phone-workshop-web-webgl2-garage.jpg) |
| 13:07:55 | [130755-workshop-web-v3-phone-workshop-web-webgl2-go-ride-door.jpg](130755-workshop-web-v3-phone-workshop-web-webgl2-go-ride-door.jpg) |
| 13:07:55 | [130755-workshop-web-v3-phone-workshop-web-webgl2-jersey-designer.jpg](130755-workshop-web-v3-phone-workshop-web-webgl2-jersey-designer.jpg) |
| 13:07:55 | [130755-workshop-web-v3-phone-workshop-web-webgl2-workshop.jpg](130755-workshop-web-v3-phone-workshop-web-webgl2-workshop.jpg) |
| 13:23:04 | [132304-red-fedora-rides-tf-canadas-side.jpg](132304-red-fedora-rides-tf-canadas-side.jpg) |
| 13:23:27 | [132327-red-fedora-rides-tf-teide-chase.jpg](132327-red-fedora-rides-tf-teide-chase.jpg) |
| 13:23:48 | [132348-red-fedora-rides-tf-canadas-wide.jpg](132348-red-fedora-rides-tf-canadas-wide.jpg) |
| 13:24:18 | [132418-red-fedora-rides-tf-canadas-ride.jpg](132418-red-fedora-rides-tf-canadas-ride.jpg) |
| 13:24:33 | [132433-red-fedora-rides-tf-canadas-ride.mp4](132433-red-fedora-rides-tf-canadas-ride.mp4) |
| 13:25:00 | [132500-site-footer-pics2-site-credits-footer-desktop.jpg](132500-site-footer-pics2-site-credits-footer-desktop.jpg) |
| 13:25:00 | [132500-site-footer-pics2-site-credits-footer-phone.jpg](132500-site-footer-pics2-site-credits-footer-phone.jpg) |
| 13:36:48 | [133648-red-fedora-rides-ad-envalira-chase.jpg](133648-red-fedora-rides-ad-envalira-chase.jpg) |
| 13:37:31 | [133731-christmas-hat-rides-xmas-envalira-front.jpg](133731-christmas-hat-rides-xmas-envalira-front.jpg) |
| 13:38:05 | [133805-christmas-hat-rides-xmas-envalira-snowfall.jpg](133805-christmas-hat-rides-xmas-envalira-snowfall.jpg) |
| 13:38:37 | [133837-christmas-hat-rides-xmas-envalira-wide.jpg](133837-christmas-hat-rides-xmas-envalira-wide.jpg) |
| 13:39:11 | [133911-christmas-hat-rides-xmas-envalira-dusk.jpg](133911-christmas-hat-rides-xmas-envalira-dusk.jpg) |
| 13:39:49 | [133949-christmas-hat-rides-xmas-envalira-ride.jpg](133949-christmas-hat-rides-xmas-envalira-ride.jpg) |
| 13:40:06 | [134006-christmas-hat-rides-xmas-envalira-ride.mp4](134006-christmas-hat-rides-xmas-envalira-ride.mp4) |
| 13:47:57 | [134757-bb827d96-dirty-shot-wayland-red-fedora-helmet-picker.jpg](134757-bb827d96-dirty-shot-wayland-red-fedora-helmet-picker.jpg) |
| 13:48:11 | [134811-bb827d96-dirty-shot-wayland-red-fedora-mirror-front.jpg](134811-bb827d96-dirty-shot-wayland-red-fedora-mirror-front.jpg) |
| 13:48:26 | [134826-bb827d96-dirty-shot-wayland-christmas-hat-helmet-picker.jpg](134826-bb827d96-dirty-shot-wayland-christmas-hat-helmet-picker.jpg) |
| 13:48:42 | [134842-bb827d96-dirty-shot-wayland-christmas-hat-mirror-front.jpg](134842-bb827d96-dirty-shot-wayland-christmas-hat-mirror-front.jpg) |
| 13:51:21 | [135121-plant-flash-2026-12-21-andorra-ride-before.jpg](135121-plant-flash-2026-12-21-andorra-ride-before.jpg) |
| 13:51:30 | [135130-plant-flash-2026-12-21-andorra-ride-before.mp4](135130-plant-flash-2026-12-21-andorra-ride-before.mp4) |
| 13:57:12 | [135712-plant-flash-2026-12-21-andorra-city-after.jpg](135712-plant-flash-2026-12-21-andorra-city-after.jpg) |
| 13:57:21 | [135721-plant-flash-2026-12-21-andorra-city-after.mp4](135721-plant-flash-2026-12-21-andorra-city-after.mp4) |
| 13:59:19 | [135919-plant-flash-2026-12-21-andorra-ride-before.jpg](135919-plant-flash-2026-12-21-andorra-ride-before.jpg) |
| 13:59:35 | [135935-fd393aa2-shot-wayland-temperature-envalira-snow.jpg](135935-fd393aa2-shot-wayland-temperature-envalira-snow.jpg) |
| 13:59:39 | [135939-plant-flash-2026-12-21-andorra-ride-before.mp4](135939-plant-flash-2026-12-21-andorra-ride-before.mp4) |
| 14:02:24 | [140224-plant-flash-2026-12-21-andorra-ride-after.jpg](140224-plant-flash-2026-12-21-andorra-ride-after.jpg) |
| 14:02:43 | [140243-plant-flash-2026-12-21-andorra-ride-after.mp4](140243-plant-flash-2026-12-21-andorra-ride-after.mp4) |
| 14:09:12 | [140912-plant-flash-2026-12-21-andorra-ride-before.jpg](140912-plant-flash-2026-12-21-andorra-ride-before.jpg) |
| 14:09:33 | [140933-plant-flash-2026-12-21-andorra-ride-before.mp4](140933-plant-flash-2026-12-21-andorra-ride-before.mp4) |
| 14:10:38 | [141038-plant-flash-2026-12-21-andorra-ride-overlap-only.jpg](141038-plant-flash-2026-12-21-andorra-ride-overlap-only.jpg) |
| 14:10:59 | [141059-plant-flash-2026-12-21-andorra-ride-overlap-only.mp4](141059-plant-flash-2026-12-21-andorra-ride-overlap-only.mp4) |
| 14:18:33 | [141833-plant-flash-2026-12-21-andorra-ride-after.jpg](141833-plant-flash-2026-12-21-andorra-ride-after.jpg) |
| 14:18:41 | [141841-plant-flash-2026-12-21-andorra-ride-after.mp4](141841-plant-flash-2026-12-21-andorra-ride-after.mp4) |
| 14:19:32 | [141932-plant-flash-2026-12-21-flash-before-f103.jpg](141932-plant-flash-2026-12-21-flash-before-f103.jpg) |
| 14:19:33 | [141933-plant-flash-2026-12-21-flash-before-f104.jpg](141933-plant-flash-2026-12-21-flash-before-f104.jpg) |
| 14:19:33 | [141933-plant-flash-2026-12-21-flash-before-f105.jpg](141933-plant-flash-2026-12-21-flash-before-f105.jpg) |
| 14:19:33 | [141933-plant-flash-2026-12-21-flash-before-f106.jpg](141933-plant-flash-2026-12-21-flash-before-f106.jpg) |
| 14:19:34 | [141934-plant-flash-2026-12-21-flash-after-f103.jpg](141934-plant-flash-2026-12-21-flash-after-f103.jpg) |
| 14:19:34 | [141934-plant-flash-2026-12-21-flash-after-f104.jpg](141934-plant-flash-2026-12-21-flash-after-f104.jpg) |
| 14:19:35 | [141935-plant-flash-2026-12-21-flash-after-f105.jpg](141935-plant-flash-2026-12-21-flash-after-f105.jpg) |
| 14:19:35 | [141935-plant-flash-2026-12-21-flash-after-f106.jpg](141935-plant-flash-2026-12-21-flash-after-f106.jpg) |
| 14:19:35 | [141935-plant-flash-2026-12-21-flash-compare-f104.jpg](141935-plant-flash-2026-12-21-flash-compare-f104.jpg) |
| 14:19:36 | [141936-plant-flash-2026-12-21-flash-after-f103-104-106.jpg](141936-plant-flash-2026-12-21-flash-after-f103-104-106.jpg) |
| 14:19:36 | [141936-plant-flash-2026-12-21-flash-before-f103-104-106.jpg](141936-plant-flash-2026-12-21-flash-before-f103-104-106.jpg) |
| 14:47:05 | [144705-86a70129-dirty-shot-wayland-hud-h1-route.jpg](144705-86a70129-dirty-shot-wayland-hud-h1-route.jpg) |
| 14:47:29 | [144729-86a70129-dirty-shot-wayland-hud-h1-free.jpg](144729-86a70129-dirty-shot-wayland-hud-h1-free.jpg) |
| 14:47:52 | [144752-86a70129-dirty-shot-wayland-hud-h1-phone.jpg](144752-86a70129-dirty-shot-wayland-hud-h1-phone.jpg) |
| 14:48:05 | [144805-hud-h1-2026-12-21-free-compare-centred.jpg](144805-hud-h1-2026-12-21-free-compare-centred.jpg) |
| 14:48:05 | [144805-hud-h1-2026-12-21-phone-compare-centred.jpg](144805-hud-h1-2026-12-21-phone-compare-centred.jpg) |
| 14:48:05 | [144805-hud-h1-2026-12-21-route-compare-centred.jpg](144805-hud-h1-2026-12-21-route-compare-centred.jpg) |
| 15:20:54 | [152054-hats-snow-forest-t1.jpg](152054-hats-snow-forest-t1.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-a-autumn.jpg](152109-plantgen-t1-tree-beech-round-a-autumn.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-a-basic.jpg](152109-plantgen-t1-tree-beech-round-a-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-a-close.jpg](152109-plantgen-t1-tree-beech-round-a-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-a-pair.jpg](152109-plantgen-t1-tree-beech-round-a-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-b-basic.jpg](152109-plantgen-t1-tree-beech-round-b-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-b-close.jpg](152109-plantgen-t1-tree-beech-round-b-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-b-pair.jpg](152109-plantgen-t1-tree-beech-round-b-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-c-basic.jpg](152109-plantgen-t1-tree-beech-round-c-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-c-close.jpg](152109-plantgen-t1-tree-beech-round-c-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-beech-round-c-pair.jpg](152109-plantgen-t1-tree-beech-round-c-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-a-basic.jpg](152109-plantgen-t1-tree-pine-canary-a-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-a-close.jpg](152109-plantgen-t1-tree-pine-canary-a-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-a-pair.jpg](152109-plantgen-t1-tree-pine-canary-a-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-b-basic.jpg](152109-plantgen-t1-tree-pine-canary-b-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-b-close.jpg](152109-plantgen-t1-tree-pine-canary-b-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-b-pair.jpg](152109-plantgen-t1-tree-pine-canary-b-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-c-basic.jpg](152109-plantgen-t1-tree-pine-canary-c-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-c-close.jpg](152109-plantgen-t1-tree-pine-canary-c-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-pine-canary-c-pair.jpg](152109-plantgen-t1-tree-pine-canary-c-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-a-basic.jpg](152109-plantgen-t1-tree-spruce-conical-a-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-a-close.jpg](152109-plantgen-t1-tree-spruce-conical-a-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-a-pair.jpg](152109-plantgen-t1-tree-spruce-conical-a-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-b-basic.jpg](152109-plantgen-t1-tree-spruce-conical-b-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-b-close.jpg](152109-plantgen-t1-tree-spruce-conical-b-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-b-pair.jpg](152109-plantgen-t1-tree-spruce-conical-b-pair.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-c-basic.jpg](152109-plantgen-t1-tree-spruce-conical-c-basic.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-c-close.jpg](152109-plantgen-t1-tree-spruce-conical-c-close.jpg) |
| 15:21:09 | [152109-plantgen-t1-tree-spruce-conical-c-pair.jpg](152109-plantgen-t1-tree-spruce-conical-c-pair.jpg) |
| 15:21:58 | [152158-hats-snow-forest-ruh.jpg](152158-hats-snow-forest-ruh.jpg) |
| 15:22:24 | [152224-hats-snow-forest-sch.jpg](152224-hats-snow-forest-sch.jpg) |
| 15:23:18 | [152318-hats-snow-forest-oa.jpg](152318-hats-snow-forest-oa.jpg) |
| 15:23:46 | [152346-hats-snow-forest-ob.jpg](152346-hats-snow-forest-ob.jpg) |
| 15:29:13 | [152913-hats-snow-forest-hats-video4.jpg](152913-hats-snow-forest-hats-video4.jpg) |
| 15:29:28 | [152928-hats-snow-forest-hats-snow-forest.mp4](152928-hats-snow-forest-hats-snow-forest.mp4) |
| 15:29:30 | [152930-hats-snow-forest-still-chase.jpg](152930-hats-snow-forest-still-chase.jpg) |
| 15:29:30 | [152930-hats-snow-forest-still-front.jpg](152930-hats-snow-forest-still-front.jpg) |
| 15:29:30 | [152930-hats-snow-forest-still-side.jpg](152930-hats-snow-forest-still-side.jpg) |
| 15:29:31 | [152931-hats-snow-forest-still-threequarter.jpg](152931-hats-snow-forest-still-threequarter.jpg) |
| 15:44:40 | [154440-regional-weather-2026-12-21-weather-cells-west-dry.jpg](154440-regional-weather-2026-12-21-weather-cells-west-dry.jpg) |
| 15:44:59 | [154459-regional-weather-2026-12-21-weather-cells-east-rain.jpg](154459-regional-weather-2026-12-21-weather-cells-east-rain.jpg) |
| 15:45:16 | [154516-regional-weather-2026-12-21-weather-blend-1-x17500.jpg](154516-regional-weather-2026-12-21-weather-blend-1-x17500.jpg) |
| 15:45:34 | [154534-regional-weather-2026-12-21-weather-blend-2-x20000.jpg](154534-regional-weather-2026-12-21-weather-blend-2-x20000.jpg) |
| 15:45:52 | [154552-regional-weather-2026-12-21-weather-blend-3-x21000.jpg](154552-regional-weather-2026-12-21-weather-blend-3-x21000.jpg) |
| 15:46:10 | [154610-regional-weather-2026-12-21-weather-blend-4-x22000.jpg](154610-regional-weather-2026-12-21-weather-blend-4-x22000.jpg) |
| 15:46:29 | [154629-regional-weather-2026-12-21-weather-blend-5-x24500.jpg](154629-regional-weather-2026-12-21-weather-blend-5-x24500.jpg) |
| 15:50:52 | [155052-earth-server-join-vaduz.jpg](155052-earth-server-join-vaduz.jpg) |
| 15:52:08 | [155208-earth-server-join-andorra.jpg](155208-earth-server-join-andorra.jpg) |
| 17:03:14 | [170314-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg](170314-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg) |
| 17:03:14 | [170314-conifer-crowns-v1-tree-spruce-conical-a-basic.jpg](170314-conifer-crowns-v1-tree-spruce-conical-a-basic.jpg) |
| 17:03:30 | [170330-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg](170330-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg) |
| 17:03:30 | [170330-conifer-crowns-v1-tree-spruce-conical-a-close.jpg](170330-conifer-crowns-v1-tree-spruce-conical-a-close.jpg) |
| 17:03:30 | [170330-conifer-crowns-v1-tree-spruce-conical-a-pair.jpg](170330-conifer-crowns-v1-tree-spruce-conical-a-pair.jpg) |
| 17:03:45 | [170345-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg](170345-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg) |
| 17:03:45 | [170345-conifer-crowns-v1-tree-spruce-conical-a-winter.jpg](170345-conifer-crowns-v1-tree-spruce-conical-a-winter.jpg) |
| 17:04:01 | [170401-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-basic.jpg](170401-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-basic.jpg) |
| 17:04:01 | [170401-conifer-crowns-v1-tree-spruce-conical-b-basic.jpg](170401-conifer-crowns-v1-tree-spruce-conical-b-basic.jpg) |
| 17:04:16 | [170416-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-close.jpg](170416-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-close.jpg) |
| 17:04:17 | [170417-conifer-crowns-v1-tree-spruce-conical-b-close.jpg](170417-conifer-crowns-v1-tree-spruce-conical-b-close.jpg) |
| 17:04:17 | [170417-conifer-crowns-v1-tree-spruce-conical-b-pair.jpg](170417-conifer-crowns-v1-tree-spruce-conical-b-pair.jpg) |
| 17:04:33 | [170433-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-basic.jpg](170433-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-basic.jpg) |
| 17:04:33 | [170433-conifer-crowns-v1-tree-spruce-conical-c-basic.jpg](170433-conifer-crowns-v1-tree-spruce-conical-c-basic.jpg) |
| 17:04:49 | [170449-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-close.jpg](170449-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-close.jpg) |
| 17:04:49 | [170449-conifer-crowns-v1-tree-spruce-conical-c-close.jpg](170449-conifer-crowns-v1-tree-spruce-conical-c-close.jpg) |
| 17:04:50 | [170450-conifer-crowns-v1-tree-spruce-conical-c-pair.jpg](170450-conifer-crowns-v1-tree-spruce-conical-c-pair.jpg) |
| 17:07:43 | [170743-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg](170743-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg) |
| 17:07:59 | [170759-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg](170759-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg) |
| 17:07:59 | [170759-conifer-crowns-v2-tree-spruce-conical-a-close.jpg](170759-conifer-crowns-v2-tree-spruce-conical-a-close.jpg) |
| 17:07:59 | [170759-conifer-crowns-v2-tree-spruce-conical-a-pair.jpg](170759-conifer-crowns-v2-tree-spruce-conical-a-pair.jpg) |
| 17:08:15 | [170815-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg](170815-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg) |
| 17:08:16 | [170816-conifer-crowns-v2-tree-spruce-conical-a-winter.jpg](170816-conifer-crowns-v2-tree-spruce-conical-a-winter.jpg) |
| 17:18:48 | [171848-perf-forest-2026-12-21-leela-1280x720-capped-forest-dense-frames.png](171848-perf-forest-2026-12-21-leela-1280x720-capped-forest-dense-frames.png) |
| 17:19:15 | [171915-perf-forest-2026-12-21-leela-1280x720-capped-forest-dense-graph.jpg](171915-perf-forest-2026-12-21-leela-1280x720-capped-forest-dense-graph.jpg) |
| 17:22:12 | [172212-perf-forest-2026-12-21-leela-1280x720-capped-forest-winter-frames.png](172212-perf-forest-2026-12-21-leela-1280x720-capped-forest-winter-frames.png) |
| 17:22:38 | [172238-perf-forest-2026-12-21-leela-1280x720-capped-forest-winter-graph.jpg](172238-perf-forest-2026-12-21-leela-1280x720-capped-forest-winter-graph.jpg) |
| 17:25:36 | [172536-perf-forest-2026-12-21-leela-1280x720-uncapped-town-frames.png](172536-perf-forest-2026-12-21-leela-1280x720-uncapped-town-frames.png) |
| 17:27:55 | [172755-scenes-newkit-before-newkit-workshop-stand.jpg](172755-scenes-newkit-before-newkit-workshop-stand.jpg) |
| 17:28:06 | [172806-scenes-newkit-before-newkit-font-downtube.jpg](172806-scenes-newkit-before-newkit-font-downtube.jpg) |
| 17:28:19 | [172819-scenes-newkit-before-newkit-letters-right-3m.jpg](172819-scenes-newkit-before-newkit-letters-right-3m.jpg) |
| 17:28:27 | [172827-perf-forest-2026-12-21-leela-1280x720-uncapped-hills-frames.png](172827-perf-forest-2026-12-21-leela-1280x720-uncapped-hills-frames.png) |
| 17:28:31 | [172831-scenes-newkit-before-newkit-letters-right-8m.jpg](172831-scenes-newkit-before-newkit-letters-right-8m.jpg) |
| 17:28:42 | [172842-scenes-newkit-before-newkit-letters-left-3m.jpg](172842-scenes-newkit-before-newkit-letters-left-3m.jpg) |
| 17:28:54 | [172854-scenes-newkit-before-newkit-letters-left-8m.jpg](172854-scenes-newkit-before-newkit-letters-left-8m.jpg) |
| 17:29:04 | [172904-scenes-newkit-before-newkit-hubs-right.jpg](172904-scenes-newkit-before-newkit-hubs-right.jpg) |
| 17:29:15 | [172915-scenes-newkit-before-newkit-hubs-left.jpg](172915-scenes-newkit-before-newkit-hubs-left.jpg) |
| 17:29:20 | [172920-2026-12-21-plants-close-close-dobel-summer-before.jpg](172920-2026-12-21-plants-close-close-dobel-summer-before.jpg) |
| 17:29:26 | [172926-scenes-newkit-before-newkit-rear-hub.jpg](172926-scenes-newkit-before-newkit-rear-hub.jpg) |
| 17:29:37 | [172937-scenes-newkit-before-newkit-front-hub.jpg](172937-scenes-newkit-before-newkit-front-hub.jpg) |
| 17:30:14 | [173014-2026-12-21-plants-close-close-dobel-summer-after.jpg](173014-2026-12-21-plants-close-close-dobel-summer-after.jpg) |
| 17:31:05 | [173105-2026-12-21-plants-close-close-dobel-winter-before.jpg](173105-2026-12-21-plants-close-close-dobel-winter-before.jpg) |
| 17:31:21 | [173121-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-frames.png](173121-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-frames.png) |
| 17:31:57 | [173157-2026-12-21-plants-close-close-dobel-winter-after.jpg](173157-2026-12-21-plants-close-close-dobel-winter-after.jpg) |
| 17:32:49 | [173249-2026-12-21-plants-close-close-herrenalb-summer-before.jpg](173249-2026-12-21-plants-close-close-herrenalb-summer-before.jpg) |
| 17:33:45 | [173345-2026-12-21-plants-close-close-herrenalb-summer-after.jpg](173345-2026-12-21-plants-close-close-herrenalb-summer-after.jpg) |
| 17:34:15 | [173415-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-winter-frames.png](173415-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-winter-frames.png) |
| 17:37:09 | [173709-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x2-frames.png](173709-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x2-frames.png) |
| 17:37:35 | [173735-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x2-graph.jpg](173735-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x2-graph.jpg) |
| 17:40:33 | [174033-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x4-frames.png](174033-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x4-frames.png) |
| 17:41:00 | [174100-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x4-graph.jpg](174100-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x4-graph.jpg) |
| 17:43:58 | [174358-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x8-frames.png](174358-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x8-frames.png) |
| 17:44:26 | [174426-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x8-graph.jpg](174426-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x8-graph.jpg) |
| 18:15:11 | [181511-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x16-frames.png](181511-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x16-frames.png) |
| 18:15:40 | [181540-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x16-graph.jpg](181540-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x16-graph.jpg) |
| 18:18:47 | [181847-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x24-frames.png](181847-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x24-frames.png) |
| 18:19:23 | [181923-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x24-graph.jpg](181923-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-x24-graph.jpg) |
| 18:28:10 | [182810-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-s2-frames.png](182810-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-s2-frames.png) |
| 18:31:40 | [183140-hats-iconic-ad-envalira-snow-fedora.jpg](183140-hats-iconic-ad-envalira-snow-fedora.jpg) |
| 18:32:14 | [183214-hats-iconic-tf-teide-fedora.jpg](183214-hats-iconic-tf-teide-fedora.jpg) |
| 18:32:40 | [183240-hats-iconic-bf-hornisgrinde-snow-xmas.jpg](183240-hats-iconic-bf-hornisgrinde-snow-xmas.jpg) |
| 18:33:02 | [183302-hats-iconic-ad-envalira-summer-xmas.jpg](183302-hats-iconic-ad-envalira-summer-xmas.jpg) |
| 18:33:24 | [183324-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-s4-frames.png](183324-perf-forest-2026-12-21-leela-1280x720-uncapped-forest-dense-s4-frames.png) |
| 18:39:13 | [183913-perf-forest-2026-12-21-leela-1920x1080-capped-forest-dense-frames.png](183913-perf-forest-2026-12-21-leela-1920x1080-capped-forest-dense-frames.png) |
| 18:39:40 | [183940-perf-forest-2026-12-21-leela-1920x1080-capped-forest-dense-graph.jpg](183940-perf-forest-2026-12-21-leela-1920x1080-capped-forest-dense-graph.jpg) |
| 18:42:36 | [184236-perf-forest-2026-12-21-leela-1920x1080-capped-forest-winter-frames.png](184236-perf-forest-2026-12-21-leela-1920x1080-capped-forest-winter-frames.png) |
| 18:43:03 | [184303-perf-forest-2026-12-21-leela-1920x1080-capped-forest-winter-graph.jpg](184303-perf-forest-2026-12-21-leela-1920x1080-capped-forest-winter-graph.jpg) |
| 18:46:01 | [184601-perf-forest-2026-12-21-leela-1920x1080-uncapped-town-frames.png](184601-perf-forest-2026-12-21-leela-1920x1080-uncapped-town-frames.png) |
| 18:48:52 | [184852-perf-forest-2026-12-21-leela-1920x1080-uncapped-hills-frames.png](184852-perf-forest-2026-12-21-leela-1920x1080-uncapped-hills-frames.png) |
| 18:49:29 | [184929-perf-forest-2026-12-21-marge-1280x720-capped-forest-dense-frames.png](184929-perf-forest-2026-12-21-marge-1280x720-capped-forest-dense-frames.png) |
| 18:49:57 | [184957-perf-forest-2026-12-21-marge-1280x720-capped-forest-dense-graph.jpg](184957-perf-forest-2026-12-21-marge-1280x720-capped-forest-dense-graph.jpg) |
| 18:51:46 | [185146-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-frames.png](185146-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-frames.png) |
| 18:52:55 | [185255-perf-forest-2026-12-21-marge-1280x720-capped-forest-winter-frames.png](185255-perf-forest-2026-12-21-marge-1280x720-capped-forest-winter-frames.png) |
| 18:53:22 | [185322-perf-forest-2026-12-21-marge-1280x720-capped-forest-winter-graph.jpg](185322-perf-forest-2026-12-21-marge-1280x720-capped-forest-winter-graph.jpg) |
| 18:54:40 | [185440-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-winter-frames.png](185440-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-winter-frames.png) |
| 18:56:24 | [185624-perf-forest-2026-12-21-marge-1280x720-uncapped-town-frames.png](185624-perf-forest-2026-12-21-marge-1280x720-uncapped-town-frames.png) |
| 18:57:34 | [185734-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x2-frames.png](185734-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x2-frames.png) |
| 18:58:01 | [185801-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x2-graph.jpg](185801-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x2-graph.jpg) |
| 18:58:41 | [185841-h2-before-navi-h2-auto-climb.jpg](185841-h2-before-navi-h2-auto-climb.jpg) |
| 18:58:41 | [185841-h2-before-navi-h2-auto-crash.jpg](185841-h2-before-navi-h2-auto-crash.jpg) |
| 18:58:41 | [185841-h2-before-navi-h2-map.jpg](185841-h2-before-navi-h2-map.jpg) |
| 18:58:41 | [185841-h2-before-navi-h2-phone-map.jpg](185841-h2-before-navi-h2-phone-map.jpg) |
| 18:59:16 | [185916-perf-forest-2026-12-21-marge-1280x720-uncapped-hills-frames.png](185916-perf-forest-2026-12-21-marge-1280x720-uncapped-hills-frames.png) |
| 19:00:58 | [190058-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x4-frames.png](190058-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x4-frames.png) |
| 19:01:25 | [190125-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x4-graph.jpg](190125-perf-forest-2026-12-21-leela-1920x1080-uncapped-forest-dense-x4-graph.jpg) |
| 19:02:11 | [190211-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-frames.png](190211-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-frames.png) |
| 19:05:06 | [190506-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-winter-frames.png](190506-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-winter-frames.png) |
| 19:08:02 | [190802-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x2-frames.png](190802-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x2-frames.png) |
| 19:08:30 | [190830-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x2-graph.jpg](190830-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x2-graph.jpg) |
| 19:11:29 | [191129-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x4-frames.png](191129-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x4-frames.png) |
| 19:11:57 | [191157-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x4-graph.jpg](191157-perf-forest-2026-12-21-marge-1280x720-uncapped-forest-dense-x4-graph.jpg) |
| 19:28:10 | [192810-hats-iconic-snow-ad-envalira-fedora.jpg](192810-hats-iconic-snow-ad-envalira-fedora.jpg) |
| 19:28:10 | [192810-hats-iconic-snow-ad-summit-fedora.jpg](192810-hats-iconic-snow-ad-summit-fedora.jpg) |
| 19:28:10 | [192810-hats-iconic-snow-ad-summit-xmas.jpg](192810-hats-iconic-snow-ad-summit-xmas.jpg) |
| 19:28:10 | [192810-hats-iconic-snow-bf-hornisgrinde-fedora.jpg](192810-hats-iconic-snow-bf-hornisgrinde-fedora.jpg) |
| 19:28:10 | [192810-hats-iconic-snow-bf-hornisgrinde-xmas.jpg](192810-hats-iconic-snow-bf-hornisgrinde-xmas.jpg) |
| 19:28:10 | [192810-hats-iconic-sun-ad-envalira-xmas.jpg](192810-hats-iconic-sun-ad-envalira-xmas.jpg) |
| 19:28:10 | [192810-hats-iconic-sun-ad-summit-fedora.jpg](192810-hats-iconic-sun-ad-summit-fedora.jpg) |
| 19:28:10 | [192810-hats-iconic-sun-tf-canadas-fedora.jpg](192810-hats-iconic-sun-tf-canadas-fedora.jpg) |
| 19:28:10 | [192810-hats-iconic-sun-tf-canadas-west-xmas.jpg](192810-hats-iconic-sun-tf-canadas-west-xmas.jpg) |
| 19:28:11 | [192811-hats-iconic-sun-tf-canadas-xmas.jpg](192811-hats-iconic-sun-tf-canadas-xmas.jpg) |
| 19:44:22 | [194422-where-to-ride-web-before-andorra-mouse-globe.png](194422-where-to-ride-web-before-andorra-mouse-globe.png) |
| 19:44:36 | [194436-where-to-ride-web-before-andorra-mouse-pick.png](194436-where-to-ride-web-before-andorra-mouse-pick.png) |
| 19:44:44 | [194444-where-to-ride-web-before-andorra-mouse-ask.png](194444-where-to-ride-web-before-andorra-mouse-ask.png) |
| 19:44:50 | [194450-where-to-ride-web-before-andorra-mouse-after.png](194450-where-to-ride-web-before-andorra-mouse-after.png) |
| 19:44:51 | [194451-where-to-ride-web-before-andorra-mouse-ride.png](194451-where-to-ride-web-before-andorra-mouse-ride.png) |
| 19:45:31 | [194531-where-to-ride-web-before-blackforest-mouse-globe.png](194531-where-to-ride-web-before-blackforest-mouse-globe.png) |
| 19:45:43 | [194543-where-to-ride-web-before-blackforest-mouse-pick.png](194543-where-to-ride-web-before-blackforest-mouse-pick.png) |
| 19:46:00 | [194600-where-to-ride-web-before-blackforest-mouse-ask.png](194600-where-to-ride-web-before-blackforest-mouse-ask.png) |
| 19:46:13 | [194613-where-to-ride-web-before-blackforest-mouse-after.png](194613-where-to-ride-web-before-blackforest-mouse-after.png) |
| 19:46:38 | [194638-road-heights-heights-before-after.png](194638-road-heights-heights-before-after.png) |
| 19:46:54 | [194654-where-to-ride-web-before-blackforest-double-globe.png](194654-where-to-ride-web-before-blackforest-double-globe.png) |
| 19:47:02 | [194702-where-to-ride-web-before-blackforest-double-pick.png](194702-where-to-ride-web-before-blackforest-double-pick.png) |
| 19:47:16 | [194716-where-to-ride-web-before-blackforest-double-after.png](194716-where-to-ride-web-before-blackforest-double-after.png) |
| 19:47:56 | [194756-where-to-ride-web-before-blackforest-touch-globe.png](194756-where-to-ride-web-before-blackforest-touch-globe.png) |
| 19:48:05 | [194805-where-to-ride-web-before-blackforest-touch-pick.png](194805-where-to-ride-web-before-blackforest-touch-pick.png) |
| 19:48:49 | [194849-where-to-ride-web-before-blackforest-keys-globe.png](194849-where-to-ride-web-before-blackforest-keys-globe.png) |
| 19:48:59 | [194859-where-to-ride-web-before-blackforest-keys-pick.png](194859-where-to-ride-web-before-blackforest-keys-pick.png) |
| 20:21:40 | [202140-2026-12-21-plants-close-2-beech-summer-compare.jpg](202140-2026-12-21-plants-close-2-beech-summer-compare.jpg) |
| 20:21:40 | [202140-2026-12-21-plants-close-2-beech-winter-compare.jpg](202140-2026-12-21-plants-close-2-beech-winter-compare.jpg) |
| 20:21:41 | [202141-2026-12-21-plants-close-2-spruce-summer-compare.jpg](202141-2026-12-21-plants-close-2-spruce-summer-compare.jpg) |
| 20:21:41 | [202141-2026-12-21-plants-close-2-spruce-winter-compare.jpg](202141-2026-12-21-plants-close-2-spruce-winter-compare.jpg) |
| 20:28:42 | [202842-newkit-downtube-after-newkit-font-downtube.jpg](202842-newkit-downtube-after-newkit-font-downtube.jpg) |
| 20:28:42 | [202842-newkit-downtube-after-newkit-front-hub.jpg](202842-newkit-downtube-after-newkit-front-hub.jpg) |
| 20:28:42 | [202842-newkit-downtube-after-newkit-hubs-left.jpg](202842-newkit-downtube-after-newkit-hubs-left.jpg) |
| 20:28:42 | [202842-newkit-downtube-after-newkit-hubs-right.jpg](202842-newkit-downtube-after-newkit-hubs-right.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-letters-left-3m.jpg](202843-newkit-downtube-after-newkit-letters-left-3m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-letters-left-8m.jpg](202843-newkit-downtube-after-newkit-letters-left-8m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-letters-right-3m.jpg](202843-newkit-downtube-after-newkit-letters-right-3m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-letters-right-8m.jpg](202843-newkit-downtube-after-newkit-letters-right-8m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-pine-left-3m.jpg](202843-newkit-downtube-after-newkit-pine-left-3m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-pine-left-8m.jpg](202843-newkit-downtube-after-newkit-pine-left-8m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-pine-right-3m.jpg](202843-newkit-downtube-after-newkit-pine-right-3m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-pine-right-8m.jpg](202843-newkit-downtube-after-newkit-pine-right-8m.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-rear-hub.jpg](202843-newkit-downtube-after-newkit-rear-hub.jpg) |
| 20:28:43 | [202843-newkit-downtube-after-newkit-workshop-stand.jpg](202843-newkit-downtube-after-newkit-workshop-stand.jpg) |
| 20:28:43 | [202843-newkit-downtube-compare-newkit-font-downtube-before-after.jpg](202843-newkit-downtube-compare-newkit-font-downtube-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-letters-left-3m-before-after.jpg](202844-newkit-downtube-compare-newkit-letters-left-3m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-letters-left-8m-before-after.jpg](202844-newkit-downtube-compare-newkit-letters-left-8m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-letters-right-3m-before-after.jpg](202844-newkit-downtube-compare-newkit-letters-right-3m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-letters-right-8m-before-after.jpg](202844-newkit-downtube-compare-newkit-letters-right-8m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-pine-left-3m-before-after.jpg](202844-newkit-downtube-compare-newkit-pine-left-3m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-pine-left-8m-before-after.jpg](202844-newkit-downtube-compare-newkit-pine-left-8m-before-after.jpg) |
| 20:28:44 | [202844-newkit-downtube-compare-newkit-pine-right-3m-before-after.jpg](202844-newkit-downtube-compare-newkit-pine-right-3m-before-after.jpg) |
| 20:28:45 | [202845-newkit-downtube-compare-newkit-pine-right-8m-before-after.jpg](202845-newkit-downtube-compare-newkit-pine-right-8m-before-after.jpg) |
| 20:28:45 | [202845-newkit-downtube-compare-newkit-workshop-stand-before-after.jpg](202845-newkit-downtube-compare-newkit-workshop-stand-before-after.jpg) |
| 20:28:55 | [202855-newkit-downtube-compare-newkit-hubs-left-before-after.jpg](202855-newkit-downtube-compare-newkit-hubs-left-before-after.jpg) |
| 20:28:55 | [202855-newkit-downtube-compare-newkit-hubs-right-before-after.jpg](202855-newkit-downtube-compare-newkit-hubs-right-before-after.jpg) |
| 20:28:56 | [202856-newkit-downtube-compare-newkit-rear-hub-before-after.jpg](202856-newkit-downtube-compare-newkit-rear-hub-before-after.jpg) |
| 20:28:57 | [202857-newkit-downtube-compare-newkit-front-hub-before-after.jpg](202857-newkit-downtube-compare-newkit-front-hub-before-after.jpg) |
| 20:28:57 | [202857-newkit-downtube-compare-rear-hub-closeup-before-after.jpg](202857-newkit-downtube-compare-rear-hub-closeup-before-after.jpg) |
| 20:29:01 | [202901-newkit-downtube-compare-front-hub-closeup-before-after.jpg](202901-newkit-downtube-compare-front-hub-closeup-before-after.jpg) |
| 20:38:05 | [203805-23c03c24-dirty-shot-wayland-newkit-pine-right-3m.jpg](203805-23c03c24-dirty-shot-wayland-newkit-pine-right-3m.jpg) |
| 20:38:22 | [203822-23c03c24-dirty-shot-wayland-newkit-pine-right-8m.jpg](203822-23c03c24-dirty-shot-wayland-newkit-pine-right-8m.jpg) |
| 20:38:40 | [203840-23c03c24-dirty-shot-wayland-newkit-pine-left-3m.jpg](203840-23c03c24-dirty-shot-wayland-newkit-pine-left-3m.jpg) |
| 20:38:58 | [203858-23c03c24-dirty-shot-wayland-newkit-pine-left-8m.jpg](203858-23c03c24-dirty-shot-wayland-newkit-pine-left-8m.jpg) |
| 20:39:33 | [203933-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg](203933-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg) |
| 20:39:48 | [203948-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg](203948-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg) |
| 20:39:48 | [203948-conifer-crowns-v3-tree-spruce-conical-a-close.jpg](203948-conifer-crowns-v3-tree-spruce-conical-a-close.jpg) |
| 20:39:48 | [203948-conifer-crowns-v3-tree-spruce-conical-a-pair.jpg](203948-conifer-crowns-v3-tree-spruce-conical-a-pair.jpg) |
| 20:40:04 | [204004-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg](204004-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg) |
| 20:40:04 | [204004-conifer-crowns-v3-tree-spruce-conical-a-winter.jpg](204004-conifer-crowns-v3-tree-spruce-conical-a-winter.jpg) |
| 20:42:50 | [204250-2026-12-21-plants-close-2-pine-tenerife-compare.jpg](204250-2026-12-21-plants-close-2-pine-tenerife-compare.jpg) |
| 20:45:14 | [204514-where-to-ride-web-after-andorra-mouse-globe.png](204514-where-to-ride-web-after-andorra-mouse-globe.png) |
| 20:45:18 | [204518-plants-find-f1.jpg](204518-plants-find-f1.jpg) |
| 20:45:23 | [204523-where-to-ride-web-after-andorra-mouse-pick.png](204523-where-to-ride-web-after-andorra-mouse-pick.png) |
| 20:45:37 | [204537-where-to-ride-web-after-andorra-mouse-ask.png](204537-where-to-ride-web-after-andorra-mouse-ask.png) |
| 20:45:45 | [204545-plants-find-f2.jpg](204545-plants-find-f2.jpg) |
| 20:45:49 | [204549-where-to-ride-web-after-andorra-mouse-after.png](204549-where-to-ride-web-after-andorra-mouse-after.png) |
| 20:46:13 | [204613-plants-find-f3.jpg](204613-plants-find-f3.jpg) |
| 20:46:28 | [204628-where-to-ride-web-after-blackforest-mouse-globe.png](204628-where-to-ride-web-after-blackforest-mouse-globe.png) |
| 20:46:40 | [204640-plants-find-f4.jpg](204640-plants-find-f4.jpg) |
| 20:46:41 | [204641-where-to-ride-web-after-blackforest-mouse-pick.png](204641-where-to-ride-web-after-blackforest-mouse-pick.png) |
| 20:46:54 | [204654-23c03c24-dirty-shot-wayland-newkit-hubs-right.jpg](204654-23c03c24-dirty-shot-wayland-newkit-hubs-right.jpg) |
| 20:47:05 | [204705-23c03c24-dirty-shot-wayland-newkit-hubs-left.jpg](204705-23c03c24-dirty-shot-wayland-newkit-hubs-left.jpg) |
| 20:47:17 | [204717-23c03c24-dirty-shot-wayland-newkit-rear-hub.jpg](204717-23c03c24-dirty-shot-wayland-newkit-rear-hub.jpg) |
| 20:47:22 | [204722-where-to-ride-web-after-blackforest-double-globe.png](204722-where-to-ride-web-after-blackforest-double-globe.png) |
| 20:47:29 | [204729-23c03c24-dirty-shot-wayland-newkit-front-hub.jpg](204729-23c03c24-dirty-shot-wayland-newkit-front-hub.jpg) |
| 20:47:35 | [204735-where-to-ride-web-after-blackforest-double-pick.png](204735-where-to-ride-web-after-blackforest-double-pick.png) |
| 20:48:11 | [204811-where-to-ride-web-after-blackforest-touch-globe.png](204811-where-to-ride-web-after-blackforest-touch-globe.png) |
| 20:48:20 | [204820-where-to-ride-web-after-blackforest-touch-pick.png](204820-where-to-ride-web-after-blackforest-touch-pick.png) |
| 20:49:07 | [204907-where-to-ride-web-after-blackforest-keys-globe.png](204907-where-to-ride-web-after-blackforest-keys-globe.png) |
| 20:49:18 | [204918-where-to-ride-web-after-blackforest-keys-pick.png](204918-where-to-ride-web-after-blackforest-keys-pick.png) |
| 20:50:44 | [205044-where-to-ride-x11-before-andorra-mouse-globe.png](205044-where-to-ride-x11-before-andorra-mouse-globe.png) |
| 20:50:49 | [205049-where-to-ride-x11-before-andorra-mouse-pick.png](205049-where-to-ride-x11-before-andorra-mouse-pick.png) |
| 20:50:53 | [205053-where-to-ride-x11-before-andorra-mouse-ask.png](205053-where-to-ride-x11-before-andorra-mouse-ask.png) |
| 20:50:58 | [205058-where-to-ride-x11-before-andorra-mouse-after.png](205058-where-to-ride-x11-before-andorra-mouse-after.png) |
| 20:52:50 | [205250-2026-12-21-plants-close-2-beech-summer-before.jpg](205250-2026-12-21-plants-close-2-beech-summer-before.jpg) |
| 20:53:18 | [205318-2026-12-21-plants-close-2-beech-summer-after.jpg](205318-2026-12-21-plants-close-2-beech-summer-after.jpg) |
| 20:53:46 | [205346-2026-12-21-plants-close-2-beech-winter-before.jpg](205346-2026-12-21-plants-close-2-beech-winter-before.jpg) |
| 20:54:02 | [205402-where-to-ride-x11-before-blackforest-mouse-globe.png](205402-where-to-ride-x11-before-blackforest-mouse-globe.png) |
| 20:54:07 | [205407-where-to-ride-x11-before-blackforest-mouse-pick.png](205407-where-to-ride-x11-before-blackforest-mouse-pick.png) |
| 20:54:10 | [205410-where-to-ride-x11-before-blackforest-mouse-ask.png](205410-where-to-ride-x11-before-blackforest-mouse-ask.png) |
| 20:54:14 | [205414-2026-12-21-plants-close-2-beech-winter-after.jpg](205414-2026-12-21-plants-close-2-beech-winter-after.jpg) |
| 20:54:15 | [205415-where-to-ride-x11-before-blackforest-mouse-after.png](205415-where-to-ride-x11-before-blackforest-mouse-after.png) |
| 20:54:42 | [205442-2026-12-21-plants-close-2-spruce-summer-before.jpg](205442-2026-12-21-plants-close-2-spruce-summer-before.jpg) |
| 20:55:09 | [205509-2026-12-21-plants-close-2-spruce-summer-after.jpg](205509-2026-12-21-plants-close-2-spruce-summer-after.jpg) |
| 20:55:37 | [205537-2026-12-21-plants-close-2-spruce-winter-before.jpg](205537-2026-12-21-plants-close-2-spruce-winter-before.jpg) |
| 20:56:05 | [205605-2026-12-21-plants-close-2-spruce-winter-after.jpg](205605-2026-12-21-plants-close-2-spruce-winter-after.jpg) |
| 20:56:33 | [205633-2026-12-21-plants-close-2-forest-ride-before.jpg](205633-2026-12-21-plants-close-2-forest-ride-before.jpg) |
| 20:56:52 | [205652-2026-12-21-plants-close-2-forest-ride-before.mp4](205652-2026-12-21-plants-close-2-forest-ride-before.mp4) |
| 20:57:16 | [205716-where-to-ride-x11-before-blackforest-keys-globe.png](205716-where-to-ride-x11-before-blackforest-keys-globe.png) |
| 20:57:23 | [205723-where-to-ride-x11-before-blackforest-keys-pick.png](205723-where-to-ride-x11-before-blackforest-keys-pick.png) |
| 20:57:25 | [205725-2026-12-21-plants-close-2-forest-ride-after.jpg](205725-2026-12-21-plants-close-2-forest-ride-after.jpg) |
| 20:57:26 | [205726-where-to-ride-x11-before-blackforest-keys-ask.png](205726-where-to-ride-x11-before-blackforest-keys-ask.png) |
| 20:57:31 | [205731-where-to-ride-x11-before-blackforest-keys-after.png](205731-where-to-ride-x11-before-blackforest-keys-after.png) |
| 20:57:45 | [205745-2026-12-21-plants-close-2-forest-ride-after.mp4](205745-2026-12-21-plants-close-2-forest-ride-after.mp4) |
| 20:58:20 | [205820-plants-find-t12.jpg](205820-plants-find-t12.jpg) |
| 20:58:54 | [205854-plants-find-t16.jpg](205854-plants-find-t16.jpg) |
| 20:59:28 | [205928-plants-find-t20.jpg](205928-plants-find-t20.jpg) |
| 21:00:02 | [210002-plants-find-t24.jpg](210002-plants-find-t24.jpg) |
| 21:00:21 | [210021-where-to-ride-x11-after-andorra-mouse-globe.png](210021-where-to-ride-x11-after-andorra-mouse-globe.png) |
| 21:00:26 | [210026-where-to-ride-x11-after-andorra-mouse-pick.png](210026-where-to-ride-x11-after-andorra-mouse-pick.png) |
| 21:00:29 | [210029-where-to-ride-x11-after-andorra-mouse-ask.png](210029-where-to-ride-x11-after-andorra-mouse-ask.png) |
| 21:00:34 | [210034-where-to-ride-x11-after-andorra-mouse-after.png](210034-where-to-ride-x11-after-andorra-mouse-after.png) |
| 21:01:21 | [210121-ride-page-production-map-black-forest.png](210121-ride-page-production-map-black-forest.png) |
| 21:01:21 | [210121-ride-page-production-route-andorra-envalira.png](210121-ride-page-production-route-andorra-envalira.png) |
| 21:01:21 | [210121-ride-page-production-route-puerto-teide.png](210121-ride-page-production-route-puerto-teide.png) |
| 21:01:21 | [210121-ride-page-production-route-vaduz-malbun.png](210121-ride-page-production-route-vaduz-malbun.png) |
| 21:03:13 | [210313-where-to-ride-x11-after-blackforest-mouse-globe.png](210313-where-to-ride-x11-after-blackforest-mouse-globe.png) |
| 21:03:18 | [210318-where-to-ride-x11-after-blackforest-mouse-pick.png](210318-where-to-ride-x11-after-blackforest-mouse-pick.png) |
| 21:03:21 | [210321-where-to-ride-x11-after-blackforest-mouse-ask.png](210321-where-to-ride-x11-after-blackforest-mouse-ask.png) |
| 21:03:25 | [210325-where-to-ride-x11-after-blackforest-mouse-after.png](210325-where-to-ride-x11-after-blackforest-mouse-after.png) |
| 21:05:59 | [210559-where-to-ride-x11-after-blackforest-keys-globe.png](210559-where-to-ride-x11-after-blackforest-keys-globe.png) |
| 21:06:06 | [210606-where-to-ride-x11-after-blackforest-keys-pick.png](210606-where-to-ride-x11-after-blackforest-keys-pick.png) |
| 21:06:10 | [210610-where-to-ride-x11-after-blackforest-keys-ask.png](210610-where-to-ride-x11-after-blackforest-keys-ask.png) |
| 21:06:14 | [210614-where-to-ride-x11-after-blackforest-keys-after.png](210614-where-to-ride-x11-after-blackforest-keys-after.png) |
| 21:08:41 | [210841-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-basic.jpg](210841-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-basic.jpg) |
| 21:08:41 | [210841-conifer-crowns-v4-tree-pine-canary-a-basic.jpg](210841-conifer-crowns-v4-tree-pine-canary-a-basic.jpg) |
| 21:08:57 | [210857-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-close.jpg](210857-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-close.jpg) |
| 21:08:57 | [210857-conifer-crowns-v4-tree-pine-canary-a-close.jpg](210857-conifer-crowns-v4-tree-pine-canary-a-close.jpg) |
| 21:08:57 | [210857-conifer-crowns-v4-tree-pine-canary-a-pair.jpg](210857-conifer-crowns-v4-tree-pine-canary-a-pair.jpg) |
| 21:09:13 | [210913-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-winter.jpg](210913-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-winter.jpg) |
| 21:09:13 | [210913-conifer-crowns-v4-tree-pine-canary-a-winter.jpg](210913-conifer-crowns-v4-tree-pine-canary-a-winter.jpg) |
| 21:09:29 | [210929-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg](210929-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg) |
| 21:09:45 | [210945-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg](210945-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg) |
| 21:09:45 | [210945-conifer-crowns-v4-tree-spruce-conical-a-close.jpg](210945-conifer-crowns-v4-tree-spruce-conical-a-close.jpg) |
| 21:09:45 | [210945-conifer-crowns-v4-tree-spruce-conical-a-pair.jpg](210945-conifer-crowns-v4-tree-spruce-conical-a-pair.jpg) |
| 21:10:01 | [211001-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg](211001-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg) |
| 21:10:01 | [211001-conifer-crowns-v4-tree-spruce-conical-a-winter.jpg](211001-conifer-crowns-v4-tree-spruce-conical-a-winter.jpg) |
| 21:11:08 | [211108-where-to-ride-web-trace-andorra-mouse-globe.png](211108-where-to-ride-web-trace-andorra-mouse-globe.png) |
| 21:11:27 | [211127-where-to-ride-web-trace-andorra-mouse-pick.png](211127-where-to-ride-web-trace-andorra-mouse-pick.png) |
| 21:11:43 | [211143-where-to-ride-web-trace-andorra-mouse-ask.png](211143-where-to-ride-web-trace-andorra-mouse-ask.png) |
| 21:12:00 | [211200-where-to-ride-web-trace-andorra-mouse-after.png](211200-where-to-ride-web-trace-andorra-mouse-after.png) |
| 21:17:12 | [211712-road-heights-after-after-rider-side.jpg](211712-road-heights-after-after-rider-side.jpg) |
| 21:17:37 | [211737-road-heights-after-after-rider-side.mp4](211737-road-heights-after-after-rider-side.mp4) |
| 21:18:59 | [211859-road-heights-after-after-cars.jpg](211859-road-heights-after-after-cars.jpg) |
| 21:19:00 | [211900-2026-12-21-plants-close-2-pine-tenerife-before.jpg](211900-2026-12-21-plants-close-2-pine-tenerife-before.jpg) |
| 21:19:17 | [211917-road-heights-after-after-cars.mp4](211917-road-heights-after-after-cars.mp4) |
| 21:19:38 | [211938-2026-12-21-plants-close-2-pine-tenerife-after.jpg](211938-2026-12-21-plants-close-2-pine-tenerife-after.jpg) |
| 21:24:50 | [212450-road-heights-after-after-duo-ada.mp4](212450-road-heights-after-after-duo-ada.mp4) |
| 21:24:50 | [212450-road-heights-after-after-duo-bea.mp4](212450-road-heights-after-after-duo-bea.mp4) |
| 21:34:48 | [213448-regional-weather-2026-12-21-rain-light-before-rain-preset-x24500.jpg](213448-regional-weather-2026-12-21-rain-light-before-rain-preset-x24500.jpg) |
| 21:35:06 | [213506-regional-weather-2026-12-21-rain-light-before-overcast-preset-x24500.jpg](213506-regional-weather-2026-12-21-rain-light-before-overcast-preset-x24500.jpg) |
| 21:35:23 | [213523-regional-weather-2026-12-21-rain-light-before-fair-preset-x24500.jpg](213523-regional-weather-2026-12-21-rain-light-before-fair-preset-x24500.jpg) |
| 21:36:09 | [213609-conifer-crowns-tree-spruce-conical-a-basic-t1-new.jpg](213609-conifer-crowns-tree-spruce-conical-a-basic-t1-new.jpg) |
| 21:36:09 | [213609-conifer-crowns-tree-spruce-conical-b-basic-t1-new.jpg](213609-conifer-crowns-tree-spruce-conical-b-basic-t1-new.jpg) |
| 21:36:09 | [213609-conifer-crowns-tree-spruce-conical-c-basic-t1-new.jpg](213609-conifer-crowns-tree-spruce-conical-c-basic-t1-new.jpg) |
| 21:36:10 | [213610-road-heights-after-after-cars.jpg](213610-road-heights-after-after-cars.jpg) |
| 21:36:10 | [213610-road-heights-after-after-cars.mp4](213610-road-heights-after-after-cars.mp4) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-03.png](213610-road-heights-after-after-duo-ada-03.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-04.png](213610-road-heights-after-after-duo-ada-04.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-05.png](213610-road-heights-after-after-duo-ada-05.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-06.png](213610-road-heights-after-after-duo-ada-06.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-07.png](213610-road-heights-after-after-duo-ada-07.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-08.png](213610-road-heights-after-after-duo-ada-08.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-09.png](213610-road-heights-after-after-duo-ada-09.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-10.png](213610-road-heights-after-after-duo-ada-10.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-11.png](213610-road-heights-after-after-duo-ada-11.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-12.png](213610-road-heights-after-after-duo-ada-12.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-ada-13.png](213610-road-heights-after-after-duo-ada-13.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-03.png](213610-road-heights-after-after-duo-bea-03.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-04.png](213610-road-heights-after-after-duo-bea-04.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-05.png](213610-road-heights-after-after-duo-bea-05.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-06.png](213610-road-heights-after-after-duo-bea-06.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-07.png](213610-road-heights-after-after-duo-bea-07.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-08.png](213610-road-heights-after-after-duo-bea-08.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-09.png](213610-road-heights-after-after-duo-bea-09.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-10.png](213610-road-heights-after-after-duo-bea-10.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-11.png](213610-road-heights-after-after-duo-bea-11.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-12.png](213610-road-heights-after-after-duo-bea-12.png) |
| 21:36:10 | [213610-road-heights-after-after-duo-bea-13.png](213610-road-heights-after-after-duo-bea-13.png) |
| 21:36:10 | [213610-road-heights-after-after-rider-side.jpg](213610-road-heights-after-after-rider-side.jpg) |
| 21:36:10 | [213610-road-heights-after-after-rider-side.mp4](213610-road-heights-after-after-rider-side.mp4) |
| 21:36:10 | [213610-road-heights-before-before-cars.jpg](213610-road-heights-before-before-cars.jpg) |
| 21:36:10 | [213610-road-heights-before-before-cars.mp4](213610-road-heights-before-before-cars.mp4) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-03.png](213610-road-heights-before-before-duo-ada-03.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-04.png](213610-road-heights-before-before-duo-ada-04.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-05.png](213610-road-heights-before-before-duo-ada-05.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-06.png](213610-road-heights-before-before-duo-ada-06.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-07.png](213610-road-heights-before-before-duo-ada-07.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-08.png](213610-road-heights-before-before-duo-ada-08.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-09.png](213610-road-heights-before-before-duo-ada-09.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-10.png](213610-road-heights-before-before-duo-ada-10.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-11.png](213610-road-heights-before-before-duo-ada-11.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-12.png](213610-road-heights-before-before-duo-ada-12.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-13.png](213610-road-heights-before-before-duo-ada-13.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-14.png](213610-road-heights-before-before-duo-ada-14.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-15.png](213610-road-heights-before-before-duo-ada-15.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-16.png](213610-road-heights-before-before-duo-ada-16.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-17.png](213610-road-heights-before-before-duo-ada-17.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-18.png](213610-road-heights-before-before-duo-ada-18.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-19.png](213610-road-heights-before-before-duo-ada-19.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-20.png](213610-road-heights-before-before-duo-ada-20.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-21.png](213610-road-heights-before-before-duo-ada-21.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-22.png](213610-road-heights-before-before-duo-ada-22.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-23.png](213610-road-heights-before-before-duo-ada-23.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-ada-24.png](213610-road-heights-before-before-duo-ada-24.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-03.png](213610-road-heights-before-before-duo-bea-03.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-04.png](213610-road-heights-before-before-duo-bea-04.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-05.png](213610-road-heights-before-before-duo-bea-05.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-06.png](213610-road-heights-before-before-duo-bea-06.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-07.png](213610-road-heights-before-before-duo-bea-07.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-08.png](213610-road-heights-before-before-duo-bea-08.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-09.png](213610-road-heights-before-before-duo-bea-09.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-10.png](213610-road-heights-before-before-duo-bea-10.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-11.png](213610-road-heights-before-before-duo-bea-11.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-12.png](213610-road-heights-before-before-duo-bea-12.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-13.png](213610-road-heights-before-before-duo-bea-13.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-14.png](213610-road-heights-before-before-duo-bea-14.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-15.png](213610-road-heights-before-before-duo-bea-15.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-16.png](213610-road-heights-before-before-duo-bea-16.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-17.png](213610-road-heights-before-before-duo-bea-17.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-18.png](213610-road-heights-before-before-duo-bea-18.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-19.png](213610-road-heights-before-before-duo-bea-19.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-20.png](213610-road-heights-before-before-duo-bea-20.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-21.png](213610-road-heights-before-before-duo-bea-21.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-22.png](213610-road-heights-before-before-duo-bea-22.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-23.png](213610-road-heights-before-before-duo-bea-23.png) |
| 21:36:10 | [213610-road-heights-before-before-duo-bea-24.png](213610-road-heights-before-before-duo-bea-24.png) |
| 21:36:10 | [213610-road-heights-before-before-rider-side.jpg](213610-road-heights-before-before-rider-side.jpg) |
| 21:36:10 | [213610-road-heights-before-before-rider-side.mp4](213610-road-heights-before-before-rider-side.mp4) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-14.png](213611-road-heights-after-after-duo-ada-14.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-15.png](213611-road-heights-after-after-duo-ada-15.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-16.png](213611-road-heights-after-after-duo-ada-16.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-17.png](213611-road-heights-after-after-duo-ada-17.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-18.png](213611-road-heights-after-after-duo-ada-18.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-19.png](213611-road-heights-after-after-duo-ada-19.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-20.png](213611-road-heights-after-after-duo-ada-20.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-21.png](213611-road-heights-after-after-duo-ada-21.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-22.png](213611-road-heights-after-after-duo-ada-22.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-23.png](213611-road-heights-after-after-duo-ada-23.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-ada-24.png](213611-road-heights-after-after-duo-ada-24.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-14.png](213611-road-heights-after-after-duo-bea-14.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-15.png](213611-road-heights-after-after-duo-bea-15.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-16.png](213611-road-heights-after-after-duo-bea-16.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-17.png](213611-road-heights-after-after-duo-bea-17.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-18.png](213611-road-heights-after-after-duo-bea-18.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-19.png](213611-road-heights-after-after-duo-bea-19.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-20.png](213611-road-heights-after-after-duo-bea-20.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-21.png](213611-road-heights-after-after-duo-bea-21.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-22.png](213611-road-heights-after-after-duo-bea-22.png) |
| 21:36:11 | [213611-road-heights-after-after-duo-bea-23.png](213611-road-heights-after-after-duo-bea-23.png) |
| 21:36:11 | [213611-road-heights-still-before-5.5.jpg](213611-road-heights-still-before-5.5.jpg) |
| 21:36:12 | [213612-road-heights-compare-5.5.jpg](213612-road-heights-compare-5.5.jpg) |
| 21:36:12 | [213612-road-heights-still-after-5.5.jpg](213612-road-heights-still-after-5.5.jpg) |
| 21:36:13 | [213613-road-heights-still-before-7.5.jpg](213613-road-heights-still-before-7.5.jpg) |
| 21:36:14 | [213614-road-heights-compare-7.5.jpg](213614-road-heights-compare-7.5.jpg) |
| 21:36:14 | [213614-road-heights-still-after-7.5.jpg](213614-road-heights-still-after-7.5.jpg) |
| 21:36:18 | [213618-road-heights-compare-rider-side.mp4](213618-road-heights-compare-rider-side.mp4) |
| 21:40:25 | [214025-bf728d4b-dirty-shot-wayland-navi-h2-map.jpg](214025-bf728d4b-dirty-shot-wayland-navi-h2-map.jpg) |
| 21:40:46 | [214046-bf728d4b-dirty-shot-wayland-navi-h2-ride.jpg](214046-bf728d4b-dirty-shot-wayland-navi-h2-ride.jpg) |
| 21:41:05 | [214105-bf728d4b-dirty-shot-wayland-navi-h2-climb.jpg](214105-bf728d4b-dirty-shot-wayland-navi-h2-climb.jpg) |
| 21:41:25 | [214125-bf728d4b-dirty-shot-wayland-navi-h2-totals.jpg](214125-bf728d4b-dirty-shot-wayland-navi-h2-totals.jpg) |
| 21:41:45 | [214145-bf728d4b-dirty-shot-wayland-navi-h2-status.jpg](214145-bf728d4b-dirty-shot-wayland-navi-h2-status.jpg) |
| 21:42:09 | [214209-bf728d4b-dirty-shot-wayland-navi-h2-auto-climb.jpg](214209-bf728d4b-dirty-shot-wayland-navi-h2-auto-climb.jpg) |
| 21:42:30 | [214230-bf728d4b-dirty-shot-wayland-navi-h2-auto-crash.jpg](214230-bf728d4b-dirty-shot-wayland-navi-h2-auto-crash.jpg) |
| 21:42:50 | [214250-bf728d4b-dirty-shot-wayland-navi-h2-phone-map.jpg](214250-bf728d4b-dirty-shot-wayland-navi-h2-phone-map.jpg) |
| 21:43:12 | [214312-bf728d4b-dirty-shot-wayland-navi-h2-phone-ride.jpg](214312-bf728d4b-dirty-shot-wayland-navi-h2-phone-ride.jpg) |
| 21:43:32 | [214332-bf728d4b-dirty-shot-wayland-navi-h2-phone-status.jpg](214332-bf728d4b-dirty-shot-wayland-navi-h2-phone-status.jpg) |
| 21:49:35 | [214935-web-newkit-webgpu-web-newkit.jpg](214935-web-newkit-webgpu-web-newkit.jpg) |
| 21:49:35 | [214935-web-newkit-webgpu-web.jpg](214935-web-newkit-webgpu-web.jpg) |
| 21:50:12 | [215012-web-newkit-webgl2-web-webgl2-newkit.jpg](215012-web-newkit-webgl2-web-webgl2-newkit.jpg) |
| 21:50:12 | [215012-web-newkit-webgl2-web-webgl2.jpg](215012-web-newkit-webgl2-web-webgl2.jpg) |
| 21:59:48 | [215948-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-basic.jpg](215948-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-basic.jpg) |
| 22:00:05 | [220005-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-close.jpg](220005-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-close.jpg) |
| 22:00:05 | [220005-conifer-crowns-tree-pine-canary-a-close.jpg](220005-conifer-crowns-tree-pine-canary-a-close.jpg) |
| 22:00:06 | [220006-conifer-crowns-tree-pine-canary-a-pair.jpg](220006-conifer-crowns-tree-pine-canary-a-pair.jpg) |
| 22:00:22 | [220022-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-winter.jpg](220022-cf553dfb-dirty-shot-wayland-tree-pine-canary-a-winter.jpg) |
| 22:00:22 | [220022-conifer-crowns-tree-pine-canary-a-winter.jpg](220022-conifer-crowns-tree-pine-canary-a-winter.jpg) |
| 22:00:39 | [220039-cf553dfb-dirty-shot-wayland-tree-pine-canary-b-basic.jpg](220039-cf553dfb-dirty-shot-wayland-tree-pine-canary-b-basic.jpg) |
| 22:00:39 | [220039-conifer-crowns-tree-pine-canary-b-basic.jpg](220039-conifer-crowns-tree-pine-canary-b-basic.jpg) |
| 22:00:56 | [220056-cf553dfb-dirty-shot-wayland-tree-pine-canary-b-close.jpg](220056-cf553dfb-dirty-shot-wayland-tree-pine-canary-b-close.jpg) |
| 22:00:56 | [220056-conifer-crowns-tree-pine-canary-b-close.jpg](220056-conifer-crowns-tree-pine-canary-b-close.jpg) |
| 22:00:56 | [220056-conifer-crowns-tree-pine-canary-b-pair.jpg](220056-conifer-crowns-tree-pine-canary-b-pair.jpg) |
| 22:01:12 | [220112-cf553dfb-dirty-shot-wayland-tree-pine-canary-c-basic.jpg](220112-cf553dfb-dirty-shot-wayland-tree-pine-canary-c-basic.jpg) |
| 22:01:12 | [220112-conifer-crowns-tree-pine-canary-c-basic.jpg](220112-conifer-crowns-tree-pine-canary-c-basic.jpg) |
| 22:01:29 | [220129-cf553dfb-dirty-shot-wayland-tree-pine-canary-c-close.jpg](220129-cf553dfb-dirty-shot-wayland-tree-pine-canary-c-close.jpg) |
| 22:01:29 | [220129-conifer-crowns-tree-pine-canary-c-close.jpg](220129-conifer-crowns-tree-pine-canary-c-close.jpg) |
| 22:01:30 | [220130-conifer-crowns-tree-pine-canary-c-pair.jpg](220130-conifer-crowns-tree-pine-canary-c-pair.jpg) |
| 22:01:46 | [220146-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg](220146-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-basic.jpg) |
| 22:02:02 | [220202-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg](220202-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-close.jpg) |
| 22:02:02 | [220202-conifer-crowns-tree-spruce-conical-a-close.jpg](220202-conifer-crowns-tree-spruce-conical-a-close.jpg) |
| 22:02:03 | [220203-conifer-crowns-tree-spruce-conical-a-pair.jpg](220203-conifer-crowns-tree-spruce-conical-a-pair.jpg) |
| 22:02:19 | [220219-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg](220219-cf553dfb-dirty-shot-wayland-tree-spruce-conical-a-winter.jpg) |
| 22:02:19 | [220219-conifer-crowns-tree-spruce-conical-a-winter.jpg](220219-conifer-crowns-tree-spruce-conical-a-winter.jpg) |
| 22:02:35 | [220235-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-basic.jpg](220235-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-basic.jpg) |
| 22:02:51 | [220251-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-close.jpg](220251-cf553dfb-dirty-shot-wayland-tree-spruce-conical-b-close.jpg) |
| 22:02:51 | [220251-conifer-crowns-tree-spruce-conical-b-close.jpg](220251-conifer-crowns-tree-spruce-conical-b-close.jpg) |
| 22:02:51 | [220251-conifer-crowns-tree-spruce-conical-b-pair.jpg](220251-conifer-crowns-tree-spruce-conical-b-pair.jpg) |
| 22:03:08 | [220308-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-basic.jpg](220308-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-basic.jpg) |
| 22:03:23 | [220323-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-close.jpg](220323-cf553dfb-dirty-shot-wayland-tree-spruce-conical-c-close.jpg) |
| 22:03:24 | [220324-conifer-crowns-tree-spruce-conical-c-close.jpg](220324-conifer-crowns-tree-spruce-conical-c-close.jpg) |
| 22:03:24 | [220324-conifer-crowns-tree-spruce-conical-c-pair.jpg](220324-conifer-crowns-tree-spruce-conical-c-pair.jpg) |
| 22:08:06 | [220806-leela-OCW-road-height-bumps-road-heights-after-after-duo-ada.jpg](220806-leela-OCW-road-height-bumps-road-heights-after-after-duo-ada.jpg) |
| 22:08:06 | [220806-leela-OCW-road-height-bumps-road-heights-after-after-duo-bea.jpg](220806-leela-OCW-road-height-bumps-road-heights-after-after-duo-bea.jpg) |
| 23:20:12 | [232012-where-to-ride-web-live-blackforest-mouse-globe.png](232012-where-to-ride-web-live-blackforest-mouse-globe.png) |
| 23:20:12 | [232012-where-to-ride-web-live-blackforest-mouse-pick.png](232012-where-to-ride-web-live-blackforest-mouse-pick.png) |
| 23:20:14 | [232014-where-to-ride-web-live-blackforest-mouse-ask.png](232014-where-to-ride-web-live-blackforest-mouse-ask.png) |
| 23:20:15 | [232015-where-to-ride-web-live-blackforest-mouse-after.png](232015-where-to-ride-web-live-blackforest-mouse-after.png) |
| 23:21:06 | [232106-where-to-ride-web-live-blackforest-mouse-ride.png](232106-where-to-ride-web-live-blackforest-mouse-ride.png) |
| 23:21:11 | [232111-where-to-ride-web-live-blackforest-mouse-about.png](232111-where-to-ride-web-live-blackforest-mouse-about.png) |
| 23:21:38 | [232138-where-to-ride-web-live-andorra-mouse-globe.png](232138-where-to-ride-web-live-andorra-mouse-globe.png) |
| 23:21:45 | [232145-where-to-ride-web-live-andorra-mouse-pick.png](232145-where-to-ride-web-live-andorra-mouse-pick.png) |
| 23:21:47 | [232147-where-to-ride-web-live-andorra-mouse-ask.png](232147-where-to-ride-web-live-andorra-mouse-ask.png) |
| 23:21:48 | [232148-where-to-ride-web-live-andorra-mouse-after.png](232148-where-to-ride-web-live-andorra-mouse-after.png) |
| 23:22:11 | [232211-where-to-ride-web-live-andorra-mouse-ride.png](232211-where-to-ride-web-live-andorra-mouse-ride.png) |
| 23:22:12 | [232212-where-to-ride-web-live-andorra-mouse-about.png](232212-where-to-ride-web-live-andorra-mouse-about.png) |
| 23:22:39 | [232239-where-to-ride-web-live-blackforest-keys-globe.png](232239-where-to-ride-web-live-blackforest-keys-globe.png) |
| 23:22:41 | [232241-where-to-ride-web-live-blackforest-keys-pick.png](232241-where-to-ride-web-live-blackforest-keys-pick.png) |
| 23:22:42 | [232242-where-to-ride-web-live-blackforest-keys-ask.png](232242-where-to-ride-web-live-blackforest-keys-ask.png) |
| 23:22:43 | [232243-where-to-ride-web-live-blackforest-keys-after.png](232243-where-to-ride-web-live-blackforest-keys-after.png) |
| 23:23:25 | [232325-where-to-ride-web-live-blackforest-keys-ride.png](232325-where-to-ride-web-live-blackforest-keys-ride.png) |
| 23:23:30 | [232330-where-to-ride-web-live-blackforest-keys-about.png](232330-where-to-ride-web-live-blackforest-keys-about.png) |
| 23:23:57 | [232357-where-to-ride-web-live-blackforest-touch-globe.png](232357-where-to-ride-web-live-blackforest-touch-globe.png) |
| 23:24:04 | [232404-where-to-ride-web-live-blackforest-touch-pick.png](232404-where-to-ride-web-live-blackforest-touch-pick.png) |
| 23:24:31 | [232431-where-to-ride-web-live-blackforest-double-globe.png](232431-where-to-ride-web-live-blackforest-double-globe.png) |
| 23:24:32 | [232432-where-to-ride-web-live-blackforest-double-pick.png](232432-where-to-ride-web-live-blackforest-double-pick.png) |
| 23:24:44 | [232444-where-to-ride-web-live-blackforest-double-after.png](232444-where-to-ride-web-live-blackforest-double-after.png) |
| 23:25:12 | [232512-where-to-ride-web-new-blackforest-mouse-globe.png](232512-where-to-ride-web-new-blackforest-mouse-globe.png) |
| 23:25:13 | [232513-where-to-ride-web-new-blackforest-mouse-pick.png](232513-where-to-ride-web-new-blackforest-mouse-pick.png) |
| 23:25:15 | [232515-where-to-ride-web-new-blackforest-mouse-ask.png](232515-where-to-ride-web-new-blackforest-mouse-ask.png) |
| 23:25:17 | [232517-where-to-ride-web-new-blackforest-mouse-after.png](232517-where-to-ride-web-new-blackforest-mouse-after.png) |
| 23:26:24 | [232624-where-to-ride-web-new-blackforest-mouse-ride.png](232624-where-to-ride-web-new-blackforest-mouse-ride.png) |
| 23:26:31 | [232631-where-to-ride-web-new-blackforest-mouse-about.png](232631-where-to-ride-web-new-blackforest-mouse-about.png) |
| 23:26:57 | [232657-where-to-ride-web-new-andorra-mouse-globe.png](232657-where-to-ride-web-new-andorra-mouse-globe.png) |
| 23:26:58 | [232658-where-to-ride-web-new-andorra-mouse-pick.png](232658-where-to-ride-web-new-andorra-mouse-pick.png) |
| 23:27:00 | [232700-where-to-ride-web-new-andorra-mouse-ask.png](232700-where-to-ride-web-new-andorra-mouse-ask.png) |
| 23:27:03 | [232703-where-to-ride-web-new-andorra-mouse-after.png](232703-where-to-ride-web-new-andorra-mouse-after.png) |
| 23:27:26 | [232726-where-to-ride-web-new-andorra-mouse-ride.png](232726-where-to-ride-web-new-andorra-mouse-ride.png) |
| 23:27:27 | [232727-where-to-ride-web-new-andorra-mouse-about.png](232727-where-to-ride-web-new-andorra-mouse-about.png) |
| 23:27:54 | [232754-where-to-ride-web-new-blackforest-keys-globe.png](232754-where-to-ride-web-new-blackforest-keys-globe.png) |
| 23:27:55 | [232755-where-to-ride-web-new-blackforest-keys-ask.png](232755-where-to-ride-web-new-blackforest-keys-ask.png) |
| 23:27:55 | [232755-where-to-ride-web-new-blackforest-keys-pick.png](232755-where-to-ride-web-new-blackforest-keys-pick.png) |
| 23:27:57 | [232757-where-to-ride-web-new-blackforest-keys-after.png](232757-where-to-ride-web-new-blackforest-keys-after.png) |
| 23:28:40 | [232840-where-to-ride-web-new-blackforest-keys-ride.png](232840-where-to-ride-web-new-blackforest-keys-ride.png) |
| 23:28:47 | [232847-where-to-ride-web-new-blackforest-keys-about.png](232847-where-to-ride-web-new-blackforest-keys-about.png) |
| 23:29:13 | [232913-where-to-ride-web-new-blackforest-touch-globe.png](232913-where-to-ride-web-new-blackforest-touch-globe.png) |
| 23:29:14 | [232914-where-to-ride-web-new-blackforest-touch-pick.png](232914-where-to-ride-web-new-blackforest-touch-pick.png) |
| 23:29:21 | [232921-where-to-ride-web-new-blackforest-touch-ask.png](232921-where-to-ride-web-new-blackforest-touch-ask.png) |
| 23:29:31 | [232931-where-to-ride-web-new-blackforest-touch-after.png](232931-where-to-ride-web-new-blackforest-touch-after.png) |
| 23:29:57 | [232957-where-to-ride-web-new-blackforest-double-globe.png](232957-where-to-ride-web-new-blackforest-double-globe.png) |
| 23:29:58 | [232958-where-to-ride-web-new-blackforest-double-pick.png](232958-where-to-ride-web-new-blackforest-double-pick.png) |
| 23:29:59 | [232959-where-to-ride-web-new-blackforest-double-after.png](232959-where-to-ride-web-new-blackforest-double-after.png) |
| 23:30:28 | [233028-825844f8-shot-wayland-navi-h2-map.jpg](233028-825844f8-shot-wayland-navi-h2-map.jpg) |
| 23:30:42 | [233042-where-to-ride-web-new-blackforest-double-ride.png](233042-where-to-ride-web-new-blackforest-double-ride.png) |
| 23:30:47 | [233047-where-to-ride-web-new-blackforest-double-about.png](233047-where-to-ride-web-new-blackforest-double-about.png) |
| 23:32:37 | [233237-where-to-ride-x11-before-andorra-mouse-globe.png](233237-where-to-ride-x11-before-andorra-mouse-globe.png) |
| 23:32:42 | [233242-where-to-ride-x11-before-andorra-mouse-pick.png](233242-where-to-ride-x11-before-andorra-mouse-pick.png) |
| 23:32:47 | [233247-where-to-ride-x11-before-andorra-mouse-ask.png](233247-where-to-ride-x11-before-andorra-mouse-ask.png) |
| 23:32:51 | [233251-where-to-ride-x11-before-andorra-mouse-after.png](233251-where-to-ride-x11-before-andorra-mouse-after.png) |
| 23:35:26 | [233526-825844f8-shot-wayland-navi-h2-ride.jpg](233526-825844f8-shot-wayland-navi-h2-ride.jpg) |
| 23:36:09 | [233609-where-to-ride-x11-before-blackforest-mouse-globe.png](233609-where-to-ride-x11-before-blackforest-mouse-globe.png) |
| 23:36:14 | [233614-where-to-ride-x11-before-blackforest-mouse-pick.png](233614-where-to-ride-x11-before-blackforest-mouse-pick.png) |
| 23:36:19 | [233619-where-to-ride-x11-before-blackforest-mouse-ask.png](233619-where-to-ride-x11-before-blackforest-mouse-ask.png) |
| 23:36:23 | [233623-where-to-ride-x11-before-blackforest-mouse-after.png](233623-where-to-ride-x11-before-blackforest-mouse-after.png) |
| 23:39:31 | [233931-where-to-ride-x11-before-blackforest-keys-globe.png](233931-where-to-ride-x11-before-blackforest-keys-globe.png) |
| 23:39:38 | [233938-where-to-ride-x11-before-blackforest-keys-pick.png](233938-where-to-ride-x11-before-blackforest-keys-pick.png) |
| 23:39:41 | [233941-where-to-ride-x11-before-blackforest-keys-ask.png](233941-where-to-ride-x11-before-blackforest-keys-ask.png) |
| 23:39:46 | [233946-where-to-ride-x11-before-blackforest-keys-after.png](233946-where-to-ride-x11-before-blackforest-keys-after.png) |
| 23:40:43 | [234043-825844f8-shot-wayland-navi-h2-climb.jpg](234043-825844f8-shot-wayland-navi-h2-climb.jpg) |
| 23:42:55 | [234255-where-to-ride-x11-after-andorra-mouse-globe.png](234255-where-to-ride-x11-after-andorra-mouse-globe.png) |
| 23:43:00 | [234300-where-to-ride-x11-after-andorra-mouse-pick.png](234300-where-to-ride-x11-after-andorra-mouse-pick.png) |
| 23:43:05 | [234305-where-to-ride-x11-after-andorra-mouse-ask.png](234305-where-to-ride-x11-after-andorra-mouse-ask.png) |
| 23:43:10 | [234310-where-to-ride-x11-after-andorra-mouse-after.png](234310-where-to-ride-x11-after-andorra-mouse-after.png) |
| 23:43:38 | [234338-where-to-ride-x11-after-andorra-mouse-ride.png](234338-where-to-ride-x11-after-andorra-mouse-ride.png) |
| 23:44:43 | [234443-where-to-ride-x11-after-blackforest-mouse-globe.png](234443-where-to-ride-x11-after-blackforest-mouse-globe.png) |
| 23:44:48 | [234448-where-to-ride-x11-after-blackforest-mouse-pick.png](234448-where-to-ride-x11-after-blackforest-mouse-pick.png) |
| 23:44:53 | [234453-where-to-ride-x11-after-blackforest-mouse-ask.png](234453-where-to-ride-x11-after-blackforest-mouse-ask.png) |
| 23:44:57 | [234457-where-to-ride-x11-after-blackforest-mouse-after.png](234457-where-to-ride-x11-after-blackforest-mouse-after.png) |
| 23:45:32 | [234532-where-to-ride-x11-after-blackforest-mouse-ride.png](234532-where-to-ride-x11-after-blackforest-mouse-ride.png) |
| 23:46:46 | [234646-where-to-ride-x11-after-blackforest-keys-globe.png](234646-where-to-ride-x11-after-blackforest-keys-globe.png) |
| 23:46:49 | [234649-825844f8-shot-wayland-navi-h2-totals.jpg](234649-825844f8-shot-wayland-navi-h2-totals.jpg) |
| 23:46:54 | [234654-where-to-ride-x11-after-blackforest-keys-pick.png](234654-where-to-ride-x11-after-blackforest-keys-pick.png) |
| 23:46:57 | [234657-where-to-ride-x11-after-blackforest-keys-ask.png](234657-where-to-ride-x11-after-blackforest-keys-ask.png) |
| 23:47:02 | [234702-where-to-ride-x11-after-blackforest-keys-after.png](234702-where-to-ride-x11-after-blackforest-keys-after.png) |
| 23:47:20 | [234720-where-to-ride-x11-after-blackforest-keys-ride.png](234720-where-to-ride-x11-after-blackforest-keys-ride.png) |
| 23:50:51 | [235051-825844f8-shot-wayland-navi-h2-status.jpg](235051-825844f8-shot-wayland-navi-h2-status.jpg) |
| 23:51:25 | [235125-825844f8-shot-wayland-navi-h2-auto-climb.jpg](235125-825844f8-shot-wayland-navi-h2-auto-climb.jpg) |
| 23:51:58 | [235158-825844f8-shot-wayland-navi-h2-auto-crash.jpg](235158-825844f8-shot-wayland-navi-h2-auto-crash.jpg) |
| 23:52:32 | [235232-825844f8-shot-wayland-navi-h2-phone-map.jpg](235232-825844f8-shot-wayland-navi-h2-phone-map.jpg) |
| 23:53:06 | [235306-825844f8-shot-wayland-navi-h2-phone-ride.jpg](235306-825844f8-shot-wayland-navi-h2-phone-ride.jpg) |
| 23:53:25 | [235325-regional-weather-2026-12-21-rain-light-after-rain-preset-x24500.jpg](235325-regional-weather-2026-12-21-rain-light-after-rain-preset-x24500.jpg) |
| 23:53:41 | [235341-825844f8-shot-wayland-navi-h2-phone-status.jpg](235341-825844f8-shot-wayland-navi-h2-phone-status.jpg) |
| 23:53:43 | [235343-regional-weather-2026-12-21-rain-light-after-overcast-preset-x24500.jpg](235343-regional-weather-2026-12-21-rain-light-after-overcast-preset-x24500.jpg) |
| 23:54:01 | [235401-regional-weather-2026-12-21-rain-light-after-fair-preset-x24500.jpg](235401-regional-weather-2026-12-21-rain-light-after-fair-preset-x24500.jpg) |
| 23:54:20 | [235420-regional-weather-2026-12-21-rain-light-after-weather-blend-5-x24500.jpg](235420-regional-weather-2026-12-21-rain-light-after-weather-blend-5-x24500.jpg) |
| 23:54:47 | [235447-regional-weather-2026-12-21-rain-light-compare-rain-preset-x24500.jpg](235447-regional-weather-2026-12-21-rain-light-compare-rain-preset-x24500.jpg) |
| 23:54:48 | [235448-regional-weather-2026-12-21-rain-light-compare-overcast-preset-x24500.jpg](235448-regional-weather-2026-12-21-rain-light-compare-overcast-preset-x24500.jpg) |
| 23:54:49 | [235449-regional-weather-2026-12-21-rain-light-compare-fair-preset-x24500.jpg](235449-regional-weather-2026-12-21-rain-light-compare-fair-preset-x24500.jpg) |
| 23:54:49 | [235449-regional-weather-2026-12-21-rain-light-compare-weather-blend-5-x24500.jpg](235449-regional-weather-2026-12-21-rain-light-compare-weather-blend-5-x24500.jpg) |
