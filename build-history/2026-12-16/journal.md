# OCW build diary – day 36, 2026-12-16

83 commits (36 merges), +16937 / −892 lines, 279 images, 5 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:15 | `6ce94006` (merge) | Merge ride-gpx-export: every saved ride also gets a GPX file next to its FIT (spec 10.04) |
| 01:15 | `a9424644` | Show file paths privacy-safe: home as ~, data dir as <data>, URLs without user info (spec 10.04) |
| 01:17 | `4b0b0d92` | fmt |
| 01:22 | `e7761ab0` | shown: flatten the root loop (clippy) |
| 01:25 | `2fa3fa4b` | shown::spec: a local path shows only its last two parts |
| 01:28 | `f07bc5ba` | The browser page's config names its route library (routes): ?routes= first, then config.json, then the default (spec 10.04) |
| 01:28 | `eb99fcd9` | fmt |
| 01:39 | `833f2a08` | query_value is wasm-only |
| 01:57 | `5c6e1fb2` | shown test: the spec shortens a deep home path |
| 02:15 | `c2260546` | merge-check: the voice clippy is its own part, planned on marge or the Mac (clang-21); a missing toolchain fails clearly |
| 02:24 | `849deb95` | GPX routes on streamed worlds: imported onto only the blocks they cross, cut where they leave the world, stripped to the track, trimmed near home, kept for rematching (decided 2026-12-15, G1-G4, G6; spec 2.7, 10.06) |
| 02:42 | `05e97c94` | The 3D views and the warm-up wait for Bevy's mesh bindings: no "module not found" at the start (spec 10.06) |
| 02:48 | `ba75bd1e` (merge) | Merge studio-safe-paths: the apps show file paths privacy-safe (spec 10.05) |
| 02:59 | `ca5d7c11` (merge) | Merge web-config-routes: the browser page's config names its route library (spec 10.05) |
| 03:04 | `658edde5` | Library routes round-trip: a route's exported GPX matches back onto the same edges (spec 10.05) |
| 03:48 | `ebdce867` (merge) | Merge route-gpx-roundtrip: library routes round-trip; the matcher keeps one-way roads as ridden (spec 10.05) |
| 07:09 | `3ec6cbf6` (merge) | Merge origin/main into merge/route-gpx-roundtrip |
| 07:09 | `24842d9b` | Spec: this feature's references are 10.06 |
| 07:56 | `af7c0040` | ride.import-gpx: the package-only helpers are test-only now (clippy dead code) |
| 07:56 | `2e3253da` (merge) | Merge origin/main into merge/ride-gpx-export; GPX row is spec 10.06 |
| 09:04 | `e72c606c` (merge) | Merge origin/main into merge/ride-gpx-export; GPX row is spec 10.07 |
| 09:31 | `5d0d0861` (merge) | Merge origin/main into merge/studio-safe-paths (the row is 10.07) |
| 10:00 | `1f25c2ae` (merge) | Merge web-shader-module-fix: the 3D views wait for Bevy's mesh bindings, no 'module not found' at the start (spec 10.07) |
| 10:07 | `2f5837e9` (merge) | Merge gpx-grid-import: GPX routes on streamed worlds, imported onto only the blocks they cross (spec 10.07) |
| 10:20 | `e9854306` (merge) | Merge origin/main into merge/studio-safe-paths (the row is 10.08) |
| 10:38 | `1affb34f` (merge) | Merge origin/main into merge/web-shader-module-fix |
| 11:00 | `9bb40a9f` (merge) | Merge origin/main into merge/gpx-grid-import; this row is spec 10.08 |
| 11:39 | `7fc31bd9` (merge) | Merge origin/main into merge/web-shader-module-fix |
| 12:01 | `10240bb8` (merge) | Merge origin/main into merge/gpx-grid-import; this row is spec 10.09 |
| 12:44 | `4f348b87` (merge) | Merge origin/main into merge/gpx-grid-import; this row is spec 10.10 |
| 13:45 | `07f0c4fd` | Windows catch-up tests the commit it names: forced, verified checkout; fail hard (spec 10.11) |
| 14:14 | `61d9e1c1` | Host a ride from a GPX on the desktop: import, preview, host; joiners may save the route (spec 2.7 stage 2, G5; v10.11) |
| 14:25 | `eee8eabe` | Import a GPX in the browser: preview, ride, kept in the page (spec 2.7 stage 3, v10.11) |
| 14:31 | `2e6780af` | Waiting for a ride's room: the join answer tells a planned ride's times and how many wait (spec 6.2, R1 - R5, stage 1) |
| 15:33 | `ae4007c8` | Fixed: a hosted ride's uploaded route is taken from the server, not looked up by name |
| 15:50 | `fe81fb68` (merge) | Merge gpx-host-desktop: host a ride from a GPX on the desktop; joiners may save the route (spec 10.11) |
| 15:54 | `6c07408d` | Waiting card for a ride's room: countdown, auto-join, clear end states (browser, stages 2-3) |
| 15:54 | `b02c939e` (merge) | Merge origin/main into room-wait-web |
| 15:55 | `c52bf24f` | Waiting card for a ride's room: countdown, auto-join, clear end states – spec 10.12 |
| 16:11 | `c5155bdb` | Join info test: route_from_server left out or marked |
| 16:14 | `23e6e381` (merge) | Merge fix-windows-catchup-checkout: the Windows catch-up tests the commit it names (spec 10.12) |
| 16:17 | `e8a941fb` | test-web-gpx: shoot the ride once the start cover is off (spec 2.7 stage 3) |
| 16:47 | `ca0b9a0c` | Reset camera view after: 2 s, 10 s, 20 s, 30 s or never (default never), the same for every input; the reset brings back the direction and the zoom |
| 17:03 | `242b7523` | Route texts keep a '#' in the route's name (an uploaded GPX's title) |
| 17:03 | `f2aefcd2` | Spec 10.11: the route text's name keeps '#' |
| 17:24 | `0c76211f` (merge) | Merge room-wait-server: the join answer tells a planned ride's times and how many wait (spec 10.13) |
| 17:25 | `c1311a95` | Waiting card: the server's ride kinds group, race, tt in words (Group ride, Race, Time trial) |
| 19:26 | `d33f6654` (merge) | Merge room-wait-web: a waiting card with countdown and auto-join for a ride's room (spec 10.14) |
| 19:26 | `e1ce9fa3` (merge) | Merge gpx-import-web: import a GPX in the browser, preview, ride, kept in the page (spec 10.14) |
| 19:26 | `ca2b8fe0` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.14 |
| 19:41 | `911bf652` (merge) | Merge camera-reset-after: Reset camera view after 2s/10s/20s/30s/never (spec 10.14) |
| 19:51 | `55d44021` (merge) | Merge fix-hosted-route-from-server: a hosted ride's uploaded route comes from the server, not a name lookup (spec 10.15) |
| 20:35 | `089015a3` (merge) | Merge main into merge/camera-reset-after |
| 20:44 | `52a2b7bc` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.15 |
| 21:11 | `43270d88` | Web perf diagnostics: draws by kind in the 2 s log; web-lean-grid.py --grid for a solo grid ride |
| 21:16 | `5924fa9a` | Fix: web-preview-site passes a build id, so the page log shows the build (spec 10.16) |
| 21:25 | `93584b85` | Release 0.2.13 |
| 21:25 | `93d5eb06` (merge) | Merge main into merge/camera-reset-after |
| 21:26 | `e462f00a` | scripts/web-grid-firefox.py: the solo grid ride in Playwright's Firefox |
| 21:38 | `3a299344` | build-web.sh WEB_KEEP_NAMES; web-lean-grid.py --cpu-profile |
| 21:43 | `d1279d2d` | PC VR from Linux to a Meta Quest through WiVRn: make deps-vr-wivrn, scripts/vr-wivrn.sh, make test-vr-wivrn (spec 14 Phase 11, 11K) |
| 21:53 | `a55fbb91` | WebGL 2 frame: no per-mesh metadata uniform buffers (vendored bevy_render), cheaper wheel contacts, WorldSet::owner without the polygon test for one member, the logged power is the ridden one; entity census in the 2 s log |
| 21:59 | `5c6d09a7` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.16 |
| 22:04 | `bc02dd1e` | Ground detail chunks wait as bare placeholders: no visibility components until their meshes come (17,600 entities the visibility systems walked every frame) |
| 22:12 | `5ae8977b` (merge) | Merge fix-site-build-id: web-preview-site passes a build id (spec 10.16) |
| 22:13 | `98fea65a` | Photographer: a planning round is scored one spot a frame in the apps (no 0.2 - 0.6 s frame every 5 s) |
| 22:24 | `02bcdca3` | Spec 10.16: the browser's WebGL 2 frame (10G Draws by kind); vendor README: the allocator change; web-lean-grid.py --time, the 10 s shot after the cover |
| 22:39 | `83de7b08` | Web session test: at 0 W the rider may roll; compare the held and the ridden speed |
| 22:57 | `266d8c6d` (merge) | Merge main into merge/camera-reset-after |
| 23:02 | `a559e044` | Fixed: the browser's menu hover and camera drag need no keyboard focus on the canvas (spec 10.16) |
| 23:05 | `7781ee95` | vr-wivrn.sh: WiVRn is found and run with the account's own XDG dirs; OCW_VR_FRESH=DIR gives only ocw-desktop fresh dirs (spec 11K) |
| 23:10 | `a5caa217` | README: the latest release is v0.2.13 |
| 23:17 | `f2b61a39` | --vr decides the start: a local ride, no start question in the headset (spec 14 Phase 11, 11K) |
| 23:21 | `7f8d3d9f` | Fixed: the browser's pointer at a capped pixel ratio lands where it is drawn (Firefox keeps the device's pixels) |
| 23:24 | `e08e36a5` | Spec 11K: the first WiVRn ride worked and made the user motion-sick – comfort in VR is a topic |
| 23:28 | `7c9de932` (merge) | Merge vr-wivrn-linux: PC VR from Linux to a Meta Quest through WiVRn (spec 10.16) |
| 23:29 | `d7e1e203` (merge) | Merge origin/main into merge/gpx-import-web; this row stays spec 10.16 |
| 23:35 | `4214f175` | Photographer: collapsed if (clippy) |
| 23:49 | `695fc334` (merge) | Merge main into merge/camera-reset-after |
| 23:50 | `b10e36c9` (merge) | Merge web-webgl2-stutter: smoother browser app on WebGL 2 (spec 10.17) |
| 23:51 | `53623ab8` | Browser pointer: the factor from the canvas also without an override; spec 10.16 row; test script hardening |
| 23:57 | `1b1d074f` | Spec 10.17: VR runtime chosen by a setting vr.runtime (11E Q18 (b), decided 2026-12-16); planned, not built |
| 23:58 | `477983db` (merge) | Merge main into merge/vr-wivrn-linux: renumber the WiVRn rows to 10.17 / 10.18 (spec 10.17) |

