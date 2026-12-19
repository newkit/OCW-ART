# OCW build diary – day 37, 2026-12-17

61 commits (27 merges), +18684 / −1350 lines, 319 images, 0 videos, 0 sounds, 443 tests.

## Commits

| Time | Commit | |
|---|---|---|
| 00:09 | `1b1ddf39` | Browser pointer: the motion from the cursor's positions (no delta past a smaller canvas); test waits for answers and arrows |
| 00:13 | `089fa806` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.17 |
| 01:26 | `48fd0e84` (merge) | Merge fix-web-pointer-firefox: menu clicks, hover and camera drag at fractional pixel ratios in Firefox and Chromium (spec 10.19) |
| 01:32 | `9ce65dc9` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.19 |
| 01:44 | `71d23ad6` (merge) | Merge main into merge/vr-wivrn-linux: renumber the WiVRn rows to 10.19 / 10.20 (spec 10.19) |
| 02:17 | `fa490dbc` (merge) | Merge origin/main into merge/gpx-import-web; this row is spec 10.20 |
| 02:28 | `101da30b` (merge) | Merge main into merge/vr-wivrn-linux: renumber the WiVRn rows to 10.20 / 10.21 (spec 10.20) |
| 02:53 | `9e5fc6b8` (merge) | Merge main into merge/vr-wivrn-linux: renumber the WiVRn rows to 10.21 / 10.22 (spec 10.21) |
| 03:12 | `9ff43f7b` | VR runtime chosen by vr.runtime / --vr-runtime: a plain --vr finds WiVRn without the script (spec 10.23, 11E Q18 (b)) |
| 03:14 | `bd15a9c1` | Menu test: left / right are command lines |
| 04:02 | `5ca6e209` (merge) | Merge vr-runtime-setting: VR runtime chosen by vr.runtime / --vr-runtime, a plain --vr finds WiVRn (spec 10.23) |
| 15:07 | `bd6b91df` | All roads are in the world and rideable; roads closed to bikes get "no bicycles" sign posts, bicycle=dismount roads "dismount" sign posts (decision 2026-12-17; spec 2.2.1, 4.4, v10.24) |
| 15:49 | `3fd01d5e` | Kerbs are off: the game draws none and the world builder prepares none; all kerb work moves to W2d (spec 4.8.10 W2d, v10.24) |
| 16:06 | `deef7a1a` | One world: the globe as one streamed world built region by region, uniform 8 km road blocks, W1 - W8 decided; stages E1 - E7 planned (spec 4.7.5, version 10.24) |
| 16:22 | `ddcf3816` | Old road blocks go with the first E1 publish: old apps get "please update" at once (4.7.5 Q1 (b), spec 10.25) |
| 16:26 | `ce48fd66` | Spec 9.98: the headless (software Vulkan) 10 min numbers of the Black Forest north ride |
| 16:28 | `5a532b1e` (merge) | Merge desktop-bf-perf-oom: steady frames and bounded memory on the Black Forest north streamed ride (spec 10.26) |
| 16:50 | `0a6be792` | Every bike and rider option built is on the model and in the lists; a button for every part category, moved apart where they overlap (spec 10.24) |
| 17:08 | `58638972` | Coverage and marker tests: clippy fixes |
| 17:16 | `e51bf6fe` | Kerbs-off tests: no assertion on a constant (clippy) |
| 17:20 | `3ab6777d` (merge) | Merge kerbs-off: kerbs are off – the game draws none and the world builder prepares none; kerb work moves to W2d (spec 10.27) |
| 17:51 | `8f027fd8` | One build driver for every region: scripts/two-pass-build.sh with a config per region (Black Forest north, Liechtenstein, Andorra, Tenerife) replaces streamed-world.sh (spec 4.7, version 10.27) |
| 17:56 | `c4093dce` | The World menu lists the streamed worlds from the server with their regions, each selectable; the 'No world package found' row is gone (spec 3.2.1, 10.24) |
| 18:34 | `6ee657b7` | World list: areas without a thousands separator (the menu row never breaks the number) |
| 18:35 | `a4e3f84c` | Workshop test: the jersey's button is now the eighth of the thirteen |
| 18:35 | `fa2bd3fe` (merge) | Merge bicycle-no-roads-kept: all roads in the world and rideable, 'no bicycles' and 'dismount' sign posts (spec 10.28) |
| 18:45 | `2223c80d` (merge) | Merge build-drivers: one build driver for every region – scripts/two-pass-build.sh with a config per region (spec 10.28) |
| 18:59 | `faeb79cd` (merge) | Merge options-coverage-check: every bike and rider option on the model and in the lists (a gap fails the tests); 13 rider buttons, pushed apart where they overlap (spec 10.29) |
| 19:05 | `50ba7d7a` (merge) | Merge origin/main into merge/build-drivers (row renumbered to 10.29) |
| 19:11 | `b8382df7` | Streamed worlds test: no useless format! (clippy) |
| 19:21 | `f51e6c4d` (merge) | Merge world-menu-streamed: World → Change world lists the server's streamed worlds with their regions, each selectable (spec 10.29) |
| 19:30 | `e5408e8e` | Black Forest north config: far view and the preview signing key, as the live test grid (spec 4.7 One build driver) |
| 19:37 | `df2b5965` | E1 built (part 1): the road graph is solved per 8 km block with border contracts (spec 4.7.5) |
| 19:43 | `e1e07079` (merge) | Merge origin/main into merge/options-coverage-check (row renumbered to 10.30) |
| 19:56 | `1a8d3952` (merge) | Merge origin/main into merge/world-menu-streamed (row renumbered to 10.30) |
| 20:17 | `57b54ad7` | Feminine bodies: the chest's centre sits at the height of the middle of the upper arm (decision 2026-12-17, 4S Q1 (b); spec 14 Phase 4, 4S F2, v10.31) |
| 20:28 | `bc66b0f6` (merge) | Merge origin/main into merge/world-menu-streamed (row renumbered to 10.31) |
| 20:40 | `50db0328` (merge) | Merge one-world-e1: road heights solved per 8 km block with border contracts (E1 part 1, spec 10.31) |
| 20:40 | `dab087c7` | Spec: E1 reference renumbered to 10.31 |
| 21:03 | `832231fc` | ocw-assets: a stale model's test names how many vertices are off, the worst one and by how much |
| 21:04 | `7c04f0f7` | A build slot is released when the job ends even if it leaves daemons: the job runs with the lock fd closed; the dashboard marks stale slot holders (spec 11.2, 10.32) |
| 21:04 | `d7f6546c` (merge) | Merge slot-lock-daemons: a build slot is freed when its job ends, even if the job leaves daemons running (spec 10.32) |
| 21:07 | `47bab45f` | Sidewalks are off together with the kerbs: the game draws none, the world builder prepares none; both move to W2d, which places them only on a clear and smooth road outline (spec 4.8.10 W2d, v10.31) |
| 21:10 | `258ce1ed` (merge) | Merge origin/main into merge/one-world-e1 (row renumbered to 10.32) |
| 21:37 | `8c7c709c` | Paths, bridleways, footways and hiking paths are rideable roads without sign posts; closed roads are never chosen by default (spec 10.32) |
| 21:43 | `c17f0e96` | World → Change world shows the globe beside the list: turn and zoom it down to about 2 km of ground, click a point and ride from there (spec 10.32, 3.2.1 Start point on the globe) |
| 21:50 | `fda00735` (merge) | Merge origin/main into merge/slot-lock-daemons (row renumbered to 10.33) |
| 21:58 | `c70656e0` (merge) | Merge female-chest-height: the chest centre at the middle of the upper arm on bodies B, B-athletic and B-curvy; A and C unchanged (spec 10.33) |
| 22:09 | `ec0d039d` | Everything public is on the standard HTTPS port 443: the apps, links and docs drop :44433 (old URLs still accepted; accounts issuer unchanged) |
| 22:36 | `17372c50` | Accounts issuer moves to https://ocw-test/id; saved old issuers are migrated on start |
| 22:48 | `dccd5d0a` (merge) | Merge globe-ride-from-here: pick a start point on the globe in Change world and ride from there (spec 10.33) |
| 22:50 | `4452ae3a` | paths_km --spots (places where a new path leaves a road); grid-world-shots.sh rides one piece's package too |
| 22:50 | `9c2c421d` | Spec 10.32: the measured km and the proof box's roads pass before / after |
| 22:51 | `3240b061` (merge) | Merge origin/main into merge/female-chest-height (row renumbered to 10.34) |
| 22:51 | `0e8480c1` | Spec: remove leftover conflict marker line |
| 22:52 | `371e01a3` | The janitor also clears old scratch folders from the build machines' RAM-backed /tmp |
| 22:52 | `a0f02683` (merge) | Merge sidewalks-off: sidewalks off together with the kerbs until W2d, which places both only on a clear and smooth road outline (spec 10.34) |
| 22:54 | `8ffa6d82` | Spec 10.34: names on the globe always come from the streamed map; name index added to E4 (3.2.1 Q1 decided) |
| 23:28 | `f86f3490` | Fix the 443 tests (other ports), accept old return links, spec: the issuer's order |
| 23:33 | `2bd42dd7` (merge) | Merge origin/main into merge/globe-ride-from-here (rows renumbered to 10.35 / 10.36) |
| 23:47 | `da3f7995` | One world E1 part 2: first build and rebuild, dirty blocks, OCWBLK03 by vertex key |

## Builds and build servers

297 build/test runs on the build machines, 109.5 h in total, 34 failed; 1438 server samples; cargo compiled 47758 crates in 37.6 h, 29.3 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 1 | 2.6 | 2.3 | 46 | 0.0 | 0 | 99% |
| leela | 116 | 21.4 | 10.2 | 8059 | 4.0 | 7 | 43% |
| macos | 68 | 26.9 | 11.8 | 16561 | 10.6 | 13 | 97% |
| marge | 112 | 58.6 | 13.3 | 23092 | 14.7 | 14 | 100% |

Failed runs:

