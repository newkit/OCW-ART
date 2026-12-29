# OCW build diary – day 48, 2026-12-28

78 commits (30 merges), +19171 / −1996 lines, 1000 images, 8 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:26 | `6d93ba73` | start-room-shots.sh: the scene of a ride more than a week away turns to the second page |
| 00:36 | `b7eed426` (merge) | Merge start-room-7 (merge queue, batch 111) |
| 00:36 | `2a9c4146` | Spec: version numbers at landing (12.35) |
| 00:41 | `ba0ac368` (merge) | Merge earth-only-apps (merge queue, batch 112) |
| 00:41 | `2b66050c` | Spec: next rows in queue order (merge queue, batch 112) |
| 00:51 | `e2810892` (merge) | Merge main (89bf4da3, 12.34) into realism-to-main |
| 01:23 | `488ca909` | A join opens the earth at the session's place, not at the place of the ride here (4.7.5) |
| 01:25 | `1ada3758` | A join of the earth: the server's address counts whatever its folder is called; a map that really differs stays refused (tests) |
| 01:25 | `4f151af6` (merge) | Merge remote-tracking branch 'origin/earth-only-apps' into eji-review |
| 01:33 | `534cd5c6` | Spec: Vivid color mode's numbers with the skin limit |
| 01:34 | `6750ed5c` | Spec: version numbers at landing (12.36) |
| 01:38 | `30d74a4e` | Spec: a join of the earth: what riders of released apps meet with rooms in two regions, and what stays refused |
| 01:38 | `966207fd` (merge) | Merge remote-tracking branch 'origin/main' into eji-review |
| 01:39 | `65e60df9` | A join of the earth: the test of a map that really differs rides once before both refusals; the row of 12.36 only once |
| 01:41 | `db6d5d61` | Review of realism-to-main: the recorder's clock after a sleep, the replay after a crash, the check's lists |
| 02:19 | `3ae4ff63` | Bikes: steel reads as steel in the workshop, pale haze over the horizon; the spec with stage BK5's materials, far level and measured costs |
| 02:31 | `90ba9b9e` (merge) | Merge remote-tracking branch 'origin/main' into HEAD |
| 02:32 | `0de86ded` (merge) | Merge earth-join-identity (merge queue, batch 113) |
| 02:32 | `de4c51d7` | Spec: version numbers at landing (12.37) |
| 02:35 | `f225d257` | test_ocw_profile_live.py: plain logs, the test reads the server's address there |
| 02:37 | `c0be3521` (merge) | Merge realism-c3-colours (graded colours on by default, slider Vivid color mode) |
| 02:37 | `5b343bbb` | Start room: the open card of a planned ride counts down, says who waits and joins by itself (3.2.8 stage 8) |
| 02:38 | `4041c165` (merge) | Merge origin/main 12.37 into realism-to-main (planned rides calendar, the earth as the only published map, joins of the earth) |
| 02:45 | `4cd9805e` (merge) | Merge remote-tracking branch 'origin/realism' into bk5 |
| 02:50 | `77ef2471` | Build tools: two build accounts share one machine's slots, and a skipped check step is no pass |
| 03:30 | `beade3f2` | The far view leaves out every loaded tile, and a start waits for its ground |
| 03:30 | `3c0720b1` (merge) | Merge remote-tracking branch 'origin/main' into sotr-finish |
| 03:53 | `4eb8a135` (merge) | Merge leela-shared-build-slots (merge queue, batch 114) |
| 03:53 | `524b1ac7` | Spec: version numbers at landing (12.38) |
| 04:00 | `a67af073` (merge) | Merge remote-tracking branch 'origin/main' into start-room-8-fin |
| 04:18 | `99886485` | Start room: a press on "Do not join" counts to the last frame, and the waiting card's ends say things once (3.2.8 stage 8) |
| 04:20 | `9151388b` (merge) | Merge start-on-the-road (merge queue, batch 115) |
| 04:20 | `42bb549b` | Spec: next rows in queue order (merge queue, batch 115) |
| 04:55 | `1fe67d81` | Spec: version numbers at landing (12.39) |
| 05:19 | `056a0ee2` (merge) | Merge start-room-8 (merge queue, batch 116) |
| 05:19 | `b9ccdf52` | Spec: next rows in queue order (merge queue, batch 116) |
| 05:20 | `a0973cfc` (merge) | Merge remote-tracking branch 'origin/main' into start-room-9 |
| 05:47 | `8e3a4a87` | Bikes: the review's findings fixed – guard, fork paint, cable, no frame waits for a close bike |
| 06:11 | `6a7d10f6` | Spec: version numbers at landing (12.40) |
| 07:04 | `ab9367b2` | Spec: what the bikes cost, the build before the plan against the final one |
| 08:02 | `d8a50f67` | Start room: subscribe to a planned ride; one line with Join and a soft tone when its room opens (3.2.8 stage 9) |
| 08:39 | `8bc8aee2` (merge) | Merge realism-bikes into realism-to-main (bikes, parts and riders on them) |
| 08:40 | `462e6102` (merge) | Merge origin/main 12.40 into realism-to-main (start room) |
| 08:47 | `2676b631` | Realism work ready for main: version 0.2.17, site sizes, places on the earth |
| 09:07 | `109dd6f0` (merge) | Merge origin/main (12.40) into start-room-9 |
| 09:20 | `b8b38e38` | Realism line: no verge on a square behind the tile's edge, no white band under decks, no sparkling stones in the shade, no olive portal ring, no dark line at gravel's edge |
| 09:40 | `d6ffc46b` | Start room, stage 9: a moved ride has a new line after "Not now", and the question takes no press at first |
| 09:52 | `80ea53f0` | drive.sh: the map check needs no exception for the start room (--world always rides) |
| 10:42 | `6c35cee8` | Forest on Medium as fast as main again: nearer crown patterns, shadows cast once |
| 11:17 | `6ef85907` (merge) | Merge start-room-9 (merge queue, batch 117) |
| 11:17 | `baf610f4` | Spec: version numbers at landing (12.41) |
| 11:24 | `9b43f7c5` | Spec: the measured sizes of both sites |
| 11:24 | `bf480b3d` (merge) | Merge origin/main 12.41 into realism-to-main (ride line, planned rides) |
| 12:07 | `9ec5d665` | Dry ground beside a road is never blue: the roadside photo's blue shadows become ground |
| 12:50 | `ec9c05e7` (merge) | Merge r2m-look-fixes into realism-to-main (road.overlap at a tile's edge, tunnel decks, shaded stones, portal ring) |
| 12:50 | `1b79ac63` (merge) | Merge r2m-forest-medium into realism-to-main (forest on Medium as fast as main) |
| 12:50 | `34add611` (merge) | Merge r2m-blue-ground into realism-to-main (no blue ground beside shaded roads) |
| 14:23 | `e735f125` | One road surface: no gap where a road bends back over itself at a tile's edge |
| 14:37 | `f9465445` | Navi: the route line goes on past the next junction from the first frame |
| 15:15 | `503ffa33` | Navi: the route line's test tries both orders of the two systems |
| 15:40 | `8c90bb95` | Start room: a ride begins when the rider sees it, and is prepared while the rider is in the room (3.2.8 stage 10) |
| 16:19 | `a97609b6` (merge) | Merge realism-to-main (merge queue, batch 118) |
| 16:19 | `399f9f2b` | Spec: version numbers at landing (13.12, 13.11, 13.10, 13.09, 13.08, 13.07, 13.06, 13.05, 13.04, 13.03, 13.02, 13.01, 13.00, 12.99, 12.98, 12.97, 12.96, 12.95, 12.94, 12.93, 12.92, 12.91, 12.90, 12.89, 12.88, 12.87, 12.86, 12.85, 12.84, 12.83, 12.82, 12.81, 12.80, 12.79, 12.78, 12.77, 12.76, 12.75, 12.74, 12.73, 12.72, 12.71, 12.70, 12.69, 12.68, 12.67, 12.66, 12.65, 12.64, 12.63, 12.62, 12.61, 12.60, 12.59, 12.58, 12.57, 12.56, 12.55, 12.54, 12.53, 12.52, 12.51, 12.50, 12.49, 12.48, 12.47, 12.46, 12.45, 12.44, 12.43, 12.42) |
| 16:40 | `6f8a8bb2` (merge) | Merge origin/main into start-room-10 |
| 18:25 | `8d4dcf8a` | Start room: what a card may fetch before the press, and what waits for the first picture (3.2.8 stage 10) |
| 19:32 | `baf4184e` | Windows installer: one MSI in two languages, built from the zip's folder, with an uninstall page |
| 19:47 | `9a5ab27d` | Start room: the start times measured with textures (3.2.8 stage 10) |
| 20:35 | `2a165aff` (merge) | Merge start-room-10 (merge queue, batch 119) |
| 20:35 | `c0b50e15` | Spec: version numbers at landing (13.13) |
| 20:55 | `b1669849` | Windows installer: the link test asks the link itself, and names no app it does not start |
| 21:17 | `c8d03880` | A link that names only a place of a map starts a free ride there (3.2.1) |
| 22:00 | `08e7af19` | Windows installer: the uninstall page is operated by the test, each choice compared for real |
| 22:29 | `a68fafe0` | A place named by at=, pick= or --start-at opens its own region of the earth (3.2.1) |
| 23:03 | `8ad96db0` (merge) | Merge remote-tracking branch 'origin/main' into windows-installer-2 |
| 23:11 | `ebbdb997` (merge) | Merge ride-link-place (merge queue, batch 120) |
| 23:11 | `06ea3b2e` | Spec: version numbers at landing (13.14) |
| 23:18 | `6fde28e5` | Windows installer: Studio's work beside a downloaded world stays, updates find every language and scope |
| 23:28 | `3616596e` (merge) | Merge remote-tracking branch 'origin/main' into windows-installer-2 |

## Builds and build servers

21 build/test runs on the build machines, 4.4 h in total, 2 failed; 1431 server samples; cargo compiled 5 crates in 0.4 h, 0.8 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 5% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 99% |
| <machine> | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| leela | 14 | 2.0 | 0.1 | 0 | 0.2 | 1 | 92% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 97% |
| marge | 3 | 2.3 | 0.3 | 5 | 0.6 | 0 | 100% |
| ocw-ibg-build | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| paris | 4 | 0.0 | 0.0 | 0 | 0.0 | 1 | 100% |

Failed runs:

- 04:39 leela: `cargo test -p ocw-assets --release --lib -- --nocapture rear_cable 2>&1 | grep -` (exit 1, log `build-log/043946-leela-1311937.log`)
- 04:44 paris: `node --version; rustup target add wasm32-unknown-unknown >/dev/null 2>&1; cargo ` (exit 127, log `build-log/044420-paris-1319532.log`)

Longest runs:

- 55 min on marge: `bash scripts/zz-web.sh`
- 45 min on marge: `cargo build --release -p ocw-desktop 2>&1 | tail -2; ls -l ../OCW-realism-bikes-`
- 43 min on leela: `set -o pipefail; rm -rf test-output/bike-shots/final/after; python3 scripts/zz-b`
- 39 min on leela: `set -o pipefail; rm -rf test-output/bike-shots/final/before; python3 scripts/zz-`
- 36 min on marge: `cargo build --release -p ocw-desktop 2>&1 | tail -2 && make web 2>&1 | tail -5 &`

## Token usage

607.7 M tokens in 2,680 model messages (output 3.1 M, cache reads 478.0 M, cache writes 126.7 M, uncached input 6 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 320.0 M | 1.7 M | 1,488 |
| Build, release & infra | 171.8 M | 1.0 M | 727 |
| Art project | 67.7 M | 154 k | 270 |
| Riders & bikes | 38.4 M | 176 k | 158 |
| Materials & look | 7.9 M | 27 k | 30 |
| Multiplayer & server | 1.5 M | 4 k | 6 |
| UI & menus | 304 k | 0 k | 1 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: build | Build, release & infra | 121.9 M | 641 k |
| agent: finish | Other | 90.4 M | 445 k |
| coordination | Art project | 77.5 M | 177 k |
| agent: finish:bikes | Riders & bikes | 29.2 M | 121 k |
| agent: review | Other | 27.2 M | 177 k |
| agent: Day video for 2026-12-27 | Other | 23.0 M | 74 k |
| agent: build-installer | Build, release & infra | 21.0 M | 179 k |
| agent: look-and-roads | Other | 16.3 M | 76 k |
| agent: main-readiness | Other | 15.4 M | 58 k |
| agent: build stage 1 | Build, release & infra | 14.5 M | 135 k |
| agent: speed | Other | 13.7 M | 56 k |
| agent: road gate+look | Other | 12.4 M | 58 k |
| agent: one tree | Other | 11.8 M | 67 k |
| agent: join+release | Build, release & infra | 11.4 M | 60 k |
| agent: Forest at Medium as fast as main | Other | 11.4 M | 46 k |
| agent: review:bikes | Riders & bikes | 9.2 M | 55 k |
| agent: fix | Other | 9.2 M | 68 k |
| agent: fix link | Other | 8.7 M | 42 k |
| agent: leela: shared slots, WebKit check | Other | 8.6 M | 67 k |
| agent: build:5:BK5 - Materials, far level, costs | Materials & look | 7.9 M | 27 k |
| agent: find-and-fix | Other | 7.2 M | 50 k |
| agent: Blue ground beside a forest road | Other | 7.1 M | 33 k |
| agent: finish-installer | Other | 6.0 M | 57 k |
| agent: Finish the realism speed comparison | Other | 5.9 M | 33 k |
| agent: finish stage 1 | Other | 5.5 M | 38 k |
| agent: review-finish | Other | 3.9 M | 22 k |
| agent: join | Other | 3.5 M | 18 k |
| agent: finish link | Other | 3.5 M | 24 k |
| agent: review:merge | Other | 3.3 M | 19 k |
| agent: land | Other | 3.2 M | 19 k |
| agent: review stage 1 | Other | 2.9 M | 23 k |
| agent: review link | Other | 2.3 M | 18 k |
| agent: review-installer | Other | 2.3 M | 25 k |
| agent: merge | Other | 2.1 M | 13 k |
| agent: publish | Other | 2.1 M | 15 k |
| coordination: build the windows installer we planned a longer time ago. | Build, release & infra | 1.8 M | 10 k |
| coordination: yes, put all the files on the file server | Multiplayer & server | 1.5 M | 4 k |
| agent: recount | Other | 1.4 M | 18 k |
| agent: privacy | Other | 1.1 M | 12 k |
| coordination: create a testbuild of main and https://github.com/newkit/OCW/pull/11 and install… | Build, release & infra | 546 k | 3 k |

## CO2 footprint (estimate)

**≈ 37 kg CO2e (10.0–149)** – about as much as 980 kettles of tea water boiled. 98 kWh (39–333). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 86 | 33 | 8.1–140 |
| Build machines and coordinator | 12 | 4.1 | 1.9–9.0 |
| **Total** | 98 | 37 | 10.0–149 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 8.7 busy | 1.1 | 0.39 |
| <machine> | 20.3 busy | 2.0 | 0.70 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 15.5 busy | 1.2 | 0.40 |
| macos | 10.8 busy | 0.32 | 0.11 |
| marge | 21.0 busy | 3.2 | 1.1 |
| ocw-ibg-build | 22.7 busy | 2.3 | 0.78 |
| paris | 12.4 busy | 1.2 | 0.43 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 18 (4.6–77) |
| Build, release & infra | 11 (2.7–44) |
| Riders & bikes | 1.7 (0.39–7.8) |
| Art project | 1.3 (0.12–8.8) |
| Materials & look | 0.79 (0.23–2.9) |
| Multiplayer & server | 0.028 (0.002–0.20) |
| UI & menus | 0.005 (0.000–0.036) |

## Prompts

6 prompts, 3 shown (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 18:22 | create a testbuild of main and https://github.com/newkit/OCW/pull/11 and install it on our mac for testing. if you cant install, just put th |
| 18:23 | build the windows installer we planned a longer time ago. |
| 18:27 | yes, put all the files on the file server |

## Features

80 spec versions added, 0 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 12.35 | The start room has a calendar on its wall and the page *Planned rides* | 00:36 `2a9c4146` | – |
| 12.36 | The earth is the only published map | 01:34 `6750ed5c` | – |
| 12.37 | A desktop rider who rides on the earth joins a room at another place of the same earth | 02:32 `de4c51d7` | – |
| 12.38 | Two build accounts can share one build machine, and a check step that a machine cannot run is no longer recorded as passed | 03:53 `524b1ac7` | – |
| 12.39 | At the start of a ride the rider is on the road from the first picture on | 04:55 `1fe67d81` | – |
| 12.40 | The card of a planned ride waits for its room in the desktop app | 06:11 `6a7d10f6` | – |
| 12.41 | A rider subscribes to a planned ride in the desktop app and is told when its room opens | 11:17 `baf610f4` | – |
| 12.42 | Joint native diagnostics | 16:19 `399f9f2b` | – |
| 12.43 | Live monitoring and video | 16:19 `399f9f2b` | – |
| 12.44 | Desktop frame pacing | 16:19 `399f9f2b` | – |
| 12.45 | The look-regression suite | 16:19 `399f9f2b` | – |
| 12.46 | A world switch frees the old world | 16:19 `399f9f2b` | – |
| 12.47 | The stutter in towns came from the client, not from mesh uploads | 16:19 `399f9f2b` | – |
| 12.48 | The physics model has a version number and a golden reference table | 16:19 `399f9f2b` | – |
| 12.49 | Colour reference test | 16:19 `399f9f2b` | – |
| 12.50 | The server's tick and broadcast, the client's view and the riders' animation are benchmarked at 50, 200 and 500 riders | 16:19 `399f9f2b` | – |
| 12.51 | A check measures how far built roads flatten the climbs of the elevation data | 16:19 `399f9f2b` | – |
| 12.52 | A room's snapshots stay cheap with many riders | 16:19 `399f9f2b` | – |
| 12.53 | Roads by distance on every quality level | 16:19 `399f9f2b` | – |
| 12.54 | Wet roads no longer turn white | 16:19 `399f9f2b` | – |
| 12.55 | A frame no longer writes, copies or searches again what did not change | 16:19 `399f9f2b` | – |
| 12.56 | A perf run shows how many milliseconds the GPU spends per pass, says which frames uploaded meshes or textures | 16:19 `399f9f2b` | – |
| 12.57 | The light's own geometry and an exact reference for global illumination | 16:19 `399f9f2b` | – |
| 12.58 | The simulation tick takes three to four times less CPU at 200 riders, with bit-identical rides | 16:19 `399f9f2b` | – |
| 12.59 | The browser app draws textured roads, ground, houses and bikes, on phones and headsets too | 16:19 `399f9f2b` | – |
| 12.60 | Every part of a bridge carries texture coordinates in metres and says what it is | 16:19 `399f9f2b` | – |
| 12.61 | Bridges are drawn in concrete, stone, timber and steel instead of one flat colour | 16:19 `399f9f2b` | – |
| 12.62 | The ride photographer's planning off the frame | 16:19 `399f9f2b` | – |
| 12.63 | shot.hdr PATH saves the follow camera's picture before colour grading and tonemapping as linear 16-bit floats | 16:19 `399f9f2b` | – |
| 12.64 | The light grid of global illumination on the CPU | 16:19 `399f9f2b` | – |
| 12.65 | The grade that brings the game close to the pictures the user graded | 16:19 `399f9f2b` | – |
| 12.66 | The desktop app knows how much memory the graphics card has | 16:19 `399f9f2b` | – |
| 12.67 | The right roofs | 16:19 `399f9f2b` | – |
| 12.68 | Camera, weather, wind and season reach the shaders through one shared buffer | 16:19 `399f9f2b` | – |
| 12.69 | Colour looks in the app, for the developer | 16:19 `399f9f2b` | – |
| 12.70 | Trees are drawn without a test per pixel wherever none is needed | 16:19 `399f9f2b` | – |
| 12.71 | True base colours under the textures | 16:19 `399f9f2b` | – |
| 12.72 | Shaded sides get the sky's light from above and the ground's from below | 16:19 `399f9f2b` | – |
| 12.73 | Phones and headsets get a real sky | 16:19 `399f9f2b` | – |
| 12.74 | Bark, leaf and needle pictures for the trees | 16:19 `399f9f2b` | – |
| 12.75 | The trees near the rider wear real bark | 16:19 `399f9f2b` | – |
| 12.76 | The desktop's sky is as deep and blue as it should be | 16:19 `399f9f2b` | – |
| 12.77 | The browser app takes between about a half and a fifth of the memory it took on phones when riding streamed maps | 16:19 `399f9f2b` | – |
| 12.78 | Riders, bikes, cars, animals and aircraft get the sky's light from above and the ground's from below, like the world around them | 16:19 `399f9f2b` | – |
| 12.79 | A capture with pixels that are no light now fails its run, and the ones found are gone | 16:19 `399f9f2b` | – |
| 12.80 | The light grid is drawn | 16:19 `399f9f2b` | – |
| 12.81 | Riders, bikes, cars and everything else that stands free sit in the same measured light as the road under them | 16:19 `399f9f2b` | – |
| 12.82 | The trees' crowns show leaves, needles and fronds instead of smooth flat sides, in the crowns' own colours of the season | 16:19 `399f9f2b` | – |
| 12.83 | Real plants beside the road | 16:19 `399f9f2b` | – |
| 12.84 | Window shutters and front doors have a picture | 16:19 `399f9f2b` | – |
| 12.85 | The road vehicles have materials | 16:19 `399f9f2b` | – |
| 12.86 | Bumps are bumps again | 16:19 `399f9f2b` | – |
| 12.87 | Under a road without a bridge of its own the light is that of a roof, not of a filled bank | 16:19 `399f9f2b` | – |
| 12.88 | The light grid is there two to four seconds after the start instead of up to 17, sends a fraction of the data and measures ahead of the rider first | 16:19 `399f9f2b` | – |
| 12.89 | The city bus, both lorries and the tractor have real shapes | 16:19 `399f9f2b` | – |
| 12.90 | The motorbike looks like one, and a person rides it | 16:19 `399f9f2b` | – |
| 12.91 | Cars and the van have the bodies of real ones | 16:19 `399f9f2b` | – |
| 12.92 | Faces and clothes in the shade are no longer olive green, and dry slopes no longer shine as if they were wet | 16:19 `399f9f2b` | – |
| 12.93 | The walls beside the roads are of stone or concrete, fences and gates of weathered wood, guard rails and posts of galvanised steel | 16:19 `399f9f2b` | – |
| 12.94 | Cobbles and asphalt no longer smear on the outside of a bend | 16:19 `399f9f2b` | – |
| 12.95 | Cobbles and asphalt no longer smear on junctions | 16:19 `399f9f2b` | – |
| 12.96 | Verges no longer smear | 16:19 `399f9f2b` | – |
| 12.97 | At night the moon lights the light grid as the sun does by day | 16:19 `399f9f2b` | – |
| 12.98 | No streaks on the carriageway of the streamed worlds | 16:19 `399f9f2b` | – |
| 12.99 | The new ground, plants and road vehicles are warmed up under the start cover, and far plants come and go within the frame's share of building | 16:19 `399f9f2b` | – |
| 13.00 | Textured ground is matt when dry, and as dark as its material when wet | 16:19 `399f9f2b` | – |
| 13.01 | The board of open rooms hangs in the start room's own light, and ground and water keep off the roads as the new road meshes draw them | 16:19 `399f9f2b` | – |
| 13.02 | Shade, dark ground and roads at night have the light of real ones | 16:19 `399f9f2b` | – |
| 13.03 | The ride has the colours of the user's graded pictures | 16:19 `399f9f2b` | – |
| 13.04 | The realism line has one road surface like main, near and far, in its own textures, and a tile's build takes no more memory for it | 16:19 `399f9f2b` | – |
| 13.05 | A dense forest on Medium runs as fast as before the realism work again | 16:19 `399f9f2b` | – |
| 13.06 | Four faults of the realism line's roads and walls are gone | 16:19 `399f9f2b` | – |
| 13.07 | Bikes have three levels of detail, their wheels are built like wheels, their frames and forks are moulded in one piece with each bike's own lines | 16:19 `399f9f2b` | – |
| 13.08 | Far roads are one surface like the near ones, tarmac and gravel keep their texture's size where they meet | 16:19 `399f9f2b` | – |
| 13.09 | The realism work is part of main | 16:19 `399f9f2b` | – |
| 13.10 | Dry ground beside a road is never the colour of water | 16:19 `399f9f2b` | – |
| 13.11 | No gap in a road where it bends back over itself at a tile's edge | 16:19 `399f9f2b` | – |
| 13.12 | The navi's route line goes on past the next junction from the first frame | 16:19 `399f9f2b` | – |
| 13.13 | A ride from the start room is in sight in about half the time or less when it could be prepared, and it begins when the rider sees it | 20:35 `c0b50e15` | – |
| 13.14 | A link that names only a place of a map starts a free ride there, in both apps | 23:11 `06ea3b2e` | – |

## Agent jobs

22 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Start room stage 7: planned rides and the calendar on the wall | wf_95fd4 | 00:37 | 00:37 | merged |  | `2a9c4146` |
| Start room stage 8: waiting for a planned ride with a countdown | wf_2a9c2 | 00:38 | 06:12 | merged |  | `6a7d10f6` |
| Day video for 2026-12-27 | ae0b5c9a | 00:38 | 02:35 | merged |  | `a049d16` |
| Apps and tools no longer look for the old per-region grids | wf_c1e1a | 00:42 | 01:35 | merged |  | `6750ed5c` |
| Joining a server on the earth map must not be refused | wf_7e07d | 00:42 | 02:34 | merged |  | `de4c51d7` |
| Realism: the graded colours on by default and the Vivid color mode slider | wf_8eb8d | 02:01 | 02:02 | merged |  | `534cd5c6` |
| leela: two build accounts share the slots; WebKit check says when it cannot run | af61f35a | 02:33 | 03:54 | merged |  | `524b1ac7` |
| Realism goes to main: one branch with PR 5 and the newest main | wf_68159 | 02:36 | 16:21 | merged |  | `399f9f2b` |
| Realism goes to main, part 2: colours, main 12.37, speed, pictures | wf_bb561 | 02:37 | 16:21 | merged |  | `399f9f2b` |
| Browser start: the rider no longer sits in the ground before the road is there | wf_188ce | 04:21 | 04:56 | merged |  | `1fe67d81` |
| Start room stage 9: subscribe to a ride, a line with Join when its room opens | wf_c3c8f | 05:20 | 11:39 | merged |  | `baf610f4` |
| Realism: realistic bikes (Fable plans and builds) | wf_698d9 | 07:06 | 07:06 | reported |  |  |
| Art project: count all agents' tokens, correct 21 to 27 December | wf_4ba49 | 08:30 | 10:22 | merged |  | `60ac2f38` |
| Realism goes to main, part 3: fixes, bikes, newest main, landing | wf_r2m3 | 08:39 | 08:39 | abandoned |  |  |
| Realism goes to main, part 3: fixes, bikes, newest main, landing | wf_bfbaf | 08:40 | 16:21 | merged |  | `399f9f2b` |
| Realism: finish the speed comparison with main | ad9219b7 | 08:40 | 09:33 | reported |  |  |
| Realism: forest at Medium as fast as main | a5922129 | 09:33 | 16:21 | merged |  | `399f9f2b` |
| Start room stage 10: the first ride starts faster | wf_d0fe7 | 11:18 | 20:36 | merged |  | `c0b50e15` |
| Realism: blue ground beside a forest road | a85767a9 | 11:19 | 16:21 | merged |  | `399f9f2b` |
| Windows installer (MSI) as planned in 11.7 | wf_400af | 18:25 |  | started |  |  |
| Simpler workshop stage 1: the new order, trial pictures | wf_9ad0c | 20:37 |  | started |  |  |
| Ride page: a link with a place but no route starts a ride | wf_f1d84 | 20:37 | 23:36 | merged |  | `06ea3b2e` |

## Incidents

31 collected (github-ci-failed 1, github-ci-passed 1, machine-offline 13, machine-online 11, oom-kill 4, runs-failed 1), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 02:40 | oom-kill | deb | OOM killer stopped ocw-job-809450-1798422024.scope |
| 02:42 | oom-kill | deb | OOM killer stopped ocw-job-838795-1798422138.scope |
| 02:44 | oom-kill | deb | OOM killer stopped ocw-job-865770-1798422246.scope |
| 02:46 | machine-offline | macos | macos unreachable (no route to host) |
| 02:47 | oom-kill | deb | OOM killer stopped ocw-job-904507-1798422471.scope |
| 03:01 | machine-online | macos | macos back online |
| 03:35 | machine-offline | macos | macos unreachable (no route to host) |
| 03:50 | machine-online | macos | macos back online |
| 04:00 | machine-offline | paris | paris unreachable (timeout) |
| 04:00 | machine-offline | macos | macos unreachable (timeout) |
| 04:01 | machine-online | paris | paris back online |
| 04:01 | machine-online | macos | macos back online |
| 08:34 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 08:35 | machine-online | Win11Builder | Win11Builder back online |
| 13:24 | machine-offline | macos | macos unreachable (no route to host) |
| 13:40 | machine-online | macos | macos back online |
| 20:38 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 20:43 | machine-online | Win11Builder | Win11Builder back online |
| 21:16 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:17 | machine-online | Win11Builder | Win11Builder back online |
| 21:18 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:20 | machine-online | Win11Builder | Win11Builder back online |
| 22:09 | machine-offline | leela | leela unreachable (timeout) |
| 22:10 | machine-online | Weela | Weela back online |
| 23:18 | runs-failed | Win11Builder, <machine>, leela, macos, marge, ocw-ibg-build, paris | 39 failed remote.sh runs (Win11Builder 5, <machine> 7, leela 11, macos 2, marge 10, ocw-ibg-build 3, paris 1) |
| 23:19 | machine-offline | Weela | Weela unreachable (timeout) |
| 23:40 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 23:45 | machine-online | Win11Builder | Win11Builder back online |
| 02:00 | github-ci-failed | github | GitHub CI of main fails at 2a9c4146d8: GitHub names no failing job |
| 02:16 | github-ci-passed | github | GitHub CI of main passes again at 6750ed5cd6 (failed since 2026-12-28 00:37) |

## Media

| Time | File |
|---|---|
| 00:38:51 | [003851-c3f-looks-more-vivid-forest-road.jpg](003851-c3f-looks-more-vivid-forest-road.jpg) |
| 00:39:25 | [003925-c3f-looks-more-vivid-town-noon.jpg](003925-c3f-looks-more-vivid-town-noon.jpg) |
| 00:39:57 | [003957-c3f-looks-more-vivid-coast.jpg](003957-c3f-looks-more-vivid-coast.jpg) |
| 00:40:24 | [004024-c3f-looks-more-vivid-teide.jpg](004024-c3f-looks-more-vivid-teide.jpg) |
| 00:40:58 | [004058-c3f-looks-more-vivid-rain.jpg](004058-c3f-looks-more-vivid-rain.jpg) |
| 00:41:54 | [004154-c3f-looks-more-vivid-golden-hour.jpg](004154-c3f-looks-more-vivid-golden-hour.jpg) |
| 00:43:57 | [004357-c3f-looks-more-vivid-night.jpg](004357-c3f-looks-more-vivid-night.jpg) |
| 00:45:40 | [004540-c3f-looks-dark-vivid-moonlight-ride.jpg](004540-c3f-looks-dark-vivid-moonlight-ride.jpg) |
| 00:46:53 | [004653-c3f-looks-dark-vivid-overcast.jpg](004653-c3f-looks-dark-vivid-overcast.jpg) |
| 00:47:24 | [004724-c3f-looks-edits-vivid-snow-forest.jpg](004724-c3f-looks-edits-vivid-snow-forest.jpg) |
| 00:47:47 | [004747-c3f-looks-edits-vivid-snow-hill.jpg](004747-c3f-looks-edits-vivid-snow-hill.jpg) |
| 00:48:11 | [004811-c3f-looks-edits-vivid-green-hills.jpg](004811-c3f-looks-edits-vivid-green-hills.jpg) |
| 00:49:37 | [004937-c3f-looks-edits-vivid-snow-dusk.jpg](004937-c3f-looks-edits-vivid-snow-dusk.jpg) |
| 00:50:36 | [005036-c3f-looks-edits-vivid-snowfall.jpg](005036-c3f-looks-edits-vivid-snowfall.jpg) |
| 00:51:08 | [005108-c3f-looks-edits-vivid-dry-summit.jpg](005108-c3f-looks-edits-vivid-dry-summit.jpg) |
| 00:52:51 | [005251-c3f-looks-edits-vivid-village-low-sun.jpg](005251-c3f-looks-edits-vivid-village-low-sun.jpg) |
| 00:53:25 | [005325-c3f-looks-edits-textured-vivid-snow-forest.jpg](005325-c3f-looks-edits-textured-vivid-snow-forest.jpg) |
| 00:54:14 | [005414-c3f-looks-edits-textured-vivid-snow-hill.jpg](005414-c3f-looks-edits-textured-vivid-snow-hill.jpg) |
| 00:54:45 | [005445-c3f-looks-edits-textured-vivid-green-hills.jpg](005445-c3f-looks-edits-textured-vivid-green-hills.jpg) |
| 00:56:03 | [005603-c3f-looks-edits-textured-vivid-snow-dusk.jpg](005603-c3f-looks-edits-textured-vivid-snow-dusk.jpg) |
| 00:57:11 | [005711-c3f-looks-edits-textured-vivid-snowfall.jpg](005711-c3f-looks-edits-textured-vivid-snowfall.jpg) |
| 00:57:32 | [005732-c3f-looks-edits-textured-vivid-dry-summit.jpg](005732-c3f-looks-edits-textured-vivid-dry-summit.jpg) |
| 00:58:05 | [005805-c3f-looks-edits-textured-vivid-village-low-sun.jpg](005805-c3f-looks-edits-textured-vivid-village-low-sun.jpg) |
| 01:22:11 | [012211-c3f-review-pictures-autumn-forest-c0.jpg](012211-c3f-review-pictures-autumn-forest-c0.jpg) |
| 01:22:11 | [012211-c3f-review-pictures-autumn-forest-d50.jpg](012211-c3f-review-pictures-autumn-forest-d50.jpg) |
| 01:22:23 | [012223-c3f-review-pictures-dark-skin-overcast-c0.jpg](012223-c3f-review-pictures-dark-skin-overcast-c0.jpg) |
| 01:22:23 | [012223-c3f-review-pictures-dark-skin-overcast-d50.jpg](012223-c3f-review-pictures-dark-skin-overcast-d50.jpg) |
| 01:22:42 | [012242-c3f-review-pictures-dusk-town-c0.jpg](012242-c3f-review-pictures-dusk-town-c0.jpg) |
| 01:22:42 | [012242-c3f-review-pictures-dusk-town-d50.jpg](012242-c3f-review-pictures-dusk-town-d50.jpg) |
| 01:24:22 | [012422-c3f-review-pictures-far-forest-haze-c0.jpg](012422-c3f-review-pictures-far-forest-haze-c0.jpg) |
| 01:24:22 | [012422-c3f-review-pictures-far-forest-haze-d50.jpg](012422-c3f-review-pictures-far-forest-haze-d50.jpg) |
| 01:24:46 | [012446-c3f-review-pictures-far-valley-an-c0.jpg](012446-c3f-review-pictures-far-valley-an-c0.jpg) |
| 01:24:46 | [012446-c3f-review-pictures-far-valley-an-d50.jpg](012446-c3f-review-pictures-far-valley-an-d50.jpg) |
| 01:25:07 | [012507-c3f-review-pictures-fog-forest-c0.jpg](012507-c3f-review-pictures-fog-forest-c0.jpg) |
| 01:25:07 | [012507-c3f-review-pictures-fog-forest-d50.jpg](012507-c3f-review-pictures-fog-forest-d50.jpg) |
| 01:25:21 | [012521-c3f-review-pictures-night-lamps-side-c0.jpg](012521-c3f-review-pictures-night-lamps-side-c0.jpg) |
| 01:25:21 | [012521-c3f-review-pictures-night-lamps-side-d50.jpg](012521-c3f-review-pictures-night-lamps-side-d50.jpg) |
| 01:27:50 | [012750-c3f-review-pictures-snow-noon-close-c0.jpg](012750-c3f-review-pictures-snow-noon-close-c0.jpg) |
| 01:27:51 | [012751-c3f-review-pictures-snow-noon-close-d50.jpg](012751-c3f-review-pictures-snow-noon-close-d50.jpg) |
| 01:28:02 | [012802-c3f-review-pictures-sunrise-snow-c0.jpg](012802-c3f-review-pictures-sunrise-snow-c0.jpg) |
| 01:28:02 | [012802-c3f-review-pictures-sunrise-snow-d50.jpg](012802-c3f-review-pictures-sunrise-snow-d50.jpg) |
| 01:28:24 | [012824-c3f-review-pictures-sunset-coast-c0.jpg](012824-c3f-review-pictures-sunset-coast-c0.jpg) |
| 01:28:25 | [012825-c3f-review-pictures-sunset-coast-d50.jpg](012825-c3f-review-pictures-sunset-coast-d50.jpg) |
| 01:28:37 | [012837-c3f-review-pictures-teide-morning-c0.jpg](012837-c3f-review-pictures-teide-morning-c0.jpg) |
| 01:28:37 | [012837-c3f-review-pictures-teide-morning-d50.jpg](012837-c3f-review-pictures-teide-morning-d50.jpg) |
| 01:28:47 | [012847-c3f-review-pictures-white-kit-back-low-sun-c0.jpg](012847-c3f-review-pictures-white-kit-back-low-sun-c0.jpg) |
| 01:28:47 | [012847-c3f-review-pictures-white-kit-back-low-sun-d50.jpg](012847-c3f-review-pictures-white-kit-back-low-sun-d50.jpg) |
| 01:28:56 | [012856-c3f-review-pictures-white-kit-face-c0.jpg](012856-c3f-review-pictures-white-kit-face-c0.jpg) |
| 01:28:56 | [012856-c3f-review-pictures-white-kit-face-d50.jpg](012856-c3f-review-pictures-white-kit-face-d50.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-autumn-forest.jpg](013332-realism-colours-final-after-autumn-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-coast.jpg](013332-realism-colours-final-after-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-dark-skin-overcast.jpg](013332-realism-colours-final-after-dark-skin-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-dry-summit-textured.jpg](013332-realism-colours-final-after-dry-summit-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-dry-summit.jpg](013332-realism-colours-final-after-dry-summit.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-dusk-town.jpg](013332-realism-colours-final-after-dusk-town.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-far-forest-haze.jpg](013332-realism-colours-final-after-far-forest-haze.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-far-valley-an.jpg](013332-realism-colours-final-after-far-valley-an.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-fog-forest.jpg](013332-realism-colours-final-after-fog-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-forest-road.jpg](013332-realism-colours-final-after-forest-road.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-golden-hour.jpg](013332-realism-colours-final-after-golden-hour.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-green-hills-textured.jpg](013332-realism-colours-final-after-green-hills-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-green-hills.jpg](013332-realism-colours-final-after-green-hills.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-moonlight-ride.jpg](013332-realism-colours-final-after-moonlight-ride.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-night-lamps-side.jpg](013332-realism-colours-final-after-night-lamps-side.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-night.jpg](013332-realism-colours-final-after-night.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-overcast.jpg](013332-realism-colours-final-after-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-rain.jpg](013332-realism-colours-final-after-rain.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-dusk-textured.jpg](013332-realism-colours-final-after-snow-dusk-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-dusk.jpg](013332-realism-colours-final-after-snow-dusk.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-forest-textured.jpg](013332-realism-colours-final-after-snow-forest-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-forest.jpg](013332-realism-colours-final-after-snow-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-hill-textured.jpg](013332-realism-colours-final-after-snow-hill-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-hill.jpg](013332-realism-colours-final-after-snow-hill.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snow-noon-close.jpg](013332-realism-colours-final-after-snow-noon-close.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snowfall-textured.jpg](013332-realism-colours-final-after-snowfall-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-snowfall.jpg](013332-realism-colours-final-after-snowfall.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-sunrise-snow.jpg](013332-realism-colours-final-after-sunrise-snow.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-sunset-coast.jpg](013332-realism-colours-final-after-sunset-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-teide-morning.jpg](013332-realism-colours-final-after-teide-morning.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-teide.jpg](013332-realism-colours-final-after-teide.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-town-noon.jpg](013332-realism-colours-final-after-town-noon.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-village-low-sun-textured.jpg](013332-realism-colours-final-after-village-low-sun-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-village-low-sun.jpg](013332-realism-colours-final-after-village-low-sun.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-white-kit-back-low-sun.jpg](013332-realism-colours-final-after-white-kit-back-low-sun.jpg) |
| 01:33:32 | [013332-realism-colours-final-after-white-kit-face.jpg](013332-realism-colours-final-after-white-kit-face.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-autumn-forest.jpg](013332-realism-colours-final-before-autumn-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-coast.jpg](013332-realism-colours-final-before-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-dark-skin-overcast.jpg](013332-realism-colours-final-before-dark-skin-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-dry-summit-textured.jpg](013332-realism-colours-final-before-dry-summit-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-dry-summit.jpg](013332-realism-colours-final-before-dry-summit.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-dusk-town.jpg](013332-realism-colours-final-before-dusk-town.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-far-forest-haze.jpg](013332-realism-colours-final-before-far-forest-haze.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-far-valley-an.jpg](013332-realism-colours-final-before-far-valley-an.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-fog-forest.jpg](013332-realism-colours-final-before-fog-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-forest-road.jpg](013332-realism-colours-final-before-forest-road.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-golden-hour.jpg](013332-realism-colours-final-before-golden-hour.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-green-hills-textured.jpg](013332-realism-colours-final-before-green-hills-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-green-hills.jpg](013332-realism-colours-final-before-green-hills.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-moonlight-ride.jpg](013332-realism-colours-final-before-moonlight-ride.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-night-lamps-side.jpg](013332-realism-colours-final-before-night-lamps-side.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-night.jpg](013332-realism-colours-final-before-night.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-overcast.jpg](013332-realism-colours-final-before-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-rain.jpg](013332-realism-colours-final-before-rain.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-dusk-textured.jpg](013332-realism-colours-final-before-snow-dusk-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-dusk.jpg](013332-realism-colours-final-before-snow-dusk.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-forest-textured.jpg](013332-realism-colours-final-before-snow-forest-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-forest.jpg](013332-realism-colours-final-before-snow-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-hill-textured.jpg](013332-realism-colours-final-before-snow-hill-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-hill.jpg](013332-realism-colours-final-before-snow-hill.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snow-noon-close.jpg](013332-realism-colours-final-before-snow-noon-close.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snowfall-textured.jpg](013332-realism-colours-final-before-snowfall-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-snowfall.jpg](013332-realism-colours-final-before-snowfall.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-sunrise-snow.jpg](013332-realism-colours-final-before-sunrise-snow.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-sunset-coast.jpg](013332-realism-colours-final-before-sunset-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-teide-morning.jpg](013332-realism-colours-final-before-teide-morning.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-teide.jpg](013332-realism-colours-final-before-teide.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-town-noon.jpg](013332-realism-colours-final-before-town-noon.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-village-low-sun-textured.jpg](013332-realism-colours-final-before-village-low-sun-textured.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-village-low-sun.jpg](013332-realism-colours-final-before-village-low-sun.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-white-kit-back-low-sun.jpg](013332-realism-colours-final-before-white-kit-back-low-sun.jpg) |
| 01:33:32 | [013332-realism-colours-final-before-white-kit-face.jpg](013332-realism-colours-final-before-white-kit-face.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-autumn-forest.jpg](013332-realism-colours-final-joined-autumn-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-coast.jpg](013332-realism-colours-final-joined-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-dark-skin-overcast.jpg](013332-realism-colours-final-joined-dark-skin-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-dusk-town.jpg](013332-realism-colours-final-joined-dusk-town.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-far-forest-haze.jpg](013332-realism-colours-final-joined-far-forest-haze.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-far-valley-an.jpg](013332-realism-colours-final-joined-far-valley-an.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-fog-forest.jpg](013332-realism-colours-final-joined-fog-forest.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-forest-road.jpg](013332-realism-colours-final-joined-forest-road.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-golden-hour.jpg](013332-realism-colours-final-joined-golden-hour.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-moonlight-ride.jpg](013332-realism-colours-final-joined-moonlight-ride.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-night-lamps-side.jpg](013332-realism-colours-final-joined-night-lamps-side.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-night.jpg](013332-realism-colours-final-joined-night.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-overcast.jpg](013332-realism-colours-final-joined-overcast.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-rain.jpg](013332-realism-colours-final-joined-rain.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-skin-dark-overcast-0-reviewed-now.jpg](013332-realism-colours-final-joined-skin-dark-overcast-0-reviewed-now.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-skin-low-sun-0-reviewed-now.jpg](013332-realism-colours-final-joined-skin-low-sun-0-reviewed-now.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-snow-noon-close.jpg](013332-realism-colours-final-joined-snow-noon-close.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-sunrise-snow.jpg](013332-realism-colours-final-joined-sunrise-snow.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-sunset-coast.jpg](013332-realism-colours-final-joined-sunset-coast.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-teide-morning.jpg](013332-realism-colours-final-joined-teide-morning.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-teide.jpg](013332-realism-colours-final-joined-teide.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-town-noon.jpg](013332-realism-colours-final-joined-town-noon.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-white-kit-back-low-sun.jpg](013332-realism-colours-final-joined-white-kit-back-low-sun.jpg) |
| 01:33:32 | [013332-realism-colours-final-joined-white-kit-face.jpg](013332-realism-colours-final-joined-white-kit-face.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-folding-r-side.jpg](014524-realism-bikes-s5-final-folding-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-folding-w-front34.jpg](014524-realism-bikes-s5-final-folding-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-folding-w-rear34-close.jpg](014524-realism-bikes-s5-final-folding-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-gravel-dr-ride-rear.jpg](014524-realism-bikes-s5-final-gravel-dr-ride-rear.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-gravel-dr-ride.jpg](014524-realism-bikes-s5-final-gravel-dr-ride.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-gravel-r-side.jpg](014524-realism-bikes-s5-final-gravel-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-gravel-w-front34.jpg](014524-realism-bikes-s5-final-gravel-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-gravel-w-rear34-close.jpg](014524-realism-bikes-s5-final-gravel-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-mtb-hardtail-dr-ride-rear.jpg](014524-realism-bikes-s5-final-mtb-hardtail-dr-ride-rear.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-mtb-hardtail-dr-ride.jpg](014524-realism-bikes-s5-final-mtb-hardtail-dr-ride.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-mtb-hardtail-r-side.jpg](014524-realism-bikes-s5-final-mtb-hardtail-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-mtb-hardtail-w-front34.jpg](014524-realism-bikes-s5-final-mtb-hardtail-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-mtb-hardtail-w-rear34-close.jpg](014524-realism-bikes-s5-final-mtb-hardtail-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-r-far-natural.jpg](014524-realism-bikes-s5-final-r-far-natural.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-r-far.jpg](014524-realism-bikes-s5-final-r-far.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-r-low-sun.jpg](014524-realism-bikes-s5-final-r-low-sun.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-r-rider-distance.jpg](014524-realism-bikes-s5-final-r-rider-distance.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-newkit-dr-ride-rear.jpg](014524-realism-bikes-s5-final-road-aero-newkit-dr-ride-rear.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-newkit-dr-ride.jpg](014524-realism-bikes-s5-final-road-aero-newkit-dr-ride.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-newkit-r-side.jpg](014524-realism-bikes-s5-final-road-aero-newkit-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-newkit-w-front34.jpg](014524-realism-bikes-s5-final-road-aero-newkit-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-newkit-w-rear34-close.jpg](014524-realism-bikes-s5-final-road-aero-newkit-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-r-side.jpg](014524-realism-bikes-s5-final-road-aero-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-w-front34.jpg](014524-realism-bikes-s5-final-road-aero-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-aero-w-rear34-close.jpg](014524-realism-bikes-s5-final-road-aero-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-climbing-r-side.jpg](014524-realism-bikes-s5-final-road-climbing-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-climbing-w-front34.jpg](014524-realism-bikes-s5-final-road-climbing-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-climbing-w-rear34-close.jpg](014524-realism-bikes-s5-final-road-climbing-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-endurance-dr-ride-rear.jpg](014524-realism-bikes-s5-final-road-endurance-dr-ride-rear.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-endurance-dr-ride.jpg](014524-realism-bikes-s5-final-road-endurance-dr-ride.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-endurance-r-side.jpg](014524-realism-bikes-s5-final-road-endurance-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-endurance-w-front34.jpg](014524-realism-bikes-s5-final-road-endurance-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-road-endurance-w-rear34-close.jpg](014524-realism-bikes-s5-final-road-endurance-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-tt-r-side.jpg](014524-realism-bikes-s5-final-tt-r-side.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-tt-w-front34.jpg](014524-realism-bikes-s5-final-tt-w-front34.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-tt-w-rear34-close.jpg](014524-realism-bikes-s5-final-tt-w-rear34-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-x-level-close.jpg](014524-realism-bikes-s5-final-x-level-close.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-x-level-far-40.jpg](014524-realism-bikes-s5-final-x-level-far-40.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-x-level-group-40.jpg](014524-realism-bikes-s5-final-x-level-group-40.jpg) |
| 01:45:24 | [014524-realism-bikes-s5-final-x-level-group.jpg](014524-realism-bikes-s5-final-x-level-group.jpg) |
| 02:00:07 | [020007-c3f-test-branch-pictures-autumn-forest-c0.jpg](020007-c3f-test-branch-pictures-autumn-forest-c0.jpg) |
| 02:00:07 | [020007-c3f-test-branch-pictures-autumn-forest-d50.jpg](020007-c3f-test-branch-pictures-autumn-forest-d50.jpg) |
| 02:00:16 | [020016-c3f-test-branch-pictures-dark-skin-overcast-c0.jpg](020016-c3f-test-branch-pictures-dark-skin-overcast-c0.jpg) |
| 02:00:16 | [020016-c3f-test-branch-pictures-dark-skin-overcast-d50.jpg](020016-c3f-test-branch-pictures-dark-skin-overcast-d50.jpg) |
| 02:00:24 | [020024-c3f-test-branch-pictures-sunset-coast-c0.jpg](020024-c3f-test-branch-pictures-sunset-coast-c0.jpg) |
| 02:00:24 | [020024-c3f-test-branch-pictures-sunset-coast-d50.jpg](020024-c3f-test-branch-pictures-sunset-coast-d50.jpg) |
| 02:00:31 | [020031-c3f-test-branch-pictures-white-kit-back-low-sun-c0.jpg](020031-c3f-test-branch-pictures-white-kit-back-low-sun-c0.jpg) |
| 02:00:31 | [020031-c3f-test-branch-pictures-white-kit-back-low-sun-d50.jpg](020031-c3f-test-branch-pictures-white-kit-back-low-sun-d50.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-autumn-forest-a0.jpg](020049-realism-colours-final-test-branch-autumn-forest-a0.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-autumn-forest-b100.jpg](020049-realism-colours-final-test-branch-autumn-forest-b100.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-autumn-forest-joined.jpg](020049-realism-colours-final-test-branch-autumn-forest-joined.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-dark-skin-overcast-a0.jpg](020049-realism-colours-final-test-branch-dark-skin-overcast-a0.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-dark-skin-overcast-b100.jpg](020049-realism-colours-final-test-branch-dark-skin-overcast-b100.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-dark-skin-overcast-joined.jpg](020049-realism-colours-final-test-branch-dark-skin-overcast-joined.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-sunset-coast-a0.jpg](020049-realism-colours-final-test-branch-sunset-coast-a0.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-sunset-coast-b100.jpg](020049-realism-colours-final-test-branch-sunset-coast-b100.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-sunset-coast-joined.jpg](020049-realism-colours-final-test-branch-sunset-coast-joined.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-white-kit-back-low-sun-a0.jpg](020049-realism-colours-final-test-branch-white-kit-back-low-sun-a0.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-white-kit-back-low-sun-b100.jpg](020049-realism-colours-final-test-branch-white-kit-back-low-sun-b100.jpg) |
| 02:00:49 | [020049-realism-colours-final-test-branch-white-kit-back-low-sun-joined.jpg](020049-realism-colours-final-test-branch-white-kit-back-low-sun-joined.jpg) |
| 02:08:06 | [020806-start-room-8-list-beside.jpg](020806-start-room-8-list-beside.jpg) |
| 02:08:11 | [020811-start-room-8-far.jpg](020811-start-room-8-far.jpg) |
| 02:08:13 | [020813-start-room-8-wait-far-last.jpg](020813-start-room-8-wait-far-last.jpg) |
| 02:08:30 | [020830-start-room-8-count.jpg](020830-start-room-8-count.jpg) |
| 02:08:32 | [020832-start-room-8-stopped.jpg](020832-start-room-8-stopped.jpg) |
| 02:08:38 | [020838-start-room-8-wait-count-last.jpg](020838-start-room-8-wait-count-last.jpg) |
| 02:09:00 | [020900-start-room-8-last-00.jpg](020900-start-room-8-last-00.jpg) |
| 02:09:01 | [020901-start-room-8-last-01.jpg](020901-start-room-8-last-01.jpg) |
| 02:09:02 | [020902-start-room-8-last-02.jpg](020902-start-room-8-last-02.jpg) |
| 02:09:03 | [020903-start-room-8-last-03.jpg](020903-start-room-8-last-03.jpg) |
| 02:09:04 | [020904-start-room-8-last-04.jpg](020904-start-room-8-last-04.jpg) |
| 02:09:05 | [020905-start-room-8-last-05.jpg](020905-start-room-8-last-05.jpg) |
| 02:09:06 | [020906-start-room-8-last-06.jpg](020906-start-room-8-last-06.jpg) |
| 02:09:07 | [020907-start-room-8-last-07.jpg](020907-start-room-8-last-07.jpg) |
| 02:09:08 | [020908-start-room-8-last-08.jpg](020908-start-room-8-last-08.jpg) |
| 02:09:09 | [020909-start-room-8-last-09.jpg](020909-start-room-8-last-09.jpg) |
| 02:09:10 | [020910-start-room-8-last-10.jpg](020910-start-room-8-last-10.jpg) |
| 02:09:11 | [020911-start-room-8-last-11.jpg](020911-start-room-8-last-11.jpg) |
| 02:09:12 | [020912-start-room-8-last-12.jpg](020912-start-room-8-last-12.jpg) |
| 02:09:13 | [020913-start-room-8-last-13.jpg](020913-start-room-8-last-13.jpg) |
| 02:09:14 | [020914-start-room-8-last-14.jpg](020914-start-room-8-last-14.jpg) |
| 02:10:33 | [021033-start-room-8-end-full.jpg](021033-start-room-8-end-full.jpg) |
| 02:10:35 | [021035-start-room-8-wait-full-last.jpg](021035-start-room-8-wait-full-last.jpg) |
| 02:11:40 | [021140-start-room-8-end-moved.jpg](021140-start-room-8-end-moved.jpg) |
| 02:11:42 | [021142-start-room-8-wait-moved-last.jpg](021142-start-room-8-wait-moved-last.jpg) |
| 02:12:48 | [021248-start-room-8-end-cancelled.jpg](021248-start-room-8-end-cancelled.jpg) |
| 02:12:50 | [021250-start-room-8-wait-cancelled-last.jpg](021250-start-room-8-wait-cancelled-last.jpg) |
| 02:13:55 | [021355-start-room-8-end-failed.jpg](021355-start-room-8-end-failed.jpg) |
| 02:13:57 | [021357-start-room-8-wait-failed-last.jpg](021357-start-room-8-wait-failed-last.jpg) |
| 02:15:02 | [021502-start-room-8-end-ended.jpg](021502-start-room-8-end-ended.jpg) |
| 02:15:04 | [021504-start-room-8-wait-ended-last.jpg](021504-start-room-8-wait-ended-last.jpg) |
| 02:16:09 | [021609-start-room-8-end-gone.jpg](021609-start-room-8-end-gone.jpg) |
| 02:16:11 | [021611-start-room-8-wait-gone-last.jpg](021611-start-room-8-wait-gone-last.jpg) |
| 02:17:17 | [021717-start-room-8-end-offline.jpg](021717-start-room-8-end-offline.jpg) |
| 02:17:19 | [021719-start-room-8-wait-offline-last.jpg](021719-start-room-8-wait-offline-last.jpg) |
| 02:27:06 | [022706-start-road-review-l1-never-0s.jpg](022706-start-road-review-l1-never-0s.jpg) |
| 02:27:08 | [022708-start-road-review-l1-never-2s.jpg](022708-start-road-review-l1-never-2s.jpg) |
| 02:27:11 | [022711-start-road-review-l1-never-5s.jpg](022711-start-road-review-l1-never-5s.jpg) |
| 02:27:16 | [022716-start-road-review-l1-never-10s.jpg](022716-start-road-review-l1-never-10s.jpg) |
| 02:27:20 | [022720-start-road-review-l1-never-15s.jpg](022720-start-road-review-l1-never-15s.jpg) |
| 02:27:26 | [022726-start-road-review-l1-never-20s.jpg](022726-start-road-review-l1-never-20s.jpg) |
| 02:27:35 | [022735-start-road-review-l1-never-30s.jpg](022735-start-road-review-l1-never-30s.jpg) |
| 02:27:37 | [022737-start-road-review-l1-never-teleport-1s.jpg](022737-start-road-review-l1-never-teleport-1s.jpg) |
| 02:27:42 | [022742-start-road-review-l1-never-teleport-5s.jpg](022742-start-road-review-l1-never-teleport-5s.jpg) |
| 02:27:49 | [022749-start-road-review-l1-never-north-404-0s.jpg](022749-start-road-review-l1-never-north-404-0s.jpg) |
| 02:27:52 | [022752-start-road-review-l1-never-north-404-2s.jpg](022752-start-road-review-l1-never-north-404-2s.jpg) |
| 02:27:55 | [022755-start-road-review-l1-never-north-404-5s.jpg](022755-start-road-review-l1-never-north-404-5s.jpg) |
| 02:28:00 | [022800-start-road-review-l1-never-north-404-10s.jpg](022800-start-road-review-l1-never-north-404-10s.jpg) |
| 02:28:04 | [022804-start-road-review-l1-never-north-404-15s.jpg](022804-start-road-review-l1-never-north-404-15s.jpg) |
| 02:28:09 | [022809-start-road-review-l1-never-north-404-20s.jpg](022809-start-road-review-l1-never-north-404-20s.jpg) |
| 02:28:19 | [022819-start-road-review-l1-never-north-404-30s.jpg](022819-start-road-review-l1-never-north-404-30s.jpg) |
| 02:28:37 | [022837-start-road-review-own-503-90s-0s.jpg](022837-start-road-review-own-503-90s-0s.jpg) |
| 02:28:39 | [022839-start-road-review-own-503-90s-2s.jpg](022839-start-road-review-own-503-90s-2s.jpg) |
| 02:28:41 | [022841-start-road-review-own-503-90s-5s.jpg](022841-start-road-review-own-503-90s-5s.jpg) |
| 02:28:47 | [022847-start-road-review-own-503-90s-10s.jpg](022847-start-road-review-own-503-90s-10s.jpg) |
| 02:28:51 | [022851-start-road-review-own-503-90s-15s.jpg](022851-start-road-review-own-503-90s-15s.jpg) |
| 02:28:56 | [022856-start-road-review-own-503-90s-20s.jpg](022856-start-road-review-own-503-90s-20s.jpg) |
| 02:29:07 | [022907-start-road-review-own-503-90s-30s.jpg](022907-start-road-review-own-503-90s-30s.jpg) |
| 02:29:16 | [022916-start-road-review-own-404-2s.jpg](022916-start-road-review-own-404-2s.jpg) |
| 02:29:19 | [022919-start-road-review-own-404-5s.jpg](022919-start-road-review-own-404-5s.jpg) |
| 02:29:24 | [022924-start-road-review-own-404-10s.jpg](022924-start-road-review-own-404-10s.jpg) |
| 02:29:29 | [022929-start-road-review-own-404-15s.jpg](022929-start-road-review-own-404-15s.jpg) |
| 02:29:34 | [022934-start-road-review-own-404-20s.jpg](022934-start-road-review-own-404-20s.jpg) |
| 02:29:43 | [022943-start-road-review-own-404-30s.jpg](022943-start-road-review-own-404-30s.jpg) |
| 02:29:54 | [022954-start-road-review-phone-l1-never-0s.jpg](022954-start-road-review-phone-l1-never-0s.jpg) |
| 02:29:56 | [022956-start-road-review-phone-l1-never-2s.jpg](022956-start-road-review-phone-l1-never-2s.jpg) |
| 02:29:59 | [022959-start-road-review-phone-l1-never-5s.jpg](022959-start-road-review-phone-l1-never-5s.jpg) |
| 02:30:04 | [023004-start-road-review-phone-l1-never-10s.jpg](023004-start-road-review-phone-l1-never-10s.jpg) |
| 02:30:09 | [023009-start-road-review-phone-l1-never-15s.jpg](023009-start-road-review-phone-l1-never-15s.jpg) |
| 02:30:15 | [023015-start-road-review-phone-l1-never-20s.jpg](023015-start-road-review-phone-l1-never-20s.jpg) |
| 02:30:24 | [023024-start-road-review-phone-l1-never-30s.jpg](023024-start-road-review-phone-l1-never-30s.jpg) |
| 02:31:54 | [023154-start-room-8-last-00.jpg](023154-start-room-8-last-00.jpg) |
| 02:31:54 | [023154-start-room-8-last-01.jpg](023154-start-room-8-last-01.jpg) |
| 02:31:55 | [023155-start-room-8-last-03.jpg](023155-start-room-8-last-03.jpg) |
| 02:31:56 | [023156-start-room-8-last-05.jpg](023156-start-room-8-last-05.jpg) |
| 02:31:57 | [023157-start-room-8-last-07.jpg](023157-start-room-8-last-07.jpg) |
| 02:31:58 | [023158-start-room-8-last-09.jpg](023158-start-room-8-last-09.jpg) |
| 02:31:59 | [023159-start-room-8-last-11.jpg](023159-start-room-8-last-11.jpg) |
| 02:32:00 | [023200-start-room-8-last-13.jpg](023200-start-room-8-last-13.jpg) |
| 02:32:01 | [023201-start-room-8-last-15.jpg](023201-start-room-8-last-15.jpg) |
| 02:32:02 | [023202-start-room-8-last-17.jpg](023202-start-room-8-last-17.jpg) |
| 02:32:03 | [023203-start-room-8-last-19.jpg](023203-start-room-8-last-19.jpg) |
| 02:32:10 | [023210-start-room-8-wait-last-last.jpg](023210-start-room-8-wait-last-last.jpg) |
| 02:33:25 | [023325-start-room-8-video-2026-12-28-01-32-23.mp4](023325-start-room-8-video-2026-12-28-01-32-23.mp4) |
| 02:33:34 | [023334-start-room-8-wait-video-last.jpg](023334-start-room-8-wait-video-last.jpg) |
| 02:33:54 | [023354-start-room-8-count-1440x1080.jpg](023354-start-room-8-count-1440x1080.jpg) |
| 02:33:56 | [023356-start-room-8-wait-1440x1080-last.jpg](023356-start-room-8-wait-1440x1080-last.jpg) |
| 02:34:15 | [023415-start-room-8-count-2520x1080.jpg](023415-start-room-8-count-2520x1080.jpg) |
| 02:34:17 | [023417-start-room-8-wait-2520x1080-last.jpg](023417-start-room-8-wait-2520x1080-last.jpg) |
| 02:34:37 | [023437-start-room-8-count-900x1080.jpg](023437-start-room-8-count-900x1080.jpg) |
| 02:34:39 | [023439-start-room-8-wait-900x1080-last.jpg](023439-start-room-8-wait-900x1080-last.jpg) |
| 02:35:23 | [023523-start-room-8-joining.jpg](023523-start-room-8-joining.jpg) |
| 02:35:23 | [023523-start-room-8-opening.jpg](023523-start-room-8-opening.jpg) |
| 02:35:27 | [023527-profile-live-end.jpg](023527-profile-live-end.jpg) |
| 02:35:27 | [023527-profile-live-frame1.jpg](023527-profile-live-frame1.jpg) |
| 02:35:27 | [023527-profile-live-frame2.jpg](023527-profile-live-frame2.jpg) |
| 03:18:22 | [031822-start-on-the-road-l1-never-0s.jpg](031822-start-on-the-road-l1-never-0s.jpg) |
| 03:18:24 | [031824-start-on-the-road-l1-never-2s.jpg](031824-start-on-the-road-l1-never-2s.jpg) |
| 03:18:27 | [031827-start-on-the-road-l1-never-5s.jpg](031827-start-on-the-road-l1-never-5s.jpg) |
| 03:18:32 | [031832-start-on-the-road-l1-never-10s.jpg](031832-start-on-the-road-l1-never-10s.jpg) |
| 03:18:36 | [031836-start-on-the-road-l1-never-15s.jpg](031836-start-on-the-road-l1-never-15s.jpg) |
| 03:18:42 | [031842-start-on-the-road-l1-never-20s.jpg](031842-start-on-the-road-l1-never-20s.jpg) |
| 03:18:51 | [031851-start-on-the-road-l1-never-30s.jpg](031851-start-on-the-road-l1-never-30s.jpg) |
| 03:18:53 | [031853-start-on-the-road-l1-never-teleport-1s.jpg](031853-start-on-the-road-l1-never-teleport-1s.jpg) |
| 03:18:58 | [031858-start-on-the-road-l1-never-teleport-5s.jpg](031858-start-on-the-road-l1-never-teleport-5s.jpg) |
| 03:19:05 | [031905-start-on-the-road-l1-never-north-404-0s.jpg](031905-start-on-the-road-l1-never-north-404-0s.jpg) |
| 03:19:07 | [031907-start-on-the-road-l1-never-north-404-2s.jpg](031907-start-on-the-road-l1-never-north-404-2s.jpg) |
| 03:19:15 | [031915-start-on-the-road-l1-never-north-404-5s.jpg](031915-start-on-the-road-l1-never-north-404-5s.jpg) |
| 03:19:16 | [031916-start-on-the-road-l1-never-north-404-10s.jpg](031916-start-on-the-road-l1-never-north-404-10s.jpg) |
| 03:19:21 | [031921-start-on-the-road-l1-never-north-404-15s.jpg](031921-start-on-the-road-l1-never-north-404-15s.jpg) |
| 03:19:26 | [031926-start-on-the-road-l1-never-north-404-20s.jpg](031926-start-on-the-road-l1-never-north-404-20s.jpg) |
| 03:19:36 | [031936-start-on-the-road-l1-never-north-404-30s.jpg](031936-start-on-the-road-l1-never-north-404-30s.jpg) |
| 03:21:07 | [032107-start-on-the-road-own-503-45s-0s.jpg](032107-start-on-the-road-own-503-45s-0s.jpg) |
| 03:21:09 | [032109-start-on-the-road-own-503-45s-2s.jpg](032109-start-on-the-road-own-503-45s-2s.jpg) |
| 03:21:12 | [032112-start-on-the-road-own-503-45s-5s.jpg](032112-start-on-the-road-own-503-45s-5s.jpg) |
| 03:21:17 | [032117-start-on-the-road-own-503-45s-10s.jpg](032117-start-on-the-road-own-503-45s-10s.jpg) |
| 03:21:21 | [032121-start-on-the-road-own-503-45s-15s.jpg](032121-start-on-the-road-own-503-45s-15s.jpg) |
| 03:21:27 | [032127-start-on-the-road-own-503-45s-20s.jpg](032127-start-on-the-road-own-503-45s-20s.jpg) |
| 03:21:36 | [032136-start-on-the-road-own-503-45s-30s.jpg](032136-start-on-the-road-own-503-45s-30s.jpg) |
| 03:22:55 | [032255-start-on-the-road-own-503-90s-0s.jpg](032255-start-on-the-road-own-503-90s-0s.jpg) |
| 03:22:57 | [032257-start-on-the-road-own-503-90s-2s.jpg](032257-start-on-the-road-own-503-90s-2s.jpg) |
| 03:22:59 | [032259-start-on-the-road-own-503-90s-5s.jpg](032259-start-on-the-road-own-503-90s-5s.jpg) |
| 03:23:03 | [032303-start-on-the-road-own-503-90s-10s.jpg](032303-start-on-the-road-own-503-90s-10s.jpg) |
| 03:23:12 | [032312-start-on-the-road-own-503-90s-15s.jpg](032312-start-on-the-road-own-503-90s-15s.jpg) |
| 03:23:16 | [032316-start-on-the-road-own-503-90s-20s.jpg](032316-start-on-the-road-own-503-90s-20s.jpg) |
| 03:23:23 | [032323-start-on-the-road-own-503-90s-30s.jpg](032323-start-on-the-road-own-503-90s-30s.jpg) |
| 03:23:33 | [032333-start-on-the-road-own-404-0s.jpg](032333-start-on-the-road-own-404-0s.jpg) |
| 03:23:35 | [032335-start-on-the-road-own-404-2s.jpg](032335-start-on-the-road-own-404-2s.jpg) |
| 03:23:46 | [032346-start-on-the-road-own-404-5s.jpg](032346-start-on-the-road-own-404-5s.jpg) |
| 03:23:49 | [032349-start-on-the-road-own-404-10s.jpg](032349-start-on-the-road-own-404-10s.jpg) |
| 03:23:51 | [032351-start-on-the-road-own-404-15s.jpg](032351-start-on-the-road-own-404-15s.jpg) |
| 03:23:54 | [032354-start-on-the-road-own-404-20s.jpg](032354-start-on-the-road-own-404-20s.jpg) |
| 03:24:05 | [032405-start-on-the-road-own-404-30s.jpg](032405-start-on-the-road-own-404-30s.jpg) |
| 03:24:51 | [032451-start-on-the-road-gl-l1-never-0s.jpg](032451-start-on-the-road-gl-l1-never-0s.jpg) |
| 03:24:53 | [032453-start-on-the-road-gl-l1-never-2s.jpg](032453-start-on-the-road-gl-l1-never-2s.jpg) |
| 03:24:56 | [032456-start-on-the-road-gl-l1-never-5s.jpg](032456-start-on-the-road-gl-l1-never-5s.jpg) |
| 03:25:01 | [032501-start-on-the-road-gl-l1-never-10s.jpg](032501-start-on-the-road-gl-l1-never-10s.jpg) |
| 03:25:06 | [032506-start-on-the-road-gl-l1-never-15s.jpg](032506-start-on-the-road-gl-l1-never-15s.jpg) |
| 03:25:11 | [032511-start-on-the-road-gl-l1-never-20s.jpg](032511-start-on-the-road-gl-l1-never-20s.jpg) |
| 03:25:21 | [032521-start-on-the-road-gl-l1-never-30s.jpg](032521-start-on-the-road-gl-l1-never-30s.jpg) |
| 03:25:41 | [032541-start-on-the-road-phone-l1-never-0s.jpg](032541-start-on-the-road-phone-l1-never-0s.jpg) |
| 03:25:43 | [032543-start-on-the-road-phone-l1-never-2s.jpg](032543-start-on-the-road-phone-l1-never-2s.jpg) |
| 03:25:45 | [032545-start-on-the-road-phone-l1-never-5s.jpg](032545-start-on-the-road-phone-l1-never-5s.jpg) |
| 03:25:51 | [032551-start-on-the-road-phone-l1-never-10s.jpg](032551-start-on-the-road-phone-l1-never-10s.jpg) |
| 03:25:56 | [032556-start-on-the-road-phone-l1-never-15s.jpg](032556-start-on-the-road-phone-l1-never-15s.jpg) |
| 03:26:02 | [032602-start-on-the-road-phone-l1-never-20s.jpg](032602-start-on-the-road-phone-l1-never-20s.jpg) |
| 03:26:10 | [032610-start-on-the-road-phone-l1-never-30s.jpg](032610-start-on-the-road-phone-l1-never-30s.jpg) |
| 03:26:40 | [032640-start-on-the-road-normal-webgpu-crossing-0-0s.jpg](032640-start-on-the-road-normal-webgpu-crossing-0-0s.jpg) |
| 03:26:42 | [032642-start-on-the-road-normal-webgpu-crossing-0-2s.jpg](032642-start-on-the-road-normal-webgpu-crossing-0-2s.jpg) |
| 03:26:48 | [032648-start-on-the-road-normal-webgpu-crossing-0-8s.jpg](032648-start-on-the-road-normal-webgpu-crossing-0-8s.jpg) |
| 03:27:16 | [032716-start-on-the-road-normal-webgpu-corner-0-0s.jpg](032716-start-on-the-road-normal-webgpu-corner-0-0s.jpg) |
| 03:27:19 | [032719-start-on-the-road-normal-webgpu-corner-0-2s.jpg](032719-start-on-the-road-normal-webgpu-corner-0-2s.jpg) |
| 03:27:22 | [032722-start-on-the-road-normal-webgpu-corner-0-8s.jpg](032722-start-on-the-road-normal-webgpu-corner-0-8s.jpg) |
| 03:27:55 | [032755-start-on-the-road-normal-webgl2-crossing-0-0s.jpg](032755-start-on-the-road-normal-webgl2-crossing-0-0s.jpg) |
| 03:27:57 | [032757-start-on-the-road-normal-webgl2-crossing-0-2s.jpg](032757-start-on-the-road-normal-webgl2-crossing-0-2s.jpg) |
| 03:28:02 | [032802-start-on-the-road-normal-webgl2-crossing-0-8s.jpg](032802-start-on-the-road-normal-webgl2-crossing-0-8s.jpg) |
| 03:28:40 | [032840-start-on-the-road-normal-webgl2-corner-0-0s.jpg](032840-start-on-the-road-normal-webgl2-corner-0-0s.jpg) |
| 03:28:43 | [032843-start-on-the-road-normal-webgl2-corner-0-2s.jpg](032843-start-on-the-road-normal-webgl2-corner-0-2s.jpg) |
| 03:28:48 | [032848-start-on-the-road-normal-webgl2-corner-0-8s.jpg](032848-start-on-the-road-normal-webgl2-corner-0-8s.jpg) |
| 03:42:08 | [034208-r2m-ready-nomat.jpg](034208-r2m-ready-nomat.jpg) |
| 03:43:10 | [034310-r2m-ready-oldmat.jpg](034310-r2m-ready-oldmat.jpg) |
| 03:43:44 | [034344-r2m-ready-web-nokey-webgpu-web.jpg](034344-r2m-ready-web-nokey-webgpu-web.jpg) |
| 03:44:29 | [034429-r2m-ready-web-nokey-webgl2-web-webgl2.jpg](034429-r2m-ready-web-nokey-webgl2-web-webgl2.jpg) |
| 03:45:06 | [034506-r2m-ready-web-missing-webgpu-web.jpg](034506-r2m-ready-web-missing-webgpu-web.jpg) |
| 03:45:46 | [034546-r2m-ready-web-missing-webgl2-web-webgl2.jpg](034546-r2m-ready-web-missing-webgl2-web-webgl2.jpg) |
| 03:46:22 | [034622-r2m-ready-web-html200-webgpu-web.jpg](034622-r2m-ready-web-html200-webgpu-web.jpg) |
| 03:46:31 | [034631-r2m-ready-oldapp-newsrv-earth.jpg](034631-r2m-ready-oldapp-newsrv-earth.jpg) |
| 03:47:02 | [034702-r2m-ready-web-html200-webgl2-web-webgl2.jpg](034702-r2m-ready-web-html200-webgl2-web-webgl2.jpg) |
| 03:47:38 | [034738-r2m-ready-web-phone-none-ride-memory-iphone.jpg](034738-r2m-ready-web-phone-none-ride-memory-iphone.jpg) |
| 03:48:25 | [034825-r2m-ready-web-phone-key-ride-memory-iphone.jpg](034825-r2m-ready-web-phone-key-ride-memory-iphone.jpg) |
| 03:51:00 | [035100-r2m-ready-newapp-oldsrv-earth.jpg](035100-r2m-ready-newapp-oldsrv-earth.jpg) |
| 03:52:03 | [035203-r2m-ready-oldapp-newsrv-pkg.jpg](035203-r2m-ready-oldapp-newsrv-pkg.jpg) |
| 03:53:07 | [035307-r2m-ready-newapp-oldsrv-pkg.jpg](035307-r2m-ready-newapp-oldsrv-pkg.jpg) |
| 03:55:33 | [035533-r2m-ready-web-full-webgpu-web.jpg](035533-r2m-ready-web-full-webgpu-web.jpg) |
| 03:55:45 | [035545-r2m-ready-grid-oldapp-newsrv-grid.jpg](035545-r2m-ready-grid-oldapp-newsrv-grid.jpg) |
| 03:56:13 | [035613-r2m-ready-web-full-webgl2-web-webgl2.jpg](035613-r2m-ready-web-full-webgl2-web-webgl2.jpg) |
| 03:56:49 | [035649-r2m-ready-web-phone-full-ride-memory-iphone.jpg](035649-r2m-ready-web-phone-full-ride-memory-iphone.jpg) |
| 03:57:55 | [035755-r2m-ready-web-broken-webgpu-web.jpg](035755-r2m-ready-web-broken-webgpu-web.jpg) |
| 03:58:21 | [035821-r2m-ready-grid-newapp-oldsrv-grid.jpg](035821-r2m-ready-grid-newapp-oldsrv-grid.jpg) |
| 03:58:35 | [035835-r2m-ready-web-broken-webgl2-web-webgl2.jpg](035835-r2m-ready-web-broken-webgl2-web-webgl2.jpg) |
| 04:02:32 | [040232-r2m-ready-fullmat.jpg](040232-r2m-ready-fullmat.jpg) |
| 04:04:03 | [040403-r2m-ready-phone-r2m-none-ride-memory-iphone.jpg](040403-r2m-ready-phone-r2m-none-ride-memory-iphone.jpg) |
| 04:05:24 | [040524-r2m-ready-phone-main-ride-memory-iphone.jpg](040524-r2m-ready-phone-main-ride-memory-iphone.jpg) |
| 04:06:13 | [040613-r2m-ready-phone-r2m-none-2-ride-memory-iphone.jpg](040613-r2m-ready-phone-r2m-none-2-ride-memory-iphone.jpg) |
| 04:07:35 | [040735-r2m-ready-phone-main-2-ride-memory-iphone.jpg](040735-r2m-ready-phone-main-2-ride-memory-iphone.jpg) |
| 04:11:49 | [041149-r2m-ready-phone-r2m-textures-ride-memory-iphone.jpg](041149-r2m-ready-phone-r2m-textures-ride-memory-iphone.jpg) |
| 04:14:43 | [041443-r2m-ready-phone-chromium-web-main-ride-memory-iphone.jpg](041443-r2m-ready-phone-chromium-web-main-ride-memory-iphone.jpg) |
| 04:15:10 | [041510-r2m-ready-phone-chromium-web-ride-memory-iphone.jpg](041510-r2m-ready-phone-chromium-web-ride-memory-iphone.jpg) |
| 04:19:56 | [041956-start-room-8-list-beside.jpg](041956-start-room-8-list-beside.jpg) |
| 04:20:02 | [042002-start-room-8-far.jpg](042002-start-room-8-far.jpg) |
| 04:20:21 | [042021-start-room-8-count.jpg](042021-start-room-8-count.jpg) |
| 04:20:23 | [042023-start-room-8-stopped.jpg](042023-start-room-8-stopped.jpg) |
| 04:20:48 | [042048-start-room-8-late.jpg](042048-start-room-8-late.jpg) |
| 04:21:56 | [042156-start-room-8-end-full.jpg](042156-start-room-8-end-full.jpg) |
| 04:23:05 | [042305-start-room-8-end-moved.jpg](042305-start-room-8-end-moved.jpg) |
| 04:24:15 | [042415-start-room-8-end-cancelled.jpg](042415-start-room-8-end-cancelled.jpg) |
| 04:24:42 | [042442-bikes-review-climb-side1.jpg](042442-bikes-review-climb-side1.jpg) |
| 04:24:43 | [042443-bikes-review-climb-front.jpg](042443-bikes-review-climb-front.jpg) |
| 04:24:43 | [042443-bikes-review-climb-rear.jpg](042443-bikes-review-climb-rear.jpg) |
| 04:24:43 | [042443-bikes-review-climb-side2.jpg](042443-bikes-review-climb-side2.jpg) |
| 04:24:43 | [042443-bikes-review-lean-front.jpg](042443-bikes-review-lean-front.jpg) |
| 04:24:44 | [042444-bikes-review-lean-rear.jpg](042444-bikes-review-lean-rear.jpg) |
| 04:24:44 | [042444-bikes-review-lean-side.jpg](042444-bikes-review-lean-side.jpg) |
| 04:24:44 | [042444-bikes-review-night-side.jpg](042444-bikes-review-night-side.jpg) |
| 04:24:45 | [042445-bikes-review-drops-front.jpg](042445-bikes-review-drops-front.jpg) |
| 04:24:45 | [042445-bikes-review-drops-side.jpg](042445-bikes-review-drops-side.jpg) |
| 04:24:45 | [042445-bikes-review-night-behind.jpg](042445-bikes-review-night-behind.jpg) |
| 04:24:45 | [042445-bikes-review-night-front.jpg](042445-bikes-review-night-front.jpg) |
| 04:24:46 | [042446-bikes-review-w-aero-top-1.jpg](042446-bikes-review-w-aero-top-1.jpg) |
| 04:24:46 | [042446-bikes-review-w-climb-carbon-1.jpg](042446-bikes-review-w-climb-carbon-1.jpg) |
| 04:24:46 | [042446-bikes-review-w-road-ext-1.jpg](042446-bikes-review-w-road-ext-1.jpg) |
| 04:24:47 | [042447-bikes-review-w-gravel-1.jpg](042447-bikes-review-w-gravel-1.jpg) |
| 04:24:47 | [042447-bikes-review-w-mtb-0.jpg](042447-bikes-review-w-mtb-0.jpg) |
| 04:24:47 | [042447-bikes-review-w-tt-1.jpg](042447-bikes-review-w-tt-1.jpg) |
| 04:24:48 | [042448-bikes-review-w-folding-0.jpg](042448-bikes-review-w-folding-0.jpg) |
| 04:24:48 | [042448-bikes-review-w-newkit-1.jpg](042448-bikes-review-w-newkit-1.jpg) |
| 04:24:49 | [042449-bikes-review-newkit-fork-torn-paint.jpg](042449-bikes-review-newkit-fork-torn-paint.jpg) |
| 04:24:49 | [042449-bikes-review-w-newkit-mod-1.jpg](042449-bikes-review-w-newkit-mod-1.jpg) |
| 04:25:21 | [042521-start-room-8-end-failed.jpg](042521-start-room-8-end-failed.jpg) |
| 04:26:31 | [042631-start-room-8-end-ended.jpg](042631-start-room-8-end-ended.jpg) |
| 04:27:39 | [042739-start-room-8-end-gone.jpg](042739-start-room-8-end-gone.jpg) |
| 04:28:49 | [042849-start-room-8-end-offline.jpg](042849-start-room-8-end-offline.jpg) |
| 06:36:30 | [063630-start-room-9-raw-card-subscribe.jpg](063630-start-room-9-raw-card-subscribe.jpg) |
| 06:36:32 | [063632-start-room-9-raw-card-subscribed.jpg](063632-start-room-9-raw-card-subscribed.jpg) |
| 06:36:35 | [063635-start-room-9-raw-list-marked.jpg](063635-start-room-9-raw-list-marked.jpg) |
| 06:36:38 | [063638-start-room-9-raw-wall-marked.jpg](063638-start-room-9-raw-wall-marked.jpg) |
| 06:36:42 | [063642-start-room-9-raw-subscribe-last.jpg](063642-start-room-9-raw-subscribe-last.jpg) |
| 06:37:43 | [063743-start-room-9-raw-line-room.jpg](063743-start-room-9-raw-line-room.jpg) |
| 06:37:46 | [063746-start-room-9-raw-line-page.jpg](063746-start-room-9-raw-line-page.jpg) |
| 06:37:52 | [063752-start-room-9-raw-line-workshop.jpg](063752-start-room-9-raw-line-workshop.jpg) |
| 06:37:59 | [063759-start-room-9-raw-line-last.jpg](063759-start-room-9-raw-line-last.jpg) |
| 06:38:34 | [063834-start-room-9-raw-line-full-0.jpg](063834-start-room-9-raw-line-full-0.jpg) |
| 06:38:36 | [063836-start-room-9-raw-line-full-1.jpg](063836-start-room-9-raw-line-full-1.jpg) |
| 06:38:38 | [063838-start-room-9-raw-line-full-2.jpg](063838-start-room-9-raw-line-full-2.jpg) |
| 06:38:40 | [063840-start-room-9-raw-line-full-3.jpg](063840-start-room-9-raw-line-full-3.jpg) |
| 06:38:42 | [063842-start-room-9-raw-line-full-4.jpg](063842-start-room-9-raw-line-full-4.jpg) |
| 06:38:44 | [063844-start-room-9-raw-line-full-5.jpg](063844-start-room-9-raw-line-full-5.jpg) |
| 06:38:46 | [063846-start-room-9-raw-line-full-6.jpg](063846-start-room-9-raw-line-full-6.jpg) |
| 06:38:48 | [063848-start-room-9-raw-line-full-7.jpg](063848-start-room-9-raw-line-full-7.jpg) |
| 06:38:50 | [063850-start-room-9-raw-line-full-8.jpg](063850-start-room-9-raw-line-full-8.jpg) |
| 06:38:52 | [063852-start-room-9-raw-line-full-9.jpg](063852-start-room-9-raw-line-full-9.jpg) |
| 06:38:56 | [063856-start-room-9-raw-line-full-last.jpg](063856-start-room-9-raw-line-full-last.jpg) |
| 06:40:07 | [064007-start-room-9-raw-line-then-00.jpg](064007-start-room-9-raw-line-then-00.jpg) |
| 06:40:11 | [064011-start-room-9-raw-line-then-01.jpg](064011-start-room-9-raw-line-then-01.jpg) |
| 06:40:15 | [064015-start-room-9-raw-line-then-02.jpg](064015-start-room-9-raw-line-then-02.jpg) |
| 06:40:19 | [064019-start-room-9-raw-line-then-03.jpg](064019-start-room-9-raw-line-then-03.jpg) |
| 06:40:23 | [064023-start-room-9-raw-line-then-04.jpg](064023-start-room-9-raw-line-then-04.jpg) |
| 06:40:27 | [064027-start-room-9-raw-line-then-05.jpg](064027-start-room-9-raw-line-then-05.jpg) |
| 06:40:31 | [064031-start-room-9-raw-line-then-06.jpg](064031-start-room-9-raw-line-then-06.jpg) |
| 06:40:35 | [064035-start-room-9-raw-line-then-07.jpg](064035-start-room-9-raw-line-then-07.jpg) |
| 06:40:39 | [064039-start-room-9-raw-line-then-08.jpg](064039-start-room-9-raw-line-then-08.jpg) |
| 06:40:43 | [064043-start-room-9-raw-line-then-09.jpg](064043-start-room-9-raw-line-then-09.jpg) |
| 06:40:47 | [064047-start-room-9-raw-line-then-10.jpg](064047-start-room-9-raw-line-then-10.jpg) |
| 06:40:51 | [064051-start-room-9-raw-line-then-11.jpg](064051-start-room-9-raw-line-then-11.jpg) |
| 06:40:55 | [064055-start-room-9-raw-line-then-12.jpg](064055-start-room-9-raw-line-then-12.jpg) |
| 06:40:59 | [064059-start-room-9-raw-line-then-13.jpg](064059-start-room-9-raw-line-then-13.jpg) |
| 06:41:03 | [064103-start-room-9-raw-line-then-14.jpg](064103-start-room-9-raw-line-then-14.jpg) |
| 06:41:07 | [064107-start-room-9-raw-line-then-15.jpg](064107-start-room-9-raw-line-then-15.jpg) |
| 06:41:11 | [064111-start-room-9-raw-line-then-16.jpg](064111-start-room-9-raw-line-then-16.jpg) |
| 06:41:15 | [064115-start-room-9-raw-line-then-17.jpg](064115-start-room-9-raw-line-then-17.jpg) |
| 06:41:19 | [064119-start-room-9-raw-line-then-18.jpg](064119-start-room-9-raw-line-then-18.jpg) |
| 06:41:23 | [064123-start-room-9-raw-line-then-19.jpg](064123-start-room-9-raw-line-then-19.jpg) |
| 06:41:29 | [064129-start-room-9-raw-line-then-wall.jpg](064129-start-room-9-raw-line-then-wall.jpg) |
| 06:41:33 | [064133-start-room-9-raw-line-then-list.jpg](064133-start-room-9-raw-line-then-list.jpg) |
| 06:41:36 | [064136-start-room-9-raw-line-then-card.jpg](064136-start-room-9-raw-line-then-card.jpg) |
| 06:41:39 | [064139-start-room-9-raw-line-then-last.jpg](064139-start-room-9-raw-line-then-last.jpg) |
| 06:42:50 | [064250-start-room-9-raw-line-off-00.jpg](064250-start-room-9-raw-line-off-00.jpg) |
| 06:42:54 | [064254-start-room-9-raw-line-off-01.jpg](064254-start-room-9-raw-line-off-01.jpg) |
| 06:42:58 | [064258-start-room-9-raw-line-off-02.jpg](064258-start-room-9-raw-line-off-02.jpg) |
| 06:43:02 | [064302-start-room-9-raw-line-off-03.jpg](064302-start-room-9-raw-line-off-03.jpg) |
| 06:43:06 | [064306-start-room-9-raw-line-off-04.jpg](064306-start-room-9-raw-line-off-04.jpg) |
| 06:43:10 | [064310-start-room-9-raw-line-off-05.jpg](064310-start-room-9-raw-line-off-05.jpg) |
| 06:43:14 | [064314-start-room-9-raw-line-off-06.jpg](064314-start-room-9-raw-line-off-06.jpg) |
| 06:43:18 | [064318-start-room-9-raw-line-off-07.jpg](064318-start-room-9-raw-line-off-07.jpg) |
| 06:43:22 | [064322-start-room-9-raw-line-off-08.jpg](064322-start-room-9-raw-line-off-08.jpg) |
| 06:43:26 | [064326-start-room-9-raw-line-off-09.jpg](064326-start-room-9-raw-line-off-09.jpg) |
| 06:43:30 | [064330-start-room-9-raw-line-off-10.jpg](064330-start-room-9-raw-line-off-10.jpg) |
| 06:43:34 | [064334-start-room-9-raw-line-off-11.jpg](064334-start-room-9-raw-line-off-11.jpg) |
| 06:43:38 | [064338-start-room-9-raw-line-off-12.jpg](064338-start-room-9-raw-line-off-12.jpg) |
| 06:43:42 | [064342-start-room-9-raw-line-off-13.jpg](064342-start-room-9-raw-line-off-13.jpg) |
| 06:43:46 | [064346-start-room-9-raw-line-off-14.jpg](064346-start-room-9-raw-line-off-14.jpg) |
| 06:43:50 | [064350-start-room-9-raw-line-off-15.jpg](064350-start-room-9-raw-line-off-15.jpg) |
| 06:43:54 | [064354-start-room-9-raw-line-off-16.jpg](064354-start-room-9-raw-line-off-16.jpg) |
| 06:43:58 | [064358-start-room-9-raw-line-off-17.jpg](064358-start-room-9-raw-line-off-17.jpg) |
| 06:44:02 | [064402-start-room-9-raw-line-off-18.jpg](064402-start-room-9-raw-line-off-18.jpg) |
| 06:44:06 | [064406-start-room-9-raw-line-off-19.jpg](064406-start-room-9-raw-line-off-19.jpg) |
| 06:44:12 | [064412-start-room-9-raw-line-off-wall.jpg](064412-start-room-9-raw-line-off-wall.jpg) |
| 06:44:15 | [064415-realism-to-main-autumn-gravel-noon-head.jpg](064415-realism-to-main-autumn-gravel-noon-head.jpg) |
| 06:44:15 | [064415-realism-to-main-autumn-gravel-noon-main.jpg](064415-realism-to-main-autumn-gravel-noon-main.jpg) |
| 06:44:16 | [064416-realism-to-main-autumn-gravel-noon-pair.jpg](064416-realism-to-main-autumn-gravel-noon-pair.jpg) |
| 06:44:16 | [064416-realism-to-main-autumn-noon-head.jpg](064416-realism-to-main-autumn-noon-head.jpg) |
| 06:44:16 | [064416-realism-to-main-autumn-noon-main.jpg](064416-realism-to-main-autumn-noon-main.jpg) |
| 06:44:16 | [064416-realism-to-main-autumn-noon-pair.jpg](064416-realism-to-main-autumn-noon-pair.jpg) |
| 06:44:16 | [064416-realism-to-main-bridge-air-noon-head.jpg](064416-realism-to-main-bridge-air-noon-head.jpg) |
| 06:44:16 | [064416-realism-to-main-bridge-air-noon-main.jpg](064416-realism-to-main-bridge-air-noon-main.jpg) |
| 06:44:16 | [064416-realism-to-main-bridge-air-noon-pair.jpg](064416-realism-to-main-bridge-air-noon-pair.jpg) |
| 06:44:16 | [064416-realism-to-main-far-road-noon-head.jpg](064416-realism-to-main-far-road-noon-head.jpg) |
| 06:44:16 | [064416-realism-to-main-far-road-noon-main.jpg](064416-realism-to-main-far-road-noon-main.jpg) |
| 06:44:16 | [064416-realism-to-main-far-road-noon-pair.jpg](064416-realism-to-main-far-road-noon-pair.jpg) |
| 06:44:16 | [064416-realism-to-main-forest-noon-head.jpg](064416-realism-to-main-forest-noon-head.jpg) |
| 06:44:16 | [064416-realism-to-main-forest-noon-main.jpg](064416-realism-to-main-forest-noon-main.jpg) |
| 06:44:16 | [064416-realism-to-main-forest-noon-pair.jpg](064416-realism-to-main-forest-noon-pair.jpg) |
| 06:44:16 | [064416-realism-to-main-gravel-above-noon-main.jpg](064416-realism-to-main-gravel-above-noon-main.jpg) |
| 06:44:16 | [064416-start-room-9-raw-line-off-list.jpg](064416-start-room-9-raw-line-off-list.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-above-noon-head.jpg](064417-realism-to-main-gravel-above-noon-head.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-above-noon-pair.jpg](064417-realism-to-main-gravel-above-noon-pair.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-noon-head.jpg](064417-realism-to-main-gravel-noon-head.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-noon-main.jpg](064417-realism-to-main-gravel-noon-main.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-noon-pair.jpg](064417-realism-to-main-gravel-noon-pair.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-tarmac-noon-head.jpg](064417-realism-to-main-gravel-tarmac-noon-head.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-tarmac-noon-main.jpg](064417-realism-to-main-gravel-tarmac-noon-main.jpg) |
| 06:44:17 | [064417-realism-to-main-gravel-tarmac-noon-pair.jpg](064417-realism-to-main-gravel-tarmac-noon-pair.jpg) |
| 06:44:17 | [064417-realism-to-main-halfdisc-noon-head.jpg](064417-realism-to-main-halfdisc-noon-head.jpg) |
| 06:44:17 | [064417-realism-to-main-halfdisc-noon-main.jpg](064417-realism-to-main-halfdisc-noon-main.jpg) |
| 06:44:17 | [064417-realism-to-main-halfdisc-noon-pair.jpg](064417-realism-to-main-halfdisc-noon-pair.jpg) |
| 06:44:17 | [064417-realism-to-main-lava-afternoon-head.jpg](064417-realism-to-main-lava-afternoon-head.jpg) |
| 06:44:17 | [064417-realism-to-main-lava-afternoon-main.jpg](064417-realism-to-main-lava-afternoon-main.jpg) |
| 06:44:18 | [064418-realism-to-main-lava-afternoon-pair.jpg](064418-realism-to-main-lava-afternoon-pair.jpg) |
| 06:44:18 | [064418-realism-to-main-low-noon-head.jpg](064418-realism-to-main-low-noon-head.jpg) |
| 06:44:18 | [064418-realism-to-main-low-noon-main.jpg](064418-realism-to-main-low-noon-main.jpg) |
| 06:44:18 | [064418-realism-to-main-low-noon-pair.jpg](064418-realism-to-main-low-noon-pair.jpg) |
| 06:44:18 | [064418-realism-to-main-medium-noon-head.jpg](064418-realism-to-main-medium-noon-head.jpg) |
| 06:44:18 | [064418-realism-to-main-medium-noon-main.jpg](064418-realism-to-main-medium-noon-main.jpg) |
| 06:44:18 | [064418-realism-to-main-medium-noon-pair.jpg](064418-realism-to-main-medium-noon-pair.jpg) |
| 06:44:18 | [064418-realism-to-main-moonlight-night-head.jpg](064418-realism-to-main-moonlight-night-head.jpg) |
| 06:44:18 | [064418-realism-to-main-moonlight-night-main.jpg](064418-realism-to-main-moonlight-night-main.jpg) |
| 06:44:18 | [064418-realism-to-main-moonlight-night-pair.jpg](064418-realism-to-main-moonlight-night-pair.jpg) |
| 06:44:18 | [064418-realism-to-main-portal-afternoon-head.jpg](064418-realism-to-main-portal-afternoon-head.jpg) |
| 06:44:18 | [064418-realism-to-main-portal-afternoon-main.jpg](064418-realism-to-main-portal-afternoon-main.jpg) |
| 06:44:18 | [064418-realism-to-main-portal-afternoon-pair.jpg](064418-realism-to-main-portal-afternoon-pair.jpg) |
| 06:44:18 | [064418-realism-to-main-shadow-fence-evening-head.jpg](064418-realism-to-main-shadow-fence-evening-head.jpg) |
| 06:44:18 | [064418-realism-to-main-shadow-fence-evening-main.jpg](064418-realism-to-main-shadow-fence-evening-main.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-fence-evening-pair.jpg](064419-realism-to-main-shadow-fence-evening-pair.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-fence-morning-head.jpg](064419-realism-to-main-shadow-fence-morning-head.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-fence-morning-main.jpg](064419-realism-to-main-shadow-fence-morning-main.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-fence-morning-pair.jpg](064419-realism-to-main-shadow-fence-morning-pair.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-evening-head.jpg](064419-realism-to-main-shadow-trees-evening-head.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-evening-main.jpg](064419-realism-to-main-shadow-trees-evening-main.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-evening-pair.jpg](064419-realism-to-main-shadow-trees-evening-pair.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-morning-head.jpg](064419-realism-to-main-shadow-trees-morning-head.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-morning-main.jpg](064419-realism-to-main-shadow-trees-morning-main.jpg) |
| 06:44:19 | [064419-realism-to-main-shadow-trees-morning-pair.jpg](064419-realism-to-main-shadow-trees-morning-pair.jpg) |
| 06:44:19 | [064419-realism-to-main-snow-snowfall-head.jpg](064419-realism-to-main-snow-snowfall-head.jpg) |
| 06:44:19 | [064419-realism-to-main-snow-snowfall-main.jpg](064419-realism-to-main-snow-snowfall-main.jpg) |
| 06:44:19 | [064419-start-room-9-raw-line-off-card.jpg](064419-start-room-9-raw-line-off-card.jpg) |
| 06:44:20 | [064420-realism-to-main-snow-snowfall-pair.jpg](064420-realism-to-main-snow-snowfall-pair.jpg) |
| 06:44:20 | [064420-realism-to-main-square-noon-head.jpg](064420-realism-to-main-square-noon-head.jpg) |
| 06:44:20 | [064420-realism-to-main-square-noon-main.jpg](064420-realism-to-main-square-noon-main.jpg) |
| 06:44:20 | [064420-realism-to-main-square-noon-pair.jpg](064420-realism-to-main-square-noon-pair.jpg) |
| 06:44:20 | [064420-realism-to-main-town-night-head.jpg](064420-realism-to-main-town-night-head.jpg) |
| 06:44:20 | [064420-realism-to-main-town-night-main.jpg](064420-realism-to-main-town-night-main.jpg) |
| 06:44:20 | [064420-realism-to-main-town-night-pair.jpg](064420-realism-to-main-town-night-pair.jpg) |
| 06:44:20 | [064420-realism-to-main-town-noon-head.jpg](064420-realism-to-main-town-noon-head.jpg) |
| 06:44:20 | [064420-realism-to-main-town-noon-main.jpg](064420-realism-to-main-town-noon-main.jpg) |
| 06:44:20 | [064420-realism-to-main-town-noon-pair.jpg](064420-realism-to-main-town-noon-pair.jpg) |
| 06:44:20 | [064420-realism-to-main-town-rain-head.jpg](064420-realism-to-main-town-rain-head.jpg) |
| 06:44:20 | [064420-realism-to-main-town-rain-main.jpg](064420-realism-to-main-town-rain-main.jpg) |
| 06:44:20 | [064420-realism-to-main-town-rain-night-head.jpg](064420-realism-to-main-town-rain-night-head.jpg) |
| 06:44:20 | [064420-realism-to-main-town-rain-night-main.jpg](064420-realism-to-main-town-rain-night-main.jpg) |
| 06:44:20 | [064420-realism-to-main-town-rain-pair.jpg](064420-realism-to-main-town-rain-pair.jpg) |
| 06:44:21 | [064421-realism-to-main-town-rain-night-pair.jpg](064421-realism-to-main-town-rain-night-pair.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-bf-noon-head.jpg](064421-realism-to-main-tunnel-open-bf-noon-head.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-bf-noon-main.jpg](064421-realism-to-main-tunnel-open-bf-noon-main.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-bf-noon-pair.jpg](064421-realism-to-main-tunnel-open-bf-noon-pair.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-noon-head.jpg](064421-realism-to-main-tunnel-open-noon-head.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-noon-main.jpg](064421-realism-to-main-tunnel-open-noon-main.jpg) |
| 06:44:21 | [064421-realism-to-main-tunnel-open-noon-pair.jpg](064421-realism-to-main-tunnel-open-noon-pair.jpg) |
| 06:44:21 | [064421-realism-to-main-underpass-east-noon-head.jpg](064421-realism-to-main-underpass-east-noon-head.jpg) |
| 06:44:21 | [064421-realism-to-main-underpass-east-noon-main.jpg](064421-realism-to-main-underpass-east-noon-main.jpg) |
| 06:44:21 | [064421-realism-to-main-underpass-east-noon-pair.jpg](064421-realism-to-main-underpass-east-noon-pair.jpg) |
| 06:44:21 | [064421-realism-to-main-underpass-west-noon-head.jpg](064421-realism-to-main-underpass-west-noon-head.jpg) |
| 06:44:21 | [064421-realism-to-main-underpass-west-noon-main.jpg](064421-realism-to-main-underpass-west-noon-main.jpg) |
| 06:44:22 | [064422-realism-to-main-room-1440x1080-head.jpg](064422-realism-to-main-room-1440x1080-head.jpg) |
| 06:44:22 | [064422-realism-to-main-room-1440x1080-main.jpg](064422-realism-to-main-room-1440x1080-main.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-fence-evening-auto-gaussian-pair.jpg](064422-realism-to-main-shadow-fence-evening-auto-gaussian-pair.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-fence-evening-head-gaussian.jpg](064422-realism-to-main-shadow-fence-evening-head-gaussian.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-fence-morning-auto-gaussian-pair.jpg](064422-realism-to-main-shadow-fence-morning-auto-gaussian-pair.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-fence-morning-head-gaussian.jpg](064422-realism-to-main-shadow-fence-morning-head-gaussian.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-trees-evening-auto-gaussian-pair.jpg](064422-realism-to-main-shadow-trees-evening-auto-gaussian-pair.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-trees-evening-head-gaussian.jpg](064422-realism-to-main-shadow-trees-evening-head-gaussian.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-trees-morning-auto-gaussian-pair.jpg](064422-realism-to-main-shadow-trees-morning-auto-gaussian-pair.jpg) |
| 06:44:22 | [064422-realism-to-main-shadow-trees-morning-head-gaussian.jpg](064422-realism-to-main-shadow-trees-morning-head-gaussian.jpg) |
| 06:44:22 | [064422-realism-to-main-underpass-west-noon-pair.jpg](064422-realism-to-main-underpass-west-noon-pair.jpg) |
| 06:44:22 | [064422-start-room-9-raw-line-off-last.jpg](064422-start-room-9-raw-line-off-last.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-autumn-gravel-v0-noon.jpg](064423-realism-to-main-cause-autumn-gravel-v0-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-bridge-air-late-noon.jpg](064423-realism-to-main-cause-bridge-air-late-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-halfdisc-g0-noon.jpg](064423-realism-to-main-cause-halfdisc-g0-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-halfdisc-v0-noon.jpg](064423-realism-to-main-cause-halfdisc-v0-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-portal-g0-afternoon.jpg](064423-realism-to-main-cause-portal-g0-afternoon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-portal-v0-afternoon.jpg](064423-realism-to-main-cause-portal-v0-afternoon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-tunnel-open-g0-noon.jpg](064423-realism-to-main-cause-tunnel-open-g0-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-tunnel-open-up-noon.jpg](064423-realism-to-main-cause-tunnel-open-up-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-cause-underpass-west-g0-noon.jpg](064423-realism-to-main-cause-underpass-west-g0-noon.jpg) |
| 06:44:23 | [064423-realism-to-main-crop-cause-light-grid.jpg](064423-realism-to-main-crop-cause-light-grid.jpg) |
| 06:44:23 | [064423-realism-to-main-crop-speckles.jpg](064423-realism-to-main-crop-speckles.jpg) |
| 06:44:23 | [064423-realism-to-main-crop-white-band.jpg](064423-realism-to-main-crop-white-band.jpg) |
| 06:44:23 | [064423-realism-to-main-room-1440x1080-pair.jpg](064423-realism-to-main-room-1440x1080-pair.jpg) |
| 06:44:23 | [064423-realism-to-main-room-1920x1080-head.jpg](064423-realism-to-main-room-1920x1080-head.jpg) |
| 06:44:23 | [064423-realism-to-main-room-1920x1080-main.jpg](064423-realism-to-main-room-1920x1080-main.jpg) |
| 06:44:23 | [064423-realism-to-main-room-1920x1080-pair.jpg](064423-realism-to-main-room-1920x1080-pair.jpg) |
| 06:44:23 | [064423-realism-to-main-room-2520x1080-head.jpg](064423-realism-to-main-room-2520x1080-head.jpg) |
| 06:44:23 | [064423-realism-to-main-room-2520x1080-main.jpg](064423-realism-to-main-room-2520x1080-main.jpg) |
| 06:44:23 | [064423-realism-to-main-room-2520x1080-pair.jpg](064423-realism-to-main-room-2520x1080-pair.jpg) |
| 06:44:24 | [064424-realism-to-main-crop-crossfade-line.jpg](064424-realism-to-main-crop-crossfade-line.jpg) |
| 06:44:46 | [064446-realism-to-main-ride-forest-head.mp4](064446-realism-to-main-ride-forest-head.mp4) |
| 06:45:47 | [064547-start-room-9-raw-ride-goes-on.jpg](064547-start-room-9-raw-ride-goes-on.jpg) |
| 06:45:55 | [064555-start-room-9-raw-line-ride-last.jpg](064555-start-room-9-raw-line-ride-last.jpg) |
| 07:15:51 | [071551-start-room-9-raw-card-subscribe.jpg](071551-start-room-9-raw-card-subscribe.jpg) |
| 07:15:53 | [071553-start-room-9-raw-card-subscribed.jpg](071553-start-room-9-raw-card-subscribed.jpg) |
| 07:15:56 | [071556-start-room-9-raw-list-marked.jpg](071556-start-room-9-raw-list-marked.jpg) |
| 07:15:59 | [071559-start-room-9-raw-wall-marked.jpg](071559-start-room-9-raw-wall-marked.jpg) |
| 07:16:03 | [071603-start-room-9-raw-subscribe-last.jpg](071603-start-room-9-raw-subscribe-last.jpg) |
| 07:17:04 | [071704-start-room-9-raw-line-room.jpg](071704-start-room-9-raw-line-room.jpg) |
| 07:17:07 | [071707-start-room-9-raw-line-page.jpg](071707-start-room-9-raw-line-page.jpg) |
| 07:17:13 | [071713-start-room-9-raw-line-workshop.jpg](071713-start-room-9-raw-line-workshop.jpg) |
| 07:17:20 | [071720-start-room-9-raw-line-last.jpg](071720-start-room-9-raw-line-last.jpg) |
| 07:17:55 | [071755-start-room-9-raw-line-full-0.jpg](071755-start-room-9-raw-line-full-0.jpg) |
| 07:17:57 | [071757-start-room-9-raw-line-full-1.jpg](071757-start-room-9-raw-line-full-1.jpg) |
| 07:17:59 | [071759-start-room-9-raw-line-full-2.jpg](071759-start-room-9-raw-line-full-2.jpg) |
| 07:18:01 | [071801-start-room-9-raw-line-full-3.jpg](071801-start-room-9-raw-line-full-3.jpg) |
| 07:18:03 | [071803-start-room-9-raw-line-full-4.jpg](071803-start-room-9-raw-line-full-4.jpg) |
| 07:18:05 | [071805-start-room-9-raw-line-full-5.jpg](071805-start-room-9-raw-line-full-5.jpg) |
| 07:18:07 | [071807-start-room-9-raw-line-full-6.jpg](071807-start-room-9-raw-line-full-6.jpg) |
| 07:18:09 | [071809-start-room-9-raw-line-full-7.jpg](071809-start-room-9-raw-line-full-7.jpg) |
| 07:18:11 | [071811-start-room-9-raw-line-full-8.jpg](071811-start-room-9-raw-line-full-8.jpg) |
| 07:18:13 | [071813-start-room-9-raw-line-full-9.jpg](071813-start-room-9-raw-line-full-9.jpg) |
| 07:18:17 | [071817-start-room-9-raw-line-full-last.jpg](071817-start-room-9-raw-line-full-last.jpg) |
| 07:19:28 | [071928-start-room-9-raw-line-then-00.jpg](071928-start-room-9-raw-line-then-00.jpg) |
| 07:19:32 | [071932-start-room-9-raw-line-then-01.jpg](071932-start-room-9-raw-line-then-01.jpg) |
| 07:19:36 | [071936-start-room-9-raw-line-then-02.jpg](071936-start-room-9-raw-line-then-02.jpg) |
| 07:19:40 | [071940-start-room-9-raw-line-then-03.jpg](071940-start-room-9-raw-line-then-03.jpg) |
| 07:19:42 | [071942-realism-to-main-overlap-low-noon-head.jpg](071942-realism-to-main-overlap-low-noon-head.jpg) |
| 07:19:42 | [071942-realism-to-main-overlap-low-noon-main.jpg](071942-realism-to-main-overlap-low-noon-main.jpg) |
| 07:19:42 | [071942-realism-to-main-overlap-low-noon-pair.jpg](071942-realism-to-main-overlap-low-noon-pair.jpg) |
| 07:19:42 | [071942-realism-to-main-overlap-top-noon-head.jpg](071942-realism-to-main-overlap-top-noon-head.jpg) |
| 07:19:43 | [071943-realism-to-main-overlap-top-noon-main.jpg](071943-realism-to-main-overlap-top-noon-main.jpg) |
| 07:19:43 | [071943-realism-to-main-overlap-top-noon-pair.jpg](071943-realism-to-main-overlap-top-noon-pair.jpg) |
| 07:19:44 | [071944-start-room-9-raw-line-then-04.jpg](071944-start-room-9-raw-line-then-04.jpg) |
| 07:19:48 | [071948-start-room-9-raw-line-then-05.jpg](071948-start-room-9-raw-line-then-05.jpg) |
| 07:19:52 | [071952-start-room-9-raw-line-then-06.jpg](071952-start-room-9-raw-line-then-06.jpg) |
| 07:19:56 | [071956-start-room-9-raw-line-then-07.jpg](071956-start-room-9-raw-line-then-07.jpg) |
| 07:20:00 | [072000-start-room-9-raw-line-then-08.jpg](072000-start-room-9-raw-line-then-08.jpg) |
| 07:20:04 | [072004-start-room-9-raw-line-then-09.jpg](072004-start-room-9-raw-line-then-09.jpg) |
| 07:20:08 | [072008-start-room-9-raw-line-then-10.jpg](072008-start-room-9-raw-line-then-10.jpg) |
| 07:20:12 | [072012-start-room-9-raw-line-then-11.jpg](072012-start-room-9-raw-line-then-11.jpg) |
| 07:20:16 | [072016-start-room-9-raw-line-then-12.jpg](072016-start-room-9-raw-line-then-12.jpg) |
| 07:20:20 | [072020-start-room-9-raw-line-then-13.jpg](072020-start-room-9-raw-line-then-13.jpg) |
| 07:20:24 | [072024-start-room-9-raw-line-then-14.jpg](072024-start-room-9-raw-line-then-14.jpg) |
| 07:20:28 | [072028-start-room-9-raw-line-then-15.jpg](072028-start-room-9-raw-line-then-15.jpg) |
| 07:20:32 | [072032-start-room-9-raw-line-then-16.jpg](072032-start-room-9-raw-line-then-16.jpg) |
| 07:20:36 | [072036-start-room-9-raw-line-then-17.jpg](072036-start-room-9-raw-line-then-17.jpg) |
| 07:20:40 | [072040-start-room-9-raw-line-then-18.jpg](072040-start-room-9-raw-line-then-18.jpg) |
| 07:20:44 | [072044-start-room-9-raw-line-then-19.jpg](072044-start-room-9-raw-line-then-19.jpg) |
| 07:20:50 | [072050-start-room-9-raw-line-then-wall.jpg](072050-start-room-9-raw-line-then-wall.jpg) |
| 07:20:54 | [072054-start-room-9-raw-line-then-list.jpg](072054-start-room-9-raw-line-then-list.jpg) |
| 07:20:57 | [072057-start-room-9-raw-line-then-card.jpg](072057-start-room-9-raw-line-then-card.jpg) |
| 07:21:00 | [072100-start-room-9-raw-line-then-last.jpg](072100-start-room-9-raw-line-then-last.jpg) |
| 07:22:11 | [072211-start-room-9-raw-line-off-00.jpg](072211-start-room-9-raw-line-off-00.jpg) |
| 07:22:15 | [072215-start-room-9-raw-line-off-01.jpg](072215-start-room-9-raw-line-off-01.jpg) |
| 07:22:19 | [072219-start-room-9-raw-line-off-02.jpg](072219-start-room-9-raw-line-off-02.jpg) |
| 07:22:23 | [072223-start-room-9-raw-line-off-03.jpg](072223-start-room-9-raw-line-off-03.jpg) |
| 07:22:27 | [072227-start-room-9-raw-line-off-04.jpg](072227-start-room-9-raw-line-off-04.jpg) |
| 07:22:31 | [072231-start-room-9-raw-line-off-05.jpg](072231-start-room-9-raw-line-off-05.jpg) |
| 07:22:35 | [072235-start-room-9-raw-line-off-06.jpg](072235-start-room-9-raw-line-off-06.jpg) |
| 07:22:39 | [072239-start-room-9-raw-line-off-07.jpg](072239-start-room-9-raw-line-off-07.jpg) |
| 07:22:43 | [072243-start-room-9-raw-line-off-08.jpg](072243-start-room-9-raw-line-off-08.jpg) |
| 07:22:47 | [072247-start-room-9-raw-line-off-09.jpg](072247-start-room-9-raw-line-off-09.jpg) |
| 07:22:51 | [072251-start-room-9-raw-line-off-10.jpg](072251-start-room-9-raw-line-off-10.jpg) |
| 07:22:55 | [072255-start-room-9-raw-line-off-11.jpg](072255-start-room-9-raw-line-off-11.jpg) |
| 07:22:59 | [072259-start-room-9-raw-line-off-12.jpg](072259-start-room-9-raw-line-off-12.jpg) |
| 07:23:03 | [072303-start-room-9-raw-line-off-13.jpg](072303-start-room-9-raw-line-off-13.jpg) |
| 07:23:07 | [072307-start-room-9-raw-line-off-14.jpg](072307-start-room-9-raw-line-off-14.jpg) |
| 07:23:11 | [072311-start-room-9-raw-line-off-15.jpg](072311-start-room-9-raw-line-off-15.jpg) |
| 07:23:15 | [072315-start-room-9-raw-line-off-16.jpg](072315-start-room-9-raw-line-off-16.jpg) |
| 07:23:19 | [072319-start-room-9-raw-line-off-17.jpg](072319-start-room-9-raw-line-off-17.jpg) |
| 07:23:23 | [072323-start-room-9-raw-line-off-18.jpg](072323-start-room-9-raw-line-off-18.jpg) |
| 07:23:27 | [072327-start-room-9-raw-line-off-19.jpg](072327-start-room-9-raw-line-off-19.jpg) |
| 07:23:33 | [072333-start-room-9-raw-line-off-wall.jpg](072333-start-room-9-raw-line-off-wall.jpg) |
| 07:23:37 | [072337-start-room-9-raw-line-off-list.jpg](072337-start-room-9-raw-line-off-list.jpg) |
| 07:23:40 | [072340-start-room-9-raw-line-off-card.jpg](072340-start-room-9-raw-line-off-card.jpg) |
| 07:23:43 | [072343-start-room-9-raw-line-off-last.jpg](072343-start-room-9-raw-line-off-last.jpg) |
| 07:24:36 | [072436-start-room-9-raw-ride-before.jpg](072436-start-room-9-raw-ride-before.jpg) |
| 07:24:56 | [072456-start-room-9-raw-ride-line.jpg](072456-start-room-9-raw-ride-line.jpg) |
| 07:25:00 | [072500-start-room-9-raw-ride-line-junction.jpg](072500-start-room-9-raw-ride-line-junction.jpg) |
| 07:25:06 | [072506-start-room-9-raw-ride-question.jpg](072506-start-room-9-raw-ride-question.jpg) |
| 07:25:10 | [072510-start-room-9-raw-ride-goes-on.jpg](072510-start-room-9-raw-ride-goes-on.jpg) |
| 07:25:16 | [072516-start-room-9-raw-line-ride-last.jpg](072516-start-room-9-raw-line-ride-last.jpg) |
| 07:26:31 | [072631-start-room-9-raw-ride-line-1440x1080.jpg](072631-start-room-9-raw-ride-line-1440x1080.jpg) |
| 07:26:35 | [072635-start-room-9-raw-ride-line-junction-1440x1080.jpg](072635-start-room-9-raw-ride-line-junction-1440x1080.jpg) |
| 07:26:39 | [072639-start-room-9-raw-line-ride-1440x1080-last.jpg](072639-start-room-9-raw-line-ride-1440x1080-last.jpg) |
| 07:27:52 | [072752-start-room-9-raw-ride-line-800x1100.jpg](072752-start-room-9-raw-ride-line-800x1100.jpg) |
| 07:27:56 | [072756-start-room-9-raw-ride-line-junction-800x1100.jpg](072756-start-room-9-raw-ride-line-junction-800x1100.jpg) |
| 07:28:01 | [072801-start-room-9-raw-line-ride-800x1100-last.jpg](072801-start-room-9-raw-line-ride-800x1100-last.jpg) |
| 07:29:15 | [072915-start-room-9-raw-ride-line-2520x1080.jpg](072915-start-room-9-raw-ride-line-2520x1080.jpg) |
| 07:29:19 | [072919-start-room-9-raw-ride-line-junction-2520x1080.jpg](072919-start-room-9-raw-ride-line-junction-2520x1080.jpg) |
| 07:29:22 | [072922-start-room-9-raw-line-ride-2520x1080-last.jpg](072922-start-room-9-raw-line-ride-2520x1080-last.jpg) |
| 07:36:04 | [073604-start-room-9-raw-line-then-00.jpg](073604-start-room-9-raw-line-then-00.jpg) |
| 07:36:08 | [073608-start-room-9-raw-line-then-01.jpg](073608-start-room-9-raw-line-then-01.jpg) |
| 07:36:12 | [073612-start-room-9-raw-line-then-02.jpg](073612-start-room-9-raw-line-then-02.jpg) |
| 07:36:16 | [073616-start-room-9-raw-line-then-03.jpg](073616-start-room-9-raw-line-then-03.jpg) |
| 07:36:20 | [073620-start-room-9-raw-line-then-04.jpg](073620-start-room-9-raw-line-then-04.jpg) |
| 07:36:24 | [073624-start-room-9-raw-line-then-05.jpg](073624-start-room-9-raw-line-then-05.jpg) |
| 07:36:28 | [073628-start-room-9-raw-line-then-06.jpg](073628-start-room-9-raw-line-then-06.jpg) |
| 07:36:32 | [073632-start-room-9-raw-line-then-07.jpg](073632-start-room-9-raw-line-then-07.jpg) |
| 07:36:36 | [073636-start-room-9-raw-line-then-08.jpg](073636-start-room-9-raw-line-then-08.jpg) |
| 07:36:40 | [073640-start-room-9-raw-line-then-09.jpg](073640-start-room-9-raw-line-then-09.jpg) |
| 07:36:44 | [073644-start-room-9-raw-line-then-10.jpg](073644-start-room-9-raw-line-then-10.jpg) |
| 07:36:48 | [073648-start-room-9-raw-line-then-11.jpg](073648-start-room-9-raw-line-then-11.jpg) |
| 07:36:52 | [073652-start-room-9-raw-line-then-12.jpg](073652-start-room-9-raw-line-then-12.jpg) |
| 07:36:56 | [073656-start-room-9-raw-line-then-13.jpg](073656-start-room-9-raw-line-then-13.jpg) |
| 07:37:00 | [073700-start-room-9-raw-line-then-14.jpg](073700-start-room-9-raw-line-then-14.jpg) |
| 07:37:04 | [073704-start-room-9-raw-line-then-15.jpg](073704-start-room-9-raw-line-then-15.jpg) |
| 07:37:08 | [073708-start-room-9-raw-line-then-16.jpg](073708-start-room-9-raw-line-then-16.jpg) |
| 07:37:12 | [073712-start-room-9-raw-line-then-17.jpg](073712-start-room-9-raw-line-then-17.jpg) |
| 07:37:16 | [073716-start-room-9-raw-line-then-18.jpg](073716-start-room-9-raw-line-then-18.jpg) |
| 07:37:20 | [073720-start-room-9-raw-line-then-19.jpg](073720-start-room-9-raw-line-then-19.jpg) |
| 07:37:26 | [073726-start-room-9-raw-line-then-wall.jpg](073726-start-room-9-raw-line-then-wall.jpg) |
| 07:37:30 | [073730-start-room-9-raw-line-then-list.jpg](073730-start-room-9-raw-line-then-list.jpg) |
| 07:37:33 | [073733-start-room-9-raw-line-then-card.jpg](073733-start-room-9-raw-line-then-card.jpg) |
| 07:37:36 | [073736-start-room-9-raw-line-then-last.jpg](073736-start-room-9-raw-line-then-last.jpg) |
| 07:38:47 | [073847-start-room-9-raw-line-off-00.jpg](073847-start-room-9-raw-line-off-00.jpg) |
| 07:38:51 | [073851-start-room-9-raw-line-off-01.jpg](073851-start-room-9-raw-line-off-01.jpg) |
| 07:38:55 | [073855-start-room-9-raw-line-off-02.jpg](073855-start-room-9-raw-line-off-02.jpg) |
| 07:38:59 | [073859-start-room-9-raw-line-off-03.jpg](073859-start-room-9-raw-line-off-03.jpg) |
| 07:39:03 | [073903-start-room-9-raw-line-off-04.jpg](073903-start-room-9-raw-line-off-04.jpg) |
| 07:39:07 | [073907-start-room-9-raw-line-off-05.jpg](073907-start-room-9-raw-line-off-05.jpg) |
| 07:39:11 | [073911-start-room-9-raw-line-off-06.jpg](073911-start-room-9-raw-line-off-06.jpg) |
| 07:39:15 | [073915-start-room-9-raw-line-off-07.jpg](073915-start-room-9-raw-line-off-07.jpg) |
| 07:39:19 | [073919-start-room-9-raw-line-off-08.jpg](073919-start-room-9-raw-line-off-08.jpg) |
| 07:39:23 | [073923-start-room-9-raw-line-off-09.jpg](073923-start-room-9-raw-line-off-09.jpg) |
| 07:39:27 | [073927-start-room-9-raw-line-off-10.jpg](073927-start-room-9-raw-line-off-10.jpg) |
| 07:39:31 | [073931-start-room-9-raw-line-off-11.jpg](073931-start-room-9-raw-line-off-11.jpg) |
| 07:39:35 | [073935-start-room-9-raw-line-off-12.jpg](073935-start-room-9-raw-line-off-12.jpg) |
| 07:39:39 | [073939-start-room-9-raw-line-off-13.jpg](073939-start-room-9-raw-line-off-13.jpg) |
| 07:39:43 | [073943-start-room-9-raw-line-off-14.jpg](073943-start-room-9-raw-line-off-14.jpg) |
| 07:39:47 | [073947-start-room-9-raw-line-off-15.jpg](073947-start-room-9-raw-line-off-15.jpg) |
| 07:39:51 | [073951-start-room-9-raw-line-off-16.jpg](073951-start-room-9-raw-line-off-16.jpg) |
| 07:39:55 | [073955-start-room-9-raw-line-off-17.jpg](073955-start-room-9-raw-line-off-17.jpg) |
| 07:39:59 | [073959-start-room-9-raw-line-off-18.jpg](073959-start-room-9-raw-line-off-18.jpg) |
| 07:40:03 | [074003-start-room-9-raw-line-off-19.jpg](074003-start-room-9-raw-line-off-19.jpg) |
| 07:40:09 | [074009-start-room-9-raw-line-off-wall.jpg](074009-start-room-9-raw-line-off-wall.jpg) |
| 07:40:13 | [074013-start-room-9-raw-line-off-list.jpg](074013-start-room-9-raw-line-off-list.jpg) |
| 07:40:16 | [074016-start-room-9-raw-line-off-card.jpg](074016-start-room-9-raw-line-off-card.jpg) |
| 07:40:19 | [074019-start-room-9-raw-line-off-last.jpg](074019-start-room-9-raw-line-off-last.jpg) |
| 07:56:41 | [075641-start-room-9-line-comes-in-a-ride.mp4](075641-start-room-9-line-comes-in-a-ride.mp4) |
| 09:00:02 | [090002-realism-to-main-gravel-noon-after.jpg](090002-realism-to-main-gravel-noon-after.jpg) |
| 09:00:37 | [090037-realism-to-main-halfdisc-noon-after.jpg](090037-realism-to-main-halfdisc-noon-after.jpg) |
| 09:01:35 | [090135-realism-to-main-tunnel-open-noon-after.jpg](090135-realism-to-main-tunnel-open-noon-after.jpg) |
| 09:01:50 | [090150-realism-to-main-join-look-bf-noon.jpg](090150-realism-to-main-join-look-bf-noon.jpg) |
| 09:01:59 | [090159-realism-to-main-underpass-east-noon-after.jpg](090159-realism-to-main-underpass-east-noon-after.jpg) |
| 09:02:10 | [090210-realism-to-main-join-look-tf-noon.jpg](090210-realism-to-main-join-look-tf-noon.jpg) |
| 09:02:23 | [090223-realism-to-main-underpass-west-noon-after.jpg](090223-realism-to-main-underpass-west-noon-after.jpg) |
| 09:02:32 | [090232-realism-to-main-join-look-vaduz-rain.jpg](090232-realism-to-main-join-look-vaduz-rain.jpg) |
| 09:02:49 | [090249-realism-to-main-portal-afternoon-after.jpg](090249-realism-to-main-portal-afternoon-after.jpg) |
| 09:02:56 | [090256-realism-to-main-join-look-bridge-viaduct-noon.jpg](090256-realism-to-main-join-look-bridge-viaduct-noon.jpg) |
| 09:03:01 | [090301-realism-to-main-gravel-noon-pair.jpg](090301-realism-to-main-gravel-noon-pair.jpg) |
| 09:03:01 | [090301-realism-to-main-halfdisc-noon-pair.jpg](090301-realism-to-main-halfdisc-noon-pair.jpg) |
| 09:03:01 | [090301-realism-to-main-tunnel-open-noon-pair.jpg](090301-realism-to-main-tunnel-open-noon-pair.jpg) |
| 09:03:01 | [090301-realism-to-main-underpass-east-noon-pair.jpg](090301-realism-to-main-underpass-east-noon-pair.jpg) |
| 09:03:02 | [090302-realism-to-main-portal-afternoon-pair.jpg](090302-realism-to-main-portal-afternoon-pair.jpg) |
| 09:03:02 | [090302-realism-to-main-underpass-west-noon-pair.jpg](090302-realism-to-main-underpass-west-noon-pair.jpg) |
| 09:05:19 | [090519-realism-to-main-join-ride-forest-to-village.jpg](090519-realism-to-main-join-ride-forest-to-village.jpg) |
| 09:09:00 | [090900-realism-to-main-portal-afternoon-after.jpg](090900-realism-to-main-portal-afternoon-after.jpg) |
| 09:09:00 | [090900-realism-to-main-portal-afternoon-pair.jpg](090900-realism-to-main-portal-afternoon-pair.jpg) |
| 09:30:05 | [093005-realism-to-main-web-webgl2-test-route.jpg](093005-realism-to-main-web-webgl2-test-route.jpg) |
| 09:30:06 | [093006-realism-to-main-web-webgpu-test-route.jpg](093006-realism-to-main-web-webgpu-test-route.jpg) |
| 09:43:31 | [094331-start-room-9b-card-subscribe.jpg](094331-start-room-9b-card-subscribe.jpg) |
| 09:43:33 | [094333-start-room-9b-card-subscribed.jpg](094333-start-room-9b-card-subscribed.jpg) |
| 09:43:36 | [094336-start-room-9b-list-marked.jpg](094336-start-room-9b-list-marked.jpg) |
| 09:43:39 | [094339-start-room-9b-wall-marked.jpg](094339-start-room-9b-wall-marked.jpg) |
| 09:43:43 | [094343-start-room-9b-subscribe-last.jpg](094343-start-room-9b-subscribe-last.jpg) |
| 09:45:08 | [094508-start-room-9b-ride-goes-on.jpg](094508-start-room-9b-ride-goes-on.jpg) |
| 09:45:16 | [094516-start-room-9b-line-ride-last.jpg](094516-start-room-9b-line-ride-last.jpg) |
| 09:48:21 | [094821-realism-to-main-web-webgl2-liechtenstein.jpg](094821-realism-to-main-web-webgl2-liechtenstein.jpg) |
| 09:48:21 | [094821-realism-to-main-web-webgpu-liechtenstein.jpg](094821-realism-to-main-web-webgpu-liechtenstein.jpg) |
| 09:54:38 | [095438-start-room-9-ride-before.jpg](095438-start-room-9-ride-before.jpg) |
| 09:54:58 | [095458-start-room-9-ride-line.jpg](095458-start-room-9-ride-line.jpg) |
| 09:55:02 | [095502-start-room-9-ride-line-junction.jpg](095502-start-room-9-ride-line-junction.jpg) |
| 09:55:08 | [095508-start-room-9-ride-question.jpg](095508-start-room-9-ride-question.jpg) |
| 09:55:12 | [095512-start-room-9-ride-goes-on.jpg](095512-start-room-9-ride-goes-on.jpg) |
| 09:55:15 | [095515-start-room-9-line-ride-last.jpg](095515-start-room-9-line-ride-last.jpg) |
| 10:27:43 | [102743-forest-medium-dense-medium-before.png](102743-forest-medium-dense-medium-before.png) |
| 10:28:25 | [102825-forest-medium-dense-medium-after.png](102825-forest-medium-dense-medium-after.png) |
| 10:29:07 | [102907-forest-medium-dense-high-before.png](102907-forest-medium-dense-high-before.png) |
| 10:29:49 | [102949-forest-medium-dense-high-after.png](102949-forest-medium-dense-high-after.png) |
| 10:30:30 | [103030-forest-medium-km9-medium-before.png](103030-forest-medium-km9-medium-before.png) |
| 10:31:12 | [103112-forest-medium-km9-medium-after.png](103112-forest-medium-km9-medium-after.png) |
| 10:31:53 | [103153-forest-medium-km9-high-before.png](103153-forest-medium-km9-high-before.png) |
| 10:32:35 | [103235-forest-medium-km9-high-after.png](103235-forest-medium-km9-high-after.png) |
| 10:33:17 | [103317-forest-medium-km14-medium-before.png](103317-forest-medium-km14-medium-before.png) |
| 10:33:59 | [103359-forest-medium-km14-medium-after.png](103359-forest-medium-km14-medium-after.png) |
| 10:34:42 | [103442-forest-medium-km14-high-before.png](103442-forest-medium-km14-high-before.png) |
| 10:35:24 | [103524-forest-medium-km14-high-after.png](103524-forest-medium-km14-high-after.png) |
| 10:39:12 | [103912-forest-medium-dense-high-before-after.jpg](103912-forest-medium-dense-high-before-after.jpg) |
| 10:39:12 | [103912-forest-medium-dense-medium-before-after.jpg](103912-forest-medium-dense-medium-before-after.jpg) |
| 10:39:13 | [103913-forest-medium-km9-medium-before-after.jpg](103913-forest-medium-km9-medium-before-after.jpg) |
| 10:39:14 | [103914-forest-medium-km14-medium-before-after.jpg](103914-forest-medium-km14-medium-before-after.jpg) |
| 10:39:14 | [103914-forest-medium-km9-high-before-after.jpg](103914-forest-medium-km9-high-before-after.jpg) |
| 10:39:15 | [103915-forest-medium-km14-high-before-after.jpg](103915-forest-medium-km14-high-before-after.jpg) |
| 11:45:47 | [114547-blue-ground-km7-after.jpg](114547-blue-ground-km7-after.jpg) |
| 11:45:47 | [114547-blue-ground-km7-before.jpg](114547-blue-ground-km7-before.jpg) |
| 11:45:47 | [114547-blue-ground-km7-main.jpg](114547-blue-ground-km7-main.jpg) |
| 11:45:47 | [114547-blue-ground-km7-photo-off.jpg](114547-blue-ground-km7-photo-off.jpg) |
| 11:45:48 | [114548-blue-ground-li-shade-after.jpg](114548-blue-ground-li-shade-after.jpg) |
| 11:45:48 | [114548-blue-ground-li-shade-before.jpg](114548-blue-ground-li-shade-before.jpg) |
| 11:45:48 | [114548-blue-ground-rhine-after.jpg](114548-blue-ground-rhine-after.jpg) |
| 11:45:48 | [114548-blue-ground-rhine-before.jpg](114548-blue-ground-rhine-before.jpg) |
| 11:45:49 | [114549-blue-ground-bf-shade-after.jpg](114549-blue-ground-bf-shade-after.jpg) |
| 11:45:49 | [114549-blue-ground-bf-shade-before.jpg](114549-blue-ground-bf-shade-before.jpg) |
| 11:45:49 | [114549-blue-ground-km7-before-after.jpg](114549-blue-ground-km7-before-after.jpg) |
| 11:45:49 | [114549-blue-ground-rhine-before-after.jpg](114549-blue-ground-rhine-before-after.jpg) |
| 11:45:50 | [114550-blue-ground-bf-shade-before-after.jpg](114550-blue-ground-bf-shade-before-after.jpg) |
| 11:45:50 | [114550-blue-ground-li-shade-before-after.jpg](114550-blue-ground-li-shade-before-after.jpg) |
| 12:28:30 | [122830-realism-to-main-one-tree-before-gravel-noon.jpg](122830-realism-to-main-one-tree-before-gravel-noon.jpg) |
| 12:28:49 | [122849-realism-to-main-one-tree-before-tunnel-open-noon.jpg](122849-realism-to-main-one-tree-before-tunnel-open-noon.jpg) |
| 12:29:08 | [122908-realism-to-main-one-tree-before-underpass-west-noon.jpg](122908-realism-to-main-one-tree-before-underpass-west-noon.jpg) |
| 12:29:27 | [122927-realism-to-main-one-tree-before-portal-afternoon.jpg](122927-realism-to-main-one-tree-before-portal-afternoon.jpg) |
| 12:29:45 | [122945-realism-to-main-one-tree-before-town-noon.jpg](122945-realism-to-main-one-tree-before-town-noon.jpg) |
| 12:30:07 | [123007-realism-to-main-one-tree-before-town-rain.jpg](123007-realism-to-main-one-tree-before-town-rain.jpg) |
| 12:30:24 | [123024-realism-to-main-one-tree-before-town-night.jpg](123024-realism-to-main-one-tree-before-town-night.jpg) |
| 12:30:26 | [123026-realism-to-main-one-tree-after-gravel-noon.jpg](123026-realism-to-main-one-tree-after-gravel-noon.jpg) |
| 12:30:41 | [123041-realism-to-main-one-tree-before-forest-noon.jpg](123041-realism-to-main-one-tree-before-forest-noon.jpg) |
| 12:30:52 | [123052-realism-to-main-one-tree-after-tunnel-open-noon.jpg](123052-realism-to-main-one-tree-after-tunnel-open-noon.jpg) |
| 12:30:57 | [123057-realism-to-main-one-tree-before-lava-afternoon.jpg](123057-realism-to-main-one-tree-before-lava-afternoon.jpg) |
| 12:31:15 | [123115-realism-to-main-one-tree-before-snow-snowfall.jpg](123115-realism-to-main-one-tree-before-snow-snowfall.jpg) |
| 12:31:17 | [123117-realism-to-main-one-tree-after-underpass-west-noon.jpg](123117-realism-to-main-one-tree-after-underpass-west-noon.jpg) |
| 12:31:32 | [123132-realism-to-main-one-tree-before-shadow-trees-evening.jpg](123132-realism-to-main-one-tree-before-shadow-trees-evening.jpg) |
| 12:31:46 | [123146-realism-to-main-one-tree-after-portal-afternoon.jpg](123146-realism-to-main-one-tree-after-portal-afternoon.jpg) |
| 12:31:49 | [123149-realism-to-main-one-tree-before-bike-light-night.jpg](123149-realism-to-main-one-tree-before-bike-light-night.jpg) |
| 12:32:06 | [123206-realism-to-main-one-tree-before-forest-medium-noon.jpg](123206-realism-to-main-one-tree-before-forest-medium-noon.jpg) |
| 12:32:12 | [123212-realism-to-main-one-tree-after-town-noon.jpg](123212-realism-to-main-one-tree-after-town-noon.jpg) |
| 12:32:13 | [123213-realism-to-main-one-tree-before-sunglasses.jpg](123213-realism-to-main-one-tree-before-sunglasses.jpg) |
| 12:32:22 | [123222-realism-to-main-one-tree-before-workshop-oak-overview.jpg](123222-realism-to-main-one-tree-before-workshop-oak-overview.jpg) |
| 12:32:30 | [123230-realism-to-main-one-tree-before-workshop-oak-stand.jpg](123230-realism-to-main-one-tree-before-workshop-oak-stand.jpg) |
| 12:32:35 | [123235-realism-to-main-one-tree-after-town-rain.jpg](123235-realism-to-main-one-tree-after-town-rain.jpg) |
| 12:32:38 | [123238-realism-to-main-one-tree-before-group.jpg](123238-realism-to-main-one-tree-before-group.jpg) |
| 12:32:46 | [123246-realism-to-main-one-tree-before-group-behind.jpg](123246-realism-to-main-one-tree-before-group-behind.jpg) |
| 12:32:54 | [123254-realism-to-main-one-tree-before-bike-side.jpg](123254-realism-to-main-one-tree-before-bike-side.jpg) |
| 12:33:00 | [123300-realism-to-main-one-tree-after-town-night.jpg](123300-realism-to-main-one-tree-after-town-night.jpg) |
| 12:33:01 | [123301-realism-to-main-one-tree-before-traffic.jpg](123301-realism-to-main-one-tree-before-traffic.jpg) |
| 12:33:35 | [123335-realism-to-main-one-tree-after-forest-noon.jpg](123335-realism-to-main-one-tree-after-forest-noon.jpg) |
| 12:34:00 | [123400-realism-to-main-one-tree-after-lava-afternoon.jpg](123400-realism-to-main-one-tree-after-lava-afternoon.jpg) |
| 12:34:38 | [123438-realism-to-main-one-tree-after-snow-snowfall.jpg](123438-realism-to-main-one-tree-after-snow-snowfall.jpg) |
| 12:35:08 | [123508-realism-to-main-one-tree-after-shadow-trees-evening.jpg](123508-realism-to-main-one-tree-after-shadow-trees-evening.jpg) |
| 12:35:32 | [123532-realism-to-main-one-tree-after-bike-light-night.jpg](123532-realism-to-main-one-tree-after-bike-light-night.jpg) |
| 12:35:59 | [123559-realism-to-main-one-tree-after-forest-medium-noon.jpg](123559-realism-to-main-one-tree-after-forest-medium-noon.jpg) |
| 12:36:32 | [123632-realism-to-main-one-tree-after-shadow-trees-gauss-evening.jpg](123632-realism-to-main-one-tree-after-shadow-trees-gauss-evening.jpg) |
| 12:37:16 | [123716-realism-to-main-one-tree-after-ride-town.jpg](123716-realism-to-main-one-tree-after-ride-town.jpg) |
| 12:37:56 | [123756-realism-to-main-one-tree-after-sunglasses.jpg](123756-realism-to-main-one-tree-after-sunglasses.jpg) |
| 12:37:59 | [123759-realism-to-main-one-tree-before-open-1920x1080-last.jpg](123759-realism-to-main-one-tree-before-open-1920x1080-last.jpg) |
| 12:38:05 | [123805-realism-to-main-one-tree-after-workshop-oak-overview.jpg](123805-realism-to-main-one-tree-after-workshop-oak-overview.jpg) |
| 12:38:13 | [123813-realism-to-main-one-tree-after-workshop-oak-stand.jpg](123813-realism-to-main-one-tree-after-workshop-oak-stand.jpg) |
| 12:38:22 | [123822-realism-to-main-one-tree-after-group.jpg](123822-realism-to-main-one-tree-after-group.jpg) |
| 12:38:30 | [123830-realism-to-main-one-tree-after-group-behind.jpg](123830-realism-to-main-one-tree-after-group-behind.jpg) |
| 12:38:37 | [123837-realism-to-main-one-tree-after-bike-side.jpg](123837-realism-to-main-one-tree-after-bike-side.jpg) |
| 12:38:45 | [123845-realism-to-main-one-tree-after-traffic.jpg](123845-realism-to-main-one-tree-after-traffic.jpg) |
| 12:43:23 | [124323-realism-to-main-one-tree-after-open-1920x1080-last.jpg](124323-realism-to-main-one-tree-after-open-1920x1080-last.jpg) |
| 12:43:42 | [124342-realism-to-main-one-tree-joined-bike-light-night.jpg](124342-realism-to-main-one-tree-joined-bike-light-night.jpg) |
| 12:43:42 | [124342-realism-to-main-one-tree-joined-bike-side.jpg](124342-realism-to-main-one-tree-joined-bike-side.jpg) |
| 12:43:42 | [124342-realism-to-main-one-tree-joined-forest-medium-noon.jpg](124342-realism-to-main-one-tree-joined-forest-medium-noon.jpg) |
| 12:43:42 | [124342-realism-to-main-one-tree-joined-forest-noon.jpg](124342-realism-to-main-one-tree-joined-forest-noon.jpg) |
| 12:43:43 | [124343-realism-to-main-one-tree-joined-gravel-noon.jpg](124343-realism-to-main-one-tree-joined-gravel-noon.jpg) |
| 12:43:43 | [124343-realism-to-main-one-tree-joined-group-behind.jpg](124343-realism-to-main-one-tree-joined-group-behind.jpg) |
| 12:43:43 | [124343-realism-to-main-one-tree-joined-group.jpg](124343-realism-to-main-one-tree-joined-group.jpg) |
| 12:43:43 | [124343-realism-to-main-one-tree-joined-lava-afternoon.jpg](124343-realism-to-main-one-tree-joined-lava-afternoon.jpg) |
| 12:43:44 | [124344-realism-to-main-one-tree-joined-open-1920x1080-last.jpg](124344-realism-to-main-one-tree-joined-open-1920x1080-last.jpg) |
| 12:43:44 | [124344-realism-to-main-one-tree-joined-portal-afternoon.jpg](124344-realism-to-main-one-tree-joined-portal-afternoon.jpg) |
| 12:43:44 | [124344-realism-to-main-one-tree-joined-shadow-trees-evening.jpg](124344-realism-to-main-one-tree-joined-shadow-trees-evening.jpg) |
| 12:43:44 | [124344-realism-to-main-one-tree-joined-snow-snowfall.jpg](124344-realism-to-main-one-tree-joined-snow-snowfall.jpg) |
| 12:43:45 | [124345-realism-to-main-one-tree-joined-sunglasses.jpg](124345-realism-to-main-one-tree-joined-sunglasses.jpg) |
| 12:43:45 | [124345-realism-to-main-one-tree-joined-town-night.jpg](124345-realism-to-main-one-tree-joined-town-night.jpg) |
| 12:43:45 | [124345-realism-to-main-one-tree-joined-town-noon.jpg](124345-realism-to-main-one-tree-joined-town-noon.jpg) |
| 12:43:45 | [124345-realism-to-main-one-tree-joined-town-rain.jpg](124345-realism-to-main-one-tree-joined-town-rain.jpg) |
| 12:43:46 | [124346-realism-to-main-one-tree-joined-traffic.jpg](124346-realism-to-main-one-tree-joined-traffic.jpg) |
| 12:43:46 | [124346-realism-to-main-one-tree-joined-tunnel-open-noon.jpg](124346-realism-to-main-one-tree-joined-tunnel-open-noon.jpg) |
| 12:43:46 | [124346-realism-to-main-one-tree-joined-underpass-west-noon.jpg](124346-realism-to-main-one-tree-joined-underpass-west-noon.jpg) |
| 12:43:46 | [124346-realism-to-main-one-tree-joined-workshop-oak-overview.jpg](124346-realism-to-main-one-tree-joined-workshop-oak-overview.jpg) |
| 12:43:46 | [124346-realism-to-main-one-tree-joined-workshop-oak-stand.jpg](124346-realism-to-main-one-tree-joined-workshop-oak-stand.jpg) |
| 12:47:58 | [124758-realism-to-main-one-tree-before-forest-noon.jpg](124758-realism-to-main-one-tree-before-forest-noon.jpg) |
| 12:48:08 | [124808-realism-to-main-one-tree-after-forest-noon.jpg](124808-realism-to-main-one-tree-after-forest-noon.jpg) |
| 12:48:15 | [124815-realism-to-main-one-tree-before-shadow-trees-evening.jpg](124815-realism-to-main-one-tree-before-shadow-trees-evening.jpg) |
| 12:48:33 | [124833-realism-to-main-one-tree-before-bike-light-night.jpg](124833-realism-to-main-one-tree-before-bike-light-night.jpg) |
| 12:48:40 | [124840-realism-to-main-one-tree-after-shadow-trees-evening.jpg](124840-realism-to-main-one-tree-after-shadow-trees-evening.jpg) |
| 12:48:50 | [124850-realism-to-main-one-tree-before-forest-medium-noon.jpg](124850-realism-to-main-one-tree-before-forest-medium-noon.jpg) |
| 12:49:11 | [124911-realism-to-main-one-tree-after-bike-light-night.jpg](124911-realism-to-main-one-tree-after-bike-light-night.jpg) |
| 12:49:35 | [124935-realism-to-main-one-tree-after-forest-medium-noon.jpg](124935-realism-to-main-one-tree-after-forest-medium-noon.jpg) |
| 12:50:05 | [125005-realism-to-main-one-tree-after-shadow-trees-gauss-evening.jpg](125005-realism-to-main-one-tree-after-shadow-trees-gauss-evening.jpg) |
| 12:50:08 | [125008-realism-to-main-one-tree-joined-forest-medium-noon.jpg](125008-realism-to-main-one-tree-joined-forest-medium-noon.jpg) |
| 12:50:08 | [125008-realism-to-main-one-tree-joined-forest-noon.jpg](125008-realism-to-main-one-tree-joined-forest-noon.jpg) |
| 12:50:08 | [125008-realism-to-main-one-tree-joined-shadow-trees-evening.jpg](125008-realism-to-main-one-tree-joined-shadow-trees-evening.jpg) |
| 12:50:09 | [125009-realism-to-main-one-tree-joined-bike-light-night.jpg](125009-realism-to-main-one-tree-joined-bike-light-night.jpg) |
| 12:50:09 | [125009-realism-to-main-one-tree-joined-shadow-filter-auto-gaussian.jpg](125009-realism-to-main-one-tree-joined-shadow-filter-auto-gaussian.jpg) |
| 12:50:19 | [125019-realism-to-main-one-tree-after-ride-town-after.mp4](125019-realism-to-main-one-tree-after-ride-town-after.mp4) |
| 13:02:52 | [130252-realism-to-main-one-tree-after-phone-blackforest.jpg](130252-realism-to-main-one-tree-after-phone-blackforest.jpg) |
| 13:02:52 | [130252-realism-to-main-one-tree-after-phone-liechtenstein.jpg](130252-realism-to-main-one-tree-after-phone-liechtenstein.jpg) |
| 13:02:52 | [130252-realism-to-main-one-tree-before-phone-blackforest.jpg](130252-realism-to-main-one-tree-before-phone-blackforest.jpg) |
| 13:02:52 | [130252-realism-to-main-one-tree-before-phone-liechtenstein.jpg](130252-realism-to-main-one-tree-before-phone-liechtenstein.jpg) |
| 13:02:52 | [130252-realism-to-main-one-tree-joined-phone-blackforest.jpg](130252-realism-to-main-one-tree-joined-phone-blackforest.jpg) |
| 13:02:52 | [130252-realism-to-main-one-tree-joined-phone-liechtenstein.jpg](130252-realism-to-main-one-tree-joined-phone-liechtenstein.jpg) |
| 15:30:48 | [153048-start-room-10-puerto-free-first-ride-picture-before.jpg](153048-start-room-10-puerto-free-first-ride-picture-before.jpg) |
| 15:30:54 | [153054-start-room-10-press-to-ride-before.mp4](153054-start-room-10-press-to-ride-before.mp4) |
| 15:30:56 | [153056-start-room-10-puerto-free-first-ride-picture-after.jpg](153056-start-room-10-puerto-free-first-ride-picture-after.jpg) |
| 15:31:05 | [153105-start-room-10-press-to-ride-after.mp4](153105-start-room-10-press-to-ride-after.mp4) |
| 15:31:05 | [153105-start-room-10-waiting-before.jpg](153105-start-room-10-waiting-before.jpg) |
| 15:31:06 | [153106-start-room-10-puerto-free-first-ride-picture-before-after.jpg](153106-start-room-10-puerto-free-first-ride-picture-before-after.jpg) |
| 15:31:06 | [153106-start-room-10-waiting-after.jpg](153106-start-room-10-waiting-after.jpg) |
| 19:09:19 | [190919-pr11-mac-web-dev.png](190919-pr11-mac-web-dev.png) |
| 19:09:19 | [190919-pr11-mac-web-ride.png](190919-pr11-mac-web-ride.png) |
| 19:46:25 | [194625-start-room-10-vaduz-first-ride-picture-before.jpg](194625-start-room-10-vaduz-first-ride-picture-before.jpg) |
| 19:46:26 | [194626-start-room-10-vaduz-first-ride-picture-after.jpg](194626-start-room-10-vaduz-first-ride-picture-after.jpg) |
| 19:46:26 | [194626-start-room-10-vaduz-waiting-after.jpg](194626-start-room-10-vaduz-waiting-after.jpg) |
| 19:46:26 | [194626-start-room-10-vaduz-waiting-before.jpg](194626-start-room-10-vaduz-waiting-before.jpg) |
| 19:46:27 | [194627-start-room-10-free-ride-vaduz-press-to-ride-after.mp4](194627-start-room-10-free-ride-vaduz-press-to-ride-after.mp4) |
| 19:46:27 | [194627-start-room-10-free-ride-vaduz-press-to-ride-before.mp4](194627-start-room-10-free-ride-vaduz-press-to-ride-before.mp4) |
| 19:46:27 | [194627-start-room-10-vaduz-first-ride-picture-before-after.jpg](194627-start-room-10-vaduz-first-ride-picture-before-after.jpg) |
| 19:46:27 | [194627-start-room-10-vaduz-later-in-the-ride-after.jpg](194627-start-room-10-vaduz-later-in-the-ride-after.jpg) |
| 19:46:27 | [194627-start-room-10-vaduz-later-in-the-ride-before-after.jpg](194627-start-room-10-vaduz-later-in-the-ride-before-after.jpg) |
| 19:46:27 | [194627-start-room-10-vaduz-later-in-the-ride-before.jpg](194627-start-room-10-vaduz-later-in-the-ride-before.jpg) |
| 20:52:55 | [205255-ride-link-place-before-webkit-vaduz-place-only.png](205255-ride-link-place-before-webkit-vaduz-place-only.png) |
| 20:53:36 | [205336-ride-link-place-before-webkit-vaduz-place-free.png](205336-ride-link-place-before-webkit-vaduz-place-free.png) |
| 20:54:15 | [205415-ride-link-place-before-webkit-vaduz-place-route.png](205415-ride-link-place-before-webkit-vaduz-place-route.png) |
| 20:54:30 | [205430-ride-link-place-before-webkit-map-alone.png](205430-ride-link-place-before-webkit-map-alone.png) |
| 20:54:43 | [205443-ride-link-place-before-chromium-vaduz-place-only.png](205443-ride-link-place-before-chromium-vaduz-place-only.png) |
| 21:13:05 | [211305-workshop-simple-jersey-wide.jpg](211305-workshop-simple-jersey-wide.jpg) |
| 21:13:31 | [211331-workshop-simple-jersey-phone.jpg](211331-workshop-simple-jersey-phone.jpg) |
| 21:13:58 | [211358-workshop-simple-hair-phone.jpg](211358-workshop-simple-hair-phone.jpg) |
| 21:17:49 | [211749-workshop-simple-jersey-wide.jpg](211749-workshop-simple-jersey-wide.jpg) |
| 21:17:58 | [211758-ride-link-place-after-webkit-vaduz-place-only.png](211758-ride-link-place-after-webkit-vaduz-place-only.png) |
| 21:18:20 | [211820-ride-link-place-after-webkit-vaduz-place-free.png](211820-ride-link-place-after-webkit-vaduz-place-free.png) |
| 21:18:23 | [211823-workshop-simple-jersey-wide-try.jpg](211823-workshop-simple-jersey-wide-try.jpg) |
| 21:18:41 | [211841-ride-link-place-after-webkit-vaduz-place-route.png](211841-ride-link-place-after-webkit-vaduz-place-route.png) |
| 21:18:56 | [211856-workshop-simple-jersey-wide-try-scrolled.jpg](211856-workshop-simple-jersey-wide-try-scrolled.jpg) |
| 21:19:03 | [211903-ride-link-place-after-webkit-map-alone.png](211903-ride-link-place-after-webkit-map-alone.png) |
| 21:19:30 | [211930-workshop-simple-jersey-wide-more.jpg](211930-workshop-simple-jersey-wide-more.jpg) |
| 21:19:38 | [211938-ride-link-place-after-chromium-vaduz-place-only.png](211938-ride-link-place-after-chromium-vaduz-place-only.png) |
| 21:20:03 | [212003-workshop-simple-jersey-phone.jpg](212003-workshop-simple-jersey-phone.jpg) |
| 21:20:37 | [212037-workshop-simple-jersey-phone-scrolled.jpg](212037-workshop-simple-jersey-phone-scrolled.jpg) |
| 21:21:10 | [212110-workshop-simple-jersey-phone-try.jpg](212110-workshop-simple-jersey-phone-try.jpg) |
| 21:21:43 | [212143-workshop-simple-jersey-phone-browser.jpg](212143-workshop-simple-jersey-phone-browser.jpg) |
| 21:22:17 | [212217-workshop-simple-hair-wide.jpg](212217-workshop-simple-hair-wide.jpg) |
| 21:22:50 | [212250-workshop-simple-hair-wide-more.jpg](212250-workshop-simple-hair-wide-more.jpg) |
| 21:23:24 | [212324-workshop-simple-hair-phone.jpg](212324-workshop-simple-hair-phone.jpg) |
| 21:23:57 | [212357-workshop-simple-hair-phone-more.jpg](212357-workshop-simple-hair-phone-more.jpg) |
| 21:24:30 | [212430-workshop-simple-hair-phone-sheet.jpg](212430-workshop-simple-hair-phone-sheet.jpg) |
| 21:25:04 | [212504-workshop-simple-hair-phone-browser.jpg](212504-workshop-simple-hair-phone-browser.jpg) |
| 21:27:07 | [212707-ride-link-place-compare-webkit-vaduz-place-only.png](212707-ride-link-place-compare-webkit-vaduz-place-only.png) |
| 21:28:33 | [212833-workshop-simple-jersey-wide.jpg](212833-workshop-simple-jersey-wide.jpg) |
| 21:29:06 | [212906-workshop-simple-jersey-wide-try.jpg](212906-workshop-simple-jersey-wide-try.jpg) |
| 21:29:39 | [212939-workshop-simple-jersey-wide-try-scrolled.jpg](212939-workshop-simple-jersey-wide-try-scrolled.jpg) |
| 21:30:13 | [213013-workshop-simple-jersey-wide-more.jpg](213013-workshop-simple-jersey-wide-more.jpg) |
| 21:30:46 | [213046-workshop-simple-jersey-phone.jpg](213046-workshop-simple-jersey-phone.jpg) |
| 21:31:20 | [213120-workshop-simple-jersey-phone-scrolled.jpg](213120-workshop-simple-jersey-phone-scrolled.jpg) |
| 21:31:53 | [213153-workshop-simple-jersey-phone-try.jpg](213153-workshop-simple-jersey-phone-try.jpg) |
| 21:32:26 | [213226-workshop-simple-jersey-phone-browser.jpg](213226-workshop-simple-jersey-phone-browser.jpg) |
| 21:33:00 | [213300-workshop-simple-hair-wide.jpg](213300-workshop-simple-hair-wide.jpg) |
| 21:33:33 | [213333-workshop-simple-hair-wide-more.jpg](213333-workshop-simple-hair-wide-more.jpg) |
| 21:34:06 | [213406-workshop-simple-hair-phone.jpg](213406-workshop-simple-hair-phone.jpg) |
| 21:34:40 | [213440-workshop-simple-hair-phone-more.jpg](213440-workshop-simple-hair-phone-more.jpg) |
| 21:35:13 | [213513-workshop-simple-hair-phone-sheet.jpg](213513-workshop-simple-hair-phone-sheet.jpg) |
| 21:35:46 | [213546-workshop-simple-hair-phone-browser.jpg](213546-workshop-simple-hair-phone-browser.jpg) |
| 21:41:39 | [214139-ride-link-place-review-webkit-phone-place-only.png](214139-ride-link-place-review-webkit-phone-place-only.png) |
| 21:42:00 | [214200-ride-link-place-review-webkit-far-place-only.png](214200-ride-link-place-review-webkit-far-place-only.png) |
| 21:42:34 | [214234-ride-link-place-review-webkit-andorra-place-only.png](214234-ride-link-place-review-webkit-andorra-place-only.png) |
| 21:42:50 | [214250-ride-link-place-review-webkit-at-vaduz.png](214250-ride-link-place-review-webkit-at-vaduz.png) |
| 21:43:51 | [214351-ride-link-place-review-webkit-at-andorra.png](214351-ride-link-place-review-webkit-at-andorra.png) |
| 21:44:36 | [214436-ride-link-place-review-webkit-map-free.png](214436-ride-link-place-review-webkit-map-free.png) |
| 21:45:58 | [214558-ride-link-place-review-chromium-phone-place-only.png](214558-ride-link-place-review-chromium-phone-place-only.png) |
| 21:46:43 | [214643-ride-link-place-review-chromium-at-vaduz.png](214643-ride-link-place-review-chromium-at-vaduz.png) |
| 23:03:36 | [230336-ride-link-place-fixed-webkit-andorra-address-at-vaduz.png](230336-ride-link-place-fixed-webkit-andorra-address-at-vaduz.png) |
| 23:03:36 | [230336-ride-link-place-fixed-webkit-at-other-region.png](230336-ride-link-place-fixed-webkit-at-other-region.png) |
| 23:03:36 | [230336-ride-link-place-fixed-webkit-place-only.png](230336-ride-link-place-fixed-webkit-place-only.png) |
| 23:03:37 | [230337-ride-link-place-fixed-chromium-at-other-region.png](230337-ride-link-place-fixed-chromium-at-other-region.png) |
| 23:03:37 | [230337-ride-link-place-fixed-chromium-place-only.png](230337-ride-link-place-fixed-chromium-place-only.png) |
| 23:10:06 | [231006-workshop-simple-jersey-wide.jpg](231006-workshop-simple-jersey-wide.jpg) |
| 23:10:39 | [231039-workshop-simple-jersey-wide-try.jpg](231039-workshop-simple-jersey-wide-try.jpg) |
| 23:11:12 | [231112-workshop-simple-jersey-wide-try-scrolled.jpg](231112-workshop-simple-jersey-wide-try-scrolled.jpg) |
| 23:11:46 | [231146-workshop-simple-jersey-wide-more.jpg](231146-workshop-simple-jersey-wide-more.jpg) |
| 23:12:19 | [231219-workshop-simple-jersey-phone.jpg](231219-workshop-simple-jersey-phone.jpg) |
| 23:12:52 | [231252-workshop-simple-jersey-phone-scrolled.jpg](231252-workshop-simple-jersey-phone-scrolled.jpg) |
| 23:13:25 | [231325-workshop-simple-jersey-phone-try.jpg](231325-workshop-simple-jersey-phone-try.jpg) |
| 23:13:59 | [231359-workshop-simple-jersey-phone-browser.jpg](231359-workshop-simple-jersey-phone-browser.jpg) |
| 23:14:32 | [231432-workshop-simple-jersey-phone-browser-end.jpg](231432-workshop-simple-jersey-phone-browser-end.jpg) |
| 23:15:05 | [231505-workshop-simple-hair-wide.jpg](231505-workshop-simple-hair-wide.jpg) |
| 23:15:39 | [231539-workshop-simple-hair-wide-more.jpg](231539-workshop-simple-hair-wide-more.jpg) |
| 23:16:12 | [231612-workshop-simple-hair-phone.jpg](231612-workshop-simple-hair-phone.jpg) |
| 23:16:45 | [231645-workshop-simple-hair-phone-more.jpg](231645-workshop-simple-hair-phone-more.jpg) |
| 23:17:19 | [231719-workshop-simple-hair-phone-sheet.jpg](231719-workshop-simple-hair-phone-sheet.jpg) |
| 23:17:52 | [231752-workshop-simple-hair-phone-browser.jpg](231752-workshop-simple-hair-phone-browser.jpg) |
| 23:50:53 | [235053-workshop-simple-jersey-wide.jpg](235053-workshop-simple-jersey-wide.jpg) |
| 23:51:26 | [235126-workshop-simple-jersey-wide-try.jpg](235126-workshop-simple-jersey-wide-try.jpg) |
| 23:52:00 | [235200-workshop-simple-jersey-wide-try-scrolled.jpg](235200-workshop-simple-jersey-wide-try-scrolled.jpg) |
| 23:52:33 | [235233-workshop-simple-jersey-wide-more.jpg](235233-workshop-simple-jersey-wide-more.jpg) |
| 23:53:06 | [235306-workshop-simple-jersey-phone.jpg](235306-workshop-simple-jersey-phone.jpg) |
| 23:53:40 | [235340-workshop-simple-jersey-phone-scrolled.jpg](235340-workshop-simple-jersey-phone-scrolled.jpg) |
| 23:54:13 | [235413-workshop-simple-jersey-phone-try.jpg](235413-workshop-simple-jersey-phone-try.jpg) |
| 23:54:46 | [235446-workshop-simple-jersey-phone-browser.jpg](235446-workshop-simple-jersey-phone-browser.jpg) |
| 23:55:20 | [235520-workshop-simple-jersey-phone-browser-end.jpg](235520-workshop-simple-jersey-phone-browser-end.jpg) |
| 23:55:53 | [235553-workshop-simple-hair-wide.jpg](235553-workshop-simple-hair-wide.jpg) |
| 23:56:26 | [235626-workshop-simple-hair-wide-more.jpg](235626-workshop-simple-hair-wide-more.jpg) |
| 23:57:00 | [235700-workshop-simple-hair-phone.jpg](235700-workshop-simple-hair-phone.jpg) |
| 23:57:33 | [235733-workshop-simple-hair-phone-more.jpg](235733-workshop-simple-hair-phone-more.jpg) |
| 23:58:06 | [235806-workshop-simple-hair-phone-sheet.jpg](235806-workshop-simple-hair-phone-sheet.jpg) |
| 23:58:40 | [235840-workshop-simple-hair-phone-browser.jpg](235840-workshop-simple-hair-phone-browser.jpg) |