## Builds and build servers

211 build/test runs on the build machines, 119.6 h in total, 29 failed; 1439 server samples; cargo compiled 49885 crates in 43.3 h, 17.5 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 3 | 3.6 | 2.7 | 670 | 0.0 | 0 | 99% |
| leela | 46 | 36.8 | 10.0 | 6141 | 1.0 | 11 | 49% |
| macos | 29 | 4.7 | 1.6 | 5229 | 1.0 | 6 | 100% |
| marge | 133 | 74.6 | 29.0 | 37845 | 15.5 | 12 | 100% |

Failed runs:

- 01:15 macos: `cargo fmt --all --check && cargo test -p ocw-worldstore shown && cargo clippy -p` (exit 1, log `build-log/011538-macos-59816.log`)
- 01:17 macos: `cargo fmt --all --check && cargo test -p ocw-worldstore shown && cargo clippy -p` (exit 101, log `build-log/011758-macos-62921.log`)
- 01:23 marge: `F=$HOME/tmp/ssp-fresh; rm -rf $F; mkdir -p $F/cfg $F/data $F/home; GRID=$HOME/sr` (exit 2, log `build-log/012341-marge-70926.log`)
- 01:22 marge: `python3 scripts/test-remote-web.py --url https://ocw-test.newk.it:44433/ride/ --` (exit 1, log `build-log/012258-marge-69870.log`)
- 01:28 macos: `cargo fmt --all --check && cargo test -p ocw-web page_config && cargo check -p o` (exit 1, log `build-log/012825-macos-85131.log`)
- 01:31 marge: `make check` (exit 2, log `build-log/013157-marge-89955.log`)
- 01:37 marge: `make check` (exit 2, log `build-log/013703-marge-96161.log`)
- 02:26 leela: `bash data/gpx-pics/pics.sh` (exit 2, log `build-log/022616-leela-216215.log`)
- 02:34 leela: `bash data/gpx-pics/pics.sh` (exit 2, log `build-log/023456-leela-226646.log`)
- 02:48 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/024817-leela-249042.log`)
- 04:51 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 143, log `build-log/045133-leela-505461.log`)
- 07:09 leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 143, log `build-log/070912-leela-765676.log`)
- 00:15 leela: `make check` (exit 143, log `build-log/001554-leela-4062808.log`)
- 02:42 leela: `make check > /tmp/wsm-check.log 2>&1; echo EXIT=$?; grep -E "^test result|FAILED` (exit 143, log `build-log/024242-leela-236527.log`)
- 02:45 leela: `make check > ~/tmp/gpx-make-check.log 2>&1; echo EXIT=$?; grep -E "^e` (exit 143, log `build-log/024559-leela-242291.log`)
- 14:27 macos: `cargo fmt --all -- --check && cargo clippy -p ocw-server --all-targets -- -D war` (exit 101, log `build-log/142716-macos-1753966.log`)
- 14:25 marge: `make test-web-gpx && make test-web-gpx GPU=webgl2` (exit 2, log `build-log/142533-marge-1751415.log`)
- 14:30 macos: `OCW_BLESS_ROOM_WAIT=1 cargo test -p ocw-client --lib room_wait 2>&1 | tail -30 &` (exit 1, log `build-log/143022-macos-1757953.log`)
- 13:45 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/134526-marge-1644873.log`)
- 15:34 macos: `cargo fmt --all --check && cargo test -p ocw-protocol join && cargo test -p ocw-` (exit 101, log `build-log/153409-macos-1886688.log`)
- 15:34 marge: `cargo test -p ocw-server -- a_rooms_ route_text join && cargo test -p ocw-web --` (exit 101, log `build-log/153409-marge-1886717.log`)
- 16:11 marge: `cargo test -p ocw-server -- a_rooms_ route_text join && cargo test -p ocw-web --` (exit 101, log `build-log/161105-marge-1995115.log`)
- 16:22 marge: `cargo clippy -p ocw-client -p ocw-ui -p ocw-map -p ocw-world -p ocw-worldstore -` (exit 101, log `build-log/162234-marge-2072380.log`)
- 17:09 marge: `cargo clippy -p ocw-client -p ocw-ui -p ocw-map -p ocw-world -p ocw-worldstore -` (exit 101, log `build-log/170900-marge-2126673.log`)
- 21:24 marge: `OCW_AUDIO=off ~/.cache/ocw/playwright-venv/bin/python scripts/test-web-pointer.p` (exit 1, log `build-log/212417-marge-2724035.log`)
- 22:24 leela: `export XDG_CONFIG_HOME=$HOME/tmp/ocw-vr-fresh/config XDG_DATA_HOME=$HOME/tmp/ocw` (exit 1, log `build-log/222404-leela-2809211.log`)
- 22:24 leela: `cargo build --release -p ocw-desktop --features vr && F=$HOME/tmp/ocw-vr-fresh &` (exit 1, log `build-log/222444-leela-2810191.log`)
- 22:25 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/222501-leela-2812351.log`)
- 22:25 marge: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes` (exit 1, log `build-log/222501-marge-2812352.log`)

Longest runs:

- 460 min on leela: `make check`
- 313 min on leela: `make check > /tmp/wsm-check.log 2>&1; echo EXIT=$?; grep -E "^test result|FAILED`
- 310 min on leela: `make check > ~/tmp/gpx-make-check.log 2>&1; echo EXIT=$?; grep -E "^e`
- 200 min on leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`
- 184 min on leela: `ocw_rc=0; ocw_s=$(date +%s); ( make test-wasm ); ocw_x=$?; echo "@@step wasm/tes`

## Token usage

