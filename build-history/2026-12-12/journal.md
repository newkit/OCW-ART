# OCW build diary – day 32, 2026-12-12

74 commits (29 merges), +14325 / −1878 lines, 342 images, 18 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:01 | `d2246ee5` | Plants are placed and checked once at the end of every build; OSM-mapped trees stand exactly where mapped, also on a road (decision 2026-12-11; spec 4.6.1, v9.35) |
| 00:45 | `6d1ac0dc` | Spec 9.35: the height solve's blocks on all cores, same bits as the fixed order (4.8.10 B3) |
| 01:04 | `36577bf6` (merge) | Merge remote-tracking branch 'origin/main' into version-0.2.10 |
| 01:04 | `0885590a` | App version 0.2.10: an up-to-date build for the kiosk (spec v9.35) |
| 01:05 | `bb7593f0` | Cargo.lock: workspace crates at 0.2.10 |
| 01:19 | `988e7c55` | Kerbs, sidewalks and islands from the merged outline: kerbs run round every mouth's corner and on, or end lowered over 3 m into a kerbless road; outlines rounded with the kerb radii and cleaned of spikes before meshing (W2c (3) of spec 4.8.10, R7 / R8, v9.33) |
| 01:35 | `abffa08f` (merge) | Merge origin/main (trees on roads 9.32, two-pass 9.33-9.34) into merge/vr-devices; VR and devices rows renumbered 9.35-9.37, header 9.37 |
| 02:13 | `99269ac9` (merge) | Merge origin/main (9.37) into version-0.2.10; version row renumbered 9.38 |
| 02:49 | `c8abfad6` (merge) | Merge version-0.2.10: app version 0.2.10 (spec v9.38) |
| 04:12 | `983b6a41` | Markings and crossings on the merged surface: a zebra on a place drawn whole and across the whole arm, twin zebras painted as one, a place's lines end to the cm where they meet another lane (W2c (4) of spec 4.8.10, R5 / R9, v9.36) |
| 04:40 | `2a9e476e` | Barriers cut back at the kerb line: fences, walls, hedges and guard rails stop at the sidewalk's outer edge (WIP of W2c (5), spec 4.8.10, R10) |
| 04:55 | `d977fd04` | Spec 4.8.10: W2c (5) barriers outside the kerb built, I23 counts before and after (v9.39); barrier scenes |
| 05:04 | `bf1471e8` | Spec 4.8.10 W2c (5): a central reservation's wall on a merged place noted |
| 06:08 | `810b9203` | README: the latest release is v0.2.10 |
| 06:13 | `a0526db5` (merge) | Road height solve in parallel blocks, off by default: world-builder --solve-threads (1 = fixed order), checkerboard order as later option (spec 9.39) |
| 06:13 | `74bf147e` (merge) | Merge wb-memory-cut: world-builder memory cut (spec 9.39, renumbered from 9.28) |
| 06:14 | `562e12ab` | Spec 9.39: renumber note inside the row |
| 06:38 | `57307c5e` | Build dashboard: ssh_via = "OTHER" polls a machine through another machine's SSH (ssh -W to its loopback), for an sshd no router forwards (v9.xx) |
| 06:41 | `9e77083c` | Spec 9.39: the dashboard's ssh_via (numbered at merge) |
| 06:42 | `3b78ab00` (merge) | Merge remote-tracking branch 'origin/main' into rooms |
| 06:50 | `676e7f2a` | Traffic data built the same every time: order the ways at a control node by class and way id (spec 9.39) |
| 06:54 | `d553aa2d` (merge) | Merge origin/plants-final-s1: plants placed and checked once at the end of every build (spec 9.40, renumbered from 9.35) |
| 06:57 | `5e1509db` | Streaming pilot: --streamed-world lists a world on a files site in World -> Change world; scripts/grid-pilot.sh builds, signs (test root) and serves Liechtenstein on the grid on marge |
| 07:36 | `e9d57403` | Streaming pilot: the World menu's Source import; the pilot's app beside the kiosk's |
| 07:41 | `6c039b90` | Spec 9.40: plant stage S2 dropped, placing once at the end goes into W4 (decision 2026-12-12) |
| 07:45 | `c0a084d5` | Roads continuous across UTM-zone borders: each road crossing two zones' packages laid on one shared seam line (W2c (6) of spec 4.8.10, R4, v9.40) |
| 07:49 | `dd580520` (merge) | Merge wb-parallel-roads-off: road height solve in parallel blocks, off by default (world-builder --solve-threads); checkerboard order as a later option (spec 9.40) |
| 07:59 | `7ea8f400` (merge) | Merge origin/main (9.40) into merge/memory-cut; memory-cut row renumbered 9.41 |
| 08:05 | `59032c21` (merge) | Merge origin/w2c-6-zones (W2c parts 3-6 of spec 4.8.10) into merge/w2c-dead-ends; version rows renumbered 9.33/9.36/9.39/9.40 -> 9.41/9.42/9.43/9.44, header 9.44 |
| 08:06 | `43c9cb40` (merge) | Merge origin/dead-ends-c1 (rounded dead ends, spec 4.8.3 Dead ends) into merge/w2c-dead-ends; version row 9.28 renumbered 9.45, header 9.45 |
| 08:16 | `7fe3c6da` | Folding bike: front mudguard turned to sit behind the front wheel as on a real folding bike (spec 9.41) |
| 08:16 | `b6bfb698` | Scenes: folding bike mudguard side views (spec 9.41) |
| 08:24 | `753da2b1` | Folding fender test: rustfmt |
| 09:05 | `26977d9c` | Streaming pilot: Liechtenstein on the grid with today's rules, as a test build on marge, beside the package worlds, not published; rebuilt when W4 lands (spec 9.40, may be renumbered at merge) |
| 09:22 | `d165a72a` | Spec 9.41: the "newk it" bike's lettering baked from Gobold Uplow into the public model for everybody (lettering as geometry; font files stay private) |
| 09:28 | `32d461e5` | Streaming pilot rides on the virtual trainer: Up / Down set the power (spec 9.41, may be renumbered at merge) |
| 09:31 | `96bf3446` | Revert the launcher --virtual fix: the power keys now add to the trainer instead (next commit) |
| 09:39 | `9493f231` (merge) | Merge origin/main (9.41) into merge/memory-cut; memory-cut row renumbered 9.42 |
| 09:59 | `0f1a7719` | ocw-server --world-manifest-url: world_manifest in /join.json and in rooms[] (spec 9.43, 4.7.1 W1) |
| 10:31 | `86f5954d` | The "newk it" bike's paint as the real one: holographic sliver flakes only on the black, a pink -> burgundy -> green colour-shift pearl on the rest (spec 9.41, 14 Phase 15, 15Q) |
| 10:47 | `9bb8f719` | The power keys add to the trainer's power and Down no longer brakes (spec 9.41, may be renumbered at merge) |
| 10:48 | `df290feb` (merge) | Merge origin/main (9.41 lettering, 9.42 memory cut) into merge/w2c-dead-ends; W2c (3)-(6) rows renumbered 9.43-9.46, dead ends 9.47, header 9.47 |
| 11:18 | `3662feb6` | Spec 9.43: the "newk it" bike's letters are Gobold Uplow, baked as geometry (traced once into a polygon table; the font stays private) |
| 11:22 | `3640d5ea` (merge) | Merge origin/newkit-paint; paint row renumbered 9.41 -> 9.48, header 9.48 |
| 11:22 | `2826397c` (merge) | Merge origin/folding-mudguard; mudguard row renumbered 9.41 -> 9.49, header 9.49 |
| 12:32 | `c13b29a0` | Spec 9.48: W2c gates – the road rules at 0 on the test worlds fail the build (open islands, notches, barriers, zone borders); the ten still above 0 reported until the new Q11 |
| 12:39 | `dc6c26ba` | A join streams the server's world instead of downloading it: worlds.streaming on (spec 9.44, 4.7.4 Q4 (a)) |
| 13:00 | `b0c5c8d9` | W2c (7): road_rules_cmd test – an open island fails a default build, a road on a road is reported |
| 13:00 | `cc622316` (merge) | Merge origin/main (9.47) into merge/plants-s1; plants row renumbered 9.48; the plants stage runs after the barrier cut |
| 13:26 | `23145e98` (merge) | Merge origin/main (9.48 plants) into merge/paint-mudguard; paint row renumbered 9.49, mudguard 9.50, header 9.50 |
| 13:39 | `b19d4c19` (merge) | Merge origin/server-choice (net.server) into stream-on-join; the selected server's files host is trusted for streaming and downloads |
| 13:40 | `15c02ba3` | cargo fmt after the merge |
| 13:44 | `439e4304` | Drop the unused HostList imports |
| 13:55 | `a2dd30b1` | Scenes: aumer92-wall and aumer92-workshop-wide (workshop back wall) |
| 14:05 | `d3087ec7` | Scene aumer92-stand (the stand view) |
| 14:26 | `4497f319` | world_hosts are native only (ocw-worldstore's http is not built for wasm) |
| 14:36 | `4214e98a` | Workshop wall: the traced newk it logo with the AUMER*92 SERVICE*COURSE logo under it on navy walls, dimmer light and a spot on every bike (spec 9.49, may be renumbered at merge) |
| 15:06 | `413e8d9f` | Spec 9.43: the "newk it" lettering as in the logo artwork - 12 degree lean, wide letter and word gaps, flat magenta, white outline set off by a gap; down tube word 88 % of the tube's side, from just below the head tube |
| 15:09 | `069cc3e9` | Requests ask for an uncompressed body: streaming from the GitHub Pages mirror failed with "incomplete deflate stream" |
| 15:10 | `c9f58ac8` (merge) | Merge remote-tracking branch 'origin/main' into newkit-font |
| 15:26 | `3cf0eee4` | Spec 9.51: the "newk it" letters traced from the owner's logo artwork (no font): leaning and spaced as drawn, per-letter white outline with a gap; the down tube word centred on the tube |
| 15:35 | `b244f866` | Wild mode rides in any direction: with a route loaded the rider turns round and rides against it; the off-track notice stays (spec 9.51, 2.2.1, 5.2.1) |
| 16:16 | `0deb8cdd` | Wild any direction scene: straighten the plate after the half turn |
| 16:26 | `14886a16` | Steering debug log: one JSON line per frame with the plate's angles, the intent and the rider as predicted and confirmed (spec 5.2.1, v9.51) |
| 16:33 | `0d88be9a` (merge) | Merge origin/streaming-pilot into merge/pilot-traffic; streaming pilot row renumbered 9.40 -> 9.51, header 9.51 |
| 16:33 | `ab540bb8` (merge) | Merge origin/traffic-order into merge/pilot-traffic; traffic row renumbered 9.39 -> 9.52, header 9.52 |
| 19:20 | `0b5cc04b` (merge) | Merge origin/streaming-pilot-keys; power keys row renumbered 9.41 -> 9.53, header 9.53 |
| 19:20 | `0863b9aa` (merge) | Merge origin/newkit-font; lettering row renumbered 9.51 -> 9.54, header 9.54 |
| 19:20 | `5d29f898` (merge) | Merge origin/aumer92-workshop-logo; workshop logo row renumbered 9.49 -> 9.55, header 9.55; scenes.toml both sides kept |
| 20:36 | `92398e0b` (merge) | Merge origin/stream-server-choice (stream on join, server choice, rooms); rows renumbered 9.49-9.53 -> 9.56-9.60, header 9.60 |
| 20:36 | `dbb20044` (merge) | Merge origin/steering-debug-log; row renumbered 9.51 -> 9.61, header 9.61 |
| 21:22 | `afabc0d9` | Wild mode with collisions on: houses stay solid across the turn round, the turn is drawn without a jump (spec 9.51) |
| 23:41 | `39c58393` (merge) | Merge origin/w2c-7-gates (W2c gates); row renumbered 9.48 -> 9.62, header 9.62 |
| 23:57 | `886492ca` (merge) | Merge origin/wild-any-direction (wild mode rides in any direction); row renumbered 9.51 -> 9.62, header 9.62 |

## Builds and build servers

331 build/test runs on the build machines, 111.2 h in total, 77 failed; 1438 server samples; cargo compiled 81178 crates in 53.3 h, 11.5 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 10 | 23.5 | 17.8 | 3695 | 2.7 | 2 | 99% |
| leela | 124 | 39.7 | 17.6 | 38180 | 3.4 | 24 | 100% |
| macos | 95 | 11.3 | 6.7 | 17883 | 1.3 | 27 | 99% |
| marge | 102 | 36.7 | 11.2 | 21420 | 4.1 | 24 | 100% |

Failed runs:

- 01:32 marge: `make check` (exit 2, log `build-log/013233-marge-1836350.log`)
- 01:39 macos: `cargo test -p ocw-render --lib -- place_mesh road_rules 2>&1 | grep -E "^test |t` (exit 1, log `build-log/013950-macos-1844535.log`)
- 03:09 macos: `cargo test -p world-builder --bin world-builder -- place_ 2>&1 | grep -E "^test ` (exit 1, log `build-log/030936-macos-2017330.log`)
- 03:09 macos: `cargo test -p world-builder --bin world-builder -- place_ 2>&1 | grep -E "^test ` (exit 1, log `build-log/030957-macos-2033357.log`)
- 03:57 marge: `make web-preview && make web-preview-xr && make workshop-web-preview && make web` (exit 2, log `build-log/035700-marge-2110124.log`)
- 05:48 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 143, log `build-log/054838-marge-2335086.log`)
- 06:14 leela: `bash scripts/ident-mem.sh merged` (exit 1, log `build-log/061452-leela-2422259.log`)
- 06:13 marge: `make check` (exit 2, log `build-log/061314-marge-2418580.log`)
- 06:19 macos: `cargo test -p ocw-render --lib road_ends && cargo test -p ocw-render --lib place` (exit 1, log `build-log/061920-macos-2430379.log`)
- 07:16 macos: `cargo clippy -p ocw-desktop --all-targets -- -D warnings && cargo test -p ocw-de` (exit 101, log `build-log/071643-macos-2563871.log`)
- 08:17 macos: `cargo fmt --all --check && cargo clippy -p ocw-assets --all-targets -- -D warnin` (exit 1, log `build-log/081711-macos-2692234.log`)
- 08:17 macos: `cargo fmt --all --check && cargo clippy -p ocw-assets --all-targets -- -D warnin` (exit 1, log `build-log/081734-macos-2692800.log`)
- 09:20 marge: `make check` (exit 2, log `build-log/092013-marge-2827221.log`)
- 09:20 macos: `cargo fmt --all --check && cargo test -p ocw-desktop --bins grid_pilot_launcher ` (exit 1, log `build-log/092013-macos-2827199.log`)
- 09:20 marge: `make check && cargo test -p ocw-desktop --bins grid_pilot_launcher` (exit 2, log `build-log/092041-marge-2828016.log`)
- 09:22 marge: `make check` (exit 2, log `build-log/092233-marge-2830913.log`)
- 09:42 marge: `make check` (exit 2, log `build-log/094252-marge-2859081.log`)
- 09:39 macos: `cargo clippy -p world-builder --all-targets -- -D warnings && cargo test -p worl` (exit 1, log `build-log/093936-macos-2854058.log`)
- 09:57 macos: `cargo clippy -p world-builder --all-targets -- -D warnings && cargo test -p worl` (exit 1, log `build-log/095723-macos-2880062.log`)
- 09:58 macos: `cargo fmt -p ocw-server --check && cargo clippy -p ocw-server --all-targets -- -` (exit 1, log `build-log/095859-macos-2882581.log`)
- 11:07 leela: `cargo clippy -p ocw-desktop --all-targets -- -D warnings && cargo test -p ocw-de` (exit 101, log `build-log/110701-leela-3028922.log`)
- 11:49 macos: `cargo fmt --all --check && cargo test -p ocw-worldgen --lib findings && cargo te` (exit 1, log `build-log/114943-macos-3186815.log`)
- 11:50 macos: `cargo fmt --all --check && cargo test -p ocw-worldgen --lib findings && cargo te` (exit 101, log `build-log/115022-macos-3187719.log`)
- 11:22 marge: `scripts/test-stream-join.sh` (exit 7, log `build-log/112247-marge-3100671.log`)
- 12:09 marge: `cargo test -p ocw-server --lib cli:: 2>&1 | grep -E "test result|FAILED|panicked` (exit 1, log `build-log/120946-marge-3211900.log`)
- 12:32 leela: `make check` (exit 2, log `build-log/123219-leela-3288575.log`)
- 13:35 macos: `cargo test -p ocw-assets` (exit 101, log `build-log/133509-macos-3412637.log`)
- 13:39 leela: `make check` (exit 2, log `build-log/133958-leela-3423094.log`)
- 13:39 macos: `cargo fmt --all --check && cargo clippy -p ocw-client --all-targets -- -D warnin` (exit 1, log `build-log/133958-macos-3423116.log`)
- 13:40 leela: `make check` (exit 2, log `build-log/134031-leela-3424126.log`)
- 14:12 marge: `make check` (exit 2, log `build-log/141233-marge-3520613.log`)
- 13:55 leela: `make check` (exit 2, log `build-log/135519-leela-3443540.log`)
- 14:05 leela: `make check` (exit 2, log `build-log/140556-leela-3458596.log`)
- 10:13 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 143, log `build-log/101345-marge-2953734.log`)
- 15:26 macos: `cargo fmt --all -- --check && cargo clippy -p ocw-world -p ocw-sim --all-targets` (exit 101, log `build-log/152636-macos-3674258.log`)
- 15:29 macos: `cargo fmt --all -- --check && cargo clippy -p ocw-world -p ocw-sim --all-targets` (exit 101, log `build-log/152943-macos-3678534.log`)
- 15:53 leela: `bash scratch-shots.sh` (exit 1, log `build-log/155351-leela-3710995.log`)
- 15:52 macos: `cargo fmt --all --check && cargo test -p ocw-client steering && cargo clippy -p ` (exit 101, log `build-log/155236-macos-3709530.log`)
- 16:14 macos: `cargo fmt --all --check && cargo clippy -p ocw-client -p ocw-ui -p ocw-desktop -` (exit 101, log `build-log/161409-macos-3786559.log`)
- 16:26 leela: `make check` (exit 2, log `build-log/162655-leela-3801526.log`)
- 16:34 leela: `make check` (exit 2, log `build-log/163403-leela-3814503.log`)
- 16:34 Win11Builder: `cargo test --workspace` (exit 255, log `build-log/163403-Win11Builder-3814548.log`)
- 17:31 Win11Builder: `cargo test --workspace` (exit 1, log `build-log/173135-Win11Builder-3927552.log`)
- 18:07 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/180740-marge-3966744.log`)
- 18:09 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/180941-leela-3977853.log`)
- 18:07 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/180740-leela-3966919.log`)
- 18:14 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/181443-marge-4023758.log`)
- 18:19 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/181914-leela-4028560.log`)
- 18:21 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/182144-marge-4031381.log`)
- 18:26 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/182615-leela-4036135.log`)
- 18:28 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/182846-marge-4038840.log`)
- 18:33 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/183317-leela-4043710.log`)
- 18:35 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/183548-marge-4046417.log`)
- 18:40 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/184019-leela-4051086.log`)
- 18:42 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/184250-marge-4053997.log`)
- 18:47 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/184721-leela-4058703.log`)
- 18:49 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/184952-marge-4061383.log`)
- 18:54 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/185423-leela-4066190.log`)
- 18:56 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/185654-marge-4068958.log`)
- 19:01 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/190124-leela-4073718.log`)
- 19:03 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/190355-marge-4076443.log`)
- 19:08 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/190826-leela-4082641.log`)
- 19:10 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/191057-marge-4133283.log`)
- 19:15 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/191528-leela-4139476.log`)
- 19:17 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/191759-marge-4142393.log`)
- 19:22 leela: `OCW_TP_DATA=$HOME/ocw-two-pass/data/blackforest scripts/two-pass/step.sh scripts` (exit 1, log `build-log/192230-leela-4149984.log`)
- 19:25 marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-` (exit 1, log `build-log/192501-marge-4152667.log`)
- 19:20 macos: `cargo fmt --all --check && cargo clippy -p ocw-assets -p ocw-client -p ocw-world` (exit 101, log `build-log/192057-macos-4146308.log`)
- 19:35 macos: `cargo fmt --all --check && cargo clippy -p ocw-assets -p ocw-client -p ocw-world` (exit 101, log `build-log/193521-macos-4164744.log`)
- 19:39 macos: `cargo test --no-fail-fast -p ocw-devices -p ocw-worldstore -p ocw-ui` (exit 101, log `build-log/193957-macos-4169519.log`)
- 19:20 leela: `make check` (exit 2, log `build-log/192057-leela-4146276.log`)
- 20:30 macos: `cargo test -p ocw-devices --lib ble::runner 2>&1 | grep -E "^test .*(FAILED|ok)$` (exit 255, log `build-log/203032-macos-81954.log`)
- 20:37 macos: `cargo test -p ocw-client wild -- --nocapture` (exit 255, log `build-log/203740-macos-94972.log`)
- 20:43 leela: `cargo test -p ocw-sim a_wild_turn_round_never_passes -- --nocapture` (exit 101, log `build-log/204357-leela-102660.log`)
- 21:18 macos: `cargo fmt --all && cargo test -p ocw-sim a_wild_turn_round_never_passes -- --noc` (exit 101, log `build-log/211802-macos-139259.log`)
- 23:59 macos: `cargo fmt --all --check && cargo test -p ocw-world matching 2>&1 | tail -30 && c` (exit 1, log `build-log/235907-macos-505199.log`)
- 23:57 macos: `cargo fmt --all --check && cargo clippy -p ocw-sim -p ocw-world -p ocw-client -p` (exit 101, log `build-log/235753-macos-502469.log`)

