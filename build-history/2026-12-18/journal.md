# OCW build diary – day 38, 2026-12-18

141 commits (72 merges), +26298 / −2735 lines, 495 images, 22 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:34 | `16ea7e6a` (merge) | Merge origin/main into merge/sidewalks-off (row renumbered to 10.37) |
| 01:17 | `1ba42f13` (merge) | Merge origin/port-443 into merge/port-443 (row renumbered to 10.38) |
| 01:19 | `775ab413` | Merge checks run only what changed: crate fingerprints and pass records per fingerprint, kind and platform (spec 10.38, 11.2 Only what changed; stage 1) |
| 01:20 | `bfe1dcf7` (merge) | Merge origin/paths-rideable (row renumbered to 10.38) |
| 01:21 | `dd33baa2` | check_fingerprints: Python < 3.11 and a synced copy without git skip cleanly |
| 01:32 | `23782b91` | merge_check: the scratch index keeps the real index's mtime (git's racy-clean check), with a test |
| 01:36 | `aac9d5f6` | The globe names places and streets from the streamed map: a name index per 64 km square beside the blocks, labels by zoom (cities first, streets close up, decluttered), a picked start point named from it (spec 10.37, 4.7.5 E4's name index, 3.2.1 Q1) |
| 01:57 | `15253f38` | CLAUDE.md: the accounts issuer is https://ocw-test/id; the :44433 one only as an alias until retired (spec 10.38, 11.6) |
| 02:21 | `6e3d5206` (merge) | Merge origin/main (row renumbered to 10.39); bike field in two test edges |
| 02:27 | `c6d8aea7` | Spec 10.33: E1 part 2 recorded (first build and rebuild, dirty blocks, OCWBLK03); app tests on 8 km blocks |
| 02:30 | `74c91189` | bike field in desktop setup test edge |
| 03:00 | `37e71136` | ocw-worldstore: the names module on wasm too (its cfg had moved onto it, leaving neighbours native-only unguarded) |
| 03:25 | `69d91f71` (merge) | Merge origin/check-fingerprints (row renumbered to 10.40) |
| 03:33 | `1048e802` (merge) | Merge origin/one-world-e1-part2: E1 part 2 – OCWBLK03 8 km keyed blocks, first build and dirty-block rebuild (row renumbered to 10.40) |
| 03:35 | `428692af` (merge) | Merge origin/one-world-e4-names into one-world-e6 (E4's row renumbered to 10.41) |
| 03:57 | `d4138336` (merge) | Merge origin/main into merge/one-world-e1-part2 (row renumbered to 10.41) |
| 04:06 | `a4f92b12` | E3 part 1: the zone seam – ride frame rebase in the world model, latitude / longitude by zone, made-up world across 12 E, bots across it (spec 4.7.5, v10.37) |
| 04:08 | `40704ca3` (merge) | Merge origin/one-world-e3: E3 part 1, the zone seam in the world model (row renumbered to 10.42) |
| 04:10 | `89d9b45b` (merge) | Merge origin/one-world-e4-names: E4 name index for globe labels and start-point names (row renumbered to 10.42) |
| 04:10 | `a76aaa19` | E3: made-up test graph edges get main's bike field |
| 04:13 | `8543c70d` | Merge checks run only what changed, stage 2: the nightly full run, the skip-bug alarm and the traced weekly run (spec 11.2, v10.41) |
| 04:25 | `e03707f7` | One world E6 part 1: Where to ride (search, featured, recent, near me), About this place, rooms and join info by start place, the HUD's zone where the rider is |
| 04:26 | `9e72c18a` (merge) | Merge origin/main (E1 part 2) into one-world-e6 (E4's row renumbered to 10.42, E6's to 10.43; E6's question 4.7.5 Q4) |
| 04:40 | `7c4c9843` | Name index tests: graph edges carry the bike access field (main's paths-rideable) |
| 05:38 | `a386aef1` (merge) | Merge origin/main into merge/one-world-e3 (E3 row renumbered to 10.43) |
| 05:38 | `53dc377b` | Bridge port test: compare the saved secret, not the port slot (10.43) |
| 05:52 | `e2bc7567` | E2 part 1: drop graph blocks behind the rider, the server's block feed with tiles read ahead, the room's bound of blocks (spec 4.7.5, v10.42) |
| 05:52 | `b34bec64` (merge) | Merge origin/main into one-world-e2 (row renumbered to 10.43) |
| 06:09 | `ee7024a7` | nextest: tests that bind the bridge's port slots run one at a time (cross-process clash on leela) |
| 06:16 | `e3d58088` | world-builder grid: the name index's route list with the zone's block size (E4 after E1 part 2) |
| 06:48 | `b3e24665` (merge) | Merge origin/janitor-tmp (spec row renumbered to 10.44) |
| 06:48 | `9aef5d00` (merge) | Merge origin/check-fingerprints-2 (spec row renumbered to 10.45, dashboard 1.21.0) |
| 06:52 | `1f8ab57e` | E5: the edge of the built world – U-turn kind 5 with "End of the built world – not built yet", exits leading out dimmed and never the default, GPX cut at the coverage edge with gaps, the Coverage interface (spec 4.7.5 E5, 2.7 G2) |
| 06:53 | `0802e6eb` (merge) | Merge origin/main into one-world-e5 (E5 row renumbered to 10.44) |
| 07:08 | `a719488e` | test_two_pass: set OUT when sourcing a config (bf-proof.conf uses it since E1 part 2) |
| 07:08 | `bc599959` | Spec 10.44: one-road rebuild keeps its reach (E1 Q2 (a)); height solve continues across block lines (E1 Q3 (b)) |
| 07:09 | `e7659537` (merge) | Merge origin/main into merge/janitor-and-checks (rows renumbered to 10.45 and 10.46) |
| 07:12 | `40fde302` | Where to ride: every place page asks for the world list (Featured places opened straight said 'world list not loaded'); the pictures open Where to ride first |
| 07:19 | `616eb5d9` | Spec 10.47: only one world – O1 download rectangle, O2 packages out of the menu, O3 host moves the room to a point, O4 2 km margin, O5 kiosk start points; E6 part 2 queued |
| 07:20 | `e0553ef5` | Spec: Baden-Baden is the Black Forest's featured place on Where to ride, Feldberg a fifth once the south is built (4.7.5 Q4 (a), decided 2026-12-18) |
| 07:20 | `1b28051c` (merge) | Merge origin/main (10.47 Only one world) into one-world-e6 (E6's row renumbered to 10.48) |
| 07:21 | `7661dde7` (merge) | Merge origin/fix-bridge-port-test (spec row renumbered to 10.48) |
| 07:23 | `d5d1daa6` | Spec 10.48: a download has no margin (4.7.5 O4 (a), replacing the 2 km margin) |
| 07:33 | `f007a4af` (merge) | Merge origin/main into merge/fix-bridge-port-test (spec row renumbered to 10.49) |
| 07:34 | `b676b202` | block_feed test: rustfmt |
| 07:36 | `47e912b7` | Fix spec rows after merging origin/main (10.48 kept, ours 10.49) |
| 07:42 | `34a19392` | E3 part 2: the desktop's drawn world rebases at a zone seam without a change in the picture |
| 07:43 | `27fe6a48` | ride.edges: starts 120 m before an edge, and the nearest junctions with an exit leading out (spec 4.7.5 E5 pictures) |
| 07:49 | `c55367f4` | ocw-assets: the generators' inverse trigonometry through f64, the same on every machine – CI's stale hair-boxer-braids.glb |
| 08:00 | `a6b91845` | cargo fmt |
| 08:01 | `c8185511` | where-to-ride-shots: the scratch site's unsigned root opened with --allow-unsigned; OCW_SHOT_ONLY |
| 08:20 | `bf9b1495` | GPX report: both ends outside the built world in one line (the menu page's height) |
| 08:20 | `6972fb81` (merge) | Merge origin/main into one-world-e5 (E5 row renumbered to 10.50) |
| 08:23 | `2021ef2d` (merge) | Merge origin/one-world-e2 (spec row renumbered to 10.50) |
| 08:23 | `93749940` | web ui: redundant closure |
| 08:28 | `9c407de7` | E5: the dimmed exit easier to see; ride.edges lists junctions whose exit leading out is ahead |
| 08:34 | `ed905fbe` | Change world globe: roads of every built world – the name index's roads by zoom, and below 5 km the graph blocks under the view through the stream cache (spec 10.44, 3.2.1) |
| 08:35 | `f53af826` (merge) | Merge remote-tracking branch 'origin/main' into globe-roads-anywhere |
| 08:56 | `94073d80` | Grass between a track's ruts follows the track over junction surfaces; fades where roads meet (spec 10.50) |
| 08:56 | `74136674` | E3 part 2: cargo fmt |
| 09:14 | `b47e9dbd` | E4 tests: the edge's bike field once (main set it too) |
| 09:14 | `3ba19810` (merge) | Merge origin/main (10.50 E2 part 1) into one-world-e6 (E6's row renumbered to 10.51) |
| 09:16 | `80eab850` | where-to-ride-shots: the scratch root signed with the preview test key, so the ride from a place opens it |
| 09:41 | `83a7d813` | ride.edges: junction starts on roads that arrive forwards, 110 m before |
| 09:59 | `26736ea8` | Warm checkouts stay small: no incremental builds, a sweep after each check, an 80 GB cap |
| 10:12 | `15bfa22d` (merge) | Merge origin/main into one-world-e5 (E5 row renumbered to 10.51) |
| 10:36 | `27b5f732` | One world E2 part 2: the desktop's lean ride by 8 km blocks, the server opened at its start, "too far" notice, dropped blocks' places leave the base (spec 4.7.5, v10.51) |
| 10:42 | `48a759ec` (merge) | Merge origin/one-world-e3-part2 (spec row renumbered to 10.51) |
| 10:51 | `08abeaeb` (merge) | Merge origin/globe-roads-anywhere (spec row renumbered to 10.51) |
| 10:52 | `1c44b4ad` | Wild mode leaves the road on a route ride: out of the 60 m band into the terrain as in a free ride, off the route until riding back onto it, J or autodrive (spec 10.51, 5.2.1, 2.2.1) |
| 11:02 | `a8b1ad78` | where-to-ride-shots: longer riding shots (the timed commands come later than the wall clock) |
| 11:03 | `fbe92ceb` | ocw-render: the shader import test reads the patched bevy_render from vendor/ – CI had no registry copy of it |
| 12:29 | `ed7b5331` (merge) | Merge origin/warm-checkout-trim |
| 12:29 | `07d0cdb4` (merge) | Merge origin/wild-route-offroad-2 |
| 12:34 | `58eec527` | Desktop ride setup: keep the network when the ride is not lean (spec 4.7.5 E2 part 2) |
| 12:34 | `4984ce40` (merge) | Merge origin/main (spec row renumbered to 10.52) |
| 12:40 | `0624f9a9` (merge) | Merge origin/one-world-e6 (spec row renumbered to 10.52) |
| 12:40 | `fa241a50` | Spec: E-table note v10.52 |
| 12:44 | `90122bcc` | Spec 4.7.5 E5: the pictures |
| 12:44 | `0e7d3994` (merge) | Merge origin/main into one-world-e5 (E5 row renumbered to 10.52) |
| 12:49 | `f96423af` | Wear on places follows each member's centre line too (spec 10.50) |
| 12:51 | `2991f428` (merge) | Merge origin/main into merge/globe-roads-anywhere (spec row renumbered to 10.52) |
| 13:03 | `ce7425a8` (merge) | Merge origin/ci-braids-fix |
| 13:04 | `8feee133` | E1 Q3 (b): the road heights are solved on the uncut graph and cut at the 8 km lines afterwards |
| 13:04 | `af57eaa0` (merge) | Merge origin/main into one-world-e1-q3 |
| 13:15 | `e745d2f9` (merge) | Merge origin/main into merge/warm-checkout-trim (spec row renumbered to 10.52) |
| 13:28 | `e3b2fe6c` (merge) | Merge origin/one-world-e2-part2 (spec row renumbered to 10.52) |
| 13:32 | `39d640a4` (merge) | Merge origin/main into merge/warm-checkout-trim (spec row renumbered to 10.53) |
| 13:33 | `786b62a1` (merge) | Merge origin/main (spec row renumbered to 10.53) |
| 13:39 | `463f3f8d` (merge) | Merge origin/one-world-e5 (spec row renumbered to 10.53) |
| 13:48 | `f86f0510` | Spec 10.52: E1 Q3 (b) built – roads solved uncut, cut at the 8 km lines after the solve; bf-proof measurements |
| 13:56 | `9d967c53` (merge) | Merge origin/fix-track-grass-curve (spec row renumbered to 10.53) |
| 14:04 | `53c8b57e` (merge) | Merge origin/one-world-e1-q3 (spec row renumbered to 10.53) |
| 14:31 | `3cf4f2b7` | E5 Q4 decided (c): the host is asked (spec 10.54) |
| 14:41 | `ff5ff87d` | Merge checks: both test halves on one Linux machine (the least busy), the Mac's parts never wait (spec 10.53, 11.2) |
| 14:42 | `5854b063` | test_check_trace: nightly plan order |
| 15:34 | `68c0c054` (merge) | Merge origin/main (spec row renumbered to 10.53; E2 part 2 lean step after E3's drawn-frame rebase) |
| 15:57 | `5f70786f` (merge) | Merge origin/main (spec row renumbered to 10.54) |
| 16:02 | `6d564d4c` | Far terrain: no one-frame gap at a far swap; rebuilding only changed far tiles planned for later (spec 10.53, 4.7.4) |
| 16:21 | `50584e3e` (merge) | Merge origin/main into merge/globe-roads-anywhere (spec row renumbered to 10.54) |
| 16:22 | `d366c1ac` | Cleanup on merge removes the whole checkout after its test-output/ is copied to deb (decision 2026-12-18) |
| 16:33 | `3cdf71ab` (merge) | Merge origin/fix-far-terrain-gap (spec row renumbered to 10.54) |
| 16:33 | `cdfaf14e` | Spec: far-swap bullet version 10.54 |
| 16:56 | `e4d2f0a1` (merge) | Merge origin/main into merge/ci-braids-fix |
| 16:57 | `ca118a8f` | CLAUDE.md: agents wait on the harness's background task or a PID, never on a process name (no pgrep -f / pkill -f waits) |
| 17:14 | `3059e162` | Fixed: see-through holes in road walls and verges (wall/verge triangles no longer mix vertex codes, so the dead-end fade cannot cut them) |
| 17:15 | `774d1dd6` (merge) | Merge origin/main (spec rows renumbered to 10.54 / 10.55) |
| 17:15 | `daba1a4f` (merge) | Merge remote-tracking branch 'origin/gc-merged-checkouts' into merge/gc-merged-checkouts |
| 17:16 | `b4b71ded` | Spec 10.54: fixed see-through holes in road walls and verges (4.8.3 Road edge into the terrain) |
| 17:19 | `57246626` | Four open questions renumbered: their ids were used twice (2.7 Q4/Q5, Phase 4 Q42, Phase 15 Q12) |
| 17:26 | `fb3624c2` (merge) | Merge origin/main (spec row renumbered to 10.56) |
| 17:29 | `40e5b884` (merge) | Merge origin/main (spec row renumbered to 10.56) |
| 17:35 | `955976ad` (merge) | Merge origin/main (spec row renumbered to 10.56) |
| 17:46 | `befe8fb9` | ocw-render: the strip test counts the skirt's wall-coded row |
| 17:51 | `56770b04` (merge) | Merge origin/main (spec row renumbered to 10.56) |
| 18:10 | `02610965` (merge) | Merge branch 'merge/ci-braids-fix' into merge/batch-2026-12-18 |
| 18:11 | `17f4ea4a` (merge) | Batch merge: one-world-e1-q3 (spec row 10.57) |
| 18:11 | `f52c7ce4` (merge) | Batch merge: globe-roads-anywhere (spec row 10.58) |
| 18:12 | `79920001` (merge) | Batch merge: one-world-e2-part2 (spec row 10.59) |
| 18:13 | `8b3e0c12` (merge) | Batch merge: one-world-e6 (spec row 10.60); RoomSpec.start is one field for E2 part 2 and E6 |
| 18:13 | `b215a865` (merge) | Batch merge: one-world-e5 (spec rows 10.61, 10.62); its GPX question is 4.7.5 Q5 (Q4 is the featured place of E6) |
| 18:13 | `297ef95b` (merge) | Batch merge: fix-track-grass-curve (spec row 10.63) |
| 18:14 | `b7f37649` (merge) | Batch merge: fix-far-terrain-gap (spec row 10.64) |
| 18:14 | `76966774` | Spec: Appendix C regenerated after the batch merge |
| 18:38 | `bbc95391` | Network bots ride road-network worlds: ocw-bot joins free-ride servers on streamed worlds, so the spike test runs with real network clients (decision 2026-12-18) |
| 19:03 | `251f219b` | ocw-bot: road-network verdict compares the world (the server names no route), reads --report JSON files, creates the report's folder; the first 40-bot run in the spec |
| 19:15 | `351da085` | Ground grid: 5 m instead of 10 m in every streamed world (decision 2026-12-18) |
| 19:18 | `c845c201` | Dashboard: merge slot per machine (busy branch, waiting merge checks in order), v1.24.0 |
| 19:25 | `11804fc7` (merge) | Merge fix-side-dress-holes: see-through holes in road walls and verges (spec row 10.65) |
| 20:19 | `e50d6ae0` (merge) | Batch merge: bot-road-network (spec row 10.65) |
| 20:34 | `ac1e001a` (merge) | Merge remote-tracking branch 'origin/main' into merge/dashboard-merge-slot |
| 20:38 | `f5bf1a82` (merge) | Merge terrain-grid-5m: ground grid 5 m in every streamed world (spec row 10.66; was 10.55) |
| 21:02 | `12f2d66e` (merge) | Merge origin/main into merge/bot-road-network |
| 21:42 | `fbba98ad` (merge) | Merge origin/main into merge/terrain-grid-5m |
| 21:59 | `00a9e466` (merge) | Merge origin/main into merge/bot-road-network |
| 22:15 | `38f3e60f` (merge) | Merge origin/main into merge/terrain-grid-5m (spec row 10.67) |
| 22:18 | `7605ed0f` | The game server follows the newest world version: new rooms open on it, running rooms switch live (decision 2026-12-18; spec 10.67, stage 1) |
| 22:19 | `f6fb0b65` | World builds publish piece by piece: the far view first, then each finished piece to the test server (spec 10.67) |
| 23:23 | `eebccdf6` (merge) | Merge two-pass-publish-pieces: world builds publish piece by piece (spec row 10.68) |
| 23:31 | `f69b7887` (merge) | Merge origin/main into merge/terrain-grid-5m (spec row 10.68) |
| 23:55 | `7f05b753` (merge) | Merge origin/main into merge/terrain-grid-5m (spec row 10.69) |

## Builds and build servers

616 build/test runs on the build machines, 287.2 h in total, 91 failed; 1434 server samples; cargo compiled 147482 crates in 92.7 h, 85.8 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 2 | 3.6 | 3.5 | 292 | 0.0 | 1 | 97% |
| leela | 269 | 92.7 | 28.8 | 53804 | 14.4 | 50 | 100% |
| macos | 113 | 23.5 | 12.5 | 27454 | 5.6 | 20 | 97% |
| marge | 232 | 167.5 | 47.9 | 65932 | 65.8 | 20 | 100% |

Failed runs:

- 01:20 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/012059-leela-3290480.log`)
- 01:22 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/012232-leela-3305037.log`)
- 01:22 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/012232-macos-3305035.log`)
- 01:22 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/012232-marge-3305038.log`)
- 01:20 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/012059-marge-3290481.log`)
- 02:21 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/022155-leela-3520127.log`)
- 02:21 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/022155-marge-3520128.log`)
- 02:21 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/022155-macos-3520125.log`)
- 01:36 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/013646-marge-3396540.log`)
- 02:38 marge: `make web-preview && make web-preview-xr && make workshop-web-preview && make web` (exit 2, log `build-log/023851-marge-3548359.log`)
- 04:08 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/040819-leela-3758453.log`)
- 04:08 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/040819-marge-3758452.log`)
- 04:10 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/041012-leela-3769663.log`)
- 04:26 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/042635-leela-3800246.log`)
- 04:13 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/041324-leela-3777361.log`)
- 04:33 leela: `df -h . | tail -1; cargo test -p ocw-world --lib grid:: 2>&1 | grep -E "test res` (exit 1, log `build-log/043341-leela-3865262.log`)
- 04:19 marge: `set -e; bad=$(grep -rlI '^version https://git-lfs' ./artwork/3dmodels | head -5)` (exit 101, log `build-log/041925-marge-3787893.log`)
- 04:10 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/041014-leela-3770198.log`)
- 04:10 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/041014-marge-3770199.log`)
- 04:40 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/044016-leela-3875597.log`)
- 04:55 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/045553-leela-3898234.log`)
- 05:06 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/050647-leela-3914239.log`)
- 05:38 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/053806-leela-4017910.log`)
- 04:34 marge: `set -e . ~/.cargo/env export OCW_AUDIO=off cargo build -q --release -p ocw-deskt` (exit 101, log `build-log/043411-marge-3866279.log`)
- 06:03 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/060325-leela-4055579.log`)
- 04:26 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/042635-marge-3800247.log`)
- 05:52 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/055239-leela-4039977.log`)
- 06:17 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/061703-leela-4132819.log`)
- 06:48 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/064855-leela-4190901.log`)
- 06:53 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/065340-leela-7415.log`)
- 07:01 leela: `cargo check -p ocw-desktop --tests && cargo check -p ocw-web --target wasm32-unk` (exit 101, log `build-log/070107-leela-19676.log`)
- 06:52 marge: `set -e . ~/.cargo/env export OCW_AUDIO=off cargo build -q --release -p ocw-deskt` (exit 1, log `build-log/065239-marge-5348.log`)
- 07:01 macos: `cargo fmt --all && cargo test -p ocw-world --lib -- a_blocks_road_graph_reads_al` (exit 1, log `build-log/070102-macos-19457.log`)
- 07:14 leela: `cargo check -p ocw-desktop --tests && cargo check -p ocw-web --target wasm32-unk` (exit 101, log `build-log/071459-leela-44976.log`)
- 07:33 leela: `cargo test -p ocw-client --lib globe::roads && cargo test -p ocw-ui --lib globe_` (exit 101, log `build-log/073300-leela-144081.log`)
- 07:44 leela: `cargo clippy -p ocw-world -p ocw-worldstore -p ocw-client -p ocw-ui -p ocw-deskt` (exit 101, log `build-log/074410-leela-176746.log`)
- 07:00 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/070035-macos-18630.log`)
- 07:46 leela: `cargo clippy -p ocw-world -p ocw-worldstore -p ocw-client -p ocw-ui -p ocw-deskt` (exit 101, log `build-log/074630-leela-181222.log`)
- 07:34 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/073444-leela-147403.log`)
- 07:42 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/074249-leela-174382.log`)
- 07:49 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/074923-leela-244102.log`)
- 07:50 leela: `cargo test -q -p ocw-worldgen --lib -- road_blocks 2>&1 | tail -30` (exit 1, log `build-log/075032-leela-248347.log`)
- 07:51 leela: `cargo test -p ocw-ui --lib globe_` (exit 1, log `build-log/075129-leela-250107.log`)
- 08:01 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/080137-leela-267553.log`)
- 08:05 leela: `OCW_AUDIO=off scripts/render-scenes.sh --scenes scripts/wild-route-offroad-scene` (exit 1, log `build-log/080551-leela-276664.log`)
- 08:05 leela: `OCW_AUDIO=off scripts/render-scenes.sh --scenes scripts/wild-route-offroad-scene` (exit 1, log `build-log/080551-leela-276687.log`)
- 07:00 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/070035-marge-18631.log`)
- 08:03 macos: `cargo fmt --all --check && cargo test -p ocw-world -p ocw-sim -p ocw-client 2>&1` (exit 1, log `build-log/080337-macos-273122.log`)
- 07:42 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/074249-marge-174381.log`)
- 08:01 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/080137-marge-267554.log`)
- 07:52 marge: `OCW_SHOTS_OUT=test-output/track-grass/before scripts/grid-world-shots.sh ocw-two` (exit 1, log `build-log/075231-marge-252354.log`)
- 09:17 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/091726-macos-510121.log`)
- 09:14 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/091433-macos-448942.log`)
- 09:28 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/092843-macos-526891.log`)
- 09:35 macos: `cargo fmt --all -- --check 2>&1 | head -40; cargo clippy -q -p ocw-worldgen -p w` (exit 255, log `build-log/093550-macos-537942.log`)
- 09:30 macos: `cargo test -p ocw-worldstore lean_ride && cargo test -p ocw-world && cargo test ` (exit 101, log `build-log/093033-macos-529829.log`)
- 09:59 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/095930-macos-601933.log`)
- 10:12 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/101240-macos-678423.log`)
- 09:30 leela: `cargo test -p ocw-desktop a_long_lean_ride` (exit 101, log `build-log/093036-leela-530041.log`)
- 09:55 leela: `cargo test -p ocw-server --test block_feed && cargo test -p ocw-server rooms && ` (exit 101, log `build-log/095527-leela-568963.log`)
- 10:37 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/103702-leela-712671.log`)
- 10:37 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/103702-macos-712669.log`)
- 10:51 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/105119-macos-739838.log`)
- 10:42 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/104248-macos-724563.log`)
- 09:35 marge: `scripts/two-pass/road-rebuild-test.sh scripts/two-pass/bf-proof.conf bf-proof-e1` (exit 2, log `build-log/093533-marge-537274.log`)
- 12:24 leela: `cargo test -p ocw-desktop -- ride::tests::hosts_a_ride_on_a_streamed_grid_world ` (exit 101, log `build-log/122443-leela-992487.log`)
- 12:36 macos: `cargo fmt --all --check && cargo clippy -p ocw-worldgen -p world-builder --all-t` (exit 1, log `build-log/123628-macos-1019947.log`)
- 11:26 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/112613-leela-847298.log`)
- 12:50 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/125011-leela-1044751.log`)
- 13:03 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/130350-leela-1069026.log`)
- 14:40 leela: `set -e; D=~/src/OCW/data/pilot; O=~/ocw-bank-investigation; mkdir -p $O; cargo b` (exit 101, log `build-log/144053-leela-1340522.log`)
- 14:47 leela: `D=~/src/OCW/data/pilot; O=~/ocw-bank-investigation; target/release/world-builder` (exit 101, log `build-log/144734-leela-1356998.log`)
- 14:42 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/144225-macos-1349754.log`)
- 14:47 leela: `set -e; cargo build -q --release -p world-builder --bins --example bank-probe; T` (exit 101, log `build-log/144755-leela-1357565.log`)
- 15:57 leela: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/155745-leela-1526728.log`)
- 18:15 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/181536-leela-1998191.log`)
- 19:03 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/190316-leela-2082335.log`)
- 19:18 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/191856-leela-2163632.log`)
- 20:23 macos: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/202333-macos-2603514.log`)
- 20:57 leela: `cargo clippy --workspace --all-targets --features ocw-desktop/voice -- -D warnin` (exit 101, log `build-log/205704-leela-2644502.log`)
- 22:00 marge: `set -e; T=$(cargo metadata --format-version 1 --no-deps | python3 -c "import jso` (exit 1, log `build-log/220050-marge-2772548.log`)
- 21:32 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/213247-macos-2742184.log`)
- 21:32 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/213247-leela-2742185.log`)
- 22:13 marge: `cargo clippy -p ocw-server --all-targets -- -D warnings && cargo test -p ocw-ser` (exit 101, log `build-log/221353-marge-2793326.log`)
- 22:17 marge: `cargo test -p ocw-server --lib -- latest rooms_open_on_the_newest` (exit 101, log `build-log/221759-marge-2816462.log`)
- 20:04 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/200418-Win11Builder-2521453.log`)
- 22:14 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/221451-marge-2795004.log`)
- 23:23 macos: `ocw_rc=0; { command -v python3 >/dev/null 2>&1 && python3 scripts/sweep_target.p` (exit 1, log `build-log/232354-macos-3027905.log`)
- 23:19 leela: `python3 scripts/diag-wasm-sections.py target/web/ocw_web_webgl2_bg.wasm target/w` (exit 126, log `build-log/231909-leela-3019139.log`)
- 23:50 leela: `if command -v clang++-21 >/dev/null 2>&1; then CC=clang-21 CXX=clang++-21 cargo ` (exit 1, log `build-log/235035-leela-3128575.log`)
- 22:42 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/224227-leela-2892504.log`)

Longest runs:

- 215 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`
- 210 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`
- 204 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then `
- 203 min on marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`
- 187 min on Win11Builder: `cargo test --workspace`

## Token usage

1.15 B tokens in 6,427 model messages (output 3.5 M, cache reads 1.09 B, cache writes 61.1 M, uncached input 14 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Worlds & terrain | 485.1 M | 1.4 M | 2,666 |
| Other | 420.6 M | 1.3 M | 2,418 |
| Build, release & infra | 78.0 M | 201 k | 435 |
| Multiplayer & server | 65.3 M | 173 k | 320 |
| UI & menus | 48.5 M | 139 k | 240 |
| Riders & bikes | 19.6 M | 95 k | 136 |
| Planning & spec | 17.3 M | 63 k | 124 |
| Sky, time & weather | 12.9 M | 86 k | 70 |
| Materials & look | 4.6 M | 15 k | 18 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: One world E5: coverage edge | Worlds & terrain | 76.8 M | 173 k |
| agent: Investigate embankment holes on road | Other | 76.1 M | 241 k |
| agent: One world E6: Where to ride | Worlds & terrain | 70.1 M | 174 k |
| agent: One world E3 part 2: renderer rebase | Worlds & terrain | 49.3 M | 174 k |
| agent: One world E2 part 2 | Worlds & terrain | 48.5 M | 142 k |
| agent: E6 part 2: one world in the menu | UI & menus | 45.8 M | 127 k |
| agent: One world E4: name index | Worlds & terrain | 37.7 M | 120 k |
| agent: 5 m terrain grid | Worlds & terrain | 36.7 M | 86 k |
| agent: One world E3: zone seam | Worlds & terrain | 36.4 M | 113 k |
| agent: E1 Q3 (b): solve across block lines | Other | 35.8 M | 152 k |
| agent: ocw-bot rides road-network worlds | Multiplayer & server | 35.4 M | 96 k |
| agent: Fix straight grass strip in curves | Other | 33.9 M | 98 k |
| coordination: yes | Other | 33.5 M | 63 k |
| agent: One world E2: block feed | Worlds & terrain | 32.1 M | 122 k |
| agent: Globe: draw roads of any world | Worlds & terrain | 30.9 M | 91 k |
| agent: Slope profile and clipping fixes | Other | 29.6 M | 107 k |
| coordination: p1:a, p2: c, set the mac prio back to normal, p3: a, p4: yes | Build, release & infra | 24.0 M | 54 k |
| agent: E5 follow-up: GPX gap asks host | Other | 23.7 M | 79 k |
| agent: E1 part 2: OCWBLK03 + first build | Build, release & infra | 22.2 M | 41 k |
| agent: Fix iOS ride memory crash | Other | 18.4 M | 50 k |
| agent: Fix see-through holes in road side dress | Other | 17.1 M | 53 k |
| agent: Rebase wild-route-offroad onto main | Worlds & terrain | 14.8 M | 34 k |
| agent: Test skipping stage 2: trace + nightly | Sky, time & weather | 12.9 M | 86 k |
| agent: Test skipping stage 1: fingerprints | Other | 12.8 M | 85 k |
| agent: Server follows newest world, stage 1 | Multiplayer & server | 12.6 M | 51 k |
| agent: Investigate plant flashing on lean ride | Planning & spec | 11.1 M | 45 k |
| coordination: here a log on ios trying to join the bot load test [pasted page log left out] | Multiplayer & server | 10.0 M | 10 k |
| agent: Fix GitHub CI hair model failure | Riders & bikes | 9.9 M | 31 k |
| agent: Other riders' memory on iOS | Riders & bikes | 9.8 M | 64 k |
| coordination: just checking src/VRMED would not be remove, was not found to be removed in your… | Other | 9.1 M | 12 k |
| coordination: it did crash after a while [pasted page log left out] | Other | 7.9 M | 11 k |
| agent: Batch merge of nine branches | Other | 7.7 M | 28 k |
| coordination: Can you check that on Mac runs the virtual desktop streamer app as well as the M… | Build, release & infra | 7.4 M | 18 k |
| agent: Analyse workshop memory on iOS | Other | 7.3 M | 32 k |
| agent: Fix far terrain one-frame gap | Worlds & terrain | 7.3 M | 34 k |
| agent: Paths, bridleways, footways rideable | Other | 7.2 M | 14 k |
| coordination: whats running? | Other | 6.3 M | 12 k |
| agent: Build driver: publish piece by piece | Build, release & infra | 5.3 M | 47 k |
| agent: Day video 2026-12-17 | Other | 5.2 M | 16 k |
| agent: Merge one-world-e3 | Worlds & terrain | 4.7 M | 16 k |

## CO2 footprint (estimate)

**≈ 32 kg CO2e (5.8–174)** – about as much as an astronaut breathing for 30 days. 83 kWh (22–387). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 76 | 29 | 4.6–170 |
| Build machines and coordinator | 6.7 | 2.3 | 1.2–4.4 |
| **Total** | 83 | 32 | 5.8–174 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 3.6 busy | 0.46 | 0.16 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 21.8 busy | 1.6 | 0.56 |
| macos | 14.0 busy | 0.42 | 0.14 |
| marge | 23.8 busy | 3.6 | 1.2 |

| Feature | kg CO2e (model work) |
|---|---|
| Worlds & terrain | 13 (2.1–72) |
| Other | 11 (1.7–62) |
| Build, release & infra | 1.8 (0.24–11) |
| Multiplayer & server | 1.4 (0.19–8.9) |
| UI & menus | 1.2 (0.19–7.0) |
| Riders & bikes | 0.55 (0.097–3.0) |
| Sky, time & weather | 0.40 (0.076–2.1) |
| Planning & spec | 0.39 (0.054–2.4) |
| Materials & look | 0.15 (0.030–0.78) |

## Prompts

99 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:27 | what ruleset should i put on github to protect the branch? what are you suggesting and could you do those changes for me? |
| 00:36 | yes |
| 00:39 | do the E2-E7 steps have to run sequentially? |
| 00:40 | yes, like you are saying, all steps |
| 01:00 | could we run more efficiently if we do not run the entire testsuite everytime? do planning for a more sophisticated way but wheee we also do |
| 01:07 | p1:a, p2: c, set the mac prio back to normal, p3: a, p4: yes |
| 06:51 | planning: get rid of the concept of multiple worlds. there is only one world. so for downloadinf we need that regions, but could also just s |
| 06:54 | whats E1 Q3 |
| 07:03 | E1 Q2? |
| 07:08 | E1 Q2: a, E1 Q3:b |
| 07:10 | q1: b,q2: a, q3: a,q4: b, q5: as proposed |
| 07:13 | review e6 and check if it still fits to whatbwe have planned now? |
| 07:19 | write the one-world decisions into the spec and queue the follow-up stage after E6. For 4.7.5 Q4, yes the Black Forest's featured place be B |
| 07:21 | about •	O4 adds a 2 km margin around downloads : does that make sense ifnwe have 8km blocks? |
| 07:23 | yes, a |
| 07:28 | 1. whats with the merged but not pushed branches i see in the desktop? 2. whats with the buildtasls running for more then 10h? |
| 07:32 | yes |
| 07:38 | do we force today a junction to be entirely on the same height? |
| 07:47 | no, its fine, i was just wondering |
| 07:51 | go through the 19 old unmerged branches and give me a one-line verdict on each: abandon, or still worth merging |
| 07:53 | remove the ones you propose to abandon |
| 07:54 | about the wild route- can u create a diff to main and figure out what its about? |
| 07:58 | compare to main, see whats missing |
| 08:01 | yes |
| 09:33 | would the building be faster if only one built per machine at the time? is cache eviction a problem? |
| 09:36 | leela has sccache now, increase cache size on margwe to 80gb, whats the size on leelas? |
| 09:42 | set leela to 40GB. plan for a restart by holding all queued builds from starting until we've restarted the cache on both leela and marge |
| 09:46 | i see 638G used on leela in the ~ dir. check what of that is still used and what could be removed. |
| 09:48 | yes, start the hold and restart. give me updates here |
| 09:51 | how to avoid piling old stuff in the merge checkout? |
| 09:54 | yes |
| 09:58 | just checking src/VRMED would not be remove, was not found to be removed in your check above? |
| 11:48 | yes delete those files on leela. do the hold and cache update restart on marge |
| 11:53 | are the cleanups and changes to the merge folders (no incremental builds eg, sweep, etc.) now in general place? |
| 11:54 | yes, and increase leelas cache to 80gb if there is enough diskspace available |
| 12:05 | keep leela at 40 for now |
| 12:05 | would the compiler cache help on windows? |
| 12:09 | what about mac? |
| 12:11 | yes |
| 12:16 | Can you check that on Mac runs the virtual desktop streamer app as well as the Meta virtual desktop app? They should all run as user Claude. |
| 13:17 | which tasks are running? |
| 13:21 | how long will e1 q3 take? whats the status? |
| 13:23 | yes |
| 14:28 | @"~/.claude/uploads/37d73bc5-711b-40d6-b58f-f92330e9a95a/f6d457fa-li-lean-ride.mp4" i noticed some errorneous flashing of the plants in the  |
| 14:31 | 4.7.5 Q4: (c) |
| 14:32 | whats running? |
| 14:37 | merges do only have to check on either leela or marge, not both. is this how its implemented as of today? |
| 14:38 | would that speedup things? |
| 14:40 | yes |
| 15:49 | flash fix: build 1 one, planning and recording of option 3 for later |
| 15:54 | but how do you explain the holes in the drawing? i can see the wall and the slope, bit there are holes inbetetween where one can look throug |
| 16:11 | the forest server seems to be back online: https://image.discomap.eea.europa.eu/arcgis/rest/services# can you check and download the data we |
| 16:12 | would it make sense to delete a checkpit that got merged? we would have ro copy the artwork, but then? |
| 16:14 | yes |
| 16:54 | what are the 11 sleeping wait loops for? |
| 16:57 | yes, stop those 11 waiters. make sure that in the future, agents wait for the harness own backround tasks or the merge checks process id, as |
| 17:02 | elaborate 1-3 |
| 17:03 | the bikes shadow is clearly visible in the photo. and it should never start over again completely in the meadows. |
| 17:08 | can we get better altitude information eg with 5m resolution? |
| 17:16 | you didnt get my point about the shadow - the long shadow from 16:02 should be cut in two, one part drawn on the road, the rest into the mea |
| 17:18 | Use the 5m grid |
| 17:25 | if we would push the track down - in what stap would that happen? it would only make sense to me to do it in the world build process |
| 17:27 | yes, check this: have the 5 m grid work also try a smaller margin under roads (0.1 m and 0.05 m against 0.3 m), measure how often the ground |
| 17:31 | The two fixes:  	•	(i) One continuous profile: every point gets the same shape. First a slope up to a maximum width, then a wall for whateve |
| 18:03 | whats running? |
| 18:07 | why are the merges so slow? |
| 18:09 | yes |
| 18:15 | continue all accidentally stopped jobs |
| 18:18 | the two fixes for the elevated road, The two fixes:  	•	(i) One continuous profile: every point gets the same shape. First a slope up to a m |
| 18:20 | what happend to the distributed network spike test with the real server and real clients? |
| 18:22 | yes |
| 19:03 | whats running? |
| 19:16 | is the merge slot shown in the build dashboard? |
| 19:17 | yes |
| 19:44 | whatsbthebstatusnof the batch merge? |
| 19:46 | status if the 5m grid? |
| 20:15 | whats running? |
| 21:00 | elaborate q2 and q3 |
| 21:05 | if we start building the blackforest map, could ypu upload every tile that is ready instantly? and could i see that with a latest build? |
| 21:07 | would that take longer? |
| 21:07 | and would i need a latest build 0.2.14 for that? |
| 21:11 | make a fresh desktop build and put it on marge and leela. |
| 21:13 | q1b, q2d, and make the bf build than as planned above: first the far view, then release piece by piece. keep me updated about what step/piec |
| 21:16 | do planning how the test server could automatically follow the newest version |
| 21:37 | q2c,q3a now,b later;q4a, |
| 21:39 | question regarding q1 c, lets say only one piece has changed of which only 1 tile would be needed for the actual ride. would then still the  |
| 22:06 | q1c |
| 22:07 | yes |
| 22:15 | the merge slot on marge is available, so you could move the waiting merge jobs from leela to marge |
| 22:16 | when is the new rule happening? |
| 22:19 | yes |
| 22:34 | the dressing room in browser crashes, can u chack if thats already the desicated version? so whats using so much memory? do deep analysis an |
| 22:40 | the ride in ios worked quite a while but rhen crashed, investigate and fix  [pasted page log left out] |
| 22:45 | change the link in the account page to open the dedicated version for dressing&workshop |
| 22:50 | after the crash, the ios ride seemed to have run fine:  [pasted page log left out] |
| 22:51 | it did crash after a while  [pasted page log left out] |
| 23:24 | why are the 5m merge tasks and others running for more then 2h and are shown as idle? |
| 23:24 | can we now start rebuilding the bf map one by one? |
| 23:32 | here a log on ios trying to join the bot load test  [pasted page log left out] |

## Features

35 spec versions added, 33 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 10.35 | World → Change world shows the globe beside the list | 00:34 `16ea7e6a` (merge) | ok at 01:10, 4 suites, 8 passed, 0 failed (commit) |
| 10.36 | Decided: 1 Q1 – names on the globe always come from the streamed map | 00:34 `16ea7e6a` (merge) | ok at 01:10, 4 suites, 8 passed, 0 failed (commit) |
| 10.37 | Sidewalks are off together with the kerbs | 00:34 `16ea7e6a` (merge) | ok at 01:10, 4 suites, 8 passed, 0 failed (commit) |
| 10.38 | Everything public is on the standard HTTPS port 443 | 02:21 `6e3d5206` (merge) | – |
| 10.39 | Paths, bridleways, footways and hiking paths are rideable roads, without "no bicycles" si… | 02:21 `6e3d5206` (merge) | – |
| 10.40 | Merge checks run only what changed, without losing test coverage | 03:57 `d4138336` (merge) | ok at 06:05, 1 suites, 0 passed, 1 failed (commit) |
| 10.41 | E1 built | 03:57 `d4138336` (merge) | ok at 06:05, 1 suites, 0 passed, 1 failed (commit) |
| 10.42 | The globe names places and streets from the streamed map | 05:38 `a386aef1` (merge) | – |
| 10.43 | E3 built | 05:38 `a386aef1` (merge) | – |
| 10.44 | A one-road rebuild keeps rebuilding every block that shares a junction surface with a cha… | 07:09 `e7659537` (merge) | – |
| 10.45 | The janitor also clears old scratch folders from the build machines' RAM-backed /tmp | 07:09 `e7659537` (merge) | – |
| 10.46 | Merge checks run only what changed, stage 2 | 07:09 `e7659537` (merge) | – |
| 10.47 | Only one world | 07:19 `616eb5d9` | – |
| 10.48 | A download has no margin | 07:36 `47e912b7` | – |
| 10.49 | Test fix | 07:33 `f007a4af` (merge) | – |
| 10.50 | E2 built | 08:23 `2021ef2d` (merge) | – |
| 10.51 | Wild mode leaves the road on a route ride | 12:34 `4984ce40` (merge) | – |
| 10.52 | E3 built | 12:34 `4984ce40` (merge) | – |
| 10.53 | Warm checkouts stay small | 17:51 `56770b04` (merge) | – |
| 10.54 | A merged branch's checkout is removed whole on every build machine, after its test pictur… | 17:51 `56770b04` (merge) | – |
| 10.55 | Four open questions renumbered | 17:51 `56770b04` (merge) | – |
| 10.56 | Merge checks | 17:51 `56770b04` (merge) | – |
| 10.57 | E1 Q3 built | 18:11 `17f4ea4a` (merge) | – |
| 10.58 | The Change world globe draws the roads of every built world | 18:11 `f52c7ce4` (merge) | – |
| 10.59 | E2 built | 18:12 `79920001` (merge) | – |
| 10.60 | World → Where to ride | 18:13 `8b3e0c12` (merge) | – |
| 10.61 | E5 built | 18:13 `b215a865` (merge) | – |
| 10.62 | GPX that leaves the built world and comes back | 18:13 `b215a865` (merge) | – |
| 10.63 | The grass between a track's wheel ruts follows the track's centre line over junction surf… | 18:13 `297ef95b` (merge) | – |
| 10.64 | Far terrain | 18:14 `b7f37649` (merge) | – |
| 10.65 | Fixed: see-through holes in road walls and verges | 19:25 `11804fc7` (merge) | – |
| 10.66 | Network bots ride road-network worlds | 22:15 `38f3e60f` (merge) | ok at 22:18, 1 suites, 2 passed, 0 failed (commit) |
| 10.67 | The game server follows the newest world version | 23:31 `f69b7887` (merge) | ok at 23:47, 1 suites, 0 passed, 0 failed (commit) |
| 10.68 | World builds publish piece by piece | 23:55 `7f05b753` (merge) | – |
| 10.69 | Ground grid | 23:55 `7f05b753` (merge) | – |

## Agent jobs

75 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| globe-ride-from-here | ace8dea7 | 00:21 | 00:21 | merged |  |  |
| day-video-2026-12-17 | a6064101 | 00:21 | 01:33 | reported |  |  |
| port-443 | a6411f8e | 00:34 | 00:34 | reported |  |  |
| one-world-e3 | af8bc9ee | 00:41 | 04:07 | reported |  |  |
| one-world-e4-names | a224bdfc | 00:41 | 03:34 | reported |  |  |
| sidewalks-off | a6af7976 | 00:52 | 00:52 | merged |  |  |
| check-fingerprints | a7945b06 | 01:08 | 03:24 | reported |  |  |
| janitor-tmp | ac04958f | 01:08 | 01:08 | reported |  |  |
| janitor-tmp | a654e56a | 01:08 | 13:33 | abandoned |  |  |
| port-443 | a48241d6 | 01:17 | 01:57 | merged |  |  |
| paths-rideable | a0820db3 | 01:19 | 01:19 | reported |  |  |
| paths-rideable | ae112c9d | 01:20 | 02:38 | merged |  |  |
| one-world-e1-part2 | ad4f6403 | 03:23 | 03:23 | reported |  |  |
| one-world-e1-part2 | a40b699d | 03:24 | 04:09 | merged |  |  |
| check-fingerprints | ab2c0cdf | 03:24 | 03:35 | merged |  |  |
| one-world-e6 | a428f67f | 03:35 | 12:40 | reported |  |  |
| check-fingerprints-2 | af376aff | 03:36 | 07:16 | merged |  |  |
| one-world-e3 | aa59d260 | 04:07 | 06:18 | merged |  |  |
| one-world-e4-names | aa7dd5d9 | 04:08 | 05:37 | merged |  |  |
| one-world-e5 | aeb14b68 | 04:08 | 13:38 | reported |  |  |
| one-world-e2 | a7dfbce9 | 04:09 | 08:57 | merged |  |  |
| Fix flaky bridge port test | a89fdddc | 05:37 | 07:38 | merged |  |  |
| One world E3 part 2 | acc8a703 | 06:18 | 10:42 | reported |  |  |
| Merge janitor-tmp + check-fingerprints-2 | a1bb27da | 06:48 | 07:16 | merged |  |  |
| Globe roads anywhere | acb2f23a | 06:51 | 10:50 | reported |  |  |
| E1 Q3 (b) solve across block lines | ac29248b | 07:08 | 14:03 | reported |  |  |
| Merge fix-bridge-port-test | ae9b82cc | 07:21 | 07:38 | merged |  |  |
| day-video-2026-12-16 | aad7258d | 07:29 | 07:29 | reported |  |  |
| fix GitHub CI braids model | pending | 07:30 | 07:30 | abandoned |  |  |
| room-wait-server | ad3dd03b | 07:30 | 07:30 | merged |  |  |
| Fix straight grass strip in curves | ab798e4b | 07:50 | 13:55 | reported |  |  |
| Wild mode off-road on route rides (rebase) | a6de2bab | 08:01 | 12:28 | reported |  |  |
| Merge one-world-e2 | a3704451 | 08:22 | 08:57 | merged |  |  |
| One world E2 part 2 | ad41ab11 | 08:57 | 13:27 | reported |  |  |
| Warm checkouts: no incremental, sweep, size cap | ad51a562 | 09:54 | 12:24 | reported |  |  |
| Merge one-world-e3-part2 | a373e4d2 | 10:42 | 13:32 | merged |  |  |
| Merge globe-roads-anywhere | a0c5cb07 | 10:50 | 18:10 | abandoned |  |  |
| Merge wild-route-offroad-2 | a2b894d7 | 12:29 | 12:30 | merged |  |  |
| Merge warm-checkout-trim | a2f0722d | 12:29 | 15:57 | merged |  |  |
| Merge one-world-e6 | a8ebd5d1 | 12:40 | 18:10 | abandoned |  |  |
| Fix GitHub CI | a807b1f1 | 13:03 | 13:03 | reported |  |  |
| Merge ci-braids-fix | aa35697e | 13:03 | 18:10 | abandoned |  |  |
| Merge one-world-e2-part2 | a93c15f3 | 13:27 | 18:10 | abandoned |  |  |
| Merge one-world-e5 | a7c3c018 | 13:38 | 18:10 | abandoned |  |  |
| Merge fix-track-grass-curve | af6a9f34 | 13:55 | 18:10 | abandoned |  |  |
| Merge one-world-e1-q3 | aebec0db | 14:03 | 18:10 | abandoned |  |  |
| Investigate embankment holes / on road | a00ea555 | 14:25 | 17:36 | reported |  |  |
| Investigate plant flashing | a67148ea | 14:28 | 15:08 | reported |  |  |
| Merge-check: one Linux machine, Mac never waits | a9e34848 | 14:40 | 15:39 | reported |  |  |
| Merge merge-check-one-linux | a85438c2 | 15:39 | 18:10 | abandoned |  |  |
| Fix far terrain one-frame gap | aec78f49 | 15:49 | 16:33 | reported |  |  |
| Delete whole merged checkouts | a65dff6b | 16:14 | 17:15 | reported |  |  |
| Merge fix-far-terrain-gap | a213d723 | 16:33 | 18:10 | abandoned |  |  |
| Fix see-through holes in side dress | a262e8bf | 17:10 | 19:25 | reported |  |  |
| Merge gc-merged-checkouts | a8435564 | 17:15 | 17:18 | merged |  |  |
| Fix duplicate spec question ids | ae5fed8e | 17:18 | 17:20 | merged |  |  |
| 5 m terrain grid | a3cb082a | 17:19 | 20:37 | reported |  |  |
| Batch merge of nine branches | ae16894e | 18:11 | 20:04 | merged |  |  |
| ocw-bot rides road-network worlds | a2015209 | 18:22 | 20:18 | reported |  |  |
| bot rides road networks | bot-road | 18:22 | 20:17 | reported |  |  |
| Dashboard: show the merge slot | a3ba581c | 19:17 | 19:43 | reported |  |  |
| Slope profile and clipping fixes | a9b3fa4a | 19:25 | 23:55 | reported |  |  |
| Merge fix-side-dress-holes | a38a4302 | 19:25 | 20:34 | merged |  |  |
| Merge dashboard-merge-slot | a1337e60 | 19:43 | 21:08 | merged |  |  |
| E6 part 2: one world in the menu | ac193f1d | 19:45 |  | started |  |  |
| E5 follow-up: GPX gap asks host | aada7546 | 19:45 |  | started |  |  |
| Merge bot-road-network | a5118c3f | 20:18 | 22:00 | merged |  |  |
| Merge terrain-grid-5m | ab079ab6 | 20:37 |  | started |  |  |
| Build driver: publish piece by piece | a3f407ce | 21:13 | 23:51 | merged |  |  |
| Server follows newest world, stage 1 | a89eafac | 22:07 | 23:24 | reported |  |  |
| Merge check takes first free slot | a192ad83 | 22:19 |  | started |  |  |
| Analyse workshop memory on iOS | a9d9ba72 | 22:34 |  | started |  |  |
| Fix iOS ride memory crash | a48c8e0a | 22:41 |  | started |  |  |
| Workshop app: return to account | a17e7cde | 22:46 |  | started |  |  |
| fix-other-riders-memory | ab681d88 | 23:33 |  | started |  |  |

## Incidents

243 collected (disk-full 10, janitor-delete 176, machine-offline 21, machine-online 20, runs-failed 1, unit-failed 15), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | disk-full | leela | disk home on leela at 95 % |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 97 % |
| 00:03 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 00:03 | janitor-delete | leela | janitor delete OCW-vr-wivrn-linux/target (32.6 GB) |
| 00:03 | janitor-delete | leela | janitor delete OCW-web-webgl2-stutter/target (31.8 GB) |
| 00:14 | janitor-delete | marge | janitor delete OCW-merge-studio-logo/ (0.0 GB) |
| 00:14 | janitor-delete | marge | janitor delete OCW-worktree-agent-a578ee7f03cf44cd7/ (0.0 GB) |
| 00:14 | janitor-delete | marge | janitor delete OCW-w2c3-before/target (5.8 GB) |
| 00:14 | janitor-delete | marge | janitor delete OCW-rooms-rooms/target (13.8 GB) |
| 00:23 | janitor-delete | macos | janitor delete OCW-worktree-agent-a23b6561445fdc057/target (1.8 GB) |
| 00:23 | janitor-delete | macos | janitor delete OCW-worktree-agent-a64cacd30a467fa11/ (0.0 GB) |
| 00:23 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9e3d32fd5cd0ca66/target (36.3 GB) |
| 00:52 | janitor-delete | marge | janitor delete OCW-sidewalks-off/target (33.2 GB) |
| 00:52 | janitor-delete | macos | janitor delete OCW-sidewalks-off/target (20.1 GB) |
| 00:52 | janitor-delete | leela | janitor delete OCW-sidewalks-off/target (23.5 GB) |
| 01:03 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 01:03 | janitor-delete | leela | janitor delete OCW-fix-web-pointer-firefox/target (12.5 GB) |
| 01:14 | janitor-delete | marge | janitor delete OCW-worktree-agent-ac04958fc75171336/target (36.3 GB) |
| 01:24 | machine-offline | macos | macos unreachable (no route to host) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-agent-vr-x1/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a01e442248925aa9a/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a18d20449774f2675/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a4e6bc385ccdf40f0/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a8a0d2c6eeb4556d9/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a95d14905b4271774/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-acf229e1ec2f3ec92/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ad17650ac131c55d2/ (0.0 GB) |
| 01:30 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ad1a26650524c097b/ (0.0 GB) |
| 01:39 | machine-online | macos | macos back online |
| 01:53 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 01:53 | janitor-delete | macos | janitor delete OCW-worktree-agent-ac04958fc75171336/target (10.1 GB) |
| 01:57 | janitor-delete | marge | janitor delete OCW-port-443/target (32.0 GB) |
| 01:57 | janitor-delete | leela | janitor delete OCW-port-443/target (25.9 GB) |
| 01:57 | janitor-delete | macos | janitor delete OCW-port-443/target (21.3 GB) |
| 02:03 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 02:03 | janitor-delete | leela | janitor delete OCW-worktree-agent-ac04958fc75171336/target (43.8 GB) |
| 02:15 | janitor-delete | marge | janitor delete OCW-merge-models-e3/ (0.0 GB) |
| 02:27 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 02:28 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-aa66d7f8e51beba78/ (0.0 GB) |
| 02:28 | machine-online | Win11Builder | Win11Builder back online |
| 02:38 | janitor-delete | marge | janitor delete OCW-paths-rideable/target (29.6 GB) |
| 02:38 | janitor-delete | leela | janitor delete OCW-paths-rideable/target (39.7 GB) |
| 02:38 | janitor-delete | macos | janitor delete OCW-paths-rideable/target (18.6 GB) |
| 03:03 | janitor-delete | leela | janitor alert  (0.0 GB) |
| 03:15 | janitor-delete | marge | janitor delete OCW-bf-two-pass-run/target (3.6 GB) |
| 03:15 | janitor-delete | marge | janitor delete OCW-f3before-female-f3-before/target (9.7 GB) |
| 03:15 | janitor-delete | marge | janitor delete OCW-host-before-master/target (8.6 GB) |
| 03:15 | janitor-delete | marge | janitor delete OCW-streamed-worlds-li-ad-tf/target (3.2 GB) |
| 03:27 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:34 | janitor-delete | macos | janitor delete OCW-check-fingerprints/target (3.2 GB) |
| 03:34 | janitor-delete | leela | janitor delete OCW-check-fingerprints/target (28.9 GB) |
| 03:34 | janitor-delete | marge | janitor delete OCW-check-fingerprints/target (44.2 GB) |
| 03:36 | machine-online | Win11Builder | Win11Builder back online |
| 03:40 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:50 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:00 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:07 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:07 | janitor-delete | leela | janitor delete OCW-merge-one-world-e1-part2/target (4.6 GB) |
| 04:10 | unit-failed | deb | ocw-art-gather.service failed (timeout) |

## Media

| Time | File |
|---|---|
| 00:39:58 | [003958-e1-part2-after-line-a.jpg](003958-e1-part2-after-line-a.jpg) |
| 00:39:58 | [003958-e1-part2-after-line-b.jpg](003958-e1-part2-after-line-b.jpg) |
| 00:39:58 | [003958-e1-part2-after-line-ride.jpg](003958-e1-part2-after-line-ride.jpg) |
| 00:39:58 | [003958-e1-part2-before-line-a.jpg](003958-e1-part2-before-line-a.jpg) |
| 00:39:58 | [003958-e1-part2-before-line-b.jpg](003958-e1-part2-before-line-b.jpg) |
| 00:39:58 | [003958-e1-part2-before-line-ride.jpg](003958-e1-part2-before-line-ride.jpg) |
| 00:39:58 | [003958-e1-part2-compare-line-a.jpg](003958-e1-part2-compare-line-a.jpg) |
| 00:39:58 | [003958-e1-part2-compare-line-b.jpg](003958-e1-part2-compare-line-b.jpg) |
| 00:39:58 | [003958-e1-part2-compare-line-ride.jpg](003958-e1-part2-compare-line-ride.jpg) |
| 00:40:04 | [004004-e1-part2-before-line-ride.mp4](004004-e1-part2-before-line-ride.mp4) |
| 00:40:10 | [004010-e1-part2-after-line-ride.mp4](004010-e1-part2-after-line-ride.mp4) |
| 01:10:14 | [011014-paths-rideable-after-forest-path-brudesweg.jpg](011014-paths-rideable-after-forest-path-brudesweg.jpg) |
| 01:10:31 | [011031-paths-rideable-after-town-im-kloster.jpg](011031-paths-rideable-after-town-im-kloster.jpg) |
| 01:10:49 | [011049-paths-rideable-after-hiking-path-steep.jpg](011049-paths-rideable-after-hiking-path-steep.jpg) |
| 01:11:06 | [011106-paths-rideable-before-forest-path-brudesweg.jpg](011106-paths-rideable-before-forest-path-brudesweg.jpg) |
| 01:11:24 | [011124-paths-rideable-before-town-im-kloster.jpg](011124-paths-rideable-before-town-im-kloster.jpg) |
| 01:11:41 | [011141-paths-rideable-before-hiking-path-steep.jpg](011141-paths-rideable-before-hiking-path-steep.jpg) |
| 01:11:41 | [011141-paths-rideable-compare-forest-path-brudesweg.jpg](011141-paths-rideable-compare-forest-path-brudesweg.jpg) |
| 01:11:42 | [011142-paths-rideable-compare-hiking-path-steep.jpg](011142-paths-rideable-compare-hiking-path-steep.jpg) |
| 01:11:42 | [011142-paths-rideable-compare-town-im-kloster.jpg](011142-paths-rideable-compare-town-im-kloster.jpg) |
| 01:34:57 | [013457-globe-names-names-places.jpg](013457-globe-names-names-places.jpg) |
| 01:35:13 | [013513-globe-names-names-major-roads.jpg](013513-globe-names-names-major-roads.jpg) |
| 01:35:30 | [013530-globe-names-names-streets.jpg](013530-globe-names-names-streets.jpg) |
| 01:35:50 | [013550-globe-names-names-pick.jpg](013550-globe-names-names-pick.jpg) |
| 01:55:20 | [015520-e3-seam-e3-before.jpg](015520-e3-seam-e3-before.jpg) |
| 02:03:14 | [020314-e3-seam-e3-seam.jpg](020314-e3-seam-e3-seam.jpg) |
| 02:03:45 | [020345-e3-seam-e3-rebase.jpg](020345-e3-seam-e3-rebase.jpg) |
| 02:13:03 | [021303-e3-seam-e3-crossing.jpg](021303-e3-seam-e3-crossing.jpg) |
| 02:13:34 | [021334-e3-seam-e3-crossing.mp4](021334-e3-seam-e3-crossing.mp4) |
| 02:16:00 | [021600-e3-seam-e3-seam.jpg](021600-e3-seam-e3-seam.jpg) |
| 02:16:31 | [021631-e3-seam-e3-rebase.jpg](021631-e3-seam-e3-rebase.jpg) |
| 02:26:00 | [022600-e3-seam-e3-crossing.jpg](022600-e3-seam-e3-crossing.jpg) |
| 02:26:24 | [022624-e3-seam-e3-crossing.mp4](022624-e3-seam-e3-crossing.mp4) |
| 07:09:03 | [070903-where-to-ride-where-search.jpg](070903-where-to-ride-where-search.jpg) |
| 07:09:19 | [070919-where-to-ride-where-featured.jpg](070919-where-to-ride-where-featured.jpg) |
| 07:09:32 | [070932-where-to-ride-where-recent.jpg](070932-where-to-ride-where-recent.jpg) |
| 07:10:19 | [071019-where-to-ride-about-baden-baden.jpg](071019-where-to-ride-about-baden-baden.jpg) |
| 07:11:01 | [071101-where-to-ride-recent-after-ride.jpg](071101-where-to-ride-recent-after-ride.jpg) |
| 07:11:14 | [071114-where-to-ride-hud-zone-spain.jpg](071114-where-to-ride-hud-zone-spain.jpg) |
| 07:11:28 | [071128-where-to-ride-hud-zone-portugal.jpg](071128-where-to-ride-hud-zone-portugal.jpg) |
| 07:17:30 | [071730-e3-part2-before-before-at-seam.jpg](071730-e3-part2-before-before-at-seam.jpg) |
| 07:17:56 | [071756-e3-part2-before-before-past-seam.jpg](071756-e3-part2-before-before-past-seam.jpg) |
| 07:19:01 | [071901-e3-part2-before-before-crossing.jpg](071901-e3-part2-before-before-crossing.jpg) |
| 07:19:40 | [071940-e3-part2-before-before-crossing.mp4](071940-e3-part2-before-before-crossing.mp4) |
| 07:20:47 | [072047-e3-part2-before-before-at-seam.jpg](072047-e3-part2-before-before-at-seam.jpg) |
| 07:21:13 | [072113-e3-part2-before-before-past-seam.jpg](072113-e3-part2-before-before-past-seam.jpg) |
| 07:22:55 | [072255-e3-part2-before-before-crossing.jpg](072255-e3-part2-before-before-crossing.jpg) |
| 07:24:32 | [072432-e3-part2-before-before-crossing.mp4](072432-e3-part2-before-before-crossing.mp4) |
| 07:39:17 | [073917-e3-part2-after-after-at-seam.jpg](073917-e3-part2-after-after-at-seam.jpg) |
| 07:39:19 | [073919-e5-find.jpg](073919-e5-find.jpg) |
| 07:39:28 | [073928-e5-e5-01-edge-warning.jpg](073928-e5-e5-01-edge-warning.jpg) |
| 07:39:44 | [073944-e3-part2-after-after-past-seam.jpg](073944-e3-part2-after-after-past-seam.jpg) |
| 07:39:45 | [073945-e5-e5-02-edge-uturn-a.jpg](073945-e5-e5-02-edge-uturn-a.jpg) |
| 07:40:09 | [074009-e5-e5-02-edge-uturn-b.jpg](074009-e5-e5-02-edge-uturn-b.jpg) |
| 07:40:48 | [074048-e3-part2-after-after-crossing.jpg](074048-e3-part2-after-after-crossing.jpg) |
| 07:40:51 | [074051-e5-e5-03-edge-uturn.jpg](074051-e5-e5-03-edge-uturn.jpg) |
| 07:41:19 | [074119-e5-e5-03-edge-uturn.mp4](074119-e5-e5-03-edge-uturn.mp4) |
| 07:41:26 | [074126-e3-part2-after-after-crossing.mp4](074126-e3-part2-after-after-crossing.mp4) |
| 07:41:35 | [074135-e5-e5-04-junction-dimmed-a.jpg](074135-e5-e5-04-junction-dimmed-a.jpg) |
| 07:41:56 | [074156-e5-e5-04-junction-dimmed-b.jpg](074156-e5-e5-04-junction-dimmed-b.jpg) |
| 07:42:23 | [074223-e5-e5-04-junction-dimmed-c.jpg](074223-e5-e5-04-junction-dimmed-c.jpg) |
| 07:42:25 | [074225-e3-part2-compare-at-seam.jpg](074225-e3-part2-compare-at-seam.jpg) |
| 07:42:26 | [074226-e3-part2-compare-past-seam.jpg](074226-e3-part2-compare-past-seam.jpg) |
| 07:42:41 | [074241-e5-e5-05-gpx-gap-preview.jpg](074241-e5-e5-05-gpx-gap-preview.jpg) |
| 07:51:35 | [075135-globe-roads-before-roads-20km.jpg](075135-globe-roads-before-roads-20km.jpg) |
| 07:51:55 | [075155-globe-roads-before-roads-8km.jpg](075155-globe-roads-before-roads-8km.jpg) |
| 07:52:20 | [075220-globe-roads-before-roads-3km.jpg](075220-globe-roads-before-roads-3km.jpg) |
| 07:58:55 | [075855-where-to-ride-2-where-search.jpg](075855-where-to-ride-2-where-search.jpg) |
| 07:59:11 | [075911-where-to-ride-2-where-featured.jpg](075911-where-to-ride-2-where-featured.jpg) |
| 07:59:24 | [075924-where-to-ride-2-where-recent.jpg](075924-where-to-ride-2-where-recent.jpg) |
| 08:00:16 | [080016-where-to-ride-2-about-baden-baden.jpg](080016-where-to-ride-2-about-baden-baden.jpg) |
| 08:01:03 | [080103-where-to-ride-2-recent-after-ride.jpg](080103-where-to-ride-2-recent-after-ride.jpg) |
| 08:01:16 | [080116-where-to-ride-2-hud-zone-spain.jpg](080116-where-to-ride-2-hud-zone-spain.jpg) |
| 08:01:30 | [080130-where-to-ride-2-hud-zone-portugal.jpg](080130-where-to-ride-2-hud-zone-portugal.jpg) |
| 08:20:15 | [082015-e5b-find.jpg](082015-e5b-find.jpg) |
| 08:20:25 | [082025-e5b-e5-01-edge-8.jpg](082025-e5b-e5-01-edge-8.jpg) |
| 08:20:43 | [082043-e5b-e5-01-edge-16.jpg](082043-e5b-e5-01-edge-16.jpg) |
| 08:21:08 | [082108-e5b-e5-01-edge-24.jpg](082108-e5b-e5-01-edge-24.jpg) |
| 08:21:42 | [082142-e5b-e5-01-edge-32.jpg](082142-e5b-e5-01-edge-32.jpg) |
| 08:22:23 | [082223-e5b-e5-01-edge-40.jpg](082223-e5b-e5-01-edge-40.jpg) |
| 08:23:33 | [082333-e5b-e5-02-edge-uturn.jpg](082333-e5b-e5-02-edge-uturn.jpg) |
| 08:25:38 | [082538-e5b-e5-02-edge-uturn.mp4](082538-e5b-e5-02-edge-uturn.mp4) |
| 08:25:47 | [082547-e5b-e5-03-junction-6.jpg](082547-e5b-e5-03-junction-6.jpg) |
| 08:25:59 | [082559-e5b-e5-03-junction-10.jpg](082559-e5b-e5-03-junction-10.jpg) |
| 08:26:15 | [082615-e5b-e5-03-junction-14.jpg](082615-e5b-e5-03-junction-14.jpg) |
| 08:26:34 | [082634-e5b-e5-03-junction-18.jpg](082634-e5b-e5-03-junction-18.jpg) |
| 08:26:52 | [082652-e5b-e5-04-gpx-gap-preview.jpg](082652-e5b-e5-04-gpx-gap-preview.jpg) |
| 08:50:15 | [085015-globe-roads-after-roads-20km.jpg](085015-globe-roads-after-roads-20km.jpg) |
| 08:50:35 | [085035-globe-roads-after-roads-8km.jpg](085035-globe-roads-after-roads-8km.jpg) |
| 08:51:02 | [085102-globe-roads-after-roads-3km.jpg](085102-globe-roads-after-roads-3km.jpg) |
| 09:15:30 | [091530-where-to-ride-3-about-baden-baden.jpg](091530-where-to-ride-3-about-baden-baden.jpg) |
| 09:16:17 | [091617-where-to-ride-3-recent-after-ride.jpg](091617-where-to-ride-3-recent-after-ride.jpg) |
| 09:38:17 | [093817-wild-route-offroad-2-after-wild-route-meadow.jpg](093817-wild-route-offroad-2-after-wild-route-meadow.jpg) |
| 09:38:59 | [093859-wild-route-offroad-2-after-wild-route-meadow.mp4](093859-wild-route-offroad-2-after-wild-route-meadow.mp4) |
| 09:39:44 | [093944-wild-route-offroad-2-after-wild-route-far.jpg](093944-wild-route-offroad-2-after-wild-route-far.jpg) |
| 09:40:02 | [094002-e5c-find.jpg](094002-e5c-find.jpg) |
| 09:40:12 | [094012-e5c-e5-03-junction-1-8.jpg](094012-e5c-e5-03-junction-1-8.jpg) |
| 09:40:25 | [094025-wild-route-offroad-2-after-wild-route-far.mp4](094025-wild-route-offroad-2-after-wild-route-far.mp4) |
| 09:40:26 | [094026-e5c-e5-03-junction-1-12.jpg](094026-e5c-e5-03-junction-1-12.jpg) |
| 09:40:33 | [094033-wild-route-offroad-2-after-wild-route-meadow-t6.jpg](094033-wild-route-offroad-2-after-wild-route-meadow-t6.jpg) |
| 09:40:34 | [094034-wild-route-offroad-2-after-wild-route-meadow-t14.jpg](094034-wild-route-offroad-2-after-wild-route-meadow-t14.jpg) |
| 09:40:34 | [094034-wild-route-offroad-2-after-wild-route-meadow-t9.jpg](094034-wild-route-offroad-2-after-wild-route-meadow-t9.jpg) |
| 09:40:35 | [094035-e5c-e5-03-junction-2-8.jpg](094035-e5c-e5-03-junction-2-8.jpg) |
| 09:40:35 | [094035-wild-route-offroad-2-after-wild-route-meadow-t18.jpg](094035-wild-route-offroad-2-after-wild-route-meadow-t18.jpg) |
| 09:40:49 | [094049-e5c-e5-03-junction-2-12.jpg](094049-e5c-e5-03-junction-2-12.jpg) |
| 09:40:58 | [094058-e5c-e5-03-junction-3-8.jpg](094058-e5c-e5-03-junction-3-8.jpg) |
| 09:41:12 | [094112-e5c-e5-03-junction-3-12.jpg](094112-e5c-e5-03-junction-3-12.jpg) |
| 10:36:40 | [103640-e2p2-li-lean-1-balzers.jpg](103640-e2p2-li-lean-1-balzers.jpg) |
| 10:36:40 | [103640-e2p2-li-lean-2-schaanwald.jpg](103640-e2p2-li-lean-2-schaanwald.jpg) |
| 10:36:40 | [103640-e2p2-li-lean-3-too-far.jpg](103640-e2p2-li-lean-3-too-far.jpg) |
| 10:36:40 | [103640-e2p2-li-lean-ride.jpg](103640-e2p2-li-lean-ride.jpg) |
| 10:36:40 | [103640-e2p2-li-lean-ride.mp4](103640-e2p2-li-lean-ride.mp4) |
| 10:50:34 | [105034-globe-roads-compare-roads-20km.jpg](105034-globe-roads-compare-roads-20km.jpg) |
| 10:50:34 | [105034-globe-roads-compare-roads-8km.jpg](105034-globe-roads-compare-roads-8km.jpg) |
| 10:50:35 | [105035-globe-roads-compare-roads-3km.jpg](105035-globe-roads-compare-roads-3km.jpg) |
| 10:58:14 | [105814-track-grass-explore-grid-frame.jpg](105814-track-grass-explore-grid-frame.jpg) |
| 10:58:32 | [105832-track-grass-explore-centre-frame.jpg](105832-track-grass-explore-centre-frame.jpg) |
| 11:00:58 | [110058-where-to-ride-4-about-baden-baden.jpg](110058-where-to-ride-4-about-baden-baden.jpg) |
| 11:01:45 | [110145-where-to-ride-4-recent-after-ride.jpg](110145-where-to-ride-4-recent-after-ride.jpg) |
| 11:32:37 | [113237-e5d-find.jpg](113237-e5d-find.jpg) |
| 11:32:47 | [113247-e5d-e5-03-junction-1-8.jpg](113247-e5d-e5-03-junction-1-8.jpg) |
| 11:33:00 | [113300-e5d-e5-03-junction-1-12.jpg](113300-e5d-e5-03-junction-1-12.jpg) |
| 11:33:18 | [113318-e5d-e5-03-junction-1-16.jpg](113318-e5d-e5-03-junction-1-16.jpg) |
| 11:33:28 | [113328-e5d-e5-03-junction-2-8.jpg](113328-e5d-e5-03-junction-2-8.jpg) |
| 11:33:41 | [113341-e5d-e5-03-junction-2-12.jpg](113341-e5d-e5-03-junction-2-12.jpg) |
| 11:33:59 | [113359-e5d-e5-03-junction-2-16.jpg](113359-e5d-e5-03-junction-2-16.jpg) |
| 11:34:09 | [113409-e5d-e5-03-junction-3-8.jpg](113409-e5d-e5-03-junction-3-8.jpg) |
| 11:34:23 | [113423-e5d-e5-03-junction-3-12.jpg](113423-e5d-e5-03-junction-3-12.jpg) |
| 11:34:41 | [113441-e5d-e5-03-junction-3-16.jpg](113441-e5d-e5-03-junction-3-16.jpg) |
| 11:42:51 | [114251-wild-route-offroad-2-before-wild-route-meadow.jpg](114251-wild-route-offroad-2-before-wild-route-meadow.jpg) |
| 11:43:59 | [114359-wild-route-offroad-2-before-wild-route-meadow.mp4](114359-wild-route-offroad-2-before-wild-route-meadow.mp4) |
| 11:44:55 | [114455-wild-route-offroad-2-before-wild-route-far.jpg](114455-wild-route-offroad-2-before-wild-route-far.jpg) |
| 11:45:57 | [114557-wild-route-offroad-2-before-wild-route-far.mp4](114557-wild-route-offroad-2-before-wild-route-far.mp4) |
| 11:46:07 | [114607-wild-route-offroad-2-before-wild-route-meadow-t18.jpg](114607-wild-route-offroad-2-before-wild-route-meadow-t18.jpg) |
| 11:46:07 | [114607-wild-route-offroad-2-before-wild-route-meadow-t6.jpg](114607-wild-route-offroad-2-before-wild-route-meadow-t6.jpg) |
| 11:46:17 | [114617-wild-route-offroad-2-after-wild-route-far-t22.jpg](114617-wild-route-offroad-2-after-wild-route-far-t22.jpg) |
| 11:46:17 | [114617-wild-route-offroad-2-before-wild-route-far-t22.jpg](114617-wild-route-offroad-2-before-wild-route-far-t22.jpg) |
| 11:46:23 | [114623-wild-route-offroad-2-compare-wild-route-far-t22.jpg](114623-wild-route-offroad-2-compare-wild-route-far-t22.jpg) |
| 11:46:23 | [114623-wild-route-offroad-2-compare-wild-route-meadow-t6.jpg](114623-wild-route-offroad-2-compare-wild-route-meadow-t6.jpg) |
| 11:46:26 | [114626-wild-route-offroad-2-after-wild-route-meadow-1280.mp4](114626-wild-route-offroad-2-after-wild-route-meadow-1280.mp4) |
| 12:27:52 | [122752-track-grass-before-spot.jpg](122752-track-grass-before-spot.jpg) |
| 12:28:19 | [122819-track-grass-before-top.jpg](122819-track-grass-before-top.jpg) |
| 12:28:42 | [122842-track-grass-before-through.jpg](122842-track-grass-before-through.jpg) |
| 12:29:00 | [122900-track-grass-before-elsewhere.jpg](122900-track-grass-before-elsewhere.jpg) |
| 12:29:42 | [122942-where-to-ride-5-about-baden-baden.jpg](122942-where-to-ride-5-about-baden-baden.jpg) |
| 12:31:09 | [123109-where-to-ride-5-recent-after-ride.jpg](123109-where-to-ride-5-recent-after-ride.jpg) |
| 12:35:23 | [123523-track-grass-after-spot.jpg](123523-track-grass-after-spot.jpg) |
| 12:35:51 | [123551-track-grass-after-top.jpg](123551-track-grass-after-top.jpg) |
| 12:36:15 | [123615-track-grass-after-through.jpg](123615-track-grass-after-through.jpg) |
| 12:36:32 | [123632-track-grass-after-elsewhere.jpg](123632-track-grass-after-elsewhere.jpg) |
| 13:29:15 | [132915-track-grass-after-spot.jpg](132915-track-grass-after-spot.jpg) |
| 13:29:39 | [132939-track-grass-after-through.jpg](132939-track-grass-after-through.jpg) |
| 13:29:57 | [132957-track-grass-after-elsewhere.jpg](132957-track-grass-after-elsewhere.jpg) |
| 13:30:11 | [133011-track-grass-compare-spot.jpg](133011-track-grass-compare-spot.jpg) |
| 13:30:11 | [133011-track-grass-compare-through.jpg](133011-track-grass-compare-through.jpg) |
| 13:30:12 | [133012-track-grass-compare-elsewhere.jpg](133012-track-grass-compare-elsewhere.jpg) |
| 13:38:44 | [133844-e5b-e5-02-edge-uturn-1280.mp4](133844-e5b-e5-02-edge-uturn-1280.mp4) |
| 13:47:56 | [134756-e1-q3-profile-after.png](134756-e1-q3-profile-after.png) |
| 13:47:56 | [134756-e1-q3-profile-before.png](134756-e1-q3-profile-before.png) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-001.jpg](142858-plant-flash-investigation-frames-f-001.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-002.jpg](142858-plant-flash-investigation-frames-f-002.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-003.jpg](142858-plant-flash-investigation-frames-f-003.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-004.jpg](142858-plant-flash-investigation-frames-f-004.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-005.jpg](142858-plant-flash-investigation-frames-f-005.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-006.jpg](142858-plant-flash-investigation-frames-f-006.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-007.jpg](142858-plant-flash-investigation-frames-f-007.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-008.jpg](142858-plant-flash-investigation-frames-f-008.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-009.jpg](142858-plant-flash-investigation-frames-f-009.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-010.jpg](142858-plant-flash-investigation-frames-f-010.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-011.jpg](142858-plant-flash-investigation-frames-f-011.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-012.jpg](142858-plant-flash-investigation-frames-f-012.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-013.jpg](142858-plant-flash-investigation-frames-f-013.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-014.jpg](142858-plant-flash-investigation-frames-f-014.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-015.jpg](142858-plant-flash-investigation-frames-f-015.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-016.jpg](142858-plant-flash-investigation-frames-f-016.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-017.jpg](142858-plant-flash-investigation-frames-f-017.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-018.jpg](142858-plant-flash-investigation-frames-f-018.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-019.jpg](142858-plant-flash-investigation-frames-f-019.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-020.jpg](142858-plant-flash-investigation-frames-f-020.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-021.jpg](142858-plant-flash-investigation-frames-f-021.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-022.jpg](142858-plant-flash-investigation-frames-f-022.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-023.jpg](142858-plant-flash-investigation-frames-f-023.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-024.jpg](142858-plant-flash-investigation-frames-f-024.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-025.jpg](142858-plant-flash-investigation-frames-f-025.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-026.jpg](142858-plant-flash-investigation-frames-f-026.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-027.jpg](142858-plant-flash-investigation-frames-f-027.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-028.jpg](142858-plant-flash-investigation-frames-f-028.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-029.jpg](142858-plant-flash-investigation-frames-f-029.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-030.jpg](142858-plant-flash-investigation-frames-f-030.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-031.jpg](142858-plant-flash-investigation-frames-f-031.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-032.jpg](142858-plant-flash-investigation-frames-f-032.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-033.jpg](142858-plant-flash-investigation-frames-f-033.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-034.jpg](142858-plant-flash-investigation-frames-f-034.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-035.jpg](142858-plant-flash-investigation-frames-f-035.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-036.jpg](142858-plant-flash-investigation-frames-f-036.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-037.jpg](142858-plant-flash-investigation-frames-f-037.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-038.jpg](142858-plant-flash-investigation-frames-f-038.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-039.jpg](142858-plant-flash-investigation-frames-f-039.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-040.jpg](142858-plant-flash-investigation-frames-f-040.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-041.jpg](142858-plant-flash-investigation-frames-f-041.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-042.jpg](142858-plant-flash-investigation-frames-f-042.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-043.jpg](142858-plant-flash-investigation-frames-f-043.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-044.jpg](142858-plant-flash-investigation-frames-f-044.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-045.jpg](142858-plant-flash-investigation-frames-f-045.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-046.jpg](142858-plant-flash-investigation-frames-f-046.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-047.jpg](142858-plant-flash-investigation-frames-f-047.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-048.jpg](142858-plant-flash-investigation-frames-f-048.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-049.jpg](142858-plant-flash-investigation-frames-f-049.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-050.jpg](142858-plant-flash-investigation-frames-f-050.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-051.jpg](142858-plant-flash-investigation-frames-f-051.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-052.jpg](142858-plant-flash-investigation-frames-f-052.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-053.jpg](142858-plant-flash-investigation-frames-f-053.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-054.jpg](142858-plant-flash-investigation-frames-f-054.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-055.jpg](142858-plant-flash-investigation-frames-f-055.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-056.jpg](142858-plant-flash-investigation-frames-f-056.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-057.jpg](142858-plant-flash-investigation-frames-f-057.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-058.jpg](142858-plant-flash-investigation-frames-f-058.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-059.jpg](142858-plant-flash-investigation-frames-f-059.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-060.jpg](142858-plant-flash-investigation-frames-f-060.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-061.jpg](142858-plant-flash-investigation-frames-f-061.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-062.jpg](142858-plant-flash-investigation-frames-f-062.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-063.jpg](142858-plant-flash-investigation-frames-f-063.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-064.jpg](142858-plant-flash-investigation-frames-f-064.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-065.jpg](142858-plant-flash-investigation-frames-f-065.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-066.jpg](142858-plant-flash-investigation-frames-f-066.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-067.jpg](142858-plant-flash-investigation-frames-f-067.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-068.jpg](142858-plant-flash-investigation-frames-f-068.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-069.jpg](142858-plant-flash-investigation-frames-f-069.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-070.jpg](142858-plant-flash-investigation-frames-f-070.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-071.jpg](142858-plant-flash-investigation-frames-f-071.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-072.jpg](142858-plant-flash-investigation-frames-f-072.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-073.jpg](142858-plant-flash-investigation-frames-f-073.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-074.jpg](142858-plant-flash-investigation-frames-f-074.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-075.jpg](142858-plant-flash-investigation-frames-f-075.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-076.jpg](142858-plant-flash-investigation-frames-f-076.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-077.jpg](142858-plant-flash-investigation-frames-f-077.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-078.jpg](142858-plant-flash-investigation-frames-f-078.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-079.jpg](142858-plant-flash-investigation-frames-f-079.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-080.jpg](142858-plant-flash-investigation-frames-f-080.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-081.jpg](142858-plant-flash-investigation-frames-f-081.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-082.jpg](142858-plant-flash-investigation-frames-f-082.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-083.jpg](142858-plant-flash-investigation-frames-f-083.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-084.jpg](142858-plant-flash-investigation-frames-f-084.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-085.jpg](142858-plant-flash-investigation-frames-f-085.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-086.jpg](142858-plant-flash-investigation-frames-f-086.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-087.jpg](142858-plant-flash-investigation-frames-f-087.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-088.jpg](142858-plant-flash-investigation-frames-f-088.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-089.jpg](142858-plant-flash-investigation-frames-f-089.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-090.jpg](142858-plant-flash-investigation-frames-f-090.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-091.jpg](142858-plant-flash-investigation-frames-f-091.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-092.jpg](142858-plant-flash-investigation-frames-f-092.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-093.jpg](142858-plant-flash-investigation-frames-f-093.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-094.jpg](142858-plant-flash-investigation-frames-f-094.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-095.jpg](142858-plant-flash-investigation-frames-f-095.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-096.jpg](142858-plant-flash-investigation-frames-f-096.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-097.jpg](142858-plant-flash-investigation-frames-f-097.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-098.jpg](142858-plant-flash-investigation-frames-f-098.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-099.jpg](142858-plant-flash-investigation-frames-f-099.jpg) |
| 14:28:58 | [142858-plant-flash-investigation-frames-f-100.jpg](142858-plant-flash-investigation-frames-f-100.jpg) |
| 14:29:18 | [142918-plant-flash-investigation-diff-027-028.jpg](142918-plant-flash-investigation-diff-027-028.jpg) |
| 14:29:19 | [142919-plant-flash-investigation-diff-052-053.jpg](142919-plant-flash-investigation-diff-052-053.jpg) |
| 14:29:19 | [142919-plant-flash-investigation-diff-053-054.jpg](142919-plant-flash-investigation-diff-053-054.jpg) |
| 14:29:19 | [142919-plant-flash-investigation-diff-077-078.jpg](142919-plant-flash-investigation-diff-077-078.jpg) |
| 14:46:40 | [144640-plant-flash-investigation-runs-e2p2-base.mp4](144640-plant-flash-investigation-runs-e2p2-base.mp4) |
| 15:03:10 | [150310-plant-flash-investigation-runs-e2p2-debug.mp4](150310-plant-flash-investigation-runs-e2p2-debug.mp4) |
| 15:08:20 | [150820-plant-flash-investigation-compare-frame75-main-vs-fix.jpg](150820-plant-flash-investigation-compare-frame75-main-vs-fix.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-e2p2-debug-frame74.jpg](150820-plant-flash-investigation-e2p2-debug-frame74.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-e2p2-debug-frame75.jpg](150820-plant-flash-investigation-e2p2-debug-frame75.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-main-debug-fix-frame74.jpg](150820-plant-flash-investigation-main-debug-fix-frame74.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-main-debug-fix-frame75.jpg](150820-plant-flash-investigation-main-debug-fix-frame75.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-main-debug-frame74.jpg](150820-plant-flash-investigation-main-debug-frame74.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-main-debug-frame75.jpg](150820-plant-flash-investigation-main-debug-frame75.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-orig-frame026-before-crop.jpg](150820-plant-flash-investigation-orig-frame026-before-crop.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-orig-frame026-before.jpg](150820-plant-flash-investigation-orig-frame026-before.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-orig-frame027-flash-crop.jpg](150820-plant-flash-investigation-orig-frame027-flash-crop.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-orig-frame027-flash.jpg](150820-plant-flash-investigation-orig-frame027-flash.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-orig-frame052-flash.jpg](150820-plant-flash-investigation-orig-frame052-flash.jpg) |
| 15:08:20 | [150820-plant-flash-investigation-runs-main-debug-fix.mp4](150820-plant-flash-investigation-runs-main-debug-fix.mp4) |
| 15:08:20 | [150820-plant-flash-investigation-runs-main-debug.mp4](150820-plant-flash-investigation-runs-main-debug.mp4) |
| 15:09:05 | [150905-embankment-investigation-pilot-2026-11-28-spot1-a.jpg](150905-embankment-investigation-pilot-2026-11-28-spot1-a.jpg) |
| 15:09:16 | [150916-embankment-investigation-pilot-2026-11-28-spot1-b.jpg](150916-embankment-investigation-pilot-2026-11-28-spot1-b.jpg) |
| 15:19:28 | [151928-embankment-investigation-main-now-spot1-north.jpg](151928-embankment-investigation-main-now-spot1-north.jpg) |
| 15:19:38 | [151938-embankment-investigation-main-now-spot2-a.jpg](151938-embankment-investigation-main-now-spot2-a.jpg) |
| 15:19:49 | [151949-embankment-investigation-main-now-spot2-b.jpg](151949-embankment-investigation-main-now-spot2-b.jpg) |
| 15:29:55 | [152955-embankment-investigation-grid-test-li-srtm-spot1-north.jpg](152955-embankment-investigation-grid-test-li-srtm-spot1-north.jpg) |
| 15:30:07 | [153007-embankment-investigation-grid-test-li-srtm-spot2-a.jpg](153007-embankment-investigation-grid-test-li-srtm-spot2-a.jpg) |
| 15:30:17 | [153017-embankment-investigation-grid-test-li-srtm-spot2-b.jpg](153017-embankment-investigation-grid-test-li-srtm-spot2-b.jpg) |
| 15:56:47 | [155647-embankment-investigation-holes-s1-b0.jpg](155647-embankment-investigation-holes-s1-b0.jpg) |
| 15:56:55 | [155655-embankment-investigation-holes-s2-b0.jpg](155655-embankment-investigation-holes-s2-b0.jpg) |
| 15:57:03 | [155703-embankment-investigation-holes-s1-l30.jpg](155703-embankment-investigation-holes-s1-l30.jpg) |
| 15:57:14 | [155714-embankment-investigation-holes-s2-l30.jpg](155714-embankment-investigation-holes-s2-l30.jpg) |
| 15:57:22 | [155722-embankment-investigation-holes-s1-r30.jpg](155722-embankment-investigation-holes-s1-r30.jpg) |
| 15:57:31 | [155731-embankment-investigation-holes-s2-r30.jpg](155731-embankment-investigation-holes-s2-r30.jpg) |
| 15:57:40 | [155740-embankment-investigation-holes-s1-l60.jpg](155740-embankment-investigation-holes-s1-l60.jpg) |
| 15:57:48 | [155748-embankment-investigation-holes-s2-l60.jpg](155748-embankment-investigation-holes-s2-l60.jpg) |
| 15:57:56 | [155756-embankment-investigation-holes-s1-r60.jpg](155756-embankment-investigation-holes-s1-r60.jpg) |
| 15:58:03 | [155803-embankment-investigation-holes-s2-r60.jpg](155803-embankment-investigation-holes-s2-r60.jpg) |
| 15:58:11 | [155811-embankment-investigation-holes-s1-l90.jpg](155811-embankment-investigation-holes-s1-l90.jpg) |
| 15:58:20 | [155820-embankment-investigation-holes-s2-l90.jpg](155820-embankment-investigation-holes-s2-l90.jpg) |
| 15:58:29 | [155829-embankment-investigation-holes-s1-r90.jpg](155829-embankment-investigation-holes-s1-r90.jpg) |
| 15:58:37 | [155837-embankment-investigation-holes-s2-r90.jpg](155837-embankment-investigation-holes-s2-r90.jpg) |
| 16:02:24 | [160224-far-terrain-gap-before.jpg](160224-far-terrain-gap-before.jpg) |
| 16:02:30 | [160230-far-terrain-gap-before.mp4](160230-far-terrain-gap-before.mp4) |
| 16:02:31 | [160231-far-terrain-gap-before-frame74.jpg](160231-far-terrain-gap-before-frame74.jpg) |
| 16:02:32 | [160232-far-terrain-gap-before-frame75.jpg](160232-far-terrain-gap-before-frame75.jpg) |
| 16:02:32 | [160232-leela-OCW-fix-far-terrain-gap-far-terrain-gap-before-diff74-75.jpg](160232-leela-OCW-fix-far-terrain-gap-far-terrain-gap-before-diff74-75.jpg) |
| 16:03:01 | [160301-far-terrain-gap-after.jpg](160301-far-terrain-gap-after.jpg) |
| 16:03:06 | [160306-far-terrain-gap-after.mp4](160306-far-terrain-gap-after.mp4) |
| 16:03:07 | [160307-far-terrain-gap-after-frame74.jpg](160307-far-terrain-gap-after-frame74.jpg) |
| 16:03:07 | [160307-far-terrain-gap-after-frame75.jpg](160307-far-terrain-gap-after-frame75.jpg) |
| 16:03:08 | [160308-far-terrain-gap-compare-frame75-before-after.jpg](160308-far-terrain-gap-compare-frame75-before-after.jpg) |
| 16:03:08 | [160308-leela-OCW-fix-far-terrain-gap-far-terrain-gap-after-diff74-75.jpg](160308-leela-OCW-fix-far-terrain-gap-far-terrain-gap-after-diff74-75.jpg) |
| 16:03:08 | [160308-leela-OCW-fix-far-terrain-gap-far-terrain-gap-compare-diff74-75-before-after.jpg](160308-leela-OCW-fix-far-terrain-gap-far-terrain-gap-compare-diff74-75-before-after.jpg) |
| 16:03:17 | [160317-far-terrain-gap-before-diff74-75.jpg](160317-far-terrain-gap-before-diff74-75.jpg) |
| 16:03:18 | [160318-far-terrain-gap-after-diff74-75.jpg](160318-far-terrain-gap-after-diff74-75.jpg) |
| 16:03:18 | [160318-far-terrain-gap-compare-diff74-75-before-after.jpg](160318-far-terrain-gap-compare-diff74-75-before-after.jpg) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d-1-y-20.png](160442-embankment-investigation-holes-id-s1-d-1-y-20.png) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d-1-y0.png](160442-embankment-investigation-holes-id-s1-d-1-y0.png) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d-1-y20.png](160442-embankment-investigation-holes-id-s1-d-1-y20.png) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d1-y-20.png](160442-embankment-investigation-holes-id-s1-d1-y-20.png) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d1-y0.png](160442-embankment-investigation-holes-id-s1-d1-y0.png) |
| 16:04:42 | [160442-embankment-investigation-holes-id-s1-d1-y20.png](160442-embankment-investigation-holes-id-s1-d1-y20.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d-1-y-20.png](160443-embankment-investigation-holes-id-s2-d-1-y-20.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d-1-y0.png](160443-embankment-investigation-holes-id-s2-d-1-y0.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d-1-y20.png](160443-embankment-investigation-holes-id-s2-d-1-y20.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d1-y-20.png](160443-embankment-investigation-holes-id-s2-d1-y-20.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d1-y0.png](160443-embankment-investigation-holes-id-s2-d1-y0.png) |
| 16:04:43 | [160443-embankment-investigation-holes-id-s2-d1-y20.png](160443-embankment-investigation-holes-id-s2-d1-y20.png) |
| 16:14:07 | [161407-embankment-investigation-holes-dk-s1-b0.jpg](161407-embankment-investigation-holes-dk-s1-b0.jpg) |
| 16:14:14 | [161414-embankment-investigation-holes-dk-s2-b0.jpg](161414-embankment-investigation-holes-dk-s2-b0.jpg) |
| 16:14:21 | [161421-embankment-investigation-holes-dk-s1-l30.jpg](161421-embankment-investigation-holes-dk-s1-l30.jpg) |
| 16:14:29 | [161429-embankment-investigation-holes-dk-s2-l30.jpg](161429-embankment-investigation-holes-dk-s2-l30.jpg) |
| 16:14:36 | [161436-embankment-investigation-holes-dk-s1-r30.jpg](161436-embankment-investigation-holes-dk-s1-r30.jpg) |
| 16:14:43 | [161443-embankment-investigation-holes-dk-s2-r30.jpg](161443-embankment-investigation-holes-dk-s2-r30.jpg) |
| 16:14:50 | [161450-embankment-investigation-holes-dk-s1-b0near.jpg](161450-embankment-investigation-holes-dk-s1-b0near.jpg) |
| 16:14:57 | [161457-embankment-investigation-holes-dk-s2-b0near.jpg](161457-embankment-investigation-holes-dk-s2-b0near.jpg) |
| 16:15:52 | [161552-embankment-investigation-holes-pk-s1-b0.jpg](161552-embankment-investigation-holes-pk-s1-b0.jpg) |
| 16:15:59 | [161559-embankment-investigation-holes-pk-s2-b0.jpg](161559-embankment-investigation-holes-pk-s2-b0.jpg) |
| 16:19:06 | [161906-embankment-investigation-holes-dt-s1-b0.jpg](161906-embankment-investigation-holes-dt-s1-b0.jpg) |
| 16:19:15 | [161915-embankment-investigation-holes-dt-s2-b0.jpg](161915-embankment-investigation-holes-dt-s2-b0.jpg) |
| 16:19:22 | [161922-embankment-investigation-holes-dt-s1-l30.jpg](161922-embankment-investigation-holes-dt-s1-l30.jpg) |
| 16:19:30 | [161930-embankment-investigation-holes-dt-s2-l30.jpg](161930-embankment-investigation-holes-dt-s2-l30.jpg) |
| 16:19:37 | [161937-embankment-investigation-holes-dt-s1-side.jpg](161937-embankment-investigation-holes-dt-s1-side.jpg) |
| 16:19:46 | [161946-embankment-investigation-holes-dt-s2-side.jpg](161946-embankment-investigation-holes-dt-s2-side.jpg) |
| 16:19:53 | [161953-embankment-investigation-holes-dt-s1-top.jpg](161953-embankment-investigation-holes-dt-s1-top.jpg) |
| 16:20:01 | [162001-embankment-investigation-holes-dt-s2-top.jpg](162001-embankment-investigation-holes-dt-s2-top.jpg) |
| 16:26:10 | [162610-embankment-investigation-holes-id-s1-b0.png](162610-embankment-investigation-holes-id-s1-b0.png) |
| 16:27:05 | [162705-embankment-investigation-holes-id-s1-high.png](162705-embankment-investigation-holes-id-s1-high.png) |
| 16:27:06 | [162706-embankment-investigation-holes-id-s1-top.png](162706-embankment-investigation-holes-id-s1-top.png) |
| 16:27:06 | [162706-embankment-investigation-holes-id-s1-top2.png](162706-embankment-investigation-holes-id-s1-top2.png) |
| 16:32:29 | [163229-embankment-investigation-holes-dx-s1-b0.jpg](163229-embankment-investigation-holes-dx-s1-b0.jpg) |
| 16:32:37 | [163237-embankment-investigation-holes-dx-s1-close-l60.jpg](163237-embankment-investigation-holes-dx-s1-close-l60.jpg) |
| 16:32:46 | [163246-embankment-investigation-holes-dx-s1-close-l120.jpg](163246-embankment-investigation-holes-dx-s1-close-l120.jpg) |
| 16:32:53 | [163253-embankment-investigation-holes-dx-s1-top.jpg](163253-embankment-investigation-holes-dx-s1-top.jpg) |
| 16:33:01 | [163301-embankment-investigation-holes-dx-s2-b0.jpg](163301-embankment-investigation-holes-dx-s2-b0.jpg) |
| 16:33:09 | [163309-embankment-investigation-holes-dx-s2-uturn.jpg](163309-embankment-investigation-holes-dx-s2-uturn.jpg) |
| 16:33:18 | [163318-embankment-investigation-holes-dx-s2-top.jpg](163318-embankment-investigation-holes-dx-s2-top.jpg) |
| 16:39:15 | [163915-embankment-investigation-holes-pp-s1a.jpg](163915-embankment-investigation-holes-pp-s1a.jpg) |
| 16:39:25 | [163925-embankment-investigation-holes-pp-s1b.jpg](163925-embankment-investigation-holes-pp-s1b.jpg) |
| 16:39:36 | [163936-embankment-investigation-holes-pp-s1c.jpg](163936-embankment-investigation-holes-pp-s1c.jpg) |
| 16:39:47 | [163947-embankment-investigation-holes-pp-s2a.jpg](163947-embankment-investigation-holes-pp-s2a.jpg) |
| 16:39:55 | [163955-embankment-investigation-holes-pc-s1a.png](163955-embankment-investigation-holes-pc-s1a.png) |
| 16:39:55 | [163955-embankment-investigation-holes-pc-s1b.png](163955-embankment-investigation-holes-pc-s1b.png) |
| 16:39:55 | [163955-embankment-investigation-holes-pc-s1c.png](163955-embankment-investigation-holes-pc-s1c.png) |
| 16:39:55 | [163955-embankment-investigation-holes-pc-s2a.png](163955-embankment-investigation-holes-pc-s2a.png) |
| 16:39:55 | [163955-embankment-investigation-holes-pc-s2b.png](163955-embankment-investigation-holes-pc-s2b.png) |
| 16:39:58 | [163958-embankment-investigation-holes-pp-s2b.jpg](163958-embankment-investigation-holes-pp-s2b.jpg) |
| 16:44:59 | [164459-embankment-investigation-holes-ds-s1-b0.jpg](164459-embankment-investigation-holes-ds-s1-b0.jpg) |
| 16:45:06 | [164506-embankment-investigation-holes-ds-s1-top.jpg](164506-embankment-investigation-holes-ds-s1-top.jpg) |
| 16:45:16 | [164516-embankment-investigation-holes-ds-s2-b0.jpg](164516-embankment-investigation-holes-ds-s2-b0.jpg) |
| 16:45:25 | [164525-embankment-investigation-holes-ds-s2-uturn.jpg](164525-embankment-investigation-holes-ds-s2-uturn.jpg) |
| 16:50:49 | [165049-embankment-investigation-holes-cp-s1.jpg](165049-embankment-investigation-holes-cp-s1.jpg) |
| 16:51:02 | [165102-embankment-investigation-holes-cp-s2.jpg](165102-embankment-investigation-holes-cp-s2.jpg) |
| 16:51:55 | [165155-embankment-investigation-holes-pc-cp-s1.png](165155-embankment-investigation-holes-pc-cp-s1.png) |
| 16:51:55 | [165155-embankment-investigation-holes-pc-cp-s2.png](165155-embankment-investigation-holes-pc-cp-s2.png) |
| 16:52:31 | [165231-embankment-investigation-holes-pc-h460.8.png](165231-embankment-investigation-holes-pc-h460.8.png) |
| 16:52:31 | [165231-embankment-investigation-holes-pc-h461.8.png](165231-embankment-investigation-holes-pc-h461.8.png) |
| 16:57:03 | [165703-embankment-investigation-holes-fy-s1-b0.jpg](165703-embankment-investigation-holes-fy-s1-b0.jpg) |
| 16:57:10 | [165710-embankment-investigation-holes-fy-s1-top.jpg](165710-embankment-investigation-holes-fy-s1-top.jpg) |
| 16:57:17 | [165717-embankment-investigation-holes-fy-s2-b0.jpg](165717-embankment-investigation-holes-fy-s2-b0.jpg) |
| 16:57:24 | [165724-embankment-investigation-holes-fy-s2-uturn.jpg](165724-embankment-investigation-holes-fy-s2-uturn.jpg) |
| 17:00:25 | [170025-embankment-investigation-holes-fn-s1-b0.jpg](170025-embankment-investigation-holes-fn-s1-b0.jpg) |
| 17:00:33 | [170033-embankment-investigation-holes-fn-s1-top.jpg](170033-embankment-investigation-holes-fn-s1-top.jpg) |
| 17:00:40 | [170040-embankment-investigation-holes-fn-s2-b0.jpg](170040-embankment-investigation-holes-fn-s2-b0.jpg) |
| 17:00:47 | [170047-embankment-investigation-holes-fn-s2-uturn.jpg](170047-embankment-investigation-holes-fn-s2-uturn.jpg) |
| 17:05:14 | [170514-embankment-investigation-holes-fn-s1-b0.jpg](170514-embankment-investigation-holes-fn-s1-b0.jpg) |
| 17:05:23 | [170523-embankment-investigation-holes-fn-s1-top.jpg](170523-embankment-investigation-holes-fn-s1-top.jpg) |
| 17:05:31 | [170531-embankment-investigation-holes-fn-s2-b0.jpg](170531-embankment-investigation-holes-fn-s2-b0.jpg) |
| 17:05:39 | [170539-embankment-investigation-holes-fn-s2-uturn.jpg](170539-embankment-investigation-holes-fn-s2-uturn.jpg) |
| 17:08:00 | [170800-embankment-investigation-shadow-s3-1602-a.jpg](170800-embankment-investigation-shadow-s3-1602-a.jpg) |
| 17:08:09 | [170809-embankment-investigation-shadow-s3-1602-b.jpg](170809-embankment-investigation-shadow-s3-1602-b.jpg) |
| 17:08:17 | [170817-embankment-investigation-shadow-s3-1602-high.jpg](170817-embankment-investigation-shadow-s3-1602-high.jpg) |
| 17:08:25 | [170825-embankment-investigation-shadow-s3-1215-a.jpg](170825-embankment-investigation-shadow-s3-1215-a.jpg) |
| 17:08:33 | [170833-embankment-investigation-shadow-s3-1215-b.jpg](170833-embankment-investigation-shadow-s3-1215-b.jpg) |
| 17:08:42 | [170842-embankment-investigation-shadow-s3-1215-high.jpg](170842-embankment-investigation-shadow-s3-1215-high.jpg) |
| 17:08:45 | [170845-embankment-investigation-holes-holes-s1-before-cause-nofade.png](170845-embankment-investigation-holes-holes-s1-before-cause-nofade.png) |
| 17:09:20 | [170920-embankment-investigation-holes-holes-s2-cause-vs-nofade.png](170920-embankment-investigation-holes-holes-s2-cause-vs-nofade.png) |
| 17:29:01 | [172901-embankment-investigation-shadow-f-base.jpg](172901-embankment-investigation-shadow-f-base.jpg) |
| 17:29:10 | [172910-embankment-investigation-shadow-f-nosun.jpg](172910-embankment-investigation-shadow-f-nosun.jpg) |
| 17:29:18 | [172918-embankment-investigation-shadow-f-noterrain.jpg](172918-embankment-investigation-shadow-f-noterrain.jpg) |
| 17:29:27 | [172927-embankment-investigation-shadow-f-alloff.jpg](172927-embankment-investigation-shadow-f-alloff.jpg) |
| 17:29:36 | [172936-embankment-investigation-shadow-f-top-base.jpg](172936-embankment-investigation-shadow-f-top-base.jpg) |
| 17:29:45 | [172945-embankment-investigation-shadow-f-top-alloff.jpg](172945-embankment-investigation-shadow-f-top-alloff.jpg) |
| 17:29:53 | [172953-embankment-investigation-shadow-f-norider.jpg](172953-embankment-investigation-shadow-f-norider.jpg) |
| 17:30:01 | [173001-embankment-investigation-shadow-f-top-norider.jpg](173001-embankment-investigation-shadow-f-top-norider.jpg) |
| 17:33:59 | [173359-embankment-investigation-shadow-g-view-verge.jpg](173359-embankment-investigation-shadow-g-view-verge.jpg) |
| 17:34:08 | [173408-embankment-investigation-shadow-g-view-verge-nosun.jpg](173408-embankment-investigation-shadow-g-view-verge-nosun.jpg) |
| 17:34:16 | [173416-embankment-investigation-shadow-g-top-verge.jpg](173416-embankment-investigation-shadow-g-top-verge.jpg) |
| 17:34:27 | [173427-embankment-investigation-shadow-g-fixed-rider-a.jpg](173427-embankment-investigation-shadow-g-fixed-rider-a.jpg) |
| 17:34:38 | [173438-embankment-investigation-shadow-g-fixed-rider-b.jpg](173438-embankment-investigation-shadow-g-fixed-rider-b.jpg) |
| 17:34:50 | [173450-embankment-investigation-shadow-g-fixed-rider-a-nosun.jpg](173450-embankment-investigation-shadow-g-fixed-rider-a-nosun.jpg) |
| 17:36:05 | [173605-embankment-investigation-shadow-cmp-fixed-camera-rider-moved.jpg](173605-embankment-investigation-shadow-cmp-fixed-camera-rider-moved.jpg) |
| 17:36:05 | [173605-embankment-investigation-shadow-cmp-sun-shadows-on-vs-off.jpg](173605-embankment-investigation-shadow-cmp-sun-shadows-on-vs-off.jpg) |
| 18:39:33 | [183933-side-dress-holes-main-s1-chase.jpg](183933-side-dress-holes-main-s1-chase.jpg) |
| 18:39:46 | [183946-side-dress-holes-main-s1-cam.jpg](183946-side-dress-holes-main-s1-cam.jpg) |
| 18:39:58 | [183958-side-dress-holes-main-s1-l30.jpg](183958-side-dress-holes-main-s1-l30.jpg) |
| 18:40:09 | [184009-side-dress-holes-main-s2-chase.jpg](184009-side-dress-holes-main-s2-chase.jpg) |
| 18:40:22 | [184022-side-dress-holes-main-s2-cam.jpg](184022-side-dress-holes-main-s2-cam.jpg) |
| 18:40:34 | [184034-side-dress-holes-main-s2-l30.jpg](184034-side-dress-holes-main-s2-l30.jpg) |
| 18:40:45 | [184045-side-dress-holes-fix-s1-chase.jpg](184045-side-dress-holes-fix-s1-chase.jpg) |
| 18:40:58 | [184058-side-dress-holes-fix-s1-cam.jpg](184058-side-dress-holes-fix-s1-cam.jpg) |
| 18:41:10 | [184110-side-dress-holes-fix-s1-l30.jpg](184110-side-dress-holes-fix-s1-l30.jpg) |
| 18:41:21 | [184121-side-dress-holes-fix-s2-chase.jpg](184121-side-dress-holes-fix-s2-chase.jpg) |
| 18:41:35 | [184135-side-dress-holes-fix-s2-cam.jpg](184135-side-dress-holes-fix-s2-cam.jpg) |
| 18:41:46 | [184146-side-dress-holes-compare-s1-chase.jpg](184146-side-dress-holes-compare-s1-chase.jpg) |
| 18:41:46 | [184146-side-dress-holes-fix-s2-l30.jpg](184146-side-dress-holes-fix-s2-l30.jpg) |
| 18:41:47 | [184147-side-dress-holes-compare-s1-cam.jpg](184147-side-dress-holes-compare-s1-cam.jpg) |
| 18:41:47 | [184147-side-dress-holes-compare-s1-l30.jpg](184147-side-dress-holes-compare-s1-l30.jpg) |
| 18:41:47 | [184147-side-dress-holes-compare-s2-chase.jpg](184147-side-dress-holes-compare-s2-chase.jpg) |
| 18:41:48 | [184148-side-dress-holes-compare-s2-cam.jpg](184148-side-dress-holes-compare-s2-cam.jpg) |
| 18:41:48 | [184148-side-dress-holes-compare-s2-l30.jpg](184148-side-dress-holes-compare-s2-l30.jpg) |
| 19:04:42 | [190442-terrain-grid-5m-tg5-bf-10m-c30-path-slope-binderswegle.jpg](190442-terrain-grid-5m-tg5-bf-10m-c30-path-slope-binderswegle.jpg) |
| 19:05:00 | [190500-terrain-grid-5m-tg5-bf-10m-c30-path-slope-albtal.jpg](190500-terrain-grid-5m-tg5-bf-10m-c30-path-slope-albtal.jpg) |
| 19:05:18 | [190518-terrain-grid-5m-tg5-bf-10m-c30-track-dobeltal-lowsun.jpg](190518-terrain-grid-5m-tg5-bf-10m-c30-track-dobeltal-lowsun.jpg) |
| 19:06:35 | [190635-terrain-grid-5m-tg5-bf-10m-c30-perf-ride.jpg](190635-terrain-grid-5m-tg5-bf-10m-c30-perf-ride.jpg) |
| 19:06:54 | [190654-terrain-grid-5m-tg5-bf-5m-c30-path-slope-binderswegle.jpg](190654-terrain-grid-5m-tg5-bf-5m-c30-path-slope-binderswegle.jpg) |
| 19:07:12 | [190712-terrain-grid-5m-tg5-bf-5m-c30-path-slope-albtal.jpg](190712-terrain-grid-5m-tg5-bf-5m-c30-path-slope-albtal.jpg) |
| 19:07:30 | [190730-terrain-grid-5m-tg5-bf-5m-c30-track-dobeltal-lowsun.jpg](190730-terrain-grid-5m-tg5-bf-5m-c30-track-dobeltal-lowsun.jpg) |
| 19:08:47 | [190847-terrain-grid-5m-tg5-bf-5m-c30-perf-ride.jpg](190847-terrain-grid-5m-tg5-bf-5m-c30-perf-ride.jpg) |
| 19:09:06 | [190906-terrain-grid-5m-tg5-bf-5m-c10-path-slope-binderswegle.jpg](190906-terrain-grid-5m-tg5-bf-5m-c10-path-slope-binderswegle.jpg) |
| 19:09:24 | [190924-terrain-grid-5m-tg5-bf-5m-c10-path-slope-albtal.jpg](190924-terrain-grid-5m-tg5-bf-5m-c10-path-slope-albtal.jpg) |
| 19:09:42 | [190942-terrain-grid-5m-tg5-bf-5m-c10-track-dobeltal-lowsun.jpg](190942-terrain-grid-5m-tg5-bf-5m-c10-track-dobeltal-lowsun.jpg) |
| 19:10:59 | [191059-terrain-grid-5m-tg5-bf-5m-c10-perf-ride.jpg](191059-terrain-grid-5m-tg5-bf-5m-c10-perf-ride.jpg) |
| 19:12:16 | [191216-terrain-grid-5m-tg5-bf-5m-c05-path-slope-binderswegle.jpg](191216-terrain-grid-5m-tg5-bf-5m-c05-path-slope-binderswegle.jpg) |
| 19:12:34 | [191234-terrain-grid-5m-tg5-bf-5m-c05-path-slope-albtal.jpg](191234-terrain-grid-5m-tg5-bf-5m-c05-path-slope-albtal.jpg) |
| 19:12:52 | [191252-terrain-grid-5m-tg5-bf-5m-c05-track-dobeltal-lowsun.jpg](191252-terrain-grid-5m-tg5-bf-5m-c05-track-dobeltal-lowsun.jpg) |
| 19:14:09 | [191409-terrain-grid-5m-tg5-bf-5m-c05-perf-ride.jpg](191409-terrain-grid-5m-tg5-bf-5m-c05-perf-ride.jpg) |
| 19:14:39 | [191439-terrain-grid-5m-compare-path-slope-binderswegle-10m-vs-5m.jpg](191439-terrain-grid-5m-compare-path-slope-binderswegle-10m-vs-5m.jpg) |
| 19:14:40 | [191440-terrain-grid-5m-compare-path-slope-albtal-10m-vs-5m.jpg](191440-terrain-grid-5m-compare-path-slope-albtal-10m-vs-5m.jpg) |
| 19:14:40 | [191440-terrain-grid-5m-compare-perf-ride-10m-vs-5m.jpg](191440-terrain-grid-5m-compare-perf-ride-10m-vs-5m.jpg) |
| 19:14:40 | [191440-terrain-grid-5m-compare-track-dobeltal-lowsun-10m-vs-5m.jpg](191440-terrain-grid-5m-compare-track-dobeltal-lowsun-10m-vs-5m.jpg) |
| 19:14:41 | [191441-terrain-grid-5m-compare-track-dobeltal-lowsun-clearance-4up.jpg](191441-terrain-grid-5m-compare-track-dobeltal-lowsun-clearance-4up.jpg) |
| 19:59:11 | [195911-side-dress-profile-before-s1-cam.jpg](195911-side-dress-profile-before-s1-cam.jpg) |
| 19:59:24 | [195924-side-dress-profile-before-s1-chase.jpg](195924-side-dress-profile-before-s1-chase.jpg) |
| 19:59:38 | [195938-side-dress-profile-before-s1-l30.jpg](195938-side-dress-profile-before-s1-l30.jpg) |
| 19:59:51 | [195951-side-dress-profile-before-s2-cam.jpg](195951-side-dress-profile-before-s2-cam.jpg) |
| 20:00:05 | [200005-side-dress-profile-before-s2-chase.jpg](200005-side-dress-profile-before-s2-chase.jpg) |
| 20:00:21 | [200021-side-dress-profile-before-s2-l30.jpg](200021-side-dress-profile-before-s2-l30.jpg) |
| 20:00:35 | [200035-side-dress-profile-after-s1-cam.jpg](200035-side-dress-profile-after-s1-cam.jpg) |
| 20:00:51 | [200051-side-dress-profile-after-s1-chase.jpg](200051-side-dress-profile-after-s1-chase.jpg) |
| 20:01:07 | [200107-side-dress-profile-after-s1-l30.jpg](200107-side-dress-profile-after-s1-l30.jpg) |
| 20:01:20 | [200120-side-dress-profile-after-s2-cam.jpg](200120-side-dress-profile-after-s2-cam.jpg) |
| 20:01:35 | [200135-side-dress-profile-after-s2-chase.jpg](200135-side-dress-profile-after-s2-chase.jpg) |
| 20:01:48 | [200148-side-dress-profile-after-s2-l30.jpg](200148-side-dress-profile-after-s2-l30.jpg) |
| 20:01:58 | [200158-side-dress-profile-compare-s1-cam.jpg](200158-side-dress-profile-compare-s1-cam.jpg) |
| 20:01:58 | [200158-side-dress-profile-compare-s1-chase.jpg](200158-side-dress-profile-compare-s1-chase.jpg) |
| 20:01:58 | [200158-side-dress-profile-compare-s1-l30.jpg](200158-side-dress-profile-compare-s1-l30.jpg) |
| 20:01:59 | [200159-side-dress-profile-compare-s2-cam.jpg](200159-side-dress-profile-compare-s2-cam.jpg) |
| 20:01:59 | [200159-side-dress-profile-compare-s2-chase.jpg](200159-side-dress-profile-compare-s2-chase.jpg) |
| 20:02:00 | [200200-side-dress-profile-compare-s2-l30.jpg](200200-side-dress-profile-compare-s2-l30.jpg) |
| 20:34:05 | [203405-one-world-e6-part2-before-one-world-about.jpg](203405-one-world-e6-part2-before-one-world-about.jpg) |
| 20:34:05 | [203405-one-world-e6-part2-before-one-world-featured.jpg](203405-one-world-e6-part2-before-one-world-featured.jpg) |
| 20:34:05 | [203405-one-world-e6-part2-before-one-world-where-to-ride-2.jpg](203405-one-world-e6-part2-before-one-world-where-to-ride-2.jpg) |
| 20:34:05 | [203405-one-world-e6-part2-before-one-world-where-to-ride.jpg](203405-one-world-e6-part2-before-one-world-where-to-ride.jpg) |
| 20:34:28 | [203428-scenes-one-world-where-to-ride-2.jpg](203428-scenes-one-world-where-to-ride-2.jpg) |
| 20:43:00 | [204300-gpx-gap-ask-host-gap-01-ask-ride-on.jpg](204300-gpx-gap-ask-host-gap-01-ask-ride-on.jpg) |
| 20:43:18 | [204318-gpx-gap-ask-host-gap-02-ask-end.jpg](204318-gpx-gap-ask-host-gap-02-ask-end.jpg) |
| 20:43:36 | [204336-gpx-gap-ask-host-gap-03-ask-part-2.jpg](204336-gpx-gap-ask-host-gap-03-ask-part-2.jpg) |
| 21:30:54 | [213054-gpx-gap-ask-host-gap-01-ask-ride-on.jpg](213054-gpx-gap-ask-host-gap-01-ask-ride-on.jpg) |
| 21:31:13 | [213113-gpx-gap-ask-host-gap-02-ask-end.jpg](213113-gpx-gap-ask-host-gap-02-ask-end.jpg) |
| 21:31:31 | [213131-gpx-gap-ask-host-gap-03-ask-part-2.jpg](213131-gpx-gap-ask-host-gap-03-ask-part-2.jpg) |
| 21:31:56 | [213156-gpx-gap-ask-host-gap-04-ride-end-at-gap.jpg](213156-gpx-gap-ask-host-gap-04-ride-end-at-gap.jpg) |
| 21:32:20 | [213220-gpx-gap-ask-host-gap-05-ride-part-2-start.jpg](213220-gpx-gap-ask-host-gap-05-ride-part-2-start.jpg) |
| 22:09:34 | [220934-side-dress-profile-5m-after-bw-chase.jpg](220934-side-dress-profile-5m-after-bw-chase.jpg) |
| 22:09:49 | [220949-side-dress-profile-5m-after-bw-high.jpg](220949-side-dress-profile-5m-after-bw-high.jpg) |
| 22:10:04 | [221004-side-dress-profile-5m-after-bw-side.jpg](221004-side-dress-profile-5m-after-bw-side.jpg) |
| 22:10:42 | [221042-side-dress-profile-5m-before-bw-chase.jpg](221042-side-dress-profile-5m-before-bw-chase.jpg) |
| 22:10:57 | [221057-side-dress-profile-5m-before-bw-high.jpg](221057-side-dress-profile-5m-before-bw-high.jpg) |
| 22:11:12 | [221112-side-dress-profile-5m-before-bw-side.jpg](221112-side-dress-profile-5m-before-bw-side.jpg) |
| 22:11:17 | [221117-side-dress-profile-5m-compare-bw-chase.jpg](221117-side-dress-profile-5m-compare-bw-chase.jpg) |
| 22:11:18 | [221118-side-dress-profile-5m-compare-bw-high.jpg](221118-side-dress-profile-5m-compare-bw-high.jpg) |
| 22:11:18 | [221118-side-dress-profile-5m-compare-bw-side.jpg](221118-side-dress-profile-5m-compare-bw-side.jpg) |
| 22:13:38 | [221338-side-dress-profile-5m-before-bw-chase.jpg](221338-side-dress-profile-5m-before-bw-chase.jpg) |
| 22:13:53 | [221353-side-dress-profile-5m-before-bw-high.jpg](221353-side-dress-profile-5m-before-bw-high.jpg) |
| 22:14:08 | [221408-side-dress-profile-5m-before-bw-side.jpg](221408-side-dress-profile-5m-before-bw-side.jpg) |
| 22:14:13 | [221413-side-dress-profile-5m-compare-bw-chase.jpg](221413-side-dress-profile-5m-compare-bw-chase.jpg) |
| 22:14:13 | [221413-side-dress-profile-5m-compare-bw-high.jpg](221413-side-dress-profile-5m-compare-bw-high.jpg) |
| 22:14:13 | [221413-side-dress-profile-5m-compare-bw-side.jpg](221413-side-dress-profile-5m-compare-bw-side.jpg) |
| 22:18:42 | [221842-one-world-e6-part2-before-one-world-about.jpg](221842-one-world-e6-part2-before-one-world-about.jpg) |
| 22:18:42 | [221842-one-world-e6-part2-before-one-world-featured.jpg](221842-one-world-e6-part2-before-one-world-featured.jpg) |
| 22:18:42 | [221842-one-world-e6-part2-before-one-world-where-to-ride.jpg](221842-one-world-e6-part2-before-one-world-where-to-ride.jpg) |
| 22:22:01 | [222201-one-world-e6-part2-after-one-world-about.jpg](222201-one-world-e6-part2-after-one-world-about.jpg) |
| 22:22:01 | [222201-one-world-e6-part2-after-one-world-featured.jpg](222201-one-world-e6-part2-after-one-world-featured.jpg) |
| 22:22:01 | [222201-one-world-e6-part2-after-one-world-offline-area-large.jpg](222201-one-world-e6-part2-after-one-world-offline-area-large.jpg) |
| 22:22:01 | [222201-one-world-e6-part2-after-one-world-offline-area.jpg](222201-one-world-e6-part2-after-one-world-offline-area.jpg) |
| 22:22:01 | [222201-one-world-e6-part2-after-one-world-where-to-ride.jpg](222201-one-world-e6-part2-after-one-world-where-to-ride.jpg) |
| 22:58:07 | [225807-one-world-e6-part2-before-one-world-about-2.jpg](225807-one-world-e6-part2-before-one-world-about-2.jpg) |
| 22:58:07 | [225807-one-world-e6-part2-before-one-world-where-to-ride-2.jpg](225807-one-world-e6-part2-before-one-world-where-to-ride-2.jpg) |
| 23:13:50 | [231350-9495f262-shot-wayland-one-world-about.jpg](231350-9495f262-shot-wayland-one-world-about.jpg) |
| 23:14:43 | [231443-9495f262-shot-wayland-one-world-offline-area.jpg](231443-9495f262-shot-wayland-one-world-offline-area.jpg) |
| 23:15:31 | [231531-9495f262-shot-wayland-one-world-offline-area-large.jpg](231531-9495f262-shot-wayland-one-world-offline-area-large.jpg) |
| 23:16:30 | [231630-9495f262-shot-wayland-one-world-about-2.jpg](231630-9495f262-shot-wayland-one-world-about-2.jpg) |
| 23:21:31 | [232131-one-world-e6-part2-compare-where-to-ride-page1.jpg](232131-one-world-e6-part2-compare-where-to-ride-page1.jpg) |
| 23:21:32 | [232132-one-world-e6-part2-compare-about-this-place-page1.jpg](232132-one-world-e6-part2-compare-about-this-place-page1.jpg) |
| 23:21:32 | [232132-one-world-e6-part2-compare-about-this-place-page2.jpg](232132-one-world-e6-part2-compare-about-this-place-page2.jpg) |
| 23:21:32 | [232132-one-world-e6-part2-compare-featured-places.jpg](232132-one-world-e6-part2-compare-featured-places.jpg) |
| 23:21:32 | [232132-one-world-e6-part2-compare-where-to-ride-page2.jpg](232132-one-world-e6-part2-compare-where-to-ride-page2.jpg) |
