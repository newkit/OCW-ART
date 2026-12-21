# OCW build diary – day 39, 2026-12-19

79 commits (30 merges), +14460 / −2016 lines, 508 images, 0 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:31 | `2c3e7945` (merge) | Merge origin/main into merge/side-dress-profile (spec row 10.70) |
| 01:16 | `5d2db510` (merge) | Merge origin/main into merge/merge-check-first-free (spec row 10.71); voice clippy stays on marge |
| 01:34 | `31de430a` | A newest world version without the ride's zone is skipped (spec 10.71) |
| 01:52 | `c937aa88` | latest follower: tests for fallback at start; fmt |
| 02:54 | `cb968073` | ocw-web: drop test constants that moved with the return check |
| 03:07 | `366a39c8` | Other riders on phones: shared meshes and materials, a few built a frame, the nearest in full (spec 10.72; 14 Phase 10, 10G *Other riders' memory*) |
| 03:11 | `c292cc84` | merge-check: with one Linux group the voice clippy runs as its own group on marge instead of pinning the tests to marge |
| 03:11 | `e734fd2f` (merge) | Merge origin/main into merge/latest-needs-zone (spec row 10.72) |
| 03:51 | `96839553` | Workshop app: the memory exports (wasmMemory, gpuAllocated, gpuTextures) and scripts/diag-workshop-memory.py |
| 04:20 | `c16d32f2` | The workshop app fits a phone's memory (spec 4Q, v10.72): GPU 313/710 MB -> 43/56 MB, wasm 205 -> 130 MB in WebKit as an iPhone |
| 04:20 | `d5d850a1` | Cargo.lock: js-sys for ocw-ui's page glue |
| 05:15 | `4bd3cffa` | diag-workshop-memory: WebKit muted too (spec 11.4) |
| 05:21 | `4418e790` (merge) | Merge origin/main into merge/fix-other-riders-memory (spec row 10.73) |
| 05:35 | `5d291718` | Follower start fallback stays with the same world: remembered last good version, else same world key, else error (spec 10.73) |
| 05:57 | `38ebe4e6` | merge-check: the waiting marker ends when the check drops it (stdin EOF) instead of leaking on the machine |
| 06:03 | `0846bda4` | Follower tests: version names with dates; fmt |
| 06:16 | `eca9d743` | Workshop deep link forwards to the workshop app; phone memory budgets 150/60 and 240/80 MB (spec 10.74; 4Q, 10G) |
| 07:03 | `881d8245` (merge) | Merge origin/main into merge/latest-fallback (spec row 10.74) |
| 07:24 | `0d42033b` | Forward test: Chromium with the mute flags (spec 11.4) |
| 07:55 | `5c0f6f45` (merge) | Merge origin/main into merge/workshop-app-return (spec row 10.75) |
| 08:10 | `357b6daa` (merge) | Merge origin/main into merge/workshop-app-phone-memory (spec row 10.76) |
| 08:10 | `e29cb6c8` | Spec header after the merge (10.76) |
| 08:42 | `a754bea3` (merge) | Merge origin/main into merge/workshop-phone-path (spec row 10.77) |
| 09:13 | `7096c416` | Ground under roads 0.1 m deep; the 5 m ground thinned to 10 m on phones, at Low and in flight (decisions 2026-12-18; 4.3 Q2 (d), Q3 (b); spec row 10.78) |
| 09:27 | `876f06b4` | Flaky test: the mid-ride network test waits on conditions, not a fixed ride time |
| 09:28 | `da8a8a9d` | Fix the test that assumed 0.3 m under a path |
| 09:43 | `99c498c6` | rustfmt |
| 09:59 | `48117fb5` (merge) | Merge origin/main into merge/one-world-e6-part2 (spec row 10.79) |
| 10:19 | `d10e769c` (merge) | Merge fix/flaky-network-mid-ride-test: test-only fix in world_stream.rs |
| 10:31 | `e1a6e277` (merge) | Merge origin/main into merge/gpx-gap-ask-host (spec row 10.80) |
| 11:10 | `b3975137` | Browser ride memory: the renderer gets only the tiles within the keep radius, phones stream a short road ahead, the memory guard has two more steps and never passes its budget silently, a leaked road_clear index cache fixed |
| 11:10 | `d73f2a46` (merge) | Merge origin/main into fix-ios-ride-memory |
| 11:13 | `4ee656a8` | Voice clippy on every build machine: shared clang detection (scripts/find-clang.sh), Fedora/Windows/macOS install steps (spec row 10.81) |
| 11:30 | `7fad2310` | The browser ride's memory grows half as fast with the distance ridden on phones, and the memory guard never passes its budget silently (spec row 10.81, 14 Phase 10 B7) |
| 11:52 | `7d4203ec` | Log panel: the size button folds it to the button row (bar only); the full-height state is gone (spec 10.81) |
| 11:55 | `41bc28cd` (merge) | Merge voice-clippy-deps |
| 12:26 | `346b5df2` | Socks are closed and round all the way up to their top edge: the calf no longer comes through at the back (spec row 10.82) |
| 12:27 | `7fa1b82d` (merge) | Merge fix-ios-ride-memory: browser ride memory on phones (spec row 10.82) |
| 12:44 | `07b77469` | Windows: the VR runtime test compares the searched paths with forward slashes |
| 13:34 | `fa8c2f20` (merge) | Merge log-panel-bar-only (spec row 10.83) |
| 14:08 | `acc2692e` | A kiosk on the Mac: deploy-test.sh macos builds Open Cycling World.app there and installs it into the build account's ~/ocw-kiosk, ocw-kiosk-macos.sh keeps it running in show mode from a LaunchAgent (spec row 10.83, 11.3) |
| 14:08 | `bdf1ad69` | ocw-kiosk-macos.sh: put's argument order, dry-run's exit; the plist lint only on macOS |
| 14:38 | `9871841c` | The roads pass keeps no junction meshes and parks the DTM while reading it |
| 14:39 | `5717f3e5` (merge) | Merge remote-tracking branch 'origin/main' into fix/xr-test-windows-paths |
| 15:07 | `48306308` | The workshop app draws no shadow maps on iOS WebKit with WebGL 2, as the browser app (spec row 10.81) |
| 16:06 | `df552145` | Every item of the workshop and the dressing room shows a name on its tile: named paints, base bodies and age tiles, tests over every list (spec row 10.84) |
| 16:24 | `b3b28c98` | macOS kiosk: keep the Mac awake while the app runs (caffeinate -di, OCW_KIOSK_AWAKE), a shorter status |
| 16:31 | `cec30824` (merge) | Merge macos-kiosk: a kiosk on the Mac (spec row 10.84) |
| 16:51 | `2c95ae88` | Browser ride: a WebGPU pipeline that fails in the driver switches to WebGL 2 (spec row 10.84) |
| 17:20 | `b3933a53` (merge) | Merge fix-ios-workshop-flicker |
| 17:20 | `7ad9b251` | Spec: workshop flicker reference is v10.85 |
| 18:40 | `6532b28e` | ocw-portrait serve: no rendering while idle (waits on the job channel at about 4 frames a second instead of 60 Hz; idle CPU 19 % to 1 % of a core on lavapipe; spec row 10.85) |
| 18:46 | `4b209a83` (merge) | Merge roads-pass-memory: the roads pass keeps no junction meshes, the DTM is parked while read (spec row 10.86) |
| 18:47 | `7992a3f6` | Menu text fields: never stuck, the phone's keyboard on the first tap, an on-screen letter grid (spec 3.2.1) |
| 18:49 | `dc072401` | The workshop has a wooden oak floor: oak planks 12 - 17 cm wide with staggered end joints, a satin sheen and real grain, on the desktop and in both browser builds (spec row 10.86) |
| 18:56 | `c9670a8b` | Workshop item tiles swipe on phones: one horizontal row that follows the finger, snaps to whole tiles, a tap still chooses |
| 18:56 | `b371e376` (merge) | Merge origin/main into workshop-swipe-tiles |
| 19:27 | `5f6b00fc` (merge) | Merge portrait-idle-cpu |
| 19:34 | `d6735ef8` | Build: ocw-ibg-build as a third Linux build machine with its own merge slot (spec 10.86) |
| 19:50 | `cf54b405` | The merge queue, stage 1: spec version numbers given at landing (spec 11.2 *The merge queue*) |
| 19:56 | `37da2bf6` | rustfmt |
| 19:57 | `6620442f` (merge) | Merge menu-text-entry |
| 20:26 | `af489f48` (merge) | Merge workshop-swipe-tiles (spec row renumbered to 10.87) |
| 20:53 | `f8133107` (merge) | Merge merge-queue-1: spec rows numbered at landing, spec_version.py, merge driver for SPECIFICATION.md |
| 20:54 | `d71c2074` | Every run records its profile: per-crate compile times and per-test times in runs.jsonl and the merge-check records, build_trends.py, a Build times card (spec 10.87, dashboard 1.25.0) |
| 20:57 | `4132c1ef` | Text fields typed in place: up/down choose the cursor letter, right confirms, left goes back - no letter grid (spec 3.2.1) |
| 21:41 | `16b3afab` (merge) | Merge remote-tracking branch 'origin/main' into merge/workshop-swipe-tiles |
| 21:52 | `07c47778` | Text fields: the key that ends a field does not act again a frame later (key.tap, forwarded keys); phone test waits for the taps |
| 21:53 | `88bdeebb` (merge) | Merge origin/main into text-entry-inplace (menu-text-entry landed as 10.87; this is 10.88) |
| 22:04 | `226c94b0` | remote.sh: the timing shim's PATH line comes before the split shim's (the sound test reads the run line) |
| 22:09 | `d39f2891` (merge) | Merge remote-tracking branch 'origin/main' into merge/merge-queue-1 |
| 22:14 | `46fea66a` | Text fields: after a field ends with a key, only the keys are skipped for a frame, taps still count (the phone's Back tap) |
| 22:18 | `40b273ed` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 22:22 | `54f06a95` | Merge check: ocw-ibg-build is a voice clippy host (clang-21 there, the voice clippy passed) |
| 23:02 | `1e23d20a` (merge) | Merge text-entry-inplace (spec row renumbered to 10.89) |
| 23:02 | `2c5a036d` | spec: 10.89 reference |
| 23:19 | `01222e05` | Janitor: finished checkouts lose their target/ after one hour idle (OCW_GC_TARGET_IDLE_H), pressure pass above 90 % down to 85 % |
| 23:31 | `8053556d` (merge) | Merge origin/main into merge/portrait-idle-cpu |
| 23:49 | `9f5eabf4` | Slow tests are profiled and split: the wheel contact tests take seconds, not minutes (spec 11.4, v10.89) |

## Builds and build servers

381 build/test runs on the build machines, 228.4 h in total, 62 failed; 1435 server samples; cargo compiled 166892 crates in 79.1 h, 90.7 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 8 | 5.9 | 4.9 | 659 | 0.0 | 2 | 98% |
| leela | 108 | 56.9 | 21.5 | 46779 | 17.8 | 28 | 93% |
| macos | 98 | 17.4 | 13.8 | 39423 | 0.9 | 17 | 100% |
| marge | 156 | 138.7 | 34.8 | 76478 | 72.1 | 14 | 100% |
| ocw-ibg-build | 11 | 9.5 | 4.1 | 3553 | 0.0 | 1 | 91% |

Failed runs:

- 00:18 macos: `cargo test -p ocw-render --lib riders::tests::fifty riders::tests::phones -- --n` (exit 1, log `build-log/001845-macos-3222698.log`)
- 00:18 macos: `cargo test -p ocw-render --lib riders::tests::fifty riders::tests::phones -- --n` (exit 1, log `build-log/001855-macos-3222958.log`)
- 01:22 marge: `OCW_TP_NAME=bf-north-20261219 OCW_ROAD_CLEARANCE_M=0.1 OCW_TP_DATA=$HOME/src/OCW` (exit 143, log `build-log/012225-marge-3415915.log`)
- 02:04 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/020427-leela-3469518.log`)
- 02:04 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/020427-marge-3469519.log`)
- 02:54 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/025412-macos-3587932.log`)
- 03:51 leela: `make workshop-web && rm -rf target/web-workshop-before && cp -a target/web-works` (exit 2, log `build-log/035118-leela-3720374.log`)
- 03:56 macos: `cargo clippy -p ocw-workshop -p ocw-ui -p ocw-render -p ocw-web --all-targets --` (exit 101, log `build-log/035637-macos-3726695.log`)
- 01:55 marge: `OCW_TP_NAME=bf-north-20261219 OCW_ROAD_CLEARANCE_M=0.1 OCW_TP_DATA=$HOME/src/OCW` (exit 4, log `build-log/015540-marge-3457410.log`)
- 04:20 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/042020-marge-3811983.log`)
- 05:37 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/053753-leela-3961405.log`)
- 05:37 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/053753-marge-3961406.log`)
- 06:48 leela: `scripts/two-pass/prof-roads.sh run tiny 48.75,8.20,48.80,8.28 6 && scripts/two-p` (exit 1, log `build-log/064826-leela-4165477.log`)
- 06:32 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/063225-leela-4147800.log`)
- 07:31 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/073144-Win11Builder-79730.log`)
- 09:13 marge: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/091356-marge-362811.log`)
- 09:28 macos: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/092805-macos-437663.log`)
- 04:58 marge: `OCW_TP_NAME=bf-north-20261219 OCW_ROAD_CLEARANCE_M=0.1 OCW_TP_DATA=$HOME/src/OCW` (exit 143, log `build-log/045833-marge-3853632.log`)
- 10:19 leela: `OCW_TP_NAME=bf-north-20261219 OCW_ROAD_CLEARANCE_M=0.1 OCW_TP_DATA=$HOME/ocw-two` (exit 143, log `build-log/101911-leela-557921.log`)
- 11:34 leela: `scripts/two-pass/rpm-measure.sh build old` (exit 1, log `build-log/113453-leela-781557.log`)
- 12:01 leela: `CC=clang-23 CXX=clang++-23 cargo clippy --workspace --all-targets --features ocw` (exit 101, log `build-log/120144-leela-828733.log`)
- 11:30 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/113026-leela-776619.log`)
- 12:25 macos: `cargo clippy --workspace --all-targets --features ocw-desktop/voice -- -D warnin` (exit 101, log `build-log/122524-macos-976187.log`)
- 12:25 macos: `cargo clippy --workspace --all-targets --features ocw-desktop/voice -- -D warnin` (exit 1, log `build-log/122553-macos-976928.log`)
- 12:26 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/122650-macos-978996.log`)
- 11:00 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/110004-Win11Builder-672236.log`)
- 12:26 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/122650-leela-978997.log`)
- 14:22 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/142251-macos-1350286.log`)
- 12:38 marge: `scripts/render-scenes.sh --out test-output/scenes/names --scenes ../../../../../` (exit 1, log `build-log/123836-marge-995779.log`)
- 13:57 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/135734-leela-1260211.log`)
- 14:57 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/145712-leela-1503992.log`)
- 15:07 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/150741-leela-1517294.log`)
- 14:38 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/143835-leela-1423428.log`)
- 15:10 leela: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/151030-leela-1523048.log`)
- 15:50 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/155058-leela-1620595.log`)
- 16:06 leela: `scripts/render-scenes.sh --out test-output/scenes/2026-12-19-160653 --scenes ../` (exit 1, log `build-log/160654-leela-1638198.log`)
- 16:06 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/160654-leela-1638447.log`)
- 16:51 macos: `cargo fmt --all --check && cargo test -p ocw-web render_errors` (exit 1, log `build-log/165113-macos-1871020.log`)
- 16:51 leela: `make web && scripts/test-web-gpu.py --out test-output/web` (exit 1, log `build-log/165109-leela-1870855.log`)
- 17:04 leela: `make web && scripts/test-web-gpu.py --out test-output/web` (exit 1, log `build-log/170416-leela-1943295.log`)
- 17:50 macos: `cargo fmt --all --check && cargo clippy -p ocw-assets -p ocw-render --all-target` (exit 101, log `build-log/175006-macos-2128983.log`)
- 17:58 marge: `make workshop-web > test-output/oak-web-build.log 2>&1 || { tail -30 test-output` (exit 1, log `build-log/175859-marge-2142115.log`)
- 18:11 leela: `cargo test -p ocw-portrait 2>&1 | tail -15; cargo clippy -p ocw-portrait --all-t` (exit 1, log `build-log/181138-leela-2165566.log`)
- 18:30 leela: `cargo build -p ocw-portrait 2>&1 | tail -1; cp target/debug/ocw-portrait ../ocw-` (exit 143, log `build-log/183025-leela-2250829.log`)
- 18:33 leela: `ls /usr/share/vulkan/icd.d/; bash measure/run.sh ../ocw-portrait-before before; ` (exit 143, log `build-log/183358-leela-2256349.log`)
- 18:56 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/185642-marge-2347574.log`)
- 19:32 marge: `source ~/.cargo/env; echo == debug; time (cargo nextest run -p ocw-render --carg` (exit 1, log `build-log/193258-marge-2530370.log`)
- 19:32 ocw-ibg-build: `source ~/.cargo/env; echo == release; time (cargo nextest run -p ocw-render --ca` (exit 1, log `build-log/193258-ocw-ibg-build-2530369.log`)
- 20:21 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 101, log `build-log/202152-macos-2738784.log`)
- 20:27 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 101, log `build-log/202706-macos-2751397.log`)
- 20:27 macos: `cargo clippy -p ocw-client -p ocw-render -p ocw-ui --all-targets -- -D warnings ` (exit 101, log `build-log/202733-macos-2752477.log`)
- 20:40 macos: `cargo test -p ocw-client && cargo test -p ocw-ui && cargo test -p ocw-render men` (exit 101, log `build-log/204005-macos-2773313.log`)
- 20:46 macos: `touch crates/ocw-core/src/lib.rs; cargo check -p ocw-core --timings=json 2>&1 | ` (exit 1, log `build-log/204624-macos-2786431.log`)
- 20:47 macos: `touch crates/ocw-core/src/lib.rs; cargo nextest run -p ocw-core --timings 2>&1 |` (exit 1, log `build-log/204740-macos-2789180.log`)
- 20:50 leela: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/205003-leela-2794299.log`)
- 20:54 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/205408-leela-2807592.log`)
- 21:12 leela: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/211236-leela-2843906.log`)
- 21:13 leela: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/211301-leela-2845066.log`)
- 21:34 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/213444-leela-2999352.log`)
- 23:35 marge: `WEB_GPU=webgl2 scripts/build-web.sh > test-output/riders-memory-build.log 2>&1 &` (exit 1, log `build-log/233510-marge-3576206.log`)
- 23:35 marge: `mkdir -p test-output/riders-memory && WEB_GPU=webgl2 scripts/build-web.sh > test` (exit 1, log `build-log/233522-marge-3576685.log`)
- 16:07 marge: `scripts/render-scenes.sh --out test-output/scenes/2026-12-19-160710 --scenes ../` (exit 1, log `build-log/160710-marge-1639027.log`)