Longest runs:

- 365 min on Win11Builder: `cargo test --workspace`
- 271 min on marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-`
- 212 min on Win11Builder: `cargo test --workspace`
- 205 min on Win11Builder: `cargo test --workspace`
- 201 min on marge: `OCW_TP_DATA=$HOME/src/OCW/data/blackforest scripts/two-pass/step.sh scripts/two-`

## Token usage

702.4 M tokens in 4,283 model messages (output 2.0 M, cache reads 670.0 M, cache writes 30.4 M, uncached input 9 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 396.9 M | 1.1 M | 2,355 |
| Worlds & terrain | 75.5 M | 222 k | 439 |
| Riders & bikes | 69.2 M | 209 k | 442 |
| Materials & look | 51.1 M | 150 k | 244 |
| Art project | 46.5 M | 117 k | 295 |
| Planning & spec | 29.2 M | 69 k | 215 |
| Build, release & infra | 18.1 M | 58 k | 166 |
| Multiplayer & server | 15.6 M | 50 k | 124 |
| UI & menus | 377 k | 1 k | 3 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Wild mode: ride any direction | Other | 58.8 M | 146 k |
| agent: W2c (4): markings and crossings | Materials & look | 50.3 M | 148 k |
| agent: Fix up key watts in streaming pilot | Other | 47.6 M | 120 k |
| agent: W2c (6): UTM-zone borders | Other | 45.3 M | 124 k |
| agent: AUMER*92 logo in workshop | Art project | 37.1 M | 92 k |
| agent: T2: desktop streams world on join | Worlds & terrain | 35.7 M | 82 k |
| agent: Root causes: kerbs, holes, rails | Other | 29.8 M | 95 k |
| agent: W2c (7): road-rule gates I18–I23 | Other | 25.8 M | 63 k |
| agent: Bigger Gobold letters on bike | Riders & bikes | 24.7 M | 71 k |
| agent: Steering debug log to read remotely | Other | 21.9 M | 87 k |
| agent: Streaming pilot: Liechtenstein on marge | Worlds & terrain | 21.1 M | 66 k |
| agent: W2c (3): kerbs, sidewalks, islands | Other | 18.9 M | 55 k |
| agent: Bake Gobold lettering into newk it bike | Riders & bikes | 17.1 M | 73 k |
| agent: W2c (5): barriers outside the kerb | Other | 16.9 M | 59 k |
| agent: newk it paint: flake + colour-shift pearl | Other | 13.4 M | 58 k |
| agent: Combine stream-on-join + server-choice | Multiplayer & server | 11.7 M | 41 k |
| agent: Merge memory cut into main | Other | 11.4 M | 24 k |
| agent: Merge W2c 3–5 and dead ends | Other | 11.3 M | 33 k |
| coordination: do also relase 0.2.10 on gh and on the test homepage | Other | 11.1 M | 29 k |
| agent: Release v0.2.10 + web app deploy | Build, release & infra | 9.3 M | 25 k |
| agent: Fix folding bike front mudguard | Riders & bikes | 9.1 M | 26 k |
| coordination: yes | Other | 8.1 M | 11 k |
| coordination: could we switch to streamin eirld now or are there other prerequisits to be full… | Other | 7.9 M | 11 k |
| coordination: Yes, deploy that grid pilot to March so I can try it, and you can merge the new … | Riders & bikes | 7.3 M | 13 k |
| agent: Merge streaming pilot + traffic order | Other | 7.0 M | 23 k |
| agent: Merge plant step stage 1 | Planning & spec | 6.9 M | 18 k |
| agent: Merge road-rule checks (w2c-7-gates) | Other | 6.6 M | 15 k |
| coordination: where does the guard live? arent there traces on github? | Other | 6.2 M | 17 k |
| coordination: how is the BR builg doing? and W4? | Other | 6.0 M | 14 k |
| agent: Plant final step: spec + stage 1 | Planning & spec | 5.5 M | 10 k |
| agent: Day video 2026-12-11 (art project) | Art project | 5.3 M | 16 k |
| agent: Parallelize road graph stages | Other | 4.7 M | 9 k |
| agent: M8: routes out of the package | Worlds & terrain | 4.6 M | 19 k |
| coordination: gebäudeplan | Planning & spec | 4.1 M | 5 k |
| agent: Fix traffic section order | Other | 4.1 M | 15 k |
| coordination: planning: houses should be solid | Planning & spec | 4.0 M | 9 k |
| coordination: So the streaming and server choice with the rooms, yes, they should go into main… | Multiplayer & server | 4.0 M | 9 k |
| agent: M7: off-road route parts | Worlds & terrain | 3.8 M | 22 k |
| agent: Road speed: off by default + spec | Planning & spec | 3.7 M | 15 k |
| coordination: do you still have the unicorn newkit bike? havent seen it in the game. can you s… | Riders & bikes | 3.4 M | 3 k |

## CO2 footprint (estimate)

**≈ 18 kg CO2e (3.5–98)** – about as much as a dairy cow burping for 46 hours. 47 kWh (13–219). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 41 | 16 | 2.2–94 |
| Build machines and coordinator | 6.7 | 2.3 | 1.2–4.4 |
| **Total** | 47 | 18 | 3.5–98 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 14.1 busy | 1.8 | 0.63 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 19.5 busy | 1.5 | 0.50 |
| macos | 7.8 busy | 0.23 | 0.081 |
| marge | 17.0 busy | 2.6 | 0.88 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 8.5 (1.2–52) |
| Worlds & terrain | 1.9 (0.31–11) |
| Riders & bikes | 1.5 (0.20–9.0) |
| Materials & look | 1.3 (0.21–7.2) |
| Art project | 0.77 (0.065–5.4) |
| Planning & spec | 0.70 (0.11–4.0) |
| Build, release & infra | 0.61 (0.13–3.0) |
| Multiplayer & server | 0.38 (0.062–2.2) |
| UI & menus | 0.006 (0.001–0.044) |

## Prompts

56 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 06:11 | road speed: as you propose: b and c, write c into spec as later option. |
| 06:12 | merge the memory cut. is currently a BF build running? |
| 06:16 | merge the open w2c parts 3-5 and the rounded dead ends. |
| 06:17 | elaborate the random traffic |
| 06:20 | yes, work on the traffic order fix. |
| 06:37 | could we switch to streamin eirld now or are there other prerequisits to be fullfilled first? |
| 06:48 | streaming: lets do b) with a testbuild installed on marge |
| 06:49 | what wull plant step 1 change/do/contain? |
| 06:54 | yes |
| 07:23 | What are the next world build steps? And could we start doing them? Something like that before. |
| 07:26 | No, postpone the dead end step 2. And also the tree boundaries. Postpone. So WD to C. Sorry, W2C6 is already working, question, and after th |
| 07:30 | What does the plan step 2 list to do? |
| 07:33 | You mentioned that there are previous steps that place trees, and this S2 step would then correct the trees, and so if something has changed |
| 07:39 | Please clarify, do we need step B if we do step C later as part of W4? |
| 07:41 | yes |
| 08:04 | yes |
| 08:15 | do you still have the unicorn newkit bike? havent seen it in the game. can you show me a rendering how it looks now? |
| 09:01 | change the font on the newk it bike to gobold uplow |
| 09:08 | the glitter is only in the black parts of the frame, see here for the original color: [link removed] the pink/burgund part is a flip flop pa |
| 09:10 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/091614a9-<name><name>shape_5000x.avif" here is an example for the glitter |
| 09:10 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/63a657f4-TGBlack_5000x.avif" here is an example of the flip flop color |
| 09:15 | the streaming world works. but the up key to increase the watts does not work. |
| 09:17 | 1. merge the streaming pilot. 2. use the font, 3. merge the traffic order fix, one question here: i have never seen traffic lights in the ga |
| 09:22 | yes, i want the font to be baked in for everybody, change that rule. |
| 09:25 | Don't mention the source of the colors for the new kit bike, since you're right, it's copyrighted by a company, Displayed, and we don't want |
| 09:29 | Yeah, to answer your earlier question, yes, it was kiosk mode and the kicker was connected. The kicker did work, but the keys did not. It wo |
| 09:30 | one addition to that. So I said the virtual trainer turns off the kicker entirely, and that's, I want to change that behavior. So the virtua |
| 09:49 | where does the guard live? arent there traces on github? |
| 11:21 | Yes, deploy that grid pilot to March so I can try it, and you can merge the new paint and the folding bike mudguard fix. |
| 13:33 | make the letter bigger, like in the original. do you still habe that image? |
| 13:38 | we have permission to use the Aumer * 92 logo. ill send you some examples for that. |
| 13:43 | Now I have the full right to use this, so permission fully granted. About your other question, the merge, the streaming question, could you  |
| 13:44 | Yeah, let's wait and merge them together. That's fine. |
| 13:45 | continue |
| 13:45 | i accidentely stopped |
| 13:52 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/8858edef-a92_Logo_Subline_100k-80m.pdf" Here is an example of the Aumer*92 Logo (wi |
| 14:35 | how is the BR builg doing? and W4? |
| 15:05 | and where is the rider riding? |
| 15:09 | extract what the problem is in the last images ive sent and plan for a smooth solutiion |
| 15:09 | the newk it letters on the downtube should be centered, hence move them further down towards the crank |
| 15:11 | trace the letters from the artwork, ive stretched gobold abit to receive that |
| 15:14 | which of the steps would be replaced by w2d? |
| 15:16 | another thing I want to change, which is in wild mode. So I did some test driving with the Elite Sterzo now, and in wild mode, you should be |
| 15:40 | As I said, the Elite Sterzo works quite okay. I just wonder if we can figure out a way how to investigate. So could you create some way of d |
| 16:30 | regarding the curb issue. So I think we have to make it as we were planning before, so all from one outline, and therefore it should come la |
| 16:32 | me a summary of all the open merge branches, and also if you have tested them or describe what they are about. |
| 16:34 | Alright, merge the power keys, so streaming pilot keys, then the downtube lettering. Stream and server choice can also be merged. The Alma w |
| 16:35 | So what are the road rule checks exactly doing? I mean, you say they don't change anything, but why were they introduced? And I think the cu |
| 16:57 | wo ist zkm atrium 1&2 |
| 16:57 | gebäudeplan |
| 19:19 | okay, merge without windows. which merges are exactly not tested on windows? create a automatic check that they get tested once w11buildwr i |
| 19:21 | planning: houses should be solid |
| 20:34 | Yeah, regarding your question of the house, I mean, I've seen in that wild steering ride you made where you rode directly through a house, a |
| 20:35 | So the streaming and server choice with the rooms, yes, they should go into main. The road rule checks, I don't know. Elaborate on the road  |
| 23:41 | Should the road-rule checks go into main? yes 	•	Should a build with the steering log go onto marge once it's merged? yes |
| 23:56 | both yes |

## Features

19 spec versions added, 18 landed by a merge; 5 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 9.32 | OSM trees on road surfaces get what a town builds round a street tree | 01:35 `abffa08f` (merge) | ok at 01:36, 104 suites, 5561 passed, 0 failed (commit) |
| 9.33 | Two-pass build, stage 2 built | 01:35 `abffa08f` (merge) | ok at 01:36, 104 suites, 5561 passed, 0 failed (commit) |
| 9.34 | Two-pass build, stage 3 | 01:35 `abffa08f` (merge) | ok at 01:36, 104 suites, 5561 passed, 0 failed (commit) |
| 9.38 | App version 0.2.10 | 02:49 `c8abfad6` (merge) | ok at 02:23, 104 suites, 5561 passed, 0 failed (commit) |
| 9.39 | The build dashboard reaches a machine through another one's SSH | 06:41 `9e77083c` | – |
| 9.40 | Road height solve in parallel blocks, off by default | 07:49 `dd580520` (merge) | ok at 09:40, 103 suites, 5563 passed, 0 failed (commit) |
| 9.41 | The "newk it" bike's lettering is baked from Gobold Uplow into the public model for every… | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.42 | World builds need less than half the memory, with byte-identical packages | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.44 | Markings and crossings on the merged surface | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.45 | Barriers outside the kerb | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.46 | Roads continuous across UTM-zone borders | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.47 | Dead ends end round | 10:48 `df290feb` (merge) | ok at 10:48, 104 suites, 5594 passed, 0 failed (commit) |
| 9.56 | ocw-server --world-manifest-url URL puts world_manifest into /join.json and into every ro… | 20:36 `92398e0b` (merge) | – |
| 9.57 | A join streams the server's world instead of downloading it | 20:36 `92398e0b` (merge) | – |
| 9.58 | Rooms: one server runs several rides at once | 20:36 `92398e0b` (merge) | – |
| 9.59 | The setting net.server = production or testing picks the server the desktop's defaults na… | 20:36 `92398e0b` (merge) | – |
| 9.60 | The selected server's files host is trusted for streaming and downloads | 20:36 `92398e0b` (merge) | – |
| 9.61 | Steering debug log | 20:36 `dbb20044` (merge) | – |
| 9.62 | Wild mode rides in any direction | 23:57 `886492ca` (merge) | – |

Deploys:

- 01:53 marge: `99269ac9-dirty` (ok)
- 02:43 marge: `99269ac9` (ok)
- 07:58 marge: `e9d57403` (ok)
- 11:21 marge: `9bb8f719` (ok)
- 23:41 marge: `dbb20044` (ok)

Releases:

- 06:08 v0.2.10 (pre-release)

## Agent jobs

42 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| dead-ends-c1 | a705d61d | 00:28 | 00:28 | reported |  |  |
| day-video-2026-12-11 | pending | 00:29 |  | started |  |  |
| wb-parallel-roads | a7ca0321 | 00:46 | 00:46 | reported |  |  |
| plants-final-s1 | ab0d8fec | 01:00 | 01:00 | reported |  |  |
| day-video-2026-12-11 | a5269fdf | 01:17 | 01:17 | reported |  |  |
| w2c-3-kerbs | ac43868a | 01:19 | 01:19 | reported |  |  |
| merge-vr-devices | a80ef883 | 02:12 | 02:12 | merged |  |  |
| bf-two-pass-run | aa3f311b | 02:14 | 02:14 | reported |  |  |
| version-0.2.10 | a1c7537c | 02:49 | 02:50 | merged |  |  |
| release-0.2.10 | a2ad5798 | 02:50 | 06:42 | abandoned |  |  |
| w2c-4-markings | a1ecb1b4 | 04:13 | 04:13 | reported |  |  |
| w2c-5-barriers | a7b2e275 | 04:13 | 05:47 | reported |  |  |
| w2c-6-zones | ad4a0649 | 05:47 | 07:45 | reported |  |  |
| wb-parallel-roads-off | ae9d4893 | 06:11 | 07:49 | merged |  |  |
| merge-memory-cut | acd98986 | 06:13 | 10:13 | merged |  |  |
| merge-w2c-dead-ends | a8f72e65 | 06:16 | 11:28 | merged |  |  |
| traffic-order | ac59a196 | 06:21 | 09:06 | reported |  |  |
| release-0.2.10 | coordina | 06:44 | 06:44 | reported |  |  |
| streaming-pilot | afa8e203 | 06:48 | 09:09 | reported |  |  |
| merge-plants-s1 | a890b0cc | 06:54 | 13:25 | merged |  |  |
| folding-mudguard | ad8ec45e | 08:13 | 09:46 | reported |  |  |
| newkit-paint | aa5b67d5 | 09:11 | 10:31 | reported |  |  |
| streaming-pilot-keys | ab0bd297 | 09:16 | 10:48 | reported |  |  |
| merge-pilot-traffic | a61136ef | 09:17 | 16:33 | abandoned |  |  |
| stream-on-join-t1 | ac1d9460 | 09:57 | 10:58 | reported |  |  |
| newkit-font | aeac79da | 10:32 | 12:28 | reported |  |  |
| stream-on-join-t2 | afbd31fd | 10:58 | 13:37 | reported |  |  |
| merge-paint-mudguard | a423789c | 11:22 | 15:09 | merged |  |  |
| w2c-7-gates | ac5ae035 | 11:29 | 14:42 | reported |  |  |
| Bigger Gobold letters on bike | a661da5a | 13:34 | 15:41 | reported |  |  |
| Combine stream-on-join + server-choice | a00aeabc | 13:38 | 15:21 | reported |  |  |
| AUMER*92 logo in workshop | a061cb22 | 13:53 | 15:10 | reported |  |  |
| Root causes: kerbs, holes, rails | a9d5b1ce | 15:06 | 16:30 | abandoned |  |  |
| Wild mode: ride any direction | a4c53da6 | 15:16 | 21:50 | started |  |  |
| Steering debug log | a5541851 | 15:40 | 17:47 | reported |  |  |
| Merge streaming pilot + traffic order (redo) | a3c51af9 | 16:33 | 20:30 | merged |  |  |
| Merge stream-server-choice (rooms) + steering log | a8f665d1 | 20:36 | 21:40 | merged |  |  |
| Merge road-rule checks | a3d70580 | 23:41 |  | started |  |  |
| Deploy main (steering log) to marge | a9641394 | 23:41 | 23:57 | reported |  |  |
| M7 off-road parts of a route | a4ee9a32 | 23:55 |  | started |  |  |
| M8 routes out of the package | aac5b906 | 23:55 |  | started |  |  |
| Merge wild mode any direction | a0401cc3 | 23:56 |  | started |  |  |

## Incidents

148 collected (disk-full 9, janitor-delete 108, machine-offline 13, machine-online 12, runs-failed 1, unit-failed 5), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 00:09 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 00:23 | janitor-delete | marge | janitor delete OCW/target (2.2 GB) |
| 01:14 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 02:10 | janitor-delete | macos | janitor delete OCW-merge-vr-devices/target (1.2 GB) |
| 02:11 | janitor-delete | marge | janitor delete OCW-merge-vr-devices/target (72.3 GB) |
| 02:12 | janitor-delete | Win11Builder | janitor delete OCW-merge-vr-devices/target (21.1 GB) |
| 02:12 | janitor-delete | marge | janitor delete OCW-xr-headset-quality/target (7.4 GB) |
| 02:12 | janitor-delete | leela | janitor delete OCW-devices-menu/target (44.2 GB) |
| 02:12 | janitor-delete | marge | janitor delete OCW-devices-menu/target (67.3 GB) |
| 02:12 | janitor-delete | macos | janitor delete OCW-devices-menu/target (21.8 GB) |
| 02:12 | janitor-delete | leela | janitor delete OCW-sterzo/target (10.9 GB) |
| 02:12 | janitor-delete | macos | janitor delete OCW-sterzo/target (2.4 GB) |
| 02:12 | janitor-delete | marge | janitor delete OCW-sterzo/target (60.1 GB) |
| 02:50 | janitor-delete | marge | janitor delete OCW-version-0.2.10/target (73.2 GB) |
| 03:47 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:49 | machine-online | Win11Builder | Win11Builder back online |
| 04:10 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:12 | machine-online | Win11Builder | Win11Builder back online |
| 04:17 | janitor-delete | Win11Builder | janitor delete OCW-merge-2b4-merge-2b4/target (20.7 GB) |
| 04:55 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:05 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 06:12 | janitor-delete | marge | janitor delete OCW-rel-0.2.10/target (22.3 GB) |
| 06:13 | janitor-delete | macos | janitor delete OCW-rel-0.2.10/target (8.8 GB) |
| 06:13 | janitor-delete | Win11Builder | janitor delete OCW-rel-0.2.10/target (7.3 GB) |
| 06:43 | disk-full | macos | disk home on macos at 90 % |
| 07:04 | janitor-delete | marge | janitor delete ~/ocw-release-0.2.9 (1.2 GB) |
| 07:04 | janitor-delete | marge | janitor delete OCW/target (0.0 GB) |
| 07:13 | janitor-delete | leela | janitor delete OCW-t6walk/target (24.0 GB) |
| 07:24 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 07:44 | disk-full | leela | disk home on leela at 90 % |
| 07:49 | janitor-delete | macos | janitor delete OCW-wb-parallel-roads-off/target (2.5 GB) |
| 07:49 | janitor-delete | leela | janitor delete OCW-wb-parallel-roads-off/target (52.3 GB) |
| 07:49 | janitor-delete | marge | janitor delete OCW-wb-parallel-roads-off/target (57.1 GB) |
| 07:49 | janitor-delete | marge | janitor delete OCW-wb-parallel-roads/target (2.8 GB) |
| 07:49 | janitor-delete | macos | janitor delete OCW-wb-parallel-roads/target (2.2 GB) |
| 07:49 | janitor-delete | leela | janitor delete OCW-wb-parallel-roads/target (77.3 GB) |
| 08:24 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 08:58 | disk-full | leela | disk home on leela at 90 % |
| 09:04 | janitor-delete | marge | janitor delete OCW-webxr-quest-combined/target (59.7 GB) |
| 09:04 | janitor-delete | marge | janitor delete OCW/target (3.4 GB) |
| 09:14 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 09:14 | janitor-delete | leela | janitor delete OCW-worktree-agent-a85e22eec96fa697a/target (19.5 GB) |
| 09:14 | janitor-delete | leela | janitor delete OCW-car-slope/target (55.0 GB) |
| 09:24 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 10:11 | janitor-delete | macos | janitor failed OCW-wb-memory-cut/target (0.0 GB) |
| 10:12 | janitor-delete | marge | janitor delete OCW-wb-memory-cut/target (54.7 GB) |
| 10:12 | janitor-delete | leela | janitor delete OCW-wb-memory-cut/target (55.2 GB) |
| 10:12 | janitor-delete | leela | janitor delete OCW-merge-memory-cut/target (3.2 GB) |
| 10:12 | janitor-delete | macos | janitor failed OCW-merge-memory-cut/target (0.0 GB) |
| 10:12 | janitor-delete | marge | janitor delete OCW-merge-memory-cut/target (54.5 GB) |
| 10:13 | janitor-delete | Win11Builder | janitor delete OCW-merge-memory-cut/target (21.1 GB) |
| 10:25 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 10:48 | janitor-delete | macos | janitor failed OCW-wb-memory-cut/target (0.0 GB) |
| 10:48 | janitor-delete | macos | janitor failed OCW-merge-memory-cut/target (0.0 GB) |
| 10:50 | janitor-delete | macos | janitor delete OCW-wb-memory-cut/target (11.9 GB) |
| 10:50 | janitor-delete | macos | janitor delete OCW-merge-memory-cut/target (8.6 GB) |
| 11:15 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 11:21 | janitor-delete | marge | janitor delete OCW-w2c-4-markings/target (59.0 GB) |

## Media

| Time | File |
|---|---|
| 00:00:32 | [000032-plants-final-s1-osm-trees-primary-road-before-after.jpg](000032-plants-final-s1-osm-trees-primary-road-before-after.jpg) |
| 00:00:32 | [000032-plants-final-s1-osm-trees-secondary-road-before-after.jpg](000032-plants-final-s1-osm-trees-secondary-road-before-after.jpg) |
| 00:00:32 | [000032-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg](000032-plants-final-s1-plants-s1-after-osm-trees-primary-road.jpg) |
| 00:00:32 | [000032-plants-final-s1-plants-s1-after-osm-trees-secondary-road.jpg](000032-plants-final-s1-plants-s1-after-osm-trees-secondary-road.jpg) |
| 00:00:32 | [000032-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg](000032-plants-final-s1-plants-s1-before-osm-trees-primary-road.jpg) |
| 00:00:32 | [000032-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg](000032-plants-final-s1-plants-s1-before-osm-trees-secondary-road.jpg) |
| 00:36:17 | [003617-w2c-3-after-adlerkreisel-rider.jpg](003617-w2c-3-after-adlerkreisel-rider.jpg) |
| 00:36:17 | [003617-w2c-3-after-adlerkreisel-top.jpg](003617-w2c-3-after-adlerkreisel-top.jpg) |
| 00:36:17 | [003617-w2c-3-after-landstrasse-split-top.jpg](003617-w2c-3-after-landstrasse-split-top.jpg) |
| 00:36:17 | [003617-w2c-3-after-schaan-mouth.jpg](003617-w2c-3-after-schaan-mouth.jpg) |
| 00:36:17 | [003617-w2c-3-after-triesen-island.jpg](003617-w2c-3-after-triesen-island.jpg) |
| 00:36:17 | [003617-w2c-3-before-adlerkreisel-rider.jpg](003617-w2c-3-before-adlerkreisel-rider.jpg) |
| 00:36:17 | [003617-w2c-3-before-adlerkreisel-top.jpg](003617-w2c-3-before-adlerkreisel-top.jpg) |
| 00:36:17 | [003617-w2c-3-before-landstrasse-split-top.jpg](003617-w2c-3-before-landstrasse-split-top.jpg) |
| 00:36:17 | [003617-w2c-3-before-schaan-mouth.jpg](003617-w2c-3-before-schaan-mouth.jpg) |
| 00:36:17 | [003617-w2c-3-before-triesen-island.jpg](003617-w2c-3-before-triesen-island.jpg) |
| 00:36:17 | [003617-w2c-3-compare-adlerkreisel-rider.jpg](003617-w2c-3-compare-adlerkreisel-rider.jpg) |
| 00:36:17 | [003617-w2c-3-compare-adlerkreisel-top.jpg](003617-w2c-3-compare-adlerkreisel-top.jpg) |
| 00:36:17 | [003617-w2c-3-compare-landstrasse-split-top.jpg](003617-w2c-3-compare-landstrasse-split-top.jpg) |
| 00:36:17 | [003617-w2c-3-compare-schaan-mouth.jpg](003617-w2c-3-compare-schaan-mouth.jpg) |
| 00:36:17 | [003617-w2c-3-compare-triesen-island.jpg](003617-w2c-3-compare-triesen-island.jpg) |
| 02:25:51 | [022551-w2c-4-after-li-zebra-2638.jpg](022551-w2c-4-after-li-zebra-2638.jpg) |
| 02:25:51 | [022551-w2c-4-before-li-zebra-2638.jpg](022551-w2c-4-before-li-zebra-2638.jpg) |
| 02:25:52 | [022552-w2c-4-after-li-zebra-2713.jpg](022552-w2c-4-after-li-zebra-2713.jpg) |
| 02:25:52 | [022552-w2c-4-after-li-zebra-326.jpg](022552-w2c-4-after-li-zebra-326.jpg) |
| 02:25:52 | [022552-w2c-4-before-li-zebra-2713.jpg](022552-w2c-4-before-li-zebra-2713.jpg) |
| 02:25:52 | [022552-w2c-4-before-li-zebra-326.jpg](022552-w2c-4-before-li-zebra-326.jpg) |
| 02:25:53 | [022553-w2c-4-after-li-zebra-2638-rider.jpg](022553-w2c-4-after-li-zebra-2638-rider.jpg) |
| 02:25:53 | [022553-w2c-4-before-li-zebra-2638-rider.jpg](022553-w2c-4-before-li-zebra-2638-rider.jpg) |
| 02:25:53 | [022553-w2c-4-before-te-twin-2359.jpg](022553-w2c-4-before-te-twin-2359.jpg) |
| 02:25:54 | [022554-w2c-4-after-te-twin-2359.jpg](022554-w2c-4-after-te-twin-2359.jpg) |
| 02:26:08 | [022608-w2c-4-compare-li-zebra-2638.jpg](022608-w2c-4-compare-li-zebra-2638.jpg) |
| 02:26:08 | [022608-w2c-4-compare-li-zebra-2713.jpg](022608-w2c-4-compare-li-zebra-2713.jpg) |
| 02:26:09 | [022609-w2c-4-compare-li-zebra-2638-rider.jpg](022609-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 02:26:09 | [022609-w2c-4-compare-li-zebra-326.jpg](022609-w2c-4-compare-li-zebra-326.jpg) |
| 02:26:09 | [022609-w2c-4-compare-te-twin-2359.jpg](022609-w2c-4-compare-te-twin-2359.jpg) |
| 02:34:24 | [023424-w2c-4-after-li-zebra-2638.jpg](023424-w2c-4-after-li-zebra-2638.jpg) |
| 02:34:24 | [023424-w2c-4-compare-li-zebra-2638.jpg](023424-w2c-4-compare-li-zebra-2638.jpg) |
| 02:34:25 | [023425-w2c-4-after-li-zebra-2713.jpg](023425-w2c-4-after-li-zebra-2713.jpg) |
| 02:34:25 | [023425-w2c-4-after-li-zebra-326.jpg](023425-w2c-4-after-li-zebra-326.jpg) |
| 02:34:25 | [023425-w2c-4-compare-li-zebra-2713.jpg](023425-w2c-4-compare-li-zebra-2713.jpg) |
| 02:34:25 | [023425-w2c-4-compare-li-zebra-326.jpg](023425-w2c-4-compare-li-zebra-326.jpg) |
| 02:34:26 | [023426-w2c-4-after-li-zebra-2638-rider.jpg](023426-w2c-4-after-li-zebra-2638-rider.jpg) |
| 02:34:26 | [023426-w2c-4-after-te-twin-2359.jpg](023426-w2c-4-after-te-twin-2359.jpg) |
| 02:34:26 | [023426-w2c-4-compare-li-zebra-2638-rider.jpg](023426-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 02:34:26 | [023426-w2c-4-compare-te-twin-2359.jpg](023426-w2c-4-compare-te-twin-2359.jpg) |
| 02:47:00 | [024700-w2c-4-after-li-zebra-2638.jpg](024700-w2c-4-after-li-zebra-2638.jpg) |
| 02:47:00 | [024700-w2c-4-compare-li-zebra-2638.jpg](024700-w2c-4-compare-li-zebra-2638.jpg) |
| 02:47:01 | [024701-w2c-4-after-li-zebra-2638-rider.jpg](024701-w2c-4-after-li-zebra-2638-rider.jpg) |
| 02:47:01 | [024701-w2c-4-after-li-zebra-2713.jpg](024701-w2c-4-after-li-zebra-2713.jpg) |
| 02:47:01 | [024701-w2c-4-after-li-zebra-326.jpg](024701-w2c-4-after-li-zebra-326.jpg) |
| 02:47:01 | [024701-w2c-4-compare-li-zebra-2713.jpg](024701-w2c-4-compare-li-zebra-2713.jpg) |
| 02:47:01 | [024701-w2c-4-compare-li-zebra-326.jpg](024701-w2c-4-compare-li-zebra-326.jpg) |
| 02:47:02 | [024702-w2c-4-after-te-twin-2359.jpg](024702-w2c-4-after-te-twin-2359.jpg) |
| 02:47:02 | [024702-w2c-4-compare-li-zebra-2638-rider.jpg](024702-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 02:47:02 | [024702-w2c-4-compare-te-twin-2359.jpg](024702-w2c-4-compare-te-twin-2359.jpg) |
| 02:57:55 | [025755-w2c-4-after-li-zebra-2638.jpg](025755-w2c-4-after-li-zebra-2638.jpg) |
| 02:57:56 | [025756-w2c-4-after-li-zebra-2713.jpg](025756-w2c-4-after-li-zebra-2713.jpg) |
| 02:57:56 | [025756-w2c-4-after-li-zebra-326.jpg](025756-w2c-4-after-li-zebra-326.jpg) |
| 02:57:56 | [025756-w2c-4-compare-li-zebra-2638.jpg](025756-w2c-4-compare-li-zebra-2638.jpg) |
| 02:57:56 | [025756-w2c-4-compare-li-zebra-2713.jpg](025756-w2c-4-compare-li-zebra-2713.jpg) |
| 02:57:57 | [025757-w2c-4-after-li-zebra-2638-rider.jpg](025757-w2c-4-after-li-zebra-2638-rider.jpg) |
| 02:57:57 | [025757-w2c-4-after-te-twin-2359.jpg](025757-w2c-4-after-te-twin-2359.jpg) |
| 02:57:57 | [025757-w2c-4-compare-li-zebra-2638-rider.jpg](025757-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 02:57:57 | [025757-w2c-4-compare-li-zebra-326.jpg](025757-w2c-4-compare-li-zebra-326.jpg) |
| 02:57:58 | [025758-w2c-4-compare-te-twin-2359.jpg](025758-w2c-4-compare-te-twin-2359.jpg) |
| 03:09:01 | [030901-w2c-4-after-li-zebra-2638.jpg](030901-w2c-4-after-li-zebra-2638.jpg) |
| 03:09:01 | [030901-w2c-4-after-li-zebra-2713.jpg](030901-w2c-4-after-li-zebra-2713.jpg) |
| 03:09:01 | [030901-w2c-4-compare-li-zebra-2638.jpg](030901-w2c-4-compare-li-zebra-2638.jpg) |
| 03:09:02 | [030902-w2c-4-after-li-zebra-2638-rider.jpg](030902-w2c-4-after-li-zebra-2638-rider.jpg) |
| 03:09:02 | [030902-w2c-4-after-li-zebra-326.jpg](030902-w2c-4-after-li-zebra-326.jpg) |
| 03:09:02 | [030902-w2c-4-compare-li-zebra-2638-rider.jpg](030902-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 03:09:02 | [030902-w2c-4-compare-li-zebra-2713.jpg](030902-w2c-4-compare-li-zebra-2713.jpg) |
| 03:09:02 | [030902-w2c-4-compare-li-zebra-326.jpg](030902-w2c-4-compare-li-zebra-326.jpg) |
| 03:09:03 | [030903-w2c-4-after-te-twin-2359.jpg](030903-w2c-4-after-te-twin-2359.jpg) |
| 03:09:03 | [030903-w2c-4-compare-te-twin-2359.jpg](030903-w2c-4-compare-te-twin-2359.jpg) |
| 03:25:30 | [032530-w2c-4-after-li-zebra-2638-rider.jpg](032530-w2c-4-after-li-zebra-2638-rider.jpg) |
| 03:25:30 | [032530-w2c-4-after-li-zebra-2638.jpg](032530-w2c-4-after-li-zebra-2638.jpg) |
| 03:25:30 | [032530-w2c-4-after-li-zebra-2713.jpg](032530-w2c-4-after-li-zebra-2713.jpg) |
| 03:25:30 | [032530-w2c-4-after-li-zebra-326.jpg](032530-w2c-4-after-li-zebra-326.jpg) |
| 03:25:30 | [032530-w2c-4-after-te-twin-2359.jpg](032530-w2c-4-after-te-twin-2359.jpg) |
| 03:25:30 | [032530-w2c-4-compare-li-zebra-2638-rider.jpg](032530-w2c-4-compare-li-zebra-2638-rider.jpg) |
| 03:25:30 | [032530-w2c-4-compare-li-zebra-2638.jpg](032530-w2c-4-compare-li-zebra-2638.jpg) |
| 03:25:30 | [032530-w2c-4-compare-li-zebra-2713.jpg](032530-w2c-4-compare-li-zebra-2713.jpg) |
| 03:25:30 | [032530-w2c-4-compare-li-zebra-326.jpg](032530-w2c-4-compare-li-zebra-326.jpg) |
| 03:25:30 | [032530-w2c-4-compare-te-twin-2359.jpg](032530-w2c-4-compare-te-twin-2359.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-an-wall-place1.jpg](050440-w2c-5-shots-after-an-wall-place1.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-an-wall-place1855-rider.jpg](050440-w2c-5-shots-after-an-wall-place1855-rider.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-an-wall-place1855.jpg](050440-w2c-5-shots-after-an-wall-place1855.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-li-hedge-place1803.jpg](050440-w2c-5-shots-after-li-hedge-place1803.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-li-wall-sidewalk-place31.jpg](050440-w2c-5-shots-after-li-wall-sidewalk-place31.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-te-fence-place9760.jpg](050440-w2c-5-shots-after-te-fence-place9760.jpg) |
| 05:04:40 | [050440-w2c-5-shots-after-te-fence-sidewalk-53607.jpg](050440-w2c-5-shots-after-te-fence-sidewalk-53607.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-an-wall-place1.jpg](050440-w2c-5-shots-before-an-wall-place1.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-an-wall-place1855-rider.jpg](050440-w2c-5-shots-before-an-wall-place1855-rider.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-an-wall-place1855.jpg](050440-w2c-5-shots-before-an-wall-place1855.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-li-hedge-place1803.jpg](050440-w2c-5-shots-before-li-hedge-place1803.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-li-wall-sidewalk-place31.jpg](050440-w2c-5-shots-before-li-wall-sidewalk-place31.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-te-fence-place9760.jpg](050440-w2c-5-shots-before-te-fence-place9760.jpg) |
| 05:04:40 | [050440-w2c-5-shots-before-te-fence-sidewalk-53607.jpg](050440-w2c-5-shots-before-te-fence-sidewalk-53607.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-an-wall-place1.jpg](050440-w2c-5-shots-compare-an-wall-place1.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-an-wall-place1855-rider.jpg](050440-w2c-5-shots-compare-an-wall-place1855-rider.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-an-wall-place1855.jpg](050440-w2c-5-shots-compare-an-wall-place1855.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-li-hedge-place1803.jpg](050440-w2c-5-shots-compare-li-hedge-place1803.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-li-wall-sidewalk-place31.jpg](050440-w2c-5-shots-compare-li-wall-sidewalk-place31.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-te-fence-place9760.jpg](050440-w2c-5-shots-compare-te-fence-place9760.jpg) |
| 05:04:40 | [050440-w2c-5-shots-compare-te-fence-sidewalk-53607.jpg](050440-w2c-5-shots-compare-te-fence-sidewalk-53607.jpg) |
| 06:12:06 | [061206-release-0.2.10-ride-0.2.10.png](061206-release-0.2.10-ride-0.2.10.png) |
| 06:23:41 | [062341-w2c-6-before-wayland-w2c6-seam-rider.jpg](062341-w2c-6-before-wayland-w2c6-seam-rider.jpg) |
| 06:23:55 | [062355-w2c-6-before-wayland-w2c6-seam-top.jpg](062355-w2c-6-before-wayland-w2c6-seam-top.jpg) |
| 06:24:09 | [062409-w2c-6-before-wayland-w2c6-seam-low.jpg](062409-w2c-6-before-wayland-w2c6-seam-low.jpg) |
| 06:24:28 | [062428-w2c-6-before-x11-w2c6-seam-rider.jpg](062428-w2c-6-before-x11-w2c6-seam-rider.jpg) |
| 06:24:51 | [062451-w2c-6-before-x11-w2c6-seam-top.jpg](062451-w2c-6-before-x11-w2c6-seam-top.jpg) |
| 06:25:13 | [062513-w2c-6-before-x11-w2c6-seam-low.jpg](062513-w2c-6-before-x11-w2c6-seam-low.jpg) |
| 06:32:55 | [063255-w2c-6-after-wayland-w2c6-seam-low.jpg](063255-w2c-6-after-wayland-w2c6-seam-low.jpg) |
| 06:32:55 | [063255-w2c-6-after-wayland-w2c6-seam-rider.jpg](063255-w2c-6-after-wayland-w2c6-seam-rider.jpg) |
| 06:32:55 | [063255-w2c-6-after-wayland-w2c6-seam-top.jpg](063255-w2c-6-after-wayland-w2c6-seam-top.jpg) |
| 06:32:55 | [063255-w2c-6-after-x11-w2c6-seam-low.jpg](063255-w2c-6-after-x11-w2c6-seam-low.jpg) |
| 06:32:55 | [063255-w2c-6-after-x11-w2c6-seam-rider.jpg](063255-w2c-6-after-x11-w2c6-seam-rider.jpg) |
| 06:32:55 | [063255-w2c-6-after-x11-w2c6-seam-top.jpg](063255-w2c-6-after-x11-w2c6-seam-top.jpg) |
| 06:32:55 | [063255-w2c-6-compare-wayland-w2c6-seam-low.jpg](063255-w2c-6-compare-wayland-w2c6-seam-low.jpg) |
| 06:32:55 | [063255-w2c-6-compare-wayland-w2c6-seam-rider.jpg](063255-w2c-6-compare-wayland-w2c6-seam-rider.jpg) |
| 06:32:55 | [063255-w2c-6-compare-wayland-w2c6-seam-top.jpg](063255-w2c-6-compare-wayland-w2c6-seam-top.jpg) |
| 06:32:55 | [063255-w2c-6-compare-x11-w2c6-seam-low.jpg](063255-w2c-6-compare-x11-w2c6-seam-low.jpg) |
| 06:32:55 | [063255-w2c-6-compare-x11-w2c6-seam-rider.jpg](063255-w2c-6-compare-x11-w2c6-seam-rider.jpg) |
| 06:32:55 | [063255-w2c-6-compare-x11-w2c6-seam-top.jpg](063255-w2c-6-compare-x11-w2c6-seam-top.jpg) |
| 07:58:30 | [075830-merge-w2c-dead-ends-scenes-dead-end-tanzplatz-rider.jpg](075830-merge-w2c-dead-ends-scenes-dead-end-tanzplatz-rider.jpg) |
| 07:58:49 | [075849-merge-w2c-dead-ends-scenes-dead-end-tanzplatz-above.jpg](075849-merge-w2c-dead-ends-scenes-dead-end-tanzplatz-above.jpg) |
| 07:59:02 | [075902-merge-w2c-dead-ends-triesen-island.jpg](075902-merge-w2c-dead-ends-triesen-island.jpg) |
| 08:37:37 | [083737-dd580520-shot-wayland-newkit-workshop-stand.jpg](083737-dd580520-shot-wayland-newkit-workshop-stand.jpg) |
| 08:38:04 | [083804-dd580520-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](083804-dd580520-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 08:42:08 | [084208-streaming-pilot-li-package-1.4km.jpg](084208-streaming-pilot-li-package-1.4km.jpg) |
| 08:43:28 | [084328-streaming-pilot-li-stream-cold-1.4km.jpg](084328-streaming-pilot-li-stream-cold-1.4km.jpg) |
| 08:49:38 | [084938-folding-mudguard-after-side-a.jpg](084938-folding-mudguard-after-side-a.jpg) |
| 08:49:38 | [084938-folding-mudguard-after-side-b.jpg](084938-folding-mudguard-after-side-b.jpg) |
| 08:49:38 | [084938-folding-mudguard-before-side-a.jpg](084938-folding-mudguard-before-side-a.jpg) |
| 08:49:38 | [084938-folding-mudguard-before-side-b.jpg](084938-folding-mudguard-before-side-b.jpg) |
| 08:49:38 | [084938-folding-mudguard-compare-side-a-before-top-after-bottom.jpg](084938-folding-mudguard-compare-side-a-before-top-after-bottom.jpg) |
| 08:49:38 | [084938-folding-mudguard-compare-side-b-before-top-after-bottom.jpg](084938-folding-mudguard-compare-side-b-before-top-after-bottom.jpg) |
| 08:59:07 | [085907-streaming-pilot-li-stream-1.4km.jpg](085907-streaming-pilot-li-stream-1.4km.jpg) |
| 08:59:21 | [085921-streaming-pilot-li-stream-1.4km.mp4](085921-streaming-pilot-li-stream-1.4km.mp4) |
| 09:00:22 | [090022-streaming-pilot-li-stream-offline-1.4km.jpg](090022-streaming-pilot-li-stream-offline-1.4km.jpg) |
| 09:04:54 | [090454-streaming-pilot-li-stream-ride.jpg](090454-streaming-pilot-li-stream-ride.jpg) |
| 09:05:32 | [090532-streaming-pilot-li-compare-package-vs-stream.jpg](090532-streaming-pilot-li-compare-package-vs-stream.jpg) |
| 09:25:25 | [092525-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg](092525-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 09:25:37 | [092537-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg](092537-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg) |
| 09:25:48 | [092548-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg](092548-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg) |
| 09:25:59 | [092559-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg](092559-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg) |
| 09:26:21 | [092621-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg](092621-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg) |
| 09:26:43 | [092643-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](092643-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 09:32:03 | [093203-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg](093203-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 09:32:14 | [093214-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg](093214-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg) |
| 09:32:26 | [093226-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg](093226-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg) |
| 09:32:37 | [093237-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg](093237-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg) |
| 09:33:01 | [093301-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg](093301-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg) |
| 09:33:25 | [093325-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](093325-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 09:36:10 | [093610-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg](093610-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 09:36:22 | [093622-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg](093622-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg) |
| 09:36:33 | [093633-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg](093633-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg) |
| 09:36:44 | [093644-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg](093644-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg) |
| 09:37:07 | [093707-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg](093707-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg) |
| 09:38:28 | [093828-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg](093828-dd580520-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 09:38:39 | [093839-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg](093839-dd580520-dirty-shot-wayland-newkit-paint-stand-20.jpg) |
| 09:38:49 | [093849-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg](093849-dd580520-dirty-shot-wayland-newkit-paint-stand-90.jpg) |
| 09:38:59 | [093859-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg](093859-dd580520-dirty-shot-wayland-newkit-paint-downtube.jpg) |
| 09:39:20 | [093920-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg](093920-dd580520-dirty-shot-wayland-newkit-paint-low-sun.jpg) |
| 09:39:40 | [093940-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](093940-dd580520-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-kaiserstuhl-vineyards-before-after.jpg](094055-newkit-paint-compare-newkit-kaiserstuhl-vineyards-before-after.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-paint-downtube-before-after.jpg](094055-newkit-paint-compare-newkit-paint-downtube-before-after.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-paint-low-sun-before-after.jpg](094055-newkit-paint-compare-newkit-paint-low-sun-before-after.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-paint-stand-20-before-after.jpg](094055-newkit-paint-compare-newkit-paint-stand-20-before-after.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-paint-stand-90-before-after.jpg](094055-newkit-paint-compare-newkit-paint-stand-90-before-after.jpg) |
| 09:40:55 | [094055-newkit-paint-compare-newkit-workshop-stand-before-after.jpg](094055-newkit-paint-compare-newkit-workshop-stand-before-after.jpg) |
| 10:59:56 | [105956-731fe835-shot-wayland-newkit-workshop-stand.jpg](105956-731fe835-shot-wayland-newkit-workshop-stand.jpg) |
| 11:00:07 | [110007-731fe835-shot-wayland-newkit-font-downtube.jpg](110007-731fe835-shot-wayland-newkit-font-downtube.jpg) |
| 11:00:17 | [110017-731fe835-shot-wayland-newkit-font-rims.jpg](110017-731fe835-shot-wayland-newkit-font-rims.jpg) |
| 11:00:28 | [110028-731fe835-shot-wayland-newkit-font-rims-side.jpg](110028-731fe835-shot-wayland-newkit-font-rims-side.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-downtube-after.jpg](111831-newkit-font-newkit-font-downtube-after.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-downtube-compare.jpg](111831-newkit-font-newkit-font-downtube-compare.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-rims-after.jpg](111831-newkit-font-newkit-font-rims-after.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-rims-compare.jpg](111831-newkit-font-newkit-font-rims-compare.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-rims-side-after.jpg](111831-newkit-font-newkit-font-rims-side-after.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-font-rims-side-compare.jpg](111831-newkit-font-newkit-font-rims-side-compare.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-workshop-stand-after.jpg](111831-newkit-font-newkit-workshop-stand-after.jpg) |
| 11:18:31 | [111831-newkit-font-newkit-workshop-stand-compare.jpg](111831-newkit-font-newkit-workshop-stand-compare.jpg) |
| 11:31:32 | [113132-stream-join-leela-stream-join-real-after.jpg](113132-stream-join-leela-stream-join-real-after.jpg) |
| 12:05:42 | [120542-w2c-7-shots-li-overlap-place3263.jpg](120542-w2c-7-shots-li-overlap-place3263.jpg) |
| 12:05:56 | [120556-w2c-7-shots-li-mouth-step-place3029.jpg](120556-w2c-7-shots-li-mouth-step-place3029.jpg) |
| 12:06:09 | [120609-w2c-7-shots-li-sidewalk-on-place3201.jpg](120609-w2c-7-shots-li-sidewalk-on-place3201.jpg) |
| 12:06:23 | [120623-w2c-7-shots-li-kerb-on-place2623.jpg](120623-w2c-7-shots-li-kerb-on-place2623.jpg) |
| 12:06:36 | [120636-w2c-7-shots-li-kerb-end-place36.jpg](120636-w2c-7-shots-li-kerb-end-place36.jpg) |
| 12:06:50 | [120650-w2c-7-shots-li-spike-place-1-2.jpg](120650-w2c-7-shots-li-spike-place-1-2.jpg) |
| 12:07:03 | [120703-w2c-7-shots-li-marking-edge6923.jpg](120703-w2c-7-shots-li-marking-edge6923.jpg) |
| 12:07:17 | [120717-w2c-7-shots-li-crossing-cut-way297976999.jpg](120717-w2c-7-shots-li-crossing-cut-way297976999.jpg) |
| 12:07:30 | [120730-w2c-7-shots-an-overlap-apart-edge2407.jpg](120730-w2c-7-shots-an-overlap-apart-edge2407.jpg) |
| 12:07:44 | [120744-w2c-7-shots-an-end-step-edge1277.jpg](120744-w2c-7-shots-an-end-step-edge1277.jpg) |
| 12:07:58 | [120758-w2c-7-shots-an-twin-zebras-way320312557.jpg](120758-w2c-7-shots-an-twin-zebras-way320312557.jpg) |
| 12:38:35 | [123835-stream-on-join-after.jpg](123835-stream-on-join-after.jpg) |
| 12:38:35 | [123835-stream-on-join-before.jpg](123835-stream-on-join-before.jpg) |
| 13:37:20 | [133720-stream-on-join-compare.jpg](133720-stream-on-join-compare.jpg) |
| 13:44:13 | [134413-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg](134413-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 13:44:24 | [134424-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg](134424-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg) |
| 13:44:35 | [134435-3662feb6-dirty-shot-wayland-newkit-font-rims.jpg](134435-3662feb6-dirty-shot-wayland-newkit-font-rims.jpg) |
| 13:44:47 | [134447-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg](134447-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg) |
| 13:47:51 | [134751-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg](134751-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 13:48:02 | [134802-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg](134802-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg) |
| 13:48:13 | [134813-3662feb6-dirty-shot-wayland-newkit-font-rims.jpg](134813-3662feb6-dirty-shot-wayland-newkit-font-rims.jpg) |
| 13:48:25 | [134825-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg](134825-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg) |
| 13:50:22 | [135022-3662feb6-dirty-shot-wayland-newkit-font-photo-a.jpg](135022-3662feb6-dirty-shot-wayland-newkit-font-photo-a.jpg) |
| 13:50:33 | [135033-3662feb6-dirty-shot-wayland-newkit-font-photo-b.jpg](135033-3662feb6-dirty-shot-wayland-newkit-font-photo-b.jpg) |
| 13:50:48 | [135048-newkit-font-newkit-font-big-downtube-compare.jpg](135048-newkit-font-newkit-font-big-downtube-compare.jpg) |
| 13:50:48 | [135048-newkit-font-newkit-font-big-rims-compare.jpg](135048-newkit-font-newkit-font-big-rims-compare.jpg) |
| 13:50:48 | [135048-newkit-font-newkit-font-big-rims-side-compare.jpg](135048-newkit-font-newkit-font-big-rims-side-compare.jpg) |
| 13:50:49 | [135049-newkit-font-newkit-font-big-workshop-stand-compare.jpg](135049-newkit-font-newkit-font-big-workshop-stand-compare.jpg) |
| 14:04:55 | [140455-a2dd30b1-shot-wayland-aumer92-wall.jpg](140455-a2dd30b1-shot-wayland-aumer92-wall.jpg) |
| 14:05:08 | [140508-a2dd30b1-shot-wayland-aumer92-workshop-wide.jpg](140508-a2dd30b1-shot-wayland-aumer92-workshop-wide.jpg) |
| 14:06:10 | [140610-d3087ec7-shot-wayland-aumer92-stand.jpg](140610-d3087ec7-shot-wayland-aumer92-stand.jpg) |
| 14:08:33 | [140833-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg](140833-3662feb6-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 14:08:45 | [140845-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg](140845-3662feb6-dirty-shot-wayland-newkit-font-downtube.jpg) |
| 14:08:56 | [140856-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg](140856-3662feb6-dirty-shot-wayland-newkit-font-rims-side.jpg) |
| 14:09:07 | [140907-3662feb6-dirty-shot-wayland-newkit-font-photo-a.jpg](140907-3662feb6-dirty-shot-wayland-newkit-font-photo-a.jpg) |
| 14:09:22 | [140922-newkit-font-newkit-font-big-downtube-compare.jpg](140922-newkit-font-newkit-font-big-downtube-compare.jpg) |
| 14:09:22 | [140922-newkit-font-newkit-font-big-rims-side-compare.jpg](140922-newkit-font-newkit-font-big-rims-side-compare.jpg) |
| 14:09:22 | [140922-newkit-font-newkit-font-big-workshop-stand-compare.jpg](140922-newkit-font-newkit-font-big-workshop-stand-compare.jpg) |
| 14:11:39 | [141139-d3087ec7-dirty-shot-wayland-aumer92-wall.jpg](141139-d3087ec7-dirty-shot-wayland-aumer92-wall.jpg) |
| 14:11:53 | [141153-d3087ec7-dirty-shot-wayland-aumer92-workshop-wide.jpg](141153-d3087ec7-dirty-shot-wayland-aumer92-workshop-wide.jpg) |
| 14:12:07 | [141207-d3087ec7-dirty-shot-wayland-aumer92-stand.jpg](141207-d3087ec7-dirty-shot-wayland-aumer92-stand.jpg) |
| 14:13:47 | [141347-d3087ec7-dirty-shot-wayland-aumer92-wall.jpg](141347-d3087ec7-dirty-shot-wayland-aumer92-wall.jpg) |
| 14:14:01 | [141401-d3087ec7-dirty-shot-wayland-aumer92-workshop-wide.jpg](141401-d3087ec7-dirty-shot-wayland-aumer92-workshop-wide.jpg) |
| 14:14:14 | [141414-d3087ec7-dirty-shot-wayland-aumer92-stand.jpg](141414-d3087ec7-dirty-shot-wayland-aumer92-stand.jpg) |
| 14:14:45 | [141445-aumer92-logo-logos-after.jpg](141445-aumer92-logo-logos-after.jpg) |
| 14:14:45 | [141445-aumer92-logo-logos-before.jpg](141445-aumer92-logo-logos-before.jpg) |
| 14:14:45 | [141445-aumer92-logo-logos-compare.jpg](141445-aumer92-logo-logos-compare.jpg) |
| 14:14:45 | [141445-aumer92-logo-stand-after.jpg](141445-aumer92-logo-stand-after.jpg) |
| 14:14:45 | [141445-aumer92-logo-stand-before.jpg](141445-aumer92-logo-stand-before.jpg) |
| 14:14:45 | [141445-aumer92-logo-stand-compare.jpg](141445-aumer92-logo-stand-compare.jpg) |
| 14:14:45 | [141445-aumer92-logo-wall-after.jpg](141445-aumer92-logo-wall-after.jpg) |
| 14:14:45 | [141445-aumer92-logo-wall-before.jpg](141445-aumer92-logo-wall-before.jpg) |
| 14:14:45 | [141445-aumer92-logo-wall-compare.jpg](141445-aumer92-logo-wall-compare.jpg) |
| 14:14:45 | [141445-aumer92-logo-wide-after.jpg](141445-aumer92-logo-wide-after.jpg) |
| 14:14:45 | [141445-aumer92-logo-wide-before.jpg](141445-aumer92-logo-wide-before.jpg) |
| 14:14:45 | [141445-aumer92-logo-wide-compare.jpg](141445-aumer92-logo-wide-compare.jpg) |
| 14:56:24 | [145624-stream-server-choice-testing-join.jpg](145624-stream-server-choice-testing-join.jpg) |
| 14:57:11 | [145711-stream-server-choice-production-join.jpg](145711-stream-server-choice-production-join.jpg) |
| 14:58:17 | [145817-stream-server-choice-production-selected-test-join.jpg](145817-stream-server-choice-production-selected-test-join.jpg) |
| 15:03:40 | [150340-w2c-7-bridge-bridge-wide-above.jpg](150340-w2c-7-bridge-bridge-wide-above.jpg) |
| 15:03:54 | [150354-w2c-7-bridge-bridge-wide-high.jpg](150354-w2c-7-bridge-bridge-wide-high.jpg) |
| 15:04:08 | [150408-w2c-7-bridge-bridge-side-right.jpg](150408-w2c-7-bridge-bridge-side-right.jpg) |
| 15:04:13 | [150413-stream-server-choice-branch-streaming-off-production-join.jpg](150413-stream-server-choice-branch-streaming-off-production-join.jpg) |
| 15:04:23 | [150423-w2c-7-bridge-bridge-side-left.jpg](150423-w2c-7-bridge-bridge-side-left.jpg) |
| 15:04:36 | [150436-w2c-7-bridge-bridge-from-far-side.jpg](150436-w2c-7-bridge-bridge-from-far-side.jpg) |
| 15:05:22 | [150522-stream-server-choice-branch-streaming-on-production-join-2.jpg](150522-stream-server-choice-branch-streaming-on-production-join-2.jpg) |
| 15:06:50 | [150650-stream-server-choice-branch-streaming-on-production-join-3.jpg](150650-stream-server-choice-branch-streaming-on-production-join-3.jpg) |
| 15:09:20 | [150920-stream-server-choice-branch-fixed-streaming-on-production-join.jpg](150920-stream-server-choice-branch-fixed-streaming-on-production-join.jpg) |
| 15:09:43 | [150943-stream-server-choice-main-production-join.jpg](150943-stream-server-choice-main-production-join.jpg) |
| 15:21:41 | [152141-c9f58ac8-dirty-shot-wayland-newkit-workshop-stand.jpg](152141-c9f58ac8-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 15:21:52 | [152152-c9f58ac8-dirty-shot-wayland-newkit-font-downtube.jpg](152152-c9f58ac8-dirty-shot-wayland-newkit-font-downtube.jpg) |
| 15:22:03 | [152203-c9f58ac8-dirty-shot-wayland-newkit-font-photo-a.jpg](152203-c9f58ac8-dirty-shot-wayland-newkit-font-photo-a.jpg) |
| 15:27:55 | [152755-3cf0eee4-shot-wayland-newkit-workshop-stand.jpg](152755-3cf0eee4-shot-wayland-newkit-workshop-stand.jpg) |
| 15:33:05 | [153305-3cf0eee4-shot-wayland-newkit-font-downtube.jpg](153305-3cf0eee4-shot-wayland-newkit-font-downtube.jpg) |
| 15:34:48 | [153448-3cf0eee4-shot-wayland-newkit-font-photo-a.jpg](153448-3cf0eee4-shot-wayland-newkit-font-photo-a.jpg) |
| 15:40:26 | [154026-newkit-font-newkit-font-big-downtube-compare.jpg](154026-newkit-font-newkit-font-big-downtube-compare.jpg) |
| 15:40:26 | [154026-newkit-font-newkit-font-big-workshop-stand-compare.jpg](154026-newkit-font-newkit-font-big-workshop-stand-compare.jpg) |
| 15:49:54 | [154954-23145e98-video-wayland-wild-u-turn.jpg](154954-23145e98-video-wayland-wild-u-turn.jpg) |
| 15:49:54 | [154954-23145e98-video-wayland-wild-u-turn.mp4](154954-23145e98-video-wayland-wild-u-turn.mp4) |
| 16:03:34 | [160334-w2c-defects-before-li-overlap-place3263.jpg](160334-w2c-defects-before-li-overlap-place3263.jpg) |
| 16:03:48 | [160348-w2c-defects-before-li-sidewalk-on-place3201.jpg](160348-w2c-defects-before-li-sidewalk-on-place3201.jpg) |
| 16:04:01 | [160401-w2c-defects-before-li-kerb-on-place2623.jpg](160401-w2c-defects-before-li-kerb-on-place2623.jpg) |
| 16:04:14 | [160414-w2c-defects-before-li-kerb-end-place36.jpg](160414-w2c-defects-before-li-kerb-end-place36.jpg) |
| 16:04:28 | [160428-w2c-defects-before-li-marking-edge6923.jpg](160428-w2c-defects-before-li-marking-edge6923.jpg) |
| 16:04:41 | [160441-w2c-defects-before-li-bridge-slab-wide.jpg](160441-w2c-defects-before-li-bridge-slab-wide.jpg) |
| 16:04:55 | [160455-w2c-defects-after-li-overlap-place3263.jpg](160455-w2c-defects-after-li-overlap-place3263.jpg) |
| 16:05:08 | [160508-w2c-defects-after-li-sidewalk-on-place3201.jpg](160508-w2c-defects-after-li-sidewalk-on-place3201.jpg) |
| 16:05:12 | [160512-b244f866-video-wayland-wild-u-turn.jpg](160512-b244f866-video-wayland-wild-u-turn.jpg) |
| 16:05:12 | [160512-b244f866-video-wayland-wild-u-turn.mp4](160512-b244f866-video-wayland-wild-u-turn.mp4) |
| 16:05:22 | [160522-w2c-defects-after-li-kerb-on-place2623.jpg](160522-w2c-defects-after-li-kerb-on-place2623.jpg) |
| 16:05:36 | [160536-w2c-defects-after-li-kerb-end-place36.jpg](160536-w2c-defects-after-li-kerb-end-place36.jpg) |
| 16:05:49 | [160549-w2c-defects-after-li-marking-edge6923.jpg](160549-w2c-defects-after-li-marking-edge6923.jpg) |
| 16:06:03 | [160603-w2c-defects-after-li-bridge-slab-wide.jpg](160603-w2c-defects-after-li-bridge-slab-wide.jpg) |
| 16:08:22 | [160822-w2c-defects-compare-li-bridge-slab-wide.jpg](160822-w2c-defects-compare-li-bridge-slab-wide.jpg) |
| 16:08:22 | [160822-w2c-defects-compare-li-kerb-end-place36.jpg](160822-w2c-defects-compare-li-kerb-end-place36.jpg) |
| 16:08:23 | [160823-w2c-defects-compare-li-kerb-on-place2623.jpg](160823-w2c-defects-compare-li-kerb-on-place2623.jpg) |
| 16:08:23 | [160823-w2c-defects-compare-li-marking-edge6923.jpg](160823-w2c-defects-compare-li-marking-edge6923.jpg) |
| 16:08:23 | [160823-w2c-defects-compare-li-overlap-place3263.jpg](160823-w2c-defects-compare-li-overlap-place3263.jpg) |
| 16:08:23 | [160823-w2c-defects-compare-li-sidewalk-on-place3201.jpg](160823-w2c-defects-compare-li-sidewalk-on-place3201.jpg) |
| 16:08:32 | [160832-w2c-defects-plans-e6923-bridge-start-before.png](160832-w2c-defects-plans-e6923-bridge-start-before.png) |
| 16:08:32 | [160832-w2c-defects-plans-p1092-sidewalk-saw-before.png](160832-w2c-defects-plans-p1092-sidewalk-saw-before.png) |
| 16:08:32 | [160832-w2c-defects-plans-p36-cut-boxes-after.png](160832-w2c-defects-plans-p36-cut-boxes-after.png) |
| 16:08:32 | [160832-w2c-defects-plans-p557-mouth-patch-after.png](160832-w2c-defects-plans-p557-mouth-patch-after.png) |
| 16:08:32 | [160832-w2c-defects-plans-p557-mouth-patch-before.png](160832-w2c-defects-plans-p557-mouth-patch-before.png) |
| 16:15:49 | [161549-b244f866-dirty-video-wayland-wild-u-turn.jpg](161549-b244f866-dirty-video-wayland-wild-u-turn.jpg) |
| 16:15:49 | [161549-b244f866-dirty-video-wayland-wild-u-turn.mp4](161549-b244f866-dirty-video-wayland-wild-u-turn.mp4) |
| 16:16:06 | [161606-scenes-wild-before-try1-still-2s.jpg](161606-scenes-wild-before-try1-still-2s.jpg) |
| 16:16:06 | [161606-scenes-wild-before-try1-still-4s.jpg](161606-scenes-wild-before-try1-still-4s.jpg) |
| 16:16:07 | [161607-scenes-wild-before-try1-still-6s.jpg](161607-scenes-wild-before-try1-still-6s.jpg) |
| 16:16:07 | [161607-scenes-wild-before-try1-still-9s.jpg](161607-scenes-wild-before-try1-still-9s.jpg) |
| 16:16:08 | [161608-scenes-wild-after-still-2s.jpg](161608-scenes-wild-after-still-2s.jpg) |
| 16:16:08 | [161608-scenes-wild-after-still-4s.jpg](161608-scenes-wild-after-still-4s.jpg) |
| 16:16:08 | [161608-scenes-wild-before-try1-still-14s.jpg](161608-scenes-wild-before-try1-still-14s.jpg) |
| 16:16:09 | [161609-scenes-wild-after-still-6s.jpg](161609-scenes-wild-after-still-6s.jpg) |
| 16:16:09 | [161609-scenes-wild-after-still-9s.jpg](161609-scenes-wild-after-still-9s.jpg) |
| 16:16:10 | [161610-scenes-wild-after-still-14s.jpg](161610-scenes-wild-after-still-14s.jpg) |
| 16:17:09 | [161709-23145e98-video-wayland-wild-u-turn.jpg](161709-23145e98-video-wayland-wild-u-turn.jpg) |
| 16:17:09 | [161709-23145e98-video-wayland-wild-u-turn.mp4](161709-23145e98-video-wayland-wild-u-turn.mp4) |
| 16:17:27 | [161727-wild-any-direction-before-still-2s.jpg](161727-wild-any-direction-before-still-2s.jpg) |
| 16:17:28 | [161728-wild-any-direction-before-still-4s.jpg](161728-wild-any-direction-before-still-4s.jpg) |
| 16:17:28 | [161728-wild-any-direction-before-still-6s.jpg](161728-wild-any-direction-before-still-6s.jpg) |
| 16:17:29 | [161729-wild-any-direction-before-still-14s.jpg](161729-wild-any-direction-before-still-14s.jpg) |
| 16:17:29 | [161729-wild-any-direction-before-still-9s.jpg](161729-wild-any-direction-before-still-9s.jpg) |
| 16:17:31 | [161731-wild-any-direction-compare-before-after-4s.jpg](161731-wild-any-direction-compare-before-after-4s.jpg) |
| 16:17:31 | [161731-wild-any-direction-compare-before-after-6s.jpg](161731-wild-any-direction-compare-before-after-6s.jpg) |
| 16:17:31 | [161731-wild-any-direction-compare-before-after-9s.jpg](161731-wild-any-direction-compare-before-after-9s.jpg) |
| 16:17:32 | [161732-wild-any-direction-compare-before-after-14s.jpg](161732-wild-any-direction-compare-before-after-14s.jpg) |
| 16:17:35 | [161735-wild-any-direction-compare-before-after.mp4](161735-wild-any-direction-compare-before-after.mp4) |
| 16:17:43 | [161743-wild-any-direction-before-wild-u-turn-1280.mp4](161743-wild-any-direction-before-wild-u-turn-1280.mp4) |
| 16:17:46 | [161746-wild-any-direction-after-wild-u-turn-1280.mp4](161746-wild-any-direction-after-wild-u-turn-1280.mp4) |
| 16:39:41 | [163941-steering-debug-log-steering-run.jpg](163941-steering-debug-log-steering-run.jpg) |
| 20:40:08 | [204008-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure.jpg](204008-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure.jpg) |
| 21:15:11 | [211511-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km2.0.jpg](211511-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km2.0.jpg) |
| 21:15:31 | [211531-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km5.0.jpg](211531-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km5.0.jpg) |
| 21:15:51 | [211551-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km7.0.jpg](211551-0deb8cdd-dirty-shot-wayland-wild-u-turn-measure-km7.0.jpg) |
| 21:20:56 | [212056-0deb8cdd-dirty-video-wayland-wild-u-turn.jpg](212056-0deb8cdd-dirty-video-wayland-wild-u-turn.jpg) |
| 21:20:56 | [212056-0deb8cdd-dirty-video-wayland-wild-u-turn.mp4](212056-0deb8cdd-dirty-video-wayland-wild-u-turn.mp4) |
| 21:21:26 | [212126-0deb8cdd-dirty-video-wayland-wild-house.jpg](212126-0deb8cdd-dirty-video-wayland-wild-house.jpg) |
| 21:21:26 | [212126-0deb8cdd-dirty-video-wayland-wild-house.mp4](212126-0deb8cdd-dirty-video-wayland-wild-house.mp4) |
| 21:24:23 | [212423-wild-any-direction-after-wild-u-turn-1280.mp4](212423-wild-any-direction-after-wild-u-turn-1280.mp4) |
| 21:24:25 | [212425-wild-any-direction-after-u-turn-2s.jpg](212425-wild-any-direction-after-u-turn-2s.jpg) |
| 21:24:25 | [212425-wild-any-direction-after-u-turn-5s.jpg](212425-wild-any-direction-after-u-turn-5s.jpg) |
| 21:24:25 | [212425-wild-any-direction-after-wild-house-1280.mp4](212425-wild-any-direction-after-wild-house-1280.mp4) |
| 21:24:26 | [212426-wild-any-direction-after-u-turn-11s.jpg](212426-wild-any-direction-after-u-turn-11s.jpg) |
| 21:24:26 | [212426-wild-any-direction-after-u-turn-14s.jpg](212426-wild-any-direction-after-u-turn-14s.jpg) |
| 21:24:26 | [212426-wild-any-direction-after-u-turn-8s.jpg](212426-wild-any-direction-after-u-turn-8s.jpg) |
| 21:24:27 | [212427-wild-any-direction-after-house-2s.jpg](212427-wild-any-direction-after-house-2s.jpg) |
| 21:24:27 | [212427-wild-any-direction-after-house-3.5s.jpg](212427-wild-any-direction-after-house-3.5s.jpg) |
| 21:24:27 | [212427-wild-any-direction-after-house-4s.jpg](212427-wild-any-direction-after-house-4s.jpg) |
| 21:24:28 | [212428-wild-any-direction-after-house-6s.jpg](212428-wild-any-direction-after-house-6s.jpg) |
| 21:47:30 | [214730-5d29f898-video-wayland-wild-u-turn.jpg](214730-5d29f898-video-wayland-wild-u-turn.jpg) |
| 21:47:30 | [214730-5d29f898-video-wayland-wild-u-turn.mp4](214730-5d29f898-video-wayland-wild-u-turn.mp4) |
| 21:48:05 | [214805-5d29f898-video-wayland-wild-house.jpg](214805-5d29f898-video-wayland-wild-house.jpg) |
| 21:48:05 | [214805-5d29f898-video-wayland-wild-house.mp4](214805-5d29f898-video-wayland-wild-house.mp4) |
| 21:48:50 | [214850-wild-any-direction-before-wild-u-turn-1280.mp4](214850-wild-any-direction-before-wild-u-turn-1280.mp4) |
| 21:48:52 | [214852-wild-any-direction-before-u-turn-2s.jpg](214852-wild-any-direction-before-u-turn-2s.jpg) |
| 21:48:52 | [214852-wild-any-direction-before-u-turn-5s.jpg](214852-wild-any-direction-before-u-turn-5s.jpg) |
| 21:48:52 | [214852-wild-any-direction-before-wild-house-1280.mp4](214852-wild-any-direction-before-wild-house-1280.mp4) |
| 21:48:53 | [214853-wild-any-direction-before-u-turn-11s.jpg](214853-wild-any-direction-before-u-turn-11s.jpg) |
| 21:48:53 | [214853-wild-any-direction-before-u-turn-14s.jpg](214853-wild-any-direction-before-u-turn-14s.jpg) |
| 21:48:53 | [214853-wild-any-direction-before-u-turn-8s.jpg](214853-wild-any-direction-before-u-turn-8s.jpg) |
| 21:48:54 | [214854-wild-any-direction-before-house-2s.jpg](214854-wild-any-direction-before-house-2s.jpg) |
| 21:48:54 | [214854-wild-any-direction-before-house-3.5s.jpg](214854-wild-any-direction-before-house-3.5s.jpg) |
| 21:48:54 | [214854-wild-any-direction-before-house-4s.jpg](214854-wild-any-direction-before-house-4s.jpg) |
| 21:48:55 | [214855-wild-any-direction-before-house-6s.jpg](214855-wild-any-direction-before-house-6s.jpg) |
| 21:49:07 | [214907-wild-any-direction-compare-wild-u-turn-before-after.mp4](214907-wild-any-direction-compare-wild-u-turn-before-after.mp4) |
| 21:49:10 | [214910-wild-any-direction-compare-wild-house-before-after.mp4](214910-wild-any-direction-compare-wild-house-before-after.mp4) |
| 21:49:11 | [214911-wild-any-direction-compare-u-turn-2s-before-after.jpg](214911-wild-any-direction-compare-u-turn-2s-before-after.jpg) |
| 21:49:12 | [214912-wild-any-direction-compare-u-turn-11s-before-after.jpg](214912-wild-any-direction-compare-u-turn-11s-before-after.jpg) |
| 21:49:12 | [214912-wild-any-direction-compare-u-turn-14s-before-after.jpg](214912-wild-any-direction-compare-u-turn-14s-before-after.jpg) |
| 21:49:12 | [214912-wild-any-direction-compare-u-turn-5s-before-after.jpg](214912-wild-any-direction-compare-u-turn-5s-before-after.jpg) |
| 21:49:12 | [214912-wild-any-direction-compare-u-turn-8s-before-after.jpg](214912-wild-any-direction-compare-u-turn-8s-before-after.jpg) |
| 21:49:13 | [214913-wild-any-direction-compare-house-3.5s-before-after.jpg](214913-wild-any-direction-compare-house-3.5s-before-after.jpg) |
| 21:49:14 | [214914-wild-any-direction-compare-house-6s-before-after.jpg](214914-wild-any-direction-compare-house-6s-before-after.jpg) |