467.7 M tokens in 2,812 model messages (output 1.4 M, cache reads 443.0 M, cache writes 23.3 M, uncached input 6 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 269.5 M | 749 k | 1,588 |
| Planning & spec | 75.5 M | 290 k | 419 |
| UI & menus | 49.8 M | 134 k | 245 |
| Build, release & infra | 31.6 M | 90 k | 247 |
| Worlds & terrain | 28.4 M | 85 k | 206 |
| Multiplayer & server | 10.3 M | 47 k | 97 |
| Art project | 2.5 M | 5 k | 10 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Web: Firefox WebGL2 stutter | Other | 52.9 M | 117 k |
| agent: Web: menu clicks + camera drag | UI & menus | 46.4 M | 126 k |
| agent: GPX stage 2: desktop Host a ride | Other | 41.0 M | 125 k |
| agent: GPX stage 3: browser import | Planning & spec | 41.0 M | 139 k |
| agent: Fix hosted GPX route not found | Worlds & terrain | 20.1 M | 61 k |
| agent: Prepare WiVRn on marge + leela | Other | 19.4 M | 76 k |
| agent: GPX import core on grids | Other | 17.4 M | 22 k |
| coordination: automerge on | Other | 16.8 M | 26 k |
| agent: Browser shader module-not-found error | Planning & spec | 15.5 M | 58 k |
| agent: Camera: reset view after setting | Other | 15.3 M | 61 k |
| agent: Merge gpx-import-web | Other | 15.1 M | 52 k |
| agent: Library GPX round-trip match failures | Other | 14.0 M | 79 k |
| coordination: change the 1s reset value to 2s, then write to spec and build | Build, release & infra | 12.6 M | 30 k |
| coordination: i've connected it on leela | Other | 11.8 M | 11 k |
| agent: Room waiting: browser card | Planning & spec | 11.7 M | 79 k |
| coordination: stop all the jobs on leela and start over on marge | Other | 10.8 M | 28 k |
| agent: Studio: hide home paths in panel | Other | 7.9 M | 27 k |
| agent: Fix windows-catchup checkout check | Build, release & infra | 7.5 M | 25 k |
| agent: Day video 2026-12-15 | Other | 7.2 M | 17 k |
| coordination: vr ride worked on leela, i stopped now testing bc it made me sick | Planning & spec | 5.6 M | 7 k |
| coordination: i see nothing inside the headset / no app running apart from wivr | Other | 5.6 M | 7 k |
| agent: Room waiting: server answer + spec | Multiplayer & server | 5.5 M | 32 k |
| coordination: yes | Other | 5.0 M | 10 k |
| agent: Release 0.2.13 | Build, release & infra | 4.9 M | 16 k |
| agent: Merge studio-safe-paths | Other | 3.7 M | 11 k |
| agent: Merge faster-merge-checks | Other | 3.3 M | 14 k |
| coordination: from the archive on deb - do the images and videos go to ocw-art gallery, too, o… | Other | 3.2 M | 4 k |
| agent: Merge web-shader-module-fix | Other | 2.6 M | 8 k |
| coordination | Art project | 2.5 M | 5 k |
| coordination: can you cleanup old and merged worktrees on leela? | Worlds & terrain | 2.3 M | 4 k |
| coordination: i tried a ride with a custom gpx and i get the error message that it was not fou… | Other | 2.3 M | 4 k |
| agent: Merge ride-gpx-export | Other | 2.2 M | 8 k |
| agent: Merge route-gpx-roundtrip | Worlds & terrain | 2.2 M | 7 k |
| agent: Merge camera-reset-after | Other | 2.1 M | 9 k |
| agent: Browser: config.json routes key | Worlds & terrain | 2.0 M | 9 k |
| agent: Merge gpx-grid-import | Other | 1.8 M | 7 k |
| coordination: planning: in game: make a configure option (link in menu) that controls if the c… | UI & menus | 1.8 M | 3 k |
| agent: Merge vr-wivrn-linux | Planning & spec | 1.6 M | 7 k |
| agent: Merge fix-hosted-route-from-server | Multiplayer & server | 1.5 M | 7 k |
| coordination: what about the whitespaces in the filename? would they have to be escaped/transl… | Other | 1.5 M | 2 k |

## CO2 footprint (estimate)

**≈ 13 kg CO2e (2.7–70)** – about as much as charging a phone 2,000 times. 35 kWh (10.0–156). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 30 | 11 | 1.7–67 |
| Build machines and coordinator | 5.0 | 1.7 | 0.93–3.3 |
| **Total** | 35 | 13 | 2.7–70 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 3.6 busy | 0.47 | 0.16 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 10.4 busy | 0.78 | 0.27 |
| macos | 3.7 busy | 0.11 | 0.038 |
| marge | 20.3 busy | 3.1 | 1.0 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 6.4 (0.97–38) |
| Planning & spec | 1.9 (0.30–11) |
| UI & menus | 1.2 (0.17–6.9) |
| Worlds & terrain | 0.82 (0.15–4.4) |
| Build, release & infra | 0.74 (0.11–4.4) |
| Multiplayer & server | 0.26 (0.041–1.5) |
| Art project | 0.042 (0.003–0.30) |

## Prompts

28 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 07:55 | stop all the jobs on leela and start over on marge |
| 14:18 | when i try to join a room which is not open, i get the error message that the room (here: ride-7) not exists. do planning so that we could g |
| 14:18 | [pasted page log left out] |
| 14:23 | R1: a, R2: show both times, but wait for the opening of the room and join then, R3: b, R4: a, R5: b |
| 14:23 | yes |
| 15:25 | i tried a ride with a custom gpx and i get the error message that it was not found: [pasted page log left out] |
| 15:28 | what about the whitespaces in the filename? would they have to be escaped/translated to %20? |
| 15:39 | planning: in game: make a configure option (link in menu) that controls if the camera view stays or is being reset after a while. make it co |
| 15:41 | C1: never, c2: b, c3: b, C4: a, where is the in-ride quick menu? |
| 15:41 | change the 1s reset value to 2s, then write to spec and build |
| 21:06 | there is still a stutter in the webapp, and not all things are clickable, especially in the menu. camera view cant be changed. [pasted page  |
| 21:10 | use leela for building |
| 21:15 | can you roll out a new server and webapp on the ocw-test? |
| 21:24 | can you bump the version and build a new release? |
| 21:25 | which bevy version do we use? |
| 21:25 | what about the xr part? version? |
| 21:26 | for meta link, do we need a windows app or could we stream from a linux machine, too? |
| 21:28 | can you prepare the WiVRn solution, both on marge and on leela? |
| 21:44 | can you cleanup old and merged worktrees on leela? |
| 22:01 | from the archive on deb - do the images and videos go to ocw-art gallery, too, or how/who does take care of that? |
| 22:20 | i've installed WiVRn on the quest. can you start the server on marge and leela? |
| 22:23 | i've connected it on leela |
| 23:11 | i see nothing inside the headset / no app running apart from wivr |
| 23:23 | vr ride worked on leela, i stopped now testing bc it made me sick |
| 23:52 | which link to use to get streamed world in ocw-studio? |
| 23:53 | Q18 b |
| 23:54 | whats the implication of moving the tag? which tag? |
| 23:59 | move the tag to match the release commit id |

## Features

14 spec versions added, 14 landed by a merge; 0 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 10.05 | The browser page's config names its route library | 07:09 `3ec6cbf6` (merge) | – |
| 10.06 | Library routes round-trip | 07:09 `3ec6cbf6` (merge) | – |
| 10.07 | Every saved ride also gets a GPX file next to its FIT | 11:00 `9bb40a9f` (merge) | – |
| 10.08 | The apps show file paths privacy-safe | 12:01 `10240bb8` (merge) | – |
| 10.09 | The 3D views and the warm-up wait for Bevy's mesh bindings | 12:44 `4f348b87` (merge) | ok at 13:56, 2 suites, 4 passed, 1 failed (commit) |
| 10.10 | GPX routes on streamed worlds | 12:44 `4f348b87` (merge) | ok at 13:56, 2 suites, 4 passed, 1 failed (commit) |
| 10.11 | Host a ride from a GPX on the desktop | 15:50 `fe81fb68` (merge) | ok at 18:20, 13 suites, 1322 passed, 0 failed (commit) |
| 10.12 | Windows catch-up tests the commit it names | 16:14 `23e6e381` (merge) | – |
| 10.13 | Waiting for a ride's room | 17:24 `0c76211f` (merge) | – |
| 10.14 | Waiting card for a ride's room | 19:26 `d33f6654` (merge) | – |
| 10.15 | Fixed: a hosted ride's uploaded route is taken from the server, not looked up by name | 19:51 `55d44021` (merge) | ok at 17:03, 21 suites, 65 passed, 0 failed (commit) |
| 10.16 | Reset camera view after | 23:58 `477983db` (merge) | – |
| 10.17 | PC VR from Linux to a Meta Quest through WiVRn on marge and leela | 23:58 `477983db` (merge) | – |
| 10.18 | VR runtime chosen by a setting | 23:58 `477983db` (merge) | – |

Releases:

- 23:10 v0.2.13 (pre-release)

## Agent jobs

53 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| ride-gpx-export | gpx1 | 00:14 | 00:14 | reported |  |  |
| merge-ride-gpx-export | a64fdd2c | 00:15 | 10:09 | merged |  |  |
| studio-safe-paths | a595523a | 01:14 | 10:06 | reported |  |  |
| studio-safe-paths | studio-s | 01:14 | 02:47 | reported |  |  |
| web-shader-module-fix | agent-a6 | 01:27 | 09:59 | reported |  |  |
| web-config-routes | a08b1f19 | 01:27 | 02:59 | reported |  |  |
| web-shader-module-fix | a6910ee4 | 01:27 | 10:00 | reported |  |  |
| route-gpx-roundtrip | a75968f4 | 02:17 | 10:06 | reported |  |  |
| route-gpx-roundtrip | agent-a7 | 02:17 | 03:47 | reported |  |  |
| faster-merge-checks | a09b1798 | 02:18 | 02:18 | merged |  |  |
| merge-studio-safe-paths | adfe2ca3 | 02:47 | 11:21 | merged |  |  |
| merge-web-config-routes | adea6f78 | 02:59 | 10:06 | merged |  |  |
| merge-route-gpx-roundtrip | a59a8a76 | 03:47 | 08:23 | merged |  |  |
| web-config-routes | merge-co | 05:38 | 05:38 | merged |  |  |
| merge-web-shader-module-fix | affaab4c | 10:00 | 12:23 | merged |  |  |
| gpx-grid-import | agent-a4 | 10:04 | 19:24 | reported |  |  |
| merge-web-stutter-warmup | coordina | 10:05 | 10:05 | merged |  |  |
| gpx-grid-import | a43299d5 | 10:06 | 10:06 | reported |  |  |
| ride-gpx-export | af81502f | 10:06 | 10:06 | reported |  |  |
| merge-studio-grid-signing | ae9f24c9 | 10:06 | 10:06 | merged |  |  |
| faster-merge-checks | a42d2ea3 | 10:06 | 10:06 | reported |  |  |
| merge-dashboard-grid-routes | ac7ecf70 | 10:06 | 10:06 | merged |  |  |
| merge-web-stutter-warmup | a5e5a8af | 10:06 | 10:06 | merged |  |  |
| webgl-pipeline-warmup | a6ad84c8 | 10:06 | 10:06 | reported |  |  |
| Browser stutter: far-view churn and Firefox tiles | ac1ea2ad | 10:06 | 10:06 | reported |  |  |
| merge-gpx-grid-import | a615e86d | 10:06 | 13:03 | merged |  |  |
| web-shader-module-fix | merge-ag | 12:22 | 12:22 | merged |  |  |
| gpx-host-desktop | a4541cff | 13:03 | 16:13 | merged |  |  |
| gpx-import-web | a56f5b63 | 13:03 | 16:18 | reported |  |  |
| fix-windows-catchup-checkout | a6766196 | 13:44 | 16:13 | reported |  |  |
| room-wait-server | ad3dd03b | 14:24 |  | started |  |  |
| room-wait-web | a4d16aa6 | 14:24 | 19:49 | reported |  |  |
| fix-hosted-route-from-server | aecb263f | 15:25 | 19:50 | reported |  |  |
| camera-reset-after | a368738e | 15:42 | 19:49 | reported |  |  |
| merge-gpx-host-desktop | ada2c770 | 15:50 | 15:51 | merged |  |  |
| merge-fix-windows-catchup-checkout | a3e618a1 | 16:13 | 17:24 | merged |  |  |
| gpx-import-web | agent-a5 | 16:17 | 16:17 | reported |  |  |
| merge-gpx-import-web | a246428e | 16:18 |  | started |  |  |
| room-wait-server | agent-ad | 17:23 | 17:23 | reported |  |  |
| merge-room-wait-server | a5d32adf | 17:24 | 19:25 | merged |  |  |
| merge-room-wait-web | ad1b63b0 | 19:25 | 19:49 | merged |  |  |
| merge-camera-reset-after | a2f4c46b | 19:40 | 23:50 | merged |  |  |
| fix-hosted-route-from-server | agent-ae | 19:49 | 19:49 | reported |  |  |
| merge-fix-hosted-route-from-server | a720d409 | 19:50 | 20:57 | merged |  |  |
| fix-web-pointer-firefox | a409beb2 | 21:07 |  | started |  |  |
| web-webgl2-stutter | af1aa379 | 21:07 | 23:50 | reported |  |  |
| fix-site-build-id | a29fe1b2 | 21:16 | 22:14 | merged |  |  |
| release-0.2.13 | a015f015 | 21:24 | 23:12 | reported |  |  |
| vr-wivrn-linux | a0425957 | 21:28 | 23:27 | reported |  |  |
| Browser WebGL 2 stutter | agent-af | 22:38 | 22:38 | reported |  |  |
| release-0.2.13 | release- | 23:12 | 23:12 | reported |  |  |
| merge-vr-wivrn-linux | a7e4e479 | 23:27 |  | started |  |  |
| merge-web-webgl2-stutter | a8aefe11 | 23:50 |  | started |  |  |

## Incidents

256 collected (disk-full 3, janitor-delete 220, machine-offline 11, machine-online 10, runs-failed 1, unit-failed 11), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:19 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a3b9cf0b40cbf0ccc/ (0.0 GB) |
| 00:19 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a61e55158bce4740b/ (0.0 GB) |
| 00:43 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 01:00 | janitor-delete | macos | janitor delete OCW-worktree-agent-ab090b0d1b54be82f/target (2.4 GB) |
| 01:16 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 01:17 | machine-online | Win11Builder | Win11Builder back online |
| 02:37 | disk-full | macos | disk home on macos at 90 % |
| 02:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-ab090b0d1b54be82f/target (10.1 GB) |
| 02:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-cgnu9gf3 (0.1 GB) |
| 02:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-ui0lrh9t (0.1 GB) |
| 02:48 | janitor-delete | marge | janitor delete OCW/target (7.5 GB) |
| 03:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:27 | machine-online | Win11Builder | Win11Builder back online |
| 03:37 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:47 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:01 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 04:05 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:35 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:45 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:48 | janitor-delete | marge | janitor delete OCW/target (0.0 GB) |
| 05:01 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 05:38 | janitor-delete | marge | janitor delete OCW-web-config-routes/target (54.3 GB) |
| 05:38 | janitor-delete | macos | janitor delete OCW-web-config-routes/target (8.6 GB) |
| 05:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-nqk33hyy (0.1 GB) |
| 05:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-uxnlugiz (0.1 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-f_9w_r7f (0.1 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-gpa57u0n (0.5 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-prrragf1 (0.6 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-tex2w60t (0.6 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-txmddvoi (0.1 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-up7eq8gu (0.6 GB) |
| 06:48 | janitor-delete | marge | janitor delete tmp/ocw-chromium-v5c7tolb (0.0 GB) |
| 07:58 | machine-offline | leela | leela unreachable (no route to host) |
| 08:23 | janitor-delete | macos | janitor delete OCW-route-gpx-roundtrip/target (9.3 GB) |
| 08:23 | janitor-delete | marge | janitor delete OCW-route-gpx-roundtrip/target (57.7 GB) |
| 10:07 | janitor-delete | marge | janitor delete OCW-ride-gpx-export/target (67.7 GB) |
| 10:07 | janitor-delete | macos | janitor delete OCW-ride-gpx-export/target (8.6 GB) |
| 10:07 | janitor-delete | marge | janitor delete OCW-merge-ride-gpx-export/target (0.0 GB) |
| 10:07 | janitor-delete | macos | janitor delete OCW-merge-ride-gpx-export/target (1.9 GB) |
| 10:09 | janitor-delete | Win11Builder | janitor delete OCW-merge-ride-gpx-export/target (22.0 GB) |
| 10:49 | janitor-delete | marge | janitor delete OCW/target (2.8 GB) |
| 11:21 | janitor-delete | macos | janitor delete OCW-studio-safe-paths/target (2.6 GB) |
| 11:21 | janitor-delete | marge | janitor delete OCW-studio-safe-paths/target (64.4 GB) |
| 12:22 | janitor-delete | macos | janitor delete OCW-web-shader-module-fix/target (14.4 GB) |
| 12:22 | janitor-delete | marge | janitor delete OCW-web-shader-module-fix/target (76.2 GB) |
| 13:02 | janitor-delete | macos | janitor delete OCW-gpx-grid-import/target (3.5 GB) |
| 13:02 | janitor-delete | marge | janitor delete OCW-gpx-grid-import/target (72.9 GB) |
| 13:03 | janitor-delete | macos | janitor delete OCW-worktree-agent-ace6db7c90512ad26/ (0.0 GB) |
| 13:28 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 13:29 | machine-online | Win11Builder | Win11Builder back online |
| 14:57 | janitor-delete | marge | janitor delete OCW/target (2.2 GB) |
| 15:06 | janitor-delete | macos | janitor delete OCW-worktree-agent-a168816fc82c593b6/ (0.0 GB) |
| 15:08 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 15:09 | machine-online | Win11Builder | Win11Builder back online |
| 15:51 | janitor-delete | macos | janitor delete OCW-gpx-host-desktop/target (9.3 GB) |
| 15:51 | janitor-delete | marge | janitor delete OCW-gpx-host-desktop/target (92.0 GB) |
| 15:57 | janitor-delete | marge | janitor delete OCW-worktree-agent-a27713f638bb613b6/ (0.0 GB) |
| 16:07 | janitor-delete | macos | janitor delete OCW-worktree-agent-af90ba62625f72284/ (0.0 GB) |
| 16:09 | disk-full | macos | disk home on macos at 90 % |

## Media

| Time | File |
|---|---|
| 00:20:12 | [002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-before.png](002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-before.png) |
| 00:20:12 | [002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-dragged.png](002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-dragged.png) |
| 00:20:12 | [002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-wheel.png](002012-web-pointer-firefox-leela-before-firefox-1.25-medium-camera-wheel.png) |
| 01:25:59 | [012559-studio-safe-paths-studio-grid-after.jpg](012559-studio-safe-paths-studio-grid-after.jpg) |
| 01:26:44 | [012644-studio-safe-paths-studio-grid-before.jpg](012644-studio-safe-paths-studio-grid-before.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-calendar-select.jpg](020217-wsm-before-hills-webgpu-web-calendar-select.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-calendar.jpg](020217-wsm-before-hills-webgpu-web-calendar.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-console.jpg](020217-wsm-before-hills-webgpu-web-console.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-damage-crash.jpg](020217-wsm-before-hills-webgpu-web-damage-crash.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-damage-fresh.jpg](020217-wsm-before-hills-webgpu-web-damage-fresh.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-devices-collapsed.jpg](020217-wsm-before-hills-webgpu-web-devices-collapsed.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-devices-expanded.jpg](020217-wsm-before-hills-webgpu-web-devices-expanded.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-downloads-OCW-2026-12-16-02-04-04.jpg](020217-wsm-before-hills-webgpu-web-downloads-OCW-2026-12-16-02-04-04.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-downloads-OCW-2026-12-16-02-04-08.jpg](020217-wsm-before-hills-webgpu-web-downloads-OCW-2026-12-16-02-04-08.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-downloads-ocw-2026-12-16-02-04-37.webm](020217-wsm-before-hills-webgpu-web-downloads-ocw-2026-12-16-02-04-37.webm) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-gamepad.jpg](020217-wsm-before-hills-webgpu-web-gamepad.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-gps.jpg](020217-wsm-before-hills-webgpu-web-gps.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-history-delete.jpg](020217-wsm-before-hills-webgpu-web-history-delete.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-history-ride-file.jpg](020217-wsm-before-hills-webgpu-web-history-ride-file.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-history-ride-map.jpg](020217-wsm-before-hills-webgpu-web-history-ride-map.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-hud.jpg](020217-wsm-before-hills-webgpu-web-hud.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-input-mapping-capture.jpg](020217-wsm-before-hills-webgpu-web-input-mapping-capture.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-input-mapping-junctions.jpg](020217-wsm-before-hills-webgpu-web-input-mapping-junctions.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-input-mapping-swapped.jpg](020217-wsm-before-hills-webgpu-web-input-mapping-swapped.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-input-mapping.jpg](020217-wsm-before-hills-webgpu-web-input-mapping.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-join.jpg](020217-wsm-before-hills-webgpu-web-join.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-menu.jpg](020217-wsm-before-hills-webgpu-web-menu.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-pad-camera-after.jpg](020217-wsm-before-hills-webgpu-web-pad-camera-after.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-pad-camera-before.jpg](020217-wsm-before-hills-webgpu-web-pad-camera-before.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-photo-key-preview.jpg](020217-wsm-before-hills-webgpu-web-photo-key-preview.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-photo-preview.jpg](020217-wsm-before-hills-webgpu-web-photo-preview.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-ride.jpg](020217-wsm-before-hills-webgpu-web-ride.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-riders.jpg](020217-wsm-before-hills-webgpu-web-riders.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-settings.jpg](020217-wsm-before-hills-webgpu-web-settings.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-strava-recording-downloaded.jpg](020217-wsm-before-hills-webgpu-web-strava-recording-downloaded.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-strava-recording-saved-to-folder.jpg](020217-wsm-before-hills-webgpu-web-strava-recording-saved-to-folder.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-strava-recording.jpg](020217-wsm-before-hills-webgpu-web-strava-recording.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-strava-row.jpg](020217-wsm-before-hills-webgpu-web-strava-row.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-strava-steps.jpg](020217-wsm-before-hills-webgpu-web-strava-steps.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-touch-hints.jpg](020217-wsm-before-hills-webgpu-web-touch-hints.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-touch-hold.jpg](020217-wsm-before-hills-webgpu-web-touch-hold.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-unicorn-flight.jpg](020217-wsm-before-hills-webgpu-web-unicorn-flight.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-unicorn-inspect.jpg](020217-wsm-before-hills-webgpu-web-unicorn-inspect.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-unicorn-menu.jpg](020217-wsm-before-hills-webgpu-web-unicorn-menu.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-weather.jpg](020217-wsm-before-hills-webgpu-web-weather.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web-workout-map.jpg](020217-wsm-before-hills-webgpu-web-workout-map.jpg) |
| 02:02:17 | [020217-wsm-before-hills-webgpu-web.jpg](020217-wsm-before-hills-webgpu-web.jpg) |
| 02:05:19 | [020519-wsm-before-li-webgpu-web-world-first-loading.jpg](020519-wsm-before-li-webgpu-web-world-first-loading.jpg) |
| 02:05:19 | [020519-wsm-before-li-webgpu-web-world.jpg](020519-wsm-before-li-webgpu-web-world.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-calendar-select.jpg](020609-wsm-before-hills-webgl2-web-webgl2-calendar-select.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-calendar.jpg](020609-wsm-before-hills-webgl2-web-webgl2-calendar.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-console.jpg](020609-wsm-before-hills-webgl2-web-webgl2-console.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-damage-crash.jpg](020609-wsm-before-hills-webgl2-web-webgl2-damage-crash.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-damage-fresh.jpg](020609-wsm-before-hills-webgl2-web-webgl2-damage-fresh.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-devices-collapsed.jpg](020609-wsm-before-hills-webgl2-web-webgl2-devices-collapsed.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-devices-expanded.jpg](020609-wsm-before-hills-webgl2-web-webgl2-devices-expanded.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-07-48.jpg](020609-wsm-before-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-07-48.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-07-53.jpg](020609-wsm-before-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-07-53.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-downloads-ocw-2026-12-16-02-08-22.webm](020609-wsm-before-hills-webgl2-web-webgl2-downloads-ocw-2026-12-16-02-08-22.webm) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-gamepad.jpg](020609-wsm-before-hills-webgl2-web-webgl2-gamepad.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-gps.jpg](020609-wsm-before-hills-webgl2-web-webgl2-gps.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-history-delete.jpg](020609-wsm-before-hills-webgl2-web-webgl2-history-delete.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-history-ride-file.jpg](020609-wsm-before-hills-webgl2-web-webgl2-history-ride-file.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-history-ride-map.jpg](020609-wsm-before-hills-webgl2-web-webgl2-history-ride-map.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-hud.jpg](020609-wsm-before-hills-webgl2-web-webgl2-hud.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-capture.jpg](020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-capture.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-junctions.jpg](020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-junctions.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-swapped.jpg](020609-wsm-before-hills-webgl2-web-webgl2-input-mapping-swapped.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-input-mapping.jpg](020609-wsm-before-hills-webgl2-web-webgl2-input-mapping.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-join.jpg](020609-wsm-before-hills-webgl2-web-webgl2-join.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-menu.jpg](020609-wsm-before-hills-webgl2-web-webgl2-menu.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-pad-camera-after.jpg](020609-wsm-before-hills-webgl2-web-webgl2-pad-camera-after.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-pad-camera-before.jpg](020609-wsm-before-hills-webgl2-web-webgl2-pad-camera-before.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-photo-key-preview.jpg](020609-wsm-before-hills-webgl2-web-webgl2-photo-key-preview.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-photo-preview.jpg](020609-wsm-before-hills-webgl2-web-webgl2-photo-preview.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-ride.jpg](020609-wsm-before-hills-webgl2-web-webgl2-ride.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-riders.jpg](020609-wsm-before-hills-webgl2-web-webgl2-riders.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-settings.jpg](020609-wsm-before-hills-webgl2-web-webgl2-settings.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-strava-recording-downloaded.jpg](020609-wsm-before-hills-webgl2-web-webgl2-strava-recording-downloaded.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg](020609-wsm-before-hills-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-strava-recording.jpg](020609-wsm-before-hills-webgl2-web-webgl2-strava-recording.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-strava-row.jpg](020609-wsm-before-hills-webgl2-web-webgl2-strava-row.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-strava-steps.jpg](020609-wsm-before-hills-webgl2-web-webgl2-strava-steps.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-touch-hints.jpg](020609-wsm-before-hills-webgl2-web-webgl2-touch-hints.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-touch-hold.jpg](020609-wsm-before-hills-webgl2-web-webgl2-touch-hold.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-unicorn-flight.jpg](020609-wsm-before-hills-webgl2-web-webgl2-unicorn-flight.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-unicorn-inspect.jpg](020609-wsm-before-hills-webgl2-web-webgl2-unicorn-inspect.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-unicorn-menu.jpg](020609-wsm-before-hills-webgl2-web-webgl2-unicorn-menu.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-weather.jpg](020609-wsm-before-hills-webgl2-web-webgl2-weather.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2-workout-map.jpg](020609-wsm-before-hills-webgl2-web-webgl2-workout-map.jpg) |
| 02:06:09 | [020609-wsm-before-hills-webgl2-web-webgl2.jpg](020609-wsm-before-hills-webgl2-web-webgl2.jpg) |
| 02:08:57 | [020857-wsm-before-li-webgl2-web-world-webgl2-first-loading.jpg](020857-wsm-before-li-webgl2-web-world-webgl2-first-loading.jpg) |
| 02:08:57 | [020857-wsm-before-li-webgl2-web-world-webgl2.jpg](020857-wsm-before-li-webgl2-web-world-webgl2.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-calendar-select.jpg](023025-wsm-after-hills-webgpu-web-calendar-select.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-calendar.jpg](023025-wsm-after-hills-webgpu-web-calendar.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-console.jpg](023025-wsm-after-hills-webgpu-web-console.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-damage-crash.jpg](023025-wsm-after-hills-webgpu-web-damage-crash.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-damage-fresh.jpg](023025-wsm-after-hills-webgpu-web-damage-fresh.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-devices-collapsed.jpg](023025-wsm-after-hills-webgpu-web-devices-collapsed.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-devices-expanded.jpg](023025-wsm-after-hills-webgpu-web-devices-expanded.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-downloads-OCW-2026-12-16-02-32-08.jpg](023025-wsm-after-hills-webgpu-web-downloads-OCW-2026-12-16-02-32-08.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-downloads-OCW-2026-12-16-02-32-13.jpg](023025-wsm-after-hills-webgpu-web-downloads-OCW-2026-12-16-02-32-13.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-downloads-ocw-2026-12-16-02-32-42.webm](023025-wsm-after-hills-webgpu-web-downloads-ocw-2026-12-16-02-32-42.webm) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-gamepad.jpg](023025-wsm-after-hills-webgpu-web-gamepad.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-gps.jpg](023025-wsm-after-hills-webgpu-web-gps.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-history-delete.jpg](023025-wsm-after-hills-webgpu-web-history-delete.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-history-ride-file.jpg](023025-wsm-after-hills-webgpu-web-history-ride-file.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-history-ride-map.jpg](023025-wsm-after-hills-webgpu-web-history-ride-map.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-hud.jpg](023025-wsm-after-hills-webgpu-web-hud.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-input-mapping-capture.jpg](023025-wsm-after-hills-webgpu-web-input-mapping-capture.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-input-mapping-junctions.jpg](023025-wsm-after-hills-webgpu-web-input-mapping-junctions.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-input-mapping-swapped.jpg](023025-wsm-after-hills-webgpu-web-input-mapping-swapped.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-input-mapping.jpg](023025-wsm-after-hills-webgpu-web-input-mapping.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-join.jpg](023025-wsm-after-hills-webgpu-web-join.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-menu.jpg](023025-wsm-after-hills-webgpu-web-menu.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-pad-camera-after.jpg](023025-wsm-after-hills-webgpu-web-pad-camera-after.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-pad-camera-before.jpg](023025-wsm-after-hills-webgpu-web-pad-camera-before.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-photo-key-preview.jpg](023025-wsm-after-hills-webgpu-web-photo-key-preview.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-photo-preview.jpg](023025-wsm-after-hills-webgpu-web-photo-preview.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-ride.jpg](023025-wsm-after-hills-webgpu-web-ride.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-riders.jpg](023025-wsm-after-hills-webgpu-web-riders.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-settings.jpg](023025-wsm-after-hills-webgpu-web-settings.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-strava-recording-downloaded.jpg](023025-wsm-after-hills-webgpu-web-strava-recording-downloaded.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-strava-recording-saved-to-folder.jpg](023025-wsm-after-hills-webgpu-web-strava-recording-saved-to-folder.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-strava-recording.jpg](023025-wsm-after-hills-webgpu-web-strava-recording.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-strava-row.jpg](023025-wsm-after-hills-webgpu-web-strava-row.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-strava-steps.jpg](023025-wsm-after-hills-webgpu-web-strava-steps.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-touch-hints.jpg](023025-wsm-after-hills-webgpu-web-touch-hints.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-touch-hold.jpg](023025-wsm-after-hills-webgpu-web-touch-hold.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-unicorn-flight.jpg](023025-wsm-after-hills-webgpu-web-unicorn-flight.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-unicorn-inspect.jpg](023025-wsm-after-hills-webgpu-web-unicorn-inspect.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-unicorn-menu.jpg](023025-wsm-after-hills-webgpu-web-unicorn-menu.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-weather.jpg](023025-wsm-after-hills-webgpu-web-weather.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web-workout-map.jpg](023025-wsm-after-hills-webgpu-web-workout-map.jpg) |
| 02:30:25 | [023025-wsm-after-hills-webgpu-web.jpg](023025-wsm-after-hills-webgpu-web.jpg) |
| 02:33:24 | [023324-wsm-after-li-webgpu-web-world-first-loading.jpg](023324-wsm-after-li-webgpu-web-world-first-loading.jpg) |
| 02:33:24 | [023324-wsm-after-li-webgpu-web-world.jpg](023324-wsm-after-li-webgpu-web-world.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-calendar-select.jpg](023412-wsm-after-hills-webgl2-web-webgl2-calendar-select.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-calendar.jpg](023412-wsm-after-hills-webgl2-web-webgl2-calendar.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-console.jpg](023412-wsm-after-hills-webgl2-web-webgl2-console.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-damage-crash.jpg](023412-wsm-after-hills-webgl2-web-webgl2-damage-crash.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-damage-fresh.jpg](023412-wsm-after-hills-webgl2-web-webgl2-damage-fresh.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-devices-collapsed.jpg](023412-wsm-after-hills-webgl2-web-webgl2-devices-collapsed.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-devices-expanded.jpg](023412-wsm-after-hills-webgl2-web-webgl2-devices-expanded.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-35-56.jpg](023412-wsm-after-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-35-56.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-36-00.jpg](023412-wsm-after-hills-webgl2-web-webgl2-downloads-OCW-2026-12-16-02-36-00.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-downloads-ocw-2026-12-16-02-36-29.webm](023412-wsm-after-hills-webgl2-web-webgl2-downloads-ocw-2026-12-16-02-36-29.webm) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-gamepad.jpg](023412-wsm-after-hills-webgl2-web-webgl2-gamepad.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-gps.jpg](023412-wsm-after-hills-webgl2-web-webgl2-gps.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-history-delete.jpg](023412-wsm-after-hills-webgl2-web-webgl2-history-delete.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-history-ride-file.jpg](023412-wsm-after-hills-webgl2-web-webgl2-history-ride-file.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-history-ride-map.jpg](023412-wsm-after-hills-webgl2-web-webgl2-history-ride-map.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-hud.jpg](023412-wsm-after-hills-webgl2-web-webgl2-hud.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-capture.jpg](023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-capture.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-junctions.jpg](023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-junctions.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-swapped.jpg](023412-wsm-after-hills-webgl2-web-webgl2-input-mapping-swapped.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-input-mapping.jpg](023412-wsm-after-hills-webgl2-web-webgl2-input-mapping.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-join.jpg](023412-wsm-after-hills-webgl2-web-webgl2-join.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-menu.jpg](023412-wsm-after-hills-webgl2-web-webgl2-menu.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-pad-camera-after.jpg](023412-wsm-after-hills-webgl2-web-webgl2-pad-camera-after.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-pad-camera-before.jpg](023412-wsm-after-hills-webgl2-web-webgl2-pad-camera-before.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-photo-key-preview.jpg](023412-wsm-after-hills-webgl2-web-webgl2-photo-key-preview.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-photo-preview.jpg](023412-wsm-after-hills-webgl2-web-webgl2-photo-preview.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-ride.jpg](023412-wsm-after-hills-webgl2-web-webgl2-ride.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-riders.jpg](023412-wsm-after-hills-webgl2-web-webgl2-riders.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-settings.jpg](023412-wsm-after-hills-webgl2-web-webgl2-settings.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-strava-recording-downloaded.jpg](023412-wsm-after-hills-webgl2-web-webgl2-strava-recording-downloaded.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg](023412-wsm-after-hills-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-strava-recording.jpg](023412-wsm-after-hills-webgl2-web-webgl2-strava-recording.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-strava-row.jpg](023412-wsm-after-hills-webgl2-web-webgl2-strava-row.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-strava-steps.jpg](023412-wsm-after-hills-webgl2-web-webgl2-strava-steps.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-touch-hints.jpg](023412-wsm-after-hills-webgl2-web-webgl2-touch-hints.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-touch-hold.jpg](023412-wsm-after-hills-webgl2-web-webgl2-touch-hold.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-unicorn-flight.jpg](023412-wsm-after-hills-webgl2-web-webgl2-unicorn-flight.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-unicorn-inspect.jpg](023412-wsm-after-hills-webgl2-web-webgl2-unicorn-inspect.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-unicorn-menu.jpg](023412-wsm-after-hills-webgl2-web-webgl2-unicorn-menu.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-weather.jpg](023412-wsm-after-hills-webgl2-web-webgl2-weather.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2-workout-map.jpg](023412-wsm-after-hills-webgl2-web-webgl2-workout-map.jpg) |
| 02:34:12 | [023412-wsm-after-hills-webgl2-web-webgl2.jpg](023412-wsm-after-hills-webgl2-web-webgl2.jpg) |
| 02:37:05 | [023705-wsm-after-li-webgl2-web-world-webgl2-first-loading.jpg](023705-wsm-after-li-webgl2-web-world-webgl2-first-loading.jpg) |
| 02:37:05 | [023705-wsm-after-li-webgl2-web-world-webgl2.jpg](023705-wsm-after-li-webgl2-web-world-webgl2.jpg) |
| 02:47:36 | [024736-studio-safe-paths-studio-grid-compare.jpg](024736-studio-safe-paths-studio-grid-compare.jpg) |
| 03:01:29 | [030129-gpx-grid-import-gpx-import-report.jpg](030129-gpx-grid-import-gpx-import-report.jpg) |
| 03:01:29 | [030129-gpx-grid-import-gpx-import-ride.jpg](030129-gpx-grid-import-gpx-import-ride.jpg) |
| 03:01:29 | [030129-gpx-grid-import-gpx-import-ride2.jpg](030129-gpx-grid-import-gpx-import-ride2.jpg) |
| 08:14:34 | [081434-gpx-grid-import-gpx-import-report.jpg](081434-gpx-grid-import-gpx-import-report.jpg) |
| 08:19:26 | [081926-gpx-grid-import-gpx-import-ride.jpg](081926-gpx-grid-import-gpx-import-ride.jpg) |
| 08:32:26 | [083226-gpx-grid-import-gpx-import-ride-9km.jpg](083226-gpx-grid-import-gpx-import-ride-9km.jpg) |
| 09:59:47 | [095947-web-shader-module-compare-hills-webgl2.jpg](095947-web-shader-module-compare-hills-webgl2.jpg) |
| 09:59:47 | [095947-web-shader-module-compare-li-webgpu.jpg](095947-web-shader-module-compare-li-webgpu.jpg) |
| 14:05:35 | [140535-gpx-host-desktop-01-host-route-import-gpx.jpg](140535-gpx-host-desktop-01-host-route-import-gpx.jpg) |
| 14:05:48 | [140548-gpx-host-desktop-02-gpx-preview.jpg](140548-gpx-host-desktop-02-gpx-preview.jpg) |
| 14:06:06 | [140606-gpx-host-desktop-03-hosting-join-link.jpg](140606-gpx-host-desktop-03-hosting-join-link.jpg) |
| 14:06:53 | [140653-gpx-host-desktop-04-joiner-off-road.jpg](140653-gpx-host-desktop-04-joiner-off-road.jpg) |
| 14:07:15 | [140715-gpx-host-desktop-05-save-this-route.jpg](140715-gpx-host-desktop-05-save-this-route.jpg) |
| 14:07:39 | [140739-gpx-host-desktop-06-route-saved.jpg](140739-gpx-host-desktop-06-route-saved.jpg) |
| 14:08:35 | [140835-gpx-import-web-gpx-web-webgpu-entry.jpg](140835-gpx-import-web-gpx-web-webgpu-entry.jpg) |
| 14:08:35 | [140835-gpx-import-web-gpx-web-webgpu-listed.jpg](140835-gpx-import-web-gpx-web-webgpu-listed.jpg) |
| 14:08:35 | [140835-gpx-import-web-gpx-web-webgpu-preview.jpg](140835-gpx-import-web-gpx-web-webgpu-preview.jpg) |
| 14:08:35 | [140835-gpx-import-web-gpx-web-webgpu-riding.jpg](140835-gpx-import-web-gpx-web-webgpu-riding.jpg) |
| 14:22:37 | [142237-gpx-import-web-gpx-web-webgl2-entry.jpg](142237-gpx-import-web-gpx-web-webgl2-entry.jpg) |
| 14:22:37 | [142237-gpx-import-web-gpx-web-webgl2-listed.jpg](142237-gpx-import-web-gpx-web-webgl2-listed.jpg) |
| 14:22:37 | [142237-gpx-import-web-gpx-web-webgl2-preview.jpg](142237-gpx-import-web-gpx-web-webgl2-preview.jpg) |
| 14:22:37 | [142237-gpx-import-web-gpx-web-webgl2-riding.jpg](142237-gpx-import-web-gpx-web-webgl2-riding.jpg) |
| 15:49:47 | [154947-gpx-import-web-gpx-web-webgpu-entry.jpg](154947-gpx-import-web-gpx-web-webgpu-entry.jpg) |
| 15:49:47 | [154947-gpx-import-web-gpx-web-webgpu-listed.jpg](154947-gpx-import-web-gpx-web-webgpu-listed.jpg) |
| 15:49:47 | [154947-gpx-import-web-gpx-web-webgpu-preview.jpg](154947-gpx-import-web-gpx-web-webgpu-preview.jpg) |
| 15:49:47 | [154947-gpx-import-web-gpx-web-webgpu-riding.jpg](154947-gpx-import-web-gpx-web-webgpu-riding.jpg) |
| 15:51:14 | [155114-gpx-import-web-gpx-web-webgl2-entry.jpg](155114-gpx-import-web-gpx-web-webgl2-entry.jpg) |
| 15:51:14 | [155114-gpx-import-web-gpx-web-webgl2-listed.jpg](155114-gpx-import-web-gpx-web-webgl2-listed.jpg) |
| 15:51:14 | [155114-gpx-import-web-gpx-web-webgl2-preview.jpg](155114-gpx-import-web-gpx-web-webgl2-preview.jpg) |
| 15:51:14 | [155114-gpx-import-web-gpx-web-webgl2-riding.jpg](155114-gpx-import-web-gpx-web-webgl2-riding.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-cancelled.jpg](155231-room-wait-web-room-wait-webgl2-cancelled.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-ended.jpg](155231-room-wait-web-room-wait-webgl2-ended.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-failed.jpg](155231-room-wait-web-room-wait-webgl2-failed.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-far.jpg](155231-room-wait-web-room-wait-webgl2-far.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-legacy.jpg](155231-room-wait-web-room-wait-webgl2-legacy.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-live.jpg](155231-room-wait-web-room-wait-webgl2-live.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-opens-countdown.jpg](155231-room-wait-web-room-wait-webgl2-opens-countdown.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-opens.jpg](155231-room-wait-web-room-wait-webgl2-opens.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-unknown.jpg](155231-room-wait-web-room-wait-webgl2-unknown.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgl2-unreachable.jpg](155231-room-wait-web-room-wait-webgl2-unreachable.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgpu-ended.jpg](155231-room-wait-web-room-wait-webgpu-ended.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgpu-opens-countdown.jpg](155231-room-wait-web-room-wait-webgpu-opens-countdown.jpg) |
| 15:52:31 | [155231-room-wait-web-room-wait-webgpu-opens.jpg](155231-room-wait-web-room-wait-webgpu-opens.jpg) |
| 15:53:44 | [155344-room-wait-web-before-webgl2-ended.jpg](155344-room-wait-web-before-webgl2-ended.jpg) |
| 15:53:44 | [155344-room-wait-web-before-webgl2-unreachable.jpg](155344-room-wait-web-before-webgl2-unreachable.jpg) |
| 16:13:15 | [161315-gpx-import-web-gpx-web-webgpu-entry.jpg](161315-gpx-import-web-gpx-web-webgpu-entry.jpg) |
| 16:13:15 | [161315-gpx-import-web-gpx-web-webgpu-listed.jpg](161315-gpx-import-web-gpx-web-webgpu-listed.jpg) |
| 16:13:15 | [161315-gpx-import-web-gpx-web-webgpu-preview.jpg](161315-gpx-import-web-gpx-web-webgpu-preview.jpg) |
| 16:13:15 | [161315-gpx-import-web-gpx-web-webgpu-riding.jpg](161315-gpx-import-web-gpx-web-webgpu-riding.jpg) |
| 16:15:08 | [161508-gpx-import-web-gpx-web-webgl2-entry.jpg](161508-gpx-import-web-gpx-web-webgl2-entry.jpg) |
| 16:15:08 | [161508-gpx-import-web-gpx-web-webgl2-listed.jpg](161508-gpx-import-web-gpx-web-webgl2-listed.jpg) |
| 16:15:08 | [161508-gpx-import-web-gpx-web-webgl2-preview.jpg](161508-gpx-import-web-gpx-web-webgl2-preview.jpg) |
| 16:15:08 | [161508-gpx-import-web-gpx-web-webgl2-riding.jpg](161508-gpx-import-web-gpx-web-webgl2-riding.jpg) |
| 16:55:29 | [165529-camera-reset-after-before-camera-page.jpg](165529-camera-reset-after-before-camera-page.jpg) |
| 17:36:58 | [173658-camera-reset-after-after-camera-page.jpg](173658-camera-reset-after-after-camera-page.jpg) |
| 17:56:01 | [175601-camera-reset-after-orbited.jpg](175601-camera-reset-after-orbited.jpg) |
| 17:56:05 | [175605-camera-reset-after-after-reset-2s.jpg](175605-camera-reset-after-after-reset-2s.jpg) |
| 18:19:25 | [181925-room-wait-web-kinds-room-wait-webgl2-ended.jpg](181925-room-wait-web-kinds-room-wait-webgl2-ended.jpg) |
| 18:19:25 | [181925-room-wait-web-kinds-room-wait-webgl2-live.jpg](181925-room-wait-web-kinds-room-wait-webgl2-live.jpg) |
| 18:23:22 | [182322-camera-reset-after-orbit-and-reset.jpg](182322-camera-reset-after-orbit-and-reset.jpg) |
| 18:23:37 | [182337-camera-reset-after-orbit-and-reset.mp4](182337-camera-reset-after-orbit-and-reset.mp4) |
| 19:25:22 | [192522-room-wait-web-compare-live.jpg](192522-room-wait-web-compare-live.jpg) |
| 19:25:22 | [192522-room-wait-web-compare-unknown.jpg](192522-room-wait-web-compare-unknown.jpg) |
| 19:40:08 | [194008-camera-reset-after-compare-camera-page.jpg](194008-camera-reset-after-compare-camera-page.jpg) |
| 19:40:09 | [194009-camera-reset-after-compare-orbit-reset.jpg](194009-camera-reset-after-compare-orbit-reset.jpg) |
| 19:47:54 | [194754-room-wait-web-merged-web-room-wait-webgl2-ended.jpg](194754-room-wait-web-merged-web-room-wait-webgl2-ended.jpg) |
| 19:47:54 | [194754-room-wait-web-merged-web-room-wait-webgl2-live.jpg](194754-room-wait-web-merged-web-room-wait-webgl2-live.jpg) |
| 19:47:54 | [194754-room-wait-web-merged-web-room-wait-webgl2-opens-countdown.jpg](194754-room-wait-web-merged-web-room-wait-webgl2-opens-countdown.jpg) |
| 19:47:54 | [194754-room-wait-web-merged-web-room-wait-webgl2-opens.jpg](194754-room-wait-web-merged-web-room-wait-webgl2-opens.jpg) |
| 20:25:51 | [202551-gpx-import-web-merged-gpx-web-webgpu-entry.jpg](202551-gpx-import-web-merged-gpx-web-webgpu-entry.jpg) |
| 20:25:51 | [202551-gpx-import-web-merged-gpx-web-webgpu-listed.jpg](202551-gpx-import-web-merged-gpx-web-webgpu-listed.jpg) |
| 20:25:51 | [202551-gpx-import-web-merged-gpx-web-webgpu-preview.jpg](202551-gpx-import-web-merged-gpx-web-webgpu-preview.jpg) |
| 20:25:51 | [202551-gpx-import-web-merged-gpx-web-webgpu-riding.jpg](202551-gpx-import-web-merged-gpx-web-webgpu-riding.jpg) |
| 20:42:50 | [204250-gpx-import-web-merged-gpx-web-webgl2-entry.jpg](204250-gpx-import-web-merged-gpx-web-webgl2-entry.jpg) |
| 20:42:50 | [204250-gpx-import-web-merged-gpx-web-webgl2-listed.jpg](204250-gpx-import-web-merged-gpx-web-webgl2-listed.jpg) |
| 20:42:50 | [204250-gpx-import-web-merged-gpx-web-webgl2-preview.jpg](204250-gpx-import-web-merged-gpx-web-webgl2-preview.jpg) |
| 20:42:50 | [204250-gpx-import-web-merged-gpx-web-webgl2-riding.jpg](204250-gpx-import-web-merged-gpx-web-webgl2-riding.jpg) |
| 20:55:35 | [205535-hosted-route-merged-room-wait-webgl2-ended.jpg](205535-hosted-route-merged-room-wait-webgl2-ended.jpg) |
| 20:55:35 | [205535-hosted-route-merged-room-wait-webgl2-live.jpg](205535-hosted-route-merged-room-wait-webgl2-live.jpg) |
| 20:55:35 | [205535-hosted-route-merged-room-wait-webgl2-opens-countdown.jpg](205535-hosted-route-merged-room-wait-webgl2-opens-countdown.jpg) |
| 20:55:35 | [205535-hosted-route-merged-room-wait-webgl2-opens.jpg](205535-hosted-route-merged-room-wait-webgl2-opens.jpg) |
| 21:34:21 | [213421-web-webgl2-stutter-before-chromium-loading.jpg](213421-web-webgl2-stutter-before-chromium-loading.jpg) |
| 21:34:36 | [213436-web-webgl2-stutter-before-chromium-riding-10s.jpg](213436-web-webgl2-stutter-before-chromium-riding-10s.jpg) |
| 21:36:55 | [213655-web-webgl2-stutter-before-chromium-end.jpg](213655-web-webgl2-stutter-before-chromium-end.jpg) |
| 21:45:45 | [214545-web-webgl2-stutter-names-before-loading.jpg](214545-web-webgl2-stutter-names-before-loading.jpg) |
| 21:46:00 | [214600-web-webgl2-stutter-names-before-riding-10s.jpg](214600-web-webgl2-stutter-names-before-riding-10s.jpg) |
| 21:48:20 | [214820-web-webgl2-stutter-names-before-end.jpg](214820-web-webgl2-stutter-names-before-end.jpg) |
| 21:58:31 | [215831-web-webgl2-stutter-names-after1-loading.jpg](215831-web-webgl2-stutter-names-after1-loading.jpg) |
| 21:58:47 | [215847-web-webgl2-stutter-names-after1-riding-10s.jpg](215847-web-webgl2-stutter-names-after1-riding-10s.jpg) |
| 22:01:06 | [220106-web-webgl2-stutter-names-after1-end.jpg](220106-web-webgl2-stutter-names-after1-end.jpg) |
| 22:08:46 | [220846-web-webgl2-stutter-names-after2-loading.jpg](220846-web-webgl2-stutter-names-after2-loading.jpg) |
| 22:09:00 | [220900-web-webgl2-stutter-names-after2-riding-10s.jpg](220900-web-webgl2-stutter-names-after2-riding-10s.jpg) |
| 22:11:20 | [221120-web-webgl2-stutter-names-after2-end.jpg](221120-web-webgl2-stutter-names-after2-end.jpg) |
| 22:17:06 | [221706-web-webgl2-stutter-after-chromium-loading.jpg](221706-web-webgl2-stutter-after-chromium-loading.jpg) |
| 22:17:22 | [221722-web-webgl2-stutter-after-chromium-riding-10s.jpg](221722-web-webgl2-stutter-after-chromium-riding-10s.jpg) |
| 22:19:42 | [221942-web-webgl2-stutter-after-chromium-end.jpg](221942-web-webgl2-stutter-after-chromium-end.jpg) |
| 22:21:55 | [222155-web-webgl2-stutter-names-after3-loading.jpg](222155-web-webgl2-stutter-names-after3-loading.jpg) |
| 22:22:10 | [222210-web-webgl2-stutter-names-after3-riding-10s.jpg](222210-web-webgl2-stutter-names-after3-riding-10s.jpg) |
| 22:24:29 | [222429-web-webgl2-stutter-names-after3-end.jpg](222429-web-webgl2-stutter-names-after3-end.jpg) |
| 22:24:53 | [222453-web-webgl2-stutter-compare-before-after-end.jpg](222453-web-webgl2-stutter-compare-before-after-end.jpg) |
| 23:05:26 | [230526-release-0.2.13-x11-ride.jpg](230526-release-0.2.13-x11-ride.jpg) |
| 23:05:39 | [230539-release-0.2.13-wayland-ride.jpg](230539-release-0.2.13-wayland-ride.jpg) |