Longest runs:

- 1278 min on marge: `scripts/render-scenes.sh --out test-output/scenes/2026-12-19-160710 --scenes ../`
- 1201 min on marge: `scripts/render-scenes.sh --out test-output/scenes/2026-12-19-172543 --only 'sock`
- 651 min on leela: `scripts/render-scenes.sh --out test-output/scenes/oak-after --only 'workshop-oak`
- 306 min on marge: `OCW_TP_NAME=bf-north-20261219 OCW_ROAD_CLEARANCE_M=0.1 OCW_TP_DATA=$HOME/src/OCW`
- 283 min on marge: `cargo build --release -p ocw-server 2>&1 | tail -2; for v in before:OCW-iosmem-b`

## Token usage

638.9 M tokens in 3,811 model messages (output 1.9 M, cache reads 591.8 M, cache writes 45.2 M, uncached input 9 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 448.0 M | 1.3 M | 2,713 |
| UI & menus | 75.4 M | 222 k | 395 |
| Build, release & infra | 56.8 M | 174 k | 354 |
| Riders & bikes | 28.4 M | 67 k | 152 |
| Worlds & terrain | 12.7 M | 40 k | 80 |
| Planning & spec | 8.6 M | 52 k | 62 |
| Materials & look | 4.3 M | 6 k | 15 |
| Audio & voice | 3.1 M | 16 k | 34 |
| Multiplayer & server | 1.6 M | 2 k | 6 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Fix iOS ride memory crash | Other | 48.2 M | 105 k |
| agent: Menu text entry on phones and pads | UI & menus | 39.7 M | 123 k |
| agent: Swipeable item tiles on phones | Other | 37.0 M | 107 k |
| agent: Merge queue: verges, slots, fixes | Other | 28.8 M | 51 k |
| agent: In-place letter entry for pad and keys | Other | 27.9 M | 104 k |
| agent: Oak wood floor in the workshop | Other | 26.3 M | 86 k |
| coordination: lets keep it for now | Other | 26.1 M | 44 k |
| agent: Fix iOS workshop floor flicker | Other | 25.5 M | 86 k |
| agent: Fix holes at the sock tops | Other | 24.7 M | 62 k |
| agent: Workshop app phone-safe memory | Other | 23.8 M | 76 k |
| agent: Roads pass memory fixes 1 and 2 | Other | 20.7 M | 60 k |
| agent: Other riders' memory on iOS | Riders & bikes | 20.1 M | 38 k |
| agent: macOS deploy and kiosk mode | UI & menus | 12.9 M | 56 k |
| agent: Analyse workshop memory on iOS | Other | 12.7 M | 47 k |
| agent: Profile every build and test run | Build, release & infra | 11.8 M | 66 k |
| agent: Name every workshop item | Other | 11.0 M | 36 k |
| coordination: let the kiosk on mac run as the build accound user | UI & menus | 10.5 M | 11 k |
| agent: Quest 3 WebGPU pipeline failure | Other | 10.4 M | 48 k |
| agent: Checkerboard height solve | Other | 9.9 M | 46 k |
| coordination: 1. yes, 2. at least after one hour. 3. yes, 4. go, 5. go, 6. okay, 7. give me th… | Other | 9.1 M | 24 k |
| agent: Profile roads pass memory | Other | 8.7 M | 44 k |
| agent: iPhone crash with 40 riders | Riders & bikes | 8.3 M | 29 k |
| coordination: how is the profiling doing? | Other | 7.7 M | 9 k |
| coordination: p1a, p2a, do the profiling first (on leela, so it doesnt interfere with marges b… | Build, release & infra | 7.4 M | 9 k |
| agent: Workshop D1/D3: forward and budgets | Other | 7.2 M | 26 k |
| agent: ocwbuild into the build scheduling | Build, release & infra | 7.2 M | 28 k |
| agent: Merge queue: spec + landing numbers | Planning & spec | 7.2 M | 50 k |
| coordination: do you have the build time recorded since day one? when did building became so s… | Build, release & infra | 6.3 M | 12 k |
| coordination: where do I turn on/off the kiosk app on macos | UI & menus | 6.2 M | 12 k |
| agent: Console button and open-console option | Other | 5.3 M | 29 k |
| coordination: check what could be cleaned up on leelas disk | Worlds & terrain | 5.3 M | 11 k |
| coordination: [pasted page log left out] | Other | 5.1 M | 10 k |
| agent: Janitor clears idle checkouts after 1 h | Other | 4.9 M | 19 k |
| coordination: how often did you have to start over the mege checks because a merge went in mai… | Other | 4.9 M | 5 k |
| agent: Latest skips versions without zone | Build, release & infra | 4.0 M | 16 k |
| agent: E5 follow-up: GPX gap asks host | Other | 3.8 M | 4 k |
| coordination: clang is installed on leela | Build, release & infra | 3.6 M | 6 k |
| agent: Merge fix-ios-ride-memory | Other | 3.5 M | 10 k |
| agent: Merge portrait-idle-cpu | Other | 3.5 M | 10 k |
| agent: Split and profile the junction test | Other | 3.5 M | 29 k |

## CO2 footprint (estimate)

**≈ 20 kg CO2e (4.3–99)** – about as much as 280 km in an electric car. 52 kWh (16–221). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 44 | 17 | 3.0–94 |
| Build machines and coordinator | 7.4 | 2.5 | 1.3–5.0 |
| **Total** | 52 | 20 | 4.3–99 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 5.9 busy | 0.77 | 0.26 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 18.2 busy | 1.4 | 0.47 |
| macos | 14.6 busy | 0.44 | 0.15 |
| marge | 23.6 busy | 3.5 | 1.2 |
| ocw-ibg-build | 6.6 busy | 0.66 | 0.23 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 12 (2.3–67) |
| UI & menus | 1.9 (0.30–11) |
| Build, release & infra | 1.2 (0.15–7.3) |
| Riders & bikes | 0.82 (0.15–4.3) |
| Worlds & terrain | 0.31 (0.051–1.8) |
| Planning & spec | 0.20 (0.029–1.2) |
| Audio & voice | 0.11 (0.023–0.53) |
| Materials & look | 0.088 (0.011–0.55) |
| Multiplayer & server | 0.024 (0.001–0.18) |

## Prompts

51 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:12 | would a affect all paths? |
| 00:13 | lets keep it for now |
| 06:10 | D1,D3 as proposed. d4: would the grouping alone solve the issue? |
| 06:26 | planning: we need a solution how to do world builds for large regions with limited memory ressources. imagine, tomorrow i would want to buil |
| 06:44 | p1a, p2a, do the profiling first (on leela, so it doesnt interfere with marges build) |
| 08:50 | how is the profiling doing? |
| 10:10 | how often did you have to start over the mege checks because a merge went in main which required you to rebase and rerun? |
| 10:33 | i cant log into leela, the graphical login screen is not responding. are u connected? |
| 10:44 | i see u use addr2line, can u explain what u are doing with it? |
| 11:01 | what should be installed on leela, mac and windows so that they can run the clippy voice test, too? |
| 11:04 | are those commands in the make deps sections already? |
| 11:06 | yes |
| 11:06 | whats the status of the memory for the road build check on leela? |
| 11:10 | is the road pass on leela already with a memory fix? or what insight are younplanning to get? |
| 11:12 | do you have any insight already with the smaller runs you made? |
| 11:20 | planning: what about solving the road blocks in a check board way, first all black, then all white squares in order to parallelize multiple  |
| 11:24 | do the memory fixes 1,2 and then the checkerboard solve. once thats done, test with a small region if thats fine, do the black forest. |
| 11:47 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/59f64eec-ScreenRecording_12-19-2026_11-31-04_1.mp4" se the flickering in the video, |
| 11:57 | make sure all the items in the dressing room and workshop have a name. i see some without. i also noticed that the socks have some holes at  |
| 12:01 | clang is installed on leela |
| 12:31 | i did a "make deps" on leela. |
| 13:25 | make deps on mac does not want to reinstall the xcode, can you chec its the latest version? if so, fix the make deps. can you check where th |
| 13:36 | is there something that can be deleted from the 280gb macos? that seems alot. |
| 13:37 | didn't you want to install a newer build on the kiosk on marge? |
| 13:42 | so - are you going to build a new release for marge now or not? |
| 13:48 | will the desktop app be build with the latest main, so the merges that go in now will also be part? |
| 13:57 | i've cleanedup a lot of diskspace on mac. the cmdline tools for xcode are installed there too. can you build a latest release for mac os, to |
| 14:00 | let the kiosk on mac run as the build accound user |
| 16:35 | So what's the status of the jobs running? |
| 16:42 | Yes, move the stall C++ headers on Mac. |
| 16:43 | [pasted page log left out] |
| 17:39 | change the floor in the workshop for a nice wooden oak one with a beautiful wood texture |
| 18:03 | i renamed ocw deploy server to ocwweb. the rest stayed the same. |
| 18:04 | i gave it now only 16GB of memory |
| 18:08 | we have a clone of that machine in config.toml: ocwbuild, it's a clone of ocwweb. we will use it as another linux builder. it has 64GB of ra |
| 18:10 | whats the ocw-portrait service and why is it always consuming cpu on ocwweb? |
| 18:14 | yes, stop the unneeded services on ocwbuild. there is a large disk mounted at /srv. use only that. |
| 18:26 | where do I turn on/off the kiosk app on macos |
| 19:30 | which test took 36 minutes? |
| 19:32 | try how this tests behave when compiled optimized |
| 19:33 | is the checkerboard building of the world tiles running? |
| 19:34 | create a merge slot on cow builder, too |
| 19:36 | how do we avoid that parallel merging requires constant retesting, but still benefit from multiple merge slots? |
| 19:39 | yes |
| 20:07 | on the phone/mobile: check if we can use the onboard keyboard. |
| 20:08 | another (better way) would be to select letters by key up down and confirm with pressing right. so we write the text inplace, not requiering |
| 20:19 | do you have the build time recorded since day one? when did building became so slow? |
| 20:43 | what was added 18.11. that could explain the increased build time? can we run all builds in the future with profiling enabled? |
| 21:12 | check what could be cleaned up on leelas disk |
| 23:12 | whats running? |
| 23:15 | 1. yes, 2. at least after one hour. 3. yes, 4. go, 5. go, 6. okay, 7. give me the command |

## Features

20 spec versions added, 19 landed by a merge; 4 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 10.70 | Road walls and slopes | 00:31 `2c3e7945` (merge) | – |
| 10.71 | Merge checks take the first free merge slot instead of choosing a machine at the start | 01:16 `5d2db510` (merge) | – |
| 10.72 | A newest world version without the ride's zone is skipped | 03:11 `e734fd2f` (merge) | – |
| 10.73 | Other riders on phones | 05:21 `4418e790` (merge) | ok at 06:12 (commit) |
| 10.74 | The start fallback of the following game server stays with the same world | 07:03 `881d8245` (merge) | – |
| 10.75 | The account page's Workshop and Dressing room open the workshop app, not the ride app | 07:55 `5c0f6f45` (merge) | – |
| 10.76 | The workshop app fits a phone's memory | 08:10 `357b6daa` (merge) | ok at 05:15 (commit) |
| 10.77 | Workshop and Dressing room open the workshop app on every browser | 08:42 `a754bea3` (merge) | – |
| 10.78 | Ground under roads 0.1 m deep | 09:13 `7096c416` | – |
| 10.79 | Where to ride lists places, not worlds | 09:59 `48117fb5` (merge) | ok at 00:10, 9 suites, 3 passed, 0 failed (commit) |
| 10.80 | GPX that leaves the built world and comes back | 10:31 `e1a6e277` (merge) | ok at 17:55, 2 suites, 6 passed, 0 failed (commit) |
| 10.81 | Every build machine can run the voice clippy | 11:55 `41bc28cd` (merge) | – |
| 10.82 | The browser ride's memory grows half as fast with the distance ridden on phones, and the… | 14:39 `5717f3e5` (merge) | – |
| 10.83 | The browser log panel's size button now hides the log text and keeps the button row, so t… | 14:39 `5717f3e5` (merge) | – |
| 10.84 | A kiosk on the Mac | 16:31 `cec30824` (merge) | – |
| 10.85 | The workshop app draws no shadow maps on iPhones and iPads with WebGL 2, as the browser a… | 17:20 `b3933a53` (merge) | – |
| 10.86 | The roads pass no longer keeps every junction's mesh, and the DTM is parked while it is r… | 22:18 `40b273ed` (merge) | – |
| 10.87 | The menu's text fields | 22:18 `40b273ed` (merge) | – |
| 10.88 | The workshop's and dressing room's item tiles swipe on phones | 23:31 `8053556d` (merge) | ok at 23:34, 2 suites, 11 passed, 2 failed (commit) |
| 10.89 | ocw-portrait serve no longer renders frames while it has no job | 23:31 `8053556d` (merge) | ok at 23:34, 2 suites, 11 passed, 2 failed (commit) |

Deploys:

- 13:37 leela: `7fa1b82d` (ok)
- 13:37 marge: `7fa1b82d` (ok)
- 16:05 macos: `bdf1ad69` (ok)
- 16:28 macos: `b3b28c98` (ok)

## Agent jobs

41 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| day-video-2026-12-18 | ab276de3 | 00:13 | 01:29 | reported |  |  |
| merge-check-first-free | a192ad83 | 00:21 | 00:21 | reported |  |  |
| merge-queue-20261219 | adbc7feb | 00:31 | 10:59 | reported |  |  |
| terrain-grid-5m | ab079ab6 | 00:31 | 00:31 | merged |  |  |
| one-world-e6-part2 | ac193f1d | 00:34 | 00:34 | reported |  |  |
| side-dress-profile | merge-ag | 01:14 | 10:56 | merged |  |  |
| fix-latest-needs-zone | a60d10dd | 01:33 | 02:24 | reported |  |  |
| gpx-gap-ask-host | aada7546 | 02:41 | 02:41 | reported |  |  |
| workshop-app-return | a17e7cde | 03:30 | 03:30 | reported |  |  |
| fix-other-riders-memory | ab681d88 | 03:43 | 03:43 | reported |  |  |
| workshop-memory-analysis | a9d9ba72 | 03:44 | 03:44 | reported |  |  |
| workshop-app-phone-memory | a51fb34e | 03:44 | 05:34 | reported |  |  |
| fix-latest-fallback-same-world | a91f2c78 | 05:34 | 06:05 | reported |  |  |
| workshop-phone-path | afe5f77a | 06:10 | 07:24 | reported |  |  |
| roads-pass-memory-profile | a935b7ea | 06:45 | 11:15 | reported |  |  |
| fix-flaky-network-mid-ride-test | pending | 09:18 |  | started |  |  |
| fix-flaky-network-mid-ride-test | abb72794 | 10:18 | 10:18 | reported |  |  |
| voice-clippy-deps | a9caa31d | 11:55 | 11:55 | reported |  |  |
| voice-clippy-deps | ad837863 | 12:08 | 12:08 | merged |  |  |
| fix-ios-ride-memory | a48c8e0a | 12:27 | 12:27 | reported |  |  |
| log-panel-bar-only | ad62564c | 13:33 | 13:33 | reported |  |  |
| fix-ios-ride-memory | a378071f | 13:37 | 13:37 | merged |  |  |
| log-panel-bar-only | a9414dc3 | 14:39 | 14:39 | merged |  |  |
| macos-kiosk | aa2a4c89 | 16:31 | 16:31 | reported |  |  |
| fix-ios-workshop-flicker | aef9c66c | 17:20 | 17:20 | reported |  |  |
| macos-kiosk | af4ae4b8 | 17:31 | 17:31 | merged |  |  |
| fix-quest-webgpu-pipeline | aa38b62f | 17:35 | 17:35 | reported |  |  |
| roads-pass-memory | adb63057 | 18:46 | 18:46 | reported |  |  |
| merge-fix-ios-workshop-flicker | a49c829c | 19:07 | 19:07 | merged |  |  |
| portrait-idle-cpu | a3a9da5b | 19:15 | 19:15 | reported |  |  |
| menu-text-entry | a4e7f554 | 19:57 | 19:57 | reported |  |  |
| merge-roads-pass-memory | a3aa9222 | 20:08 | 20:08 | merged |  |  |
| workshop-swipe-tiles | a15bb3a9 | 20:26 | 20:26 | reported |  |  |
| merge-queue-1 | a50f137d | 20:53 | 20:53 | reported |  |  |
| merge-menu-text-entry | a9a12b52 | 21:55 | 21:55 | merged |  |  |
| always-profile | a11dca8c | 22:13 | 22:13 | reported |  |  |
| text-entry-inplace | a3a542d7 | 23:01 | 23:01 | reported |  |  |
| merge-workshop-swipe-tiles | a59a4868 | 23:02 | 23:02 | merged |  |  |
| ocwbuild-machine | a1082934 | 23:12 | 23:12 | reported |  |  |
| Janitor clears idle checkouts after 1 h | abbb4051 | 23:50 | 23:52 | merged |  |  |
| Merge janitor-one-hour | aebc7299 | 23:51 | 23:52 | merged |  |  |

## Incidents

227 collected (disk-full 4, janitor-delete 165, machine-offline 23, machine-online 22, runs-failed 1, unit-failed 12), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (timeout) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 98 % |
| 00:02 | janitor-delete | Win11Builder | janitor delete OCW/target (2.0 GB) |
| 00:05 | machine-online | leela | leela back online |
| 00:05 | disk-full | leela | disk home on leela at 92 % |
| 00:06 | machine-offline | leela | leela unreachable (timeout) |
| 00:17 | machine-online | leela | leela back online |
| 00:18 | machine-offline | leela | leela unreachable (timeout) |
| 00:26 | machine-online | leela | leela back online |
| 00:27 | machine-offline | leela | leela unreachable (timeout) |
| 00:30 | janitor-delete | marge | janitor delete OCW-terrain-grid-5m (45.6 GB) |
| 00:30 | janitor-delete | macos | janitor delete OCW-terrain-grid-5m (5.8 GB) |
| 00:39 | machine-online | leela | leela back online |
| 00:41 | machine-offline | leela | leela unreachable (timeout) |
| 00:50 | machine-online | leela | leela back online |
| 00:51 | machine-offline | leela | leela unreachable (timeout) |
| 00:57 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 00:57 | janitor-delete | macos | janitor delete OCW-fix-ios-ride-memory/target (8.5 GB) |
| 01:00 | machine-online | leela | leela back online |
| 01:02 | machine-offline | leela | leela unreachable (timeout) |
| 01:08 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9e3d32fd5cd0ca66/target (29.4 GB) |
| 01:08 | machine-online | leela | leela back online |
| 01:10 | machine-offline | leela | leela unreachable (timeout) |
| 01:15 | janitor-delete | marge | janitor delete OCW-side-dress-profile (88.3 GB) |
| 01:15 | janitor-delete | macos | janitor delete OCW-side-dress-profile (28.2 GB) |
| 01:20 | machine-online | leela | leela back online |
| 01:21 | machine-offline | leela | leela unreachable (timeout) |
| 01:28 | machine-online | leela | leela back online |
| 01:29 | machine-offline | leela | leela unreachable (timeout) |
| 01:35 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:37 | machine-online | leela | leela back online |
| 01:38 | machine-offline | leela | leela unreachable (timeout) |
| 01:41 | machine-online | leela | leela back online |
| 01:42 | machine-offline | leela | leela unreachable (timeout) |
| 01:57 | machine-online | leela | leela back online |
| 01:58 | machine-offline | leela | leela unreachable (timeout) |
| 02:01 | machine-online | leela | leela back online |
| 02:24 | janitor-delete | Win11Builder | janitor delete OCW/target (4.4 GB) |
| 03:00 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 03:00 | janitor-delete | macos | janitor delete OCW-worktree-agent-a35b38f26955e38d0/ (0.0 GB) |
| 03:00 | janitor-delete | macos | janitor delete OCW-worktree-agent-a69b056cc9f7d831a/ (0.0 GB) |
| 03:10 | janitor-delete | marge | janitor delete OCW-paths-before/target (5.9 GB) |
| 03:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:30 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:30 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 03:35 | machine-online | Win11Builder | Win11Builder back online |
| 03:40 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:50 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:00 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 04:00 | janitor-delete | macos | janitor delete OCW-worktree-agent-aef57841b1cde1bdf/ (0.0 GB) |
| 04:00 | janitor-delete | macos | janitor delete OCW-worktree-agent-afaa91c780835f85d/ (0.0 GB) |
| 04:06 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:10 | janitor-delete | marge | janitor delete ~/ocw-release-0.2.10 (1.3 GB) |
| 04:10 | janitor-delete | marge | janitor delete OCW-paths-after/target (6.8 GB) |
| 04:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:27 | machine-online | Win11Builder | Win11Builder back online |
| 04:30 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 04:30 | janitor-delete | leela | janitor delete OCW-gc-merged-checkouts/target (28.9 GB) |
| 05:00 | janitor-delete | macos | janitor alert  (0.0 GB) |

## Media

| Time | File |
|---|---|
| 00:12:46 | [001246-gpx-gap-ask-host-gap-01-ask-ride-on.jpg](001246-gpx-gap-ask-host-gap-01-ask-ride-on.jpg) |
| 00:13:05 | [001305-gpx-gap-ask-host-gap-02-ask-end.jpg](001305-gpx-gap-ask-host-gap-02-ask-end.jpg) |
| 00:13:23 | [001323-gpx-gap-ask-host-gap-03-ask-part-2.jpg](001323-gpx-gap-ask-host-gap-03-ask-part-2.jpg) |
| 01:07:48 | [010748-web-riders-mem-riders45-after-end.png](010748-web-riders-mem-riders45-after-end.png) |
| 01:07:48 | [010748-web-riders-mem-riders45-after-start.png](010748-web-riders-mem-riders45-after-start.png) |
| 01:28:52 | [012852-web-riders-mem-riders45-before-end.png](012852-web-riders-mem-riders45-before-end.png) |
| 01:28:52 | [012852-web-riders-mem-riders45-before-start.png](012852-web-riders-mem-riders45-before-start.png) |
| 01:38:31 | [013831-web-riders-mem-riders45-after2-end.png](013831-web-riders-mem-riders45-after2-end.png) |
| 01:38:31 | [013831-web-riders-mem-riders45-after2-start.png](013831-web-riders-mem-riders45-after2-start.png) |
| 01:50:33 | [015033-web-riders-mem-riders45-before2-end.png](015033-web-riders-mem-riders45-before2-end.png) |
| 01:50:33 | [015033-web-riders-mem-riders45-before2-start.png](015033-web-riders-mem-riders45-before2-start.png) |
| 01:53:32 | [015332-web-riders-mem-riders45-after3-end.png](015332-web-riders-mem-riders45-after3-end.png) |
| 01:53:32 | [015332-web-riders-mem-riders45-after3-start.png](015332-web-riders-mem-riders45-after3-start.png) |
| 02:05:29 | [020529-web-riders-mem-riders45-after4-normal-end.png](020529-web-riders-mem-riders45-after4-normal-end.png) |
| 02:05:29 | [020529-web-riders-mem-riders45-after4-normal-start.png](020529-web-riders-mem-riders45-after4-normal-start.png) |
| 02:16:21 | [021621-web-riders-mem-riders45-after4-saver-end.png](021621-web-riders-mem-riders45-after4-saver-end.png) |
| 02:16:21 | [021621-web-riders-mem-riders45-after4-saver-start.png](021621-web-riders-mem-riders45-after4-saver-start.png) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-dressing-room.jpg](025640-workshop-web-workshop-web-webgl2-dressing-room.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-from-account-mirror.jpg](025640-workshop-web-workshop-web-webgl2-from-account-mirror.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-garage.jpg](025640-workshop-web-workshop-web-webgl2-garage.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-go-ride-door.jpg](025640-workshop-web-workshop-web-webgl2-go-ride-door.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-jersey-designer.jpg](025640-workshop-web-workshop-web-webgl2-jersey-designer.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg](025640-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-signed-in-stand.jpg](025640-workshop-web-workshop-web-webgl2-signed-in-stand.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgl2-workshop.jpg](025640-workshop-web-workshop-web-webgl2-workshop.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-dressing-room.jpg](025640-workshop-web-workshop-web-webgpu-dressing-room.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-from-account-mirror.jpg](025640-workshop-web-workshop-web-webgpu-from-account-mirror.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-garage.jpg](025640-workshop-web-workshop-web-webgpu-garage.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-go-ride-door.jpg](025640-workshop-web-workshop-web-webgpu-go-ride-door.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-jersey-designer.jpg](025640-workshop-web-workshop-web-webgpu-jersey-designer.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg](025640-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-signed-in-stand.jpg](025640-workshop-web-workshop-web-webgpu-signed-in-stand.jpg) |
| 02:56:40 | [025640-workshop-web-workshop-web-webgpu-workshop.jpg](025640-workshop-web-workshop-web-webgpu-workshop.jpg) |
| 02:57:43 | [025743-workshop-memory-run1-full-webkit-workshop.png](025743-workshop-memory-run1-full-webkit-workshop.png) |
| 02:58:02 | [025802-workshop-memory-run1-workshop-webkit-workshop.png](025802-workshop-memory-run1-workshop-webkit-workshop.png) |
| 02:58:08 | [025808-workshop-memory-run1-workshop-webkit-dressing.png](025808-workshop-memory-run1-workshop-webkit-dressing.png) |
| 02:58:48 | [025848-workshop-memory-run1-workshop-webkit-picker.png](025848-workshop-memory-run1-workshop-webkit-picker.png) |
| 03:01:55 | [030155-workshop-memory-run1-full-chromium-workshop.png](030155-workshop-memory-run1-full-chromium-workshop.png) |
| 03:02:04 | [030204-workshop-memory-run1-workshop-chromium-workshop.png](030204-workshop-memory-run1-workshop-chromium-workshop.png) |
| 03:02:09 | [030209-workshop-memory-run1-workshop-chromium-dressing.png](030209-workshop-memory-run1-workshop-chromium-dressing.png) |
| 03:02:47 | [030247-workshop-memory-run1-workshop-chromium-picker.png](030247-workshop-memory-run1-workshop-chromium-picker.png) |
| 03:03:42 | [030342-workshop-memory-run2-full-webkit-workshop.png](030342-workshop-memory-run2-full-webkit-workshop.png) |
| 03:03:47 | [030347-workshop-memory-run2-full-webkit-dressing.png](030347-workshop-memory-run2-full-webkit-dressing.png) |
| 03:04:26 | [030426-workshop-memory-run2-full-webkit-picker.png](030426-workshop-memory-run2-full-webkit-picker.png) |
| 03:04:37 | [030437-workshop-memory-run2-full-chromium-workshop.png](030437-workshop-memory-run2-full-chromium-workshop.png) |
| 03:04:42 | [030442-workshop-memory-run2-full-chromium-dressing.png](030442-workshop-memory-run2-full-chromium-dressing.png) |
| 03:05:20 | [030520-workshop-memory-run2-full-chromium-picker.png](030520-workshop-memory-run2-full-chromium-picker.png) |
| 03:05:32 | [030532-web-riders-mem-riders45-before4-saver-end.png](030532-web-riders-mem-riders45-before4-saver-end.png) |
| 03:05:32 | [030532-web-riders-mem-riders45-before4-saver-start.png](030532-web-riders-mem-riders45-before4-saver-start.png) |
| 03:07:19 | [030719-web-riders-mem-compare-before-after-end.jpg](030719-web-riders-mem-compare-before-after-end.jpg) |
| 03:28:28 | [032828-workshop-memory-run3-full-webkit-workshop.png](032828-workshop-memory-run3-full-webkit-workshop.png) |
| 03:28:33 | [032833-workshop-memory-run3-full-webkit-dressing.png](032833-workshop-memory-run3-full-webkit-dressing.png) |
| 03:28:52 | [032852-workshop-memory-run3-full-webkit-picker.png](032852-workshop-memory-run3-full-webkit-picker.png) |
| 03:29:13 | [032913-workshop-memory-run3-workshop-webkit-dressing.png](032913-workshop-memory-run3-workshop-webkit-dressing.png) |
| 03:29:32 | [032932-workshop-memory-run3-workshop-webkit-picker.png](032932-workshop-memory-run3-workshop-webkit-picker.png) |
| 03:30:04 | [033004-workshop-memory-run4-full-webkit-workshop.png](033004-workshop-memory-run4-full-webkit-workshop.png) |
| 03:30:09 | [033009-workshop-memory-run4-full-webkit-dressing.png](033009-workshop-memory-run4-full-webkit-dressing.png) |
| 03:30:27 | [033027-workshop-memory-run4-full-webkit-picker.png](033027-workshop-memory-run4-full-webkit-picker.png) |
| 03:30:40 | [033040-workshop-memory-run4-workshop-webkit-workshop.png](033040-workshop-memory-run4-workshop-webkit-workshop.png) |
| 03:30:47 | [033047-workshop-memory-run4-workshop-webkit-dressing.png](033047-workshop-memory-run4-workshop-webkit-dressing.png) |
| 03:31:07 | [033107-workshop-memory-run4-workshop-webkit-picker.png](033107-workshop-memory-run4-workshop-webkit-picker.png) |
| 03:39:11 | [033911-workshop-memory-run5-full-webkit-dressing.png](033911-workshop-memory-run5-full-webkit-dressing.png) |
| 03:39:30 | [033930-workshop-memory-run5-full-webkit-picker.png](033930-workshop-memory-run5-full-webkit-picker.png) |
| 03:39:51 | [033951-workshop-memory-run5-workshop-webkit-dressing.png](033951-workshop-memory-run5-workshop-webkit-dressing.png) |
| 03:40:11 | [034011-workshop-memory-run5-workshop-webkit-picker.png](034011-workshop-memory-run5-workshop-webkit-picker.png) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-desktop-before-dressing-room.jpg](040931-workshop-memory-workshop-memory-desktop-before-dressing-room.jpg) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-desktop-before-picker.jpg](040931-workshop-memory-workshop-memory-desktop-before-picker.jpg) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-desktop-before-workshop.jpg](040931-workshop-memory-workshop-memory-desktop-before-workshop.jpg) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-iphone-before-dressing-room.jpg](040931-workshop-memory-workshop-memory-iphone-before-dressing-room.jpg) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-iphone-before-picker.jpg](040931-workshop-memory-workshop-memory-iphone-before-picker.jpg) |
| 04:09:31 | [040931-workshop-memory-workshop-memory-iphone-before-workshop.jpg](040931-workshop-memory-workshop-memory-iphone-before-workshop.jpg) |
| 04:17:30 | [041730-workshop-memory-workshop-memory-desktop-after-dressing-room.jpg](041730-workshop-memory-workshop-memory-desktop-after-dressing-room.jpg) |
| 04:17:30 | [041730-workshop-memory-workshop-memory-desktop-after-picker.jpg](041730-workshop-memory-workshop-memory-desktop-after-picker.jpg) |
| 04:17:30 | [041730-workshop-memory-workshop-memory-iphone-after-dressing-room.jpg](041730-workshop-memory-workshop-memory-iphone-after-dressing-room.jpg) |
| 04:17:30 | [041730-workshop-memory-workshop-memory-iphone-after-picker.jpg](041730-workshop-memory-workshop-memory-iphone-after-picker.jpg) |
| 04:17:30 | [041730-workshop-memory-workshop-memory-iphone-after-workshop.jpg](041730-workshop-memory-workshop-memory-iphone-after-workshop.jpg) |
| 04:26:46 | [042646-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-dressing-room.jpg](042646-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-dressing-room.jpg) |
| 04:26:46 | [042646-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-picker.jpg](042646-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-picker.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-dressing-room.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-dressing-room.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-garage.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-garage.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-go-ride-door.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-go-ride-door.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-jersey-designer.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-jersey-designer.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-signed-in-stand.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-signed-in-stand.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-workshop.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgl2-workshop.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-dressing-room.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-dressing-room.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-jersey-designer.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-jersey-designer.jpg) |
| 04:33:34 | [043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg](043334-marge-OCW-workshop-app-phone-memory-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg) |
| 05:21:00 | [052100-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-dressing-room.jpg](052100-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-dressing-room.jpg) |
| 05:21:00 | [052100-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-picker.jpg](052100-marge-OCW-workshop-app-phone-memory-workshop-memory-workshop-memory-iphone-picker.jpg) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-1min.png](063105-ios-ride-memory-before-saver-1min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-2min.png](063105-ios-ride-memory-before-saver-2min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-3min.png](063105-ios-ride-memory-before-saver-3min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-4min.png](063105-ios-ride-memory-before-saver-4min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-5min.png](063105-ios-ride-memory-before-saver-5min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-6min.png](063105-ios-ride-memory-before-saver-6min.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-end.png](063105-ios-ride-memory-before-saver-end.png) |
| 06:31:05 | [063105-ios-ride-memory-before-saver-start.png](063105-ios-ride-memory-before-saver-start.png) |
| 06:31:21 | [063121-marge-OCW-workshop-phone-path-ride-memory-ride-memory-iphone.jpg](063121-marge-OCW-workshop-phone-path-ride-memory-ride-memory-iphone.jpg) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-1min.png](064221-ios-ride-memory-after-saver-1min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-2min.png](064221-ios-ride-memory-after-saver-2min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-3min.png](064221-ios-ride-memory-after-saver-3min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-4min.png](064221-ios-ride-memory-after-saver-4min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-5min.png](064221-ios-ride-memory-after-saver-5min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-6min.png](064221-ios-ride-memory-after-saver-6min.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-end.png](064221-ios-ride-memory-after-saver-end.png) |
| 06:42:21 | [064221-ios-ride-memory-after-saver-start.png](064221-ios-ride-memory-after-saver-start.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-1min.png](070220-ios-ride-memory-before-saver-solo-1min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-2min.png](070220-ios-ride-memory-before-saver-solo-2min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-3min.png](070220-ios-ride-memory-before-saver-solo-3min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-4min.png](070220-ios-ride-memory-before-saver-solo-4min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-5min.png](070220-ios-ride-memory-before-saver-solo-5min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-6min.png](070220-ios-ride-memory-before-saver-solo-6min.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-end.png](070220-ios-ride-memory-before-saver-solo-end.png) |
| 07:02:20 | [070220-ios-ride-memory-before-saver-solo-start.png](070220-ios-ride-memory-before-saver-solo-start.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-1min.png](070944-ios-ride-memory-after-saver-solo-1min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-2min.png](070944-ios-ride-memory-after-saver-solo-2min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-3min.png](070944-ios-ride-memory-after-saver-solo-3min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-4min.png](070944-ios-ride-memory-after-saver-solo-4min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-5min.png](070944-ios-ride-memory-after-saver-solo-5min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-6min.png](070944-ios-ride-memory-after-saver-solo-6min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-7min.png](070944-ios-ride-memory-after-saver-solo-7min.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-end.png](070944-ios-ride-memory-after-saver-solo-end.png) |
| 07:09:44 | [070944-ios-ride-memory-after-saver-solo-start.png](070944-ios-ride-memory-after-saver-solo-start.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-frames0-1min.png](073102-ios-ride-memory-bisect-frames0-1min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-frames0-3min.png](073102-ios-ride-memory-bisect-frames0-3min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-1min.png](073102-ios-ride-memory-bisect-noaudio-1min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-2min.png](073102-ios-ride-memory-bisect-noaudio-2min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-3min.png](073102-ios-ride-memory-bisect-noaudio-3min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-4min.png](073102-ios-ride-memory-bisect-noaudio-4min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-5min.png](073102-ios-ride-memory-bisect-noaudio-5min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-6min.png](073102-ios-ride-memory-bisect-noaudio-6min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-end.png](073102-ios-ride-memory-bisect-noaudio-end.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noaudio-start.png](073102-ios-ride-memory-bisect-noaudio-start.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-1min.png](073102-ios-ride-memory-bisect-noegui-1min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-2min.png](073102-ios-ride-memory-bisect-noegui-2min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-3min.png](073102-ios-ride-memory-bisect-noegui-3min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-4min.png](073102-ios-ride-memory-bisect-noegui-4min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-5min.png](073102-ios-ride-memory-bisect-noegui-5min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-6min.png](073102-ios-ride-memory-bisect-noegui-6min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-end.png](073102-ios-ride-memory-bisect-noegui-end.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-noegui-start.png](073102-ios-ride-memory-bisect-noegui-start.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-1min.png](073102-ios-ride-memory-bisect-still-1min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-2min.png](073102-ios-ride-memory-bisect-still-2min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-3min.png](073102-ios-ride-memory-bisect-still-3min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-4min.png](073102-ios-ride-memory-bisect-still-4min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-5min.png](073102-ios-ride-memory-bisect-still-5min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-6min.png](073102-ios-ride-memory-bisect-still-6min.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-end.png](073102-ios-ride-memory-bisect-still-end.png) |
| 07:31:02 | [073102-ios-ride-memory-bisect-still-start.png](073102-ios-ride-memory-bisect-still-start.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-1min.png](080439-ios-ride-memory-after2-saver-solo-1min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-2min.png](080439-ios-ride-memory-after2-saver-solo-2min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-3min.png](080439-ios-ride-memory-after2-saver-solo-3min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-4min.png](080439-ios-ride-memory-after2-saver-solo-4min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-5min.png](080439-ios-ride-memory-after2-saver-solo-5min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-6min.png](080439-ios-ride-memory-after2-saver-solo-6min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-7min.png](080439-ios-ride-memory-after2-saver-solo-7min.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-end.png](080439-ios-ride-memory-after2-saver-solo-end.png) |
| 08:04:39 | [080439-ios-ride-memory-after2-saver-solo-start.png](080439-ios-ride-memory-after2-saver-solo-start.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-1min.png](084118-ios-ride-memory-bisect-bots0-1min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-2min.png](084118-ios-ride-memory-bisect-bots0-2min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-3min.png](084118-ios-ride-memory-bisect-bots0-3min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-4min.png](084118-ios-ride-memory-bisect-bots0-4min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-5min.png](084118-ios-ride-memory-bisect-bots0-5min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-6min.png](084118-ios-ride-memory-bisect-bots0-6min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-end.png](084118-ios-ride-memory-bisect-bots0-end.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-bots0-start.png](084118-ios-ride-memory-bisect-bots0-start.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-1min.png](084118-ios-ride-memory-bisect-farviewoff-1min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-2min.png](084118-ios-ride-memory-bisect-farviewoff-2min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-3min.png](084118-ios-ride-memory-bisect-farviewoff-3min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-4min.png](084118-ios-ride-memory-bisect-farviewoff-4min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-5min.png](084118-ios-ride-memory-bisect-farviewoff-5min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-6min.png](084118-ios-ride-memory-bisect-farviewoff-6min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-end.png](084118-ios-ride-memory-bisect-farviewoff-end.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-farviewoff-start.png](084118-ios-ride-memory-bisect-farviewoff-start.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-1min.png](084118-ios-ride-memory-bisect-nodetail-1min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-2min.png](084118-ios-ride-memory-bisect-nodetail-2min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-3min.png](084118-ios-ride-memory-bisect-nodetail-3min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-4min.png](084118-ios-ride-memory-bisect-nodetail-4min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-5min.png](084118-ios-ride-memory-bisect-nodetail-5min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-6min.png](084118-ios-ride-memory-bisect-nodetail-6min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-end.png](084118-ios-ride-memory-bisect-nodetail-end.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-nodetail-start.png](084118-ios-ride-memory-bisect-nodetail-start.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-1min.png](084118-ios-ride-memory-bisect-plain-1min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-2min.png](084118-ios-ride-memory-bisect-plain-2min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-3min.png](084118-ios-ride-memory-bisect-plain-3min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-4min.png](084118-ios-ride-memory-bisect-plain-4min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-5min.png](084118-ios-ride-memory-bisect-plain-5min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-6min.png](084118-ios-ride-memory-bisect-plain-6min.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-end.png](084118-ios-ride-memory-bisect-plain-end.png) |
| 08:41:18 | [084118-ios-ride-memory-bisect-plain-start.png](084118-ios-ride-memory-bisect-plain-start.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-1min.png](091649-ios-ride-memory-bisect-probes-1min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-2min.png](091649-ios-ride-memory-bisect-probes-2min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-3min.png](091649-ios-ride-memory-bisect-probes-3min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-4min.png](091649-ios-ride-memory-bisect-probes-4min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-5min.png](091649-ios-ride-memory-bisect-probes-5min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-6min.png](091649-ios-ride-memory-bisect-probes-6min.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-end.png](091649-ios-ride-memory-bisect-probes-end.png) |
| 09:16:49 | [091649-ios-ride-memory-bisect-probes-start.png](091649-ios-ride-memory-bisect-probes-start.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-1min.png](092746-ios-ride-memory-bisect-probes2-1min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-2min.png](092746-ios-ride-memory-bisect-probes2-2min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-3min.png](092746-ios-ride-memory-bisect-probes2-3min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-4min.png](092746-ios-ride-memory-bisect-probes2-4min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-5min.png](092746-ios-ride-memory-bisect-probes2-5min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-6min.png](092746-ios-ride-memory-bisect-probes2-6min.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-end.png](092746-ios-ride-memory-bisect-probes2-end.png) |
| 09:27:46 | [092746-ios-ride-memory-bisect-probes2-start.png](092746-ios-ride-memory-bisect-probes2-start.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-1min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-1min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-2min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-2min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-3min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-3min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-4min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-4min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-5min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-5min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-6min.png](095119-ios-ride-memory-bisect-jm-jmemo-0-6min.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-end.png](095119-ios-ride-memory-bisect-jm-jmemo-0-end.png) |
| 09:51:19 | [095119-ios-ride-memory-bisect-jm-jmemo-0-start.png](095119-ios-ride-memory-bisect-jm-jmemo-0-start.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-1min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-1min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-2min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-2min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-3min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-3min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-4min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-4min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-5min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-5min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-6min.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-6min.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-end.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-end.png) |
| 09:57:41 | [095741-ios-ride-memory-bisect-jm-jmemo-8000-start.png](095741-ios-ride-memory-bisect-jm-jmemo-8000-start.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-1min.png](102349-ios-ride-memory-bisect-ecs-1min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-2min.png](102349-ios-ride-memory-bisect-ecs-2min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-3min.png](102349-ios-ride-memory-bisect-ecs-3min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-4min.png](102349-ios-ride-memory-bisect-ecs-4min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-5min.png](102349-ios-ride-memory-bisect-ecs-5min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-6min.png](102349-ios-ride-memory-bisect-ecs-6min.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-end.png](102349-ios-ride-memory-bisect-ecs-end.png) |
| 10:23:49 | [102349-ios-ride-memory-bisect-ecs-start.png](102349-ios-ride-memory-bisect-ecs-start.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-1min.png](105904-ios-ride-memory-bisect-placeA-1min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-2min.png](105904-ios-ride-memory-bisect-placeA-2min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-3min.png](105904-ios-ride-memory-bisect-placeA-3min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-4min.png](105904-ios-ride-memory-bisect-placeA-4min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-5min.png](105904-ios-ride-memory-bisect-placeA-5min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-6min.png](105904-ios-ride-memory-bisect-placeA-6min.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-end.png](105904-ios-ride-memory-bisect-placeA-end.png) |
| 10:59:04 | [105904-ios-ride-memory-bisect-placeA-start.png](105904-ios-ride-memory-bisect-placeA-start.png) |
| 11:05:18 | [110518-ios-ride-memory-bisect-placeB-1min.png](110518-ios-ride-memory-bisect-placeB-1min.png) |
| 11:05:18 | [110518-ios-ride-memory-bisect-placeB-2min.png](110518-ios-ride-memory-bisect-placeB-2min.png) |
| 11:05:18 | [110518-ios-ride-memory-bisect-placeB-3min.png](110518-ios-ride-memory-bisect-placeB-3min.png) |
| 11:05:18 | [110518-ios-ride-memory-bisect-placeB-end.png](110518-ios-ride-memory-bisect-placeB-end.png) |
| 11:05:18 | [110518-ios-ride-memory-bisect-placeB-start.png](110518-ios-ride-memory-bisect-placeB-start.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-1min.png](112115-ios-ride-memory-before-main-before-main-1min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-2min.png](112115-ios-ride-memory-before-main-before-main-2min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-3min.png](112115-ios-ride-memory-before-main-before-main-3min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-4min.png](112115-ios-ride-memory-before-main-before-main-4min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-5min.png](112115-ios-ride-memory-before-main-before-main-5min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-6min.png](112115-ios-ride-memory-before-main-before-main-6min.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-end.png](112115-ios-ride-memory-before-main-before-main-end.png) |
| 11:21:15 | [112115-ios-ride-memory-before-main-before-main-start.png](112115-ios-ride-memory-before-main-before-main-start.png) |
| 11:29:41 | [112941-ios-ride-memory-memory-over-distance.png](112941-ios-ride-memory-memory-over-distance.png) |
| 12:15:24 | [121524-marge-OCW-fix-ios-workshop-flicker-ios-flicker-before-diag-workshop-memory-iphone-dressing.jpg](121524-marge-OCW-fix-ios-workshop-flicker-ios-flicker-before-diag-workshop-memory-iphone-dressing.jpg) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-bar-only.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-bar-only.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-copy.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-copy.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-killed.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-killed.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-gpu-log.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-gpu-log.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-gpu.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-gpu.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-wasm-log.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-wasm-log.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-wasm.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-no-wasm.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-reload.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-reload.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-retry-abort.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-retry-abort.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-retry-half.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-retry-half.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-ride.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-ride.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-taps.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-taps.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-too-old-log.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-too-old-log.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-too-old.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-android-too-old.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-copy.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-copy.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-killed.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-killed.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-no-wasm-log.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-no-wasm-log.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-no-wasm.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-no-wasm.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-reload.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-reload.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-retry-abort.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-retry-abort.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-retry-half.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-retry-half.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-taps.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-taps.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-too-old-log.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-too-old-log.png) |
| 12:15:51 | [121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-too-old.png](121551-marge-OCW-log-panel-bar-only-web-log-web-log-iphone-too-old.png) |
| 12:15:51 | [121551-web-log-web-log-iphone-bar-only.png](121551-web-log-web-log-iphone-bar-only.png) |
| 12:15:51 | [121551-web-log-web-log-iphone-ride.png](121551-web-log-web-log-iphone-ride.png) |
| 12:22:56 | [122256-scenes-before-socks-dressing-back-a-tall.jpg](122256-scenes-before-socks-dressing-back-a-tall.jpg) |
| 12:22:56 | [122256-scenes-before-socks-dressing-back-b-aero.jpg](122256-scenes-before-socks-dressing-back-b-aero.jpg) |
| 12:22:56 | [122256-scenes-before-socks-dressing-back-b-standard.jpg](122256-scenes-before-socks-dressing-back-b-standard.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-a-aero.jpg](122256-scenes-before-socks-ride-back-a-aero.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-a-standard.jpg](122256-scenes-before-socks-ride-back-a-standard.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-a-tall.jpg](122256-scenes-before-socks-ride-back-a-tall.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-b-aero.jpg](122256-scenes-before-socks-ride-back-b-aero.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-b-standard.jpg](122256-scenes-before-socks-ride-back-b-standard.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-back-b-tall.jpg](122256-scenes-before-socks-ride-back-b-tall.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-left-a-standard.jpg](122256-scenes-before-socks-ride-left-a-standard.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-left-b-tall.jpg](122256-scenes-before-socks-ride-left-b-tall.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-right-a-standard.jpg](122256-scenes-before-socks-ride-right-a-standard.jpg) |
| 12:22:56 | [122256-scenes-before-socks-ride-right-b-tall.jpg](122256-scenes-before-socks-ride-right-b-tall.jpg) |
| 12:26:44 | [122644-leela-OCW-sock-mesh-fix-scenes-socks-ride-back-b-tall.jpg](122644-leela-OCW-sock-mesh-fix-scenes-socks-ride-back-b-tall.jpg) |
| 12:50:22 | [125022-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after-workshop-memory-iphone-after-dressing.jpg](125022-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after-workshop-memory-iphone-after-dressing.jpg) |
| 12:50:22 | [125022-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after-workshop-memory-iphone-after-picker.jpg](125022-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after-workshop-memory-iphone-after-picker.jpg) |
| 13:25:40 | [132540-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg](132540-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg) |
| 13:26:09 | [132609-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg](132609-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg) |
| 13:27:27 | [132727-5ed5ac0a-shot-wayland-socks-ride-back-a-standard.jpg](132727-5ed5ac0a-shot-wayland-socks-ride-back-a-standard.jpg) |
| 13:33:41 | [133341-5ed5ac0a-shot-wayland-socks-ride-left-a-standard.jpg](133341-5ed5ac0a-shot-wayland-socks-ride-left-a-standard.jpg) |
| 13:35:40 | [133540-5ed5ac0a-shot-wayland-socks-ride-right-a-standard.jpg](133540-5ed5ac0a-shot-wayland-socks-ride-right-a-standard.jpg) |
| 13:41:29 | [134129-5ed5ac0a-shot-wayland-socks-ride-back-a-tall.jpg](134129-5ed5ac0a-shot-wayland-socks-ride-back-a-tall.jpg) |
| 13:41:47 | [134147-5ed5ac0a-shot-wayland-socks-ride-back-a-aero.jpg](134147-5ed5ac0a-shot-wayland-socks-ride-back-a-aero.jpg) |
| 13:42:04 | [134204-5ed5ac0a-shot-wayland-socks-ride-back-b-standard.jpg](134204-5ed5ac0a-shot-wayland-socks-ride-back-b-standard.jpg) |
| 13:48:00 | [134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-2.jpg](134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-2.jpg) |
| 13:48:00 | [134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-3.jpg](134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-3.jpg) |
| 13:48:00 | [134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-4.jpg](134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma-4.jpg) |
| 13:48:00 | [134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma.jpg](134800-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-before-workshop-memory-iphone-before-ma.jpg) |
| 13:49:02 | [134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--2.jpg](134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--2.jpg) |
| 13:49:02 | [134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--3.jpg](134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--3.jpg) |
| 13:49:02 | [134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--4.jpg](134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac--4.jpg) |
| 13:49:02 | [134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac-.jpg](134902-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac-after-workshop-memory-iphone-after-mac-.jpg) |
| 13:50:37 | [135037-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-before-workshop-memory-iphone-before-m-2.jpg](135037-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-before-workshop-memory-iphone-before-m-2.jpg) |
| 13:50:37 | [135037-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-before-workshop-memory-iphone-before-m.jpg](135037-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-before-workshop-memory-iphone-before-m.jpg) |
| 13:51:37 | [135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac-2.jpg](135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac-2.jpg) |
| 13:51:37 | [135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac-3.jpg](135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac-3.jpg) |
| 13:51:37 | [135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac.jpg](135137-macos-OCW-fix-ios-workshop-flicker-ios-flicker-mac2-after-workshop-memory-iphone-after-mac.jpg) |
| 14:02:17 | [140217-text-entry-desktop-letter-grid-arrows.jpg](140217-text-entry-desktop-letter-grid-arrows.jpg) |
| 14:38:42 | [143842-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg](143842-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg) |
| 14:43:59 | [144359-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg](144359-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg) |
| 15:03:37 | [150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-dressin.jpg](150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-dressin.jpg) |
| 15:03:37 | [150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-picker.jpg](150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-picker.jpg) |
| 15:03:37 | [150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-turn-2.jpg](150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-turn-2.jpg) |
| 15:03:37 | [150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-turn-3.jpg](150337-marge-OCW-fix-ios-workshop-flicker-ios-flicker-after2-workshop-memory-iphone-after-turn-3.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-stand-after.jpg](150714-ios-workshop-flicker-workshop-stand-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-stand-before-after.jpg](150714-ios-workshop-flicker-workshop-stand-before-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-stand-before.jpg](150714-ios-workshop-flicker-workshop-stand-before.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-stand-mac-applegpu-before.jpg](150714-ios-workshop-flicker-workshop-stand-mac-applegpu-before.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-turn-1-after.jpg](150714-ios-workshop-flicker-workshop-turn-1-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-turn-1-before-after.jpg](150714-ios-workshop-flicker-workshop-turn-1-before-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-turn-1-before.jpg](150714-ios-workshop-flicker-workshop-turn-1-before.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-workshop-after.jpg](150714-ios-workshop-flicker-workshop-workshop-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-workshop-before-after.jpg](150714-ios-workshop-flicker-workshop-workshop-before-after.jpg) |
| 15:07:14 | [150714-ios-workshop-flicker-workshop-workshop-before.jpg](150714-ios-workshop-flicker-workshop-workshop-before.jpg) |
| 15:32:03 | [153203-text-entry-desktop-letter-grid-arrows.jpg](153203-text-entry-desktop-letter-grid-arrows.jpg) |
| 16:05:08 | [160508-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg](160508-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg) |
| 16:05:08 | [160508-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-swiped.jpg](160508-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-swiped.jpg) |
| 16:07:57 | [160757-web-text-entry-web-text-entry-webkit-after-back.png](160757-web-text-entry-web-text-entry-webkit-after-back.png) |
| 16:07:57 | [160757-web-text-entry-web-text-entry-webkit-letter-grid.png](160757-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 16:07:57 | [160757-web-text-entry-web-text-entry-webkit-search-keyboard.png](160757-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 16:07:57 | [160757-web-text-entry-web-text-entry-webkit-search-results.png](160757-web-text-entry-web-text-entry-webkit-search-results.png) |
| 16:11:49 | [161149-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg](161149-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg) |
| 16:11:49 | [161149-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-swiped.jpg](161149-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-swiped.jpg) |
| 16:35:07 | [163507-346b5df2-shot-wayland-socks-ride-back-a-standard.jpg](163507-346b5df2-shot-wayland-socks-ride-back-a-standard.jpg) |
| 16:47:44 | [164744-346b5df2-shot-wayland-socks-ride-left-a-standard.jpg](164744-346b5df2-shot-wayland-socks-ride-left-a-standard.jpg) |
| 16:48:03 | [164803-346b5df2-shot-wayland-socks-ride-right-a-standard.jpg](164803-346b5df2-shot-wayland-socks-ride-right-a-standard.jpg) |
| 16:58:27 | [165827-346b5df2-shot-wayland-socks-ride-back-a-tall.jpg](165827-346b5df2-shot-wayland-socks-ride-back-a-tall.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-device-webgl2.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-device-webgl2.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-forced-webgpu.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-forced-webgpu.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-iphone-safari.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-iphone-safari.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-noframe-webgl2.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-noframe-webgl2.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-note.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-note.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-switching.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-switching.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-webgl2.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-pipeline-webgl2.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-uncaptured-webgl2.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-uncaptured-webgl2.jpg) |
| 17:01:20 | [170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-webgpu.jpg](170120-leela-OCW-fix-quest-webgpu-pipeline-web-web-gpu-webgpu.jpg) |
| 17:07:35 | [170735-346b5df2-shot-wayland-socks-ride-back-a-aero.jpg](170735-346b5df2-shot-wayland-socks-ride-back-a-aero.jpg) |
| 17:08:05 | [170805-346b5df2-shot-wayland-socks-ride-back-b-standard.jpg](170805-346b5df2-shot-wayland-socks-ride-back-b-standard.jpg) |
| 17:08:10 | [170810-web-web-gpu-device-webgl2.jpg](170810-web-web-gpu-device-webgl2.jpg) |
| 17:08:10 | [170810-web-web-gpu-forced-webgpu.jpg](170810-web-web-gpu-forced-webgpu.jpg) |
| 17:08:10 | [170810-web-web-gpu-iphone-safari.jpg](170810-web-web-gpu-iphone-safari.jpg) |
| 17:08:10 | [170810-web-web-gpu-noframe-webgl2.jpg](170810-web-web-gpu-noframe-webgl2.jpg) |
| 17:08:10 | [170810-web-web-gpu-pipeline-note-ride.jpg](170810-web-web-gpu-pipeline-note-ride.jpg) |
| 17:08:10 | [170810-web-web-gpu-pipeline-note.jpg](170810-web-web-gpu-pipeline-note.jpg) |
| 17:08:10 | [170810-web-web-gpu-pipeline-switching.jpg](170810-web-web-gpu-pipeline-switching.jpg) |
| 17:08:10 | [170810-web-web-gpu-pipeline-webgl2.jpg](170810-web-web-gpu-pipeline-webgl2.jpg) |
| 17:08:10 | [170810-web-web-gpu-uncaptured-webgl2.jpg](170810-web-web-gpu-uncaptured-webgl2.jpg) |
| 17:08:10 | [170810-web-web-gpu-webgpu.jpg](170810-web-web-gpu-webgpu.jpg) |
| 17:15:30 | [171530-346b5df2-shot-wayland-socks-ride-back-b-tall.jpg](171530-346b5df2-shot-wayland-socks-ride-back-b-tall.jpg) |
| 17:23:06 | [172306-346b5df2-shot-wayland-socks-ride-left-b-tall.jpg](172306-346b5df2-shot-wayland-socks-ride-left-b-tall.jpg) |
| 17:23:24 | [172324-346b5df2-shot-wayland-socks-ride-right-b-tall.jpg](172324-346b5df2-shot-wayland-socks-ride-right-b-tall.jpg) |
| 17:23:43 | [172343-346b5df2-shot-wayland-socks-ride-back-b-aero.jpg](172343-346b5df2-shot-wayland-socks-ride-back-b-aero.jpg) |
| 17:24:11 | [172411-346b5df2-shot-wayland-socks-dressing-back-a-tall.jpg](172411-346b5df2-shot-wayland-socks-dressing-back-a-tall.jpg) |
| 17:24:40 | [172440-346b5df2-shot-wayland-socks-dressing-back-b-standard.jpg](172440-346b5df2-shot-wayland-socks-dressing-back-b-standard.jpg) |
| 17:25:09 | [172509-346b5df2-shot-wayland-socks-dressing-back-b-aero.jpg](172509-346b5df2-shot-wayland-socks-dressing-back-b-aero.jpg) |
| 17:25:43 | [172543-scenes-before-socks-dressing-back-a-tall.jpg](172543-scenes-before-socks-dressing-back-a-tall.jpg) |
| 17:25:43 | [172543-scenes-before-socks-dressing-back-b-aero.jpg](172543-scenes-before-socks-dressing-back-b-aero.jpg) |
| 17:25:43 | [172543-scenes-before-socks-dressing-back-b-standard.jpg](172543-scenes-before-socks-dressing-back-b-standard.jpg) |
| 17:32:40 | [173240-web-web-gpu-device-webgl2.jpg](173240-web-web-gpu-device-webgl2.jpg) |
| 17:32:40 | [173240-web-web-gpu-forced-webgpu.jpg](173240-web-web-gpu-forced-webgpu.jpg) |
| 17:32:40 | [173240-web-web-gpu-iphone-safari.jpg](173240-web-web-gpu-iphone-safari.jpg) |
| 17:32:40 | [173240-web-web-gpu-noframe-webgl2.jpg](173240-web-web-gpu-noframe-webgl2.jpg) |
| 17:32:40 | [173240-web-web-gpu-pipeline-note-ride.jpg](173240-web-web-gpu-pipeline-note-ride.jpg) |
| 17:32:40 | [173240-web-web-gpu-pipeline-note.jpg](173240-web-web-gpu-pipeline-note.jpg) |
| 17:32:40 | [173240-web-web-gpu-pipeline-switching.jpg](173240-web-web-gpu-pipeline-switching.jpg) |
| 17:32:40 | [173240-web-web-gpu-pipeline-webgl2.jpg](173240-web-web-gpu-pipeline-webgl2.jpg) |
| 17:32:40 | [173240-web-web-gpu-uncaptured-webgl2.jpg](173240-web-web-gpu-uncaptured-webgl2.jpg) |
| 17:32:40 | [173240-web-web-gpu-webgpu.jpg](173240-web-web-gpu-webgpu.jpg) |
| 17:40:21 | [174021-web-text-entry-web-text-entry-webkit-after-back.png](174021-web-text-entry-web-text-entry-webkit-after-back.png) |
| 17:40:21 | [174021-web-text-entry-web-text-entry-webkit-letter-grid.png](174021-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 17:40:21 | [174021-web-text-entry-web-text-entry-webkit-search-keyboard.png](174021-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 17:40:21 | [174021-web-text-entry-web-text-entry-webkit-search-results.png](174021-web-text-entry-web-text-entry-webkit-search-results.png) |
| 17:42:17 | [174217-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-open.jpg](174217-marge-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-open.jpg) |
| 17:50:42 | [175042-web-text-entry-web-text-entry-webkit-after-back.png](175042-web-text-entry-web-text-entry-webkit-after-back.png) |
| 17:50:42 | [175042-web-text-entry-web-text-entry-webkit-letter-grid.png](175042-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 17:50:42 | [175042-web-text-entry-web-text-entry-webkit-search-keyboard.png](175042-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 17:50:42 | [175042-web-text-entry-web-text-entry-webkit-search-results.png](175042-web-text-entry-web-text-entry-webkit-search-results.png) |
| 17:52:06 | [175206-web-text-entry-web-text-entry-webkit-after-back.png](175206-web-text-entry-web-text-entry-webkit-after-back.png) |
| 17:52:06 | [175206-web-text-entry-web-text-entry-webkit-letter-grid.png](175206-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 17:52:06 | [175206-web-text-entry-web-text-entry-webkit-search-keyboard.png](175206-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 17:52:06 | [175206-web-text-entry-web-text-entry-webkit-search-results.png](175206-web-text-entry-web-text-entry-webkit-search-results.png) |
| 17:53:10 | [175310-web-text-entry-web-text-entry-webkit-after-back.png](175310-web-text-entry-web-text-entry-webkit-after-back.png) |
| 17:53:10 | [175310-web-text-entry-web-text-entry-webkit-letter-grid.png](175310-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 17:53:10 | [175310-web-text-entry-web-text-entry-webkit-search-keyboard.png](175310-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 17:53:10 | [175310-web-text-entry-web-text-entry-webkit-search-results.png](175310-web-text-entry-web-text-entry-webkit-search-results.png) |
| 17:59:19 | [175919-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-open.jpg](175919-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-open.jpg) |
| 17:59:19 | [175919-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-swiped.jpg](175919-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-debug-head-helmet-swiped.jpg) |
| 18:07:37 | [180737-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg](180737-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-open.jpg) |
| 18:07:37 | [180737-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-swiped.jpg](180737-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-helmet-swiped.jpg) |
| 18:09:57 | [180957-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg](180957-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-open.jpg) |
| 18:09:57 | [180957-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-swiped.jpg](180957-leela-OCW-workshop-swipe-tiles-workshop-swipe-swipe-after-head-hair-swiped.jpg) |
| 18:12:51 | [181251-web-text-entry-web-text-entry-webkit-after-back.png](181251-web-text-entry-web-text-entry-webkit-after-back.png) |
| 18:12:51 | [181251-web-text-entry-web-text-entry-webkit-letter-grid.png](181251-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 18:12:51 | [181251-web-text-entry-web-text-entry-webkit-search-keyboard.png](181251-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 18:12:51 | [181251-web-text-entry-web-text-entry-webkit-search-results.png](181251-web-text-entry-web-text-entry-webkit-search-results.png) |
| 18:28:50 | [182850-3c9f1dc3-dirty-shot-wayland-workshop-oak-stand.jpg](182850-3c9f1dc3-dirty-shot-wayland-workshop-oak-stand.jpg) |
| 18:29:01 | [182901-3c9f1dc3-dirty-shot-wayland-workshop-oak-overview.jpg](182901-3c9f1dc3-dirty-shot-wayland-workshop-oak-overview.jpg) |
| 18:29:16 | [182916-3c9f1dc3-dirty-shot-wayland-workshop-oak-dressing.jpg](182916-3c9f1dc3-dirty-shot-wayland-workshop-oak-dressing.jpg) |
| 18:31:29 | [183129-workshop-swipe-swipe-after-head-helmet-open.jpg](183129-workshop-swipe-swipe-after-head-helmet-open.jpg) |
| 18:31:29 | [183129-workshop-swipe-swipe-after-head-helmet-swiped.jpg](183129-workshop-swipe-swipe-after-head-helmet-swiped.jpg) |
| 18:31:30 | [183130-workshop-swipe-swipe-before-head-helmet-open.jpg](183130-workshop-swipe-swipe-before-head-helmet-open.jpg) |
| 18:31:30 | [183130-workshop-swipe-swipe-before-head-helmet-swiped.jpg](183130-workshop-swipe-swipe-before-head-helmet-swiped.jpg) |
| 18:34:52 | [183452-workshop-swipe-swipe-after-head-hair-open.jpg](183452-workshop-swipe-swipe-after-head-hair-open.jpg) |
| 18:34:52 | [183452-workshop-swipe-swipe-after-head-hair-swiped.jpg](183452-workshop-swipe-swipe-after-head-hair-swiped.jpg) |
| 18:35:30 | [183530-oak-floor-memory-before-workshop-memory-desktop-before-dressing-room.jpg](183530-oak-floor-memory-before-workshop-memory-desktop-before-dressing-room.jpg) |
| 18:35:30 | [183530-oak-floor-memory-before-workshop-memory-desktop-before-picker.jpg](183530-oak-floor-memory-before-workshop-memory-desktop-before-picker.jpg) |
| 18:35:30 | [183530-oak-floor-memory-before-workshop-memory-iphone-before-dressing-room.jpg](183530-oak-floor-memory-before-workshop-memory-iphone-before-dressing-room.jpg) |
| 18:35:30 | [183530-oak-floor-memory-before-workshop-memory-iphone-before-picker.jpg](183530-oak-floor-memory-before-workshop-memory-iphone-before-picker.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgl2-dressing-room.jpg](183709-oak-floor-web390-before-workshop-web-webgl2-dressing-room.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgl2-garage.jpg](183709-oak-floor-web390-before-workshop-web-webgl2-garage.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgl2-go-ride-door.jpg](183709-oak-floor-web390-before-workshop-web-webgl2-go-ride-door.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgl2-jersey-designer.jpg](183709-oak-floor-web390-before-workshop-web-webgl2-jersey-designer.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgl2-workshop.jpg](183709-oak-floor-web390-before-workshop-web-webgl2-workshop.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgpu-dressing-room.jpg](183709-oak-floor-web390-before-workshop-web-webgpu-dressing-room.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgpu-garage.jpg](183709-oak-floor-web390-before-workshop-web-webgpu-garage.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgpu-go-ride-door.jpg](183709-oak-floor-web390-before-workshop-web-webgpu-go-ride-door.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgpu-jersey-designer.jpg](183709-oak-floor-web390-before-workshop-web-webgpu-jersey-designer.jpg) |
| 18:37:09 | [183709-oak-floor-web390-before-workshop-web-webgpu-workshop.jpg](183709-oak-floor-web390-before-workshop-web-webgpu-workshop.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-desktop-after-dressing-room.jpg](184422-oak-floor-memory-after-workshop-memory-desktop-after-dressing-room.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-desktop-after-picker.jpg](184422-oak-floor-memory-after-workshop-memory-desktop-after-picker.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-desktop-after-workshop.jpg](184422-oak-floor-memory-after-workshop-memory-desktop-after-workshop.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-iphone-after-dressing-room.jpg](184422-oak-floor-memory-after-workshop-memory-iphone-after-dressing-room.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-iphone-after-picker.jpg](184422-oak-floor-memory-after-workshop-memory-iphone-after-picker.jpg) |
| 18:44:22 | [184422-oak-floor-memory-after-workshop-memory-iphone-after-workshop.jpg](184422-oak-floor-memory-after-workshop-memory-iphone-after-workshop.jpg) |
| 18:45:03 | [184503-web-text-entry-web-text-entry-webkit-after-back.png](184503-web-text-entry-web-text-entry-webkit-after-back.png) |
| 18:45:03 | [184503-web-text-entry-web-text-entry-webkit-letter-grid.png](184503-web-text-entry-web-text-entry-webkit-letter-grid.png) |
| 18:45:03 | [184503-web-text-entry-web-text-entry-webkit-search-keyboard.png](184503-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 18:45:03 | [184503-web-text-entry-web-text-entry-webkit-search-results.png](184503-web-text-entry-web-text-entry-webkit-search-results.png) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgl2-dressing-room.jpg](184600-oak-floor-web390-after-workshop-web-webgl2-dressing-room.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgl2-garage.jpg](184600-oak-floor-web390-after-workshop-web-webgl2-garage.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgl2-go-ride-door.jpg](184600-oak-floor-web390-after-workshop-web-webgl2-go-ride-door.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgl2-jersey-designer.jpg](184600-oak-floor-web390-after-workshop-web-webgl2-jersey-designer.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgl2-workshop.jpg](184600-oak-floor-web390-after-workshop-web-webgl2-workshop.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgpu-dressing-room.jpg](184600-oak-floor-web390-after-workshop-web-webgpu-dressing-room.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgpu-garage.jpg](184600-oak-floor-web390-after-workshop-web-webgpu-garage.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgpu-go-ride-door.jpg](184600-oak-floor-web390-after-workshop-web-webgpu-go-ride-door.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgpu-jersey-designer.jpg](184600-oak-floor-web390-after-workshop-web-webgpu-jersey-designer.jpg) |
| 18:46:00 | [184600-oak-floor-web390-after-workshop-web-webgpu-workshop.jpg](184600-oak-floor-web390-after-workshop-web-webgpu-workshop.jpg) |
| 18:55:36 | [185536-workshop-swipe-desktop-after-hair.jpg](185536-workshop-swipe-desktop-after-hair.jpg) |
| 18:55:36 | [185536-workshop-swipe-desktop-after-helmet.jpg](185536-workshop-swipe-desktop-after-helmet.jpg) |
| 18:55:36 | [185536-workshop-swipe-desktop-before-hair.jpg](185536-workshop-swipe-desktop-before-hair.jpg) |
| 18:55:36 | [185536-workshop-swipe-desktop-before-helmet.jpg](185536-workshop-swipe-desktop-before-helmet.jpg) |
| 18:55:52 | [185552-workshop-swipe-compare-phone-helmet-before-after.jpg](185552-workshop-swipe-compare-phone-helmet-before-after.jpg) |
| 18:55:53 | [185553-workshop-swipe-compare-desktop-hair-before-after.jpg](185553-workshop-swipe-compare-desktop-hair-before-after.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-dressing-room.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-dressing-room.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-picker.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-picker.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-stand.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-stand.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-1.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-1.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-2.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-2.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-3.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-turn-3.jpg) |
| 18:58:43 | [185843-oak-floor-memory-final-workshop-memory-iphone-final-workshop.jpg](185843-oak-floor-memory-final-workshop-memory-iphone-final-workshop.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-dressing-room.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-dressing-room.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-picker.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-picker.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-stand.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-stand.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-1.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-1.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-2.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-2.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-3.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-turn-3.jpg) |
| 19:14:44 | [191444-oak-floor-memory-final-workshop-memory-iphone-final-workshop.jpg](191444-oak-floor-memory-final-workshop-memory-iphone-final-workshop.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgl2-dressing-room.jpg](191557-oak-floor-web390-final-workshop-web-webgl2-dressing-room.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgl2-garage.jpg](191557-oak-floor-web390-final-workshop-web-webgl2-garage.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgl2-go-ride-door.jpg](191557-oak-floor-web390-final-workshop-web-webgl2-go-ride-door.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgl2-jersey-designer.jpg](191557-oak-floor-web390-final-workshop-web-webgl2-jersey-designer.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgl2-workshop.jpg](191557-oak-floor-web390-final-workshop-web-webgl2-workshop.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgpu-dressing-room.jpg](191557-oak-floor-web390-final-workshop-web-webgpu-dressing-room.jpg) |
| 19:15:57 | [191557-oak-floor-web390-final-workshop-web-webgpu-jersey-designer.jpg](191557-oak-floor-web390-final-workshop-web-webgpu-jersey-designer.jpg) |
| 21:17:59 | [211759-text-entry-inplace-desktop-inplace-half-typed.jpg](211759-text-entry-inplace-desktop-inplace-half-typed.jpg) |
| 21:18:28 | [211828-text-entry-inplace-desktop-inplace-results.jpg](211828-text-entry-inplace-desktop-inplace-results.jpg) |
| 21:31:56 | [213156-marge-OCW-gpx-gap-ask-host-gpx-gap-ask-host-gap-04-ride-end-at-gap.jpg](213156-marge-OCW-gpx-gap-ask-host-gpx-gap-ask-host-gap-04-ride-end-at-gap.jpg) |
| 21:32:20 | [213220-marge-OCW-gpx-gap-ask-host-gpx-gap-ask-host-gap-05-ride-part-2-start.jpg](213220-marge-OCW-gpx-gap-ask-host-gpx-gap-ask-host-gap-05-ride-part-2-start.jpg) |
| 21:42:00 | [214200-web-text-entry-web-text-entry-webkit-after-back.png](214200-web-text-entry-web-text-entry-webkit-after-back.png) |
| 21:42:00 | [214200-web-text-entry-web-text-entry-webkit-inplace-half-typed.png](214200-web-text-entry-web-text-entry-webkit-inplace-half-typed.png) |
| 21:42:00 | [214200-web-text-entry-web-text-entry-webkit-search-keyboard.png](214200-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 21:42:00 | [214200-web-text-entry-web-text-entry-webkit-search-results.png](214200-web-text-entry-web-text-entry-webkit-search-results.png) |
| 21:51:42 | [215142-web-text-entry-web-text-entry-webkit-after-back.png](215142-web-text-entry-web-text-entry-webkit-after-back.png) |
| 21:51:42 | [215142-web-text-entry-web-text-entry-webkit-inplace-half-typed.png](215142-web-text-entry-web-text-entry-webkit-inplace-half-typed.png) |
| 21:51:42 | [215142-web-text-entry-web-text-entry-webkit-search-keyboard.png](215142-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 21:51:42 | [215142-web-text-entry-web-text-entry-webkit-search-results.png](215142-web-text-entry-web-text-entry-webkit-search-results.png) |
| 22:00:13 | [220013-web-text-entry-web-text-entry-webkit-after-back.png](220013-web-text-entry-web-text-entry-webkit-after-back.png) |
| 22:00:13 | [220013-web-text-entry-web-text-entry-webkit-inplace-half-typed.png](220013-web-text-entry-web-text-entry-webkit-inplace-half-typed.png) |
| 22:00:13 | [220013-web-text-entry-web-text-entry-webkit-search-keyboard.png](220013-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 22:00:13 | [220013-web-text-entry-web-text-entry-webkit-search-results.png](220013-web-text-entry-web-text-entry-webkit-search-results.png) |
| 22:13:26 | [221326-web-text-entry-web-text-entry-webkit-after-back.png](221326-web-text-entry-web-text-entry-webkit-after-back.png) |
| 22:13:26 | [221326-web-text-entry-web-text-entry-webkit-inplace-half-typed.png](221326-web-text-entry-web-text-entry-webkit-inplace-half-typed.png) |
| 22:13:26 | [221326-web-text-entry-web-text-entry-webkit-search-keyboard.png](221326-web-text-entry-web-text-entry-webkit-search-keyboard.png) |
| 22:13:26 | [221326-web-text-entry-web-text-entry-webkit-search-results.png](221326-web-text-entry-web-text-entry-webkit-search-results.png) |
| 23:54:47 | [235447-riders-memory-riders-memory-webkit-10.jpg](235447-riders-memory-riders-memory-webkit-10.jpg) |
| 23:54:47 | [235447-riders-memory-riders-memory-webkit-20.jpg](235447-riders-memory-riders-memory-webkit-20.jpg) |
| 23:54:47 | [235447-riders-memory-riders-memory-webkit-40.jpg](235447-riders-memory-riders-memory-webkit-40.jpg) |
