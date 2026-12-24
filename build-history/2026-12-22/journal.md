# OCW build diary – day 42, 2026-12-22

92 commits (32 merges), +10741 / −1307 lines, 2061 images, 108 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:16 | `1a7dedda` (merge) | Merge remote-tracking branch 'origin/main' into where-to-ride-live-maps |
| 00:16 | `d1878667` | Spec: Tenerife counts and the Calle Valois hump (road heights) |
| 01:23 | `2365b438` | Render counters: triangles and draws per pass in every perf run |
| 01:24 | `f102223d` | Where to ride: clippy |
| 01:43 | `4e33456f` | Perf recorder: count each changed image and mesh once per frame, like Bevy's extraction |
| 01:47 | `1b4f9d38` | The reach of a dip counts the upper road's cap at the dip, not its class grade |
| 02:06 | `0a2b4437` | README: the latest release is v0.2.16 |
| 02:18 | `62b4f535` | HUD H2: the navi's five screens (Map, Ride, Climb, Totals, Status), N cycles them, automatic switching |
| 03:07 | `1625e19a` | Fixed: parked cars stand with all four wheels on the drawn ground, and only where a car would be parked |
| 03:54 | `34cb177f` | Perf recorder test: build the image with its data (clippy field_reassign_with_default) |
| 04:17 | `3f7a73a3` (merge) | Merge newkit-downtube-lettering (merge queue, batch 28) |
| 04:17 | `40b173e4` | Spec: next rows in queue order (merge queue, batch 28) |
| 05:13 | `c6749dd2` | Spec: version numbers at landing (11.40) |
| 07:03 | `73dfa4f7` | Merge check: a merge's landing spec lint keeps the merge slot |
| 10:59 | `7c6320c7` | E4e: spec – four regions on one earth, checked and ridden, publishing prepared (v-next) |
| 11:04 | `a815c853` | E4e: a shared browser ride whose first route runs beyond the roads read rides the server's course |
| 11:31 | `caeaa40a` (merge) | Merge road-height-bumps (merge queue, batch 29) |
| 11:31 | `1d9bc3bf` (merge) | Merge hud-h2-navi-screens (merge queue, batch 29) |
| 11:31 | `522be3f1` (merge) | Merge perf-upload-dedup (merge queue, batch 29) |
| 11:31 | `3ac7f2a3` (merge) | Merge regional-weather-2 (merge queue, batch 29) |
| 11:31 | `4302bdc3` (merge) | Merge render-counters (merge queue, batch 29) |
| 11:31 | `2454d0bd` (merge) | Merge merge-check-landing-slot (merge queue, batch 29) |
| 11:31 | `69d2e034` | Spec: next rows in queue order (merge queue, batch 29) |
| 12:09 | `c85e3013` | Spec: version numbers at landing (11.45, 11.44, 11.43, 11.42, 11.41) |
| 12:31 | `75f9a674` | E4e: spec – browser rides, the far-view rule and the shared squares as measured (v-next) |
| 12:48 | `820bc5d9` | Spec: the counts of the trial builds; the Black Forest trial config and shot lists |
| 12:48 | `247753d7` (merge) | Merge origin/main into paths-under-roads |
| 14:22 | `9caebe6d` | Where to ride: the pressed-row test's window is a real one (its event never ended) |
| 14:22 | `93415081` (merge) | Merge remote-tracking branch 'origin/main' into where-to-ride-live-maps |
| 14:23 | `ca70f871` | Where to ride: the live-map shots get their own script name |
| 14:24 | `15ec50b4` | Close plants in main's render counters; test-perf --close off/on; the spec without the forest stress test (T2) |
| 14:24 | `d9dec0fe` | Close plant folder: the name rule's comment back at its function |
| 14:29 | `b73e8a63` | The trial configs stay out of the branch (only regions have one) |
| 15:07 | `4a65519b` | remote.sh: no incremental data in the fixed checkouts on Windows either |
| 15:09 | `290d52a1` (merge) | Merge e4e-four-regions (merge queue, batch 30) |
| 15:09 | `b9ba755d` | Spec: next rows in queue order (merge queue, batch 30) |
| 15:22 | `1a8dcb6f` | Janitor: the size cap covers OCW-HEAD and works on Windows |
| 15:34 | `fe15dbf8` | test-remote.sh: three outdated expectations (thresholds, fd 9 line, nice under a niced run) |
| 15:44 | `0bd4ca5b` | Janitor tests: OCW-HEAD's target/ may go, the checkout never |
| 15:49 | `b2726313` | Spec: version numbers at landing (11.46) |
| 15:50 | `a356c3f8` | Desktop tests: wait for the streaming, not for the clock |
| 15:56 | `56bc7a68` | Windows catch-up: --no-fail-fast; the earth follower's test compares paths |
| 16:07 | `3f885c6c` | HUD H3: the navi's screens and their fields are the rider's choice |
| 16:08 | `d0ced8e5` | Navi settings pictures: the shot list opens the pages through the menu, a simulated heart-rate strap; tab completion lists the new commands |
| 16:53 | `504e78cb` (merge) | Merge remote-tracking branch 'origin/main' into hud-h3-navi-settings |
| 16:53 | `02e52335` | Navi settings pictures: the usual Liechtenstein site in the example |
| 17:04 | `efc87099` (merge) | Merge windows-head-no-incremental (merge queue, batch 31) |
| 17:04 | `00eadb7e` | Spec: next rows in queue order (merge queue, batch 31) |
| 17:21 | `53fa4d6e` | Spec: version numbers at landing (11.47) |
| 17:22 | `63bf1700` (merge) | Merge plants-close-trees (merge queue, batch 32) |
| 17:22 | `c1c3d297` | Spec: next rows in queue order (merge queue, batch 32) |
| 17:25 | `7c081c1e` | Janitor: loose checkouts (remote.sh folders under other names) lose their target/ after 24 h idle |
| 17:44 | `34211260` (merge) | Merge origin/main into janitor-loose-checkouts |
| 17:44 | `508a299a` | Spec: drop the duplicate next row of 11.47 left by the merge |
| 17:46 | `1f1a2c3f` | Where to ride: live list from the map server, a pick is where the ride starts |
| 18:28 | `b43bd29c` | Spec: version numbers at landing (11.50, 11.49, 11.48) |
| 18:31 | `735a89d3` | No new build jobs on a machine whose disk is nearly full |
| 18:31 | `95a8dcaa` (merge) | Merge remote-tracking branch 'origin/main' into pick-machine-free-disk |
| 18:41 | `90adbb8e` (merge) | Merge paths-under-roads (merge queue, batch 33) |
| 18:41 | `ad64a7ee` (merge) | Merge flaky-stream-tests (merge queue, batch 33) |
| 18:41 | `4c68080b` (merge) | Merge janitor-loose-checkouts (merge queue, batch 33) |
| 18:41 | `0b972f7b` | Spec: next rows in queue order (merge queue, batch 33) |
| 18:52 | `0900edb0` | A replaced tile stays drawn until the new one has its plants: no frame without trees or ground detail at a date or season change |
| 18:52 | `7839130c` (merge) | Merge main (b43bd29c, spec 11.50) into where-to-ride-live-maps |
| 19:03 | `d2f431ee` | The navi's settings: a shorter heart-rate label, the note says a tap opens the values; the phone pictures tap the labels |
| 19:28 | `92b28c1c` | Spec: version numbers at landing (11.53, 11.52, 11.51) |
| 20:01 | `92a8857e` | Spec: the navi's room on an upright phone, as found |
| 20:08 | `c62d7de9` (merge) | Merge remote-tracking branch 'origin/main' into hud-h3-navi-settings |
| 20:33 | `5b0f472c` | Net: a ride goes on at once after a network drop (spec 6.2) |
| 20:33 | `5f7b3e30` | Tests: no tight wall-clock limits on busy machines |
| 20:56 | `c331ed4e` | Spec: the tile handover's measured flashes |
| 20:56 | `c4a41a00` (merge) | Merge main into plants-one-frame-gap |
| 20:56 | `61c84cfa` | Spec: the one open far-ground frame |
| 21:13 | `81f28d16` | world_list test: the earth region's new fields (E4e) |
| 21:13 | `e6780d06` (merge) | Merge remote-tracking branch 'origin/main' into where-to-ride-merge |
| 21:28 | `c15475a9` (merge) | Merge plants-one-frame-gap (merge queue, batch 34) |
| 21:28 | `280a7fb7` (merge) | Merge hud-h3-navi-settings (merge queue, batch 34) |
| 21:28 | `6b359720` | Spec: next rows in queue order (merge queue, batch 34) |
| 22:42 | `0f867fb8` | Spec: version numbers at landing (11.55, 11.54) |
| 22:44 | `d0c563b6` | Parked cars: the before / after shot list with places where cars hung |
| 23:14 | `70bc2d2f` | VR pictures without a headset: --vr-sim-eye sets the simulated eyes' pixels, the screenshot is the left eye; vr look-down leans in |
| 23:15 | `27ba1f45` | Grid world pictures: riders on a gravel, a mountain and a time-trial bike; the VR bike computer's before list |
| 23:18 | `43025a59` (merge) | Merge remote-tracking branch 'origin/main' into build-machine-paris |
| 23:19 | `153bb150` | paris: a fourth Linux build machine, without a GPU and with 16 GB |
| 23:21 | `5ed50dbc` (merge) | Merge remote-tracking branch 'origin/main' into merge-queue-gc-after |
| 23:22 | `76ff316e` (merge) | Merge main (parked cars' stand and the driving cars' road heights kept together) |
| 23:22 | `1955b42e` | Merge queue: the clean-up after a landing runs detached |
| 23:26 | `de8f1618` (merge) | Merge pick-machine-free-disk (merge queue, batch 35) |
| 23:26 | `ffd81c88` (merge) | Merge where-to-ride-live-maps (merge queue, batch 35) |
| 23:26 | `0c31437a` | Spec: next rows in queue order (merge queue, batch 35) |
| 23:29 | `ecc899ea` (merge) | Merge main (spec 11.55) into parked-cars-stand |
| 23:30 | `a87a9a8d` (merge) | Merge parked-merge (parked cars' stand on main 11.55) into traffic-lean-grid |

## Builds and build servers

505 build/test runs on the build machines, 477.6 h in total, 72 failed; 1427 server samples; cargo compiled 164658 crates in 101.9 h, 294.8 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 14 | 8.1 | 2.0 | 380 | 0.0 | 6 | 99% |
| leela | 188 | 118.9 | 24.1 | 47340 | 58.6 | 30 | 100% |
| macos | 114 | 24.3 | 10.3 | 21188 | 6.7 | 16 | 98% |
| marge | 108 | 196.8 | 19.0 | 45056 | 160.6 | 6 | 100% |
| ocw-ibg-build | 80 | 128.5 | 45.5 | 48714 | 68.9 | 14 | 100% |
| paris | 1 | 1.1 | 1.0 | 1980 | 0.0 | 0 | 80% |

Failed runs:

- 00:15 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001545-leela-10118.log`)
- 00:16 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001616-leela-12516.log`)
- 00:16 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001618-leela-13468.log`)
- 00:16 leela: `ls -d ~/ocw-two-pass/blackforest-north-cb-20261220/grid >/dev/null && scripts/fo` (exit 1, log `build-log/001621-leela-13943.log`)
- 00:16 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001641-leela-17161.log`)
- 00:16 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001611-leela-11483.log`)
- 00:16 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/001629-leela-15005.log`)
- 00:16 macos: `cargo test -p ocw-render --lib -- damage navi hud` (exit 101, log `build-log/001616-macos-12316.log`)
- 00:34 macos: `cargo test -p ocw-render --lib -- damage navi hud` (exit 101, log `build-log/003457-macos-102479.log`)
- 00:16 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/001629-marge-15003.log`)
- 01:23 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/012321-leela-233016.log`)
- 02:22 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/022252-leela-362611.log`)
- 01:43 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/014345-ocw-ibg-build-316791.log`)
- 02:16 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/021614-ocw-ibg-build-354487.log`)
- 05:09 leela: `cargo build --release -p ocw-desktop 2>&1 | grep -E "^(warning|error)|Finished" ` (exit 1, log `build-log/050931-leela-674747.log`)
- 05:38 leela: `python3 scripts/test_look_diff.py 2>&1 | tail -4; T=test-output/look/trial; rm -` (exit 1, log `build-log/053808-leela-772036.log`)
- 05:46 leela: `python3 scripts/test_look_diff.py 2>&1 | tail -2; T=test-output/look/trial2; rm ` (exit 1, log `build-log/054627-leela-781960.log`)
- 08:35 macos: `cargo clippy -p ocw-world -p ocw-server -p ocw-client -p ocw-render --all-target` (exit 101, log `build-log/083547-macos-1158062.log`)
- 06:52 ocw-ibg-build: `for x in teno:28.255,-16.865,28.290,-16.825 valois:28.400,-16.565,28.430,-16.530` (exit 143, log `build-log/065208-ocw-ibg-build-920697.log`)
- 12:15 macos: `cargo clippy -p ocw-worldgen -p world-builder --all-targets -- -D warnings && ca` (exit 101, log `build-log/121529-macos-1663162.log`)
- 12:32 macos: `cargo clippy -p ocw-worldgen --all-targets -- -D warnings; cargo test -p ocw-wor` (exit 101, log `build-log/123211-macos-1808103.log`)
- 12:33 macos: `cargo test -p ocw-worldgen --lib -- gradient_check` (exit 101, log `build-log/123327-macos-1811528.log`)
- 12:08 leela: `cargo fmt --all && cargo clippy -p ocw-render --all-targets -- -D warnings; carg` (exit 129, log `build-log/120844-leela-1652317.log`)
- 12:32 leela: `OCW_COLOUR_MACHINE=leela python3 scripts/colour_grade.py render --out test-outpu` (exit 1, log `build-log/123223-leela-1809311.log`)
- 12:58 leela: `set -u W=$HOME/src/OCW/data/tenerife T=target/c1b; rm -rf $T; mkdir -p $T test-o` (exit 1, log `build-log/125808-leela-1973701.log`)
- 12:48 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/124855-leela-1901529.log`)
- 12:47 marge: `make web-preview && make web-preview-xr && make workshop-web-preview && make web` (exit 2, log `build-log/124741-marge-1899162.log`)
- 14:24 macos: `cargo fmt --all --check && python3 scripts/spec_version.py lint SPECIFICATION.md` (exit 1, log `build-log/142445-macos-2396132.log`)
- 12:47 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/124720-Win11Builder-1898235.log`)
- 15:25 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/152526-Win11Builder-2541463.log`)
- 15:49 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/154953-Win11Builder-2573497.log`)
- 15:33 leela: `OCW_COLOUR_MACHINE=leela python3 scripts/colour_grade.py render --out test-outpu` (exit 1, log `build-log/153335-leela-2553977.log`)
- 15:50 Win11Builder: `$ErrorActionPreference='Stop'; $d='target\rel-0216-win'; New-Item -ItemType Dire` (exit 1, log `build-log/155036-Win11Builder-2574655.log`)
- 16:11 Win11Builder: `$ProgressPreference='SilentlyContinue'; Set-ExecutionPolicy -Scope Process Bypas` (exit 1, log `build-log/161156-Win11Builder-2652491.log`)
- 14:32 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/143220-ocw-ibg-build-2407604.log`)
- 15:22 marge: `make web-xr && scripts/test-web-xr.py --out test-output/web-xr-grid --query "wor` (exit 1, log `build-log/152257-marge-2505548.log`)
- 16:24 marge: `ls target/web-preview-xr | head -20 && scripts/test-web-xr.py --dir target/web-p` (exit 1, log `build-log/162446-marge-2686434.log`)
- 15:56 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/155610-leela-2587290.log`)
- 16:04 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/160436-leela-2600398.log`)
- 16:04 leela: `OCW_COLOUR_MACHINE=leela python3 scripts/colour_grade.py render --out test-outpu` (exit 1, log `build-log/160442-leela-2600767.log`)
- 16:08 leela: `bash scripts/navi-h3-pics.sh --before` (exit 1, log `build-log/160812-leela-2604643.log`)
- 16:08 leela: `bash scripts/navi-h3-pics.sh` (exit 1, log `build-log/160822-leela-2604986.log`)
- 16:20 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/162024-leela-2681481.log`)
- 16:36 leela: `cp -n target/release/ocw-desktop target/ocw-before; ls -la target/ocw-before; ti` (exit 1, log `build-log/163637-leela-2699550.log`)
- 16:51 leela: `OCW_COLOUR_MACHINE=leela python3 scripts/colour_grade.py render --out test-outpu` (exit 1, log `build-log/165100-leela-2713941.log`)
- 16:00 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/160017-leela-2592719.log`)
- 15:02 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/150241-ocw-ibg-build-2442746.log`)
- 16:51 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/165124-ocw-ibg-build-2715878.log`)
- 15:56 Win11Builder: `$env:CARGO_INCREMENTAL="0"; cargo test --workspace --no-fail-fast` (exit 101, log `build-log/155619-Win11Builder-2587731.log`)
- 18:27 macos: `cargo fmt --all --check; cargo test -p ocw-render --lib -- wet:: shader_ready lo` (exit 101, log `build-log/182744-macos-2991710.log`)
- 18:41 macos: `cargo test -p ocw-render --lib -- wet:: shader_ready lod_blend::tests::wesl road` (exit 101, log `build-log/184134-macos-3072301.log`)
- 18:53 marge: `make web && scripts/wet-road-web-shots.py` (exit 1, log `build-log/185326-marge-3094792.log`)
- 20:05 macos: `cargo clippy -p ocw-server --all-targets -- -D warnings && cargo test -p ocw-ser` (exit 101, log `build-log/200515-macos-3313697.log`)
- 16:53 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/165306-ocw-ibg-build-2719335.log`)
- 20:06 macos: `sh o12a-mac.sh` (exit 1, log `build-log/200656-macos-3315420.log`)
- 18:52 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/185256-leela-3093316.log`)
- 18:53 leela: `set -x A=$PWD/target/l10a/base; B=$PWD/target/l10a/after2 cargo build --release ` (exit 1, log `build-log/185311-leela-3094191.log`)
- 20:27 macos: `set -e cargo clippy -p ocw-server -p ocw-client -p ocw-bot -p ocw-voice --all-ta` (exit 101, log `build-log/202740-macos-3410617.log`)
- 20:30 macos: `set -e cargo clippy -p ocw-server -p ocw-client -p ocw-bot -p ocw-voice --all-ta` (exit 101, log `build-log/203014-macos-3438816.log`)
- 20:02 ocw-ibg-build: `sh o12a-base.sh` (exit 101, log `build-log/200205-ocw-ibg-build-3308719.log`)
- 18:52 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/185256-ocw-ibg-build-3093317.log`)
- 21:28 marge: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/212822-marge-3747484.log`)
- 22:55 ocw-ibg-build: `set -e; export S=/srv/build/ocw-two-pass/steps2 D=/srv/build/ocw-two-pass/data/t` (exit 1, log `build-log/225525-ocw-ibg-build-3929290.log`)
- 22:58 macos: `cargo clippy -p ocw-worldgen -p world-builder --all-targets -- -D warnings 2>&1 ` (exit 2, log `build-log/225806-macos-3932675.log`)
- 22:38 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/223835-ocw-ibg-build-3906902.log`)
- 23:26 macos: `cargo clippy -p ocw-xr -p ocw-render --all-targets -- -D warnings && cargo test ` (exit 101, log `build-log/232635-macos-4169134.log`)
- 23:08 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/230847-ocw-ibg-build-4011294.log`)
- 23:15 leela: `cargo build --release -p ocw-desktop && mkdir -p ~/h4 && cp $(cargo metadata --f` (exit 1, log `build-log/231523-leela-4049158.log`)
- 23:33 leela: `source ~/.cargo/env; cargo test -p ocw-world 2>&1 | tail -25; cargo run --releas` (exit 101, log `build-log/233354-leela-4182473.log`)
- 23:31 macos: `r=0; cargo clippy -p ocw-xr -p ocw-render -p ocw-ui -p ocw-desktop -p ocw-web --` (exit 1, log `build-log/233116-macos-4177549.log`)
- 23:29 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/232956-ocw-ibg-build-4173490.log`)
- 23:38 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/233854-ocw-ibg-build-69802.log`)

Longest runs:

- 429 min on leela: `source ~/.cargo/env; cargo build --release -p ocw-desktop 2>&1 | tail -1 && pyth`
- 409 min on marge: `source ~/.cargo/env; cargo build --release -p ocw-desktop 2>&1 | tail -3 && pyth`
- 308 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( python3 tools/build-dashboard/spec_questions.py l`
- 278 min on leela: `export OCW_AUDIO=off; cargo build --release -p ocw-desktop -q && for size in 128`
- 275 min on marge: `OCW_SHOTS_OUT=test-output/grid-worlds/put-andorra-before scripts/grid-world-shot`

## Token usage

941.0 M tokens in 3,831 model messages (output 3.3 M, cache reads 863.8 M, cache writes 73.9 M, uncached input 9 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 487.2 M | 1.9 M | 2,068 |
| Worlds & terrain | 176.6 M | 415 k | 791 |
| Build, release & infra | 84.3 M | 190 k | 231 |
| UI & menus | 58.6 M | 349 k | 236 |
| Planning & spec | 56.2 M | 178 k | 203 |
| Materials & look | 36.0 M | 59 k | 95 |
| Art project | 22.5 M | 63 k | 130 |
| Riders & bikes | 15.3 M | 80 k | 63 |
| Sky, time & weather | 4.2 M | 5 k | 14 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Tenerife road humps: surface solve | Worlds & terrain | 132.8 M | 311 k |
| agent: Realism T3: look-regression suite | Other | 65.0 M | 153 k |
| coordination: whats the idea behind the permanent folder (on windows)? | Build, release & infra | 53.2 M | 61 k |
| agent: Realism: world-switch memory leak | Worlds & terrain | 38.5 M | 94 k |
| agent: Realism O3: simpler distant roads | Other | 36.5 M | 157 k |
| agent: Realism O16: photographer stall | Other | 28.2 M | 89 k |
| agent: Realism O1: stutter in towns | Other | 26.6 M | 109 k |
| agent: HUD H3: navi screen settings | UI & menus | 24.1 M | 131 k |
| coordination | Art project | 22.5 M | 63 k |
| agent: Realism C1a: colour reference test | Other | 20.9 M | 121 k |
| agent: Roll out 0.2.16 to production | Other | 20.8 M | 57 k |
| agent: Faster recovery after a network drop | Other | 20.4 M | 103 k |
| agent: Realism L10a: wet roads turn white | Other | 18.9 M | 84 k |
| coordination: How can I add additional compute power for you to run Claude agents? Would an SS… | Other | 18.7 M | 15 k |
| agent: Road heights: the steps that are left | Other | 18.7 M | 98 k |
| agent: Realism P11: climb gradient check | Other | 18.4 M | 122 k |
| agent: Paths dip under roads rule | Other | 17.5 M | 33 k |
| agent: Plants vanish for one frame | Planning & spec | 17.4 M | 83 k |
| agent: Parked cars stand on all wheels | Materials & look | 17.0 M | 32 k |
| agent: Global illumination GI0 and GI1 | Other | 16.6 M | 208 k |
| coordination: lets do it without the graphic passthrough atm | Materials & look | 16.1 M | 19 k |
| agent: Realism C1b: HDR capture | UI & menus | 15.4 M | 79 k |
| agent: Day video 2026-12-21 | Other | 13.9 M | 41 k |
| coordination: [Image: original 2700x505, displayed at 2576x482. Multiply coordinates by 1.05 t… | Other | 13.8 M | 19 k |
| coordination: [Image: original 1920x2160, displayed at 1817x2044. Multiply coordinates by 1.06… | Other | 13.7 M | 28 k |
| coordination: plan for global illumination | Planning & spec | 13.1 M | 25 k |
| agent: E4e: four regions as one earth | Other | 13.0 M | 32 k |
| agent: HUD H4: VR bike computer | UI & menus | 12.6 M | 126 k |
| agent: Six new pictures for colour grading | Other | 12.6 M | 66 k |
| agent: Where to ride: pick start, live map list | Other | 12.3 M | 16 k |
| agent: Road traffic on streamed maps | Other | 11.8 M | 144 k |
| agent: Realism O12a: server with many riders | Riders & bikes | 9.7 M | 73 k |
| agent: Release 0.2.16: build and publish | Build, release & infra | 9.5 M | 18 k |
| agent: Trees for main without the stress test | Other | 8.4 M | 32 k |
| agent: Realism T4b: tick and view benches | Other | 8.0 M | 51 k |
| agent: Plants T2: close level in renderer | Planning & spec | 7.7 M | 15 k |
| coordination: i added a new build machine: paris, check and make yourself at home | Build, release & infra | 7.3 M | 10 k |
| agent: Phone: slim navi bar at junctions | Other | 7.1 M | 66 k |
| agent: Janitor: loose build folders | Build, release & infra | 6.7 M | 50 k |
| coordination: 2. Underpass or level crossing? we simply cannot know if its a mistake or not. s… | Other | 6.2 M | 4 k |

## CO2 footprint (estimate)

**≈ 32 kg CO2e (6.8–160)** – about as much as 398 bananas. 84 kWh (26–355). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 74 | 29 | 5.2–153 |
| Build machines and coordinator | 9.6 | 3.3 | 1.6–6.9 |
| **Total** | 84 | 32 | 6.8–160 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 7.3 busy | 0.95 | 0.33 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 23.7 busy | 1.8 | 0.61 |
| macos | 13.9 busy | 0.42 | 0.14 |
| marge | 22.1 busy | 3.3 | 1.1 |
| ocw-ibg-build | 24.6 busy | 2.5 | 0.85 |
| paris | 1.1 busy | 0.11 | 0.037 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 16 (3.2–83) |
| Worlds & terrain | 3.7 (0.45–24) |
| UI & menus | 2.5 (0.55–11) |
| Build, release & infra | 1.9 (0.25–12) |
| Planning & spec | 1.8 (0.34–9.3) |
| Materials & look | 1.1 (0.20–5.8) |
| Riders & bikes | 0.67 (0.15–3.1) |
| Art project | 0.50 (0.064–3.1) |
| Sky, time & weather | 0.26 (0.067–1.1) |

## Prompts

26 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:13 | continue |
| 00:14 | add to the realism-plan also to look for optimizations in the code. |
| 00:16 | this was the prompt for the realism plan: planning: make the graphics photorealistic and physics realistic. pay attention to the lighting an |
| 00:18 | is this cpu better then marge or leela? 16 x AMD Ryzen 7 5700G |
| 00:47 | stop putting stuff in the home of ocw-build, everything has to go there to /srv:  user@ocw-build:~$ ls ocw-height-probe  ocw-two-pass  user@ |
| 00:51 | write a short teaser about OCW |
| 01:21 | Questions for you. "As proposed" works for all of them:  #	Question	Proposal Q1	Take the forest test's frame counters into main?	Yes, also t |
| 01:22 | start working on the optimization plan but in a seperate branch |
| 01:23 | q7 c |
| 15:21 | May I delete the compiler cache folder B:\src\OCW-HEAD\target\debug\incremental (98 GB) on the Windows build machine Win11Builder? yes   Mar |
| 15:21 | why isnt the cleanup on windows done by the janitor? |
| 15:24 | whats the realistic plan doing? |
| 15:25 | whats the idea behind the permanent folder (on windows)? |
| 18:50 | plan for global illumination |
| 20:03 | question 1.-3. from the global illumination plan: accept proposal. 4. elaborate |
| 21:12 | q4: also add the moonlight |
| 21:14 | How can I add additional compute power for you to run Claude agents? Would an SSH connection to another container be okay? Or a VM? And is S |
| 23:08 | i added a new build machine: paris, check and make yourself at home |
| 23:13 | hot to passthrough /dev/dri? |
| 23:14 | lets do it without the graphic passthrough atm |
| 23:25 | 1. Should steep ramps feel steeper? (Q14) What it's about: the height data is a bit bumpy, so the game smooths every road. Otherwise your tr |
| 23:29 | 2. Underpass or level crossing? we simply cannot know if its a mistake or not. so chances are good, that we will do some cases right, and ot |
| 23:30 | 3. Navigation on a phone held upright: b |
| 23:33 | when is a good time to restart paris? i want to move the disk to a faster nvme |
| 23:38 | i am having issues stopping the container |
| 23:44 | paris is booting up |

## Features

16 spec versions added, 0 landed by a merge; 0 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 11.40 | The "newk it" bike's down tube word is whole again everywhere in a world, its hubs are en… | 05:13 `c6749dd2` | – |
| 11.41 | Fixed: riders and cars stand on the road that is drawn | 12:09 `c85e3013` | – |
| 11.42 | The navi has five bike-computer screens cycled with N | 12:09 `c85e3013` | – |
| 11.43 | Weather by region, follow-up | 12:09 `c85e3013` | – |
| 11.44 | Render counters in main | 12:09 `c85e3013` | – |
| 11.45 | A merge's landing check keeps the merge slot | 12:09 `c85e3013` | – |
| 11.46 | The four regions are one signed earth, checked and ridden, ready for the test server | 15:49 `b2726313` | – |
| 11.47 | Build disks stay free on Windows too | 17:21 `53fa4d6e` | – |
| 11.48 | Detailed close plant models from the TreeGen Studio generator, in our low-poly look | 18:28 `b43bd29c` | – |
| 11.49 | The detailed close plant models are drawn near the camera on the desktop | 18:28 `b43bd29c` | – |
| 11.50 | Close Norway spruces get a real conifer crown | 18:28 `b43bd29c` | – |
| 11.51 | Where a path and a road cross without a junction in OSM, the smaller way passes underneat… | 19:28 `92b28c1c` | – |
| 11.52 | The daily Windows run reports every failure at once, and three tests no longer depend on… | 19:28 `92b28c1c` | – |
| 11.53 | The janitor also clears build folders remote.sh made under other names | 19:28 `92b28c1c` | – |
| 11.54 | Fixed: the trees, tufts and stones around the rider no longer vanish for a frame when the… | 22:42 `0f867fb8` | – |
| 11.55 | The navi's screens and their fields are the rider's choice | 22:42 `0f867fb8` | – |

Releases:

- 02:05 v0.2.16 (pre-release)

## Agent jobs

42 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Day video 2026-12-21 | aa7d33eb | 00:16 | 03:28 | reported |  |  |
| Render counters into main (realism Q1) | a81376b1 | 01:22 | 12:47 | merged |  |  |
| Release 0.2.16 | a009dfd4 | 02:13 | 02:13 | reported |  |  |
| Production rollout 0.2.16 | acb0d83a | 02:14 | 11:30 | reported |  |  |
| Realism O16 photographer stall | a57d2022 | 03:29 |  | started |  |  |
| Fix newk it down tube lettering | a68eb9ba | 04:17 | 11:19 | merged |  |  |
| Realism LEAK world-switch memory | a8d1abd2 | 04:18 | 12:07 | merged |  |  |
| Riders and cars bump on flat road | ac63240c | 04:18 | 12:46 | merged |  |  |
| Surface solve humps (Tenerife Calle Valois) | a2d3e8c8 | 04:19 | 18:01 | reported |  |  |
| HUD H2 navi screens | a2a5d828 | 05:25 | 12:46 | merged |  |  |
| Realism T3 look-regression suite | ad8328b8 | 05:26 |  | started |  |  |
| Plants: better close spruce crown | ad7d2af4 | 06:28 | 06:28 | reported |  |  |
| Regional weather in 25 km cells | a13139b7 | 06:28 | 12:46 | merged |  |  |
| Realism T4a physics reference table | ae3ce65d | 06:29 | 08:31 | merged |  |  |
| Realism T4b tick and view benches | a4a12eed | 08:32 | 19:58 | merged |  |  |
| Plants T2: close level in renderer | afa55842 | 11:19 | 11:19 | reported |  |  |
| Six new pictures for colour grading | a2197376 | 12:02 | 15:32 | reported |  |  |
| Realism C1a colour reference test | a4c7eb91 | 12:02 | 22:39 | merged |  |  |
| Realism C1b HDR capture | aede8a6b | 12:02 |  | started |  |  |
| Realism P11 gradient fidelity check | a9c73136 | 12:07 | 18:22 | merged |  |  |
| Merge console-button | a4c7049c | 14:21 | 14:21 | merged |  |  |
| merge iphone-tile-crossing | a370d1e6 | 14:21 | 14:21 | merged |  |  |
| Close trees for main without the stress test | af2f6930 | 14:22 | 18:52 | merged |  |  |
| HUD H3 navi screen settings | aab66460 | 14:22 | 23:10 | merged |  |  |
| E4e: four regions as one earth | a5a4a5c1 | 15:09 | 15:50 | merged |  |  |
| Realism O1 upload pacing (town stutter) | a4135fdb | 15:09 |  | started |  |  |
| Realism O3 road level of detail | ac2a3c8e | 15:50 |  | started |  |  |
| Janitor: loose build folders | a8b2ff1d | 17:20 | 19:58 | merged |  |  |
| Paths dip under roads rule | a3294fdc | 17:33 | 19:58 | merged |  |  |
| Plants vanish for one frame | ad9956eb | 17:34 | 23:10 | merged |  |  |
| Where to ride: pick start, live map list | a2fd3cce | 17:47 | 17:47 | reported |  |  |
| Faster recovery after a network drop | ac423c70 | 17:47 |  | started |  |  |
| Road heights: remaining steps | a94d36c2 | 18:01 |  | started |  |  |
| Realism L10a wet roads turn white | ae53bc2e | 18:22 |  | started |  |  |
| Skip build machines with a full disk | ac426e73 | 18:27 | 21:45 | reported |  |  |
| Realism O12a broadcast with many riders | a6c8cd6e | 19:58 |  | started |  |  |
| Realism GI0 + GI1 light geometry and reference | a3ca18d4 | 21:28 |  | started |  |  |
| VR browser tests on streamed maps | a9893187 | 21:29 |  | started |  |  |
| HUD H4 VR bike computer | a8b85a50 | 23:11 |  | started |  |  |
| Parked cars stand on all wheels | a5c9f435 | 23:20 | 23:20 | reported |  |  |
| Road traffic on streamed maps | acf4be18 | 23:21 |  | started |  |  |
| Phone: slim navi bar at junctions | a3defc3c | 23:30 |  | started |  |  |

## Incidents

335 collected (disk-full 28, janitor-delete 273, machine-offline 11, machine-online 10, runs-failed 1, unit-failed 12), 0 with user-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:06 | disk-full | leela | disk home on leela at 100 % |
| 00:06 | disk-full | ocw-ibg-build | disk home on ocw-ibg-build at 91 % |
| 00:06 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:06 | disk-full | Win11Builder | disk B: on Win11Builder at 95 % |
| 00:15 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 00:15 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 00:24 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-worktree-agent-a326610bd163747ae/target (19.9 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-plants-t1-treegen/target (50.6 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-hats-video/target (3.9 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-worktree-agent-ae73b75407ead4257/target (48.1 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-plants-t2-close-level/target (5.2 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-forest-perf-test/target (3.9 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-put-before/target (3.2 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-rhb-base/target (7.3 GB) |
| 00:24 | janitor-delete | leela | janitor delete OCW-plants-conifer-crowns/target (51.4 GB) |
| 00:40 | machine-offline | macos | macos unreachable (no route to host) |
| 00:55 | machine-online | macos | macos back online |
| 01:00 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:10 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:29 | disk-full | marge | disk home on marge at 90 % |
| 01:39 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-h2-before/target (9.5 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-hats-iconic-shots/target (3.9 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-forest-perf-test/target (3.9 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-regional-weather-2-before/target (6.0 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-put-before/target (3.2 GB) |
| 01:41 | janitor-delete | marge | janitor delete OCW-plants-conifer-crowns/target (11.0 GB) |
| 01:46 | disk-full | macos | disk home on macos at 90 % |
| 01:52 | disk-full | leela | disk home on leela at 90 % |
| 01:59 | machine-offline | marge | marge unreachable (timeout) |
| 02:00 | machine-online | marge | marge back online |
| 02:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-aeb40df4d6840b6b5/target (14.5 GB) |
| 02:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-a745c21fb1516fb1e/target (5.9 GB) |
| 02:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-ac05abf95cee5cf5e/target (3.1 GB) |
| 02:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-acdad63dc89707b59/target (2.2 GB) |
| 02:01 | janitor-delete | macos | janitor failed OCW-worktree-agent-a326610bd163747ae/target (43.9 GB) |
| 02:22 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 02:50 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 02:50 | janitor-delete | leela | janitor delete OCW-paths-under-roads/target (4.2 GB) |
| 02:50 | janitor-delete | leela | janitor delete OCW-newkit-downtube-lettering/target (53.8 GB) |
| 02:50 | janitor-delete | leela | janitor delete OCW-where-to-ride-live-maps/target (10.1 GB) |
| 02:50 | janitor-delete | leela | janitor delete OCW-regional-weather-2/target (66.3 GB) |
| 03:24 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 03:35 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:41 | janitor-delete | marge | janitor delete OCW-where-to-ride-live-maps/target (48.2 GB) |
| 03:41 | janitor-delete | marge | janitor delete OCW-site/target (11.4 GB) |
| 03:41 | janitor-delete | marge | janitor delete OCW-hud-h2-navi-screens/target (69.6 GB) |
| 03:51 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 03:51 | janitor-delete | leela | janitor delete OCW-hud-h2-navi-screens/target (63.8 GB) |
| 03:51 | janitor-delete | leela | janitor delete OCW-road-height-bumps/target (62.6 GB) |
| 03:51 | janitor-delete | leela | janitor delete OCW-perf-upload-dedup/target (51.2 GB) |
| 03:57 | disk-full | macos | disk home on macos at 90 % |
| 04:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-a326610bd163747ae/target.ocw-gc.836 (0.0 GB) |
| 04:01 | janitor-delete | macos | janitor delete OCW-worktree-agent-ae73b75407ead4257/target (1.9 GB) |
| 04:01 | janitor-delete | macos | janitor delete OCW-paths-under-roads/target (3.4 GB) |
| 04:01 | janitor-delete | macos | janitor failed OCW-forest-perf-test/target (20.9 GB) |
| 04:25 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 04:26 | disk-full | ocw-ibg-build | disk src on ocw-ibg-build at 90 % |
| 05:05 | disk-full | macos | disk home on macos at 90 % |

## Media

| Time | File |
|---|---|
| 00:39:33 | [003933-where-to-ride-wayland-before-globe-europe.png](003933-where-to-ride-wayland-before-globe-europe.png) |
| 00:40:19 | [004019-where-to-ride-wayland-before-globe-blackforest-pick.png](004019-where-to-ride-wayland-before-globe-blackforest-pick.png) |
| 00:41:00 | [004100-where-to-ride-wayland-after-globe-europe.png](004100-where-to-ride-wayland-after-globe-europe.png) |
| 00:41:46 | [004146-where-to-ride-wayland-after-globe-blackforest-pick.png](004146-where-to-ride-wayland-after-globe-blackforest-pick.png) |
| 00:42:08 | [004208-where-to-ride-wayland-after-ride-from-the-pick.jpg](004208-where-to-ride-wayland-after-ride-from-the-pick.jpg) |
| 00:42:14 | [004214-where-to-ride-wayland-after-ride-from-the-pick.mp4](004214-where-to-ride-wayland-after-ride-from-the-pick.mp4) |
| 01:32:48 | [013248-grid-worlds-put-andorra-before-dip-top.jpg](013248-grid-worlds-put-andorra-before-dip-top.jpg) |
| 01:33:05 | [013305-grid-worlds-put-andorra-before-dip-oblique.jpg](013305-grid-worlds-put-andorra-before-dip-oblique.jpg) |
| 02:09:38 | [020938-2026-12-22-plants-close-3-forest-ride-before.jpg](020938-2026-12-22-plants-close-3-forest-ride-before.jpg) |
| 02:09:54 | [020954-2026-12-22-plants-close-3-forest-ride-before.mp4](020954-2026-12-22-plants-close-3-forest-ride-before.mp4) |
| 02:10:32 | [021032-2026-12-22-plants-close-3-forest-ride-after.jpg](021032-2026-12-22-plants-close-3-forest-ride-after.jpg) |
| 02:10:51 | [021051-2026-12-22-plants-close-3-forest-ride-after.mp4](021051-2026-12-22-plants-close-3-forest-ride-after.mp4) |
| 02:11:54 | [021154-2026-12-22-plants-close-3-fps50-forest-ride-before.jpg](021154-2026-12-22-plants-close-3-fps50-forest-ride-before.jpg) |
| 02:12:19 | [021219-2026-12-22-plants-close-3-fps50-forest-ride-before.mp4](021219-2026-12-22-plants-close-3-fps50-forest-ride-before.mp4) |
| 02:13:15 | [021315-2026-12-22-plants-close-3-fps50-forest-ride-after.jpg](021315-2026-12-22-plants-close-3-fps50-forest-ride-after.jpg) |
| 02:13:42 | [021342-2026-12-22-plants-close-3-fps50-forest-ride-after.mp4](021342-2026-12-22-plants-close-3-fps50-forest-ride-after.mp4) |
| 02:13:49 | [021349-perf-2026-12-22-render-counters-leela-hills-frames.png](021349-perf-2026-12-22-render-counters-leela-hills-frames.png) |
| 02:14:15 | [021415-perf-2026-12-22-render-counters-leela-hills-graph.jpg](021415-perf-2026-12-22-render-counters-leela-hills-graph.jpg) |
| 02:16:24 | [021624-cfa16cd7-shot-wayland-navi-h2-status.jpg](021624-cfa16cd7-shot-wayland-navi-h2-status.jpg) |
| 02:16:57 | [021657-cfa16cd7-shot-wayland-navi-h2-auto-crash.jpg](021657-cfa16cd7-shot-wayland-navi-h2-auto-crash.jpg) |
| 02:17:30 | [021730-cfa16cd7-shot-wayland-navi-h2-phone-status.jpg](021730-cfa16cd7-shot-wayland-navi-h2-phone-status.jpg) |
| 02:18:06 | [021806-h2-after-navi-h2-map.jpg](021806-h2-after-navi-h2-map.jpg) |
| 02:18:07 | [021807-h2-after-navi-h2-ride.jpg](021807-h2-after-navi-h2-ride.jpg) |
| 02:18:08 | [021808-h2-after-navi-h2-climb.jpg](021808-h2-after-navi-h2-climb.jpg) |
| 02:18:09 | [021809-h2-after-navi-h2-totals.jpg](021809-h2-after-navi-h2-totals.jpg) |
| 02:18:10 | [021810-h2-after-navi-h2-auto-climb.jpg](021810-h2-after-navi-h2-auto-climb.jpg) |
| 02:18:10 | [021810-h2-after-navi-h2-phone-map.jpg](021810-h2-after-navi-h2-phone-map.jpg) |
| 02:18:10 | [021810-h2-after-navi-h2-phone-ride.jpg](021810-h2-after-navi-h2-phone-ride.jpg) |
| 02:18:11 | [021811-h2-compare-navi-h2-map-before-after.jpg](021811-h2-compare-navi-h2-map-before-after.jpg) |
| 02:18:12 | [021812-h2-compare-navi-h2-auto-climb-before-after.jpg](021812-h2-compare-navi-h2-auto-climb-before-after.jpg) |
| 02:18:13 | [021813-h2-compare-navi-h2-auto-crash-before-after.jpg](021813-h2-compare-navi-h2-auto-crash-before-after.jpg) |
| 02:18:13 | [021813-h2-compare-navi-h2-phone-map-before-after.jpg](021813-h2-compare-navi-h2-phone-map-before-after.jpg) |
| 02:21:41 | [022141-perf-2026-12-22-render-counters-leela-forest-frames.png](022141-perf-2026-12-22-render-counters-leela-forest-frames.png) |
| 02:22:11 | [022211-perf-2026-12-22-render-counters-leela-forest-graph.jpg](022211-perf-2026-12-22-render-counters-leela-forest-graph.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-kerb-e.jpg](030519-2026-12-22-parked-cars-after-parked-kerb-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-kerb-s.jpg](030519-2026-12-22-parked-cars-after-parked-kerb-s.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-park1-e.jpg](030519-2026-12-22-parked-cars-after-parked-park1-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-park1-s.jpg](030519-2026-12-22-parked-cars-after-parked-park1-s.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-park2-e.jpg](030519-2026-12-22-parked-cars-after-parked-park2-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-after-parked-park2-s.jpg](030519-2026-12-22-parked-cars-after-parked-park2-s.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-kerb-e.jpg](030519-2026-12-22-parked-cars-before-parked-kerb-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-kerb-s.jpg](030519-2026-12-22-parked-cars-before-parked-kerb-s.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-park1-e.jpg](030519-2026-12-22-parked-cars-before-parked-park1-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-park1-s.jpg](030519-2026-12-22-parked-cars-before-parked-park1-s.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-park2-e.jpg](030519-2026-12-22-parked-cars-before-parked-park2-e.jpg) |
| 03:05:19 | [030519-2026-12-22-parked-cars-before-parked-park2-s.jpg](030519-2026-12-22-parked-cars-before-parked-park2-s.jpg) |
| 03:10:01 | [031001-grid-worlds-put-andorra-after-dip-top.jpg](031001-grid-worlds-put-andorra-after-dip-top.jpg) |
| 03:10:18 | [031018-grid-worlds-put-andorra-after-dip-oblique.jpg](031018-grid-worlds-put-andorra-after-dip-oblique.jpg) |
| 03:19:53 | [031953-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png](031953-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png) |
| 03:28:01 | [032801-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png](032801-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png) |
| 03:48:57 | [034857-o16-o16-before-leela-forest-frames.png](034857-o16-o16-before-leela-forest-frames.png) |
| 03:49:26 | [034926-o16-o16-before-leela-forest-graph.jpg](034926-o16-o16-before-leela-forest-graph.jpg) |
| 03:52:46 | [035246-o16-o16-before-leela-hills-frames.png](035246-o16-o16-before-leela-hills-frames.png) |
| 03:53:12 | [035312-o16-o16-before-leela-hills-graph.jpg](035312-o16-o16-before-leela-hills-graph.jpg) |
| 04:11:40 | [041140-o16-o16-before-leela-uncapped-forest-frames.png](041140-o16-o16-before-leela-uncapped-forest-frames.png) |
| 04:14:57 | [041457-o16-o16-before-leela-uncapped-hills-frames.png](041457-o16-o16-before-leela-uncapped-hills-frames.png) |
| 04:29:26 | [042926-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png](042926-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png) |
| 05:19:06 | [051906-perf-leak-world-switch-after-world-b-round5.png](051906-perf-leak-world-switch-after-world-b-round5.png) |
| 05:19:52 | [051952-perf-leak-world-switch-after-world-a-round5.png](051952-perf-leak-world-switch-after-world-a-round5.png) |
| 05:30:44 | [053044-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png](053044-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1280x720-uncapped-fores.png) |
| 05:41:23 | [054123-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-bf.jpg](054123-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-bf.jpg) |
| 05:41:41 | [054141-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-tf.jpg](054141-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-tf.jpg) |
| 05:42:00 | [054200-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-vaduz.jpg](054200-leela-OCW-realism-t3-look-suite-look-trial-a-warm-warm-vaduz.jpg) |
| 05:42:20 | [054220-leela-OCW-realism-t3-look-suite-look-trial-a-bf-rain.png](054220-leela-OCW-realism-t3-look-suite-look-trial-a-bf-rain.png) |
| 05:42:38 | [054238-leela-OCW-realism-t3-look-suite-look-trial-a-tf-night.png](054238-leela-OCW-realism-t3-look-suite-look-trial-a-tf-night.png) |
| 05:42:58 | [054258-leela-OCW-realism-t3-look-suite-look-trial-a-vaduz-noon.png](054258-leela-OCW-realism-t3-look-suite-look-trial-a-vaduz-noon.png) |
| 05:43:16 | [054316-leela-OCW-realism-t3-look-suite-look-trial-a-vaduz-night.png](054316-leela-OCW-realism-t3-look-suite-look-trial-a-vaduz-night.png) |
| 05:43:35 | [054335-leela-OCW-realism-t3-look-suite-look-trial-b-bf-rain.png](054335-leela-OCW-realism-t3-look-suite-look-trial-b-bf-rain.png) |
| 05:43:54 | [054354-leela-OCW-realism-t3-look-suite-look-trial-b-tf-night.png](054354-leela-OCW-realism-t3-look-suite-look-trial-b-tf-night.png) |
| 05:44:13 | [054413-leela-OCW-realism-t3-look-suite-look-trial-b-vaduz-noon.png](054413-leela-OCW-realism-t3-look-suite-look-trial-b-vaduz-noon.png) |
| 05:44:31 | [054431-leela-OCW-realism-t3-look-suite-look-trial-b-vaduz-night.png](054431-leela-OCW-realism-t3-look-suite-look-trial-b-vaduz-night.png) |
| 05:44:33 | [054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-base.jpg](054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-base.jpg) |
| 05:44:33 | [054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-head.jpg](054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-head.jpg) |
| 05:44:33 | [054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-heat.jpg](054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-heat.jpg) |
| 05:44:33 | [054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-joined.jpg](054433-leela-OCW-realism-t3-look-suite-look-trial-diff-bf-rain-joined.jpg) |
| 05:44:34 | [054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-base.jpg](054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-base.jpg) |
| 05:44:34 | [054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-head.jpg](054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-head.jpg) |
| 05:44:34 | [054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-heat.jpg](054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-heat.jpg) |
| 05:44:34 | [054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-joined.jpg](054434-leela-OCW-realism-t3-look-suite-look-trial-diff-tf-night-joined.jpg) |
| 05:44:35 | [054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-base.jpg](054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-base.jpg) |
| 05:44:35 | [054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-head.jpg](054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-head.jpg) |
| 05:44:35 | [054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-heat.jpg](054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-heat.jpg) |
| 05:44:35 | [054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-joined.jpg](054435-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-night-joined.jpg) |
| 05:44:36 | [054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-base.jpg](054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-base.jpg) |
| 05:44:36 | [054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-head.jpg](054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-head.jpg) |
| 05:44:36 | [054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-heat.jpg](054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-heat.jpg) |
| 05:44:36 | [054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-joined.jpg](054436-leela-OCW-realism-t3-look-suite-look-trial-diff-vaduz-noon-joined.jpg) |
| 05:46:48 | [054648-leela-OCW-realism-t3-look-suite-look-trial2-a-bf-rain.jpg](054648-leela-OCW-realism-t3-look-suite-look-trial2-a-bf-rain.jpg) |
| 05:46:48 | [054648-leela-OCW-realism-t3-look-suite-look-trial2-a-bf-rain.png](054648-leela-OCW-realism-t3-look-suite-look-trial2-a-bf-rain.png) |
| 05:47:03 | [054703-leela-OCW-realism-t3-look-suite-look-trial2-a-tf-night.jpg](054703-leela-OCW-realism-t3-look-suite-look-trial2-a-tf-night.jpg) |
| 05:47:03 | [054703-leela-OCW-realism-t3-look-suite-look-trial2-a-tf-night.png](054703-leela-OCW-realism-t3-look-suite-look-trial2-a-tf-night.png) |
| 05:47:24 | [054724-leela-OCW-realism-t3-look-suite-look-trial2-a-vaduz-noon.jpg](054724-leela-OCW-realism-t3-look-suite-look-trial2-a-vaduz-noon.jpg) |
| 05:47:24 | [054724-leela-OCW-realism-t3-look-suite-look-trial2-a-vaduz-noon.png](054724-leela-OCW-realism-t3-look-suite-look-trial2-a-vaduz-noon.png) |
| 05:47:48 | [054748-leela-OCW-realism-t3-look-suite-look-trial2-b-bf-rain.jpg](054748-leela-OCW-realism-t3-look-suite-look-trial2-b-bf-rain.jpg) |
| 05:47:48 | [054748-leela-OCW-realism-t3-look-suite-look-trial2-b-bf-rain.png](054748-leela-OCW-realism-t3-look-suite-look-trial2-b-bf-rain.png) |
| 05:48:04 | [054804-leela-OCW-realism-t3-look-suite-look-trial2-b-tf-night.jpg](054804-leela-OCW-realism-t3-look-suite-look-trial2-b-tf-night.jpg) |
| 05:48:04 | [054804-leela-OCW-realism-t3-look-suite-look-trial2-b-tf-night.png](054804-leela-OCW-realism-t3-look-suite-look-trial2-b-tf-night.png) |
| 05:48:21 | [054821-leela-OCW-realism-t3-look-suite-look-trial2-b-vaduz-noon.jpg](054821-leela-OCW-realism-t3-look-suite-look-trial2-b-vaduz-noon.jpg) |
| 05:48:21 | [054821-leela-OCW-realism-t3-look-suite-look-trial2-b-vaduz-noon.png](054821-leela-OCW-realism-t3-look-suite-look-trial2-b-vaduz-noon.png) |
| 05:48:24 | [054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-base.jpg](054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-base.jpg) |
| 05:48:24 | [054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-head.jpg](054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-head.jpg) |
| 05:48:24 | [054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-heat.jpg](054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-heat.jpg) |
| 05:48:24 | [054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-joined.jpg](054824-leela-OCW-realism-t3-look-suite-look-trial2-diff-bf-rain-joined.jpg) |
| 05:48:25 | [054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-base.jpg](054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-base.jpg) |
| 05:48:25 | [054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-head.jpg](054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-head.jpg) |
| 05:48:25 | [054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-heat.jpg](054825-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-heat.jpg) |
| 05:48:26 | [054826-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-joined.jpg](054826-leela-OCW-realism-t3-look-suite-look-trial2-diff-tf-night-joined.jpg) |
| 05:48:27 | [054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-base.jpg](054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-base.jpg) |
| 05:48:27 | [054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-head.jpg](054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-head.jpg) |
| 05:48:27 | [054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-heat.jpg](054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-heat.jpg) |
| 05:48:27 | [054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-joined.jpg](054827-leela-OCW-realism-t3-look-suite-look-trial2-diff-vaduz-noon-joined.jpg) |
| 06:16:08 | [061608-grid-worlds-valois-before-valois-side-before.jpg](061608-grid-worlds-valois-before-valois-side-before.jpg) |
| 06:16:23 | [061623-grid-worlds-valois-before-valois-low-before.jpg](061623-grid-worlds-valois-before-valois-low-before.jpg) |
| 06:16:37 | [061637-grid-worlds-valois-before-valois-hud-before.jpg](061637-grid-worlds-valois-before-valois-hud-before.jpg) |
| 06:16:56 | [061656-leela-OCW-realism-t3-look-suite-look-probe-tf1.jpg](061656-leela-OCW-realism-t3-look-suite-look-probe-tf1.jpg) |
| 06:16:56 | [061656-leela-OCW-realism-t3-look-suite-look-probe-tf1.mp4](061656-leela-OCW-realism-t3-look-suite-look-probe-tf1.mp4) |
| 06:17:13 | [061713-leela-OCW-realism-t3-look-suite-look-probe-tf2.jpg](061713-leela-OCW-realism-t3-look-suite-look-probe-tf2.jpg) |
| 06:17:13 | [061713-leela-OCW-realism-t3-look-suite-look-probe-tf2.mp4](061713-leela-OCW-realism-t3-look-suite-look-probe-tf2.mp4) |
| 06:17:31 | [061731-leela-OCW-realism-t3-look-suite-look-probe-tf3.jpg](061731-leela-OCW-realism-t3-look-suite-look-probe-tf3.jpg) |
| 06:17:32 | [061732-leela-OCW-realism-t3-look-suite-look-probe-tf3.mp4](061732-leela-OCW-realism-t3-look-suite-look-probe-tf3.mp4) |
| 06:17:47 | [061747-leela-OCW-realism-t3-look-suite-look-probe-tf4.jpg](061747-leela-OCW-realism-t3-look-suite-look-probe-tf4.jpg) |
| 06:17:47 | [061747-leela-OCW-realism-t3-look-suite-look-probe-tf4.mp4](061747-leela-OCW-realism-t3-look-suite-look-probe-tf4.mp4) |
| 06:18:04 | [061804-leela-OCW-realism-t3-look-suite-look-probe-bf.jpg](061804-leela-OCW-realism-t3-look-suite-look-probe-bf.jpg) |
| 06:18:05 | [061805-leela-OCW-realism-t3-look-suite-look-probe-bf.mp4](061805-leela-OCW-realism-t3-look-suite-look-probe-bf.mp4) |
| 06:18:21 | [061821-leela-OCW-realism-t3-look-suite-look-probe-vaduz.jpg](061821-leela-OCW-realism-t3-look-suite-look-probe-vaduz.jpg) |
| 06:18:21 | [061821-leela-OCW-realism-t3-look-suite-look-probe-vaduz.mp4](061821-leela-OCW-realism-t3-look-suite-look-probe-vaduz.mp4) |
| 06:18:42 | [061842-look-e365d6b-base-bf-dawn.jpg](061842-look-e365d6b-base-bf-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-bf-golden.jpg](061842-look-e365d6b-base-bf-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-bf-night.jpg](061842-look-e365d6b-base-bf-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-bf-noon.jpg](061842-look-e365d6b-base-bf-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-bf-overcast.jpg](061842-look-e365d6b-base-bf-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-bf-rain.jpg](061842-look-e365d6b-base-bf-rain.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-ride-bf.jpg](061842-look-e365d6b-base-ride-bf.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-ride-bf.mp4](061842-look-e365d6b-base-ride-bf.mp4) |
| 06:18:42 | [061842-look-e365d6b-base-tf-dawn.jpg](061842-look-e365d6b-base-tf-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-tf-golden.jpg](061842-look-e365d6b-base-tf-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-tf-night.jpg](061842-look-e365d6b-base-tf-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-tf-noon.jpg](061842-look-e365d6b-base-tf-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-tf-overcast.jpg](061842-look-e365d6b-base-tf-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-tf-rain.jpg](061842-look-e365d6b-base-tf-rain.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-dawn.jpg](061842-look-e365d6b-base-vaduz-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-golden.jpg](061842-look-e365d6b-base-vaduz-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-night.jpg](061842-look-e365d6b-base-vaduz-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-noon.jpg](061842-look-e365d6b-base-vaduz-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-overcast.jpg](061842-look-e365d6b-base-vaduz-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-base-vaduz-rain.jpg](061842-look-e365d6b-base-vaduz-rain.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-dawn-base.jpg](061842-look-e365d6b-diff-bf-dawn-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-dawn-head.jpg](061842-look-e365d6b-diff-bf-dawn-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-dawn-heat.jpg](061842-look-e365d6b-diff-bf-dawn-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-dawn-joined.jpg](061842-look-e365d6b-diff-bf-dawn-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-golden-base.jpg](061842-look-e365d6b-diff-bf-golden-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-golden-head.jpg](061842-look-e365d6b-diff-bf-golden-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-golden-heat.jpg](061842-look-e365d6b-diff-bf-golden-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-golden-joined.jpg](061842-look-e365d6b-diff-bf-golden-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-night-base.jpg](061842-look-e365d6b-diff-bf-night-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-night-head.jpg](061842-look-e365d6b-diff-bf-night-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-night-heat.jpg](061842-look-e365d6b-diff-bf-night-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-night-joined.jpg](061842-look-e365d6b-diff-bf-night-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-noon-base.jpg](061842-look-e365d6b-diff-bf-noon-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-noon-head.jpg](061842-look-e365d6b-diff-bf-noon-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-noon-heat.jpg](061842-look-e365d6b-diff-bf-noon-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-noon-joined.jpg](061842-look-e365d6b-diff-bf-noon-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-overcast-base.jpg](061842-look-e365d6b-diff-bf-overcast-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-overcast-head.jpg](061842-look-e365d6b-diff-bf-overcast-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-overcast-heat.jpg](061842-look-e365d6b-diff-bf-overcast-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-overcast-joined.jpg](061842-look-e365d6b-diff-bf-overcast-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-rain-base.jpg](061842-look-e365d6b-diff-bf-rain-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-rain-head.jpg](061842-look-e365d6b-diff-bf-rain-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-rain-heat.jpg](061842-look-e365d6b-diff-bf-rain-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-bf-rain-joined.jpg](061842-look-e365d6b-diff-bf-rain-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-dawn-base.jpg](061842-look-e365d6b-diff-tf-dawn-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-dawn-head.jpg](061842-look-e365d6b-diff-tf-dawn-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-dawn-heat.jpg](061842-look-e365d6b-diff-tf-dawn-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-dawn-joined.jpg](061842-look-e365d6b-diff-tf-dawn-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-golden-base.jpg](061842-look-e365d6b-diff-tf-golden-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-golden-head.jpg](061842-look-e365d6b-diff-tf-golden-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-golden-heat.jpg](061842-look-e365d6b-diff-tf-golden-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-golden-joined.jpg](061842-look-e365d6b-diff-tf-golden-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-night-base.jpg](061842-look-e365d6b-diff-tf-night-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-night-head.jpg](061842-look-e365d6b-diff-tf-night-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-night-heat.jpg](061842-look-e365d6b-diff-tf-night-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-night-joined.jpg](061842-look-e365d6b-diff-tf-night-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-noon-base.jpg](061842-look-e365d6b-diff-tf-noon-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-noon-head.jpg](061842-look-e365d6b-diff-tf-noon-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-noon-heat.jpg](061842-look-e365d6b-diff-tf-noon-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-noon-joined.jpg](061842-look-e365d6b-diff-tf-noon-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-overcast-base.jpg](061842-look-e365d6b-diff-tf-overcast-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-overcast-head.jpg](061842-look-e365d6b-diff-tf-overcast-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-overcast-heat.jpg](061842-look-e365d6b-diff-tf-overcast-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-overcast-joined.jpg](061842-look-e365d6b-diff-tf-overcast-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-rain-base.jpg](061842-look-e365d6b-diff-tf-rain-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-rain-head.jpg](061842-look-e365d6b-diff-tf-rain-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-rain-heat.jpg](061842-look-e365d6b-diff-tf-rain-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-tf-rain-joined.jpg](061842-look-e365d6b-diff-tf-rain-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-dawn-base.jpg](061842-look-e365d6b-diff-vaduz-dawn-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-dawn-head.jpg](061842-look-e365d6b-diff-vaduz-dawn-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-dawn-heat.jpg](061842-look-e365d6b-diff-vaduz-dawn-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-dawn-joined.jpg](061842-look-e365d6b-diff-vaduz-dawn-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-golden-base.jpg](061842-look-e365d6b-diff-vaduz-golden-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-golden-head.jpg](061842-look-e365d6b-diff-vaduz-golden-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-golden-heat.jpg](061842-look-e365d6b-diff-vaduz-golden-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-golden-joined.jpg](061842-look-e365d6b-diff-vaduz-golden-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-night-base.jpg](061842-look-e365d6b-diff-vaduz-night-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-night-head.jpg](061842-look-e365d6b-diff-vaduz-night-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-night-heat.jpg](061842-look-e365d6b-diff-vaduz-night-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-night-joined.jpg](061842-look-e365d6b-diff-vaduz-night-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-noon-base.jpg](061842-look-e365d6b-diff-vaduz-noon-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-noon-head.jpg](061842-look-e365d6b-diff-vaduz-noon-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-noon-heat.jpg](061842-look-e365d6b-diff-vaduz-noon-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-noon-joined.jpg](061842-look-e365d6b-diff-vaduz-noon-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-overcast-base.jpg](061842-look-e365d6b-diff-vaduz-overcast-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-overcast-head.jpg](061842-look-e365d6b-diff-vaduz-overcast-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-overcast-heat.jpg](061842-look-e365d6b-diff-vaduz-overcast-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-overcast-joined.jpg](061842-look-e365d6b-diff-vaduz-overcast-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-rain-base.jpg](061842-look-e365d6b-diff-vaduz-rain-base.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-rain-head.jpg](061842-look-e365d6b-diff-vaduz-rain-head.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-rain-heat.jpg](061842-look-e365d6b-diff-vaduz-rain-heat.jpg) |
| 06:18:42 | [061842-look-e365d6b-diff-vaduz-rain-joined.jpg](061842-look-e365d6b-diff-vaduz-rain-joined.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-dawn.jpg](061842-look-e365d6b-head-bf-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-golden.jpg](061842-look-e365d6b-head-bf-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-night.jpg](061842-look-e365d6b-head-bf-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-noon.jpg](061842-look-e365d6b-head-bf-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-overcast.jpg](061842-look-e365d6b-head-bf-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-bf-rain.jpg](061842-look-e365d6b-head-bf-rain.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-ride-bf.jpg](061842-look-e365d6b-head-ride-bf.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-ride-bf.mp4](061842-look-e365d6b-head-ride-bf.mp4) |
| 06:18:42 | [061842-look-e365d6b-head-tf-dawn.jpg](061842-look-e365d6b-head-tf-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-tf-golden.jpg](061842-look-e365d6b-head-tf-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-tf-night.jpg](061842-look-e365d6b-head-tf-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-tf-noon.jpg](061842-look-e365d6b-head-tf-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-tf-overcast.jpg](061842-look-e365d6b-head-tf-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-tf-rain.jpg](061842-look-e365d6b-head-tf-rain.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-dawn.jpg](061842-look-e365d6b-head-vaduz-dawn.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-golden.jpg](061842-look-e365d6b-head-vaduz-golden.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-night.jpg](061842-look-e365d6b-head-vaduz-night.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-noon.jpg](061842-look-e365d6b-head-vaduz-noon.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-overcast.jpg](061842-look-e365d6b-head-vaduz-overcast.jpg) |
| 06:18:42 | [061842-look-e365d6b-head-vaduz-rain.jpg](061842-look-e365d6b-head-vaduz-rain.jpg) |
| 06:26:13 | [062613-perf-leak-world-switch-final-world-b-round5.png](062613-perf-leak-world-switch-final-world-b-round5.png) |
| 06:27:00 | [062700-perf-leak-world-switch-final-world-a-round5.png](062700-perf-leak-world-switch-final-world-a-round5.png) |
| 06:30:47 | [063047-2026-12-22-parked-cars-2-after-parked-kerb-r.jpg](063047-2026-12-22-parked-cars-2-after-parked-kerb-r.jpg) |
| 06:32:06 | [063206-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1920x1080-uncapped-fore.png](063206-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1920x1080-uncapped-fore.png) |
| 06:32:09 | [063209-2026-12-22-parked-cars-2-after-parked-kerb-l.jpg](063209-2026-12-22-parked-cars-2-after-parked-kerb-l.jpg) |
| 06:33:30 | [063330-2026-12-22-parked-cars-2-after-parked-park1-r.jpg](063330-2026-12-22-parked-cars-2-after-parked-park1-r.jpg) |
| 06:34:52 | [063452-2026-12-22-parked-cars-2-after-parked-park1-l.jpg](063452-2026-12-22-parked-cars-2-after-parked-park1-l.jpg) |
| 06:36:13 | [063613-2026-12-22-parked-cars-2-after-parked-park2-r.jpg](063613-2026-12-22-parked-cars-2-after-parked-park2-r.jpg) |
| 06:37:35 | [063735-2026-12-22-parked-cars-2-after-parked-park2-l.jpg](063735-2026-12-22-parked-cars-2-after-parked-park2-l.jpg) |
| 07:05:06 | [070506-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-dense-close-off-frames.png](070506-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-dense-close-off-frames.png) |
| 07:33:28 | [073328-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1920x1080-uncapped-fore.png](073328-marge-OCW-plants-t2-close-level-perf-forest-close-2026-12-22-marge-1920x1080-uncapped-fore.png) |
| 07:45:31 | [074531-grid-worlds-put-andorra-before-dip-top.jpg](074531-grid-worlds-put-andorra-before-dip-top.jpg) |
| 07:45:48 | [074548-grid-worlds-put-andorra-before-dip-oblique.jpg](074548-grid-worlds-put-andorra-before-dip-oblique.jpg) |
| 07:46:05 | [074605-grid-worlds-put-andorra-before-dip-low.jpg](074605-grid-worlds-put-andorra-before-dip-low.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-dawn.jpg](075143-look-e365d6b-base-bf-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-golden.jpg](075143-look-e365d6b-base-bf-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-night.jpg](075143-look-e365d6b-base-bf-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-noon.jpg](075143-look-e365d6b-base-bf-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-overcast.jpg](075143-look-e365d6b-base-bf-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-bf-rain.jpg](075143-look-e365d6b-base-bf-rain.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-ride-bf.jpg](075143-look-e365d6b-base-ride-bf.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-ride-bf.mp4](075143-look-e365d6b-base-ride-bf.mp4) |
| 07:51:43 | [075143-look-e365d6b-base-tf-dawn.jpg](075143-look-e365d6b-base-tf-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-tf-golden.jpg](075143-look-e365d6b-base-tf-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-tf-night.jpg](075143-look-e365d6b-base-tf-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-tf-noon.jpg](075143-look-e365d6b-base-tf-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-tf-overcast.jpg](075143-look-e365d6b-base-tf-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-tf-rain.jpg](075143-look-e365d6b-base-tf-rain.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-dawn.jpg](075143-look-e365d6b-base-vaduz-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-golden.jpg](075143-look-e365d6b-base-vaduz-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-night.jpg](075143-look-e365d6b-base-vaduz-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-noon.jpg](075143-look-e365d6b-base-vaduz-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-overcast.jpg](075143-look-e365d6b-base-vaduz-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-base-vaduz-rain.jpg](075143-look-e365d6b-base-vaduz-rain.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-dawn-base.jpg](075143-look-e365d6b-diff-bf-dawn-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-dawn-head.jpg](075143-look-e365d6b-diff-bf-dawn-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-dawn-heat.jpg](075143-look-e365d6b-diff-bf-dawn-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-dawn-joined.jpg](075143-look-e365d6b-diff-bf-dawn-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-golden-base.jpg](075143-look-e365d6b-diff-bf-golden-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-golden-head.jpg](075143-look-e365d6b-diff-bf-golden-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-golden-heat.jpg](075143-look-e365d6b-diff-bf-golden-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-golden-joined.jpg](075143-look-e365d6b-diff-bf-golden-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-night-base.jpg](075143-look-e365d6b-diff-bf-night-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-night-head.jpg](075143-look-e365d6b-diff-bf-night-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-night-heat.jpg](075143-look-e365d6b-diff-bf-night-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-night-joined.jpg](075143-look-e365d6b-diff-bf-night-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-noon-base.jpg](075143-look-e365d6b-diff-bf-noon-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-noon-head.jpg](075143-look-e365d6b-diff-bf-noon-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-noon-heat.jpg](075143-look-e365d6b-diff-bf-noon-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-noon-joined.jpg](075143-look-e365d6b-diff-bf-noon-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-overcast-base.jpg](075143-look-e365d6b-diff-bf-overcast-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-overcast-head.jpg](075143-look-e365d6b-diff-bf-overcast-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-overcast-heat.jpg](075143-look-e365d6b-diff-bf-overcast-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-overcast-joined.jpg](075143-look-e365d6b-diff-bf-overcast-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-rain-base.jpg](075143-look-e365d6b-diff-bf-rain-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-rain-head.jpg](075143-look-e365d6b-diff-bf-rain-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-rain-heat.jpg](075143-look-e365d6b-diff-bf-rain-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-bf-rain-joined.jpg](075143-look-e365d6b-diff-bf-rain-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-dawn-base.jpg](075143-look-e365d6b-diff-tf-dawn-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-dawn-head.jpg](075143-look-e365d6b-diff-tf-dawn-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-dawn-heat.jpg](075143-look-e365d6b-diff-tf-dawn-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-dawn-joined.jpg](075143-look-e365d6b-diff-tf-dawn-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-golden-base.jpg](075143-look-e365d6b-diff-tf-golden-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-golden-head.jpg](075143-look-e365d6b-diff-tf-golden-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-golden-heat.jpg](075143-look-e365d6b-diff-tf-golden-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-golden-joined.jpg](075143-look-e365d6b-diff-tf-golden-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-night-base.jpg](075143-look-e365d6b-diff-tf-night-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-night-head.jpg](075143-look-e365d6b-diff-tf-night-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-night-heat.jpg](075143-look-e365d6b-diff-tf-night-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-night-joined.jpg](075143-look-e365d6b-diff-tf-night-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-noon-base.jpg](075143-look-e365d6b-diff-tf-noon-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-noon-head.jpg](075143-look-e365d6b-diff-tf-noon-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-noon-heat.jpg](075143-look-e365d6b-diff-tf-noon-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-noon-joined.jpg](075143-look-e365d6b-diff-tf-noon-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-overcast-base.jpg](075143-look-e365d6b-diff-tf-overcast-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-overcast-head.jpg](075143-look-e365d6b-diff-tf-overcast-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-overcast-heat.jpg](075143-look-e365d6b-diff-tf-overcast-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-overcast-joined.jpg](075143-look-e365d6b-diff-tf-overcast-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-rain-base.jpg](075143-look-e365d6b-diff-tf-rain-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-rain-head.jpg](075143-look-e365d6b-diff-tf-rain-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-rain-heat.jpg](075143-look-e365d6b-diff-tf-rain-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-tf-rain-joined.jpg](075143-look-e365d6b-diff-tf-rain-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-dawn-base.jpg](075143-look-e365d6b-diff-vaduz-dawn-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-dawn-head.jpg](075143-look-e365d6b-diff-vaduz-dawn-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-dawn-heat.jpg](075143-look-e365d6b-diff-vaduz-dawn-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-dawn-joined.jpg](075143-look-e365d6b-diff-vaduz-dawn-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-golden-base.jpg](075143-look-e365d6b-diff-vaduz-golden-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-golden-head.jpg](075143-look-e365d6b-diff-vaduz-golden-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-golden-heat.jpg](075143-look-e365d6b-diff-vaduz-golden-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-golden-joined.jpg](075143-look-e365d6b-diff-vaduz-golden-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-night-base.jpg](075143-look-e365d6b-diff-vaduz-night-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-night-head.jpg](075143-look-e365d6b-diff-vaduz-night-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-night-heat.jpg](075143-look-e365d6b-diff-vaduz-night-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-night-joined.jpg](075143-look-e365d6b-diff-vaduz-night-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-noon-base.jpg](075143-look-e365d6b-diff-vaduz-noon-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-noon-head.jpg](075143-look-e365d6b-diff-vaduz-noon-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-noon-heat.jpg](075143-look-e365d6b-diff-vaduz-noon-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-noon-joined.jpg](075143-look-e365d6b-diff-vaduz-noon-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-overcast-base.jpg](075143-look-e365d6b-diff-vaduz-overcast-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-overcast-head.jpg](075143-look-e365d6b-diff-vaduz-overcast-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-overcast-heat.jpg](075143-look-e365d6b-diff-vaduz-overcast-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-overcast-joined.jpg](075143-look-e365d6b-diff-vaduz-overcast-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-rain-base.jpg](075143-look-e365d6b-diff-vaduz-rain-base.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-rain-head.jpg](075143-look-e365d6b-diff-vaduz-rain-head.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-rain-heat.jpg](075143-look-e365d6b-diff-vaduz-rain-heat.jpg) |
| 07:51:43 | [075143-look-e365d6b-diff-vaduz-rain-joined.jpg](075143-look-e365d6b-diff-vaduz-rain-joined.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-dawn.jpg](075143-look-e365d6b-head-bf-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-golden.jpg](075143-look-e365d6b-head-bf-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-night.jpg](075143-look-e365d6b-head-bf-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-noon.jpg](075143-look-e365d6b-head-bf-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-overcast.jpg](075143-look-e365d6b-head-bf-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-bf-rain.jpg](075143-look-e365d6b-head-bf-rain.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-ride-bf.jpg](075143-look-e365d6b-head-ride-bf.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-ride-bf.mp4](075143-look-e365d6b-head-ride-bf.mp4) |
| 07:51:43 | [075143-look-e365d6b-head-tf-dawn.jpg](075143-look-e365d6b-head-tf-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-tf-golden.jpg](075143-look-e365d6b-head-tf-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-tf-night.jpg](075143-look-e365d6b-head-tf-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-tf-noon.jpg](075143-look-e365d6b-head-tf-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-tf-overcast.jpg](075143-look-e365d6b-head-tf-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-tf-rain.jpg](075143-look-e365d6b-head-tf-rain.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-dawn.jpg](075143-look-e365d6b-head-vaduz-dawn.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-golden.jpg](075143-look-e365d6b-head-vaduz-golden.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-night.jpg](075143-look-e365d6b-head-vaduz-night.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-noon.jpg](075143-look-e365d6b-head-vaduz-noon.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-overcast.jpg](075143-look-e365d6b-head-vaduz-overcast.jpg) |
| 07:51:43 | [075143-look-e365d6b-head-vaduz-rain.jpg](075143-look-e365d6b-head-vaduz-rain.jpg) |
| 08:22:44 | [082244-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-winter-close-off-frames.png](082244-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-winter-close-off-frames.png) |
| 08:55:58 | [085558-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-dense-close-on-frames.png](085558-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-dense-close-on-frames.png) |
| 09:07:02 | [090702-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-winter-close-on-frames.png](090702-perf-forest-close-2026-12-22-leela-1280x720-uncapped-forest-winter-close-on-frames.png) |
| 09:18:08 | [091808-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-dense-close-off-frames.png](091808-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-dense-close-off-frames.png) |
| 09:29:16 | [092916-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-winter-close-off-frames.png](092916-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-winter-close-off-frames.png) |
| 09:37:56 | [093756-look-ee0177c-base-bf-dawn.jpg](093756-look-ee0177c-base-bf-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-bf-golden.jpg](093756-look-ee0177c-base-bf-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-bf-night.jpg](093756-look-ee0177c-base-bf-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-bf-noon.jpg](093756-look-ee0177c-base-bf-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-bf-overcast.jpg](093756-look-ee0177c-base-bf-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-bf-rain.jpg](093756-look-ee0177c-base-bf-rain.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-ride-bf.jpg](093756-look-ee0177c-base-ride-bf.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-ride-bf.mp4](093756-look-ee0177c-base-ride-bf.mp4) |
| 09:37:56 | [093756-look-ee0177c-base-tf-dawn.jpg](093756-look-ee0177c-base-tf-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-tf-golden.jpg](093756-look-ee0177c-base-tf-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-tf-night.jpg](093756-look-ee0177c-base-tf-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-tf-noon.jpg](093756-look-ee0177c-base-tf-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-tf-overcast.jpg](093756-look-ee0177c-base-tf-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-tf-rain.jpg](093756-look-ee0177c-base-tf-rain.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-dawn.jpg](093756-look-ee0177c-base-vaduz-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-golden.jpg](093756-look-ee0177c-base-vaduz-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-night.jpg](093756-look-ee0177c-base-vaduz-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-noon.jpg](093756-look-ee0177c-base-vaduz-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-overcast.jpg](093756-look-ee0177c-base-vaduz-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-base-vaduz-rain.jpg](093756-look-ee0177c-base-vaduz-rain.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-dawn-base.jpg](093756-look-ee0177c-diff-bf-dawn-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-dawn-head.jpg](093756-look-ee0177c-diff-bf-dawn-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-dawn-heat.jpg](093756-look-ee0177c-diff-bf-dawn-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-dawn-joined.jpg](093756-look-ee0177c-diff-bf-dawn-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-golden-base.jpg](093756-look-ee0177c-diff-bf-golden-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-golden-head.jpg](093756-look-ee0177c-diff-bf-golden-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-golden-heat.jpg](093756-look-ee0177c-diff-bf-golden-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-golden-joined.jpg](093756-look-ee0177c-diff-bf-golden-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-night-base.jpg](093756-look-ee0177c-diff-bf-night-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-night-head.jpg](093756-look-ee0177c-diff-bf-night-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-night-heat.jpg](093756-look-ee0177c-diff-bf-night-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-night-joined.jpg](093756-look-ee0177c-diff-bf-night-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-noon-base.jpg](093756-look-ee0177c-diff-bf-noon-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-noon-head.jpg](093756-look-ee0177c-diff-bf-noon-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-noon-heat.jpg](093756-look-ee0177c-diff-bf-noon-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-noon-joined.jpg](093756-look-ee0177c-diff-bf-noon-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-overcast-base.jpg](093756-look-ee0177c-diff-bf-overcast-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-overcast-head.jpg](093756-look-ee0177c-diff-bf-overcast-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-overcast-heat.jpg](093756-look-ee0177c-diff-bf-overcast-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-overcast-joined.jpg](093756-look-ee0177c-diff-bf-overcast-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-rain-base.jpg](093756-look-ee0177c-diff-bf-rain-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-rain-head.jpg](093756-look-ee0177c-diff-bf-rain-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-rain-heat.jpg](093756-look-ee0177c-diff-bf-rain-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-bf-rain-joined.jpg](093756-look-ee0177c-diff-bf-rain-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-dawn-base.jpg](093756-look-ee0177c-diff-tf-dawn-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-dawn-head.jpg](093756-look-ee0177c-diff-tf-dawn-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-dawn-heat.jpg](093756-look-ee0177c-diff-tf-dawn-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-dawn-joined.jpg](093756-look-ee0177c-diff-tf-dawn-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-golden-base.jpg](093756-look-ee0177c-diff-tf-golden-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-golden-head.jpg](093756-look-ee0177c-diff-tf-golden-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-golden-heat.jpg](093756-look-ee0177c-diff-tf-golden-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-golden-joined.jpg](093756-look-ee0177c-diff-tf-golden-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-night-base.jpg](093756-look-ee0177c-diff-tf-night-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-night-head.jpg](093756-look-ee0177c-diff-tf-night-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-night-heat.jpg](093756-look-ee0177c-diff-tf-night-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-night-joined.jpg](093756-look-ee0177c-diff-tf-night-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-noon-base.jpg](093756-look-ee0177c-diff-tf-noon-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-noon-head.jpg](093756-look-ee0177c-diff-tf-noon-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-noon-heat.jpg](093756-look-ee0177c-diff-tf-noon-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-noon-joined.jpg](093756-look-ee0177c-diff-tf-noon-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-overcast-base.jpg](093756-look-ee0177c-diff-tf-overcast-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-overcast-head.jpg](093756-look-ee0177c-diff-tf-overcast-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-overcast-heat.jpg](093756-look-ee0177c-diff-tf-overcast-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-overcast-joined.jpg](093756-look-ee0177c-diff-tf-overcast-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-rain-base.jpg](093756-look-ee0177c-diff-tf-rain-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-rain-head.jpg](093756-look-ee0177c-diff-tf-rain-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-rain-heat.jpg](093756-look-ee0177c-diff-tf-rain-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-tf-rain-joined.jpg](093756-look-ee0177c-diff-tf-rain-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-dawn-base.jpg](093756-look-ee0177c-diff-vaduz-dawn-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-dawn-head.jpg](093756-look-ee0177c-diff-vaduz-dawn-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-dawn-heat.jpg](093756-look-ee0177c-diff-vaduz-dawn-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-dawn-joined.jpg](093756-look-ee0177c-diff-vaduz-dawn-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-golden-base.jpg](093756-look-ee0177c-diff-vaduz-golden-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-golden-head.jpg](093756-look-ee0177c-diff-vaduz-golden-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-golden-heat.jpg](093756-look-ee0177c-diff-vaduz-golden-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-golden-joined.jpg](093756-look-ee0177c-diff-vaduz-golden-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-night-base.jpg](093756-look-ee0177c-diff-vaduz-night-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-night-head.jpg](093756-look-ee0177c-diff-vaduz-night-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-night-heat.jpg](093756-look-ee0177c-diff-vaduz-night-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-night-joined.jpg](093756-look-ee0177c-diff-vaduz-night-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-noon-base.jpg](093756-look-ee0177c-diff-vaduz-noon-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-noon-head.jpg](093756-look-ee0177c-diff-vaduz-noon-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-noon-heat.jpg](093756-look-ee0177c-diff-vaduz-noon-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-noon-joined.jpg](093756-look-ee0177c-diff-vaduz-noon-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-overcast-base.jpg](093756-look-ee0177c-diff-vaduz-overcast-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-overcast-head.jpg](093756-look-ee0177c-diff-vaduz-overcast-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-overcast-heat.jpg](093756-look-ee0177c-diff-vaduz-overcast-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-overcast-joined.jpg](093756-look-ee0177c-diff-vaduz-overcast-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-rain-base.jpg](093756-look-ee0177c-diff-vaduz-rain-base.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-rain-head.jpg](093756-look-ee0177c-diff-vaduz-rain-head.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-rain-heat.jpg](093756-look-ee0177c-diff-vaduz-rain-heat.jpg) |
| 09:37:56 | [093756-look-ee0177c-diff-vaduz-rain-joined.jpg](093756-look-ee0177c-diff-vaduz-rain-joined.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-dawn.jpg](093756-look-ee0177c-head-bf-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-golden.jpg](093756-look-ee0177c-head-bf-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-night.jpg](093756-look-ee0177c-head-bf-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-noon.jpg](093756-look-ee0177c-head-bf-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-overcast.jpg](093756-look-ee0177c-head-bf-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-bf-rain.jpg](093756-look-ee0177c-head-bf-rain.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-ride-bf.jpg](093756-look-ee0177c-head-ride-bf.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-ride-bf.mp4](093756-look-ee0177c-head-ride-bf.mp4) |
| 09:37:56 | [093756-look-ee0177c-head-tf-dawn.jpg](093756-look-ee0177c-head-tf-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-tf-golden.jpg](093756-look-ee0177c-head-tf-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-tf-night.jpg](093756-look-ee0177c-head-tf-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-tf-noon.jpg](093756-look-ee0177c-head-tf-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-tf-overcast.jpg](093756-look-ee0177c-head-tf-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-tf-rain.jpg](093756-look-ee0177c-head-tf-rain.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-dawn.jpg](093756-look-ee0177c-head-vaduz-dawn.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-golden.jpg](093756-look-ee0177c-head-vaduz-golden.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-night.jpg](093756-look-ee0177c-head-vaduz-night.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-noon.jpg](093756-look-ee0177c-head-vaduz-noon.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-overcast.jpg](093756-look-ee0177c-head-vaduz-overcast.jpg) |
| 09:37:56 | [093756-look-ee0177c-head-vaduz-rain.jpg](093756-look-ee0177c-head-vaduz-rain.jpg) |
| 10:26:10 | [102610-2026-12-22-parked-cars-2-after-parked-kerb-r.jpg](102610-2026-12-22-parked-cars-2-after-parked-kerb-r.jpg) |
| 10:27:37 | [102737-2026-12-22-parked-cars-2-after-parked-kerb-l.jpg](102737-2026-12-22-parked-cars-2-after-parked-kerb-l.jpg) |
| 10:32:16 | [103216-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-dense-close-on-frames.png](103216-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-dense-close-on-frames.png) |
| 10:33:49 | [103349-look-ee0177c-base-bf-dawn.jpg](103349-look-ee0177c-base-bf-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-bf-golden.jpg](103349-look-ee0177c-base-bf-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-bf-night.jpg](103349-look-ee0177c-base-bf-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-bf-noon.jpg](103349-look-ee0177c-base-bf-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-bf-overcast.jpg](103349-look-ee0177c-base-bf-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-bf-rain.jpg](103349-look-ee0177c-base-bf-rain.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-ride-bf.jpg](103349-look-ee0177c-base-ride-bf.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-ride-bf.mp4](103349-look-ee0177c-base-ride-bf.mp4) |
| 10:33:49 | [103349-look-ee0177c-base-tf-dawn.jpg](103349-look-ee0177c-base-tf-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-tf-golden.jpg](103349-look-ee0177c-base-tf-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-tf-night.jpg](103349-look-ee0177c-base-tf-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-tf-noon.jpg](103349-look-ee0177c-base-tf-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-tf-overcast.jpg](103349-look-ee0177c-base-tf-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-tf-rain.jpg](103349-look-ee0177c-base-tf-rain.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-dawn.jpg](103349-look-ee0177c-base-vaduz-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-golden.jpg](103349-look-ee0177c-base-vaduz-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-night.jpg](103349-look-ee0177c-base-vaduz-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-noon.jpg](103349-look-ee0177c-base-vaduz-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-overcast.jpg](103349-look-ee0177c-base-vaduz-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-base-vaduz-rain.jpg](103349-look-ee0177c-base-vaduz-rain.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-dawn-base.jpg](103349-look-ee0177c-diff-bf-dawn-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-dawn-head.jpg](103349-look-ee0177c-diff-bf-dawn-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-dawn-heat.jpg](103349-look-ee0177c-diff-bf-dawn-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-dawn-joined.jpg](103349-look-ee0177c-diff-bf-dawn-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-golden-base.jpg](103349-look-ee0177c-diff-bf-golden-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-golden-head.jpg](103349-look-ee0177c-diff-bf-golden-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-golden-heat.jpg](103349-look-ee0177c-diff-bf-golden-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-golden-joined.jpg](103349-look-ee0177c-diff-bf-golden-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-night-base.jpg](103349-look-ee0177c-diff-bf-night-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-night-head.jpg](103349-look-ee0177c-diff-bf-night-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-night-heat.jpg](103349-look-ee0177c-diff-bf-night-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-night-joined.jpg](103349-look-ee0177c-diff-bf-night-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-noon-base.jpg](103349-look-ee0177c-diff-bf-noon-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-noon-head.jpg](103349-look-ee0177c-diff-bf-noon-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-noon-heat.jpg](103349-look-ee0177c-diff-bf-noon-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-noon-joined.jpg](103349-look-ee0177c-diff-bf-noon-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-overcast-base.jpg](103349-look-ee0177c-diff-bf-overcast-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-overcast-head.jpg](103349-look-ee0177c-diff-bf-overcast-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-overcast-heat.jpg](103349-look-ee0177c-diff-bf-overcast-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-overcast-joined.jpg](103349-look-ee0177c-diff-bf-overcast-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-rain-base.jpg](103349-look-ee0177c-diff-bf-rain-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-rain-head.jpg](103349-look-ee0177c-diff-bf-rain-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-rain-heat.jpg](103349-look-ee0177c-diff-bf-rain-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-bf-rain-joined.jpg](103349-look-ee0177c-diff-bf-rain-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-dawn-base.jpg](103349-look-ee0177c-diff-tf-dawn-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-dawn-head.jpg](103349-look-ee0177c-diff-tf-dawn-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-dawn-heat.jpg](103349-look-ee0177c-diff-tf-dawn-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-dawn-joined.jpg](103349-look-ee0177c-diff-tf-dawn-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-golden-base.jpg](103349-look-ee0177c-diff-tf-golden-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-golden-head.jpg](103349-look-ee0177c-diff-tf-golden-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-golden-heat.jpg](103349-look-ee0177c-diff-tf-golden-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-golden-joined.jpg](103349-look-ee0177c-diff-tf-golden-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-night-base.jpg](103349-look-ee0177c-diff-tf-night-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-night-head.jpg](103349-look-ee0177c-diff-tf-night-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-night-heat.jpg](103349-look-ee0177c-diff-tf-night-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-night-joined.jpg](103349-look-ee0177c-diff-tf-night-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-noon-base.jpg](103349-look-ee0177c-diff-tf-noon-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-noon-head.jpg](103349-look-ee0177c-diff-tf-noon-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-noon-heat.jpg](103349-look-ee0177c-diff-tf-noon-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-noon-joined.jpg](103349-look-ee0177c-diff-tf-noon-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-overcast-base.jpg](103349-look-ee0177c-diff-tf-overcast-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-overcast-head.jpg](103349-look-ee0177c-diff-tf-overcast-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-overcast-heat.jpg](103349-look-ee0177c-diff-tf-overcast-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-overcast-joined.jpg](103349-look-ee0177c-diff-tf-overcast-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-rain-base.jpg](103349-look-ee0177c-diff-tf-rain-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-rain-head.jpg](103349-look-ee0177c-diff-tf-rain-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-rain-heat.jpg](103349-look-ee0177c-diff-tf-rain-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-tf-rain-joined.jpg](103349-look-ee0177c-diff-tf-rain-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-dawn-base.jpg](103349-look-ee0177c-diff-vaduz-dawn-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-dawn-head.jpg](103349-look-ee0177c-diff-vaduz-dawn-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-dawn-heat.jpg](103349-look-ee0177c-diff-vaduz-dawn-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-dawn-joined.jpg](103349-look-ee0177c-diff-vaduz-dawn-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-golden-base.jpg](103349-look-ee0177c-diff-vaduz-golden-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-golden-head.jpg](103349-look-ee0177c-diff-vaduz-golden-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-golden-heat.jpg](103349-look-ee0177c-diff-vaduz-golden-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-golden-joined.jpg](103349-look-ee0177c-diff-vaduz-golden-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-night-base.jpg](103349-look-ee0177c-diff-vaduz-night-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-night-head.jpg](103349-look-ee0177c-diff-vaduz-night-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-night-heat.jpg](103349-look-ee0177c-diff-vaduz-night-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-night-joined.jpg](103349-look-ee0177c-diff-vaduz-night-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-noon-base.jpg](103349-look-ee0177c-diff-vaduz-noon-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-noon-head.jpg](103349-look-ee0177c-diff-vaduz-noon-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-noon-heat.jpg](103349-look-ee0177c-diff-vaduz-noon-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-noon-joined.jpg](103349-look-ee0177c-diff-vaduz-noon-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-overcast-base.jpg](103349-look-ee0177c-diff-vaduz-overcast-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-overcast-head.jpg](103349-look-ee0177c-diff-vaduz-overcast-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-overcast-heat.jpg](103349-look-ee0177c-diff-vaduz-overcast-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-overcast-joined.jpg](103349-look-ee0177c-diff-vaduz-overcast-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-rain-base.jpg](103349-look-ee0177c-diff-vaduz-rain-base.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-rain-head.jpg](103349-look-ee0177c-diff-vaduz-rain-head.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-rain-heat.jpg](103349-look-ee0177c-diff-vaduz-rain-heat.jpg) |
| 10:33:49 | [103349-look-ee0177c-diff-vaduz-rain-joined.jpg](103349-look-ee0177c-diff-vaduz-rain-joined.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-dawn.jpg](103349-look-ee0177c-head-bf-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-golden.jpg](103349-look-ee0177c-head-bf-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-night.jpg](103349-look-ee0177c-head-bf-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-noon.jpg](103349-look-ee0177c-head-bf-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-overcast.jpg](103349-look-ee0177c-head-bf-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-bf-rain.jpg](103349-look-ee0177c-head-bf-rain.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-ride-bf.jpg](103349-look-ee0177c-head-ride-bf.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-ride-bf.mp4](103349-look-ee0177c-head-ride-bf.mp4) |
| 10:33:49 | [103349-look-ee0177c-head-tf-dawn.jpg](103349-look-ee0177c-head-tf-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-tf-golden.jpg](103349-look-ee0177c-head-tf-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-tf-night.jpg](103349-look-ee0177c-head-tf-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-tf-noon.jpg](103349-look-ee0177c-head-tf-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-tf-overcast.jpg](103349-look-ee0177c-head-tf-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-tf-rain.jpg](103349-look-ee0177c-head-tf-rain.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-dawn.jpg](103349-look-ee0177c-head-vaduz-dawn.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-golden.jpg](103349-look-ee0177c-head-vaduz-golden.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-night.jpg](103349-look-ee0177c-head-vaduz-night.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-noon.jpg](103349-look-ee0177c-head-vaduz-noon.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-overcast.jpg](103349-look-ee0177c-head-vaduz-overcast.jpg) |
| 10:33:49 | [103349-look-ee0177c-head-vaduz-rain.jpg](103349-look-ee0177c-head-vaduz-rain.jpg) |
| 10:40:55 | [104055-2026-12-22-parked-cars-2-before-parked-kerb-r.jpg](104055-2026-12-22-parked-cars-2-before-parked-kerb-r.jpg) |
| 10:42:23 | [104223-2026-12-22-parked-cars-2-before-parked-kerb-l.jpg](104223-2026-12-22-parked-cars-2-before-parked-kerb-l.jpg) |
| 10:47:12 | [104712-earth-four-regions-earth-li-malbun.jpg](104712-earth-four-regions-earth-li-malbun.jpg) |
| 10:47:54 | [104754-earth-four-regions-region-li-malbun.jpg](104754-earth-four-regions-region-li-malbun.jpg) |
| 10:48:41 | [104841-earth-four-regions-earth-bf-herrenalb.jpg](104841-earth-four-regions-earth-bf-herrenalb.jpg) |
| 10:49:23 | [104923-earth-four-regions-earth-ad-envalira.jpg](104923-earth-four-regions-earth-ad-envalira.jpg) |
| 10:50:07 | [105007-earth-four-regions-earth-tf-teide.jpg](105007-earth-four-regions-earth-tf-teide.jpg) |
| 10:51:09 | [105109-earth-four-regions-earth-bf-far-view.jpg](105109-earth-four-regions-earth-bf-far-view.jpg) |
| 10:52:17 | [105217-earth-four-regions-region-bf-far-view.jpg](105217-earth-four-regions-region-bf-far-view.jpg) |
| 10:53:37 | [105337-earth-four-regions-server-join-herrenalb.jpg](105337-earth-four-regions-server-join-herrenalb.jpg) |
| 10:54:53 | [105453-earth-four-regions-server-join-vaduz.jpg](105453-earth-four-regions-server-join-vaduz.jpg) |
| 10:56:10 | [105610-earth-four-regions-server-join-andorra.jpg](105610-earth-four-regions-server-join-andorra.jpg) |
| 10:57:26 | [105726-earth-four-regions-server-join-teide.jpg](105726-earth-four-regions-server-join-teide.jpg) |
| 10:58:11 | [105811-earth-four-regions-compare-bf-far-view-earth-vs-region.jpg](105811-earth-four-regions-compare-bf-far-view-earth-vs-region.jpg) |
| 10:58:11 | [105811-earth-four-regions-compare-li-malbun-earth-vs-region.jpg](105811-earth-four-regions-compare-li-malbun-earth-vs-region.jpg) |
| 11:01:30 | [110130-earth-four-regions-browser-earth-vaduz-end.jpg](110130-earth-four-regions-browser-earth-vaduz-end.jpg) |
| 11:01:40 | [110140-earth-four-regions-browser-earth-teide-loading.jpg](110140-earth-four-regions-browser-earth-teide-loading.jpg) |
| 11:01:59 | [110159-earth-four-regions-browser-earth-teide-riding-10s.jpg](110159-earth-four-regions-browser-earth-teide-riding-10s.jpg) |
| 11:02:40 | [110240-earth-four-regions-browser-earth-teide-end.jpg](110240-earth-four-regions-browser-earth-teide-end.jpg) |
| 11:05:34 | [110534-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-winter-close-on-frames.png](110534-perf-forest-close-2026-12-22-leela-1920x1080-uncapped-forest-winter-close-on-frames.png) |
| 11:10:26 | [111026-grid-worlds-put-andorra-after-dip-top.jpg](111026-grid-worlds-put-andorra-after-dip-top.jpg) |
| 11:10:43 | [111043-grid-worlds-put-andorra-after-dip-oblique.jpg](111043-grid-worlds-put-andorra-after-dip-oblique.jpg) |
| 11:11:00 | [111100-grid-worlds-put-andorra-after-dip-low.jpg](111100-grid-worlds-put-andorra-after-dip-low.jpg) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-43.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-main-43.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-43.5s.png](112140-ride-page-production-0216-chromium-webgl2-main-43.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-51.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-main-51.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-51.5s.png](112140-ride-page-production-0216-chromium-webgl2-main-51.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-61.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-main-61.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-main-61.5s.png](112140-ride-page-production-0216-chromium-webgl2-main-61.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-25.9s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-25.9s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-25.9s.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-25.9s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-33.9s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-33.9s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-33.9s.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-33.9s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-43.9s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-43.9s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-43.9s.png](112140-ride-page-production-0216-chromium-webgl2-solo-bf-north-20261220-p13-32N-43.9s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-21.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-21.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-21.5s.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-21.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-29.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-29.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-29.5s.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-29.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-39.5s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-39.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-39.5s.png](112140-ride-page-production-0216-chromium-webgl2-solo-tenerife-main-20261221-28N-39.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-tenerife-15.9s-canvas.png](112140-ride-page-production-0216-chromium-webgl2-tenerife-15.9s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgl2-tenerife-15.9s.png](112140-ride-page-production-0216-chromium-webgl2-tenerife-15.9s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-main-114.5s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-main-114.5s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-main-114.5s.png](112140-ride-page-production-0216-chromium-webgpu-main-114.5s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-77.7s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-77.7s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-77.7s.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-77.7s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-85.7s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-85.7s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-85.7s.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-85.7s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-95.7s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-95.7s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-95.7s.png](112140-ride-page-production-0216-chromium-webgpu-solo-bf-north-20261220-p13-32N-95.7s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-51.1s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-51.1s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-51.1s.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-51.1s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-59.1s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-59.1s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-59.1s.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-59.1s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-69.1s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-69.1s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-69.1s.png](112140-ride-page-production-0216-chromium-webgpu-solo-tenerife-main-20261221-28N-69.1s.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-tenerife-12.4s-canvas.png](112140-ride-page-production-0216-chromium-webgpu-tenerife-12.4s-canvas.png) |
| 11:21:40 | [112140-ride-page-production-0216-chromium-webgpu-tenerife-12.4s.png](112140-ride-page-production-0216-chromium-webgpu-tenerife-12.4s.png) |
| 12:08:48 | [120848-crn-explore-1-plaettig-160.jpg](120848-crn-explore-1-plaettig-160.jpg) |
| 12:08:51 | [120851-crn-explore-1-plaettig-205.jpg](120851-crn-explore-1-plaettig-205.jpg) |
| 12:08:53 | [120853-crn-explore-1-plaettig-25.jpg](120853-crn-explore-1-plaettig-25.jpg) |
| 12:09:06 | [120906-crn-explore-1-buehlerhoehe-160.jpg](120906-crn-explore-1-buehlerhoehe-160.jpg) |
| 12:09:08 | [120908-crn-explore-1-buehlerhoehe-205.jpg](120908-crn-explore-1-buehlerhoehe-205.jpg) |
| 12:09:10 | [120910-crn-explore-1-buehlerhoehe-25.jpg](120910-crn-explore-1-buehlerhoehe-25.jpg) |
| 12:09:24 | [120924-crn-explore-1-sand-160.jpg](120924-crn-explore-1-sand-160.jpg) |
| 12:09:26 | [120926-crn-explore-1-sand-205.jpg](120926-crn-explore-1-sand-205.jpg) |
| 12:09:28 | [120928-crn-explore-1-sand-25.jpg](120928-crn-explore-1-sand-25.jpg) |
| 12:09:41 | [120941-crn-explore-1-geroldsau-160.jpg](120941-crn-explore-1-geroldsau-160.jpg) |
| 12:09:44 | [120944-crn-explore-1-geroldsau-205.jpg](120944-crn-explore-1-geroldsau-205.jpg) |
| 12:09:46 | [120946-crn-explore-1-geroldsau-25.jpg](120946-crn-explore-1-geroldsau-25.jpg) |
| 12:09:59 | [120959-crn-explore-1-rotelache-160.jpg](120959-crn-explore-1-rotelache-160.jpg) |
| 12:10:01 | [121001-crn-explore-1-rotelache-205.jpg](121001-crn-explore-1-rotelache-205.jpg) |
| 12:10:03 | [121003-crn-explore-1-rotelache-25.jpg](121003-crn-explore-1-rotelache-25.jpg) |
| 12:10:17 | [121017-crn-explore-1-herrenwies-160.jpg](121017-crn-explore-1-herrenwies-160.jpg) |
| 12:10:19 | [121019-crn-explore-1-herrenwies-205.jpg](121019-crn-explore-1-herrenwies-205.jpg) |
| 12:10:21 | [121021-crn-explore-1-herrenwies-25.jpg](121021-crn-explore-1-herrenwies-25.jpg) |
| 12:10:34 | [121034-crn-explore-1-kaltenbronn-160.jpg](121034-crn-explore-1-kaltenbronn-160.jpg) |
| 12:10:37 | [121037-crn-explore-1-kaltenbronn-205.jpg](121037-crn-explore-1-kaltenbronn-205.jpg) |
| 12:10:39 | [121039-crn-explore-1-kaltenbronn-25.jpg](121039-crn-explore-1-kaltenbronn-25.jpg) |
| 12:10:52 | [121052-crn-explore-1-sasbachwalden-160.jpg](121052-crn-explore-1-sasbachwalden-160.jpg) |
| 12:10:54 | [121054-crn-explore-1-sasbachwalden-205.jpg](121054-crn-explore-1-sasbachwalden-205.jpg) |
| 12:10:56 | [121056-crn-explore-1-sasbachwalden-25.jpg](121056-crn-explore-1-sasbachwalden-25.jpg) |
| 12:11:10 | [121110-crn-explore-1-badenbaden-160.jpg](121110-crn-explore-1-badenbaden-160.jpg) |
| 12:11:12 | [121112-crn-explore-1-badenbaden-205.jpg](121112-crn-explore-1-badenbaden-205.jpg) |
| 12:11:14 | [121114-crn-explore-1-badenbaden-25.jpg](121114-crn-explore-1-badenbaden-25.jpg) |
| 12:11:27 | [121127-crn-explore-1-gernsbach-160.jpg](121127-crn-explore-1-gernsbach-160.jpg) |
| 12:11:29 | [121129-crn-explore-1-gernsbach-205.jpg](121129-crn-explore-1-gernsbach-205.jpg) |
| 12:11:32 | [121132-crn-explore-1-gernsbach-25.jpg](121132-crn-explore-1-gernsbach-25.jpg) |
| 12:11:45 | [121145-crn-explore-1-gengenbach-160.jpg](121145-crn-explore-1-gengenbach-160.jpg) |
| 12:11:47 | [121147-crn-explore-1-gengenbach-205.jpg](121147-crn-explore-1-gengenbach-205.jpg) |
| 12:11:49 | [121149-crn-explore-1-gengenbach-25.jpg](121149-crn-explore-1-gengenbach-25.jpg) |
| 12:12:02 | [121202-crn-explore-1-freudenstadt-160.jpg](121202-crn-explore-1-freudenstadt-160.jpg) |
| 12:12:05 | [121205-crn-explore-1-freudenstadt-205.jpg](121205-crn-explore-1-freudenstadt-205.jpg) |
| 12:12:07 | [121207-crn-explore-1-freudenstadt-25.jpg](121207-crn-explore-1-freudenstadt-25.jpg) |
| 12:12:20 | [121220-crn-explore-1-forbach-160.jpg](121220-crn-explore-1-forbach-160.jpg) |
| 12:12:22 | [121222-crn-explore-1-forbach-205.jpg](121222-crn-explore-1-forbach-205.jpg) |
| 12:12:24 | [121224-crn-explore-1-forbach-25.jpg](121224-crn-explore-1-forbach-25.jpg) |
| 12:12:38 | [121238-crn-explore-1-varnhalt-160.jpg](121238-crn-explore-1-varnhalt-160.jpg) |
| 12:12:40 | [121240-crn-explore-1-varnhalt-205.jpg](121240-crn-explore-1-varnhalt-205.jpg) |
| 12:12:42 | [121242-crn-explore-1-varnhalt-25.jpg](121242-crn-explore-1-varnhalt-25.jpg) |
| 12:12:55 | [121255-crn-explore-1-durbach-160.jpg](121255-crn-explore-1-durbach-160.jpg) |
| 12:12:58 | [121258-crn-explore-1-durbach-205.jpg](121258-crn-explore-1-durbach-205.jpg) |
| 12:13:00 | [121300-crn-explore-1-durbach-25.jpg](121300-crn-explore-1-durbach-25.jpg) |
| 12:13:13 | [121313-crn-explore-1-sasb-vines-160.jpg](121313-crn-explore-1-sasb-vines-160.jpg) |
| 12:13:15 | [121315-crn-explore-1-sasb-vines-205.jpg](121315-crn-explore-1-sasb-vines-205.jpg) |
| 12:13:17 | [121317-crn-explore-1-sasb-vines-25.jpg](121317-crn-explore-1-sasb-vines-25.jpg) |
| 12:13:18 | [121318-crn-explore-1-end-bf.jpg](121318-crn-explore-1-end-bf.jpg) |
| 12:13:49 | [121349-crn-explore-1-puerto-160.jpg](121349-crn-explore-1-puerto-160.jpg) |
| 12:13:51 | [121351-crn-explore-1-puerto-205.jpg](121351-crn-explore-1-puerto-205.jpg) |
| 12:13:53 | [121353-crn-explore-1-puerto-25.jpg](121353-crn-explore-1-puerto-25.jpg) |
| 12:14:08 | [121408-crn-explore-1-orotava-160.jpg](121408-crn-explore-1-orotava-160.jpg) |
| 12:14:10 | [121410-crn-explore-1-orotava-205.jpg](121410-crn-explore-1-orotava-205.jpg) |
| 12:14:13 | [121413-crn-explore-1-orotava-25.jpg](121413-crn-explore-1-orotava-25.jpg) |
| 12:14:26 | [121426-crn-explore-1-garachico-160.jpg](121426-crn-explore-1-garachico-160.jpg) |
| 12:14:28 | [121428-crn-explore-1-garachico-205.jpg](121428-crn-explore-1-garachico-205.jpg) |
| 12:14:31 | [121431-crn-explore-1-garachico-25.jpg](121431-crn-explore-1-garachico-25.jpg) |
| 12:14:44 | [121444-crn-explore-1-rambla-160.jpg](121444-crn-explore-1-rambla-160.jpg) |
| 12:14:47 | [121447-crn-explore-1-rambla-205.jpg](121447-crn-explore-1-rambla-205.jpg) |
| 12:14:49 | [121449-crn-explore-1-rambla-25.jpg](121449-crn-explore-1-rambla-25.jpg) |
| 12:15:02 | [121502-crn-explore-1-masca-160.jpg](121502-crn-explore-1-masca-160.jpg) |
| 12:15:05 | [121505-crn-explore-1-masca-205.jpg](121505-crn-explore-1-masca-205.jpg) |
| 12:15:07 | [121507-crn-explore-1-masca-25.jpg](121507-crn-explore-1-masca-25.jpg) |
| 12:15:20 | [121520-crn-explore-1-taganana-160.jpg](121520-crn-explore-1-taganana-160.jpg) |
| 12:15:22 | [121522-crn-explore-1-taganana-205.jpg](121522-crn-explore-1-taganana-205.jpg) |
| 12:15:24 | [121524-crn-explore-1-taganana-25.jpg](121524-crn-explore-1-taganana-25.jpg) |
| 12:15:37 | [121537-crn-explore-1-benijo-160.jpg](121537-crn-explore-1-benijo-160.jpg) |
| 12:15:40 | [121540-crn-explore-1-benijo-205.jpg](121540-crn-explore-1-benijo-205.jpg) |
| 12:15:42 | [121542-crn-explore-1-benijo-25.jpg](121542-crn-explore-1-benijo-25.jpg) |
| 12:15:55 | [121555-crn-explore-1-roques-160.jpg](121555-crn-explore-1-roques-160.jpg) |
| 12:15:57 | [121557-crn-explore-1-roques-205.jpg](121557-crn-explore-1-roques-205.jpg) |
| 12:15:59 | [121559-crn-explore-1-roques-25.jpg](121559-crn-explore-1-roques-25.jpg) |
| 12:16:13 | [121613-crn-explore-1-ucanca-160.jpg](121613-crn-explore-1-ucanca-160.jpg) |
| 12:16:15 | [121615-crn-explore-1-ucanca-205.jpg](121615-crn-explore-1-ucanca-205.jpg) |
| 12:16:17 | [121617-crn-explore-1-ucanca-25.jpg](121617-crn-explore-1-ucanca-25.jpg) |
| 12:16:30 | [121630-crn-explore-1-portillo-160.jpg](121630-crn-explore-1-portillo-160.jpg) |
| 12:16:32 | [121632-crn-explore-1-portillo-205.jpg](121632-crn-explore-1-portillo-205.jpg) |
| 12:16:35 | [121635-crn-explore-1-portillo-25.jpg](121635-crn-explore-1-portillo-25.jpg) |
| 12:16:48 | [121648-crn-explore-1-icod-160.jpg](121648-crn-explore-1-icod-160.jpg) |
| 12:16:50 | [121650-crn-explore-1-icod-205.jpg](121650-crn-explore-1-icod-205.jpg) |
| 12:16:52 | [121652-crn-explore-1-icod-25.jpg](121652-crn-explore-1-icod-25.jpg) |
| 12:17:06 | [121706-crn-explore-1-humboldt-160.jpg](121706-crn-explore-1-humboldt-160.jpg) |
| 12:17:07 | [121707-crn-explore-1-end-tf.jpg](121707-crn-explore-1-end-tf.jpg) |
| 12:17:31 | [121731-crn-explore-1-vaduz-160.jpg](121731-crn-explore-1-vaduz-160.jpg) |
| 12:17:33 | [121733-crn-explore-1-vaduz-205.jpg](121733-crn-explore-1-vaduz-205.jpg) |
| 12:17:35 | [121735-crn-explore-1-vaduz-25.jpg](121735-crn-explore-1-vaduz-25.jpg) |
| 12:17:48 | [121748-crn-explore-1-castle-160.jpg](121748-crn-explore-1-castle-160.jpg) |
| 12:17:50 | [121750-crn-explore-1-castle-205.jpg](121750-crn-explore-1-castle-205.jpg) |
| 12:17:53 | [121753-crn-explore-1-castle-25.jpg](121753-crn-explore-1-castle-25.jpg) |
| 12:18:07 | [121807-crn-explore-1-triesenberg-160.jpg](121807-crn-explore-1-triesenberg-160.jpg) |
| 12:18:09 | [121809-crn-explore-1-triesenberg-205.jpg](121809-crn-explore-1-triesenberg-205.jpg) |
| 12:18:11 | [121811-crn-explore-1-triesenberg-25.jpg](121811-crn-explore-1-triesenberg-25.jpg) |
| 12:18:24 | [121824-crn-explore-1-malbun-160.jpg](121824-crn-explore-1-malbun-160.jpg) |
| 12:18:26 | [121826-crn-explore-1-malbun-205.jpg](121826-crn-explore-1-malbun-205.jpg) |
| 12:18:29 | [121829-crn-explore-1-malbun-25.jpg](121829-crn-explore-1-malbun-25.jpg) |
| 12:18:42 | [121842-crn-explore-1-balzers-160.jpg](121842-crn-explore-1-balzers-160.jpg) |
| 12:18:44 | [121844-crn-explore-1-balzers-205.jpg](121844-crn-explore-1-balzers-205.jpg) |
| 12:18:46 | [121846-crn-explore-1-balzers-25.jpg](121846-crn-explore-1-balzers-25.jpg) |
| 12:18:46 | [121846-crn-explore-1-end-li.jpg](121846-crn-explore-1-end-li.jpg) |
| 12:19:06 | [121906-2026-12-22-parked-cars-2-after-parked-park1-r.jpg](121906-2026-12-22-parked-cars-2-after-parked-park1-r.jpg) |
| 12:20:33 | [122033-2026-12-22-parked-cars-2-after-parked-park1-l.jpg](122033-2026-12-22-parked-cars-2-after-parked-park1-l.jpg) |
| 12:22:03 | [122203-2026-12-22-parked-cars-2-before-parked-park1-r.jpg](122203-2026-12-22-parked-cars-2-before-parked-park1-r.jpg) |
| 12:23:31 | [122331-2026-12-22-parked-cars-2-before-parked-park1-l.jpg](122331-2026-12-22-parked-cars-2-before-parked-park1-l.jpg) |
| 12:30:08 | [123008-earth-four-regions-browser-earth-vaduz-fixed-loading.jpg](123008-earth-four-regions-browser-earth-vaduz-fixed-loading.jpg) |
| 12:30:29 | [123029-earth-four-regions-browser-earth-vaduz-fixed-riding-10s.jpg](123029-earth-four-regions-browser-earth-vaduz-fixed-riding-10s.jpg) |
| 12:31:09 | [123109-earth-four-regions-browser-earth-vaduz-fixed-end.jpg](123109-earth-four-regions-browser-earth-vaduz-fixed-end.jpg) |
| 12:38:15 | [123815-crn-explore-2-kalt-0.jpg](123815-crn-explore-2-kalt-0.jpg) |
| 12:38:18 | [123818-crn-explore-2-kalt-1.jpg](123818-crn-explore-2-kalt-1.jpg) |
| 12:38:21 | [123821-crn-explore-2-kalt-2.jpg](123821-crn-explore-2-kalt-2.jpg) |
| 12:38:28 | [123828-crn-explore-2-kalt-3.jpg](123828-crn-explore-2-kalt-3.jpg) |
| 12:38:31 | [123831-crn-explore-2-kalt-4.jpg](123831-crn-explore-2-kalt-4.jpg) |
| 12:38:34 | [123834-crn-explore-2-kalt-5.jpg](123834-crn-explore-2-kalt-5.jpg) |
| 12:38:35 | [123835-crn-explore-2-end-kalt.jpg](123835-crn-explore-2-end-kalt.jpg) |
| 12:38:59 | [123859-crn-explore-2-rote-0.jpg](123859-crn-explore-2-rote-0.jpg) |
| 12:39:02 | [123902-crn-explore-2-rote-1.jpg](123902-crn-explore-2-rote-1.jpg) |
| 12:39:05 | [123905-crn-explore-2-rote-2.jpg](123905-crn-explore-2-rote-2.jpg) |
| 12:39:12 | [123912-crn-explore-2-rote-3.jpg](123912-crn-explore-2-rote-3.jpg) |
| 12:39:15 | [123915-crn-explore-2-rote-4.jpg](123915-crn-explore-2-rote-4.jpg) |
| 12:39:18 | [123918-crn-explore-2-rote-5.jpg](123918-crn-explore-2-rote-5.jpg) |
| 12:39:19 | [123919-crn-explore-2-end-rote.jpg](123919-crn-explore-2-end-rote.jpg) |
| 12:39:44 | [123944-crn-explore-2-malbun-0.jpg](123944-crn-explore-2-malbun-0.jpg) |
| 12:39:47 | [123947-crn-explore-2-malbun-1.jpg](123947-crn-explore-2-malbun-1.jpg) |
| 12:39:50 | [123950-crn-explore-2-malbun-2.jpg](123950-crn-explore-2-malbun-2.jpg) |
| 12:39:53 | [123953-crn-explore-2-end-malbun.jpg](123953-crn-explore-2-end-malbun.jpg) |
| 12:39:53 | [123953-crn-explore-2-malbun-3.jpg](123953-crn-explore-2-malbun-3.jpg) |
| 12:40:19 | [124019-crn-explore-2-balzers-0.jpg](124019-crn-explore-2-balzers-0.jpg) |
| 12:40:21 | [124021-crn-explore-2-balzers-1.jpg](124021-crn-explore-2-balzers-1.jpg) |
| 12:40:24 | [124024-crn-explore-2-balzers-2.jpg](124024-crn-explore-2-balzers-2.jpg) |
| 12:40:27 | [124027-crn-explore-2-balzers-3.jpg](124027-crn-explore-2-balzers-3.jpg) |
| 12:40:28 | [124028-crn-explore-2-end-balzers.jpg](124028-crn-explore-2-end-balzers.jpg) |
| 12:40:51 | [124051-crn-explore-2-ucanca-0.jpg](124051-crn-explore-2-ucanca-0.jpg) |
| 12:40:54 | [124054-crn-explore-2-ucanca-1.jpg](124054-crn-explore-2-ucanca-1.jpg) |
| 12:40:57 | [124057-crn-explore-2-ucanca-2.jpg](124057-crn-explore-2-ucanca-2.jpg) |
| 12:41:00 | [124100-crn-explore-2-ucanca-3.jpg](124100-crn-explore-2-ucanca-3.jpg) |
| 12:41:01 | [124101-crn-explore-2-end-ucanca.jpg](124101-crn-explore-2-end-ucanca.jpg) |
| 12:41:29 | [124129-crn-explore-2-benijo-0.jpg](124129-crn-explore-2-benijo-0.jpg) |
| 12:41:32 | [124132-crn-explore-2-benijo-1.jpg](124132-crn-explore-2-benijo-1.jpg) |
| 12:41:35 | [124135-crn-explore-2-benijo-2.jpg](124135-crn-explore-2-benijo-2.jpg) |
| 12:41:38 | [124138-crn-explore-2-benijo-3.jpg](124138-crn-explore-2-benijo-3.jpg) |
| 12:41:39 | [124139-crn-explore-2-end-benijo.jpg](124139-crn-explore-2-end-benijo.jpg) |
| 12:42:03 | [124203-crn-explore-2-coast2-0.jpg](124203-crn-explore-2-coast2-0.jpg) |
| 12:42:06 | [124206-crn-explore-2-coast2-1.jpg](124206-crn-explore-2-coast2-1.jpg) |
| 12:42:09 | [124209-crn-explore-2-coast2-2.jpg](124209-crn-explore-2-coast2-2.jpg) |
| 12:42:12 | [124212-crn-explore-2-coast2-3.jpg](124212-crn-explore-2-coast2-3.jpg) |
| 12:42:13 | [124213-crn-explore-2-end-coast2.jpg](124213-crn-explore-2-end-coast2.jpg) |
| 12:42:40 | [124240-crn-explore-2-garachico-0.jpg](124240-crn-explore-2-garachico-0.jpg) |
| 12:42:43 | [124243-crn-explore-2-garachico-1.jpg](124243-crn-explore-2-garachico-1.jpg) |
| 12:42:46 | [124246-crn-explore-2-garachico-2.jpg](124246-crn-explore-2-garachico-2.jpg) |
| 12:42:49 | [124249-crn-explore-2-end-garachico.jpg](124249-crn-explore-2-end-garachico.jpg) |
| 12:42:49 | [124249-crn-explore-2-garachico-3.jpg](124249-crn-explore-2-garachico-3.jpg) |
| 12:43:16 | [124316-crn-explore-2-sasb-0.jpg](124316-crn-explore-2-sasb-0.jpg) |
| 12:43:18 | [124318-crn-explore-2-sasb-1.jpg](124318-crn-explore-2-sasb-1.jpg) |
| 12:43:21 | [124321-crn-explore-2-sasb-2.jpg](124321-crn-explore-2-sasb-2.jpg) |
| 12:43:23 | [124323-crn-explore-2-end-sasb.jpg](124323-crn-explore-2-end-sasb.jpg) |
| 12:43:48 | [124348-crn-explore-2-castle-0.jpg](124348-crn-explore-2-castle-0.jpg) |
| 12:43:51 | [124351-crn-explore-2-castle-1.jpg](124351-crn-explore-2-castle-1.jpg) |
| 12:43:54 | [124354-crn-explore-2-castle-2.jpg](124354-crn-explore-2-castle-2.jpg) |
| 12:43:57 | [124357-crn-explore-2-castle-3.jpg](124357-crn-explore-2-castle-3.jpg) |
| 12:44:04 | [124404-crn-explore-2-castle-4.jpg](124404-crn-explore-2-castle-4.jpg) |
| 12:44:07 | [124407-crn-explore-2-castle-5.jpg](124407-crn-explore-2-castle-5.jpg) |
| 12:44:07 | [124407-crn-explore-2-end-castle.jpg](124407-crn-explore-2-end-castle.jpg) |
| 12:44:34 | [124434-crn-explore-2-vines-0.jpg](124434-crn-explore-2-vines-0.jpg) |
| 12:44:37 | [124437-crn-explore-2-vines-1.jpg](124437-crn-explore-2-vines-1.jpg) |
| 12:44:40 | [124440-crn-explore-2-vines-2.jpg](124440-crn-explore-2-vines-2.jpg) |
| 12:44:42 | [124442-crn-explore-2-end-vines.jpg](124442-crn-explore-2-end-vines.jpg) |
| 12:45:08 | [124508-crn-explore-2-varn-0.jpg](124508-crn-explore-2-varn-0.jpg) |
| 12:45:11 | [124511-crn-explore-2-varn-1.jpg](124511-crn-explore-2-varn-1.jpg) |
| 12:45:13 | [124513-crn-explore-2-varn-2.jpg](124513-crn-explore-2-varn-2.jpg) |
| 12:45:16 | [124516-crn-explore-2-end-varn.jpg](124516-crn-explore-2-end-varn.jpg) |
| 12:45:41 | [124541-crn-explore-2-vaduz-0.jpg](124541-crn-explore-2-vaduz-0.jpg) |
| 12:45:44 | [124544-crn-explore-2-vaduz-1.jpg](124544-crn-explore-2-vaduz-1.jpg) |
| 12:45:47 | [124547-crn-explore-2-vaduz-2.jpg](124547-crn-explore-2-vaduz-2.jpg) |
| 12:45:50 | [124550-crn-explore-2-vaduz-3.jpg](124550-crn-explore-2-vaduz-3.jpg) |
| 12:45:57 | [124557-crn-explore-2-vaduz-4.jpg](124557-crn-explore-2-vaduz-4.jpg) |
| 12:46:00 | [124600-crn-explore-2-end-vaduz.jpg](124600-crn-explore-2-end-vaduz.jpg) |
| 12:46:00 | [124600-crn-explore-2-vaduz-5.jpg](124600-crn-explore-2-vaduz-5.jpg) |
| 12:46:27 | [124627-crn-explore-2-bb-0.jpg](124627-crn-explore-2-bb-0.jpg) |
| 12:46:30 | [124630-crn-explore-2-bb-1.jpg](124630-crn-explore-2-bb-1.jpg) |
| 12:46:33 | [124633-crn-explore-2-bb-2.jpg](124633-crn-explore-2-bb-2.jpg) |
| 12:46:34 | [124634-crn-explore-2-end-bb.jpg](124634-crn-explore-2-end-bb.jpg) |
| 12:53:19 | [125319-grid-worlds-valois-profile-route-profile-before-after.png](125319-grid-worlds-valois-profile-route-profile-before-after.png) |
| 12:53:20 | [125320-grid-worlds-valois-profile-route-start-before-after.png](125320-grid-worlds-valois-profile-route-start-before-after.png) |
| 12:53:21 | [125321-grid-worlds-valois-profile-route-start-before.png](125321-grid-worlds-valois-profile-route-start-before.png) |
| 12:53:22 | [125322-grid-worlds-valois-profile-route-start-after.png](125322-grid-worlds-valois-profile-route-start-after.png) |
| 12:53:23 | [125323-grid-worlds-valois-profile-route-profile-before.png](125323-grid-worlds-valois-profile-route-profile-before.png) |
| 12:53:24 | [125324-grid-worlds-valois-profile-route-profile-after.png](125324-grid-worlds-valois-profile-route-profile-after.png) |
| 12:59:09 | [125909-colour-2026-12-22-baseline-snow-forest.jpg](125909-colour-2026-12-22-baseline-snow-forest.jpg) |
| 12:59:19 | [125919-colour-2026-12-22-baseline-snow-hill.jpg](125919-colour-2026-12-22-baseline-snow-hill.jpg) |
| 12:59:28 | [125928-colour-2026-12-22-baseline-green-hills.jpg](125928-colour-2026-12-22-baseline-green-hills.jpg) |
| 12:59:46 | [125946-colour-2026-12-22-baseline-snow-dusk.jpg](125946-colour-2026-12-22-baseline-snow-dusk.jpg) |
| 13:00:03 | [130003-colour-2026-12-22-baseline-snowfall.jpg](130003-colour-2026-12-22-baseline-snowfall.jpg) |
| 13:00:12 | [130012-colour-2026-12-22-baseline-dry-summit.jpg](130012-colour-2026-12-22-baseline-dry-summit.jpg) |
| 13:00:23 | [130023-colour-2026-12-22-baseline-village-low-sun.jpg](130023-colour-2026-12-22-baseline-village-low-sun.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-forest-after.jpg](130025-colour-2026-12-22-baseline-grade-snow-forest-after.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-forest-before.jpg](130025-colour-2026-12-22-baseline-grade-snow-forest-before.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-forest-target.jpg](130025-colour-2026-12-22-baseline-grade-snow-forest-target.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-forest-triptych.jpg](130025-colour-2026-12-22-baseline-grade-snow-forest-triptych.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-hill-after.jpg](130025-colour-2026-12-22-baseline-grade-snow-hill-after.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-hill-before.jpg](130025-colour-2026-12-22-baseline-grade-snow-hill-before.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-hill-target.jpg](130025-colour-2026-12-22-baseline-grade-snow-hill-target.jpg) |
| 13:00:25 | [130025-colour-2026-12-22-baseline-grade-snow-hill-triptych.jpg](130025-colour-2026-12-22-baseline-grade-snow-hill-triptych.jpg) |
| 13:00:27 | [130027-colour-2026-12-22-baseline-grade-green-hills-after.jpg](130027-colour-2026-12-22-baseline-grade-green-hills-after.jpg) |
| 13:00:27 | [130027-colour-2026-12-22-baseline-grade-green-hills-before.jpg](130027-colour-2026-12-22-baseline-grade-green-hills-before.jpg) |
| 13:00:27 | [130027-colour-2026-12-22-baseline-grade-green-hills-target.jpg](130027-colour-2026-12-22-baseline-grade-green-hills-target.jpg) |
| 13:00:27 | [130027-colour-2026-12-22-baseline-grade-green-hills-triptych.jpg](130027-colour-2026-12-22-baseline-grade-green-hills-triptych.jpg) |
| 13:00:28 | [130028-colour-2026-12-22-baseline-grade-snow-dusk-after.jpg](130028-colour-2026-12-22-baseline-grade-snow-dusk-after.jpg) |
| 13:00:28 | [130028-colour-2026-12-22-baseline-grade-snow-dusk-before.jpg](130028-colour-2026-12-22-baseline-grade-snow-dusk-before.jpg) |
| 13:00:28 | [130028-colour-2026-12-22-baseline-grade-snow-dusk-target.jpg](130028-colour-2026-12-22-baseline-grade-snow-dusk-target.jpg) |
| 13:00:28 | [130028-colour-2026-12-22-baseline-grade-snow-dusk-triptych.jpg](130028-colour-2026-12-22-baseline-grade-snow-dusk-triptych.jpg) |
| 13:00:29 | [130029-colour-2026-12-22-baseline-grade-snowfall-after.jpg](130029-colour-2026-12-22-baseline-grade-snowfall-after.jpg) |
| 13:00:29 | [130029-colour-2026-12-22-baseline-grade-snowfall-before.jpg](130029-colour-2026-12-22-baseline-grade-snowfall-before.jpg) |
| 13:00:29 | [130029-colour-2026-12-22-baseline-grade-snowfall-target.jpg](130029-colour-2026-12-22-baseline-grade-snowfall-target.jpg) |
| 13:00:29 | [130029-colour-2026-12-22-baseline-grade-snowfall-triptych.jpg](130029-colour-2026-12-22-baseline-grade-snowfall-triptych.jpg) |
| 13:00:30 | [130030-colour-2026-12-22-baseline-grade-dry-summit-after.jpg](130030-colour-2026-12-22-baseline-grade-dry-summit-after.jpg) |
| 13:00:30 | [130030-colour-2026-12-22-baseline-grade-dry-summit-before.jpg](130030-colour-2026-12-22-baseline-grade-dry-summit-before.jpg) |
| 13:00:30 | [130030-colour-2026-12-22-baseline-grade-dry-summit-target.jpg](130030-colour-2026-12-22-baseline-grade-dry-summit-target.jpg) |
| 13:00:30 | [130030-colour-2026-12-22-baseline-grade-dry-summit-triptych.jpg](130030-colour-2026-12-22-baseline-grade-dry-summit-triptych.jpg) |
| 13:00:31 | [130031-colour-2026-12-22-baseline-grade-village-low-sun-after.jpg](130031-colour-2026-12-22-baseline-grade-village-low-sun-after.jpg) |
| 13:00:31 | [130031-colour-2026-12-22-baseline-grade-village-low-sun-before.jpg](130031-colour-2026-12-22-baseline-grade-village-low-sun-before.jpg) |
| 13:00:31 | [130031-colour-2026-12-22-baseline-grade-village-low-sun-target.jpg](130031-colour-2026-12-22-baseline-grade-village-low-sun-target.jpg) |
| 13:00:31 | [130031-colour-2026-12-22-baseline-grade-village-low-sun-triptych.jpg](130031-colour-2026-12-22-baseline-grade-village-low-sun-triptych.jpg) |
| 13:00:55 | [130055-crn-explore-3-almaciga-0.jpg](130055-crn-explore-3-almaciga-0.jpg) |
| 13:00:58 | [130058-crn-explore-3-almaciga-1.jpg](130058-crn-explore-3-almaciga-1.jpg) |
| 13:01:01 | [130101-crn-explore-3-almaciga-2.jpg](130101-crn-explore-3-almaciga-2.jpg) |
| 13:01:04 | [130104-crn-explore-3-almaciga-3.jpg](130104-crn-explore-3-almaciga-3.jpg) |
| 13:01:12 | [130112-crn-explore-3-end-almaciga.jpg](130112-crn-explore-3-end-almaciga.jpg) |
| 13:01:34 | [130134-crn-explore-3-bodegas-0.jpg](130134-crn-explore-3-bodegas-0.jpg) |
| 13:01:37 | [130137-crn-explore-3-bodegas-1.jpg](130137-crn-explore-3-bodegas-1.jpg) |
| 13:01:40 | [130140-crn-explore-3-bodegas-2.jpg](130140-crn-explore-3-bodegas-2.jpg) |
| 13:01:43 | [130143-crn-explore-3-bodegas-3.jpg](130143-crn-explore-3-bodegas-3.jpg) |
| 13:01:51 | [130151-crn-explore-3-end-bodegas.jpg](130151-crn-explore-3-end-bodegas.jpg) |
| 13:02:15 | [130215-crn-explore-3-puerto-0.jpg](130215-crn-explore-3-puerto-0.jpg) |
| 13:02:18 | [130218-crn-explore-3-puerto-1.jpg](130218-crn-explore-3-puerto-1.jpg) |
| 13:02:21 | [130221-crn-explore-3-puerto-2.jpg](130221-crn-explore-3-puerto-2.jpg) |
| 13:02:24 | [130224-crn-explore-3-puerto-3.jpg](130224-crn-explore-3-puerto-3.jpg) |
| 13:02:30 | [130230-crn-explore-3-end-puerto.jpg](130230-crn-explore-3-end-puerto.jpg) |
| 13:02:55 | [130255-crn-explore-3-teno2-0.jpg](130255-crn-explore-3-teno2-0.jpg) |
| 13:02:58 | [130258-crn-explore-3-teno2-1.jpg](130258-crn-explore-3-teno2-1.jpg) |
| 13:03:01 | [130301-crn-explore-3-teno2-2.jpg](130301-crn-explore-3-teno2-2.jpg) |
| 13:03:03 | [130303-crn-explore-3-teno2-3.jpg](130303-crn-explore-3-teno2-3.jpg) |
| 13:03:12 | [130312-crn-explore-3-end-teno2.jpg](130312-crn-explore-3-end-teno2.jpg) |
| 13:03:34 | [130334-crn-explore-3-benijo-0.jpg](130334-crn-explore-3-benijo-0.jpg) |
| 13:03:37 | [130337-crn-explore-3-benijo-1.jpg](130337-crn-explore-3-benijo-1.jpg) |
| 13:03:40 | [130340-crn-explore-3-benijo-2.jpg](130340-crn-explore-3-benijo-2.jpg) |
| 13:03:43 | [130343-crn-explore-3-benijo-3.jpg](130343-crn-explore-3-benijo-3.jpg) |
| 13:03:51 | [130351-crn-explore-3-end-benijo.jpg](130351-crn-explore-3-end-benijo.jpg) |
| 13:04:15 | [130415-crn-explore-3-garach-0.jpg](130415-crn-explore-3-garach-0.jpg) |
| 13:04:18 | [130418-crn-explore-3-garach-1.jpg](130418-crn-explore-3-garach-1.jpg) |
| 13:04:20 | [130420-crn-explore-3-garach-2.jpg](130420-crn-explore-3-garach-2.jpg) |
| 13:04:23 | [130423-crn-explore-3-garach-3.jpg](130423-crn-explore-3-garach-3.jpg) |
| 13:04:30 | [130430-crn-explore-3-end-garach.jpg](130430-crn-explore-3-end-garach.jpg) |
| 13:04:54 | [130454-crn-explore-3-garach2-0.jpg](130454-crn-explore-3-garach2-0.jpg) |
| 13:04:57 | [130457-crn-explore-3-garach2-1.jpg](130457-crn-explore-3-garach2-1.jpg) |
| 13:05:00 | [130500-crn-explore-3-garach2-2.jpg](130500-crn-explore-3-garach2-2.jpg) |
| 13:05:03 | [130503-crn-explore-3-garach2-3.jpg](130503-crn-explore-3-garach2-3.jpg) |
| 13:05:09 | [130509-crn-explore-3-end-garach2.jpg](130509-crn-explore-3-end-garach2.jpg) |
| 13:05:34 | [130534-crn-explore-3-orotava-0.jpg](130534-crn-explore-3-orotava-0.jpg) |
| 13:05:37 | [130537-crn-explore-3-orotava-1.jpg](130537-crn-explore-3-orotava-1.jpg) |
| 13:05:40 | [130540-crn-explore-3-orotava-2.jpg](130540-crn-explore-3-orotava-2.jpg) |
| 13:05:43 | [130543-crn-explore-3-orotava-3.jpg](130543-crn-explore-3-orotava-3.jpg) |
| 13:05:49 | [130549-crn-explore-3-end-orotava.jpg](130549-crn-explore-3-end-orotava.jpg) |
| 13:06:12 | [130612-crn-explore-3-balzers-0.jpg](130612-crn-explore-3-balzers-0.jpg) |
| 13:06:15 | [130615-crn-explore-3-balzers-1.jpg](130615-crn-explore-3-balzers-1.jpg) |
| 13:06:18 | [130618-crn-explore-3-balzers-2.jpg](130618-crn-explore-3-balzers-2.jpg) |
| 13:06:25 | [130625-crn-explore-3-end-balzers.jpg](130625-crn-explore-3-end-balzers.jpg) |
| 13:06:47 | [130647-crn-explore-3-rote-0.jpg](130647-crn-explore-3-rote-0.jpg) |
| 13:06:54 | [130654-crn-explore-3-rote-1.jpg](130654-crn-explore-3-rote-1.jpg) |
| 13:07:01 | [130701-crn-explore-3-rote-2.jpg](130701-crn-explore-3-rote-2.jpg) |
| 13:07:04 | [130704-crn-explore-3-rote-3.jpg](130704-crn-explore-3-rote-3.jpg) |
| 13:07:11 | [130711-crn-explore-3-rote-4.jpg](130711-crn-explore-3-rote-4.jpg) |
| 13:07:21 | [130721-crn-explore-3-end-rote.jpg](130721-crn-explore-3-end-rote.jpg) |
| 13:07:45 | [130745-crn-explore-3-sasb-0.jpg](130745-crn-explore-3-sasb-0.jpg) |
| 13:07:48 | [130748-crn-explore-3-sasb-1.jpg](130748-crn-explore-3-sasb-1.jpg) |
| 13:07:51 | [130751-crn-explore-3-sasb-2.jpg](130751-crn-explore-3-sasb-2.jpg) |
| 13:07:58 | [130758-crn-explore-3-end-sasb.jpg](130758-crn-explore-3-end-sasb.jpg) |
| 13:08:21 | [130821-crn-explore-3-vadrain-0.jpg](130821-crn-explore-3-vadrain-0.jpg) |
| 13:08:24 | [130824-crn-explore-3-vadrain-1.jpg](130824-crn-explore-3-vadrain-1.jpg) |
| 13:08:27 | [130827-crn-explore-3-vadrain-2.jpg](130827-crn-explore-3-vadrain-2.jpg) |
| 13:08:34 | [130834-crn-explore-3-end-vadrain.jpg](130834-crn-explore-3-end-vadrain.jpg) |
| 13:08:46 | [130846-o16-o16-photos-after-marge-chase-chase-01-preview.jpg](130846-o16-o16-photos-after-marge-chase-chase-01-preview.jpg) |
| 13:08:55 | [130855-crn-explore-3-ucanca-0.jpg](130855-crn-explore-3-ucanca-0.jpg) |
| 13:09:03 | [130903-crn-explore-3-end-ucanca.jpg](130903-crn-explore-3-end-ucanca.jpg) |
| 13:09:26 | [130926-crn-explore-3-castle-0.jpg](130926-crn-explore-3-castle-0.jpg) |
| 13:09:33 | [130933-crn-explore-3-castle-1.jpg](130933-crn-explore-3-castle-1.jpg) |
| 13:09:40 | [130940-crn-explore-3-end-castle.jpg](130940-crn-explore-3-end-castle.jpg) |
| 13:09:55 | [130955-o16-o16-photos-after-marge-chase-chase-02-photographer.jpg](130955-o16-o16-photos-after-marge-chase-chase-02-photographer.jpg) |
| 13:09:58 | [130958-o16-o16-photos-after-marge-chase-chase-03-photographer.jpg](130958-o16-o16-photos-after-marge-chase-chase-03-photographer.jpg) |
| 13:10:02 | [131002-o16-o16-photos-after-marge-chase-chase-04-preview.jpg](131002-o16-o16-photos-after-marge-chase-chase-04-preview.jpg) |
| 13:10:05 | [131005-crn-explore-3-bb-0.jpg](131005-crn-explore-3-bb-0.jpg) |
| 13:10:08 | [131008-crn-explore-3-bb-1.jpg](131008-crn-explore-3-bb-1.jpg) |
| 13:10:11 | [131011-crn-explore-3-bb-2.jpg](131011-crn-explore-3-bb-2.jpg) |
| 13:10:16 | [131016-crn-explore-3-end-bb.jpg](131016-crn-explore-3-end-bb.jpg) |
| 13:12:11 | [131211-o16-o16-photos-after-marge-chase-chase-05-photographer.jpg](131211-o16-o16-photos-after-marge-chase-chase-05-photographer.jpg) |
| 13:12:14 | [131214-o16-o16-photos-after-marge-chase-chase-06-photographer.jpg](131214-o16-o16-photos-after-marge-chase-chase-06-photographer.jpg) |
| 13:12:18 | [131218-o16-o16-photos-after-marge-chase-chase-07-preview.jpg](131218-o16-o16-photos-after-marge-chase-chase-07-preview.jpg) |
| 13:13:39 | [131339-o16-o16-photos-after-marge-end.jpg](131339-o16-o16-photos-after-marge-end.jpg) |
| 13:13:39 | [131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-1.jpg](131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-1.jpg) |
| 13:13:39 | [131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-2.jpg](131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-2.jpg) |
| 13:13:39 | [131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-3.jpg](131339-o16-o16-photos-after-marge-photos-2026-12-22-13-08-freeride-2-photo-3.jpg) |
| 13:15:10 | [131510-2026-12-22-parked-cars-2-after-parked-park2-r.jpg](131510-2026-12-22-parked-cars-2-after-parked-park2-r.jpg) |
| 13:16:37 | [131637-2026-12-22-parked-cars-2-after-parked-park2-l.jpg](131637-2026-12-22-parked-cars-2-after-parked-park2-l.jpg) |
| 13:18:06 | [131806-2026-12-22-parked-cars-2-before-parked-park2-r.jpg](131806-2026-12-22-parked-cars-2-before-parked-park2-r.jpg) |
| 13:19:33 | [131933-2026-12-22-parked-cars-2-before-parked-park2-l.jpg](131933-2026-12-22-parked-cars-2-before-parked-park2-l.jpg) |
| 13:25:21 | [132521-grid-worlds-valois-after-valois-side-after.jpg](132521-grid-worlds-valois-after-valois-side-after.jpg) |
| 13:25:58 | [132558-grid-worlds-valois-after-valois-low-after.jpg](132558-grid-worlds-valois-after-valois-low-after.jpg) |
| 13:26:35 | [132635-grid-worlds-valois-after-valois-hud-after.jpg](132635-grid-worlds-valois-after-valois-hud-after.jpg) |
| 13:30:16 | [133016-colour-2026-12-22-baseline-again-snow-forest.jpg](133016-colour-2026-12-22-baseline-again-snow-forest.jpg) |
| 13:30:44 | [133044-colour-2026-12-22-baseline-again-snow-hill.jpg](133044-colour-2026-12-22-baseline-again-snow-hill.jpg) |
| 13:31:10 | [133110-colour-2026-12-22-baseline-again-green-hills.jpg](133110-colour-2026-12-22-baseline-again-green-hills.jpg) |
| 13:32:01 | [133201-colour-2026-12-22-baseline-again-snow-dusk.jpg](133201-colour-2026-12-22-baseline-again-snow-dusk.jpg) |
| 13:32:50 | [133250-colour-2026-12-22-baseline-again-snowfall.jpg](133250-colour-2026-12-22-baseline-again-snowfall.jpg) |
| 13:33:14 | [133314-colour-2026-12-22-baseline-again-dry-summit.jpg](133314-colour-2026-12-22-baseline-again-dry-summit.jpg) |
| 13:33:49 | [133349-colour-2026-12-22-baseline-again-village-low-sun.jpg](133349-colour-2026-12-22-baseline-again-village-low-sun.jpg) |
| 13:33:55 | [133355-colour-2026-12-22-baseline-again-grade-snow-forest-after.jpg](133355-colour-2026-12-22-baseline-again-grade-snow-forest-after.jpg) |
| 13:33:55 | [133355-colour-2026-12-22-baseline-again-grade-snow-forest-pair.jpg](133355-colour-2026-12-22-baseline-again-grade-snow-forest-pair.jpg) |
| 13:33:56 | [133356-colour-2026-12-22-baseline-again-grade-snow-hill-after.jpg](133356-colour-2026-12-22-baseline-again-grade-snow-hill-after.jpg) |
| 13:33:56 | [133356-colour-2026-12-22-baseline-again-grade-snow-hill-pair.jpg](133356-colour-2026-12-22-baseline-again-grade-snow-hill-pair.jpg) |
| 13:34:01 | [133401-colour-2026-12-22-baseline-again-grade-green-hills-after.jpg](133401-colour-2026-12-22-baseline-again-grade-green-hills-after.jpg) |
| 13:34:01 | [133401-colour-2026-12-22-baseline-again-grade-green-hills-pair.jpg](133401-colour-2026-12-22-baseline-again-grade-green-hills-pair.jpg) |
| 13:34:03 | [133403-colour-2026-12-22-baseline-again-grade-snow-dusk-after.jpg](133403-colour-2026-12-22-baseline-again-grade-snow-dusk-after.jpg) |
| 13:34:03 | [133403-colour-2026-12-22-baseline-again-grade-snow-dusk-pair.jpg](133403-colour-2026-12-22-baseline-again-grade-snow-dusk-pair.jpg) |
| 13:34:06 | [133406-colour-2026-12-22-baseline-again-grade-snowfall-after.jpg](133406-colour-2026-12-22-baseline-again-grade-snowfall-after.jpg) |
| 13:34:06 | [133406-colour-2026-12-22-baseline-again-grade-snowfall-pair.jpg](133406-colour-2026-12-22-baseline-again-grade-snowfall-pair.jpg) |
| 13:34:07 | [133407-colour-2026-12-22-baseline-again-grade-dry-summit-after.jpg](133407-colour-2026-12-22-baseline-again-grade-dry-summit-after.jpg) |
| 13:34:07 | [133407-colour-2026-12-22-baseline-again-grade-dry-summit-pair.jpg](133407-colour-2026-12-22-baseline-again-grade-dry-summit-pair.jpg) |
| 13:34:08 | [133408-colour-2026-12-22-baseline-again-grade-village-low-sun-after.jpg](133408-colour-2026-12-22-baseline-again-grade-village-low-sun-after.jpg) |
| 13:34:08 | [133408-colour-2026-12-22-baseline-again-grade-village-low-sun-pair.jpg](133408-colour-2026-12-22-baseline-again-grade-village-low-sun-pair.jpg) |
| 13:56:26 | [135626-colour-reference-new-raw-forest-road.png](135626-colour-reference-new-raw-forest-road.png) |
| 13:56:28 | [135628-colour-reference-new-raw-forest-road.jpg](135628-colour-reference-new-raw-forest-road.jpg) |
| 13:56:29 | [135629-colour-reference-new-raw-forest-road.mp4](135629-colour-reference-new-raw-forest-road.mp4) |
| 13:56:47 | [135647-colour-reference-new-raw-forest-road-b.png](135647-colour-reference-new-raw-forest-road-b.png) |
| 13:56:49 | [135649-colour-reference-new-raw-forest-road-b.jpg](135649-colour-reference-new-raw-forest-road-b.jpg) |
| 13:56:52 | [135652-colour-reference-new-raw-forest-road-b.mp4](135652-colour-reference-new-raw-forest-road-b.mp4) |
| 13:57:15 | [135715-colour-reference-new-raw-town-noon.png](135715-colour-reference-new-raw-town-noon.png) |
| 13:57:17 | [135717-colour-reference-new-raw-town-noon.jpg](135717-colour-reference-new-raw-town-noon.jpg) |
| 13:57:23 | [135723-colour-reference-new-raw-town-noon.mp4](135723-colour-reference-new-raw-town-noon.mp4) |
| 13:57:50 | [135750-colour-reference-new-raw-town-noon-b.png](135750-colour-reference-new-raw-town-noon-b.png) |
| 13:57:54 | [135754-colour-reference-new-raw-town-noon-b.jpg](135754-colour-reference-new-raw-town-noon-b.jpg) |
| 13:58:00 | [135800-colour-reference-new-raw-town-noon-b.mp4](135800-colour-reference-new-raw-town-noon-b.mp4) |
| 13:58:28 | [135828-colour-reference-new-raw-town-noon-c.png](135828-colour-reference-new-raw-town-noon-c.png) |
| 13:58:30 | [135830-colour-reference-new-raw-town-noon-c.jpg](135830-colour-reference-new-raw-town-noon-c.jpg) |
| 13:58:36 | [135836-colour-reference-new-raw-town-noon-c.mp4](135836-colour-reference-new-raw-town-noon-c.mp4) |
| 13:59:00 | [135900-colour-reference-new-raw-coast.png](135900-colour-reference-new-raw-coast.png) |
| 13:59:03 | [135903-colour-reference-new-raw-coast.jpg](135903-colour-reference-new-raw-coast.jpg) |
| 13:59:07 | [135907-colour-reference-new-raw-coast.mp4](135907-colour-reference-new-raw-coast.mp4) |
| 13:59:33 | [135933-colour-reference-new-raw-coast-b.png](135933-colour-reference-new-raw-coast-b.png) |
| 13:59:37 | [135937-colour-reference-new-raw-coast-b.jpg](135937-colour-reference-new-raw-coast-b.jpg) |
| 13:59:40 | [135940-colour-reference-new-raw-coast-b.mp4](135940-colour-reference-new-raw-coast-b.mp4) |
| 14:00:04 | [140004-colour-reference-new-raw-teide.png](140004-colour-reference-new-raw-teide.png) |
| 14:00:07 | [140007-colour-reference-new-raw-teide.jpg](140007-colour-reference-new-raw-teide.jpg) |
| 14:00:10 | [140010-colour-reference-new-raw-teide.mp4](140010-colour-reference-new-raw-teide.mp4) |
| 14:00:44 | [140044-colour-reference-new-raw-rain.png](140044-colour-reference-new-raw-rain.png) |
| 14:00:46 | [140046-colour-reference-new-raw-rain.jpg](140046-colour-reference-new-raw-rain.jpg) |
| 14:00:49 | [140049-colour-reference-new-raw-rain.mp4](140049-colour-reference-new-raw-rain.mp4) |
| 14:01:22 | [140122-colour-reference-new-raw-rain-b.png](140122-colour-reference-new-raw-rain-b.png) |
| 14:01:26 | [140126-colour-reference-new-raw-rain-b.jpg](140126-colour-reference-new-raw-rain-b.jpg) |
| 14:01:30 | [140130-colour-reference-new-raw-rain-b.mp4](140130-colour-reference-new-raw-rain-b.mp4) |
| 14:01:54 | [140154-colour-reference-new-raw-golden-hour.png](140154-colour-reference-new-raw-golden-hour.png) |
| 14:01:57 | [140157-colour-reference-new-raw-golden-hour.jpg](140157-colour-reference-new-raw-golden-hour.jpg) |
| 14:02:01 | [140201-colour-reference-new-raw-golden-hour.mp4](140201-colour-reference-new-raw-golden-hour.mp4) |
| 14:02:31 | [140231-colour-reference-new-raw-night.png](140231-colour-reference-new-raw-night.png) |
| 14:02:34 | [140234-colour-reference-new-raw-night.jpg](140234-colour-reference-new-raw-night.jpg) |
| 14:02:40 | [140240-colour-reference-new-raw-night.mp4](140240-colour-reference-new-raw-night.mp4) |
| 14:02:41 | [140241-colour-reference-new-coast-b.jpg](140241-colour-reference-new-coast-b.jpg) |
| 14:02:41 | [140241-colour-reference-new-coast-b.png](140241-colour-reference-new-coast-b.png) |
| 14:02:44 | [140244-colour-reference-new-forest-road-b.png](140244-colour-reference-new-forest-road-b.png) |
| 14:02:45 | [140245-colour-reference-new-forest-road-b.jpg](140245-colour-reference-new-forest-road-b.jpg) |
| 14:02:49 | [140249-colour-reference-new-rain-b.jpg](140249-colour-reference-new-rain-b.jpg) |
| 14:02:49 | [140249-colour-reference-new-rain-b.png](140249-colour-reference-new-rain-b.png) |
| 14:02:53 | [140253-colour-reference-new-town-noon-b.png](140253-colour-reference-new-town-noon-b.png) |
| 14:02:54 | [140254-colour-reference-new-town-noon-b.jpg](140254-colour-reference-new-town-noon-b.jpg) |
| 14:02:57 | [140257-colour-reference-new-town-noon.jpg](140257-colour-reference-new-town-noon.jpg) |
| 14:02:57 | [140257-colour-reference-new-town-noon.png](140257-colour-reference-new-town-noon.png) |
| 14:03:30 | [140330-colour-reference-new-coast.jpg](140330-colour-reference-new-coast.jpg) |
| 14:03:30 | [140330-colour-reference-new-coast.png](140330-colour-reference-new-coast.png) |
| 14:03:30 | [140330-colour-reference-new-forest-road.jpg](140330-colour-reference-new-forest-road.jpg) |
| 14:03:30 | [140330-colour-reference-new-forest-road.png](140330-colour-reference-new-forest-road.png) |
| 14:03:30 | [140330-colour-reference-new-golden-hour.jpg](140330-colour-reference-new-golden-hour.jpg) |
| 14:03:30 | [140330-colour-reference-new-golden-hour.png](140330-colour-reference-new-golden-hour.png) |
| 14:03:30 | [140330-colour-reference-new-night.jpg](140330-colour-reference-new-night.jpg) |
| 14:03:30 | [140330-colour-reference-new-night.png](140330-colour-reference-new-night.png) |
| 14:03:30 | [140330-colour-reference-new-rain.jpg](140330-colour-reference-new-rain.jpg) |
| 14:03:30 | [140330-colour-reference-new-rain.png](140330-colour-reference-new-rain.png) |
| 14:03:30 | [140330-colour-reference-new-teide.jpg](140330-colour-reference-new-teide.jpg) |
| 14:03:30 | [140330-colour-reference-new-teide.png](140330-colour-reference-new-teide.png) |
| 14:03:30 | [140330-colour-reference-new-town-noon.jpg](140330-colour-reference-new-town-noon.jpg) |
| 14:03:30 | [140330-colour-reference-new-town-noon.png](140330-colour-reference-new-town-noon.png) |
| 14:03:39 | [140339-grid-worlds-valois-after-valois-side-after.jpg](140339-grid-worlds-valois-after-valois-side-after.jpg) |
| 14:04:18 | [140418-grid-worlds-valois-after-valois-low-after.jpg](140418-grid-worlds-valois-after-valois-low-after.jpg) |
| 14:04:53 | [140453-grid-worlds-valois-after-valois-hud-after.jpg](140453-grid-worlds-valois-after-valois-hud-after.jpg) |
| 14:05:19 | [140519-colour-2026-12-22-baseline-textures-snow-forest.jpg](140519-colour-2026-12-22-baseline-textures-snow-forest.jpg) |
| 14:05:33 | [140533-colour-2026-12-22-baseline-textures-snow-hill.jpg](140533-colour-2026-12-22-baseline-textures-snow-hill.jpg) |
| 14:05:50 | [140550-colour-2026-12-22-baseline-textures-green-hills.jpg](140550-colour-2026-12-22-baseline-textures-green-hills.jpg) |
| 14:06:28 | [140628-colour-2026-12-22-baseline-textures-snow-dusk.jpg](140628-colour-2026-12-22-baseline-textures-snow-dusk.jpg) |
| 14:06:52 | [140652-colour-2026-12-22-baseline-textures-snowfall.jpg](140652-colour-2026-12-22-baseline-textures-snowfall.jpg) |
| 14:07:04 | [140704-colour-2026-12-22-baseline-textures-dry-summit.jpg](140704-colour-2026-12-22-baseline-textures-dry-summit.jpg) |
| 14:07:26 | [140726-colour-2026-12-22-baseline-textures-village-low-sun.jpg](140726-colour-2026-12-22-baseline-textures-village-low-sun.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-green-hills-after.jpg](140728-colour-2026-12-22-baseline-textures-grade-green-hills-after.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-green-hills-pair.jpg](140728-colour-2026-12-22-baseline-textures-grade-green-hills-pair.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-snow-forest-after.jpg](140728-colour-2026-12-22-baseline-textures-grade-snow-forest-after.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-snow-forest-pair.jpg](140728-colour-2026-12-22-baseline-textures-grade-snow-forest-pair.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-snow-hill-after.jpg](140728-colour-2026-12-22-baseline-textures-grade-snow-hill-after.jpg) |
| 14:07:28 | [140728-colour-2026-12-22-baseline-textures-grade-snow-hill-pair.jpg](140728-colour-2026-12-22-baseline-textures-grade-snow-hill-pair.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-dry-summit-after.jpg](140729-colour-2026-12-22-baseline-textures-grade-dry-summit-after.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-dry-summit-pair.jpg](140729-colour-2026-12-22-baseline-textures-grade-dry-summit-pair.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-snow-dusk-after.jpg](140729-colour-2026-12-22-baseline-textures-grade-snow-dusk-after.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-snow-dusk-pair.jpg](140729-colour-2026-12-22-baseline-textures-grade-snow-dusk-pair.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-snowfall-after.jpg](140729-colour-2026-12-22-baseline-textures-grade-snowfall-after.jpg) |
| 14:07:29 | [140729-colour-2026-12-22-baseline-textures-grade-snowfall-pair.jpg](140729-colour-2026-12-22-baseline-textures-grade-snowfall-pair.jpg) |
| 14:07:30 | [140730-colour-2026-12-22-baseline-textures-grade-village-low-sun-after.jpg](140730-colour-2026-12-22-baseline-textures-grade-village-low-sun-after.jpg) |
| 14:07:30 | [140730-colour-2026-12-22-baseline-textures-grade-village-low-sun-pair.jpg](140730-colour-2026-12-22-baseline-textures-grade-village-low-sun-pair.jpg) |
| 14:15:03 | [141503-2026-12-22-c1b-hdr-command.png](141503-2026-12-22-c1b-hdr-command.png) |
| 14:20:47 | [142047-c1b-hdr-anaga-llvmpipe.png](142047-c1b-hdr-anaga-llvmpipe.png) |
| 14:20:47 | [142047-c1b-hdr-command-moving.png](142047-c1b-hdr-command-moving.png) |
| 14:20:47 | [142047-c1b-hdr-masca-evening.png](142047-c1b-hdr-masca-evening.png) |
| 14:20:47 | [142047-c1b-hdr-puerto-night.png](142047-c1b-hdr-puerto-night.png) |
| 14:20:47 | [142047-c1b-hdr-teide-noon.png](142047-c1b-hdr-teide-noon.png) |
| 14:23:40 | [142340-second-colour-reference-new-raw-forest-road.png](142340-second-colour-reference-new-raw-forest-road.png) |
| 14:23:42 | [142342-second-colour-reference-new-raw-forest-road.jpg](142342-second-colour-reference-new-raw-forest-road.jpg) |
| 14:23:46 | [142346-second-colour-reference-new-raw-forest-road.mp4](142346-second-colour-reference-new-raw-forest-road.mp4) |
| 14:24:11 | [142411-second-colour-reference-new-raw-town-noon.png](142411-second-colour-reference-new-raw-town-noon.png) |
| 14:24:14 | [142414-second-colour-reference-new-raw-town-noon.jpg](142414-second-colour-reference-new-raw-town-noon.jpg) |
| 14:24:16 | [142416-second-colour-reference-new-raw-town-noon.mp4](142416-second-colour-reference-new-raw-town-noon.mp4) |
| 14:24:41 | [142441-second-colour-reference-new-raw-coast.png](142441-second-colour-reference-new-raw-coast.png) |
| 14:24:43 | [142443-second-colour-reference-new-raw-coast.jpg](142443-second-colour-reference-new-raw-coast.jpg) |
| 14:24:46 | [142446-second-colour-reference-new-raw-coast.mp4](142446-second-colour-reference-new-raw-coast.mp4) |
| 14:25:09 | [142509-second-colour-reference-new-raw-teide.png](142509-second-colour-reference-new-raw-teide.png) |
| 14:25:13 | [142513-second-colour-reference-new-raw-teide.jpg](142513-second-colour-reference-new-raw-teide.jpg) |
| 14:25:17 | [142517-second-colour-reference-new-raw-teide.mp4](142517-second-colour-reference-new-raw-teide.mp4) |
| 14:25:43 | [142543-second-colour-reference-new-raw-rain.png](142543-second-colour-reference-new-raw-rain.png) |
| 14:25:45 | [142545-second-colour-reference-new-raw-rain.jpg](142545-second-colour-reference-new-raw-rain.jpg) |
| 14:25:47 | [142547-second-colour-reference-new-raw-rain.mp4](142547-second-colour-reference-new-raw-rain.mp4) |
| 14:26:09 | [142609-second-colour-reference-new-raw-golden-hour.png](142609-second-colour-reference-new-raw-golden-hour.png) |
| 14:26:14 | [142614-second-colour-reference-new-raw-golden-hour.jpg](142614-second-colour-reference-new-raw-golden-hour.jpg) |
| 14:26:16 | [142616-second-colour-reference-new-raw-golden-hour.mp4](142616-second-colour-reference-new-raw-golden-hour.mp4) |
| 14:26:36 | [142636-second-colour-reference-new-raw-night.png](142636-second-colour-reference-new-raw-night.png) |
| 14:26:38 | [142638-second-colour-reference-new-raw-night.jpg](142638-second-colour-reference-new-raw-night.jpg) |
| 14:26:40 | [142640-second-colour-reference-new-raw-night.mp4](142640-second-colour-reference-new-raw-night.mp4) |
| 14:26:41 | [142641-second-colour-reference-new-coast.jpg](142641-second-colour-reference-new-coast.jpg) |
| 14:26:41 | [142641-second-colour-reference-new-coast.png](142641-second-colour-reference-new-coast.png) |
| 14:26:42 | [142642-second-colour-reference-new-golden-hour.jpg](142642-second-colour-reference-new-golden-hour.jpg) |
| 14:26:42 | [142642-second-colour-reference-new-golden-hour.png](142642-second-colour-reference-new-golden-hour.png) |
| 14:26:43 | [142643-second-colour-reference-new-night.jpg](142643-second-colour-reference-new-night.jpg) |
| 14:26:43 | [142643-second-colour-reference-new-night.png](142643-second-colour-reference-new-night.png) |
| 14:26:44 | [142644-second-colour-reference-new-rain.jpg](142644-second-colour-reference-new-rain.jpg) |
| 14:26:44 | [142644-second-colour-reference-new-rain.png](142644-second-colour-reference-new-rain.png) |
| 14:26:45 | [142645-second-colour-reference-new-teide.jpg](142645-second-colour-reference-new-teide.jpg) |
| 14:26:45 | [142645-second-colour-reference-new-teide.png](142645-second-colour-reference-new-teide.png) |
| 14:26:46 | [142646-second-colour-reference-new-town-noon.png](142646-second-colour-reference-new-town-noon.png) |
| 14:26:47 | [142647-second-colour-reference-new-town-noon.jpg](142647-second-colour-reference-new-town-noon.jpg) |
| 14:28:45 | [142845-grid-worlds-put-andorra-before-dip-flight.jpg](142845-grid-worlds-put-andorra-before-dip-flight.jpg) |
| 14:29:15 | [142915-grid-worlds-put-andorra-after-dip-flight.jpg](142915-grid-worlds-put-andorra-after-dip-flight.jpg) |
| 14:38:46 | [143846-merged-colour-reference-new-raw-forest-road.png](143846-merged-colour-reference-new-raw-forest-road.png) |
| 14:38:49 | [143849-merged-colour-reference-new-raw-forest-road.jpg](143849-merged-colour-reference-new-raw-forest-road.jpg) |
| 14:38:55 | [143855-merged-colour-reference-new-raw-forest-road.mp4](143855-merged-colour-reference-new-raw-forest-road.mp4) |
| 14:39:22 | [143922-merged-colour-reference-new-raw-town-noon.png](143922-merged-colour-reference-new-raw-town-noon.png) |
| 14:39:24 | [143924-merged-colour-reference-new-raw-town-noon.jpg](143924-merged-colour-reference-new-raw-town-noon.jpg) |
| 14:39:27 | [143927-merged-colour-reference-new-raw-town-noon.mp4](143927-merged-colour-reference-new-raw-town-noon.mp4) |
| 14:39:52 | [143952-merged-colour-reference-new-raw-coast.png](143952-merged-colour-reference-new-raw-coast.png) |
| 14:39:55 | [143955-merged-colour-reference-new-raw-coast.jpg](143955-merged-colour-reference-new-raw-coast.jpg) |
| 14:39:59 | [143959-merged-colour-reference-new-raw-coast.mp4](143959-merged-colour-reference-new-raw-coast.mp4) |
| 14:40:25 | [144025-merged-colour-reference-new-raw-teide.png](144025-merged-colour-reference-new-raw-teide.png) |
| 14:40:28 | [144028-merged-colour-reference-new-raw-teide.jpg](144028-merged-colour-reference-new-raw-teide.jpg) |
| 14:40:32 | [144032-merged-colour-reference-new-raw-teide.mp4](144032-merged-colour-reference-new-raw-teide.mp4) |
| 14:40:55 | [144055-merged-colour-reference-new-raw-rain.png](144055-merged-colour-reference-new-raw-rain.png) |
| 14:40:58 | [144058-merged-colour-reference-new-raw-rain.jpg](144058-merged-colour-reference-new-raw-rain.jpg) |
| 14:41:00 | [144100-merged-colour-reference-new-raw-rain.mp4](144100-merged-colour-reference-new-raw-rain.mp4) |
| 14:41:28 | [144128-merged-colour-reference-new-raw-golden-hour.png](144128-merged-colour-reference-new-raw-golden-hour.png) |
| 14:41:32 | [144132-merged-colour-reference-new-raw-golden-hour.jpg](144132-merged-colour-reference-new-raw-golden-hour.jpg) |
| 14:41:35 | [144135-merged-colour-reference-new-raw-golden-hour.mp4](144135-merged-colour-reference-new-raw-golden-hour.mp4) |
| 14:42:02 | [144202-merged-colour-reference-new-raw-night.png](144202-merged-colour-reference-new-raw-night.png) |
| 14:42:04 | [144204-merged-colour-reference-new-raw-night.jpg](144204-merged-colour-reference-new-raw-night.jpg) |
| 14:42:05 | [144205-merged-colour-reference-new-raw-night.mp4](144205-merged-colour-reference-new-raw-night.mp4) |
| 14:42:31 | [144231-merged-colour-reference-new-raw-diag-overcast-dry.png](144231-merged-colour-reference-new-raw-diag-overcast-dry.png) |
| 14:42:32 | [144232-merged-colour-reference-new-raw-diag-overcast-dry.jpg](144232-merged-colour-reference-new-raw-diag-overcast-dry.jpg) |
| 14:42:34 | [144234-merged-colour-reference-new-raw-diag-overcast-dry.mp4](144234-merged-colour-reference-new-raw-diag-overcast-dry.mp4) |
| 14:42:50 | [144250-merged-colour-reference-new-raw-diag-overcast-wet.png](144250-merged-colour-reference-new-raw-diag-overcast-wet.png) |
| 14:42:52 | [144252-merged-colour-reference-new-raw-diag-overcast-wet.jpg](144252-merged-colour-reference-new-raw-diag-overcast-wet.jpg) |
| 14:42:53 | [144253-merged-colour-reference-new-raw-diag-overcast-wet.mp4](144253-merged-colour-reference-new-raw-diag-overcast-wet.mp4) |
| 14:43:15 | [144315-merged-colour-reference-new-raw-diag-rain-dry.png](144315-merged-colour-reference-new-raw-diag-rain-dry.png) |
| 14:43:18 | [144318-merged-colour-reference-new-raw-diag-rain-dry.jpg](144318-merged-colour-reference-new-raw-diag-rain-dry.jpg) |
| 14:43:22 | [144322-merged-colour-reference-new-raw-diag-rain-dry.mp4](144322-merged-colour-reference-new-raw-diag-rain-dry.mp4) |
| 14:43:50 | [144350-merged-colour-reference-new-raw-diag-rain-steep.png](144350-merged-colour-reference-new-raw-diag-rain-steep.png) |
| 14:43:52 | [144352-merged-colour-reference-new-raw-diag-rain-steep.jpg](144352-merged-colour-reference-new-raw-diag-rain-steep.jpg) |
| 14:43:54 | [144354-merged-colour-reference-new-raw-diag-rain-steep.mp4](144354-merged-colour-reference-new-raw-diag-rain-steep.mp4) |
| 14:44:16 | [144416-merged-colour-reference-new-raw-cand-forest-160.png](144416-merged-colour-reference-new-raw-cand-forest-160.png) |
| 14:44:19 | [144419-merged-colour-reference-new-raw-cand-forest-160.jpg](144419-merged-colour-reference-new-raw-cand-forest-160.jpg) |
| 14:44:23 | [144423-merged-colour-reference-new-raw-cand-forest-160.mp4](144423-merged-colour-reference-new-raw-cand-forest-160.mp4) |
| 14:44:45 | [144445-merged-colour-reference-new-raw-cand-forest-205.png](144445-merged-colour-reference-new-raw-cand-forest-205.png) |
| 14:44:48 | [144448-merged-colour-reference-new-raw-cand-forest-205.jpg](144448-merged-colour-reference-new-raw-cand-forest-205.jpg) |
| 14:44:50 | [144450-merged-colour-reference-new-raw-cand-forest-205.mp4](144450-merged-colour-reference-new-raw-cand-forest-205.mp4) |
| 14:45:09 | [144509-merged-colour-reference-new-raw-cand-forest-high.png](144509-merged-colour-reference-new-raw-cand-forest-high.png) |
| 14:45:11 | [144511-merged-colour-reference-new-raw-cand-forest-high.jpg](144511-merged-colour-reference-new-raw-cand-forest-high.jpg) |
| 14:45:13 | [144513-merged-colour-reference-new-raw-cand-forest-high.mp4](144513-merged-colour-reference-new-raw-cand-forest-high.mp4) |
| 14:45:28 | [144528-merged-colour-reference-new-raw-cand-kalt.png](144528-merged-colour-reference-new-raw-cand-kalt.png) |
| 14:45:30 | [144530-merged-colour-reference-new-raw-cand-kalt.jpg](144530-merged-colour-reference-new-raw-cand-kalt.jpg) |
| 14:45:32 | [144532-merged-colour-reference-new-raw-cand-kalt.mp4](144532-merged-colour-reference-new-raw-cand-kalt.mp4) |
| 14:45:48 | [144548-merged-colour-reference-new-raw-cand-castle.png](144548-merged-colour-reference-new-raw-cand-castle.png) |
| 14:45:50 | [144550-merged-colour-reference-new-raw-cand-castle.jpg](144550-merged-colour-reference-new-raw-cand-castle.jpg) |
| 14:45:52 | [144552-merged-colour-reference-new-raw-cand-castle.mp4](144552-merged-colour-reference-new-raw-cand-castle.mp4) |
| 14:46:17 | [144617-merged-colour-reference-new-raw-cand-bb-dusk.png](144617-merged-colour-reference-new-raw-cand-bb-dusk.png) |
| 14:46:19 | [144619-merged-colour-reference-new-raw-cand-bb-dusk.jpg](144619-merged-colour-reference-new-raw-cand-bb-dusk.jpg) |
| 14:46:24 | [144624-merged-colour-reference-new-raw-cand-bb-dusk.mp4](144624-merged-colour-reference-new-raw-cand-bb-dusk.mp4) |
| 14:46:49 | [144649-merged-colour-reference-new-raw-cand-vaduz-dusk.png](144649-merged-colour-reference-new-raw-cand-vaduz-dusk.png) |
| 14:46:51 | [144651-merged-colour-reference-new-raw-cand-vaduz-dusk.jpg](144651-merged-colour-reference-new-raw-cand-vaduz-dusk.jpg) |
| 14:46:54 | [144654-merged-colour-reference-new-raw-cand-vaduz-dusk.mp4](144654-merged-colour-reference-new-raw-cand-vaduz-dusk.mp4) |
| 14:46:55 | [144655-merged-colour-reference-new-cand-bb-dusk.png](144655-merged-colour-reference-new-cand-bb-dusk.png) |
| 14:46:56 | [144656-merged-colour-reference-new-cand-bb-dusk.jpg](144656-merged-colour-reference-new-cand-bb-dusk.jpg) |
| 14:46:57 | [144657-merged-colour-reference-new-cand-castle.jpg](144657-merged-colour-reference-new-cand-castle.jpg) |
| 14:46:57 | [144657-merged-colour-reference-new-cand-castle.png](144657-merged-colour-reference-new-cand-castle.png) |
| 14:46:59 | [144659-merged-colour-reference-new-cand-forest-160.jpg](144659-merged-colour-reference-new-cand-forest-160.jpg) |
| 14:46:59 | [144659-merged-colour-reference-new-cand-forest-160.png](144659-merged-colour-reference-new-cand-forest-160.png) |
| 14:47:00 | [144700-merged-colour-reference-new-cand-forest-205.png](144700-merged-colour-reference-new-cand-forest-205.png) |
| 14:47:01 | [144701-merged-colour-reference-new-cand-forest-205.jpg](144701-merged-colour-reference-new-cand-forest-205.jpg) |
| 14:47:02 | [144702-merged-colour-reference-new-cand-forest-high.png](144702-merged-colour-reference-new-cand-forest-high.png) |
| 14:47:03 | [144703-merged-colour-reference-new-cand-forest-high.jpg](144703-merged-colour-reference-new-cand-forest-high.jpg) |
| 14:47:04 | [144704-merged-colour-reference-new-cand-kalt.png](144704-merged-colour-reference-new-cand-kalt.png) |
| 14:47:05 | [144705-merged-colour-reference-new-cand-kalt.jpg](144705-merged-colour-reference-new-cand-kalt.jpg) |
| 14:47:06 | [144706-merged-colour-reference-new-cand-vaduz-dusk.png](144706-merged-colour-reference-new-cand-vaduz-dusk.png) |
| 14:47:07 | [144707-merged-colour-reference-new-cand-vaduz-dusk.jpg](144707-merged-colour-reference-new-cand-vaduz-dusk.jpg) |
| 14:47:07 | [144707-merged-colour-reference-new-coast.png](144707-merged-colour-reference-new-coast.png) |
| 14:47:08 | [144708-merged-colour-reference-new-coast.jpg](144708-merged-colour-reference-new-coast.jpg) |
| 14:47:09 | [144709-merged-colour-reference-new-diag-overcast-dry.jpg](144709-merged-colour-reference-new-diag-overcast-dry.jpg) |
| 14:47:09 | [144709-merged-colour-reference-new-diag-overcast-dry.png](144709-merged-colour-reference-new-diag-overcast-dry.png) |
| 14:47:10 | [144710-merged-colour-reference-new-diag-overcast-wet.png](144710-merged-colour-reference-new-diag-overcast-wet.png) |
| 14:47:11 | [144711-merged-colour-reference-new-diag-overcast-wet.jpg](144711-merged-colour-reference-new-diag-overcast-wet.jpg) |
| 14:47:11 | [144711-merged-colour-reference-new-diag-rain-dry.png](144711-merged-colour-reference-new-diag-rain-dry.png) |
| 14:47:12 | [144712-merged-colour-reference-new-diag-rain-dry.jpg](144712-merged-colour-reference-new-diag-rain-dry.jpg) |
| 14:47:13 | [144713-merged-colour-reference-new-diag-rain-steep.png](144713-merged-colour-reference-new-diag-rain-steep.png) |
| 14:47:14 | [144714-merged-colour-reference-new-diag-rain-steep.jpg](144714-merged-colour-reference-new-diag-rain-steep.jpg) |
| 14:47:15 | [144715-merged-colour-reference-new-forest-road.jpg](144715-merged-colour-reference-new-forest-road.jpg) |
| 14:47:15 | [144715-merged-colour-reference-new-forest-road.png](144715-merged-colour-reference-new-forest-road.png) |
| 14:47:16 | [144716-merged-colour-reference-new-golden-hour.jpg](144716-merged-colour-reference-new-golden-hour.jpg) |
| 14:47:16 | [144716-merged-colour-reference-new-golden-hour.png](144716-merged-colour-reference-new-golden-hour.png) |
| 14:47:18 | [144718-merged-colour-reference-new-night.jpg](144718-merged-colour-reference-new-night.jpg) |
| 14:47:18 | [144718-merged-colour-reference-new-night.png](144718-merged-colour-reference-new-night.png) |
| 14:47:20 | [144720-merged-colour-reference-new-rain.jpg](144720-merged-colour-reference-new-rain.jpg) |
| 14:47:20 | [144720-merged-colour-reference-new-rain.png](144720-merged-colour-reference-new-rain.png) |
| 14:47:22 | [144722-merged-colour-reference-new-teide.jpg](144722-merged-colour-reference-new-teide.jpg) |
| 14:47:22 | [144722-merged-colour-reference-new-teide.png](144722-merged-colour-reference-new-teide.png) |
| 14:47:23 | [144723-merged-colour-reference-new-town-noon.png](144723-merged-colour-reference-new-town-noon.png) |
| 14:47:24 | [144724-merged-colour-reference-new-town-noon.jpg](144724-merged-colour-reference-new-town-noon.jpg) |
| 14:47:52 | [144752-grid-worlds-valois-after9-valois-side-after.jpg](144752-grid-worlds-valois-after9-valois-side-after.jpg) |
| 14:48:08 | [144808-grid-worlds-valois-after9-valois-low-after.jpg](144808-grid-worlds-valois-after9-valois-low-after.jpg) |
| 14:48:24 | [144824-grid-worlds-valois-after9-valois-hud-after.jpg](144824-grid-worlds-valois-after9-valois-hud-after.jpg) |
| 14:49:21 | [144921-o16-o16-before-marge-x-photo-hills-frames.png](144921-o16-o16-before-marge-x-photo-hills-frames.png) |
| 14:50:14 | [145014-colour-2026-12-22-no-target-yet-forest-road.jpg](145014-colour-2026-12-22-no-target-yet-forest-road.jpg) |
| 14:50:35 | [145035-colour-2026-12-22-no-target-yet-town-noon.jpg](145035-colour-2026-12-22-no-target-yet-town-noon.jpg) |
| 14:50:52 | [145052-colour-2026-12-22-no-target-yet-coast.jpg](145052-colour-2026-12-22-no-target-yet-coast.jpg) |
| 14:51:10 | [145110-colour-2026-12-22-no-target-yet-teide.jpg](145110-colour-2026-12-22-no-target-yet-teide.jpg) |
| 14:51:29 | [145129-colour-2026-12-22-no-target-yet-rain.jpg](145129-colour-2026-12-22-no-target-yet-rain.jpg) |
| 14:51:48 | [145148-colour-2026-12-22-no-target-yet-golden-hour.jpg](145148-colour-2026-12-22-no-target-yet-golden-hour.jpg) |
| 14:52:11 | [145211-colour-2026-12-22-no-target-yet-night.jpg](145211-colour-2026-12-22-no-target-yet-night.jpg) |
| 14:54:43 | [145443-o16-o16-before-marge-x-photo-forest-frames.png](145443-o16-o16-before-marge-x-photo-forest-frames.png) |
| 15:00:03 | [150003-o16-o16-before-marge-x-photo-valley-frames.png](150003-o16-o16-before-marge-x-photo-valley-frames.png) |
| 15:05:15 | [150515-o16-o16-before-marge-x-uncapped-photo-hills-frames.png](150515-o16-o16-before-marge-x-uncapped-photo-hills-frames.png) |
| 15:10:37 | [151037-o16-o16-before-marge-x-uncapped-photo-forest-frames.png](151037-o16-o16-before-marge-x-uncapped-photo-forest-frames.png) |
| 15:19:28 | [151928-2026-12-22-plants-close-trees-beech-summer-before.jpg](151928-2026-12-22-plants-close-trees-beech-summer-before.jpg) |
| 15:19:56 | [151956-2026-12-22-plants-close-trees-beech-summer-after.jpg](151956-2026-12-22-plants-close-trees-beech-summer-after.jpg) |
| 15:20:23 | [152023-2026-12-22-plants-close-trees-beech-winter-before.jpg](152023-2026-12-22-plants-close-trees-beech-winter-before.jpg) |
| 15:20:51 | [152051-2026-12-22-plants-close-trees-beech-winter-after.jpg](152051-2026-12-22-plants-close-trees-beech-winter-after.jpg) |
| 15:21:18 | [152118-2026-12-22-plants-close-trees-spruce-summer-before.jpg](152118-2026-12-22-plants-close-trees-spruce-summer-before.jpg) |
| 15:21:46 | [152146-2026-12-22-plants-close-trees-spruce-summer-after.jpg](152146-2026-12-22-plants-close-trees-spruce-summer-after.jpg) |
| 15:22:13 | [152213-2026-12-22-plants-close-trees-spruce-winter-before.jpg](152213-2026-12-22-plants-close-trees-spruce-winter-before.jpg) |
| 15:22:41 | [152241-2026-12-22-plants-close-trees-spruce-winter-after.jpg](152241-2026-12-22-plants-close-trees-spruce-winter-after.jpg) |
| 15:23:08 | [152308-2026-12-22-plants-close-trees-forest-ride-before.jpg](152308-2026-12-22-plants-close-trees-forest-ride-before.jpg) |
| 15:23:20 | [152320-2026-12-22-plants-close-trees-forest-ride-before.mp4](152320-2026-12-22-plants-close-trees-forest-ride-before.mp4) |
| 15:24:01 | [152401-2026-12-22-plants-close-trees-forest-ride-after.jpg](152401-2026-12-22-plants-close-trees-forest-ride-after.jpg) |
| 15:24:16 | [152416-2026-12-22-plants-close-trees-forest-ride-after.mp4](152416-2026-12-22-plants-close-trees-forest-ride-after.mp4) |
| 15:25:10 | [152510-2026-12-22-plants-close-trees-pine-tenerife-before.jpg](152510-2026-12-22-plants-close-trees-pine-tenerife-before.jpg) |
| 15:25:56 | [152556-2026-12-22-plants-close-trees-pine-tenerife-after.jpg](152556-2026-12-22-plants-close-trees-pine-tenerife-after.jpg) |
| 15:27:04 | [152704-grid-worlds-valois-after9b-valois-side-after.jpg](152704-grid-worlds-valois-after9b-valois-side-after.jpg) |
| 15:27:06 | [152706-2026-12-22-plants-close-trees-beech-summer-t2-vs-now-compare.jpg](152706-2026-12-22-plants-close-trees-beech-summer-t2-vs-now-compare.jpg) |
| 15:27:06 | [152706-2026-12-22-plants-close-trees-beech-winter-t2-vs-now-compare.jpg](152706-2026-12-22-plants-close-trees-beech-winter-t2-vs-now-compare.jpg) |
| 15:27:07 | [152707-2026-12-22-plants-close-trees-spruce-summer-t2-vs-now-compare.jpg](152707-2026-12-22-plants-close-trees-spruce-summer-t2-vs-now-compare.jpg) |
| 15:27:08 | [152708-2026-12-22-plants-close-trees-spruce-winter-t2-vs-now-compare.jpg](152708-2026-12-22-plants-close-trees-spruce-winter-t2-vs-now-compare.jpg) |
| 15:27:09 | [152709-2026-12-22-plants-close-trees-pine-tenerife-t2-vs-now-compare.jpg](152709-2026-12-22-plants-close-trees-pine-tenerife-t2-vs-now-compare.jpg) |
| 15:27:19 | [152719-grid-worlds-valois-after9b-valois-low-after.jpg](152719-grid-worlds-valois-after9b-valois-low-after.jpg) |
| 15:27:38 | [152738-grid-worlds-valois-after9b-valois-hud-after.jpg](152738-grid-worlds-valois-after9b-valois-hud-after.jpg) |
| 15:27:59 | [152759-grid-worlds-valois-compare-valois-side-before-after.jpg](152759-grid-worlds-valois-compare-valois-side-before-after.jpg) |
| 15:28:00 | [152800-grid-worlds-valois-compare-valois-low-before-after.jpg](152800-grid-worlds-valois-compare-valois-low-before-after.jpg) |
| 15:30:59 | [153059-merged-crn-r2-r2-bb.jpg](153059-merged-crn-r2-r2-bb.jpg) |
| 15:30:59 | [153059-merged-crn-r2-r2-bb.png](153059-merged-crn-r2-r2-bb.png) |
| 15:31:00 | [153100-merged-crn-r2-r2-forest.jpg](153100-merged-crn-r2-r2-forest.jpg) |
| 15:31:00 | [153100-merged-crn-r2-r2-forest.png](153100-merged-crn-r2-r2-forest.png) |
| 15:31:02 | [153102-merged-crn-r2-r2-kalt.png](153102-merged-crn-r2-r2-kalt.png) |
| 15:31:03 | [153103-merged-crn-r2-r2-kalt.jpg](153103-merged-crn-r2-r2-kalt.jpg) |
| 15:31:03 | [153103-merged-crn-r2-r2-vaduz.png](153103-merged-crn-r2-r2-vaduz.png) |
| 15:31:04 | [153104-merged-crn-r2-r2-vaduz.jpg](153104-merged-crn-r2-r2-vaduz.jpg) |
| 15:31:33 | [153133-colour-reference-new-rain.jpg](153133-colour-reference-new-rain.jpg) |
| 15:31:33 | [153133-colour-reference-new-rain.png](153133-colour-reference-new-rain.png) |
| 15:43:02 | [154302-2026-12-22-plants-close-trees-season-swap-season-swap-close-off.jpg](154302-2026-12-22-plants-close-trees-season-swap-season-swap-close-off.jpg) |
| 15:43:12 | [154312-2026-12-22-plants-close-trees-season-swap-season-swap-close-off.mp4](154312-2026-12-22-plants-close-trees-season-swap-season-swap-close-off.mp4) |
| 15:43:56 | [154356-2026-12-22-plants-close-trees-season-swap-season-swap-close-on.jpg](154356-2026-12-22-plants-close-trees-season-swap-season-swap-close-on.jpg) |
| 15:44:09 | [154409-2026-12-22-plants-close-trees-season-swap-season-swap-close-on.mp4](154409-2026-12-22-plants-close-trees-season-swap-season-swap-close-on.mp4) |
| 15:44:38 | [154438-2026-12-22-plants-close-trees-season-swap-season-swap-gap-off-top-on-bottom.jpg](154438-2026-12-22-plants-close-trees-season-swap-season-swap-gap-off-top-on-bottom.jpg) |
| 15:44:51 | [154451-leela-OCW-navi-h3-before-navi-h3-before-settings.jpg](154451-leela-OCW-navi-h3-before-navi-h3-before-settings.jpg) |
| 15:45:19 | [154519-leela-OCW-navi-h3-before-navi-h3-before-navi-ride.jpg](154519-leela-OCW-navi-h3-before-navi-h3-before-navi-ride.jpg) |
| 15:52:24 | [155224-colour-2026-12-22-after-main-merge-snow-forest.jpg](155224-colour-2026-12-22-after-main-merge-snow-forest.jpg) |
| 15:52:43 | [155243-colour-2026-12-22-after-main-merge-snow-hill.jpg](155243-colour-2026-12-22-after-main-merge-snow-hill.jpg) |
| 15:53:00 | [155300-colour-2026-12-22-after-main-merge-green-hills.jpg](155300-colour-2026-12-22-after-main-merge-green-hills.jpg) |
| 15:53:30 | [155330-colour-2026-12-22-after-main-merge-snow-dusk.jpg](155330-colour-2026-12-22-after-main-merge-snow-dusk.jpg) |
| 15:53:53 | [155353-colour-2026-12-22-after-main-merge-snowfall.jpg](155353-colour-2026-12-22-after-main-merge-snowfall.jpg) |
| 15:54:04 | [155404-colour-2026-12-22-after-main-merge-dry-summit.jpg](155404-colour-2026-12-22-after-main-merge-dry-summit.jpg) |
| 15:54:30 | [155430-colour-2026-12-22-after-main-merge-village-low-sun.jpg](155430-colour-2026-12-22-after-main-merge-village-low-sun.jpg) |
| 15:55:05 | [155505-o16-o16-before-marge-x-uncapped-photo-valley-frames.png](155505-o16-o16-before-marge-x-uncapped-photo-valley-frames.png) |
| 15:55:15 | [155515-colour-2026-12-22-after-main-merge-forest-road.jpg](155515-colour-2026-12-22-after-main-merge-forest-road.jpg) |
| 15:55:16 | [155516-o16-o16-photos-before-marge-chase-chase-01-preview.jpg](155516-o16-o16-photos-before-marge-chase-chase-01-preview.jpg) |
| 15:55:55 | [155555-colour-2026-12-22-after-main-merge-town-noon.jpg](155555-colour-2026-12-22-after-main-merge-town-noon.jpg) |
| 15:56:25 | [155625-o16-o16-photos-before-marge-chase-chase-02-photographer.jpg](155625-o16-o16-photos-before-marge-chase-chase-02-photographer.jpg) |
| 15:56:28 | [155628-o16-o16-photos-before-marge-chase-chase-03-photographer.jpg](155628-o16-o16-photos-before-marge-chase-chase-03-photographer.jpg) |
| 15:56:30 | [155630-colour-2026-12-22-after-main-merge-coast.jpg](155630-colour-2026-12-22-after-main-merge-coast.jpg) |
| 15:56:32 | [155632-o16-o16-photos-before-marge-chase-chase-04-preview.jpg](155632-o16-o16-photos-before-marge-chase-chase-04-preview.jpg) |
| 15:56:53 | [155653-colour-2026-12-22-after-main-merge-teide.jpg](155653-colour-2026-12-22-after-main-merge-teide.jpg) |
| 15:57:20 | [155720-colour-2026-12-22-after-main-merge-rain.jpg](155720-colour-2026-12-22-after-main-merge-rain.jpg) |
| 15:57:44 | [155744-colour-2026-12-22-after-main-merge-golden-hour.jpg](155744-colour-2026-12-22-after-main-merge-golden-hour.jpg) |
| 15:58:31 | [155831-o16-o16-photos-before-marge-chase-chase-05-photographer.jpg](155831-o16-o16-photos-before-marge-chase-chase-05-photographer.jpg) |
| 15:58:34 | [155834-o16-o16-photos-before-marge-chase-chase-06-photographer.jpg](155834-o16-o16-photos-before-marge-chase-chase-06-photographer.jpg) |
| 15:58:36 | [155836-colour-2026-12-22-after-main-merge-night.jpg](155836-colour-2026-12-22-after-main-merge-night.jpg) |
| 15:58:38 | [155838-o16-o16-photos-before-marge-chase-chase-07-preview.jpg](155838-o16-o16-photos-before-marge-chase-chase-07-preview.jpg) |
| 15:58:42 | [155842-colour-2026-12-22-after-main-merge-grade-snow-forest-after.jpg](155842-colour-2026-12-22-after-main-merge-grade-snow-forest-after.jpg) |
| 15:58:42 | [155842-colour-2026-12-22-after-main-merge-grade-snow-forest-pair.jpg](155842-colour-2026-12-22-after-main-merge-grade-snow-forest-pair.jpg) |
| 15:58:43 | [155843-colour-2026-12-22-after-main-merge-grade-snow-hill-after.jpg](155843-colour-2026-12-22-after-main-merge-grade-snow-hill-after.jpg) |
| 15:58:43 | [155843-colour-2026-12-22-after-main-merge-grade-snow-hill-pair.jpg](155843-colour-2026-12-22-after-main-merge-grade-snow-hill-pair.jpg) |
| 15:58:45 | [155845-colour-2026-12-22-after-main-merge-grade-green-hills-after.jpg](155845-colour-2026-12-22-after-main-merge-grade-green-hills-after.jpg) |
| 15:58:45 | [155845-colour-2026-12-22-after-main-merge-grade-green-hills-pair.jpg](155845-colour-2026-12-22-after-main-merge-grade-green-hills-pair.jpg) |
| 15:58:46 | [155846-colour-2026-12-22-after-main-merge-grade-snow-dusk-after.jpg](155846-colour-2026-12-22-after-main-merge-grade-snow-dusk-after.jpg) |
| 15:58:46 | [155846-colour-2026-12-22-after-main-merge-grade-snow-dusk-pair.jpg](155846-colour-2026-12-22-after-main-merge-grade-snow-dusk-pair.jpg) |
| 15:58:47 | [155847-colour-2026-12-22-after-main-merge-grade-snowfall-after.jpg](155847-colour-2026-12-22-after-main-merge-grade-snowfall-after.jpg) |
| 15:58:47 | [155847-colour-2026-12-22-after-main-merge-grade-snowfall-pair.jpg](155847-colour-2026-12-22-after-main-merge-grade-snowfall-pair.jpg) |
| 15:58:48 | [155848-colour-2026-12-22-after-main-merge-grade-dry-summit-after.jpg](155848-colour-2026-12-22-after-main-merge-grade-dry-summit-after.jpg) |
| 15:58:48 | [155848-colour-2026-12-22-after-main-merge-grade-dry-summit-pair.jpg](155848-colour-2026-12-22-after-main-merge-grade-dry-summit-pair.jpg) |
| 15:58:49 | [155849-colour-2026-12-22-after-main-merge-grade-village-low-sun-after.jpg](155849-colour-2026-12-22-after-main-merge-grade-village-low-sun-after.jpg) |
| 15:58:49 | [155849-colour-2026-12-22-after-main-merge-grade-village-low-sun-pair.jpg](155849-colour-2026-12-22-after-main-merge-grade-village-low-sun-pair.jpg) |
| 16:00:09 | [160009-o16-o16-photos-before-marge-end.jpg](160009-o16-o16-photos-before-marge-end.jpg) |
| 16:00:09 | [160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-1.jpg](160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-1.jpg) |
| 16:00:09 | [160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-2.jpg](160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-2.jpg) |
| 16:00:09 | [160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-3.jpg](160009-o16-o16-photos-before-marge-photos-2026-12-22-15-55-freeride-2-photo-3.jpg) |
| 16:33:14 | [163314-perf-o1-base-uncapped-bevy-r1-town-frames.png](163314-perf-o1-base-uncapped-bevy-r1-town-frames.png) |
| 16:35:03 | [163503-perf-o1-base-uncapped-s1-64-r1-town-frames.png](163503-perf-o1-base-uncapped-s1-64-r1-town-frames.png) |
| 16:36:51 | [163651-perf-o1-base-uncapped-s32-128-r1-town-frames.png](163651-perf-o1-base-uncapped-s32-128-r1-town-frames.png) |
| 16:38:41 | [163841-perf-o1-base-uncapped-bevy-r2-town-frames.png](163841-perf-o1-base-uncapped-bevy-r2-town-frames.png) |
| 16:40:28 | [164028-perf-o1-base-uncapped-s1-64-r2-town-frames.png](164028-perf-o1-base-uncapped-s1-64-r2-town-frames.png) |
| 16:42:19 | [164219-perf-o1-base-uncapped-s32-128-r2-town-frames.png](164219-perf-o1-base-uncapped-s32-128-r2-town-frames.png) |
| 16:44:08 | [164408-perf-o1-base-uncapped-bevy-r3-town-frames.png](164408-perf-o1-base-uncapped-bevy-r3-town-frames.png) |
| 16:45:58 | [164558-perf-o1-base-uncapped-s1-64-r3-town-frames.png](164558-perf-o1-base-uncapped-s1-64-r3-town-frames.png) |
| 16:47:52 | [164752-perf-o1-base-uncapped-s32-128-r3-town-frames.png](164752-perf-o1-base-uncapped-s32-128-r3-town-frames.png) |
| 16:50:17 | [165017-perf-o1-base-capped-bevy-r1-town-frames.png](165017-perf-o1-base-capped-bevy-r1-town-frames.png) |
| 16:56:21 | [165621-perf-o1-base3-capped-bevy-r1-town-frames.png](165621-perf-o1-base3-capped-bevy-r1-town-frames.png) |
| 16:57:29 | [165729-perf-o1-base3-capped-bevy-r2-town-frames.png](165729-perf-o1-base3-capped-bevy-r2-town-frames.png) |
| 16:59:13 | [165913-perf-o1-base3-capped-bevy-r3-town-frames.png](165913-perf-o1-base3-capped-bevy-r3-town-frames.png) |
| 17:01:33 | [170133-perf-o1-base3-uncapped-bevy-r1-town-frames.png](170133-perf-o1-base3-uncapped-bevy-r1-town-frames.png) |
| 17:03:06 | [170306-colour-2026-12-22-baseline-2-snow-forest.jpg](170306-colour-2026-12-22-baseline-2-snow-forest.jpg) |
| 17:03:18 | [170318-perf-o1-base3-uncapped-bevy-r2-town-frames.png](170318-perf-o1-base3-uncapped-bevy-r2-town-frames.png) |
| 17:03:26 | [170326-colour-2026-12-22-baseline-2-snow-hill.jpg](170326-colour-2026-12-22-baseline-2-snow-hill.jpg) |
| 17:03:48 | [170348-colour-2026-12-22-baseline-2-green-hills.jpg](170348-colour-2026-12-22-baseline-2-green-hills.jpg) |
| 17:04:20 | [170420-colour-2026-12-22-baseline-2-snow-dusk.jpg](170420-colour-2026-12-22-baseline-2-snow-dusk.jpg) |
| 17:04:42 | [170442-colour-2026-12-22-baseline-2-snowfall.jpg](170442-colour-2026-12-22-baseline-2-snowfall.jpg) |
| 17:04:46 | [170446-road-lod-high-town-ride-high-full.jpg](170446-road-lod-high-town-ride-high-full.jpg) |
| 17:04:58 | [170458-colour-2026-12-22-baseline-2-dry-summit.jpg](170458-colour-2026-12-22-baseline-2-dry-summit.jpg) |
| 17:05:07 | [170507-perf-o1-base3-uncapped-bevy-r3-town-frames.png](170507-perf-o1-base3-uncapped-bevy-r3-town-frames.png) |
| 17:05:12 | [170512-road-lod-high-town-ride-high-auto.jpg](170512-road-lod-high-town-ride-high-auto.jpg) |
| 17:05:20 | [170520-colour-2026-12-22-baseline-2-village-low-sun.jpg](170520-colour-2026-12-22-baseline-2-village-low-sun.jpg) |
| 17:05:23 | [170523-colour-2026-12-22-baseline-2-grade-snow-forest-after.jpg](170523-colour-2026-12-22-baseline-2-grade-snow-forest-after.jpg) |
| 17:05:23 | [170523-colour-2026-12-22-baseline-2-grade-snow-forest-triptych.jpg](170523-colour-2026-12-22-baseline-2-grade-snow-forest-triptych.jpg) |
| 17:05:24 | [170524-colour-2026-12-22-baseline-2-grade-snow-hill-after.jpg](170524-colour-2026-12-22-baseline-2-grade-snow-hill-after.jpg) |
| 17:05:24 | [170524-colour-2026-12-22-baseline-2-grade-snow-hill-triptych.jpg](170524-colour-2026-12-22-baseline-2-grade-snow-hill-triptych.jpg) |
| 17:05:26 | [170526-colour-2026-12-22-baseline-2-grade-green-hills-after.jpg](170526-colour-2026-12-22-baseline-2-grade-green-hills-after.jpg) |
| 17:05:26 | [170526-colour-2026-12-22-baseline-2-grade-green-hills-triptych.jpg](170526-colour-2026-12-22-baseline-2-grade-green-hills-triptych.jpg) |
| 17:05:27 | [170527-colour-2026-12-22-baseline-2-grade-snow-dusk-after.jpg](170527-colour-2026-12-22-baseline-2-grade-snow-dusk-after.jpg) |
| 17:05:27 | [170527-colour-2026-12-22-baseline-2-grade-snow-dusk-triptych.jpg](170527-colour-2026-12-22-baseline-2-grade-snow-dusk-triptych.jpg) |
| 17:05:29 | [170529-colour-2026-12-22-baseline-2-grade-snowfall-after.jpg](170529-colour-2026-12-22-baseline-2-grade-snowfall-after.jpg) |
| 17:05:29 | [170529-colour-2026-12-22-baseline-2-grade-snowfall-triptych.jpg](170529-colour-2026-12-22-baseline-2-grade-snowfall-triptych.jpg) |
| 17:05:31 | [170531-colour-2026-12-22-baseline-2-grade-dry-summit-after.jpg](170531-colour-2026-12-22-baseline-2-grade-dry-summit-after.jpg) |
| 17:05:31 | [170531-colour-2026-12-22-baseline-2-grade-dry-summit-triptych.jpg](170531-colour-2026-12-22-baseline-2-grade-dry-summit-triptych.jpg) |
| 17:05:32 | [170532-colour-2026-12-22-baseline-2-grade-village-low-sun-after.jpg](170532-colour-2026-12-22-baseline-2-grade-village-low-sun-after.jpg) |
| 17:05:32 | [170532-colour-2026-12-22-baseline-2-grade-village-low-sun-triptych.jpg](170532-colour-2026-12-22-baseline-2-grade-village-low-sun-triptych.jpg) |
| 17:05:51 | [170551-colour-2026-12-22-baseline-2-textures-snow-forest.jpg](170551-colour-2026-12-22-baseline-2-textures-snow-forest.jpg) |
| 17:05:59 | [170559-road-lod-high-town-air-high-full.jpg](170559-road-lod-high-town-air-high-full.jpg) |
| 17:06:03 | [170603-colour-2026-12-22-baseline-2-textures-snow-hill.jpg](170603-colour-2026-12-22-baseline-2-textures-snow-hill.jpg) |
| 17:06:18 | [170618-colour-2026-12-22-baseline-2-textures-green-hills.jpg](170618-colour-2026-12-22-baseline-2-textures-green-hills.jpg) |
| 17:06:46 | [170646-road-lod-high-town-air-high-auto.jpg](170646-road-lod-high-town-air-high-auto.jpg) |
| 17:06:53 | [170653-colour-2026-12-22-baseline-2-textures-snow-dusk.jpg](170653-colour-2026-12-22-baseline-2-textures-snow-dusk.jpg) |
| 17:07:20 | [170720-colour-2026-12-22-baseline-2-textures-snowfall.jpg](170720-colour-2026-12-22-baseline-2-textures-snowfall.jpg) |
| 17:07:33 | [170733-road-lod-high-bridge-air-high-full.jpg](170733-road-lod-high-bridge-air-high-full.jpg) |
| 17:07:39 | [170739-colour-2026-12-22-baseline-2-textures-dry-summit.jpg](170739-colour-2026-12-22-baseline-2-textures-dry-summit.jpg) |
| 17:08:16 | [170816-colour-2026-12-22-baseline-2-textures-village-low-sun.jpg](170816-colour-2026-12-22-baseline-2-textures-village-low-sun.jpg) |
| 17:08:19 | [170819-road-lod-high-bridge-air-high-auto.jpg](170819-road-lod-high-bridge-air-high-auto.jpg) |
| 17:08:24 | [170824-colour-2026-12-22-baseline-2-textures-grade-snow-forest-after.jpg](170824-colour-2026-12-22-baseline-2-textures-grade-snow-forest-after.jpg) |
| 17:08:24 | [170824-colour-2026-12-22-baseline-2-textures-grade-snow-forest-pair.jpg](170824-colour-2026-12-22-baseline-2-textures-grade-snow-forest-pair.jpg) |
| 17:08:25 | [170825-colour-2026-12-22-baseline-2-textures-grade-snow-hill-after.jpg](170825-colour-2026-12-22-baseline-2-textures-grade-snow-hill-after.jpg) |
| 17:08:25 | [170825-colour-2026-12-22-baseline-2-textures-grade-snow-hill-pair.jpg](170825-colour-2026-12-22-baseline-2-textures-grade-snow-hill-pair.jpg) |
| 17:08:28 | [170828-colour-2026-12-22-baseline-2-textures-grade-green-hills-after.jpg](170828-colour-2026-12-22-baseline-2-textures-grade-green-hills-after.jpg) |
| 17:08:28 | [170828-colour-2026-12-22-baseline-2-textures-grade-green-hills-pair.jpg](170828-colour-2026-12-22-baseline-2-textures-grade-green-hills-pair.jpg) |
| 17:08:29 | [170829-colour-2026-12-22-baseline-2-textures-grade-snow-dusk-after.jpg](170829-colour-2026-12-22-baseline-2-textures-grade-snow-dusk-after.jpg) |
| 17:08:29 | [170829-colour-2026-12-22-baseline-2-textures-grade-snow-dusk-pair.jpg](170829-colour-2026-12-22-baseline-2-textures-grade-snow-dusk-pair.jpg) |
| 17:08:31 | [170831-colour-2026-12-22-baseline-2-textures-grade-snowfall-after.jpg](170831-colour-2026-12-22-baseline-2-textures-grade-snowfall-after.jpg) |
| 17:08:31 | [170831-colour-2026-12-22-baseline-2-textures-grade-snowfall-pair.jpg](170831-colour-2026-12-22-baseline-2-textures-grade-snowfall-pair.jpg) |
| 17:08:32 | [170832-colour-2026-12-22-baseline-2-textures-grade-dry-summit-after.jpg](170832-colour-2026-12-22-baseline-2-textures-grade-dry-summit-after.jpg) |
| 17:08:32 | [170832-colour-2026-12-22-baseline-2-textures-grade-dry-summit-pair.jpg](170832-colour-2026-12-22-baseline-2-textures-grade-dry-summit-pair.jpg) |
| 17:08:33 | [170833-colour-2026-12-22-baseline-2-textures-grade-village-low-sun-after.jpg](170833-colour-2026-12-22-baseline-2-textures-grade-village-low-sun-after.jpg) |
| 17:08:33 | [170833-colour-2026-12-22-baseline-2-textures-grade-village-low-sun-pair.jpg](170833-colour-2026-12-22-baseline-2-textures-grade-village-low-sun-pair.jpg) |
| 17:08:51 | [170851-road-lod-high-mountain-ride-high-full.jpg](170851-road-lod-high-mountain-ride-high-full.jpg) |
| 17:09:22 | [170922-road-lod-high-mountain-ride-high-auto.jpg](170922-road-lod-high-mountain-ride-high-auto.jpg) |
| 17:10:11 | [171011-road-lod-high-mountain-air-high-full.jpg](171011-road-lod-high-mountain-air-high-full.jpg) |
| 17:10:59 | [171059-road-lod-high-mountain-air-high-auto.jpg](171059-road-lod-high-mountain-air-high-auto.jpg) |
| 17:11:55 | [171155-road-lod-high-country-ride-high-full.jpg](171155-road-lod-high-country-ride-high-full.jpg) |
| 17:22:10 | [172210-p11-gradient-check-buenavista-masca-tf-436.png](172210-p11-gradient-check-buenavista-masca-tf-436.png) |
| 17:22:10 | [172210-p11-gradient-check-camino-lomo-del-soldado.png](172210-p11-gradient-check-camino-lomo-del-soldado.png) |
| 17:22:10 | [172210-p11-gradient-check-chio-boca-de-tauce-tf-38.png](172210-p11-gradient-check-chio-boca-de-tauce-tf-38.png) |
| 17:22:10 | [172210-p11-gradient-check-oppenau-zuflucht-oppenauer-steige.png](172210-p11-gradient-check-oppenau-zuflucht-oppenauer-steige.png) |
| 17:22:10 | [172210-p11-gradient-check-schwarzwaldhochstrasse-above-ruhestein-b-500.png](172210-p11-gradient-check-schwarzwaldhochstrasse-above-ruhestein-b-500.png) |
| 17:28:20 | [172820-grid-worlds-put-bf-before-path-dual-045.jpg](172820-grid-worlds-put-bf-before-path-dual-045.jpg) |
| 17:28:38 | [172838-grid-worlds-put-bf-before-path-dual-135.jpg](172838-grid-worlds-put-bf-before-path-dual-135.jpg) |
| 17:28:41 | [172841-perf-o1-ab-capped-base-r1-town-frames.png](172841-perf-o1-ab-capped-base-r1-town-frames.png) |
| 17:28:56 | [172856-grid-worlds-put-bf-before-path-dual-225.jpg](172856-grid-worlds-put-bf-before-path-dual-225.jpg) |
| 17:29:13 | [172913-grid-worlds-put-bf-before-path-dual-315.jpg](172913-grid-worlds-put-bf-before-path-dual-315.jpg) |
| 17:29:31 | [172931-grid-worlds-put-bf-before-track-primary-045.jpg](172931-grid-worlds-put-bf-before-track-primary-045.jpg) |
| 17:29:49 | [172949-grid-worlds-put-bf-before-track-primary-135.jpg](172949-grid-worlds-put-bf-before-track-primary-135.jpg) |
| 17:30:07 | [173007-grid-worlds-put-bf-before-track-primary-225.jpg](173007-grid-worlds-put-bf-before-track-primary-225.jpg) |
| 17:30:25 | [173025-grid-worlds-put-bf-before-track-primary-315.jpg](173025-grid-worlds-put-bf-before-track-primary-315.jpg) |
| 17:30:28 | [173028-perf-o1-ab-capped-new-r1-town-frames.png](173028-perf-o1-ab-capped-new-r1-town-frames.png) |
| 17:30:45 | [173045-grid-worlds-put-bf-after-path-dual-045.jpg](173045-grid-worlds-put-bf-after-path-dual-045.jpg) |
| 17:31:02 | [173102-grid-worlds-put-bf-after-path-dual-135.jpg](173102-grid-worlds-put-bf-after-path-dual-135.jpg) |
| 17:31:20 | [173120-grid-worlds-put-bf-after-path-dual-225.jpg](173120-grid-worlds-put-bf-after-path-dual-225.jpg) |
| 17:31:37 | [173137-grid-worlds-put-bf-after-path-dual-315.jpg](173137-grid-worlds-put-bf-after-path-dual-315.jpg) |
| 17:31:55 | [173155-grid-worlds-put-bf-after-track-primary-045.jpg](173155-grid-worlds-put-bf-after-track-primary-045.jpg) |
| 17:32:12 | [173212-grid-worlds-put-bf-after-track-primary-135.jpg](173212-grid-worlds-put-bf-after-track-primary-135.jpg) |
| 17:32:24 | [173224-perf-o1-ab-capped-base-r2-town-frames.png](173224-perf-o1-ab-capped-base-r2-town-frames.png) |
| 17:32:30 | [173230-grid-worlds-put-bf-after-track-primary-225.jpg](173230-grid-worlds-put-bf-after-track-primary-225.jpg) |
| 17:32:48 | [173248-grid-worlds-put-bf-after-track-primary-315.jpg](173248-grid-worlds-put-bf-after-track-primary-315.jpg) |
| 17:33:21 | [173321-grid-worlds-put-compare-andorra-path-under-track.jpg](173321-grid-worlds-put-compare-andorra-path-under-track.jpg) |
| 17:33:21 | [173321-grid-worlds-put-compare-bf-path-under-dual-carriageway.jpg](173321-grid-worlds-put-compare-bf-path-under-dual-carriageway.jpg) |
| 17:33:21 | [173321-grid-worlds-put-compare-bf-track-under-primary.jpg](173321-grid-worlds-put-compare-bf-track-under-primary.jpg) |
| 17:34:18 | [173418-perf-o1-ab-capped-new-r2-town-frames.png](173418-perf-o1-ab-capped-new-r2-town-frames.png) |
| 17:36:05 | [173605-perf-o1-ab-capped-base-r3-town-frames.png](173605-perf-o1-ab-capped-base-r3-town-frames.png) |
| 17:37:51 | [173751-perf-o1-ab-capped-new-r3-town-frames.png](173751-perf-o1-ab-capped-new-r3-town-frames.png) |
| 17:39:43 | [173943-perf-o1-ab-uncapped-base-r1-town-frames.png](173943-perf-o1-ab-uncapped-base-r1-town-frames.png) |
| 17:41:31 | [174131-perf-o1-ab-uncapped-new-r1-town-frames.png](174131-perf-o1-ab-uncapped-new-r1-town-frames.png) |
| 17:43:19 | [174319-perf-o1-ab-uncapped-base-r2-town-frames.png](174319-perf-o1-ab-uncapped-base-r2-town-frames.png) |
| 17:45:11 | [174511-perf-o1-ab-uncapped-new-r2-town-frames.png](174511-perf-o1-ab-uncapped-new-r2-town-frames.png) |
| 17:46:55 | [174655-perf-o1-ab-uncapped-base-r3-town-frames.png](174655-perf-o1-ab-uncapped-base-r3-town-frames.png) |
| 17:48:39 | [174839-perf-o1-ab-uncapped-new-r3-town-frames.png](174839-perf-o1-ab-uncapped-new-r3-town-frames.png) |
| 17:54:22 | [175422-2026-12-22-parked-cars-2-before-parked-xa-r.jpg](175422-2026-12-22-parked-cars-2-before-parked-xa-r.jpg) |
| 17:55:00 | [175500-2026-12-22-parked-cars-2-before-parked-xa-l.jpg](175500-2026-12-22-parked-cars-2-before-parked-xa-l.jpg) |
| 17:55:45 | [175545-2026-12-22-parked-cars-2-before-parked-xb-r.jpg](175545-2026-12-22-parked-cars-2-before-parked-xb-r.jpg) |
| 17:56:35 | [175635-2026-12-22-parked-cars-2-before-parked-xb-l.jpg](175635-2026-12-22-parked-cars-2-before-parked-xb-l.jpg) |
| 17:57:15 | [175715-2026-12-22-parked-cars-2-before-parked-xc-r.jpg](175715-2026-12-22-parked-cars-2-before-parked-xc-r.jpg) |
| 17:58:03 | [175803-2026-12-22-parked-cars-2-before-parked-xc-l.jpg](175803-2026-12-22-parked-cars-2-before-parked-xc-l.jpg) |
| 17:58:51 | [175851-2026-12-22-parked-cars-2-before-parked-xd-r.jpg](175851-2026-12-22-parked-cars-2-before-parked-xd-r.jpg) |
| 17:59:45 | [175945-2026-12-22-parked-cars-2-before-parked-xd-l.jpg](175945-2026-12-22-parked-cars-2-before-parked-xd-l.jpg) |
| 18:31:37 | [183137-navi-h3-settings-page.jpg](183137-navi-h3-settings-page.jpg) |
| 18:32:08 | [183208-navi-h3-navi-ride-6.jpg](183208-navi-h3-navi-ride-6.jpg) |
| 18:32:34 | [183234-navi-h3-settings-list.jpg](183234-navi-h3-settings-list.jpg) |
| 18:33:00 | [183300-navi-h3-settings-screen.jpg](183300-navi-h3-settings-screen.jpg) |
| 18:33:26 | [183326-navi-h3-settings-fields.jpg](183326-navi-h3-settings-fields.jpg) |
| 18:33:51 | [183351-navi-h3-settings-values.jpg](183351-navi-h3-settings-values.jpg) |
| 18:34:22 | [183422-navi-h3-navi-ride-4.jpg](183422-navi-h3-navi-ride-4.jpg) |
| 18:34:54 | [183454-navi-h3-navi-own-1.jpg](183454-navi-h3-navi-own-1.jpg) |
| 18:35:25 | [183525-navi-h3-navi-own-2.jpg](183525-navi-h3-navi-own-2.jpg) |
| 18:35:56 | [183556-navi-h3-navi-own-8.jpg](183556-navi-h3-navi-own-8.jpg) |
| 18:50:11 | [185011-perf-o1-ab2-capped-base-r1-town-frames.png](185011-perf-o1-ab2-capped-base-r1-town-frames.png) |
| 18:50:23 | [185023-wet-road-run1-after-cobbles-rain-ambient.png](185023-wet-road-run1-after-cobbles-rain-ambient.png) |
| 18:50:24 | [185024-wet-road-run1-after-cobbles-rain-dry.png](185024-wet-road-run1-after-cobbles-rain-dry.png) |
| 18:50:24 | [185024-wet-road-run1-after-cobbles-rain-sky.png](185024-wet-road-run1-after-cobbles-rain-sky.png) |
| 18:50:25 | [185025-wet-road-run1-after-cobbles-sun-ambient.png](185025-wet-road-run1-after-cobbles-sun-ambient.png) |
| 18:50:25 | [185025-wet-road-run1-after-cobbles-sun-dry.png](185025-wet-road-run1-after-cobbles-sun-dry.png) |
| 18:50:26 | [185026-wet-road-run1-after-cobbles-sun-sky.png](185026-wet-road-run1-after-cobbles-sun-sky.png) |
| 18:50:26 | [185026-wet-road-run1-after-low-sun-evening-ambient.png](185026-wet-road-run1-after-low-sun-evening-ambient.png) |
| 18:50:27 | [185027-wet-road-run1-after-low-sun-evening-dry.png](185027-wet-road-run1-after-low-sun-evening-dry.png) |
| 18:50:28 | [185028-wet-road-run1-after-low-sun-evening-sky.png](185028-wet-road-run1-after-low-sun-evening-sky.png) |
| 18:50:28 | [185028-wet-road-run1-after-rain-ambient.png](185028-wet-road-run1-after-rain-ambient.png) |
| 18:50:28 | [185028-wet-road-run1-after-rain-dry.png](185028-wet-road-run1-after-rain-dry.png) |
| 18:50:29 | [185029-wet-road-run1-after-rain-sky.png](185029-wet-road-run1-after-rain-sky.png) |
| 18:50:30 | [185030-wet-road-run1-after-town-night-clear-ambient.png](185030-wet-road-run1-after-town-night-clear-ambient.png) |
| 18:50:30 | [185030-wet-road-run1-after-town-night-clear-dry.png](185030-wet-road-run1-after-town-night-clear-dry.png) |
| 18:50:31 | [185031-wet-road-run1-after-town-night-clear-sky.png](185031-wet-road-run1-after-town-night-clear-sky.png) |
| 18:50:32 | [185032-wet-road-run1-after-town-night-rain-ambient.png](185032-wet-road-run1-after-town-night-rain-ambient.png) |
| 18:50:32 | [185032-wet-road-run1-after-town-night-rain-dry.png](185032-wet-road-run1-after-town-night-rain-dry.png) |
| 18:50:33 | [185033-wet-road-run1-after-town-night-rain-sky.png](185033-wet-road-run1-after-town-night-rain-sky.png) |
| 18:50:33 | [185033-wet-road-run1-after-vaduz-day-ambient.png](185033-wet-road-run1-after-vaduz-day-ambient.png) |
| 18:50:34 | [185034-wet-road-run1-after-vaduz-day-dry.png](185034-wet-road-run1-after-vaduz-day-dry.png) |
| 18:50:34 | [185034-wet-road-run1-after-vaduz-day-none.png](185034-wet-road-run1-after-vaduz-day-none.png) |
| 18:50:35 | [185035-wet-road-run1-after-vaduz-day-sky.png](185035-wet-road-run1-after-vaduz-day-sky.png) |
| 18:50:36 | [185036-wet-road-run1-after-vaduz-dusk-ambient.png](185036-wet-road-run1-after-vaduz-dusk-ambient.png) |
| 18:50:36 | [185036-wet-road-run1-after-vaduz-dusk-dry.png](185036-wet-road-run1-after-vaduz-dusk-dry.png) |
| 18:50:37 | [185037-wet-road-run1-after-vaduz-dusk-sky.png](185037-wet-road-run1-after-vaduz-dusk-sky.png) |
| 18:50:37 | [185037-wet-road-run1-after-vaduz-night-ambient.png](185037-wet-road-run1-after-vaduz-night-ambient.png) |
| 18:50:38 | [185038-wet-road-run1-after-vaduz-night-dry.png](185038-wet-road-run1-after-vaduz-night-dry.png) |
| 18:50:39 | [185039-wet-road-run1-after-vaduz-night-sky.png](185039-wet-road-run1-after-vaduz-night-sky.png) |
| 18:51:56 | [185156-perf-o1-ab2-capped-new-r1-town-frames.png](185156-perf-o1-ab2-capped-new-r1-town-frames.png) |
| 18:53:43 | [185343-perf-o1-ab2-capped-base-r2-town-frames.png](185343-perf-o1-ab2-capped-base-r2-town-frames.png) |
| 18:55:31 | [185531-perf-o1-ab2-capped-new-r2-town-frames.png](185531-perf-o1-ab2-capped-new-r2-town-frames.png) |
| 18:57:15 | [185715-perf-o1-ab2-capped-base-r3-town-frames.png](185715-perf-o1-ab2-capped-base-r3-town-frames.png) |
| 18:59:02 | [185902-perf-o1-ab2-capped-new-r3-town-frames.png](185902-perf-o1-ab2-capped-new-r3-town-frames.png) |
| 19:00:50 | [190050-perf-o1-ab2-uncapped-base-r1-town-frames.png](190050-perf-o1-ab2-uncapped-base-r1-town-frames.png) |
| 19:01:56 | [190156-navi-h3-phone-navi-default.png](190156-navi-h3-phone-navi-default.png) |
| 19:02:01 | [190201-navi-h3-phone-settings-navi-screens.png](190201-navi-h3-phone-settings-navi-screens.png) |
| 19:02:02 | [190202-navi-h3-phone-settings-list.png](190202-navi-h3-phone-settings-list.png) |
| 19:02:04 | [190204-navi-h3-phone-settings-screen.png](190204-navi-h3-phone-settings-screen.png) |
| 19:02:06 | [190206-navi-h3-phone-settings-groups.png](190206-navi-h3-phone-settings-groups.png) |
| 19:02:06 | [190206-navi-h3-phone-settings-values.png](190206-navi-h3-phone-settings-values.png) |
| 19:02:07 | [190207-navi-h3-phone-settings-fields.png](190207-navi-h3-phone-settings-fields.png) |
| 19:02:11 | [190211-navi-h3-phone-navi-ride.png](190211-navi-h3-phone-navi-ride.png) |
| 19:02:13 | [190213-navi-h3-phone-navi-own1.png](190213-navi-h3-phone-navi-own1.png) |
| 19:02:34 | [190234-perf-o1-ab2-uncapped-new-r1-town-frames.png](190234-perf-o1-ab2-uncapped-new-r1-town-frames.png) |
| 19:03:03 | [190303-road-lod-v2-town-ride-high-full.jpg](190303-road-lod-v2-town-ride-high-full.jpg) |
| 19:03:07 | [190307-road-lod-v2-town-ride-high-auto.jpg](190307-road-lod-v2-town-ride-high-auto.jpg) |
| 19:03:19 | [190319-road-lod-v2-town-ride-medium-full.jpg](190319-road-lod-v2-town-ride-medium-full.jpg) |
| 19:03:23 | [190323-road-lod-v2-town-ride-medium-auto.jpg](190323-road-lod-v2-town-ride-medium-auto.jpg) |
| 19:03:35 | [190335-road-lod-v2-town-ride-low-full.jpg](190335-road-lod-v2-town-ride-low-full.jpg) |
| 19:03:39 | [190339-road-lod-v2-town-ride-low-auto.jpg](190339-road-lod-v2-town-ride-low-auto.jpg) |
| 19:03:51 | [190351-road-lod-v2-town-ride-vr-full.jpg](190351-road-lod-v2-town-ride-vr-full.jpg) |
| 19:03:55 | [190355-road-lod-v2-town-ride-vr-auto.jpg](190355-road-lod-v2-town-ride-vr-auto.jpg) |
| 19:04:07 | [190407-road-lod-v2-town-ride-quest1-full.jpg](190407-road-lod-v2-town-ride-quest1-full.jpg) |
| 19:04:11 | [190411-road-lod-v2-town-ride-quest1-auto.jpg](190411-road-lod-v2-town-ride-quest1-auto.jpg) |
| 19:04:23 | [190423-perf-o1-ab2-uncapped-base-r2-town-frames.png](190423-perf-o1-ab2-uncapped-base-r2-town-frames.png) |
| 19:04:23 | [190423-road-lod-v2-town-ride-headset-full.jpg](190423-road-lod-v2-town-ride-headset-full.jpg) |
| 19:04:27 | [190427-road-lod-v2-town-ride-headset-auto.jpg](190427-road-lod-v2-town-ride-headset-auto.jpg) |
| 19:04:37 | [190437-road-lod-v2-town-ride-far.jpg](190437-road-lod-v2-town-ride-far.jpg) |
| 19:05:13 | [190513-road-lod-v2-town-air-high-full.jpg](190513-road-lod-v2-town-air-high-full.jpg) |
| 19:05:17 | [190517-road-lod-v2-town-air-high-auto.jpg](190517-road-lod-v2-town-air-high-auto.jpg) |
| 19:05:29 | [190529-road-lod-v2-town-air-medium-full.jpg](190529-road-lod-v2-town-air-medium-full.jpg) |
| 19:05:33 | [190533-road-lod-v2-town-air-medium-auto.jpg](190533-road-lod-v2-town-air-medium-auto.jpg) |
| 19:05:45 | [190545-road-lod-v2-town-air-low-full.jpg](190545-road-lod-v2-town-air-low-full.jpg) |
| 19:05:49 | [190549-road-lod-v2-town-air-low-auto.jpg](190549-road-lod-v2-town-air-low-auto.jpg) |
| 19:06:01 | [190601-road-lod-v2-town-air-vr-full.jpg](190601-road-lod-v2-town-air-vr-full.jpg) |
| 19:06:05 | [190605-road-lod-v2-town-air-vr-auto.jpg](190605-road-lod-v2-town-air-vr-auto.jpg) |
| 19:06:12 | [190612-perf-o1-ab2-uncapped-new-r2-town-frames.png](190612-perf-o1-ab2-uncapped-new-r2-town-frames.png) |
| 19:06:17 | [190617-road-lod-v2-town-air-quest1-full.jpg](190617-road-lod-v2-town-air-quest1-full.jpg) |
| 19:06:21 | [190621-road-lod-v2-town-air-quest1-auto.jpg](190621-road-lod-v2-town-air-quest1-auto.jpg) |
| 19:06:33 | [190633-road-lod-v2-town-air-headset-full.jpg](190633-road-lod-v2-town-air-headset-full.jpg) |
| 19:06:37 | [190637-road-lod-v2-town-air-headset-auto.jpg](190637-road-lod-v2-town-air-headset-auto.jpg) |
| 19:06:48 | [190648-road-lod-v2-town-air-far.jpg](190648-road-lod-v2-town-air-far.jpg) |
| 19:07:25 | [190725-road-lod-v2-bridge-air-high-full.jpg](190725-road-lod-v2-bridge-air-high-full.jpg) |
| 19:07:29 | [190729-road-lod-v2-bridge-air-high-auto.jpg](190729-road-lod-v2-bridge-air-high-auto.jpg) |
| 19:07:41 | [190741-road-lod-v2-bridge-air-medium-full.jpg](190741-road-lod-v2-bridge-air-medium-full.jpg) |
| 19:07:45 | [190745-road-lod-v2-bridge-air-medium-auto.jpg](190745-road-lod-v2-bridge-air-medium-auto.jpg) |
| 19:07:57 | [190757-road-lod-v2-bridge-air-low-full.jpg](190757-road-lod-v2-bridge-air-low-full.jpg) |
| 19:08:01 | [190801-perf-o1-ab2-uncapped-base-r3-town-frames.png](190801-perf-o1-ab2-uncapped-base-r3-town-frames.png) |
| 19:08:01 | [190801-road-lod-v2-bridge-air-low-auto.jpg](190801-road-lod-v2-bridge-air-low-auto.jpg) |
| 19:08:13 | [190813-road-lod-v2-bridge-air-vr-full.jpg](190813-road-lod-v2-bridge-air-vr-full.jpg) |
| 19:08:17 | [190817-road-lod-v2-bridge-air-vr-auto.jpg](190817-road-lod-v2-bridge-air-vr-auto.jpg) |
| 19:08:29 | [190829-road-lod-v2-bridge-air-quest1-full.jpg](190829-road-lod-v2-bridge-air-quest1-full.jpg) |
| 19:08:33 | [190833-road-lod-v2-bridge-air-quest1-auto.jpg](190833-road-lod-v2-bridge-air-quest1-auto.jpg) |
| 19:08:45 | [190845-road-lod-v2-bridge-air-headset-full.jpg](190845-road-lod-v2-bridge-air-headset-full.jpg) |
| 19:08:49 | [190849-road-lod-v2-bridge-air-headset-auto.jpg](190849-road-lod-v2-bridge-air-headset-auto.jpg) |
| 19:09:00 | [190900-road-lod-v2-bridge-air-far.jpg](190900-road-lod-v2-bridge-air-far.jpg) |
| 19:09:38 | [190938-road-lod-v2-mountain-ride-high-full.jpg](190938-road-lod-v2-mountain-ride-high-full.jpg) |
| 19:09:42 | [190942-road-lod-v2-mountain-ride-high-auto.jpg](190942-road-lod-v2-mountain-ride-high-auto.jpg) |
| 19:09:49 | [190949-perf-o1-ab2-uncapped-new-r3-town-frames.png](190949-perf-o1-ab2-uncapped-new-r3-town-frames.png) |
| 19:09:54 | [190954-road-lod-v2-mountain-ride-medium-full.jpg](190954-road-lod-v2-mountain-ride-medium-full.jpg) |
| 19:09:59 | [190959-road-lod-v2-mountain-ride-medium-auto.jpg](190959-road-lod-v2-mountain-ride-medium-auto.jpg) |
| 19:10:11 | [191011-road-lod-v2-mountain-ride-low-full.jpg](191011-road-lod-v2-mountain-ride-low-full.jpg) |
| 19:10:14 | [191014-road-lod-v2-mountain-ride-low-auto.jpg](191014-road-lod-v2-mountain-ride-low-auto.jpg) |
| 19:10:26 | [191026-road-lod-v2-mountain-ride-vr-full.jpg](191026-road-lod-v2-mountain-ride-vr-full.jpg) |
| 19:10:31 | [191031-road-lod-v2-mountain-ride-vr-auto.jpg](191031-road-lod-v2-mountain-ride-vr-auto.jpg) |
| 19:10:42 | [191042-road-lod-v2-mountain-ride-quest1-full.jpg](191042-road-lod-v2-mountain-ride-quest1-full.jpg) |
| 19:10:46 | [191046-road-lod-v2-mountain-ride-quest1-auto.jpg](191046-road-lod-v2-mountain-ride-quest1-auto.jpg) |
| 19:10:59 | [191059-road-lod-v2-mountain-ride-headset-full.jpg](191059-road-lod-v2-mountain-ride-headset-full.jpg) |
| 19:11:03 | [191103-road-lod-v2-mountain-ride-headset-auto.jpg](191103-road-lod-v2-mountain-ride-headset-auto.jpg) |
| 19:11:13 | [191113-road-lod-v2-mountain-ride-far.jpg](191113-road-lod-v2-mountain-ride-far.jpg) |
| 19:11:48 | [191148-2026-12-22-parked-cars-2-after-parked-xa-r.jpg](191148-2026-12-22-parked-cars-2-after-parked-xa-r.jpg) |
| 19:12:28 | [191228-2026-12-22-parked-cars-2-after-parked-xa-l.jpg](191228-2026-12-22-parked-cars-2-after-parked-xa-l.jpg) |
| 19:13:04 | [191304-2026-12-22-parked-cars-2-after-parked-xb-r.jpg](191304-2026-12-22-parked-cars-2-after-parked-xb-r.jpg) |
| 19:13:37 | [191337-2026-12-22-parked-cars-2-after-parked-xb-l.jpg](191337-2026-12-22-parked-cars-2-after-parked-xb-l.jpg) |
| 19:14:19 | [191419-2026-12-22-parked-cars-2-after-parked-xc-r.jpg](191419-2026-12-22-parked-cars-2-after-parked-xc-r.jpg) |
| 19:15:04 | [191504-2026-12-22-parked-cars-2-after-parked-xc-l.jpg](191504-2026-12-22-parked-cars-2-after-parked-xc-l.jpg) |
| 19:15:38 | [191538-2026-12-22-parked-cars-2-after-parked-xd-r.jpg](191538-2026-12-22-parked-cars-2-after-parked-xd-r.jpg) |
| 19:16:12 | [191612-2026-12-22-parked-cars-2-after-parked-xd-l.jpg](191612-2026-12-22-parked-cars-2-after-parked-xd-l.jpg) |
| 19:23:10 | [192310-perf-o1-ab2-grid-base-r1-bf-grid-frames.png](192310-perf-o1-ab2-grid-base-r1-bf-grid-frames.png) |
| 19:27:02 | [192702-perf-o1-ab2-grid-new-r1-bf-grid-frames.png](192702-perf-o1-ab2-grid-new-r1-bf-grid-frames.png) |
| 19:29:12 | [192912-2026-12-22-plants-one-frame-gap-before-season-wood-close-off.jpg](192912-2026-12-22-plants-one-frame-gap-before-season-wood-close-off.jpg) |
| 19:29:26 | [192926-2026-12-22-plants-one-frame-gap-before-season-wood-close-off.mp4](192926-2026-12-22-plants-one-frame-gap-before-season-wood-close-off.mp4) |
| 19:30:10 | [193010-2026-12-22-plants-one-frame-gap-before-season-wood-close-on.jpg](193010-2026-12-22-plants-one-frame-gap-before-season-wood-close-on.jpg) |
| 19:30:27 | [193027-2026-12-22-plants-one-frame-gap-before-season-wood-close-on.mp4](193027-2026-12-22-plants-one-frame-gap-before-season-wood-close-on.mp4) |
| 19:30:49 | [193049-perf-o1-ab2-grid-base-r2-bf-grid-frames.png](193049-perf-o1-ab2-grid-base-r2-bf-grid-frames.png) |
| 19:31:07 | [193107-2026-12-22-plants-one-frame-gap-before-season-wood-low.jpg](193107-2026-12-22-plants-one-frame-gap-before-season-wood-low.jpg) |
| 19:31:21 | [193121-2026-12-22-plants-one-frame-gap-before-season-wood-low.mp4](193121-2026-12-22-plants-one-frame-gap-before-season-wood-low.mp4) |
| 19:32:22 | [193222-2026-12-22-plants-one-frame-gap-before-season-summer-calm.jpg](193222-2026-12-22-plants-one-frame-gap-before-season-summer-calm.jpg) |
| 19:32:40 | [193240-2026-12-22-plants-one-frame-gap-before-season-summer-calm.mp4](193240-2026-12-22-plants-one-frame-gap-before-season-summer-calm.mp4) |
| 19:34:39 | [193439-perf-o1-ab2-grid-new-r2-bf-grid-frames.png](193439-perf-o1-ab2-grid-new-r2-bf-grid-frames.png) |
| 19:49:49 | [194949-navi-h3-settings-page.jpg](194949-navi-h3-settings-page.jpg) |
| 19:50:14 | [195014-navi-h3-settings-fields.jpg](195014-navi-h3-settings-fields.jpg) |
| 19:53:14 | [195314-2026-12-22-plants-one-frame-gap-after-season-wood-close-off.jpg](195314-2026-12-22-plants-one-frame-gap-after-season-wood-close-off.jpg) |
| 19:53:31 | [195331-2026-12-22-plants-one-frame-gap-after-season-wood-close-off.mp4](195331-2026-12-22-plants-one-frame-gap-after-season-wood-close-off.mp4) |
| 19:54:45 | [195445-2026-12-22-plants-one-frame-gap-after-season-wood-close-on.jpg](195445-2026-12-22-plants-one-frame-gap-after-season-wood-close-on.jpg) |
| 19:55:11 | [195511-2026-12-22-plants-one-frame-gap-after-season-wood-close-on.mp4](195511-2026-12-22-plants-one-frame-gap-after-season-wood-close-on.mp4) |
| 19:56:23 | [195623-2026-12-22-plants-one-frame-gap-after-season-wood-low.jpg](195623-2026-12-22-plants-one-frame-gap-after-season-wood-low.jpg) |
| 19:56:53 | [195653-2026-12-22-plants-one-frame-gap-after-season-wood-low.mp4](195653-2026-12-22-plants-one-frame-gap-after-season-wood-low.mp4) |
| 19:58:34 | [195834-2026-12-22-plants-one-frame-gap-after-season-summer-calm.jpg](195834-2026-12-22-plants-one-frame-gap-after-season-summer-calm.jpg) |
| 19:59:00 | [195900-2026-12-22-plants-one-frame-gap-after-season-summer-calm.mp4](195900-2026-12-22-plants-one-frame-gap-after-season-summer-calm.mp4) |
| 20:00:02 | [200002-navi-h3-phone-navi-default.png](200002-navi-h3-phone-navi-default.png) |
| 20:00:07 | [200007-navi-h3-phone-settings-navi-screens.png](200007-navi-h3-phone-settings-navi-screens.png) |
| 20:00:08 | [200008-navi-h3-phone-settings-list.png](200008-navi-h3-phone-settings-list.png) |
| 20:00:09 | [200009-navi-h3-phone-settings-screen.png](200009-navi-h3-phone-settings-screen.png) |
| 20:00:11 | [200011-navi-h3-phone-settings-groups.png](200011-navi-h3-phone-settings-groups.png) |
| 20:00:12 | [200012-navi-h3-phone-settings-values.png](200012-navi-h3-phone-settings-values.png) |
| 20:00:13 | [200013-navi-h3-phone-settings-fields.png](200013-navi-h3-phone-settings-fields.png) |
| 20:00:17 | [200017-navi-h3-phone-navi-ride.png](200017-navi-h3-phone-navi-ride.png) |
| 20:00:19 | [200019-navi-h3-phone-navi-own1.png](200019-navi-h3-phone-navi-own1.png) |
| 20:08:08 | [200808-2026-12-22-navi-h3-before-navi-ride.jpg](200808-2026-12-22-navi-h3-before-navi-ride.jpg) |
| 20:08:08 | [200808-2026-12-22-navi-h3-before-settings.jpg](200808-2026-12-22-navi-h3-before-settings.jpg) |
| 20:08:08 | [200808-2026-12-22-navi-h3-compare-settings.jpg](200808-2026-12-22-navi-h3-compare-settings.jpg) |
| 20:08:08 | [200808-2026-12-22-navi-h3-phone-before-navi-ride.png](200808-2026-12-22-navi-h3-phone-before-navi-ride.png) |
| 20:08:08 | [200808-2026-12-22-navi-h3-phone-before-settings.png](200808-2026-12-22-navi-h3-phone-before-settings.png) |
| 20:08:09 | [200809-2026-12-22-navi-h3-compare-navi-ride.jpg](200809-2026-12-22-navi-h3-compare-navi-ride.jpg) |
| 20:08:09 | [200809-2026-12-22-navi-h3-compare-phone-navi.png](200809-2026-12-22-navi-h3-compare-phone-navi.png) |
| 20:08:09 | [200809-2026-12-22-navi-h3-compare-phone-settings.png](200809-2026-12-22-navi-h3-compare-phone-settings.png) |
| 20:09:41 | [200941-l10a-after-cobbles-rain-ambient.png](200941-l10a-after-cobbles-rain-ambient.png) |
| 20:09:42 | [200942-l10a-after-cobbles-rain-dry.png](200942-l10a-after-cobbles-rain-dry.png) |
| 20:09:43 | [200943-l10a-after-cobbles-rain-sky.png](200943-l10a-after-cobbles-rain-sky.png) |
| 20:09:43 | [200943-l10a-after-cobbles-sun-ambient.png](200943-l10a-after-cobbles-sun-ambient.png) |
| 20:09:44 | [200944-l10a-after-cobbles-sun-dry.png](200944-l10a-after-cobbles-sun-dry.png) |
| 20:09:46 | [200946-l10a-after-cobbles-sun-sky.png](200946-l10a-after-cobbles-sun-sky.png) |
| 20:09:47 | [200947-l10a-after-glitter-evening-ambient.png](200947-l10a-after-glitter-evening-ambient.png) |
| 20:09:48 | [200948-l10a-after-glitter-evening-dry.png](200948-l10a-after-glitter-evening-dry.png) |
| 20:09:49 | [200949-l10a-after-glitter-evening-sky.png](200949-l10a-after-glitter-evening-sky.png) |
| 20:09:50 | [200950-l10a-after-low-sun-evening-ambient.png](200950-l10a-after-low-sun-evening-ambient.png) |
| 20:09:51 | [200951-l10a-after-low-sun-evening-dry.png](200951-l10a-after-low-sun-evening-dry.png) |
| 20:09:52 | [200952-l10a-after-low-sun-evening-sky.png](200952-l10a-after-low-sun-evening-sky.png) |
| 20:09:53 | [200953-l10a-after-rain-ambient.png](200953-l10a-after-rain-ambient.png) |
| 20:09:54 | [200954-l10a-after-rain-dry.png](200954-l10a-after-rain-dry.png) |
| 20:09:55 | [200955-l10a-after-rain-sky.png](200955-l10a-after-rain-sky.png) |
| 20:09:56 | [200956-l10a-after-town-night-clear-ambient.png](200956-l10a-after-town-night-clear-ambient.png) |
| 20:09:58 | [200958-l10a-after-town-night-clear-sky.png](200958-l10a-after-town-night-clear-sky.png) |
| 20:09:59 | [200959-l10a-after-town-night-rain-ambient.png](200959-l10a-after-town-night-rain-ambient.png) |
| 20:10:00 | [201000-l10a-after-town-night-rain-dry.png](201000-l10a-after-town-night-rain-dry.png) |
| 20:10:01 | [201001-l10a-after-town-night-rain-sky.png](201001-l10a-after-town-night-rain-sky.png) |
| 20:10:02 | [201002-l10a-after-vaduz-day-ambient.png](201002-l10a-after-vaduz-day-ambient.png) |
| 20:10:04 | [201004-l10a-after-vaduz-day-dry.png](201004-l10a-after-vaduz-day-dry.png) |
| 20:10:05 | [201005-l10a-after-vaduz-day-none.png](201005-l10a-after-vaduz-day-none.png) |
| 20:10:06 | [201006-l10a-after-vaduz-day-sky.png](201006-l10a-after-vaduz-day-sky.png) |
| 20:10:07 | [201007-l10a-after-vaduz-dusk-ambient.png](201007-l10a-after-vaduz-dusk-ambient.png) |
| 20:10:08 | [201008-l10a-after-vaduz-dusk-dry.png](201008-l10a-after-vaduz-dusk-dry.png) |
| 20:10:09 | [201009-l10a-after-vaduz-dusk-sky.png](201009-l10a-after-vaduz-dusk-sky.png) |
| 20:10:11 | [201011-l10a-after-vaduz-night-ambient.png](201011-l10a-after-vaduz-night-ambient.png) |
| 20:10:12 | [201012-l10a-after-vaduz-night-dry.png](201012-l10a-after-vaduz-night-dry.png) |
| 20:10:12 | [201012-l10a-after-vaduz-night-sky.png](201012-l10a-after-vaduz-night-sky.png) |
| 20:12:17 | [201217-l10a-base-rain-ambient.png](201217-l10a-base-rain-ambient.png) |
| 20:12:19 | [201219-l10a-base-rain-dry.png](201219-l10a-base-rain-dry.png) |
| 20:12:19 | [201219-l10a-base-rain-sky.png](201219-l10a-base-rain-sky.png) |
| 20:12:20 | [201220-l10a-base-vaduz-day-ambient.png](201220-l10a-base-vaduz-day-ambient.png) |
| 20:12:21 | [201221-l10a-base-vaduz-day-dry.png](201221-l10a-base-vaduz-day-dry.png) |
| 20:12:21 | [201221-l10a-base-vaduz-day-none.png](201221-l10a-base-vaduz-day-none.png) |
| 20:12:22 | [201222-l10a-base-vaduz-day-sky.png](201222-l10a-base-vaduz-day-sky.png) |
| 20:12:23 | [201223-l10a-base-vaduz-dusk-ambient.png](201223-l10a-base-vaduz-dusk-ambient.png) |
| 20:12:24 | [201224-l10a-base-vaduz-dusk-dry.png](201224-l10a-base-vaduz-dusk-dry.png) |
| 20:12:25 | [201225-l10a-base-vaduz-dusk-sky.png](201225-l10a-base-vaduz-dusk-sky.png) |
| 20:12:26 | [201226-l10a-base-vaduz-night-ambient.png](201226-l10a-base-vaduz-night-ambient.png) |
| 20:12:26 | [201226-l10a-base-vaduz-night-dry.png](201226-l10a-base-vaduz-night-dry.png) |
| 20:12:27 | [201227-l10a-base-vaduz-night-sky.png](201227-l10a-base-vaduz-night-sky.png) |
| 20:13:44 | [201344-l10a-low-town-night-clear-ambient.png](201344-l10a-low-town-night-clear-ambient.png) |
| 20:13:45 | [201345-l10a-low-town-night-clear-dry.png](201345-l10a-low-town-night-clear-dry.png) |
| 20:13:45 | [201345-l10a-low-town-night-clear-sky.png](201345-l10a-low-town-night-clear-sky.png) |
| 20:13:46 | [201346-l10a-low-town-night-rain-ambient.png](201346-l10a-low-town-night-rain-ambient.png) |
| 20:13:47 | [201347-l10a-low-town-night-rain-dry.png](201347-l10a-low-town-night-rain-dry.png) |
| 20:13:48 | [201348-l10a-low-town-night-rain-sky.png](201348-l10a-low-town-night-rain-sky.png) |
| 20:13:49 | [201349-l10a-low-vaduz-day-ambient.png](201349-l10a-low-vaduz-day-ambient.png) |
| 20:13:51 | [201351-l10a-low-vaduz-day-dry.png](201351-l10a-low-vaduz-day-dry.png) |
| 20:13:52 | [201352-l10a-low-vaduz-day-none.png](201352-l10a-low-vaduz-day-none.png) |
| 20:13:53 | [201353-l10a-low-vaduz-day-sky.png](201353-l10a-low-vaduz-day-sky.png) |
| 20:13:55 | [201355-l10a-low-vaduz-dusk-ambient.png](201355-l10a-low-vaduz-dusk-ambient.png) |
| 20:13:56 | [201356-l10a-low-vaduz-dusk-dry.png](201356-l10a-low-vaduz-dusk-dry.png) |
| 20:13:57 | [201357-l10a-low-vaduz-dusk-sky.png](201357-l10a-low-vaduz-dusk-sky.png) |
| 20:13:58 | [201358-l10a-low-vaduz-night-ambient.png](201358-l10a-low-vaduz-night-ambient.png) |
| 20:13:59 | [201359-l10a-low-vaduz-night-dry.png](201359-l10a-low-vaduz-night-dry.png) |
| 20:14:00 | [201400-l10a-low-vaduz-night-sky.png](201400-l10a-low-vaduz-night-sky.png) |
| 20:16:23 | [201623-l10a-dry-base1-coast.png](201623-l10a-dry-base1-coast.png) |
| 20:16:24 | [201624-l10a-dry-base1-forest-road.png](201624-l10a-dry-base1-forest-road.png) |
| 20:16:25 | [201625-l10a-dry-base1-golden-hour.png](201625-l10a-dry-base1-golden-hour.png) |
| 20:16:26 | [201626-l10a-dry-base1-night.png](201626-l10a-dry-base1-night.png) |
| 20:16:27 | [201627-l10a-dry-base1-town-noon.png](201627-l10a-dry-base1-town-noon.png) |
| 20:18:10 | [201810-l10a-dry-after-coast.png](201810-l10a-dry-after-coast.png) |
| 20:18:11 | [201811-l10a-dry-after-forest-road.png](201811-l10a-dry-after-forest-road.png) |
| 20:18:12 | [201812-l10a-dry-after-golden-hour.png](201812-l10a-dry-after-golden-hour.png) |
| 20:18:14 | [201814-l10a-dry-after-town-noon.png](201814-l10a-dry-after-town-noon.png) |
| 20:20:23 | [202023-l10a-dry-base2-coast.png](202023-l10a-dry-base2-coast.png) |
| 20:20:23 | [202023-l10a-dry-base2-forest-road.png](202023-l10a-dry-base2-forest-road.png) |
| 20:20:25 | [202025-l10a-dry-base2-golden-hour.png](202025-l10a-dry-base2-golden-hour.png) |
| 20:20:29 | [202029-l10a-dry-base2-town-noon.png](202029-l10a-dry-base2-town-noon.png) |
| 20:23:37 | [202337-road-lod-v3-town-ride-high-full.jpg](202337-road-lod-v3-town-ride-high-full.jpg) |
| 20:23:41 | [202341-road-lod-v3-town-ride-high-auto.jpg](202341-road-lod-v3-town-ride-high-auto.jpg) |
| 20:23:53 | [202353-road-lod-v3-town-ride-medium-full.jpg](202353-road-lod-v3-town-ride-medium-full.jpg) |
| 20:23:57 | [202357-road-lod-v3-town-ride-medium-auto.jpg](202357-road-lod-v3-town-ride-medium-auto.jpg) |
| 20:24:09 | [202409-road-lod-v3-town-ride-low-full.jpg](202409-road-lod-v3-town-ride-low-full.jpg) |
| 20:24:13 | [202413-road-lod-v3-town-ride-low-auto.jpg](202413-road-lod-v3-town-ride-low-auto.jpg) |
| 20:24:25 | [202425-road-lod-v3-town-ride-vr-full.jpg](202425-road-lod-v3-town-ride-vr-full.jpg) |
| 20:24:29 | [202429-road-lod-v3-town-ride-vr-auto.jpg](202429-road-lod-v3-town-ride-vr-auto.jpg) |
| 20:24:41 | [202441-road-lod-v3-town-ride-quest1-full.jpg](202441-road-lod-v3-town-ride-quest1-full.jpg) |
| 20:24:45 | [202445-road-lod-v3-town-ride-quest1-auto.jpg](202445-road-lod-v3-town-ride-quest1-auto.jpg) |
| 20:24:57 | [202457-road-lod-v3-town-ride-headset-full.jpg](202457-road-lod-v3-town-ride-headset-full.jpg) |
| 20:25:01 | [202501-road-lod-v3-town-ride-headset-auto.jpg](202501-road-lod-v3-town-ride-headset-auto.jpg) |
| 20:25:13 | [202513-road-lod-v3-town-ride-far.jpg](202513-road-lod-v3-town-ride-far.jpg) |
| 20:25:40 | [202540-2026-12-22-o1-town-before.jpg](202540-2026-12-22-o1-town-before.jpg) |
| 20:25:46 | [202546-2026-12-22-o1-town-before.mp4](202546-2026-12-22-o1-town-before.mp4) |
| 20:25:48 | [202548-road-lod-v3-town-air-high-full.jpg](202548-road-lod-v3-town-air-high-full.jpg) |
| 20:25:52 | [202552-road-lod-v3-town-air-high-auto.jpg](202552-road-lod-v3-town-air-high-auto.jpg) |
| 20:26:04 | [202604-road-lod-v3-town-air-medium-full.jpg](202604-road-lod-v3-town-air-medium-full.jpg) |
| 20:26:08 | [202608-road-lod-v3-town-air-medium-auto.jpg](202608-road-lod-v3-town-air-medium-auto.jpg) |
| 20:26:20 | [202620-road-lod-v3-town-air-low-full.jpg](202620-road-lod-v3-town-air-low-full.jpg) |
| 20:26:24 | [202624-road-lod-v3-town-air-low-auto.jpg](202624-road-lod-v3-town-air-low-auto.jpg) |
| 20:26:31 | [202631-2026-12-22-o1-grid-before.jpg](202631-2026-12-22-o1-grid-before.jpg) |
| 20:26:36 | [202636-road-lod-v3-town-air-vr-full.jpg](202636-road-lod-v3-town-air-vr-full.jpg) |
| 20:26:39 | [202639-2026-12-22-o1-grid-before.mp4](202639-2026-12-22-o1-grid-before.mp4) |
| 20:26:40 | [202640-road-lod-v3-town-air-vr-auto.jpg](202640-road-lod-v3-town-air-vr-auto.jpg) |
| 20:26:52 | [202652-road-lod-v3-town-air-quest1-full.jpg](202652-road-lod-v3-town-air-quest1-full.jpg) |
| 20:26:56 | [202656-road-lod-v3-town-air-quest1-auto.jpg](202656-road-lod-v3-town-air-quest1-auto.jpg) |
| 20:27:03 | [202703-2026-12-22-o1-town-after.jpg](202703-2026-12-22-o1-town-after.jpg) |
| 20:27:08 | [202708-2026-12-22-o1-town-after.mp4](202708-2026-12-22-o1-town-after.mp4) |
| 20:27:08 | [202708-road-lod-v3-town-air-headset-full.jpg](202708-road-lod-v3-town-air-headset-full.jpg) |
| 20:27:12 | [202712-road-lod-v3-town-air-headset-auto.jpg](202712-road-lod-v3-town-air-headset-auto.jpg) |
| 20:27:24 | [202724-road-lod-v3-town-air-far.jpg](202724-road-lod-v3-town-air-far.jpg) |
| 20:27:34 | [202734-2026-12-22-o1-grid-after.jpg](202734-2026-12-22-o1-grid-after.jpg) |
| 20:27:43 | [202743-2026-12-22-o1-grid-after.mp4](202743-2026-12-22-o1-grid-after.mp4) |
| 20:27:59 | [202759-2026-12-22-o1-grid-before-after.jpg](202759-2026-12-22-o1-grid-before-after.jpg) |
| 20:27:59 | [202759-2026-12-22-o1-town-before-after.jpg](202759-2026-12-22-o1-town-before-after.jpg) |
| 20:28:00 | [202800-road-lod-v3-bridge-air-high-full.jpg](202800-road-lod-v3-bridge-air-high-full.jpg) |
| 20:28:04 | [202804-road-lod-v3-bridge-air-high-auto.jpg](202804-road-lod-v3-bridge-air-high-auto.jpg) |
| 20:28:16 | [202816-road-lod-v3-bridge-air-medium-full.jpg](202816-road-lod-v3-bridge-air-medium-full.jpg) |
| 20:28:20 | [202820-road-lod-v3-bridge-air-medium-auto.jpg](202820-road-lod-v3-bridge-air-medium-auto.jpg) |
| 20:28:32 | [202832-road-lod-v3-bridge-air-low-full.jpg](202832-road-lod-v3-bridge-air-low-full.jpg) |
| 20:28:36 | [202836-road-lod-v3-bridge-air-low-auto.jpg](202836-road-lod-v3-bridge-air-low-auto.jpg) |
| 20:28:48 | [202848-road-lod-v3-bridge-air-vr-full.jpg](202848-road-lod-v3-bridge-air-vr-full.jpg) |
| 20:28:52 | [202852-road-lod-v3-bridge-air-vr-auto.jpg](202852-road-lod-v3-bridge-air-vr-auto.jpg) |
| 20:29:04 | [202904-road-lod-v3-bridge-air-quest1-full.jpg](202904-road-lod-v3-bridge-air-quest1-full.jpg) |
| 20:29:08 | [202908-road-lod-v3-bridge-air-quest1-auto.jpg](202908-road-lod-v3-bridge-air-quest1-auto.jpg) |
| 20:29:20 | [202920-road-lod-v3-bridge-air-headset-full.jpg](202920-road-lod-v3-bridge-air-headset-full.jpg) |
| 20:29:24 | [202924-road-lod-v3-bridge-air-headset-auto.jpg](202924-road-lod-v3-bridge-air-headset-auto.jpg) |
| 20:29:36 | [202936-road-lod-v3-bridge-air-far.jpg](202936-road-lod-v3-bridge-air-far.jpg) |
| 20:30:17 | [203017-road-lod-v3-mountain-ride-high-full.jpg](203017-road-lod-v3-mountain-ride-high-full.jpg) |
| 20:30:21 | [203021-road-lod-v3-mountain-ride-high-auto.jpg](203021-road-lod-v3-mountain-ride-high-auto.jpg) |
| 20:30:33 | [203033-road-lod-v3-mountain-ride-medium-full.jpg](203033-road-lod-v3-mountain-ride-medium-full.jpg) |
| 20:30:37 | [203037-road-lod-v3-mountain-ride-medium-auto.jpg](203037-road-lod-v3-mountain-ride-medium-auto.jpg) |
| 20:30:49 | [203049-road-lod-v3-mountain-ride-low-full.jpg](203049-road-lod-v3-mountain-ride-low-full.jpg) |
| 20:30:53 | [203053-road-lod-v3-mountain-ride-low-auto.jpg](203053-road-lod-v3-mountain-ride-low-auto.jpg) |
| 20:31:05 | [203105-road-lod-v3-mountain-ride-vr-full.jpg](203105-road-lod-v3-mountain-ride-vr-full.jpg) |
| 20:31:09 | [203109-road-lod-v3-mountain-ride-vr-auto.jpg](203109-road-lod-v3-mountain-ride-vr-auto.jpg) |
| 20:31:21 | [203121-road-lod-v3-mountain-ride-quest1-full.jpg](203121-road-lod-v3-mountain-ride-quest1-full.jpg) |
| 20:31:25 | [203125-road-lod-v3-mountain-ride-quest1-auto.jpg](203125-road-lod-v3-mountain-ride-quest1-auto.jpg) |
| 20:31:37 | [203137-road-lod-v3-mountain-ride-headset-full.jpg](203137-road-lod-v3-mountain-ride-headset-full.jpg) |
| 20:31:41 | [203141-road-lod-v3-mountain-ride-headset-auto.jpg](203141-road-lod-v3-mountain-ride-headset-auto.jpg) |
| 20:31:50 | [203150-road-lod-v3-mountain-ride-far.jpg](203150-road-lod-v3-mountain-ride-far.jpg) |
| 20:32:26 | [203226-road-lod-v3-mountain-air-high-full.jpg](203226-road-lod-v3-mountain-air-high-full.jpg) |
| 20:32:30 | [203230-road-lod-v3-mountain-air-high-auto.jpg](203230-road-lod-v3-mountain-air-high-auto.jpg) |
| 20:32:42 | [203242-road-lod-v3-mountain-air-medium-full.jpg](203242-road-lod-v3-mountain-air-medium-full.jpg) |
| 20:32:46 | [203246-road-lod-v3-mountain-air-medium-auto.jpg](203246-road-lod-v3-mountain-air-medium-auto.jpg) |
| 20:32:58 | [203258-road-lod-v3-mountain-air-low-full.jpg](203258-road-lod-v3-mountain-air-low-full.jpg) |
| 20:33:02 | [203302-road-lod-v3-mountain-air-low-auto.jpg](203302-road-lod-v3-mountain-air-low-auto.jpg) |
| 20:33:14 | [203314-road-lod-v3-mountain-air-vr-full.jpg](203314-road-lod-v3-mountain-air-vr-full.jpg) |
| 20:33:18 | [203318-road-lod-v3-mountain-air-vr-auto.jpg](203318-road-lod-v3-mountain-air-vr-auto.jpg) |
| 20:33:30 | [203330-road-lod-v3-mountain-air-quest1-full.jpg](203330-road-lod-v3-mountain-air-quest1-full.jpg) |
| 20:33:34 | [203334-road-lod-v3-mountain-air-quest1-auto.jpg](203334-road-lod-v3-mountain-air-quest1-auto.jpg) |
| 20:33:46 | [203346-road-lod-v3-mountain-air-headset-full.jpg](203346-road-lod-v3-mountain-air-headset-full.jpg) |
| 20:33:50 | [203350-road-lod-v3-mountain-air-headset-auto.jpg](203350-road-lod-v3-mountain-air-headset-auto.jpg) |
| 20:34:03 | [203403-road-lod-v3-mountain-air-far.jpg](203403-road-lod-v3-mountain-air-far.jpg) |
| 20:34:58 | [203458-road-lod-v3-country-air-high-full.jpg](203458-road-lod-v3-country-air-high-full.jpg) |
| 20:35:02 | [203502-road-lod-v3-country-air-high-auto.jpg](203502-road-lod-v3-country-air-high-auto.jpg) |
| 20:35:14 | [203514-road-lod-v3-country-air-medium-full.jpg](203514-road-lod-v3-country-air-medium-full.jpg) |
| 20:35:18 | [203518-road-lod-v3-country-air-medium-auto.jpg](203518-road-lod-v3-country-air-medium-auto.jpg) |
| 20:35:30 | [203530-road-lod-v3-country-air-low-full.jpg](203530-road-lod-v3-country-air-low-full.jpg) |
| 20:35:34 | [203534-road-lod-v3-country-air-low-auto.jpg](203534-road-lod-v3-country-air-low-auto.jpg) |
| 20:35:46 | [203546-road-lod-v3-country-air-vr-full.jpg](203546-road-lod-v3-country-air-vr-full.jpg) |
| 20:35:50 | [203550-road-lod-v3-country-air-vr-auto.jpg](203550-road-lod-v3-country-air-vr-auto.jpg) |
| 20:36:02 | [203602-road-lod-v3-country-air-quest1-full.jpg](203602-road-lod-v3-country-air-quest1-full.jpg) |
| 20:36:06 | [203606-road-lod-v3-country-air-quest1-auto.jpg](203606-road-lod-v3-country-air-quest1-auto.jpg) |
| 20:36:18 | [203618-road-lod-v3-country-air-headset-full.jpg](203618-road-lod-v3-country-air-headset-full.jpg) |
| 20:36:22 | [203622-road-lod-v3-country-air-headset-auto.jpg](203622-road-lod-v3-country-air-headset-auto.jpg) |
| 20:40:03 | [204003-road-lod-v3-country-low-high-full.jpg](204003-road-lod-v3-country-low-high-full.jpg) |
| 20:40:07 | [204007-road-lod-v3-country-low-high-auto.jpg](204007-road-lod-v3-country-low-high-auto.jpg) |
| 20:40:19 | [204019-road-lod-v3-country-low-medium-full.jpg](204019-road-lod-v3-country-low-medium-full.jpg) |
| 20:40:23 | [204023-road-lod-v3-country-low-medium-auto.jpg](204023-road-lod-v3-country-low-medium-auto.jpg) |
| 20:40:35 | [204035-road-lod-v3-country-low-low-full.jpg](204035-road-lod-v3-country-low-low-full.jpg) |
| 20:40:39 | [204039-road-lod-v3-country-low-low-auto.jpg](204039-road-lod-v3-country-low-low-auto.jpg) |
| 20:40:51 | [204051-road-lod-v3-country-low-vr-full.jpg](204051-road-lod-v3-country-low-vr-full.jpg) |
| 20:40:55 | [204055-road-lod-v3-country-low-vr-auto.jpg](204055-road-lod-v3-country-low-vr-auto.jpg) |
| 20:41:07 | [204107-road-lod-v3-country-low-quest1-full.jpg](204107-road-lod-v3-country-low-quest1-full.jpg) |
| 20:41:11 | [204111-road-lod-v3-country-low-quest1-auto.jpg](204111-road-lod-v3-country-low-quest1-auto.jpg) |
| 20:41:21 | [204121-road-lod-v3-country-low-far.jpg](204121-road-lod-v3-country-low-far.jpg) |
| 20:41:52 | [204152-2026-12-22-parked-cars-2-before-parked-street2-l.jpg](204152-2026-12-22-parked-cars-2-before-parked-street2-l.jpg) |
| 20:42:24 | [204224-road-lod-video-town-ride-high-full.jpg](204224-road-lod-video-town-ride-high-full.jpg) |
| 20:42:44 | [204244-road-lod-video-town-ride-high-full.mp4](204244-road-lod-video-town-ride-high-full.mp4) |
| 20:43:46 | [204346-2026-12-22-parked-cars-2-before-parked-street3-l.jpg](204346-2026-12-22-parked-cars-2-before-parked-street3-l.jpg) |
| 20:44:12 | [204412-road-lod-video-town-ride-high-auto.jpg](204412-road-lod-video-town-ride-high-auto.jpg) |
| 20:44:27 | [204427-road-lod-video-town-ride-high-auto.mp4](204427-road-lod-video-town-ride-high-auto.mp4) |
| 20:45:08 | [204508-road-lod-video-mountain-ride-high-full.jpg](204508-road-lod-video-mountain-ride-high-full.jpg) |
| 20:45:13 | [204513-road-lod-video-mountain-ride-high-full.mp4](204513-road-lod-video-mountain-ride-high-full.mp4) |
| 20:45:40 | [204540-road-lod-video-mountain-ride-high-auto.jpg](204540-road-lod-video-mountain-ride-high-auto.jpg) |
| 20:45:49 | [204549-road-lod-video-mountain-ride-high-auto.mp4](204549-road-lod-video-mountain-ride-high-auto.mp4) |
| 20:46:47 | [204647-road-lod-video-town-ride-low-full.jpg](204647-road-lod-video-town-ride-low-full.jpg) |
| 20:46:55 | [204655-road-lod-video-town-ride-low-full.mp4](204655-road-lod-video-town-ride-low-full.mp4) |
| 20:48:03 | [204803-road-lod-video-town-ride-low-auto.jpg](204803-road-lod-video-town-ride-low-auto.jpg) |
| 20:48:22 | [204822-road-lod-video-town-ride-low-auto.mp4](204822-road-lod-video-town-ride-low-auto.mp4) |
| 20:49:43 | [204943-road-lod-video-mountain-ride-low-full.jpg](204943-road-lod-video-mountain-ride-low-full.jpg) |
| 20:49:50 | [204950-road-lod-video-mountain-ride-low-full.mp4](204950-road-lod-video-mountain-ride-low-full.mp4) |
| 20:50:34 | [205034-road-lod-video-mountain-ride-low-auto.jpg](205034-road-lod-video-mountain-ride-low-auto.jpg) |
| 20:50:38 | [205038-road-lod-video-mountain-ride-low-auto.mp4](205038-road-lod-video-mountain-ride-low-auto.mp4) |
| 20:51:01 | [205101-2026-12-22-plants-one-frame-gap-repeat-before-1-calm.jpg](205101-2026-12-22-plants-one-frame-gap-repeat-before-1-calm.jpg) |
| 20:51:03 | [205103-2026-12-22-plants-one-frame-gap-repeat-before-1-calm.mp4](205103-2026-12-22-plants-one-frame-gap-repeat-before-1-calm.mp4) |
| 20:51:15 | [205115-2026-12-22-plants-one-frame-gap-repeat-after-1-calm.jpg](205115-2026-12-22-plants-one-frame-gap-repeat-after-1-calm.jpg) |
| 20:51:17 | [205117-2026-12-22-plants-one-frame-gap-repeat-after-1-calm.mp4](205117-2026-12-22-plants-one-frame-gap-repeat-after-1-calm.mp4) |
| 20:51:28 | [205128-2026-12-22-plants-one-frame-gap-repeat-before-2-calm.jpg](205128-2026-12-22-plants-one-frame-gap-repeat-before-2-calm.jpg) |
| 20:51:30 | [205130-2026-12-22-plants-one-frame-gap-repeat-before-2-calm.mp4](205130-2026-12-22-plants-one-frame-gap-repeat-before-2-calm.mp4) |
| 20:51:53 | [205153-2026-12-22-plants-one-frame-gap-repeat-after-2-calm.jpg](205153-2026-12-22-plants-one-frame-gap-repeat-after-2-calm.jpg) |
| 20:51:59 | [205159-2026-12-22-plants-one-frame-gap-repeat-after-2-calm.mp4](205159-2026-12-22-plants-one-frame-gap-repeat-after-2-calm.mp4) |
| 20:52:32 | [205232-2026-12-22-plants-one-frame-gap-repeat-before-3-calm.jpg](205232-2026-12-22-plants-one-frame-gap-repeat-before-3-calm.jpg) |
| 20:52:41 | [205241-2026-12-22-plants-one-frame-gap-repeat-before-3-calm.mp4](205241-2026-12-22-plants-one-frame-gap-repeat-before-3-calm.mp4) |
| 20:52:55 | [205255-2026-12-22-plants-one-frame-gap-repeat-after-3-calm.jpg](205255-2026-12-22-plants-one-frame-gap-repeat-after-3-calm.jpg) |
| 20:52:58 | [205258-2026-12-22-plants-one-frame-gap-repeat-after-3-calm.mp4](205258-2026-12-22-plants-one-frame-gap-repeat-after-3-calm.mp4) |
| 20:53:10 | [205310-2026-12-22-plants-one-frame-gap-repeat-before-4-calm.jpg](205310-2026-12-22-plants-one-frame-gap-repeat-before-4-calm.jpg) |
| 20:53:11 | [205311-2026-12-22-o1-day-town-before.jpg](205311-2026-12-22-o1-day-town-before.jpg) |
| 20:53:14 | [205314-2026-12-22-plants-one-frame-gap-repeat-before-4-calm.mp4](205314-2026-12-22-plants-one-frame-gap-repeat-before-4-calm.mp4) |
| 20:53:19 | [205319-2026-12-22-o1-day-town-before.mp4](205319-2026-12-22-o1-day-town-before.mp4) |
| 20:53:32 | [205332-2026-12-22-plants-one-frame-gap-repeat-after-4-calm.jpg](205332-2026-12-22-plants-one-frame-gap-repeat-after-4-calm.jpg) |
| 20:53:36 | [205336-2026-12-22-plants-one-frame-gap-repeat-after-4-calm.mp4](205336-2026-12-22-plants-one-frame-gap-repeat-after-4-calm.mp4) |
| 20:53:51 | [205351-2026-12-22-plants-one-frame-gap-repeat-before-5-calm.jpg](205351-2026-12-22-plants-one-frame-gap-repeat-before-5-calm.jpg) |
| 20:53:53 | [205353-2026-12-22-plants-one-frame-gap-repeat-before-5-calm.mp4](205353-2026-12-22-plants-one-frame-gap-repeat-before-5-calm.mp4) |
| 20:54:11 | [205411-2026-12-22-plants-one-frame-gap-repeat-after-5-calm.jpg](205411-2026-12-22-plants-one-frame-gap-repeat-after-5-calm.jpg) |
| 20:54:14 | [205414-2026-12-22-plants-one-frame-gap-repeat-after-5-calm.mp4](205414-2026-12-22-plants-one-frame-gap-repeat-after-5-calm.mp4) |
| 20:54:16 | [205416-2026-12-22-o1-day-grid-before.jpg](205416-2026-12-22-o1-day-grid-before.jpg) |
| 20:54:30 | [205430-2026-12-22-o1-day-grid-before.mp4](205430-2026-12-22-o1-day-grid-before.mp4) |
| 20:54:37 | [205437-2026-12-22-plants-one-frame-gap-repeat-before-6-calm.jpg](205437-2026-12-22-plants-one-frame-gap-repeat-before-6-calm.jpg) |
| 20:54:42 | [205442-2026-12-22-plants-one-frame-gap-repeat-before-6-calm.mp4](205442-2026-12-22-plants-one-frame-gap-repeat-before-6-calm.mp4) |
| 20:55:00 | [205500-2026-12-22-plants-one-frame-gap-repeat-after-6-calm.jpg](205500-2026-12-22-plants-one-frame-gap-repeat-after-6-calm.jpg) |
| 20:55:05 | [205505-2026-12-22-plants-one-frame-gap-repeat-after-6-calm.mp4](205505-2026-12-22-plants-one-frame-gap-repeat-after-6-calm.mp4) |
| 20:55:09 | [205509-2026-12-22-o1-day-town-after.jpg](205509-2026-12-22-o1-day-town-after.jpg) |
| 20:55:16 | [205516-2026-12-22-o1-day-town-after.mp4](205516-2026-12-22-o1-day-town-after.mp4) |
| 20:55:46 | [205546-2026-12-22-o1-day-grid-after.jpg](205546-2026-12-22-o1-day-grid-after.jpg) |
| 20:55:52 | [205552-2026-12-22-o1-day-grid-after.mp4](205552-2026-12-22-o1-day-grid-after.mp4) |
| 20:55:54 | [205554-2026-12-22-plants-one-frame-gap-calm-before-frame-120.jpg](205554-2026-12-22-plants-one-frame-gap-calm-before-frame-120.jpg) |
| 20:55:55 | [205555-2026-12-22-plants-one-frame-gap-calm-before-frame-121.jpg](205555-2026-12-22-plants-one-frame-gap-calm-before-frame-121.jpg) |
| 20:55:56 | [205556-2026-12-22-plants-one-frame-gap-calm-before-frame-122.jpg](205556-2026-12-22-plants-one-frame-gap-calm-before-frame-122.jpg) |
| 20:55:58 | [205558-2026-12-22-plants-one-frame-gap-calm-after-frame-120.jpg](205558-2026-12-22-plants-one-frame-gap-calm-after-frame-120.jpg) |
| 20:55:59 | [205559-2026-12-22-plants-one-frame-gap-calm-after-frame-121.jpg](205559-2026-12-22-plants-one-frame-gap-calm-after-frame-121.jpg) |
| 20:56:00 | [205600-2026-12-22-plants-one-frame-gap-calm-after-frame-122.jpg](205600-2026-12-22-plants-one-frame-gap-calm-after-frame-122.jpg) |
| 20:56:00 | [205600-2026-12-22-plants-one-frame-gap-calm-before-top-after-bottom.jpg](205600-2026-12-22-plants-one-frame-gap-calm-before-top-after-bottom.jpg) |
| 21:00:57 | [210057-l10a3-after-cobbles-rain-ambient.png](210057-l10a3-after-cobbles-rain-ambient.png) |
| 21:00:58 | [210058-l10a3-after-cobbles-rain-dry.png](210058-l10a3-after-cobbles-rain-dry.png) |
| 21:00:58 | [210058-l10a3-after-cobbles-rain-sky.png](210058-l10a3-after-cobbles-rain-sky.png) |
| 21:00:59 | [210059-l10a3-after-cobbles-sun-ambient.png](210059-l10a3-after-cobbles-sun-ambient.png) |
| 21:01:00 | [210100-l10a3-after-cobbles-sun-sky.png](210100-l10a3-after-cobbles-sun-sky.png) |
| 21:01:00 | [210100-l10a3-after-glitter-evening-ambient.png](210100-l10a3-after-glitter-evening-ambient.png) |
| 21:01:01 | [210101-l10a3-after-glitter-evening-dry.png](210101-l10a3-after-glitter-evening-dry.png) |
| 21:01:02 | [210102-l10a3-after-glitter-evening-sky.png](210102-l10a3-after-glitter-evening-sky.png) |
| 21:01:02 | [210102-l10a3-after-glitter255-evening-ambient.png](210102-l10a3-after-glitter255-evening-ambient.png) |
| 21:01:02 | [210102-l10a3-after-glitter255-evening-dry.png](210102-l10a3-after-glitter255-evening-dry.png) |
| 21:01:03 | [210103-l10a3-after-glitter255-evening-sky.png](210103-l10a3-after-glitter255-evening-sky.png) |
| 21:01:03 | [210103-l10a3-after-low-sun-evening-ambient.png](210103-l10a3-after-low-sun-evening-ambient.png) |
| 21:01:04 | [210104-l10a3-after-low-sun-evening-dry.png](210104-l10a3-after-low-sun-evening-dry.png) |
| 21:01:05 | [210105-l10a3-after-low-sun-evening-sky.png](210105-l10a3-after-low-sun-evening-sky.png) |
| 21:01:05 | [210105-l10a3-after-rain-ambient.png](210105-l10a3-after-rain-ambient.png) |
| 21:01:05 | [210105-l10a3-after-rain-dry.png](210105-l10a3-after-rain-dry.png) |
| 21:01:06 | [210106-l10a3-after-rain-sky.png](210106-l10a3-after-rain-sky.png) |
| 21:01:07 | [210107-l10a3-after-town-night-clear-ambient.png](210107-l10a3-after-town-night-clear-ambient.png) |
| 21:01:08 | [210108-l10a3-after-town-night-clear-sky.png](210108-l10a3-after-town-night-clear-sky.png) |
| 21:01:09 | [210109-l10a3-after-town-night-rain-ambient.png](210109-l10a3-after-town-night-rain-ambient.png) |
| 21:01:09 | [210109-l10a3-after-town-night-rain-dry.png](210109-l10a3-after-town-night-rain-dry.png) |
| 21:01:10 | [210110-l10a3-after-town-night-rain-sky.png](210110-l10a3-after-town-night-rain-sky.png) |
| 21:01:10 | [210110-l10a3-after-vaduz-day-ambient.png](210110-l10a3-after-vaduz-day-ambient.png) |
| 21:01:11 | [210111-l10a3-after-vaduz-day-dry.png](210111-l10a3-after-vaduz-day-dry.png) |
| 21:01:11 | [210111-l10a3-after-vaduz-day-none.png](210111-l10a3-after-vaduz-day-none.png) |
| 21:01:12 | [210112-l10a3-after-vaduz-day-sky.png](210112-l10a3-after-vaduz-day-sky.png) |
| 21:01:13 | [210113-l10a3-after-vaduz-dusk-ambient.png](210113-l10a3-after-vaduz-dusk-ambient.png) |
| 21:01:13 | [210113-l10a3-after-vaduz-dusk-dry.png](210113-l10a3-after-vaduz-dusk-dry.png) |
| 21:01:14 | [210114-l10a3-after-vaduz-dusk-sky.png](210114-l10a3-after-vaduz-dusk-sky.png) |
| 21:01:14 | [210114-l10a3-after-vaduz-night-ambient.png](210114-l10a3-after-vaduz-night-ambient.png) |
| 21:01:15 | [210115-l10a3-after-vaduz-night-dry.png](210115-l10a3-after-vaduz-night-dry.png) |
| 21:01:16 | [210116-l10a3-after-vaduz-night-sky.png](210116-l10a3-after-vaduz-night-sky.png) |
| 21:02:48 | [210248-l10a3-dry-base1-coast.png](210248-l10a3-dry-base1-coast.png) |
| 21:02:49 | [210249-l10a3-dry-base1-forest-road.png](210249-l10a3-dry-base1-forest-road.png) |
| 21:02:51 | [210251-l10a3-dry-base1-night.png](210251-l10a3-dry-base1-night.png) |
| 21:02:51 | [210251-l10a3-dry-base1-town-noon.png](210251-l10a3-dry-base1-town-noon.png) |
| 21:04:26 | [210426-l10a3-dry-after1-coast.png](210426-l10a3-dry-after1-coast.png) |
| 21:04:27 | [210427-l10a3-dry-after1-forest-road.png](210427-l10a3-dry-after1-forest-road.png) |
| 21:04:28 | [210428-l10a3-dry-after1-golden-hour.png](210428-l10a3-dry-after1-golden-hour.png) |
| 21:04:29 | [210429-l10a3-dry-after1-night.png](210429-l10a3-dry-after1-night.png) |
| 21:04:29 | [210429-l10a3-dry-after1-town-noon.png](210429-l10a3-dry-after1-town-noon.png) |
| 21:06:05 | [210605-l10a3-dry-base2-coast.png](210605-l10a3-dry-base2-coast.png) |
| 21:06:07 | [210607-l10a3-dry-base2-golden-hour.png](210607-l10a3-dry-base2-golden-hour.png) |
| 21:06:08 | [210608-l10a3-dry-base2-night.png](210608-l10a3-dry-base2-night.png) |
| 21:06:08 | [210608-l10a3-dry-base2-town-noon.png](210608-l10a3-dry-base2-town-noon.png) |
| 21:07:05 | [210705-perf-o1-ab3-capped-new-r1-town-frames.png](210705-perf-o1-ab3-capped-new-r1-town-frames.png) |
| 21:07:45 | [210745-l10a3-dry-after2-coast.png](210745-l10a3-dry-after2-coast.png) |
| 21:07:45 | [210745-l10a3-dry-after2-forest-road.png](210745-l10a3-dry-after2-forest-road.png) |
| 21:07:46 | [210746-l10a3-dry-after2-golden-hour.png](210746-l10a3-dry-after2-golden-hour.png) |
| 21:07:48 | [210748-l10a3-dry-after2-town-noon.png](210748-l10a3-dry-after2-town-noon.png) |
| 21:08:00 | [210800-o16-o16-after-marge-x-photo-hills-frames.png](210800-o16-o16-after-marge-x-photo-hills-frames.png) |
| 21:08:49 | [210849-perf-o1-ab3-capped-base-r1-town-frames.png](210849-perf-o1-ab3-capped-base-r1-town-frames.png) |
| 21:10:32 | [211032-perf-o1-ab3-capped-new-r2-town-frames.png](211032-perf-o1-ab3-capped-new-r2-town-frames.png) |
| 21:12:15 | [211215-perf-o1-ab3-capped-base-r2-town-frames.png](211215-perf-o1-ab3-capped-base-r2-town-frames.png) |
| 21:13:58 | [211358-perf-o1-ab3-capped-new-r3-town-frames.png](211358-perf-o1-ab3-capped-new-r3-town-frames.png) |
| 21:15:42 | [211542-perf-o1-ab3-capped-base-r3-town-frames.png](211542-perf-o1-ab3-capped-base-r3-town-frames.png) |
| 21:16:04 | [211604-2026-12-22-o1-day-town-before-after.jpg](211604-2026-12-22-o1-day-town-before-after.jpg) |
| 21:16:07 | [211607-2026-12-22-o1-day-grid-before-after.jpg](211607-2026-12-22-o1-day-grid-before-after.jpg) |
| 21:17:39 | [211739-road-lod-v4-town-air-high-full.jpg](211739-road-lod-v4-town-air-high-full.jpg) |
| 21:17:43 | [211743-road-lod-v4-town-air-high-auto.jpg](211743-road-lod-v4-town-air-high-auto.jpg) |
| 21:17:47 | [211747-road-lod-v4-town-air-high-far.jpg](211747-road-lod-v4-town-air-high-far.jpg) |
| 21:17:59 | [211759-road-lod-v4-town-air-low-full.jpg](211759-road-lod-v4-town-air-low-full.jpg) |
| 21:18:03 | [211803-road-lod-v4-town-air-low-auto.jpg](211803-road-lod-v4-town-air-low-auto.jpg) |
| 21:18:28 | [211828-road-lod-v4-town-air-end.jpg](211828-road-lod-v4-town-air-end.jpg) |
| 21:19:02 | [211902-road-lod-v4-bridge-near-high-full.jpg](211902-road-lod-v4-bridge-near-high-full.jpg) |
| 21:19:06 | [211906-road-lod-v4-bridge-near-high-auto.jpg](211906-road-lod-v4-bridge-near-high-auto.jpg) |
| 21:19:10 | [211910-road-lod-v4-bridge-near-high-far.jpg](211910-road-lod-v4-bridge-near-high-far.jpg) |
| 21:19:22 | [211922-road-lod-v4-bridge-near-low-full.jpg](211922-road-lod-v4-bridge-near-low-full.jpg) |
| 21:19:26 | [211926-road-lod-v4-bridge-near-low-auto.jpg](211926-road-lod-v4-bridge-near-low-auto.jpg) |
| 21:19:52 | [211952-road-lod-v4-bridge-near-end.jpg](211952-road-lod-v4-bridge-near-end.jpg) |
| 21:20:16 | [212016-road-lod-flight-town-air-high-full.jpg](212016-road-lod-flight-town-air-high-full.jpg) |
| 21:20:28 | [212028-road-lod-flight-town-air-high-full.mp4](212028-road-lod-flight-town-air-high-full.mp4) |
| 21:20:54 | [212054-road-lod-flight-town-air-high-auto.jpg](212054-road-lod-flight-town-air-high-auto.jpg) |
| 21:21:06 | [212106-road-lod-flight-town-air-high-auto.mp4](212106-road-lod-flight-town-air-high-auto.mp4) |
| 21:21:31 | [212131-road-lod-flight-town-air-low-full.jpg](212131-road-lod-flight-town-air-low-full.jpg) |
| 21:21:41 | [212141-road-lod-flight-town-air-low-full.mp4](212141-road-lod-flight-town-air-low-full.mp4) |
| 21:22:06 | [212206-road-lod-flight-town-air-low-auto.jpg](212206-road-lod-flight-town-air-low-auto.jpg) |
| 21:22:18 | [212218-road-lod-flight-town-air-low-auto.mp4](212218-road-lod-flight-town-air-low-auto.mp4) |
| 21:23:00 | [212300-road-lod-flight-town-air-medium-full.jpg](212300-road-lod-flight-town-air-medium-full.jpg) |
| 21:23:18 | [212318-road-lod-flight-town-air-medium-full.mp4](212318-road-lod-flight-town-air-medium-full.mp4) |
| 21:23:48 | [212348-road-lod-flight-town-air-medium-auto.jpg](212348-road-lod-flight-town-air-medium-auto.jpg) |
| 21:23:58 | [212358-road-lod-flight-town-air-medium-auto.mp4](212358-road-lod-flight-town-air-medium-auto.mp4) |
| 21:25:10 | [212510-l10a-wet-roads-vaduz-day-before.jpg](212510-l10a-wet-roads-vaduz-day-before.jpg) |
| 21:25:11 | [212511-l10a-wet-roads-vaduz-day-after.jpg](212511-l10a-wet-roads-vaduz-day-after.jpg) |
| 21:25:11 | [212511-l10a-wet-roads-vaduz-day-dry.jpg](212511-l10a-wet-roads-vaduz-day-dry.jpg) |
| 21:25:12 | [212512-l10a-wet-roads-vaduz-day-compare.jpg](212512-l10a-wet-roads-vaduz-day-compare.jpg) |
| 21:25:12 | [212512-l10a-wet-roads-vaduz-dusk-after.jpg](212512-l10a-wet-roads-vaduz-dusk-after.jpg) |
| 21:25:12 | [212512-l10a-wet-roads-vaduz-dusk-before.jpg](212512-l10a-wet-roads-vaduz-dusk-before.jpg) |
| 21:25:13 | [212513-l10a-wet-roads-vaduz-dusk-compare.jpg](212513-l10a-wet-roads-vaduz-dusk-compare.jpg) |
| 21:25:13 | [212513-l10a-wet-roads-vaduz-dusk-dry.jpg](212513-l10a-wet-roads-vaduz-dusk-dry.jpg) |
| 21:25:13 | [212513-l10a-wet-roads-vaduz-night-before.jpg](212513-l10a-wet-roads-vaduz-night-before.jpg) |
| 21:25:14 | [212514-l10a-wet-roads-vaduz-night-after.jpg](212514-l10a-wet-roads-vaduz-night-after.jpg) |
| 21:25:14 | [212514-l10a-wet-roads-vaduz-night-compare.jpg](212514-l10a-wet-roads-vaduz-night-compare.jpg) |
| 21:25:14 | [212514-l10a-wet-roads-vaduz-night-dry.jpg](212514-l10a-wet-roads-vaduz-night-dry.jpg) |
| 21:25:15 | [212515-l10a-wet-roads-town-night-rain-after.jpg](212515-l10a-wet-roads-town-night-rain-after.jpg) |
| 21:25:15 | [212515-l10a-wet-roads-town-night-rain-before.jpg](212515-l10a-wet-roads-town-night-rain-before.jpg) |
| 21:25:15 | [212515-l10a-wet-roads-town-night-rain-dry.jpg](212515-l10a-wet-roads-town-night-rain-dry.jpg) |
| 21:25:16 | [212516-l10a-wet-roads-town-night-clear-after.jpg](212516-l10a-wet-roads-town-night-clear-after.jpg) |
| 21:25:16 | [212516-l10a-wet-roads-town-night-clear-before.jpg](212516-l10a-wet-roads-town-night-clear-before.jpg) |
| 21:25:16 | [212516-l10a-wet-roads-town-night-rain-compare.jpg](212516-l10a-wet-roads-town-night-rain-compare.jpg) |
| 21:25:17 | [212517-l10a-wet-roads-cobbles-rain-before.jpg](212517-l10a-wet-roads-cobbles-rain-before.jpg) |
| 21:25:17 | [212517-l10a-wet-roads-town-night-clear-compare.jpg](212517-l10a-wet-roads-town-night-clear-compare.jpg) |
| 21:25:17 | [212517-l10a-wet-roads-town-night-clear-dry.jpg](212517-l10a-wet-roads-town-night-clear-dry.jpg) |
| 21:25:18 | [212518-l10a-wet-roads-cobbles-rain-after.jpg](212518-l10a-wet-roads-cobbles-rain-after.jpg) |
| 21:25:18 | [212518-l10a-wet-roads-cobbles-rain-dry.jpg](212518-l10a-wet-roads-cobbles-rain-dry.jpg) |
| 21:25:19 | [212519-l10a-wet-roads-cobbles-rain-compare.jpg](212519-l10a-wet-roads-cobbles-rain-compare.jpg) |
| 21:25:19 | [212519-l10a-wet-roads-cobbles-sun-after.jpg](212519-l10a-wet-roads-cobbles-sun-after.jpg) |
| 21:25:19 | [212519-l10a-wet-roads-cobbles-sun-before.jpg](212519-l10a-wet-roads-cobbles-sun-before.jpg) |
| 21:25:20 | [212520-l10a-wet-roads-cobbles-sun-dry.jpg](212520-l10a-wet-roads-cobbles-sun-dry.jpg) |
| 21:25:21 | [212521-l10a-wet-roads-cobbles-sun-compare.jpg](212521-l10a-wet-roads-cobbles-sun-compare.jpg) |
| 21:25:21 | [212521-l10a-wet-roads-low-sun-evening-before.jpg](212521-l10a-wet-roads-low-sun-evening-before.jpg) |
| 21:25:22 | [212522-l10a-wet-roads-low-sun-evening-after.jpg](212522-l10a-wet-roads-low-sun-evening-after.jpg) |
| 21:25:22 | [212522-l10a-wet-roads-low-sun-evening-compare.jpg](212522-l10a-wet-roads-low-sun-evening-compare.jpg) |
| 21:25:22 | [212522-l10a-wet-roads-low-sun-evening-dry.jpg](212522-l10a-wet-roads-low-sun-evening-dry.jpg) |
| 21:25:23 | [212523-l10a-wet-roads-glitter-evening-after.jpg](212523-l10a-wet-roads-glitter-evening-after.jpg) |
| 21:25:23 | [212523-l10a-wet-roads-glitter-evening-before.jpg](212523-l10a-wet-roads-glitter-evening-before.jpg) |
| 21:25:24 | [212524-l10a-wet-roads-glitter-evening-compare.jpg](212524-l10a-wet-roads-glitter-evening-compare.jpg) |
| 21:25:24 | [212524-l10a-wet-roads-glitter-evening-dry.jpg](212524-l10a-wet-roads-glitter-evening-dry.jpg) |
| 21:25:24 | [212524-l10a-wet-roads-kaltenbronn-rain-before.jpg](212524-l10a-wet-roads-kaltenbronn-rain-before.jpg) |
| 21:25:25 | [212525-l10a-wet-roads-kaltenbronn-rain-after.jpg](212525-l10a-wet-roads-kaltenbronn-rain-after.jpg) |
| 21:25:25 | [212525-l10a-wet-roads-kaltenbronn-rain-dry.jpg](212525-l10a-wet-roads-kaltenbronn-rain-dry.jpg) |
| 21:25:26 | [212526-l10a-wet-roads-kaltenbronn-rain-compare.jpg](212526-l10a-wet-roads-kaltenbronn-rain-compare.jpg) |
| 21:25:26 | [212526-l10a-wet-roads-vaduz-day-no-ambient-reflection.jpg](212526-l10a-wet-roads-vaduz-day-no-ambient-reflection.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgl2-low-after.jpg](212742-l10a-wet-roads-web-webgl2-low-after.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgl2-low-before.jpg](212742-l10a-wet-roads-web-webgl2-low-before.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgl2-low-compare.jpg](212742-l10a-wet-roads-web-webgl2-low-compare.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgl2-low-dry.jpg](212742-l10a-wet-roads-web-webgl2-low-dry.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgpu-high-after.jpg](212742-l10a-wet-roads-web-webgpu-high-after.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgpu-high-before.jpg](212742-l10a-wet-roads-web-webgpu-high-before.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgpu-high-compare.jpg](212742-l10a-wet-roads-web-webgpu-high-compare.jpg) |
| 21:27:42 | [212742-l10a-wet-roads-web-webgpu-high-dry.jpg](212742-l10a-wet-roads-web-webgpu-high-dry.jpg) |
| 21:35:27 | [213527-road-lod-compare-town-air-high-before-after.jpg](213527-road-lod-compare-town-air-high-before-after.jpg) |
| 21:35:27 | [213527-road-lod-compare-town-ride-low-before-after.jpg](213527-road-lod-compare-town-ride-low-before-after.jpg) |
| 21:35:28 | [213528-road-lod-compare-bridge-air-low-before-after.jpg](213528-road-lod-compare-bridge-air-low-before-after.jpg) |
| 21:35:28 | [213528-road-lod-compare-mountain-air-low-before-after.jpg](213528-road-lod-compare-mountain-air-low-before-after.jpg) |
| 21:35:28 | [213528-road-lod-compare-mountain-ride-low-before-after.jpg](213528-road-lod-compare-mountain-ride-low-before-after.jpg) |
| 21:35:28 | [213528-road-lod-compare-town-air-low-before-after.jpg](213528-road-lod-compare-town-air-low-before-after.jpg) |
| 21:35:29 | [213529-road-lod-compare-bridge-near-high-full-farmesh.jpg](213529-road-lod-compare-bridge-near-high-full-farmesh.jpg) |
| 21:35:29 | [213529-road-lod-compare-country-air-low-before-after.jpg](213529-road-lod-compare-country-air-low-before-after.jpg) |
| 22:24:09 | [222409-road-lod-video-repeat-town-ride-high-full.jpg](222409-road-lod-video-repeat-town-ride-high-full.jpg) |
| 22:24:17 | [222417-road-lod-video-repeat-town-ride-high-full.mp4](222417-road-lod-video-repeat-town-ride-high-full.mp4) |
| 22:24:52 | [222452-road-lod-video-repeat-town-ride-high-auto.jpg](222452-road-lod-video-repeat-town-ride-high-auto.jpg) |
| 22:25:00 | [222500-road-lod-video-repeat-town-ride-high-auto.mp4](222500-road-lod-video-repeat-town-ride-high-auto.mp4) |
| 22:25:33 | [222533-road-lod-video-repeat-town-ride-low-full.jpg](222533-road-lod-video-repeat-town-ride-low-full.jpg) |
| 22:25:41 | [222541-road-lod-video-repeat-town-ride-low-full.mp4](222541-road-lod-video-repeat-town-ride-low-full.mp4) |
| 22:26:14 | [222614-road-lod-video-repeat-town-ride-low-auto.jpg](222614-road-lod-video-repeat-town-ride-low-auto.jpg) |
| 22:26:22 | [222622-road-lod-video-repeat-town-ride-low-auto.mp4](222622-road-lod-video-repeat-town-ride-low-auto.mp4) |
| 22:28:05 | [222805-xr-base-grid-web-xr-headset-broken-layers.png](222805-xr-base-grid-web-xr-headset-broken-layers.png) |
| 22:28:05 | [222805-xr-base-grid-web-xr-headset-quest3-layers.png](222805-xr-base-grid-web-xr-headset-quest3-layers.png) |
| 22:28:05 | [222805-xr-base-grid-web-xr-page-broken-layers.jpg](222805-xr-base-grid-web-xr-page-broken-layers.jpg) |
| 22:28:05 | [222805-xr-base-grid-web-xr-page-opaque.jpg](222805-xr-base-grid-web-xr-page-opaque.jpg) |
| 22:28:05 | [222805-xr-base-grid-web-xr-page-quest3-layers.jpg](222805-xr-base-grid-web-xr-page-quest3-layers.jpg) |
| 22:28:05 | [222805-xr-base-grid-web-xr-page-quest3-no-layers.jpg](222805-xr-base-grid-web-xr-page-quest3-no-layers.jpg) |
| 22:28:05 | [222805-xr-base-grid-web-xr-page-quest3-switch.jpg](222805-xr-base-grid-web-xr-page-quest3-switch.jpg) |
| 22:31:46 | [223146-c301f651-shot-wayland-town-air-frames.jpg](223146-c301f651-shot-wayland-town-air-frames.jpg) |
| 22:34:10 | [223410-o16-o16-after-marge-x-photo-forest-frames.png](223410-o16-o16-after-marge-x-photo-forest-frames.png) |
| 22:37:05 | [223705-c301f651-shot-wayland-country-air-frames.jpg](223705-c301f651-shot-wayland-country-air-frames.jpg) |
| 22:41:49 | [224149-2026-12-22-parked-cars-2-after-parked-street2-l.jpg](224149-2026-12-22-parked-cars-2-after-parked-street2-l.jpg) |
| 22:43:51 | [224351-2026-12-22-parked-cars-2-after-parked-street3-l.jpg](224351-2026-12-22-parked-cars-2-after-parked-street3-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-after-parked-street1-l.jpg](224427-parked-cars-stand-after-parked-street1-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-after-parked-street1-r.jpg](224427-parked-cars-stand-after-parked-street1-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-after-parked-street2-r.jpg](224427-parked-cars-stand-after-parked-street2-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-after-parked-street3-r.jpg](224427-parked-cars-stand-after-parked-street3-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-before-parked-street1-l.jpg](224427-parked-cars-stand-before-parked-street1-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-before-parked-street1-r.jpg](224427-parked-cars-stand-before-parked-street1-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-before-parked-street2-r.jpg](224427-parked-cars-stand-before-parked-street2-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-before-parked-street3-r.jpg](224427-parked-cars-stand-before-parked-street3-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-kerb-l.jpg](224427-parked-cars-stand-joined-parked-kerb-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-kerb-r.jpg](224427-parked-cars-stand-joined-parked-kerb-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-park1-l.jpg](224427-parked-cars-stand-joined-parked-park1-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-street1-l.jpg](224427-parked-cars-stand-joined-parked-street1-l.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-street1-r.jpg](224427-parked-cars-stand-joined-parked-street1-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-street2-r.jpg](224427-parked-cars-stand-joined-parked-street2-r.jpg) |
| 22:44:27 | [224427-parked-cars-stand-joined-parked-street3-r.jpg](224427-parked-cars-stand-joined-parked-street3-r.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-after.jpg](231859-web-xr-web-xr-after.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-blit-stopped.jpg](231859-web-xr-web-xr-blit-stopped.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-flat.jpg](231859-web-xr-web-xr-flat.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-headset-after-a-readback.png](231859-web-xr-web-xr-headset-after-a-readback.png) |
| 23:18:59 | [231859-web-xr-web-xr-headset-broken-layers.png](231859-web-xr-web-xr-headset-broken-layers.png) |
| 23:18:59 | [231859-web-xr-web-xr-headset-opaque.png](231859-web-xr-web-xr-headset-opaque.png) |
| 23:18:59 | [231859-web-xr-web-xr-headset-quest3-layers.png](231859-web-xr-web-xr-headset-quest3-layers.png) |
| 23:18:59 | [231859-web-xr-web-xr-headset-quest3-switch.png](231859-web-xr-web-xr-headset-quest3-switch.png) |
| 23:18:59 | [231859-web-xr-web-xr-lit-errors.jpg](231859-web-xr-web-xr-lit-errors.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-after-a-readback.jpg](231859-web-xr-web-xr-page-after-a-readback.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-broken-layers.jpg](231859-web-xr-web-xr-page-broken-layers.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-opaque.jpg](231859-web-xr-web-xr-page-opaque.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-quest3-layers.jpg](231859-web-xr-web-xr-page-quest3-layers.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-quest3-no-layers.jpg](231859-web-xr-web-xr-page-quest3-no-layers.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-page-quest3-switch.jpg](231859-web-xr-web-xr-page-quest3-switch.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-pair.jpg](231859-web-xr-web-xr-pair.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-quest3-half-no-plants.jpg](231859-web-xr-web-xr-quest3-half-no-plants.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-quest3-left.jpg](231859-web-xr-web-xr-quest3-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-quest3.jpg](231859-web-xr-web-xr-quest3.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-unsupported.jpg](231859-web-xr-web-xr-unsupported.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-vr-site-without-xr.jpg](231859-web-xr-web-xr-vr-site-without-xr.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-beacon-shot.jpg](231859-web-xr-web-xr-xr-beacon-shot.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-computer-left.jpg](231859-web-xr-web-xr-xr-computer-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-computer-right.jpg](231859-web-xr-web-xr-xr-computer-right.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-computer.jpg](231859-web-xr-web-xr-xr-computer.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-copy.png](231859-web-xr-web-xr-xr-copy.png) |
| 23:18:59 | [231859-web-xr-web-xr-xr-down.jpg](231859-web-xr-web-xr-xr-down.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-left.jpg](231859-web-xr-web-xr-xr-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-log-left.jpg](231859-web-xr-web-xr-xr-log-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-log-scrolled-left.jpg](231859-web-xr-web-xr-xr-log-scrolled-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-log.jpg](231859-web-xr-web-xr-xr-log.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-menu-left.jpg](231859-web-xr-web-xr-xr-menu-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-right.jpg](231859-web-xr-web-xr-xr-right.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-standing-left.jpg](231859-web-xr-web-xr-xr-standing-left.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-standing.jpg](231859-web-xr-web-xr-xr-standing.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-000.jpg](231859-web-xr-web-xr-xr-sweep-000.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-001.jpg](231859-web-xr-web-xr-xr-sweep-001.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-002.jpg](231859-web-xr-web-xr-xr-sweep-002.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-003.jpg](231859-web-xr-web-xr-xr-sweep-003.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-004.jpg](231859-web-xr-web-xr-xr-sweep-004.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-005.jpg](231859-web-xr-web-xr-xr-sweep-005.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-006.jpg](231859-web-xr-web-xr-xr-sweep-006.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-007.jpg](231859-web-xr-web-xr-xr-sweep-007.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-008.jpg](231859-web-xr-web-xr-xr-sweep-008.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-009.jpg](231859-web-xr-web-xr-xr-sweep-009.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-010.jpg](231859-web-xr-web-xr-xr-sweep-010.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-011.jpg](231859-web-xr-web-xr-xr-sweep-011.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-012.jpg](231859-web-xr-web-xr-xr-sweep-012.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-013.jpg](231859-web-xr-web-xr-xr-sweep-013.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-014.jpg](231859-web-xr-web-xr-xr-sweep-014.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-015.jpg](231859-web-xr-web-xr-xr-sweep-015.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-016.jpg](231859-web-xr-web-xr-xr-sweep-016.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-017.jpg](231859-web-xr-web-xr-xr-sweep-017.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-018.jpg](231859-web-xr-web-xr-xr-sweep-018.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-019.jpg](231859-web-xr-web-xr-xr-sweep-019.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-020.jpg](231859-web-xr-web-xr-xr-sweep-020.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-021.jpg](231859-web-xr-web-xr-xr-sweep-021.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-022.jpg](231859-web-xr-web-xr-xr-sweep-022.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-023.jpg](231859-web-xr-web-xr-xr-sweep-023.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-024.jpg](231859-web-xr-web-xr-xr-sweep-024.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-025.jpg](231859-web-xr-web-xr-xr-sweep-025.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-026.jpg](231859-web-xr-web-xr-xr-sweep-026.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-027.jpg](231859-web-xr-web-xr-xr-sweep-027.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-028.jpg](231859-web-xr-web-xr-xr-sweep-028.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-029.jpg](231859-web-xr-web-xr-xr-sweep-029.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-030.jpg](231859-web-xr-web-xr-xr-sweep-030.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-031.jpg](231859-web-xr-web-xr-xr-sweep-031.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-032.jpg](231859-web-xr-web-xr-xr-sweep-032.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-033.jpg](231859-web-xr-web-xr-xr-sweep-033.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-034.jpg](231859-web-xr-web-xr-xr-sweep-034.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-035.jpg](231859-web-xr-web-xr-xr-sweep-035.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-036.jpg](231859-web-xr-web-xr-xr-sweep-036.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-037.jpg](231859-web-xr-web-xr-xr-sweep-037.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-038.jpg](231859-web-xr-web-xr-xr-sweep-038.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-039.jpg](231859-web-xr-web-xr-xr-sweep-039.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-040.jpg](231859-web-xr-web-xr-xr-sweep-040.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-041.jpg](231859-web-xr-web-xr-xr-sweep-041.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-042.jpg](231859-web-xr-web-xr-xr-sweep-042.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-043.jpg](231859-web-xr-web-xr-xr-sweep-043.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-044.jpg](231859-web-xr-web-xr-xr-sweep-044.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-045.jpg](231859-web-xr-web-xr-xr-sweep-045.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-046.jpg](231859-web-xr-web-xr-xr-sweep-046.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep-047.jpg](231859-web-xr-web-xr-xr-sweep-047.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-sweep.mp4](231859-web-xr-web-xr-xr-sweep.mp4) |
| 23:18:59 | [231859-web-xr-web-xr-xr-turned.jpg](231859-web-xr-web-xr-xr-turned.jpg) |
| 23:18:59 | [231859-web-xr-web-xr-xr-view.jpg](231859-web-xr-web-xr-xr-view.jpg) |
| 23:22:18 | [232218-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg](232218-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg) |
| 23:22:18 | [232218-leela-OCW-net-recover-after-drop-drop-after-web-mp-drop-5s.jpg](232218-leela-OCW-net-recover-after-drop-drop-after-web-mp-drop-5s.jpg) |
| 23:24:51 | [232451-f9aad4db-dirty-shot-wayland-web-mp-home-wifi-desktop.jpg](232451-f9aad4db-dirty-shot-wayland-web-mp-home-wifi-desktop.jpg) |
| 23:24:51 | [232451-leela-OCW-net-recover-after-drop-drop-after-web-mp-home-wifi.jpg](232451-leela-OCW-net-recover-after-drop-drop-after-web-mp-home-wifi.jpg) |
| 23:27:23 | [232723-f9aad4db-dirty-shot-wayland-web-mp-mobile-4g-desktop.jpg](232723-f9aad4db-dirty-shot-wayland-web-mp-mobile-4g-desktop.jpg) |
| 23:27:23 | [232723-leela-OCW-net-recover-after-drop-drop-after-web-mp-mobile-4g.jpg](232723-leela-OCW-net-recover-after-drop-drop-after-web-mp-mobile-4g.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-headset-broken-layers.png](232905-xr-before-web-xr-headset-broken-layers.png) |
| 23:29:05 | [232905-xr-before-web-xr-headset-opaque.png](232905-xr-before-web-xr-headset-opaque.png) |
| 23:29:05 | [232905-xr-before-web-xr-headset-quest3-layers.png](232905-xr-before-web-xr-headset-quest3-layers.png) |
| 23:29:05 | [232905-xr-before-web-xr-headset-quest3-switch.png](232905-xr-before-web-xr-headset-quest3-switch.png) |
| 23:29:05 | [232905-xr-before-web-xr-page-after-a-readback.jpg](232905-xr-before-web-xr-page-after-a-readback.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-page-broken-layers.jpg](232905-xr-before-web-xr-page-broken-layers.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-page-opaque.jpg](232905-xr-before-web-xr-page-opaque.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-page-quest3-layers.jpg](232905-xr-before-web-xr-page-quest3-layers.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-page-quest3-no-layers.jpg](232905-xr-before-web-xr-page-quest3-no-layers.jpg) |
| 23:29:05 | [232905-xr-before-web-xr-page-quest3-switch.jpg](232905-xr-before-web-xr-page-quest3-switch.jpg) |
| 23:29:56 | [232956-f9aad4db-dirty-shot-wayland-web-mp-bad-desktop.jpg](232956-f9aad4db-dirty-shot-wayland-web-mp-bad-desktop.jpg) |
| 23:29:56 | [232956-leela-OCW-net-recover-after-drop-drop-after-web-mp-bad.jpg](232956-leela-OCW-net-recover-after-drop-drop-after-web-mp-bad.jpg) |
| 23:32:29 | [233229-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg](233229-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg) |
| 23:32:29 | [233229-leela-OCW-net-recover-after-drop-drop-after-web-mp-drop-5s.jpg](233229-leela-OCW-net-recover-after-drop-drop-after-web-mp-drop-5s.jpg) |
| 23:36:41 | [233641-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg](233641-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg) |
| 23:36:41 | [233641-leela-OCW-net-recover-after-drop-drop-before-web-mp-drop-5s.jpg](233641-leela-OCW-net-recover-after-drop-drop-before-web-mp-drop-5s.jpg) |
| 23:39:15 | [233915-f9aad4db-dirty-shot-wayland-web-mp-home-wifi-desktop.jpg](233915-f9aad4db-dirty-shot-wayland-web-mp-home-wifi-desktop.jpg) |
| 23:39:15 | [233915-leela-OCW-net-recover-after-drop-drop-before-web-mp-home-wifi.jpg](233915-leela-OCW-net-recover-after-drop-drop-before-web-mp-home-wifi.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-after.jpg](234007-web-xr-streamed-web-xr-after.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-blit-stopped.jpg](234007-web-xr-streamed-web-xr-blit-stopped.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-flat.jpg](234007-web-xr-streamed-web-xr-flat.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-headset-after-a-readback.png](234007-web-xr-streamed-web-xr-headset-after-a-readback.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-headset-broken-layers.png](234007-web-xr-streamed-web-xr-headset-broken-layers.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-headset-opaque.png](234007-web-xr-streamed-web-xr-headset-opaque.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-headset-quest3-layers.png](234007-web-xr-streamed-web-xr-headset-quest3-layers.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-headset-quest3-switch.png](234007-web-xr-streamed-web-xr-headset-quest3-switch.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-lit-errors.jpg](234007-web-xr-streamed-web-xr-lit-errors.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-after-a-readback.jpg](234007-web-xr-streamed-web-xr-page-after-a-readback.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-broken-layers.jpg](234007-web-xr-streamed-web-xr-page-broken-layers.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-opaque.jpg](234007-web-xr-streamed-web-xr-page-opaque.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-quest3-layers.jpg](234007-web-xr-streamed-web-xr-page-quest3-layers.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-quest3-no-layers.jpg](234007-web-xr-streamed-web-xr-page-quest3-no-layers.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-page-quest3-switch.jpg](234007-web-xr-streamed-web-xr-page-quest3-switch.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-pair.jpg](234007-web-xr-streamed-web-xr-pair.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-quest3-half-no-plants.jpg](234007-web-xr-streamed-web-xr-quest3-half-no-plants.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-quest3-left.jpg](234007-web-xr-streamed-web-xr-quest3-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-quest3.jpg](234007-web-xr-streamed-web-xr-quest3.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-unsupported.jpg](234007-web-xr-streamed-web-xr-unsupported.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-vr-site-without-xr.jpg](234007-web-xr-streamed-web-xr-vr-site-without-xr.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-beacon-shot.jpg](234007-web-xr-streamed-web-xr-xr-beacon-shot.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-computer-left.jpg](234007-web-xr-streamed-web-xr-xr-computer-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-computer-right.jpg](234007-web-xr-streamed-web-xr-xr-computer-right.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-computer.jpg](234007-web-xr-streamed-web-xr-xr-computer.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-copy.png](234007-web-xr-streamed-web-xr-xr-copy.png) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-down.jpg](234007-web-xr-streamed-web-xr-xr-down.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-left.jpg](234007-web-xr-streamed-web-xr-xr-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-log-left.jpg](234007-web-xr-streamed-web-xr-xr-log-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-log-scrolled-left.jpg](234007-web-xr-streamed-web-xr-xr-log-scrolled-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-log.jpg](234007-web-xr-streamed-web-xr-xr-log.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-menu-left.jpg](234007-web-xr-streamed-web-xr-xr-menu-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-right.jpg](234007-web-xr-streamed-web-xr-xr-right.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-standing-left.jpg](234007-web-xr-streamed-web-xr-xr-standing-left.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-standing.jpg](234007-web-xr-streamed-web-xr-xr-standing.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-000.jpg](234007-web-xr-streamed-web-xr-xr-sweep-000.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-001.jpg](234007-web-xr-streamed-web-xr-xr-sweep-001.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-002.jpg](234007-web-xr-streamed-web-xr-xr-sweep-002.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-003.jpg](234007-web-xr-streamed-web-xr-xr-sweep-003.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-004.jpg](234007-web-xr-streamed-web-xr-xr-sweep-004.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-005.jpg](234007-web-xr-streamed-web-xr-xr-sweep-005.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-006.jpg](234007-web-xr-streamed-web-xr-xr-sweep-006.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-007.jpg](234007-web-xr-streamed-web-xr-xr-sweep-007.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-008.jpg](234007-web-xr-streamed-web-xr-xr-sweep-008.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-009.jpg](234007-web-xr-streamed-web-xr-xr-sweep-009.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-010.jpg](234007-web-xr-streamed-web-xr-xr-sweep-010.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-011.jpg](234007-web-xr-streamed-web-xr-xr-sweep-011.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-012.jpg](234007-web-xr-streamed-web-xr-xr-sweep-012.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-013.jpg](234007-web-xr-streamed-web-xr-xr-sweep-013.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-014.jpg](234007-web-xr-streamed-web-xr-xr-sweep-014.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-015.jpg](234007-web-xr-streamed-web-xr-xr-sweep-015.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-016.jpg](234007-web-xr-streamed-web-xr-xr-sweep-016.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-017.jpg](234007-web-xr-streamed-web-xr-xr-sweep-017.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-018.jpg](234007-web-xr-streamed-web-xr-xr-sweep-018.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-019.jpg](234007-web-xr-streamed-web-xr-xr-sweep-019.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-020.jpg](234007-web-xr-streamed-web-xr-xr-sweep-020.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-021.jpg](234007-web-xr-streamed-web-xr-xr-sweep-021.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-022.jpg](234007-web-xr-streamed-web-xr-xr-sweep-022.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-023.jpg](234007-web-xr-streamed-web-xr-xr-sweep-023.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-024.jpg](234007-web-xr-streamed-web-xr-xr-sweep-024.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-025.jpg](234007-web-xr-streamed-web-xr-xr-sweep-025.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-026.jpg](234007-web-xr-streamed-web-xr-xr-sweep-026.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-027.jpg](234007-web-xr-streamed-web-xr-xr-sweep-027.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-028.jpg](234007-web-xr-streamed-web-xr-xr-sweep-028.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-029.jpg](234007-web-xr-streamed-web-xr-xr-sweep-029.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-030.jpg](234007-web-xr-streamed-web-xr-xr-sweep-030.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-031.jpg](234007-web-xr-streamed-web-xr-xr-sweep-031.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-032.jpg](234007-web-xr-streamed-web-xr-xr-sweep-032.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-033.jpg](234007-web-xr-streamed-web-xr-xr-sweep-033.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-034.jpg](234007-web-xr-streamed-web-xr-xr-sweep-034.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-035.jpg](234007-web-xr-streamed-web-xr-xr-sweep-035.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-036.jpg](234007-web-xr-streamed-web-xr-xr-sweep-036.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-037.jpg](234007-web-xr-streamed-web-xr-xr-sweep-037.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-038.jpg](234007-web-xr-streamed-web-xr-xr-sweep-038.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-039.jpg](234007-web-xr-streamed-web-xr-xr-sweep-039.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-040.jpg](234007-web-xr-streamed-web-xr-xr-sweep-040.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-041.jpg](234007-web-xr-streamed-web-xr-xr-sweep-041.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-042.jpg](234007-web-xr-streamed-web-xr-xr-sweep-042.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-043.jpg](234007-web-xr-streamed-web-xr-xr-sweep-043.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-044.jpg](234007-web-xr-streamed-web-xr-xr-sweep-044.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-045.jpg](234007-web-xr-streamed-web-xr-xr-sweep-045.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-046.jpg](234007-web-xr-streamed-web-xr-xr-sweep-046.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep-047.jpg](234007-web-xr-streamed-web-xr-xr-sweep-047.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-sweep.mp4](234007-web-xr-streamed-web-xr-xr-sweep.mp4) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-turned.jpg](234007-web-xr-streamed-web-xr-xr-turned.jpg) |
| 23:40:07 | [234007-web-xr-streamed-web-xr-xr-view.jpg](234007-web-xr-streamed-web-xr-xr-view.jpg) |
| 23:41:49 | [234149-f9aad4db-dirty-shot-wayland-web-mp-mobile-4g-desktop.jpg](234149-f9aad4db-dirty-shot-wayland-web-mp-mobile-4g-desktop.jpg) |
| 23:41:49 | [234149-leela-OCW-net-recover-after-drop-drop-before-web-mp-mobile-4g.jpg](234149-leela-OCW-net-recover-after-drop-drop-before-web-mp-mobile-4g.jpg) |
| 23:44:26 | [234426-f9aad4db-dirty-shot-wayland-web-mp-bad-desktop.jpg](234426-f9aad4db-dirty-shot-wayland-web-mp-bad-desktop.jpg) |
| 23:44:26 | [234426-leela-OCW-net-recover-after-drop-drop-before-web-mp-bad.jpg](234426-leela-OCW-net-recover-after-drop-drop-before-web-mp-bad.jpg) |
| 23:47:05 | [234705-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg](234705-f9aad4db-dirty-shot-wayland-web-mp-drop-5s-desktop.jpg) |
| 23:47:05 | [234705-leela-OCW-net-recover-after-drop-drop-before-web-mp-drop-5s.jpg](234705-leela-OCW-net-recover-after-drop-drop-before-web-mp-drop-5s.jpg) |
| 23:50:51 | [235051-o16-o16-after-marge-x-photo-valley-frames.png](235051-o16-o16-after-marge-x-photo-valley-frames.png) |
