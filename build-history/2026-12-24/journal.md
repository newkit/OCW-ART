# OCW build diary – day 44, 2026-12-24

67 commits (19 merges), +18869 / −1334 lines, 3425 images, 114 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:04 | `3fd4e1f0` | Spec: two halves of a street follow the ground, Tenerife's numbers |
| 00:26 | `90fcb1a7` (merge) | Merge remote-tracking branch 'origin/main' into surface-solve-steps-2 |
| 00:53 | `ca8b3184` | The build dashboard shows with which Claude model each agent and job runs |
| 01:59 | `aa39593a` (merge) | Merge dashboard-job-model (merge queue, batch 51) |
| 01:59 | `a10de526` | Spec: version numbers at landing (11.81) |
| 02:01 | `72a37979` (merge) | Merge surface-solve-steps-2 (merge queue, batch 52) |
| 02:01 | `186c496f` | Spec: next rows in queue order (merge queue, batch 52) |
| 02:21 | `5daae0db` | Spec: version numbers at landing (11.83, 11.82) |
| 02:22 | `f41ab78f` | The long lean ride's test starts at a fixed time of day |
| 02:45 | `133b7926` | Every way under another road is open, and the world build fails if one is closed |
| 02:56 | `61ce1c44` (merge) | Merge fix-flaky-stream-test (merge queue, batch 53) |
| 04:12 | `38c7c407` (merge) | Merge remote-tracking branch 'origin/main' into open-underpasses |
| 04:15 | `e265a4f0` | A place picked in Where to ride joins a public ride open near it |
| 04:49 | `3dee2a0c` (merge) | Merge pick-joins-room (merge queue, batch 54) |
| 04:49 | `a91eb6ae` | Spec: next rows in queue order (merge queue, batch 54) |
| 05:17 | `3d00cb11` | <machine>: a new big Linux build machine takes over the world builds |
| 05:25 | `95ed95f9` | Spec: version numbers at landing (11.84) |
| 05:26 | `bd0f73d6` (merge) | Merge open-underpasses (merge queue, batch 55) |
| 05:26 | `0ffa4746` | Spec: next rows in queue order (merge queue, batch 55) |
| 05:55 | `9e8ad2b5` | Spec: version numbers at landing (11.85) |
| 06:04 | `90a6cbea` (merge) | Merge build-machine-<machine> (merge queue, batch 56) |
| 06:04 | `a4c8842e` | Spec: next rows in queue order (merge queue, batch 56) |
| 06:05 | `7c8f8a2a` | test-remote: count the clean-up thresholds by name, not by line |
| 06:52 | `b32f292f` | Spec: version numbers at landing (11.86) |
| 06:53 | `2d14dfdd` (merge) | Merge fix-gc-help-test (merge queue, batch 57) |
| 09:39 | `e72b0a8e` | Browser checks follow the app: GPS line with the HUD details, FIT and GPX in the ride's folder, steering taps clear of the Devices panel and the navi, the soft lock at 0 W |
| 11:02 | `81471b8e` | Browser checks follow the app; ↓ lowers a virtual power set again after the soft lock |
| 12:01 | `efed45f1` (merge) | Merge fix-web-checks (merge queue, batch 58) |
| 12:01 | `bf801018` | Spec: version numbers at landing (11.87) |
| 12:02 | `44972f37` | Cycling glasses: seven own, unbranded pairs that cost hearts, with a free frame colour |
| 12:06 | `fb47389c` | Imperial units everywhere the rider reads distances, heights and speeds |
| 12:50 | `8d4b08be` | Cycling glasses: bought for hearts in the workshop app's browser test, whose pictures are checked for garbling; two riders framed whole |
| 13:08 | `c1eea50a` | The wall between two roads stands beside the lower one, no longer in its lane |
| 13:08 | `df0bcad1` (merge) | Merge origin/main into narrow-lower-road |
| 13:44 | `1f78fc30` | Cycling glasses: a needless conversion in the fit test removed (clippy) |
| 14:23 | `a18c3308` (merge) | Merge cycling-sunglasses (merge queue, batch 59) |
| 14:23 | `73edf2af` | Spec: next rows in queue order (merge queue, batch 59) |
| 15:14 | `6a6373ba` | Spec: version numbers at landing (11.88) |
| 15:15 | `76dc8a2f` (merge) | Merge imperial-units-everywhere (merge queue, batch 60) |
| 15:15 | `078ca967` | Spec: next rows in queue order (merge queue, batch 60) |
| 15:16 | `6d893770` | A wall's top ends at the near edge of the lower road's corner; spec 4.8.6 |
| 15:44 | `6dd7dbe3` | Spec: version numbers at landing (11.89) |
| 16:24 | `1bcc0e6c` (merge) | Merge narrow-lower-road (merge queue, batch 61) |
| 16:24 | `6f71740a` | Spec: next rows in queue order (merge queue, batch 61) |
| 16:38 | `a3351b33` | Nothing obstructs the road: walls-check sweeps every way's clear profile, and no rock or plant beside a road reaches over a lower one |
| 17:15 | `57913e29` | Spec: version numbers at landing (11.90) |
| 17:59 | `62ba7b40` | Self-tinting lens for every pair of glasses, lenses that mirror the sky, rounder shields, the casual pair at the face |
| 18:44 | `3af1d8fe` (merge) | Merge origin/main into nothing-obstructs-the-road |
| 19:20 | `1b6999b8` | Plants and rocks keep off squares and tunnels' roads, and a road's space takes its profile's heights on long straight stretches |
| 19:29 | `51656c58` | Tests of the clear check's gates |
| 19:30 | `81920c2f` | Memory guard: our jobs no longer push a build machine into heavy swapping |
| 19:33 | `5dcfea87` | Memory guard: a run given up for memory is no failed check or build try |
| 19:46 | `8f7e4e56` | Scenes of the places the clear check found |
| 19:47 | `76c7f2dc` | Spec 14 Phase 4, 4C: the lens' measured frame time (v-next) |
| 19:48 | `51364003` (merge) | Merge sunglasses-self-tinting (merge queue, batch 62) |
| 19:48 | `0f4cdcc0` | Spec: next rows in queue order (merge queue, batch 62) |
| 20:31 | `65d81150` | The clear check finds walls in the room a road was narrowed by |
| 20:36 | `3657cf9a` | Spec: version numbers at landing (11.91) |
| 20:36 | `17a64b8f` (merge) | Merge remote-memory-guard (merge queue, batch 63) |
| 20:36 | `cc6654d7` | Spec: next rows in queue order (merge queue, batch 63) |
| 20:58 | `4535a0c0` | Two app tests no longer fail now and then |
| 21:31 | `e07f4d3c` | Spec: version numbers at landing (11.92) |
| 21:32 | `86c527dc` (merge) | Merge flaky-app-tests (merge queue, batch 64) |
| 21:34 | `21a1bda7` | The clear check sweeps the insides of tunnels for plants, ground detail and objects |
| 21:52 | `ae53f669` (merge) | Merge remote-tracking branch 'origin/main' into nothing-obstructs-the-road |
| 22:50 | `d6cab427` | Nothing obstructs the road: the rule, its inventory, counts and stages in the spec; rocks keep their whole size off every road |
| 23:59 | `106720a5` | Spec: the Steg tunnel's tree is found by the check |

## Builds and build servers

700 build/test runs on the build machines, 256.9 h in total, 67 failed; 1437 server samples; cargo compiled 163425 crates in 102.2 h, 54.8 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 1 | 1.9 | 1.7 | 25 | 0.0 | 0 | 100% |
| <machine> | 68 | 26.3 | 14.3 | 24196 | 2.3 | 6 | 100% |
| leela | 174 | 53.3 | 15.3 | 19816 | 7.1 | 11 | 97% |
| macos | 101 | 20.6 | 12.4 | 23059 | 1.4 | 8 | 100% |
| marge | 162 | 81.2 | 18.5 | 40830 | 38.0 | 11 | 100% |
| ocw-ibg-build | 116 | 45.8 | 20.7 | 23313 | 0.3 | 23 | 100% |
| paris | 78 | 27.8 | 19.3 | 32186 | 5.9 | 8 | 100% |

Failed runs:

- 00:04 ocw-ibg-build: `cargo test -p ocw-assets --lib joinery && cargo test -p ocw-render --lib -- spec` (exit 101, log `build-log/000445-ocw-ibg-build-1954612.log`)
- 00:26 paris: `cargo metadata --locked --format-version 1 >/dev/null || cargo metadata --format` (exit 101, log `build-log/002636-paris-2152800.log`)
- 00:55 macos: `. ~/.cargo/env; cargo fmt --all --check && cargo clippy -p ocw-render --all-targ` (exit 1, log `build-log/005524-macos-2472523.log`)
- 00:42 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/004255-ocw-ibg-build-2389569.log`)
- 00:55 leela: `set -e; . ~/.cargo/env; cargo build --release -p ocw-desktop 2>&1 | grep -E ^err` (exit 1, log `build-log/005536-leela-2472910.log`)
- 01:20 ocw-ibg-build: `cargo test -p ocw-render --lib sky && cargo test -p ocw-render --lib world_globa` (exit 101, log `build-log/012046-ocw-ibg-build-2581532.log`)
- 01:17 leela: `git apply m1-to-after.patch && python3 - <<'P' p='crates/ocw-render/src/package.` (exit 1, log `build-log/011740-leela-2530551.log`)
- 01:56 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/015605-marge-2899400.log`)
- 02:15 paris: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/021557-paris-3031485.log`)
- 02:55 paris: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/025501-paris-3378450.log`)
- 02:49 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/024954-leela-3371601.log`)
- 02:46 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/024615-leela-3319015.log`)
- 02:45 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/024508-ocw-ibg-build-3282581.log`)
- 03:03 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/030354-ocw-ibg-build-3392902.log`)
- 05:07 macos: `cargo test -p ocw-render --lib -- hemisphere terrain_shadow sky shader_ready wor` (exit 101, log `build-log/050712-macos-3740021.log`)
- 05:41 ocw-ibg-build: `cargo clippy -p ocw-world -p ocw-render --all-targets -- -D warnings 2>&1 | tail` (exit 101, log `build-log/054111-ocw-ibg-build-3867705.log`)
- 05:45 ocw-ibg-build: `W=/srv/build/ocw-two-pass; find $W/tenerife-main-20261221 $W/blackforest-north-c` (exit 1, log `build-log/054549-ocw-ibg-build-3920470.log`)
- 05:15 leela: `scripts/zz-nan-run.sh` (exit 123, log `build-log/051526-leela-3752858.log`)
- 05:54 ocw-ibg-build: `cargo clippy -p ocw-world -p ocw-render --all-targets -- -D warnings 2>&1 | tail` (exit 101, log `build-log/055438-ocw-ibg-build-3971462.log`)
- 06:02 ocw-ibg-build: `W=/srv/build/ocw-two-pass; cargo build --release -p world-builder 2>&1 | grep -E` (exit 1, log `build-log/060236-ocw-ibg-build-3986350.log`)
- 06:08 ocw-ibg-build: `cargo clippy -p ocw-world -p ocw-render --all-targets -- -D warnings 2>&1 | tail` (exit 101, log `build-log/060808-ocw-ibg-build-4094357.log`)
- 06:11 ocw-ibg-build: `cargo test -p ocw-render --lib -- light_grid::tests::no_light --nocapture 2>&1` (exit 101, log `build-log/061112-ocw-ibg-build-4099404.log`)
- 06:01 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/060135-macos-3984121.log`)
- 06:01 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/060136-leela-3984122.log`)
- 07:31 <machine>: `OCW_REQUIRE_MODELS=0 cargo build --release -p world-builder --example stack_coun` (exit 2, log `build-log/073109-<machine>-267740.log`)
- 07:19 ocw-ibg-build: `bash stack-run1.sh` (exit 101, log `build-log/071939-ocw-ibg-build-169975.log`)
- 07:39 marge: `cargo clippy -p ocw-world -p ocw-sim -p ocw-client -p ocw-render --all-targets -` (exit 101, log `build-log/073911-marge-279620.log`)
- 07:50 leela: `make test-web` (exit 2, log `build-log/075054-leela-296387.log`)
- 07:43 marge: `cargo clippy -p ocw-world -p ocw-sim -p ocw-client -p ocw-render --all-targets -` (exit 101, log `build-log/074339-marge-286880.log`)
- 08:01 ocw-ibg-build: ` export OCW_REQUIRE_MODELS=0 cargo build --release -p world-builder --example wa` (exit 1, log `build-log/080113-ocw-ibg-build-316261.log`)
- 07:32 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/073209-marge-269535.log`)
- 08:00 marge: `cargo clippy -p ocw-world -p ocw-sim -p ocw-client -p ocw-render --all-targets -` (exit 101, log `build-log/080013-marge-313914.log`)
- 08:35 leela: `ls data; ls apps/world-builder/src | head -50; ls target/release | grep -i world` (exit 1, log `build-log/083543-leela-451997.log`)
- 08:49 ocw-ibg-build: `cargo build --release -p ocw-worldgen --example crit_probe 2>&1 | grep -E "^(err` (exit 9, log `build-log/084923-ocw-ibg-build-552929.log`)
- 08:50 <machine>: `S=data/stack; O=$S/out; T=$HOME/ocw-two-pass; mkdir -p $O; B=target/release/exam` (exit 9, log `build-log/085021-<machine>-554508.log`)
- 08:35 ocw-ibg-build: `set -- 1 andorra:put-andorra-after/pieces/r0c0.ocwpkg li:open-underpasses/li.ocw` (exit 101, log `build-log/083533-ocw-ibg-build-451595.log`)
- 08:55 leela: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/085533-leela-568464.log`)
- 09:55 ocw-ibg-build: `P=~/ocw-two-pass; D=$P/narrow-lower-road; W=after4 R="andorra:put-andorra-after/` (exit 101, log `build-log/095519-ocw-ibg-build-722815.log`)
- 10:56 ocw-ibg-build: `set -o pipefail P=~/ocw-two-pass; D=$P/narrow-lower-road; W=after5 R="andorra:pu` (exit 1, log `build-log/105607-ocw-ibg-build-895486.log`)
- 12:17 leela: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/121749-leela-1108489.log`)
- 12:17 paris: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/121749-paris-1108488.log`)
- 12:51 macos: `ocw_rc=0; ocw_s=$(date +%s); ( cargo fmt --all -- --check ); ocw_x=$?; echo "@@s` (exit 1, log `build-log/125104-macos-1245868.log`)
- 12:39 ocw-ibg-build: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/123950-ocw-ibg-build-1228888.log`)
- 12:51 <machine>: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/125105-<machine>-1245869.log`)
- 13:43 macos: `cargo test -p ocw-assets --features tools relief 2>&1 | tail -30; cargo run -q -` (exit 1, log `build-log/134344-macos-1399880.log`)
- 13:39 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/133913-marge-1390332.log`)
- 14:52 marge: `OCW_PROFILE=release scripts/render-scenes.sh --scenes scripts/obstruct/scenes.to` (exit 1, log `build-log/145240-marge-1705821.log`)
- 15:39 paris: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/153911-paris-1865324.log`)
- 16:43 ocw-ibg-build: `cargo fmt --all -- --check && cargo clippy --workspace --all-targets -- -D warni` (exit 101, log `build-log/164312-ocw-ibg-build-2043706.log`)
- 18:20 <machine>: `cargo test -p ocw-render --lib the_far_road_is` (exit 101, log `build-log/182050-<machine>-2175093.log`)
- 19:06 paris: `source ~/.cargo/env; cargo clippy -p ocw-render -p world-builder -p ocw-worldgen` (exit 101, log `build-log/190642-paris-2236648.log`)
- 19:56 marge: `ocw_rc=0; ocw_s=$(date +%s); ( if cargo nextest --version >/dev/null 2>&1; then ` (exit 1, log `build-log/195627-marge-2437843.log`)
- 21:47 marge: `cargo run --release -q -p ocw-assets --example hair-preview -- /var/tmp/hs-befor` (exit 254, log `build-log/214738-marge-2626270.log`)
- 21:56 marge: `bash -c 'D=$PWD/target/hs-a1; rm -rf $D; cargo run --release -q -p ocw-assets --` (exit 1, log `build-log/215635-marge-2643642.log`)
- 22:01 <machine>: `cargo test -p ocw-assets --lib -- vehicles kinds; cargo test -p ocw-render --lib` (exit 101, log `build-log/220155-<machine>-2655850.log`)
- 22:16 <machine>: `cargo clippy -p ocw-assets -p ocw-render --all-targets -- -D warnings && cargo t` (exit 101, log `build-log/221650-<machine>-2682273.log`)
- 22:09 leela: `make test-hdr-shot` (exit 2, log `build-log/220956-leela-2671224.log`)
- 22:44 paris: `V=$HOME/.cache/ocw/playwright-venv; [ -x $V/bin/python ] || { python3 -m venv $V` (exit 1, log `build-log/224420-paris-2724872.log`)
- 22:50 paris: `cargo test -p ocw-client -p ocw-ui -p ocw-web -p ocw-render 2>&1 | tail -80; exi` (exit 101, log `build-log/225059-paris-2757269.log`)
- 22:50 macos: `cargo clippy -p ocw-client -p ocw-ui -p ocw-web -p ocw-render -p ocw-desktop --a` (exit 101, log `build-log/225055-macos-2756018.log`)
- 23:17 macos: `cargo clippy -p ocw-client -p ocw-ui -p ocw-web -p ocw-render -p ocw-desktop --a` (exit 101, log `build-log/231702-macos-2808258.log`)
- 23:17 ocw-ibg-build: `export OCW_AUDIO=off; r=0; cargo clippy -p ocw-render -p ocw-ui -p ocw-desktop -` (exit 1, log `build-log/231704-ocw-ibg-build-2808644.log`)
- 23:28 ocw-ibg-build: `export OCW_AUDIO=off; r=0; cargo clippy -p ocw-render -p ocw-ui -p ocw-desktop -` (exit 1, log `build-log/232852-ocw-ibg-build-2826745.log`)
- 23:41 ocw-ibg-build: `export PLAYWRIGHT_VENV=$PWD/target/pw-venv OCW_BROWSER_CACHE=$PWD/target/pw-brow` (exit 1, log `build-log/234142-ocw-ibg-build-2844843.log`)
- 23:48 ocw-ibg-build: `export PLAYWRIGHT_VENV=$PWD/target/pw-venv OCW_BROWSER_CACHE=$PWD/target/pw-brow` (exit 124, log `build-log/234832-ocw-ibg-build-2858453.log`)
- 23:17 macos: `r=0; cargo fmt --all --check || r=1; make test-web-build || r=1; cargo clippy -p` (exit 1, log `build-log/231704-macos-2808674.log`)
- 23:17 marge: `set -u export OCW_AUDIO=off WEB_GPU=webgpu make deps-web >/dev/null && make web ` (exit 1, log `build-log/231738-marge-2810876.log`)

Longest runs:

- 149 min on marge: `scripts/vehicle-shots.py --only 'motorbike-*' --out test-output/vs1-after; mapfi`
- 149 min on leela: `cargo build --release -p ocw-desktop 2>&1 | tail -1 python3 - <<'P' import subpr`
- 147 min on marge: `bash -c 'D=$PWD/target/hs-a3; rm -rf $D; cargo test --release -p ocw-assets --li`
- 147 min on marge: `set -u cargo build --release -p ocw-desktop -p world-builder 2>&1 | grep -E "^er`
- 138 min on marge: `O=test-output/workshop-plan2; rm -rf $O; mkdir -p $O; python3 tmp-plan/today2.py`

## Token usage

984.0 M tokens in 4,319 model messages (output 4.4 M, cache reads 883.4 M, cache writes 96.2 M, uncached input 10 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 654.3 M | 2.8 M | 2,849 |
| Materials & look | 88.8 M | 534 k | 375 |
| Planning & spec | 60.3 M | 211 k | 267 |
| Riders & bikes | 45.8 M | 240 k | 201 |
| Audio & voice | 36.3 M | 249 k | 168 |
| Sky, time & weather | 36.1 M | 178 k | 157 |
| UI & menus | 24.4 M | 69 k | 101 |
| Art project | 22.5 M | 70 k | 131 |
| Build, release & infra | 15.6 M | 121 k | 70 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Rule: nothing obstructs the road | Other | 52.2 M | 183 k |
| agent: Close parallel roads: wall beside the lower road | Other | 49.2 M | 250 k |
| agent: Realism GI3b: light grid uploads and filling | Other | 41.4 M | 175 k |
| agent: Realism GI3: global illumination in the picture | Other | 37.2 M | 195 k |
| agent: Day videos: new sounds and flow | Audio & voice | 36.3 M | 249 k |
| agent: Tunnel portals: nothing inside, no holes | Materials & look | 33.5 M | 210 k |
| agent: Realism TX5: leaf pattern on tree crowns | Other | 32.2 M | 167 k |
| agent: Day video for 2026-12-23 | Other | 32.1 M | 71 k |
| agent: Merge main into the realism branch | Other | 31.7 M | 113 k |
| agent: Realism: less memory on phones | Other | 28.5 M | 74 k |
| agent: Realism TX29a: shutters and front doors | Other | 28.2 M | 93 k |
| agent: Realism GI4: riders and cars in the light grid | Riders & bikes | 27.5 M | 130 k |
| agent: Realism: relief lit from the right side | Other | 26.9 M | 108 k |
| agent: Realism G1: small plants in 3D | Planning & spec | 26.1 M | 97 k |
| agent: Seven new cycling sunglasses | Other | 25.7 M | 133 k |
| agent: Imperial units in profile and GPS line | Other | 23.2 M | 81 k |
| coordination | Art project | 22.5 M | 70 k |
| agent: No fence inside a fence | Other | 22.4 M | 133 k |
| agent: Realism TX30: textures for vehicles | Materials & look | 22.0 M | 161 k |
| agent: Realism TX4a: bark on the trees | Other | 20.8 M | 69 k |
| agent: Sunglasses S2 self-tinting lens | Other | 20.8 M | 120 k |
| agent: Roads under roads: opening stays open | Other | 19.5 M | 63 k |
| coordination: [{'text': 'Plan for real cyclists sunglasses. get their price and link them in t… | Planning & spec | 18.1 M | 56 k |
| agent: Realism TX13: walls, fences, gates textures | Materials & look | 18.0 M | 119 k |
| coordination: [{'text': 'And can you add to the build dashboard to the jobs with which model t… | UI & menus | 17.5 M | 18 k |
| agent: Fix the failing browser checks | Planning & spec | 15.3 M | 51 k |
| coordination: [Image: original 3848x1080, displayed at 2576x723. Multiply coordinates by 1.49 … | Other | 15.2 M | 24 k |
| agent: Realism L1b: desktop sky in true blue | Sky, time & weather | 15.0 M | 82 k |
| agent: Realism L2b: sky light on riders and cars | Sky, time & weather | 14.6 M | 76 k |
| agent: Helmets: closed shells, real vents | Other | 14.1 M | 76 k |
| agent: Vehicle shapes: motorbike and rider | Riders & bikes | 13.5 M | 105 k |
| agent: Memory guard for remote build jobs | Build, release & infra | 13.2 M | 103 k |
| agent: Realism fix: green faces, wet-looking slope | Other | 12.8 M | 70 k |
| coordination: [Image: original 2892x810, displayed at 2576x721. Multiply coordinates by 1.12 t… | Other | 12.0 M | 25 k |
| agent: Vehicle shapes: bus, lorries, tractor | Other | 12.0 M | 135 k |
| agent: Where to ride joins an open room | Other | 11.5 M | 41 k |
| coordination: [{'text': 'Are there already textures on the fences and gates?', 'type': 'text'}… | Materials & look | 11.1 M | 29 k |
| agent: Vehicle shapes: cars and van | Other | 11.1 M | 82 k |
| coordination: [{'text': 'Do it now: make the lower road a little narrower there and put the wa… | Other | 9.5 M | 19 k |
| coordination: [Image: original 5760x1080, displayed at 2576x483. Multiply coordinates by 2.24 … | Other | 9.4 M | 32 k |

## CO2 footprint (estimate)

**≈ 38 kg CO2e (8.6–178)** – about as much as a toaster glowing for 110 hours. 100 kWh (33–397). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 87 | 33 | 6.7–169 |
| Build machines and coordinator | 12 | 4.3 | 1.9–9.3 |
| **Total** | 100 | 38 | 8.6–178 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 1.9 busy | 0.25 | 0.085 |
| <machine> | 18.8 busy | 1.9 | 0.65 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 20.9 busy | 1.6 | 0.54 |
| macos | 15.7 busy | 0.47 | 0.16 |
| marge | 24.4 busy | 3.7 | 1.3 |
| ocw-ibg-build | 22.9 busy | 2.3 | 0.79 |
| paris | 16.7 busy | 1.7 | 0.57 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 23 (4.7–114) |
| Materials & look | 2.9 (0.56–15) |
| Planning & spec | 2.1 (0.43–10) |
| Sky, time & weather | 1.5 (0.35–7.1) |
| Riders & bikes | 1.4 (0.27–7.5) |
| Audio & voice | 0.98 (0.16–5.5) |
| Art project | 0.65 (0.12–3.5) |
| UI & menus | 0.51 (0.063–3.3) |
| Build, release & infra | 0.48 (0.090–2.5) |

## Prompts

13 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:25 | Yeah, I didn't mean to interrupt. This button is really poorly placed in the Claude app. So can we make a rule that whenever I press that st |
| 00:43 | And can you add to the build dashboard to the jobs with which model they run? |
| 07:16 | Do it now: make the lower road a little narrower there and put the wall beside it instead of on it. I recommend this. |
| 10:05 | Plan for real cyclists sunglasses. get their price and link them in the inventory |
| 14:47 | make textures for vehicles |
| 20:31 | yes |
| 21:24 | install the very same binary from marges kios to leela |
| 21:27 | Are there already textures on the fences and gates? |
| 22:40 | selecting a startpoint from the menu does not work. i am asked if i want to ride there, but after confirming, nothing happens |
| 22:42 | in unicorn mode, remove the crosshair. whats not working for me is to move the camera freely around with a touchpad |
| 22:44 | planning: rework the dressing room and the workshop and workbench. restructure the items logically and easy to select. i dont like it the wa |
| 22:46 | bug: start numbers cannot be changed |
| 22:47 | rule: if a rider has the startnumber 13 - it's mounted upside down then. |

## Features

12 spec versions added, 0 landed by a merge; 2 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 11.81 | The build dashboard shows with which Claude model each agent and job runs | 01:59 `a10de526` | – |
| 11.82 | The road height solve makes no humps of its own | 02:21 `5daae0db` | – |
| 11.83 | Short streets between two others climb evenly instead of twice as steep in the middle | 02:21 `5daae0db` | – |
| 11.84 | A place picked in World → Where to ride joins a public ride that is open near it | 05:25 `95ed95f9` | – |
| 11.85 | Every road, track or path that passes under another road is open and rideable, and a world build fails if one is closed | 05:55 `9e8ad2b5` | – |
| 11.86 | A new big Linux build machine, <machine>, takes over the world builds | 06:52 `b32f292f` | – |
| 11.87 | Fixed: after sim.power sets the virtual trainer's power again, ↓ lowers it instead of braking | 12:01 `bf801018` | – |
| 11.88 | Seven pairs of cycling sunglasses that cost hearts, beside the free None, Sport wrap and Round | 15:14 `6a6373ba` | – |
| 11.89 | Fixed: with imperial units the elevation profile, the GPS line, the notices and the ride's menus say miles, feet and mph too | 15:44 `6dd7dbe3` | – |
| 11.90 | Where two roads run beside each other at different heights, the lower one gets a little narrower and the wall between them stands beside it | 17:15 `57913e29` | – |
| 11.91 | A self-tinting lens for every pair of glasses, lenses that mirror the sky, rounder shields, and the casual pair worn close to the face | 20:36 `3657cf9a` | – |
| 11.92 | Our jobs no longer push a build machine into heavy swapping | 21:31 `e07f4d3c` | – |

Deploys:

- 17:51 marge: `e4110506` (ok)
- 19:00 marge: `adb15180` (ok)

## Agent jobs

47 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Art: day video 2026-12-23 | a9f9562d | 00:03 | 01:35 | reported |  |  |
| Realism L1: computed sky for phones | realism- | 00:27 | 14:49 | merged |  |  |
| Realism L1b: desktop sky in true blue | a51850e5 | 00:42 | 04:48 | reported |  |  |
| Art: new sounds and flow for the day videos (Fable) | a2c794d0 | 00:43 | 02:34 | reported |  |  |
| Dashboard: show each job's model | aab7422d | 00:44 | 02:16 | merged |  |  |
| Realism C2b: user's colours in the app | a49a81b8 | 02:01 | 02:01 | reported |  |  |
| Fix: two tests that fail by chance | a1c81179 | 02:01 | 03:30 | merged |  |  |
| Road heights: the steps that are left | a94d36c2 | 02:02 | 02:33 | merged |  |  |
| Realism: less memory on phones | a6e531f6 | 03:42 | 03:42 | reported |  |  |
| Realism L2: skylight from above | a0606624 | 04:49 | 04:49 | reported |  |  |
| Where to ride joins an open room at the picked place | a912dafd | 04:49 | 05:42 | merged |  |  |
| Roads under roads: the opening stays open | a55c1c5d | 04:58 | 06:05 | merged |  |  |
| Realism L2b: sky light on riders and cars | a0079aa3 | 05:01 | 08:52 | reported |  |  |
| Realism GI3: global illumination in the picture | acb9a0ca | 05:01 | 10:07 | reported |  |  |
| Find the broken (NaN) ground pixels | a48dff09 | 05:01 | 08:19 | reported |  |  |
| Realism TX4a: bark on the trees | a2f556a1 | 05:02 | 05:02 | reported |  |  |
| Make <machine> a full build machine | affb53c4 | 05:04 | 06:58 | merged |  |  |
| Realism TX5: leaf pattern on tree crowns | a1f0862f | 05:45 | 10:04 | reported |  |  |
| Close parallel roads: the wall stands beside the lower road | a8ab2116 | 07:17 | 17:27 | merged |  |  |
| Planning: ways, tunnels, rivers and walls over each other (Fable) | a0aaeb30 | 07:17 | 09:20 | reported |  |  |
| Fix the failing browser checks | a4977e90 | 08:53 | 12:39 | merged |  |  |
| Realism G1: small plants in 3D | a6dd9115 | 09:49 | 09:49 | reported |  |  |
| Planning: real cyclists' sunglasses, price research (Sonnet) | aa952065 | 10:07 | 10:14 | reported |  |  |
| Seven new cycling sunglasses | a52d317c | 11:00 | 16:24 | merged |  |  |
| Realism GI4: riders and cars in the light grid | ac9694ee | 11:17 | 19:35 | merged |  |  |
| Realism GI3b: light grid uploads and filling | a5818285 | 11:17 | 20:56 | merged |  |  |
| Imperial units in the profile and the GPS line (Sonnet) | a7bc456e | 12:01 | 16:25 | merged |  |  |
| Realism TX29a: shutters and front doors | a59d1a03 | 12:39 | 12:39 | reported |  |  |
| Realism: relief lit from the right side | a14dc571 | 13:39 | 19:35 | merged |  |  |
| Rule: nothing obstructs the road | a35b1bb0 | 14:51 |  | started |  |  |
| Realism TX30: textures for vehicles | a078ca88 | 14:51 | 20:56 | merged |  |  |
| Merge main into the realism branch | a65d35ab | 14:52 | 19:35 | merged |  |  |
| Sunglasses S2: self-tinting lens, lens look | a8740ef2 | 16:26 | 20:51 | merged |  |  |
| Memory guard for remote build jobs | a5ea9460 | 19:00 | 21:36 | merged |  |  |
| No fence inside a fence, gates open the fence | abd59abb | 21:26 |  | started |  |  |
| Tunnel portals: nothing inside, no holes | a3a2d35a | 21:28 |  | started |  |  |
| Realism TX13a: textures for walls, fences, gates, hedges | a888c9ac | 21:29 |  | started |  |  |
| Realism fix: green faces, wet-looking slope | a385ef4e | 21:38 |  | started |  |  |
| Realism VS1: motorbike and its rider, new shapes | ab264a04 | 21:40 |  | started |  |  |
| Realism VS2: cars, van and wheels, new shapes | aa46e67d | 21:41 |  | started |  |  |
| Realism VS3: bus, lorries, tractor, new shapes | a2ff39c2 | 21:41 |  | started |  |  |
| Helmets: closed shells, real vents, better fit | a288eee0 | 21:45 |  | started |  |  |
| Diagnosis: start point pick from the menu does nothing | wf_aca17 | 22:42 |  | started |  |  |
| Unicorn mode: no crosshair, camera with a touchpad | wf_e80fa | 22:44 |  | started |  |  |
| Planning: simpler dressing room, workshop and workbench | wf_7629d | 22:45 |  | started |  |  |
| Bug: the start number cannot be changed | wf_8932c | 22:47 |  | started |  |  |
| Rule: start number 13 is worn upside down | a954a2b5 | 22:48 |  | started |  |  |

## Incidents

394 collected (disk-full 20, janitor-delete 245, machine-offline 6, machine-online 4, oom-kill 17, runs-failed 1, unit-failed 101), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:07 | janitor-delete | leela | janitor delete OCW-realism-tx1-right-roofs (0.4 GB) |
| 00:07 | janitor-delete | paris | janitor delete OCW-realism-tx1-right-roofs (0.1 GB) |
| 00:07 | janitor-delete | ocw-ibg-build | janitor delete OCW-realism-tx1-right-roofs (30.7 GB) |
| 00:07 | janitor-delete | macos | janitor delete OCW-realism-tx1-right-roofs (0.1 GB) |
| 00:07 | janitor-delete | leela | janitor delete OCW-realism-tx10a-graphics-memory (0.1 GB) |
| 00:07 | janitor-delete | paris | janitor delete OCW-realism-tx10a-graphics-memory (0.1 GB) |
| 00:07 | janitor-delete | marge | janitor delete OCW-realism-tx10a-graphics-memory (0.1 GB) |
| 00:07 | janitor-delete | Win11Builder | janitor delete OCW-realism-tx10a-graphics-memory (10.9 GB) |
| 00:07 | janitor-delete | macos | janitor delete OCW-realism-tx10a-graphics-memory (0.1 GB) |
| 00:08 | janitor-delete | leela | janitor copy OCW-realism-c2a-grade-fitter (1.5 GB) |
| 00:08 | janitor-delete | paris | janitor delete OCW-realism-c2a-grade-fitter (0.1 GB) |
| 00:08 | janitor-delete | marge | janitor delete OCW-realism-c2a-grade-fitter (0.1 GB) |
| 00:08 | janitor-delete | macos | janitor delete OCW-realism-c2a-grade-fitter (0.1 GB) |
| 00:09 | janitor-delete | leela | janitor delete OCW-realism-gi2-light-grid (0.1 GB) |
| 00:09 | janitor-delete | paris | janitor delete OCW-realism-gi2-light-grid (0.1 GB) |
| 00:09 | janitor-delete | ocw-ibg-build | janitor delete OCW-realism-gi2-light-grid (0.7 GB) |
| 00:09 | janitor-delete | macos | janitor delete OCW-realism-gi2-light-grid (0.1 GB) |
| 00:09 | janitor-delete | marge | janitor copy OCW-realism-tx1c-base-colours (0.3 GB) |
| 00:11 | janitor-delete | paris | janitor delete OCW-realism-batch-2/target (62.4 GB) |
| 00:22 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 00:22 | disk-full | leela | disk home on leela at 90 % |
| 00:33 | janitor-delete | leela | janitor delete OCW-look-fd187fce3865/target (4.5 GB) |
| 00:33 | janitor-delete | leela | janitor delete OCW-look-ae7b131d922d/target (4.5 GB) |
| 00:33 | janitor-delete | leela | janitor delete OCW-tx2b-base/target (3.7 GB) |
| 00:33 | janitor-delete | leela | janitor delete OCW-realism-tx2b-bridge-materials/target (30.0 GB) |
| 00:33 | janitor-delete | leela | janitor delete OCW-look-6d8ece22e4c8/target (4.3 GB) |
| 00:33 | janitor-delete | leela | janitor delete base-tx2b-base/target (3.7 GB) |
| 00:33 | janitor-delete | leela | janitor delete OCW-realism-o4a-tree-discard/target (85.5 GB) |
| 00:38 | janitor-delete | leela | janitor delete OCW-realism-tx1c-base-colours (0.1 GB) |
| 00:38 | janitor-delete | paris | janitor delete OCW-realism-tx1c-base-colours (0.1 GB) |
| 00:38 | janitor-delete | marge | janitor delete OCW-realism-tx1c-base-colours (0.6 GB) |
| 00:38 | janitor-delete | ocw-ibg-build | janitor delete OCW-realism-tx1c-base-colours (8.4 GB) |
| 00:39 | janitor-delete | paris | janitor delete OCW-realism-batch-2 (0.1 GB) |
| 00:39 | janitor-delete | ocw-ibg-build | janitor delete OCW-realism-batch-2 (42.9 GB) |
| 00:39 | janitor-delete | macos | janitor delete OCW-realism-batch-2 (0.1 GB) |
| 00:55 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:00 | oom-kill | deb | OOM killer stopped ocw-capped-job-2478350.scope |
| 01:24 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 01:40 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:48 | janitor-delete | macos | janitor delete OCW-worktree-agent-adeca704a209ce81c/ (0.0 GB) |
| 01:50 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 01:57 | disk-full | paris | disk home on paris at 90 % |
| 01:58 | janitor-delete | paris | janitor delete OCW-realism-o4a-tree-discard/target (3.1 GB) |
| 01:58 | janitor-delete | paris | janitor delete OCW-realism-l2-hemisphere-sky/target (8.0 GB) |
| 01:58 | janitor-delete | paris | janitor delete OCW-pick-joins-room/target (39.9 GB) |
| 02:00 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 02:00 | janitor-delete | ocw-ibg-build | janitor delete OCW-dashboard-job-model (41.3 GB) |
| 02:22 | janitor-delete | leela | janitor copy OCW-surface-solve-steps-2 (0.0 GB) |
| 02:32 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 02:32 | janitor-delete | leela | janitor delete OCW-surface-solve-steps-2/target (6.0 GB) |
| 02:47 | janitor-delete | leela | janitor delete OCW-surface-solve-steps-2 (0.1 GB) |
| 02:47 | janitor-delete | paris | janitor delete OCW-surface-solve-steps-2 (54.7 GB) |
| 02:47 | janitor-delete | ocw-ibg-build | janitor delete OCW-surface-solve-steps-2 (30.0 GB) |
| 02:48 | janitor-delete | macos | janitor delete OCW-surface-solve-steps-2 (1.1 GB) |
| 02:48 | janitor-delete | macos | janitor delete OCW-worktree-agent-a8774a46248bf0365/ (0.0 GB) |
| 03:00 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:10 | janitor-delete | marge | janitor delete OCW/target (0.1 GB) |
| 03:10 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 03:25 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |

## Media

| Time | File |
|---|---|
| 00:03:56 | [000356-2026-12-23-false-steps-profile-punta-before-after.png](000356-2026-12-23-false-steps-profile-punta-before-after.png) |
| 00:08:41 | [000841-marge-OCW-open-underpasses-open-underpasses-round3-east.jpg](000841-marge-OCW-open-underpasses-open-underpasses-round3-east.jpg) |
| 00:08:46 | [000846-2026-12-24-m1-phone-memory-rides-after11-ride-memory-tenerife-off-iphone.jpg](000846-2026-12-24-m1-phone-memory-rides-after11-ride-memory-tenerife-off-iphone.jpg) |
| 00:08:59 | [000859-marge-OCW-open-underpasses-open-underpasses-round3-west.jpg](000859-marge-OCW-open-underpasses-open-underpasses-round3-west.jpg) |
| 00:09:18 | [000918-marge-OCW-open-underpasses-open-underpasses-round3-above.jpg](000918-marge-OCW-open-underpasses-open-underpasses-round3-above.jpg) |
| 00:09:36 | [000936-marge-OCW-open-underpasses-open-underpasses-round3-oblique.jpg](000936-marge-OCW-open-underpasses-open-underpasses-round3-oblique.jpg) |
| 00:09:54 | [000954-marge-OCW-open-underpasses-open-underpasses-round3-east-close.jpg](000954-marge-OCW-open-underpasses-open-underpasses-round3-east-close.jpg) |
| 00:10:13 | [001013-marge-OCW-open-underpasses-open-underpasses-round3-under-deck.jpg](001013-marge-OCW-open-underpasses-open-underpasses-round3-under-deck.jpg) |
| 00:10:32 | [001032-marge-OCW-open-underpasses-open-underpasses-round3-west-side.jpg](001032-marge-OCW-open-underpasses-open-underpasses-round3-west-side.jpg) |
| 00:11:30 | [001130-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-west.jpg](001130-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-west.jpg) |
| 00:11:47 | [001147-2026-12-23-tx4a-third-raw-spruce-plain.png](001147-2026-12-23-tx4a-third-raw-spruce-plain.png) |
| 00:11:50 | [001150-2026-12-23-tx4a-third-raw-spruce.png](001150-2026-12-23-tx4a-third-raw-spruce.png) |
| 00:11:53 | [001153-2026-12-23-tx4a-third-raw-spruce-tx14.png](001153-2026-12-23-tx4a-third-raw-spruce-tx14.png) |
| 00:12:06 | [001206-2026-12-23-tx4a-third-spruce.jpg](001206-2026-12-23-tx4a-third-spruce.jpg) |
| 00:12:12 | [001212-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-west.mp4](001212-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-west.mp4) |
| 00:12:40 | [001240-2026-12-23-tx4a-third-raw-beech-plain.png](001240-2026-12-23-tx4a-third-raw-beech-plain.png) |
| 00:12:43 | [001243-2026-12-23-tx4a-third-raw-beech.png](001243-2026-12-23-tx4a-third-raw-beech.png) |
| 00:12:46 | [001246-2026-12-23-tx4a-third-raw-beech-tx14.png](001246-2026-12-23-tx4a-third-raw-beech-tx14.png) |
| 00:12:59 | [001259-2026-12-23-tx4a-third-beech.jpg](001259-2026-12-23-tx4a-third-beech.jpg) |
| 00:13:23 | [001323-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-east.jpg](001323-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-east.jpg) |
| 00:13:30 | [001330-2026-12-23-tx4a-third-raw-birch-plain.png](001330-2026-12-23-tx4a-third-raw-birch-plain.png) |
| 00:13:33 | [001333-2026-12-23-tx4a-third-raw-birch.png](001333-2026-12-23-tx4a-third-raw-birch.png) |
| 00:13:36 | [001336-2026-12-23-tx4a-third-raw-birch-tx14.png](001336-2026-12-23-tx4a-third-raw-birch-tx14.png) |
| 00:13:50 | [001350-2026-12-23-tx4a-third-birch.jpg](001350-2026-12-23-tx4a-third-birch.jpg) |
| 00:13:59 | [001359-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-east.mp4](001359-marge-OCW-open-underpasses-open-underpasses-round3-ride-from-east.mp4) |
| 00:14:24 | [001424-2026-12-23-tx4a-third-raw-scots-pine-plain.png](001424-2026-12-23-tx4a-third-raw-scots-pine-plain.png) |
| 00:14:27 | [001427-2026-12-23-tx4a-third-raw-scots-pine.png](001427-2026-12-23-tx4a-third-raw-scots-pine.png) |
| 00:14:30 | [001430-2026-12-23-tx4a-third-raw-scots-pine-tx14.png](001430-2026-12-23-tx4a-third-raw-scots-pine-tx14.png) |
| 00:14:31 | [001431-marge-OCW-open-underpasses-open-underpasses-round3-second-east.jpg](001431-marge-OCW-open-underpasses-open-underpasses-round3-second-east.jpg) |
| 00:14:42 | [001442-2026-12-23-tx4a-third-scots-pine.jpg](001442-2026-12-23-tx4a-third-scots-pine.jpg) |
| 00:15:03 | [001503-marge-OCW-open-underpasses-open-underpasses-round3-second-ride.jpg](001503-marge-OCW-open-underpasses-open-underpasses-round3-second-ride.jpg) |
| 00:15:15 | [001515-2026-12-23-tx4a-third-raw-larch-plain.png](001515-2026-12-23-tx4a-third-raw-larch-plain.png) |
| 00:15:17 | [001517-marge-OCW-open-underpasses-open-underpasses-round3-second-ride.mp4](001517-marge-OCW-open-underpasses-open-underpasses-round3-second-ride.mp4) |
| 00:15:18 | [001518-2026-12-23-tx4a-third-raw-larch.png](001518-2026-12-23-tx4a-third-raw-larch.png) |
| 00:15:21 | [001521-2026-12-23-tx4a-third-raw-larch-tx14.png](001521-2026-12-23-tx4a-third-raw-larch-tx14.png) |
| 00:15:35 | [001535-2026-12-23-tx4a-third-larch.jpg](001535-2026-12-23-tx4a-third-larch.jpg) |
| 00:15:39 | [001539-marge-OCW-open-underpasses-open-underpasses-round3-before-east.jpg](001539-marge-OCW-open-underpasses-open-underpasses-round3-before-east.jpg) |
| 00:15:58 | [001558-marge-OCW-open-underpasses-open-underpasses-round3-before-west.jpg](001558-marge-OCW-open-underpasses-open-underpasses-round3-before-west.jpg) |
| 00:16:08 | [001608-2026-12-23-tx4a-third-raw-oak-plain.png](001608-2026-12-23-tx4a-third-raw-oak-plain.png) |
| 00:16:11 | [001611-2026-12-23-tx4a-third-raw-oak.png](001611-2026-12-23-tx4a-third-raw-oak.png) |
| 00:16:14 | [001614-2026-12-23-tx4a-third-raw-oak-tx14.png](001614-2026-12-23-tx4a-third-raw-oak-tx14.png) |
| 00:16:17 | [001617-marge-OCW-open-underpasses-open-underpasses-round3-before-above.jpg](001617-marge-OCW-open-underpasses-open-underpasses-round3-before-above.jpg) |
| 00:16:26 | [001626-2026-12-23-tx4a-third-oak.jpg](001626-2026-12-23-tx4a-third-oak.jpg) |
| 00:16:35 | [001635-marge-OCW-open-underpasses-open-underpasses-round3-before-oblique.jpg](001635-marge-OCW-open-underpasses-open-underpasses-round3-before-oblique.jpg) |
| 00:16:53 | [001653-marge-OCW-open-underpasses-open-underpasses-round3-before-second-east.jpg](001653-marge-OCW-open-underpasses-open-underpasses-round3-before-second-east.jpg) |
| 00:16:57 | [001657-2026-12-23-tx4a-third-raw-canary-pine-plain.png](001657-2026-12-23-tx4a-third-raw-canary-pine-plain.png) |
| 00:17:00 | [001700-2026-12-23-tx4a-third-raw-canary-pine.png](001700-2026-12-23-tx4a-third-raw-canary-pine.png) |
| 00:17:03 | [001703-2026-12-23-tx4a-third-raw-canary-pine-tx14.png](001703-2026-12-23-tx4a-third-raw-canary-pine-tx14.png) |
| 00:17:18 | [001718-2026-12-23-tx4a-third-canary-pine.jpg](001718-2026-12-23-tx4a-third-canary-pine.jpg) |
| 00:17:19 | [001719-marge-OCW-open-underpasses-open-underpasses-round3-before-second-ride.jpg](001719-marge-OCW-open-underpasses-open-underpasses-round3-before-second-ride.jpg) |
| 00:17:31 | [001731-marge-OCW-open-underpasses-open-underpasses-round3-before-second-ride.mp4](001731-marge-OCW-open-underpasses-open-underpasses-round3-before-second-ride.mp4) |
| 00:17:50 | [001750-2026-12-23-tx4a-third-raw-date-palm-plain.png](001750-2026-12-23-tx4a-third-raw-date-palm-plain.png) |
| 00:17:53 | [001753-2026-12-23-tx4a-third-raw-date-palm.png](001753-2026-12-23-tx4a-third-raw-date-palm.png) |
| 00:17:56 | [001756-2026-12-23-tx4a-third-raw-date-palm-tx14.png](001756-2026-12-23-tx4a-third-raw-date-palm-tx14.png) |
| 00:18:10 | [001810-2026-12-23-tx4a-third-date-palm.jpg](001810-2026-12-23-tx4a-third-date-palm.jpg) |
| 00:18:44 | [001844-2026-12-23-tx4a-third-raw-palm-plain.png](001844-2026-12-23-tx4a-third-raw-palm-plain.png) |
| 00:18:44 | [001844-vehicle-shapes-car-far-before.png](001844-vehicle-shapes-car-far-before.png) |
| 00:18:44 | [001844-vehicle-shapes-car-front-night-before.png](001844-vehicle-shapes-car-front-night-before.png) |
| 00:18:45 | [001845-vehicle-shapes-car-night-before.png](001845-vehicle-shapes-car-night-before.png) |
| 00:18:45 | [001845-vehicle-shapes-car-rear-sun-before.png](001845-vehicle-shapes-car-rear-sun-before.png) |
| 00:18:46 | [001846-vehicle-shapes-car-shade-before.png](001846-vehicle-shapes-car-shade-before.png) |
| 00:18:46 | [001846-vehicle-shapes-car-sun-before.png](001846-vehicle-shapes-car-sun-before.png) |
| 00:18:47 | [001847-2026-12-23-tx4a-third-raw-palm.png](001847-2026-12-23-tx4a-third-raw-palm.png) |
| 00:18:47 | [001847-vehicle-shapes-car-wet-before.png](001847-vehicle-shapes-car-wet-before.png) |
| 00:18:47 | [001847-vehicle-shapes-hatchback-rear-before.png](001847-vehicle-shapes-hatchback-rear-before.png) |
| 00:18:48 | [001848-vehicle-shapes-hatchback-side-before.png](001848-vehicle-shapes-hatchback-side-before.png) |
| 00:18:48 | [001848-vehicle-shapes-saloon-front-before.png](001848-vehicle-shapes-saloon-front-before.png) |
| 00:18:49 | [001849-vehicle-shapes-saloon-rear-before.png](001849-vehicle-shapes-saloon-rear-before.png) |
| 00:18:49 | [001849-vehicle-shapes-saloon-side-before.png](001849-vehicle-shapes-saloon-side-before.png) |
| 00:18:50 | [001850-2026-12-23-tx4a-third-raw-palm-tx14.png](001850-2026-12-23-tx4a-third-raw-palm-tx14.png) |
| 00:18:50 | [001850-vehicle-shapes-street-parked-before.png](001850-vehicle-shapes-street-parked-before.png) |
| 00:18:50 | [001850-vehicle-shapes-suv-front-before.png](001850-vehicle-shapes-suv-front-before.png) |
| 00:18:51 | [001851-vehicle-shapes-suv-side-before.png](001851-vehicle-shapes-suv-side-before.png) |
| 00:18:51 | [001851-vehicle-shapes-van-night-before.png](001851-vehicle-shapes-van-night-before.png) |
| 00:18:52 | [001852-vehicle-shapes-van-rear-before.png](001852-vehicle-shapes-van-rear-before.png) |
| 00:18:52 | [001852-vehicle-shapes-van-side-before.png](001852-vehicle-shapes-van-side-before.png) |
| 00:18:53 | [001853-vehicle-shapes-van-sun-before.png](001853-vehicle-shapes-van-sun-before.png) |
| 00:19:02 | [001902-2026-12-23-tx4a-third-palm.jpg](001902-2026-12-23-tx4a-third-palm.jpg) |
| 00:19:44 | [001944-2026-12-23-tx4a-third-raw-beech-wet-plain.png](001944-2026-12-23-tx4a-third-raw-beech-wet-plain.png) |
| 00:19:47 | [001947-2026-12-23-tx4a-third-raw-beech-wet.png](001947-2026-12-23-tx4a-third-raw-beech-wet.png) |
| 00:19:50 | [001950-2026-12-23-tx4a-third-raw-beech-wet-tx14.png](001950-2026-12-23-tx4a-third-raw-beech-wet-tx14.png) |
| 00:20:01 | [002001-2026-12-23-tx4a-third-beech-wet.jpg](002001-2026-12-23-tx4a-third-beech-wet.jpg) |
| 00:20:33 | [002033-2026-12-23-tx4a-third-raw-spruce-snow-plain.png](002033-2026-12-23-tx4a-third-raw-spruce-snow-plain.png) |
| 00:20:36 | [002036-2026-12-23-tx4a-third-raw-spruce-snow.png](002036-2026-12-23-tx4a-third-raw-spruce-snow.png) |
| 00:20:39 | [002039-2026-12-23-tx4a-third-raw-spruce-snow-tx14.png](002039-2026-12-23-tx4a-third-raw-spruce-snow-tx14.png) |
| 00:20:52 | [002052-2026-12-23-tx4a-third-spruce-snow.jpg](002052-2026-12-23-tx4a-third-spruce-snow.jpg) |
| 00:21:38 | [002138-2026-12-23-tx4a-third-raw-beech-limbs-plain.png](002138-2026-12-23-tx4a-third-raw-beech-limbs-plain.png) |
| 00:21:40 | [002140-2026-12-23-tx4a-third-raw-beech-limbs.png](002140-2026-12-23-tx4a-third-raw-beech-limbs.png) |
| 00:21:43 | [002143-2026-12-23-false-steps-after-rider-punta-side.jpg](002143-2026-12-23-false-steps-after-rider-punta-side.jpg) |
| 00:21:44 | [002144-2026-12-23-tx4a-third-raw-beech-limbs-tx14.png](002144-2026-12-23-tx4a-third-raw-beech-limbs-tx14.png) |
| 00:21:48 | [002148-2026-12-23-tx4a-third-beech-limbs.jpg](002148-2026-12-23-tx4a-third-beech-limbs.jpg) |
| 00:22:05 | [002205-2026-12-23-false-steps-after-rider-punta-back.jpg](002205-2026-12-23-false-steps-after-rider-punta-back.jpg) |
| 00:22:27 | [002227-2026-12-23-tx4a-third-raw-avenue-plain.png](002227-2026-12-23-tx4a-third-raw-avenue-plain.png) |
| 00:22:30 | [002230-2026-12-23-tx4a-third-raw-avenue.png](002230-2026-12-23-tx4a-third-raw-avenue.png) |
| 00:22:32 | [002232-2026-12-23-false-steps-after-rider-punta-front.jpg](002232-2026-12-23-false-steps-after-rider-punta-front.jpg) |
| 00:22:33 | [002233-2026-12-23-tx4a-third-raw-avenue-tx14.png](002233-2026-12-23-tx4a-third-raw-avenue-tx14.png) |
| 00:22:42 | [002242-2026-12-23-tx4a-third-avenue.jpg](002242-2026-12-23-tx4a-third-avenue.jpg) |
| 00:22:57 | [002257-2026-12-23-false-steps-after-rider-punta-side2.jpg](002257-2026-12-23-false-steps-after-rider-punta-side2.jpg) |
| 00:23:27 | [002327-2026-12-23-false-steps-after-rider-bergantin-side.jpg](002327-2026-12-23-false-steps-after-rider-bergantin-side.jpg) |
| 00:23:29 | [002329-2026-12-23-tx4a-third-raw-forest-road-plain.png](002329-2026-12-23-tx4a-third-raw-forest-road-plain.png) |
| 00:23:32 | [002332-2026-12-23-tx4a-third-raw-forest-road.png](002332-2026-12-23-tx4a-third-raw-forest-road.png) |
| 00:23:35 | [002335-2026-12-23-tx4a-third-raw-forest-road-tx14.png](002335-2026-12-23-tx4a-third-raw-forest-road-tx14.png) |
| 00:23:40 | [002340-2026-12-23-tx4a-third-forest-road.jpg](002340-2026-12-23-tx4a-third-forest-road.jpg) |
| 00:23:52 | [002352-2026-12-23-false-steps-after-rider-bergantin-back.jpg](002352-2026-12-23-false-steps-after-rider-bergantin-back.jpg) |
| 00:24:12 | [002412-vehicle-shapes-car-far-after.png](002412-vehicle-shapes-car-far-after.png) |
| 00:24:13 | [002413-vehicle-shapes-car-front-night-after.png](002413-vehicle-shapes-car-front-night-after.png) |
| 00:24:14 | [002414-vehicle-shapes-car-night-after.png](002414-vehicle-shapes-car-night-after.png) |
| 00:24:14 | [002414-vehicle-shapes-car-rear-sun-after.png](002414-vehicle-shapes-car-rear-sun-after.png) |
| 00:24:15 | [002415-vehicle-shapes-car-shade-after.png](002415-vehicle-shapes-car-shade-after.png) |
| 00:24:15 | [002415-vehicle-shapes-car-sun-after.png](002415-vehicle-shapes-car-sun-after.png) |
| 00:24:16 | [002416-vehicle-shapes-car-wet-after.png](002416-vehicle-shapes-car-wet-after.png) |
| 00:24:16 | [002416-vehicle-shapes-hatchback-rear-after.png](002416-vehicle-shapes-hatchback-rear-after.png) |
| 00:24:17 | [002417-vehicle-shapes-hatchback-side-after.png](002417-vehicle-shapes-hatchback-side-after.png) |
| 00:24:17 | [002417-vehicle-shapes-saloon-front-after.png](002417-vehicle-shapes-saloon-front-after.png) |
| 00:24:18 | [002418-vehicle-shapes-saloon-rear-after.png](002418-vehicle-shapes-saloon-rear-after.png) |
| 00:24:18 | [002418-vehicle-shapes-saloon-side-after.png](002418-vehicle-shapes-saloon-side-after.png) |
| 00:24:19 | [002419-vehicle-shapes-street-parked-after.png](002419-vehicle-shapes-street-parked-after.png) |
| 00:24:19 | [002419-vehicle-shapes-suv-front-after.png](002419-vehicle-shapes-suv-front-after.png) |
| 00:24:20 | [002420-vehicle-shapes-suv-side-after.png](002420-vehicle-shapes-suv-side-after.png) |
| 00:24:20 | [002420-vehicle-shapes-van-night-after.png](002420-vehicle-shapes-van-night-after.png) |
| 00:24:21 | [002421-2026-12-23-false-steps-after-rider-bergantin-front.jpg](002421-2026-12-23-false-steps-after-rider-bergantin-front.jpg) |
| 00:24:21 | [002421-vehicle-shapes-van-rear-after.png](002421-vehicle-shapes-van-rear-after.png) |
| 00:24:21 | [002421-vehicle-shapes-van-side-after.png](002421-vehicle-shapes-van-side-after.png) |
| 00:24:22 | [002422-vehicle-shapes-van-sun-after.png](002422-vehicle-shapes-van-sun-after.png) |
| 00:24:28 | [002428-2026-12-23-tx4a-third-raw-forest-road-wet-plain.png](002428-2026-12-23-tx4a-third-raw-forest-road-wet-plain.png) |
| 00:24:31 | [002431-2026-12-23-tx4a-third-raw-forest-road-wet.png](002431-2026-12-23-tx4a-third-raw-forest-road-wet.png) |
| 00:24:34 | [002434-2026-12-23-tx4a-third-raw-forest-road-wet-tx14.png](002434-2026-12-23-tx4a-third-raw-forest-road-wet-tx14.png) |
| 00:24:37 | [002437-2026-12-23-tx4a-third-forest-road-wet.jpg](002437-2026-12-23-tx4a-third-forest-road-wet.jpg) |
| 00:25:22 | [002522-2026-12-23-tx4a-third-raw-forest-road-snow-plain.png](002522-2026-12-23-tx4a-third-raw-forest-road-snow-plain.png) |
| 00:25:25 | [002525-2026-12-23-tx4a-third-raw-forest-road-snow.png](002525-2026-12-23-tx4a-third-raw-forest-road-snow.png) |
| 00:25:28 | [002528-2026-12-23-tx4a-third-raw-forest-road-snow-tx14.png](002528-2026-12-23-tx4a-third-raw-forest-road-snow-tx14.png) |
| 00:25:32 | [002532-2026-12-23-tx4a-third-forest-road-snow.jpg](002532-2026-12-23-tx4a-third-forest-road-snow.jpg) |
| 00:25:33 | [002533-sky-light-pairs-snow-noon.jpg](002533-sky-light-pairs-snow-noon.jpg) |
| 00:25:34 | [002534-sky-light-pairs-snow-full-moon.jpg](002534-sky-light-pairs-snow-full-moon.jpg) |
| 00:25:41 | [002541-vehicle-shapes-car-far-compare.png](002541-vehicle-shapes-car-far-compare.png) |
| 00:25:42 | [002542-vehicle-shapes-car-front-night-compare.png](002542-vehicle-shapes-car-front-night-compare.png) |
| 00:25:42 | [002542-vehicle-shapes-car-night-compare.png](002542-vehicle-shapes-car-night-compare.png) |
| 00:25:43 | [002543-vehicle-shapes-car-rear-sun-compare.png](002543-vehicle-shapes-car-rear-sun-compare.png) |
| 00:25:44 | [002544-vehicle-shapes-car-shade-compare.png](002544-vehicle-shapes-car-shade-compare.png) |
| 00:25:45 | [002545-vehicle-shapes-car-sun-compare.png](002545-vehicle-shapes-car-sun-compare.png) |
| 00:25:46 | [002546-vehicle-shapes-car-wet-compare.png](002546-vehicle-shapes-car-wet-compare.png) |
| 00:25:46 | [002546-vehicle-shapes-hatchback-rear-compare.png](002546-vehicle-shapes-hatchback-rear-compare.png) |
| 00:25:47 | [002547-vehicle-shapes-hatchback-side-compare.png](002547-vehicle-shapes-hatchback-side-compare.png) |
| 00:25:48 | [002548-vehicle-shapes-saloon-front-compare.png](002548-vehicle-shapes-saloon-front-compare.png) |
| 00:25:48 | [002548-vehicle-shapes-saloon-rear-compare.png](002548-vehicle-shapes-saloon-rear-compare.png) |
| 00:25:49 | [002549-vehicle-shapes-saloon-side-compare.png](002549-vehicle-shapes-saloon-side-compare.png) |
| 00:25:50 | [002550-vehicle-shapes-street-parked-compare.png](002550-vehicle-shapes-street-parked-compare.png) |
| 00:25:51 | [002551-vehicle-shapes-suv-front-compare.png](002551-vehicle-shapes-suv-front-compare.png) |
| 00:25:51 | [002551-vehicle-shapes-suv-side-compare.png](002551-vehicle-shapes-suv-side-compare.png) |
| 00:25:52 | [002552-vehicle-shapes-van-night-compare.png](002552-vehicle-shapes-van-night-compare.png) |
| 00:25:53 | [002553-vehicle-shapes-van-rear-compare.png](002553-vehicle-shapes-van-rear-compare.png) |
| 00:25:53 | [002553-vehicle-shapes-van-side-compare.png](002553-vehicle-shapes-van-side-compare.png) |
| 00:25:54 | [002554-vehicle-shapes-van-sun-compare.png](002554-vehicle-shapes-van-sun-compare.png) |
| 00:33:14 | [003314-2026-12-23-false-steps-after-rider-bergantin-side2.jpg](003314-2026-12-23-false-steps-after-rider-bergantin-side2.jpg) |
| 00:33:41 | [003341-2026-12-23-false-steps-after-rider-morro-side.jpg](003341-2026-12-23-false-steps-after-rider-morro-side.jpg) |
| 00:34:08 | [003408-2026-12-23-false-steps-after-rider-morro-side2.jpg](003408-2026-12-23-false-steps-after-rider-morro-side2.jpg) |
| 00:34:27 | [003427-2026-12-23-false-steps-after-rider-morro-back.jpg](003427-2026-12-23-false-steps-after-rider-morro-back.jpg) |
| 00:34:47 | [003447-2026-12-23-false-steps-after-rider-sainete-side.jpg](003447-2026-12-23-false-steps-after-rider-sainete-side.jpg) |
| 00:35:13 | [003513-2026-12-23-false-steps-after-rider-sainete-side2.jpg](003513-2026-12-23-false-steps-after-rider-sainete-side2.jpg) |
| 00:35:42 | [003542-2026-12-23-false-steps-after-rider-sainete-back.jpg](003542-2026-12-23-false-steps-after-rider-sainete-back.jpg) |
| 00:36:01 | [003601-2026-12-23-false-steps-after-rider-dip-primary-045.jpg](003601-2026-12-23-false-steps-after-rider-dip-primary-045.jpg) |
| 00:36:20 | [003620-2026-12-23-false-steps-after-rider-dip-primary-135.jpg](003620-2026-12-23-false-steps-after-rider-dip-primary-135.jpg) |
| 00:36:40 | [003640-2026-12-23-false-steps-after-rider-dip-primary-225.jpg](003640-2026-12-23-false-steps-after-rider-dip-primary-225.jpg) |
| 00:37:01 | [003701-2026-12-23-false-steps-after-rider-dip-primary-315.jpg](003701-2026-12-23-false-steps-after-rider-dip-primary-315.jpg) |
| 00:37:20 | [003720-2026-12-23-false-steps-after-rider-dip-track77-045.jpg](003720-2026-12-23-false-steps-after-rider-dip-track77-045.jpg) |
| 00:37:39 | [003739-2026-12-23-false-steps-after-rider-dip-track77-135.jpg](003739-2026-12-23-false-steps-after-rider-dip-track77-135.jpg) |
| 00:37:58 | [003758-2026-12-23-false-steps-after-rider-dip-track77-225.jpg](003758-2026-12-23-false-steps-after-rider-dip-track77-225.jpg) |
| 00:38:17 | [003817-2026-12-23-tx4a-fourth-spruce.jpg](003817-2026-12-23-tx4a-fourth-spruce.jpg) |
| 00:38:18 | [003818-2026-12-23-false-steps-after-rider-dip-track77-315.jpg](003818-2026-12-23-false-steps-after-rider-dip-track77-315.jpg) |
| 00:38:37 | [003837-2026-12-23-false-steps-after-rider-dip-tenbel-045.jpg](003837-2026-12-23-false-steps-after-rider-dip-tenbel-045.jpg) |
| 00:38:56 | [003856-2026-12-23-false-steps-after-rider-dip-tenbel-135.jpg](003856-2026-12-23-false-steps-after-rider-dip-tenbel-135.jpg) |
| 00:39:08 | [003908-2026-12-23-tx4a-fourth-spruce-2.jpg](003908-2026-12-23-tx4a-fourth-spruce-2.jpg) |
| 00:39:16 | [003916-2026-12-23-false-steps-after-rider-dip-tenbel-225.jpg](003916-2026-12-23-false-steps-after-rider-dip-tenbel-225.jpg) |
| 00:39:36 | [003936-2026-12-23-false-steps-after-rider-dip-tenbel-315.jpg](003936-2026-12-23-false-steps-after-rider-dip-tenbel-315.jpg) |
| 00:39:55 | [003955-2026-12-23-false-steps-after-rider-dip-puertito-045.jpg](003955-2026-12-23-false-steps-after-rider-dip-puertito-045.jpg) |
| 00:40:00 | [004000-2026-12-23-tx4a-fourth-spruce-3.jpg](004000-2026-12-23-tx4a-fourth-spruce-3.jpg) |
| 00:40:14 | [004014-2026-12-23-false-steps-after-rider-dip-puertito-135.jpg](004014-2026-12-23-false-steps-after-rider-dip-puertito-135.jpg) |
| 00:40:34 | [004034-2026-12-23-false-steps-after-rider-dip-puertito-225.jpg](004034-2026-12-23-false-steps-after-rider-dip-puertito-225.jpg) |
| 00:40:51 | [004051-2026-12-23-tx4a-fourth-beech.jpg](004051-2026-12-23-tx4a-fourth-beech.jpg) |
| 00:40:53 | [004053-2026-12-23-false-steps-after-rider-dip-puertito-315.jpg](004053-2026-12-23-false-steps-after-rider-dip-puertito-315.jpg) |
| 00:41:12 | [004112-2026-12-23-false-steps-after-rider-dip-service-045.jpg](004112-2026-12-23-false-steps-after-rider-dip-service-045.jpg) |
| 00:41:31 | [004131-2026-12-23-false-steps-after-rider-dip-service-135.jpg](004131-2026-12-23-false-steps-after-rider-dip-service-135.jpg) |
| 00:41:42 | [004142-2026-12-23-tx4a-fourth-birch.jpg](004142-2026-12-23-tx4a-fourth-birch.jpg) |
| 00:41:50 | [004150-2026-12-23-false-steps-after-rider-dip-service-225.jpg](004150-2026-12-23-false-steps-after-rider-dip-service-225.jpg) |
| 00:42:10 | [004210-2026-12-23-false-steps-after-rider-dip-service-315.jpg](004210-2026-12-23-false-steps-after-rider-dip-service-315.jpg) |
| 00:42:34 | [004234-2026-12-23-tx4a-fourth-scots-pine.jpg](004234-2026-12-23-tx4a-fourth-scots-pine.jpg) |
| 00:42:40 | [004240-2026-12-23-false-steps-compare-punta-side-before-after.jpg](004240-2026-12-23-false-steps-compare-punta-side-before-after.jpg) |
| 00:42:41 | [004241-2026-12-23-false-steps-compare-bergantin-side2-before-after.jpg](004241-2026-12-23-false-steps-compare-bergantin-side2-before-after.jpg) |
| 00:42:41 | [004241-2026-12-23-false-steps-compare-morro-side-before-after.jpg](004241-2026-12-23-false-steps-compare-morro-side-before-after.jpg) |
| 00:42:41 | [004241-2026-12-23-false-steps-compare-punta-back-before-after.jpg](004241-2026-12-23-false-steps-compare-punta-back-before-after.jpg) |
| 00:42:41 | [004241-2026-12-23-false-steps-compare-sainete-side-before-after.jpg](004241-2026-12-23-false-steps-compare-sainete-side-before-after.jpg) |
| 00:43:25 | [004325-2026-12-23-tx4a-fourth-larch.jpg](004325-2026-12-23-tx4a-fourth-larch.jpg) |
| 00:43:54 | [004354-room-pick-phone-390x844-pick-without-room.png](004354-room-pick-phone-390x844-pick-without-room.png) |
| 00:44:00 | [004400-look-it1-warm-warm-bf-y0.jpg](004400-look-it1-warm-warm-bf-y0.jpg) |
| 00:44:10 | [004410-room-pick-phone-390x844-pick-with-room.png](004410-room-pick-phone-390x844-pick-with-room.png) |
| 00:44:13 | [004413-look-it1-warm-warm-bf-y90.jpg](004413-look-it1-warm-warm-bf-y90.jpg) |
| 00:44:16 | [004416-2026-12-23-tx4a-fourth-oak.jpg](004416-2026-12-23-tx4a-fourth-oak.jpg) |
| 00:44:26 | [004426-look-it1-warm-warm-bf-y180.jpg](004426-look-it1-warm-warm-bf-y180.jpg) |
| 00:44:39 | [004439-look-it1-warm-warm-bf-y270.jpg](004439-look-it1-warm-warm-bf-y270.jpg) |
| 00:44:51 | [004451-room-pick-phone-844x390-pick-without-room.png](004451-room-pick-phone-844x390-pick-without-room.png) |
| 00:45:05 | [004505-look-it1-warm-warm-rhine-y0.jpg](004505-look-it1-warm-warm-rhine-y0.jpg) |
| 00:45:07 | [004507-room-pick-phone-844x390-pick-with-room.png](004507-room-pick-phone-844x390-pick-with-room.png) |
| 00:45:08 | [004508-2026-12-23-tx4a-fourth-canary-pine.jpg](004508-2026-12-23-tx4a-fourth-canary-pine.jpg) |
| 00:45:20 | [004520-look-it1-warm-warm-rhine-y90.jpg](004520-look-it1-warm-warm-rhine-y90.jpg) |
| 00:45:35 | [004535-look-it1-warm-warm-rhine-y180.jpg](004535-look-it1-warm-warm-rhine-y180.jpg) |
| 00:45:45 | [004545-room-pick-desktop-pick-with-room.png](004545-room-pick-desktop-pick-with-room.png) |
| 00:45:51 | [004551-look-it1-warm-warm-rhine-y270.jpg](004551-look-it1-warm-warm-rhine-y270.jpg) |
| 00:45:59 | [004559-2026-12-23-tx4a-fourth-date-palm.jpg](004559-2026-12-23-tx4a-fourth-date-palm.jpg) |
| 00:46:05 | [004605-look-it1-warm-warm-li-y0.jpg](004605-look-it1-warm-warm-li-y0.jpg) |
| 00:46:19 | [004619-look-it1-warm-warm-li-y90.jpg](004619-look-it1-warm-warm-li-y90.jpg) |
| 00:46:21 | [004621-room-pick-desktop-pick-without-room.png](004621-room-pick-desktop-pick-without-room.png) |
| 00:46:31 | [004631-look-it1-warm-warm-li-y180.jpg](004631-look-it1-warm-warm-li-y180.jpg) |
| 00:46:43 | [004643-look-it1-warm-warm-li-y270.jpg](004643-look-it1-warm-warm-li-y270.jpg) |
| 00:46:50 | [004650-2026-12-23-tx4a-fourth-palm.jpg](004650-2026-12-23-tx4a-fourth-palm.jpg) |
| 00:46:55 | [004655-look-it1-warm-warm-ad-y0.jpg](004655-look-it1-warm-warm-ad-y0.jpg) |
| 00:47:08 | [004708-look-it1-warm-warm-ad-y90.jpg](004708-look-it1-warm-warm-ad-y90.jpg) |
| 00:47:20 | [004720-look-it1-warm-warm-ad-y180.jpg](004720-look-it1-warm-warm-ad-y180.jpg) |
| 00:47:32 | [004732-look-it1-warm-warm-ad-y270.jpg](004732-look-it1-warm-warm-ad-y270.jpg) |
| 00:47:42 | [004742-2026-12-23-tx4a-fourth-beech-wet.jpg](004742-2026-12-23-tx4a-fourth-beech-wet.jpg) |
| 00:47:53 | [004753-look-it1-warm-warm-tf-y0.jpg](004753-look-it1-warm-warm-tf-y0.jpg) |
| 00:48:02 | [004802-room-pick-desktop-ride-with-others.png](004802-room-pick-desktop-ride-with-others.png) |
| 00:48:06 | [004806-look-it1-warm-warm-tf-y90.jpg](004806-look-it1-warm-warm-tf-y90.jpg) |
| 00:48:18 | [004818-look-it1-warm-warm-tf-y180.jpg](004818-look-it1-warm-warm-tf-y180.jpg) |
| 00:48:31 | [004831-look-it1-warm-warm-tf-y270.jpg](004831-look-it1-warm-warm-tf-y270.jpg) |
| 00:48:33 | [004833-2026-12-23-tx4a-fourth-spruce-snow.jpg](004833-2026-12-23-tx4a-fourth-spruce-snow.jpg) |
| 00:48:58 | [004858-look-it1-bf-y0-noon.jpg](004858-look-it1-bf-y0-noon.jpg) |
| 00:49:01 | [004901-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-liechtenstein-off-iphone.jpg](004901-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-liechtenstein-off-iphone.jpg) |
| 00:49:24 | [004924-2026-12-23-tx4a-fourth-beech-limbs.jpg](004924-2026-12-23-tx4a-fourth-beech-limbs.jpg) |
| 00:49:25 | [004925-look-it1-bf-y90-noon.jpg](004925-look-it1-bf-y90-noon.jpg) |
| 00:49:44 | [004944-room-pick-phone-390x844-full-pick-without-room.png](004944-room-pick-phone-390x844-full-pick-without-room.png) |
| 00:49:55 | [004955-look-it1-bf-y180-noon.jpg](004955-look-it1-bf-y180-noon.jpg) |
| 00:50:15 | [005015-2026-12-23-tx4a-fourth-avenue.jpg](005015-2026-12-23-tx4a-fourth-avenue.jpg) |
| 00:50:22 | [005022-look-it1-bf-y270-noon.jpg](005022-look-it1-bf-y270-noon.jpg) |
| 00:50:23 | [005023-room-pick-phone-390x844-full-room-full.png](005023-room-pick-phone-390x844-full-room-full.png) |
| 00:50:24 | [005024-room-pick-phone-390x844-full-room-gone.png](005024-room-pick-phone-390x844-full-room-gone.png) |
| 00:50:55 | [005055-look-it1-rhine-y0-noon.jpg](005055-look-it1-rhine-y0-noon.jpg) |
| 00:51:02 | [005102-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-blackforest-off-iphone.jpg](005102-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-blackforest-off-iphone.jpg) |
| 00:51:04 | [005104-room-pick-desktop-room-full.png](005104-room-pick-desktop-room-full.png) |
| 00:51:08 | [005108-2026-12-23-tx4a-fourth-forest-road.jpg](005108-2026-12-23-tx4a-fourth-forest-road.jpg) |
| 00:51:27 | [005127-look-it1-rhine-y90-noon.jpg](005127-look-it1-rhine-y90-noon.jpg) |
| 00:51:58 | [005158-look-it1-rhine-y180-noon.jpg](005158-look-it1-rhine-y180-noon.jpg) |
| 00:51:59 | [005159-2026-12-23-tx4a-fourth-forest-road-wet.jpg](005159-2026-12-23-tx4a-fourth-forest-road-wet.jpg) |
| 00:52:31 | [005231-look-it1-rhine-y270-noon.jpg](005231-look-it1-rhine-y270-noon.jpg) |
| 00:52:38 | [005238-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-tenerife-off-iphone.jpg](005238-2026-12-24-m1-phone-memory-rides-webkit-ride-memory-tenerife-off-iphone.jpg) |
| 00:52:50 | [005250-2026-12-23-tx4a-fourth-forest-road-snow.jpg](005250-2026-12-23-tx4a-fourth-forest-road-snow.jpg) |
| 00:52:56 | [005256-look-it1-li-y0-noon.jpg](005256-look-it1-li-y0-noon.jpg) |
| 00:53:21 | [005321-look-it1-li-y90-noon.jpg](005321-look-it1-li-y90-noon.jpg) |
| 00:53:41 | [005341-2026-12-23-tx4a-fourth-slope.jpg](005341-2026-12-23-tx4a-fourth-slope.jpg) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-avenue-plain.png](005342-2026-12-23-tx4a-fourth-raw-avenue-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-avenue-tx14.png](005342-2026-12-23-tx4a-fourth-raw-avenue-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-avenue.png](005342-2026-12-23-tx4a-fourth-raw-avenue.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-avenuea-plain.png](005342-2026-12-23-tx4a-fourth-raw-avenuea-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-avenuec-plain.png](005342-2026-12-23-tx4a-fourth-raw-avenuec-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-limbs-plain.png](005342-2026-12-23-tx4a-fourth-raw-beech-limbs-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-limbs-tx14.png](005342-2026-12-23-tx4a-fourth-raw-beech-limbs-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-limbs.png](005342-2026-12-23-tx4a-fourth-raw-beech-limbs.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-plain.png](005342-2026-12-23-tx4a-fourth-raw-beech-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-tx14.png](005342-2026-12-23-tx4a-fourth-raw-beech-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-wet-plain.png](005342-2026-12-23-tx4a-fourth-raw-beech-wet-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-wet-tx14.png](005342-2026-12-23-tx4a-fourth-raw-beech-wet-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech-wet.png](005342-2026-12-23-tx4a-fourth-raw-beech-wet.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-beech.png](005342-2026-12-23-tx4a-fourth-raw-beech.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-birch-plain.png](005342-2026-12-23-tx4a-fourth-raw-birch-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-birch-tx14.png](005342-2026-12-23-tx4a-fourth-raw-birch-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-birch.png](005342-2026-12-23-tx4a-fourth-raw-birch.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-canary-pine-plain.png](005342-2026-12-23-tx4a-fourth-raw-canary-pine-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-canary-pine-tx14.png](005342-2026-12-23-tx4a-fourth-raw-canary-pine-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-canary-pine.png](005342-2026-12-23-tx4a-fourth-raw-canary-pine.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-date-palm-plain.png](005342-2026-12-23-tx4a-fourth-raw-date-palm-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-date-palm-tx14.png](005342-2026-12-23-tx4a-fourth-raw-date-palm-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-date-palm.png](005342-2026-12-23-tx4a-fourth-raw-date-palm.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-dragon-tree-plain.png](005342-2026-12-23-tx4a-fourth-raw-dragon-tree-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-dragon-tree.png](005342-2026-12-23-tx4a-fourth-raw-dragon-tree.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-b-plain.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-b-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-b.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-b.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-plain.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-snow-plain.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-snow-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-snow-tx14.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-snow-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-snow.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-snow.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-tx14.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-wet-plain.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-wet-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-wet-tx14.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-wet-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road-wet.png](005342-2026-12-23-tx4a-fourth-raw-forest-road-wet.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-forest-road.png](005342-2026-12-23-tx4a-fourth-raw-forest-road.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-larch-plain.png](005342-2026-12-23-tx4a-fourth-raw-larch-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-larch-tx14.png](005342-2026-12-23-tx4a-fourth-raw-larch-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-larch.png](005342-2026-12-23-tx4a-fourth-raw-larch.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-oak-plain.png](005342-2026-12-23-tx4a-fourth-raw-oak-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-oak-tx14.png](005342-2026-12-23-tx4a-fourth-raw-oak-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-oak.png](005342-2026-12-23-tx4a-fourth-raw-oak.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-palm-plain.png](005342-2026-12-23-tx4a-fourth-raw-palm-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-palm-tx14.png](005342-2026-12-23-tx4a-fourth-raw-palm-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-palm.png](005342-2026-12-23-tx4a-fourth-raw-palm.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-scots-pine-plain.png](005342-2026-12-23-tx4a-fourth-raw-scots-pine-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-scots-pine-tx14.png](005342-2026-12-23-tx4a-fourth-raw-scots-pine-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-scots-pine.png](005342-2026-12-23-tx4a-fourth-raw-scots-pine.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-slope-plain.png](005342-2026-12-23-tx4a-fourth-raw-slope-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-slope-tx14.png](005342-2026-12-23-tx4a-fourth-raw-slope-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-slope.png](005342-2026-12-23-tx4a-fourth-raw-slope.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-2-plain.png](005342-2026-12-23-tx4a-fourth-raw-spruce-2-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-2-tx14.png](005342-2026-12-23-tx4a-fourth-raw-spruce-2-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-2.png](005342-2026-12-23-tx4a-fourth-raw-spruce-2.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-3-plain.png](005342-2026-12-23-tx4a-fourth-raw-spruce-3-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-3-tx14.png](005342-2026-12-23-tx4a-fourth-raw-spruce-3-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-3.png](005342-2026-12-23-tx4a-fourth-raw-spruce-3.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-plain.png](005342-2026-12-23-tx4a-fourth-raw-spruce-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-snow-plain.png](005342-2026-12-23-tx4a-fourth-raw-spruce-snow-plain.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-snow-tx14.png](005342-2026-12-23-tx4a-fourth-raw-spruce-snow-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-snow.png](005342-2026-12-23-tx4a-fourth-raw-spruce-snow.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce-tx14.png](005342-2026-12-23-tx4a-fourth-raw-spruce-tx14.png) |
| 00:53:42 | [005342-2026-12-23-tx4a-fourth-raw-spruce.png](005342-2026-12-23-tx4a-fourth-raw-spruce.png) |
| 00:53:47 | [005347-look-it1-li-y180-noon.jpg](005347-look-it1-li-y180-noon.jpg) |
| 00:54:13 | [005413-look-it1-li-y270-noon.jpg](005413-look-it1-li-y270-noon.jpg) |
| 00:54:13 | [005413-unicorn-touchpad-desktop-inspection-off-after.jpg](005413-unicorn-touchpad-desktop-inspection-off-after.jpg) |
| 00:54:24 | [005424-unicorn-touchpad-desktop-inspection-on-after.jpg](005424-unicorn-touchpad-desktop-inspection-on-after.jpg) |
| 00:54:35 | [005435-unicorn-touchpad-desktop-pin-after.jpg](005435-unicorn-touchpad-desktop-pin-after.jpg) |
| 00:54:37 | [005437-look-it1-ad-y0-noon.jpg](005437-look-it1-ad-y0-noon.jpg) |
| 00:54:58 | [005458-unicorn-touchpad-video-god-touchpad-look-video.jpg](005458-unicorn-touchpad-video-god-touchpad-look-video.jpg) |
| 00:55:01 | [005501-look-it1-ad-y90-noon.jpg](005501-look-it1-ad-y90-noon.jpg) |
| 00:55:22 | [005522-unicorn-touchpad-video-god-touchpad-look-video.mp4](005522-unicorn-touchpad-video-god-touchpad-look-video.mp4) |
| 00:55:25 | [005525-look-it1-ad-y180-noon.jpg](005525-look-it1-ad-y180-noon.jpg) |
| 00:55:50 | [005550-look-it1-ad-y270-noon.jpg](005550-look-it1-ad-y270-noon.jpg) |
| 00:56:14 | [005614-look-it1-tf-y0-noon.jpg](005614-look-it1-tf-y0-noon.jpg) |
| 00:56:37 | [005637-look-it1-tf-y90-noon.jpg](005637-look-it1-tf-y90-noon.jpg) |
| 00:57:02 | [005702-look-it1-tf-y180-noon.jpg](005702-look-it1-tf-y180-noon.jpg) |
| 00:57:26 | [005726-look-it1-tf-y270-noon.jpg](005726-look-it1-tf-y270-noon.jpg) |
| 01:00:09 | [010009-2026-12-23-false-steps-dips-rider-diprider-puertito-side.jpg](010009-2026-12-23-false-steps-dips-rider-diprider-puertito-side.jpg) |
| 01:00:29 | [010029-2026-12-23-false-steps-dips-rider-diprider-puertito-side2.jpg](010029-2026-12-23-false-steps-dips-rider-diprider-puertito-side2.jpg) |
| 01:00:49 | [010049-2026-12-23-false-steps-dips-rider-diprider-puertito-diag.jpg](010049-2026-12-23-false-steps-dips-rider-diprider-puertito-diag.jpg) |
| 01:01:09 | [010109-2026-12-23-false-steps-dips-rider-diprider-puertito-diag2.jpg](010109-2026-12-23-false-steps-dips-rider-diprider-puertito-diag2.jpg) |
| 01:01:28 | [010128-2026-12-23-false-steps-dips-rider-diprider-primary-side.jpg](010128-2026-12-23-false-steps-dips-rider-diprider-primary-side.jpg) |
| 01:01:48 | [010148-2026-12-23-false-steps-dips-rider-diprider-primary-side2.jpg](010148-2026-12-23-false-steps-dips-rider-diprider-primary-side2.jpg) |
| 01:02:08 | [010208-2026-12-23-false-steps-dips-rider-diprider-primary-diag.jpg](010208-2026-12-23-false-steps-dips-rider-diprider-primary-diag.jpg) |
| 01:02:27 | [010227-2026-12-23-false-steps-dips-rider-diprider-primary-diag2.jpg](010227-2026-12-23-false-steps-dips-rider-diprider-primary-diag2.jpg) |
| 01:04:22 | [010422-marge-OCW-open-underpasses-open-underpasses-round4-east.jpg](010422-marge-OCW-open-underpasses-open-underpasses-round4-east.jpg) |
| 01:04:40 | [010440-marge-OCW-open-underpasses-open-underpasses-round4-second.jpg](010440-marge-OCW-open-underpasses-open-underpasses-round4-second.jpg) |
| 01:05:05 | [010505-marge-OCW-open-underpasses-open-underpasses-round4-second-ride.jpg](010505-marge-OCW-open-underpasses-open-underpasses-round4-second-ride.jpg) |
| 01:05:22 | [010522-marge-OCW-open-underpasses-open-underpasses-round4-second-ride.mp4](010522-marge-OCW-open-underpasses-open-underpasses-round4-second-ride.mp4) |
| 01:06:02 | [010602-marge-OCW-open-underpasses-open-underpasses-round4-second-ride-back.jpg](010602-marge-OCW-open-underpasses-open-underpasses-round4-second-ride-back.jpg) |
| 01:06:19 | [010619-marge-OCW-open-underpasses-open-underpasses-round4-second-ride-back.mp4](010619-marge-OCW-open-underpasses-open-underpasses-round4-second-ride-back.mp4) |
| 01:06:53 | [010653-marge-OCW-open-underpasses-open-underpasses-round4-before-second.jpg](010653-marge-OCW-open-underpasses-open-underpasses-round4-before-second.jpg) |
| 01:06:56 | [010656-room-pick-phone-390x844-error.png](010656-room-pick-phone-390x844-error.png) |
| 01:09:35 | [010935-look-it2-warm-warm-bf-y0.jpg](010935-look-it2-warm-warm-bf-y0.jpg) |
| 01:09:47 | [010947-look-it2-warm-warm-bf-y90.jpg](010947-look-it2-warm-warm-bf-y90.jpg) |
| 01:09:59 | [010959-look-it2-warm-warm-bf-y180.jpg](010959-look-it2-warm-warm-bf-y180.jpg) |
| 01:10:11 | [011011-look-it2-warm-warm-bf-y270.jpg](011011-look-it2-warm-warm-bf-y270.jpg) |
| 01:10:24 | [011024-look-it2-warm-warm-rhine-y0.jpg](011024-look-it2-warm-warm-rhine-y0.jpg) |
| 01:10:39 | [011039-look-it2-warm-warm-rhine-y90.jpg](011039-look-it2-warm-warm-rhine-y90.jpg) |
| 01:10:47 | [011047-race-number-13-13-back.jpg](011047-race-number-13-13-back.jpg) |
| 01:10:53 | [011053-look-it2-warm-warm-rhine-y180.jpg](011053-look-it2-warm-warm-rhine-y180.jpg) |
| 01:11:00 | [011100-race-number-13-13-left-hip.jpg](011100-race-number-13-13-left-hip.jpg) |
| 01:11:05 | [011105-look-it2-warm-warm-rhine-y270.jpg](011105-look-it2-warm-warm-rhine-y270.jpg) |
| 01:11:13 | [011113-race-number-13-13-right-hip.jpg](011113-race-number-13-13-right-hip.jpg) |
| 01:11:17 | [011117-look-it2-warm-warm-li-y0.jpg](011117-look-it2-warm-warm-li-y0.jpg) |
| 01:11:27 | [011127-race-number-13-12-back.jpg](011127-race-number-13-12-back.jpg) |
| 01:11:29 | [011129-look-it2-warm-warm-li-y90.jpg](011129-look-it2-warm-warm-li-y90.jpg) |
| 01:11:40 | [011140-race-number-13-12-left-hip.jpg](011140-race-number-13-12-left-hip.jpg) |
| 01:11:41 | [011141-look-it2-warm-warm-li-y180.jpg](011141-look-it2-warm-warm-li-y180.jpg) |
| 01:11:52 | [011152-look-it2-warm-warm-li-y270.jpg](011152-look-it2-warm-warm-li-y270.jpg) |
| 01:11:53 | [011153-race-number-13-12-right-hip.jpg](011153-race-number-13-12-right-hip.jpg) |
| 01:12:04 | [011204-look-it2-warm-warm-ad-y0.jpg](011204-look-it2-warm-warm-ad-y0.jpg) |
| 01:12:17 | [011217-look-it2-warm-warm-ad-y90.jpg](011217-look-it2-warm-warm-ad-y90.jpg) |
| 01:12:29 | [011229-look-it2-warm-warm-ad-y180.jpg](011229-look-it2-warm-warm-ad-y180.jpg) |
| 01:12:41 | [011241-look-it2-warm-warm-ad-y270.jpg](011241-look-it2-warm-warm-ad-y270.jpg) |
| 01:12:53 | [011253-look-it2-warm-warm-tf-y0.jpg](011253-look-it2-warm-warm-tf-y0.jpg) |
| 01:13:06 | [011306-look-it2-warm-warm-tf-y90.jpg](011306-look-it2-warm-warm-tf-y90.jpg) |
| 01:13:18 | [011318-look-it2-warm-warm-tf-y180.jpg](011318-look-it2-warm-warm-tf-y180.jpg) |
| 01:13:30 | [011330-look-it2-warm-warm-tf-y270.jpg](011330-look-it2-warm-warm-tf-y270.jpg) |
| 01:13:56 | [011356-look-it2-bf-y0-noon.jpg](011356-look-it2-bf-y0-noon.jpg) |
| 01:14:18 | [011418-room-pick-phone-390x844-full-error.png](011418-room-pick-phone-390x844-full-error.png) |
| 01:14:21 | [011421-look-it2-bf-y90-noon.jpg](011421-look-it2-bf-y90-noon.jpg) |
| 01:14:45 | [011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-after.png](011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-after.png) |
| 01:14:45 | [011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-before.png](011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-before.png) |
| 01:14:45 | [011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-over.png](011445-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-over.png) |
| 01:14:46 | [011446-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-dusk.png](011446-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-dusk.png) |
| 01:14:46 | [011446-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-dome.png](011446-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-dusk-dome.png) |
| 01:14:47 | [011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-after.png](011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-after.png) |
| 01:14:47 | [011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-before.png](011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-before.png) |
| 01:14:47 | [011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-over.png](011447-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-over.png) |
| 01:14:48 | [011448-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-low-sun-away.png](011448-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-low-sun-away.png) |
| 01:14:48 | [011448-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-dome.png](011448-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-away-dome.png) |
| 01:14:48 | [011448-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-before.png](011448-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-before.png) |
| 01:14:49 | [011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-after.png](011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-after.png) |
| 01:14:49 | [011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-dome.png](011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-dome.png) |
| 01:14:49 | [011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-over.png](011449-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-low-sun-over.png) |
| 01:14:50 | [011450-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-low-sun.png](011450-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-low-sun.png) |
| 01:14:50 | [011450-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-after.png](011450-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-after.png) |
| 01:14:50 | [011450-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-before.png](011450-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-before.png) |
| 01:14:50 | [011450-look-it2-rhine-y0-noon.jpg](011450-look-it2-rhine-y0-noon.jpg) |
| 01:14:51 | [011451-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-night.png](011451-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-night.png) |
| 01:14:51 | [011451-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-dome.png](011451-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-dome.png) |
| 01:14:51 | [011451-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-over.png](011451-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-night-over.png) |
| 01:14:52 | [011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-after.png](011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-after.png) |
| 01:14:52 | [011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-before.png](011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-before.png) |
| 01:14:52 | [011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-over.png](011452-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-over.png) |
| 01:14:53 | [011453-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-noon.png](011453-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-noon.png) |
| 01:14:53 | [011453-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-dome.png](011453-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-dome.png) |
| 01:14:53 | [011453-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-before.png](011453-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-before.png) |
| 01:14:54 | [011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-after.png](011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-after.png) |
| 01:14:54 | [011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-dome.png](011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-dome.png) |
| 01:14:54 | [011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-over.png](011454-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-noon-north-over.png) |
| 01:14:55 | [011455-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-noon-north.png](011455-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-noon-north.png) |
| 01:14:55 | [011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-after.png](011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-after.png) |
| 01:14:55 | [011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-before.png](011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-before.png) |
| 01:14:55 | [011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-over.png](011455-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-over.png) |
| 01:14:56 | [011456-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-overcast.png](011456-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-overcast.png) |
| 01:14:56 | [011456-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-dome.png](011456-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-overcast-dome.png) |
| 01:14:56 | [011456-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-before.png](011456-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-before.png) |
| 01:14:57 | [011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-after.png](011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-after.png) |
| 01:14:57 | [011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-dome.png](011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-dome.png) |
| 01:14:57 | [011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-over.png](011457-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-rain-over.png) |
| 01:14:58 | [011458-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-rain.png](011458-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-rain.png) |
| 01:14:58 | [011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-after.png](011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-after.png) |
| 01:14:58 | [011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-before.png](011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-before.png) |
| 01:14:58 | [011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-over.png](011458-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-over.png) |
| 01:14:59 | [011459-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-set.png](011459-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-set.png) |
| 01:14:59 | [011459-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-dome.png](011459-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-set-dome.png) |
| 01:14:59 | [011459-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-before.png](011459-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-before.png) |
| 01:15:00 | [011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-after.png](011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-after.png) |
| 01:15:00 | [011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-dome.png](011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-dome.png) |
| 01:15:00 | [011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-over.png](011500-2026-12-24-desktop-sky-first-sky-atmosphere-rhine-sunset-over.png) |
| 01:15:01 | [011501-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-sunset.png](011501-2026-12-24-desktop-sky-first-sky-atmosphere-joined-rhine-sunset.png) |
| 01:15:14 | [011514-look-it2-li-y0-noon.jpg](011514-look-it2-li-y0-noon.jpg) |
| 01:15:38 | [011538-look-it2-li-y90-noon.jpg](011538-look-it2-li-y90-noon.jpg) |
| 01:16:03 | [011603-look-it2-li-y270-noon.jpg](011603-look-it2-li-y270-noon.jpg) |
| 01:16:27 | [011627-look-it2-ad-y0-noon.jpg](011627-look-it2-ad-y0-noon.jpg) |
| 01:16:51 | [011651-look-it2-ad-y180-noon.jpg](011651-look-it2-ad-y180-noon.jpg) |
| 01:17:15 | [011715-look-it2-tf-y0-noon.jpg](011715-look-it2-tf-y0-noon.jpg) |
| 01:20:40 | [012040-look-it3-warm-warm-bf-near.jpg](012040-look-it3-warm-warm-bf-near.jpg) |
| 01:20:52 | [012052-look-it3-warm-warm-bf-dark-near.jpg](012052-look-it3-warm-warm-bf-dark-near.jpg) |
| 01:21:03 | [012103-look-it3-warm-warm-li-near.jpg](012103-look-it3-warm-warm-li-near.jpg) |
| 01:21:15 | [012115-look-it3-warm-warm-li-chalet-near.jpg](012115-look-it3-warm-warm-li-chalet-near.jpg) |
| 01:21:26 | [012126-look-it3-warm-warm-ad-near.jpg](012126-look-it3-warm-warm-ad-near.jpg) |
| 01:21:38 | [012138-look-it3-warm-warm-tf-near.jpg](012138-look-it3-warm-warm-tf-near.jpg) |
| 01:21:51 | [012151-look-it3-warm-warm-rhine-near.jpg](012151-look-it3-warm-warm-rhine-near.jpg) |
| 01:22:04 | [012204-look-it3-warm-warm-bf-street.jpg](012204-look-it3-warm-warm-bf-street.jpg) |
| 01:22:15 | [012215-look-it3-warm-warm-li-street.jpg](012215-look-it3-warm-warm-li-street.jpg) |
| 01:22:27 | [012227-look-it3-warm-warm-li-side.jpg](012227-look-it3-warm-warm-li-side.jpg) |
| 01:22:38 | [012238-look-it3-warm-warm-ad-street.jpg](012238-look-it3-warm-warm-ad-street.jpg) |
| 01:22:50 | [012250-look-it3-warm-warm-tf-street.jpg](012250-look-it3-warm-warm-tf-street.jpg) |
| 01:23:04 | [012304-look-it3-warm-warm-rhine-street.jpg](012304-look-it3-warm-warm-rhine-street.jpg) |
| 01:23:29 | [012329-look-it3-bf-near-noon.jpg](012329-look-it3-bf-near-noon.jpg) |
| 01:23:53 | [012353-look-it3-bf-dark-near-noon.jpg](012353-look-it3-bf-dark-near-noon.jpg) |
| 01:24:16 | [012416-look-it3-li-near-noon.jpg](012416-look-it3-li-near-noon.jpg) |
| 01:24:39 | [012439-look-it3-li-chalet-near-noon.jpg](012439-look-it3-li-chalet-near-noon.jpg) |
| 01:25:04 | [012504-look-it3-ad-near-noon.jpg](012504-look-it3-ad-near-noon.jpg) |
| 01:25:27 | [012527-look-it3-tf-near-noon.jpg](012527-look-it3-tf-near-noon.jpg) |
| 01:25:55 | [012555-look-it3-rhine-near-noon.jpg](012555-look-it3-rhine-near-noon.jpg) |
| 01:38:45 | [013845-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-after.png](013845-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-after.png) |
| 01:38:45 | [013845-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-before.png](013845-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-before.png) |
| 01:38:46 | [013846-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-dome.png](013846-2026-12-24-desktop-sky-second-sky-l1b-2-forest-dusk-dome.png) |
| 01:38:46 | [013846-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-dusk.png](013846-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-dusk.png) |
| 01:38:47 | [013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-after.png](013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-after.png) |
| 01:38:47 | [013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-before.png](013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-before.png) |
| 01:38:47 | [013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-dome.png](013847-2026-12-24-desktop-sky-second-sky-l1b-2-forest-low-sun-dome.png) |
| 01:38:48 | [013848-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-after.png](013848-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-after.png) |
| 01:38:48 | [013848-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-before.png](013848-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-before.png) |
| 01:38:48 | [013848-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-low-sun.png](013848-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-low-sun.png) |
| 01:38:49 | [013849-2026-12-23-tx4a-fifth-spruce.jpg](013849-2026-12-23-tx4a-fifth-spruce.jpg) |
| 01:38:49 | [013849-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-dome.png](013849-2026-12-24-desktop-sky-second-sky-l1b-2-forest-noon-dome.png) |
| 01:38:50 | [013850-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-noon.png](013850-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-noon.png) |
| 01:38:51 | [013851-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-before.png](013851-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-before.png) |
| 01:38:52 | [013852-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-after.png](013852-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-after.png) |
| 01:38:52 | [013852-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-dome.png](013852-2026-12-24-desktop-sky-second-sky-l1b-2-forest-sunset-dome.png) |
| 01:38:53 | [013853-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-sunset.png](013853-2026-12-24-desktop-sky-second-sky-l1b-2-joined-forest-sunset.png) |
| 01:38:54 | [013854-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-before.png](013854-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-before.png) |
| 01:38:55 | [013855-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-after.png](013855-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-after.png) |
| 01:38:56 | [013856-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-dusk.png](013856-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-dusk.png) |
| 01:38:56 | [013856-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-dome.png](013856-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-dusk-dome.png) |
| 01:38:57 | [013857-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-before.png](013857-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-before.png) |
| 01:38:58 | [013858-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-after.png](013858-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-after.png) |
| 01:38:59 | [013859-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-dome.png](013859-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-low-sun-dome.png) |
| 01:39:00 | [013900-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-low-sun.png](013900-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-low-sun.png) |
| 01:39:01 | [013901-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-before.png](013901-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-before.png) |
| 01:39:02 | [013902-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-after.png](013902-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-after.png) |
| 01:39:03 | [013903-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-noon.png](013903-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-noon.png) |
| 01:39:03 | [013903-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-dome.png](013903-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-noon-dome.png) |
| 01:39:04 | [013904-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-before.png](013904-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-before.png) |
| 01:39:05 | [013905-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-after.png](013905-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-after.png) |
| 01:39:06 | [013906-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-dome.png](013906-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-set-dome.png) |
| 01:39:07 | [013907-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-set.png](013907-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-set.png) |
| 01:39:08 | [013908-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-after.png](013908-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-after.png) |
| 01:39:08 | [013908-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-before.png](013908-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-before.png) |
| 01:39:09 | [013909-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-dome.png](013909-2026-12-24-desktop-sky-second-sky-l1b-2-rhine-sunset-dome.png) |
| 01:39:10 | [013910-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-sunset.png](013910-2026-12-24-desktop-sky-second-sky-l1b-2-joined-rhine-sunset.png) |
| 01:39:11 | [013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-after.png](013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-after.png) |
| 01:39:11 | [013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-before.png](013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-before.png) |
| 01:39:11 | [013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-dome.png](013911-2026-12-24-desktop-sky-second-sky-l1b-2-teide-dusk-dome.png) |
| 01:39:12 | [013912-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-dusk.png](013912-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-dusk.png) |
| 01:39:12 | [013912-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-after.png](013912-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-after.png) |
| 01:39:12 | [013912-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-before.png](013912-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-before.png) |
| 01:39:13 | [013913-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-noon.png](013913-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-noon.png) |
| 01:39:13 | [013913-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-dome.png](013913-2026-12-24-desktop-sky-second-sky-l1b-2-teide-noon-dome.png) |
| 01:39:13 | [013913-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-before.png](013913-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-before.png) |
| 01:39:14 | [013914-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-sunset.png](013914-2026-12-24-desktop-sky-second-sky-l1b-2-joined-teide-sunset.png) |
| 01:39:14 | [013914-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-after.png](013914-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-after.png) |
| 01:39:14 | [013914-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-dome.png](013914-2026-12-24-desktop-sky-second-sky-l1b-2-teide-sunset-dome.png) |
| 01:39:38 | [013938-look-tx29a-1-base-bf-near-noon.jpg](013938-look-tx29a-1-base-bf-near-noon.jpg) |
| 01:39:48 | [013948-2026-12-23-tx4a-fifth-beech.jpg](013948-2026-12-23-tx4a-fifth-beech.jpg) |
| 01:40:07 | [014007-look-tx29a-1-base-bf-near-low.jpg](014007-look-tx29a-1-base-bf-near-low.jpg) |
| 01:40:34 | [014034-look-tx29a-1-base-bf-dark-near-noon.jpg](014034-look-tx29a-1-base-bf-dark-near-noon.jpg) |
| 01:40:39 | [014039-2026-12-23-tx4a-fifth-birch.jpg](014039-2026-12-23-tx4a-fifth-birch.jpg) |
| 01:41:01 | [014101-look-tx29a-1-base-li-near-noon.jpg](014101-look-tx29a-1-base-li-near-noon.jpg) |
| 01:41:28 | [014128-look-tx29a-1-base-li-near-low.jpg](014128-look-tx29a-1-base-li-near-low.jpg) |
| 01:41:31 | [014131-2026-12-23-tx4a-fifth-scots-pine.jpg](014131-2026-12-23-tx4a-fifth-scots-pine.jpg) |
| 01:41:55 | [014155-look-tx29a-1-base-li-near-rain.jpg](014155-look-tx29a-1-base-li-near-rain.jpg) |
| 01:41:56 | [014156-room-pick-phone-390x844-pick-without-room.png](014156-room-pick-phone-390x844-pick-without-room.png) |
| 01:42:21 | [014221-look-tx29a-1-base-li-near-night.jpg](014221-look-tx29a-1-base-li-near-night.jpg) |
| 01:42:23 | [014223-2026-12-23-tx4a-fifth-larch.jpg](014223-2026-12-23-tx4a-fifth-larch.jpg) |
| 01:42:30 | [014230-room-pick-phone-390x844-pick-with-room.png](014230-room-pick-phone-390x844-pick-with-room.png) |
| 01:42:48 | [014248-look-tx29a-1-base-li-chalet-near-noon.jpg](014248-look-tx29a-1-base-li-chalet-near-noon.jpg) |
| 01:43:03 | [014303-room-pick-phone-390x844-ask.png](014303-room-pick-phone-390x844-ask.png) |
| 01:43:11 | [014311-look-tx29a-1-base-ad-near-noon.jpg](014311-look-tx29a-1-base-ad-near-noon.jpg) |
| 01:43:19 | [014319-2026-12-23-tx4a-fifth-oak.jpg](014319-2026-12-23-tx4a-fifth-oak.jpg) |
| 01:43:39 | [014339-look-tx29a-1-base-tf-near-noon.jpg](014339-look-tx29a-1-base-tf-near-noon.jpg) |
| 01:44:05 | [014405-look-tx29a-1-base-tf-near-night.jpg](014405-look-tx29a-1-base-tf-near-night.jpg) |
| 01:44:11 | [014411-2026-12-23-tx4a-fifth-canary-pine.jpg](014411-2026-12-23-tx4a-fifth-canary-pine.jpg) |
| 01:44:26 | [014426-room-pick-phone-390x844-ride.png](014426-room-pick-phone-390x844-ride.png) |
| 01:44:35 | [014435-look-tx29a-1-base-rhine-near-noon.jpg](014435-look-tx29a-1-base-rhine-near-noon.jpg) |
| 01:44:59 | [014459-look-tx29a-1-base-bf-street-noon.jpg](014459-look-tx29a-1-base-bf-street-noon.jpg) |
| 01:45:04 | [014504-2026-12-23-tx4a-fifth-date-palm.jpg](014504-2026-12-23-tx4a-fifth-date-palm.jpg) |
| 01:45:19 | [014519-room-pick-phone-844x390-pick-without-room.png](014519-room-pick-phone-844x390-pick-without-room.png) |
| 01:45:23 | [014523-look-tx29a-1-base-bf-street-low.jpg](014523-look-tx29a-1-base-bf-street-low.jpg) |
| 01:45:45 | [014545-room-pick-phone-844x390-pick-with-room.png](014545-room-pick-phone-844x390-pick-with-room.png) |
| 01:45:47 | [014547-look-tx29a-1-base-li-street-noon.jpg](014547-look-tx29a-1-base-li-street-noon.jpg) |
| 01:45:55 | [014555-2026-12-23-tx4a-fifth-palm.jpg](014555-2026-12-23-tx4a-fifth-palm.jpg) |
| 01:46:02 | [014602-room-pick-phone-844x390-pick-with-room-next.png](014602-room-pick-phone-844x390-pick-with-room-next.png) |
| 01:46:10 | [014610-look-tx29a-1-base-li-street-low.jpg](014610-look-tx29a-1-base-li-street-low.jpg) |
| 01:46:33 | [014633-look-tx29a-1-base-li-street-rain.jpg](014633-look-tx29a-1-base-li-street-rain.jpg) |
| 01:46:41 | [014641-room-pick-desktop-pick-with-room.png](014641-room-pick-desktop-pick-with-room.png) |
| 01:46:49 | [014649-2026-12-23-tx4a-fifth-beech-wet.jpg](014649-2026-12-23-tx4a-fifth-beech-wet.jpg) |
| 01:46:56 | [014656-look-tx29a-1-base-li-street-night.jpg](014656-look-tx29a-1-base-li-street-night.jpg) |
| 01:47:17 | [014717-room-pick-desktop-pick-without-room.png](014717-room-pick-desktop-pick-without-room.png) |
| 01:47:20 | [014720-look-tx29a-1-base-li-side-noon.jpg](014720-look-tx29a-1-base-li-side-noon.jpg) |
| 01:47:40 | [014740-2026-12-23-tx4a-fifth-spruce-snow.jpg](014740-2026-12-23-tx4a-fifth-spruce-snow.jpg) |
| 01:47:44 | [014744-look-tx29a-1-base-ad-street-noon.jpg](014744-look-tx29a-1-base-ad-street-noon.jpg) |
| 01:48:08 | [014808-look-tx29a-1-base-tf-street-noon.jpg](014808-look-tx29a-1-base-tf-street-noon.jpg) |
| 01:48:31 | [014831-2026-12-23-tx4a-fifth-beech-limbs.jpg](014831-2026-12-23-tx4a-fifth-beech-limbs.jpg) |
| 01:48:31 | [014831-look-tx29a-1-base-tf-street-rain.jpg](014831-look-tx29a-1-base-tf-street-rain.jpg) |
| 01:48:58 | [014858-room-pick-desktop-ride-with-others.png](014858-room-pick-desktop-ride-with-others.png) |
| 01:48:59 | [014859-look-tx29a-1-base-rhine-street-noon.jpg](014859-look-tx29a-1-base-rhine-street-noon.jpg) |
| 01:49:22 | [014922-2026-12-23-tx4a-fifth-avenue.jpg](014922-2026-12-23-tx4a-fifth-avenue.jpg) |
| 01:49:22 | [014922-look-tx29a-1-base-ride-li.jpg](014922-look-tx29a-1-base-ride-li.jpg) |
| 01:49:29 | [014929-look-tx29a-1-base-ride-li.mp4](014929-look-tx29a-1-base-ride-li.mp4) |
| 01:49:51 | [014951-room-pick-phone-390x844-full-pick-without-room.png](014951-room-pick-phone-390x844-full-pick-without-room.png) |
| 01:50:14 | [015014-2026-12-23-tx4a-fifth-forest-road.jpg](015014-2026-12-23-tx4a-fifth-forest-road.jpg) |
| 01:50:38 | [015038-room-pick-phone-390x844-full-room-full.png](015038-room-pick-phone-390x844-full-room-full.png) |
| 01:51:06 | [015106-2026-12-23-tx4a-fifth-forest-road-wet.jpg](015106-2026-12-23-tx4a-fifth-forest-road-wet.jpg) |
| 01:51:22 | [015122-room-pick-desktop-room-full.png](015122-room-pick-desktop-room-full.png) |
| 01:51:57 | [015157-2026-12-23-tx4a-fifth-forest-road-snow.jpg](015157-2026-12-23-tx4a-fifth-forest-road-snow.jpg) |
| 01:52:48 | [015248-2026-12-23-tx4a-fifth-slope.jpg](015248-2026-12-23-tx4a-fifth-slope.jpg) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-avenue-plain.png](015249-2026-12-23-tx4a-fifth-raw-avenue-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-avenue-tx14.png](015249-2026-12-23-tx4a-fifth-raw-avenue-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-avenue.png](015249-2026-12-23-tx4a-fifth-raw-avenue.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-close.png](015249-2026-12-23-tx4a-fifth-raw-beech-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-limbs-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-limbs-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-limbs-close.png](015249-2026-12-23-tx4a-fifth-raw-beech-limbs-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-limbs-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-limbs-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-limbs-tx14.png](015249-2026-12-23-tx4a-fifth-raw-beech-limbs-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-limbs.png](015249-2026-12-23-tx4a-fifth-raw-beech-limbs.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-tx14.png](015249-2026-12-23-tx4a-fifth-raw-beech-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-wet-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-wet-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-wet-close.png](015249-2026-12-23-tx4a-fifth-raw-beech-wet-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-wet-plain.png](015249-2026-12-23-tx4a-fifth-raw-beech-wet-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-wet-tx14.png](015249-2026-12-23-tx4a-fifth-raw-beech-wet-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech-wet.png](015249-2026-12-23-tx4a-fifth-raw-beech-wet.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-beech.png](015249-2026-12-23-tx4a-fifth-raw-beech.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-birch-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-birch-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-birch-close.png](015249-2026-12-23-tx4a-fifth-raw-birch-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-birch-plain.png](015249-2026-12-23-tx4a-fifth-raw-birch-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-birch-tx14.png](015249-2026-12-23-tx4a-fifth-raw-birch-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-birch.png](015249-2026-12-23-tx4a-fifth-raw-birch.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-canary-pine-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-canary-pine-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-canary-pine-close.png](015249-2026-12-23-tx4a-fifth-raw-canary-pine-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-canary-pine-plain.png](015249-2026-12-23-tx4a-fifth-raw-canary-pine-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-canary-pine-tx14.png](015249-2026-12-23-tx4a-fifth-raw-canary-pine-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-canary-pine.png](015249-2026-12-23-tx4a-fifth-raw-canary-pine.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-date-palm-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-date-palm-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-date-palm-close.png](015249-2026-12-23-tx4a-fifth-raw-date-palm-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-date-palm-plain.png](015249-2026-12-23-tx4a-fifth-raw-date-palm-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-date-palm-tx14.png](015249-2026-12-23-tx4a-fifth-raw-date-palm-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-date-palm.png](015249-2026-12-23-tx4a-fifth-raw-date-palm.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-plain.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-snow-plain.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-snow-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-snow-tx14.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-snow-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-snow.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-snow.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-tx14.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-wet-plain.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-wet-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-wet-tx14.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-wet-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road-wet.png](015249-2026-12-23-tx4a-fifth-raw-forest-road-wet.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-forest-road.png](015249-2026-12-23-tx4a-fifth-raw-forest-road.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-larch-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-larch-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-larch-close.png](015249-2026-12-23-tx4a-fifth-raw-larch-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-larch-plain.png](015249-2026-12-23-tx4a-fifth-raw-larch-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-larch-tx14.png](015249-2026-12-23-tx4a-fifth-raw-larch-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-larch.png](015249-2026-12-23-tx4a-fifth-raw-larch.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-oak-plain.png](015249-2026-12-23-tx4a-fifth-raw-oak-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-oak-tx14.png](015249-2026-12-23-tx4a-fifth-raw-oak-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-oak.png](015249-2026-12-23-tx4a-fifth-raw-oak.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-palm-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-palm-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-palm-close.png](015249-2026-12-23-tx4a-fifth-raw-palm-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-palm-plain.png](015249-2026-12-23-tx4a-fifth-raw-palm-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-palm-tx14.png](015249-2026-12-23-tx4a-fifth-raw-palm-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-palm.png](015249-2026-12-23-tx4a-fifth-raw-palm.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-scots-pine-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-scots-pine-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-scots-pine-close.png](015249-2026-12-23-tx4a-fifth-raw-scots-pine-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-scots-pine-plain.png](015249-2026-12-23-tx4a-fifth-raw-scots-pine-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-scots-pine-tx14.png](015249-2026-12-23-tx4a-fifth-raw-scots-pine-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-scots-pine.png](015249-2026-12-23-tx4a-fifth-raw-scots-pine.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-slope-plain.png](015249-2026-12-23-tx4a-fifth-raw-slope-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-slope-tx14.png](015249-2026-12-23-tx4a-fifth-raw-slope-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-slope.png](015249-2026-12-23-tx4a-fifth-raw-slope.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-spruce-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-close.png](015249-2026-12-23-tx4a-fifth-raw-spruce-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-plain.png](015249-2026-12-23-tx4a-fifth-raw-spruce-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-snow-close-plain.png](015249-2026-12-23-tx4a-fifth-raw-spruce-snow-close-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-snow-close.png](015249-2026-12-23-tx4a-fifth-raw-spruce-snow-close.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-snow-plain.png](015249-2026-12-23-tx4a-fifth-raw-spruce-snow-plain.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-snow-tx14.png](015249-2026-12-23-tx4a-fifth-raw-spruce-snow-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-snow.png](015249-2026-12-23-tx4a-fifth-raw-spruce-snow.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce-tx14.png](015249-2026-12-23-tx4a-fifth-raw-spruce-tx14.png) |
| 01:52:49 | [015249-2026-12-23-tx4a-fifth-raw-spruce.png](015249-2026-12-23-tx4a-fifth-raw-spruce.png) |
| 01:53:58 | [015358-2026-12-23-tx4a-compare-beech.jpg](015358-2026-12-23-tx4a-compare-beech.jpg) |
| 01:53:58 | [015358-2026-12-23-tx4a-compare-spruce.jpg](015358-2026-12-23-tx4a-compare-spruce.jpg) |
| 01:53:59 | [015359-2026-12-23-tx4a-compare-larch.jpg](015359-2026-12-23-tx4a-compare-larch.jpg) |
| 01:53:59 | [015359-2026-12-23-tx4a-compare-oak.jpg](015359-2026-12-23-tx4a-compare-oak.jpg) |
| 01:53:59 | [015359-2026-12-23-tx4a-compare-scots-pine.jpg](015359-2026-12-23-tx4a-compare-scots-pine.jpg) |
| 01:54:00 | [015400-2026-12-23-tx4a-compare-canary-pine.jpg](015400-2026-12-23-tx4a-compare-canary-pine.jpg) |
| 01:54:00 | [015400-2026-12-23-tx4a-compare-date-palm.jpg](015400-2026-12-23-tx4a-compare-date-palm.jpg) |
| 01:54:01 | [015401-2026-12-23-tx4a-compare-beech-wet.jpg](015401-2026-12-23-tx4a-compare-beech-wet.jpg) |
| 01:54:01 | [015401-2026-12-23-tx4a-compare-palm.jpg](015401-2026-12-23-tx4a-compare-palm.jpg) |
| 01:54:02 | [015402-2026-12-23-tx4a-compare-beech-limbs.jpg](015402-2026-12-23-tx4a-compare-beech-limbs.jpg) |
| 01:54:02 | [015402-2026-12-23-tx4a-compare-spruce-snow.jpg](015402-2026-12-23-tx4a-compare-spruce-snow.jpg) |
| 01:54:03 | [015403-2026-12-23-tx4a-compare-avenue.jpg](015403-2026-12-23-tx4a-compare-avenue.jpg) |
| 01:54:03 | [015403-2026-12-23-tx4a-compare-forest-road.jpg](015403-2026-12-23-tx4a-compare-forest-road.jpg) |
| 01:54:04 | [015404-2026-12-23-tx4a-compare-forest-road-snow.jpg](015404-2026-12-23-tx4a-compare-forest-road-snow.jpg) |
| 01:54:04 | [015404-2026-12-23-tx4a-compare-forest-road-wet.jpg](015404-2026-12-23-tx4a-compare-forest-road-wet.jpg) |
| 01:54:05 | [015405-2026-12-23-tx4a-compare-slope.jpg](015405-2026-12-23-tx4a-compare-slope.jpg) |
| 01:55:06 | [015506-2026-12-24-m1-phone-memory-rides-final-ride-memory-blackforest-village-off-iphone.jpg](015506-2026-12-24-m1-phone-memory-rides-final-ride-memory-blackforest-village-off-iphone.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-bf-meadow-after.jpg](015527-2026-12-24-m1-phone-memory-after-bf-meadow-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-bf-village-after.jpg](015527-2026-12-24-m1-phone-memory-after-bf-village-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-li-meadow-after.jpg](015527-2026-12-24-m1-phone-memory-after-li-meadow-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-li-road-after.jpg](015527-2026-12-24-m1-phone-memory-after-li-road-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-li-street-after.jpg](015527-2026-12-24-m1-phone-memory-after-li-street-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-tf-gorge-after.jpg](015527-2026-12-24-m1-phone-memory-after-tf-gorge-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-after-tf-rock-after.jpg](015527-2026-12-24-m1-phone-memory-after-tf-rock-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-bf-meadow-before.jpg](015527-2026-12-24-m1-phone-memory-before-bf-meadow-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-bf-village-before.jpg](015527-2026-12-24-m1-phone-memory-before-bf-village-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-li-meadow-before.jpg](015527-2026-12-24-m1-phone-memory-before-li-meadow-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-li-road-before.jpg](015527-2026-12-24-m1-phone-memory-before-li-road-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-li-street-before.jpg](015527-2026-12-24-m1-phone-memory-before-li-street-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-tf-gorge-before.jpg](015527-2026-12-24-m1-phone-memory-before-tf-gorge-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-before-tf-rock-before.jpg](015527-2026-12-24-m1-phone-memory-before-tf-rock-before.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-blackforest.jpg](015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-blackforest.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-liechtenstein.jpg](015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-liechtenstein.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-tenerife.jpg](015527-2026-12-24-m1-phone-memory-heap-map1-heap-map-tenerife.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-heap-map10-heap-map-blackforest-village.jpg](015527-2026-12-24-m1-phone-memory-heap-map10-heap-map-blackforest-village.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-heap-map8-heap-map-blackforest.jpg](015527-2026-12-24-m1-phone-memory-heap-map8-heap-map-blackforest.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-bf-meadow-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-bf-meadow-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-bf-village-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-bf-village-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-li-meadow-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-li-meadow-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-li-road-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-li-road-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-li-street-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-li-street-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-tf-gorge-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-tf-gorge-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-pairs-tf-rock-before-after.jpg](015527-2026-12-24-m1-phone-memory-pairs-tf-rock-before-after.jpg) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r1-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r1-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r2-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r2-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r3-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-after-r3-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r1-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r1-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r2-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r2-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r3-bf-grid-frames.png](015527-2026-12-24-m1-phone-memory-perf-bf-grid-before-r3-bf-grid-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-after-r1-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-after-r1-town-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-after-r2-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-after-r2-town-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-after-r3-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-after-r3-town-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-before-r1-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-before-r1-town-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-before-r2-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-before-r2-town-frames.png) |
| 01:55:27 | [015527-2026-12-24-m1-phone-memory-perf-town-before-r3-town-frames.png](015527-2026-12-24-m1-phone-memory-perf-town-before-r3-town-frames.png) |
| 01:57:28 | [015728-2026-12-23-tx4a-sixth-birch.jpg](015728-2026-12-23-tx4a-sixth-birch.jpg) |
| 01:57:29 | [015729-2026-12-23-tx4a-sixth-raw-birch-plain.png](015729-2026-12-23-tx4a-sixth-raw-birch-plain.png) |
| 01:57:29 | [015729-2026-12-23-tx4a-sixth-raw-birch-tx14.png](015729-2026-12-23-tx4a-sixth-raw-birch-tx14.png) |
| 01:57:29 | [015729-2026-12-23-tx4a-sixth-raw-birch.png](015729-2026-12-23-tx4a-sixth-raw-birch.png) |
| 01:58:43 | [015843-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-after.png](015843-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-after.png) |
| 01:58:43 | [015843-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-before.png](015843-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-before.png) |
| 01:58:44 | [015844-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-dome.png](015844-2026-12-24-desktop-sky-all-sky-l1b-3-forest-dusk-dome.png) |
| 01:58:44 | [015844-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-before.png](015844-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-before.png) |
| 01:58:44 | [015844-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-dusk.png](015844-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-dusk.png) |
| 01:58:45 | [015845-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-after.png](015845-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-after.png) |
| 01:58:45 | [015845-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-dome.png](015845-2026-12-24-desktop-sky-all-sky-l1b-3-forest-low-sun-dome.png) |
| 01:58:45 | [015845-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-low-sun.png](015845-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-low-sun.png) |
| 01:58:46 | [015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-after.png](015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-after.png) |
| 01:58:46 | [015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-before.png](015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-before.png) |
| 01:58:46 | [015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-dome.png](015846-2026-12-24-desktop-sky-all-sky-l1b-3-forest-night-dome.png) |
| 01:58:47 | [015847-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-after.png](015847-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-after.png) |
| 01:58:47 | [015847-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-before.png](015847-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-before.png) |
| 01:58:47 | [015847-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-night.png](015847-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-night.png) |
| 01:58:48 | [015848-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-dome.png](015848-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-dome.png) |
| 01:58:48 | [015848-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-before.png](015848-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-before.png) |
| 01:58:48 | [015848-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-noon.png](015848-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-noon.png) |
| 01:58:49 | [015849-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-after.png](015849-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-after.png) |
| 01:58:49 | [015849-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-dome.png](015849-2026-12-24-desktop-sky-all-sky-l1b-3-forest-noon-north-dome.png) |
| 01:58:49 | [015849-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-noon-north.png](015849-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-noon-north.png) |
| 01:58:50 | [015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-after.png](015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-after.png) |
| 01:58:50 | [015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-before.png](015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-before.png) |
| 01:58:50 | [015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-dome.png](015850-2026-12-24-desktop-sky-all-sky-l1b-3-forest-overcast-dome.png) |
| 01:58:51 | [015851-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-after.png](015851-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-after.png) |
| 01:58:51 | [015851-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-before.png](015851-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-before.png) |
| 01:58:51 | [015851-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-overcast.png](015851-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-overcast.png) |
| 01:58:52 | [015852-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-dome.png](015852-2026-12-24-desktop-sky-all-sky-l1b-3-forest-sunset-dome.png) |
| 01:58:52 | [015852-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-sunset.png](015852-2026-12-24-desktop-sky-all-sky-l1b-3-joined-forest-sunset.png) |
| 01:58:52 | [015852-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-before.png](015852-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-before.png) |
| 01:58:53 | [015853-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-after.png](015853-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-after.png) |
| 01:58:53 | [015853-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-dome.png](015853-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-dusk-dome.png) |
| 01:58:54 | [015854-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-dusk.png](015854-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-dusk.png) |
| 01:58:54 | [015854-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-before.png](015854-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-before.png) |
| 01:58:55 | [015855-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-low-sun-away.png](015855-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-low-sun-away.png) |
| 01:58:55 | [015855-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-after.png](015855-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-after.png) |
| 01:58:55 | [015855-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-dome.png](015855-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-away-dome.png) |
| 01:58:56 | [015856-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-after.png](015856-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-after.png) |
| 01:58:56 | [015856-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-before.png](015856-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-before.png) |
| 01:58:57 | [015857-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-low-sun.png](015857-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-low-sun.png) |
| 01:58:57 | [015857-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-dome.png](015857-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-low-sun-dome.png) |
| 01:58:57 | [015857-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-before.png](015857-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-before.png) |
| 01:58:58 | [015858-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-after.png](015858-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-after.png) |
| 01:58:58 | [015858-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-dome.png](015858-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-moon-dome.png) |
| 01:58:59 | [015859-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-moon.png](015859-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-moon.png) |
| 01:59:01 | [015901-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-before.png](015901-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-before.png) |
| 01:59:02 | [015902-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-after.png](015902-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-after.png) |
| 01:59:03 | [015903-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-dome.png](015903-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-night-dome.png) |
| 01:59:05 | [015905-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-night.png](015905-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-night.png) |
| 01:59:06 | [015906-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-before.png](015906-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-before.png) |
| 01:59:07 | [015907-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-after.png](015907-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-after.png) |
| 01:59:08 | [015908-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-dome.png](015908-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-dome.png) |
| 01:59:10 | [015910-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-noon.png](015910-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-noon.png) |
| 01:59:10 | [015910-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-before.png](015910-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-before.png) |
| 01:59:11 | [015911-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-after.png](015911-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-after.png) |
| 01:59:11 | [015911-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-dome.png](015911-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-noon-north-dome.png) |
| 01:59:12 | [015912-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-noon-north.png](015912-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-noon-north.png) |
| 01:59:13 | [015913-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-after.png](015913-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-after.png) |
| 01:59:13 | [015913-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-before.png](015913-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-before.png) |
| 01:59:14 | [015914-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-overcast.png](015914-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-overcast.png) |
| 01:59:14 | [015914-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-dome.png](015914-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-overcast-dome.png) |
| 01:59:15 | [015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-after.png](015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-after.png) |
| 01:59:15 | [015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-before.png](015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-before.png) |
| 01:59:15 | [015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-dome.png](015915-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-rain-dome.png) |
| 01:59:16 | [015916-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-rain.png](015916-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-rain.png) |
| 01:59:16 | [015916-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-before.png](015916-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-before.png) |
| 01:59:17 | [015917-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-after.png](015917-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-after.png) |
| 01:59:17 | [015917-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-dome.png](015917-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-set-dome.png) |
| 01:59:18 | [015918-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-set.png](015918-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-set.png) |
| 01:59:18 | [015918-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-after.png](015918-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-after.png) |
| 01:59:18 | [015918-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-before.png](015918-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-before.png) |
| 01:59:19 | [015919-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-dome.png](015919-2026-12-24-desktop-sky-all-sky-l1b-3-rhine-sunset-dome.png) |
| 01:59:20 | [015920-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-sunset.png](015920-2026-12-24-desktop-sky-all-sky-l1b-3-joined-rhine-sunset.png) |
| 01:59:21 | [015921-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-before.png](015921-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-before.png) |
| 01:59:22 | [015922-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-after.png](015922-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-after.png) |
| 01:59:23 | [015923-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-dome.png](015923-2026-12-24-desktop-sky-all-sky-l1b-3-teide-dusk-dome.png) |
| 01:59:24 | [015924-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-dusk.png](015924-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-dusk.png) |
| 01:59:25 | [015925-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-before.png](015925-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-before.png) |
| 01:59:26 | [015926-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-after.png](015926-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-after.png) |
| 01:59:26 | [015926-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-dome.png](015926-2026-12-24-desktop-sky-all-sky-l1b-3-teide-night-dome.png) |
| 01:59:27 | [015927-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-night.png](015927-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-night.png) |
| 01:59:28 | [015928-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-before.png](015928-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-before.png) |
| 01:59:29 | [015929-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-after.png](015929-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-after.png) |
| 01:59:30 | [015930-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-dome.png](015930-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-dome.png) |
| 01:59:31 | [015931-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-noon.png](015931-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-noon.png) |
| 01:59:32 | [015932-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-before.png](015932-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-before.png) |
| 01:59:33 | [015933-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-after.png](015933-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-after.png) |
| 01:59:34 | [015934-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-dome.png](015934-2026-12-24-desktop-sky-all-sky-l1b-3-teide-noon-down-dome.png) |
| 01:59:35 | [015935-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-noon-down.png](015935-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-noon-down.png) |
| 01:59:36 | [015936-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-before.png](015936-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-before.png) |
| 01:59:37 | [015937-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-after.png](015937-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-after.png) |
| 01:59:38 | [015938-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-dome.png](015938-2026-12-24-desktop-sky-all-sky-l1b-3-teide-sunset-dome.png) |
| 01:59:39 | [015939-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-sunset.png](015939-2026-12-24-desktop-sky-all-sky-l1b-3-joined-teide-sunset.png) |
| 02:05:25 | [020525-2026-12-24-m1-phone-memory-rides-final-ride-memory-blackforest-off-iphone.jpg](020525-2026-12-24-m1-phone-memory-rides-final-ride-memory-blackforest-off-iphone.jpg) |
| 02:05:30 | [020530-room-pick-phone-390x844-pick-without-room.png](020530-room-pick-phone-390x844-pick-without-room.png) |
| 02:05:55 | [020555-room-pick-phone-390x844-pick-with-room.png](020555-room-pick-phone-390x844-pick-with-room.png) |
| 02:06:07 | [020607-room-pick-phone-390x844-ask.png](020607-room-pick-phone-390x844-ask.png) |
| 02:06:51 | [020651-perf-tx4a-one-wood7-1920x1080-frames.png](020651-perf-tx4a-one-wood7-1920x1080-frames.png) |
| 02:07:37 | [020737-room-pick-phone-390x844-ride.png](020737-room-pick-phone-390x844-ride.png) |
| 02:09:15 | [020915-room-pick-phone-844x390-pick-without-room.png](020915-room-pick-phone-844x390-pick-without-room.png) |
| 02:09:41 | [020941-room-pick-phone-844x390-pick-with-room.png](020941-room-pick-phone-844x390-pick-with-room.png) |
| 02:09:42 | [020942-perf-tx4a-one-wood7-2560x1440-frames.png](020942-perf-tx4a-one-wood7-2560x1440-frames.png) |
| 02:09:56 | [020956-room-pick-phone-844x390-pick-with-room-next.png](020956-room-pick-phone-844x390-pick-with-room-next.png) |
| 02:10:00 | [021000-look-tx29a-1-head-bf-near-noon.jpg](021000-look-tx29a-1-head-bf-near-noon.jpg) |
| 02:10:34 | [021034-look-tx29a-1-head-bf-near-low.jpg](021034-look-tx29a-1-head-bf-near-low.jpg) |
| 02:10:35 | [021035-room-pick-desktop-pick-with-room.png](021035-room-pick-desktop-pick-with-room.png) |
| 02:11:07 | [021107-look-tx29a-1-head-bf-dark-near-noon.jpg](021107-look-tx29a-1-head-bf-dark-near-noon.jpg) |
| 02:11:12 | [021112-room-pick-desktop-pick-without-room.png](021112-room-pick-desktop-pick-without-room.png) |
| 02:11:40 | [021140-look-tx29a-1-head-li-near-noon.jpg](021140-look-tx29a-1-head-li-near-noon.jpg) |
| 02:12:11 | [021211-look-tx29a-1-head-li-near-low.jpg](021211-look-tx29a-1-head-li-near-low.jpg) |
| 02:12:30 | [021230-perf-tx4a-one-ride7-1920x1080-frames.png](021230-perf-tx4a-one-ride7-1920x1080-frames.png) |
| 02:12:38 | [021238-look-tx29a-1-head-li-near-rain.jpg](021238-look-tx29a-1-head-li-near-rain.jpg) |
| 02:12:53 | [021253-room-pick-desktop-ride-with-others.png](021253-room-pick-desktop-ride-with-others.png) |
| 02:13:04 | [021304-look-tx29a-1-head-li-near-night.jpg](021304-look-tx29a-1-head-li-near-night.jpg) |
| 02:13:33 | [021333-look-tx29a-1-head-li-chalet-near-noon.jpg](021333-look-tx29a-1-head-li-chalet-near-noon.jpg) |
| 02:13:47 | [021347-no-fence-in-fence-after-final-road-gate-hidden.jpg](021347-no-fence-in-fence-after-final-road-gate-hidden.jpg) |
| 02:14:03 | [021403-look-tx29a-1-head-ad-near-noon.jpg](021403-look-tx29a-1-head-ad-near-noon.jpg) |
| 02:14:05 | [021405-no-fence-in-fence-after-final-road-gate-shown.jpg](021405-no-fence-in-fence-after-final-road-gate-shown.jpg) |
| 02:14:13 | [021413-room-pick-phone-390x844-full-pick-without-room.png](021413-room-pick-phone-390x844-full-pick-without-room.png) |
| 02:14:16 | [021416-no-fence-in-fence-pairs-road-gate-hidden-final.jpg](021416-no-fence-in-fence-pairs-road-gate-hidden-final.jpg) |
| 02:14:16 | [021416-no-fence-in-fence-pairs-road-gate-shown-final.jpg](021416-no-fence-in-fence-pairs-road-gate-shown-final.jpg) |
| 02:14:43 | [021443-look-tx29a-1-head-tf-near-noon.jpg](021443-look-tx29a-1-head-tf-near-noon.jpg) |
| 02:14:43 | [021443-room-pick-phone-390x844-full-room-full.png](021443-room-pick-phone-390x844-full-room-full.png) |
| 02:15:12 | [021512-look-tx29a-1-head-tf-near-night.jpg](021512-look-tx29a-1-head-tf-near-night.jpg) |
| 02:15:25 | [021525-perf-tx4a-one-ride7-2560x1440-frames.png](021525-perf-tx4a-one-ride7-2560x1440-frames.png) |
| 02:15:27 | [021527-room-pick-desktop-room-full.png](021527-room-pick-desktop-room-full.png) |
| 02:15:49 | [021549-look-tx29a-1-head-rhine-near-noon.jpg](021549-look-tx29a-1-head-rhine-near-noon.jpg) |
| 02:15:57 | [021557-2026-12-24-m1-phone-memory-rides-final-ride-memory-liechtenstein-off-iphone.jpg](021557-2026-12-24-m1-phone-memory-rides-final-ride-memory-liechtenstein-off-iphone.jpg) |
| 02:16:20 | [021620-look-tx29a-1-head-bf-street-noon.jpg](021620-look-tx29a-1-head-bf-street-noon.jpg) |
| 02:16:50 | [021650-look-tx29a-1-head-bf-street-low.jpg](021650-look-tx29a-1-head-bf-street-low.jpg) |
| 02:17:17 | [021717-look-tx29a-1-head-li-street-noon.jpg](021717-look-tx29a-1-head-li-street-noon.jpg) |
| 02:17:45 | [021745-look-tx29a-1-head-li-street-low.jpg](021745-look-tx29a-1-head-li-street-low.jpg) |
| 02:18:10 | [021810-look-tx29a-1-head-li-street-rain.jpg](021810-look-tx29a-1-head-li-street-rain.jpg) |
| 02:18:14 | [021814-perf-tx4a-one-road2-1920x1080-frames.png](021814-perf-tx4a-one-road2-1920x1080-frames.png) |
| 02:18:40 | [021840-look-tx29a-1-head-li-street-night.jpg](021840-look-tx29a-1-head-li-street-night.jpg) |
| 02:19:10 | [021910-look-tx29a-1-head-li-side-noon.jpg](021910-look-tx29a-1-head-li-side-noon.jpg) |
| 02:19:40 | [021940-look-tx29a-1-head-ad-street-noon.jpg](021940-look-tx29a-1-head-ad-street-noon.jpg) |
| 02:19:58 | [021958-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-after.png](021958-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-after.png) |
| 02:19:58 | [021958-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-before.png](021958-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-before.png) |
| 02:19:59 | [021959-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-dome.png](021959-2026-12-24-desktop-sky-extra-sky-l1b-4-forest-sunset-dome.png) |
| 02:19:59 | [021959-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-forest-sunset.png](021959-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-forest-sunset.png) |
| 02:19:59 | [021959-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-before.png](021959-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-before.png) |
| 02:20:00 | [022000-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-after.png](022000-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-after.png) |
| 02:20:00 | [022000-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-dome.png](022000-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-moon-dome.png) |
| 02:20:01 | [022001-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-rhine-moon.png](022001-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-rhine-moon.png) |
| 02:20:01 | [022001-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-after.png](022001-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-after.png) |
| 02:20:01 | [022001-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-before.png](022001-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-before.png) |
| 02:20:02 | [022002-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-rhine-sunset.png](022002-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-rhine-sunset.png) |
| 02:20:02 | [022002-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-dome.png](022002-2026-12-24-desktop-sky-extra-sky-l1b-4-rhine-sunset-dome.png) |
| 02:20:02 | [022002-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-before.png](022002-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-before.png) |
| 02:20:03 | [022003-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-after.png](022003-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-after.png) |
| 02:20:03 | [022003-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-dome.png](022003-2026-12-24-desktop-sky-extra-sky-l1b-4-teide-sunset-dome.png) |
| 02:20:04 | [022004-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-teide-sunset.png](022004-2026-12-24-desktop-sky-extra-sky-l1b-4-joined-teide-sunset.png) |
| 02:20:10 | [022010-look-tx29a-1-head-tf-street-noon.jpg](022010-look-tx29a-1-head-tf-street-noon.jpg) |
| 02:20:11 | [022011-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-menu-workshop-bike.jpg](022011-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-menu-workshop-bike.jpg) |
| 02:20:22 | [022022-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-tunnel-entry.jpg](022022-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-tunnel-entry.jpg) |
| 02:20:33 | [022033-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-tunnel-inside.jpg](022033-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-tunnel-inside.jpg) |
| 02:20:40 | [022040-look-tx29a-1-head-tf-street-rain.jpg](022040-look-tx29a-1-head-tf-street-rain.jpg) |
| 02:20:41 | [022041-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-workshop-overview.jpg](022041-2026-12-24-desktop-sky-extra-sky-l1b-4-scenes-workshop-overview.jpg) |
| 02:21:04 | [022104-perf-tx4a-one-road2-2560x1440-frames.png](022104-perf-tx4a-one-road2-2560x1440-frames.png) |
| 02:21:19 | [022119-look-tx29a-1-head-rhine-street-noon.jpg](022119-look-tx29a-1-head-rhine-street-noon.jpg) |
| 02:21:48 | [022148-look-tx29a-1-head-ride-li.jpg](022148-look-tx29a-1-head-ride-li.jpg) |
| 02:22:00 | [022200-look-tx29a-1-head-ride-li.mp4](022200-look-tx29a-1-head-ride-li.mp4) |
| 02:22:10 | [022210-look-tx29a-1-diff-ad-near-noon-base.jpg](022210-look-tx29a-1-diff-ad-near-noon-base.jpg) |
| 02:22:10 | [022210-look-tx29a-1-diff-ad-near-noon-head.jpg](022210-look-tx29a-1-diff-ad-near-noon-head.jpg) |
| 02:22:10 | [022210-look-tx29a-1-diff-ad-near-noon-heat.jpg](022210-look-tx29a-1-diff-ad-near-noon-heat.jpg) |
| 02:22:10 | [022210-look-tx29a-1-diff-ad-near-noon-joined.jpg](022210-look-tx29a-1-diff-ad-near-noon-joined.jpg) |
| 02:22:13 | [022213-look-tx29a-1-diff-ad-street-noon-base.jpg](022213-look-tx29a-1-diff-ad-street-noon-base.jpg) |
| 02:22:13 | [022213-look-tx29a-1-diff-ad-street-noon-head.jpg](022213-look-tx29a-1-diff-ad-street-noon-head.jpg) |
| 02:22:13 | [022213-look-tx29a-1-diff-ad-street-noon-heat.jpg](022213-look-tx29a-1-diff-ad-street-noon-heat.jpg) |
| 02:22:13 | [022213-look-tx29a-1-diff-ad-street-noon-joined.jpg](022213-look-tx29a-1-diff-ad-street-noon-joined.jpg) |
| 02:22:16 | [022216-look-tx29a-1-diff-bf-dark-near-noon-base.jpg](022216-look-tx29a-1-diff-bf-dark-near-noon-base.jpg) |
| 02:22:16 | [022216-look-tx29a-1-diff-bf-dark-near-noon-head.jpg](022216-look-tx29a-1-diff-bf-dark-near-noon-head.jpg) |
| 02:22:16 | [022216-look-tx29a-1-diff-bf-dark-near-noon-heat.jpg](022216-look-tx29a-1-diff-bf-dark-near-noon-heat.jpg) |
| 02:22:16 | [022216-look-tx29a-1-diff-bf-dark-near-noon-joined.jpg](022216-look-tx29a-1-diff-bf-dark-near-noon-joined.jpg) |
| 02:22:19 | [022219-look-tx29a-1-diff-bf-near-low-base.jpg](022219-look-tx29a-1-diff-bf-near-low-base.jpg) |
| 02:22:19 | [022219-look-tx29a-1-diff-bf-near-low-head.jpg](022219-look-tx29a-1-diff-bf-near-low-head.jpg) |
| 02:22:19 | [022219-look-tx29a-1-diff-bf-near-low-heat.jpg](022219-look-tx29a-1-diff-bf-near-low-heat.jpg) |
| 02:22:19 | [022219-look-tx29a-1-diff-bf-near-low-joined.jpg](022219-look-tx29a-1-diff-bf-near-low-joined.jpg) |
| 02:22:22 | [022222-look-tx29a-1-diff-bf-near-noon-base.jpg](022222-look-tx29a-1-diff-bf-near-noon-base.jpg) |
| 02:22:22 | [022222-look-tx29a-1-diff-bf-near-noon-head.jpg](022222-look-tx29a-1-diff-bf-near-noon-head.jpg) |
| 02:22:22 | [022222-look-tx29a-1-diff-bf-near-noon-heat.jpg](022222-look-tx29a-1-diff-bf-near-noon-heat.jpg) |
| 02:22:22 | [022222-look-tx29a-1-diff-bf-near-noon-joined.jpg](022222-look-tx29a-1-diff-bf-near-noon-joined.jpg) |
| 02:22:25 | [022225-look-tx29a-1-diff-bf-street-low-base.jpg](022225-look-tx29a-1-diff-bf-street-low-base.jpg) |
| 02:22:25 | [022225-look-tx29a-1-diff-bf-street-low-head.jpg](022225-look-tx29a-1-diff-bf-street-low-head.jpg) |
| 02:22:25 | [022225-look-tx29a-1-diff-bf-street-low-heat.jpg](022225-look-tx29a-1-diff-bf-street-low-heat.jpg) |
| 02:22:25 | [022225-look-tx29a-1-diff-bf-street-low-joined.jpg](022225-look-tx29a-1-diff-bf-street-low-joined.jpg) |
| 02:22:28 | [022228-look-tx29a-1-diff-bf-street-noon-base.jpg](022228-look-tx29a-1-diff-bf-street-noon-base.jpg) |
| 02:22:28 | [022228-look-tx29a-1-diff-bf-street-noon-head.jpg](022228-look-tx29a-1-diff-bf-street-noon-head.jpg) |
| 02:22:28 | [022228-look-tx29a-1-diff-bf-street-noon-heat.jpg](022228-look-tx29a-1-diff-bf-street-noon-heat.jpg) |
| 02:22:28 | [022228-look-tx29a-1-diff-bf-street-noon-joined.jpg](022228-look-tx29a-1-diff-bf-street-noon-joined.jpg) |
| 02:22:31 | [022231-look-tx29a-1-diff-li-chalet-near-noon-base.jpg](022231-look-tx29a-1-diff-li-chalet-near-noon-base.jpg) |
| 02:22:31 | [022231-look-tx29a-1-diff-li-chalet-near-noon-head.jpg](022231-look-tx29a-1-diff-li-chalet-near-noon-head.jpg) |
| 02:22:31 | [022231-look-tx29a-1-diff-li-chalet-near-noon-heat.jpg](022231-look-tx29a-1-diff-li-chalet-near-noon-heat.jpg) |
| 02:22:31 | [022231-look-tx29a-1-diff-li-chalet-near-noon-joined.jpg](022231-look-tx29a-1-diff-li-chalet-near-noon-joined.jpg) |
| 02:22:34 | [022234-look-tx29a-1-diff-li-near-low-base.jpg](022234-look-tx29a-1-diff-li-near-low-base.jpg) |
| 02:22:34 | [022234-look-tx29a-1-diff-li-near-low-head.jpg](022234-look-tx29a-1-diff-li-near-low-head.jpg) |
| 02:22:34 | [022234-look-tx29a-1-diff-li-near-low-heat.jpg](022234-look-tx29a-1-diff-li-near-low-heat.jpg) |
| 02:22:34 | [022234-look-tx29a-1-diff-li-near-low-joined.jpg](022234-look-tx29a-1-diff-li-near-low-joined.jpg) |
| 02:22:37 | [022237-look-tx29a-1-diff-li-near-night-base.jpg](022237-look-tx29a-1-diff-li-near-night-base.jpg) |
| 02:22:37 | [022237-look-tx29a-1-diff-li-near-night-head.jpg](022237-look-tx29a-1-diff-li-near-night-head.jpg) |
| 02:22:37 | [022237-look-tx29a-1-diff-li-near-night-heat.jpg](022237-look-tx29a-1-diff-li-near-night-heat.jpg) |
| 02:22:38 | [022238-look-tx29a-1-diff-li-near-night-joined.jpg](022238-look-tx29a-1-diff-li-near-night-joined.jpg) |
| 02:22:41 | [022241-look-tx29a-1-diff-li-near-noon-base.jpg](022241-look-tx29a-1-diff-li-near-noon-base.jpg) |
| 02:22:41 | [022241-look-tx29a-1-diff-li-near-noon-head.jpg](022241-look-tx29a-1-diff-li-near-noon-head.jpg) |
| 02:22:41 | [022241-look-tx29a-1-diff-li-near-noon-heat.jpg](022241-look-tx29a-1-diff-li-near-noon-heat.jpg) |
| 02:22:41 | [022241-look-tx29a-1-diff-li-near-noon-joined.jpg](022241-look-tx29a-1-diff-li-near-noon-joined.jpg) |
| 02:22:43 | [022243-look-tx29a-1-diff-li-near-rain-base.jpg](022243-look-tx29a-1-diff-li-near-rain-base.jpg) |
| 02:22:43 | [022243-look-tx29a-1-diff-li-near-rain-head.jpg](022243-look-tx29a-1-diff-li-near-rain-head.jpg) |
| 02:22:43 | [022243-look-tx29a-1-diff-li-near-rain-heat.jpg](022243-look-tx29a-1-diff-li-near-rain-heat.jpg) |
| 02:22:44 | [022244-look-tx29a-1-diff-li-near-rain-joined.jpg](022244-look-tx29a-1-diff-li-near-rain-joined.jpg) |
| 02:22:46 | [022246-look-tx29a-1-diff-li-side-noon-base.jpg](022246-look-tx29a-1-diff-li-side-noon-base.jpg) |
| 02:22:46 | [022246-look-tx29a-1-diff-li-side-noon-head.jpg](022246-look-tx29a-1-diff-li-side-noon-head.jpg) |
| 02:22:46 | [022246-look-tx29a-1-diff-li-side-noon-heat.jpg](022246-look-tx29a-1-diff-li-side-noon-heat.jpg) |
| 02:22:47 | [022247-look-tx29a-1-diff-li-side-noon-joined.jpg](022247-look-tx29a-1-diff-li-side-noon-joined.jpg) |
| 02:22:50 | [022250-look-tx29a-1-diff-li-street-low-base.jpg](022250-look-tx29a-1-diff-li-street-low-base.jpg) |
| 02:22:50 | [022250-look-tx29a-1-diff-li-street-low-head.jpg](022250-look-tx29a-1-diff-li-street-low-head.jpg) |
| 02:22:50 | [022250-look-tx29a-1-diff-li-street-low-heat.jpg](022250-look-tx29a-1-diff-li-street-low-heat.jpg) |
| 02:22:50 | [022250-look-tx29a-1-diff-li-street-low-joined.jpg](022250-look-tx29a-1-diff-li-street-low-joined.jpg) |
| 02:22:53 | [022253-look-tx29a-1-diff-li-street-night-base.jpg](022253-look-tx29a-1-diff-li-street-night-base.jpg) |
| 02:22:53 | [022253-look-tx29a-1-diff-li-street-night-head.jpg](022253-look-tx29a-1-diff-li-street-night-head.jpg) |
| 02:22:53 | [022253-look-tx29a-1-diff-li-street-night-heat.jpg](022253-look-tx29a-1-diff-li-street-night-heat.jpg) |
| 02:22:53 | [022253-look-tx29a-1-diff-li-street-night-joined.jpg](022253-look-tx29a-1-diff-li-street-night-joined.jpg) |
| 02:22:56 | [022256-look-tx29a-1-diff-li-street-noon-base.jpg](022256-look-tx29a-1-diff-li-street-noon-base.jpg) |
| 02:22:56 | [022256-look-tx29a-1-diff-li-street-noon-head.jpg](022256-look-tx29a-1-diff-li-street-noon-head.jpg) |
| 02:22:56 | [022256-look-tx29a-1-diff-li-street-noon-heat.jpg](022256-look-tx29a-1-diff-li-street-noon-heat.jpg) |
| 02:22:56 | [022256-look-tx29a-1-diff-li-street-noon-joined.jpg](022256-look-tx29a-1-diff-li-street-noon-joined.jpg) |
| 02:22:59 | [022259-look-tx29a-1-diff-li-street-rain-base.jpg](022259-look-tx29a-1-diff-li-street-rain-base.jpg) |
| 02:22:59 | [022259-look-tx29a-1-diff-li-street-rain-head.jpg](022259-look-tx29a-1-diff-li-street-rain-head.jpg) |
| 02:22:59 | [022259-look-tx29a-1-diff-li-street-rain-heat.jpg](022259-look-tx29a-1-diff-li-street-rain-heat.jpg) |
| 02:22:59 | [022259-look-tx29a-1-diff-li-street-rain-joined.jpg](022259-look-tx29a-1-diff-li-street-rain-joined.jpg) |
| 02:23:02 | [022302-look-tx29a-1-diff-rhine-near-noon-base.jpg](022302-look-tx29a-1-diff-rhine-near-noon-base.jpg) |
| 02:23:02 | [022302-look-tx29a-1-diff-rhine-near-noon-head.jpg](022302-look-tx29a-1-diff-rhine-near-noon-head.jpg) |
| 02:23:02 | [022302-look-tx29a-1-diff-rhine-near-noon-heat.jpg](022302-look-tx29a-1-diff-rhine-near-noon-heat.jpg) |
| 02:23:02 | [022302-look-tx29a-1-diff-rhine-near-noon-joined.jpg](022302-look-tx29a-1-diff-rhine-near-noon-joined.jpg) |
| 02:23:05 | [022305-look-tx29a-1-diff-rhine-street-noon-base.jpg](022305-look-tx29a-1-diff-rhine-street-noon-base.jpg) |
| 02:23:05 | [022305-look-tx29a-1-diff-rhine-street-noon-head.jpg](022305-look-tx29a-1-diff-rhine-street-noon-head.jpg) |
| 02:23:05 | [022305-look-tx29a-1-diff-rhine-street-noon-heat.jpg](022305-look-tx29a-1-diff-rhine-street-noon-heat.jpg) |
| 02:23:05 | [022305-look-tx29a-1-diff-rhine-street-noon-joined.jpg](022305-look-tx29a-1-diff-rhine-street-noon-joined.jpg) |
| 02:23:08 | [022308-look-tx29a-1-diff-tf-near-night-base.jpg](022308-look-tx29a-1-diff-tf-near-night-base.jpg) |
| 02:23:08 | [022308-look-tx29a-1-diff-tf-near-night-head.jpg](022308-look-tx29a-1-diff-tf-near-night-head.jpg) |
| 02:23:08 | [022308-look-tx29a-1-diff-tf-near-night-heat.jpg](022308-look-tx29a-1-diff-tf-near-night-heat.jpg) |
| 02:23:09 | [022309-look-tx29a-1-diff-tf-near-night-joined.jpg](022309-look-tx29a-1-diff-tf-near-night-joined.jpg) |
| 02:23:11 | [022311-look-tx29a-1-diff-tf-near-noon-base.jpg](022311-look-tx29a-1-diff-tf-near-noon-base.jpg) |
| 02:23:11 | [022311-look-tx29a-1-diff-tf-near-noon-head.jpg](022311-look-tx29a-1-diff-tf-near-noon-head.jpg) |
| 02:23:11 | [022311-look-tx29a-1-diff-tf-near-noon-heat.jpg](022311-look-tx29a-1-diff-tf-near-noon-heat.jpg) |
| 02:23:11 | [022311-look-tx29a-1-diff-tf-near-noon-joined.jpg](022311-look-tx29a-1-diff-tf-near-noon-joined.jpg) |
| 02:23:15 | [022315-look-tx29a-1-diff-tf-street-noon-base.jpg](022315-look-tx29a-1-diff-tf-street-noon-base.jpg) |
| 02:23:15 | [022315-look-tx29a-1-diff-tf-street-noon-head.jpg](022315-look-tx29a-1-diff-tf-street-noon-head.jpg) |
| 02:23:15 | [022315-look-tx29a-1-diff-tf-street-noon-heat.jpg](022315-look-tx29a-1-diff-tf-street-noon-heat.jpg) |
| 02:23:15 | [022315-look-tx29a-1-diff-tf-street-noon-joined.jpg](022315-look-tx29a-1-diff-tf-street-noon-joined.jpg) |
| 02:23:18 | [022318-look-tx29a-1-diff-tf-street-rain-base.jpg](022318-look-tx29a-1-diff-tf-street-rain-base.jpg) |
| 02:23:18 | [022318-look-tx29a-1-diff-tf-street-rain-head.jpg](022318-look-tx29a-1-diff-tf-street-rain-head.jpg) |
| 02:23:18 | [022318-look-tx29a-1-diff-tf-street-rain-heat.jpg](022318-look-tx29a-1-diff-tf-street-rain-heat.jpg) |
| 02:23:18 | [022318-look-tx29a-1-diff-tf-street-rain-joined.jpg](022318-look-tx29a-1-diff-tf-street-rain-joined.jpg) |
| 02:26:09 | [022609-2026-12-24-m1-phone-memory-rides-final-ride-memory-tenerife-off-iphone.jpg](022609-2026-12-24-m1-phone-memory-rides-final-ride-memory-tenerife-off-iphone.jpg) |
| 02:30:07 | [023007-2026-12-24-desktop-sky-extra-sky-l1b-4-studio-world.jpg](023007-2026-12-24-desktop-sky-extra-sky-l1b-4-studio-world.jpg) |
| 02:30:20 | [023020-2026-12-24-desktop-sky-extra-sky-l1b-4-studio-model.jpg](023020-2026-12-24-desktop-sky-extra-sky-l1b-4-studio-model.jpg) |
| 02:30:33 | [023033-2026-12-24-desktop-sky-extra-sky-l1b-4-start.jpg](023033-2026-12-24-desktop-sky-extra-sky-l1b-4-start.jpg) |
| 02:30:36 | [023036-2026-12-24-desktop-sky-extra-sky-l1b-4-start.mp4](023036-2026-12-24-desktop-sky-extra-sky-l1b-4-start.mp4) |
| 02:32:29 | [023229-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-1-valley-frames.png](023229-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-1-valley-frames.png) |
| 02:34:16 | [023416-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-1-hills-frames.png](023416-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-1-hills-frames.png) |
| 02:36:08 | [023608-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-1-valley-frames.png](023608-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-1-valley-frames.png) |
| 02:37:28 | [023728-2026-12-23-tx4a-final-spruce.jpg](023728-2026-12-23-tx4a-final-spruce.jpg) |
| 02:37:55 | [023755-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-1-hills-frames.png](023755-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-1-hills-frames.png) |
| 02:38:02 | [023802-2026-12-23-tx4a-final-beech.jpg](023802-2026-12-23-tx4a-final-beech.jpg) |
| 02:38:05 | [023805-2026-12-24-m1-phone-memory-rides-village-before-ride-memory-blackforest-village-off-iphone.jpg](023805-2026-12-24-m1-phone-memory-rides-village-before-ride-memory-blackforest-village-off-iphone.jpg) |
| 02:38:36 | [023836-2026-12-23-tx4a-final-birch.jpg](023836-2026-12-23-tx4a-final-birch.jpg) |
| 02:39:10 | [023910-2026-12-23-tx4a-final-scots-pine.jpg](023910-2026-12-23-tx4a-final-scots-pine.jpg) |
| 02:39:33 | [023933-look-it4-warm-warm-bf-near.jpg](023933-look-it4-warm-warm-bf-near.jpg) |
| 02:39:44 | [023944-2026-12-23-tx4a-final-larch.jpg](023944-2026-12-23-tx4a-final-larch.jpg) |
| 02:39:46 | [023946-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-2-valley-frames.png](023946-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-2-valley-frames.png) |
| 02:39:46 | [023946-look-it4-warm-warm-bf-dark-near.jpg](023946-look-it4-warm-warm-bf-dark-near.jpg) |
| 02:39:58 | [023958-look-it4-warm-warm-li-near.jpg](023958-look-it4-warm-warm-li-near.jpg) |
| 02:40:10 | [024010-look-it4-warm-warm-li-chalet-near.jpg](024010-look-it4-warm-warm-li-chalet-near.jpg) |
| 02:40:18 | [024018-2026-12-23-tx4a-final-oak.jpg](024018-2026-12-23-tx4a-final-oak.jpg) |
| 02:40:21 | [024021-look-it4-warm-warm-ad-near.jpg](024021-look-it4-warm-warm-ad-near.jpg) |
| 02:40:35 | [024035-look-it4-warm-warm-tf-near.jpg](024035-look-it4-warm-warm-tf-near.jpg) |
| 02:40:51 | [024051-look-it4-warm-warm-rhine-near.jpg](024051-look-it4-warm-warm-rhine-near.jpg) |
| 02:40:53 | [024053-2026-12-23-tx4a-final-canary-pine.jpg](024053-2026-12-23-tx4a-final-canary-pine.jpg) |
| 02:41:05 | [024105-look-it4-warm-warm-bf-street.jpg](024105-look-it4-warm-warm-bf-street.jpg) |
| 02:41:18 | [024118-look-it4-warm-warm-li-street.jpg](024118-look-it4-warm-warm-li-street.jpg) |
| 02:41:27 | [024127-2026-12-23-tx4a-final-date-palm.jpg](024127-2026-12-23-tx4a-final-date-palm.jpg) |
| 02:41:30 | [024130-look-it4-warm-warm-li-side.jpg](024130-look-it4-warm-warm-li-side.jpg) |
| 02:41:32 | [024132-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-2-hills-frames.png](024132-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-before-2-hills-frames.png) |
| 02:41:42 | [024142-look-it4-warm-warm-ad-street.jpg](024142-look-it4-warm-warm-ad-street.jpg) |
| 02:41:55 | [024155-look-it4-warm-warm-tf-street.jpg](024155-look-it4-warm-warm-tf-street.jpg) |
| 02:42:02 | [024202-2026-12-23-tx4a-final-palm.jpg](024202-2026-12-23-tx4a-final-palm.jpg) |
| 02:42:10 | [024210-look-it4-warm-warm-rhine-street.jpg](024210-look-it4-warm-warm-rhine-street.jpg) |
| 02:42:36 | [024236-2026-12-23-tx4a-final-beech-wet.jpg](024236-2026-12-23-tx4a-final-beech-wet.jpg) |
| 02:42:38 | [024238-look-it4-bf-near-noon.jpg](024238-look-it4-bf-near-noon.jpg) |
| 02:43:03 | [024303-look-it4-li-near-noon.jpg](024303-look-it4-li-near-noon.jpg) |
| 02:43:10 | [024310-2026-12-23-tx4a-final-spruce-snow.jpg](024310-2026-12-23-tx4a-final-spruce-snow.jpg) |
| 02:43:22 | [024322-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-2-valley-frames.png](024322-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-2-valley-frames.png) |
| 02:43:30 | [024330-look-it4-li-street-noon.jpg](024330-look-it4-li-street-noon.jpg) |
| 02:43:44 | [024344-2026-12-23-tx4a-final-beech-limbs.jpg](024344-2026-12-23-tx4a-final-beech-limbs.jpg) |
| 02:43:54 | [024354-look-it4-li-side-noon.jpg](024354-look-it4-li-side-noon.jpg) |
| 02:44:18 | [024418-2026-12-23-tx4a-final-avenue.jpg](024418-2026-12-23-tx4a-final-avenue.jpg) |
| 02:44:18 | [024418-look-it4-tf-street-noon.jpg](024418-look-it4-tf-street-noon.jpg) |
| 02:44:52 | [024452-2026-12-23-tx4a-final-forest-road.jpg](024452-2026-12-23-tx4a-final-forest-road.jpg) |
| 02:44:52 | [024452-look-it4-rhine-street-noon.jpg](024452-look-it4-rhine-street-noon.jpg) |
| 02:45:09 | [024509-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-2-hills-frames.png](024509-2026-12-24-desktop-sky-extra-sky-l1b-4-perf-after-2-hills-frames.png) |
| 02:45:27 | [024527-2026-12-23-tx4a-final-forest-road-wet.jpg](024527-2026-12-23-tx4a-final-forest-road-wet.jpg) |
| 02:45:29 | [024529-tx29a-first-bf-near-noon.jpg](024529-tx29a-first-bf-near-noon.jpg) |
| 02:45:29 | [024529-tx29a-first-li-near-night.jpg](024529-tx29a-first-li-near-night.jpg) |
| 02:45:29 | [024529-tx29a-first-li-near-noon.jpg](024529-tx29a-first-li-near-noon.jpg) |
| 02:45:29 | [024529-tx29a-first-li-side-noon.jpg](024529-tx29a-first-li-side-noon.jpg) |
| 02:45:30 | [024530-tx29a-first-ad-near-noon.jpg](024530-tx29a-first-ad-near-noon.jpg) |
| 02:45:30 | [024530-tx29a-first-bf-dark-near-noon.jpg](024530-tx29a-first-bf-dark-near-noon.jpg) |
| 02:46:01 | [024601-2026-12-23-tx4a-final-forest-road-snow.jpg](024601-2026-12-23-tx4a-final-forest-road-snow.jpg) |
| 02:46:35 | [024635-2026-12-23-tx4a-final-road-far.jpg](024635-2026-12-23-tx4a-final-road-far.jpg) |
| 02:47:10 | [024710-2026-12-23-tx4a-final-wood-far.jpg](024710-2026-12-23-tx4a-final-wood-far.jpg) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-beech-wet.png](024711-2026-12-23-tx4a-final-older-copies-beech-wet.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-birch.png](024711-2026-12-23-tx4a-final-older-copies-birch.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-canary-pine.png](024711-2026-12-23-tx4a-final-older-copies-canary-pine.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-scots-pine.png](024711-2026-12-23-tx4a-final-older-copies-scots-pine.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-spruce-snow.png](024711-2026-12-23-tx4a-final-older-copies-spruce-snow.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-spruce.png](024711-2026-12-23-tx4a-final-older-copies-spruce.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-older-copies-wood-far.png](024711-2026-12-23-tx4a-final-older-copies-wood-far.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-avenue.png](024711-2026-12-23-tx4a-final-plain-avenue.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-beech-limbs.png](024711-2026-12-23-tx4a-final-plain-beech-limbs.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-beech-wet.png](024711-2026-12-23-tx4a-final-plain-beech-wet.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-beech.png](024711-2026-12-23-tx4a-final-plain-beech.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-birch.png](024711-2026-12-23-tx4a-final-plain-birch.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-canary-pine.png](024711-2026-12-23-tx4a-final-plain-canary-pine.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-date-palm.png](024711-2026-12-23-tx4a-final-plain-date-palm.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-forest-road-snow.png](024711-2026-12-23-tx4a-final-plain-forest-road-snow.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-forest-road-wet.png](024711-2026-12-23-tx4a-final-plain-forest-road-wet.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-forest-road.png](024711-2026-12-23-tx4a-final-plain-forest-road.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-larch.png](024711-2026-12-23-tx4a-final-plain-larch.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-oak.png](024711-2026-12-23-tx4a-final-plain-oak.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-palm.png](024711-2026-12-23-tx4a-final-plain-palm.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-road-far.png](024711-2026-12-23-tx4a-final-plain-road-far.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-scots-pine.png](024711-2026-12-23-tx4a-final-plain-scots-pine.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-spruce-snow.png](024711-2026-12-23-tx4a-final-plain-spruce-snow.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-spruce.png](024711-2026-12-23-tx4a-final-plain-spruce.png) |
| 02:47:11 | [024711-2026-12-23-tx4a-final-plain-wood-far.png](024711-2026-12-23-tx4a-final-plain-wood-far.png) |
| 02:48:11 | [024811-2026-12-23-tx4a-compare-final-beech.jpg](024811-2026-12-23-tx4a-compare-final-beech.jpg) |
| 02:48:11 | [024811-2026-12-23-tx4a-compare-final-spruce.jpg](024811-2026-12-23-tx4a-compare-final-spruce.jpg) |
| 02:48:12 | [024812-2026-12-23-tx4a-compare-final-larch.jpg](024812-2026-12-23-tx4a-compare-final-larch.jpg) |
| 02:48:12 | [024812-2026-12-23-tx4a-compare-final-oak.jpg](024812-2026-12-23-tx4a-compare-final-oak.jpg) |
| 02:48:12 | [024812-2026-12-23-tx4a-compare-final-scots-pine.jpg](024812-2026-12-23-tx4a-compare-final-scots-pine.jpg) |
| 02:48:13 | [024813-2026-12-23-tx4a-compare-final-canary-pine.jpg](024813-2026-12-23-tx4a-compare-final-canary-pine.jpg) |
| 02:48:13 | [024813-2026-12-23-tx4a-compare-final-date-palm.jpg](024813-2026-12-23-tx4a-compare-final-date-palm.jpg) |
| 02:48:13 | [024813-2026-12-23-tx4a-compare-final-palm.jpg](024813-2026-12-23-tx4a-compare-final-palm.jpg) |
| 02:48:14 | [024814-2026-12-23-tx4a-compare-final-beech-wet.jpg](024814-2026-12-23-tx4a-compare-final-beech-wet.jpg) |
| 02:48:14 | [024814-2026-12-23-tx4a-compare-final-spruce-snow.jpg](024814-2026-12-23-tx4a-compare-final-spruce-snow.jpg) |
| 02:48:15 | [024815-2026-12-23-tx4a-compare-final-avenue.jpg](024815-2026-12-23-tx4a-compare-final-avenue.jpg) |
| 02:48:15 | [024815-2026-12-23-tx4a-compare-final-beech-limbs.jpg](024815-2026-12-23-tx4a-compare-final-beech-limbs.jpg) |
| 02:48:15 | [024815-2026-12-23-tx4a-compare-final-forest-road.jpg](024815-2026-12-23-tx4a-compare-final-forest-road.jpg) |
| 02:48:16 | [024816-2026-12-23-tx4a-compare-final-forest-road-snow.jpg](024816-2026-12-23-tx4a-compare-final-forest-road-snow.jpg) |
| 02:48:16 | [024816-2026-12-23-tx4a-compare-final-forest-road-wet.jpg](024816-2026-12-23-tx4a-compare-final-forest-road-wet.jpg) |
| 02:48:16 | [024816-2026-12-23-tx4a-final-older-copies-birch-angles-differ.jpg](024816-2026-12-23-tx4a-final-older-copies-birch-angles-differ.jpg) |
| 02:48:17 | [024817-2026-12-23-tx4a-compare-final-road-far.jpg](024817-2026-12-23-tx4a-compare-final-road-far.jpg) |
| 02:55:17 | [025517-ground-plants-before-meadow.jpg](025517-ground-plants-before-meadow.jpg) |
| 02:55:36 | [025536-ground-plants-before-roadside-shrub.jpg](025536-ground-plants-before-roadside-shrub.jpg) |
| 02:55:59 | [025559-ground-plants-before-forest-ferns.jpg](025559-ground-plants-before-forest-ferns.jpg) |
| 02:56:20 | [025620-ground-plants-before-bilberry.jpg](025620-ground-plants-before-bilberry.jpg) |
| 02:56:40 | [025640-ground-plants-before-heights.jpg](025640-ground-plants-before-heights.jpg) |
| 02:57:03 | [025703-ground-plants-before-tenerife-dry.jpg](025703-ground-plants-before-tenerife-dry.jpg) |
| 02:57:26 | [025726-ground-plants-before-autumn.jpg](025726-ground-plants-before-autumn.jpg) |
| 02:57:46 | [025746-ground-plants-before-snow.jpg](025746-ground-plants-before-snow.jpg) |
| 02:58:10 | [025810-ground-plants-before-vineyard.jpg](025810-ground-plants-before-vineyard.jpg) |
| 02:58:30 | [025830-ground-plants-after-meadow.jpg](025830-ground-plants-after-meadow.jpg) |
| 02:58:50 | [025850-ground-plants-after-roadside-shrub.jpg](025850-ground-plants-after-roadside-shrub.jpg) |
| 02:59:13 | [025913-ground-plants-after-forest-ferns.jpg](025913-ground-plants-after-forest-ferns.jpg) |
| 02:59:35 | [025935-ground-plants-after-bilberry.jpg](025935-ground-plants-after-bilberry.jpg) |
| 02:59:55 | [025955-ground-plants-after-heights.jpg](025955-ground-plants-after-heights.jpg) |
| 03:00:02 | [030002-marge-OCW-open-underpasses-open-underpasses-round5-east.jpg](030002-marge-OCW-open-underpasses-open-underpasses-round5-east.jpg) |
| 03:00:18 | [030018-ground-plants-after-tenerife-dry.jpg](030018-ground-plants-after-tenerife-dry.jpg) |
| 03:00:21 | [030021-marge-OCW-open-underpasses-open-underpasses-round5-west.jpg](030021-marge-OCW-open-underpasses-open-underpasses-round5-west.jpg) |
| 03:00:39 | [030039-marge-OCW-open-underpasses-open-underpasses-round5-above.jpg](030039-marge-OCW-open-underpasses-open-underpasses-round5-above.jpg) |
| 03:00:40 | [030040-ground-plants-after-autumn.jpg](030040-ground-plants-after-autumn.jpg) |
| 03:00:58 | [030058-marge-OCW-open-underpasses-open-underpasses-round5-second.jpg](030058-marge-OCW-open-underpasses-open-underpasses-round5-second.jpg) |
| 03:01:00 | [030100-ground-plants-after-snow.jpg](030100-ground-plants-after-snow.jpg) |
| 03:01:22 | [030122-ground-plants-after-vineyard.jpg](030122-ground-plants-after-vineyard.jpg) |
| 03:01:23 | [030123-ground-plants-compare-forest-ferns.jpg](030123-ground-plants-compare-forest-ferns.jpg) |
| 03:01:23 | [030123-ground-plants-compare-meadow.jpg](030123-ground-plants-compare-meadow.jpg) |
| 03:01:23 | [030123-ground-plants-compare-roadside-shrub.jpg](030123-ground-plants-compare-roadside-shrub.jpg) |
| 03:01:24 | [030124-ground-plants-compare-autumn.jpg](030124-ground-plants-compare-autumn.jpg) |
| 03:01:24 | [030124-ground-plants-compare-bilberry.jpg](030124-ground-plants-compare-bilberry.jpg) |
| 03:01:24 | [030124-ground-plants-compare-heights.jpg](030124-ground-plants-compare-heights.jpg) |
| 03:01:24 | [030124-ground-plants-compare-snow.jpg](030124-ground-plants-compare-snow.jpg) |
| 03:01:24 | [030124-ground-plants-compare-tenerife-dry.jpg](030124-ground-plants-compare-tenerife-dry.jpg) |
| 03:01:25 | [030125-ground-plants-compare-vineyard.jpg](030125-ground-plants-compare-vineyard.jpg) |
| 03:01:44 | [030144-ground-plants-models-fern-shrubs.png](030144-ground-plants-models-fern-shrubs.png) |
| 03:01:44 | [030144-ground-plants-models-grass-stalks-daisy.png](030144-ground-plants-models-grass-stalks-daisy.png) |
| 03:03:02 | [030302-2026-12-23-tx4a-final2-birch.jpg](030302-2026-12-23-tx4a-final2-birch.jpg) |
| 03:03:04 | [030304-2026-12-23-tx4a-final2-raw-birch-plain.png](030304-2026-12-23-tx4a-final2-raw-birch-plain.png) |
| 03:03:04 | [030304-2026-12-23-tx4a-final2-raw-birch.png](030304-2026-12-23-tx4a-final2-raw-birch.png) |
| 03:03:47 | [030347-2026-12-23-tx4a-compare-final-birch.jpg](030347-2026-12-23-tx4a-compare-final-birch.jpg) |
| 03:29:58 | [032958-look-tx29a-3-base-bf-near-noon.jpg](032958-look-tx29a-3-base-bf-near-noon.jpg) |
| 03:30:23 | [033023-look-tx29a-3-base-bf-near-low.jpg](033023-look-tx29a-3-base-bf-near-low.jpg) |
| 03:30:47 | [033047-look-tx29a-3-base-bf-dark-near-noon.jpg](033047-look-tx29a-3-base-bf-dark-near-noon.jpg) |
| 03:31:11 | [033111-look-tx29a-3-base-li-near-noon.jpg](033111-look-tx29a-3-base-li-near-noon.jpg) |
| 03:31:34 | [033134-look-tx29a-3-base-li-near-low.jpg](033134-look-tx29a-3-base-li-near-low.jpg) |
| 03:31:57 | [033157-look-tx29a-3-base-li-near-rain.jpg](033157-look-tx29a-3-base-li-near-rain.jpg) |
| 03:32:21 | [033221-look-tx29a-3-base-li-near-night.jpg](033221-look-tx29a-3-base-li-near-night.jpg) |
| 03:32:44 | [033244-look-tx29a-3-base-li-chalet-near-noon.jpg](033244-look-tx29a-3-base-li-chalet-near-noon.jpg) |
| 03:33:07 | [033307-look-tx29a-3-base-ad-near-noon.jpg](033307-look-tx29a-3-base-ad-near-noon.jpg) |
| 03:33:30 | [033330-look-tx29a-3-base-tf-near-noon.jpg](033330-look-tx29a-3-base-tf-near-noon.jpg) |
| 03:33:54 | [033354-look-tx29a-3-base-tf-near-night.jpg](033354-look-tx29a-3-base-tf-near-night.jpg) |
| 03:34:21 | [033421-look-tx29a-3-base-rhine-near-noon.jpg](033421-look-tx29a-3-base-rhine-near-noon.jpg) |
| 03:34:46 | [033446-look-tx29a-3-base-bf-street-noon.jpg](033446-look-tx29a-3-base-bf-street-noon.jpg) |
| 03:35:10 | [033510-look-tx29a-3-base-bf-street-low.jpg](033510-look-tx29a-3-base-bf-street-low.jpg) |
| 03:35:34 | [033534-look-tx29a-3-base-li-street-noon.jpg](033534-look-tx29a-3-base-li-street-noon.jpg) |
| 03:35:57 | [033557-look-tx29a-3-base-li-street-low.jpg](033557-look-tx29a-3-base-li-street-low.jpg) |
| 03:36:21 | [033621-look-tx29a-3-base-li-street-rain.jpg](033621-look-tx29a-3-base-li-street-rain.jpg) |
| 03:36:44 | [033644-look-tx29a-3-base-li-street-night.jpg](033644-look-tx29a-3-base-li-street-night.jpg) |
| 03:37:07 | [033707-look-tx29a-3-base-li-side-noon.jpg](033707-look-tx29a-3-base-li-side-noon.jpg) |
| 03:37:30 | [033730-look-tx29a-3-base-ad-street-noon.jpg](033730-look-tx29a-3-base-ad-street-noon.jpg) |
| 03:37:54 | [033754-look-tx29a-3-base-tf-street-noon.jpg](033754-look-tx29a-3-base-tf-street-noon.jpg) |
| 03:38:19 | [033819-look-tx29a-3-base-tf-street-rain.jpg](033819-look-tx29a-3-base-tf-street-rain.jpg) |
| 03:38:47 | [033847-look-tx29a-3-base-rhine-street-noon.jpg](033847-look-tx29a-3-base-rhine-street-noon.jpg) |
| 03:39:14 | [033914-look-tx29a-3-base-ride-li.jpg](033914-look-tx29a-3-base-ride-li.jpg) |
| 03:39:32 | [033932-look-tx29a-3-base-ride-li.mp4](033932-look-tx29a-3-base-ride-li.mp4) |
| 03:43:52 | [034352-sky-light-final-village-noon-after.png](034352-sky-light-final-village-noon-after.png) |
| 03:43:53 | [034353-sky-light-final-village-noon-before.png](034353-sky-light-final-village-noon-before.png) |
| 03:43:53 | [034353-sky-light-final-village-rain-after.png](034353-sky-light-final-village-rain-after.png) |
| 03:43:54 | [034354-sky-light-final-village-rain-before.png](034354-sky-light-final-village-rain-before.png) |
| 03:43:55 | [034355-sky-light-final-village-snow-after.png](034355-sky-light-final-village-snow-after.png) |
| 03:43:56 | [034356-sky-light-final-village-snow-before.png](034356-sky-light-final-village-snow-before.png) |
| 03:44:55 | [034455-sky-light-final-forest-road-new-moon-after.png](034455-sky-light-final-forest-road-new-moon-after.png) |
| 03:44:55 | [034455-sky-light-final-forest-road-new-moon-before.png](034455-sky-light-final-forest-road-new-moon-before.png) |
| 03:44:56 | [034456-sky-light-final-forest-road-noon-after.png](034456-sky-light-final-forest-road-noon-after.png) |
| 03:44:57 | [034457-sky-light-final-forest-road-noon-before.png](034457-sky-light-final-forest-road-noon-before.png) |
| 03:44:57 | [034457-sky-light-final-forest-road-overcast-after.png](034457-sky-light-final-forest-road-overcast-after.png) |
| 03:44:58 | [034458-sky-light-final-forest-road-overcast-before.png](034458-sky-light-final-forest-road-overcast-before.png) |
| 03:50:15 | [035015-ground-plants-b-before-roadside-shrub.jpg](035015-ground-plants-b-before-roadside-shrub.jpg) |
| 03:50:36 | [035036-ground-plants-b-before-forest-ferns.jpg](035036-ground-plants-b-before-forest-ferns.jpg) |
| 03:50:56 | [035056-ground-plants-b-before-bilberry.jpg](035056-ground-plants-b-before-bilberry.jpg) |
| 03:51:15 | [035115-ground-plants-b-before-meadow-flowers.jpg](035115-ground-plants-b-before-meadow-flowers.jpg) |
| 03:51:34 | [035134-ground-plants-b-before-heights.jpg](035134-ground-plants-b-before-heights.jpg) |
| 03:51:56 | [035156-ground-plants-b-before-autumn.jpg](035156-ground-plants-b-before-autumn.jpg) |
| 03:52:16 | [035216-ground-plants-b-before-snow.jpg](035216-ground-plants-b-before-snow.jpg) |
| 03:52:36 | [035236-ground-plants-b-after-roadside-shrub.jpg](035236-ground-plants-b-after-roadside-shrub.jpg) |
| 03:52:58 | [035258-ground-plants-b-after-forest-ferns.jpg](035258-ground-plants-b-after-forest-ferns.jpg) |
| 03:53:14 | [035314-look-tx29a-3-head-bf-near-noon.jpg](035314-look-tx29a-3-head-bf-near-noon.jpg) |
| 03:53:17 | [035317-ground-plants-b-after-bilberry.jpg](035317-ground-plants-b-after-bilberry.jpg) |
| 03:53:36 | [035336-ground-plants-b-after-meadow-flowers.jpg](035336-ground-plants-b-after-meadow-flowers.jpg) |
| 03:53:39 | [035339-look-tx29a-3-head-bf-near-low.jpg](035339-look-tx29a-3-head-bf-near-low.jpg) |
| 03:53:56 | [035356-ground-plants-b-after-heights.jpg](035356-ground-plants-b-after-heights.jpg) |
| 03:54:03 | [035403-look-tx29a-3-head-bf-dark-near-noon.jpg](035403-look-tx29a-3-head-bf-dark-near-noon.jpg) |
| 03:54:17 | [035417-ground-plants-b-after-autumn.jpg](035417-ground-plants-b-after-autumn.jpg) |
| 03:54:27 | [035427-look-tx29a-3-head-li-near-noon.jpg](035427-look-tx29a-3-head-li-near-noon.jpg) |
| 03:54:37 | [035437-ground-plants-b-after-snow.jpg](035437-ground-plants-b-after-snow.jpg) |
| 03:54:38 | [035438-ground-plants-b-compare-forest-ferns.jpg](035438-ground-plants-b-compare-forest-ferns.jpg) |
| 03:54:38 | [035438-ground-plants-b-models-fern-shrubs.png](035438-ground-plants-b-models-fern-shrubs.png) |
| 03:54:39 | [035439-ground-plants-b-compare-bilberry.jpg](035439-ground-plants-b-compare-bilberry.jpg) |
| 03:54:39 | [035439-ground-plants-b-compare-heights.jpg](035439-ground-plants-b-compare-heights.jpg) |
| 03:54:39 | [035439-ground-plants-b-compare-meadow-flowers.jpg](035439-ground-plants-b-compare-meadow-flowers.jpg) |
| 03:54:39 | [035439-ground-plants-b-compare-roadside-shrub.jpg](035439-ground-plants-b-compare-roadside-shrub.jpg) |
| 03:54:40 | [035440-ground-plants-b-compare-autumn.jpg](035440-ground-plants-b-compare-autumn.jpg) |
| 03:54:40 | [035440-ground-plants-b-compare-snow.jpg](035440-ground-plants-b-compare-snow.jpg) |
| 03:54:50 | [035450-look-tx29a-3-head-li-near-low.jpg](035450-look-tx29a-3-head-li-near-low.jpg) |
| 03:55:13 | [035513-look-tx29a-3-head-li-near-rain.jpg](035513-look-tx29a-3-head-li-near-rain.jpg) |
| 03:55:37 | [035537-look-tx29a-3-head-li-near-night.jpg](035537-look-tx29a-3-head-li-near-night.jpg) |
| 03:56:00 | [035600-look-tx29a-3-head-li-chalet-near-noon.jpg](035600-look-tx29a-3-head-li-chalet-near-noon.jpg) |
| 03:56:23 | [035623-look-tx29a-3-head-ad-near-noon.jpg](035623-look-tx29a-3-head-ad-near-noon.jpg) |
| 03:56:47 | [035647-look-tx29a-3-head-tf-near-noon.jpg](035647-look-tx29a-3-head-tf-near-noon.jpg) |
| 03:57:10 | [035710-look-tx29a-3-head-tf-near-night.jpg](035710-look-tx29a-3-head-tf-near-night.jpg) |
| 03:57:41 | [035741-look-tx29a-3-head-rhine-near-noon.jpg](035741-look-tx29a-3-head-rhine-near-noon.jpg) |
| 03:58:07 | [035807-look-tx29a-3-head-bf-street-noon.jpg](035807-look-tx29a-3-head-bf-street-noon.jpg) |
| 03:58:33 | [035833-look-tx29a-3-head-bf-street-low.jpg](035833-look-tx29a-3-head-bf-street-low.jpg) |
| 03:58:58 | [035858-look-tx29a-3-head-li-street-noon.jpg](035858-look-tx29a-3-head-li-street-noon.jpg) |
| 03:59:25 | [035925-look-tx29a-3-head-li-street-low.jpg](035925-look-tx29a-3-head-li-street-low.jpg) |
| 03:59:51 | [035951-look-tx29a-3-head-li-street-rain.jpg](035951-look-tx29a-3-head-li-street-rain.jpg) |
| 04:00:18 | [040018-look-tx29a-3-head-li-street-night.jpg](040018-look-tx29a-3-head-li-street-night.jpg) |
| 04:00:45 | [040045-look-tx29a-3-head-li-side-noon.jpg](040045-look-tx29a-3-head-li-side-noon.jpg) |
| 04:01:12 | [040112-look-tx29a-3-head-ad-street-noon.jpg](040112-look-tx29a-3-head-ad-street-noon.jpg) |
| 04:01:40 | [040140-look-tx29a-3-head-tf-street-noon.jpg](040140-look-tx29a-3-head-tf-street-noon.jpg) |
| 04:02:06 | [040206-look-tx29a-3-head-tf-street-rain.jpg](040206-look-tx29a-3-head-tf-street-rain.jpg) |
| 04:02:41 | [040241-look-tx29a-3-head-rhine-street-noon.jpg](040241-look-tx29a-3-head-rhine-street-noon.jpg) |
| 04:03:11 | [040311-look-tx29a-3-head-ride-li.jpg](040311-look-tx29a-3-head-ride-li.jpg) |
| 04:03:29 | [040329-look-tx29a-3-head-ride-li.mp4](040329-look-tx29a-3-head-ride-li.mp4) |
| 04:03:39 | [040339-look-tx29a-3-diff-ad-near-noon-base.jpg](040339-look-tx29a-3-diff-ad-near-noon-base.jpg) |
| 04:03:39 | [040339-look-tx29a-3-diff-ad-near-noon-head.jpg](040339-look-tx29a-3-diff-ad-near-noon-head.jpg) |
| 04:03:40 | [040340-look-tx29a-3-diff-ad-near-noon-heat.jpg](040340-look-tx29a-3-diff-ad-near-noon-heat.jpg) |
| 04:03:40 | [040340-look-tx29a-3-diff-ad-near-noon-joined.jpg](040340-look-tx29a-3-diff-ad-near-noon-joined.jpg) |
| 04:03:42 | [040342-look-tx29a-3-diff-ad-street-noon-base.jpg](040342-look-tx29a-3-diff-ad-street-noon-base.jpg) |
| 04:03:42 | [040342-look-tx29a-3-diff-ad-street-noon-head.jpg](040342-look-tx29a-3-diff-ad-street-noon-head.jpg) |
| 04:03:42 | [040342-look-tx29a-3-diff-ad-street-noon-heat.jpg](040342-look-tx29a-3-diff-ad-street-noon-heat.jpg) |
| 04:03:42 | [040342-look-tx29a-3-diff-ad-street-noon-joined.jpg](040342-look-tx29a-3-diff-ad-street-noon-joined.jpg) |
| 04:03:44 | [040344-look-tx29a-3-diff-bf-dark-near-noon-base.jpg](040344-look-tx29a-3-diff-bf-dark-near-noon-base.jpg) |
| 04:03:44 | [040344-look-tx29a-3-diff-bf-dark-near-noon-head.jpg](040344-look-tx29a-3-diff-bf-dark-near-noon-head.jpg) |
| 04:03:44 | [040344-look-tx29a-3-diff-bf-dark-near-noon-heat.jpg](040344-look-tx29a-3-diff-bf-dark-near-noon-heat.jpg) |
| 04:03:44 | [040344-look-tx29a-3-diff-bf-dark-near-noon-joined.jpg](040344-look-tx29a-3-diff-bf-dark-near-noon-joined.jpg) |
| 04:03:47 | [040347-look-tx29a-3-diff-bf-near-low-base.jpg](040347-look-tx29a-3-diff-bf-near-low-base.jpg) |
| 04:03:47 | [040347-look-tx29a-3-diff-bf-near-low-head.jpg](040347-look-tx29a-3-diff-bf-near-low-head.jpg) |
| 04:03:47 | [040347-look-tx29a-3-diff-bf-near-low-heat.jpg](040347-look-tx29a-3-diff-bf-near-low-heat.jpg) |
| 04:03:47 | [040347-look-tx29a-3-diff-bf-near-low-joined.jpg](040347-look-tx29a-3-diff-bf-near-low-joined.jpg) |
| 04:03:49 | [040349-look-tx29a-3-diff-bf-near-noon-base.jpg](040349-look-tx29a-3-diff-bf-near-noon-base.jpg) |
| 04:03:49 | [040349-look-tx29a-3-diff-bf-near-noon-head.jpg](040349-look-tx29a-3-diff-bf-near-noon-head.jpg) |
| 04:03:49 | [040349-look-tx29a-3-diff-bf-near-noon-heat.jpg](040349-look-tx29a-3-diff-bf-near-noon-heat.jpg) |
| 04:03:49 | [040349-look-tx29a-3-diff-bf-near-noon-joined.jpg](040349-look-tx29a-3-diff-bf-near-noon-joined.jpg) |
| 04:03:52 | [040352-look-tx29a-3-diff-bf-street-low-base.jpg](040352-look-tx29a-3-diff-bf-street-low-base.jpg) |
| 04:03:52 | [040352-look-tx29a-3-diff-bf-street-low-head.jpg](040352-look-tx29a-3-diff-bf-street-low-head.jpg) |
| 04:03:52 | [040352-look-tx29a-3-diff-bf-street-low-heat.jpg](040352-look-tx29a-3-diff-bf-street-low-heat.jpg) |
| 04:03:53 | [040353-look-tx29a-3-diff-bf-street-low-joined.jpg](040353-look-tx29a-3-diff-bf-street-low-joined.jpg) |
| 04:03:55 | [040355-look-tx29a-3-diff-bf-street-noon-base.jpg](040355-look-tx29a-3-diff-bf-street-noon-base.jpg) |
| 04:03:55 | [040355-look-tx29a-3-diff-bf-street-noon-head.jpg](040355-look-tx29a-3-diff-bf-street-noon-head.jpg) |
| 04:03:55 | [040355-look-tx29a-3-diff-bf-street-noon-heat.jpg](040355-look-tx29a-3-diff-bf-street-noon-heat.jpg) |
| 04:03:55 | [040355-look-tx29a-3-diff-bf-street-noon-joined.jpg](040355-look-tx29a-3-diff-bf-street-noon-joined.jpg) |
| 04:03:58 | [040358-look-tx29a-3-diff-li-chalet-near-noon-base.jpg](040358-look-tx29a-3-diff-li-chalet-near-noon-base.jpg) |
| 04:03:58 | [040358-look-tx29a-3-diff-li-chalet-near-noon-head.jpg](040358-look-tx29a-3-diff-li-chalet-near-noon-head.jpg) |
| 04:03:58 | [040358-look-tx29a-3-diff-li-chalet-near-noon-heat.jpg](040358-look-tx29a-3-diff-li-chalet-near-noon-heat.jpg) |
| 04:03:58 | [040358-look-tx29a-3-diff-li-chalet-near-noon-joined.jpg](040358-look-tx29a-3-diff-li-chalet-near-noon-joined.jpg) |
| 04:04:01 | [040401-look-tx29a-3-diff-li-near-low-base.jpg](040401-look-tx29a-3-diff-li-near-low-base.jpg) |
| 04:04:01 | [040401-look-tx29a-3-diff-li-near-low-head.jpg](040401-look-tx29a-3-diff-li-near-low-head.jpg) |
| 04:04:01 | [040401-look-tx29a-3-diff-li-near-low-heat.jpg](040401-look-tx29a-3-diff-li-near-low-heat.jpg) |
| 04:04:01 | [040401-look-tx29a-3-diff-li-near-low-joined.jpg](040401-look-tx29a-3-diff-li-near-low-joined.jpg) |
| 04:04:04 | [040404-look-tx29a-3-diff-li-near-night-base.jpg](040404-look-tx29a-3-diff-li-near-night-base.jpg) |
| 04:04:04 | [040404-look-tx29a-3-diff-li-near-night-head.jpg](040404-look-tx29a-3-diff-li-near-night-head.jpg) |
| 04:04:04 | [040404-look-tx29a-3-diff-li-near-night-heat.jpg](040404-look-tx29a-3-diff-li-near-night-heat.jpg) |
| 04:04:05 | [040405-look-tx29a-3-diff-li-near-night-joined.jpg](040405-look-tx29a-3-diff-li-near-night-joined.jpg) |
| 04:04:07 | [040407-look-tx29a-3-diff-li-near-noon-base.jpg](040407-look-tx29a-3-diff-li-near-noon-base.jpg) |
| 04:04:08 | [040408-look-tx29a-3-diff-li-near-noon-head.jpg](040408-look-tx29a-3-diff-li-near-noon-head.jpg) |
| 04:04:08 | [040408-look-tx29a-3-diff-li-near-noon-heat.jpg](040408-look-tx29a-3-diff-li-near-noon-heat.jpg) |
| 04:04:08 | [040408-look-tx29a-3-diff-li-near-noon-joined.jpg](040408-look-tx29a-3-diff-li-near-noon-joined.jpg) |
| 04:04:10 | [040410-look-tx29a-3-diff-li-near-rain-base.jpg](040410-look-tx29a-3-diff-li-near-rain-base.jpg) |
| 04:04:10 | [040410-look-tx29a-3-diff-li-near-rain-head.jpg](040410-look-tx29a-3-diff-li-near-rain-head.jpg) |
| 04:04:10 | [040410-look-tx29a-3-diff-li-near-rain-heat.jpg](040410-look-tx29a-3-diff-li-near-rain-heat.jpg) |
| 04:04:11 | [040411-look-tx29a-3-diff-li-near-rain-joined.jpg](040411-look-tx29a-3-diff-li-near-rain-joined.jpg) |
| 04:04:13 | [040413-look-tx29a-3-diff-li-side-noon-base.jpg](040413-look-tx29a-3-diff-li-side-noon-base.jpg) |
| 04:04:13 | [040413-look-tx29a-3-diff-li-side-noon-head.jpg](040413-look-tx29a-3-diff-li-side-noon-head.jpg) |
| 04:04:13 | [040413-look-tx29a-3-diff-li-side-noon-heat.jpg](040413-look-tx29a-3-diff-li-side-noon-heat.jpg) |
| 04:04:14 | [040414-look-tx29a-3-diff-li-side-noon-joined.jpg](040414-look-tx29a-3-diff-li-side-noon-joined.jpg) |
| 04:04:16 | [040416-look-tx29a-3-diff-li-street-low-base.jpg](040416-look-tx29a-3-diff-li-street-low-base.jpg) |
| 04:04:16 | [040416-look-tx29a-3-diff-li-street-low-head.jpg](040416-look-tx29a-3-diff-li-street-low-head.jpg) |
| 04:04:16 | [040416-look-tx29a-3-diff-li-street-low-heat.jpg](040416-look-tx29a-3-diff-li-street-low-heat.jpg) |
| 04:04:17 | [040417-look-tx29a-3-diff-li-street-low-joined.jpg](040417-look-tx29a-3-diff-li-street-low-joined.jpg) |
| 04:04:19 | [040419-look-tx29a-3-diff-li-street-night-base.jpg](040419-look-tx29a-3-diff-li-street-night-base.jpg) |
| 04:04:19 | [040419-look-tx29a-3-diff-li-street-night-head.jpg](040419-look-tx29a-3-diff-li-street-night-head.jpg) |
| 04:04:19 | [040419-look-tx29a-3-diff-li-street-night-heat.jpg](040419-look-tx29a-3-diff-li-street-night-heat.jpg) |
| 04:04:20 | [040420-look-tx29a-3-diff-li-street-night-joined.jpg](040420-look-tx29a-3-diff-li-street-night-joined.jpg) |
| 04:04:22 | [040422-look-tx29a-3-diff-li-street-noon-base.jpg](040422-look-tx29a-3-diff-li-street-noon-base.jpg) |
| 04:04:22 | [040422-look-tx29a-3-diff-li-street-noon-head.jpg](040422-look-tx29a-3-diff-li-street-noon-head.jpg) |
| 04:04:22 | [040422-look-tx29a-3-diff-li-street-noon-heat.jpg](040422-look-tx29a-3-diff-li-street-noon-heat.jpg) |
| 04:04:23 | [040423-look-tx29a-3-diff-li-street-noon-joined.jpg](040423-look-tx29a-3-diff-li-street-noon-joined.jpg) |
| 04:04:25 | [040425-look-tx29a-3-diff-li-street-rain-base.jpg](040425-look-tx29a-3-diff-li-street-rain-base.jpg) |
| 04:04:25 | [040425-look-tx29a-3-diff-li-street-rain-head.jpg](040425-look-tx29a-3-diff-li-street-rain-head.jpg) |
| 04:04:25 | [040425-look-tx29a-3-diff-li-street-rain-heat.jpg](040425-look-tx29a-3-diff-li-street-rain-heat.jpg) |
| 04:04:25 | [040425-look-tx29a-3-diff-li-street-rain-joined.jpg](040425-look-tx29a-3-diff-li-street-rain-joined.jpg) |
| 04:04:27 | [040427-look-tx29a-3-diff-rhine-near-noon-base.jpg](040427-look-tx29a-3-diff-rhine-near-noon-base.jpg) |
| 04:04:27 | [040427-look-tx29a-3-diff-rhine-near-noon-head.jpg](040427-look-tx29a-3-diff-rhine-near-noon-head.jpg) |
| 04:04:27 | [040427-look-tx29a-3-diff-rhine-near-noon-heat.jpg](040427-look-tx29a-3-diff-rhine-near-noon-heat.jpg) |
| 04:04:27 | [040427-look-tx29a-3-diff-rhine-near-noon-joined.jpg](040427-look-tx29a-3-diff-rhine-near-noon-joined.jpg) |
| 04:04:30 | [040430-look-tx29a-3-diff-rhine-street-noon-base.jpg](040430-look-tx29a-3-diff-rhine-street-noon-base.jpg) |
| 04:04:30 | [040430-look-tx29a-3-diff-rhine-street-noon-head.jpg](040430-look-tx29a-3-diff-rhine-street-noon-head.jpg) |
| 04:04:30 | [040430-look-tx29a-3-diff-rhine-street-noon-heat.jpg](040430-look-tx29a-3-diff-rhine-street-noon-heat.jpg) |
| 04:04:30 | [040430-look-tx29a-3-diff-rhine-street-noon-joined.jpg](040430-look-tx29a-3-diff-rhine-street-noon-joined.jpg) |
| 04:04:32 | [040432-look-tx29a-3-diff-tf-near-night-base.jpg](040432-look-tx29a-3-diff-tf-near-night-base.jpg) |
| 04:04:32 | [040432-look-tx29a-3-diff-tf-near-night-head.jpg](040432-look-tx29a-3-diff-tf-near-night-head.jpg) |
| 04:04:32 | [040432-look-tx29a-3-diff-tf-near-night-heat.jpg](040432-look-tx29a-3-diff-tf-near-night-heat.jpg) |
| 04:04:32 | [040432-look-tx29a-3-diff-tf-near-night-joined.jpg](040432-look-tx29a-3-diff-tf-near-night-joined.jpg) |
| 04:04:34 | [040434-look-tx29a-3-diff-tf-near-noon-base.jpg](040434-look-tx29a-3-diff-tf-near-noon-base.jpg) |
| 04:04:34 | [040434-look-tx29a-3-diff-tf-near-noon-head.jpg](040434-look-tx29a-3-diff-tf-near-noon-head.jpg) |
| 04:04:34 | [040434-look-tx29a-3-diff-tf-near-noon-heat.jpg](040434-look-tx29a-3-diff-tf-near-noon-heat.jpg) |
| 04:04:35 | [040435-look-tx29a-3-diff-tf-near-noon-joined.jpg](040435-look-tx29a-3-diff-tf-near-noon-joined.jpg) |
| 04:04:37 | [040437-look-tx29a-3-diff-tf-street-noon-base.jpg](040437-look-tx29a-3-diff-tf-street-noon-base.jpg) |
| 04:04:37 | [040437-look-tx29a-3-diff-tf-street-noon-head.jpg](040437-look-tx29a-3-diff-tf-street-noon-head.jpg) |
| 04:04:37 | [040437-look-tx29a-3-diff-tf-street-noon-heat.jpg](040437-look-tx29a-3-diff-tf-street-noon-heat.jpg) |
| 04:04:37 | [040437-look-tx29a-3-diff-tf-street-noon-joined.jpg](040437-look-tx29a-3-diff-tf-street-noon-joined.jpg) |
| 04:04:39 | [040439-look-tx29a-3-diff-tf-street-rain-base.jpg](040439-look-tx29a-3-diff-tf-street-rain-base.jpg) |
| 04:04:39 | [040439-look-tx29a-3-diff-tf-street-rain-head.jpg](040439-look-tx29a-3-diff-tf-street-rain-head.jpg) |
| 04:04:39 | [040439-look-tx29a-3-diff-tf-street-rain-heat.jpg](040439-look-tx29a-3-diff-tf-street-rain-heat.jpg) |
| 04:04:39 | [040439-look-tx29a-3-diff-tf-street-rain-joined.jpg](040439-look-tx29a-3-diff-tf-street-rain-joined.jpg) |
| 04:08:48 | [040848-perf-tx29a-1-c460b5d8c4bb-facade-frames.png](040848-perf-tx29a-1-c460b5d8c4bb-facade-frames.png) |
| 04:11:09 | [041109-perf-tx29a-1-c460b5d8c4bb-town-frames.png](041109-perf-tx29a-1-c460b5d8c4bb-town-frames.png) |
| 04:13:50 | [041350-perf-tx29a-1-c460b5d8c4bb-lane-frames.png](041350-perf-tx29a-1-c460b5d8c4bb-lane-frames.png) |
| 04:16:12 | [041612-perf-tx29a-1-10f8d187e33f-facade-frames.png](041612-perf-tx29a-1-10f8d187e33f-facade-frames.png) |
| 04:18:33 | [041833-perf-tx29a-1-10f8d187e33f-town-frames.png](041833-perf-tx29a-1-10f8d187e33f-town-frames.png) |
| 04:21:01 | [042101-perf-tx29a-1-10f8d187e33f-lane-frames.png](042101-perf-tx29a-1-10f8d187e33f-lane-frames.png) |
| 04:23:22 | [042322-perf-tx29a-2-c460b5d8c4bb-facade-frames.png](042322-perf-tx29a-2-c460b5d8c4bb-facade-frames.png) |
| 04:25:42 | [042542-perf-tx29a-2-c460b5d8c4bb-town-frames.png](042542-perf-tx29a-2-c460b5d8c4bb-town-frames.png) |
| 04:28:07 | [042807-perf-tx29a-2-c460b5d8c4bb-lane-frames.png](042807-perf-tx29a-2-c460b5d8c4bb-lane-frames.png) |
| 04:30:26 | [043026-perf-tx29a-2-10f8d187e33f-facade-frames.png](043026-perf-tx29a-2-10f8d187e33f-facade-frames.png) |
| 04:32:45 | [043245-perf-tx29a-2-10f8d187e33f-town-frames.png](043245-perf-tx29a-2-10f8d187e33f-town-frames.png) |
| 04:35:12 | [043512-perf-tx29a-2-10f8d187e33f-lane-frames.png](043512-perf-tx29a-2-10f8d187e33f-lane-frames.png) |
| 04:36:11 | [043611-ground-plants-c-before-roadside-shrub.jpg](043611-ground-plants-c-before-roadside-shrub.jpg) |
| 04:36:32 | [043632-ground-plants-c-before-forest-ferns.jpg](043632-ground-plants-c-before-forest-ferns.jpg) |
| 04:36:52 | [043652-ground-plants-c-before-bilberry.jpg](043652-ground-plants-c-before-bilberry.jpg) |
| 04:37:11 | [043711-ground-plants-c-before-meadow-flowers.jpg](043711-ground-plants-c-before-meadow-flowers.jpg) |
| 04:37:30 | [043730-perf-tx29a-3-c460b5d8c4bb-facade-frames.png](043730-perf-tx29a-3-c460b5d8c4bb-facade-frames.png) |
| 04:37:31 | [043731-ground-plants-c-before-heights.jpg](043731-ground-plants-c-before-heights.jpg) |
| 04:37:52 | [043752-ground-plants-c-before-autumn.jpg](043752-ground-plants-c-before-autumn.jpg) |
| 04:38:11 | [043811-ground-plants-c-before-snow.jpg](043811-ground-plants-c-before-snow.jpg) |
| 04:38:31 | [043831-ground-plants-c-after-roadside-shrub.jpg](043831-ground-plants-c-after-roadside-shrub.jpg) |
| 04:38:52 | [043852-ground-plants-c-after-forest-ferns.jpg](043852-ground-plants-c-after-forest-ferns.jpg) |
| 04:39:12 | [043912-ground-plants-c-after-bilberry.jpg](043912-ground-plants-c-after-bilberry.jpg) |
| 04:39:31 | [043931-ground-plants-c-after-meadow-flowers.jpg](043931-ground-plants-c-after-meadow-flowers.jpg) |
| 04:39:49 | [043949-perf-tx29a-3-c460b5d8c4bb-town-frames.png](043949-perf-tx29a-3-c460b5d8c4bb-town-frames.png) |
| 04:39:51 | [043951-ground-plants-c-after-heights.jpg](043951-ground-plants-c-after-heights.jpg) |
| 04:40:12 | [044012-ground-plants-c-after-autumn.jpg](044012-ground-plants-c-after-autumn.jpg) |
| 04:40:31 | [044031-ground-plants-c-after-snow.jpg](044031-ground-plants-c-after-snow.jpg) |
| 04:40:32 | [044032-ground-plants-c-models-fern-shrubs.png](044032-ground-plants-c-models-fern-shrubs.png) |
| 04:40:33 | [044033-ground-plants-c-compare-bilberry.jpg](044033-ground-plants-c-compare-bilberry.jpg) |
| 04:40:33 | [044033-ground-plants-c-compare-forest-ferns.jpg](044033-ground-plants-c-compare-forest-ferns.jpg) |
| 04:40:33 | [044033-ground-plants-c-compare-heights.jpg](044033-ground-plants-c-compare-heights.jpg) |
| 04:40:33 | [044033-ground-plants-c-compare-meadow-flowers.jpg](044033-ground-plants-c-compare-meadow-flowers.jpg) |
| 04:40:33 | [044033-ground-plants-c-compare-roadside-shrub.jpg](044033-ground-plants-c-compare-roadside-shrub.jpg) |
| 04:40:34 | [044034-ground-plants-c-compare-autumn.jpg](044034-ground-plants-c-compare-autumn.jpg) |
| 04:40:34 | [044034-ground-plants-c-compare-snow.jpg](044034-ground-plants-c-compare-snow.jpg) |
| 04:41:54 | [044154-perf-tx29a-3-c460b5d8c4bb-lane-frames.png](044154-perf-tx29a-3-c460b5d8c4bb-lane-frames.png) |
| 04:44:12 | [044412-perf-tx29a-3-10f8d187e33f-facade-frames.png](044412-perf-tx29a-3-10f8d187e33f-facade-frames.png) |
| 04:45:02 | [044502-ground-plants-d-before-roadside-shrub.jpg](044502-ground-plants-d-before-roadside-shrub.jpg) |
| 04:45:23 | [044523-ground-plants-d-before-forest-ferns.jpg](044523-ground-plants-d-before-forest-ferns.jpg) |
| 04:45:43 | [044543-ground-plants-d-before-bilberry.jpg](044543-ground-plants-d-before-bilberry.jpg) |
| 04:46:02 | [044602-ground-plants-d-before-meadow-flowers.jpg](044602-ground-plants-d-before-meadow-flowers.jpg) |
| 04:46:21 | [044621-ground-plants-d-before-heights.jpg](044621-ground-plants-d-before-heights.jpg) |
| 04:46:32 | [044632-perf-tx29a-3-10f8d187e33f-town-frames.png](044632-perf-tx29a-3-10f8d187e33f-town-frames.png) |
| 04:46:43 | [044643-ground-plants-d-before-autumn.jpg](044643-ground-plants-d-before-autumn.jpg) |
| 04:47:03 | [044703-ground-plants-d-before-snow.jpg](044703-ground-plants-d-before-snow.jpg) |
| 04:47:23 | [044723-ground-plants-d-after-roadside-shrub.jpg](044723-ground-plants-d-after-roadside-shrub.jpg) |
| 04:47:44 | [044744-ground-plants-d-after-forest-ferns.jpg](044744-ground-plants-d-after-forest-ferns.jpg) |
| 04:48:03 | [044803-ground-plants-d-after-bilberry.jpg](044803-ground-plants-d-after-bilberry.jpg) |
| 04:48:08 | [044808-sky-light-final-pairs-forest-road-new-moon.jpg](044808-sky-light-final-pairs-forest-road-new-moon.jpg) |
| 04:48:09 | [044809-sky-light-final-pairs-forest-road-noon.jpg](044809-sky-light-final-pairs-forest-road-noon.jpg) |
| 04:48:09 | [044809-sky-light-final-pairs-forest-road-overcast.jpg](044809-sky-light-final-pairs-forest-road-overcast.jpg) |
| 04:48:10 | [044810-sky-light-final-pairs-village-noon.jpg](044810-sky-light-final-pairs-village-noon.jpg) |
| 04:48:10 | [044810-sky-light-final-pairs-village-rain.jpg](044810-sky-light-final-pairs-village-rain.jpg) |
| 04:48:10 | [044810-sky-light-final-pairs-village-snow.jpg](044810-sky-light-final-pairs-village-snow.jpg) |
| 04:48:23 | [044823-ground-plants-d-after-meadow-flowers.jpg](044823-ground-plants-d-after-meadow-flowers.jpg) |
| 04:48:42 | [044842-ground-plants-d-after-heights.jpg](044842-ground-plants-d-after-heights.jpg) |
| 04:48:56 | [044856-perf-tx29a-3-10f8d187e33f-lane-frames.png](044856-perf-tx29a-3-10f8d187e33f-lane-frames.png) |
| 04:49:04 | [044904-ground-plants-d-after-autumn.jpg](044904-ground-plants-d-after-autumn.jpg) |
| 04:49:23 | [044923-ground-plants-d-after-snow.jpg](044923-ground-plants-d-after-snow.jpg) |
| 04:49:25 | [044925-ground-plants-d-compare-bilberry.jpg](044925-ground-plants-d-compare-bilberry.jpg) |
| 04:49:25 | [044925-ground-plants-d-compare-forest-ferns.jpg](044925-ground-plants-d-compare-forest-ferns.jpg) |
| 04:49:25 | [044925-ground-plants-d-models-fern-shrubs.png](044925-ground-plants-d-models-fern-shrubs.png) |
| 04:49:26 | [044926-ground-plants-d-compare-heights.jpg](044926-ground-plants-d-compare-heights.jpg) |
| 04:49:26 | [044926-ground-plants-d-compare-meadow-flowers.jpg](044926-ground-plants-d-compare-meadow-flowers.jpg) |
| 04:49:26 | [044926-ground-plants-d-compare-roadside-shrub.jpg](044926-ground-plants-d-compare-roadside-shrub.jpg) |
| 04:49:26 | [044926-ground-plants-d-compare-snow.jpg](044926-ground-plants-d-compare-snow.jpg) |
| 04:49:27 | [044927-ground-plants-d-compare-autumn.jpg](044927-ground-plants-d-compare-autumn.jpg) |
| 04:54:08 | [045408-look-tx29a-door-base-tf-near-noon.jpg](045408-look-tx29a-door-base-tf-near-noon.jpg) |
| 04:54:36 | [045436-look-tx29a-door-base-tf-near-night.jpg](045436-look-tx29a-door-base-tf-near-night.jpg) |
| 04:59:37 | [045937-look-tx29a-door-head-tf-near-noon.jpg](045937-look-tx29a-door-head-tf-near-noon.jpg) |
| 05:00:02 | [050002-look-tx29a-door-head-tf-near-night.jpg](050002-look-tx29a-door-head-tf-near-night.jpg) |
| 05:26:30 | [052630-ground-plants-perf-before-1-gp-meadow-1920x1080-frames.png](052630-ground-plants-perf-before-1-gp-meadow-1920x1080-frames.png) |
| 05:27:57 | [052757-ground-plants-perf-before-1-gp-meadow-2560x1440-frames.png](052757-ground-plants-perf-before-1-gp-meadow-2560x1440-frames.png) |
| 05:29:29 | [052929-ground-plants-perf-before-1-gp-forest-1920x1080-frames.png](052929-ground-plants-perf-before-1-gp-forest-1920x1080-frames.png) |
| 05:31:01 | [053101-ground-plants-perf-before-1-gp-forest-2560x1440-frames.png](053101-ground-plants-perf-before-1-gp-forest-2560x1440-frames.png) |
| 05:32:37 | [053237-ground-plants-perf-before-1-gp-vineyard-1920x1080-frames.png](053237-ground-plants-perf-before-1-gp-vineyard-1920x1080-frames.png) |
| 05:34:13 | [053413-ground-plants-perf-before-1-gp-vineyard-2560x1440-frames.png](053413-ground-plants-perf-before-1-gp-vineyard-2560x1440-frames.png) |
| 05:35:42 | [053542-ground-plants-perf-after-1-gp-meadow-1920x1080-frames.png](053542-ground-plants-perf-after-1-gp-meadow-1920x1080-frames.png) |
| 05:36:15 | [053615-sky-light-riders-raw-rider-forest-overcast-before.png](053615-sky-light-riders-raw-rider-forest-overcast-before.png) |
| 05:36:16 | [053616-sky-light-riders-raw-rider-forest-overcast-after.png](053616-sky-light-riders-raw-rider-forest-overcast-after.png) |
| 05:36:23 | [053623-sky-light-riders-raw-rider-forest-noon-before.png](053623-sky-light-riders-raw-rider-forest-noon-before.png) |
| 05:36:24 | [053624-sky-light-riders-raw-rider-forest-noon-after.png](053624-sky-light-riders-raw-rider-forest-noon-after.png) |
| 05:36:28 | [053628-sky-light-riders-raw-rider-forest.jpg](053628-sky-light-riders-raw-rider-forest.jpg) |
| 05:36:30 | [053630-sky-light-riders-raw-rider-forest.mp4](053630-sky-light-riders-raw-rider-forest.mp4) |
| 05:36:49 | [053649-sky-light-riders-raw-rider-snow-noon-before.png](053649-sky-light-riders-raw-rider-snow-noon-before.png) |
| 05:36:51 | [053651-sky-light-riders-raw-rider-snow-noon-after.png](053651-sky-light-riders-raw-rider-snow-noon-after.png) |
| 05:36:54 | [053654-sky-light-riders-raw-rider-snow.jpg](053654-sky-light-riders-raw-rider-snow.jpg) |
| 05:36:56 | [053656-sky-light-riders-raw-rider-snow.mp4](053656-sky-light-riders-raw-rider-snow.mp4) |
| 05:37:09 | [053709-ground-plants-perf-after-1-gp-meadow-2560x1440-frames.png](053709-ground-plants-perf-after-1-gp-meadow-2560x1440-frames.png) |
| 05:37:15 | [053715-sky-light-riders-raw-rider-street-evening-before.png](053715-sky-light-riders-raw-rider-street-evening-before.png) |
| 05:37:16 | [053716-sky-light-riders-raw-rider-street-evening-after.png](053716-sky-light-riders-raw-rider-street-evening-after.png) |
| 05:37:18 | [053718-sky-light-riders-raw-rider-street.jpg](053718-sky-light-riders-raw-rider-street.jpg) |
| 05:37:20 | [053720-sky-light-riders-raw-rider-street.mp4](053720-sky-light-riders-raw-rider-street.mp4) |
| 05:37:38 | [053738-sky-light-riders-raw-rider-village-night-before.png](053738-sky-light-riders-raw-rider-village-night-before.png) |
| 05:37:40 | [053740-sky-light-riders-raw-rider-village-night-after.png](053740-sky-light-riders-raw-rider-village-night-after.png) |
| 05:37:47 | [053747-sky-light-riders-raw-rider-village-overcast-before.png](053747-sky-light-riders-raw-rider-village-overcast-before.png) |
| 05:37:48 | [053748-sky-light-riders-raw-rider-village-overcast-after.png](053748-sky-light-riders-raw-rider-village-overcast-after.png) |
| 05:37:51 | [053751-sky-light-riders-raw-rider-village.jpg](053751-sky-light-riders-raw-rider-village.jpg) |
| 05:37:53 | [053753-sky-light-riders-raw-rider-village.mp4](053753-sky-light-riders-raw-rider-village.mp4) |
| 05:38:15 | [053815-sky-light-riders-raw-cars-kerb-overcast-before.png](053815-sky-light-riders-raw-cars-kerb-overcast-before.png) |
| 05:38:17 | [053817-sky-light-riders-raw-cars-kerb-overcast-after.png](053817-sky-light-riders-raw-cars-kerb-overcast-after.png) |
| 05:38:25 | [053825-sky-light-riders-raw-cars-kerb-evening-before.png](053825-sky-light-riders-raw-cars-kerb-evening-before.png) |
| 05:38:27 | [053827-sky-light-riders-raw-cars-kerb-evening-after.png](053827-sky-light-riders-raw-cars-kerb-evening-after.png) |
| 05:38:30 | [053830-sky-light-riders-raw-cars-kerb.jpg](053830-sky-light-riders-raw-cars-kerb.jpg) |
| 05:38:31 | [053831-sky-light-riders-raw-cars-kerb.mp4](053831-sky-light-riders-raw-cars-kerb.mp4) |
| 05:38:40 | [053840-ground-plants-perf-after-1-gp-forest-1920x1080-frames.png](053840-ground-plants-perf-after-1-gp-forest-1920x1080-frames.png) |
| 05:39:00 | [053900-sky-light-riders-raw-cars-street-overcast-before.png](053900-sky-light-riders-raw-cars-street-overcast-before.png) |
| 05:39:02 | [053902-sky-light-riders-raw-cars-street-overcast-after.png](053902-sky-light-riders-raw-cars-street-overcast-after.png) |
| 05:39:12 | [053912-sky-light-riders-raw-cars-street-night-before.png](053912-sky-light-riders-raw-cars-street-night-before.png) |
| 05:39:13 | [053913-sky-light-riders-raw-cars-street-night-after.png](053913-sky-light-riders-raw-cars-street-night-after.png) |
| 05:39:16 | [053916-sky-light-riders-raw-cars-street.jpg](053916-sky-light-riders-raw-cars-street.jpg) |
| 05:39:18 | [053918-sky-light-riders-raw-cars-street.mp4](053918-sky-light-riders-raw-cars-street.mp4) |
| 05:39:19 | [053919-sky-light-riders-cars-kerb-evening-after.png](053919-sky-light-riders-cars-kerb-evening-after.png) |
| 05:39:20 | [053920-sky-light-riders-cars-kerb-evening-before.png](053920-sky-light-riders-cars-kerb-evening-before.png) |
| 05:39:20 | [053920-sky-light-riders-cars-kerb-overcast-after.png](053920-sky-light-riders-cars-kerb-overcast-after.png) |
| 05:39:21 | [053921-sky-light-riders-cars-kerb-overcast-before.png](053921-sky-light-riders-cars-kerb-overcast-before.png) |
| 05:39:22 | [053922-sky-light-riders-cars-street-night-after.png](053922-sky-light-riders-cars-street-night-after.png) |
| 05:39:22 | [053922-sky-light-riders-cars-street-night-before.png](053922-sky-light-riders-cars-street-night-before.png) |
| 05:39:23 | [053923-sky-light-riders-cars-street-overcast-after.png](053923-sky-light-riders-cars-street-overcast-after.png) |
| 05:39:24 | [053924-sky-light-riders-cars-street-overcast-before.png](053924-sky-light-riders-cars-street-overcast-before.png) |
| 05:39:25 | [053925-sky-light-riders-rider-forest-noon-after.png](053925-sky-light-riders-rider-forest-noon-after.png) |
| 05:39:25 | [053925-sky-light-riders-rider-forest-noon-before.png](053925-sky-light-riders-rider-forest-noon-before.png) |
| 05:39:26 | [053926-sky-light-riders-rider-forest-overcast-after.png](053926-sky-light-riders-rider-forest-overcast-after.png) |
| 05:39:27 | [053927-sky-light-riders-rider-forest-overcast-before.png](053927-sky-light-riders-rider-forest-overcast-before.png) |
| 05:39:27 | [053927-sky-light-riders-rider-snow-noon-after.png](053927-sky-light-riders-rider-snow-noon-after.png) |
| 05:39:28 | [053928-sky-light-riders-rider-snow-noon-before.png](053928-sky-light-riders-rider-snow-noon-before.png) |
| 05:39:29 | [053929-sky-light-riders-rider-street-evening-after.png](053929-sky-light-riders-rider-street-evening-after.png) |
| 05:39:29 | [053929-sky-light-riders-rider-street-evening-before.png](053929-sky-light-riders-rider-street-evening-before.png) |
| 05:39:30 | [053930-sky-light-riders-rider-village-night-after.png](053930-sky-light-riders-rider-village-night-after.png) |
| 05:39:31 | [053931-sky-light-riders-rider-village-night-before.png](053931-sky-light-riders-rider-village-night-before.png) |
| 05:39:31 | [053931-sky-light-riders-rider-village-overcast-after.png](053931-sky-light-riders-rider-village-overcast-after.png) |
| 05:39:32 | [053932-sky-light-riders-rider-village-overcast-before.png](053932-sky-light-riders-rider-village-overcast-before.png) |
| 05:39:57 | [053957-sky-light-riders-pairs-cars-kerb-evening.jpg](053957-sky-light-riders-pairs-cars-kerb-evening.jpg) |
| 05:39:58 | [053958-sky-light-riders-pairs-cars-kerb-overcast.jpg](053958-sky-light-riders-pairs-cars-kerb-overcast.jpg) |
| 05:39:58 | [053958-sky-light-riders-pairs-cars-street-night.jpg](053958-sky-light-riders-pairs-cars-street-night.jpg) |
| 05:39:59 | [053959-sky-light-riders-pairs-cars-street-overcast.jpg](053959-sky-light-riders-pairs-cars-street-overcast.jpg) |
| 05:39:59 | [053959-sky-light-riders-pairs-rider-forest-noon.jpg](053959-sky-light-riders-pairs-rider-forest-noon.jpg) |
| 05:40:00 | [054000-sky-light-riders-pairs-rider-forest-overcast.jpg](054000-sky-light-riders-pairs-rider-forest-overcast.jpg) |
| 05:40:01 | [054001-sky-light-riders-pairs-rider-snow-noon.jpg](054001-sky-light-riders-pairs-rider-snow-noon.jpg) |
| 05:40:01 | [054001-sky-light-riders-pairs-rider-street-evening.jpg](054001-sky-light-riders-pairs-rider-street-evening.jpg) |
| 05:40:02 | [054002-sky-light-riders-pairs-rider-village-night.jpg](054002-sky-light-riders-pairs-rider-village-night.jpg) |
| 05:40:03 | [054003-sky-light-riders-pairs-rider-village-overcast.jpg](054003-sky-light-riders-pairs-rider-village-overcast.jpg) |
| 05:40:12 | [054012-ground-plants-perf-after-1-gp-forest-2560x1440-frames.png](054012-ground-plants-perf-after-1-gp-forest-2560x1440-frames.png) |
| 05:41:50 | [054150-ground-plants-perf-after-1-gp-vineyard-1920x1080-frames.png](054150-ground-plants-perf-after-1-gp-vineyard-1920x1080-frames.png) |
| 05:43:24 | [054324-ground-plants-perf-after-1-gp-vineyard-2560x1440-frames.png](054324-ground-plants-perf-after-1-gp-vineyard-2560x1440-frames.png) |
| 05:44:50 | [054450-ground-plants-perf-before-2-gp-meadow-1920x1080-frames.png](054450-ground-plants-perf-before-2-gp-meadow-1920x1080-frames.png) |
| 05:46:15 | [054615-ground-plants-perf-before-2-gp-meadow-2560x1440-frames.png](054615-ground-plants-perf-before-2-gp-meadow-2560x1440-frames.png) |
| 05:47:46 | [054746-ground-plants-perf-before-2-gp-forest-1920x1080-frames.png](054746-ground-plants-perf-before-2-gp-forest-1920x1080-frames.png) |
| 05:49:14 | [054914-ground-plants-perf-before-2-gp-forest-2560x1440-frames.png](054914-ground-plants-perf-before-2-gp-forest-2560x1440-frames.png) |
| 05:49:55 | [054955-ride-memory-ride-memory-liechtenstein-on-iphone.jpg](054955-ride-memory-ride-memory-liechtenstein-on-iphone.jpg) |
| 05:50:46 | [055046-ground-plants-perf-before-2-gp-vineyard-1920x1080-frames.png](055046-ground-plants-perf-before-2-gp-vineyard-1920x1080-frames.png) |
| 05:52:20 | [055220-ground-plants-perf-before-2-gp-vineyard-2560x1440-frames.png](055220-ground-plants-perf-before-2-gp-vineyard-2560x1440-frames.png) |
| 05:53:23 | [055323-ride-memory-ride-memory-blackforest-on-iphone.jpg](055323-ride-memory-ride-memory-blackforest-on-iphone.jpg) |
| 05:53:46 | [055346-ground-plants-perf-after-2-gp-meadow-1920x1080-frames.png](055346-ground-plants-perf-after-2-gp-meadow-1920x1080-frames.png) |
| 05:55:14 | [055514-ground-plants-perf-after-2-gp-meadow-2560x1440-frames.png](055514-ground-plants-perf-after-2-gp-meadow-2560x1440-frames.png) |
| 05:56:44 | [055644-ground-plants-perf-after-2-gp-forest-1920x1080-frames.png](055644-ground-plants-perf-after-2-gp-forest-1920x1080-frames.png) |
| 05:56:56 | [055656-ride-memory-ride-memory-tenerife-on-iphone.jpg](055656-ride-memory-ride-memory-tenerife-on-iphone.jpg) |
| 05:58:11 | [055811-ground-plants-perf-after-2-gp-forest-2560x1440-frames.png](055811-ground-plants-perf-after-2-gp-forest-2560x1440-frames.png) |
| 05:58:28 | [055828-2026-12-24-tx5-patterns-crown-leaf.png](055828-2026-12-24-tx5-patterns-crown-leaf.png) |
| 05:58:34 | [055834-2026-12-24-tx5-patterns-crown-needle.png](055834-2026-12-24-tx5-patterns-crown-needle.png) |
| 05:58:36 | [055836-2026-12-24-tx5-patterns-crown-palm.png](055836-2026-12-24-tx5-patterns-crown-palm.png) |
| 05:59:47 | [055947-ground-plants-perf-after-2-gp-vineyard-1920x1080-frames.png](055947-ground-plants-perf-after-2-gp-vineyard-1920x1080-frames.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-forest-sunset-after.png](060113-2026-12-24-nan-ground-forest-sunset-after.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-forest-sunset-before.png](060113-2026-12-24-nan-ground-forest-sunset-before.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-forest-sunset-closeup-after.png](060113-2026-12-24-nan-ground-forest-sunset-closeup-after.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-forest-sunset-closeup-before.png](060113-2026-12-24-nan-ground-forest-sunset-closeup-before.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-joined-teide-noon-down-closeup.png](060113-2026-12-24-nan-ground-joined-teide-noon-down-closeup.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-teide-noon-down-after.png](060113-2026-12-24-nan-ground-teide-noon-down-after.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-teide-noon-down-before.png](060113-2026-12-24-nan-ground-teide-noon-down-before.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-teide-noon-down-closeup-after.png](060113-2026-12-24-nan-ground-teide-noon-down-closeup-after.png) |
| 06:01:13 | [060113-2026-12-24-nan-ground-teide-noon-down-closeup-before.png](060113-2026-12-24-nan-ground-teide-noon-down-closeup-before.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-joined-forest-sunset-closeup.png](060114-2026-12-24-nan-ground-joined-forest-sunset-closeup.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-joined-snowfall-closeup.png](060114-2026-12-24-nan-ground-joined-snowfall-closeup.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-snowfall-after.png](060114-2026-12-24-nan-ground-snowfall-after.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-snowfall-before.png](060114-2026-12-24-nan-ground-snowfall-before.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-snowfall-closeup-after.png](060114-2026-12-24-nan-ground-snowfall-closeup-after.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-snowfall-closeup-before.png](060114-2026-12-24-nan-ground-snowfall-closeup-before.png) |
| 06:01:14 | [060114-2026-12-24-nan-ground-village-low-sun-before.png](060114-2026-12-24-nan-ground-village-low-sun-before.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-joined-village-low-sun-closeup.png](060115-2026-12-24-nan-ground-joined-village-low-sun-closeup.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-night-after.png](060115-2026-12-24-nan-ground-night-after.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-night-before.png](060115-2026-12-24-nan-ground-night-before.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-night-closeup-before.png](060115-2026-12-24-nan-ground-night-closeup-before.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-village-low-sun-after.png](060115-2026-12-24-nan-ground-village-low-sun-after.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-village-low-sun-closeup-after.png](060115-2026-12-24-nan-ground-village-low-sun-closeup-after.png) |
| 06:01:15 | [060115-2026-12-24-nan-ground-village-low-sun-closeup-before.png](060115-2026-12-24-nan-ground-village-low-sun-closeup-before.png) |
| 06:01:16 | [060116-2026-12-24-nan-ground-joined-night-closeup.png](060116-2026-12-24-nan-ground-joined-night-closeup.png) |
| 06:01:16 | [060116-2026-12-24-nan-ground-night-closeup-after.png](060116-2026-12-24-nan-ground-night-closeup-after.png) |
| 06:01:20 | [060120-ground-plants-perf-after-2-gp-vineyard-2560x1440-frames.png](060120-ground-plants-perf-after-2-gp-vineyard-2560x1440-frames.png) |
| 06:02:44 | [060244-ground-plants-perf-before-medium-gp-meadow-frames.png](060244-ground-plants-perf-before-medium-gp-meadow-frames.png) |
| 06:03:12 | [060312-stats-tx29a-c460b5d8c4bb-lane-frames.png](060312-stats-tx29a-c460b5d8c4bb-lane-frames.png) |
| 06:03:41 | [060341-ground-plants-perf-before-medium-gp-forest-frames.png](060341-ground-plants-perf-before-medium-gp-forest-frames.png) |
| 06:04:07 | [060407-stats-tx29a-10f8d187e33f-lane-frames.png](060407-stats-tx29a-10f8d187e33f-lane-frames.png) |
| 06:04:40 | [060440-ground-plants-perf-before-medium-gp-vineyard-frames.png](060440-ground-plants-perf-before-medium-gp-vineyard-frames.png) |
| 06:06:08 | [060608-ground-plants-perf-after-medium-gp-meadow-frames.png](060608-ground-plants-perf-after-medium-gp-meadow-frames.png) |
| 06:07:38 | [060738-ground-plants-perf-after-medium-gp-forest-frames.png](060738-ground-plants-perf-after-medium-gp-forest-frames.png) |
| 06:09:11 | [060911-ground-plants-perf-after-medium-gp-vineyard-frames.png](060911-ground-plants-perf-after-medium-gp-vineyard-frames.png) |
| 06:29:23 | [062923-sky-light-lamps-raw-lamps-overcast-before.png](062923-sky-light-lamps-raw-lamps-overcast-before.png) |
| 06:29:24 | [062924-sky-light-lamps-raw-lamps-overcast-after.png](062924-sky-light-lamps-raw-lamps-overcast-after.png) |
| 06:29:31 | [062931-sky-light-lamps-raw-lamps-night-before.png](062931-sky-light-lamps-raw-lamps-night-before.png) |
| 06:29:32 | [062932-sky-light-lamps-raw-lamps-night-after.png](062932-sky-light-lamps-raw-lamps-night-after.png) |
| 06:29:38 | [062938-sky-light-lamps-raw-lamps.jpg](062938-sky-light-lamps-raw-lamps.jpg) |
| 06:29:42 | [062942-sky-light-lamps-raw-lamps.mp4](062942-sky-light-lamps-raw-lamps.mp4) |
| 06:29:45 | [062945-sky-light-lamps-lamps-night-after.png](062945-sky-light-lamps-lamps-night-after.png) |
| 06:29:47 | [062947-sky-light-lamps-lamps-night-before.png](062947-sky-light-lamps-lamps-night-before.png) |
| 06:29:50 | [062950-sky-light-lamps-lamps-overcast-after.png](062950-sky-light-lamps-lamps-overcast-after.png) |
| 06:29:52 | [062952-sky-light-lamps-lamps-overcast-before.png](062952-sky-light-lamps-lamps-overcast-before.png) |
| 06:52:35 | [065235-2026-12-24-tx5-run1-spruce.jpg](065235-2026-12-24-tx5-run1-spruce.jpg) |
| 06:53:16 | [065316-2026-12-24-tx5-run1-beech.jpg](065316-2026-12-24-tx5-run1-beech.jpg) |
| 06:53:29 | [065329-ground-plants-final-before-meadow.jpg](065329-ground-plants-final-before-meadow.jpg) |
| 06:53:49 | [065349-ground-plants-final-before-roadside-shrub.jpg](065349-ground-plants-final-before-roadside-shrub.jpg) |
| 06:53:58 | [065358-2026-12-24-tx5-run1-date-palm.jpg](065358-2026-12-24-tx5-run1-date-palm.jpg) |
| 06:54:12 | [065412-ground-plants-final-before-forest-ferns.jpg](065412-ground-plants-final-before-forest-ferns.jpg) |
| 06:54:33 | [065433-ground-plants-final-before-bilberry.jpg](065433-ground-plants-final-before-bilberry.jpg) |
| 06:54:40 | [065440-2026-12-24-tx5-run1-forest-road.jpg](065440-2026-12-24-tx5-run1-forest-road.jpg) |
| 06:54:53 | [065453-ground-plants-final-before-meadow-flowers.jpg](065453-ground-plants-final-before-meadow-flowers.jpg) |
| 06:55:13 | [065513-ground-plants-final-before-heights.jpg](065513-ground-plants-final-before-heights.jpg) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-hillside.jpg](065522-2026-12-24-tx5-run1-hillside.jpg) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-beech-0.png](065522-2026-12-24-tx5-run1-raw-beech-0.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-beech-100.png](065522-2026-12-24-tx5-run1-raw-beech-100.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-beech-50.png](065522-2026-12-24-tx5-run1-raw-beech-50.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-date-palm-0.png](065522-2026-12-24-tx5-run1-raw-date-palm-0.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-date-palm-100.png](065522-2026-12-24-tx5-run1-raw-date-palm-100.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-date-palm-50.png](065522-2026-12-24-tx5-run1-raw-date-palm-50.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-forest-road-0.png](065522-2026-12-24-tx5-run1-raw-forest-road-0.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-forest-road-50.png](065522-2026-12-24-tx5-run1-raw-forest-road-50.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-hillside-0.png](065522-2026-12-24-tx5-run1-raw-hillside-0.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-hillside-100.png](065522-2026-12-24-tx5-run1-raw-hillside-100.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-hillside-50.png](065522-2026-12-24-tx5-run1-raw-hillside-50.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-spruce-0.png](065522-2026-12-24-tx5-run1-raw-spruce-0.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-spruce-100.png](065522-2026-12-24-tx5-run1-raw-spruce-100.png) |
| 06:55:22 | [065522-2026-12-24-tx5-run1-raw-spruce-50.png](065522-2026-12-24-tx5-run1-raw-spruce-50.png) |
| 06:55:36 | [065536-ground-plants-final-before-tenerife-dry.jpg](065536-ground-plants-final-before-tenerife-dry.jpg) |
| 06:55:58 | [065558-ground-plants-final-before-autumn.jpg](065558-ground-plants-final-before-autumn.jpg) |
| 06:56:18 | [065618-ground-plants-final-before-snow.jpg](065618-ground-plants-final-before-snow.jpg) |
| 06:56:41 | [065641-ground-plants-final-before-vineyard.jpg](065641-ground-plants-final-before-vineyard.jpg) |
| 06:57:10 | [065710-ground-plants-final-before-ride-verge.jpg](065710-ground-plants-final-before-ride-verge.jpg) |
| 06:57:27 | [065727-ground-plants-final-before-ride-verge.mp4](065727-ground-plants-final-before-ride-verge.mp4) |
| 06:57:49 | [065749-ground-plants-final-after-meadow.jpg](065749-ground-plants-final-after-meadow.jpg) |
| 06:57:54 | [065754-stats-tx29a-lean-lane-frames.png](065754-stats-tx29a-lean-lane-frames.png) |
| 06:58:08 | [065808-ground-plants-final-after-roadside-shrub.jpg](065808-ground-plants-final-after-roadside-shrub.jpg) |
| 06:58:32 | [065832-ground-plants-final-after-forest-ferns.jpg](065832-ground-plants-final-after-forest-ferns.jpg) |
| 06:58:52 | [065852-ground-plants-final-after-bilberry.jpg](065852-ground-plants-final-after-bilberry.jpg) |
| 06:59:12 | [065912-ground-plants-final-after-meadow-flowers.jpg](065912-ground-plants-final-after-meadow-flowers.jpg) |
| 06:59:32 | [065932-ground-plants-final-after-heights.jpg](065932-ground-plants-final-after-heights.jpg) |
| 06:59:53 | [065953-ground-plants-final-after-tenerife-dry.jpg](065953-ground-plants-final-after-tenerife-dry.jpg) |
| 07:00:15 | [070015-ground-plants-final-after-autumn.jpg](070015-ground-plants-final-after-autumn.jpg) |
| 07:00:35 | [070035-ground-plants-final-after-snow.jpg](070035-ground-plants-final-after-snow.jpg) |
| 07:00:58 | [070058-ground-plants-final-after-vineyard.jpg](070058-ground-plants-final-after-vineyard.jpg) |
| 07:01:30 | [070130-2026-12-24-tx5-run2-spruce.jpg](070130-2026-12-24-tx5-run2-spruce.jpg) |
| 07:01:30 | [070130-ground-plants-final-after-ride-verge.jpg](070130-ground-plants-final-after-ride-verge.jpg) |
| 07:02:01 | [070201-ground-plants-final-after-ride-verge.mp4](070201-ground-plants-final-after-ride-verge.mp4) |
| 07:02:07 | [070207-ground-plants-final-compare-bilberry.jpg](070207-ground-plants-final-compare-bilberry.jpg) |
| 07:02:07 | [070207-ground-plants-final-compare-forest-ferns.jpg](070207-ground-plants-final-compare-forest-ferns.jpg) |
| 07:02:07 | [070207-ground-plants-final-compare-meadow-flowers.jpg](070207-ground-plants-final-compare-meadow-flowers.jpg) |
| 07:02:07 | [070207-ground-plants-final-compare-meadow.jpg](070207-ground-plants-final-compare-meadow.jpg) |
| 07:02:08 | [070208-ground-plants-final-compare-autumn.jpg](070208-ground-plants-final-compare-autumn.jpg) |
| 07:02:08 | [070208-ground-plants-final-compare-heights.jpg](070208-ground-plants-final-compare-heights.jpg) |
| 07:02:08 | [070208-ground-plants-final-compare-roadside-shrub.jpg](070208-ground-plants-final-compare-roadside-shrub.jpg) |
| 07:02:08 | [070208-ground-plants-final-compare-snow.jpg](070208-ground-plants-final-compare-snow.jpg) |
| 07:02:09 | [070209-ground-plants-final-compare-tenerife-dry.jpg](070209-ground-plants-final-compare-tenerife-dry.jpg) |
| 07:02:09 | [070209-ground-plants-final-compare-vineyard.jpg](070209-ground-plants-final-compare-vineyard.jpg) |
| 07:02:15 | [070215-2026-12-24-tx5-run2-beech.jpg](070215-2026-12-24-tx5-run2-beech.jpg) |
| 07:03:00 | [070300-2026-12-24-tx5-run2-date-palm.jpg](070300-2026-12-24-tx5-run2-date-palm.jpg) |
| 07:03:45 | [070345-2026-12-24-tx5-run2-palm.jpg](070345-2026-12-24-tx5-run2-palm.jpg) |
| 07:04:30 | [070430-2026-12-24-tx5-run2-forest-road.jpg](070430-2026-12-24-tx5-run2-forest-road.jpg) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-beech-0.png](070516-2026-12-24-tx5-run2-raw-beech-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-beech-100.png](070516-2026-12-24-tx5-run2-raw-beech-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-beech-50.png](070516-2026-12-24-tx5-run2-raw-beech-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-date-palm-0.png](070516-2026-12-24-tx5-run2-raw-date-palm-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-date-palm-100.png](070516-2026-12-24-tx5-run2-raw-date-palm-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-date-palm-50.png](070516-2026-12-24-tx5-run2-raw-date-palm-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-forest-road-0.png](070516-2026-12-24-tx5-run2-raw-forest-road-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-forest-road-100.png](070516-2026-12-24-tx5-run2-raw-forest-road-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-forest-road-50.png](070516-2026-12-24-tx5-run2-raw-forest-road-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-palm-0.png](070516-2026-12-24-tx5-run2-raw-palm-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-palm-100.png](070516-2026-12-24-tx5-run2-raw-palm-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-palm-50.png](070516-2026-12-24-tx5-run2-raw-palm-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-road-far-0.png](070516-2026-12-24-tx5-run2-raw-road-far-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-road-far-100.png](070516-2026-12-24-tx5-run2-raw-road-far-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-road-far-50.png](070516-2026-12-24-tx5-run2-raw-road-far-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-spruce-0.png](070516-2026-12-24-tx5-run2-raw-spruce-0.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-spruce-100.png](070516-2026-12-24-tx5-run2-raw-spruce-100.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-raw-spruce-50.png](070516-2026-12-24-tx5-run2-raw-spruce-50.png) |
| 07:05:16 | [070516-2026-12-24-tx5-run2-road-far.jpg](070516-2026-12-24-tx5-run2-road-far.jpg) |
| 07:07:44 | [070744-ground-plants-ab-high-ab-meadow-1920x1080-frames.png](070744-ground-plants-ab-high-ab-meadow-1920x1080-frames.png) |
| 07:09:57 | [070957-2026-12-24-tx5-run3-spruce.jpg](070957-2026-12-24-tx5-run3-spruce.jpg) |
| 07:09:58 | [070958-ground-plants-ab-high-ab-meadow-2560x1440-frames.png](070958-ground-plants-ab-high-ab-meadow-2560x1440-frames.png) |
| 07:10:42 | [071042-2026-12-24-tx5-run3-beech.jpg](071042-2026-12-24-tx5-run3-beech.jpg) |
| 07:11:27 | [071127-2026-12-24-tx5-run3-date-palm.jpg](071127-2026-12-24-tx5-run3-date-palm.jpg) |
| 07:12:12 | [071212-2026-12-24-tx5-run3-palm.jpg](071212-2026-12-24-tx5-run3-palm.jpg) |
| 07:12:14 | [071214-ground-plants-ab-high-ab-forest-1920x1080-frames.png](071214-ground-plants-ab-high-ab-forest-1920x1080-frames.png) |
| 07:12:57 | [071257-2026-12-24-tx5-run3-forest-road.jpg](071257-2026-12-24-tx5-run3-forest-road.jpg) |
| 07:13:42 | [071342-2026-12-24-tx5-run3-forest-road-overcast.jpg](071342-2026-12-24-tx5-run3-forest-road-overcast.jpg) |
| 07:14:28 | [071428-2026-12-24-tx5-run3-forest-road-evening.jpg](071428-2026-12-24-tx5-run3-forest-road-evening.jpg) |
| 07:14:30 | [071430-ground-plants-ab-high-ab-forest-2560x1440-frames.png](071430-ground-plants-ab-high-ab-forest-2560x1440-frames.png) |
| 07:15:12 | [071512-2026-12-24-tx5-run3-forest-road-wet.jpg](071512-2026-12-24-tx5-run3-forest-road-wet.jpg) |
| 07:15:58 | [071558-2026-12-24-tx5-run3-forest-road-snow.jpg](071558-2026-12-24-tx5-run3-forest-road-snow.jpg) |
| 07:16:43 | [071643-2026-12-24-tx5-run3-forest-road-autumn.jpg](071643-2026-12-24-tx5-run3-forest-road-autumn.jpg) |
| 07:16:48 | [071648-ground-plants-ab-high-ab-vineyard-1920x1080-frames.png](071648-ground-plants-ab-high-ab-vineyard-1920x1080-frames.png) |
| 07:17:28 | [071728-2026-12-24-tx5-run3-road-far.jpg](071728-2026-12-24-tx5-run3-road-far.jpg) |
| 07:18:13 | [071813-2026-12-24-tx5-run3-hillside.jpg](071813-2026-12-24-tx5-run3-hillside.jpg) |
| 07:18:59 | [071859-2026-12-24-tx5-run3-wood-far.jpg](071859-2026-12-24-tx5-run3-wood-far.jpg) |
| 07:19:07 | [071907-ground-plants-ab-high-ab-vineyard-2560x1440-frames.png](071907-ground-plants-ab-high-ab-vineyard-2560x1440-frames.png) |
| 07:19:26 | [071926-2026-12-24-tx5-run3-ride.jpg](071926-2026-12-24-tx5-run3-ride.jpg) |
| 07:19:39 | [071939-2026-12-24-tx5-run3-ride.mp4](071939-2026-12-24-tx5-run3-ride.mp4) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-beech-0.png](071941-2026-12-24-tx5-run3-raw-beech-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-beech-100.png](071941-2026-12-24-tx5-run3-raw-beech-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-beech-50.png](071941-2026-12-24-tx5-run3-raw-beech-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-date-palm-0.png](071941-2026-12-24-tx5-run3-raw-date-palm-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-date-palm-100.png](071941-2026-12-24-tx5-run3-raw-date-palm-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-date-palm-50.png](071941-2026-12-24-tx5-run3-raw-date-palm-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-autumn-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-autumn-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-autumn-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-autumn-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-autumn-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-autumn-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-evening-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-evening-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-evening-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-evening-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-evening-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-evening-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-overcast-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-overcast-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-overcast-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-overcast-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-overcast-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-overcast-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-snow-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-snow-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-snow-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-snow-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-snow-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-snow-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-wet-0.png](071941-2026-12-24-tx5-run3-raw-forest-road-wet-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-wet-100.png](071941-2026-12-24-tx5-run3-raw-forest-road-wet-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-forest-road-wet-50.png](071941-2026-12-24-tx5-run3-raw-forest-road-wet-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-hillside-0.png](071941-2026-12-24-tx5-run3-raw-hillside-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-hillside-100.png](071941-2026-12-24-tx5-run3-raw-hillside-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-hillside-50.png](071941-2026-12-24-tx5-run3-raw-hillside-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-palm-0.png](071941-2026-12-24-tx5-run3-raw-palm-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-palm-100.png](071941-2026-12-24-tx5-run3-raw-palm-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-palm-50.png](071941-2026-12-24-tx5-run3-raw-palm-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-road-far-0.png](071941-2026-12-24-tx5-run3-raw-road-far-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-road-far-100.png](071941-2026-12-24-tx5-run3-raw-road-far-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-road-far-50.png](071941-2026-12-24-tx5-run3-raw-road-far-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-spruce-0.png](071941-2026-12-24-tx5-run3-raw-spruce-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-spruce-100.png](071941-2026-12-24-tx5-run3-raw-spruce-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-spruce-50.png](071941-2026-12-24-tx5-run3-raw-spruce-50.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-wood-far-0.png](071941-2026-12-24-tx5-run3-raw-wood-far-0.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-wood-far-100.png](071941-2026-12-24-tx5-run3-raw-wood-far-100.png) |
| 07:19:41 | [071941-2026-12-24-tx5-run3-raw-wood-far-50.png](071941-2026-12-24-tx5-run3-raw-wood-far-50.png) |
| 07:21:20 | [072120-ground-plants-ab-medium-ab-meadow-frames.png](072120-ground-plants-ab-medium-ab-meadow-frames.png) |
| 07:23:37 | [072337-ground-plants-ab-medium-ab-forest-frames.png](072337-ground-plants-ab-medium-ab-forest-frames.png) |
| 07:24:15 | [072415-2026-12-24-tx5-run4-spruce.jpg](072415-2026-12-24-tx5-run4-spruce.jpg) |
| 07:25:00 | [072500-2026-12-24-tx5-run4-beech.jpg](072500-2026-12-24-tx5-run4-beech.jpg) |
| 07:25:46 | [072546-2026-12-24-tx5-run4-date-palm.jpg](072546-2026-12-24-tx5-run4-date-palm.jpg) |
| 07:25:55 | [072555-ground-plants-ab-medium-ab-vineyard-frames.png](072555-ground-plants-ab-medium-ab-vineyard-frames.png) |
| 07:26:31 | [072631-2026-12-24-tx5-run4-palm.jpg](072631-2026-12-24-tx5-run4-palm.jpg) |
| 07:27:17 | [072717-2026-12-24-tx5-run4-forest-road.jpg](072717-2026-12-24-tx5-run4-forest-road.jpg) |
| 07:28:02 | [072802-2026-12-24-tx5-run4-forest-road-overcast.jpg](072802-2026-12-24-tx5-run4-forest-road-overcast.jpg) |
| 07:28:48 | [072848-2026-12-24-tx5-run4-forest-road-evening.jpg](072848-2026-12-24-tx5-run4-forest-road-evening.jpg) |
| 07:29:36 | [072936-2026-12-24-tx5-run4-forest-road-wet.jpg](072936-2026-12-24-tx5-run4-forest-road-wet.jpg) |
| 07:30:32 | [073032-2026-12-24-tx5-run4-forest-road-snow.jpg](073032-2026-12-24-tx5-run4-forest-road-snow.jpg) |
| 07:31:24 | [073124-2026-12-24-tx5-run4-forest-road-autumn.jpg](073124-2026-12-24-tx5-run4-forest-road-autumn.jpg) |
| 07:32:16 | [073216-2026-12-24-tx5-run4-road-far.jpg](073216-2026-12-24-tx5-run4-road-far.jpg) |
| 07:32:27 | [073227-ground-plants-final-before-ride-verge-small.mp4](073227-ground-plants-final-before-ride-verge-small.mp4) |
| 07:32:37 | [073237-ground-plants-final-after-ride-verge-small.mp4](073237-ground-plants-final-after-ride-verge-small.mp4) |
| 07:33:03 | [073303-2026-12-24-tx5-run4-hillside.jpg](073303-2026-12-24-tx5-run4-hillside.jpg) |
| 07:33:50 | [073350-2026-12-24-tx5-run4-wood-far.jpg](073350-2026-12-24-tx5-run4-wood-far.jpg) |
| 07:34:56 | [073456-2026-12-24-tx5-run4-ride.jpg](073456-2026-12-24-tx5-run4-ride.jpg) |
| 07:35:27 | [073527-2026-12-24-tx5-run4-ride.mp4](073527-2026-12-24-tx5-run4-ride.mp4) |
| 07:36:29 | [073629-2026-12-24-tx5-run4-ride-plain.jpg](073629-2026-12-24-tx5-run4-ride-plain.jpg) |
| 07:37:02 | [073702-2026-12-24-tx5-run4-ride-plain.mp4](073702-2026-12-24-tx5-run4-ride-plain.mp4) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-beech-0.png](073714-2026-12-24-tx5-run4-raw-beech-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-beech-100.png](073714-2026-12-24-tx5-run4-raw-beech-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-beech-50.png](073714-2026-12-24-tx5-run4-raw-beech-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-date-palm-0.png](073714-2026-12-24-tx5-run4-raw-date-palm-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-date-palm-100.png](073714-2026-12-24-tx5-run4-raw-date-palm-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-date-palm-50.png](073714-2026-12-24-tx5-run4-raw-date-palm-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-0.png](073714-2026-12-24-tx5-run4-raw-forest-road-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-100.png](073714-2026-12-24-tx5-run4-raw-forest-road-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-50.png](073714-2026-12-24-tx5-run4-raw-forest-road-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-autumn-0.png](073714-2026-12-24-tx5-run4-raw-forest-road-autumn-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-autumn-50.png](073714-2026-12-24-tx5-run4-raw-forest-road-autumn-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-evening-0.png](073714-2026-12-24-tx5-run4-raw-forest-road-evening-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-evening-100.png](073714-2026-12-24-tx5-run4-raw-forest-road-evening-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-evening-50.png](073714-2026-12-24-tx5-run4-raw-forest-road-evening-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-overcast-0.png](073714-2026-12-24-tx5-run4-raw-forest-road-overcast-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-overcast-100.png](073714-2026-12-24-tx5-run4-raw-forest-road-overcast-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-overcast-50.png](073714-2026-12-24-tx5-run4-raw-forest-road-overcast-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-wet-0.png](073714-2026-12-24-tx5-run4-raw-forest-road-wet-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-wet-100.png](073714-2026-12-24-tx5-run4-raw-forest-road-wet-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-forest-road-wet-50.png](073714-2026-12-24-tx5-run4-raw-forest-road-wet-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-hillside-0.png](073714-2026-12-24-tx5-run4-raw-hillside-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-hillside-100.png](073714-2026-12-24-tx5-run4-raw-hillside-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-hillside-50.png](073714-2026-12-24-tx5-run4-raw-hillside-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-palm-0.png](073714-2026-12-24-tx5-run4-raw-palm-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-palm-100.png](073714-2026-12-24-tx5-run4-raw-palm-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-palm-50.png](073714-2026-12-24-tx5-run4-raw-palm-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-road-far-0.png](073714-2026-12-24-tx5-run4-raw-road-far-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-road-far-50.png](073714-2026-12-24-tx5-run4-raw-road-far-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-spruce-0.png](073714-2026-12-24-tx5-run4-raw-spruce-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-spruce-100.png](073714-2026-12-24-tx5-run4-raw-spruce-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-spruce-50.png](073714-2026-12-24-tx5-run4-raw-spruce-50.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-wood-far-0.png](073714-2026-12-24-tx5-run4-raw-wood-far-0.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-wood-far-100.png](073714-2026-12-24-tx5-run4-raw-wood-far-100.png) |
| 07:37:14 | [073714-2026-12-24-tx5-run4-raw-wood-far-50.png](073714-2026-12-24-tx5-run4-raw-wood-far-50.png) |
| 07:39:56 | [073956-2026-12-24-tx5-final-ride.mp4](073956-2026-12-24-tx5-final-ride.mp4) |
| 07:40:08 | [074008-2026-12-24-tx5-final-ride-plain.mp4](074008-2026-12-24-tx5-final-ride-plain.mp4) |
| 07:40:46 | [074046-perf-tx5-ab1-wood7-1920x1080-frames.png](074046-perf-tx5-ab1-wood7-1920x1080-frames.png) |
| 07:44:01 | [074401-perf-tx5-ab1-wood7-2560x1440-frames.png](074401-perf-tx5-ab1-wood7-2560x1440-frames.png) |
| 07:46:56 | [074656-perf-tx5-ab1-ride7-1920x1080-frames.png](074656-perf-tx5-ab1-ride7-1920x1080-frames.png) |
| 07:48:25 | [074825-sky-light-web-phone-webgl2-rider-forest-overcast-before.jpg](074825-sky-light-web-phone-webgl2-rider-forest-overcast-before.jpg) |
| 07:48:26 | [074826-sky-light-web-phone-webgl2-rider-forest-overcast-after.jpg](074826-sky-light-web-phone-webgl2-rider-forest-overcast-after.jpg) |
| 07:48:34 | [074834-sky-light-web-phone-webgl2-rider-forest-noon-after.jpg](074834-sky-light-web-phone-webgl2-rider-forest-noon-after.jpg) |
| 07:48:34 | [074834-sky-light-web-phone-webgl2-rider-forest-noon-before.jpg](074834-sky-light-web-phone-webgl2-rider-forest-noon-before.jpg) |
| 07:49:38 | [074938-sky-light-web-phone-webgl2-rider-snow-noon-after.jpg](074938-sky-light-web-phone-webgl2-rider-snow-noon-after.jpg) |
| 07:49:38 | [074938-sky-light-web-phone-webgl2-rider-snow-noon-before.jpg](074938-sky-light-web-phone-webgl2-rider-snow-noon-before.jpg) |
| 07:49:47 | [074947-perf-tx5-ab1-ride7-2560x1440-frames.png](074947-perf-tx5-ab1-ride7-2560x1440-frames.png) |
| 07:50:37 | [075037-sky-light-web-phone-webgl2-cars-street-overcast-after.jpg](075037-sky-light-web-phone-webgl2-cars-street-overcast-after.jpg) |
| 07:50:37 | [075037-sky-light-web-phone-webgl2-cars-street-overcast-before.jpg](075037-sky-light-web-phone-webgl2-cars-street-overcast-before.jpg) |
| 07:50:47 | [075047-2026-12-24-tx5-run5-road-far.jpg](075047-2026-12-24-tx5-run5-road-far.jpg) |
| 07:50:48 | [075048-2026-12-24-tx5-run5-raw-road-far-0.png](075048-2026-12-24-tx5-run5-raw-road-far-0.png) |
| 07:50:48 | [075048-2026-12-24-tx5-run5-raw-road-far-100.png](075048-2026-12-24-tx5-run5-raw-road-far-100.png) |
| 07:50:48 | [075048-2026-12-24-tx5-run5-raw-road-far-50.png](075048-2026-12-24-tx5-run5-raw-road-far-50.png) |
| 07:50:52 | [075052-sky-light-web-phone-webgl2-cars-street-night-after.jpg](075052-sky-light-web-phone-webgl2-cars-street-night-after.jpg) |
| 07:50:52 | [075052-sky-light-web-phone-webgl2-cars-street-night-before.jpg](075052-sky-light-web-phone-webgl2-cars-street-night-before.jpg) |
| 07:51:08 | [075108-2026-12-24-tx5-final-road-far-0.jpg](075108-2026-12-24-tx5-final-road-far-0.jpg) |
| 07:51:08 | [075108-2026-12-24-tx5-final-road-far-100.jpg](075108-2026-12-24-tx5-final-road-far-100.jpg) |
| 07:51:08 | [075108-2026-12-24-tx5-final-road-far-50.jpg](075108-2026-12-24-tx5-final-road-far-50.jpg) |
| 07:51:09 | [075109-2026-12-24-tx5-final-road-far-compare.jpg](075109-2026-12-24-tx5-final-road-far-compare.jpg) |
| 07:51:09 | [075109-2026-12-24-tx5-final-spruce-0.jpg](075109-2026-12-24-tx5-final-spruce-0.jpg) |
| 07:51:09 | [075109-2026-12-24-tx5-final-spruce-100.jpg](075109-2026-12-24-tx5-final-spruce-100.jpg) |
| 07:51:09 | [075109-2026-12-24-tx5-final-spruce-50.jpg](075109-2026-12-24-tx5-final-spruce-50.jpg) |
| 07:51:10 | [075110-2026-12-24-tx5-final-beech-0.jpg](075110-2026-12-24-tx5-final-beech-0.jpg) |
| 07:51:10 | [075110-2026-12-24-tx5-final-beech-100.jpg](075110-2026-12-24-tx5-final-beech-100.jpg) |
| 07:51:10 | [075110-2026-12-24-tx5-final-beech-50.jpg](075110-2026-12-24-tx5-final-beech-50.jpg) |
| 07:51:10 | [075110-2026-12-24-tx5-final-spruce-compare.jpg](075110-2026-12-24-tx5-final-spruce-compare.jpg) |
| 07:51:11 | [075111-2026-12-24-tx5-final-beech-compare.jpg](075111-2026-12-24-tx5-final-beech-compare.jpg) |
| 07:51:11 | [075111-2026-12-24-tx5-final-date-palm-0.jpg](075111-2026-12-24-tx5-final-date-palm-0.jpg) |
| 07:51:11 | [075111-2026-12-24-tx5-final-date-palm-50.jpg](075111-2026-12-24-tx5-final-date-palm-50.jpg) |
| 07:51:12 | [075112-2026-12-24-tx5-final-date-palm-100.jpg](075112-2026-12-24-tx5-final-date-palm-100.jpg) |
| 07:51:12 | [075112-2026-12-24-tx5-final-date-palm-compare.jpg](075112-2026-12-24-tx5-final-date-palm-compare.jpg) |
| 07:51:12 | [075112-2026-12-24-tx5-final-palm-0.jpg](075112-2026-12-24-tx5-final-palm-0.jpg) |
| 07:51:13 | [075113-2026-12-24-tx5-final-forest-road-0.jpg](075113-2026-12-24-tx5-final-forest-road-0.jpg) |
| 07:51:13 | [075113-2026-12-24-tx5-final-palm-100.jpg](075113-2026-12-24-tx5-final-palm-100.jpg) |
| 07:51:13 | [075113-2026-12-24-tx5-final-palm-50.jpg](075113-2026-12-24-tx5-final-palm-50.jpg) |
| 07:51:13 | [075113-2026-12-24-tx5-final-palm-compare.jpg](075113-2026-12-24-tx5-final-palm-compare.jpg) |
| 07:51:14 | [075114-2026-12-24-tx5-final-forest-road-100.jpg](075114-2026-12-24-tx5-final-forest-road-100.jpg) |
| 07:51:14 | [075114-2026-12-24-tx5-final-forest-road-50.jpg](075114-2026-12-24-tx5-final-forest-road-50.jpg) |
| 07:51:14 | [075114-2026-12-24-tx5-final-forest-road-compare.jpg](075114-2026-12-24-tx5-final-forest-road-compare.jpg) |
| 07:51:15 | [075115-2026-12-24-tx5-final-forest-road-overcast-0.jpg](075115-2026-12-24-tx5-final-forest-road-overcast-0.jpg) |
| 07:51:15 | [075115-2026-12-24-tx5-final-forest-road-overcast-100.jpg](075115-2026-12-24-tx5-final-forest-road-overcast-100.jpg) |
| 07:51:15 | [075115-2026-12-24-tx5-final-forest-road-overcast-50.jpg](075115-2026-12-24-tx5-final-forest-road-overcast-50.jpg) |
| 07:51:16 | [075116-2026-12-24-tx5-final-forest-road-evening-0.jpg](075116-2026-12-24-tx5-final-forest-road-evening-0.jpg) |
| 07:51:16 | [075116-2026-12-24-tx5-final-forest-road-evening-100.jpg](075116-2026-12-24-tx5-final-forest-road-evening-100.jpg) |
| 07:51:16 | [075116-2026-12-24-tx5-final-forest-road-evening-50.jpg](075116-2026-12-24-tx5-final-forest-road-evening-50.jpg) |
| 07:51:16 | [075116-2026-12-24-tx5-final-forest-road-overcast-compare.jpg](075116-2026-12-24-tx5-final-forest-road-overcast-compare.jpg) |
| 07:51:17 | [075117-2026-12-24-tx5-final-forest-road-evening-compare.jpg](075117-2026-12-24-tx5-final-forest-road-evening-compare.jpg) |
| 07:51:17 | [075117-2026-12-24-tx5-final-forest-road-wet-0.jpg](075117-2026-12-24-tx5-final-forest-road-wet-0.jpg) |
| 07:51:17 | [075117-2026-12-24-tx5-final-forest-road-wet-50.jpg](075117-2026-12-24-tx5-final-forest-road-wet-50.jpg) |
| 07:51:18 | [075118-2026-12-24-tx5-final-forest-road-snow-0.jpg](075118-2026-12-24-tx5-final-forest-road-snow-0.jpg) |
| 07:51:18 | [075118-2026-12-24-tx5-final-forest-road-wet-100.jpg](075118-2026-12-24-tx5-final-forest-road-wet-100.jpg) |
| 07:51:18 | [075118-2026-12-24-tx5-final-forest-road-wet-compare.jpg](075118-2026-12-24-tx5-final-forest-road-wet-compare.jpg) |
| 07:51:19 | [075119-2026-12-24-tx5-final-forest-road-autumn-0.jpg](075119-2026-12-24-tx5-final-forest-road-autumn-0.jpg) |
| 07:51:19 | [075119-2026-12-24-tx5-final-forest-road-snow-100.jpg](075119-2026-12-24-tx5-final-forest-road-snow-100.jpg) |
| 07:51:19 | [075119-2026-12-24-tx5-final-forest-road-snow-50.jpg](075119-2026-12-24-tx5-final-forest-road-snow-50.jpg) |
| 07:51:19 | [075119-2026-12-24-tx5-final-forest-road-snow-compare.jpg](075119-2026-12-24-tx5-final-forest-road-snow-compare.jpg) |
| 07:51:20 | [075120-2026-12-24-tx5-final-forest-road-autumn-100.jpg](075120-2026-12-24-tx5-final-forest-road-autumn-100.jpg) |
| 07:51:20 | [075120-2026-12-24-tx5-final-forest-road-autumn-50.jpg](075120-2026-12-24-tx5-final-forest-road-autumn-50.jpg) |
| 07:51:20 | [075120-2026-12-24-tx5-final-forest-road-autumn-compare.jpg](075120-2026-12-24-tx5-final-forest-road-autumn-compare.jpg) |
| 07:51:21 | [075121-2026-12-24-tx5-final-hillside-0.jpg](075121-2026-12-24-tx5-final-hillside-0.jpg) |
| 07:51:21 | [075121-2026-12-24-tx5-final-hillside-100.jpg](075121-2026-12-24-tx5-final-hillside-100.jpg) |
| 07:51:21 | [075121-2026-12-24-tx5-final-hillside-50.jpg](075121-2026-12-24-tx5-final-hillside-50.jpg) |
| 07:51:22 | [075122-2026-12-24-tx5-final-hillside-compare.jpg](075122-2026-12-24-tx5-final-hillside-compare.jpg) |
| 07:51:22 | [075122-2026-12-24-tx5-final-wood-far-0.jpg](075122-2026-12-24-tx5-final-wood-far-0.jpg) |
| 07:51:22 | [075122-2026-12-24-tx5-final-wood-far-100.jpg](075122-2026-12-24-tx5-final-wood-far-100.jpg) |
| 07:51:22 | [075122-2026-12-24-tx5-final-wood-far-50.jpg](075122-2026-12-24-tx5-final-wood-far-50.jpg) |
| 07:51:23 | [075123-2026-12-24-tx5-final-wood-far-compare.jpg](075123-2026-12-24-tx5-final-wood-far-compare.jpg) |
| 07:53:53 | [075353-perf-tx5-ab2-wood7-1920x1080-frames.png](075353-perf-tx5-ab2-wood7-1920x1080-frames.png) |
| 07:54:21 | [075421-web-web-calendar-select.jpg](075421-web-web-calendar-select.jpg) |
| 07:54:21 | [075421-web-web-calendar.jpg](075421-web-web-calendar.jpg) |
| 07:54:21 | [075421-web-web-console.jpg](075421-web-web-console.jpg) |
| 07:54:21 | [075421-web-web-damage-crash.jpg](075421-web-web-damage-crash.jpg) |
| 07:54:21 | [075421-web-web-damage-fresh.jpg](075421-web-web-damage-fresh.jpg) |
| 07:54:21 | [075421-web-web-devices-collapsed.jpg](075421-web-web-devices-collapsed.jpg) |
| 07:54:21 | [075421-web-web-devices-expanded.jpg](075421-web-web-devices-expanded.jpg) |
| 07:54:21 | [075421-web-web-downloads-OCW-2026-12-24-07-56-15.jpg](075421-web-web-downloads-OCW-2026-12-24-07-56-15.jpg) |
| 07:54:21 | [075421-web-web-downloads-OCW-2026-12-24-07-56-19.jpg](075421-web-web-downloads-OCW-2026-12-24-07-56-19.jpg) |
| 07:54:21 | [075421-web-web-downloads-ocw-2026-12-24-07-56-47.webm](075421-web-web-downloads-ocw-2026-12-24-07-56-47.webm) |
| 07:54:21 | [075421-web-web-gamepad.jpg](075421-web-web-gamepad.jpg) |
| 07:54:21 | [075421-web-web-gps.jpg](075421-web-web-gps.jpg) |
| 07:54:21 | [075421-web-web-history-delete.jpg](075421-web-web-history-delete.jpg) |
| 07:54:21 | [075421-web-web-history-ride-file.jpg](075421-web-web-history-ride-file.jpg) |
| 07:54:21 | [075421-web-web-history-ride-map.jpg](075421-web-web-history-ride-map.jpg) |
| 07:54:21 | [075421-web-web-hud.jpg](075421-web-web-hud.jpg) |
| 07:54:21 | [075421-web-web-input-mapping-capture.jpg](075421-web-web-input-mapping-capture.jpg) |
| 07:54:21 | [075421-web-web-input-mapping-junctions.jpg](075421-web-web-input-mapping-junctions.jpg) |
| 07:54:21 | [075421-web-web-input-mapping-swapped.jpg](075421-web-web-input-mapping-swapped.jpg) |
| 07:54:21 | [075421-web-web-input-mapping.jpg](075421-web-web-input-mapping.jpg) |
| 07:54:21 | [075421-web-web-join.jpg](075421-web-web-join.jpg) |
| 07:54:21 | [075421-web-web-menu.jpg](075421-web-web-menu.jpg) |
| 07:54:21 | [075421-web-web-pad-camera-after.jpg](075421-web-web-pad-camera-after.jpg) |
| 07:54:21 | [075421-web-web-pad-camera-before.jpg](075421-web-web-pad-camera-before.jpg) |
| 07:54:21 | [075421-web-web-photo-key-preview.jpg](075421-web-web-photo-key-preview.jpg) |
| 07:54:21 | [075421-web-web-photo-preview.jpg](075421-web-web-photo-preview.jpg) |
| 07:54:21 | [075421-web-web-ride.jpg](075421-web-web-ride.jpg) |
| 07:54:21 | [075421-web-web-riders.jpg](075421-web-web-riders.jpg) |
| 07:54:21 | [075421-web-web-settings.jpg](075421-web-web-settings.jpg) |
| 07:54:21 | [075421-web-web-strava-recording-downloaded.jpg](075421-web-web-strava-recording-downloaded.jpg) |
| 07:54:21 | [075421-web-web-strava-recording-saved-to-folder.jpg](075421-web-web-strava-recording-saved-to-folder.jpg) |
| 07:54:21 | [075421-web-web-strava-recording.jpg](075421-web-web-strava-recording.jpg) |
| 07:54:21 | [075421-web-web-strava-row.jpg](075421-web-web-strava-row.jpg) |
| 07:54:21 | [075421-web-web-strava-steps.jpg](075421-web-web-strava-steps.jpg) |
| 07:54:21 | [075421-web-web-touch-hints.jpg](075421-web-web-touch-hints.jpg) |
| 07:54:21 | [075421-web-web-touch-hold.jpg](075421-web-web-touch-hold.jpg) |
| 07:54:21 | [075421-web-web-unicorn-flight.jpg](075421-web-web-unicorn-flight.jpg) |
| 07:54:21 | [075421-web-web-unicorn-inspect.jpg](075421-web-web-unicorn-inspect.jpg) |
| 07:54:21 | [075421-web-web-unicorn-menu.jpg](075421-web-web-unicorn-menu.jpg) |
| 07:54:21 | [075421-web-web-weather.jpg](075421-web-web-weather.jpg) |
| 07:54:21 | [075421-web-web-workout-map.jpg](075421-web-web-workout-map.jpg) |
| 07:54:21 | [075421-web-web.jpg](075421-web-web.jpg) |
| 07:56:45 | [075645-perf-tx5-ab2-wood7-2560x1440-frames.png](075645-perf-tx5-ab2-wood7-2560x1440-frames.png) |
| 07:59:03 | [075903-sky-light-lamps-pairs-lamps-night.jpg](075903-sky-light-lamps-pairs-lamps-night.jpg) |
| 07:59:03 | [075903-sky-light-lamps-pairs-lamps-overcast.jpg](075903-sky-light-lamps-pairs-lamps-overcast.jpg) |
| 07:59:04 | [075904-sky-light-web-pairs-phone-webgl2-cars-street-night.jpg](075904-sky-light-web-pairs-phone-webgl2-cars-street-night.jpg) |
| 07:59:04 | [075904-sky-light-web-pairs-phone-webgl2-cars-street-overcast.jpg](075904-sky-light-web-pairs-phone-webgl2-cars-street-overcast.jpg) |
| 07:59:04 | [075904-sky-light-web-pairs-phone-webgl2-rider-forest-noon.jpg](075904-sky-light-web-pairs-phone-webgl2-rider-forest-noon.jpg) |
| 07:59:04 | [075904-sky-light-web-pairs-phone-webgl2-rider-forest-overcast.jpg](075904-sky-light-web-pairs-phone-webgl2-rider-forest-overcast.jpg) |
| 07:59:04 | [075904-sky-light-web-pairs-phone-webgl2-rider-snow-noon.jpg](075904-sky-light-web-pairs-phone-webgl2-rider-snow-noon.jpg) |
| 07:59:33 | [075933-perf-tx5-ab2-road9-1920x1080-frames.png](075933-perf-tx5-ab2-road9-1920x1080-frames.png) |
| 08:02:23 | [080223-perf-tx5-ab2-road9-2560x1440-frames.png](080223-perf-tx5-ab2-road9-2560x1440-frames.png) |
| 08:05:16 | [080516-perf-tx5-ab2-ride7-1920x1080-frames.png](080516-perf-tx5-ab2-ride7-1920x1080-frames.png) |
| 08:08:14 | [080814-perf-tx5-ab2-ride7-2560x1440-frames.png](080814-perf-tx5-ab2-ride7-2560x1440-frames.png) |
| 08:11:29 | [081129-perf-tx5-ab3-ride7-1920x1080-frames.png](081129-perf-tx5-ab3-ride7-1920x1080-frames.png) |
| 08:14:28 | [081428-perf-tx5-ab3-ride7-2560x1440-frames.png](081428-perf-tx5-ab3-ride7-2560x1440-frames.png) |
| 08:36:09 | [083609-2026-12-24-tx5-tx5-web-r1-wood-100-flat.jpg](083609-2026-12-24-tx5-tx5-web-r1-wood-100-flat.jpg) |
| 08:37:14 | [083714-2026-12-24-tx5-tx5-web-r1-wood-100-textured.jpg](083714-2026-12-24-tx5-tx5-web-r1-wood-100-textured.jpg) |
| 08:38:26 | [083826-2026-12-24-tx5-tx5-web-r1-meadow-100-flat.jpg](083826-2026-12-24-tx5-tx5-web-r1-meadow-100-flat.jpg) |
| 08:39:36 | [083936-2026-12-24-tx5-tx5-web-r1-meadow-100-textured.jpg](083936-2026-12-24-tx5-tx5-web-r1-meadow-100-textured.jpg) |
| 08:40:44 | [084044-2026-12-24-tx5-tx5-web-r2-wood-off-flat.jpg](084044-2026-12-24-tx5-tx5-web-r2-wood-off-flat.jpg) |
| 08:41:56 | [084156-2026-12-24-tx5-tx5-web-r2-wood-off-textured.jpg](084156-2026-12-24-tx5-tx5-web-r2-wood-off-textured.jpg) |
| 08:43:22 | [084322-2026-12-24-tx5-tx5-web-r2-meadow-off-flat.jpg](084322-2026-12-24-tx5-tx5-web-r2-meadow-off-flat.jpg) |
| 08:45:01 | [084501-light-grid-bridge-dusk-after.png](084501-light-grid-bridge-dusk-after.png) |
| 08:45:01 | [084501-light-grid-bridge-dusk-before.png](084501-light-grid-bridge-dusk-before.png) |
| 08:45:01 | [084501-light-grid-bridge-noon-after.png](084501-light-grid-bridge-noon-after.png) |
| 08:45:01 | [084501-light-grid-bridge-noon-before.png](084501-light-grid-bridge-noon-before.png) |
| 08:45:01 | [084501-light-grid-forest-road-noon-after.png](084501-light-grid-forest-road-noon-after.png) |
| 08:45:01 | [084501-light-grid-forest-road-noon-before.png](084501-light-grid-forest-road-noon-before.png) |
| 08:45:01 | [084501-light-grid-forest-road-overcast-after.png](084501-light-grid-forest-road-overcast-after.png) |
| 08:45:01 | [084501-light-grid-forest-road-overcast-before.png](084501-light-grid-forest-road-overcast-before.png) |
| 08:45:01 | [084501-light-grid-gorge-noon-after.png](084501-light-grid-gorge-noon-after.png) |
| 08:45:01 | [084501-light-grid-gorge-noon-before.png](084501-light-grid-gorge-noon-before.png) |
| 08:45:01 | [084501-light-grid-meadow-dusk-after.png](084501-light-grid-meadow-dusk-after.png) |
| 08:45:01 | [084501-light-grid-meadow-dusk-before.png](084501-light-grid-meadow-dusk-before.png) |
| 08:45:01 | [084501-light-grid-meadow-noon-after.png](084501-light-grid-meadow-noon-after.png) |
| 08:45:01 | [084501-light-grid-meadow-noon-before.png](084501-light-grid-meadow-noon-before.png) |
| 08:45:01 | [084501-light-grid-old-street-evening-after.png](084501-light-grid-old-street-evening-after.png) |
| 08:45:01 | [084501-light-grid-old-street-evening-before.png](084501-light-grid-old-street-evening-before.png) |
| 08:45:01 | [084501-light-grid-old-street-noon-after.png](084501-light-grid-old-street-noon-after.png) |
| 08:45:01 | [084501-light-grid-old-street-noon-before.png](084501-light-grid-old-street-noon-before.png) |
| 08:45:01 | [084501-light-grid-ride-underpass-after.mp4](084501-light-grid-ride-underpass-after.mp4) |
| 08:45:01 | [084501-light-grid-ride-underpass-before.mp4](084501-light-grid-ride-underpass-before.mp4) |
| 08:45:01 | [084501-light-grid-street-morning-after.png](084501-light-grid-street-morning-after.png) |
| 08:45:01 | [084501-light-grid-street-morning-before.png](084501-light-grid-street-morning-before.png) |
| 08:45:01 | [084501-light-grid-street-noon-after.png](084501-light-grid-street-noon-after.png) |
| 08:45:01 | [084501-light-grid-street-noon-before.png](084501-light-grid-street-noon-before.png) |
| 08:45:01 | [084501-light-grid-tunnel-mouth-dusk-after.png](084501-light-grid-tunnel-mouth-dusk-after.png) |
| 08:45:01 | [084501-light-grid-tunnel-mouth-dusk-before.png](084501-light-grid-tunnel-mouth-dusk-before.png) |
| 08:45:01 | [084501-light-grid-tunnel-mouth-noon-after.png](084501-light-grid-tunnel-mouth-noon-after.png) |
| 08:45:01 | [084501-light-grid-tunnel-mouth-noon-before.png](084501-light-grid-tunnel-mouth-noon-before.png) |
| 08:45:01 | [084501-light-grid-tunnel-noon-after.png](084501-light-grid-tunnel-noon-after.png) |
| 08:45:01 | [084501-light-grid-web-bridge-after.png](084501-light-grid-web-bridge-after.png) |
| 08:45:01 | [084501-light-grid-web-bridge-before.png](084501-light-grid-web-bridge-before.png) |
| 08:45:02 | [084502-light-grid-bridge-dusk-compare.jpg](084502-light-grid-bridge-dusk-compare.jpg) |
| 08:45:03 | [084503-light-grid-bridge-noon-compare.jpg](084503-light-grid-bridge-noon-compare.jpg) |
| 08:45:03 | [084503-light-grid-forest-road-noon-compare.jpg](084503-light-grid-forest-road-noon-compare.jpg) |
| 08:45:03 | [084503-light-grid-forest-road-overcast-compare.jpg](084503-light-grid-forest-road-overcast-compare.jpg) |
| 08:45:04 | [084504-light-grid-gorge-noon-compare.jpg](084504-light-grid-gorge-noon-compare.jpg) |
| 08:45:04 | [084504-light-grid-meadow-dusk-compare.jpg](084504-light-grid-meadow-dusk-compare.jpg) |
| 08:45:05 | [084505-light-grid-meadow-noon-compare.jpg](084505-light-grid-meadow-noon-compare.jpg) |
| 08:45:05 | [084505-light-grid-old-street-evening-compare.jpg](084505-light-grid-old-street-evening-compare.jpg) |
| 08:45:06 | [084506-light-grid-old-street-noon-compare.jpg](084506-light-grid-old-street-noon-compare.jpg) |
| 08:45:06 | [084506-light-grid-street-morning-compare.jpg](084506-light-grid-street-morning-compare.jpg) |
| 08:45:07 | [084507-light-grid-street-noon-compare.jpg](084507-light-grid-street-noon-compare.jpg) |
| 08:45:07 | [084507-light-grid-tunnel-mouth-dusk-compare.jpg](084507-light-grid-tunnel-mouth-dusk-compare.jpg) |
| 08:45:08 | [084508-light-grid-tunnel-mouth-noon-compare.jpg](084508-light-grid-tunnel-mouth-noon-compare.jpg) |
| 08:45:08 | [084508-light-grid-tunnel-noon-compare.jpg](084508-light-grid-tunnel-noon-compare.jpg) |
| 08:45:09 | [084509-light-grid-web-bridge-compare.jpg](084509-light-grid-web-bridge-compare.jpg) |
| 08:45:48 | [084548-2026-12-24-tx5-tx5-web-r3-wood-100-flat.jpg](084548-2026-12-24-tx5-tx5-web-r3-wood-100-flat.jpg) |
| 08:45:51 | [084551-light-grid-ride-underpass-compare.mp4](084551-light-grid-ride-underpass-compare.mp4) |
| 08:46:09 | [084609-light-grid-ride-underpass-before-small.mp4](084609-light-grid-ride-underpass-before-small.mp4) |
| 08:46:28 | [084628-light-grid-ride-underpass-after-small.mp4](084628-light-grid-ride-underpass-after-small.mp4) |
| 08:46:51 | [084651-2026-12-24-tx5-tx5-web-r3-wood-100-textured.jpg](084651-2026-12-24-tx5-tx5-web-r3-wood-100-textured.jpg) |
| 08:48:15 | [084815-2026-12-24-tx5-tx5-web-r3-meadow-100-flat.jpg](084815-2026-12-24-tx5-tx5-web-r3-meadow-100-flat.jpg) |
| 08:50:50 | [085050-look-tx29a-4-base-bf-near-noon.jpg](085050-look-tx29a-4-base-bf-near-noon.jpg) |
| 08:50:57 | [085057-2026-12-24-tx5-tx5-web-r4-wood-off-flat.jpg](085057-2026-12-24-tx5-tx5-web-r4-wood-off-flat.jpg) |
| 08:51:15 | [085115-look-tx29a-4-base-bf-near-low.jpg](085115-look-tx29a-4-base-bf-near-low.jpg) |
| 08:51:40 | [085140-look-tx29a-4-base-bf-dark-near-noon.jpg](085140-look-tx29a-4-base-bf-dark-near-noon.jpg) |
| 08:52:02 | [085202-2026-12-24-tx5-tx5-web-r4-wood-off-textured.jpg](085202-2026-12-24-tx5-tx5-web-r4-wood-off-textured.jpg) |
| 08:52:04 | [085204-look-tx29a-4-base-li-near-noon.jpg](085204-look-tx29a-4-base-li-near-noon.jpg) |
| 08:52:30 | [085230-look-tx29a-4-base-li-near-low.jpg](085230-look-tx29a-4-base-li-near-low.jpg) |
| 08:52:55 | [085255-look-tx29a-4-base-li-near-rain.jpg](085255-look-tx29a-4-base-li-near-rain.jpg) |
| 08:53:20 | [085320-2026-12-24-tx5-tx5-web-r4-meadow-off-flat.jpg](085320-2026-12-24-tx5-tx5-web-r4-meadow-off-flat.jpg) |
| 08:53:20 | [085320-look-tx29a-4-base-li-near-night.jpg](085320-look-tx29a-4-base-li-near-night.jpg) |
| 08:53:45 | [085345-look-tx29a-4-base-li-chalet-near-noon.jpg](085345-look-tx29a-4-base-li-chalet-near-noon.jpg) |
| 08:54:09 | [085409-look-tx29a-4-base-ad-near-noon.jpg](085409-look-tx29a-4-base-ad-near-noon.jpg) |
| 08:54:28 | [085428-2026-12-24-tx5-tx5-web-r4-meadow-off-textured.jpg](085428-2026-12-24-tx5-tx5-web-r4-meadow-off-textured.jpg) |
| 08:54:34 | [085434-look-tx29a-4-base-tf-near-noon.jpg](085434-look-tx29a-4-base-tf-near-noon.jpg) |
| 08:54:58 | [085458-look-tx29a-4-base-tf-near-night.jpg](085458-look-tx29a-4-base-tf-near-night.jpg) |
| 08:55:08 | [085508-2026-12-24-tx5-final-web-phone-meadow-0.jpg](085508-2026-12-24-tx5-final-web-phone-meadow-0.jpg) |
| 08:55:08 | [085508-2026-12-24-tx5-final-web-phone-meadow-100.jpg](085508-2026-12-24-tx5-final-web-phone-meadow-100.jpg) |
| 08:55:08 | [085508-2026-12-24-tx5-final-web-phone-meadow-compare.jpg](085508-2026-12-24-tx5-final-web-phone-meadow-compare.jpg) |
| 08:55:27 | [085527-look-tx29a-4-base-rhine-near-noon.jpg](085527-look-tx29a-4-base-rhine-near-noon.jpg) |
| 08:55:52 | [085552-look-tx29a-4-base-bf-street-noon.jpg](085552-look-tx29a-4-base-bf-street-noon.jpg) |
| 08:56:18 | [085618-look-tx29a-4-base-bf-street-low.jpg](085618-look-tx29a-4-base-bf-street-low.jpg) |
| 08:56:43 | [085643-look-tx29a-4-base-li-street-noon.jpg](085643-look-tx29a-4-base-li-street-noon.jpg) |
| 08:57:09 | [085709-look-tx29a-4-base-li-street-low.jpg](085709-look-tx29a-4-base-li-street-low.jpg) |
| 08:57:35 | [085735-look-tx29a-4-base-li-street-rain.jpg](085735-look-tx29a-4-base-li-street-rain.jpg) |
| 08:58:01 | [085801-look-tx29a-4-base-li-street-night.jpg](085801-look-tx29a-4-base-li-street-night.jpg) |
| 08:58:29 | [085829-look-tx29a-4-base-li-side-noon.jpg](085829-look-tx29a-4-base-li-side-noon.jpg) |
| 08:58:57 | [085857-look-tx29a-4-base-ad-street-noon.jpg](085857-look-tx29a-4-base-ad-street-noon.jpg) |
| 08:59:24 | [085924-look-tx29a-4-base-tf-street-noon.jpg](085924-look-tx29a-4-base-tf-street-noon.jpg) |
| 08:59:51 | [085951-look-tx29a-4-base-tf-street-rain.jpg](085951-look-tx29a-4-base-tf-street-rain.jpg) |
| 09:00:23 | [090023-look-tx29a-4-base-rhine-street-noon.jpg](090023-look-tx29a-4-base-rhine-street-noon.jpg) |
| 09:00:47 | [090047-look-tx29a-4-base-ride-li.jpg](090047-look-tx29a-4-base-ride-li.jpg) |
| 09:01:05 | [090105-look-tx29a-4-base-ride-li.mp4](090105-look-tx29a-4-base-ride-li.mp4) |
| 09:17:23 | [091723-look-tx29a-4-head-bf-near-noon.jpg](091723-look-tx29a-4-head-bf-near-noon.jpg) |
| 09:17:49 | [091749-look-tx29a-4-head-bf-near-low.jpg](091749-look-tx29a-4-head-bf-near-low.jpg) |
| 09:18:14 | [091814-look-tx29a-4-head-bf-dark-near-noon.jpg](091814-look-tx29a-4-head-bf-dark-near-noon.jpg) |
| 09:18:42 | [091842-look-tx29a-4-head-li-near-noon.jpg](091842-look-tx29a-4-head-li-near-noon.jpg) |
| 09:19:09 | [091909-look-tx29a-4-head-li-near-low.jpg](091909-look-tx29a-4-head-li-near-low.jpg) |
| 09:19:33 | [091933-look-tx29a-4-head-li-near-rain.jpg](091933-look-tx29a-4-head-li-near-rain.jpg) |
| 09:19:58 | [091958-look-tx29a-4-head-li-near-night.jpg](091958-look-tx29a-4-head-li-near-night.jpg) |
| 09:20:23 | [092023-look-tx29a-4-head-li-chalet-near-noon.jpg](092023-look-tx29a-4-head-li-chalet-near-noon.jpg) |
| 09:20:46 | [092046-look-tx29a-4-head-ad-near-noon.jpg](092046-look-tx29a-4-head-ad-near-noon.jpg) |
| 09:21:11 | [092111-look-tx29a-4-head-tf-near-noon.jpg](092111-look-tx29a-4-head-tf-near-noon.jpg) |
| 09:21:35 | [092135-look-tx29a-4-head-tf-near-night.jpg](092135-look-tx29a-4-head-tf-near-night.jpg) |
| 09:22:02 | [092202-look-tx29a-4-head-rhine-near-noon.jpg](092202-look-tx29a-4-head-rhine-near-noon.jpg) |
| 09:22:27 | [092227-look-tx29a-4-head-bf-street-noon.jpg](092227-look-tx29a-4-head-bf-street-noon.jpg) |
| 09:22:53 | [092253-look-tx29a-4-head-bf-street-low.jpg](092253-look-tx29a-4-head-bf-street-low.jpg) |
| 09:23:18 | [092318-look-tx29a-4-head-li-street-noon.jpg](092318-look-tx29a-4-head-li-street-noon.jpg) |
| 09:23:44 | [092344-look-tx29a-4-head-li-street-low.jpg](092344-look-tx29a-4-head-li-street-low.jpg) |
| 09:24:08 | [092408-look-tx29a-4-head-li-street-rain.jpg](092408-look-tx29a-4-head-li-street-rain.jpg) |
| 09:24:32 | [092432-look-tx29a-4-head-li-street-night.jpg](092432-look-tx29a-4-head-li-street-night.jpg) |
| 09:24:57 | [092457-look-tx29a-4-head-li-side-noon.jpg](092457-look-tx29a-4-head-li-side-noon.jpg) |
| 09:25:21 | [092521-look-tx29a-4-head-ad-street-noon.jpg](092521-look-tx29a-4-head-ad-street-noon.jpg) |
| 09:25:46 | [092546-look-tx29a-4-head-tf-street-noon.jpg](092546-look-tx29a-4-head-tf-street-noon.jpg) |
| 09:26:12 | [092612-look-tx29a-4-head-tf-street-rain.jpg](092612-look-tx29a-4-head-tf-street-rain.jpg) |
| 09:26:40 | [092640-look-tx29a-4-head-rhine-street-noon.jpg](092640-look-tx29a-4-head-rhine-street-noon.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-calendar-select.jpg](092701-fix-web-checks-web-base-web-calendar-select.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-calendar.jpg](092701-fix-web-checks-web-base-web-calendar.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-console.jpg](092701-fix-web-checks-web-base-web-console.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-damage-crash.jpg](092701-fix-web-checks-web-base-web-damage-crash.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-damage-fresh.jpg](092701-fix-web-checks-web-base-web-damage-fresh.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-devices-collapsed.jpg](092701-fix-web-checks-web-base-web-devices-collapsed.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-devices-expanded.jpg](092701-fix-web-checks-web-base-web-devices-expanded.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-downloads-OCW-2026-12-24-09-28-50.jpg](092701-fix-web-checks-web-base-web-downloads-OCW-2026-12-24-09-28-50.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-downloads-OCW-2026-12-24-09-28-54.jpg](092701-fix-web-checks-web-base-web-downloads-OCW-2026-12-24-09-28-54.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-downloads-ocw-2026-12-24-09-29-24.webm](092701-fix-web-checks-web-base-web-downloads-ocw-2026-12-24-09-29-24.webm) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-gamepad.jpg](092701-fix-web-checks-web-base-web-gamepad.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-gps.jpg](092701-fix-web-checks-web-base-web-gps.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-history-delete.jpg](092701-fix-web-checks-web-base-web-history-delete.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-history-ride-file.jpg](092701-fix-web-checks-web-base-web-history-ride-file.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-history-ride-map.jpg](092701-fix-web-checks-web-base-web-history-ride-map.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-hud.jpg](092701-fix-web-checks-web-base-web-hud.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-input-mapping-capture.jpg](092701-fix-web-checks-web-base-web-input-mapping-capture.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-input-mapping-junctions.jpg](092701-fix-web-checks-web-base-web-input-mapping-junctions.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-input-mapping-swapped.jpg](092701-fix-web-checks-web-base-web-input-mapping-swapped.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-input-mapping.jpg](092701-fix-web-checks-web-base-web-input-mapping.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-join.jpg](092701-fix-web-checks-web-base-web-join.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-menu.jpg](092701-fix-web-checks-web-base-web-menu.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-pad-camera-after.jpg](092701-fix-web-checks-web-base-web-pad-camera-after.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-pad-camera-before.jpg](092701-fix-web-checks-web-base-web-pad-camera-before.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-photo-key-preview.jpg](092701-fix-web-checks-web-base-web-photo-key-preview.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-photo-preview.jpg](092701-fix-web-checks-web-base-web-photo-preview.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-ride.jpg](092701-fix-web-checks-web-base-web-ride.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-riders.jpg](092701-fix-web-checks-web-base-web-riders.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-settings.jpg](092701-fix-web-checks-web-base-web-settings.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-strava-recording-downloaded.jpg](092701-fix-web-checks-web-base-web-strava-recording-downloaded.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-strava-recording-saved-to-folder.jpg](092701-fix-web-checks-web-base-web-strava-recording-saved-to-folder.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-strava-recording.jpg](092701-fix-web-checks-web-base-web-strava-recording.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-strava-row.jpg](092701-fix-web-checks-web-base-web-strava-row.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-strava-steps.jpg](092701-fix-web-checks-web-base-web-strava-steps.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-touch-hints.jpg](092701-fix-web-checks-web-base-web-touch-hints.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-touch-hold.jpg](092701-fix-web-checks-web-base-web-touch-hold.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-unicorn-flight.jpg](092701-fix-web-checks-web-base-web-unicorn-flight.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-unicorn-inspect.jpg](092701-fix-web-checks-web-base-web-unicorn-inspect.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-unicorn-menu.jpg](092701-fix-web-checks-web-base-web-unicorn-menu.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-weather.jpg](092701-fix-web-checks-web-base-web-weather.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web-workout-map.jpg](092701-fix-web-checks-web-base-web-workout-map.jpg) |
| 09:27:01 | [092701-fix-web-checks-web-base-web.jpg](092701-fix-web-checks-web-base-web.jpg) |
| 09:27:08 | [092708-look-tx29a-4-head-ride-li.jpg](092708-look-tx29a-4-head-ride-li.jpg) |
| 09:27:24 | [092724-look-tx29a-4-head-ride-li.mp4](092724-look-tx29a-4-head-ride-li.mp4) |
| 09:27:36 | [092736-look-tx29a-4-diff-ad-near-noon-base.jpg](092736-look-tx29a-4-diff-ad-near-noon-base.jpg) |
| 09:27:36 | [092736-look-tx29a-4-diff-ad-near-noon-head.jpg](092736-look-tx29a-4-diff-ad-near-noon-head.jpg) |
| 09:27:36 | [092736-look-tx29a-4-diff-ad-near-noon-heat.jpg](092736-look-tx29a-4-diff-ad-near-noon-heat.jpg) |
| 09:27:36 | [092736-look-tx29a-4-diff-ad-near-noon-joined.jpg](092736-look-tx29a-4-diff-ad-near-noon-joined.jpg) |
| 09:27:39 | [092739-look-tx29a-4-diff-ad-street-noon-base.jpg](092739-look-tx29a-4-diff-ad-street-noon-base.jpg) |
| 09:27:39 | [092739-look-tx29a-4-diff-ad-street-noon-head.jpg](092739-look-tx29a-4-diff-ad-street-noon-head.jpg) |
| 09:27:39 | [092739-look-tx29a-4-diff-ad-street-noon-heat.jpg](092739-look-tx29a-4-diff-ad-street-noon-heat.jpg) |
| 09:27:39 | [092739-look-tx29a-4-diff-ad-street-noon-joined.jpg](092739-look-tx29a-4-diff-ad-street-noon-joined.jpg) |
| 09:27:42 | [092742-look-tx29a-4-diff-bf-dark-near-noon-base.jpg](092742-look-tx29a-4-diff-bf-dark-near-noon-base.jpg) |
| 09:27:42 | [092742-look-tx29a-4-diff-bf-dark-near-noon-head.jpg](092742-look-tx29a-4-diff-bf-dark-near-noon-head.jpg) |
| 09:27:42 | [092742-look-tx29a-4-diff-bf-dark-near-noon-heat.jpg](092742-look-tx29a-4-diff-bf-dark-near-noon-heat.jpg) |
| 09:27:42 | [092742-look-tx29a-4-diff-bf-dark-near-noon-joined.jpg](092742-look-tx29a-4-diff-bf-dark-near-noon-joined.jpg) |
| 09:27:45 | [092745-look-tx29a-4-diff-bf-near-low-base.jpg](092745-look-tx29a-4-diff-bf-near-low-base.jpg) |
| 09:27:45 | [092745-look-tx29a-4-diff-bf-near-low-head.jpg](092745-look-tx29a-4-diff-bf-near-low-head.jpg) |
| 09:27:45 | [092745-look-tx29a-4-diff-bf-near-low-heat.jpg](092745-look-tx29a-4-diff-bf-near-low-heat.jpg) |
| 09:27:45 | [092745-look-tx29a-4-diff-bf-near-low-joined.jpg](092745-look-tx29a-4-diff-bf-near-low-joined.jpg) |
| 09:27:47 | [092747-look-tx29a-4-diff-bf-near-noon-base.jpg](092747-look-tx29a-4-diff-bf-near-noon-base.jpg) |
| 09:27:47 | [092747-look-tx29a-4-diff-bf-near-noon-head.jpg](092747-look-tx29a-4-diff-bf-near-noon-head.jpg) |
| 09:27:47 | [092747-look-tx29a-4-diff-bf-near-noon-heat.jpg](092747-look-tx29a-4-diff-bf-near-noon-heat.jpg) |
| 09:27:47 | [092747-look-tx29a-4-diff-bf-near-noon-joined.jpg](092747-look-tx29a-4-diff-bf-near-noon-joined.jpg) |
| 09:27:50 | [092750-look-tx29a-4-diff-bf-street-low-base.jpg](092750-look-tx29a-4-diff-bf-street-low-base.jpg) |
| 09:27:50 | [092750-look-tx29a-4-diff-bf-street-low-head.jpg](092750-look-tx29a-4-diff-bf-street-low-head.jpg) |
| 09:27:50 | [092750-look-tx29a-4-diff-bf-street-low-heat.jpg](092750-look-tx29a-4-diff-bf-street-low-heat.jpg) |
| 09:27:50 | [092750-look-tx29a-4-diff-bf-street-low-joined.jpg](092750-look-tx29a-4-diff-bf-street-low-joined.jpg) |
| 09:27:52 | [092752-look-tx29a-4-diff-bf-street-noon-base.jpg](092752-look-tx29a-4-diff-bf-street-noon-base.jpg) |
| 09:27:52 | [092752-look-tx29a-4-diff-bf-street-noon-head.jpg](092752-look-tx29a-4-diff-bf-street-noon-head.jpg) |
| 09:27:52 | [092752-look-tx29a-4-diff-bf-street-noon-heat.jpg](092752-look-tx29a-4-diff-bf-street-noon-heat.jpg) |
| 09:27:53 | [092753-look-tx29a-4-diff-bf-street-noon-joined.jpg](092753-look-tx29a-4-diff-bf-street-noon-joined.jpg) |
| 09:27:55 | [092755-look-tx29a-4-diff-li-chalet-near-noon-base.jpg](092755-look-tx29a-4-diff-li-chalet-near-noon-base.jpg) |
| 09:27:55 | [092755-look-tx29a-4-diff-li-chalet-near-noon-head.jpg](092755-look-tx29a-4-diff-li-chalet-near-noon-head.jpg) |
| 09:27:55 | [092755-look-tx29a-4-diff-li-chalet-near-noon-heat.jpg](092755-look-tx29a-4-diff-li-chalet-near-noon-heat.jpg) |
| 09:27:55 | [092755-look-tx29a-4-diff-li-chalet-near-noon-joined.jpg](092755-look-tx29a-4-diff-li-chalet-near-noon-joined.jpg) |
| 09:27:58 | [092758-look-tx29a-4-diff-li-near-low-base.jpg](092758-look-tx29a-4-diff-li-near-low-base.jpg) |
| 09:27:58 | [092758-look-tx29a-4-diff-li-near-low-head.jpg](092758-look-tx29a-4-diff-li-near-low-head.jpg) |
| 09:27:58 | [092758-look-tx29a-4-diff-li-near-low-heat.jpg](092758-look-tx29a-4-diff-li-near-low-heat.jpg) |
| 09:27:58 | [092758-look-tx29a-4-diff-li-near-low-joined.jpg](092758-look-tx29a-4-diff-li-near-low-joined.jpg) |
| 09:28:01 | [092801-look-tx29a-4-diff-li-near-night-base.jpg](092801-look-tx29a-4-diff-li-near-night-base.jpg) |
| 09:28:01 | [092801-look-tx29a-4-diff-li-near-night-head.jpg](092801-look-tx29a-4-diff-li-near-night-head.jpg) |
| 09:28:01 | [092801-look-tx29a-4-diff-li-near-night-heat.jpg](092801-look-tx29a-4-diff-li-near-night-heat.jpg) |
| 09:28:01 | [092801-look-tx29a-4-diff-li-near-night-joined.jpg](092801-look-tx29a-4-diff-li-near-night-joined.jpg) |
| 09:28:04 | [092804-look-tx29a-4-diff-li-near-noon-base.jpg](092804-look-tx29a-4-diff-li-near-noon-base.jpg) |
| 09:28:04 | [092804-look-tx29a-4-diff-li-near-noon-head.jpg](092804-look-tx29a-4-diff-li-near-noon-head.jpg) |
| 09:28:04 | [092804-look-tx29a-4-diff-li-near-noon-heat.jpg](092804-look-tx29a-4-diff-li-near-noon-heat.jpg) |
| 09:28:04 | [092804-look-tx29a-4-diff-li-near-noon-joined.jpg](092804-look-tx29a-4-diff-li-near-noon-joined.jpg) |
| 09:28:07 | [092807-look-tx29a-4-diff-li-near-rain-base.jpg](092807-look-tx29a-4-diff-li-near-rain-base.jpg) |
| 09:28:07 | [092807-look-tx29a-4-diff-li-near-rain-head.jpg](092807-look-tx29a-4-diff-li-near-rain-head.jpg) |
| 09:28:07 | [092807-look-tx29a-4-diff-li-near-rain-heat.jpg](092807-look-tx29a-4-diff-li-near-rain-heat.jpg) |
| 09:28:07 | [092807-look-tx29a-4-diff-li-near-rain-joined.jpg](092807-look-tx29a-4-diff-li-near-rain-joined.jpg) |
| 09:28:10 | [092810-look-tx29a-4-diff-li-side-noon-base.jpg](092810-look-tx29a-4-diff-li-side-noon-base.jpg) |
| 09:28:10 | [092810-look-tx29a-4-diff-li-side-noon-head.jpg](092810-look-tx29a-4-diff-li-side-noon-head.jpg) |
| 09:28:10 | [092810-look-tx29a-4-diff-li-side-noon-heat.jpg](092810-look-tx29a-4-diff-li-side-noon-heat.jpg) |
| 09:28:10 | [092810-look-tx29a-4-diff-li-side-noon-joined.jpg](092810-look-tx29a-4-diff-li-side-noon-joined.jpg) |
| 09:28:13 | [092813-look-tx29a-4-diff-li-street-low-base.jpg](092813-look-tx29a-4-diff-li-street-low-base.jpg) |
| 09:28:13 | [092813-look-tx29a-4-diff-li-street-low-head.jpg](092813-look-tx29a-4-diff-li-street-low-head.jpg) |
| 09:28:13 | [092813-look-tx29a-4-diff-li-street-low-heat.jpg](092813-look-tx29a-4-diff-li-street-low-heat.jpg) |
| 09:28:13 | [092813-look-tx29a-4-diff-li-street-low-joined.jpg](092813-look-tx29a-4-diff-li-street-low-joined.jpg) |
| 09:28:16 | [092816-look-tx29a-4-diff-li-street-night-base.jpg](092816-look-tx29a-4-diff-li-street-night-base.jpg) |
| 09:28:16 | [092816-look-tx29a-4-diff-li-street-night-head.jpg](092816-look-tx29a-4-diff-li-street-night-head.jpg) |
| 09:28:16 | [092816-look-tx29a-4-diff-li-street-night-heat.jpg](092816-look-tx29a-4-diff-li-street-night-heat.jpg) |
| 09:28:16 | [092816-look-tx29a-4-diff-li-street-night-joined.jpg](092816-look-tx29a-4-diff-li-street-night-joined.jpg) |
| 09:28:19 | [092819-look-tx29a-4-diff-li-street-noon-base.jpg](092819-look-tx29a-4-diff-li-street-noon-base.jpg) |
| 09:28:19 | [092819-look-tx29a-4-diff-li-street-noon-head.jpg](092819-look-tx29a-4-diff-li-street-noon-head.jpg) |
| 09:28:19 | [092819-look-tx29a-4-diff-li-street-noon-heat.jpg](092819-look-tx29a-4-diff-li-street-noon-heat.jpg) |
| 09:28:19 | [092819-look-tx29a-4-diff-li-street-noon-joined.jpg](092819-look-tx29a-4-diff-li-street-noon-joined.jpg) |
| 09:28:22 | [092822-look-tx29a-4-diff-li-street-rain-base.jpg](092822-look-tx29a-4-diff-li-street-rain-base.jpg) |
| 09:28:22 | [092822-look-tx29a-4-diff-li-street-rain-head.jpg](092822-look-tx29a-4-diff-li-street-rain-head.jpg) |
| 09:28:22 | [092822-look-tx29a-4-diff-li-street-rain-heat.jpg](092822-look-tx29a-4-diff-li-street-rain-heat.jpg) |
| 09:28:22 | [092822-look-tx29a-4-diff-li-street-rain-joined.jpg](092822-look-tx29a-4-diff-li-street-rain-joined.jpg) |
| 09:28:25 | [092825-look-tx29a-4-diff-rhine-near-noon-base.jpg](092825-look-tx29a-4-diff-rhine-near-noon-base.jpg) |
| 09:28:25 | [092825-look-tx29a-4-diff-rhine-near-noon-head.jpg](092825-look-tx29a-4-diff-rhine-near-noon-head.jpg) |
| 09:28:25 | [092825-look-tx29a-4-diff-rhine-near-noon-heat.jpg](092825-look-tx29a-4-diff-rhine-near-noon-heat.jpg) |
| 09:28:25 | [092825-look-tx29a-4-diff-rhine-near-noon-joined.jpg](092825-look-tx29a-4-diff-rhine-near-noon-joined.jpg) |
| 09:28:28 | [092828-look-tx29a-4-diff-rhine-street-noon-base.jpg](092828-look-tx29a-4-diff-rhine-street-noon-base.jpg) |
| 09:28:28 | [092828-look-tx29a-4-diff-rhine-street-noon-head.jpg](092828-look-tx29a-4-diff-rhine-street-noon-head.jpg) |
| 09:28:28 | [092828-look-tx29a-4-diff-rhine-street-noon-heat.jpg](092828-look-tx29a-4-diff-rhine-street-noon-heat.jpg) |
| 09:28:28 | [092828-look-tx29a-4-diff-rhine-street-noon-joined.jpg](092828-look-tx29a-4-diff-rhine-street-noon-joined.jpg) |
| 09:28:31 | [092831-look-tx29a-4-diff-tf-near-night-base.jpg](092831-look-tx29a-4-diff-tf-near-night-base.jpg) |
| 09:28:31 | [092831-look-tx29a-4-diff-tf-near-night-head.jpg](092831-look-tx29a-4-diff-tf-near-night-head.jpg) |
| 09:28:31 | [092831-look-tx29a-4-diff-tf-near-night-heat.jpg](092831-look-tx29a-4-diff-tf-near-night-heat.jpg) |
| 09:28:31 | [092831-look-tx29a-4-diff-tf-near-night-joined.jpg](092831-look-tx29a-4-diff-tf-near-night-joined.jpg) |
| 09:28:34 | [092834-look-tx29a-4-diff-tf-near-noon-base.jpg](092834-look-tx29a-4-diff-tf-near-noon-base.jpg) |
| 09:28:34 | [092834-look-tx29a-4-diff-tf-near-noon-head.jpg](092834-look-tx29a-4-diff-tf-near-noon-head.jpg) |
| 09:28:34 | [092834-look-tx29a-4-diff-tf-near-noon-heat.jpg](092834-look-tx29a-4-diff-tf-near-noon-heat.jpg) |
| 09:28:34 | [092834-look-tx29a-4-diff-tf-near-noon-joined.jpg](092834-look-tx29a-4-diff-tf-near-noon-joined.jpg) |
| 09:28:37 | [092837-look-tx29a-4-diff-tf-street-noon-base.jpg](092837-look-tx29a-4-diff-tf-street-noon-base.jpg) |
| 09:28:37 | [092837-look-tx29a-4-diff-tf-street-noon-head.jpg](092837-look-tx29a-4-diff-tf-street-noon-head.jpg) |
| 09:28:37 | [092837-look-tx29a-4-diff-tf-street-noon-heat.jpg](092837-look-tx29a-4-diff-tf-street-noon-heat.jpg) |
| 09:28:37 | [092837-look-tx29a-4-diff-tf-street-noon-joined.jpg](092837-look-tx29a-4-diff-tf-street-noon-joined.jpg) |
| 09:28:40 | [092840-look-tx29a-4-diff-tf-street-rain-base.jpg](092840-look-tx29a-4-diff-tf-street-rain-base.jpg) |
| 09:28:40 | [092840-look-tx29a-4-diff-tf-street-rain-head.jpg](092840-look-tx29a-4-diff-tf-street-rain-head.jpg) |
| 09:28:40 | [092840-look-tx29a-4-diff-tf-street-rain-heat.jpg](092840-look-tx29a-4-diff-tf-street-rain-heat.jpg) |
| 09:28:41 | [092841-look-tx29a-4-diff-tf-street-rain-joined.jpg](092841-look-tx29a-4-diff-tf-street-rain-joined.jpg) |
| 09:29:45 | [092945-stats-tx29a-b342313d1a6e-lane-frames.png](092945-stats-tx29a-b342313d1a6e-lane-frames.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden-note.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden-note.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-hidden.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-shown.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-controls-shown.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-end.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-end.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden-note.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-shown.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-controls-shown.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-end.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-end.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-left-handed.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-left-handed.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-devices-hr.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-devices-hr.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-settings.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-settings.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-touch-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-touch-off.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-world-traffic.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-menu.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-slower.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-landscape-slower.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-left-handed.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-left-handed.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-devices-hr.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-devices-hr.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-settings.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-settings.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-text-field.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-text-field.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-touch-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-touch-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-touch-off.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-touch-off.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-world-traffic.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu-world-traffic.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-menu.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-session.webm](093004-fix-web-checks-touch-base-web-touch-chromium-phone-session.webm) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-slower-virtual.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-slower-virtual.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-phone-slower.png](093004-fix-web-checks-touch-base-web-touch-chromium-phone-slower.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden-note.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden-note.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-hidden.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-shown.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-controls-shown.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-end.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-end.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden-note.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-shown.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-end.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-end.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-faster.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-faster.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-left-handed.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-left-handed.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-devices-hr.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-devices-hr.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-settings.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-touch-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-touch-off.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-world-traffic.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-menu.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-slower.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-landscape-slower.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-left-handed.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-left-handed.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-devices-hr.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-devices-hr.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-settings.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-settings.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-touch-controls.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-touch-controls.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-touch-off.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-touch-off.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-world-traffic.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu-world-traffic.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-menu.png) |
| 09:30:04 | [093004-fix-web-checks-touch-base-web-touch-chromium-tablet-slower.png](093004-fix-web-checks-touch-base-web-touch-chromium-tablet-slower.png) |
| 09:30:41 | [093041-stats-tx29a-ec55eeb9efd9-lane-frames.png](093041-stats-tx29a-ec55eeb9efd9-lane-frames.png) |
| 09:33:05 | [093305-perf-tx29a-2-1-b342313d1a6e-facade-frames.png](093305-perf-tx29a-2-1-b342313d1a6e-facade-frames.png) |
| 09:35:25 | [093525-perf-tx29a-2-1-b342313d1a6e-town-frames.png](093525-perf-tx29a-2-1-b342313d1a6e-town-frames.png) |
| 09:37:54 | [093754-perf-tx29a-2-1-b342313d1a6e-lane-frames.png](093754-perf-tx29a-2-1-b342313d1a6e-lane-frames.png) |
| 09:40:15 | [094015-perf-tx29a-2-1-ec55eeb9efd9-facade-frames.png](094015-perf-tx29a-2-1-ec55eeb9efd9-facade-frames.png) |
| 09:42:35 | [094235-perf-tx29a-2-1-ec55eeb9efd9-town-frames.png](094235-perf-tx29a-2-1-ec55eeb9efd9-town-frames.png) |
| 09:45:03 | [094503-perf-tx29a-2-1-ec55eeb9efd9-lane-frames.png](094503-perf-tx29a-2-1-ec55eeb9efd9-lane-frames.png) |
| 09:47:22 | [094722-perf-tx29a-2-2-b342313d1a6e-facade-frames.png](094722-perf-tx29a-2-2-b342313d1a6e-facade-frames.png) |
| 09:49:43 | [094943-perf-tx29a-2-2-b342313d1a6e-town-frames.png](094943-perf-tx29a-2-2-b342313d1a6e-town-frames.png) |
| 09:52:09 | [095209-perf-tx29a-2-2-b342313d1a6e-lane-frames.png](095209-perf-tx29a-2-2-b342313d1a6e-lane-frames.png) |
| 09:54:31 | [095431-perf-tx29a-2-2-ec55eeb9efd9-facade-frames.png](095431-perf-tx29a-2-2-ec55eeb9efd9-facade-frames.png) |
| 09:56:50 | [095650-perf-tx29a-2-2-ec55eeb9efd9-town-frames.png](095650-perf-tx29a-2-2-ec55eeb9efd9-town-frames.png) |
| 09:59:14 | [095914-perf-tx29a-2-2-ec55eeb9efd9-lane-frames.png](095914-perf-tx29a-2-2-ec55eeb9efd9-lane-frames.png) |
| 10:01:35 | [100135-perf-tx29a-2-3-b342313d1a6e-facade-frames.png](100135-perf-tx29a-2-3-b342313d1a6e-facade-frames.png) |
| 10:03:54 | [100354-perf-tx29a-2-3-b342313d1a6e-town-frames.png](100354-perf-tx29a-2-3-b342313d1a6e-town-frames.png) |
| 10:06:21 | [100621-perf-tx29a-2-3-b342313d1a6e-lane-frames.png](100621-perf-tx29a-2-3-b342313d1a6e-lane-frames.png) |
| 10:06:38 | [100638-light-grid-merged-build-bridge-dusk-after.png](100638-light-grid-merged-build-bridge-dusk-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-bridge-dusk-before.png](100638-light-grid-merged-build-bridge-dusk-before.png) |
| 10:06:38 | [100638-light-grid-merged-build-bridge-noon-after.png](100638-light-grid-merged-build-bridge-noon-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-bridge-noon-before.png](100638-light-grid-merged-build-bridge-noon-before.png) |
| 10:06:38 | [100638-light-grid-merged-build-forest-road-noon-after.png](100638-light-grid-merged-build-forest-road-noon-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-forest-road-noon-before.png](100638-light-grid-merged-build-forest-road-noon-before.png) |
| 10:06:38 | [100638-light-grid-merged-build-forest-road-overcast-after.png](100638-light-grid-merged-build-forest-road-overcast-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-forest-road-overcast-before.png](100638-light-grid-merged-build-forest-road-overcast-before.png) |
| 10:06:38 | [100638-light-grid-merged-build-tunnel-mouth-dusk-after.png](100638-light-grid-merged-build-tunnel-mouth-dusk-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-tunnel-mouth-dusk-before.png](100638-light-grid-merged-build-tunnel-mouth-dusk-before.png) |
| 10:06:38 | [100638-light-grid-merged-build-tunnel-mouth-noon-after.png](100638-light-grid-merged-build-tunnel-mouth-noon-after.png) |
| 10:06:38 | [100638-light-grid-merged-build-tunnel-mouth-noon-before.png](100638-light-grid-merged-build-tunnel-mouth-noon-before.png) |
| 10:08:40 | [100840-perf-tx29a-2-3-ec55eeb9efd9-facade-frames.png](100840-perf-tx29a-2-3-ec55eeb9efd9-facade-frames.png) |
| 10:11:00 | [101100-perf-tx29a-2-3-ec55eeb9efd9-town-frames.png](101100-perf-tx29a-2-3-ec55eeb9efd9-town-frames.png) |
| 10:13:23 | [101323-perf-tx29a-2-3-ec55eeb9efd9-lane-frames.png](101323-perf-tx29a-2-3-ec55eeb9efd9-lane-frames.png) |
| 10:14:08 | [101408-realism-tx29a-shutters-doors-ad-near-noon-joined.jpg](101408-realism-tx29a-shutters-doors-ad-near-noon-joined.jpg) |
| 10:14:08 | [101408-realism-tx29a-shutters-doors-ad-street-noon-joined.jpg](101408-realism-tx29a-shutters-doors-ad-street-noon-joined.jpg) |
| 10:14:08 | [101408-realism-tx29a-shutters-doors-bf-dark-near-noon-joined.jpg](101408-realism-tx29a-shutters-doors-bf-dark-near-noon-joined.jpg) |
| 10:14:08 | [101408-realism-tx29a-shutters-doors-bf-near-low-joined.jpg](101408-realism-tx29a-shutters-doors-bf-near-low-joined.jpg) |
| 10:14:09 | [101409-realism-tx29a-shutters-doors-bf-near-noon-joined.jpg](101409-realism-tx29a-shutters-doors-bf-near-noon-joined.jpg) |
| 10:14:09 | [101409-realism-tx29a-shutters-doors-bf-street-low-joined.jpg](101409-realism-tx29a-shutters-doors-bf-street-low-joined.jpg) |
| 10:14:09 | [101409-realism-tx29a-shutters-doors-bf-street-noon-joined.jpg](101409-realism-tx29a-shutters-doors-bf-street-noon-joined.jpg) |
| 10:14:09 | [101409-realism-tx29a-shutters-doors-li-chalet-near-noon-joined.jpg](101409-realism-tx29a-shutters-doors-li-chalet-near-noon-joined.jpg) |
| 10:14:09 | [101409-realism-tx29a-shutters-doors-li-near-low-joined.jpg](101409-realism-tx29a-shutters-doors-li-near-low-joined.jpg) |
| 10:14:10 | [101410-realism-tx29a-shutters-doors-li-near-night-joined.jpg](101410-realism-tx29a-shutters-doors-li-near-night-joined.jpg) |
| 10:14:10 | [101410-realism-tx29a-shutters-doors-li-near-noon-joined.jpg](101410-realism-tx29a-shutters-doors-li-near-noon-joined.jpg) |
| 10:14:10 | [101410-realism-tx29a-shutters-doors-li-near-rain-joined.jpg](101410-realism-tx29a-shutters-doors-li-near-rain-joined.jpg) |
| 10:14:10 | [101410-realism-tx29a-shutters-doors-li-side-noon-joined.jpg](101410-realism-tx29a-shutters-doors-li-side-noon-joined.jpg) |
| 10:14:10 | [101410-realism-tx29a-shutters-doors-li-street-low-joined.jpg](101410-realism-tx29a-shutters-doors-li-street-low-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-li-street-night-joined.jpg](101411-realism-tx29a-shutters-doors-li-street-night-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-li-street-noon-joined.jpg](101411-realism-tx29a-shutters-doors-li-street-noon-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-li-street-rain-joined.jpg](101411-realism-tx29a-shutters-doors-li-street-rain-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-rhine-near-noon-joined.jpg](101411-realism-tx29a-shutters-doors-rhine-near-noon-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-rhine-street-noon-joined.jpg](101411-realism-tx29a-shutters-doors-rhine-street-noon-joined.jpg) |
| 10:14:11 | [101411-realism-tx29a-shutters-doors-ride-li-joined.jpg](101411-realism-tx29a-shutters-doors-ride-li-joined.jpg) |
| 10:14:12 | [101412-realism-tx29a-shutters-doors-tf-near-night-joined.jpg](101412-realism-tx29a-shutters-doors-tf-near-night-joined.jpg) |
| 10:14:12 | [101412-realism-tx29a-shutters-doors-tf-near-noon-joined.jpg](101412-realism-tx29a-shutters-doors-tf-near-noon-joined.jpg) |
| 10:14:12 | [101412-realism-tx29a-shutters-doors-tf-street-noon-joined.jpg](101412-realism-tx29a-shutters-doors-tf-street-noon-joined.jpg) |
| 10:14:12 | [101412-realism-tx29a-shutters-doors-tf-street-rain-joined.jpg](101412-realism-tx29a-shutters-doors-tf-street-rain-joined.jpg) |
| 10:16:43 | [101643-2026-12-24-wall-beside-road-before-llorts-cycleway.jpg](101643-2026-12-24-wall-beside-road-before-llorts-cycleway.jpg) |
| 10:16:43 | [101643-2026-12-24-wall-beside-road-before-sant-julia-trunk.jpg](101643-2026-12-24-wall-beside-road-before-sant-julia-trunk.jpg) |
| 10:16:43 | [101643-2026-12-24-wall-beside-road-before-twin-carriageways.jpg](101643-2026-12-24-wall-beside-road-before-twin-carriageways.jpg) |
| 10:16:44 | [101644-2026-12-24-wall-beside-road-before-ride-llorts.mp4](101644-2026-12-24-wall-beside-road-before-ride-llorts.mp4) |
| 10:16:44 | [101644-2026-12-24-wall-beside-road-before-serrat-path.jpg](101644-2026-12-24-wall-beside-road-before-serrat-path.jpg) |
| 10:16:45 | [101645-2026-12-24-wall-beside-road-before-ride-twin.mp4](101645-2026-12-24-wall-beside-road-before-ride-twin.mp4) |
| 10:34:26 | [103426-2026-12-24-wall-beside-road-before-slip-road-south.jpg](103426-2026-12-24-wall-beside-road-before-slip-road-south.jpg) |
| 10:34:26 | [103426-2026-12-24-wall-beside-road-before-slip-road.jpg](103426-2026-12-24-wall-beside-road-before-slip-road.jpg) |
| 10:34:58 | [103458-realism-tx29a-shutters-doors-phone-liechtenstein-after.jpg](103458-realism-tx29a-shutters-doors-phone-liechtenstein-after.jpg) |
| 10:34:58 | [103458-realism-tx29a-shutters-doors-phone-tenerife-after.jpg](103458-realism-tx29a-shutters-doors-phone-tenerife-after.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-calendar-select.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-calendar-select.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-calendar.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-calendar.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-console.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-console.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-damage-crash.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-damage-crash.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-damage-fresh.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-damage-fresh.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-devices-collapsed.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-devices-collapsed.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-devices-expanded.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-devices-expanded.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-OCW-2026-12-24-11-00-40.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-OCW-2026-12-24-11-00-40.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-OCW-2026-12-24-11-00-44.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-OCW-2026-12-24-11-00-44.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-ocw-2026-12-24-11-01-10.webm](105901-leela-OCW-fix-web-checks-fwc-web-web-downloads-ocw-2026-12-24-11-01-10.webm) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-gamepad.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-gamepad.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-gps.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-gps.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-history-delete.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-history-delete.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-history-ride-file.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-history-ride-file.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-history-ride-map.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-history-ride-map.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-hud.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-hud.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-capture.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-capture.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-junctions.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-junctions.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-swapped.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping-swapped.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-input-mapping.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-join.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-join.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-menu.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-menu.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-pad-camera-after.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-pad-camera-after.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-pad-camera-before.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-pad-camera-before.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-photo-key-preview.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-photo-key-preview.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-photo-preview.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-photo-preview.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-ride.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-ride.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-riders.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-riders.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-settings.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-settings.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording-downloaded.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording-downloaded.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording-saved-to-folder.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording-saved-to-folder.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-strava-recording.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-strava-row.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-strava-row.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-strava-steps.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-strava-steps.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-touch-hints.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-touch-hints.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-touch-hold.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-touch-hold.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-flight.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-flight.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-inspect.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-inspect.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-menu.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-unicorn-menu.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-weather.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-weather.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web-workout-map.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web-workout-map.jpg) |
| 10:59:01 | [105901-leela-OCW-fix-web-checks-fwc-web-web.jpg](105901-leela-OCW-fix-web-checks-fwc-web-web.jpg) |
| 10:59:17 | [105917-realism-tx29a-shutters-doors-phone-liechtenstein-before.jpg](105917-realism-tx29a-shutters-doors-phone-liechtenstein-before.jpg) |
| 10:59:41 | [105941-panes-head1-ride-memory-liechtenstein-on-iphone.jpg](105941-panes-head1-ride-memory-liechtenstein-on-iphone.jpg) |
| 11:00:02 | [110002-panes-head1-at-01.jpg](110002-panes-head1-at-01.jpg) |
| 11:00:09 | [110009-panes-head1-at-02.jpg](110009-panes-head1-at-02.jpg) |
| 11:00:21 | [110021-panes-head1-at-03.jpg](110021-panes-head1-at-03.jpg) |
| 11:00:27 | [110027-panes-head1-at-04.jpg](110027-panes-head1-at-04.jpg) |
| 11:00:33 | [110033-panes-head1-at-05.jpg](110033-panes-head1-at-05.jpg) |
| 11:00:39 | [110039-panes-head1-at-06.jpg](110039-panes-head1-at-06.jpg) |
| 11:00:46 | [110046-panes-head1-at-07.jpg](110046-panes-head1-at-07.jpg) |
| 11:00:51 | [110051-panes-head1-at-08.jpg](110051-panes-head1-at-08.jpg) |
| 11:00:58 | [110058-panes-head1-at-09.jpg](110058-panes-head1-at-09.jpg) |
| 11:01:03 | [110103-panes-head1-at-10.jpg](110103-panes-head1-at-10.jpg) |
| 11:01:05 | [110105-panes-base1-ride-memory-liechtenstein-on-iphone.jpg](110105-panes-base1-ride-memory-liechtenstein-on-iphone.jpg) |
| 11:01:24 | [110124-panes-base1-at-01.jpg](110124-panes-base1-at-01.jpg) |
| 11:01:36 | [110136-panes-base1-at-03.jpg](110136-panes-base1-at-03.jpg) |
| 11:01:43 | [110143-panes-base1-at-04.jpg](110143-panes-base1-at-04.jpg) |
| 11:01:50 | [110150-panes-base1-at-05.jpg](110150-panes-base1-at-05.jpg) |
| 11:01:56 | [110156-panes-base1-at-06.jpg](110156-panes-base1-at-06.jpg) |
| 11:02:02 | [110202-panes-base1-at-07.jpg](110202-panes-base1-at-07.jpg) |
| 11:02:07 | [110207-panes-base1-at-08.jpg](110207-panes-base1-at-08.jpg) |
| 11:02:13 | [110213-panes-base1-at-09.jpg](110213-panes-base1-at-09.jpg) |
| 11:02:19 | [110219-panes-base1-at-10.jpg](110219-panes-base1-at-10.jpg) |
| 11:02:24 | [110224-panes-base1-at-11.jpg](110224-panes-base1-at-11.jpg) |
| 11:02:26 | [110226-panes-head2-ride-memory-liechtenstein-on-iphone.jpg](110226-panes-head2-ride-memory-liechtenstein-on-iphone.jpg) |
| 11:02:43 | [110243-panes-head2-at-01.jpg](110243-panes-head2-at-01.jpg) |
| 11:02:56 | [110256-panes-head2-at-03.jpg](110256-panes-head2-at-03.jpg) |
| 11:03:02 | [110302-panes-head2-at-04.jpg](110302-panes-head2-at-04.jpg) |
| 11:03:08 | [110308-panes-head2-at-05.jpg](110308-panes-head2-at-05.jpg) |
| 11:03:13 | [110313-panes-head2-at-06.jpg](110313-panes-head2-at-06.jpg) |
| 11:03:19 | [110319-panes-head2-at-07.jpg](110319-panes-head2-at-07.jpg) |
| 11:03:25 | [110325-panes-head2-at-08.jpg](110325-panes-head2-at-08.jpg) |
| 11:03:30 | [110330-panes-head2-at-09.jpg](110330-panes-head2-at-09.jpg) |
| 11:03:36 | [110336-panes-head2-at-10.jpg](110336-panes-head2-at-10.jpg) |
| 11:03:43 | [110343-panes-head2-at-11.jpg](110343-panes-head2-at-11.jpg) |
| 11:03:49 | [110349-panes-head2-at-12.jpg](110349-panes-head2-at-12.jpg) |
| 11:03:51 | [110351-panes-base2-ride-memory-liechtenstein-on-iphone.jpg](110351-panes-base2-ride-memory-liechtenstein-on-iphone.jpg) |
| 11:04:16 | [110416-panes-base2-at-01.jpg](110416-panes-base2-at-01.jpg) |
| 11:04:22 | [110422-panes-base2-at-02.jpg](110422-panes-base2-at-02.jpg) |
| 11:04:29 | [110429-panes-base2-at-03.jpg](110429-panes-base2-at-03.jpg) |
| 11:04:35 | [110435-panes-base2-at-04.jpg](110435-panes-base2-at-04.jpg) |
| 11:04:41 | [110441-panes-base2-at-05.jpg](110441-panes-base2-at-05.jpg) |
| 11:04:47 | [110447-panes-base2-at-06.jpg](110447-panes-base2-at-06.jpg) |
| 11:04:53 | [110453-panes-base2-at-07.jpg](110453-panes-base2-at-07.jpg) |
| 11:05:00 | [110500-panes-base2-at-08.jpg](110500-panes-base2-at-08.jpg) |
| 11:05:06 | [110506-panes-base2-at-09.jpg](110506-panes-base2-at-09.jpg) |
| 11:05:12 | [110512-panes-base2-at-10.jpg](110512-panes-base2-at-10.jpg) |
| 11:05:19 | [110519-panes-base2-at-11.jpg](110519-panes-base2-at-11.jpg) |
| 11:05:40 | [110540-realism-tx29a-shutters-doors-phone-liechtenstein-start-after.jpg](110540-realism-tx29a-shutters-doors-phone-liechtenstein-start-after.jpg) |
| 11:05:40 | [110540-realism-tx29a-shutters-doors-phone-liechtenstein-start-before.jpg](110540-realism-tx29a-shutters-doors-phone-liechtenstein-start-before.jpg) |
| 11:06:21 | [110621-2026-12-24-wall-beside-road-after-twin-carriageways.jpg](110621-2026-12-24-wall-beside-road-after-twin-carriageways.jpg) |
| 11:06:22 | [110622-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg](110622-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg) |
| 11:06:22 | [110622-2026-12-24-wall-beside-road-after-slip-road-south.jpg](110622-2026-12-24-wall-beside-road-after-slip-road-south.jpg) |
| 11:06:22 | [110622-2026-12-24-wall-beside-road-after-slip-road.jpg](110622-2026-12-24-wall-beside-road-after-slip-road.jpg) |
| 11:06:23 | [110623-2026-12-24-wall-beside-road-after-x-comb.jpg](110623-2026-12-24-wall-beside-road-after-x-comb.jpg) |
| 11:06:23 | [110623-2026-12-24-wall-beside-road-after-x-comb2.jpg](110623-2026-12-24-wall-beside-road-after-x-comb2.jpg) |
| 11:06:24 | [110624-2026-12-24-wall-beside-road-after-ride-llorts.mp4](110624-2026-12-24-wall-beside-road-after-ride-llorts.mp4) |
| 11:06:24 | [110624-2026-12-24-wall-beside-road-after-ride-twin.mp4](110624-2026-12-24-wall-beside-road-after-ride-twin.mp4) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-calendar-select.jpg](111228-2026-12-24-fix-web-checks-web-web-calendar-select.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-calendar.jpg](111228-2026-12-24-fix-web-checks-web-web-calendar.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-console.jpg](111228-2026-12-24-fix-web-checks-web-web-console.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-damage-crash.jpg](111228-2026-12-24-fix-web-checks-web-web-damage-crash.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-damage-fresh.jpg](111228-2026-12-24-fix-web-checks-web-web-damage-fresh.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-devices-collapsed.jpg](111228-2026-12-24-fix-web-checks-web-web-devices-collapsed.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-devices-expanded.jpg](111228-2026-12-24-fix-web-checks-web-web-devices-expanded.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-downloads-OCW-2026-12-24-11-14-00.jpg](111228-2026-12-24-fix-web-checks-web-web-downloads-OCW-2026-12-24-11-14-00.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-downloads-OCW-2026-12-24-11-14-04.jpg](111228-2026-12-24-fix-web-checks-web-web-downloads-OCW-2026-12-24-11-14-04.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-downloads-ocw-2026-12-24-11-14-31.webm](111228-2026-12-24-fix-web-checks-web-web-downloads-ocw-2026-12-24-11-14-31.webm) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-gamepad.jpg](111228-2026-12-24-fix-web-checks-web-web-gamepad.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-gps.jpg](111228-2026-12-24-fix-web-checks-web-web-gps.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-history-delete.jpg](111228-2026-12-24-fix-web-checks-web-web-history-delete.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-history-ride-file.jpg](111228-2026-12-24-fix-web-checks-web-web-history-ride-file.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-history-ride-map.jpg](111228-2026-12-24-fix-web-checks-web-web-history-ride-map.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-hud.jpg](111228-2026-12-24-fix-web-checks-web-web-hud.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-input-mapping-capture.jpg](111228-2026-12-24-fix-web-checks-web-web-input-mapping-capture.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-input-mapping-junctions.jpg](111228-2026-12-24-fix-web-checks-web-web-input-mapping-junctions.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-input-mapping-swapped.jpg](111228-2026-12-24-fix-web-checks-web-web-input-mapping-swapped.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-input-mapping.jpg](111228-2026-12-24-fix-web-checks-web-web-input-mapping.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-join.jpg](111228-2026-12-24-fix-web-checks-web-web-join.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-menu.jpg](111228-2026-12-24-fix-web-checks-web-web-menu.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-pad-camera-after.jpg](111228-2026-12-24-fix-web-checks-web-web-pad-camera-after.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-pad-camera-before.jpg](111228-2026-12-24-fix-web-checks-web-web-pad-camera-before.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-photo-key-preview.jpg](111228-2026-12-24-fix-web-checks-web-web-photo-key-preview.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-photo-preview.jpg](111228-2026-12-24-fix-web-checks-web-web-photo-preview.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-ride.jpg](111228-2026-12-24-fix-web-checks-web-web-ride.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-riders.jpg](111228-2026-12-24-fix-web-checks-web-web-riders.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-settings.jpg](111228-2026-12-24-fix-web-checks-web-web-settings.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-strava-recording-downloaded.jpg](111228-2026-12-24-fix-web-checks-web-web-strava-recording-downloaded.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-strava-recording-saved-to-folder.jpg](111228-2026-12-24-fix-web-checks-web-web-strava-recording-saved-to-folder.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-strava-recording.jpg](111228-2026-12-24-fix-web-checks-web-web-strava-recording.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-strava-row.jpg](111228-2026-12-24-fix-web-checks-web-web-strava-row.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-strava-steps.jpg](111228-2026-12-24-fix-web-checks-web-web-strava-steps.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-touch-hints.jpg](111228-2026-12-24-fix-web-checks-web-web-touch-hints.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-touch-hold.jpg](111228-2026-12-24-fix-web-checks-web-web-touch-hold.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-unicorn-flight.jpg](111228-2026-12-24-fix-web-checks-web-web-unicorn-flight.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-unicorn-inspect.jpg](111228-2026-12-24-fix-web-checks-web-web-unicorn-inspect.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-unicorn-menu.jpg](111228-2026-12-24-fix-web-checks-web-web-unicorn-menu.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-weather.jpg](111228-2026-12-24-fix-web-checks-web-web-weather.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web-workout-map.jpg](111228-2026-12-24-fix-web-checks-web-web-workout-map.jpg) |
| 11:12:28 | [111228-2026-12-24-fix-web-checks-web-web.jpg](111228-2026-12-24-fix-web-checks-web-web.jpg) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-landscape-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-text-field.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-text-field.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-session.webm](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-session.webm) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-slower-virtual.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-slower-virtual.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-phone-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-chromium-tablet-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-landscape-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-text-field.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-text-field.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-session.webm](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-session.webm) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-slower-virtual.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-slower-virtual.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-phone-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-shown.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-end.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-end.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-faster.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-left-handed.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-left-handed.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-devices-hr.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-devices-hr.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-settings.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-settings.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-touch-controls.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-touch-off.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-world-traffic.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-menu.png) |
| 11:15:05 | [111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-slower.png](111505-2026-12-24-fix-web-checks-touch-web-touch-webkit-tablet-slower.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-bare-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-budget-helmet-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-bare-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-casual-helmet-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-bare-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-retro-helmet-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-bare-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-shield-half-helmet-three-quarter.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-front.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-front.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-side.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-side.png) |
| 11:15:58 | [111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-three-quarter.png](111558-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-bare-three-quarter.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-front.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-front.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-side.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-side.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-three-quarter.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-bare-three-quarter.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-front.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-front.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-side.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-side.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-three-quarter.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-full-helmet-three-quarter.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-front.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-front.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-side.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-side.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-three-quarter.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-bare-three-quarter.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-front.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-front.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-side.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-side.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-three-quarter.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-shield-rimless-helmet-three-quarter.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-front.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-front.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-side.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-side.png) |
| 11:15:59 | [111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-three-quarter.png](111559-leela-OCW-cycling-sunglasses-gl-glasses-twin-half-helmet-three-quarter.png) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-calendar-select.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-calendar-select.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-calendar.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-calendar.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-console.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-console.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-damage-crash.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-damage-crash.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-damage-fresh.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-damage-fresh.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-devices-collapsed.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-devices-collapsed.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-devices-expanded.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-devices-expanded.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-OCW-2026-12-24-11-25-24.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-OCW-2026-12-24-11-25-24.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-OCW-2026-12-24-11-25-28.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-OCW-2026-12-24-11-25-28.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-ocw-2026-12-24-11-25-55.webm](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-downloads-ocw-2026-12-24-11-25-55.webm) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-gamepad.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-gamepad.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-gps.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-gps.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-delete.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-delete.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-ride-file.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-ride-file.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-ride-map.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-history-ride-map.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-hud.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-hud.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-capture.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-capture.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-junctions.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-junctions.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-swapped.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping-swapped.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-input-mapping.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-join.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-join.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-menu.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-menu.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-pad-camera-after.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-pad-camera-after.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-pad-camera-before.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-pad-camera-before.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-photo-key-preview.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-photo-key-preview.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-photo-preview.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-photo-preview.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-ride.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-ride.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-riders.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-riders.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-settings.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-settings.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording-downloaded.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording-downloaded.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording-saved-to-folder.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-recording.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-row.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-row.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-steps.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-strava-steps.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-touch-hints.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-touch-hints.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-touch-hold.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-touch-hold.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-flight.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-flight.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-inspect.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-inspect.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-menu.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-unicorn-menu.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-weather.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-weather.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-workout-map.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2-workout-map.jpg) |
| 11:23:54 | [112354-2026-12-24-fix-web-checks-webgl2-web-webgl2.jpg](112354-2026-12-24-fix-web-checks-webgl2-web-webgl2.jpg) |
| 11:43:37 | [114337-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg](114337-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg) |
| 11:43:37 | [114337-2026-12-24-wall-beside-road-after-twin-carriageways.jpg](114337-2026-12-24-wall-beside-road-after-twin-carriageways.jpg) |
| 11:43:38 | [114338-2026-12-24-wall-beside-road-after-slip-road-south.jpg](114338-2026-12-24-wall-beside-road-after-slip-road-south.jpg) |
| 11:43:38 | [114338-2026-12-24-wall-beside-road-after-slip-road.jpg](114338-2026-12-24-wall-beside-road-after-slip-road.jpg) |
| 11:43:38 | [114338-2026-12-24-wall-beside-road-after-x-comb.jpg](114338-2026-12-24-wall-beside-road-after-x-comb.jpg) |
| 11:43:38 | [114338-2026-12-24-wall-beside-road-after-x-comb2.jpg](114338-2026-12-24-wall-beside-road-after-x-comb2.jpg) |
| 11:43:39 | [114339-2026-12-24-wall-beside-road-after-ride-llorts.mp4](114339-2026-12-24-wall-beside-road-after-ride-llorts.mp4) |
| 11:43:40 | [114340-2026-12-24-wall-beside-road-after-ride-twin.mp4](114340-2026-12-24-wall-beside-road-after-ride-twin.mp4) |
| 12:05:50 | [120550-light-grid-riders-raw-rider-bridge-noon-before.png](120550-light-grid-riders-raw-rider-bridge-noon-before.png) |
| 12:05:52 | [120552-light-grid-riders-raw-rider-bridge-noon-after.png](120552-light-grid-riders-raw-rider-bridge-noon-after.png) |
| 12:06:11 | [120611-light-grid-riders-raw-rider-bridge-dusk-before.png](120611-light-grid-riders-raw-rider-bridge-dusk-before.png) |
| 12:06:12 | [120612-light-grid-riders-raw-rider-bridge-dusk-after.png](120612-light-grid-riders-raw-rider-bridge-dusk-after.png) |
| 12:06:16 | [120616-light-grid-riders-raw-rider-bridge.jpg](120616-light-grid-riders-raw-rider-bridge.jpg) |
| 12:06:18 | [120618-light-grid-riders-raw-rider-bridge.mp4](120618-light-grid-riders-raw-rider-bridge.mp4) |
| 12:07:02 | [120702-light-grid-riders-raw-cars-bridge-noon-before.png](120702-light-grid-riders-raw-cars-bridge-noon-before.png) |
| 12:07:04 | [120704-light-grid-riders-raw-cars-bridge-noon-after.png](120704-light-grid-riders-raw-cars-bridge-noon-after.png) |
| 12:07:24 | [120724-light-grid-riders-raw-cars-bridge-dusk-before.png](120724-light-grid-riders-raw-cars-bridge-dusk-before.png) |
| 12:07:26 | [120726-light-grid-riders-raw-cars-bridge-dusk-after.png](120726-light-grid-riders-raw-cars-bridge-dusk-after.png) |
| 12:07:30 | [120730-light-grid-riders-raw-cars-bridge.jpg](120730-light-grid-riders-raw-cars-bridge.jpg) |
| 12:07:33 | [120733-light-grid-riders-raw-cars-bridge.mp4](120733-light-grid-riders-raw-cars-bridge.mp4) |
| 12:08:16 | [120816-2d14dfdd-dirty-shot-wayland-glasses-budget-front.jpg](120816-2d14dfdd-dirty-shot-wayland-glasses-budget-front.jpg) |
| 12:08:16 | [120816-light-grid-riders-raw-rider-street-morning-before.png](120816-light-grid-riders-raw-rider-street-morning-before.png) |
| 12:08:18 | [120818-light-grid-riders-raw-rider-street-morning-after.png](120818-light-grid-riders-raw-rider-street-morning-after.png) |
| 12:08:21 | [120821-light-grid-riders-raw-rider-street.jpg](120821-light-grid-riders-raw-rider-street.jpg) |
| 12:08:22 | [120822-light-grid-riders-raw-rider-street.mp4](120822-light-grid-riders-raw-rider-street.mp4) |
| 12:08:27 | [120827-2d14dfdd-dirty-shot-wayland-glasses-budget-threeq.jpg](120827-2d14dfdd-dirty-shot-wayland-glasses-budget-threeq.jpg) |
| 12:08:37 | [120837-2d14dfdd-dirty-shot-wayland-glasses-budget-side.jpg](120837-2d14dfdd-dirty-shot-wayland-glasses-budget-side.jpg) |
| 12:08:47 | [120847-2d14dfdd-dirty-shot-wayland-glasses-budget-before.jpg](120847-2d14dfdd-dirty-shot-wayland-glasses-budget-before.jpg) |
| 12:08:57 | [120857-2d14dfdd-dirty-shot-wayland-glasses-retro-front.jpg](120857-2d14dfdd-dirty-shot-wayland-glasses-retro-front.jpg) |
| 12:09:03 | [120903-light-grid-riders-raw-cars-street-morning-before.png](120903-light-grid-riders-raw-cars-street-morning-before.png) |
| 12:09:05 | [120905-light-grid-riders-raw-cars-street-morning-after.png](120905-light-grid-riders-raw-cars-street-morning-after.png) |
| 12:09:07 | [120907-2d14dfdd-dirty-shot-wayland-glasses-retro-threeq.jpg](120907-2d14dfdd-dirty-shot-wayland-glasses-retro-threeq.jpg) |
| 12:09:10 | [120910-light-grid-riders-raw-cars-street.jpg](120910-light-grid-riders-raw-cars-street.jpg) |
| 12:09:14 | [120914-light-grid-riders-raw-cars-street.mp4](120914-light-grid-riders-raw-cars-street.mp4) |
| 12:09:18 | [120918-2d14dfdd-dirty-shot-wayland-glasses-retro-side.jpg](120918-2d14dfdd-dirty-shot-wayland-glasses-retro-side.jpg) |
| 12:09:28 | [120928-2d14dfdd-dirty-shot-wayland-glasses-retro-before.jpg](120928-2d14dfdd-dirty-shot-wayland-glasses-retro-before.jpg) |
| 12:09:38 | [120938-2d14dfdd-dirty-shot-wayland-glasses-casual-front.jpg](120938-2d14dfdd-dirty-shot-wayland-glasses-casual-front.jpg) |
| 12:09:48 | [120948-2d14dfdd-dirty-shot-wayland-glasses-casual-threeq.jpg](120948-2d14dfdd-dirty-shot-wayland-glasses-casual-threeq.jpg) |
| 12:09:58 | [120958-2d14dfdd-dirty-shot-wayland-glasses-casual-side.jpg](120958-2d14dfdd-dirty-shot-wayland-glasses-casual-side.jpg) |
| 12:09:58 | [120958-light-grid-riders-raw-rider-forest-noon-before.png](120958-light-grid-riders-raw-rider-forest-noon-before.png) |
| 12:10:00 | [121000-light-grid-riders-raw-rider-forest-noon-after.png](121000-light-grid-riders-raw-rider-forest-noon-after.png) |
| 12:10:08 | [121008-2d14dfdd-dirty-shot-wayland-glasses-casual-before.jpg](121008-2d14dfdd-dirty-shot-wayland-glasses-casual-before.jpg) |
| 12:10:18 | [121018-2d14dfdd-dirty-shot-wayland-glasses-shield-half-front.jpg](121018-2d14dfdd-dirty-shot-wayland-glasses-shield-half-front.jpg) |
| 12:10:19 | [121019-light-grid-riders-raw-rider-forest-overcast-before.png](121019-light-grid-riders-raw-rider-forest-overcast-before.png) |
| 12:10:21 | [121021-light-grid-riders-raw-rider-forest-overcast-after.png](121021-light-grid-riders-raw-rider-forest-overcast-after.png) |
| 12:10:25 | [121025-light-grid-riders-raw-rider-forest.jpg](121025-light-grid-riders-raw-rider-forest.jpg) |
| 12:10:28 | [121028-2d14dfdd-dirty-shot-wayland-glasses-shield-half-threeq.jpg](121028-2d14dfdd-dirty-shot-wayland-glasses-shield-half-threeq.jpg) |
| 12:10:28 | [121028-light-grid-riders-raw-rider-forest.mp4](121028-light-grid-riders-raw-rider-forest.mp4) |
| 12:10:39 | [121039-2d14dfdd-dirty-shot-wayland-glasses-shield-half-side.jpg](121039-2d14dfdd-dirty-shot-wayland-glasses-shield-half-side.jpg) |
| 12:10:49 | [121049-2d14dfdd-dirty-shot-wayland-glasses-shield-half-before.jpg](121049-2d14dfdd-dirty-shot-wayland-glasses-shield-half-before.jpg) |
| 12:10:59 | [121059-2d14dfdd-dirty-shot-wayland-glasses-twin-half-front.jpg](121059-2d14dfdd-dirty-shot-wayland-glasses-twin-half-front.jpg) |
| 12:11:09 | [121109-2d14dfdd-dirty-shot-wayland-glasses-twin-half-threeq.jpg](121109-2d14dfdd-dirty-shot-wayland-glasses-twin-half-threeq.jpg) |
| 12:11:13 | [121113-light-grid-riders-raw-cars-forest-overcast-before.png](121113-light-grid-riders-raw-cars-forest-overcast-before.png) |
| 12:11:15 | [121115-light-grid-riders-raw-cars-forest-overcast-after.png](121115-light-grid-riders-raw-cars-forest-overcast-after.png) |
| 12:11:19 | [121119-2d14dfdd-dirty-shot-wayland-glasses-twin-half-side.jpg](121119-2d14dfdd-dirty-shot-wayland-glasses-twin-half-side.jpg) |
| 12:11:19 | [121119-light-grid-riders-raw-cars-forest.jpg](121119-light-grid-riders-raw-cars-forest.jpg) |
| 12:11:21 | [121121-light-grid-riders-raw-cars-forest.mp4](121121-light-grid-riders-raw-cars-forest.mp4) |
| 12:11:29 | [121129-2d14dfdd-dirty-shot-wayland-glasses-twin-half-before.jpg](121129-2d14dfdd-dirty-shot-wayland-glasses-twin-half-before.jpg) |
| 12:11:39 | [121139-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-front.jpg](121139-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-front.jpg) |
| 12:11:50 | [121150-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-threeq.jpg](121150-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-threeq.jpg) |
| 12:12:00 | [121200-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-side.jpg](121200-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-side.jpg) |
| 12:12:02 | [121202-light-grid-riders-raw-rider-tunnel-mouth-noon-before.png](121202-light-grid-riders-raw-rider-tunnel-mouth-noon-before.png) |
| 12:12:03 | [121203-light-grid-riders-raw-rider-tunnel-mouth-noon-after.png](121203-light-grid-riders-raw-rider-tunnel-mouth-noon-after.png) |
| 12:12:10 | [121210-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-before.jpg](121210-2d14dfdd-dirty-shot-wayland-glasses-shield-rimless-before.jpg) |
| 12:12:20 | [121220-2d14dfdd-dirty-shot-wayland-glasses-shield-full-front.jpg](121220-2d14dfdd-dirty-shot-wayland-glasses-shield-full-front.jpg) |
| 12:12:24 | [121224-light-grid-riders-raw-rider-tunnel-mouth-dusk-before.png](121224-light-grid-riders-raw-rider-tunnel-mouth-dusk-before.png) |
| 12:12:26 | [121226-light-grid-riders-raw-rider-tunnel-mouth-dusk-after.png](121226-light-grid-riders-raw-rider-tunnel-mouth-dusk-after.png) |
| 12:12:29 | [121229-light-grid-riders-raw-rider-tunnel-mouth.jpg](121229-light-grid-riders-raw-rider-tunnel-mouth.jpg) |
| 12:12:30 | [121230-2d14dfdd-dirty-shot-wayland-glasses-shield-full-threeq.jpg](121230-2d14dfdd-dirty-shot-wayland-glasses-shield-full-threeq.jpg) |
| 12:12:31 | [121231-light-grid-riders-raw-rider-tunnel-mouth.mp4](121231-light-grid-riders-raw-rider-tunnel-mouth.mp4) |
| 12:12:40 | [121240-2d14dfdd-dirty-shot-wayland-glasses-shield-full-side.jpg](121240-2d14dfdd-dirty-shot-wayland-glasses-shield-full-side.jpg) |
| 12:12:52 | [121252-2d14dfdd-dirty-shot-wayland-glasses-shield-full-before.jpg](121252-2d14dfdd-dirty-shot-wayland-glasses-shield-full-before.jpg) |
| 12:13:06 | [121306-2d14dfdd-dirty-shot-wayland-glasses-picker.jpg](121306-2d14dfdd-dirty-shot-wayland-glasses-picker.jpg) |
| 12:13:08 | [121308-light-grid-riders-raw-rider-tunnel-noon-before.png](121308-light-grid-riders-raw-rider-tunnel-noon-before.png) |
| 12:13:10 | [121310-light-grid-riders-raw-rider-tunnel-noon-after.png](121310-light-grid-riders-raw-rider-tunnel-noon-after.png) |
| 12:13:12 | [121312-light-grid-riders-raw-rider-tunnel.jpg](121312-light-grid-riders-raw-rider-tunnel.jpg) |
| 12:13:14 | [121314-light-grid-riders-raw-rider-tunnel.mp4](121314-light-grid-riders-raw-rider-tunnel.mp4) |
| 12:13:19 | [121319-2d14dfdd-dirty-shot-wayland-glasses-picker-worn.jpg](121319-2d14dfdd-dirty-shot-wayland-glasses-picker-worn.jpg) |
| 12:13:32 | [121332-2d14dfdd-dirty-shot-wayland-glasses-frame-picker.jpg](121332-2d14dfdd-dirty-shot-wayland-glasses-frame-picker.jpg) |
| 12:13:44 | [121344-2d14dfdd-dirty-shot-wayland-glasses-ride.jpg](121344-2d14dfdd-dirty-shot-wayland-glasses-ride.jpg) |
| 12:13:54 | [121354-light-grid-riders-raw-cars-tunnel-noon-before.png](121354-light-grid-riders-raw-cars-tunnel-noon-before.png) |
| 12:13:56 | [121356-light-grid-riders-raw-cars-tunnel-noon-after.png](121356-light-grid-riders-raw-cars-tunnel-noon-after.png) |
| 12:13:59 | [121359-light-grid-riders-raw-cars-tunnel.jpg](121359-light-grid-riders-raw-cars-tunnel.jpg) |
| 12:14:00 | [121400-light-grid-riders-raw-cars-tunnel.mp4](121400-light-grid-riders-raw-cars-tunnel.mp4) |
| 12:14:28 | [121428-2d14dfdd-dirty-video-wayland-glasses-ride.jpg](121428-2d14dfdd-dirty-video-wayland-glasses-ride.jpg) |
| 12:14:28 | [121428-2d14dfdd-dirty-video-wayland-glasses-ride.mp4](121428-2d14dfdd-dirty-video-wayland-glasses-ride.mp4) |
| 12:16:11 | [121611-light-grid-riders-raw-rider-open-noon-before.png](121611-light-grid-riders-raw-rider-open-noon-before.png) |
| 12:16:13 | [121613-light-grid-riders-raw-rider-open-noon-after.png](121613-light-grid-riders-raw-rider-open-noon-after.png) |
| 12:16:16 | [121616-light-grid-riders-raw-rider-open.jpg](121616-light-grid-riders-raw-rider-open.jpg) |
| 12:16:17 | [121617-light-grid-riders-raw-rider-open.mp4](121617-light-grid-riders-raw-rider-open.mp4) |
| 12:16:28 | [121628-glasses-two-other.jpg](121628-glasses-two-other.jpg) |
| 12:16:51 | [121651-light-grid-riders-raw-cars-open-noon-before.png](121651-light-grid-riders-raw-cars-open-noon-before.png) |
| 12:16:53 | [121653-light-grid-riders-raw-cars-open-noon-after.png](121653-light-grid-riders-raw-cars-open-noon-after.png) |
| 12:16:56 | [121656-light-grid-riders-raw-cars-open.jpg](121656-light-grid-riders-raw-cars-open.jpg) |
| 12:16:57 | [121657-light-grid-riders-raw-cars-open.mp4](121657-light-grid-riders-raw-cars-open.mp4) |
| 12:16:58 | [121658-light-grid-riders-cars-bridge-dusk-after.png](121658-light-grid-riders-cars-bridge-dusk-after.png) |
| 12:16:59 | [121659-light-grid-riders-cars-bridge-dusk-before.png](121659-light-grid-riders-cars-bridge-dusk-before.png) |
| 12:16:59 | [121659-light-grid-riders-cars-bridge-noon-after.png](121659-light-grid-riders-cars-bridge-noon-after.png) |
| 12:17:00 | [121700-light-grid-riders-cars-bridge-noon-before.png](121700-light-grid-riders-cars-bridge-noon-before.png) |
| 12:17:00 | [121700-light-grid-riders-cars-forest-overcast-after.png](121700-light-grid-riders-cars-forest-overcast-after.png) |
| 12:17:01 | [121701-light-grid-riders-cars-forest-overcast-before.png](121701-light-grid-riders-cars-forest-overcast-before.png) |
| 12:17:01 | [121701-light-grid-riders-cars-open-noon-after.png](121701-light-grid-riders-cars-open-noon-after.png) |
| 12:17:02 | [121702-light-grid-riders-cars-open-noon-before.png](121702-light-grid-riders-cars-open-noon-before.png) |
| 12:17:02 | [121702-light-grid-riders-cars-street-morning-after.png](121702-light-grid-riders-cars-street-morning-after.png) |
| 12:17:03 | [121703-light-grid-riders-cars-street-morning-before.png](121703-light-grid-riders-cars-street-morning-before.png) |
| 12:17:03 | [121703-light-grid-riders-cars-tunnel-noon-after.png](121703-light-grid-riders-cars-tunnel-noon-after.png) |
| 12:17:07 | [121707-light-grid-riders-rider-bridge-dusk-after.png](121707-light-grid-riders-rider-bridge-dusk-after.png) |
| 12:17:07 | [121707-light-grid-riders-rider-bridge-dusk-before.png](121707-light-grid-riders-rider-bridge-dusk-before.png) |
| 12:17:08 | [121708-light-grid-riders-rider-bridge-noon-after.png](121708-light-grid-riders-rider-bridge-noon-after.png) |
| 12:17:08 | [121708-light-grid-riders-rider-bridge-noon-before.png](121708-light-grid-riders-rider-bridge-noon-before.png) |
| 12:17:09 | [121709-light-grid-riders-rider-forest-noon-after.png](121709-light-grid-riders-rider-forest-noon-after.png) |
| 12:17:09 | [121709-light-grid-riders-rider-forest-noon-before.png](121709-light-grid-riders-rider-forest-noon-before.png) |
| 12:17:10 | [121710-light-grid-riders-rider-forest-overcast-after.png](121710-light-grid-riders-rider-forest-overcast-after.png) |
| 12:17:10 | [121710-light-grid-riders-rider-forest-overcast-before.png](121710-light-grid-riders-rider-forest-overcast-before.png) |
| 12:17:11 | [121711-light-grid-riders-rider-open-noon-after.png](121711-light-grid-riders-rider-open-noon-after.png) |
| 12:17:11 | [121711-light-grid-riders-rider-open-noon-before.png](121711-light-grid-riders-rider-open-noon-before.png) |
| 12:17:12 | [121712-light-grid-riders-rider-street-morning-after.png](121712-light-grid-riders-rider-street-morning-after.png) |
| 12:17:12 | [121712-light-grid-riders-rider-street-morning-before.png](121712-light-grid-riders-rider-street-morning-before.png) |
| 12:17:13 | [121713-light-grid-riders-rider-tunnel-mouth-dusk-after.png](121713-light-grid-riders-rider-tunnel-mouth-dusk-after.png) |
| 12:17:14 | [121714-light-grid-riders-rider-tunnel-mouth-dusk-before.png](121714-light-grid-riders-rider-tunnel-mouth-dusk-before.png) |
| 12:17:14 | [121714-light-grid-riders-rider-tunnel-mouth-noon-after.png](121714-light-grid-riders-rider-tunnel-mouth-noon-after.png) |
| 12:17:14 | [121714-light-grid-riders-rider-tunnel-mouth-noon-before.png](121714-light-grid-riders-rider-tunnel-mouth-noon-before.png) |
| 12:17:15 | [121715-light-grid-riders-rider-tunnel-noon-after.png](121715-light-grid-riders-rider-tunnel-noon-after.png) |
| 12:17:16 | [121716-light-grid-riders-rider-tunnel-noon-before.png](121716-light-grid-riders-rider-tunnel-noon-before.png) |
| 12:18:15 | [121815-2026-12-24-sunglasses-glasses-budget-before-after.jpg](121815-2026-12-24-sunglasses-glasses-budget-before-after.jpg) |
| 12:18:16 | [121816-2026-12-24-sunglasses-glasses-casual-before-after.jpg](121816-2026-12-24-sunglasses-glasses-casual-before-after.jpg) |
| 12:18:16 | [121816-2026-12-24-sunglasses-glasses-retro-before-after.jpg](121816-2026-12-24-sunglasses-glasses-retro-before-after.jpg) |
| 12:18:16 | [121816-2026-12-24-sunglasses-glasses-shield-half-before-after.jpg](121816-2026-12-24-sunglasses-glasses-shield-half-before-after.jpg) |
| 12:18:17 | [121817-2026-12-24-sunglasses-glasses-shield-full-before-after.jpg](121817-2026-12-24-sunglasses-glasses-shield-full-before-after.jpg) |
| 12:18:17 | [121817-2026-12-24-sunglasses-glasses-shield-rimless-before-after.jpg](121817-2026-12-24-sunglasses-glasses-shield-rimless-before-after.jpg) |
| 12:18:17 | [121817-2026-12-24-sunglasses-glasses-twin-half-before-after.jpg](121817-2026-12-24-sunglasses-glasses-twin-half-before-after.jpg) |
| 12:19:33 | [121933-light-grid-riders-ride-raw-ride-underpass-before.jpg](121933-light-grid-riders-ride-raw-ride-underpass-before.jpg) |
| 12:20:07 | [122007-light-grid-riders-ride-raw-ride-underpass-before.mp4](122007-light-grid-riders-ride-raw-ride-underpass-before.mp4) |
| 12:21:32 | [122132-light-grid-riders-ride-raw-ride-underpass-after.jpg](122132-light-grid-riders-ride-raw-ride-underpass-after.jpg) |
| 12:22:23 | [122223-light-grid-riders-ride-raw-ride-underpass-after.mp4](122223-light-grid-riders-ride-raw-ride-underpass-after.mp4) |
| 12:34:36 | [123436-2026-12-24-imperial-before.jpg](123436-2026-12-24-imperial-before.jpg) |
| 12:38:00 | [123800-light-grid-gallery-raw-rider-tunnel-mouth-noon-before.png](123800-light-grid-gallery-raw-rider-tunnel-mouth-noon-before.png) |
| 12:38:02 | [123802-light-grid-gallery-raw-rider-tunnel-mouth-noon-after.png](123802-light-grid-gallery-raw-rider-tunnel-mouth-noon-after.png) |
| 12:38:05 | [123805-stats-tx29a-merged-lane-frames.png](123805-stats-tx29a-merged-lane-frames.png) |
| 12:38:22 | [123822-light-grid-gallery-raw-rider-tunnel-mouth-dusk-before.png](123822-light-grid-gallery-raw-rider-tunnel-mouth-dusk-before.png) |
| 12:38:24 | [123824-light-grid-gallery-raw-rider-tunnel-mouth-dusk-after.png](123824-light-grid-gallery-raw-rider-tunnel-mouth-dusk-after.png) |
| 12:38:29 | [123829-light-grid-gallery-raw-rider-tunnel-mouth.jpg](123829-light-grid-gallery-raw-rider-tunnel-mouth.jpg) |
| 12:38:32 | [123832-light-grid-gallery-raw-rider-tunnel-mouth.mp4](123832-light-grid-gallery-raw-rider-tunnel-mouth.mp4) |
| 12:38:47 | [123847-realism-tx29a-shutters-doors-phone-liechtenstein-merged.jpg](123847-realism-tx29a-shutters-doors-phone-liechtenstein-merged.jpg) |
| 12:40:09 | [124009-light-grid-gallery-rider-tunnel-mouth-dusk-after.png](124009-light-grid-gallery-rider-tunnel-mouth-dusk-after.png) |
| 12:40:09 | [124009-light-grid-gallery-rider-tunnel-mouth-dusk-before.png](124009-light-grid-gallery-rider-tunnel-mouth-dusk-before.png) |
| 12:40:10 | [124010-light-grid-gallery-rider-tunnel-mouth-noon-after.png](124010-light-grid-gallery-rider-tunnel-mouth-noon-after.png) |
| 12:40:11 | [124011-light-grid-gallery-rider-tunnel-mouth-noon-before.png](124011-light-grid-gallery-rider-tunnel-mouth-noon-before.png) |
| 12:41:58 | [124158-2026-12-24-imperial-after.jpg](124158-2026-12-24-imperial-after.jpg) |
| 12:44:59 | [124459-marge-OCW-narrow-lower-road-nlr-after-ride-llorts.jpg](124459-marge-OCW-narrow-lower-road-nlr-after-ride-llorts.jpg) |
| 12:46:10 | [124610-marge-OCW-narrow-lower-road-nlr-after-ride-twin.jpg](124610-marge-OCW-narrow-lower-road-nlr-after-ride-twin.jpg) |
| 12:47:29 | [124729-2026-12-24-wall-beside-road-after-twin-carriageways.jpg](124729-2026-12-24-wall-beside-road-after-twin-carriageways.jpg) |
| 12:47:30 | [124730-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg](124730-2026-12-24-wall-beside-road-after-llorts-cycleway.jpg) |
| 12:47:30 | [124730-2026-12-24-wall-beside-road-after-slip-road-south.jpg](124730-2026-12-24-wall-beside-road-after-slip-road-south.jpg) |
| 12:47:30 | [124730-2026-12-24-wall-beside-road-after-slip-road.jpg](124730-2026-12-24-wall-beside-road-after-slip-road.jpg) |
| 12:47:30 | [124730-2026-12-24-wall-beside-road-after-x-comb.jpg](124730-2026-12-24-wall-beside-road-after-x-comb.jpg) |
| 12:47:30 | [124730-2026-12-24-wall-beside-road-after-x-comb2.jpg](124730-2026-12-24-wall-beside-road-after-x-comb2.jpg) |
| 12:47:31 | [124731-2026-12-24-wall-beside-road-after-ride-llorts.mp4](124731-2026-12-24-wall-beside-road-after-ride-llorts.mp4) |
| 12:47:32 | [124732-2026-12-24-wall-beside-road-after-ride-twin.mp4](124732-2026-12-24-wall-beside-road-after-ride-twin.mp4) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-dressing-room.jpg](124811-workshop-web-workshop-web-webgl2-dressing-room.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-from-account-mirror.jpg](124811-workshop-web-workshop-web-webgl2-from-account-mirror.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-garage.jpg](124811-workshop-web-workshop-web-webgl2-garage.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-go-ride-door.jpg](124811-workshop-web-workshop-web-webgl2-go-ride-door.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-jersey-designer.jpg](124811-workshop-web-workshop-web-webgl2-jersey-designer.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg](124811-workshop-web-workshop-web-webgl2-signed-in-mirror.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-signed-in-stand.jpg](124811-workshop-web-workshop-web-webgl2-signed-in-stand.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgl2-workshop.jpg](124811-workshop-web-workshop-web-webgl2-workshop.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-dressing-room.jpg](124811-workshop-web-workshop-web-webgpu-dressing-room.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-from-account-mirror.jpg](124811-workshop-web-workshop-web-webgpu-from-account-mirror.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-garage.jpg](124811-workshop-web-workshop-web-webgpu-garage.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-go-ride-door.jpg](124811-workshop-web-workshop-web-webgpu-go-ride-door.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-jersey-designer.jpg](124811-workshop-web-workshop-web-webgpu-jersey-designer.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg](124811-workshop-web-workshop-web-webgpu-signed-in-mirror.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-signed-in-stand.jpg](124811-workshop-web-workshop-web-webgpu-signed-in-stand.jpg) |
| 12:48:11 | [124811-workshop-web-workshop-web-webgpu-workshop.jpg](124811-workshop-web-workshop-web-webgpu-workshop.jpg) |
| 12:50:20 | [125020-light-grid-gallery-raw-gallery-noon-before.png](125020-light-grid-gallery-raw-gallery-noon-before.png) |
| 12:50:21 | [125021-light-grid-gallery-raw-gallery-noon-after.png](125021-light-grid-gallery-raw-gallery-noon-after.png) |
| 12:50:25 | [125025-light-grid-gallery-raw-gallery.jpg](125025-light-grid-gallery-raw-gallery.jpg) |
| 12:50:27 | [125027-light-grid-gallery-raw-gallery.mp4](125027-light-grid-gallery-raw-gallery.mp4) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses-bought.jpg](125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses-bought.jpg) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses-more.jpg](125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses-more.jpg) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses.jpg](125046-2026-12-24-sunglasses-workshop-app-webgl2-glasses.jpg) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses-bought.jpg](125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses-bought.jpg) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses-more.jpg](125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses-more.jpg) |
| 12:50:46 | [125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses.jpg](125046-2026-12-24-sunglasses-workshop-app-webgpu-glasses.jpg) |
| 12:50:59 | [125059-2026-12-24-sunglasses-two-riders-crop.jpg](125059-2026-12-24-sunglasses-two-riders-crop.jpg) |
| 12:50:59 | [125059-2026-12-24-sunglasses-two-riders.jpg](125059-2026-12-24-sunglasses-two-riders.jpg) |
| 12:51:08 | [125108-light-grid-gallery-raw-cars-gallery-noon-before.png](125108-light-grid-gallery-raw-cars-gallery-noon-before.png) |
| 12:51:10 | [125110-light-grid-gallery-raw-cars-gallery-noon-after.png](125110-light-grid-gallery-raw-cars-gallery-noon-after.png) |
| 12:51:13 | [125113-light-grid-gallery-raw-cars-gallery.jpg](125113-light-grid-gallery-raw-cars-gallery.jpg) |
| 12:51:15 | [125115-light-grid-gallery-raw-cars-gallery.mp4](125115-light-grid-gallery-raw-cars-gallery.mp4) |
| 12:51:16 | [125116-light-grid-gallery-cars-gallery-noon-after.png](125116-light-grid-gallery-cars-gallery-noon-after.png) |
| 12:51:16 | [125116-light-grid-gallery-cars-gallery-noon-before.png](125116-light-grid-gallery-cars-gallery-noon-before.png) |
| 12:51:17 | [125117-light-grid-gallery-gallery-noon-after.png](125117-light-grid-gallery-gallery-noon-after.png) |
| 12:51:17 | [125117-light-grid-gallery-gallery-noon-before.png](125117-light-grid-gallery-gallery-noon-before.png) |
| 12:58:39 | [125839-light-grid-gallery-raw-gallery-noon-before.png](125839-light-grid-gallery-raw-gallery-noon-before.png) |
| 12:58:41 | [125841-light-grid-gallery-raw-gallery-noon-after.png](125841-light-grid-gallery-raw-gallery-noon-after.png) |
| 12:58:44 | [125844-light-grid-gallery-raw-gallery.jpg](125844-light-grid-gallery-raw-gallery.jpg) |
| 12:58:45 | [125845-light-grid-gallery-raw-gallery.mp4](125845-light-grid-gallery-raw-gallery.mp4) |
| 12:59:20 | [125920-light-grid-gallery-raw-cars-gallery-noon-before.png](125920-light-grid-gallery-raw-cars-gallery-noon-before.png) |
| 12:59:22 | [125922-light-grid-gallery-raw-cars-gallery-noon-after.png](125922-light-grid-gallery-raw-cars-gallery-noon-after.png) |
| 12:59:25 | [125925-light-grid-gallery-raw-cars-gallery.jpg](125925-light-grid-gallery-raw-cars-gallery.jpg) |
| 12:59:26 | [125926-light-grid-gallery-cars-gallery-noon-after.png](125926-light-grid-gallery-cars-gallery-noon-after.png) |
| 12:59:26 | [125926-light-grid-gallery-raw-cars-gallery.mp4](125926-light-grid-gallery-raw-cars-gallery.mp4) |
| 12:59:27 | [125927-light-grid-gallery-cars-gallery-noon-before.png](125927-light-grid-gallery-cars-gallery-noon-before.png) |
| 12:59:27 | [125927-light-grid-gallery-gallery-noon-after.png](125927-light-grid-gallery-gallery-noon-after.png) |
| 12:59:28 | [125928-light-grid-gallery-gallery-noon-before.png](125928-light-grid-gallery-gallery-noon-before.png) |
| 13:01:09 | [130109-light-grid-riders-perf-1-ab-riders-town-frames.png](130109-light-grid-riders-perf-1-ab-riders-town-frames.png) |
| 13:07:46 | [130746-2026-12-24-wall-beside-road-joined-llorts-cycleway.jpg](130746-2026-12-24-wall-beside-road-joined-llorts-cycleway.jpg) |
| 13:07:46 | [130746-2026-12-24-wall-beside-road-joined-slip-road.jpg](130746-2026-12-24-wall-beside-road-joined-slip-road.jpg) |
| 13:07:46 | [130746-2026-12-24-wall-beside-road-joined-twin-carriageways.jpg](130746-2026-12-24-wall-beside-road-joined-twin-carriageways.jpg) |
| 13:07:47 | [130747-2026-12-24-wall-beside-road-joined-slip-road-south.jpg](130747-2026-12-24-wall-beside-road-joined-slip-road-south.jpg) |
| 13:07:54 | [130754-2026-12-24-wall-beside-road-before-ride-llorts-small.mp4](130754-2026-12-24-wall-beside-road-before-ride-llorts-small.mp4) |
| 13:08:02 | [130802-2026-12-24-wall-beside-road-after-ride-llorts-small.mp4](130802-2026-12-24-wall-beside-road-after-ride-llorts-small.mp4) |
| 13:08:10 | [130810-2026-12-24-wall-beside-road-before-ride-twin-small.mp4](130810-2026-12-24-wall-beside-road-before-ride-twin-small.mp4) |
| 13:08:18 | [130818-2026-12-24-wall-beside-road-after-ride-twin-small.mp4](130818-2026-12-24-wall-beside-road-after-ride-twin-small.mp4) |
| 13:13:37 | [131337-light-grid-riders-perf-1-ab-riders-close-frames.png](131337-light-grid-riders-perf-1-ab-riders-close-frames.png) |
| 13:15:45 | [131545-light-grid-riders-web-web-rider-bridge-before.png](131545-light-grid-riders-web-web-rider-bridge-before.png) |
| 13:16:12 | [131612-light-grid-riders-web-web-rider-bridge-after.png](131612-light-grid-riders-web-web-rider-bridge-after.png) |
| 13:18:04 | [131804-light-grid-riders-web-web-cars-forest-before.png](131804-light-grid-riders-web-web-cars-forest-before.png) |
| 13:18:30 | [131830-light-grid-riders-web-web-cars-forest-after.png](131830-light-grid-riders-web-web-cars-forest-after.png) |
| 13:23:04 | [132304-light-grid-workshop-raw-workshop-noon-before.png](132304-light-grid-workshop-raw-workshop-noon-before.png) |
| 13:23:06 | [132306-light-grid-workshop-raw-workshop-noon-after.png](132306-light-grid-workshop-raw-workshop-noon-after.png) |
| 13:23:09 | [132309-light-grid-workshop-raw-workshop.jpg](132309-light-grid-workshop-raw-workshop.jpg) |
| 13:23:10 | [132310-light-grid-workshop-raw-workshop.mp4](132310-light-grid-workshop-raw-workshop.mp4) |
| 13:23:11 | [132311-light-grid-workshop-workshop-noon-after.png](132311-light-grid-workshop-workshop-noon-after.png) |
| 13:23:11 | [132311-light-grid-workshop-workshop-noon-before.png](132311-light-grid-workshop-workshop-noon-before.png) |
| 13:25:28 | [132528-light-grid-riders-webgl2-web-rider-bridge-before.png](132528-light-grid-riders-webgl2-web-rider-bridge-before.png) |
| 13:25:55 | [132555-light-grid-riders-webgl2-web-rider-bridge-after.png](132555-light-grid-riders-webgl2-web-rider-bridge-after.png) |
| 13:26:05 | [132605-light-grid-riders-perf-2-ab-riders-town-frames.png](132605-light-grid-riders-perf-2-ab-riders-town-frames.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-bridge-dusk.png](132654-light-grid-riders-compare-cars-bridge-dusk.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-bridge-noon.png](132654-light-grid-riders-compare-cars-bridge-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-forest-overcast.png](132654-light-grid-riders-compare-cars-forest-overcast.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-open-noon.png](132654-light-grid-riders-compare-cars-open-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-street-morning.png](132654-light-grid-riders-compare-cars-street-morning.png) |
| 13:26:54 | [132654-light-grid-riders-compare-cars-tunnel-noon.png](132654-light-grid-riders-compare-cars-tunnel-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-bridge-dusk.png](132654-light-grid-riders-compare-rider-bridge-dusk.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-bridge-noon.png](132654-light-grid-riders-compare-rider-bridge-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-forest-noon.png](132654-light-grid-riders-compare-rider-forest-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-forest-overcast.png](132654-light-grid-riders-compare-rider-forest-overcast.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-open-noon.png](132654-light-grid-riders-compare-rider-open-noon.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-street-morning.png](132654-light-grid-riders-compare-rider-street-morning.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-tunnel-mouth-dusk.png](132654-light-grid-riders-compare-rider-tunnel-mouth-dusk.png) |
| 13:26:54 | [132654-light-grid-riders-compare-rider-tunnel-mouth-noon.png](132654-light-grid-riders-compare-rider-tunnel-mouth-noon.png) |
| 13:27:10 | [132710-light-grid-riders-ride-small-ride-underpass-before.mp4](132710-light-grid-riders-ride-small-ride-underpass-before.mp4) |
| 13:27:25 | [132725-light-grid-riders-ride-small-ride-underpass-after.mp4](132725-light-grid-riders-ride-small-ride-underpass-after.mp4) |
| 13:38:32 | [133832-light-grid-riders-perf-2-ab-riders-close-frames.png](133832-light-grid-riders-perf-2-ab-riders-close-frames.png) |
| 13:48:57 | [134857-look-explore1-head-plaster-wall.jpg](134857-look-explore1-head-plaster-wall.jpg) |
| 13:48:59 | [134859-look-explore1-head-plaster-wall.mp4](134859-look-explore1-head-plaster-wall.mp4) |
| 13:49:34 | [134934-look-explore1-head-plaster-wall2.jpg](134934-look-explore1-head-plaster-wall2.jpg) |
| 13:49:35 | [134935-look-explore1-head-plaster-wall2.mp4](134935-look-explore1-head-plaster-wall2.mp4) |
| 13:50:02 | [135002-look-explore1-head-timber-wall.jpg](135002-look-explore1-head-timber-wall.jpg) |
| 13:50:04 | [135004-look-explore1-head-timber-wall.mp4](135004-look-explore1-head-timber-wall.mp4) |
| 13:50:44 | [135044-look-explore1-head-timber-wall2.jpg](135044-look-explore1-head-timber-wall2.jpg) |
| 13:50:45 | [135045-look-explore1-head-timber-wall2.mp4](135045-look-explore1-head-timber-wall2.mp4) |
| 13:51:25 | [135125-look-explore1-head-stone-house-wall.jpg](135125-look-explore1-head-stone-house-wall.jpg) |
| 13:51:26 | [135126-look-explore1-head-stone-house-wall.mp4](135126-look-explore1-head-stone-house-wall.mp4) |
| 13:51:59 | [135159-look-explore1-head-stone-house-wall2.jpg](135159-look-explore1-head-stone-house-wall2.jpg) |
| 13:52:00 | [135200-look-explore1-head-stone-house-wall2.mp4](135200-look-explore1-head-stone-house-wall2.mp4) |
| 13:52:24 | [135224-look-explore1-head-stone-bridge-wall.jpg](135224-look-explore1-head-stone-bridge-wall.jpg) |
| 13:52:24 | [135224-look-explore1-head-stone-bridge-wall.mp4](135224-look-explore1-head-stone-bridge-wall.mp4) |
| 13:52:53 | [135253-look-explore1-head-stone-bridge-wall2.jpg](135253-look-explore1-head-stone-bridge-wall2.jpg) |
| 13:53:22 | [135322-look-explore1-head-cobbles-road.jpg](135322-look-explore1-head-cobbles-road.jpg) |
| 13:53:53 | [135353-look-explore1-head-cobbles-road2.jpg](135353-look-explore1-head-cobbles-road2.jpg) |
| 13:54:28 | [135428-look-explore1-head-asphalt-road.jpg](135428-look-explore1-head-asphalt-road.jpg) |
| 13:55:05 | [135505-look-explore1-head-asphalt-road2.jpg](135505-look-explore1-head-asphalt-road2.jpg) |
| 13:55:50 | [135550-look-explore1-head-gravel-road.jpg](135550-look-explore1-head-gravel-road.jpg) |
| 13:56:20 | [135620-look-explore1-head-gravel-road2.jpg](135620-look-explore1-head-gravel-road2.jpg) |
| 13:56:57 | [135657-look-explore1-head-gravel2-road.jpg](135657-look-explore1-head-gravel2-road.jpg) |
| 13:57:26 | [135726-look-explore1-head-gravel2-road2.jpg](135726-look-explore1-head-gravel2-road2.jpg) |
| 13:57:58 | [135758-look-explore1-head-wall-castle-wall.jpg](135758-look-explore1-head-wall-castle-wall.jpg) |
| 13:58:27 | [135827-look-explore1-head-wall-castle-wall2.jpg](135827-look-explore1-head-wall-castle-wall2.jpg) |
| 13:58:58 | [135858-look-explore1-head-lane-wall-wall.jpg](135858-look-explore1-head-lane-wall-wall.jpg) |
| 13:59:35 | [135935-look-explore1-head-lane-wall-wall2.jpg](135935-look-explore1-head-lane-wall-wall2.jpg) |
| 14:14:24 | [141424-sweep-stonehouse-0730.jpg](141424-sweep-stonehouse-0730.jpg) |
| 14:14:30 | [141430-sweep-stonehouse-0830.jpg](141430-sweep-stonehouse-0830.jpg) |
| 14:14:37 | [141437-sweep-stonehouse-0930.jpg](141437-sweep-stonehouse-0930.jpg) |
| 14:14:44 | [141444-sweep-stonehouse-1030.jpg](141444-sweep-stonehouse-1030.jpg) |
| 14:14:51 | [141451-sweep-stonehouse-1130.jpg](141451-sweep-stonehouse-1130.jpg) |
| 14:14:58 | [141458-sweep-stonehouse-1230.jpg](141458-sweep-stonehouse-1230.jpg) |
| 14:15:05 | [141505-sweep-stonehouse-1330.jpg](141505-sweep-stonehouse-1330.jpg) |
| 14:15:10 | [141510-sweep-end-stonehouse.jpg](141510-sweep-end-stonehouse.jpg) |
| 14:15:42 | [141542-sweep-bridge-l-0730.jpg](141542-sweep-bridge-l-0730.jpg) |
| 14:15:49 | [141549-sweep-bridge-l-0900.jpg](141549-sweep-bridge-l-0900.jpg) |
| 14:15:56 | [141556-sweep-bridge-l-1030.jpg](141556-sweep-bridge-l-1030.jpg) |
| 14:16:03 | [141603-sweep-bridge-l-1200.jpg](141603-sweep-bridge-l-1200.jpg) |
| 14:16:10 | [141610-sweep-bridge-l-1330.jpg](141610-sweep-bridge-l-1330.jpg) |
| 14:16:17 | [141617-sweep-bridge-l-1500.jpg](141617-sweep-bridge-l-1500.jpg) |
| 14:16:24 | [141624-sweep-bridge-l-1700.jpg](141624-sweep-bridge-l-1700.jpg) |
| 14:16:31 | [141631-sweep-bridge-l-1900.jpg](141631-sweep-bridge-l-1900.jpg) |
| 14:16:32 | [141632-sweep-end-bridge-l.jpg](141632-sweep-end-bridge-l.jpg) |
| 14:17:09 | [141709-sweep-bridge-r-0730.jpg](141709-sweep-bridge-r-0730.jpg) |
| 14:17:15 | [141715-sweep-bridge-r-0900.jpg](141715-sweep-bridge-r-0900.jpg) |
| 14:17:22 | [141722-sweep-bridge-r-1030.jpg](141722-sweep-bridge-r-1030.jpg) |
| 14:17:30 | [141730-sweep-bridge-r-1200.jpg](141730-sweep-bridge-r-1200.jpg) |
| 14:17:34 | [141734-sweep-end-bridge-r.jpg](141734-sweep-end-bridge-r.jpg) |
| 14:18:08 | [141808-sweep-plaster-1330.jpg](141808-sweep-plaster-1330.jpg) |
| 14:18:15 | [141815-sweep-plaster-1430.jpg](141815-sweep-plaster-1430.jpg) |
| 14:18:22 | [141822-sweep-plaster-1530.jpg](141822-sweep-plaster-1530.jpg) |
| 14:18:29 | [141829-sweep-plaster-1615.jpg](141829-sweep-plaster-1615.jpg) |
| 14:18:36 | [141836-sweep-plaster-1700.jpg](141836-sweep-plaster-1700.jpg) |
| 14:18:43 | [141843-sweep-end-plaster.jpg](141843-sweep-end-plaster.jpg) |
| 14:18:43 | [141843-sweep-plaster-1730.jpg](141843-sweep-plaster-1730.jpg) |
| 14:23:51 | [142351-sweep2-plaster-1430-0.jpg](142351-sweep2-plaster-1430-0.jpg) |
| 14:23:57 | [142357-sweep2-plaster-1430-1.jpg](142357-sweep2-plaster-1430-1.jpg) |
| 14:24:08 | [142408-sweep2-plaster-1700-0.jpg](142408-sweep2-plaster-1700-0.jpg) |
| 14:24:14 | [142414-sweep2-end-plaster.jpg](142414-sweep2-end-plaster.jpg) |
| 14:24:14 | [142414-sweep2-plaster-1700-1.jpg](142414-sweep2-plaster-1700-1.jpg) |
| 14:25:10 | [142510-sweep2-stonehouse-1030-0.jpg](142510-sweep2-stonehouse-1030-0.jpg) |
| 14:25:21 | [142521-sweep2-end-stonehouse.jpg](142521-sweep2-end-stonehouse.jpg) |
| 14:26:18 | [142618-sweep2-bridge-1700-0.jpg](142618-sweep2-bridge-1700-0.jpg) |
| 14:26:24 | [142624-sweep2-bridge-1700-1.jpg](142624-sweep2-bridge-1700-1.jpg) |
| 14:26:35 | [142635-sweep2-bridge-1900-0.jpg](142635-sweep2-bridge-1900-0.jpg) |
| 14:26:40 | [142640-sweep2-end-bridge.jpg](142640-sweep2-end-bridge.jpg) |
| 14:27:35 | [142735-sweep2-cobbles-1915-0.jpg](142735-sweep2-cobbles-1915-0.jpg) |
| 14:27:41 | [142741-sweep2-cobbles-1915-1.jpg](142741-sweep2-cobbles-1915-1.jpg) |
| 14:27:46 | [142746-sweep2-end-cobbles.jpg](142746-sweep2-end-cobbles.jpg) |
| 14:28:41 | [142841-sweep2-asphalt-1915-0.jpg](142841-sweep2-asphalt-1915-0.jpg) |
| 14:28:47 | [142847-sweep2-asphalt-1915-1.jpg](142847-sweep2-asphalt-1915-1.jpg) |
| 14:28:53 | [142853-sweep2-asphalt-1915-2.jpg](142853-sweep2-asphalt-1915-2.jpg) |
| 14:28:53 | [142853-sweep2-end-asphalt.jpg](142853-sweep2-end-asphalt.jpg) |
| 14:29:44 | [142944-sweep2-gravel-1915-0.jpg](142944-sweep2-gravel-1915-0.jpg) |
| 14:29:50 | [142950-sweep2-gravel-1915-1.jpg](142950-sweep2-gravel-1915-1.jpg) |
| 14:29:56 | [142956-sweep2-gravel-1915-2.jpg](142956-sweep2-gravel-1915-2.jpg) |
| 14:29:59 | [142959-sweep2-end-gravel.jpg](142959-sweep2-end-gravel.jpg) |
| 14:32:49 | [143249-leela-OCW-gi3b-base-gi3b-60-standing-valley-frames.png](143249-leela-OCW-gi3b-base-gi3b-60-standing-valley-frames.png) |
| 14:34:30 | [143430-look-2026-12-24-relief-side-base-plaster-afternoon.jpg](143430-look-2026-12-24-relief-side-base-plaster-afternoon.jpg) |
| 14:34:56 | [143456-look-2026-12-24-relief-side-base-timber-afternoon.jpg](143456-look-2026-12-24-relief-side-base-timber-afternoon.jpg) |
| 14:35:25 | [143525-look-2026-12-24-relief-side-base-stone-house-morning.jpg](143525-look-2026-12-24-relief-side-base-stone-house-morning.jpg) |
| 14:35:54 | [143554-look-2026-12-24-relief-side-base-stone-house-noon.jpg](143554-look-2026-12-24-relief-side-base-stone-house-noon.jpg) |
| 14:36:22 | [143622-look-2026-12-24-relief-side-base-stone-bridge-afternoon.jpg](143622-look-2026-12-24-relief-side-base-stone-bridge-afternoon.jpg) |
| 14:36:50 | [143650-look-2026-12-24-relief-side-base-cobbles-evening.jpg](143650-look-2026-12-24-relief-side-base-cobbles-evening.jpg) |
| 14:37:17 | [143717-look-2026-12-24-relief-side-base-asphalt-evening.jpg](143717-look-2026-12-24-relief-side-base-asphalt-evening.jpg) |
| 14:37:42 | [143742-look-2026-12-24-relief-side-base-cracked-evening.jpg](143742-look-2026-12-24-relief-side-base-cracked-evening.jpg) |
| 14:50:16 | [145016-look-2026-12-24-relief-side-head-plaster-afternoon.jpg](145016-look-2026-12-24-relief-side-head-plaster-afternoon.jpg) |
| 14:50:24 | [145024-leela-OCW-gi3b-base-gi3b-60-standing-town-frames.png](145024-leela-OCW-gi3b-base-gi3b-60-standing-town-frames.png) |
| 14:50:42 | [145042-look-2026-12-24-relief-side-head-timber-afternoon.jpg](145042-look-2026-12-24-relief-side-head-timber-afternoon.jpg) |
| 14:51:11 | [145111-look-2026-12-24-relief-side-head-stone-house-morning.jpg](145111-look-2026-12-24-relief-side-head-stone-house-morning.jpg) |
| 14:51:40 | [145140-look-2026-12-24-relief-side-head-stone-house-noon.jpg](145140-look-2026-12-24-relief-side-head-stone-house-noon.jpg) |
| 14:52:09 | [145209-look-2026-12-24-relief-side-head-stone-bridge-afternoon.jpg](145209-look-2026-12-24-relief-side-head-stone-bridge-afternoon.jpg) |
| 14:52:37 | [145237-look-2026-12-24-relief-side-head-cobbles-evening.jpg](145237-look-2026-12-24-relief-side-head-cobbles-evening.jpg) |
| 14:53:04 | [145304-look-2026-12-24-relief-side-head-asphalt-evening.jpg](145304-look-2026-12-24-relief-side-head-asphalt-evening.jpg) |
| 14:53:28 | [145328-look-2026-12-24-relief-side-head-cracked-evening.jpg](145328-look-2026-12-24-relief-side-head-cracked-evening.jpg) |
| 14:55:05 | [145505-look-2026-12-24-relief-side-diff-asphalt-evening-base.jpg](145505-look-2026-12-24-relief-side-diff-asphalt-evening-base.jpg) |
| 14:55:05 | [145505-look-2026-12-24-relief-side-diff-asphalt-evening-head.jpg](145505-look-2026-12-24-relief-side-diff-asphalt-evening-head.jpg) |
| 14:55:06 | [145506-look-2026-12-24-relief-side-diff-asphalt-evening-heat.jpg](145506-look-2026-12-24-relief-side-diff-asphalt-evening-heat.jpg) |
| 14:55:06 | [145506-look-2026-12-24-relief-side-diff-asphalt-evening-joined.jpg](145506-look-2026-12-24-relief-side-diff-asphalt-evening-joined.jpg) |
| 14:55:08 | [145508-look-2026-12-24-relief-side-diff-cobbles-evening-base.jpg](145508-look-2026-12-24-relief-side-diff-cobbles-evening-base.jpg) |
| 14:55:08 | [145508-look-2026-12-24-relief-side-diff-cobbles-evening-head.jpg](145508-look-2026-12-24-relief-side-diff-cobbles-evening-head.jpg) |
| 14:55:08 | [145508-look-2026-12-24-relief-side-diff-cobbles-evening-heat.jpg](145508-look-2026-12-24-relief-side-diff-cobbles-evening-heat.jpg) |
| 14:55:09 | [145509-look-2026-12-24-relief-side-diff-cobbles-evening-joined.jpg](145509-look-2026-12-24-relief-side-diff-cobbles-evening-joined.jpg) |
| 14:55:10 | [145510-look-2026-12-24-relief-side-diff-cracked-evening-base.jpg](145510-look-2026-12-24-relief-side-diff-cracked-evening-base.jpg) |
| 14:55:10 | [145510-look-2026-12-24-relief-side-diff-cracked-evening-head.jpg](145510-look-2026-12-24-relief-side-diff-cracked-evening-head.jpg) |
| 14:55:10 | [145510-look-2026-12-24-relief-side-diff-cracked-evening-heat.jpg](145510-look-2026-12-24-relief-side-diff-cracked-evening-heat.jpg) |
| 14:55:10 | [145510-look-2026-12-24-relief-side-diff-cracked-evening-joined.jpg](145510-look-2026-12-24-relief-side-diff-cracked-evening-joined.jpg) |
| 14:55:14 | [145514-look-2026-12-24-relief-side-diff-plaster-afternoon-base.jpg](145514-look-2026-12-24-relief-side-diff-plaster-afternoon-base.jpg) |
| 14:55:14 | [145514-look-2026-12-24-relief-side-diff-plaster-afternoon-head.jpg](145514-look-2026-12-24-relief-side-diff-plaster-afternoon-head.jpg) |
| 14:55:14 | [145514-look-2026-12-24-relief-side-diff-plaster-afternoon-heat.jpg](145514-look-2026-12-24-relief-side-diff-plaster-afternoon-heat.jpg) |
| 14:55:14 | [145514-look-2026-12-24-relief-side-diff-plaster-afternoon-joined.jpg](145514-look-2026-12-24-relief-side-diff-plaster-afternoon-joined.jpg) |
| 14:55:15 | [145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-base.jpg](145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-base.jpg) |
| 14:55:15 | [145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-head.jpg](145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-head.jpg) |
| 14:55:15 | [145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-heat.jpg](145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-heat.jpg) |
| 14:55:15 | [145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-joined.jpg](145515-look-2026-12-24-relief-side-diff-stone-bridge-afternoon-joined.jpg) |
| 14:55:17 | [145517-look-2026-12-24-relief-side-diff-stone-house-morning-base.jpg](145517-look-2026-12-24-relief-side-diff-stone-house-morning-base.jpg) |
| 14:55:17 | [145517-look-2026-12-24-relief-side-diff-stone-house-morning-head.jpg](145517-look-2026-12-24-relief-side-diff-stone-house-morning-head.jpg) |
| 14:55:17 | [145517-look-2026-12-24-relief-side-diff-stone-house-morning-heat.jpg](145517-look-2026-12-24-relief-side-diff-stone-house-morning-heat.jpg) |
| 14:55:17 | [145517-look-2026-12-24-relief-side-diff-stone-house-morning-joined.jpg](145517-look-2026-12-24-relief-side-diff-stone-house-morning-joined.jpg) |
| 14:55:18 | [145518-look-2026-12-24-relief-side-diff-stone-house-noon-base.jpg](145518-look-2026-12-24-relief-side-diff-stone-house-noon-base.jpg) |
| 14:55:18 | [145518-look-2026-12-24-relief-side-diff-stone-house-noon-head.jpg](145518-look-2026-12-24-relief-side-diff-stone-house-noon-head.jpg) |
| 14:55:18 | [145518-look-2026-12-24-relief-side-diff-stone-house-noon-heat.jpg](145518-look-2026-12-24-relief-side-diff-stone-house-noon-heat.jpg) |
| 14:55:18 | [145518-look-2026-12-24-relief-side-diff-stone-house-noon-joined.jpg](145518-look-2026-12-24-relief-side-diff-stone-house-noon-joined.jpg) |
| 14:55:19 | [145519-look-2026-12-24-relief-side-diff-timber-afternoon-base.jpg](145519-look-2026-12-24-relief-side-diff-timber-afternoon-base.jpg) |
| 14:55:19 | [145519-look-2026-12-24-relief-side-diff-timber-afternoon-head.jpg](145519-look-2026-12-24-relief-side-diff-timber-afternoon-head.jpg) |
| 14:55:19 | [145519-look-2026-12-24-relief-side-diff-timber-afternoon-heat.jpg](145519-look-2026-12-24-relief-side-diff-timber-afternoon-heat.jpg) |
| 14:55:20 | [145520-look-2026-12-24-relief-side-diff-timber-afternoon-joined.jpg](145520-look-2026-12-24-relief-side-diff-timber-afternoon-joined.jpg) |
| 14:57:19 | [145719-sweep3-masca16-1600-0.jpg](145719-sweep3-masca16-1600-0.jpg) |
| 14:57:25 | [145725-sweep3-masca16-1600-1.jpg](145725-sweep3-masca16-1600-1.jpg) |
| 14:57:31 | [145731-sweep3-masca16-1600-2.jpg](145731-sweep3-masca16-1600-2.jpg) |
| 14:57:37 | [145737-sweep3-masca16-1600-3.jpg](145737-sweep3-masca16-1600-3.jpg) |
| 14:57:43 | [145743-sweep3-masca16-1600-4.jpg](145743-sweep3-masca16-1600-4.jpg) |
| 14:57:49 | [145749-sweep3-masca16-1600-5.jpg](145749-sweep3-masca16-1600-5.jpg) |
| 14:57:51 | [145751-sweep3-end-masca16.jpg](145751-sweep3-end-masca16.jpg) |
| 14:58:18 | [145818-leela-OCW-gi3b-base-gi3b-60-standing-forest-frames.png](145818-leela-OCW-gi3b-base-gi3b-60-standing-forest-frames.png) |
| 14:58:44 | [145844-sweep3-masca24-1600-0.jpg](145844-sweep3-masca24-1600-0.jpg) |
| 14:58:50 | [145850-sweep3-masca24-1600-1.jpg](145850-sweep3-masca24-1600-1.jpg) |
| 14:58:56 | [145856-sweep3-masca24-1600-2.jpg](145856-sweep3-masca24-1600-2.jpg) |
| 14:59:02 | [145902-sweep3-masca24-1600-3.jpg](145902-sweep3-masca24-1600-3.jpg) |
| 14:59:08 | [145908-sweep3-masca24-1600-4.jpg](145908-sweep3-masca24-1600-4.jpg) |
| 14:59:14 | [145914-sweep3-masca24-1600-5.jpg](145914-sweep3-masca24-1600-5.jpg) |
| 14:59:16 | [145916-sweep3-end-masca24.jpg](145916-sweep3-end-masca24.jpg) |
| 15:00:08 | [150008-sweep3-masca34-1600-0.jpg](150008-sweep3-masca34-1600-0.jpg) |
| 15:00:14 | [150014-sweep3-masca34-1600-1.jpg](150014-sweep3-masca34-1600-1.jpg) |
| 15:00:20 | [150020-sweep3-masca34-1600-2.jpg](150020-sweep3-masca34-1600-2.jpg) |
| 15:00:26 | [150026-sweep3-masca34-1600-3.jpg](150026-sweep3-masca34-1600-3.jpg) |
| 15:00:32 | [150032-sweep3-masca34-1600-4.jpg](150032-sweep3-masca34-1600-4.jpg) |
| 15:00:38 | [150038-sweep3-masca34-1600-5.jpg](150038-sweep3-masca34-1600-5.jpg) |
| 15:00:41 | [150041-sweep3-end-masca34.jpg](150041-sweep3-end-masca34.jpg) |
| 15:01:31 | [150131-sweep3-gravel-1700-0.jpg](150131-sweep3-gravel-1700-0.jpg) |
| 15:01:37 | [150137-sweep3-gravel-1700-1.jpg](150137-sweep3-gravel-1700-1.jpg) |
| 15:01:48 | [150148-sweep3-gravel-1830-0.jpg](150148-sweep3-gravel-1830-0.jpg) |
| 15:01:54 | [150154-sweep3-gravel-1830-1.jpg](150154-sweep3-gravel-1830-1.jpg) |
| 15:01:58 | [150158-sweep3-end-gravel.jpg](150158-sweep3-end-gravel.jpg) |
| 15:03:37 | [150337-domes-base-house-1230-0.jpg](150337-domes-base-house-1230-0.jpg) |
| 15:03:38 | [150338-domes-end-base-house.jpg](150338-domes-end-base-house.jpg) |
| 15:04:32 | [150432-domes-base-bridge-1700-0.jpg](150432-domes-base-bridge-1700-0.jpg) |
| 15:04:33 | [150433-domes-end-base-bridge.jpg](150433-domes-end-base-bridge.jpg) |
| 15:05:01 | [150501-leela-OCW-gi3b-base-gi3b-60-riding-valley-frames.png](150501-leela-OCW-gi3b-base-gi3b-60-riding-valley-frames.png) |
| 15:05:25 | [150525-domes-base-cobbles-1915-0.jpg](150525-domes-base-cobbles-1915-0.jpg) |
| 15:05:27 | [150527-domes-end-base-cobbles.jpg](150527-domes-end-base-cobbles.jpg) |
| 15:06:19 | [150619-domes-base-masca-1700-0.jpg](150619-domes-base-masca-1700-0.jpg) |
| 15:06:25 | [150625-domes-base-masca-1700-1.jpg](150625-domes-base-masca-1700-1.jpg) |
| 15:06:31 | [150631-domes-base-masca-1700-2.jpg](150631-domes-base-masca-1700-2.jpg) |
| 15:06:34 | [150634-domes-end-base-masca.jpg](150634-domes-end-base-masca.jpg) |
| 15:07:26 | [150726-domes-base-forest-1230-0.jpg](150726-domes-base-forest-1230-0.jpg) |
| 15:07:32 | [150732-domes-base-forest-1230-1.jpg](150732-domes-base-forest-1230-1.jpg) |
| 15:07:38 | [150738-domes-base-forest-1230-2.jpg](150738-domes-base-forest-1230-2.jpg) |
| 15:07:40 | [150740-domes-end-base-forest.jpg](150740-domes-end-base-forest.jpg) |
| 15:08:37 | [150837-domes-end-head-house.jpg](150837-domes-end-head-house.jpg) |
| 15:08:37 | [150837-domes-head-house-1230-0.jpg](150837-domes-head-house-1230-0.jpg) |
| 15:09:34 | [150934-domes-end-head-bridge.jpg](150934-domes-end-head-bridge.jpg) |
| 15:09:41 | [150941-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-before.jpg](150941-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-before.jpg) |
| 15:10:13 | [151013-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-before.mp4](151013-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-before.mp4) |
| 15:10:27 | [151027-domes-head-cobbles-1915-0.jpg](151027-domes-head-cobbles-1915-0.jpg) |
| 15:10:28 | [151028-domes-end-head-cobbles.jpg](151028-domes-end-head-cobbles.jpg) |
| 15:11:19 | [151119-domes-head-masca-1700-0.jpg](151119-domes-head-masca-1700-0.jpg) |
| 15:11:25 | [151125-domes-head-masca-1700-1.jpg](151125-domes-head-masca-1700-1.jpg) |
| 15:11:28 | [151128-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-after.jpg](151128-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-after.jpg) |
| 15:11:31 | [151131-domes-head-masca-1700-2.jpg](151131-domes-head-masca-1700-2.jpg) |
| 15:11:34 | [151134-domes-end-head-masca.jpg](151134-domes-end-head-masca.jpg) |
| 15:11:58 | [151158-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-after.mp4](151158-marge-OCW-gi3b-base-gi3b-rides-raw-ride-underpass-after.mp4) |
| 15:12:27 | [151227-domes-head-forest-1230-0.jpg](151227-domes-head-forest-1230-0.jpg) |
| 15:12:33 | [151233-domes-head-forest-1230-1.jpg](151233-domes-head-forest-1230-1.jpg) |
| 15:12:39 | [151239-domes-head-forest-1230-2.jpg](151239-domes-head-forest-1230-2.jpg) |
| 15:12:41 | [151241-domes-end-head-forest.jpg](151241-domes-end-head-forest.jpg) |
| 15:13:13 | [151313-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-before.jpg](151313-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-before.jpg) |
| 15:13:21 | [151321-look-2026-12-24-relief-side-domes-house-wall-joined.jpg](151321-look-2026-12-24-relief-side-domes-house-wall-joined.jpg) |
| 15:13:22 | [151322-look-2026-12-24-relief-side-domes-bark-1-joined.jpg](151322-look-2026-12-24-relief-side-domes-bark-1-joined.jpg) |
| 15:13:22 | [151322-look-2026-12-24-relief-side-domes-bridge-joined.jpg](151322-look-2026-12-24-relief-side-domes-bridge-joined.jpg) |
| 15:13:22 | [151322-look-2026-12-24-relief-side-domes-cobbles-joined.jpg](151322-look-2026-12-24-relief-side-domes-cobbles-joined.jpg) |
| 15:13:22 | [151322-look-2026-12-24-relief-side-domes-gravel-track-and-ground-joined.jpg](151322-look-2026-12-24-relief-side-domes-gravel-track-and-ground-joined.jpg) |
| 15:13:23 | [151323-look-2026-12-24-relief-side-domes-bark-2-joined.jpg](151323-look-2026-12-24-relief-side-domes-bark-2-joined.jpg) |
| 15:14:08 | [151408-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-before.mp4](151408-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-before.mp4) |
| 15:15:04 | [151504-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-after.jpg](151504-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-after.jpg) |
| 15:15:07 | [151507-look-2026-12-24-relief-side-gravel-base-gravel-afternoon.jpg](151507-look-2026-12-24-relief-side-gravel-base-gravel-afternoon.jpg) |
| 15:15:23 | [151523-perf-relief-stats-base-lane-frames.png](151523-perf-relief-stats-base-lane-frames.png) |
| 15:15:53 | [151553-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-after.mp4](151553-marge-OCW-gi3b-base-gi3b-rides-raw-ride-forest-after.mp4) |
| 15:16:18 | [151618-perf-relief-stats-base-road-frames.png](151618-perf-relief-stats-base-road-frames.png) |
| 15:17:17 | [151717-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-before.jpg](151717-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-before.jpg) |
| 15:17:20 | [151720-perf-relief-stats-head-lane-frames.png](151720-perf-relief-stats-head-lane-frames.png) |
| 15:18:08 | [151808-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-before.mp4](151808-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-before.mp4) |
| 15:18:14 | [151814-perf-relief-stats-head-road-frames.png](151814-perf-relief-stats-head-road-frames.png) |
| 15:18:59 | [151859-look-2026-12-24-relief-side-gravel-head-gravel-afternoon.jpg](151859-look-2026-12-24-relief-side-gravel-head-gravel-afternoon.jpg) |
| 15:19:06 | [151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-base.jpg](151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-base.jpg) |
| 15:19:06 | [151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-head.jpg](151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-head.jpg) |
| 15:19:06 | [151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-heat.jpg](151906-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-heat.jpg) |
| 15:19:07 | [151907-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-joined.jpg](151907-look-2026-12-24-relief-side-gravel-diff-gravel-afternoon-joined.jpg) |
| 15:19:30 | [151930-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-after.jpg](151930-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-after.jpg) |
| 15:20:26 | [152026-perf-relief-1-base-facade-frames.png](152026-perf-relief-1-base-facade-frames.png) |
| 15:20:39 | [152039-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-after.mp4](152039-marge-OCW-gi3b-base-gi3b-rides-raw-ride-old-town-after.mp4) |
| 15:22:37 | [152237-perf-relief-1-base-road-frames.png](152237-perf-relief-1-base-road-frames.png) |
| 15:22:44 | [152244-leela-OCW-gi3b-base-gi3b-60-riding-town-frames.png](152244-leela-OCW-gi3b-base-gi3b-60-riding-town-frames.png) |
| 15:24:04 | [152404-domes-base-gravel-1700-0.jpg](152404-domes-base-gravel-1700-0.jpg) |
| 15:24:07 | [152407-domes-end-base-gravel.jpg](152407-domes-end-base-gravel.jpg) |
| 15:24:48 | [152448-perf-relief-1-head-facade-frames.png](152448-perf-relief-1-head-facade-frames.png) |
| 15:25:04 | [152504-domes-head-gravel-1700-0.jpg](152504-domes-head-gravel-1700-0.jpg) |
| 15:25:05 | [152505-domes-end-head-gravel.jpg](152505-domes-end-head-gravel.jpg) |
| 15:25:22 | [152522-look-2026-12-24-relief-side-domes-gravel-joined.jpg](152522-look-2026-12-24-relief-side-domes-gravel-joined.jpg) |
| 15:27:00 | [152700-perf-relief-1-head-road-frames.png](152700-perf-relief-1-head-road-frames.png) |
| 15:29:10 | [152910-perf-relief-2-base-facade-frames.png](152910-perf-relief-2-base-facade-frames.png) |
| 15:30:03 | [153003-leela-OCW-gi3b-base-gi3b-60-riding-forest-frames.png](153003-leela-OCW-gi3b-base-gi3b-60-riding-forest-frames.png) |
| 15:30:31 | [153031-gi3b-light-grid-ride-forest-after.mp4](153031-gi3b-light-grid-ride-forest-after.mp4) |
| 15:30:39 | [153039-gi3b-light-grid-ride-old-town-after.mp4](153039-gi3b-light-grid-ride-old-town-after.mp4) |
| 15:30:49 | [153049-gi3b-light-grid-ride-underpass-after.mp4](153049-gi3b-light-grid-ride-underpass-after.mp4) |
| 15:31:00 | [153100-gi3b-light-grid-ride-forest-before.mp4](153100-gi3b-light-grid-ride-forest-before.mp4) |
| 15:31:08 | [153108-gi3b-light-grid-ride-old-town-before.mp4](153108-gi3b-light-grid-ride-old-town-before.mp4) |
| 15:31:19 | [153119-gi3b-light-grid-ride-underpass-before.mp4](153119-gi3b-light-grid-ride-underpass-before.mp4) |
| 15:31:23 | [153123-perf-relief-2-base-road-frames.png](153123-perf-relief-2-base-road-frames.png) |
| 15:33:35 | [153335-perf-relief-2-head-facade-frames.png](153335-perf-relief-2-head-facade-frames.png) |
| 15:35:46 | [153546-perf-relief-2-head-road-frames.png](153546-perf-relief-2-head-road-frames.png) |
| 15:37:57 | [153757-perf-relief-3-base-facade-frames.png](153757-perf-relief-3-base-facade-frames.png) |
| 15:40:08 | [154008-perf-relief-3-base-road-frames.png](154008-perf-relief-3-base-road-frames.png) |
| 15:42:18 | [154218-perf-relief-3-head-facade-frames.png](154218-perf-relief-3-head-facade-frames.png) |
| 15:44:28 | [154428-perf-relief-3-head-road-frames.png](154428-perf-relief-3-head-road-frames.png) |
| 15:50:40 | [155040-realism-merge-underpass-underpass-noon-after.png](155040-realism-merge-underpass-underpass-noon-after.png) |
| 15:50:41 | [155041-realism-merge-underpass-underpass-noon-before.png](155041-realism-merge-underpass-underpass-noon-before.png) |
| 15:50:41 | [155041-realism-merge-underpass-underpass-ordino-noon-after.png](155041-realism-merge-underpass-underpass-ordino-noon-after.png) |
| 15:50:42 | [155042-realism-merge-underpass-underpass-ordino-noon-before.png](155042-realism-merge-underpass-underpass-ordino-noon-before.png) |
| 15:53:49 | [155349-realism-merge-underpass-ride-ride-underpass-after.mp4](155349-realism-merge-underpass-ride-ride-underpass-after.mp4) |
| 15:53:49 | [155349-realism-merge-underpass-ride-ride-underpass-before.mp4](155349-realism-merge-underpass-ride-ride-underpass-before.mp4) |
| 15:55:48 | [155548-bf801018-video-wayland-sc-underpass.jpg](155548-bf801018-video-wayland-sc-underpass.jpg) |
| 15:55:48 | [155548-bf801018-video-wayland-sc-underpass.mp4](155548-bf801018-video-wayland-sc-underpass.mp4) |
| 15:56:55 | [155655-nothing-obstructs-the-road-santa-cruz-underpass-before-realism.jpg](155655-nothing-obstructs-the-road-santa-cruz-underpass-before-realism.jpg) |
| 15:56:57 | [155657-nothing-obstructs-the-road-santa-cruz-underpass-main.jpg](155657-nothing-obstructs-the-road-santa-cruz-underpass-main.jpg) |
| 16:16:18 | [161618-realism-merge-underpass-ordino-underpass-ordino-noon-after.png](161618-realism-merge-underpass-ordino-underpass-ordino-noon-after.png) |
| 16:16:19 | [161619-realism-merge-underpass-ordino-underpass-ordino-noon-before.png](161619-realism-merge-underpass-ordino-underpass-ordino-noon-before.png) |
| 16:16:51 | [161651-realism-merge-underpass-ride-tenerife-merged-4s.jpg](161651-realism-merge-underpass-ride-tenerife-merged-4s.jpg) |
| 16:16:51 | [161651-realism-merge-underpass-ride-tenerife-old-merged-compare.jpg](161651-realism-merge-underpass-ride-tenerife-old-merged-compare.jpg) |
| 16:16:51 | [161651-realism-merge-underpass-ride-tenerife-old-realism-4s.jpg](161651-realism-merge-underpass-ride-tenerife-old-realism-4s.jpg) |
| 16:23:26 | [162326-marge-OCW-gi3b-base-gi3b-web-web-bridge-before.png](162326-marge-OCW-gi3b-base-gi3b-web-web-bridge-before.png) |
| 16:24:11 | [162411-marge-OCW-gi3b-base-gi3b-web-web-bridge-after.png](162411-marge-OCW-gi3b-base-gi3b-web-web-bridge-after.png) |
| 17:06:45 | [170645-realism-main-1189-underpass-underpass-noon-after.png](170645-realism-main-1189-underpass-underpass-noon-after.png) |
| 17:06:46 | [170646-realism-main-1189-underpass-underpass-noon-before.png](170646-realism-main-1189-underpass-underpass-noon-before.png) |
| 17:06:46 | [170646-realism-main-1189-underpass-underpass-ordino-noon-after.png](170646-realism-main-1189-underpass-underpass-ordino-noon-after.png) |
| 17:06:47 | [170647-realism-main-1189-underpass-underpass-ordino-noon-before.png](170647-realism-main-1189-underpass-underpass-ordino-noon-before.png) |
| 17:07:00 | [170700-realism-main-1189-glasses-glasses-retro-front.jpg](170700-realism-main-1189-glasses-glasses-retro-front.jpg) |
| 17:07:11 | [170711-realism-main-1189-glasses-glasses-shield-half-threeq.jpg](170711-realism-main-1189-glasses-glasses-shield-half-threeq.jpg) |
| 17:09:17 | [170917-6dd7dbe3-dirty-shot-wayland-glasses-budget-front.jpg](170917-6dd7dbe3-dirty-shot-wayland-glasses-budget-front.jpg) |
| 17:09:28 | [170928-6dd7dbe3-dirty-shot-wayland-glasses-retro-front.jpg](170928-6dd7dbe3-dirty-shot-wayland-glasses-retro-front.jpg) |
| 17:09:38 | [170938-6dd7dbe3-dirty-shot-wayland-glasses-casual-front.jpg](170938-6dd7dbe3-dirty-shot-wayland-glasses-casual-front.jpg) |
| 17:09:48 | [170948-6dd7dbe3-dirty-shot-wayland-glasses-shield-half-front.jpg](170948-6dd7dbe3-dirty-shot-wayland-glasses-shield-half-front.jpg) |
| 17:09:58 | [170958-6dd7dbe3-dirty-shot-wayland-glasses-twin-half-front.jpg](170958-6dd7dbe3-dirty-shot-wayland-glasses-twin-half-front.jpg) |
| 17:10:09 | [171009-6dd7dbe3-dirty-shot-wayland-glasses-shield-rimless-front.jpg](171009-6dd7dbe3-dirty-shot-wayland-glasses-shield-rimless-front.jpg) |
| 17:10:19 | [171019-6dd7dbe3-dirty-shot-wayland-glasses-shield-full-front.jpg](171019-6dd7dbe3-dirty-shot-wayland-glasses-shield-full-front.jpg) |
| 17:11:05 | [171105-6dd7dbe3-dirty-shot-wayland-glasses-tinting-sun.jpg](171105-6dd7dbe3-dirty-shot-wayland-glasses-tinting-sun.jpg) |
| 17:11:52 | [171152-6dd7dbe3-dirty-shot-wayland-glasses-tinting-overcast.jpg](171152-6dd7dbe3-dirty-shot-wayland-glasses-tinting-overcast.jpg) |
| 17:12:08 | [171208-6dd7dbe3-dirty-shot-wayland-glasses-lens-page.jpg](171208-6dd7dbe3-dirty-shot-wayland-glasses-lens-page.jpg) |
| 17:12:21 | [171221-gi3b-light-grid-web-bridge-after.png](171221-gi3b-light-grid-web-bridge-after.png) |
| 17:12:21 | [171221-gi3b-light-grid-web-bridge-before.png](171221-gi3b-light-grid-web-bridge-before.png) |
| 17:12:52 | [171252-realism-main-1189-glasses-tenerife-rider-shield-half-tenerife.png](171252-realism-main-1189-glasses-tenerife-rider-shield-half-tenerife.png) |
| 17:18:31 | [171831-6dd7dbe3-dirty-shot-wayland-glasses-tinting-sun.jpg](171831-6dd7dbe3-dirty-shot-wayland-glasses-tinting-sun.jpg) |
| 17:19:17 | [171917-6dd7dbe3-dirty-shot-wayland-glasses-tinting-overcast.jpg](171917-6dd7dbe3-dirty-shot-wayland-glasses-tinting-overcast.jpg) |
| 17:20:04 | [172004-6dd7dbe3-dirty-shot-wayland-glasses-tinting-night.jpg](172004-6dd7dbe3-dirty-shot-wayland-glasses-tinting-night.jpg) |
| 17:20:50 | [172050-6dd7dbe3-dirty-shot-wayland-glasses-tinting-shield-sun.jpg](172050-6dd7dbe3-dirty-shot-wayland-glasses-tinting-shield-sun.jpg) |
| 17:21:37 | [172137-6dd7dbe3-dirty-shot-wayland-glasses-tinting-shield-overcast.jpg](172137-6dd7dbe3-dirty-shot-wayland-glasses-tinting-shield-overcast.jpg) |
| 17:22:25 | [172225-6dd7dbe3-dirty-shot-wayland-glasses-tinting-tunnel.jpg](172225-6dd7dbe3-dirty-shot-wayland-glasses-tinting-tunnel.jpg) |
| 17:26:45 | [172645-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg](172645-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg) |
| 17:26:45 | [172645-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4](172645-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4) |
| 17:27:30 | [172730-realism-main-1189-glasses-tenerife-rider-shield-half-tenerife.png](172730-realism-main-1189-glasses-tenerife-rider-shield-half-tenerife.png) |
| 17:29:11 | [172911-vehicle-materials-bus-night-after.png](172911-vehicle-materials-bus-night-after.png) |
| 17:29:11 | [172911-vehicle-materials-bus-night-before.png](172911-vehicle-materials-bus-night-before.png) |
| 17:29:11 | [172911-vehicle-materials-bus-night-compare.png](172911-vehicle-materials-bus-night-compare.png) |
| 17:29:11 | [172911-vehicle-materials-bus-sun-after.png](172911-vehicle-materials-bus-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-bus-sun-before.png](172911-vehicle-materials-bus-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-bus-sun-compare.png](172911-vehicle-materials-bus-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-car-night-after.png](172911-vehicle-materials-car-night-after.png) |
| 17:29:11 | [172911-vehicle-materials-car-night-before.png](172911-vehicle-materials-car-night-before.png) |
| 17:29:11 | [172911-vehicle-materials-car-night-compare.png](172911-vehicle-materials-car-night-compare.png) |
| 17:29:11 | [172911-vehicle-materials-car-rear-sun-after.png](172911-vehicle-materials-car-rear-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-car-rear-sun-before.png](172911-vehicle-materials-car-rear-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-car-rear-sun-compare.png](172911-vehicle-materials-car-rear-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-car-shade-after.png](172911-vehicle-materials-car-shade-after.png) |
| 17:29:11 | [172911-vehicle-materials-car-shade-before.png](172911-vehicle-materials-car-shade-before.png) |
| 17:29:11 | [172911-vehicle-materials-car-shade-compare.png](172911-vehicle-materials-car-shade-compare.png) |
| 17:29:11 | [172911-vehicle-materials-car-sun-after.png](172911-vehicle-materials-car-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-car-sun-before.png](172911-vehicle-materials-car-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-car-sun-compare.png](172911-vehicle-materials-car-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-car-wet-after.png](172911-vehicle-materials-car-wet-after.png) |
| 17:29:11 | [172911-vehicle-materials-car-wet-before.png](172911-vehicle-materials-car-wet-before.png) |
| 17:29:11 | [172911-vehicle-materials-car-wet-compare.png](172911-vehicle-materials-car-wet-compare.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-rear-sun-after.png](172911-vehicle-materials-lorry-rear-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-rear-sun-before.png](172911-vehicle-materials-lorry-rear-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-rear-sun-compare.png](172911-vehicle-materials-lorry-rear-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-sun-after.png](172911-vehicle-materials-lorry-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-sun-before.png](172911-vehicle-materials-lorry-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-lorry-sun-compare.png](172911-vehicle-materials-lorry-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-motorbike-sun-after.png](172911-vehicle-materials-motorbike-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-motorbike-sun-before.png](172911-vehicle-materials-motorbike-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-motorbike-sun-compare.png](172911-vehicle-materials-motorbike-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-perf-bus-close.jpg](172911-vehicle-materials-perf-bus-close.jpg) |
| 17:29:11 | [172911-vehicle-materials-street-parked-after.png](172911-vehicle-materials-street-parked-after.png) |
| 17:29:11 | [172911-vehicle-materials-street-parked-before.png](172911-vehicle-materials-street-parked-before.png) |
| 17:29:11 | [172911-vehicle-materials-street-parked-compare.png](172911-vehicle-materials-street-parked-compare.png) |
| 17:29:11 | [172911-vehicle-materials-tractor-sun-after.png](172911-vehicle-materials-tractor-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-tractor-sun-before.png](172911-vehicle-materials-tractor-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-tractor-sun-compare.png](172911-vehicle-materials-tractor-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-van-sun-after.png](172911-vehicle-materials-van-sun-after.png) |
| 17:29:11 | [172911-vehicle-materials-van-sun-before.png](172911-vehicle-materials-van-sun-before.png) |
| 17:29:11 | [172911-vehicle-materials-van-sun-compare.png](172911-vehicle-materials-van-sun-compare.png) |
| 17:29:11 | [172911-vehicle-materials-webgl2-bus-night.png](172911-vehicle-materials-webgl2-bus-night.png) |
| 17:29:11 | [172911-vehicle-materials-webgl2-car-sun.png](172911-vehicle-materials-webgl2-car-sun.png) |
| 17:29:11 | [172911-vehicle-materials-webgpu-bus-night.png](172911-vehicle-materials-webgpu-bus-night.png) |
| 17:29:11 | [172911-vehicle-materials-webgpu-car-sun.png](172911-vehicle-materials-webgpu-car-sun.png) |
| 17:30:47 | [173047-6dd7dbe3-dirty-shot-wayland-glasses-tinting-tunnel.jpg](173047-6dd7dbe3-dirty-shot-wayland-glasses-tinting-tunnel.jpg) |
| 17:38:12 | [173812-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg](173812-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg) |
| 17:38:12 | [173812-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4](173812-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4) |
| 17:48:18 | [174818-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg](174818-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.jpg) |
| 17:48:18 | [174818-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4](174818-6dd7dbe3-dirty-video-wayland-glasses-tinting-video.mp4) |
| 17:49:03 | [174903-2026-12-24-sunglasses-s2-glasses-budget-front-after.jpg](174903-2026-12-24-sunglasses-s2-glasses-budget-front-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-budget-front-before-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-budget-front-before-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-budget-side-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-budget-side-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-budget-threeq-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-budget-threeq-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-budget-threeq-before-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-budget-threeq-before-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-casual-front-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-casual-front-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-retro-front-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-retro-front-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-retro-front-before-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-retro-front-before-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-retro-side-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-retro-side-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-retro-threeq-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-retro-threeq-after.jpg) |
| 17:49:04 | [174904-2026-12-24-sunglasses-s2-glasses-retro-threeq-before-after.jpg](174904-2026-12-24-sunglasses-s2-glasses-retro-threeq-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-casual-front-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-casual-front-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-casual-side-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-casual-side-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-casual-side-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-casual-side-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-casual-threeq-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-casual-threeq-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-casual-threeq-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-casual-threeq-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-shield-half-front-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-shield-half-front-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-shield-half-front-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-shield-half-front-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-shield-half-side-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-shield-half-side-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-shield-half-threeq-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-shield-half-threeq-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-shield-half-threeq-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-shield-half-threeq-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-twin-half-front-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-twin-half-front-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-twin-half-front-before-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-twin-half-front-before-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-twin-half-side-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-twin-half-side-after.jpg) |
| 17:49:05 | [174905-2026-12-24-sunglasses-s2-glasses-twin-half-threeq-after.jpg](174905-2026-12-24-sunglasses-s2-glasses-twin-half-threeq-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-lens-page.jpg](174906-2026-12-24-sunglasses-s2-glasses-lens-page.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-full-front-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-full-front-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-full-front-before-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-full-front-before-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-full-side-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-full-side-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-full-threeq-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-full-threeq-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-full-threeq-before-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-full-threeq-before-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-front-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-front-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-front-before-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-front-before-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-side-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-side-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-threeq-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-threeq-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-threeq-before-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-shield-rimless-threeq-before-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-night.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-night.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-overcast.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-overcast.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-shield-overcast.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-shield-overcast.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-shield-sun.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-shield-sun.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-sun.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-sun.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-tinting-tunnel.jpg](174906-2026-12-24-sunglasses-s2-glasses-tinting-tunnel.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-glasses-twin-half-threeq-before-after.jpg](174906-2026-12-24-sunglasses-s2-glasses-twin-half-threeq-before-after.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-workshop-app-webgl2-lens.jpg](174906-2026-12-24-sunglasses-s2-workshop-app-webgl2-lens.jpg) |
| 17:49:06 | [174906-2026-12-24-sunglasses-s2-workshop-app-webgpu-lens.jpg](174906-2026-12-24-sunglasses-s2-workshop-app-webgpu-lens.jpg) |
| 17:49:27 | [174927-2026-12-24-sunglasses-s2-glasses-tinting-video.mp4](174927-2026-12-24-sunglasses-s2-glasses-tinting-video.mp4) |
| 18:49:33 | [184933-realism-1190-llorts-cycleway-noon-after.png](184933-realism-1190-llorts-cycleway-noon-after.png) |
| 18:49:33 | [184933-realism-1190-llorts-cycleway-noon-before.png](184933-realism-1190-llorts-cycleway-noon-before.png) |
| 18:49:34 | [184934-realism-1190-twin-carriageways-noon-after.png](184934-realism-1190-twin-carriageways-noon-after.png) |
| 18:49:34 | [184934-realism-1190-twin-carriageways-noon-before.png](184934-realism-1190-twin-carriageways-noon-before.png) |
| 18:49:35 | [184935-realism-1190-underpass-noon-after.png](184935-realism-1190-underpass-noon-after.png) |
| 18:49:35 | [184935-realism-1190-underpass-noon-before.png](184935-realism-1190-underpass-noon-before.png) |
| 18:58:28 | [185828-realism-1190-ride-ride-llorts-cycleway-after.mp4](185828-realism-1190-ride-ride-llorts-cycleway-after.mp4) |
| 18:58:28 | [185828-realism-1190-ride-ride-llorts-cycleway-before.mp4](185828-realism-1190-ride-ride-llorts-cycleway-before.mp4) |
| 18:58:29 | [185829-realism-1190-ride-ride-twin-carriageways-after.mp4](185829-realism-1190-ride-ride-twin-carriageways-after.mp4) |
| 18:58:29 | [185829-realism-1190-ride-ride-twin-carriageways-before.mp4](185829-realism-1190-ride-ride-twin-carriageways-before.mp4) |
| 18:58:29 | [185829-realism-1190-ride-ride-underpass-after.mp4](185829-realism-1190-ride-ride-underpass-after.mp4) |
| 18:58:29 | [185829-realism-1190-ride-ride-underpass-before.mp4](185829-realism-1190-ride-ride-underpass-before.mp4) |
| 19:28:19 | [192819-nothing-obstructs-the-road-santa-cruz-underpass-after.jpg](192819-nothing-obstructs-the-road-santa-cruz-underpass-after.jpg) |
| 19:29:10 | [192910-nothing-obstructs-the-road-santa-cruz-underpass-after.mp4](192910-nothing-obstructs-the-road-santa-cruz-underpass-after.mp4) |
| 19:46:05 | [194605-nothing-obstructs-the-road-house-over-street-listed.jpg](194605-nothing-obstructs-the-road-house-over-street-listed.jpg) |
| 19:46:05 | [194605-nothing-obstructs-the-road-track-boulder-after.jpg](194605-nothing-obstructs-the-road-track-boulder-after.jpg) |
| 19:46:05 | [194605-nothing-obstructs-the-road-track-boulder-before.jpg](194605-nothing-obstructs-the-road-track-boulder-before.jpg) |
| 21:22:30 | [212230-realism-1191-glasses-shield-half-threeq.jpg](212230-realism-1191-glasses-shield-half-threeq.jpg) |
| 21:22:41 | [212241-realism-1191-glasses-shield-full-threeq.jpg](212241-realism-1191-glasses-shield-full-threeq.jpg) |
| 21:23:27 | [212327-realism-1191-glasses-tinting-sun.jpg](212327-realism-1191-glasses-tinting-sun.jpg) |
| 21:36:07 | [213607-realism-1191-vehicles-bus-sun-after.png](213607-realism-1191-vehicles-bus-sun-after.png) |
| 21:36:08 | [213608-realism-1191-vehicles-car-shade-after.png](213608-realism-1191-vehicles-car-shade-after.png) |
| 21:36:09 | [213609-realism-1191-vehicles-car-sun-after.png](213609-realism-1191-vehicles-car-sun-after.png) |
| 21:36:10 | [213610-realism-1191-vehicles-motorbike-sun-after.png](213610-realism-1191-vehicles-motorbike-sun-after.png) |
| 21:36:11 | [213611-realism-1191-vehicles-bus-sun-compare.png](213611-realism-1191-vehicles-bus-sun-compare.png) |
| 21:36:13 | [213613-realism-1191-vehicles-car-shade-compare.png](213613-realism-1191-vehicles-car-shade-compare.png) |
| 21:36:13 | [213613-realism-1191-vehicles-car-sun-compare.png](213613-realism-1191-vehicles-car-sun-compare.png) |
| 21:36:14 | [213614-realism-1191-vehicles-motorbike-sun-compare.png](213614-realism-1191-vehicles-motorbike-sun-compare.png) |
| 22:03:06 | [220306-look-ca47236-base-forest-one.jpg](220306-look-ca47236-base-forest-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-hills-dark-face-three.jpg](220306-look-ca47236-base-hills-dark-face-three.jpg) |
| 22:03:06 | [220306-look-ca47236-base-hills-face-one.jpg](220306-look-ca47236-base-hills-face-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-hills-rider-one.jpg](220306-look-ca47236-base-hills-rider-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-lava-one.jpg](220306-look-ca47236-base-lava-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-meadow-low-one.jpg](220306-look-ca47236-base-meadow-low-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-meadow-one.jpg](220306-look-ca47236-base-meadow-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-sand-one.jpg](220306-look-ca47236-base-sand-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-slope-bridge-one.jpg](220306-look-ca47236-base-slope-bridge-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-slope-car-one.jpg](220306-look-ca47236-base-slope-car-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-slope-meadow-one.jpg](220306-look-ca47236-base-slope-meadow-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-slope-south-one.jpg](220306-look-ca47236-base-slope-south-one.jpg) |
| 22:03:06 | [220306-look-ca47236-base-snow-one.jpg](220306-look-ca47236-base-snow-one.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-forest-one-base.jpg](220306-look-ca47236-diff-forest-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-forest-one-head.jpg](220306-look-ca47236-diff-forest-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-forest-one-heat.jpg](220306-look-ca47236-diff-forest-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-forest-one-joined.jpg](220306-look-ca47236-diff-forest-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-dark-face-three-base.jpg](220306-look-ca47236-diff-hills-dark-face-three-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-dark-face-three-head.jpg](220306-look-ca47236-diff-hills-dark-face-three-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-dark-face-three-heat.jpg](220306-look-ca47236-diff-hills-dark-face-three-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-dark-face-three-joined.jpg](220306-look-ca47236-diff-hills-dark-face-three-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-face-one-base.jpg](220306-look-ca47236-diff-hills-face-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-face-one-head.jpg](220306-look-ca47236-diff-hills-face-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-face-one-heat.jpg](220306-look-ca47236-diff-hills-face-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-face-one-joined.jpg](220306-look-ca47236-diff-hills-face-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-rider-one-base.jpg](220306-look-ca47236-diff-hills-rider-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-rider-one-head.jpg](220306-look-ca47236-diff-hills-rider-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-rider-one-heat.jpg](220306-look-ca47236-diff-hills-rider-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-hills-rider-one-joined.jpg](220306-look-ca47236-diff-hills-rider-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-lava-one-base.jpg](220306-look-ca47236-diff-lava-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-lava-one-head.jpg](220306-look-ca47236-diff-lava-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-lava-one-heat.jpg](220306-look-ca47236-diff-lava-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-lava-one-joined.jpg](220306-look-ca47236-diff-lava-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-low-one-base.jpg](220306-look-ca47236-diff-meadow-low-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-low-one-head.jpg](220306-look-ca47236-diff-meadow-low-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-low-one-heat.jpg](220306-look-ca47236-diff-meadow-low-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-low-one-joined.jpg](220306-look-ca47236-diff-meadow-low-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-one-base.jpg](220306-look-ca47236-diff-meadow-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-one-head.jpg](220306-look-ca47236-diff-meadow-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-one-heat.jpg](220306-look-ca47236-diff-meadow-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-meadow-one-joined.jpg](220306-look-ca47236-diff-meadow-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-sand-one-base.jpg](220306-look-ca47236-diff-sand-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-sand-one-head.jpg](220306-look-ca47236-diff-sand-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-sand-one-heat.jpg](220306-look-ca47236-diff-sand-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-sand-one-joined.jpg](220306-look-ca47236-diff-sand-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-bridge-one-base.jpg](220306-look-ca47236-diff-slope-bridge-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-bridge-one-head.jpg](220306-look-ca47236-diff-slope-bridge-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-bridge-one-heat.jpg](220306-look-ca47236-diff-slope-bridge-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-bridge-one-joined.jpg](220306-look-ca47236-diff-slope-bridge-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-car-one-base.jpg](220306-look-ca47236-diff-slope-car-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-car-one-head.jpg](220306-look-ca47236-diff-slope-car-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-car-one-heat.jpg](220306-look-ca47236-diff-slope-car-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-car-one-joined.jpg](220306-look-ca47236-diff-slope-car-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-meadow-one-base.jpg](220306-look-ca47236-diff-slope-meadow-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-meadow-one-head.jpg](220306-look-ca47236-diff-slope-meadow-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-meadow-one-heat.jpg](220306-look-ca47236-diff-slope-meadow-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-meadow-one-joined.jpg](220306-look-ca47236-diff-slope-meadow-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-south-one-base.jpg](220306-look-ca47236-diff-slope-south-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-south-one-head.jpg](220306-look-ca47236-diff-slope-south-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-south-one-heat.jpg](220306-look-ca47236-diff-slope-south-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-slope-south-one-joined.jpg](220306-look-ca47236-diff-slope-south-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-snow-one-base.jpg](220306-look-ca47236-diff-snow-one-base.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-snow-one-head.jpg](220306-look-ca47236-diff-snow-one-head.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-snow-one-heat.jpg](220306-look-ca47236-diff-snow-one-heat.jpg) |
| 22:03:06 | [220306-look-ca47236-diff-snow-one-joined.jpg](220306-look-ca47236-diff-snow-one-joined.jpg) |
| 22:03:06 | [220306-look-ca47236-head-forest-one.jpg](220306-look-ca47236-head-forest-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-hills-dark-face-three.jpg](220306-look-ca47236-head-hills-dark-face-three.jpg) |
| 22:03:06 | [220306-look-ca47236-head-hills-face-one.jpg](220306-look-ca47236-head-hills-face-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-hills-rider-one.jpg](220306-look-ca47236-head-hills-rider-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-lava-one.jpg](220306-look-ca47236-head-lava-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-meadow-low-one.jpg](220306-look-ca47236-head-meadow-low-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-meadow-one.jpg](220306-look-ca47236-head-meadow-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-sand-one.jpg](220306-look-ca47236-head-sand-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-slope-bridge-one.jpg](220306-look-ca47236-head-slope-bridge-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-slope-car-one.jpg](220306-look-ca47236-head-slope-car-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-slope-meadow-one.jpg](220306-look-ca47236-head-slope-meadow-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-slope-south-one.jpg](220306-look-ca47236-head-slope-south-one.jpg) |
| 22:03:06 | [220306-look-ca47236-head-snow-one.jpg](220306-look-ca47236-head-snow-one.jpg) |
| 22:25:57 | [222557-no-fence-in-fence-before-andorra-fence-gate.jpg](222557-no-fence-in-fence-before-andorra-fence-gate.jpg) |
| 22:26:19 | [222619-no-fence-in-fence-before-andorra-wall-gate.jpg](222619-no-fence-in-fence-before-andorra-wall-gate.jpg) |
| 22:26:54 | [222654-no-fence-in-fence-before-tenerife-wall-gate.jpg](222654-no-fence-in-fence-before-tenerife-wall-gate.jpg) |
| 22:27:30 | [222730-no-fence-in-fence-before-tenerife-fence-gate.jpg](222730-no-fence-in-fence-before-tenerife-fence-gate.jpg) |
| 22:30:01 | [223001-no-fence-in-fence-after-andorra-fence-gate.jpg](223001-no-fence-in-fence-after-andorra-fence-gate.jpg) |
| 22:30:24 | [223024-no-fence-in-fence-after-andorra-wall-gate.jpg](223024-no-fence-in-fence-after-andorra-wall-gate.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-fence-blackforest-noon.jpg](223039-look-a7e169a-base-fence-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-fence-vaduz-noon.jpg](223039-look-a7e169a-base-fence-vaduz-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-fence-vaduz-rain.jpg](223039-look-a7e169a-base-fence-vaduz-rain.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-hedge-blackforest-noon.jpg](223039-look-a7e169a-base-hedge-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-hedge-winter-noon.jpg](223039-look-a7e169a-base-hedge-winter-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-opening-tenerife-noon.jpg](223039-look-a7e169a-base-opening-tenerife-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-rail-blackforest-noon.jpg](223039-look-a7e169a-base-rail-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-rail-winter-snow.jpg](223039-look-a7e169a-base-rail-winter-snow.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-ride-wall.jpg](223039-look-a7e169a-base-ride-wall.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-ride-wall.mp4](223039-look-a7e169a-base-ride-wall.mp4) |
| 22:30:39 | [223039-look-a7e169a-base-wall-andorra-dusk.jpg](223039-look-a7e169a-base-wall-andorra-dusk.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-wall-andorra-noon.jpg](223039-look-a7e169a-base-wall-andorra-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-wall-blackforest-noon.jpg](223039-look-a7e169a-base-wall-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-wall-tenerife-noon.jpg](223039-look-a7e169a-base-wall-tenerife-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-base-wall-tenerife-rain.jpg](223039-look-a7e169a-base-wall-tenerife-rain.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-blackforest-noon-base.jpg](223039-look-a7e169a-diff-fence-blackforest-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-blackforest-noon-head.jpg](223039-look-a7e169a-diff-fence-blackforest-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-blackforest-noon-heat.jpg](223039-look-a7e169a-diff-fence-blackforest-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-blackforest-noon-joined.jpg](223039-look-a7e169a-diff-fence-blackforest-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-noon-base.jpg](223039-look-a7e169a-diff-fence-vaduz-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-noon-head.jpg](223039-look-a7e169a-diff-fence-vaduz-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-noon-heat.jpg](223039-look-a7e169a-diff-fence-vaduz-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-noon-joined.jpg](223039-look-a7e169a-diff-fence-vaduz-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-rain-base.jpg](223039-look-a7e169a-diff-fence-vaduz-rain-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-rain-head.jpg](223039-look-a7e169a-diff-fence-vaduz-rain-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-rain-heat.jpg](223039-look-a7e169a-diff-fence-vaduz-rain-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-fence-vaduz-rain-joined.jpg](223039-look-a7e169a-diff-fence-vaduz-rain-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-blackforest-noon-base.jpg](223039-look-a7e169a-diff-hedge-blackforest-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-blackforest-noon-head.jpg](223039-look-a7e169a-diff-hedge-blackforest-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-blackforest-noon-heat.jpg](223039-look-a7e169a-diff-hedge-blackforest-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-blackforest-noon-joined.jpg](223039-look-a7e169a-diff-hedge-blackforest-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-winter-noon-base.jpg](223039-look-a7e169a-diff-hedge-winter-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-winter-noon-head.jpg](223039-look-a7e169a-diff-hedge-winter-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-winter-noon-heat.jpg](223039-look-a7e169a-diff-hedge-winter-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-hedge-winter-noon-joined.jpg](223039-look-a7e169a-diff-hedge-winter-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-opening-tenerife-noon-base.jpg](223039-look-a7e169a-diff-opening-tenerife-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-opening-tenerife-noon-head.jpg](223039-look-a7e169a-diff-opening-tenerife-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-opening-tenerife-noon-heat.jpg](223039-look-a7e169a-diff-opening-tenerife-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-opening-tenerife-noon-joined.jpg](223039-look-a7e169a-diff-opening-tenerife-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-blackforest-noon-base.jpg](223039-look-a7e169a-diff-rail-blackforest-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-blackforest-noon-head.jpg](223039-look-a7e169a-diff-rail-blackforest-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-blackforest-noon-heat.jpg](223039-look-a7e169a-diff-rail-blackforest-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-blackforest-noon-joined.jpg](223039-look-a7e169a-diff-rail-blackforest-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-winter-snow-base.jpg](223039-look-a7e169a-diff-rail-winter-snow-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-winter-snow-head.jpg](223039-look-a7e169a-diff-rail-winter-snow-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-winter-snow-heat.jpg](223039-look-a7e169a-diff-rail-winter-snow-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-rail-winter-snow-joined.jpg](223039-look-a7e169a-diff-rail-winter-snow-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-dusk-base.jpg](223039-look-a7e169a-diff-wall-andorra-dusk-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-dusk-head.jpg](223039-look-a7e169a-diff-wall-andorra-dusk-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-dusk-heat.jpg](223039-look-a7e169a-diff-wall-andorra-dusk-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-dusk-joined.jpg](223039-look-a7e169a-diff-wall-andorra-dusk-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-noon-base.jpg](223039-look-a7e169a-diff-wall-andorra-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-noon-head.jpg](223039-look-a7e169a-diff-wall-andorra-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-noon-heat.jpg](223039-look-a7e169a-diff-wall-andorra-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-andorra-noon-joined.jpg](223039-look-a7e169a-diff-wall-andorra-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-blackforest-noon-base.jpg](223039-look-a7e169a-diff-wall-blackforest-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-blackforest-noon-head.jpg](223039-look-a7e169a-diff-wall-blackforest-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-blackforest-noon-heat.jpg](223039-look-a7e169a-diff-wall-blackforest-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-blackforest-noon-joined.jpg](223039-look-a7e169a-diff-wall-blackforest-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-noon-base.jpg](223039-look-a7e169a-diff-wall-tenerife-noon-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-noon-head.jpg](223039-look-a7e169a-diff-wall-tenerife-noon-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-noon-heat.jpg](223039-look-a7e169a-diff-wall-tenerife-noon-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-noon-joined.jpg](223039-look-a7e169a-diff-wall-tenerife-noon-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-rain-base.jpg](223039-look-a7e169a-diff-wall-tenerife-rain-base.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-rain-head.jpg](223039-look-a7e169a-diff-wall-tenerife-rain-head.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-rain-heat.jpg](223039-look-a7e169a-diff-wall-tenerife-rain-heat.jpg) |
| 22:30:39 | [223039-look-a7e169a-diff-wall-tenerife-rain-joined.jpg](223039-look-a7e169a-diff-wall-tenerife-rain-joined.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-fence-blackforest-noon.jpg](223039-look-a7e169a-head-fence-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-fence-vaduz-noon.jpg](223039-look-a7e169a-head-fence-vaduz-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-fence-vaduz-rain.jpg](223039-look-a7e169a-head-fence-vaduz-rain.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-hedge-blackforest-noon.jpg](223039-look-a7e169a-head-hedge-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-hedge-winter-noon.jpg](223039-look-a7e169a-head-hedge-winter-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-opening-tenerife-noon.jpg](223039-look-a7e169a-head-opening-tenerife-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-rail-blackforest-noon.jpg](223039-look-a7e169a-head-rail-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-rail-winter-snow.jpg](223039-look-a7e169a-head-rail-winter-snow.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-ride-wall.jpg](223039-look-a7e169a-head-ride-wall.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-ride-wall.mp4](223039-look-a7e169a-head-ride-wall.mp4) |
| 22:30:39 | [223039-look-a7e169a-head-wall-andorra-dusk.jpg](223039-look-a7e169a-head-wall-andorra-dusk.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-wall-andorra-noon.jpg](223039-look-a7e169a-head-wall-andorra-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-wall-blackforest-noon.jpg](223039-look-a7e169a-head-wall-blackforest-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-wall-tenerife-noon.jpg](223039-look-a7e169a-head-wall-tenerife-noon.jpg) |
| 22:30:39 | [223039-look-a7e169a-head-wall-tenerife-rain.jpg](223039-look-a7e169a-head-wall-tenerife-rain.jpg) |
| 22:30:55 | [223055-no-fence-in-fence-after-tenerife-wall-gate.jpg](223055-no-fence-in-fence-after-tenerife-wall-gate.jpg) |
| 22:31:23 | [223123-no-fence-in-fence-after-tenerife-fence-gate.jpg](223123-no-fence-in-fence-after-tenerife-fence-gate.jpg) |
| 22:31:37 | [223137-no-fence-in-fence-pairs-andorra-fence-gate.jpg](223137-no-fence-in-fence-pairs-andorra-fence-gate.jpg) |
| 22:31:37 | [223137-no-fence-in-fence-pairs-andorra-wall-gate.jpg](223137-no-fence-in-fence-pairs-andorra-wall-gate.jpg) |
| 22:31:38 | [223138-no-fence-in-fence-pairs-tenerife-fence-gate.jpg](223138-no-fence-in-fence-pairs-tenerife-fence-gate.jpg) |
| 22:31:39 | [223139-no-fence-in-fence-pairs-tenerife-wall-gate.jpg](223139-no-fence-in-fence-pairs-tenerife-wall-gate.jpg) |
| 22:44:53 | [224453-no-fence-in-fence-before-vaduz-gate-close.jpg](224453-no-fence-in-fence-before-vaduz-gate-close.jpg) |
| 22:45:11 | [224511-no-fence-in-fence-before-vaduz-gate-rider.jpg](224511-no-fence-in-fence-before-vaduz-gate-rider.jpg) |
| 22:45:28 | [224528-no-fence-in-fence-before-castle-wall-gate.jpg](224528-no-fence-in-fence-before-castle-wall-gate.jpg) |
| 22:45:46 | [224546-no-fence-in-fence-before-way-and-node-gate.jpg](224546-no-fence-in-fence-before-way-and-node-gate.jpg) |
| 22:46:04 | [224604-no-fence-in-fence-before-way-and-node-gate-2.jpg](224604-no-fence-in-fence-before-way-and-node-gate-2.jpg) |
| 22:46:21 | [224621-no-fence-in-fence-before-road-gate-hidden.jpg](224621-no-fence-in-fence-before-road-gate-hidden.jpg) |
| 22:46:39 | [224639-no-fence-in-fence-before-road-gate-shown.jpg](224639-no-fence-in-fence-before-road-gate-shown.jpg) |
| 22:47:07 | [224707-no-fence-in-fence-before-ride-vaduz-gate.jpg](224707-no-fence-in-fence-before-ride-vaduz-gate.jpg) |
| 22:47:35 | [224735-no-fence-in-fence-before-ride-vaduz-gate.mp4](224735-no-fence-in-fence-before-ride-vaduz-gate.mp4) |
| 22:48:17 | [224817-no-fence-in-fence-after-vaduz-gate-close.jpg](224817-no-fence-in-fence-after-vaduz-gate-close.jpg) |
| 22:48:35 | [224835-no-fence-in-fence-after-vaduz-gate-rider.jpg](224835-no-fence-in-fence-after-vaduz-gate-rider.jpg) |
| 22:48:52 | [224852-no-fence-in-fence-after-castle-wall-gate.jpg](224852-no-fence-in-fence-after-castle-wall-gate.jpg) |
| 22:49:10 | [224910-no-fence-in-fence-after-way-and-node-gate.jpg](224910-no-fence-in-fence-after-way-and-node-gate.jpg) |
| 22:49:30 | [224930-no-fence-in-fence-after-way-and-node-gate-2.jpg](224930-no-fence-in-fence-after-way-and-node-gate-2.jpg) |
| 22:49:47 | [224947-no-fence-in-fence-after-road-gate-hidden.jpg](224947-no-fence-in-fence-after-road-gate-hidden.jpg) |
| 22:50:05 | [225005-no-fence-in-fence-after-road-gate-shown.jpg](225005-no-fence-in-fence-after-road-gate-shown.jpg) |
| 22:50:33 | [225033-no-fence-in-fence-after-ride-vaduz-gate.jpg](225033-no-fence-in-fence-after-ride-vaduz-gate.jpg) |
| 22:50:44 | [225044-no-fence-in-fence-after-ride-vaduz-gate.mp4](225044-no-fence-in-fence-after-ride-vaduz-gate.mp4) |
| 22:50:54 | [225054-start-pick-browser-main-vaduz-others-0-ride.png](225054-start-pick-browser-main-vaduz-others-0-ride.png) |
| 22:51:03 | [225103-start-pick-browser-main-vaduz-others-1-where.png](225103-start-pick-browser-main-vaduz-others-1-where.png) |
| 22:51:04 | [225104-start-pick-browser-main-vaduz-others-2-list.png](225104-start-pick-browser-main-vaduz-others-2-list.png) |
| 22:51:07 | [225107-start-pick-browser-main-vaduz-others-3-ask.png](225107-start-pick-browser-main-vaduz-others-3-ask.png) |
| 22:51:08 | [225108-start-pick-browser-main-vaduz-others-4-after-01s.png](225108-start-pick-browser-main-vaduz-others-4-after-01s.png) |
| 22:51:13 | [225113-start-pick-browser-main-vaduz-others-4-after-05s.png](225113-start-pick-browser-main-vaduz-others-4-after-05s.png) |
| 22:51:16 | [225116-no-fence-in-fence-pairs-road-gate-hidden.jpg](225116-no-fence-in-fence-pairs-road-gate-hidden.jpg) |
| 22:51:16 | [225116-no-fence-in-fence-pairs-road-gate-shown.jpg](225116-no-fence-in-fence-pairs-road-gate-shown.jpg) |
| 22:51:16 | [225116-no-fence-in-fence-pairs-way-and-node-gate-2.jpg](225116-no-fence-in-fence-pairs-way-and-node-gate-2.jpg) |
| 22:51:17 | [225117-no-fence-in-fence-pairs-castle-wall-gate.jpg](225117-no-fence-in-fence-pairs-castle-wall-gate.jpg) |
| 22:51:17 | [225117-no-fence-in-fence-pairs-vaduz-gate-close.jpg](225117-no-fence-in-fence-pairs-vaduz-gate-close.jpg) |
| 22:51:17 | [225117-no-fence-in-fence-pairs-way-and-node-gate.jpg](225117-no-fence-in-fence-pairs-way-and-node-gate.jpg) |
| 22:51:18 | [225118-no-fence-in-fence-pairs-vaduz-gate-rider.jpg](225118-no-fence-in-fence-pairs-vaduz-gate-rider.jpg) |
| 22:51:40 | [225140-start-pick-browser-main-vaduz-others-4-after-15s.png](225140-start-pick-browser-main-vaduz-others-4-after-15s.png) |
| 22:51:45 | [225145-start-pick-browser-main-vaduz-others-4-after-30s.png](225145-start-pick-browser-main-vaduz-others-4-after-30s.png) |
| 22:51:58 | [225158-start-pick-browser-main-vaduz-others-4-after-50s.png](225158-start-pick-browser-main-vaduz-others-4-after-50s.png) |
| 22:52:07 | [225207-start-pick-browser-main-vaduz-others-5-end.png](225207-start-pick-browser-main-vaduz-others-5-end.png) |
| 22:53:10 | [225310-start-pick-browser-vaduz-own-room-0-ride.png](225310-start-pick-browser-vaduz-own-room-0-ride.png) |
| 22:53:22 | [225322-start-pick-browser-vaduz-own-room-1-where.png](225322-start-pick-browser-vaduz-own-room-1-where.png) |
| 22:53:24 | [225324-start-pick-browser-vaduz-own-room-2-list.png](225324-start-pick-browser-vaduz-own-room-2-list.png) |
| 22:53:28 | [225328-start-pick-browser-vaduz-own-room-3-ask.png](225328-start-pick-browser-vaduz-own-room-3-ask.png) |
| 22:53:33 | [225333-start-pick-browser-vaduz-own-room-4-after-01s.png](225333-start-pick-browser-vaduz-own-room-4-after-01s.png) |
| 22:53:36 | [225336-start-pick-browser-vaduz-own-room-4-after-05s.png](225336-start-pick-browser-vaduz-own-room-4-after-05s.png) |
| 22:53:47 | [225347-start-pick-browser-vaduz-own-room-4-after-15s.png](225347-start-pick-browser-vaduz-own-room-4-after-15s.png) |
| 22:54:01 | [225401-start-pick-browser-vaduz-own-room-4-after-30s.png](225401-start-pick-browser-vaduz-own-room-4-after-30s.png) |
| 22:54:22 | [225422-start-pick-browser-vaduz-own-room-4-after-50s.png](225422-start-pick-browser-vaduz-own-room-4-after-50s.png) |
| 22:54:32 | [225432-start-pick-browser-vaduz-own-room-5-end.png](225432-start-pick-browser-vaduz-own-room-5-end.png) |
| 22:56:04 | [225604-start-pick-browser-main-baden-alone-0-ride.png](225604-start-pick-browser-main-baden-alone-0-ride.png) |
| 22:56:15 | [225615-start-pick-browser-main-baden-alone-1-where.png](225615-start-pick-browser-main-baden-alone-1-where.png) |
| 22:56:18 | [225618-start-pick-browser-main-baden-alone-2-list.png](225618-start-pick-browser-main-baden-alone-2-list.png) |
| 22:56:21 | [225621-start-pick-browser-main-baden-alone-3-ask.png](225621-start-pick-browser-main-baden-alone-3-ask.png) |
| 22:56:23 | [225623-start-pick-browser-main-baden-alone-4-after-01s.png](225623-start-pick-browser-main-baden-alone-4-after-01s.png) |
| 22:56:31 | [225631-start-pick-browser-main-baden-alone-4-after-05s.png](225631-start-pick-browser-main-baden-alone-4-after-05s.png) |
| 22:56:37 | [225637-start-pick-browser-main-baden-alone-4-after-15s.png](225637-start-pick-browser-main-baden-alone-4-after-15s.png) |
| 22:56:52 | [225652-start-pick-browser-main-baden-alone-4-after-30s.png](225652-start-pick-browser-main-baden-alone-4-after-30s.png) |
| 22:58:23 | [225823-start-pick-browser-main-baden-alone-4-after-50s.png](225823-start-pick-browser-main-baden-alone-4-after-50s.png) |
| 22:58:48 | [225848-start-pick-browser-main-baden-alone-5-end.png](225848-start-pick-browser-main-baden-alone-5-end.png) |
| 22:59:36 | [225936-start-pick-browser-phone-main-andorra-alone-0-ride.png](225936-start-pick-browser-phone-main-andorra-alone-0-ride.png) |
| 23:00:02 | [230002-start-pick-browser-phone-main-andorra-alone-error.png](230002-start-pick-browser-phone-main-andorra-alone-error.png) |
| 23:00:02 | [230002-start-pick-browser-phone-main-andorra-alone-norow.png](230002-start-pick-browser-phone-main-andorra-alone-norow.png) |
| 23:01:15 | [230115-start-pick-browser-vaduz-own-room-globe-0-ride.png](230115-start-pick-browser-vaduz-own-room-globe-0-ride.png) |
| 23:01:25 | [230125-start-pick-browser-vaduz-own-room-globe-1-where.png](230125-start-pick-browser-vaduz-own-room-globe-1-where.png) |
| 23:01:38 | [230138-start-pick-browser-vaduz-own-room-globe-2-pick.png](230138-start-pick-browser-vaduz-own-room-globe-2-pick.png) |
| 23:01:39 | [230139-start-pick-browser-vaduz-own-room-globe-2-list.png](230139-start-pick-browser-vaduz-own-room-globe-2-list.png) |
| 23:01:42 | [230142-start-pick-browser-vaduz-own-room-globe-3-ask.png](230142-start-pick-browser-vaduz-own-room-globe-3-ask.png) |
| 23:01:45 | [230145-start-pick-browser-vaduz-own-room-globe-4-after-01s.png](230145-start-pick-browser-vaduz-own-room-globe-4-after-01s.png) |
| 23:02:04 | [230204-start-pick-browser-vaduz-own-room-globe-4-after-05s.png](230204-start-pick-browser-vaduz-own-room-globe-4-after-05s.png) |
| 23:02:05 | [230205-start-pick-browser-vaduz-own-room-globe-4-after-15s.png](230205-start-pick-browser-vaduz-own-room-globe-4-after-15s.png) |
| 23:02:14 | [230214-start-pick-browser-vaduz-own-room-globe-4-after-30s.png](230214-start-pick-browser-vaduz-own-room-globe-4-after-30s.png) |
| 23:02:34 | [230234-start-pick-browser-vaduz-own-room-globe-4-after-50s.png](230234-start-pick-browser-vaduz-own-room-globe-4-after-50s.png) |
| 23:02:42 | [230242-start-pick-browser-vaduz-own-room-globe-5-end.png](230242-start-pick-browser-vaduz-own-room-globe-5-end.png) |
| 23:03:18 | [230318-start-pick-browser-phone-vaduz-own-room-0-ride.png](230318-start-pick-browser-phone-vaduz-own-room-0-ride.png) |
| 23:03:45 | [230345-start-pick-browser-phone-vaduz-own-room-norow.png](230345-start-pick-browser-phone-vaduz-own-room-norow.png) |
| 23:03:46 | [230346-start-pick-browser-phone-vaduz-own-room-error.png](230346-start-pick-browser-phone-vaduz-own-room-error.png) |
| 23:04:41 | [230441-start-pick-browser-gridroom-vaduz-others-0-ride.png](230441-start-pick-browser-gridroom-vaduz-others-0-ride.png) |
| 23:04:52 | [230452-start-pick-browser-gridroom-vaduz-others-1-where.png](230452-start-pick-browser-gridroom-vaduz-others-1-where.png) |
| 23:04:53 | [230453-start-pick-browser-gridroom-vaduz-others-2-list.png](230453-start-pick-browser-gridroom-vaduz-others-2-list.png) |
| 23:04:56 | [230456-start-pick-browser-gridroom-vaduz-others-3-ask.png](230456-start-pick-browser-gridroom-vaduz-others-3-ask.png) |
| 23:04:58 | [230458-start-pick-browser-gridroom-vaduz-others-4-after-01s.png](230458-start-pick-browser-gridroom-vaduz-others-4-after-01s.png) |
| 23:05:04 | [230504-start-pick-browser-gridroom-vaduz-others-4-after-05s.png](230504-start-pick-browser-gridroom-vaduz-others-4-after-05s.png) |
| 23:05:41 | [230541-start-pick-browser-gridroom-vaduz-others-4-after-15s.png](230541-start-pick-browser-gridroom-vaduz-others-4-after-15s.png) |
| 23:05:47 | [230547-start-pick-browser-gridroom-vaduz-others-4-after-30s.png](230547-start-pick-browser-gridroom-vaduz-others-4-after-30s.png) |
| 23:05:48 | [230548-start-pick-browser-gridroom-vaduz-others-4-after-50s.png](230548-start-pick-browser-gridroom-vaduz-others-4-after-50s.png) |
| 23:05:56 | [230556-start-pick-browser-gridroom-vaduz-others-5-end.png](230556-start-pick-browser-gridroom-vaduz-others-5-end.png) |
| 23:06:51 | [230651-start-pick-browser-solo-tenerife-teide-0-ride.png](230651-start-pick-browser-solo-tenerife-teide-0-ride.png) |
| 23:07:01 | [230701-start-pick-browser-solo-tenerife-teide-1-where.png](230701-start-pick-browser-solo-tenerife-teide-1-where.png) |
| 23:07:04 | [230704-start-pick-browser-solo-tenerife-teide-2-list.png](230704-start-pick-browser-solo-tenerife-teide-2-list.png) |
| 23:07:06 | [230706-start-pick-browser-solo-tenerife-teide-3-ask.png](230706-start-pick-browser-solo-tenerife-teide-3-ask.png) |
| 23:07:09 | [230709-start-pick-browser-solo-tenerife-teide-4-after-01s.png](230709-start-pick-browser-solo-tenerife-teide-4-after-01s.png) |
| 23:07:13 | [230713-start-pick-browser-solo-tenerife-teide-4-after-05s.png](230713-start-pick-browser-solo-tenerife-teide-4-after-05s.png) |
| 23:07:23 | [230723-start-pick-browser-solo-tenerife-teide-4-after-15s.png](230723-start-pick-browser-solo-tenerife-teide-4-after-15s.png) |
| 23:07:39 | [230739-start-pick-browser-solo-tenerife-teide-4-after-30s.png](230739-start-pick-browser-solo-tenerife-teide-4-after-30s.png) |
| 23:07:59 | [230759-start-pick-browser-solo-tenerife-teide-4-after-50s.png](230759-start-pick-browser-solo-tenerife-teide-4-after-50s.png) |
| 23:08:06 | [230806-start-pick-browser-solo-tenerife-teide-5-end.png](230806-start-pick-browser-solo-tenerife-teide-5-end.png) |
| 23:08:57 | [230857-start-pick-browser-main-globe-alone-0-ride.png](230857-start-pick-browser-main-globe-alone-0-ride.png) |
| 23:09:07 | [230907-start-pick-browser-main-globe-alone-1-where.png](230907-start-pick-browser-main-globe-alone-1-where.png) |
| 23:09:21 | [230921-start-pick-browser-main-globe-alone-2-pick.png](230921-start-pick-browser-main-globe-alone-2-pick.png) |
| 23:09:22 | [230922-start-pick-browser-main-globe-alone-2-list.png](230922-start-pick-browser-main-globe-alone-2-list.png) |
| 23:09:25 | [230925-start-pick-browser-main-globe-alone-3-ask.png](230925-start-pick-browser-main-globe-alone-3-ask.png) |
| 23:09:27 | [230927-start-pick-browser-main-globe-alone-4-after-01s.png](230927-start-pick-browser-main-globe-alone-4-after-01s.png) |
| 23:09:32 | [230932-start-pick-browser-main-globe-alone-4-after-05s.png](230932-start-pick-browser-main-globe-alone-4-after-05s.png) |
| 23:09:41 | [230941-start-pick-browser-main-globe-alone-4-after-15s.png](230941-start-pick-browser-main-globe-alone-4-after-15s.png) |
| 23:10:34 | [231034-start-pick-browser-main-globe-alone-4-after-30s.png](231034-start-pick-browser-main-globe-alone-4-after-30s.png) |
| 23:10:46 | [231046-start-pick-browser-main-globe-alone-5-end.png](231046-start-pick-browser-main-globe-alone-5-end.png) |
| 23:16:21 | [231621-colour-fgt-base-coast.jpg](231621-colour-fgt-base-coast.jpg) |
| 23:16:21 | [231621-colour-fgt-base-dry-summit.jpg](231621-colour-fgt-base-dry-summit.jpg) |
| 23:16:21 | [231621-colour-fgt-base-forest-road.jpg](231621-colour-fgt-base-forest-road.jpg) |
| 23:16:21 | [231621-colour-fgt-base-golden-hour.jpg](231621-colour-fgt-base-golden-hour.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-dry-summit-after.jpg](231621-colour-fgt-base-grade-dry-summit-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-dry-summit-pair.jpg](231621-colour-fgt-base-grade-dry-summit-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-dry-summit-target.jpg](231621-colour-fgt-base-grade-dry-summit-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-green-hills-after.jpg](231621-colour-fgt-base-grade-green-hills-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-green-hills-pair.jpg](231621-colour-fgt-base-grade-green-hills-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-green-hills-target.jpg](231621-colour-fgt-base-grade-green-hills-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-dusk-after.jpg](231621-colour-fgt-base-grade-snow-dusk-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-dusk-pair.jpg](231621-colour-fgt-base-grade-snow-dusk-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-dusk-target.jpg](231621-colour-fgt-base-grade-snow-dusk-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-forest-after.jpg](231621-colour-fgt-base-grade-snow-forest-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-forest-pair.jpg](231621-colour-fgt-base-grade-snow-forest-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-forest-target.jpg](231621-colour-fgt-base-grade-snow-forest-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-hill-after.jpg](231621-colour-fgt-base-grade-snow-hill-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-hill-pair.jpg](231621-colour-fgt-base-grade-snow-hill-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snow-hill-target.jpg](231621-colour-fgt-base-grade-snow-hill-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snowfall-after.jpg](231621-colour-fgt-base-grade-snowfall-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snowfall-pair.jpg](231621-colour-fgt-base-grade-snowfall-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-snowfall-target.jpg](231621-colour-fgt-base-grade-snowfall-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-village-low-sun-after.jpg](231621-colour-fgt-base-grade-village-low-sun-after.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-village-low-sun-pair.jpg](231621-colour-fgt-base-grade-village-low-sun-pair.jpg) |
| 23:16:21 | [231621-colour-fgt-base-grade-village-low-sun-target.jpg](231621-colour-fgt-base-grade-village-low-sun-target.jpg) |
| 23:16:21 | [231621-colour-fgt-base-green-hills.jpg](231621-colour-fgt-base-green-hills.jpg) |
| 23:16:21 | [231621-colour-fgt-base-night.jpg](231621-colour-fgt-base-night.jpg) |
| 23:16:21 | [231621-colour-fgt-base-rain.jpg](231621-colour-fgt-base-rain.jpg) |
| 23:16:21 | [231621-colour-fgt-base-snow-dusk.jpg](231621-colour-fgt-base-snow-dusk.jpg) |
| 23:16:21 | [231621-colour-fgt-base-snow-forest.jpg](231621-colour-fgt-base-snow-forest.jpg) |
| 23:16:21 | [231621-colour-fgt-base-snow-hill.jpg](231621-colour-fgt-base-snow-hill.jpg) |
| 23:16:21 | [231621-colour-fgt-base-snowfall.jpg](231621-colour-fgt-base-snowfall.jpg) |
| 23:16:21 | [231621-colour-fgt-base-teide.jpg](231621-colour-fgt-base-teide.jpg) |
| 23:16:21 | [231621-colour-fgt-base-town-noon.jpg](231621-colour-fgt-base-town-noon.jpg) |
| 23:16:21 | [231621-colour-fgt-base-village-low-sun.jpg](231621-colour-fgt-base-village-low-sun.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-fence-blackforest-noon.jpg](232220-look-d694ad8-head-fence-blackforest-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-fence-vaduz-noon.jpg](232220-look-d694ad8-head-fence-vaduz-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-fence-vaduz-rain.jpg](232220-look-d694ad8-head-fence-vaduz-rain.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-hedge-blackforest-noon.jpg](232220-look-d694ad8-head-hedge-blackforest-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-hedge-winter-noon.jpg](232220-look-d694ad8-head-hedge-winter-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-rail-blackforest-noon.jpg](232220-look-d694ad8-head-rail-blackforest-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-rail-winter-snow.jpg](232220-look-d694ad8-head-rail-winter-snow.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-wall-blackforest-noon.jpg](232220-look-d694ad8-head-wall-blackforest-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-wall-tenerife-noon.jpg](232220-look-d694ad8-head-wall-tenerife-noon.jpg) |
| 23:22:20 | [232220-look-d694ad8-head-wall-tenerife-rain.jpg](232220-look-d694ad8-head-wall-tenerife-rain.jpg) |
| 23:50:29 | [235029-race-number-before-touch-390x844-1-open.jpg](235029-race-number-before-touch-390x844-1-open.jpg) |
| 23:50:29 | [235029-race-number-before-touch-390x844-2-pressed.jpg](235029-race-number-before-touch-390x844-2-pressed.jpg) |
| 23:50:29 | [235029-race-number-before-touch-390x844-3-saved.jpg](235029-race-number-before-touch-390x844-3-saved.jpg) |
| 23:50:29 | [235029-race-number-before-touch-390x844-4-back.jpg](235029-race-number-before-touch-390x844-4-back.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-1-list.jpg](235111-start-pick-a-local-server-1-list.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-2-question.jpg](235111-start-pick-a-local-server-2-question.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-3-after2s.jpg](235111-start-pick-a-local-server-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-4-after13s.jpg](235111-start-pick-a-local-server-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-5-after30s.jpg](235111-start-pick-a-local-server-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-6-after61s.jpg](235111-start-pick-a-local-server-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-1-list.jpg](235111-start-pick-a-local-server-near-1-list.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-2-question.jpg](235111-start-pick-a-local-server-near-2-question.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-3-after2s.jpg](235111-start-pick-a-local-server-near-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-4-after13s.jpg](235111-start-pick-a-local-server-near-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-5-after30s.jpg](235111-start-pick-a-local-server-near-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-a-local-server-near-6-after61s.jpg](235111-start-pick-a-local-server-near-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-a-public-1-list.jpg](235111-start-pick-a-public-1-list.jpg) |
| 23:51:11 | [235111-start-pick-a-public-2-question.jpg](235111-start-pick-a-public-2-question.jpg) |
| 23:51:11 | [235111-start-pick-a-public-3-after2s.jpg](235111-start-pick-a-public-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-a-public-4-after13s.jpg](235111-start-pick-a-public-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-a-public-5-after30s.jpg](235111-start-pick-a-public-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-a-public-6-after61s.jpg](235111-start-pick-a-public-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-1-list.jpg](235111-start-pick-a-solo-1-list.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-2-question.jpg](235111-start-pick-a-solo-2-question.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-3-after2s.jpg](235111-start-pick-a-solo-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-4-after13s.jpg](235111-start-pick-a-solo-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-5-after30s.jpg](235111-start-pick-a-solo-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-6-after61s.jpg](235111-start-pick-a-solo-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-1-list.jpg](235111-start-pick-a-solo-room-1-list.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-2-question.jpg](235111-start-pick-a-solo-room-2-question.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-3-after2s.jpg](235111-start-pick-a-solo-room-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-4-after13s.jpg](235111-start-pick-a-solo-room-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-5-after30s.jpg](235111-start-pick-a-solo-room-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-a-solo-room-6-after61s.jpg](235111-start-pick-a-solo-room-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-1-list.jpg](235111-start-pick-b-joined-1-list.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-2-question.jpg](235111-start-pick-b-joined-2-question.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-3-after2s.jpg](235111-start-pick-b-joined-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-4-after13s.jpg](235111-start-pick-b-joined-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-5-after30s.jpg](235111-start-pick-b-joined-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-b-joined-6-after61s.jpg](235111-start-pick-b-joined-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-1-list.jpg](235111-start-pick-b-solo-1-list.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-2-question.jpg](235111-start-pick-b-solo-2-question.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-3-after2s.jpg](235111-start-pick-b-solo-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-4-after13s.jpg](235111-start-pick-b-solo-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-5-after30s.jpg](235111-start-pick-b-solo-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-6-after61s.jpg](235111-start-pick-b-solo-6-after61s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-1-list.jpg](235111-start-pick-b-solo-room-1-list.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-2-question.jpg](235111-start-pick-b-solo-room-2-question.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-3-after2s.jpg](235111-start-pick-b-solo-room-3-after2s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-4-after13s.jpg](235111-start-pick-b-solo-room-4-after13s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-5-after30s.jpg](235111-start-pick-b-solo-room-5-after30s.jpg) |
| 23:51:11 | [235111-start-pick-b-solo-room-6-after61s.jpg](235111-start-pick-b-solo-room-6-after61s.jpg) |
| 23:52:31 | [235231-race-number-before-mouse-1280x800-1-open.jpg](235231-race-number-before-mouse-1280x800-1-open.jpg) |
| 23:52:31 | [235231-race-number-before-mouse-1280x800-2-pressed.jpg](235231-race-number-before-mouse-1280x800-2-pressed.jpg) |
| 23:52:31 | [235231-race-number-before-mouse-1280x800-3-saved.jpg](235231-race-number-before-mouse-1280x800-3-saved.jpg) |
| 23:52:31 | [235231-race-number-before-mouse-1280x800-4-back.jpg](235231-race-number-before-mouse-1280x800-4-back.jpg) |
| 23:55:35 | [235535-race-number-before-keys-1280x800-1-open.jpg](235535-race-number-before-keys-1280x800-1-open.jpg) |
| 23:55:35 | [235535-race-number-before-keys-1280x800-2-typed.jpg](235535-race-number-before-keys-1280x800-2-typed.jpg) |
| 23:55:35 | [235535-race-number-before-keys-1280x800-3-saved.jpg](235535-race-number-before-keys-1280x800-3-saved.jpg) |
| 23:55:35 | [235535-race-number-before-keys-1280x800-4-back.jpg](235535-race-number-before-keys-1280x800-4-back.jpg) |