- 03:12 marge: `cargo clippy -p ocw-xr -p ocw-xr-openxr -p ocw-client --all-targets -- -D warnin` (exit 101, log `build-log/031207-marge-3927811.log`)
- 14:49 marge: `mkdir -p $HOME/src/OCW/data/bikeno-test && scripts/fixtures/bikeno-pictures.sh b` (exit 2, log `build-log/144903-marge-1188535.log`)
- 14:58 marge: `scripts/fixtures/bikeno-pictures.sh build $HOME/src/OCW/data/bikeno-test/after.o` (exit 1, log `build-log/145817-marge-1200137.log`)
- 15:56 macos: `cargo run --release -p ocw-assets --example body-preview -- test-output/female-c` (exit 1, log `build-log/155638-macos-1338622.log`)
- 16:06 macos: `ocw_rc=0; ocw_s=$(date +%s); ( python3 tools/build-dashboard/spec_questions.py l` (exit 1, log `build-log/160603-macos-1361042.log`)
- 16:06 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/160613-macos-1361482.log`)
- 16:09 macos: `cargo run -q -p ocw-assets -- coverage` (exit 1, log `build-log/160928-macos-1422656.log`)
- 16:14 marge: `ocw_rc=0; ocw_s=$(date +%s); ( python3 tools/build-dashboard/spec_questions.py l` (exit 143, log `build-log/161442-marge-1431933.log`)
- 16:06 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 143, log `build-log/160613-marge-1361483.log`)
- 16:43 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/164358-macos-1503695.log`)
- 16:44 marge: `OCW_TP_NAME=bf-proof-2pass-20261217 OCW_TP_DATA=$HOME/src/OCW/data/blackforest s` (exit 2, log `build-log/164411-marge-1504696.log`)
- 15:49 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/154933-marge-1326957.log`)
- 17:20 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 255, log `build-log/172011-macos-1626785.log`)
- 17:19 marge: `OCW_TP_NAME=liechtenstein-hooktest OCW_TP_DATA=$HOME/src/OCW/data/pilot scripts/` (exit 1, log `build-log/171902-marge-1620971.log`)
- 17:19 marge: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/171953-marge-1625207.log`)
- 18:05 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if command -v clang++-21 >/dev/null 2>&1; then CC` (exit 1, log `build-log/180509-leela-1712634.log`)
- 18:35 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/183503-macos-1808523.log`)
- 18:45 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/184548-macos-1830251.log`)
- 19:11 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if command -v clang++-21 >/dev/null 2>&1; then CC` (exit 1, log `build-log/191129-leela-1927014.log`)
- 19:00 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/190001-macos-1854832.log`)
- 19:11 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/191124-macos-1926710.log`)
- 20:16 leela: `sh scripts/zz-join.sh` (exit 127, log `build-log/201659-leela-2081892.log`)
- 20:40 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/204016-marge-2121617.log`)
- 22:09 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/220916-leela-2351350.log`)
- 22:36 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/223654-leela-2610693.log`)
- 19:31 marge: `OCW_TP_NAME=bf-north-allroads-20261217 OCW_TP_DATA=$HOME/src/OCW/data/blackfores` (exit 4, log `build-log/193114-marge-1960317.log`)
- 22:09 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/220916-marge-2351349.log`)
- 23:33 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 255, log `build-log/233337-macos-2970699.log`)
- 22:52 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/225216-leela-2829557.log`)
- 22:52 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/225216-marge-2829556.log`)
- 22:50 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/225026-macos-2820555.log`)
- 22:52 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/225216-macos-2829551.log`)
- 23:53 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/235346-leela-3001582.log`)
- 22:41 marge: `OCW_TP_NAME=bf-north-allroads-20261217 OCW_TP_DATA=$HOME/src/OCW/data/blackfores` (exit 143, log `build-log/224149-marge-2619085.log`)

Longest runs:

- 354 min on marge: `OCW_TP_NAME=bf-north-allroads-20261217 OCW_TP_DATA=$HOME/src/OCW/data/blackfores`
- 190 min on marge: `OCW_TP_NAME=bf-north-allroads-20261217 OCW_TP_DATA=$HOME/src/OCW/data/blackfores`
- 157 min on Win11Builder: `cargo test --workspace`
- 101 min on macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s`
- 98 min on leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s`

## Token usage

650.7 M tokens in 3,587 model messages (output 1.9 M, cache reads 622.3 M, cache writes 26.6 M, uncached input 8 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 362.0 M | 973 k | 2,049 |
| Build, release & infra | 139.4 M | 479 k | 714 |
| UI & menus | 69.9 M | 147 k | 324 |
| Riders & bikes | 48.0 M | 137 k | 243 |
| Worlds & terrain | 24.6 M | 98 k | 198 |
| Planning & spec | 6.2 M | 23 k | 55 |
| Materials & look | 688 k | 3 k | 4 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: E1 part 2: OCWBLK03 + first build | Build, release & infra | 81.5 M | 269 k |
| agent: Keep bicycle=no roads, add signs | Other | 64.1 M | 111 k |
| agent: World menu: streamed regions from server | UI & menus | 50.8 M | 107 k |
| agent: E1: block-local road graph | Other | 47.2 M | 171 k |
| agent: Bike/rider completeness check + buttons | Riders & bikes | 45.2 M | 123 k |
| agent: Paths, bridleways, footways rideable | Other | 40.9 M | 102 k |
| agent: Globe: click, zoom, ride from here | Other | 40.2 M | 132 k |
| agent: Raise the female chest height | Other | 27.9 M | 93 k |
| agent: Sidewalks off until W2d | Other | 23.6 M | 60 k |
| agent: Generic build driver onto main | Build, release & infra | 23.1 M | 85 k |
| agent: Disable kerbs in game and build | Build, release & infra | 16.4 M | 53 k |
| agent: Day video 2026-12-16 | Other | 16.0 M | 30 k |
| agent: Web: menu clicks + camera drag | UI & menus | 15.4 M | 29 k |
| coordination: so what i learned - its not the kerbs that look garbled, its the outlines of the… | Other | 12.4 M | 18 k |
| coordination: move all tasks from leela to other machines | Build, release & infra | 8.4 M | 20 k |
| coordination: i've added the URLs without 44433 to the google console | Other | 7.7 M | 14 k |
| coordination: you can move a couple of the queued tasks from marge to leela | Other | 7.7 M | 12 k |
| agent: Merge options-coverage-check | Other | 6.9 M | 14 k |
| agent: Merge female-chest-height | Other | 6.0 M | 12 k |
| agent: Build vr.runtime setting | Build, release & infra | 5.8 M | 38 k |
| agent: Drop port 44433 from OCW | Other | 5.7 M | 31 k |
| agent: Merge gpx-import-web | Other | 5.5 M | 11 k |
| agent: Janitor: clean old /tmp scratch dirs | Worlds & terrain | 5.2 M | 31 k |
| agent: Investigate missing L613 segment | Other | 5.1 M | 26 k |
| agent: Write one-world plan to spec | Worlds & terrain | 4.3 M | 23 k |
| coordination: 4.7.5 Q1: b | Other | 4.2 M | 7 k |
| coordination: whats the sidewalk agent doing? | Other | 3.5 M | 7 k |
| agent: Merge slot-lock-daemons | Other | 3.2 M | 12 k |
| coordination: then start working on E1-E7 | Other | 3.1 M | 8 k |
| coordination: World build: i see some kerbs still grabled, how was the workflow for the last b… | Worlds & terrain | 2.9 M | 4 k |
| coordination: this job seems to be stuck, too: other running (no marker) 5d 11h 0 % 42.7 MiB w… | Worlds & terrain | 2.8 M | 7 k |
| agent: Merge one-world-e1 | Worlds & terrain | 2.8 M | 11 k |
| coordination: you need to update your concept of thinking about worlds - we will use streaming… | Worlds & terrain | 2.7 M | 3 k |
| coordination: you can get rid of the quirky port 44433 in all of your docs and code now, since… | Other | 2.4 M | 6 k |
| agent: Merge world-menu-streamed | UI & menus | 2.3 M | 7 k |
| agent: Merge vr-wivrn-linux | Planning & spec | 2.2 M | 8 k |
| agent: Merge globe-ride-from-here | Other | 2.0 M | 7 k |
| agent: Fix GitHub CI hair model failure | Riders & bikes | 1.9 M | 8 k |
| coordination: desktop-bf-perf-oom and other jobs see to be stuck since days on marge, can you … | Other | 1.9 M | 6 k |
| agent: Merge kerbs-off | Other | 1.9 M | 7 k |

## CO2 footprint (estimate)

**≈ 17 kg CO2e (3.0–94)** – about as much as 50 hot five-minute showers. 44 kWh (11–208). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 39 | 15 | 2.1–91 |
| Build machines and coordinator | 4.5 | 1.6 | 0.84–3.0 |
| **Total** | 44 | 17 | 3.0–94 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 2.6 busy | 0.34 | 0.12 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 8.3 busy | 0.62 | 0.21 |
| macos | 10.8 busy | 0.33 | 0.11 |
| marge | 17.7 busy | 2.7 | 0.91 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 8.4 (1.2–50) |
| Build, release & infra | 3.0 (0.39–19) |
| UI & menus | 1.8 (0.28–10) |
| Riders & bikes | 1.0 (0.13–6.5) |
| Worlds & terrain | 0.56 (0.079–3.4) |
| Planning & spec | 0.19 (0.036–1.0) |
| Materials & look | 0.013 (0.001–0.087) |

## Prompts

51 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:02 | in ocw-studio when i try to open the streaming map i get the error that https://ocw-test.newk.it/worlds/grid/blackforest-north-2pass/root.js |
| 00:03 | ./ocw-studio --world 'https://ocw-test.newk.it:44433/worlds/grid/blackforest-north-2pass/root.json#32N' https://ocw-test.newk.it:44433/world |
| 00:16 | move all tasks from leela to other machines |
| 12:04 | what are next unblocked features? |
| 12:53 | World build: i see some kerbs still grabled, how was the workflow for the last built worlds? |
| 14:06 | https://www.openstreetmap.org/way/1227667242#map=18/48.908947/8.424144 that this piece that I just sent an OpenStreetMap, that it's not comp |
| 14:26 | Rule: Include all the roads into the map. the ones with bicycle=no get a sign post indicating that but are still rideable. |
| 14:28 | what is dismount flag for? |
| 14:29 | yes, all roads should end up as ridable in ocw |
| 14:32 | planning: we need to rework how the world is build. whats the current order for terrein/roads/road heights/ kerbs/ plants? |
| 14:36 | lets work on w2d |
| 14:59 | so you say rendering the curbs currently only happens on the client? |
| 15:05 | let's disable kerbs entirely for now, do not display them in game and do not do any preparations for them when building the world. everythin |
| 15:24 | what is the junction fix status? |
| 15:26 | what are the ktx files and why are they all exactly 1.4MB? |
| 15:51 | female bodies: the chest should be about 10-15 cm higher. do some research and comparison with real female bodies. |
| 15:53 | planning: do a nice cyclist cap and replace the square cap from today. |
| 15:54 | planning: make a check that all objects that can be selected or changed for both the bikes and the body that all stuff we have build is link |
| 15:57 | menu change world: remove "No world package found". get streaming worlds from the server and display the regions and make them selectable |
| 15:58 | is everything we decided in the specfile? |
| 16:01 | yes, gaps will fail the test. but also make sure that every category where the parts go (on the bike/torso) has a blue selectable button. wh |
| 16:02 | whats g5 and g7? |
| 16:03 | write the one world plan to spec |
| 16:05 | How do E1-E7 depend on the world build, e.g. the all roads fix and no kerbs thats currently worked on? |
| 16:09 | in the menu change world, make the globe click and zoomable, so that we can select a starting point to ride from there. |
| 16:10 | what are the build drivers you mentioned? |
| 16:12 | are those scripts generic or are they region specific? |
| 16:14 | yes |
| 16:16 | then start working on E1-E7 |
| 16:21 | yes |
| 16:22 | 4.7.5 Q1: b |
| 16:43 | you can move a couple of the queued tasks from marge to leela |
| 17:24 | so what i learned - its not the kerbs that look garbled, its the outlines of the sidewalks |
| 20:09 | So I did some research about the chest height, and for all body types, we should raise it. So the center of the chest should be roughly at t |
| 20:12 | regarding the sidewalks. So yes, we treat the curbs and the sidewalks together now. Move it to W2D. And important is that we have a clear an |
| 20:13 | regarding your question, if footways, paths, driveways, parking aisles, if that counts as a road, what would be the impact of that decision? |
| 20:49 | whats highway=path and bridleway? |
| 20:53 | yes, take highway=path and bridleway, footpath, as well as hiking paths. do not signpost them as no bikes allowed, even if they carry such a |
| 20:56 | do not add car parks for now. routing: closed roads should be never chosen by default, only if the user deliberately goes there in free mode |
| 20:57 | desktop-bf-perf-oom  and other jobs see to be stuck since days on marge, can you check? |
| 21:00 | whats the github action runner doing? i get often mails of its run failed? |
| 21:01 | this job seems to be stuck, too: other running (no marker)	5d 11h	0 %	42.7 MiB world-builder |
| 21:22 | whats the sidewalk agent doing? |
| 21:57 | which are body A,C? |
| 21:58 | merge the changes you made to B, do not change A or C. |
| 22:01 | which jobs are running? |
| 22:02 | which map regions have we build for streaming? can you give me the url where they are? |
| 22:04 | you can get rid of the quirky port 44433 in all of your docs and code now, since everything is reachable via standard https port 443 now. |
| 22:10 | i'll add the new link to the google dev console. help me with that |
| 22:27 | i've added the URLs without 44433 to the google console |
| 22:53 | you need to update your concept of thinking about worlds - we will use streaming only, so we always will have to fetch road and city names f |

## Features

16 spec versions added, 14 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 10.19 | Fixed: in the browser the mouse lands where the menu is drawn at a capped pixel ratio, an… | 02:28 `101da30b` (merge) | – |
| 10.20 | Import a GPX in the browser | 02:53 `9e5fc6b8` (merge) | – |
| 10.21 | PC VR from Linux to a Meta Quest through WiVRn on marge and leela | 02:53 `9e5fc6b8` (merge) | – |
| 10.22 | VR runtime chosen by a setting | 02:53 `9e5fc6b8` (merge) | – |
| 10.23 | Built: vr.runtime picks the OpenXR runtime | 04:02 `5ca6e209` (merge) | ok at 15:10, 28 suites, 2324 passed, 9 failed (commit) |
| 10.24 | One world | 16:06 `deef7a1a` | – |
| 10.25 | The old road blocks go with the first E1 publish | 16:22 `ddcf3816` | – |
| 10.26 | The desktop's streamed ride runs smoothly again and its memory stays bounded | 16:28 `5a532b1e` (merge) | – |
| 10.27 | Kerbs are off | 17:20 `3ab6777d` (merge) | – |
| 10.28 | All roads are in the world and rideable | 18:35 `fa2bd3fe` (merge) | – |
| 10.29 | One build driver for every region | 19:56 `1a8d3952` (merge) | – |
| 10.30 | Every bike and rider option built is on the model and in the lists | 20:28 `bc66b0f6` (merge) | – |
| 10.31 | The World menu lists the streamed worlds from the server with their regions, each selecta… | 20:28 `bc66b0f6` (merge) | – |
| 10.32 | E1 built | 21:50 `fda00735` (merge) | ok at 21:17, 1 suites, 1 passed, 0 failed (commit) |
| 10.33 | A build slot is released when the job ends, even if it leaves daemons behind | 21:50 `fda00735` (merge) | ok at 21:17, 1 suites, 1 passed, 0 failed (commit) |
| 10.34 | Sidewalks are off together with the kerbs | 22:52 `a0f02683` (merge) | – |

## Agent jobs

41 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| day-video-2026-12-16 | aad7258d | 00:00 |  | started |  |  |
| day-video-2026-12-16 | day-vide | 00:00 | 01:26 | reported |  |  |
| merge-web-webgl2-stutter | a8aefe11 | 00:50 | 01:00 | merged |  |  |
| fix-web-pointer-firefox | a409beb2 | 01:24 | 01:25 | reported |  |  |
| merge-fix-web-pointer-firefox | a111c2be | 01:25 | 02:06 | merged |  |  |
| merge-gpx-import-web | a246428e | 02:42 | 02:43 | merged |  |  |
| merge-vr-wivrn-linux | a7e4e479 | 03:05 | 03:05 | merged |  |  |
| vr-runtime-setting | a783039e | 03:06 | 04:02 | merged |  |  |
| vr-runtime-setting | agent-a7 | 03:06 | 04:01 | reported |  |  |
| investigate missing L613 segment | af798187 | 14:07 | 14:13 | reported |  |  |
| bicycle=no roads kept with signs | a76090e1 | 14:26 | 18:35 | reported |  |  |
| kerbs off in game and build | af256cea | 15:06 | 17:19 | reported |  |  |
| female chest height | a6127d19 | 15:51 | 21:37 | reported |  |  |
| world menu streamed worlds | ac2603a8 | 15:57 | 19:21 | reported |  |  |
| options coverage check + workshop buttons | abdf48a5 | 16:01 | 18:59 | reported |  |  |
| one world plan into spec | ad9ff251 | 16:03 | 16:18 | merged |  |  |
| one generic build driver | ab4cd737 | 16:15 | 18:45 | reported |  |  |
| one world E1 block-local road graph | ac9650d5 | 16:16 | 20:39 | reported |  |  |
| desktop-bf-perf-oom | agent-a4 | 16:27 | 16:27 | reported |  |  |
| desktop BF perf + OOM | a4f78068 | 16:27 | 16:27 | reported |  |  |
| merge desktop-bf-perf-oom | a44b10ee | 16:28 | 17:14 | merged |  |  |
| merge kerbs-off | a8b59734 | 17:19 | 17:56 | merged |  |  |
| merge bicycle-no-roads-kept | ac3ee142 | 18:35 | 18:56 | merged |  |  |
| merge build-drivers | ab791a93 | 18:45 | 19:30 | merged |  |  |
| merge options-coverage-check | aaab3d11 | 18:59 | 20:12 | merged |  |  |
| merge world-menu-streamed | a06b9b30 | 19:21 | 20:43 | merged |  |  |
| sidewalks off until W2d | a23b6561 | 20:12 | 22:51 | reported |  |  |
| merge one-world-e1 | a8e27f7f | 20:39 | 21:31 | merged |  |  |
| globe: ride from here | a9e3d32f | 20:43 | 22:48 | reported |  |  |
| paths, bridleways, footways rideable | a0820db3 | 20:53 |  | started |  |  |
| slot lock held by daemons | af11a379 | 21:00 | 21:04 | reported |  |  |
| fix GitHub CI braids model | pending | 21:02 |  | started |  |  |
| fix GitHub CI braids model | a807b1f1 | 21:02 |  | started |  |  |
| merge slot-lock-daemons | ae2f9a42 | 21:04 | 22:49 | merged |  |  |
| E1 part 2: OCWBLK03, first build whole, dirty blocks | ad4f6403 | 21:32 |  | started |  |  |
| merge female-chest-height | aef3d146 | 21:58 | 23:23 | merged |  |  |
| drop port 44433 | a6411f8e | 22:06 |  | started |  |  |
| OCW-ART: drop port 44433 | a7e55fe2 | 22:07 | 22:21 | merged |  |  |
| janitor: old /tmp scratch dirs | ac04958f | 22:42 |  | started |  |  |
| merge globe-ride-from-here | ace8dea7 | 22:48 |  | started |  |  |
| merge sidewalks-off | a6af7976 | 22:51 |  | started |  |  |

## Incidents

137 collected (disk-full 4, janitor-delete 90, machine-offline 16, machine-online 15, runs-failed 1, unit-failed 11), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 92 % |
| 00:09 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 00:14 | machine-offline | leela | leela unreachable (timeout) |
| 00:15 | machine-online | leela | leela back online |
| 00:16 | machine-offline | leela | leela unreachable (timeout) |
| 00:17 | machine-online | leela | leela back online |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-fix-bib-through-jersey/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch-2026-11-16/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch2-2026-11-16/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a51b5465a38a8c407/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a54266deef98aa31a/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a8437896318bedf9a/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-aa613100d7cced9b0/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ab5c245364ad2c44d/ (0.0 GB) |
| 00:24 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae4dcf440ddfecd15/ (0.0 GB) |
| 00:32 | machine-offline | leela | leela unreachable (timeout) |
| 00:47 | janitor-delete | marge | janitor delete OCW-web-webgl2-stutter/target (49.3 GB) |
| 00:47 | janitor-delete | macos | janitor delete OCW-web-webgl2-stutter/target (25.3 GB) |
| 01:10 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 02:05 | janitor-delete | marge | janitor delete OCW-fix-web-pointer-firefox/target (57.5 GB) |
| 02:06 | janitor-delete | macos | janitor delete OCW-fix-web-pointer-firefox/target (27.9 GB) |
| 02:10 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 02:10 | janitor-delete | macos | janitor delete OCW-worktree-agent-a0abe70272d7e0e1f/ (0.0 GB) |
| 02:10 | janitor-delete | macos | janitor delete OCW-worktree-agent-ad1e25db3ea4d58a1/ (0.0 GB) |
| 02:10 | janitor-delete | macos | janitor delete OCW-worktree-agent-ae162327472ee5da2/ (0.0 GB) |
| 02:42 | janitor-delete | macos | janitor delete OCW-gpx-import-web/target (1.9 GB) |
| 02:42 | janitor-delete | marge | janitor delete OCW-gpx-import-web/target (95.0 GB) |
| 02:42 | janitor-delete | marge | janitor delete OCW-merge-gpx-import-web/target (31.7 GB) |
| 03:05 | janitor-delete | marge | janitor delete OCW-vr-wivrn-linux/target (44.2 GB) |
| 03:10 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 03:10 | janitor-delete | macos | janitor delete OCW-agent-vr-x1/ (0.0 GB) |
| 03:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 03:29 | machine-online | Win11Builder | Win11Builder back online |
| 03:38 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:48 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:57 | janitor-delete | marge | janitor delete OCW-fix-fog-legacy-default/ (0.0 GB) |
| 03:58 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:02 | janitor-delete | marge | janitor delete OCW-vr-runtime-setting/target (62.5 GB) |
| 04:02 | janitor-delete | macos | janitor delete OCW-vr-runtime-setting/target (20.3 GB) |
| 04:08 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:10 | janitor-delete | macos | janitor delete OCW-merge-calendar-select/ (0.0 GB) |
| 04:30 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:31 | machine-online | Win11Builder | Win11Builder back online |
| 04:35 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:45 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 04:47 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a0abe70272d7e0e1f/ (0.0 GB) |
| 04:47 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ad1e25db3ea4d58a1/ (0.0 GB) |
| 04:47 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae162327472ee5da2/ (0.0 GB) |
| 05:25 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch3-2026-11-17/ (0.0 GB) |
| 05:47 | disk-full | Win11Builder | disk C: on Win11Builder at 91 % |
| 06:11 | janitor-delete | macos | janitor delete OCW-char-editor-step2/ (0.0 GB) |
| 07:23 | janitor-delete | Win11Builder | janitor delete OCW-char-editor-step2/ (0.0 GB) |
| 10:28 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a351b5f9f0911b5f0/ (0.0 GB) |
| 14:08 | machine-online | leela | leela back online |
| 14:13 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 14:27 | janitor-delete | Win11Builder | janitor delete OCW-merge-char2/ (0.0 GB) |
| 15:13 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 15:13 | janitor-delete | macos | janitor delete OCW-worktree-agent-ad3dd03bd5c95f9f0/target (3.4 GB) |
| 15:30 | janitor-delete | Win11Builder | janitor delete OCW-char-editor-hands/ (0.0 GB) |

## Media

| Time | File |
|---|---|
| 00:20:44 | [002044-web-pointer-firefox-before-firefox-1.25-medium-camera-before.png](002044-web-pointer-firefox-before-firefox-1.25-medium-camera-before.png) |
| 00:20:53 | [002053-web-pointer-firefox-before-firefox-1.25-medium-camera-dragged.png](002053-web-pointer-firefox-before-firefox-1.25-medium-camera-dragged.png) |
| 00:20:59 | [002059-web-pointer-firefox-before-firefox-1.25-medium-camera-wheel.png](002059-web-pointer-firefox-before-firefox-1.25-medium-camera-wheel.png) |
| 00:21:19 | [002119-web-pointer-firefox-before-firefox-1.25-medium-menu-hover-settings.png](002119-web-pointer-firefox-before-firefox-1.25-medium-menu-hover-settings.png) |
| 00:21:23 | [002123-web-pointer-firefox-before-firefox-1.25-medium-menu-settings.png](002123-web-pointer-firefox-before-firefox-1.25-medium-menu-settings.png) |
| 00:21:34 | [002134-web-pointer-firefox-before-firefox-1.25-medium-menu-arrow.png](002134-web-pointer-firefox-before-firefox-1.25-medium-menu-arrow.png) |
| 00:22:06 | [002206-web-pointer-firefox-before-firefox-1.25-medium-unfocused-menu-hover.png](002206-web-pointer-firefox-before-firefox-1.25-medium-unfocused-menu-hover.png) |
| 00:22:25 | [002225-web-pointer-firefox-before-firefox-1.25-medium-unfocused-camera-dragged.png](002225-web-pointer-firefox-before-firefox-1.25-medium-unfocused-camera-dragged.png) |
| 00:22:54 | [002254-web-pointer-firefox-before-firefox-1.25-low-camera-before.png](002254-web-pointer-firefox-before-firefox-1.25-low-camera-before.png) |
| 00:23:02 | [002302-web-pointer-firefox-before-firefox-1.25-low-camera-dragged.png](002302-web-pointer-firefox-before-firefox-1.25-low-camera-dragged.png) |
| 00:23:05 | [002305-web-pointer-firefox-before-firefox-1.25-low-camera-wheel.png](002305-web-pointer-firefox-before-firefox-1.25-low-camera-wheel.png) |
| 00:23:56 | [002356-web-pointer-firefox-before-firefox-1.25-low-menu-hover-settings.png](002356-web-pointer-firefox-before-firefox-1.25-low-menu-hover-settings.png) |
| 00:23:58 | [002358-web-pointer-firefox-before-firefox-1.25-low-menu-settings.png](002358-web-pointer-firefox-before-firefox-1.25-low-menu-settings.png) |
| 00:24:03 | [002403-web-pointer-firefox-before-firefox-1.25-low-menu-arrow.png](002403-web-pointer-firefox-before-firefox-1.25-low-menu-arrow.png) |
| 00:24:28 | [002428-web-pointer-firefox-before-firefox-1.25-low-unfocused-menu-hover.png](002428-web-pointer-firefox-before-firefox-1.25-low-unfocused-menu-hover.png) |
| 00:24:42 | [002442-web-pointer-firefox-before-firefox-1.25-low-unfocused-camera-dragged.png](002442-web-pointer-firefox-before-firefox-1.25-low-unfocused-camera-dragged.png) |
| 00:25:30 | [002530-web-pointer-firefox-before-firefox-1.5-medium-camera-before.png](002530-web-pointer-firefox-before-firefox-1.5-medium-camera-before.png) |
| 00:25:43 | [002543-web-pointer-firefox-before-firefox-1.5-medium-camera-dragged.png](002543-web-pointer-firefox-before-firefox-1.5-medium-camera-dragged.png) |
| 00:25:50 | [002550-web-pointer-firefox-before-firefox-1.5-medium-camera-wheel.png](002550-web-pointer-firefox-before-firefox-1.5-medium-camera-wheel.png) |
| 00:26:19 | [002619-web-pointer-firefox-before-firefox-1.5-medium-menu-hover-settings.png](002619-web-pointer-firefox-before-firefox-1.5-medium-menu-hover-settings.png) |
| 00:26:23 | [002623-web-pointer-firefox-before-firefox-1.5-medium-menu-settings.png](002623-web-pointer-firefox-before-firefox-1.5-medium-menu-settings.png) |
| 00:26:35 | [002635-web-pointer-firefox-before-firefox-1.5-medium-menu-arrow.png](002635-web-pointer-firefox-before-firefox-1.5-medium-menu-arrow.png) |
| 00:27:10 | [002710-web-pointer-firefox-before-firefox-1.5-medium-unfocused-menu-hover.png](002710-web-pointer-firefox-before-firefox-1.5-medium-unfocused-menu-hover.png) |
| 00:27:29 | [002729-web-pointer-firefox-before-firefox-1.5-medium-unfocused-camera-dragged.png](002729-web-pointer-firefox-before-firefox-1.5-medium-unfocused-camera-dragged.png) |
| 00:27:57 | [002757-web-pointer-firefox-before-firefox-1.5-low-camera-before.png](002757-web-pointer-firefox-before-firefox-1.5-low-camera-before.png) |
| 00:28:07 | [002807-web-pointer-firefox-before-firefox-1.5-low-camera-dragged.png](002807-web-pointer-firefox-before-firefox-1.5-low-camera-dragged.png) |
| 00:28:12 | [002812-web-pointer-firefox-before-firefox-1.5-low-camera-wheel.png](002812-web-pointer-firefox-before-firefox-1.5-low-camera-wheel.png) |
| 00:29:02 | [002902-web-pointer-firefox-before-firefox-1.5-low-menu-hover-settings.png](002902-web-pointer-firefox-before-firefox-1.5-low-menu-hover-settings.png) |
| 00:29:07 | [002907-web-pointer-firefox-before-firefox-1.5-low-menu-settings.png](002907-web-pointer-firefox-before-firefox-1.5-low-menu-settings.png) |
| 00:29:41 | [002941-web-pointer-firefox-before-firefox-1.5-low-unfocused-menu-hover.png](002941-web-pointer-firefox-before-firefox-1.5-low-unfocused-menu-hover.png) |
| 00:29:58 | [002958-web-pointer-firefox-before-firefox-1.5-low-unfocused-camera-dragged.png](002958-web-pointer-firefox-before-firefox-1.5-low-unfocused-camera-dragged.png) |
| 00:30:53 | [003053-web-pointer-firefox-before-firefox-1.75-medium-camera-before.png](003053-web-pointer-firefox-before-firefox-1.75-medium-camera-before.png) |
| 00:31:13 | [003113-web-pointer-firefox-before-firefox-1.75-medium-camera-dragged.png](003113-web-pointer-firefox-before-firefox-1.75-medium-camera-dragged.png) |
| 00:31:23 | [003123-web-pointer-firefox-before-firefox-1.75-medium-camera-wheel.png](003123-web-pointer-firefox-before-firefox-1.75-medium-camera-wheel.png) |
| 00:32:04 | [003204-web-pointer-firefox-before-firefox-1.75-medium-menu-hover-settings.png](003204-web-pointer-firefox-before-firefox-1.75-medium-menu-hover-settings.png) |
| 00:32:08 | [003208-web-pointer-firefox-before-firefox-1.75-medium-menu-settings.png](003208-web-pointer-firefox-before-firefox-1.75-medium-menu-settings.png) |
| 00:32:21 | [003221-web-pointer-firefox-before-firefox-1.75-medium-menu-arrow.png](003221-web-pointer-firefox-before-firefox-1.75-medium-menu-arrow.png) |
| 00:32:57 | [003257-web-pointer-firefox-before-firefox-1.75-medium-unfocused-menu-hover.png](003257-web-pointer-firefox-before-firefox-1.75-medium-unfocused-menu-hover.png) |
| 00:33:21 | [003321-web-pointer-firefox-before-firefox-1.75-medium-unfocused-camera-dragged.png](003321-web-pointer-firefox-before-firefox-1.75-medium-unfocused-camera-dragged.png) |
| 00:33:54 | [003354-web-pointer-firefox-before-firefox-1.75-low-camera-before.png](003354-web-pointer-firefox-before-firefox-1.75-low-camera-before.png) |
| 00:34:03 | [003403-web-pointer-firefox-before-firefox-1.75-low-camera-dragged.png](003403-web-pointer-firefox-before-firefox-1.75-low-camera-dragged.png) |
| 00:34:07 | [003407-web-pointer-firefox-before-firefox-1.75-low-camera-wheel.png](003407-web-pointer-firefox-before-firefox-1.75-low-camera-wheel.png) |
| 00:35:00 | [003500-web-pointer-firefox-before-firefox-1.75-low-menu-hover-settings.png](003500-web-pointer-firefox-before-firefox-1.75-low-menu-hover-settings.png) |
| 00:35:05 | [003505-web-pointer-firefox-before-firefox-1.75-low-menu-settings.png](003505-web-pointer-firefox-before-firefox-1.75-low-menu-settings.png) |
| 00:35:33 | [003533-web-pointer-firefox-before-firefox-1.75-low-unfocused-menu-hover.png](003533-web-pointer-firefox-before-firefox-1.75-low-unfocused-menu-hover.png) |
| 00:35:49 | [003549-web-pointer-firefox-before-firefox-1.75-low-unfocused-camera-dragged.png](003549-web-pointer-firefox-before-firefox-1.75-low-unfocused-camera-dragged.png) |
| 00:36:42 | [003642-web-pointer-firefox-after-firefox-1.25-medium-camera-before.png](003642-web-pointer-firefox-after-firefox-1.25-medium-camera-before.png) |
| 00:36:58 | [003658-web-pointer-firefox-after-firefox-1.25-medium-camera-dragged.png](003658-web-pointer-firefox-after-firefox-1.25-medium-camera-dragged.png) |
| 00:37:06 | [003706-web-pointer-firefox-after-firefox-1.25-medium-camera-wheel.png](003706-web-pointer-firefox-after-firefox-1.25-medium-camera-wheel.png) |
| 00:37:36 | [003736-web-pointer-firefox-after-firefox-1.25-medium-menu-hover-settings.png](003736-web-pointer-firefox-after-firefox-1.25-medium-menu-hover-settings.png) |
| 00:37:40 | [003740-web-pointer-firefox-after-firefox-1.25-medium-menu-settings.png](003740-web-pointer-firefox-after-firefox-1.25-medium-menu-settings.png) |
| 00:38:00 | [003800-web-pointer-firefox-after-firefox-1.25-medium-menu-arrow.png](003800-web-pointer-firefox-after-firefox-1.25-medium-menu-arrow.png) |
| 00:38:28 | [003828-web-pointer-firefox-after-firefox-1.25-medium-unfocused-menu-hover.png](003828-web-pointer-firefox-after-firefox-1.25-medium-unfocused-menu-hover.png) |
| 00:38:53 | [003853-web-pointer-firefox-after-firefox-1.25-medium-unfocused-camera-dragged.png](003853-web-pointer-firefox-after-firefox-1.25-medium-unfocused-camera-dragged.png) |
| 00:39:26 | [003926-web-pointer-firefox-after-firefox-1.25-low-camera-before.png](003926-web-pointer-firefox-after-firefox-1.25-low-camera-before.png) |
| 00:39:35 | [003935-web-pointer-firefox-after-firefox-1.25-low-camera-dragged.png](003935-web-pointer-firefox-after-firefox-1.25-low-camera-dragged.png) |
| 00:39:39 | [003939-web-pointer-firefox-after-firefox-1.25-low-camera-wheel.png](003939-web-pointer-firefox-after-firefox-1.25-low-camera-wheel.png) |
| 00:40:00 | [004000-web-pointer-firefox-after-firefox-1.25-low-menu-hover-settings.png](004000-web-pointer-firefox-after-firefox-1.25-low-menu-hover-settings.png) |
| 00:40:02 | [004002-web-pointer-firefox-after-firefox-1.25-low-menu-settings.png](004002-web-pointer-firefox-after-firefox-1.25-low-menu-settings.png) |
| 00:40:10 | [004010-web-pointer-firefox-after-firefox-1.25-low-menu-arrow.png](004010-web-pointer-firefox-after-firefox-1.25-low-menu-arrow.png) |
| 00:40:22 | [004022-web-pointer-firefox-after-firefox-1.25-low-unfocused-menu-hover.png](004022-web-pointer-firefox-after-firefox-1.25-low-unfocused-menu-hover.png) |
| 00:40:37 | [004037-web-pointer-firefox-after-firefox-1.25-low-unfocused-camera-dragged.png](004037-web-pointer-firefox-after-firefox-1.25-low-unfocused-camera-dragged.png) |
| 00:41:12 | [004112-web-pointer-firefox-after-firefox-1.5-medium-camera-before.png](004112-web-pointer-firefox-after-firefox-1.5-medium-camera-before.png) |
| 00:41:19 | [004119-web-pointer-firefox-after-firefox-1.5-medium-camera-dragged.png](004119-web-pointer-firefox-after-firefox-1.5-medium-camera-dragged.png) |
| 00:41:23 | [004123-web-pointer-firefox-after-firefox-1.5-medium-camera-wheel.png](004123-web-pointer-firefox-after-firefox-1.5-medium-camera-wheel.png) |
| 00:41:36 | [004136-web-pointer-firefox-after-firefox-1.5-medium-menu-hover-settings.png](004136-web-pointer-firefox-after-firefox-1.5-medium-menu-hover-settings.png) |
| 00:41:37 | [004137-web-pointer-firefox-after-firefox-1.5-medium-menu-settings.png](004137-web-pointer-firefox-after-firefox-1.5-medium-menu-settings.png) |
| 00:41:42 | [004142-web-pointer-firefox-after-firefox-1.5-medium-menu-arrow.png](004142-web-pointer-firefox-after-firefox-1.5-medium-menu-arrow.png) |
| 00:41:51 | [004151-web-pointer-firefox-after-firefox-1.5-medium-unfocused-menu-hover.png](004151-web-pointer-firefox-after-firefox-1.5-medium-unfocused-menu-hover.png) |
| 00:42:01 | [004201-web-pointer-firefox-after-firefox-1.5-medium-unfocused-camera-dragged.png](004201-web-pointer-firefox-after-firefox-1.5-medium-unfocused-camera-dragged.png) |
| 00:42:23 | [004223-web-pointer-firefox-after-firefox-1.5-low-camera-before.png](004223-web-pointer-firefox-after-firefox-1.5-low-camera-before.png) |
| 00:42:30 | [004230-web-pointer-firefox-after-firefox-1.5-low-camera-dragged.png](004230-web-pointer-firefox-after-firefox-1.5-low-camera-dragged.png) |
| 00:42:34 | [004234-web-pointer-firefox-after-firefox-1.5-low-camera-wheel.png](004234-web-pointer-firefox-after-firefox-1.5-low-camera-wheel.png) |
| 00:42:51 | [004251-web-pointer-firefox-after-firefox-1.5-low-menu-hover-settings.png](004251-web-pointer-firefox-after-firefox-1.5-low-menu-hover-settings.png) |
| 00:42:53 | [004253-web-pointer-firefox-after-firefox-1.5-low-menu-settings.png](004253-web-pointer-firefox-after-firefox-1.5-low-menu-settings.png) |
| 00:43:00 | [004300-web-pointer-firefox-after-firefox-1.5-low-menu-arrow.png](004300-web-pointer-firefox-after-firefox-1.5-low-menu-arrow.png) |
| 00:43:10 | [004310-web-pointer-firefox-after-firefox-1.5-low-unfocused-menu-hover.png](004310-web-pointer-firefox-after-firefox-1.5-low-unfocused-menu-hover.png) |
| 00:43:19 | [004319-web-pointer-firefox-after-firefox-1.5-low-unfocused-camera-dragged.png](004319-web-pointer-firefox-after-firefox-1.5-low-unfocused-camera-dragged.png) |
| 00:43:48 | [004348-web-pointer-firefox-after-firefox-1.75-medium-camera-before.png](004348-web-pointer-firefox-after-firefox-1.75-medium-camera-before.png) |
| 00:43:55 | [004355-web-pointer-firefox-after-firefox-1.75-medium-camera-dragged.png](004355-web-pointer-firefox-after-firefox-1.75-medium-camera-dragged.png) |
| 00:43:59 | [004359-web-pointer-firefox-after-firefox-1.75-medium-camera-wheel.png](004359-web-pointer-firefox-after-firefox-1.75-medium-camera-wheel.png) |
| 00:44:11 | [004411-web-pointer-firefox-after-firefox-1.75-medium-menu-hover-settings.png](004411-web-pointer-firefox-after-firefox-1.75-medium-menu-hover-settings.png) |
| 00:44:13 | [004413-web-pointer-firefox-after-firefox-1.75-medium-menu-settings.png](004413-web-pointer-firefox-after-firefox-1.75-medium-menu-settings.png) |
| 00:44:29 | [004429-web-pointer-firefox-after-firefox-1.75-medium-menu-arrow.png](004429-web-pointer-firefox-after-firefox-1.75-medium-menu-arrow.png) |
| 00:44:46 | [004446-web-pointer-firefox-after-firefox-1.75-medium-unfocused-menu-hover.png](004446-web-pointer-firefox-after-firefox-1.75-medium-unfocused-menu-hover.png) |
| 00:45:06 | [004506-web-pointer-firefox-after-firefox-1.75-medium-unfocused-camera-dragged.png](004506-web-pointer-firefox-after-firefox-1.75-medium-unfocused-camera-dragged.png) |
| 00:45:29 | [004529-web-pointer-firefox-after-firefox-1.75-low-camera-before.png](004529-web-pointer-firefox-after-firefox-1.75-low-camera-before.png) |
| 00:45:34 | [004534-web-pointer-firefox-after-firefox-1.75-low-camera-dragged.png](004534-web-pointer-firefox-after-firefox-1.75-low-camera-dragged.png) |
| 00:45:37 | [004537-web-pointer-firefox-after-firefox-1.75-low-camera-wheel.png](004537-web-pointer-firefox-after-firefox-1.75-low-camera-wheel.png) |
| 00:45:53 | [004553-web-pointer-firefox-after-firefox-1.75-low-menu-hover-settings.png](004553-web-pointer-firefox-after-firefox-1.75-low-menu-hover-settings.png) |
| 00:45:54 | [004554-web-pointer-firefox-after-firefox-1.75-low-menu-settings.png](004554-web-pointer-firefox-after-firefox-1.75-low-menu-settings.png) |
| 00:45:58 | [004558-web-pointer-firefox-after-firefox-1.75-low-menu-arrow.png](004558-web-pointer-firefox-after-firefox-1.75-low-menu-arrow.png) |
| 00:46:07 | [004607-web-pointer-firefox-after-firefox-1.75-low-unfocused-menu-hover.png](004607-web-pointer-firefox-after-firefox-1.75-low-unfocused-menu-hover.png) |
| 00:46:16 | [004616-web-pointer-firefox-after-firefox-1.75-low-unfocused-camera-dragged.png](004616-web-pointer-firefox-after-firefox-1.75-low-unfocused-camera-dragged.png) |
| 00:46:36 | [004636-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-before.png](004636-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-before.png) |
| 00:46:39 | [004639-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-dragged.png](004639-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-dragged.png) |
| 00:46:42 | [004642-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-wheel.png](004642-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-camera-wheel.png) |
| 00:47:14 | [004714-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-hover-settings.png](004714-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-hover-settings.png) |
| 00:47:15 | [004715-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-settings.png](004715-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-settings.png) |
| 00:47:17 | [004717-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-arrow.png](004717-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-menu-arrow.png) |
| 00:47:35 | [004735-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-unfocused-menu-hover.png](004735-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-unfocused-menu-hover.png) |
| 00:47:44 | [004744-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-unfocused-camera-dragged.png](004744-web-pointer-firefox-old-fe81fb68-firefox-1.25-low-unfocused-camera-dragged.png) |
| 00:47:56 | [004756-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-before.png](004756-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-before.png) |
| 00:47:58 | [004758-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-dragged.png](004758-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-dragged.png) |
| 00:48:01 | [004801-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-wheel.png](004801-web-pointer-firefox-chromium-before-chromium-1.25-medium-camera-wheel.png) |
| 00:48:26 | [004826-web-pointer-firefox-chromium-before-chromium-1.25-medium-menu-hover-settings.png](004826-web-pointer-firefox-chromium-before-chromium-1.25-medium-menu-hover-settings.png) |
| 00:48:26 | [004826-web-pointer-firefox-chromium-before-chromium-1.25-medium-menu-settings.png](004826-web-pointer-firefox-chromium-before-chromium-1.25-medium-menu-settings.png) |
| 00:49:03 | [004903-web-pointer-firefox-chromium-before-chromium-1.25-medium-unfocused-menu-hover.png](004903-web-pointer-firefox-chromium-before-chromium-1.25-medium-unfocused-menu-hover.png) |
| 00:49:12 | [004912-web-pointer-firefox-chromium-before-chromium-1.25-medium-unfocused-camera-dragged.png](004912-web-pointer-firefox-chromium-before-chromium-1.25-medium-unfocused-camera-dragged.png) |
| 00:49:24 | [004924-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-before.png](004924-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-before.png) |
| 00:49:27 | [004927-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-dragged.png](004927-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-dragged.png) |
| 00:49:30 | [004930-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-wheel.png](004930-web-pointer-firefox-chromium-before-chromium-1.25-low-camera-wheel.png) |
| 00:49:36 | [004936-web-pointer-firefox-chromium-before-chromium-1.25-low-menu-hover-settings.png](004936-web-pointer-firefox-chromium-before-chromium-1.25-low-menu-hover-settings.png) |
| 00:49:37 | [004937-web-pointer-firefox-chromium-before-chromium-1.25-low-menu-settings.png](004937-web-pointer-firefox-chromium-before-chromium-1.25-low-menu-settings.png) |
| 00:50:14 | [005014-web-pointer-firefox-chromium-before-chromium-1.25-low-unfocused-menu-hover.png](005014-web-pointer-firefox-chromium-before-chromium-1.25-low-unfocused-menu-hover.png) |
| 00:50:23 | [005023-web-pointer-firefox-chromium-before-chromium-1.25-low-unfocused-camera-dragged.png](005023-web-pointer-firefox-chromium-before-chromium-1.25-low-unfocused-camera-dragged.png) |
| 00:50:38 | [005038-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-before.png](005038-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-before.png) |
| 00:50:42 | [005042-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-dragged.png](005042-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-dragged.png) |
| 00:50:45 | [005045-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-wheel.png](005045-web-pointer-firefox-chromium-before-chromium-1.5-medium-camera-wheel.png) |
| 00:51:16 | [005116-web-pointer-firefox-chromium-before-chromium-1.5-medium-menu-hover-settings.png](005116-web-pointer-firefox-chromium-before-chromium-1.5-medium-menu-hover-settings.png) |
| 00:51:16 | [005116-web-pointer-firefox-chromium-before-chromium-1.5-medium-menu-settings.png](005116-web-pointer-firefox-chromium-before-chromium-1.5-medium-menu-settings.png) |
| 00:51:54 | [005154-web-pointer-firefox-chromium-before-chromium-1.5-medium-unfocused-menu-hover.png](005154-web-pointer-firefox-chromium-before-chromium-1.5-medium-unfocused-menu-hover.png) |
| 00:52:03 | [005203-web-pointer-firefox-chromium-before-chromium-1.5-medium-unfocused-camera-dragged.png](005203-web-pointer-firefox-chromium-before-chromium-1.5-medium-unfocused-camera-dragged.png) |
| 00:52:16 | [005216-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-before.png](005216-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-before.png) |
| 00:52:21 | [005221-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-dragged.png](005221-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-dragged.png) |
| 00:52:24 | [005224-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-wheel.png](005224-web-pointer-firefox-chromium-before-chromium-1.5-low-camera-wheel.png) |
| 00:52:30 | [005230-web-pointer-firefox-chromium-before-chromium-1.5-low-menu-hover-settings.png](005230-web-pointer-firefox-chromium-before-chromium-1.5-low-menu-hover-settings.png) |
| 00:52:31 | [005231-web-pointer-firefox-chromium-before-chromium-1.5-low-menu-settings.png](005231-web-pointer-firefox-chromium-before-chromium-1.5-low-menu-settings.png) |
| 00:53:09 | [005309-web-pointer-firefox-chromium-before-chromium-1.5-low-unfocused-menu-hover.png](005309-web-pointer-firefox-chromium-before-chromium-1.5-low-unfocused-menu-hover.png) |
| 00:53:17 | [005317-web-pointer-firefox-chromium-before-chromium-1.5-low-unfocused-camera-dragged.png](005317-web-pointer-firefox-chromium-before-chromium-1.5-low-unfocused-camera-dragged.png) |
| 00:53:34 | [005334-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-before.png](005334-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-before.png) |
| 00:53:39 | [005339-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-dragged.png](005339-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-dragged.png) |
| 00:53:42 | [005342-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-wheel.png](005342-web-pointer-firefox-chromium-after-chromium-1.25-medium-camera-wheel.png) |
| 00:53:47 | [005347-web-pointer-firefox-chromium-after-chromium-1.25-medium-menu-hover-settings.png](005347-web-pointer-firefox-chromium-after-chromium-1.25-medium-menu-hover-settings.png) |
| 00:53:48 | [005348-web-pointer-firefox-chromium-after-chromium-1.25-medium-menu-settings.png](005348-web-pointer-firefox-chromium-after-chromium-1.25-medium-menu-settings.png) |
| 00:54:14 | [005414-web-pointer-firefox-chromium-after-chromium-1.25-medium-unfocused-menu-hover.png](005414-web-pointer-firefox-chromium-after-chromium-1.25-medium-unfocused-menu-hover.png) |
| 00:54:22 | [005422-web-pointer-firefox-chromium-after-chromium-1.25-medium-unfocused-camera-dragged.png](005422-web-pointer-firefox-chromium-after-chromium-1.25-medium-unfocused-camera-dragged.png) |
| 00:54:35 | [005435-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-before.png](005435-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-before.png) |
| 00:54:39 | [005439-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-dragged.png](005439-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-dragged.png) |
| 00:54:42 | [005442-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-wheel.png](005442-web-pointer-firefox-chromium-after-chromium-1.25-low-camera-wheel.png) |
| 00:54:48 | [005448-web-pointer-firefox-chromium-after-chromium-1.25-low-menu-hover-settings.png](005448-web-pointer-firefox-chromium-after-chromium-1.25-low-menu-hover-settings.png) |
| 00:54:49 | [005449-web-pointer-firefox-chromium-after-chromium-1.25-low-menu-settings.png](005449-web-pointer-firefox-chromium-after-chromium-1.25-low-menu-settings.png) |
| 00:55:14 | [005514-web-pointer-firefox-chromium-after-chromium-1.25-low-unfocused-menu-hover.png](005514-web-pointer-firefox-chromium-after-chromium-1.25-low-unfocused-menu-hover.png) |
| 00:55:22 | [005522-web-pointer-firefox-chromium-after-chromium-1.25-low-unfocused-camera-dragged.png](005522-web-pointer-firefox-chromium-after-chromium-1.25-low-unfocused-camera-dragged.png) |
| 00:55:37 | [005537-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-before.png](005537-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-before.png) |
| 00:55:41 | [005541-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-dragged.png](005541-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-dragged.png) |
| 00:55:44 | [005544-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-wheel.png](005544-web-pointer-firefox-chromium-after-chromium-1.5-medium-camera-wheel.png) |
| 00:55:49 | [005549-web-pointer-firefox-chromium-after-chromium-1.5-medium-menu-hover-settings.png](005549-web-pointer-firefox-chromium-after-chromium-1.5-medium-menu-hover-settings.png) |
| 00:55:49 | [005549-web-pointer-firefox-chromium-after-chromium-1.5-medium-menu-settings.png](005549-web-pointer-firefox-chromium-after-chromium-1.5-medium-menu-settings.png) |
| 00:56:14 | [005614-web-pointer-firefox-chromium-after-chromium-1.5-medium-unfocused-menu-hover.png](005614-web-pointer-firefox-chromium-after-chromium-1.5-medium-unfocused-menu-hover.png) |
| 00:56:22 | [005622-web-pointer-firefox-chromium-after-chromium-1.5-medium-unfocused-camera-dragged.png](005622-web-pointer-firefox-chromium-after-chromium-1.5-medium-unfocused-camera-dragged.png) |
| 00:56:33 | [005633-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-before.png](005633-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-before.png) |
| 00:56:37 | [005637-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-dragged.png](005637-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-dragged.png) |
| 00:56:40 | [005640-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-wheel.png](005640-web-pointer-firefox-chromium-after-chromium-1.5-low-camera-wheel.png) |
| 00:56:45 | [005645-web-pointer-firefox-chromium-after-chromium-1.5-low-menu-hover-settings.png](005645-web-pointer-firefox-chromium-after-chromium-1.5-low-menu-hover-settings.png) |
| 00:56:46 | [005646-web-pointer-firefox-chromium-after-chromium-1.5-low-menu-settings.png](005646-web-pointer-firefox-chromium-after-chromium-1.5-low-menu-settings.png) |
| 00:57:12 | [005712-web-pointer-firefox-chromium-after-chromium-1.5-low-unfocused-menu-hover.png](005712-web-pointer-firefox-chromium-after-chromium-1.5-low-unfocused-menu-hover.png) |
| 00:57:20 | [005720-web-pointer-firefox-chromium-after-chromium-1.5-low-unfocused-camera-dragged.png](005720-web-pointer-firefox-chromium-after-chromium-1.5-low-unfocused-camera-dragged.png) |
| 01:25:23 | [012523-web-pointer-firefox-compare-firefox-1.5-low-menu.jpg](012523-web-pointer-firefox-compare-firefox-1.5-low-menu.jpg) |
| 15:10:53 | [151053-bikeno-after-raw-l613-north-after-yaw40.jpg](151053-bikeno-after-raw-l613-north-after-yaw40.jpg) |
| 15:10:57 | [151057-bikeno-before-raw-l613-north-before-yaw40.jpg](151057-bikeno-before-raw-l613-north-before-yaw40.jpg) |
| 15:11:44 | [151144-bikeno-before-raw-l613-north-before-yaw150.jpg](151144-bikeno-before-raw-l613-north-before-yaw150.jpg) |
| 15:11:49 | [151149-bikeno-after-raw-l613-north-after-yaw150.jpg](151149-bikeno-after-raw-l613-north-after-yaw150.jpg) |
| 15:12:38 | [151238-bikeno-after-raw-l613-north-after-yaw220.jpg](151238-bikeno-after-raw-l613-north-after-yaw220.jpg) |
| 15:12:38 | [151238-bikeno-before-raw-l613-north-before-yaw220.jpg](151238-bikeno-before-raw-l613-north-before-yaw220.jpg) |
| 15:32:24 | [153224-bikeno-before-raw-l613-north-before-ground.jpg](153224-bikeno-before-raw-l613-north-before-ground.jpg) |
| 15:33:13 | [153313-bikeno-before-raw-l613-before-aerial.jpg](153313-bikeno-before-raw-l613-before-aerial.jpg) |
| 15:37:24 | [153724-bikeno-after-raw-l613-north-after-ground.jpg](153724-bikeno-after-raw-l613-north-after-ground.jpg) |
| 15:38:19 | [153819-bikeno-l613-north-before-after.jpg](153819-bikeno-l613-north-before-after.jpg) |
| 15:46:48 | [154648-kerbs-off-before-adlerkreisel-rider.jpg](154648-kerbs-off-before-adlerkreisel-rider.jpg) |
| 15:47:01 | [154701-kerbs-off-before-adlerkreisel-top.jpg](154701-kerbs-off-before-adlerkreisel-top.jpg) |
| 15:47:15 | [154715-kerbs-off-before-landstrasse-split-top.jpg](154715-kerbs-off-before-landstrasse-split-top.jpg) |
| 15:47:28 | [154728-kerbs-off-before-schaan-mouth.jpg](154728-kerbs-off-before-schaan-mouth.jpg) |
| 15:47:41 | [154741-kerbs-off-before-triesen-island.jpg](154741-kerbs-off-before-triesen-island.jpg) |
| 15:47:54 | [154754-kerbs-off-after-adlerkreisel-rider.jpg](154754-kerbs-off-after-adlerkreisel-rider.jpg) |
| 15:48:08 | [154808-kerbs-off-after-adlerkreisel-top.jpg](154808-kerbs-off-after-adlerkreisel-top.jpg) |
| 15:48:21 | [154821-kerbs-off-after-landstrasse-split-top.jpg](154821-kerbs-off-after-landstrasse-split-top.jpg) |
| 15:48:34 | [154834-kerbs-off-after-schaan-mouth.jpg](154834-kerbs-off-after-schaan-mouth.jpg) |
| 15:48:48 | [154848-kerbs-off-after-triesen-island.jpg](154848-kerbs-off-after-triesen-island.jpg) |
| 15:49:11 | [154911-kerbs-off-compare-adlerkreisel-rider.jpg](154911-kerbs-off-compare-adlerkreisel-rider.jpg) |
| 15:49:11 | [154911-kerbs-off-compare-adlerkreisel-top.jpg](154911-kerbs-off-compare-adlerkreisel-top.jpg) |
| 15:49:11 | [154911-kerbs-off-compare-landstrasse-split-top.jpg](154911-kerbs-off-compare-landstrasse-split-top.jpg) |
| 15:49:11 | [154911-kerbs-off-compare-schaan-mouth.jpg](154911-kerbs-off-compare-schaan-mouth.jpg) |
| 15:49:12 | [154912-kerbs-off-compare-triesen-island.jpg](154912-kerbs-off-compare-triesen-island.jpg) |
| 16:19:57 | [161957-female-chest-before-stand-a-front.png](161957-female-chest-before-stand-a-front.png) |
| 16:19:57 | [161957-female-chest-before-stand-a-side.png](161957-female-chest-before-stand-a-side.png) |
| 16:19:57 | [161957-female-chest-before-stand-a-three-quarter.png](161957-female-chest-before-stand-a-three-quarter.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-athletic-front.png](161957-female-chest-before-stand-b-athletic-front.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-athletic-side.png](161957-female-chest-before-stand-b-athletic-side.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-athletic-three-quarter.png](161957-female-chest-before-stand-b-athletic-three-quarter.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-curvy-front.png](161957-female-chest-before-stand-b-curvy-front.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-curvy-side.png](161957-female-chest-before-stand-b-curvy-side.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-curvy-three-quarter.png](161957-female-chest-before-stand-b-curvy-three-quarter.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-front.png](161957-female-chest-before-stand-b-front.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-side.png](161957-female-chest-before-stand-b-side.png) |
| 16:19:57 | [161957-female-chest-before-stand-b-three-quarter.png](161957-female-chest-before-stand-b-three-quarter.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-athletic-side.png](161958-female-chest-before-bike-b-athletic-side.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-athletic-three-quarter-front.png](161958-female-chest-before-bike-b-athletic-three-quarter-front.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-curvy-side.png](161958-female-chest-before-bike-b-curvy-side.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-curvy-three-quarter-front.png](161958-female-chest-before-bike-b-curvy-three-quarter-front.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-side.png](161958-female-chest-before-bike-b-side.png) |
| 16:19:58 | [161958-female-chest-before-bike-b-three-quarter-front.png](161958-female-chest-before-bike-b-three-quarter-front.png) |
| 16:19:58 | [161958-female-chest-before-measure-b-athletic.png](161958-female-chest-before-measure-b-athletic.png) |
| 16:19:58 | [161958-female-chest-before-measure-b-curvy.png](161958-female-chest-before-measure-b-curvy.png) |
| 16:19:58 | [161958-female-chest-before-measure-b.png](161958-female-chest-before-measure-b.png) |
| 16:19:58 | [161958-female-chest-before-silhouette-b-athletic.png](161958-female-chest-before-silhouette-b-athletic.png) |
| 16:19:58 | [161958-female-chest-before-silhouette-b-curvy.png](161958-female-chest-before-silhouette-b-curvy.png) |
| 16:19:58 | [161958-female-chest-before-silhouette-b.png](161958-female-chest-before-silhouette-b.png) |
| 16:19:58 | [161958-female-chest-before-stand-c-front.png](161958-female-chest-before-stand-c-front.png) |
| 16:19:58 | [161958-female-chest-before-stand-c-side.png](161958-female-chest-before-stand-c-side.png) |
| 16:19:58 | [161958-female-chest-before-stand-c-three-quarter.png](161958-female-chest-before-stand-c-three-quarter.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-athletic-side.png](164748-female-chest-after-bike-b-athletic-side.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-athletic-three-quarter-front.png](164748-female-chest-after-bike-b-athletic-three-quarter-front.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-curvy-side.png](164748-female-chest-after-bike-b-curvy-side.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-curvy-three-quarter-front.png](164748-female-chest-after-bike-b-curvy-three-quarter-front.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-side.png](164748-female-chest-after-bike-b-side.png) |
| 16:47:48 | [164748-female-chest-after-bike-b-three-quarter-front.png](164748-female-chest-after-bike-b-three-quarter-front.png) |
| 16:47:48 | [164748-female-chest-after-measure-b-athletic.png](164748-female-chest-after-measure-b-athletic.png) |
| 16:47:48 | [164748-female-chest-after-measure-b-curvy.png](164748-female-chest-after-measure-b-curvy.png) |
| 16:47:48 | [164748-female-chest-after-measure-b.png](164748-female-chest-after-measure-b.png) |
| 16:47:48 | [164748-female-chest-after-silhouette-b-athletic.png](164748-female-chest-after-silhouette-b-athletic.png) |
| 16:47:48 | [164748-female-chest-after-silhouette-b-curvy.png](164748-female-chest-after-silhouette-b-curvy.png) |
| 16:47:48 | [164748-female-chest-after-silhouette-b.png](164748-female-chest-after-silhouette-b.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-athletic-front.png](164748-female-chest-after-stand-b-athletic-front.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-athletic-side.png](164748-female-chest-after-stand-b-athletic-side.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-athletic-three-quarter.png](164748-female-chest-after-stand-b-athletic-three-quarter.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-curvy-front.png](164748-female-chest-after-stand-b-curvy-front.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-curvy-side.png](164748-female-chest-after-stand-b-curvy-side.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-curvy-three-quarter.png](164748-female-chest-after-stand-b-curvy-three-quarter.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-front.png](164748-female-chest-after-stand-b-front.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-side.png](164748-female-chest-after-stand-b-side.png) |
| 16:47:48 | [164748-female-chest-after-stand-b-three-quarter.png](164748-female-chest-after-stand-b-three-quarter.png) |
| 17:04:52 | [170452-female-chest-before2-measure-b-athletic.png](170452-female-chest-before2-measure-b-athletic.png) |
| 17:04:52 | [170452-female-chest-before2-measure-b-curvy.png](170452-female-chest-before2-measure-b-curvy.png) |
| 17:04:52 | [170452-female-chest-before2-measure-b.png](170452-female-chest-before2-measure-b.png) |
| 17:29:53 | [172953-0a6be792-shot-wayland-buttons-stand-side.jpg](172953-0a6be792-shot-wayland-buttons-stand-side.jpg) |
| 17:30:14 | [173014-0a6be792-shot-wayland-buttons-stand-front34.jpg](173014-0a6be792-shot-wayland-buttons-stand-front34.jpg) |
| 17:30:34 | [173034-0a6be792-shot-wayland-buttons-stand-cockpit.jpg](173034-0a6be792-shot-wayland-buttons-stand-cockpit.jpg) |
| 17:30:54 | [173054-0a6be792-shot-wayland-buttons-dress-whole.jpg](173054-0a6be792-shot-wayland-buttons-dress-whole.jpg) |
| 17:31:12 | [173112-0a6be792-shot-wayland-buttons-dress-head.jpg](173112-0a6be792-shot-wayland-buttons-dress-head.jpg) |
| 17:31:23 | [173123-buttons-before-dress-head.jpg](173123-buttons-before-dress-head.jpg) |
| 17:31:23 | [173123-buttons-before-dress-whole.jpg](173123-buttons-before-dress-whole.jpg) |
| 17:31:23 | [173123-buttons-before-stand-cockpit.jpg](173123-buttons-before-stand-cockpit.jpg) |
| 17:31:23 | [173123-buttons-before-stand-front34.jpg](173123-buttons-before-stand-front34.jpg) |
| 17:31:23 | [173123-buttons-before-stand-side.jpg](173123-buttons-before-stand-side.jpg) |
| 17:31:26 | [173126-buttons-compare-stand-front34.jpg](173126-buttons-compare-stand-front34.jpg) |
| 17:31:26 | [173126-buttons-compare-stand-side.jpg](173126-buttons-compare-stand-side.jpg) |
| 17:31:27 | [173127-buttons-compare-dress-head.jpg](173127-buttons-compare-dress-head.jpg) |
| 17:31:27 | [173127-buttons-compare-dress-whole.jpg](173127-buttons-compare-dress-whole.jpg) |
| 17:31:27 | [173127-buttons-compare-stand-cockpit.jpg](173127-buttons-compare-stand-cockpit.jpg) |
| 18:14:18 | [181418-world-menu-before-change-world.jpg](181418-world-menu-before-change-world.jpg) |
| 18:20:59 | [182059-world-menu-after-change-world-public.jpg](182059-world-menu-after-change-world-public.jpg) |
| 18:32:06 | [183206-world-menu-after-change-world-testserver.jpg](183206-world-menu-after-change-world-testserver.jpg) |
| 18:32:39 | [183239-world-menu-after-region-selected.jpg](183239-world-menu-after-region-selected.jpg) |
| 18:34:11 | [183411-world-menu-after-riding-black-forest-north.jpg](183411-world-menu-after-riding-black-forest-north.jpg) |
| 18:37:34 | [183734-world-menu-after-change-world-testserver.jpg](183734-world-menu-after-change-world-testserver.jpg) |
| 18:37:41 | [183741-world-menu-compare-before-after.jpg](183741-world-menu-compare-before-after.jpg) |
| 20:11:25 | [201125-female-chest-main-before-measure-b-athletic.png](201125-female-chest-main-before-measure-b-athletic.png) |
| 20:11:25 | [201125-female-chest-main-before-measure-b-curvy.png](201125-female-chest-main-before-measure-b-curvy.png) |
| 20:11:25 | [201125-female-chest-main-before-measure-b.png](201125-female-chest-main-before-measure-b.png) |
| 20:16:20 | [201620-female-chest-after2-bike-b-athletic-side.png](201620-female-chest-after2-bike-b-athletic-side.png) |
| 20:16:20 | [201620-female-chest-after2-bike-b-athletic-three-quarter-front.png](201620-female-chest-after2-bike-b-athletic-three-quarter-front.png) |
| 20:16:20 | [201620-female-chest-after2-bike-b-curvy-side.png](201620-female-chest-after2-bike-b-curvy-side.png) |
| 20:16:20 | [201620-female-chest-after2-bike-b-side.png](201620-female-chest-after2-bike-b-side.png) |
| 20:16:20 | [201620-female-chest-after2-bike-b-three-quarter-front.png](201620-female-chest-after2-bike-b-three-quarter-front.png) |
| 20:16:20 | [201620-female-chest-after2-measure-b-athletic.png](201620-female-chest-after2-measure-b-athletic.png) |
| 20:16:20 | [201620-female-chest-after2-measure-b-curvy.png](201620-female-chest-after2-measure-b-curvy.png) |
| 20:16:20 | [201620-female-chest-after2-measure-b.png](201620-female-chest-after2-measure-b.png) |
| 20:16:20 | [201620-female-chest-after2-silhouette-b-athletic.png](201620-female-chest-after2-silhouette-b-athletic.png) |
| 20:16:20 | [201620-female-chest-after2-silhouette-b-curvy.png](201620-female-chest-after2-silhouette-b-curvy.png) |
| 20:16:20 | [201620-female-chest-after2-silhouette-b.png](201620-female-chest-after2-silhouette-b.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-athletic-front.png](201620-female-chest-after2-stand-b-athletic-front.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-athletic-side.png](201620-female-chest-after2-stand-b-athletic-side.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-athletic-three-quarter.png](201620-female-chest-after2-stand-b-athletic-three-quarter.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-curvy-front.png](201620-female-chest-after2-stand-b-curvy-front.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-curvy-side.png](201620-female-chest-after2-stand-b-curvy-side.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-curvy-three-quarter.png](201620-female-chest-after2-stand-b-curvy-three-quarter.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-front.png](201620-female-chest-after2-stand-b-front.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-side.png](201620-female-chest-after2-stand-b-side.png) |
| 20:16:20 | [201620-female-chest-after2-stand-b-three-quarter.png](201620-female-chest-after2-stand-b-three-quarter.png) |
| 20:16:21 | [201621-female-chest-after2-bike-b-curvy-three-quarter-front.png](201621-female-chest-after2-bike-b-curvy-three-quarter-front.png) |
| 20:17:10 | [201710-female-chest-compare-stand-b-front-before-after.png](201710-female-chest-compare-stand-b-front-before-after.png) |
| 20:17:10 | [201710-female-chest-compare-stand-b-side-before-after.png](201710-female-chest-compare-stand-b-side-before-after.png) |
| 20:17:10 | [201710-female-chest-compare-stand-b-three-quarter-before-after.png](201710-female-chest-compare-stand-b-three-quarter-before-after.png) |
| 20:17:11 | [201711-female-chest-compare-bike-b-side-before-after.png](201711-female-chest-compare-bike-b-side-before-after.png) |
| 20:17:11 | [201711-female-chest-compare-measure-b-before-after.png](201711-female-chest-compare-measure-b-before-after.png) |
| 20:17:11 | [201711-female-chest-compare-stand-b-athletic-front-before-after.png](201711-female-chest-compare-stand-b-athletic-front-before-after.png) |
| 20:17:11 | [201711-female-chest-compare-stand-b-athletic-side-before-after.png](201711-female-chest-compare-stand-b-athletic-side-before-after.png) |
| 20:17:12 | [201712-female-chest-compare-bike-b-athletic-side-before-after.png](201712-female-chest-compare-bike-b-athletic-side-before-after.png) |
| 20:17:12 | [201712-female-chest-compare-measure-b-athletic-before-after.png](201712-female-chest-compare-measure-b-athletic-before-after.png) |
| 20:17:12 | [201712-female-chest-compare-stand-b-athletic-three-quarter-before-after.png](201712-female-chest-compare-stand-b-athletic-three-quarter-before-after.png) |
| 20:17:12 | [201712-female-chest-compare-stand-b-curvy-front-before-after.png](201712-female-chest-compare-stand-b-curvy-front-before-after.png) |
| 20:17:13 | [201713-female-chest-compare-bike-b-curvy-side-before-after.png](201713-female-chest-compare-bike-b-curvy-side-before-after.png) |
| 20:17:13 | [201713-female-chest-compare-measure-b-curvy-before-after.png](201713-female-chest-compare-measure-b-curvy-before-after.png) |
| 20:17:13 | [201713-female-chest-compare-stand-b-curvy-side-before-after.png](201713-female-chest-compare-stand-b-curvy-side-before-after.png) |
| 20:17:13 | [201713-female-chest-compare-stand-b-curvy-three-quarter-before-after.png](201713-female-chest-compare-stand-b-curvy-three-quarter-before-after.png) |
| 21:19:41 | [211941-globe-pick-before-change-world.jpg](211941-globe-pick-before-change-world.jpg) |
| 21:42:59 | [214259-globe-pick-after-1-globe-earth.jpg](214259-globe-pick-after-1-globe-earth.jpg) |
| 21:42:59 | [214259-globe-pick-after-2-globe-black-forest-north.jpg](214259-globe-pick-after-2-globe-black-forest-north.jpg) |
| 21:42:59 | [214259-globe-pick-after-3-pick-ride-from-here.jpg](214259-globe-pick-after-3-pick-ride-from-here.jpg) |
| 21:42:59 | [214259-globe-pick-after-4-not-built-yet.jpg](214259-globe-pick-after-4-not-built-yet.jpg) |
| 21:42:59 | [214259-globe-pick-after-5-riding-from-the-pick.jpg](214259-globe-pick-after-5-riding-from-the-pick.jpg) |
| 21:43:09 | [214309-globe-pick-compare-before-after-globe.jpg](214309-globe-pick-compare-before-after-globe.jpg) |
| 21:43:09 | [214309-globe-pick-compare-before-after.jpg](214309-globe-pick-compare-before-after.jpg) |
| 22:41:07 | [224107-sidewalks-off-before-adlerkreisel-rider.jpg](224107-sidewalks-off-before-adlerkreisel-rider.jpg) |
| 22:41:20 | [224120-sidewalks-off-before-adlerkreisel-top.jpg](224120-sidewalks-off-before-adlerkreisel-top.jpg) |
| 22:41:34 | [224134-sidewalks-off-before-landstrasse-split-top.jpg](224134-sidewalks-off-before-landstrasse-split-top.jpg) |
| 22:41:48 | [224148-sidewalks-off-before-schaan-mouth.jpg](224148-sidewalks-off-before-schaan-mouth.jpg) |
| 22:42:02 | [224202-sidewalks-off-before-triesen-island.jpg](224202-sidewalks-off-before-triesen-island.jpg) |
| 22:42:16 | [224216-sidewalks-off-after-adlerkreisel-rider.jpg](224216-sidewalks-off-after-adlerkreisel-rider.jpg) |
| 22:42:30 | [224230-sidewalks-off-after-adlerkreisel-top.jpg](224230-sidewalks-off-after-adlerkreisel-top.jpg) |
| 22:42:43 | [224243-sidewalks-off-after-landstrasse-split-top.jpg](224243-sidewalks-off-after-landstrasse-split-top.jpg) |
| 22:42:57 | [224257-sidewalks-off-after-schaan-mouth.jpg](224257-sidewalks-off-after-schaan-mouth.jpg) |
| 22:43:11 | [224311-sidewalks-off-after-triesen-island.jpg](224311-sidewalks-off-after-triesen-island.jpg) |
| 22:43:44 | [224344-sidewalks-off-compare-adlerkreisel-rider.jpg](224344-sidewalks-off-compare-adlerkreisel-rider.jpg) |
| 22:43:44 | [224344-sidewalks-off-compare-adlerkreisel-top.jpg](224344-sidewalks-off-compare-adlerkreisel-top.jpg) |
| 22:43:45 | [224345-sidewalks-off-compare-landstrasse-split-top.jpg](224345-sidewalks-off-compare-landstrasse-split-top.jpg) |
| 22:43:45 | [224345-sidewalks-off-compare-schaan-mouth.jpg](224345-sidewalks-off-compare-schaan-mouth.jpg) |
| 22:43:45 | [224345-sidewalks-off-compare-triesen-island.jpg](224345-sidewalks-off-compare-triesen-island.jpg) |
