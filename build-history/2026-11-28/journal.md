# OCW build diary – day 18, 2026-11-28

130 commits (34 merges), +56249 / −5447 lines, 2770 images, 64 videos, 1 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:36 | `ad7eb104` | Loading a world in the browser no longer holds the whole base at once: batched base decode, no TRFC, no copy of one-chunk ranges, course tiles from the graph, lean side-path index and graph fingerprint; world load stages in the page log; death notes per device (10G; 6.99) |
| 00:36 | `5b6101bf` | World load memory: version 7.00 (main took 6.99 meanwhile; 10G) |
| 00:37 | `e5ad979d` (merge) | Merge the iPhone world-load fix: the base decoded in batches, no TRFC in the browser, course tiles without a road network, a lean side-path index, world-load stages in the page log (10G; 7.00) |
| 01:01 | `2a8ec8ff` | remote.sh: the first sync of a checkout deletes the files of an older tree in its source directories, so a seeded checkout no longer keeps a stale apps/desktop/src/workshop/ that breaks the build (11.2 Stale files; 7.00) |
| 01:23 | `516cf8e2` (merge) | Merge remote.sh's first-sync sweep: a new checkout's first sync deletes stale source files left from an older tree (11.2 Stale files; 7.01) |
| 01:24 | `721acd2f` | test_web_scripts: the fake preview site gets a stand-in livekit-client.umd.js (the XR cases failed on the voice SDK check) |
| 04:04 | `44e3474e` | Traffic T11: open traffic counts become each road's flow factor in TRFC (world-builder traffic-counts; spec 18E T11, 18K, 7.02) |
| 04:12 | `df24614e` (merge) | Merge traffic T11: world-builder traffic-counts – open counting stations matched to edges, per-edge flow factors in TRFC, the sources credited (18K; 7.02) |
| 04:14 | `9d075127` | Live road events for Tenerife: the DGT's closures, roadworks and reported jams in the simulated traffic (Traffic T13; 14 Phase 18, 18D, 18E T13, 18K; Q5; 7.02) |
| 04:22 | `83099a6e` | live-road scenes: the TF-5 pictures from above with the orbit camera, as rendered (18E T13) |
| 05:05 | `d08bd99e` (merge) | Merge traffic T13: live road events for Tenerife from DGT DATEX II – closures, roadworks and reported jams in the simulated traffic, Live traffic data on Tenerife (18L; 7.03); the T9 version references corrected to 6.96 |
| 05:18 | `cff2a207` | The first world tiles take a quarter of the GPU memory on iPhones: near tiles within reach and the route corridor, packed vertex formats (10G The first tiles' GPU memory; 7.02) |
| 05:27 | `527df1fc` | CLAUDE.md: the unicorn and another subject never in one line of sight in pictures (user rule, 2026-11-28) |
| 06:24 | `8de40937` | More detailed aircraft from the user's apron photos, a second narrow-body and a medium transport helicopter (spec 18G, 18C; v7.04) |
| 06:37 | `aeb50f01` | Fixed: the neck no longer comes off the jersey – a ball joint at the neck (4N Fixed; 7.04) |
| 07:13 | `dfdc7e21` | Spec 7.04: Phase 11 Q16 decided (a) – the PC VR monitor mirrors the left eye by default |
| 07:13 | `536681e8` | Spec 7.05: Phase 11 Q17 decided (a) – PC VR on Weela keeps the v4.71 defaults |
| 07:15 | `10ea2dc9` | Spec 7.06: Phase 18 Q13 decided (c) – live aircraft mixed with the simulated quiet kinds |
| 07:21 | `3a984fa5` (merge) | Merge aircraft detail: detailed airliner, split-winglet variant, medium transport helicopter (7.07) |
| 07:27 | `0fb33818` | ocw.toml and secrets.toml carry every known key as a commented-out example; a test fails for a key without one (spec 3.2.4, v7.04) |
| 07:37 | `9410348a` (merge) | Merge origin/neck-fix into the faces branch (the neck's ball joint before the face work; its version row as 7.08 until renumbered) |
| 07:45 | `796b5f84` | Spec 7.08: marge's kiosk on again, riding Andorra locally (11.3 Q2, dashboard) |
| 07:47 | `9590e8f3` | Stale build data on the build machines is removed automatically: one rule set for every checkout class, run daily by the janitor and by hand with remote-gc.sh (11.2; 7.04) |
| 07:51 | `4ab5c4ab` (merge) | Merge config examples: commented examples in ocw.toml / secrets.toml, the rule and its tests, the ANT+ key how-to (7.09) |
| 07:55 | `bf5ac74e` | Cleanup rule tests see only their own temp directory (OCW_GC_TMP): on marge the real /tmp's browser profiles got into the scratch inventory |
| 07:57 | `b42674d6` | A phone's base never holds a big per-tile section whole: land use in 4 MB slices indexed as it comes, seasonal tints and water lines cut to the course as they come (10G; 7.02) |
| 08:01 | `cf1eedf4` | The "newk it" bike: the user's own road bike and design as a named bike in the garage, its livery a free paint for the road frames (spec 14 Phase 15, 15Q; Phase 4, 4B; v7.04) |
| 08:02 | `cb61f769` (merge) | Merge iPhone memory: near-tile reach, packed vertex formats, big base sections streamed (7.10) |
| 08:24 | `0156d4e5` (merge) | Merge cleanup rules: one rule set for remote-gc and the janitor, every checkout class, daily routine pass (7.11) |
| 08:49 | `4a11f04e` | Airliner gear by flight phase, realistic cockpit windows, real rotor speeds with blur discs (spec 18C, 18G; v7.08) |
| 09:06 | `e6ab6a84` | Client live-air test: the airliner on a short final near Tenerife North (the gear rule is by aerodrome now, v7.08) |
| 09:08 | `a9ea2d72` | newk it bike: rustfmt; the unicorn close-up camera as rendered (spec 15Q) |
| 09:59 | `c1ec03f2` | Spec: marge's kiosk rides Liechtenstein on the Fly server again (user, 2026-11-28) |
| 10:01 | `2bf3ecf8` | Tunnels in the terrain: measure, shape and check every tunnel; galleries and open stretches; the new tube look (work in progress) |
| 10:01 | `baef1506` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a5d8a6e96d1785f46 |
| 10:02 | `56d32911` | Touch controls reworked: a menu button, a hide button with live touch areas, faster / slower by the top / bottom of the screen instead of + / - buttons, no stop button (spec 3.2.3 The on-screen controls) |
| 10:03 | `4827660b` (merge) | Merge origin/main into the touch controls branch (the touch controls' row renumbered 7.13) |
| 10:16 | `c2ad4bd5` | newk it bike: the workshop tests count the new frameset, the livery paint row and the numbered name (spec 15Q) |
| 10:21 | `c09a0af7` | The neck from riders' side views, in one skin; the fingers curl round the hoods (4N Fixed; 7.04) |
| 10:43 | `85a3a4c8` | Tunnels: boxes under streets, underpasses and cuttings where no mound fits, galleries first, legacy mode for before pictures, scenes (work in progress) |
| 10:50 | `33850a11` | newk it bike: the wallet test grants hearts for both aero framesets (spec 15Q) |
| 11:06 | `23561a05` (merge) | Merge aircraft follow-up: gear stowed in flight, six-pane cockpit glazing, real rotor speeds with blur discs (7.13) |
| 11:15 | `cac7c984` | Spec 7.13: tunnels measured per world, the check passes in all six packages |
| 11:29 | `d7a49cb5` | The newk.it kit: a designed rider kit after the user's own jersey and bib-shorts design, with each rider's own name on it (spec 14 Phase 8, 8E; 7.04) |
| 11:56 | `31d0e557` | Tunnel scenes on the Andorra routes (before / after the same camera), softer shotcrete grain, kerb texture not smeared |
| 11:59 | `332613e8` | Tunnels: the lamps light the rider (a point light over the rider inside) |
| 11:59 | `d0f899c9` | Spec 7.13: the tunnel light on the rider |
| 12:02 | `a97f8526` | Rule: no tree or plant on a road surface in any world – the build fails if one does (7.14) |
| 12:07 | `1e272462` | Live and simulated aircraft in one sky: with Aircraft: live the feed's aircraft fly with the simulated gliders, balloons and circuits, and with simulated small planes and helicopters where the feed shows none within 30 km (spec 7.14; 14 Phase 18 Q13 (c)) |
| 12:30 | `9e72842f` | Fly server: 10 server bots at different strengths and the Echo rider (7.14) |
| 12:35 | `7c2756e5` | Terrain shadows: the mountains shade the valleys at every distance (spec 4.5, 7.09) |
| 12:35 | `a44804ed` | Riders' faces read as real up close: sculpted skin, eyes with iris in the rider's eye colour, lips coloured from the skin, beards and stubble that thin into the skin (4N Faces; 7.09) |
| 12:36 | `8f606f61` (merge) | Merge origin/main into terrain shadows (spec 7.15) |
| 12:36 | `8ddf672f` (merge) | Merge origin/neck-fix (the neck as its own joint, hands on the hoods) into the faces branch; models re-exported after the merges |
| 12:36 | `2aba03fb` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a5d8a6e96d1785f46 |
| 12:36 | `c0c36ab6` (merge) | Merge origin/main into the faces branch (faces as 7.16, the neck as 7.15 until renumbered) |
| 12:38 | `018fdde1` | Two flaky tests wait for exactly what they assert (v7.14, spec 11.4) |
| 12:38 | `99266e00` | Fly server with 10 bots deployed: memory, tick and the bots' speeds measured (7.14) |
| 12:39 | `cb9f0efe` | Terrain shadows: the cascades' shadows fade out over their last 20 % (spec 4.5) |
| 12:52 | `7128a183` | Spec 7.14: the pilot package's count (39 placeholder trees on roads before, 0 now; no rebuild needed) |
| 13:00 | `754c7ab4` | Hands on the hoods: the middle and outer joints bend on after the base joint follows the hood (hand::HOODS_CURL), the little finger most; hand-hoods files re-exported (4N Fixed; 7.04) |
| 13:04 | `d689a2a6` | A folding bike as the fifth bike type, after the user's photo (spec 2.5.1, v7.04) |
| 13:11 | `8125e837` | Faces: rider-body.glb and the beard and moustache files re-exported from the merged generator (the neck's joint and the sculpted face); the bikes left for the merge |
| 13:13 | `ac06d938` | Tunnels: open stretches in the light asphalt of the roads, surface spans for the no-plant rule, outside before / after scenes, world-builder help for tunnels / smooth-terrain |
| 13:23 | `c69e4055` (merge) | Merge the "newk it" bike: the user's aero road bike and livery, glitter flake material (7.15) |
| 13:23 | `d33b1170` (merge) | Merge test fixes: the world-switch and teleport tests wait for exactly what they assert (7.16) |
| 13:47 | `dfae610f` | Tunnels: clippy (lamp neighbours by slice, contains) |
| 13:49 | `57d3c6e2` | Faces: the triangle counts after the merge with the neck fix (near file 4,794) |
| 13:56 | `702fcb0e` | Tunnels report: the road's height at the worst point (cameras for the outside pictures) |
| 14:05 | `5adabb4e` | Faces: cargo fmt |
| 14:16 | `1b3f94f6` | Fix wild mode steering downhill: the rider goes where they lean (spec 7.09, 5.2.1) |
| 14:32 | `7996d5d2` | Faces: the profile key eyes gets its commented example (3.2.4 Commented examples) |
| 14:47 | `0df662a4` | Tunnels: short shallow bores are open underpasses (no portal hoods alone in a meadow); the sunlit road without vault joints; outside scenes with cameras from the report |
| 15:05 | `a55dd228` | Tunnels: fmt |
| 15:16 | `08d0582f` | Road surface without holes: mitred and round outer corners, fans between strips meeting at an angle, inner folds joined into a pivot, shaped strips keep their corner rows; hole detector and tests (7.17) |
| 15:21 | `4676b593` | Faces: the glint gets white vertex colours so the face node survives the Blender round trip (Blender colours every part of a mesh with a colour attribute); rider-body.glb re-exported |
| 15:22 | `521be8e1` | Tunnels: the open road as light as the package's roads in the sun (0.5 was still darker) |
| 15:26 | `abf9b861` | Spec 7.15: the tunnel sections per world after the rebuild |
| 15:26 | `39d3683f` | Faces: the Blender round trip finding and the eyes example in the spec |
| 15:27 | `91df5dbe` (merge) | Merge origin/neck-fix again (the fingers' joints on the hoods) |
| 15:27 | `0f512513` (merge) | Merge origin/main again (the newk it bike's flake material as gear kind 11, the hair as 12; faces as 7.18, the neck as 7.17 until renumbered) |
| 15:28 | `ae17a564` | Merge fix: one Plastic arm in kind_of |
| 15:57 | `2ea7a589` (merge) | Merge the folding bike: a fifth bike type after the user's photo, a starter bike in every garage (7.17) |
| 15:59 | `3bd2ab2f` (merge) | Merge wild mode steering: the rider goes where they lean downhill too, max lean 40° (7.18) |
| 16:00 | `68cf9d47` (merge) | Merge terrain shadows: the height field shades far terrain and iOS, the cascades fade out at their end (7.19) |
| 16:00 | `79a773dc` (merge) | Merge no plant on any road: shared road_clear, world-builder plants-check in check/verify/publish (7.20) |
| 16:16 | `a8eb658e` | Faces v2: a nose that reads from the front, beard edges without steps, the long beard in front of the chin, a rounder chin |
| 16:17 | `a14b1def` | Tunnels: open and gallery stretches drawn as the package's road strips (same meshes and materials, seamless), light gallery concrete with soot at the edges, decks under roads crossing a cutting, the blending camera kept out of the hill |
| 16:17 | `9bd25ab2` | Spec: tunnel open stretches as road strips, gallery concrete, decks, camera envelope (version row follows with the main merge) |
| 16:34 | `1dc7c0a0` | README: the browser link's public server is the Fly.io server – name it and link its status page |
| 16:45 | `c893e30f` | Faces v2: rider-body.glb and the beard and moustache files re-exported on leela; the spec's v2 notes and budgets |
| 16:51 | `69cf827b` | The newk.it kit: the chest wordmark reads in full from the front and the socks get their pink band (spec 14 Phase 8, 8E; 7.04) |
| 16:54 | `7b638dbf` | Tunnels: lit faces wound along their normals (the dark gallery roofs, decks and portals), the blending camera keeps a clear view of the rider past the portal mound |
| 16:56 | `fb007d27` | Industrial chimneys in the world packages, and a lens for photo-match scenes (camera.fov, camera.aim) (spec 8.15) |
| 17:05 | `a0064106` | Faces v2: the chin's fillet 20 mm |
| 17:19 | `105bf3d4` | Touch controls: the menu fits a phone in portrait (scaled to the width), the two buttons keep their place under the open menu, the page keeps its banner off the zone marks; tests green in WebKit and Chromium (spec 3.2.3) |
| 17:19 | `f26dda96` (merge) | Merge origin/main into the touch controls branch (the touch controls' row renumbered 7.18) |
| 17:19 | `29f371be` | Faces v2: rider-body.glb, beards and moustaches re-exported on leela (the chin's fillet) |
| 17:31 | `1858a406` | Tunnels: the mound in front of a portal cut out of the tube's profile where the camera follows the rider in |
| 17:31 | `5bc38bc5` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a5d8a6e96d1785f46 |
| 17:38 | `51de83bd` (merge) | Merge origin/main (README: the Fly.io public server) into the trio merge |
| 17:55 | `10d9f9f4` (merge) | Merge touch controls: menu button, hide toggle, faster/slower screen zones, phone menu layout, keyboard bar (7.21) |
| 17:59 | `8451b142` | Tunnels: wing walls along the cut in front of a portal (no slope seen through the cut) |
| 18:04 | `2159aade` | Faces v3: the jaw's underside slopes into the throat; the helmets' straps follow the skin and the buckle lies under the chin (user's decision 2026-11-28) |
| 18:04 | `1c74b9bf` | Faces v3: scenes of each helmet from the side |
| 18:08 | `2c656420` | Faces v3: rider-body.glb, the four helmets, the beards and the horseshoe moustache re-exported on leela (the sloped jaw, the refitted straps) |
| 18:19 | `f89847b9` | A compact voice status panel in the HUD, top right under the printed lines: the call, my microphone, I hear, who speaks (spec 7.1.13; 7.21) |
| 18:26 | `7e2133c3` | Road holes: clippy (fan corners as a pair, as_chunks), the CI sample on Andorra and Liechtenstein with town-sized limits (7.17) |
| 18:35 | `d8512ee6` | No plant on a tunnel's open road: road_clear counts the open and gallery stretches as road surface (7.22) |
| 18:37 | `b118dac4` | Faces v3: the face ends near the head's joint (a deeper throat stood out of the neck while riding), straps at their distance along the skin's normal, the buckle as close as its corners allow, the softer jaw deeper |
| 18:37 | `8fc44989` | Faces v3: rider-body.glb, the four helmets and the beards re-exported on leela |
| 18:58 | `86ef76f6` | Hands round the bar: an oblique power grip turned towards the forearm keeps the wrists straight in the drops and on the TT bars; glove cuffs hug the forearm; hoods fingers curl further (4N Fixed; 7.04) |
| 19:08 | `996df24f` | Hair rebuilt: every style one scalp-fitted shell whose density thins into the skin, shaped volume, strands along the style's flow, pressed under every helmet (4N Hair) |
| 19:08 | `09188e36` (merge) | Merge remote-tracking branch 'origin/worktree-agent-ae8839b536e6a2b9f' into hair-realistic |
| 19:19 | `e80013b9` (merge) | Merge origin/neck-fix again (hands round the bar, glove cuffs); rider-body.glb re-exported from the merged generator next |
| 19:19 | `f0c0a687` | Merge fix: the spec's conflict in 4N resolved (the neck fix's bullet from neck-fix, the faces from this branch) |
| 19:20 | `5ab7e9c7` | Faces v3: rider-body.glb re-exported on leela from the generator merged with neck-fix |
| 19:36 | `4e6693c0` | Riders' haircuts rebuilt to look real – spec 4N Hair, version 7.21, Q34 decided (b), Q36 open; rider budget 9,000 with the fps check; clippy |
| 19:42 | `8ce99861` | Faces v3: two grid columns fewer on each side, the top forehead row and two segments of the irises dropped, so the heaviest look (with neck-fix's glove cuffs) stays at 7,970 of 8,000; beard budget back to 600 |
| 19:43 | `9a8f5d3d` | Faces v3: rider-body.glb, helmets, beards and moustaches re-exported on leela (the coarser grid); spec budgets |
| 20:15 | `d5e6dc1d` (merge) | Merge tunnels: bored / gallery / open / box sections, shaped into the terrain, checked at build time (7.22) |
| 20:38 | `f50fd2fc` | Voice-HUD browser test: the panel stays clear of the touch menu / hide buttons and chevrons; on phones the buttons show |
| 20:45 | `53ba89c0` (merge) | Merge the compact voice status panel: HUD top right, Devices panel collapse, VR bike-computer line (7.23) |
| 20:45 | `8e107eb9` (merge) | Merge road holes fixed in the road mesher: mitred / round outer corners, junction caps, the hole detector and its tests (7.24) |
| 22:04 | `e87168a2` | Spec: 2.5.1 Q1 decided (a) – the folding bike rides like a road bike, inside the caps |
| 22:25 | `d4a08cf1` | windows-move-toolchain: don't stop when sccache isn't running |
| 22:44 | `129019a9` | Spec 7.26: the six rebuilt worlds published – v0.2.7 world zips, web-preview-worlds, Fly server and kiosk on Liechtenstein 14 |
| 22:59 | `34090d86` | Spec 7.27: tunnel lamps hang on the ceiling over the road's centre, or one row over each lane |
| 23:52 | `14501c4c` (merge) | Merge branch 'worktree-agent-a9619aaa1d682d342': Spec 7.27 tunnel lamps over the road's centre / lanes |
| 23:56 | `7559b3f9` | Riders ride on the driving side: the middle of the right lane on two-lane roads, a bit right of centre on smaller ones (spec 5.2.1 Riding line, v7.26) |

## Builds and build servers

540 build/test runs on the build machines, 175.2 h in total, 39 failed; 1440 server samples; cargo compiled 17654 crates in 9.0 h, 92.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 2 | 0.0 | 0.0 | 0 | 0.0 | 2 | 0% |
| Win11Builder | 18 | 5.6 | 0.1 | 17 | 1.8 | 15 | 100% |
| leela | 131 | 68.6 | 3.6 | 10038 | 46.3 | 4 | 100% |
| macos | 149 | 15.3 | 1.3 | 420 | 3.8 | 7 | 100% |
| marge | 240 | 85.7 | 4.0 | 7179 | 40.0 | 11 | 100% |

Failed runs:

- 00:01 marge: `cargo fmt --all && git status --short` (exit 128, log `build-log/000135-marge-563585.log`)
- 00:37 leela: `make check && make test-web-build && make test-smoke && echo ALL-CHECKS-OK` (exit 2, log `build-log/003735-leela-673560.log`)
- 00:55 marge: `scripts/test-remote.sh >/var/tmp/ocw-tr-$$.log 2>&1; rc=$?; grep -E "^FAIL|stale` (exit 1, log `build-log/005532-marge-752912.log`)
- 02:48 marge: `make web > test-output/phone-gpu-make-web.txt 2>&1 || { tail -40 test-output/pho` (exit 1, log `build-log/024851-marge-1019949.log`)
- 03:07 marge: `mkdir -p test-output/phone-gpu; make web > test-output/phone-gpu/make-web-after.` (exit 1, log `build-log/030708-marge-1070215.log`)
- 05:48 marge: `for g in "airliner-*" "helicopter-*" "plane-*" "glider-*"; do scripts/vehicle-sh` (exit 1, log `build-log/054844-marge-1368973.log`)
- 06:15 marge: `source ~/.cargo/env; df -h . | tail -1; free -g | sed -n 2p; make check > /tmp/o` (exit 1, log `build-log/061517-marge-1436754.log`)
- 07:01 leela: `make test-web-build > test-output/twb.txt 2>&1; echo "test-web-build: $?"; make ` (exit 1, log `build-log/070150-leela-1508151.log`)
- 07:01 Win11Builder: `cargo test -p ocw-desktop config 2>&1 | Select-String -Pattern "^test |test resu` (exit 101, log `build-log/070155-Win11Builder-1510166.log`)
- 07:33 macos: `make test-remote && python3 -m unittest discover -s tools/build-dashboard -p "te` (exit 2, log `build-log/073328-macos-1622381.log`)
- 07:02 Win11Builder: `cargo clippy -p ocw-assets -p ocw-render -p ocw-ui -p ocw-studio -p ocw-desktop ` (exit 101, log `build-log/070204-Win11Builder-1517093.log`)
- 07:36 Win11Builder: `cargo clean -p deranged 2>&1 | Out-Null; $env:SCCACHE_RECACHE="1"; cargo test -p` (exit 101, log `build-log/073622-Win11Builder-1653402.log`)
- 08:51 Win11Builder: `cargo fmt --all -- --check 2>&1 | Select-Object -Last 5; cargo clippy --workspac` (exit 101, log `build-log/085157-Win11Builder-1810465.log`)
- 09:31 Win11Builder: `cargo test -p ocw-assets --lib 2>&1 | Select-String -Pattern "bike:|panicked|FAI` (exit 101, log `build-log/093100-Win11Builder-1911762.log`)
- 09:33 Win11Builder: `cargo test -p ocw-assets --lib 2>&1 | Select-String -Pattern "bike:|panicked|FAI` (exit 101, log `build-log/093331-Win11Builder-1916629.log`)
- 09:53 Weela: `echo AFTER; cargo test -q -p ocw-sim --test wild_probe --test wild_steering -- -` (exit 1, log `build-log/095349-Weela-1954013.log`)
- 09:24 Win11Builder: `cargo test -p ocw-world 2>&1 | Select-String -Pattern "^(error|warning)|panicked` (exit 101, log `build-log/092449-Win11Builder-1900512.log`)
- 09:36 Win11Builder: `cargo test -p ocw-ui touch 2>&1 | Select-Object -Last 60; cargo test -p ocw-web ` (exit 101, log `build-log/093657-Win11Builder-1923915.log`)
- 10:01 Weela: `Get-PSDrive D | Select-Object Used,Free; cargo test -p ocw-ui touch 2>&1 | Selec` (exit 1, log `build-log/100133-Weela-1967983.log`)
- 09:32 Win11Builder: `cargo test -p ocw-render --lib voice 2>&1 | Select-Object -Last 60; cargo test -` (exit 101, log `build-log/093234-Win11Builder-1914781.log`)
- 09:50 Win11Builder: `echo AFTER; cargo test -q -p ocw-sim --test wild_probe --test wild_steering -- -` (exit 1, log `build-log/095032-Win11Builder-1948820.log`)
- 09:45 Win11Builder: `cargo test -p ocw-assets --lib 2>&1 | Select-String -Pattern "bike:|panicked|FAI` (exit 1, log `build-log/094528-Win11Builder-1937905.log`)
- 10:32 Win11Builder: `cargo test -j 2 -p ocw-ui 2>&1 | Select-String -Pattern "test result|FAILED|pani` (exit 255, log `build-log/103215-Win11Builder-2051297.log`)
- 10:33 Win11Builder: `cargo clippy -q -p ocw-world -p ocw-worldgen -p ocw-render -p world-builder --al` (exit 255, log `build-log/103303-Win11Builder-2052623.log`)
- 11:06 macos: `cargo fmt --all && cargo test --release -p ocw-render --test road_holes_shapes 2` (exit 1, log `build-log/110625-macos-2131968.log`)
- 12:15 macos: `. ~/.cargo/env; exe=$(cargo test -p ocw-desktop --bin ocw-desktop --no-run 2>&1 ` (exit 1, log `build-log/121557-macos-2299626.log`)
- 13:39 macos: `F=crates/ocw-assets/src/rider.rs; sed -i.bak "s/WRAP_OBLIQUE: f32 = 0.45/WRAP_OB` (exit 1, log `build-log/133954-macos-2471510.log`)
- 14:47 macos: `cargo fmt --all -- --check >/dev/null 2>&1; echo FMT_EXIT=$?; cargo clippy --wor` (exit 1, log `build-log/144731-macos-2626884.log`)
- 15:19 macos: `cargo run -q --release -p ocw-assets -- model export-all 2>&1 | grep -v "KiB)" |` (exit 1, log `build-log/151955-macos-2718831.log`)
- 15:20 macos: `cargo run -q --release -p ocw-assets -- model export-all >/dev/null 2>&1; echo e` (exit 1, log `build-log/152038-macos-2720215.log`)
- 16:35 marge: `bash scripts/build-rhine-local.sh` (exit 11, log `build-log/163511-marge-2876706.log`)
- 18:28 marge: `source ~/.cargo/env 2>/dev/null; cargo fmt --all -- --check && cargo test -q -p ` (exit 1, log `build-log/182832-marge-3135775.log`)
- 19:09 leela: `source ~/.cargo/env 2>/dev/null; cargo build --release -q -p ocw-desktop 2>&1 | ` (exit 1, log `build-log/190951-leela-3235890.log`)
- 18:57 marge: `make test-web-webkit WEB_WORLD_PKGS=$HOME/src/OCW-worktree-agent-ab061ea9ffe2ca2` (exit 2, log `build-log/185734-marge-3181796.log`)
- 22:22 Win11Builder: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/windows-move-toolcha` (exit 1, log `build-log/222212-Win11Builder-3690344.log`)
- 22:25 Win11Builder: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/windows-move-toolcha` (exit 1, log `build-log/222520-Win11Builder-3695486.log`)
- 23:09 leela: `make check` (exit 2, log `build-log/230906-leela-3858303.log`)
- 23:55 marge: `target/release/ocw-bot --server marge:47800 --server-cert f46ab3d5430244` (exit 1, log `build-log/235532-marge-3972272.log`)
- 23:57 marge: `target/release/ocw-bot verdict --server-stats target/mp/stats.json --processes 2` (exit 1, log `build-log/235703-marge-3974985.log`)

Longest runs:

- 175 min on leela: `df -h ~ | tail -1; free -g | sed -n 2p; mkdir -p test-output/voice-hud; cargo fm`
- 164 min on leela: `df -h . | tail -1; free -g | sed -n 2p; (cargo test -p ocw-client input:: 2>&1 |`
- 163 min on leela: `df -h ~ | tail -1; (make check && make test-smoke) 2>&1 | tail -70`
- 157 min on leela: `make check > check.log 2>&1; echo CHECK RC $?; grep -E "^error|^warning: |FAILED`
- 157 min on leela: `make check > test-output/neck-check2.log 2>&1; echo "check exit $?"; grep -E "^t`

## Token usage

2.76 B tokens in 8,674 model messages (output 5.5 M, cache reads 2.68 B, cache writes 77.6 M, uncached input 19 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 1.27 B | 2.7 M | 4,182 |
| Riders & bikes | 517.3 M | 835 k | 1,367 |
| Materials & look | 468.8 M | 839 k | 1,525 |
| Worlds & terrain | 233.8 M | 573 k | 817 |
| UI & menus | 174.2 M | 492 k | 563 |
| Multiplayer & server | 45.5 M | 53 k | 110 |
| Art project | 28.4 M | 20 k | 56 |
| Build, release & infra | 10.2 M | 13 k | 26 |
| Planning & spec | 9.5 M | 9 k | 28 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: The user's "newk it" road bike as a model | Riders & bikes | 225.5 M | 223 k |
| agent: Opus: continue realistic faces work | Other | 158.7 M | 220 k |
| agent: Fix gap between neck and jersey | Other | 157.8 M | 222 k |
| agent: Tunnels: inside the mountain, better ceiling | Materials & look | 136.4 M | 276 k |
| agent: More detailed aircraft + a second helicopter | Other | 129.7 M | 245 k |
| agent: Rule: no tree on any road, all worlds | Worlds & terrain | 119.9 M | 201 k |
| agent: New folding-bike model in blue/pink | Riders & bikes | 117.1 M | 164 k |
| agent: Opus: continue tunnels work | Materials & look | 111.1 M | 179 k |
| agent: Traffic T13: DGT live road events | Other | 107.6 M | 206 k |
| agent: Fix shadows flipping on distant mountains | Materials & look | 91.7 M | 181 k |
| agent: iPhone: cut first-tile GPU memory | Other | 88.9 M | 163 k |
| agent: Touch controls: menu button, hide toggle, screen zones | UI & menus | 81.5 M | 259 k |
| agent: Realistic faces: eyes, lips, beards | Other | 76.4 M | 272 k |
| agent: Fix see-through holes in Andorra roads | Other | 75.1 M | 179 k |
| agent: Opus: riders keep to the traffic side | Riders & bikes | 74.7 M | 192 k |
| agent: Fix blocked steering downhill in wild mode | Other | 69.2 M | 142 k |
| agent: Opus: realistic haircuts | Other | 66.7 M | 255 k |
| agent: "newk.it" jersey as a rider kit | Riders & bikes | 65.4 M | 197 k |
| coordination: there is an error in the web app 1: page log: Open Cycling World – started 2026-… | Materials & look | 56.9 M | 29 k |
| agent: Traffic T11: counts into packages | Worlds & terrain | 55.1 M | 153 k |
| agent: Compact voice status HUD, top right | UI & menus | 47.3 M | 161 k |
| agent: Opus: finish hands on neck-fix branch | Other | 47.1 M | 136 k |
| agent: Opus: in-game render of the Rhine photo | Other | 44.0 M | 96 k |
| coordination: also clean up unused data from the mAC OS SERVER | Multiplayer & server | 34.6 M | 26 k |
| agent: Day 17 video (2026-11-27) | Other | 30.6 M | 54 k |
| agent: Aircraft: mix live and simulated (Q13 c) | Other | 28.8 M | 130 k |
| coordination: yes, install webkit anf chromium on leela | Other | 27.6 M | 11 k |
| agent: Commented examples in ocw.toml/secrets.toml | Other | 26.4 M | 92 k |
| agent: Opus: merge tunnels, wire plant check, rebuild worlds | Materials & look | 26.3 M | 55 k |
| coordination: [Image: original 3200x900, displayed at 2576x725. Multiply coordinates by 1.24 t… | Other | 24.1 M | 19 k |
| agent: Make two load-sensitive tests robust | Other | 21.2 M | 76 k |
| coordination: is the link the the browser verwion the readme alreaey pointing to the new fly.i… | Art project | 21.1 M | 7 k |
| agent: remote-gc: clean all stale checkouts automatically | Worlds & terrain | 20.5 M | 149 k |
| agent: Opus: centre tunnel lights over road | Materials & look | 19.2 M | 69 k |
| agent: iPhone: real worlds crash while loading | Worlds & terrain | 17.5 M | 14 k |
| coordination: rule: when you take a photo with the unicorn and something else, e.g. airplane, … | Riders & bikes | 17.2 M | 13 k |
| coordination: fix also the haircuts, they look unrealistic | Other | 16.3 M | 12 k |
| agent: Opus: continue mountain shading work | Other | 15.5 M | 39 k |
| coordination: switch the marge kiosk to fly.io server on lichtenstein, | UI & menus | 15.4 M | 15 k |
| agent: Opus: publish the six rebuilt worlds | Worlds & terrain | 13.2 M | 43 k |

## CO2 footprint (estimate)

**≈ 61 kg CO2e (8.0–384)** – about as much as 1,610 kettles of tea water boiled. 159 kWh (31–853). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 153 | 59 | 7.0–380 |
| Build machines and coordinator | 5.4 | 1.8 | 0.99–3.5 |
| **Total** | 159 | 61 | 8.0–384 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Weela | 0.0 busy | 0.000 | 0.000 |
| Win11Builder | 2.7 busy | 0.36 | 0.12 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 17.9 busy | 1.3 | 0.46 |
| macos | 7.5 busy | 0.23 | 0.077 |
| marge | 18.9 busy | 2.8 | 0.98 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 26 (3.0–173) |
| Riders & bikes | 12 (1.6–74) |
| Materials & look | 9.4 (0.99–63) |
| UI & menus | 5.0 (0.86–28) |
| Worlds & terrain | 4.4 (0.38–30) |
| Multiplayer & server | 0.87 (0.083–6.0) |
| Art project | 0.45 (0.022–3.5) |
| Build, release & infra | 0.17 (0.009–1.3) |
| Planning & spec | 0.16 (0.009–1.2) |

## Prompts

64 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 05:21 | 1 andorra crashes  page log: Open Cycling World – started 2026-11-28T04:19:02.227Z, now +  11.699 s page build: e5ad979 (2026-11-28), channe |
| 05:21 | 2 andorra minimal memory crashes  page log: Open Cycling World – started 2026-11-28T04:20:39.213Z, now +   4.591 s page build: e5ad979 (2026 |
| 05:22 | 3 Tenerife crashes  page log: Open Cycling World – started 2026-11-28T04:21:41.266Z, now +   3.119 s page build: e5ad979 (2026-11-28), chann |
| 05:27 | rule: when you take a photo with the unicorn and something else, e.g. airplane, rider, ufo etc. make sure the unicorn and the other object a |
| 05:48 | in some photos it appears that the neck of the rider comes off the jersey, there is a gap between jers and the lower end of the neck. invest |
| 05:50 | where is the settings file on windows and where should the ant key go there? |
| 05:53 | do the settings and secret files already hold commented out examples? if not, add that (and make it a rule for new added stuff). |
| 05:54 | also add information about the ant key, how to add (for all platforms) to the readme. |
| 06:04 | do not use the name <brand> and replace nick withthe riders name |
| 06:11 | the font for newk.it is gobold uplow. let me know if you have trouble finding it. it should be fine to use it from a license prospective. |
| 06:58 | run a disk cleanup on w11 builder |
| 06:59 | schedule some build jobs on mac/win/leela |
| 07:01 | do the planes move in the air wirh the speed given from the real time information or only get an update every few minutes and then stay ther |
| 07:06 | add deleting the old releases and stuff you found on w11builder to the routine bcleanup script so this kind of data gets removed automatical |
| 07:12 | p11q16: a |
| 07:13 | p11q17: a |
| 07:15 | p18q13: c |
| 07:18 | check images of riders in the various paotitions and derive the neck shape fr that. do not make the skin color different (as seen on your cu |
| 07:21 | also check images on hand position and how riders grab the handlabar ans improve |
| 07:22 | airplanes stoe their landing gear after take off and only put it out short before landing. make the cockpit windows look more realistic, the |
| 07:24 | the rotor of a helicopter spins way faster as seen in the example video |
| 07:28 | why is task aa7e3fb0 idle since one day |
| 07:30 | the beards, lips and eyes of riders do look not so realistic, do a good  research, plannign and implementation so that it looks realistic |
| 07:32 | yes, i want you to clear those as well? collect their pictures for the diary first, and leave out the agents that are running now. make sure |
| 07:42 | fetch me the dashboard ke |
| 07:42 | key |
| 07:50 | would it improve to use the fly mcp? |
| 08:15 | on touch devices there is a butten needed to open the menu. add that. also add a butten to hide / unhide all other control keys (but they st |
| 08:27 | start the kios on marge |
| 08:42 | Add a compact HUD showing the voice status. placce it top right under the existing HUD/printed lines. |
| 08:56 | whats the adress of the fly server dashboard? |
| 08:57 | kiosk on marge is not riding on fly server, why= |
| 09:01 | in the andorra map i noticed a couple of errors: tree on road - this should never happen, in no world. make this a rule when building the wo |
| 09:01 | also in andorra, many tunnels that are not in the mountain but stand outside. alsio improve the tunnel ceiling texture in general. |
| 09:02 | in andorra, sometimes i see holes in the streed (gaps in meshes?) so i can see through. fix that. |
| 09:03 | there is some strange behavior when it comes to shadows, i see the background mountain is in the sunlight, and then when i come closer its i |
| 09:03 | shade |
| 09:04 | is there a way to use the vr quest 1 in linux? |
| 09:06 | which would be a good and affordable new headset with the best resolution? |
| 09:13 | compare to apple vision, especially in terms of image quality |
| 09:21 | bug: in wild mode, if i ride downhill, i can't control freely where to go, steering seems to be blocked. |
| 09:22 | there is some strange behavior when it comes to shadows, i see the background mountain is in the sunlight, and then when i come closer its i |
| 09:59 | switch the marge kiosk to fly.io server on lichtenstein, |
| 11:25 | yes, testart dashboard an free up space on mac |
| 12:24 | add 10 bots that ride with different speeds through the fly.io world. |
| 12:25 | i see that fable is still used, can you switch the model now to opus 5.5 also for the running tasks |
| 12:30 | leave the ones that are finishing soon. is there one that looks likely to take longer? |
| 12:31 | okay, restart as suggested |
| 12:31 | anything you could clean up on the windows build server? |
| 12:34 | also clean up unused data from the mAC OS SERVER |
| 16:33 | is the link the the browser verwion the readme alreaey pointing to the new fly.io stite? if not update |
| 17:25 | stop the image karlsruhe creation, i noticed that we dont have the map yet |
| 17:42 | how were you planning to create that image? |
| 17:58 | yes, refit the helmet straps for a sloped jaw |
| 18:13 | fix also the haircuts, they look unrealistic |
| 18:49 | how comw that there is nothing building on leela? |
| 18:52 | yes, install webkit anf chromium on leela |
| 22:03 | publish the six rebuilt worlds; |
| 22:04 | the folding bike speed is like a road bike |
| 22:04 | what license have you found for gobold uplow |
| 22:11 | why is the windows build swrver disk still full? |
| 22:14 | on a two lane road ride in the middle of the (right) side of the road, where the traffic rides on that side. if it is a smaller road, ride s |
| 22:22 | i allow you moving the rust toolchain on the windowsbuild server |
| 22:41 | the lights in a tunnel should be centered over the road or centerd over lanes. |

## Features

28 spec versions added, 20 landed by a merge; 3 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 7.00 | Loading a world in the browser no longer holds the whole base at once | 00:37 `e5ad979d` (merge) | – |
| 7.01 | Fixed: the first sync of a build machine's checkout deletes the files of an older tree in… | 01:23 `516cf8e2` (merge) | – |
| 7.02 | Traffic T11 built | 04:12 `df24614e` (merge) | ok at 05:19 (commit) |
| 7.03 | Traffic T13 built | 05:05 `d08bd99e` (merge) | – |
| 7.04 | The monitor of a PC headset session mirrors the left eye by default, with the flat HUD ov… | 07:13 `dfdc7e21` | – |
| 7.05 | PC VR on Weela keeps its defaults | 07:13 `536681e8` | – |
| 7.06 | With live aircraft on, the sky mixes them with the simulated gliders, balloons and small… | 07:15 `10ea2dc9` | – |
| 7.07 | More detailed aircraft from the user's own apron photos, a second narrow-body and a mediu… | 07:21 `3a984fa5` (merge) | ok at 08:09, 4 suites, 227 passed, 0 failed (commit) |
| 7.08 | Decided: 3 Q2 – the kiosk on marge is on again and rides Andorra on its own local server | 07:45 `796b5f84` | – |
| 7.09 | ocw.toml and secrets.toml carry every known key as a commented-out example | 07:51 `4ab5c4ab` (merge) | – |
| 7.10 | The first world tiles take a quarter of the GPU memory on iPhones | 08:02 `cb61f769` (merge) | ok at 08:44, 3 suites, 3 passed, 0 failed (commit) |
| 7.11 | Stale build data on the build machines is removed automatically, on Linux, macOS and Wind… | 08:24 `0156d4e5` (merge) | ok at 08:50, 1 suites, 3 passed, 0 failed (commit) |
| 7.12 | The kiosk on marge rides Liechtenstein on the public Fly server again, no longer Andorra… | 09:59 `c1ec03f2` | – |
| 7.13 | Airliners stow their gear a few seconds after lift-off and lower it only on final, the co… | 11:06 `23561a05` (merge) | ok at 11:08, 1 suites, 402 passed, 1 failed (commit) |
| 7.14 | The public Fly server runs 10 server bots, riding at different strengths through Liechten… | 12:30 `9e72842f` | – |
| 7.15 | The "newk it" bike built | 13:23 `c69e4055` (merge) | – |
| 7.16 | Two flaky tests wait for exactly what they assert | 13:23 `d33b1170` (merge) | ok at 15:21 (commit) |
| 7.17 | A folding bike as the fifth bike type, after the user's photo | 15:57 `2ea7a589` (merge) | – |
| 7.18 | Fixed: in wild mode the rider goes where they lean at any speed and on any slope | 15:59 `3bd2ab2f` (merge) | – |
| 7.19 | Fixed: the mountains shade the valleys at every distance | 16:00 `68cf9d47` (merge) | ok at 14:23 (commit) |
| 7.20 | Rule: no tree or plant ever stands on a road surface in any world | 16:00 `79a773dc` (merge) | ok at 17:15 (commit) |
| 7.21 | The on-screen touch controls reworked | 17:55 `10d9f9f4` (merge) | ok at 19:29 (commit) |
| 7.22 | Tunnels stand in the mountain, not beside it, and look like real road tunnels | 20:15 `d5e6dc1d` (merge) | – |
| 7.23 | A compact voice status panel in the HUD, top right directly under the printed lines | 20:45 `53ba89c0` (merge) | – |
| 7.24 | The road surface has no holes | 20:45 `8e107eb9` (merge) | – |
| 7.25 | The folding bike rides like a road bike | 22:04 `e87168a2` | – |
| 7.26 | The six rebuilt worlds published | 22:44 `129019a9` | – |
| 7.27 | Tunnel lamps hang on the ceiling over the road | 23:52 `14501c4c` (merge) | ok at 23:52 (commit) |

Deploys:

- 07:48 marge: `796b5f84` (ok)
- 09:59 marge: `c1ec03f2` (ok)
- 22:41 marge: `d4a08cf1` (ok)

## Agent jobs

40 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Day 17 video (2026-11-27) | a58150eb | 00:19 | 00:49 | reported |  |  |
| iPhone: real worlds close the page while loading (base sections, TRFC, memory per stage) | a25ad283 | 00:37 | 01:23 | merged |  |  |
| remote.sh: stale files on first sync | aaf046e6 | 01:26 | 01:26 | merged |  |  |
| iPhone: cut the first tiles' GPU memory | a36c13e2 | 02:45 | 09:48 | merged |  |  |
| Traffic T11: counting stations into the packages | a29d168d | 02:45 | 05:21 | merged |  |  |
| Traffic T13: live road events for Tenerife (DGT) | a35b53c1 | 02:45 | 05:21 | merged |  |  |
| Aircraft: more detailed airliner, a medium transport helicopter (from the user's photos) | a16d7fab | 05:34 | 11:07 | merged |  |  |
| New bike: a folding bike in sky blue and hot pink (from the user's photo) | a5744a26 | 05:39 | 15:58 | merged |  |  |
| New bike: the user's "newk it" aero road bike and livery | a0dfbed3 | 05:42 | 13:40 | merged |  |  |
| Rider: gap between neck and jersey collar | a5253d31 | 05:48 | 13:18 | reported |  |  |
| Config files: commented-out examples in ocw.toml / secrets.toml, rule + test | a312a189 | 05:54 | 09:48 | merged |  |  |
| Kit: the user's "newk.it" jersey | a9d68cfe | 06:04 | 16:52 | reported |  |  |
| Build machines: automatic cleanup of old merge, release and one-off checkouts | a9aeeadd | 07:07 | 09:48 | merged |  |  |
| Aircraft: live and simulated mixed (Phase 18 Q13 c) | a4e4e506 | 07:16 | 12:08 | reported |  |  |
| Riders: realistic eyes, lips and beards (research, plan, build) | ae8839b5 | 07:31 |  | started |  |  |
| Kiosk on marge on again, riding Andorra (11.3 Q2) | ac37e768 | 07:46 | 07:57 | reported |  |  |
| Touch controls: menu button, hide toggle, faster/slower by screen zones, no stop button | a2d6f8d9 | 08:16 | 19:48 | merged |  |  |
| Compact voice-status HUD, top right | a8048c72 | 08:43 | 21:01 | merged |  |  |
| Worlds: no tree on any road – the cause, a build-time rule, Andorra rebuilt | ab061ea9 | 09:01 | 17:39 | merged |  |  |
| Worlds: tunnels inside the mountain, galleries, a better tunnel ceiling | a5d8a6e9 | 09:02 |  | started |  |  |
| Worlds: see-through holes in the road surface (Andorra) | ae8e0e6a | 09:02 | 21:01 | merged |  |  |
| Lighting: distant mountains lit, then shaded when coming closer | a2746c6b | 09:03 |  | started |  |  |
| Wild mode: steering blocked when riding downhill | afe7e318 | 09:22 | 17:39 | merged |  |  |
| Tests: two load-sensitive tests made robust | af0e0ad8 | 11:07 | 13:40 | merged |  |  |
| Fly server: 10 bots at different speeds | ab6cd35a | 12:27 | 12:39 | merged |  |  |
| Worlds | a1c3d8dc | 12:34 | 20:40 | merged |  |  |
| Lighting | a93575eb | 12:34 | 17:39 | merged |  |  |
| Riders | aece5539 | 12:34 | 20:13 | reported |  |  |
| Rider: hands on the hoods and in the drops (finishing, Opus 5.5) | aaf534cc | 13:19 |  | started |  |  |
| Merge: the folding bike onto main | a6950690 | 13:40 | 15:58 | merged |  |  |
| Merge: wild mode, terrain shadows, no plants on roads | a3a7ee3d | 15:58 | 17:39 | merged |  |  |
| Scene: the user's Rhine photo near Karlsruhe as an in-game left/right | a6f10078 | 16:14 | 17:25 | reported |  |  |
| Merge: touch controls onto main | a868b1c6 | 17:54 | 19:48 | merged |  |  |
| Riders: realistic haircuts | aecced7f | 18:14 |  | started |  |  |
| Merge: tunnels onto main, plant rule wired, combined world rebuild (not published) | a7e00fdc | 18:24 | 20:40 | merged |  |  |
| Merge: voice panel and road holes onto main | a25b1ce6 | 19:48 | 21:01 | merged |  |  |
| Worlds: publish the six rebuilt worlds (tunnels + no plants on roads) | ac10ce92 | 22:03 | 22:44 | merged |  |  |
| Riding line: middle of the right lane, off centre on narrow roads | a09e078f | 22:15 |  | started |  |  |
| Tunnel lights centred over the road or the lanes | a9619aaa | 22:41 | 23:51 | reported |  |  |
| Merge: tunnel lights onto main | ad9ed431 | 23:52 |  | started |  |  |

## Incidents

163 collected (disk-full 4, janitor-delete 138, machine-offline 7, machine-online 6, runs-failed 1, unit-failed 7), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | Win11Builder | disk C: on Win11Builder at 99 % |
| 01:23 | janitor-delete | leela | janitor delete OCW-merge-ios/target (39.5 GB) |
| 05:21 | janitor-delete | marge | janitor delete OCW-worktree-agent-a29d168da3aabe830/target (39.8 GB) |
| 05:21 | janitor-delete | marge | janitor delete OCW-worktree-agent-a35b53c18875c1086/target (15.1 GB) |
| 05:21 | janitor-delete | leela | janitor delete OCW-worktree-agent-a35b53c18875c1086/target (39.5 GB) |
| 05:21 | janitor-delete | leela | janitor delete OCW-merge-t11/target (56.3 GB) |
| 05:34 | janitor-delete | marge | janitor delete OCW-a36-main-baseline/target (5.8 GB) |
| 07:01 | janitor-delete | Win11Builder | janitor delete OCW-agent-vr-x1/target (9.8 GB) |
| 07:01 | janitor-delete | Win11Builder | janitor delete OCW-fix-drivetrain-thumbs/target (1.8 GB) |
| 07:01 | janitor-delete | Win11Builder | janitor delete OCW-fix-thumb-framing/target (1.9 GB) |
| 07:02 | janitor-delete | Win11Builder | janitor delete OCW-merge-b2/target (10.5 GB) |
| 07:02 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch-2026-11-16/target (4.2 GB) |
| 07:03 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch2-2026-11-16/target (8.1 GB) |
| 07:03 | janitor-delete | Win11Builder | janitor delete OCW-merge-batch3-2026-11-17/target (2.5 GB) |
| 07:03 | janitor-delete | Win11Builder | janitor delete OCW-merge-char2/target (2.5 GB) |
| 07:04 | janitor-delete | Win11Builder | janitor delete OCW-merge-config/target (7.0 GB) |
| 07:04 | janitor-delete | Win11Builder | janitor delete OCW-merge-ground-detail/target (13.4 GB) |
| 07:05 | janitor-delete | Win11Builder | janitor delete OCW-merge-hud/target (15.8 GB) |
| 07:05 | janitor-delete | Win11Builder | janitor delete OCW-merge-strava-q6/target (7.1 GB) |
| 07:06 | janitor-delete | Win11Builder | janitor delete OCW-merge-voice/target (8.3 GB) |
| 07:07 | janitor-delete | Win11Builder | janitor delete OCW-merge-vr-x1/target (10.0 GB) |
| 07:07 | janitor-delete | Win11Builder | janitor failed OCW-release-0.2.1/target (0.0 GB) |
| 07:08 | janitor-delete | Win11Builder | janitor failed OCW-release-0.2.3/target (0.0 GB) |
| 07:08 | janitor-delete | Win11Builder | janitor delete OCW-strava-pending/target (2.5 GB) |
| 07:08 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a01c5b7f390a5e38e/target (3.0 GB) |
| 07:09 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a367743c92249633c/target (2.6 GB) |
| 07:09 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a57dfc7b2ec3683fd/target (3.6 GB) |
| 07:09 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a95d14905b4271774/target (1.9 GB) |
| 07:09 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-aa66d7f8e51beba78/target (8.3 GB) |
| 07:10 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ad1a26650524c097b/target (3.0 GB) |
| 07:21 | janitor-delete | leela | janitor delete OCW-worktree-agent-a16d7fab4d3f7679d/target (13.1 GB) |
| 07:21 | janitor-delete | marge | janitor delete OCW-worktree-agent-a16d7fab4d3f7679d/target (46.9 GB) |
| 07:29 | janitor-delete | Win11Builder | janitor delete OCW-HEAD/target.ocw-gc.16184 (6.8 GB) |
| 07:29 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae4dcf440ddfecd15/target.ocw-gc.25528 (3.4 GB) |
| 07:29 | janitor-delete | Win11Builder | janitor delete OCW-gc-selftest-1795847060.ocw-gc.33660/ (0.0 GB) |
| 07:29 | janitor-delete | leela | janitor delete OCW-worktree-agent-a035bde700eac4da0/target (17.9 GB) |
| 07:33 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:34 | machine-online | Win11Builder | Win11Builder back online |
| 07:41 | janitor-delete | leela | janitor delete OCW-worktree-agent-a0d2648e3477afb9f/target (33.9 GB) |
| 07:41 | janitor-delete | marge | janitor delete OCW-worktree-agent-a25ad283374a180c0/target (52.1 GB) |
| 08:17 | disk-full | macos | disk home on macos at 90 % |
| 08:31 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 08:41 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 08:52 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:02 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:12 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:22 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:32 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:43 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 09:48 | janitor-delete | leela | janitor delete OCW-worktree-agent-a36c13e222f88e868/target (30.2 GB) |
| 09:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-a36c13e222f88e868/target (65.7 GB) |
| 09:48 | janitor-delete | macos | janitor delete OCW-worktree-agent-a312a189392d49095/target (1.9 GB) |
| 09:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-a312a189392d49095/target (38.8 GB) |
| 09:49 | janitor-delete | leela | janitor delete OCW-merge-config-examples/target (10.1 GB) |
| 09:49 | janitor-delete | marge | janitor delete OCW-merge-ios-memory/target (34.9 GB) |
| 09:49 | janitor-delete | marge | janitor delete OCW-merge-cleanup-rules/target (32.0 GB) |
| 11:07 | janitor-delete | macos | janitor failed OCW-worktree-agent-a16d7fab4d3f7679d/target (0.0 GB) |
| 11:07 | janitor-delete | marge | janitor delete OCW-worktree-agent-a16d7fab4d3f7679d/target (48.9 GB) |
| 11:07 | janitor-delete | marge | janitor delete OCW-merge-aircraft-gear/target (31.4 GB) |

## Media

| Time | File |
|---|---|
| 03:03:24 | [030324-phone-gpu-before-andorra-end.png](030324-phone-gpu-before-andorra-end.png) |
| 03:03:24 | [030324-phone-gpu-before-andorra-start.png](030324-phone-gpu-before-andorra-start.png) |
| 03:03:51 | [030351-phone-gpu-before-tenerife-end.png](030351-phone-gpu-before-tenerife-end.png) |
| 03:03:51 | [030351-phone-gpu-before-tenerife-start.png](030351-phone-gpu-before-tenerife-start.png) |
| 03:04:20 | [030420-phone-gpu-before-andorra-minimal-end.png](030420-phone-gpu-before-andorra-minimal-end.png) |
| 03:04:20 | [030420-phone-gpu-before-andorra-minimal-start.png](030420-phone-gpu-before-andorra-minimal-start.png) |
| 03:17:21 | [031721-phone-gpu-after-andorra-end.png](031721-phone-gpu-after-andorra-end.png) |
| 03:17:21 | [031721-phone-gpu-after-andorra-start.png](031721-phone-gpu-after-andorra-start.png) |
| 03:17:53 | [031753-phone-gpu-after-tenerife-end.png](031753-phone-gpu-after-tenerife-end.png) |
| 03:17:53 | [031753-phone-gpu-after-tenerife-start.png](031753-phone-gpu-after-tenerife-start.png) |
| 03:18:32 | [031832-phone-gpu-after-andorra-minimal-end.png](031832-phone-gpu-after-andorra-minimal-end.png) |
| 03:18:32 | [031832-phone-gpu-after-andorra-minimal-start.png](031832-phone-gpu-after-andorra-minimal-start.png) |
| 03:19:06 | [031906-phone-gpu-after-tenerife-minimal-end.png](031906-phone-gpu-after-tenerife-minimal-end.png) |
| 03:19:06 | [031906-phone-gpu-after-tenerife-minimal-start.png](031906-phone-gpu-after-tenerife-minimal-start.png) |
| 03:19:43 | [031943-phone-gpu-after-andorra-reachoff-end.png](031943-phone-gpu-after-andorra-reachoff-end.png) |
| 03:19:43 | [031943-phone-gpu-after-andorra-reachoff-start.png](031943-phone-gpu-after-andorra-reachoff-start.png) |
| 03:19:45 | [031945-traffic-counts-blackforest-north.png](031945-traffic-counts-blackforest-north.png) |
| 03:19:50 | [031950-traffic-counts-liechtenstein.png](031950-traffic-counts-liechtenstein.png) |
| 03:19:52 | [031952-traffic-counts-tenerife.png](031952-traffic-counts-tenerife.png) |
| 03:35:12 | [033512-phone-gpu-after2-andorra-end.png](033512-phone-gpu-after2-andorra-end.png) |
| 03:35:12 | [033512-phone-gpu-after2-andorra-start.png](033512-phone-gpu-after2-andorra-start.png) |
| 03:35:52 | [033552-phone-gpu-after2-tenerife-end.png](033552-phone-gpu-after2-tenerife-end.png) |
| 03:35:52 | [033552-phone-gpu-after2-tenerife-start.png](033552-phone-gpu-after2-tenerife-start.png) |
| 03:36:29 | [033629-phone-gpu-after2-andorra-minimal-end.png](033629-phone-gpu-after2-andorra-minimal-end.png) |
| 03:36:29 | [033629-phone-gpu-after2-andorra-minimal-start.png](033629-phone-gpu-after2-andorra-minimal-start.png) |
| 03:37:03 | [033703-phone-gpu-after2-tenerife-minimal-end.png](033703-phone-gpu-after2-tenerife-minimal-end.png) |
| 03:37:03 | [033703-phone-gpu-after2-tenerife-minimal-start.png](033703-phone-gpu-after2-tenerife-minimal-start.png) |
| 03:38:09 | [033809-phone-gpu-shots-andorra-default-end.png](033809-phone-gpu-shots-andorra-default-end.png) |
| 03:38:09 | [033809-phone-gpu-shots-andorra-default-start.png](033809-phone-gpu-shots-andorra-default-start.png) |
| 03:38:40 | [033840-phone-gpu-shots-andorra-reach-off-end.png](033840-phone-gpu-shots-andorra-reach-off-end.png) |
| 03:38:40 | [033840-phone-gpu-shots-andorra-reach-off-start.png](033840-phone-gpu-shots-andorra-reach-off-start.png) |
| 03:39:11 | [033911-phone-gpu-shots-tenerife-default-end.png](033911-phone-gpu-shots-tenerife-default-end.png) |
| 03:39:11 | [033911-phone-gpu-shots-tenerife-default-start.png](033911-phone-gpu-shots-tenerife-default-start.png) |
| 03:39:45 | [033945-phone-gpu-shots-tenerife-reach-off-end.png](033945-phone-gpu-shots-tenerife-reach-off-end.png) |
| 03:39:45 | [033945-phone-gpu-shots-tenerife-reach-off-start.png](033945-phone-gpu-shots-tenerife-reach-off-start.png) |
| 04:09:53 | [040953-traffic-counts-blackforest-north.png](040953-traffic-counts-blackforest-north.png) |
| 04:09:56 | [040956-traffic-counts-liechtenstein.png](040956-traffic-counts-liechtenstein.png) |
| 04:09:58 | [040958-traffic-counts-tenerife.png](040958-traffic-counts-tenerife.png) |
| 04:22:35 | [042235-t13-live-road-live-road-tf5-jam-video.jpg](042235-t13-live-road-live-road-tf5-jam-video.jpg) |
| 04:22:35 | [042235-t13-live-road-live-road-tf5-jam-video.mp4](042235-t13-live-road-live-road-tf5-jam-video.mp4) |
| 04:22:35 | [042235-t13-live-road-live-road-tf5-jam.jpg](042235-t13-live-road-live-road-tf5-jam.jpg) |
| 04:22:35 | [042235-t13-live-road-live-road-tf5-statistics.jpg](042235-t13-live-road-live-road-tf5-statistics.jpg) |
| 04:22:35 | [042235-t13-live-road-live-road-tf82-closed.jpg](042235-t13-live-road-live-road-tf82-closed.jpg) |
| 05:51:16 | [055116-aircraft-detail-before-airliner-twinjet-day-wayland.jpg](055116-aircraft-detail-before-airliner-twinjet-day-wayland.jpg) |
| 06:02:05 | [060205-527df1fc-dirty-shot-wayland-airliner-twinjet-day-wayland.jpg](060205-527df1fc-dirty-shot-wayland-airliner-twinjet-day-wayland.jpg) |
| 06:07:45 | [060745-527df1fc-dirty-shot-wayland-airliner-twinjet-split-winglet-day-wayland.jpg](060745-527df1fc-dirty-shot-wayland-airliner-twinjet-split-winglet-day-wayland.jpg) |
| 06:07:57 | [060757-527df1fc-dirty-shot-wayland-helicopter-light-day-wayland.jpg](060757-527df1fc-dirty-shot-wayland-helicopter-light-day-wayland.jpg) |
| 06:08:09 | [060809-527df1fc-dirty-shot-wayland-helicopter-medium-transport-day-wayland.jpg](060809-527df1fc-dirty-shot-wayland-helicopter-medium-transport-day-wayland.jpg) |
| 06:08:21 | [060821-527df1fc-dirty-shot-wayland-plane-high-wing-day-wayland.jpg](060821-527df1fc-dirty-shot-wayland-plane-high-wing-day-wayland.jpg) |
| 06:08:33 | [060833-527df1fc-dirty-shot-wayland-glider-sailplane-day-wayland.jpg](060833-527df1fc-dirty-shot-wayland-glider-sailplane-day-wayland.jpg) |
| 06:08:40 | [060840-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.jpg](060840-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.jpg) |
| 06:08:40 | [060840-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.mp4](060840-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.mp4) |
| 06:09:29 | [060929-527df1fc-dirty-shot-wayland-close-airliner-twinjet-front-left.jpg](060929-527df1fc-dirty-shot-wayland-close-airliner-twinjet-front-left.jpg) |
| 06:09:41 | [060941-527df1fc-dirty-shot-wayland-close-airliner-twinjet-front.jpg](060941-527df1fc-dirty-shot-wayland-close-airliner-twinjet-front.jpg) |
| 06:09:52 | [060952-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-detail-video.jpg](060952-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-detail-video.jpg) |
| 06:09:52 | [060952-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-detail-video.mp4](060952-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-detail-video.mp4) |
| 06:09:53 | [060953-527df1fc-dirty-shot-wayland-close-airliner-twinjet-rear-right.jpg](060953-527df1fc-dirty-shot-wayland-close-airliner-twinjet-rear-right.jpg) |
| 06:10:05 | [061005-527df1fc-dirty-shot-wayland-close-airliner-split-winglet-front-left.jpg](061005-527df1fc-dirty-shot-wayland-close-airliner-split-winglet-front-left.jpg) |
| 06:10:17 | [061017-527df1fc-dirty-shot-wayland-close-airliner-split-winglet-front.jpg](061017-527df1fc-dirty-shot-wayland-close-airliner-split-winglet-front.jpg) |
| 06:10:29 | [061029-527df1fc-dirty-shot-wayland-close-helicopter-medium-front.jpg](061029-527df1fc-dirty-shot-wayland-close-helicopter-medium-front.jpg) |
| 06:10:33 | [061033-527df1fc-dirty-shot-wayland-neck-fix-a-side.jpg](061033-527df1fc-dirty-shot-wayland-neck-fix-a-side.jpg) |
| 06:10:40 | [061040-527df1fc-dirty-shot-wayland-close-helicopter-medium-front-left.jpg](061040-527df1fc-dirty-shot-wayland-close-helicopter-medium-front-left.jpg) |
| 06:10:45 | [061045-527df1fc-dirty-shot-wayland-neck-fix-a-back.jpg](061045-527df1fc-dirty-shot-wayland-neck-fix-a-back.jpg) |
| 06:10:52 | [061052-527df1fc-dirty-shot-wayland-close-helicopter-medium-rear-left.jpg](061052-527df1fc-dirty-shot-wayland-close-helicopter-medium-rear-left.jpg) |
| 06:10:56 | [061056-527df1fc-dirty-shot-wayland-neck-fix-a-front.jpg](061056-527df1fc-dirty-shot-wayland-neck-fix-a-front.jpg) |
| 06:11:04 | [061104-527df1fc-dirty-shot-wayland-close-plane-high-wing.jpg](061104-527df1fc-dirty-shot-wayland-close-plane-high-wing.jpg) |
| 06:11:07 | [061107-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-split-winglet-video.jpg](061107-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-split-winglet-video.jpg) |
| 06:11:07 | [061107-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-split-winglet-video.mp4](061107-527df1fc-dirty-video-wayland-air-closeup-tenerife-airliner-split-winglet-video.mp4) |
| 06:11:08 | [061108-527df1fc-dirty-shot-wayland-neck-fix-b-side.jpg](061108-527df1fc-dirty-shot-wayland-neck-fix-b-side.jpg) |
| 06:11:16 | [061116-527df1fc-dirty-shot-wayland-close-glider-sailplane.jpg](061116-527df1fc-dirty-shot-wayland-close-glider-sailplane.jpg) |
| 06:11:19 | [061119-527df1fc-dirty-shot-wayland-neck-fix-b-back.jpg](061119-527df1fc-dirty-shot-wayland-neck-fix-b-back.jpg) |
| 06:11:30 | [061130-527df1fc-dirty-shot-wayland-neck-fix-b-front.jpg](061130-527df1fc-dirty-shot-wayland-neck-fix-b-front.jpg) |
| 06:11:42 | [061142-527df1fc-dirty-shot-wayland-neck-fix-c-side.jpg](061142-527df1fc-dirty-shot-wayland-neck-fix-c-side.jpg) |
| 06:11:53 | [061153-527df1fc-dirty-shot-wayland-neck-fix-c-back.jpg](061153-527df1fc-dirty-shot-wayland-neck-fix-c-back.jpg) |
| 06:12:05 | [061205-527df1fc-dirty-shot-wayland-neck-fix-c-front.jpg](061205-527df1fc-dirty-shot-wayland-neck-fix-c-front.jpg) |
| 06:12:11 | [061211-scenes-newkit-kaiserstuhl-vineyards-video-1280.mp4](061211-scenes-newkit-kaiserstuhl-vineyards-video-1280.mp4) |
| 06:12:16 | [061216-527df1fc-dirty-shot-wayland-neck-fix-d-side.jpg](061216-527df1fc-dirty-shot-wayland-neck-fix-d-side.jpg) |
| 06:12:28 | [061228-527df1fc-dirty-shot-wayland-neck-fix-d-back.jpg](061228-527df1fc-dirty-shot-wayland-neck-fix-d-back.jpg) |
| 06:12:39 | [061239-527df1fc-dirty-shot-wayland-neck-fix-d-front.jpg](061239-527df1fc-dirty-shot-wayland-neck-fix-d-front.jpg) |
| 06:12:53 | [061253-527df1fc-dirty-shot-wayland-neck-fix-ride.jpg](061253-527df1fc-dirty-shot-wayland-neck-fix-ride.jpg) |
| 06:13:02 | [061302-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.jpg](061302-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.jpg) |
| 06:13:02 | [061302-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.mp4](061302-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-video.mp4) |
| 06:14:27 | [061427-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-afternoon-video.jpg](061427-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-afternoon-video.jpg) |
| 06:14:27 | [061427-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-afternoon-video.mp4](061427-527df1fc-dirty-video-wayland-air-closeup-tenerife-helicopter-medium-afternoon-video.mp4) |
| 06:15:11 | [061511-aircraft-detail-before-after-airliner-twinjet.jpg](061511-aircraft-detail-before-after-airliner-twinjet.jpg) |
| 06:21:13 | [062113-527df1fc-dirty-shot-wayland-newkit-workshop-stand.jpg](062113-527df1fc-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 06:22:02 | [062202-aircraft-detail-after-view-airliner-twinjet-front-left.jpg](062202-aircraft-detail-after-view-airliner-twinjet-front-left.jpg) |
| 06:22:02 | [062202-aircraft-detail-after-view-airliner-twinjet-front.jpg](062202-aircraft-detail-after-view-airliner-twinjet-front.jpg) |
| 06:22:02 | [062202-aircraft-detail-before-after-airliner-twinjet-front-left.jpg](062202-aircraft-detail-before-after-airliner-twinjet-front-left.jpg) |
| 06:22:02 | [062202-aircraft-detail-before-after-airliner-twinjet-front.jpg](062202-aircraft-detail-before-after-airliner-twinjet-front.jpg) |
| 06:22:02 | [062202-aircraft-detail-before-view-airliner-twinjet-front-left.jpg](062202-aircraft-detail-before-view-airliner-twinjet-front-left.jpg) |
| 06:22:02 | [062202-aircraft-detail-before-view-airliner-twinjet-front.jpg](062202-aircraft-detail-before-view-airliner-twinjet-front.jpg) |
| 06:22:03 | [062203-527df1fc-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](062203-527df1fc-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 06:23:42 | [062342-527df1fc-dirty-video-wayland-newkit-kaiserstuhl-vineyards-video.jpg](062342-527df1fc-dirty-video-wayland-newkit-kaiserstuhl-vineyards-video.jpg) |
| 06:23:42 | [062342-527df1fc-dirty-video-wayland-newkit-kaiserstuhl-vineyards-video.mp4](062342-527df1fc-dirty-video-wayland-newkit-kaiserstuhl-vineyards-video.mp4) |
| 06:24:33 | [062433-527df1fc-dirty-shot-wayland-newkit-freiburg-dreisam.jpg](062433-527df1fc-dirty-shot-wayland-newkit-freiburg-dreisam.jpg) |
| 06:27:18 | [062718-newkit-studio-side.jpg](062718-newkit-studio-side.jpg) |
| 06:27:31 | [062731-newkit-studio-unicorn.jpg](062731-newkit-studio-unicorn.jpg) |
| 06:27:43 | [062743-newkit-studio-front34.jpg](062743-newkit-studio-front34.jpg) |
| 06:27:54 | [062754-newkit-studio-drive-side.jpg](062754-newkit-studio-drive-side.jpg) |
| 06:28:06 | [062806-newkit-studio-hotspots.jpg](062806-newkit-studio-hotspots.jpg) |
| 06:35:08 | [063508-527df1fc-dirty-shot-wayland-neck-fix-a-side.jpg](063508-527df1fc-dirty-shot-wayland-neck-fix-a-side.jpg) |
| 06:35:19 | [063519-527df1fc-dirty-shot-wayland-neck-fix-a-back.jpg](063519-527df1fc-dirty-shot-wayland-neck-fix-a-back.jpg) |
| 06:35:31 | [063531-527df1fc-dirty-shot-wayland-neck-fix-a-front.jpg](063531-527df1fc-dirty-shot-wayland-neck-fix-a-front.jpg) |
| 06:35:42 | [063542-527df1fc-dirty-shot-wayland-neck-fix-b-side.jpg](063542-527df1fc-dirty-shot-wayland-neck-fix-b-side.jpg) |
| 06:35:54 | [063554-527df1fc-dirty-shot-wayland-neck-fix-b-back.jpg](063554-527df1fc-dirty-shot-wayland-neck-fix-b-back.jpg) |
| 06:36:05 | [063605-527df1fc-dirty-shot-wayland-neck-fix-b-front.jpg](063605-527df1fc-dirty-shot-wayland-neck-fix-b-front.jpg) |
| 06:36:17 | [063617-527df1fc-dirty-shot-wayland-neck-fix-c-side.jpg](063617-527df1fc-dirty-shot-wayland-neck-fix-c-side.jpg) |
| 06:36:28 | [063628-527df1fc-dirty-shot-wayland-neck-fix-c-back.jpg](063628-527df1fc-dirty-shot-wayland-neck-fix-c-back.jpg) |
| 06:36:40 | [063640-527df1fc-dirty-shot-wayland-neck-fix-c-front.jpg](063640-527df1fc-dirty-shot-wayland-neck-fix-c-front.jpg) |
| 06:36:51 | [063651-527df1fc-dirty-shot-wayland-neck-fix-d-side.jpg](063651-527df1fc-dirty-shot-wayland-neck-fix-d-side.jpg) |
| 06:37:03 | [063703-527df1fc-dirty-shot-wayland-neck-fix-d-back.jpg](063703-527df1fc-dirty-shot-wayland-neck-fix-d-back.jpg) |
| 06:37:14 | [063714-527df1fc-dirty-shot-wayland-neck-fix-d-front.jpg](063714-527df1fc-dirty-shot-wayland-neck-fix-d-front.jpg) |
| 06:37:28 | [063728-527df1fc-dirty-shot-wayland-neck-fix-ride.jpg](063728-527df1fc-dirty-shot-wayland-neck-fix-ride.jpg) |
| 06:54:16 | [065416-phone-gpu-after4-tenerife-end.png](065416-phone-gpu-after4-tenerife-end.png) |
| 06:54:16 | [065416-phone-gpu-after4-tenerife-start.png](065416-phone-gpu-after4-tenerife-start.png) |
| 06:54:56 | [065456-phone-gpu-after4-andorra-end.png](065456-phone-gpu-after4-andorra-end.png) |
| 06:54:56 | [065456-phone-gpu-after4-andorra-start.png](065456-phone-gpu-after4-andorra-start.png) |
| 06:55:27 | [065527-phone-gpu-after4-tenerife-minimal-end.png](065527-phone-gpu-after4-tenerife-minimal-end.png) |
| 06:55:27 | [065527-phone-gpu-after4-tenerife-minimal-start.png](065527-phone-gpu-after4-tenerife-minimal-start.png) |
| 07:14:00 | [071400-aeb50f01-shot-ocw.jpg](071400-aeb50f01-shot-ocw.jpg) |
| 07:14:10 | [071410-aeb50f01-shot-wayland-ocw-wayland.jpg](071410-aeb50f01-shot-wayland-ocw-wayland.jpg) |
| 07:25:19 | [072519-527df1fc-dirty-shot-wayland-newkit-workshop-stand.jpg](072519-527df1fc-dirty-shot-wayland-newkit-workshop-stand.jpg) |
| 07:25:53 | [072553-527df1fc-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg](072553-527df1fc-dirty-shot-wayland-newkit-kaiserstuhl-vineyards.jpg) |
| 07:26:22 | [072622-527df1fc-dirty-shot-wayland-newkit-freiburg-dreisam.jpg](072622-527df1fc-dirty-shot-wayland-newkit-freiburg-dreisam.jpg) |
| 07:35:56 | [073556-scenes-newkit-1-newkit-mirror.jpg](073556-scenes-newkit-1-newkit-mirror.jpg) |
| 07:36:06 | [073606-scenes-newkit-1-newkit-mirror-left.jpg](073606-scenes-newkit-1-newkit-mirror-left.jpg) |
| 07:36:17 | [073617-scenes-newkit-1-newkit-mirror-right.jpg](073617-scenes-newkit-1-newkit-mirror-right.jpg) |
| 07:36:27 | [073627-scenes-newkit-1-newkit-mirror-back.jpg](073627-scenes-newkit-1-newkit-mirror-back.jpg) |
| 07:36:52 | [073652-scenes-newkit-1-newkit-bf-front.jpg](073652-scenes-newkit-1-newkit-bf-front.jpg) |
| 07:37:17 | [073717-scenes-newkit-1-newkit-bf-back.jpg](073717-scenes-newkit-1-newkit-bf-back.jpg) |
| 07:37:44 | [073744-scenes-newkit-1-newkit-bf-ride.jpg](073744-scenes-newkit-1-newkit-bf-ride.jpg) |
| 07:38:18 | [073818-scenes-newkit-1-newkit-bf-ride-video.jpg](073818-scenes-newkit-1-newkit-bf-ride-video.jpg) |
| 07:38:27 | [073827-scenes-newkit-1-newkit-bf-ride-video.mp4](073827-scenes-newkit-1-newkit-bf-ride-video.mp4) |
| 08:17:23 | [081723-aircraft-nose-after-airliner-twinjet-front.jpg](081723-aircraft-nose-after-airliner-twinjet-front.jpg) |
| 08:20:39 | [082039-aircraft-nose-before-airliner-twinjet-front.jpg](082039-aircraft-nose-before-airliner-twinjet-front.jpg) |
| 08:20:51 | [082051-aircraft-nose-after-airliner-twinjet-three-quarter.jpg](082051-aircraft-nose-after-airliner-twinjet-three-quarter.jpg) |
| 08:21:02 | [082102-aircraft-nose-before-airliner-twinjet-three-quarter.jpg](082102-aircraft-nose-before-airliner-twinjet-three-quarter.jpg) |
| 08:21:14 | [082114-aircraft-nose-after-airliner-twinjet-side.jpg](082114-aircraft-nose-after-airliner-twinjet-side.jpg) |
| 08:21:25 | [082125-aircraft-nose-before-airliner-twinjet-side.jpg](082125-aircraft-nose-before-airliner-twinjet-side.jpg) |
| 08:21:36 | [082136-scenes-gear-air-gear-tenerife-takeoff-video.jpg](082136-scenes-gear-air-gear-tenerife-takeoff-video.jpg) |
| 08:21:37 | [082137-aircraft-nose-after-airliner-twinjet-split-winglet-front.jpg](082137-aircraft-nose-after-airliner-twinjet-split-winglet-front.jpg) |
| 08:21:49 | [082149-aircraft-nose-before-airliner-twinjet-split-winglet-front.jpg](082149-aircraft-nose-before-airliner-twinjet-split-winglet-front.jpg) |
| 08:22:00 | [082200-aircraft-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg](082200-aircraft-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:22:00 | [082200-scenes-gear-air-gear-tenerife-takeoff-video.mp4](082200-scenes-gear-air-gear-tenerife-takeoff-video.mp4) |
| 08:22:12 | [082212-aircraft-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg](082212-aircraft-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:22:23 | [082223-aircraft-nose-after-airliner-twinjet-split-winglet-side.jpg](082223-aircraft-nose-after-airliner-twinjet-split-winglet-side.jpg) |
| 08:22:35 | [082235-aircraft-nose-before-airliner-twinjet-split-winglet-side.jpg](082235-aircraft-nose-before-airliner-twinjet-split-winglet-side.jpg) |
| 08:23:18 | [082318-scenes-gear-air-gear-tenerife-landing-video.jpg](082318-scenes-gear-air-gear-tenerife-landing-video.jpg) |
| 08:23:46 | [082346-scenes-gear-air-gear-tenerife-landing-video.mp4](082346-scenes-gear-air-gear-tenerife-landing-video.mp4) |
| 08:26:13 | [082613-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg](082613-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg) |
| 08:26:37 | [082637-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4](082637-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4) |
| 08:28:31 | [082831-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.jpg](082831-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.jpg) |
| 08:28:55 | [082855-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.mp4](082855-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.mp4) |
| 08:29:57 | [082957-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg](082957-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg) |
| 08:30:09 | [083009-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4](083009-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4) |
| 08:30:59 | [083059-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.jpg](083059-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.jpg) |
| 08:31:11 | [083111-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.mp4](083111-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.mp4) |
| 08:32:12 | [083212-newkit2-studio-side.jpg](083212-newkit2-studio-side.jpg) |
| 08:32:13 | [083213-aircraft-nose-after-airliner-twinjet-front.jpg](083213-aircraft-nose-after-airliner-twinjet-front.jpg) |
| 08:32:24 | [083224-newkit2-studio-unicorn.jpg](083224-newkit2-studio-unicorn.jpg) |
| 08:32:25 | [083225-aircraft-nose-before-airliner-twinjet-front.jpg](083225-aircraft-nose-before-airliner-twinjet-front.jpg) |
| 08:32:35 | [083235-newkit2-studio-front34.jpg](083235-newkit2-studio-front34.jpg) |
| 08:32:36 | [083236-aircraft-nose-after-airliner-twinjet-three-quarter.jpg](083236-aircraft-nose-after-airliner-twinjet-three-quarter.jpg) |
| 08:32:46 | [083246-newkit2-studio-drive-side.jpg](083246-newkit2-studio-drive-side.jpg) |
| 08:32:48 | [083248-aircraft-nose-before-airliner-twinjet-three-quarter.jpg](083248-aircraft-nose-before-airliner-twinjet-three-quarter.jpg) |
| 08:32:58 | [083258-newkit2-studio-hotspots.jpg](083258-newkit2-studio-hotspots.jpg) |
| 08:33:00 | [083300-aircraft-nose-after-airliner-twinjet-side.jpg](083300-aircraft-nose-after-airliner-twinjet-side.jpg) |
| 08:33:12 | [083312-aircraft-nose-before-airliner-twinjet-side.jpg](083312-aircraft-nose-before-airliner-twinjet-side.jpg) |
| 08:33:24 | [083324-aircraft-nose-after-airliner-twinjet-split-winglet-front.jpg](083324-aircraft-nose-after-airliner-twinjet-split-winglet-front.jpg) |
| 08:33:37 | [083337-aircraft-nose-before-airliner-twinjet-split-winglet-front.jpg](083337-aircraft-nose-before-airliner-twinjet-split-winglet-front.jpg) |
| 08:33:48 | [083348-aircraft-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg](083348-aircraft-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:34:00 | [083400-aircraft-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg](083400-aircraft-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:34:12 | [083412-aircraft-nose-after-airliner-twinjet-split-winglet-side.jpg](083412-aircraft-nose-after-airliner-twinjet-split-winglet-side.jpg) |
| 08:34:24 | [083424-aircraft-nose-before-airliner-twinjet-split-winglet-side.jpg](083424-aircraft-nose-before-airliner-twinjet-split-winglet-side.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-after-airliner-twinjet-front.jpg](083451-aircraft-nose-nose-after-airliner-twinjet-front.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-after-airliner-twinjet-three-quarter.jpg](083451-aircraft-nose-nose-after-airliner-twinjet-three-quarter.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-before-after-airliner-twinjet-front.jpg](083451-aircraft-nose-nose-before-after-airliner-twinjet-front.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-before-after-airliner-twinjet-three-quarter.jpg](083451-aircraft-nose-nose-before-after-airliner-twinjet-three-quarter.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-before-airliner-twinjet-front.jpg](083451-aircraft-nose-nose-before-airliner-twinjet-front.jpg) |
| 08:34:51 | [083451-aircraft-nose-nose-before-airliner-twinjet-three-quarter.jpg](083451-aircraft-nose-nose-before-airliner-twinjet-three-quarter.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-after-airliner-twinjet-side.jpg](083452-aircraft-nose-nose-after-airliner-twinjet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-front.jpg](083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-front.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-side.jpg](083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg](083452-aircraft-nose-nose-after-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-after-airliner-twinjet-side.jpg](083452-aircraft-nose-nose-before-after-airliner-twinjet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-front.jpg](083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-front.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-side.jpg](083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-three-quarter.jpg](083452-aircraft-nose-nose-before-after-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-airliner-twinjet-side.jpg](083452-aircraft-nose-nose-before-airliner-twinjet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-front.jpg](083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-front.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-side.jpg](083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-side.jpg) |
| 08:34:52 | [083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg](083452-aircraft-nose-nose-before-airliner-twinjet-split-winglet-three-quarter.jpg) |
| 08:38:24 | [083824-scenes-gear-air-gear-tenerife-takeoff-video.jpg](083824-scenes-gear-air-gear-tenerife-takeoff-video.jpg) |
| 08:39:01 | [083901-scenes-gear-air-gear-tenerife-takeoff-video.mp4](083901-scenes-gear-air-gear-tenerife-takeoff-video.mp4) |
| 08:40:01 | [084001-scenes-gear-air-gear-tenerife-landing-video.jpg](084001-scenes-gear-air-gear-tenerife-landing-video.jpg) |
| 08:40:30 | [084030-scenes-gear-air-gear-tenerife-landing-video.mp4](084030-scenes-gear-air-gear-tenerife-landing-video.mp4) |
| 08:42:20 | [084220-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg](084220-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg) |
| 08:42:53 | [084253-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4](084253-scenes-rotor-60fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4) |
| 08:44:18 | [084418-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.jpg](084418-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.jpg) |
| 08:44:43 | [084443-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.mp4](084443-scenes-rotor-60fps-air-rotor-tenerife-helicopter-light-video.mp4) |
| 08:46:11 | [084611-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg](084611-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.jpg) |
| 08:46:53 | [084653-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4](084653-scenes-rotor-30fps-air-rotor-tenerife-helicopter-medium-spool-video.mp4) |
| 08:47:34 | [084734-faces-before-face-a-bare.jpg](084734-faces-before-face-a-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-a-front.jpg](084734-faces-before-face-a-front.jpg) |
| 08:47:34 | [084734-faces-before-face-a-side.jpg](084734-faces-before-face-a-side.jpg) |
| 08:47:34 | [084734-faces-before-face-a-threeq.jpg](084734-faces-before-face-a-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-b-bare.jpg](084734-faces-before-face-b-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-b-front.jpg](084734-faces-before-face-b-front.jpg) |
| 08:47:34 | [084734-faces-before-face-b-side.jpg](084734-faces-before-face-b-side.jpg) |
| 08:47:34 | [084734-faces-before-face-b-threeq.jpg](084734-faces-before-face-b-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-c-bare.jpg](084734-faces-before-face-c-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-c-front.jpg](084734-faces-before-face-c-front.jpg) |
| 08:47:34 | [084734-faces-before-face-c-side.jpg](084734-faces-before-face-c-side.jpg) |
| 08:47:34 | [084734-faces-before-face-c-threeq.jpg](084734-faces-before-face-c-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-d-bare.jpg](084734-faces-before-face-d-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-d-front.jpg](084734-faces-before-face-d-front.jpg) |
| 08:47:34 | [084734-faces-before-face-d-side.jpg](084734-faces-before-face-d-side.jpg) |
| 08:47:34 | [084734-faces-before-face-d-threeq.jpg](084734-faces-before-face-d-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-e-bare.jpg](084734-faces-before-face-e-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-e-front.jpg](084734-faces-before-face-e-front.jpg) |
| 08:47:34 | [084734-faces-before-face-e-side.jpg](084734-faces-before-face-e-side.jpg) |
| 08:47:34 | [084734-faces-before-face-e-threeq.jpg](084734-faces-before-face-e-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-f-bare.jpg](084734-faces-before-face-f-bare.jpg) |
| 08:47:34 | [084734-faces-before-face-f-front.jpg](084734-faces-before-face-f-front.jpg) |
| 08:47:34 | [084734-faces-before-face-f-side.jpg](084734-faces-before-face-f-side.jpg) |
| 08:47:34 | [084734-faces-before-face-f-threeq.jpg](084734-faces-before-face-f-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-g-front.jpg](084734-faces-before-face-g-front.jpg) |
| 08:47:34 | [084734-faces-before-face-g-side.jpg](084734-faces-before-face-g-side.jpg) |
| 08:47:34 | [084734-faces-before-face-g-threeq.jpg](084734-faces-before-face-g-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-h-front.jpg](084734-faces-before-face-h-front.jpg) |
| 08:47:34 | [084734-faces-before-face-h-side.jpg](084734-faces-before-face-h-side.jpg) |
| 08:47:34 | [084734-faces-before-face-h-threeq.jpg](084734-faces-before-face-h-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-i-front.jpg](084734-faces-before-face-i-front.jpg) |
| 08:47:34 | [084734-faces-before-face-i-side.jpg](084734-faces-before-face-i-side.jpg) |
| 08:47:34 | [084734-faces-before-face-i-threeq.jpg](084734-faces-before-face-i-threeq.jpg) |
| 08:47:34 | [084734-faces-before-face-ride.jpg](084734-faces-before-face-ride.jpg) |
| 08:48:12 | [084812-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.jpg](084812-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.jpg) |
| 08:48:37 | [084837-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.mp4](084837-scenes-rotor-30fps-air-rotor-tenerife-helicopter-light-video.mp4) |
| 09:03:36 | [090336-scenes-newkit-2-newkit-mirror.jpg](090336-scenes-newkit-2-newkit-mirror.jpg) |
| 09:03:47 | [090347-scenes-newkit-2-newkit-mirror-left.jpg](090347-scenes-newkit-2-newkit-mirror-left.jpg) |
| 09:03:57 | [090357-scenes-newkit-2-newkit-mirror-right.jpg](090357-scenes-newkit-2-newkit-mirror-right.jpg) |
| 09:04:08 | [090408-scenes-newkit-2-newkit-mirror-back.jpg](090408-scenes-newkit-2-newkit-mirror-back.jpg) |
| 09:04:39 | [090439-scenes-newkit-2-newkit-bf-front.jpg](090439-scenes-newkit-2-newkit-bf-front.jpg) |
| 09:05:09 | [090509-scenes-newkit-2-newkit-bf-back.jpg](090509-scenes-newkit-2-newkit-bf-back.jpg) |
| 09:05:36 | [090536-scenes-newkit-2-newkit-bf-ride.jpg](090536-scenes-newkit-2-newkit-bf-ride.jpg) |
| 09:21:43 | [092143-aeb50f01-dirty-shot-wayland-neck-fix-a-side.jpg](092143-aeb50f01-dirty-shot-wayland-neck-fix-a-side.jpg) |
| 09:21:54 | [092154-aeb50f01-dirty-shot-wayland-neck-fix-a-back.jpg](092154-aeb50f01-dirty-shot-wayland-neck-fix-a-back.jpg) |
| 09:22:06 | [092206-aeb50f01-dirty-shot-wayland-neck-fix-a-front.jpg](092206-aeb50f01-dirty-shot-wayland-neck-fix-a-front.jpg) |
| 09:22:17 | [092217-aeb50f01-dirty-shot-wayland-neck-fix-b-side.jpg](092217-aeb50f01-dirty-shot-wayland-neck-fix-b-side.jpg) |
| 09:22:28 | [092228-aeb50f01-dirty-shot-wayland-neck-fix-b-back.jpg](092228-aeb50f01-dirty-shot-wayland-neck-fix-b-back.jpg) |
| 09:22:30 | [092230-9410348a-dirty-shot-wayland-face-a-front.jpg](092230-9410348a-dirty-shot-wayland-face-a-front.jpg) |
| 09:22:40 | [092240-aeb50f01-dirty-shot-wayland-neck-fix-b-front.jpg](092240-aeb50f01-dirty-shot-wayland-neck-fix-b-front.jpg) |
| 09:22:42 | [092242-9410348a-dirty-shot-wayland-face-a-threeq.jpg](092242-9410348a-dirty-shot-wayland-face-a-threeq.jpg) |
| 09:22:51 | [092251-aeb50f01-dirty-shot-wayland-neck-fix-c-side.jpg](092251-aeb50f01-dirty-shot-wayland-neck-fix-c-side.jpg) |
| 09:22:53 | [092253-9410348a-dirty-shot-wayland-face-a-side.jpg](092253-9410348a-dirty-shot-wayland-face-a-side.jpg) |
| 09:23:03 | [092303-aeb50f01-dirty-shot-wayland-neck-fix-c-back.jpg](092303-aeb50f01-dirty-shot-wayland-neck-fix-c-back.jpg) |
| 09:23:05 | [092305-9410348a-dirty-shot-wayland-face-b-front.jpg](092305-9410348a-dirty-shot-wayland-face-b-front.jpg) |
| 09:23:14 | [092314-aeb50f01-dirty-shot-wayland-neck-fix-c-front.jpg](092314-aeb50f01-dirty-shot-wayland-neck-fix-c-front.jpg) |
| 09:23:16 | [092316-9410348a-dirty-shot-wayland-face-b-threeq.jpg](092316-9410348a-dirty-shot-wayland-face-b-threeq.jpg) |
| 09:23:25 | [092325-aeb50f01-dirty-shot-wayland-neck-fix-d-side.jpg](092325-aeb50f01-dirty-shot-wayland-neck-fix-d-side.jpg) |
| 09:23:28 | [092328-9410348a-dirty-shot-wayland-face-b-side.jpg](092328-9410348a-dirty-shot-wayland-face-b-side.jpg) |
| 09:23:37 | [092337-aeb50f01-dirty-shot-wayland-neck-fix-d-back.jpg](092337-aeb50f01-dirty-shot-wayland-neck-fix-d-back.jpg) |
| 09:23:39 | [092339-9410348a-dirty-shot-wayland-face-c-front.jpg](092339-9410348a-dirty-shot-wayland-face-c-front.jpg) |
| 09:23:48 | [092348-aeb50f01-dirty-shot-wayland-neck-fix-d-front.jpg](092348-aeb50f01-dirty-shot-wayland-neck-fix-d-front.jpg) |
| 09:23:51 | [092351-9410348a-dirty-shot-wayland-face-c-threeq.jpg](092351-9410348a-dirty-shot-wayland-face-c-threeq.jpg) |
| 09:24:02 | [092402-9410348a-dirty-shot-wayland-face-c-side.jpg](092402-9410348a-dirty-shot-wayland-face-c-side.jpg) |
| 09:24:02 | [092402-aeb50f01-dirty-shot-wayland-neck-fix-ride.jpg](092402-aeb50f01-dirty-shot-wayland-neck-fix-ride.jpg) |
| 09:24:13 | [092413-9410348a-dirty-shot-wayland-face-d-front.jpg](092413-9410348a-dirty-shot-wayland-face-d-front.jpg) |
| 09:24:13 | [092413-aeb50f01-dirty-shot-wayland-neck-pos-hoods-side.jpg](092413-aeb50f01-dirty-shot-wayland-neck-pos-hoods-side.jpg) |
| 09:24:25 | [092425-9410348a-dirty-shot-wayland-face-d-threeq.jpg](092425-9410348a-dirty-shot-wayland-face-d-threeq.jpg) |
| 09:24:25 | [092425-aeb50f01-dirty-shot-wayland-neck-pos-hoods-front.jpg](092425-aeb50f01-dirty-shot-wayland-neck-pos-hoods-front.jpg) |
| 09:24:36 | [092436-9410348a-dirty-shot-wayland-face-d-side.jpg](092436-9410348a-dirty-shot-wayland-face-d-side.jpg) |
| 09:24:36 | [092436-aeb50f01-dirty-shot-wayland-neck-pos-drops-side.jpg](092436-aeb50f01-dirty-shot-wayland-neck-pos-drops-side.jpg) |
| 09:24:47 | [092447-9410348a-dirty-shot-wayland-face-e-front.jpg](092447-9410348a-dirty-shot-wayland-face-e-front.jpg) |
| 09:24:48 | [092448-aeb50f01-dirty-shot-wayland-neck-pos-drops-front.jpg](092448-aeb50f01-dirty-shot-wayland-neck-pos-drops-front.jpg) |
| 09:24:58 | [092458-9410348a-dirty-shot-wayland-face-e-threeq.jpg](092458-9410348a-dirty-shot-wayland-face-e-threeq.jpg) |
| 09:24:59 | [092459-aeb50f01-dirty-shot-wayland-neck-pos-tops-side.jpg](092459-aeb50f01-dirty-shot-wayland-neck-pos-tops-side.jpg) |
| 09:25:10 | [092510-9410348a-dirty-shot-wayland-face-e-side.jpg](092510-9410348a-dirty-shot-wayland-face-e-side.jpg) |
| 09:25:10 | [092510-aeb50f01-dirty-shot-wayland-neck-pos-tops-front.jpg](092510-aeb50f01-dirty-shot-wayland-neck-pos-tops-front.jpg) |
| 09:25:21 | [092521-9410348a-dirty-shot-wayland-face-f-front.jpg](092521-9410348a-dirty-shot-wayland-face-f-front.jpg) |
| 09:25:22 | [092522-aeb50f01-dirty-shot-wayland-neck-pos-aero-side.jpg](092522-aeb50f01-dirty-shot-wayland-neck-pos-aero-side.jpg) |
| 09:25:32 | [092532-9410348a-dirty-shot-wayland-face-f-threeq.jpg](092532-9410348a-dirty-shot-wayland-face-f-threeq.jpg) |
| 09:25:33 | [092533-aeb50f01-dirty-shot-wayland-neck-pos-aero-front.jpg](092533-aeb50f01-dirty-shot-wayland-neck-pos-aero-front.jpg) |
| 09:25:43 | [092543-9410348a-dirty-shot-wayland-face-f-side.jpg](092543-9410348a-dirty-shot-wayland-face-f-side.jpg) |
| 09:25:45 | [092545-aeb50f01-dirty-shot-wayland-neck-pos-upright-side.jpg](092545-aeb50f01-dirty-shot-wayland-neck-pos-upright-side.jpg) |
| 09:25:55 | [092555-9410348a-dirty-shot-wayland-face-g-front.jpg](092555-9410348a-dirty-shot-wayland-face-g-front.jpg) |
| 09:25:56 | [092556-aeb50f01-dirty-shot-wayland-neck-pos-upright-front.jpg](092556-aeb50f01-dirty-shot-wayland-neck-pos-upright-front.jpg) |
| 09:26:06 | [092606-9410348a-dirty-shot-wayland-face-g-threeq.jpg](092606-9410348a-dirty-shot-wayland-face-g-threeq.jpg) |
| 09:26:06 | [092606-aeb50f01-dirty-shot-wayland-handfix-road-hoods-out.jpg](092606-aeb50f01-dirty-shot-wayland-handfix-road-hoods-out.jpg) |
| 09:26:17 | [092617-9410348a-dirty-shot-wayland-face-g-side.jpg](092617-9410348a-dirty-shot-wayland-face-g-side.jpg) |
| 09:26:17 | [092617-aeb50f01-dirty-shot-wayland-handfix-road-hoods-top.jpg](092617-aeb50f01-dirty-shot-wayland-handfix-road-hoods-top.jpg) |
| 09:26:27 | [092627-aeb50f01-dirty-shot-wayland-handfix-road-handshake-out.jpg](092627-aeb50f01-dirty-shot-wayland-handfix-road-handshake-out.jpg) |
| 09:26:29 | [092629-9410348a-dirty-shot-wayland-face-h-front.jpg](092629-9410348a-dirty-shot-wayland-face-h-front.jpg) |
| 09:26:38 | [092638-aeb50f01-dirty-shot-wayland-handfix-road-handshake-top.jpg](092638-aeb50f01-dirty-shot-wayland-handfix-road-handshake-top.jpg) |
| 09:26:40 | [092640-9410348a-dirty-shot-wayland-face-h-threeq.jpg](092640-9410348a-dirty-shot-wayland-face-h-threeq.jpg) |
| 09:26:48 | [092648-aeb50f01-dirty-shot-wayland-handfix-road-drops-out.jpg](092648-aeb50f01-dirty-shot-wayland-handfix-road-drops-out.jpg) |
| 09:26:51 | [092651-9410348a-dirty-shot-wayland-face-h-side.jpg](092651-9410348a-dirty-shot-wayland-face-h-side.jpg) |
| 09:26:59 | [092659-aeb50f01-dirty-shot-wayland-handfix-road-drops-top.jpg](092659-aeb50f01-dirty-shot-wayland-handfix-road-drops-top.jpg) |
| 09:27:02 | [092702-9410348a-dirty-shot-wayland-face-i-front.jpg](092702-9410348a-dirty-shot-wayland-face-i-front.jpg) |
| 09:27:09 | [092709-aeb50f01-dirty-shot-wayland-handfix-road-tops-out.jpg](092709-aeb50f01-dirty-shot-wayland-handfix-road-tops-out.jpg) |
| 09:27:13 | [092713-9410348a-dirty-shot-wayland-face-i-threeq.jpg](092713-9410348a-dirty-shot-wayland-face-i-threeq.jpg) |
| 09:27:19 | [092719-aeb50f01-dirty-shot-wayland-handfix-road-tops-top.jpg](092719-aeb50f01-dirty-shot-wayland-handfix-road-tops-top.jpg) |
| 09:27:24 | [092724-9410348a-dirty-shot-wayland-face-i-side.jpg](092724-9410348a-dirty-shot-wayland-face-i-side.jpg) |
| 09:27:30 | [092730-aeb50f01-dirty-shot-wayland-handfix-tt-extensions-out.jpg](092730-aeb50f01-dirty-shot-wayland-handfix-tt-extensions-out.jpg) |
| 09:27:36 | [092736-9410348a-dirty-shot-wayland-face-a-bare.jpg](092736-9410348a-dirty-shot-wayland-face-a-bare.jpg) |
| 09:27:40 | [092740-aeb50f01-dirty-shot-wayland-handfix-tt-extensions-top.jpg](092740-aeb50f01-dirty-shot-wayland-handfix-tt-extensions-top.jpg) |
| 09:27:47 | [092747-9410348a-dirty-shot-wayland-face-b-bare.jpg](092747-9410348a-dirty-shot-wayland-face-b-bare.jpg) |
| 09:27:51 | [092751-aeb50f01-dirty-shot-wayland-handfix-tt-basebar-out.jpg](092751-aeb50f01-dirty-shot-wayland-handfix-tt-basebar-out.jpg) |
| 09:27:58 | [092758-9410348a-dirty-shot-wayland-face-c-bare.jpg](092758-9410348a-dirty-shot-wayland-face-c-bare.jpg) |
| 09:28:01 | [092801-aeb50f01-dirty-shot-wayland-handfix-tt-basebar-top.jpg](092801-aeb50f01-dirty-shot-wayland-handfix-tt-basebar-top.jpg) |
| 09:28:09 | [092809-9410348a-dirty-shot-wayland-face-d-bare.jpg](092809-9410348a-dirty-shot-wayland-face-d-bare.jpg) |
| 09:28:11 | [092811-aeb50f01-dirty-shot-wayland-handfix-mtb-grips-out.jpg](092811-aeb50f01-dirty-shot-wayland-handfix-mtb-grips-out.jpg) |
| 09:28:20 | [092820-9410348a-dirty-shot-wayland-face-e-bare.jpg](092820-9410348a-dirty-shot-wayland-face-e-bare.jpg) |
| 09:28:22 | [092822-aeb50f01-dirty-shot-wayland-handfix-mtb-grips-top.jpg](092822-aeb50f01-dirty-shot-wayland-handfix-mtb-grips-top.jpg) |
| 09:28:30 | [092830-9410348a-dirty-shot-wayland-face-f-bare.jpg](092830-9410348a-dirty-shot-wayland-face-f-bare.jpg) |
| 09:28:32 | [092832-aeb50f01-dirty-shot-wayland-handfix-gravel-hoods-out.jpg](092832-aeb50f01-dirty-shot-wayland-handfix-gravel-hoods-out.jpg) |
| 09:28:43 | [092843-aeb50f01-dirty-shot-wayland-handfix-gravel-hoods-top.jpg](092843-aeb50f01-dirty-shot-wayland-handfix-gravel-hoods-top.jpg) |
| 09:28:45 | [092845-9410348a-dirty-shot-wayland-face-ride.jpg](092845-9410348a-dirty-shot-wayland-face-ride.jpg) |
| 09:28:53 | [092853-aeb50f01-dirty-shot-wayland-handfix-gravel-drops-out.jpg](092853-aeb50f01-dirty-shot-wayland-handfix-gravel-drops-out.jpg) |
| 09:29:04 | [092904-aeb50f01-dirty-shot-wayland-handfix-gravel-drops-top.jpg](092904-aeb50f01-dirty-shot-wayland-handfix-gravel-drops-top.jpg) |
| 09:38:59 | [093859-a9ea2d72-shot-wayland-newkit-freiburg-dreisam.jpg](093859-a9ea2d72-shot-wayland-newkit-freiburg-dreisam.jpg) |
| 09:39:28 | [093928-scenes-air-mix-1-air-mix-gliders.jpg](093928-scenes-air-mix-1-air-mix-gliders.jpg) |
| 09:40:00 | [094000-scenes-air-mix-1-air-mix-balloon.jpg](094000-scenes-air-mix-1-air-mix-balloon.jpg) |
| 09:40:32 | [094032-scenes-air-mix-1-air-mix-sky.jpg](094032-scenes-air-mix-1-air-mix-sky.jpg) |
| 09:41:04 | [094104-scenes-air-mix-1-air-mix-status.jpg](094104-scenes-air-mix-1-air-mix-status.jpg) |
| 09:46:01 | [094601-a9ea2d72-shot-ocw.jpg](094601-a9ea2d72-shot-ocw.jpg) |
| 09:46:11 | [094611-a9ea2d72-shot-wayland-ocw-wayland.jpg](094611-a9ea2d72-shot-wayland-ocw-wayland.jpg) |
| 09:52:29 | [095229-folding-bike-scenes-folding-freiburg-autumn.jpg](095229-folding-bike-scenes-folding-freiburg-autumn.jpg) |
| 09:52:59 | [095259-folding-bike-scenes-folding-freiburg-front.jpg](095259-folding-bike-scenes-folding-freiburg-front.jpg) |
| 09:53:33 | [095333-folding-bike-scenes-folding-freiburg-video.jpg](095333-folding-bike-scenes-folding-freiburg-video.jpg) |
| 09:53:41 | [095341-folding-bike-scenes-folding-freiburg-video.mp4](095341-folding-bike-scenes-folding-freiburg-video.mp4) |
| 09:53:53 | [095353-folding-bike-scenes-folding-workshop-stand.jpg](095353-folding-bike-scenes-folding-workshop-stand.jpg) |
| 09:54:36 | [095436-9410348a-dirty-shot-wayland-face-a-front.jpg](095436-9410348a-dirty-shot-wayland-face-a-front.jpg) |
| 09:54:48 | [095448-9410348a-dirty-shot-wayland-face-a-threeq.jpg](095448-9410348a-dirty-shot-wayland-face-a-threeq.jpg) |
| 09:55:00 | [095500-9410348a-dirty-shot-wayland-face-a-side.jpg](095500-9410348a-dirty-shot-wayland-face-a-side.jpg) |
| 09:55:11 | [095511-9410348a-dirty-shot-wayland-face-b-front.jpg](095511-9410348a-dirty-shot-wayland-face-b-front.jpg) |
| 09:55:22 | [095522-9410348a-dirty-shot-wayland-face-b-threeq.jpg](095522-9410348a-dirty-shot-wayland-face-b-threeq.jpg) |
| 09:55:33 | [095533-9410348a-dirty-shot-wayland-face-b-side.jpg](095533-9410348a-dirty-shot-wayland-face-b-side.jpg) |
| 09:55:44 | [095544-9410348a-dirty-shot-wayland-face-c-front.jpg](095544-9410348a-dirty-shot-wayland-face-c-front.jpg) |
| 09:55:56 | [095556-9410348a-dirty-shot-wayland-face-c-threeq.jpg](095556-9410348a-dirty-shot-wayland-face-c-threeq.jpg) |
| 09:56:06 | [095606-9410348a-dirty-shot-wayland-face-c-side.jpg](095606-9410348a-dirty-shot-wayland-face-c-side.jpg) |
| 09:56:17 | [095617-9410348a-dirty-shot-wayland-face-d-front.jpg](095617-9410348a-dirty-shot-wayland-face-d-front.jpg) |
| 09:56:28 | [095628-9410348a-dirty-shot-wayland-face-d-threeq.jpg](095628-9410348a-dirty-shot-wayland-face-d-threeq.jpg) |
| 09:56:38 | [095638-9410348a-dirty-shot-wayland-face-d-side.jpg](095638-9410348a-dirty-shot-wayland-face-d-side.jpg) |
| 09:56:50 | [095650-9410348a-dirty-shot-wayland-face-e-front.jpg](095650-9410348a-dirty-shot-wayland-face-e-front.jpg) |
| 09:57:00 | [095700-9410348a-dirty-shot-wayland-face-e-threeq.jpg](095700-9410348a-dirty-shot-wayland-face-e-threeq.jpg) |
| 09:57:11 | [095711-9410348a-dirty-shot-wayland-face-e-side.jpg](095711-9410348a-dirty-shot-wayland-face-e-side.jpg) |
| 09:57:22 | [095722-9410348a-dirty-shot-wayland-face-f-front.jpg](095722-9410348a-dirty-shot-wayland-face-f-front.jpg) |
| 09:57:33 | [095733-9410348a-dirty-shot-wayland-face-f-threeq.jpg](095733-9410348a-dirty-shot-wayland-face-f-threeq.jpg) |
| 09:57:44 | [095744-9410348a-dirty-shot-wayland-face-f-side.jpg](095744-9410348a-dirty-shot-wayland-face-f-side.jpg) |
| 09:57:55 | [095755-9410348a-dirty-shot-wayland-face-g-front.jpg](095755-9410348a-dirty-shot-wayland-face-g-front.jpg) |
| 09:58:05 | [095805-9410348a-dirty-shot-wayland-face-g-threeq.jpg](095805-9410348a-dirty-shot-wayland-face-g-threeq.jpg) |
| 09:58:16 | [095816-9410348a-dirty-shot-wayland-face-g-side.jpg](095816-9410348a-dirty-shot-wayland-face-g-side.jpg) |
| 09:58:18 | [095818-plants-check-before-pictures-plants-road-vella-cg2.jpg](095818-plants-check-before-pictures-plants-road-vella-cg2.jpg) |
| 09:58:27 | [095827-9410348a-dirty-shot-wayland-face-h-front.jpg](095827-9410348a-dirty-shot-wayland-face-h-front.jpg) |
| 09:58:35 | [095835-plants-check-before-pictures-plants-road-vella-fir.jpg](095835-plants-check-before-pictures-plants-road-vella-fir.jpg) |
| 09:58:37 | [095837-9410348a-dirty-shot-wayland-face-h-threeq.jpg](095837-9410348a-dirty-shot-wayland-face-h-threeq.jpg) |
| 09:58:48 | [095848-9410348a-dirty-shot-wayland-face-h-side.jpg](095848-9410348a-dirty-shot-wayland-face-h-side.jpg) |
| 09:58:53 | [095853-plants-check-before-pictures-plants-road-escaldes.jpg](095853-plants-check-before-pictures-plants-road-escaldes.jpg) |
| 09:58:59 | [095859-9410348a-dirty-shot-wayland-face-i-front.jpg](095859-9410348a-dirty-shot-wayland-face-i-front.jpg) |
| 09:59:10 | [095910-9410348a-dirty-shot-wayland-face-i-threeq.jpg](095910-9410348a-dirty-shot-wayland-face-i-threeq.jpg) |
| 09:59:10 | [095910-plants-check-before-pictures-plants-road-forest-edge.jpg](095910-plants-check-before-pictures-plants-road-forest-edge.jpg) |
| 09:59:20 | [095920-9410348a-dirty-shot-wayland-face-i-side.jpg](095920-9410348a-dirty-shot-wayland-face-i-side.jpg) |
| 09:59:31 | [095931-9410348a-dirty-shot-wayland-face-a-bare.jpg](095931-9410348a-dirty-shot-wayland-face-a-bare.jpg) |
| 09:59:42 | [095942-9410348a-dirty-shot-wayland-face-b-bare.jpg](095942-9410348a-dirty-shot-wayland-face-b-bare.jpg) |
| 09:59:53 | [095953-9410348a-dirty-shot-wayland-face-c-bare.jpg](095953-9410348a-dirty-shot-wayland-face-c-bare.jpg) |
| 10:00:04 | [100004-9410348a-dirty-shot-wayland-face-d-bare.jpg](100004-9410348a-dirty-shot-wayland-face-d-bare.jpg) |
| 10:00:16 | [100016-9410348a-dirty-shot-wayland-face-e-bare.jpg](100016-9410348a-dirty-shot-wayland-face-e-bare.jpg) |
| 10:00:27 | [100027-9410348a-dirty-shot-wayland-face-f-bare.jpg](100027-9410348a-dirty-shot-wayland-face-f-bare.jpg) |
| 10:00:41 | [100041-9410348a-dirty-shot-wayland-face-ride.jpg](100041-9410348a-dirty-shot-wayland-face-ride.jpg) |
| 10:02:30 | [100230-folding-bike-studio-hotspots.jpg](100230-folding-bike-studio-hotspots.jpg) |
| 10:02:41 | [100241-folding-bike-studio-lod1.jpg](100241-folding-bike-studio-lod1.jpg) |
| 10:02:52 | [100252-folding-bike-studio-yaw30.jpg](100252-folding-bike-studio-yaw30.jpg) |
| 10:03:04 | [100304-folding-bike-studio-yaw60.jpg](100304-folding-bike-studio-yaw60.jpg) |
| 10:03:15 | [100315-folding-bike-studio-yaw120.jpg](100315-folding-bike-studio-yaw120.jpg) |
| 10:03:27 | [100327-folding-bike-studio-yaw150.jpg](100327-folding-bike-studio-yaw150.jpg) |
| 10:03:38 | [100338-folding-bike-studio-yaw210.jpg](100338-folding-bike-studio-yaw210.jpg) |
| 10:03:49 | [100349-folding-bike-studio-yaw240.jpg](100349-folding-bike-studio-yaw240.jpg) |
| 10:04:01 | [100401-folding-bike-studio-yaw300.jpg](100401-folding-bike-studio-yaw300.jpg) |
| 10:04:12 | [100412-folding-bike-studio-yaw330.jpg](100412-folding-bike-studio-yaw330.jpg) |
| 10:11:40 | [101140-folding-bike-smoke-527df1fc-dirty-shot-ocw.jpg](101140-folding-bike-smoke-527df1fc-dirty-shot-ocw.jpg) |
| 10:11:50 | [101150-folding-bike-smoke-527df1fc-dirty-shot-wayland-ocw-wayland.jpg](101150-folding-bike-smoke-527df1fc-dirty-shot-wayland-ocw-wayland.jpg) |
| 10:21:44 | [102144-plants-check-before-pictures-plants-road-vella-cg2.jpg](102144-plants-check-before-pictures-plants-road-vella-cg2.jpg) |
| 10:22:01 | [102201-plants-check-before-pictures-plants-road-vella-fir.jpg](102201-plants-check-before-pictures-plants-road-vella-fir.jpg) |
| 10:22:18 | [102218-plants-check-before-pictures-plants-road-escaldes.jpg](102218-plants-check-before-pictures-plants-road-escaldes.jpg) |
| 10:28:58 | [102858-scenes-newkit-3-newkit-bf-ride-video.jpg](102858-scenes-newkit-3-newkit-bf-ride-video.jpg) |
| 10:29:07 | [102907-scenes-newkit-3-newkit-bf-ride-video.mp4](102907-scenes-newkit-3-newkit-bf-ride-video.mp4) |
| 10:56:21 | [105621-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-evening-last.jpg](105621-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-evening-last.jpg) |
| 11:00:06 | [110006-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-morning-last.jpg](110006-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-morning-last.jpg) |
| 11:01:13 | [110113-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-evening-noshadowmaps-last.jpg](110113-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-evening-noshadowmaps-last.jpg) |
| 11:01:37 | [110137-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-sunset-vella-last.jpg](110137-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-sunset-vella-last.jpg) |
| 11:02:01 | [110201-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-sunset-vella-noshadowmaps-last.jpg](110201-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-sunset-vella-noshadowmaps-last.jpg) |
| 11:02:23 | [110223-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-morning-encamp-last.jpg](110223-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-morning-encamp-last.jpg) |
| 11:07:26 | [110726-9410348a-dirty-shot-wayland-face-a-front.jpg](110726-9410348a-dirty-shot-wayland-face-a-front.jpg) |
| 11:07:36 | [110736-9410348a-dirty-shot-wayland-face-a-threeq.jpg](110736-9410348a-dirty-shot-wayland-face-a-threeq.jpg) |
| 11:07:47 | [110747-9410348a-dirty-shot-wayland-face-a-side.jpg](110747-9410348a-dirty-shot-wayland-face-a-side.jpg) |
| 11:07:58 | [110758-9410348a-dirty-shot-wayland-face-b-front.jpg](110758-9410348a-dirty-shot-wayland-face-b-front.jpg) |
| 11:08:09 | [110809-9410348a-dirty-shot-wayland-face-b-threeq.jpg](110809-9410348a-dirty-shot-wayland-face-b-threeq.jpg) |
| 11:08:19 | [110819-9410348a-dirty-shot-wayland-face-b-side.jpg](110819-9410348a-dirty-shot-wayland-face-b-side.jpg) |
| 11:08:29 | [110829-9410348a-dirty-shot-wayland-face-c-front.jpg](110829-9410348a-dirty-shot-wayland-face-c-front.jpg) |
| 11:08:40 | [110840-9410348a-dirty-shot-wayland-face-c-threeq.jpg](110840-9410348a-dirty-shot-wayland-face-c-threeq.jpg) |
| 11:08:50 | [110850-9410348a-dirty-shot-wayland-face-c-side.jpg](110850-9410348a-dirty-shot-wayland-face-c-side.jpg) |
| 11:09:01 | [110901-9410348a-dirty-shot-wayland-face-d-front.jpg](110901-9410348a-dirty-shot-wayland-face-d-front.jpg) |
| 11:09:11 | [110911-9410348a-dirty-shot-wayland-face-d-threeq.jpg](110911-9410348a-dirty-shot-wayland-face-d-threeq.jpg) |
| 11:09:21 | [110921-9410348a-dirty-shot-wayland-face-d-side.jpg](110921-9410348a-dirty-shot-wayland-face-d-side.jpg) |
| 11:09:32 | [110932-9410348a-dirty-shot-wayland-face-e-front.jpg](110932-9410348a-dirty-shot-wayland-face-e-front.jpg) |
| 11:09:42 | [110942-9410348a-dirty-shot-wayland-face-e-threeq.jpg](110942-9410348a-dirty-shot-wayland-face-e-threeq.jpg) |
| 11:09:52 | [110952-9410348a-dirty-shot-wayland-face-e-side.jpg](110952-9410348a-dirty-shot-wayland-face-e-side.jpg) |
| 11:10:03 | [111003-9410348a-dirty-shot-wayland-face-f-front.jpg](111003-9410348a-dirty-shot-wayland-face-f-front.jpg) |
| 11:10:14 | [111014-9410348a-dirty-shot-wayland-face-f-threeq.jpg](111014-9410348a-dirty-shot-wayland-face-f-threeq.jpg) |
| 11:10:24 | [111024-9410348a-dirty-shot-wayland-face-f-side.jpg](111024-9410348a-dirty-shot-wayland-face-f-side.jpg) |
| 11:10:35 | [111035-9410348a-dirty-shot-wayland-face-g-front.jpg](111035-9410348a-dirty-shot-wayland-face-g-front.jpg) |
| 11:10:46 | [111046-9410348a-dirty-shot-wayland-face-g-threeq.jpg](111046-9410348a-dirty-shot-wayland-face-g-threeq.jpg) |
| 11:10:56 | [111056-9410348a-dirty-shot-wayland-face-g-side.jpg](111056-9410348a-dirty-shot-wayland-face-g-side.jpg) |
| 11:11:06 | [111106-9410348a-dirty-shot-wayland-face-h-front.jpg](111106-9410348a-dirty-shot-wayland-face-h-front.jpg) |
| 11:11:17 | [111117-9410348a-dirty-shot-wayland-face-h-threeq.jpg](111117-9410348a-dirty-shot-wayland-face-h-threeq.jpg) |
| 11:11:27 | [111127-9410348a-dirty-shot-wayland-face-h-side.jpg](111127-9410348a-dirty-shot-wayland-face-h-side.jpg) |
| 11:11:37 | [111137-9410348a-dirty-shot-wayland-face-i-front.jpg](111137-9410348a-dirty-shot-wayland-face-i-front.jpg) |
| 11:11:48 | [111148-9410348a-dirty-shot-wayland-face-i-threeq.jpg](111148-9410348a-dirty-shot-wayland-face-i-threeq.jpg) |
| 11:11:58 | [111158-9410348a-dirty-shot-wayland-face-i-side.jpg](111158-9410348a-dirty-shot-wayland-face-i-side.jpg) |
| 11:12:09 | [111209-9410348a-dirty-shot-wayland-face-a-bare.jpg](111209-9410348a-dirty-shot-wayland-face-a-bare.jpg) |
| 11:12:19 | [111219-9410348a-dirty-shot-wayland-face-b-bare.jpg](111219-9410348a-dirty-shot-wayland-face-b-bare.jpg) |
| 11:12:29 | [111229-9410348a-dirty-shot-wayland-face-c-bare.jpg](111229-9410348a-dirty-shot-wayland-face-c-bare.jpg) |
| 11:12:40 | [111240-9410348a-dirty-shot-wayland-face-d-bare.jpg](111240-9410348a-dirty-shot-wayland-face-d-bare.jpg) |
| 11:12:50 | [111250-9410348a-dirty-shot-wayland-face-e-bare.jpg](111250-9410348a-dirty-shot-wayland-face-e-bare.jpg) |
| 11:13:01 | [111301-9410348a-dirty-shot-wayland-face-f-bare.jpg](111301-9410348a-dirty-shot-wayland-face-f-bare.jpg) |
| 11:13:14 | [111314-9410348a-dirty-shot-wayland-face-ride.jpg](111314-9410348a-dirty-shot-wayland-face-ride.jpg) |
| 11:22:28 | [112228-scenes-tunnels-before-andorra-tunnel-carretera-general-3-997957646.jpg](112228-scenes-tunnels-before-andorra-tunnel-carretera-general-3-997957646.jpg) |
| 11:22:45 | [112245-scenes-tunnels-before-andorra-tunnel-carretera-general-3-6227097.jpg](112245-scenes-tunnels-before-andorra-tunnel-carretera-general-3-6227097.jpg) |
| 11:23:02 | [112302-scenes-tunnels-before-andorra-tunnel-t-nel-de-sant-antoni-6242756.jpg](112302-scenes-tunnels-before-andorra-tunnel-t-nel-de-sant-antoni-6242756.jpg) |
| 11:23:19 | [112319-scenes-tunnels-before-andorra-tunnel-t-nel-de-radio-andorra-124674263.jpg](112319-scenes-tunnels-before-andorra-tunnel-t-nel-de-radio-andorra-124674263.jpg) |
| 11:23:36 | [112336-scenes-tunnels-before-andorra-tunnel-carretera-de-prat-del-ruiders-24374064.jpg](112336-scenes-tunnels-before-andorra-tunnel-carretera-de-prat-del-ruiders-24374064.jpg) |
| 11:23:48 | [112348-scenes-tunnels-before-tunnel-ceiling-day.jpg](112348-scenes-tunnels-before-tunnel-ceiling-day.jpg) |
| 11:24:00 | [112400-scenes-tunnels-before-tunnel-portal-day.jpg](112400-scenes-tunnels-before-tunnel-portal-day.jpg) |
| 11:24:18 | [112418-scenes-tunnels-after-andorra-tunnel-carretera-general-3-997957646.jpg](112418-scenes-tunnels-after-andorra-tunnel-carretera-general-3-997957646.jpg) |
| 11:24:35 | [112435-scenes-tunnels-after-andorra-tunnel-carretera-general-3-6227097.jpg](112435-scenes-tunnels-after-andorra-tunnel-carretera-general-3-6227097.jpg) |
| 11:24:52 | [112452-scenes-tunnels-after-andorra-tunnel-t-nel-de-sant-antoni-6242756.jpg](112452-scenes-tunnels-after-andorra-tunnel-t-nel-de-sant-antoni-6242756.jpg) |
| 11:25:09 | [112509-scenes-tunnels-after-andorra-tunnel-t-nel-de-radio-andorra-124674263.jpg](112509-scenes-tunnels-after-andorra-tunnel-t-nel-de-radio-andorra-124674263.jpg) |
| 11:25:26 | [112526-scenes-tunnels-after-andorra-tunnel-carretera-de-prat-del-ruiders-24374064.jpg](112526-scenes-tunnels-after-andorra-tunnel-carretera-de-prat-del-ruiders-24374064.jpg) |
| 11:25:42 | [112542-scenes-tunnels-after-andorra-dos-valires-day.jpg](112542-scenes-tunnels-after-andorra-dos-valires-day.jpg) |
| 11:25:56 | [112556-scenes-tunnels-after-andorra-dos-valires-night.jpg](112556-scenes-tunnels-after-andorra-dos-valires-night.jpg) |
| 11:26:11 | [112611-scenes-tunnels-after-andorra-cg3-gallery-video.jpg](112611-scenes-tunnels-after-andorra-cg3-gallery-video.jpg) |
| 11:26:28 | [112628-scenes-tunnels-after-andorra-cg3-gallery-video.mp4](112628-scenes-tunnels-after-andorra-cg3-gallery-video.mp4) |
| 11:26:48 | [112648-scenes-tunnels-after-tunnel-video.jpg](112648-scenes-tunnels-after-tunnel-video.jpg) |
| 11:27:01 | [112701-terrain-shadow-evening-10000-before.jpg](112701-terrain-shadow-evening-10000-before.jpg) |
| 11:27:03 | [112703-terrain-shadow-evening-10000-after.jpg](112703-terrain-shadow-evening-10000-after.jpg) |
| 11:27:05 | [112705-scenes-tunnels-after-tunnel-video.mp4](112705-scenes-tunnels-after-tunnel-video.mp4) |
| 11:27:11 | [112711-terrain-shadow-evening-9500-before.jpg](112711-terrain-shadow-evening-9500-before.jpg) |
| 11:27:13 | [112713-terrain-shadow-evening-9500-after.jpg](112713-terrain-shadow-evening-9500-after.jpg) |
| 11:27:18 | [112718-scenes-tunnels-after-tunnel-ceiling-day.jpg](112718-scenes-tunnels-after-tunnel-ceiling-day.jpg) |
| 11:27:21 | [112721-terrain-shadow-evening-9000-before.jpg](112721-terrain-shadow-evening-9000-before.jpg) |
| 11:27:23 | [112723-terrain-shadow-evening-9000-after.jpg](112723-terrain-shadow-evening-9000-after.jpg) |
| 11:27:30 | [112730-scenes-tunnels-after-tunnel-ceiling-night.jpg](112730-scenes-tunnels-after-tunnel-ceiling-night.jpg) |
| 11:27:31 | [112731-terrain-shadow-evening-8500-before.jpg](112731-terrain-shadow-evening-8500-before.jpg) |
| 11:27:33 | [112733-terrain-shadow-evening-8500-after.jpg](112733-terrain-shadow-evening-8500-after.jpg) |
| 11:27:41 | [112741-terrain-shadow-evening-8000-before.jpg](112741-terrain-shadow-evening-8000-before.jpg) |
| 11:27:43 | [112743-scenes-tunnels-after-tunnel-portal-day.jpg](112743-scenes-tunnels-after-tunnel-portal-day.jpg) |
| 11:27:43 | [112743-terrain-shadow-evening-8000-after.jpg](112743-terrain-shadow-evening-8000-after.jpg) |
| 11:27:51 | [112751-terrain-shadow-evening-7500-before.jpg](112751-terrain-shadow-evening-7500-before.jpg) |
| 11:27:53 | [112753-terrain-shadow-evening-7500-after.jpg](112753-terrain-shadow-evening-7500-after.jpg) |
| 11:28:01 | [112801-terrain-shadow-evening-7000-before.jpg](112801-terrain-shadow-evening-7000-before.jpg) |
| 11:28:03 | [112803-terrain-shadow-evening-7000-after.jpg](112803-terrain-shadow-evening-7000-after.jpg) |
| 11:28:11 | [112811-terrain-shadow-evening-6500-before.jpg](112811-terrain-shadow-evening-6500-before.jpg) |
| 11:28:13 | [112813-terrain-shadow-evening-6500-after.jpg](112813-terrain-shadow-evening-6500-after.jpg) |
| 11:28:21 | [112821-terrain-shadow-evening-6000-before.jpg](112821-terrain-shadow-evening-6000-before.jpg) |
| 11:28:23 | [112823-terrain-shadow-evening-6000-after.jpg](112823-terrain-shadow-evening-6000-after.jpg) |
| 11:28:31 | [112831-terrain-shadow-evening-5500-before.jpg](112831-terrain-shadow-evening-5500-before.jpg) |
| 11:28:33 | [112833-terrain-shadow-evening-5500-after.jpg](112833-terrain-shadow-evening-5500-after.jpg) |
| 11:28:41 | [112841-terrain-shadow-evening-5000-before.jpg](112841-terrain-shadow-evening-5000-before.jpg) |
| 11:28:43 | [112843-terrain-shadow-evening-5000-after.jpg](112843-terrain-shadow-evening-5000-after.jpg) |
| 11:28:51 | [112851-terrain-shadow-evening-4500-before.jpg](112851-terrain-shadow-evening-4500-before.jpg) |
| 11:28:53 | [112853-terrain-shadow-evening-4500-after.jpg](112853-terrain-shadow-evening-4500-after.jpg) |
| 11:29:01 | [112901-terrain-shadow-evening-4000-before.jpg](112901-terrain-shadow-evening-4000-before.jpg) |
| 11:29:03 | [112903-terrain-shadow-evening-4000-after.jpg](112903-terrain-shadow-evening-4000-after.jpg) |
| 11:29:11 | [112911-terrain-shadow-evening-3500-before.jpg](112911-terrain-shadow-evening-3500-before.jpg) |
| 11:29:13 | [112913-terrain-shadow-evening-3500-after.jpg](112913-terrain-shadow-evening-3500-after.jpg) |
| 11:29:21 | [112921-terrain-shadow-evening-3000-before.jpg](112921-terrain-shadow-evening-3000-before.jpg) |
| 11:29:23 | [112923-terrain-shadow-evening-3000-after.jpg](112923-terrain-shadow-evening-3000-after.jpg) |
| 11:29:31 | [112931-terrain-shadow-evening-2500-before.jpg](112931-terrain-shadow-evening-2500-before.jpg) |
| 11:29:33 | [112933-terrain-shadow-evening-2500-after.jpg](112933-terrain-shadow-evening-2500-after.jpg) |
| 11:29:41 | [112941-terrain-shadow-evening-2000-before.jpg](112941-terrain-shadow-evening-2000-before.jpg) |
| 11:29:43 | [112943-terrain-shadow-evening-2000-after.jpg](112943-terrain-shadow-evening-2000-after.jpg) |
| 11:29:51 | [112951-terrain-shadow-evening-1500-before.jpg](112951-terrain-shadow-evening-1500-before.jpg) |
| 11:29:53 | [112953-terrain-shadow-evening-1500-after.jpg](112953-terrain-shadow-evening-1500-after.jpg) |
| 11:30:01 | [113001-terrain-shadow-evening-1000-before.jpg](113001-terrain-shadow-evening-1000-before.jpg) |
| 11:30:03 | [113003-terrain-shadow-evening-1000-after.jpg](113003-terrain-shadow-evening-1000-after.jpg) |
| 11:30:11 | [113011-terrain-shadow-evening-500-before.jpg](113011-terrain-shadow-evening-500-before.jpg) |
| 11:30:13 | [113013-terrain-shadow-evening-500-after.jpg](113013-terrain-shadow-evening-500-after.jpg) |
| 11:30:21 | [113021-terrain-shadow-evening-250-before.jpg](113021-terrain-shadow-evening-250-before.jpg) |
| 11:30:23 | [113023-terrain-shadow-evening-250-after.jpg](113023-terrain-shadow-evening-250-after.jpg) |
| 11:30:28 | [113028-terrain-shadow-evening-1000-compare.jpg](113028-terrain-shadow-evening-1000-compare.jpg) |
| 11:30:28 | [113028-terrain-shadow-evening-last.jpg](113028-terrain-shadow-evening-last.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-10000-compare.jpg](113029-terrain-shadow-evening-10000-compare.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-1500-compare.jpg](113029-terrain-shadow-evening-1500-compare.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-2000-compare.jpg](113029-terrain-shadow-evening-2000-compare.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-250-compare.jpg](113029-terrain-shadow-evening-250-compare.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-2500-compare.jpg](113029-terrain-shadow-evening-2500-compare.jpg) |
| 11:30:29 | [113029-terrain-shadow-evening-3000-compare.jpg](113029-terrain-shadow-evening-3000-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-3500-compare.jpg](113030-terrain-shadow-evening-3500-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-4000-compare.jpg](113030-terrain-shadow-evening-4000-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-4500-compare.jpg](113030-terrain-shadow-evening-4500-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-500-compare.jpg](113030-terrain-shadow-evening-500-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-5000-compare.jpg](113030-terrain-shadow-evening-5000-compare.jpg) |
| 11:30:30 | [113030-terrain-shadow-evening-5500-compare.jpg](113030-terrain-shadow-evening-5500-compare.jpg) |
| 11:30:31 | [113031-terrain-shadow-evening-6000-compare.jpg](113031-terrain-shadow-evening-6000-compare.jpg) |
| 11:30:31 | [113031-terrain-shadow-evening-6500-compare.jpg](113031-terrain-shadow-evening-6500-compare.jpg) |
| 11:30:31 | [113031-terrain-shadow-evening-7000-compare.jpg](113031-terrain-shadow-evening-7000-compare.jpg) |
| 11:30:31 | [113031-terrain-shadow-evening-7500-compare.jpg](113031-terrain-shadow-evening-7500-compare.jpg) |
| 11:30:31 | [113031-terrain-shadow-evening-8000-compare.jpg](113031-terrain-shadow-evening-8000-compare.jpg) |
| 11:30:32 | [113032-terrain-shadow-evening-8500-compare.jpg](113032-terrain-shadow-evening-8500-compare.jpg) |
| 11:30:32 | [113032-terrain-shadow-evening-9000-compare.jpg](113032-terrain-shadow-evening-9000-compare.jpg) |
| 11:30:32 | [113032-terrain-shadow-evening-9500-compare.jpg](113032-terrain-shadow-evening-9500-compare.jpg) |
| 11:30:47 | [113047-terrain-shadow-morning-10000-before.jpg](113047-terrain-shadow-morning-10000-before.jpg) |
| 11:30:49 | [113049-terrain-shadow-morning-10000-after.jpg](113049-terrain-shadow-morning-10000-after.jpg) |
| 11:30:57 | [113057-terrain-shadow-morning-9500-before.jpg](113057-terrain-shadow-morning-9500-before.jpg) |
| 11:30:59 | [113059-terrain-shadow-morning-9500-after.jpg](113059-terrain-shadow-morning-9500-after.jpg) |
| 11:31:07 | [113107-terrain-shadow-morning-9000-before.jpg](113107-terrain-shadow-morning-9000-before.jpg) |
| 11:31:09 | [113109-terrain-shadow-morning-9000-after.jpg](113109-terrain-shadow-morning-9000-after.jpg) |
| 11:31:17 | [113117-terrain-shadow-morning-8500-before.jpg](113117-terrain-shadow-morning-8500-before.jpg) |
| 11:31:19 | [113119-terrain-shadow-morning-8500-after.jpg](113119-terrain-shadow-morning-8500-after.jpg) |
| 11:31:27 | [113127-terrain-shadow-morning-8000-before.jpg](113127-terrain-shadow-morning-8000-before.jpg) |
| 11:31:29 | [113129-terrain-shadow-morning-8000-after.jpg](113129-terrain-shadow-morning-8000-after.jpg) |
| 11:31:37 | [113137-terrain-shadow-morning-7500-before.jpg](113137-terrain-shadow-morning-7500-before.jpg) |
| 11:31:39 | [113139-terrain-shadow-morning-7500-after.jpg](113139-terrain-shadow-morning-7500-after.jpg) |
| 11:31:47 | [113147-terrain-shadow-morning-7000-before.jpg](113147-terrain-shadow-morning-7000-before.jpg) |
| 11:31:49 | [113149-terrain-shadow-morning-7000-after.jpg](113149-terrain-shadow-morning-7000-after.jpg) |
| 11:31:57 | [113157-terrain-shadow-morning-6500-before.jpg](113157-terrain-shadow-morning-6500-before.jpg) |
| 11:31:59 | [113159-terrain-shadow-morning-6500-after.jpg](113159-terrain-shadow-morning-6500-after.jpg) |
| 11:32:07 | [113207-terrain-shadow-morning-6000-before.jpg](113207-terrain-shadow-morning-6000-before.jpg) |
| 11:32:09 | [113209-terrain-shadow-morning-6000-after.jpg](113209-terrain-shadow-morning-6000-after.jpg) |
| 11:32:17 | [113217-terrain-shadow-morning-5500-before.jpg](113217-terrain-shadow-morning-5500-before.jpg) |
| 11:32:19 | [113219-terrain-shadow-morning-5500-after.jpg](113219-terrain-shadow-morning-5500-after.jpg) |
| 11:32:27 | [113227-terrain-shadow-morning-5000-before.jpg](113227-terrain-shadow-morning-5000-before.jpg) |
| 11:32:29 | [113229-terrain-shadow-morning-5000-after.jpg](113229-terrain-shadow-morning-5000-after.jpg) |
| 11:32:37 | [113237-terrain-shadow-morning-4500-before.jpg](113237-terrain-shadow-morning-4500-before.jpg) |
| 11:32:39 | [113239-terrain-shadow-morning-4500-after.jpg](113239-terrain-shadow-morning-4500-after.jpg) |
| 11:32:47 | [113247-terrain-shadow-morning-4000-before.jpg](113247-terrain-shadow-morning-4000-before.jpg) |
| 11:32:49 | [113249-terrain-shadow-morning-4000-after.jpg](113249-terrain-shadow-morning-4000-after.jpg) |
| 11:32:57 | [113257-terrain-shadow-morning-3500-before.jpg](113257-terrain-shadow-morning-3500-before.jpg) |
| 11:32:59 | [113259-terrain-shadow-morning-3500-after.jpg](113259-terrain-shadow-morning-3500-after.jpg) |
| 11:33:07 | [113307-terrain-shadow-morning-3000-before.jpg](113307-terrain-shadow-morning-3000-before.jpg) |
| 11:33:09 | [113309-terrain-shadow-morning-3000-after.jpg](113309-terrain-shadow-morning-3000-after.jpg) |
| 11:33:17 | [113317-terrain-shadow-morning-2500-before.jpg](113317-terrain-shadow-morning-2500-before.jpg) |
| 11:33:19 | [113319-terrain-shadow-morning-2500-after.jpg](113319-terrain-shadow-morning-2500-after.jpg) |
| 11:33:27 | [113327-terrain-shadow-morning-2000-before.jpg](113327-terrain-shadow-morning-2000-before.jpg) |
| 11:33:29 | [113329-terrain-shadow-morning-2000-after.jpg](113329-terrain-shadow-morning-2000-after.jpg) |
| 11:33:37 | [113337-terrain-shadow-morning-1500-before.jpg](113337-terrain-shadow-morning-1500-before.jpg) |
| 11:33:39 | [113339-terrain-shadow-morning-1500-after.jpg](113339-terrain-shadow-morning-1500-after.jpg) |
| 11:33:47 | [113347-terrain-shadow-morning-1000-before.jpg](113347-terrain-shadow-morning-1000-before.jpg) |
| 11:33:49 | [113349-terrain-shadow-morning-1000-after.jpg](113349-terrain-shadow-morning-1000-after.jpg) |
| 11:33:57 | [113357-terrain-shadow-morning-500-before.jpg](113357-terrain-shadow-morning-500-before.jpg) |
| 11:33:59 | [113359-terrain-shadow-morning-500-after.jpg](113359-terrain-shadow-morning-500-after.jpg) |
| 11:34:07 | [113407-terrain-shadow-morning-250-before.jpg](113407-terrain-shadow-morning-250-before.jpg) |
| 11:34:09 | [113409-terrain-shadow-morning-250-after.jpg](113409-terrain-shadow-morning-250-after.jpg) |
| 11:34:13 | [113413-terrain-shadow-morning-last.jpg](113413-terrain-shadow-morning-last.jpg) |
| 11:34:14 | [113414-terrain-shadow-morning-1000-compare.jpg](113414-terrain-shadow-morning-1000-compare.jpg) |
| 11:34:14 | [113414-terrain-shadow-morning-10000-compare.jpg](113414-terrain-shadow-morning-10000-compare.jpg) |
| 11:34:15 | [113415-terrain-shadow-morning-1500-compare.jpg](113415-terrain-shadow-morning-1500-compare.jpg) |
| 11:34:15 | [113415-terrain-shadow-morning-2000-compare.jpg](113415-terrain-shadow-morning-2000-compare.jpg) |
| 11:34:15 | [113415-terrain-shadow-morning-250-compare.jpg](113415-terrain-shadow-morning-250-compare.jpg) |
| 11:34:16 | [113416-terrain-shadow-morning-2500-compare.jpg](113416-terrain-shadow-morning-2500-compare.jpg) |
| 11:34:16 | [113416-terrain-shadow-morning-3000-compare.jpg](113416-terrain-shadow-morning-3000-compare.jpg) |
| 11:34:16 | [113416-terrain-shadow-morning-3500-compare.jpg](113416-terrain-shadow-morning-3500-compare.jpg) |
| 11:34:16 | [113416-terrain-shadow-morning-4000-compare.jpg](113416-terrain-shadow-morning-4000-compare.jpg) |
| 11:34:17 | [113417-terrain-shadow-morning-4500-compare.jpg](113417-terrain-shadow-morning-4500-compare.jpg) |
| 11:34:17 | [113417-terrain-shadow-morning-500-compare.jpg](113417-terrain-shadow-morning-500-compare.jpg) |
| 11:34:17 | [113417-terrain-shadow-morning-5000-compare.jpg](113417-terrain-shadow-morning-5000-compare.jpg) |
| 11:34:17 | [113417-terrain-shadow-morning-5500-compare.jpg](113417-terrain-shadow-morning-5500-compare.jpg) |
| 11:34:18 | [113418-terrain-shadow-morning-6000-compare.jpg](113418-terrain-shadow-morning-6000-compare.jpg) |
| 11:34:18 | [113418-terrain-shadow-morning-6500-compare.jpg](113418-terrain-shadow-morning-6500-compare.jpg) |
| 11:34:18 | [113418-terrain-shadow-morning-7000-compare.jpg](113418-terrain-shadow-morning-7000-compare.jpg) |
| 11:34:19 | [113419-terrain-shadow-morning-7500-compare.jpg](113419-terrain-shadow-morning-7500-compare.jpg) |
| 11:34:19 | [113419-terrain-shadow-morning-8000-compare.jpg](113419-terrain-shadow-morning-8000-compare.jpg) |
| 11:34:19 | [113419-terrain-shadow-morning-8500-compare.jpg](113419-terrain-shadow-morning-8500-compare.jpg) |
| 11:34:20 | [113420-terrain-shadow-morning-9000-compare.jpg](113420-terrain-shadow-morning-9000-compare.jpg) |
| 11:34:20 | [113420-terrain-shadow-morning-9500-compare.jpg](113420-terrain-shadow-morning-9500-compare.jpg) |
| 11:34:36 | [113436-terrain-shadow-evening-noshadowmaps-10000-before.jpg](113436-terrain-shadow-evening-noshadowmaps-10000-before.jpg) |
| 11:34:38 | [113438-terrain-shadow-evening-noshadowmaps-10000-after.jpg](113438-terrain-shadow-evening-noshadowmaps-10000-after.jpg) |
| 11:34:47 | [113447-terrain-shadow-evening-noshadowmaps-5000-before.jpg](113447-terrain-shadow-evening-noshadowmaps-5000-before.jpg) |
| 11:34:48 | [113448-terrain-shadow-evening-noshadowmaps-5000-after.jpg](113448-terrain-shadow-evening-noshadowmaps-5000-after.jpg) |
| 11:34:57 | [113457-terrain-shadow-evening-noshadowmaps-3000-before.jpg](113457-terrain-shadow-evening-noshadowmaps-3000-before.jpg) |
| 11:34:58 | [113458-terrain-shadow-evening-noshadowmaps-3000-after.jpg](113458-terrain-shadow-evening-noshadowmaps-3000-after.jpg) |
| 11:35:07 | [113507-terrain-shadow-evening-noshadowmaps-2000-before.jpg](113507-terrain-shadow-evening-noshadowmaps-2000-before.jpg) |
| 11:35:09 | [113509-terrain-shadow-evening-noshadowmaps-2000-after.jpg](113509-terrain-shadow-evening-noshadowmaps-2000-after.jpg) |
| 11:35:17 | [113517-terrain-shadow-evening-noshadowmaps-1000-before.jpg](113517-terrain-shadow-evening-noshadowmaps-1000-before.jpg) |
| 11:35:19 | [113519-terrain-shadow-evening-noshadowmaps-1000-after.jpg](113519-terrain-shadow-evening-noshadowmaps-1000-after.jpg) |
| 11:35:22 | [113522-terrain-shadow-evening-noshadowmaps-last.jpg](113522-terrain-shadow-evening-noshadowmaps-last.jpg) |
| 11:35:23 | [113523-terrain-shadow-evening-noshadowmaps-1000-compare.jpg](113523-terrain-shadow-evening-noshadowmaps-1000-compare.jpg) |
| 11:35:23 | [113523-terrain-shadow-evening-noshadowmaps-10000-compare.jpg](113523-terrain-shadow-evening-noshadowmaps-10000-compare.jpg) |
| 11:35:24 | [113524-terrain-shadow-evening-noshadowmaps-2000-compare.jpg](113524-terrain-shadow-evening-noshadowmaps-2000-compare.jpg) |
| 11:35:24 | [113524-terrain-shadow-evening-noshadowmaps-3000-compare.jpg](113524-terrain-shadow-evening-noshadowmaps-3000-compare.jpg) |
| 11:35:24 | [113524-terrain-shadow-evening-noshadowmaps-5000-compare.jpg](113524-terrain-shadow-evening-noshadowmaps-5000-compare.jpg) |
| 11:35:43 | [113543-terrain-shadow-sunset-vella-before.jpg](113543-terrain-shadow-sunset-vella-before.jpg) |
| 11:35:45 | [113545-terrain-shadow-sunset-vella-after.jpg](113545-terrain-shadow-sunset-vella-after.jpg) |
| 11:35:47 | [113547-terrain-shadow-sunset-vella-last.jpg](113547-terrain-shadow-sunset-vella-last.jpg) |
| 11:36:07 | [113607-terrain-shadow-sunset-vella-noshadowmaps-before.jpg](113607-terrain-shadow-sunset-vella-noshadowmaps-before.jpg) |
| 11:36:08 | [113608-terrain-shadow-sunset-vella-noshadowmaps-after.jpg](113608-terrain-shadow-sunset-vella-noshadowmaps-after.jpg) |
| 11:36:11 | [113611-terrain-shadow-sunset-vella-noshadowmaps-last.jpg](113611-terrain-shadow-sunset-vella-noshadowmaps-last.jpg) |
| 11:36:28 | [113628-terrain-shadow-morning-encamp-before.jpg](113628-terrain-shadow-morning-encamp-before.jpg) |
| 11:36:30 | [113630-terrain-shadow-morning-encamp-after.jpg](113630-terrain-shadow-morning-encamp-after.jpg) |
| 11:36:33 | [113633-terrain-shadow-morning-encamp-last.jpg](113633-terrain-shadow-morning-encamp-last.jpg) |
| 11:54:02 | [115402-scenes-tunnels-probe-andorra-tunnel-probe-arcalis.jpg](115402-scenes-tunnels-probe-andorra-tunnel-probe-arcalis.jpg) |
| 11:54:54 | [115454-scenes-tunnels-probe-andorra-tunnel-probe-envalira.jpg](115454-scenes-tunnels-probe-andorra-tunnel-probe-envalira.jpg) |
| 12:01:03 | [120103-plants-check-after-pictures-plants-road-vella-cg2.jpg](120103-plants-check-after-pictures-plants-road-vella-cg2.jpg) |
| 12:01:22 | [120122-plants-check-after-pictures-plants-road-vella-fir.jpg](120122-plants-check-after-pictures-plants-road-vella-fir.jpg) |
| 12:01:41 | [120141-plants-check-after-pictures-plants-road-escaldes.jpg](120141-plants-check-after-pictures-plants-road-escaldes.jpg) |
| 12:01:59 | [120159-plants-check-after-pictures-plants-road-forest-edge.jpg](120159-plants-check-after-pictures-plants-road-forest-edge.jpg) |
| 12:02:18 | [120218-plants-check-compare-plants-road-escaldes-before-after.jpg](120218-plants-check-compare-plants-road-escaldes-before-after.jpg) |
| 12:02:18 | [120218-plants-check-compare-plants-road-forest-edge-before-after.jpg](120218-plants-check-compare-plants-road-forest-edge-before-after.jpg) |
| 12:02:18 | [120218-plants-check-compare-plants-road-vella-cg2-before-after.jpg](120218-plants-check-compare-plants-road-vella-cg2-before-after.jpg) |
| 12:02:18 | [120218-plants-check-compare-plants-road-vella-fir-before-after.jpg](120218-plants-check-compare-plants-road-vella-fir-before-after.jpg) |
| 12:04:02 | [120402-10ea2dc9-dirty-shot-ocw.jpg](120402-10ea2dc9-dirty-shot-ocw.jpg) |
| 12:04:12 | [120412-10ea2dc9-dirty-shot-wayland-ocw-wayland.jpg](120412-10ea2dc9-dirty-shot-wayland-ocw-wayland.jpg) |
| 12:04:50 | [120450-10ea2dc9-dirty-shot-wayland-air-mix-gliders.jpg](120450-10ea2dc9-dirty-shot-wayland-air-mix-gliders.jpg) |
| 12:05:21 | [120521-10ea2dc9-dirty-shot-wayland-air-mix-balloon.jpg](120521-10ea2dc9-dirty-shot-wayland-air-mix-balloon.jpg) |
| 12:05:53 | [120553-10ea2dc9-dirty-shot-wayland-air-mix-status.jpg](120553-10ea2dc9-dirty-shot-wayland-air-mix-status.jpg) |
| 12:13:02 | [121302-scenes-wild-after-wild-downhill-carve.jpg](121302-scenes-wild-after-wild-downhill-carve.jpg) |
| 12:14:47 | [121447-scenes-wild-after-wild-downhill-carve.mp4](121447-scenes-wild-after-wild-downhill-carve.mp4) |
| 12:19:08 | [121908-smoke-marge-2026-11-28-796b5f84-dirty-shot-ocw.jpg](121908-smoke-marge-2026-11-28-796b5f84-dirty-shot-ocw.jpg) |
| 12:19:19 | [121919-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-ocw-wayland.jpg](121919-smoke-marge-2026-11-28-796b5f84-dirty-shot-wayland-ocw-wayland.jpg) |
| 12:37:28 | [123728-terrain-shadow-approach-evening-compare.mp4](123728-terrain-shadow-approach-evening-compare.mp4) |
| 12:37:31 | [123731-terrain-shadow-approach-morning-compare.mp4](123731-terrain-shadow-approach-morning-compare.mp4) |
| 12:48:38 | [124838-c09a0af7-shot-wayland-neck-fix-a-side.jpg](124838-c09a0af7-shot-wayland-neck-fix-a-side.jpg) |
| 12:48:50 | [124850-c09a0af7-shot-wayland-neck-fix-a-back.jpg](124850-c09a0af7-shot-wayland-neck-fix-a-back.jpg) |
| 12:49:01 | [124901-c09a0af7-shot-wayland-neck-fix-a-front.jpg](124901-c09a0af7-shot-wayland-neck-fix-a-front.jpg) |
| 12:49:04 | [124904-web-marge-web-web-calendar-select.jpg](124904-web-marge-web-web-calendar-select.jpg) |
| 12:49:04 | [124904-web-marge-web-web-calendar.jpg](124904-web-marge-web-web-calendar.jpg) |
| 12:49:04 | [124904-web-marge-web-web-console.jpg](124904-web-marge-web-web-console.jpg) |
| 12:49:04 | [124904-web-marge-web-web-damage-crash.jpg](124904-web-marge-web-web-damage-crash.jpg) |
| 12:49:04 | [124904-web-marge-web-web-damage-fresh.jpg](124904-web-marge-web-web-damage-fresh.jpg) |
| 12:49:04 | [124904-web-marge-web-web-devices-collapsed.jpg](124904-web-marge-web-web-devices-collapsed.jpg) |
| 12:49:04 | [124904-web-marge-web-web-devices-expanded.jpg](124904-web-marge-web-web-devices-expanded.jpg) |
| 12:49:04 | [124904-web-marge-web-web-downloads-OCW-2026-11-28-12-50-45.jpg](124904-web-marge-web-web-downloads-OCW-2026-11-28-12-50-45.jpg) |
| 12:49:04 | [124904-web-marge-web-web-downloads-ocw-2026-11-28-12-51-14.webm](124904-web-marge-web-web-downloads-ocw-2026-11-28-12-51-14.webm) |
| 12:49:04 | [124904-web-marge-web-web-gamepad.jpg](124904-web-marge-web-web-gamepad.jpg) |
| 12:49:04 | [124904-web-marge-web-web-gps.jpg](124904-web-marge-web-web-gps.jpg) |
| 12:49:04 | [124904-web-marge-web-web-history-delete.jpg](124904-web-marge-web-web-history-delete.jpg) |
| 12:49:04 | [124904-web-marge-web-web-history-ride-file.jpg](124904-web-marge-web-web-history-ride-file.jpg) |
| 12:49:04 | [124904-web-marge-web-web-history-ride-map.jpg](124904-web-marge-web-web-history-ride-map.jpg) |
| 12:49:04 | [124904-web-marge-web-web-hud.jpg](124904-web-marge-web-web-hud.jpg) |
| 12:49:04 | [124904-web-marge-web-web-input-mapping-capture.jpg](124904-web-marge-web-web-input-mapping-capture.jpg) |
| 12:49:04 | [124904-web-marge-web-web-input-mapping-junctions.jpg](124904-web-marge-web-web-input-mapping-junctions.jpg) |
| 12:49:04 | [124904-web-marge-web-web-input-mapping-swapped.jpg](124904-web-marge-web-web-input-mapping-swapped.jpg) |
| 12:49:04 | [124904-web-marge-web-web-input-mapping.jpg](124904-web-marge-web-web-input-mapping.jpg) |
| 12:49:04 | [124904-web-marge-web-web-join.jpg](124904-web-marge-web-web-join.jpg) |
| 12:49:04 | [124904-web-marge-web-web-menu.jpg](124904-web-marge-web-web-menu.jpg) |
| 12:49:04 | [124904-web-marge-web-web-photo-preview.jpg](124904-web-marge-web-web-photo-preview.jpg) |
| 12:49:04 | [124904-web-marge-web-web-ride.jpg](124904-web-marge-web-web-ride.jpg) |
| 12:49:04 | [124904-web-marge-web-web-riders.jpg](124904-web-marge-web-web-riders.jpg) |
| 12:49:04 | [124904-web-marge-web-web-settings.jpg](124904-web-marge-web-web-settings.jpg) |
| 12:49:04 | [124904-web-marge-web-web-strava-recording-downloaded.jpg](124904-web-marge-web-web-strava-recording-downloaded.jpg) |
| 12:49:04 | [124904-web-marge-web-web-strava-recording-saved-to-folder.jpg](124904-web-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 12:49:04 | [124904-web-marge-web-web-strava-recording.jpg](124904-web-marge-web-web-strava-recording.jpg) |
| 12:49:04 | [124904-web-marge-web-web-strava-row.jpg](124904-web-marge-web-web-strava-row.jpg) |
| 12:49:04 | [124904-web-marge-web-web-strava-steps.jpg](124904-web-marge-web-web-strava-steps.jpg) |
| 12:49:04 | [124904-web-marge-web-web-touch-hints.jpg](124904-web-marge-web-web-touch-hints.jpg) |
| 12:49:04 | [124904-web-marge-web-web-touch-hold.jpg](124904-web-marge-web-web-touch-hold.jpg) |
| 12:49:04 | [124904-web-marge-web-web-unicorn-flight.jpg](124904-web-marge-web-web-unicorn-flight.jpg) |
| 12:49:04 | [124904-web-marge-web-web-unicorn-inspect.jpg](124904-web-marge-web-web-unicorn-inspect.jpg) |
| 12:49:04 | [124904-web-marge-web-web-unicorn-menu.jpg](124904-web-marge-web-web-unicorn-menu.jpg) |
| 12:49:04 | [124904-web-marge-web-web-weather.jpg](124904-web-marge-web-web-weather.jpg) |
| 12:49:04 | [124904-web-marge-web-web-workout-map.jpg](124904-web-marge-web-web-workout-map.jpg) |
| 12:49:04 | [124904-web-marge-web-web.jpg](124904-web-marge-web-web.jpg) |
| 12:49:12 | [124912-c09a0af7-shot-wayland-neck-fix-b-side.jpg](124912-c09a0af7-shot-wayland-neck-fix-b-side.jpg) |
| 12:49:24 | [124924-c09a0af7-shot-wayland-neck-fix-b-back.jpg](124924-c09a0af7-shot-wayland-neck-fix-b-back.jpg) |
| 12:49:35 | [124935-c09a0af7-shot-wayland-neck-fix-b-front.jpg](124935-c09a0af7-shot-wayland-neck-fix-b-front.jpg) |
| 12:49:47 | [124947-c09a0af7-shot-wayland-neck-fix-c-side.jpg](124947-c09a0af7-shot-wayland-neck-fix-c-side.jpg) |
| 12:49:58 | [124958-c09a0af7-shot-wayland-neck-fix-c-back.jpg](124958-c09a0af7-shot-wayland-neck-fix-c-back.jpg) |
| 12:50:10 | [125010-c09a0af7-shot-wayland-neck-fix-c-front.jpg](125010-c09a0af7-shot-wayland-neck-fix-c-front.jpg) |
| 12:50:21 | [125021-c09a0af7-shot-wayland-neck-fix-d-side.jpg](125021-c09a0af7-shot-wayland-neck-fix-d-side.jpg) |
| 12:50:33 | [125033-c09a0af7-shot-wayland-neck-fix-d-back.jpg](125033-c09a0af7-shot-wayland-neck-fix-d-back.jpg) |
| 12:50:44 | [125044-c09a0af7-shot-wayland-neck-fix-d-front.jpg](125044-c09a0af7-shot-wayland-neck-fix-d-front.jpg) |
| 12:50:57 | [125057-c09a0af7-shot-wayland-neck-fix-ride.jpg](125057-c09a0af7-shot-wayland-neck-fix-ride.jpg) |
| 12:51:09 | [125109-c09a0af7-shot-wayland-neck-pos-hoods-side.jpg](125109-c09a0af7-shot-wayland-neck-pos-hoods-side.jpg) |
| 12:51:20 | [125120-c09a0af7-shot-wayland-neck-pos-hoods-front.jpg](125120-c09a0af7-shot-wayland-neck-pos-hoods-front.jpg) |
| 12:51:32 | [125132-c09a0af7-shot-wayland-neck-pos-drops-side.jpg](125132-c09a0af7-shot-wayland-neck-pos-drops-side.jpg) |
| 12:51:43 | [125143-c09a0af7-shot-wayland-neck-pos-drops-front.jpg](125143-c09a0af7-shot-wayland-neck-pos-drops-front.jpg) |
| 12:51:54 | [125154-c09a0af7-shot-wayland-neck-pos-tops-side.jpg](125154-c09a0af7-shot-wayland-neck-pos-tops-side.jpg) |
| 12:52:06 | [125206-c09a0af7-shot-wayland-neck-pos-tops-front.jpg](125206-c09a0af7-shot-wayland-neck-pos-tops-front.jpg) |
| 12:52:17 | [125217-c09a0af7-shot-wayland-neck-pos-aero-side.jpg](125217-c09a0af7-shot-wayland-neck-pos-aero-side.jpg) |
| 12:52:29 | [125229-c09a0af7-shot-wayland-neck-pos-aero-front.jpg](125229-c09a0af7-shot-wayland-neck-pos-aero-front.jpg) |
| 12:52:40 | [125240-c09a0af7-shot-wayland-neck-pos-upright-side.jpg](125240-c09a0af7-shot-wayland-neck-pos-upright-side.jpg) |
| 12:52:52 | [125252-c09a0af7-shot-wayland-neck-pos-upright-front.jpg](125252-c09a0af7-shot-wayland-neck-pos-upright-front.jpg) |
| 12:53:02 | [125302-c09a0af7-shot-wayland-handfix-road-hoods-out.jpg](125302-c09a0af7-shot-wayland-handfix-road-hoods-out.jpg) |
| 12:53:12 | [125312-c09a0af7-shot-wayland-handfix-road-hoods-top.jpg](125312-c09a0af7-shot-wayland-handfix-road-hoods-top.jpg) |
| 12:53:13 | [125313-scenes-wild-after-wild-downhill-carve.jpg](125313-scenes-wild-after-wild-downhill-carve.jpg) |
| 12:53:23 | [125323-c09a0af7-shot-wayland-handfix-road-handshake-out.jpg](125323-c09a0af7-shot-wayland-handfix-road-handshake-out.jpg) |
| 12:53:33 | [125333-c09a0af7-shot-wayland-handfix-road-handshake-top.jpg](125333-c09a0af7-shot-wayland-handfix-road-handshake-top.jpg) |
| 12:53:44 | [125344-c09a0af7-shot-wayland-handfix-road-drops-out.jpg](125344-c09a0af7-shot-wayland-handfix-road-drops-out.jpg) |
| 12:53:49 | [125349-scenes-wild-after-wild-downhill-carve.mp4](125349-scenes-wild-after-wild-downhill-carve.mp4) |
| 12:53:55 | [125355-c09a0af7-shot-wayland-handfix-road-drops-top.jpg](125355-c09a0af7-shot-wayland-handfix-road-drops-top.jpg) |
| 12:54:05 | [125405-c09a0af7-shot-wayland-handfix-road-tops-out.jpg](125405-c09a0af7-shot-wayland-handfix-road-tops-out.jpg) |
| 12:54:07 | [125407-plants-check-smoke-796b5f84-dirty-shot-ocw.jpg](125407-plants-check-smoke-796b5f84-dirty-shot-ocw.jpg) |
| 12:54:15 | [125415-c09a0af7-shot-wayland-handfix-road-tops-top.jpg](125415-c09a0af7-shot-wayland-handfix-road-tops-top.jpg) |
| 12:54:17 | [125417-plants-check-smoke-796b5f84-dirty-shot-wayland-ocw-wayland.jpg](125417-plants-check-smoke-796b5f84-dirty-shot-wayland-ocw-wayland.jpg) |
| 12:54:26 | [125426-c09a0af7-shot-wayland-handfix-tt-extensions-out.jpg](125426-c09a0af7-shot-wayland-handfix-tt-extensions-out.jpg) |
| 12:54:36 | [125436-c09a0af7-shot-wayland-handfix-tt-extensions-top.jpg](125436-c09a0af7-shot-wayland-handfix-tt-extensions-top.jpg) |
| 12:54:47 | [125447-c09a0af7-shot-wayland-handfix-tt-basebar-out.jpg](125447-c09a0af7-shot-wayland-handfix-tt-basebar-out.jpg) |
| 12:54:57 | [125457-c09a0af7-shot-wayland-handfix-tt-basebar-top.jpg](125457-c09a0af7-shot-wayland-handfix-tt-basebar-top.jpg) |
| 12:55:08 | [125508-c09a0af7-shot-wayland-handfix-mtb-grips-out.jpg](125508-c09a0af7-shot-wayland-handfix-mtb-grips-out.jpg) |
| 12:55:18 | [125518-c09a0af7-shot-wayland-handfix-mtb-grips-top.jpg](125518-c09a0af7-shot-wayland-handfix-mtb-grips-top.jpg) |
| 12:55:29 | [125529-c09a0af7-shot-wayland-handfix-gravel-hoods-out.jpg](125529-c09a0af7-shot-wayland-handfix-gravel-hoods-out.jpg) |
| 12:55:39 | [125539-c09a0af7-shot-wayland-handfix-gravel-hoods-top.jpg](125539-c09a0af7-shot-wayland-handfix-gravel-hoods-top.jpg) |
| 12:55:50 | [125550-c09a0af7-shot-wayland-handfix-gravel-drops-out.jpg](125550-c09a0af7-shot-wayland-handfix-gravel-drops-out.jpg) |
| 12:56:00 | [125600-c09a0af7-shot-wayland-handfix-gravel-drops-top.jpg](125600-c09a0af7-shot-wayland-handfix-gravel-drops-top.jpg) |
| 12:57:46 | [125746-scenes-wild-before-wild-downhill-carve.jpg](125746-scenes-wild-before-wild-downhill-carve.jpg) |
| 12:58:40 | [125840-scenes-wild-before-wild-downhill-carve.mp4](125840-scenes-wild-before-wild-downhill-carve.mp4) |
| 12:58:51 | [125851-c09a0af7-shot-ocw.jpg](125851-c09a0af7-shot-ocw.jpg) |
| 12:59:01 | [125901-c09a0af7-shot-wayland-ocw-wayland.jpg](125901-c09a0af7-shot-wayland-ocw-wayland.jpg) |
| 13:02:46 | [130246-scenes-tunnels-before2-andorra-tunnel-arcalis-entry.jpg](130246-scenes-tunnels-before2-andorra-tunnel-arcalis-entry.jpg) |
| 13:03:03 | [130303-scenes-tunnels-before2-andorra-tunnel-arcalis-exit.jpg](130303-scenes-tunnels-before2-andorra-tunnel-arcalis-exit.jpg) |
| 13:03:14 | [130314-folding-bike-studio2-studio-hotspots.jpg](130314-folding-bike-studio2-studio-hotspots.jpg) |
| 13:03:18 | [130318-scenes-tunnels-before2-andorra-gallery-arcalis-1175.jpg](130318-scenes-tunnels-before2-andorra-gallery-arcalis-1175.jpg) |
| 13:03:25 | [130325-folding-bike-studio2-studio-photo-angle.jpg](130325-folding-bike-studio2-studio-photo-angle.jpg) |
| 13:03:25 | [130325-terrain-shadow-merged-evening-10000-before.jpg](130325-terrain-shadow-merged-evening-10000-before.jpg) |
| 13:03:27 | [130327-terrain-shadow-merged-evening-10000-after.jpg](130327-terrain-shadow-merged-evening-10000-after.jpg) |
| 13:03:33 | [130333-scenes-tunnels-before2-andorra-gallery-arcalis-1195.jpg](130333-scenes-tunnels-before2-andorra-gallery-arcalis-1195.jpg) |
| 13:03:35 | [130335-terrain-shadow-merged-evening-9500-before.jpg](130335-terrain-shadow-merged-evening-9500-before.jpg) |
| 13:03:36 | [130336-folding-bike-studio2-studio-drive-side.jpg](130336-folding-bike-studio2-studio-drive-side.jpg) |
| 13:03:37 | [130337-terrain-shadow-merged-evening-9500-after.jpg](130337-terrain-shadow-merged-evening-9500-after.jpg) |
| 13:03:45 | [130345-terrain-shadow-merged-evening-9000-before.jpg](130345-terrain-shadow-merged-evening-9000-before.jpg) |
| 13:03:47 | [130347-terrain-shadow-merged-evening-9000-after.jpg](130347-terrain-shadow-merged-evening-9000-after.jpg) |
| 13:03:48 | [130348-folding-bike-studio2-studio-lod1.jpg](130348-folding-bike-studio2-studio-lod1.jpg) |
| 13:03:48 | [130348-scenes-tunnels-before2-andorra-gallery-arcalis-1215.jpg](130348-scenes-tunnels-before2-andorra-gallery-arcalis-1215.jpg) |
| 13:03:55 | [130355-terrain-shadow-merged-evening-8500-before.jpg](130355-terrain-shadow-merged-evening-8500-before.jpg) |
| 13:03:57 | [130357-terrain-shadow-merged-evening-8500-after.jpg](130357-terrain-shadow-merged-evening-8500-after.jpg) |
| 13:04:03 | [130403-scenes-tunnels-before2-andorra-tunnel-envalira-entry.jpg](130403-scenes-tunnels-before2-andorra-tunnel-envalira-entry.jpg) |
| 13:04:05 | [130405-terrain-shadow-merged-evening-8000-before.jpg](130405-terrain-shadow-merged-evening-8000-before.jpg) |
| 13:04:07 | [130407-terrain-shadow-merged-evening-8000-after.jpg](130407-terrain-shadow-merged-evening-8000-after.jpg) |
| 13:04:15 | [130415-terrain-shadow-merged-evening-7500-before.jpg](130415-terrain-shadow-merged-evening-7500-before.jpg) |
| 13:04:17 | [130417-terrain-shadow-merged-evening-7500-after.jpg](130417-terrain-shadow-merged-evening-7500-after.jpg) |
| 13:04:19 | [130419-scenes-tunnels-before2-andorra-tunnel-arcalis-inside-day.jpg](130419-scenes-tunnels-before2-andorra-tunnel-arcalis-inside-day.jpg) |
| 13:04:25 | [130425-terrain-shadow-merged-evening-7000-before.jpg](130425-terrain-shadow-merged-evening-7000-before.jpg) |
| 13:04:27 | [130427-terrain-shadow-merged-evening-7000-after.jpg](130427-terrain-shadow-merged-evening-7000-after.jpg) |
| 13:04:33 | [130433-scenes-tunnels-before2-tunnel-ceiling-day.jpg](130433-scenes-tunnels-before2-tunnel-ceiling-day.jpg) |
| 13:04:35 | [130435-terrain-shadow-merged-evening-6500-before.jpg](130435-terrain-shadow-merged-evening-6500-before.jpg) |
| 13:04:37 | [130437-terrain-shadow-merged-evening-6500-after.jpg](130437-terrain-shadow-merged-evening-6500-after.jpg) |
| 13:04:45 | [130445-terrain-shadow-merged-evening-6000-before.jpg](130445-terrain-shadow-merged-evening-6000-before.jpg) |
| 13:04:46 | [130446-scenes-tunnels-before2-tunnel-portal-day.jpg](130446-scenes-tunnels-before2-tunnel-portal-day.jpg) |
| 13:04:47 | [130447-terrain-shadow-merged-evening-6000-after.jpg](130447-terrain-shadow-merged-evening-6000-after.jpg) |
| 13:04:55 | [130455-terrain-shadow-merged-evening-5500-before.jpg](130455-terrain-shadow-merged-evening-5500-before.jpg) |
| 13:04:57 | [130457-terrain-shadow-merged-evening-5500-after.jpg](130457-terrain-shadow-merged-evening-5500-after.jpg) |
| 13:05:02 | [130502-scenes-tunnels-after2-andorra-tunnel-arcalis-entry.jpg](130502-scenes-tunnels-after2-andorra-tunnel-arcalis-entry.jpg) |
| 13:05:05 | [130505-terrain-shadow-merged-evening-5000-before.jpg](130505-terrain-shadow-merged-evening-5000-before.jpg) |
| 13:05:07 | [130507-terrain-shadow-merged-evening-5000-after.jpg](130507-terrain-shadow-merged-evening-5000-after.jpg) |
| 13:05:15 | [130515-terrain-shadow-merged-evening-4500-before.jpg](130515-terrain-shadow-merged-evening-4500-before.jpg) |
| 13:05:17 | [130517-terrain-shadow-merged-evening-4500-after.jpg](130517-terrain-shadow-merged-evening-4500-after.jpg) |
| 13:05:18 | [130518-scenes-tunnels-after2-andorra-tunnel-arcalis-exit.jpg](130518-scenes-tunnels-after2-andorra-tunnel-arcalis-exit.jpg) |
| 13:05:25 | [130525-terrain-shadow-merged-evening-4000-before.jpg](130525-terrain-shadow-merged-evening-4000-before.jpg) |
| 13:05:27 | [130527-terrain-shadow-merged-evening-4000-after.jpg](130527-terrain-shadow-merged-evening-4000-after.jpg) |
| 13:05:34 | [130534-scenes-tunnels-after2-andorra-gallery-arcalis-1175.jpg](130534-scenes-tunnels-after2-andorra-gallery-arcalis-1175.jpg) |
| 13:05:35 | [130535-terrain-shadow-merged-evening-3500-before.jpg](130535-terrain-shadow-merged-evening-3500-before.jpg) |
| 13:05:37 | [130537-terrain-shadow-merged-evening-3500-after.jpg](130537-terrain-shadow-merged-evening-3500-after.jpg) |
| 13:05:45 | [130545-terrain-shadow-merged-evening-3000-before.jpg](130545-terrain-shadow-merged-evening-3000-before.jpg) |
| 13:05:47 | [130547-terrain-shadow-merged-evening-3000-after.jpg](130547-terrain-shadow-merged-evening-3000-after.jpg) |
| 13:05:50 | [130550-scenes-tunnels-after2-andorra-gallery-arcalis-1195.jpg](130550-scenes-tunnels-after2-andorra-gallery-arcalis-1195.jpg) |
| 13:05:55 | [130555-terrain-shadow-merged-evening-2500-before.jpg](130555-terrain-shadow-merged-evening-2500-before.jpg) |
| 13:05:57 | [130557-terrain-shadow-merged-evening-2500-after.jpg](130557-terrain-shadow-merged-evening-2500-after.jpg) |
| 13:06:05 | [130605-scenes-tunnels-after2-andorra-gallery-arcalis-1215.jpg](130605-scenes-tunnels-after2-andorra-gallery-arcalis-1215.jpg) |
| 13:06:05 | [130605-terrain-shadow-merged-evening-2000-before.jpg](130605-terrain-shadow-merged-evening-2000-before.jpg) |
| 13:06:07 | [130607-terrain-shadow-merged-evening-2000-after.jpg](130607-terrain-shadow-merged-evening-2000-after.jpg) |
| 13:06:15 | [130615-terrain-shadow-merged-evening-1500-before.jpg](130615-terrain-shadow-merged-evening-1500-before.jpg) |
| 13:06:17 | [130617-terrain-shadow-merged-evening-1500-after.jpg](130617-terrain-shadow-merged-evening-1500-after.jpg) |
| 13:06:21 | [130621-scenes-tunnels-after2-andorra-tunnel-envalira-entry.jpg](130621-scenes-tunnels-after2-andorra-tunnel-envalira-entry.jpg) |
| 13:06:25 | [130625-terrain-shadow-merged-evening-1000-before.jpg](130625-terrain-shadow-merged-evening-1000-before.jpg) |
| 13:06:27 | [130627-terrain-shadow-merged-evening-1000-after.jpg](130627-terrain-shadow-merged-evening-1000-after.jpg) |
| 13:06:35 | [130635-terrain-shadow-merged-evening-500-before.jpg](130635-terrain-shadow-merged-evening-500-before.jpg) |
| 13:06:36 | [130636-scenes-tunnels-after2-andorra-tunnel-arcalis-inside-day.jpg](130636-scenes-tunnels-after2-andorra-tunnel-arcalis-inside-day.jpg) |
| 13:06:37 | [130637-terrain-shadow-merged-evening-500-after.jpg](130637-terrain-shadow-merged-evening-500-after.jpg) |
| 13:06:45 | [130645-terrain-shadow-merged-evening-250-before.jpg](130645-terrain-shadow-merged-evening-250-before.jpg) |
| 13:06:47 | [130647-terrain-shadow-merged-evening-250-after.jpg](130647-terrain-shadow-merged-evening-250-after.jpg) |
| 13:06:52 | [130652-terrain-shadow-merged-evening-last.jpg](130652-terrain-shadow-merged-evening-last.jpg) |
| 13:06:53 | [130653-scenes-tunnels-after2-andorra-tunnel-arcalis-inside-night.jpg](130653-scenes-tunnels-after2-andorra-tunnel-arcalis-inside-night.jpg) |
| 13:06:53 | [130653-terrain-shadow-merged-evening-1000-compare.jpg](130653-terrain-shadow-merged-evening-1000-compare.jpg) |
| 13:06:53 | [130653-terrain-shadow-merged-evening-10000-compare.jpg](130653-terrain-shadow-merged-evening-10000-compare.jpg) |
| 13:06:53 | [130653-terrain-shadow-merged-evening-1500-compare.jpg](130653-terrain-shadow-merged-evening-1500-compare.jpg) |
| 13:06:53 | [130653-terrain-shadow-merged-evening-2000-compare.jpg](130653-terrain-shadow-merged-evening-2000-compare.jpg) |
| 13:06:54 | [130654-terrain-shadow-merged-evening-250-compare.jpg](130654-terrain-shadow-merged-evening-250-compare.jpg) |
| 13:06:54 | [130654-terrain-shadow-merged-evening-2500-compare.jpg](130654-terrain-shadow-merged-evening-2500-compare.jpg) |
| 13:06:54 | [130654-terrain-shadow-merged-evening-3000-compare.jpg](130654-terrain-shadow-merged-evening-3000-compare.jpg) |
| 13:06:54 | [130654-terrain-shadow-merged-evening-3500-compare.jpg](130654-terrain-shadow-merged-evening-3500-compare.jpg) |
| 13:06:55 | [130655-terrain-shadow-merged-evening-4000-compare.jpg](130655-terrain-shadow-merged-evening-4000-compare.jpg) |
| 13:06:55 | [130655-terrain-shadow-merged-evening-4500-compare.jpg](130655-terrain-shadow-merged-evening-4500-compare.jpg) |
| 13:06:55 | [130655-terrain-shadow-merged-evening-500-compare.jpg](130655-terrain-shadow-merged-evening-500-compare.jpg) |
| 13:06:55 | [130655-terrain-shadow-merged-evening-5000-compare.jpg](130655-terrain-shadow-merged-evening-5000-compare.jpg) |
| 13:06:56 | [130656-terrain-shadow-merged-evening-5500-compare.jpg](130656-terrain-shadow-merged-evening-5500-compare.jpg) |
| 13:06:56 | [130656-terrain-shadow-merged-evening-6000-compare.jpg](130656-terrain-shadow-merged-evening-6000-compare.jpg) |
| 13:06:56 | [130656-terrain-shadow-merged-evening-6500-compare.jpg](130656-terrain-shadow-merged-evening-6500-compare.jpg) |
| 13:06:56 | [130656-terrain-shadow-merged-evening-7000-compare.jpg](130656-terrain-shadow-merged-evening-7000-compare.jpg) |
| 13:06:57 | [130657-terrain-shadow-merged-evening-7500-compare.jpg](130657-terrain-shadow-merged-evening-7500-compare.jpg) |
| 13:06:57 | [130657-terrain-shadow-merged-evening-8000-compare.jpg](130657-terrain-shadow-merged-evening-8000-compare.jpg) |
| 13:06:57 | [130657-terrain-shadow-merged-evening-8500-compare.jpg](130657-terrain-shadow-merged-evening-8500-compare.jpg) |
| 13:06:57 | [130657-terrain-shadow-merged-evening-9000-compare.jpg](130657-terrain-shadow-merged-evening-9000-compare.jpg) |
| 13:06:57 | [130657-terrain-shadow-merged-evening-9500-compare.jpg](130657-terrain-shadow-merged-evening-9500-compare.jpg) |
| 13:07:13 | [130713-terrain-shadow-merged-morning-10000-before.jpg](130713-terrain-shadow-merged-morning-10000-before.jpg) |
| 13:07:15 | [130715-terrain-shadow-merged-morning-10000-after.jpg](130715-terrain-shadow-merged-morning-10000-after.jpg) |
| 13:07:24 | [130724-scenes-tunnels-after2-andorra-tunnel-arcalis-video.jpg](130724-scenes-tunnels-after2-andorra-tunnel-arcalis-video.jpg) |
| 13:07:24 | [130724-terrain-shadow-merged-morning-9500-before.jpg](130724-terrain-shadow-merged-morning-9500-before.jpg) |
| 13:07:25 | [130725-terrain-shadow-merged-morning-9500-after.jpg](130725-terrain-shadow-merged-morning-9500-after.jpg) |
| 13:07:33 | [130733-terrain-shadow-merged-morning-9000-before.jpg](130733-terrain-shadow-merged-morning-9000-before.jpg) |
| 13:07:35 | [130735-terrain-shadow-merged-morning-9000-after.jpg](130735-terrain-shadow-merged-morning-9000-after.jpg) |
| 13:07:43 | [130743-terrain-shadow-merged-morning-8500-before.jpg](130743-terrain-shadow-merged-morning-8500-before.jpg) |
| 13:07:45 | [130745-terrain-shadow-merged-morning-8500-after.jpg](130745-terrain-shadow-merged-morning-8500-after.jpg) |
| 13:07:53 | [130753-terrain-shadow-merged-morning-8000-before.jpg](130753-terrain-shadow-merged-morning-8000-before.jpg) |
| 13:07:55 | [130755-terrain-shadow-merged-morning-8000-after.jpg](130755-terrain-shadow-merged-morning-8000-after.jpg) |
| 13:08:03 | [130803-terrain-shadow-merged-morning-7500-before.jpg](130803-terrain-shadow-merged-morning-7500-before.jpg) |
| 13:08:05 | [130805-terrain-shadow-merged-morning-7500-after.jpg](130805-terrain-shadow-merged-morning-7500-after.jpg) |
| 13:08:09 | [130809-scenes-tunnels-after2-andorra-tunnel-arcalis-video.mp4](130809-scenes-tunnels-after2-andorra-tunnel-arcalis-video.mp4) |
| 13:08:13 | [130813-terrain-shadow-merged-morning-7000-before.jpg](130813-terrain-shadow-merged-morning-7000-before.jpg) |
| 13:08:15 | [130815-terrain-shadow-merged-morning-7000-after.jpg](130815-terrain-shadow-merged-morning-7000-after.jpg) |
| 13:08:23 | [130823-terrain-shadow-merged-morning-6500-before.jpg](130823-terrain-shadow-merged-morning-6500-before.jpg) |
| 13:08:25 | [130825-terrain-shadow-merged-morning-6500-after.jpg](130825-terrain-shadow-merged-morning-6500-after.jpg) |
| 13:08:33 | [130833-terrain-shadow-merged-morning-6000-before.jpg](130833-terrain-shadow-merged-morning-6000-before.jpg) |
| 13:08:35 | [130835-scenes-tunnels-after2-tunnel-video.jpg](130835-scenes-tunnels-after2-tunnel-video.jpg) |
| 13:08:35 | [130835-terrain-shadow-merged-morning-6000-after.jpg](130835-terrain-shadow-merged-morning-6000-after.jpg) |
| 13:08:43 | [130843-terrain-shadow-merged-morning-5500-before.jpg](130843-terrain-shadow-merged-morning-5500-before.jpg) |
| 13:08:45 | [130845-terrain-shadow-merged-morning-5500-after.jpg](130845-terrain-shadow-merged-morning-5500-after.jpg) |
| 13:08:53 | [130853-terrain-shadow-merged-morning-5000-before.jpg](130853-terrain-shadow-merged-morning-5000-before.jpg) |
| 13:08:55 | [130855-terrain-shadow-merged-morning-5000-after.jpg](130855-terrain-shadow-merged-morning-5000-after.jpg) |
| 13:09:03 | [130903-terrain-shadow-merged-morning-4500-before.jpg](130903-terrain-shadow-merged-morning-4500-before.jpg) |
| 13:09:05 | [130905-terrain-shadow-merged-morning-4500-after.jpg](130905-terrain-shadow-merged-morning-4500-after.jpg) |
| 13:09:09 | [130909-scenes-tunnels-after2-tunnel-video.mp4](130909-scenes-tunnels-after2-tunnel-video.mp4) |
| 13:09:13 | [130913-terrain-shadow-merged-morning-4000-before.jpg](130913-terrain-shadow-merged-morning-4000-before.jpg) |
| 13:09:15 | [130915-terrain-shadow-merged-morning-4000-after.jpg](130915-terrain-shadow-merged-morning-4000-after.jpg) |
| 13:09:22 | [130922-scenes-tunnels-after2-tunnel-ceiling-day.jpg](130922-scenes-tunnels-after2-tunnel-ceiling-day.jpg) |
| 13:09:23 | [130923-terrain-shadow-merged-morning-3500-before.jpg](130923-terrain-shadow-merged-morning-3500-before.jpg) |
| 13:09:25 | [130925-terrain-shadow-merged-morning-3500-after.jpg](130925-terrain-shadow-merged-morning-3500-after.jpg) |
| 13:09:33 | [130933-terrain-shadow-merged-morning-3000-before.jpg](130933-terrain-shadow-merged-morning-3000-before.jpg) |
| 13:09:35 | [130935-scenes-tunnels-after2-tunnel-ceiling-night.jpg](130935-scenes-tunnels-after2-tunnel-ceiling-night.jpg) |
| 13:09:35 | [130935-terrain-shadow-merged-morning-3000-after.jpg](130935-terrain-shadow-merged-morning-3000-after.jpg) |
| 13:09:43 | [130943-terrain-shadow-merged-morning-2500-before.jpg](130943-terrain-shadow-merged-morning-2500-before.jpg) |
| 13:09:43 | [130943-voice-hud-desktop-no-voice.jpg](130943-voice-hud-desktop-no-voice.jpg) |
| 13:09:45 | [130945-terrain-shadow-merged-morning-2500-after.jpg](130945-terrain-shadow-merged-morning-2500-after.jpg) |
| 13:09:48 | [130948-scenes-tunnels-after2-tunnel-portal-day.jpg](130948-scenes-tunnels-after2-tunnel-portal-day.jpg) |
| 13:09:53 | [130953-terrain-shadow-merged-morning-2000-before.jpg](130953-terrain-shadow-merged-morning-2000-before.jpg) |
| 13:09:55 | [130955-terrain-shadow-merged-morning-2000-after.jpg](130955-terrain-shadow-merged-morning-2000-after.jpg) |
| 13:10:03 | [131003-terrain-shadow-merged-morning-1500-before.jpg](131003-terrain-shadow-merged-morning-1500-before.jpg) |
| 13:10:03 | [131003-voice-hud-desktop-not-in-call.jpg](131003-voice-hud-desktop-not-in-call.jpg) |
| 13:10:05 | [131005-terrain-shadow-merged-morning-1500-after.jpg](131005-terrain-shadow-merged-morning-1500-after.jpg) |
| 13:10:13 | [131013-terrain-shadow-merged-morning-1000-before.jpg](131013-terrain-shadow-merged-morning-1000-before.jpg) |
| 13:10:15 | [131015-terrain-shadow-merged-morning-1000-after.jpg](131015-terrain-shadow-merged-morning-1000-after.jpg) |
| 13:10:23 | [131023-terrain-shadow-merged-morning-500-before.jpg](131023-terrain-shadow-merged-morning-500-before.jpg) |
| 13:10:24 | [131024-voice-hud-desktop-mic-off.jpg](131024-voice-hud-desktop-mic-off.jpg) |
| 13:10:25 | [131025-terrain-shadow-merged-morning-500-after.jpg](131025-terrain-shadow-merged-morning-500-after.jpg) |
| 13:10:33 | [131033-terrain-shadow-merged-morning-250-before.jpg](131033-terrain-shadow-merged-morning-250-before.jpg) |
| 13:10:35 | [131035-terrain-shadow-merged-morning-250-after.jpg](131035-terrain-shadow-merged-morning-250-after.jpg) |
| 13:10:40 | [131040-terrain-shadow-merged-morning-1000-compare.jpg](131040-terrain-shadow-merged-morning-1000-compare.jpg) |
| 13:10:40 | [131040-terrain-shadow-merged-morning-last.jpg](131040-terrain-shadow-merged-morning-last.jpg) |
| 13:10:41 | [131041-terrain-shadow-merged-morning-10000-compare.jpg](131041-terrain-shadow-merged-morning-10000-compare.jpg) |
| 13:10:41 | [131041-terrain-shadow-merged-morning-1500-compare.jpg](131041-terrain-shadow-merged-morning-1500-compare.jpg) |
| 13:10:41 | [131041-terrain-shadow-merged-morning-2000-compare.jpg](131041-terrain-shadow-merged-morning-2000-compare.jpg) |
| 13:10:41 | [131041-terrain-shadow-merged-morning-250-compare.jpg](131041-terrain-shadow-merged-morning-250-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-2500-compare.jpg](131042-terrain-shadow-merged-morning-2500-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-3000-compare.jpg](131042-terrain-shadow-merged-morning-3000-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-3500-compare.jpg](131042-terrain-shadow-merged-morning-3500-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-4000-compare.jpg](131042-terrain-shadow-merged-morning-4000-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-4500-compare.jpg](131042-terrain-shadow-merged-morning-4500-compare.jpg) |
| 13:10:42 | [131042-terrain-shadow-merged-morning-500-compare.jpg](131042-terrain-shadow-merged-morning-500-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-5000-compare.jpg](131043-terrain-shadow-merged-morning-5000-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-5500-compare.jpg](131043-terrain-shadow-merged-morning-5500-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-6000-compare.jpg](131043-terrain-shadow-merged-morning-6000-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-6500-compare.jpg](131043-terrain-shadow-merged-morning-6500-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-7000-compare.jpg](131043-terrain-shadow-merged-morning-7000-compare.jpg) |
| 13:10:43 | [131043-terrain-shadow-merged-morning-7500-compare.jpg](131043-terrain-shadow-merged-morning-7500-compare.jpg) |
| 13:10:44 | [131044-terrain-shadow-merged-morning-8000-compare.jpg](131044-terrain-shadow-merged-morning-8000-compare.jpg) |
| 13:10:44 | [131044-terrain-shadow-merged-morning-8500-compare.jpg](131044-terrain-shadow-merged-morning-8500-compare.jpg) |
| 13:10:44 | [131044-terrain-shadow-merged-morning-9000-compare.jpg](131044-terrain-shadow-merged-morning-9000-compare.jpg) |
| 13:10:44 | [131044-terrain-shadow-merged-morning-9500-compare.jpg](131044-terrain-shadow-merged-morning-9500-compare.jpg) |
| 13:10:44 | [131044-voice-hud-desktop-speaking.jpg](131044-voice-hud-desktop-speaking.jpg) |
| 13:10:58 | [131058-terrain-shadow-merged-evening-noshadowmaps-10000-before.jpg](131058-terrain-shadow-merged-evening-noshadowmaps-10000-before.jpg) |
| 13:11:00 | [131100-terrain-shadow-merged-evening-noshadowmaps-10000-after.jpg](131100-terrain-shadow-merged-evening-noshadowmaps-10000-after.jpg) |
| 13:11:05 | [131105-voice-hud-desktop-others.jpg](131105-voice-hud-desktop-others.jpg) |
| 13:11:09 | [131109-terrain-shadow-merged-evening-noshadowmaps-5000-before.jpg](131109-terrain-shadow-merged-evening-noshadowmaps-5000-before.jpg) |
| 13:11:10 | [131110-terrain-shadow-merged-evening-noshadowmaps-5000-after.jpg](131110-terrain-shadow-merged-evening-noshadowmaps-5000-after.jpg) |
| 13:11:19 | [131119-terrain-shadow-merged-evening-noshadowmaps-3000-before.jpg](131119-terrain-shadow-merged-evening-noshadowmaps-3000-before.jpg) |
| 13:11:21 | [131121-terrain-shadow-merged-evening-noshadowmaps-3000-after.jpg](131121-terrain-shadow-merged-evening-noshadowmaps-3000-after.jpg) |
| 13:11:25 | [131125-voice-hud-desktop-hear-nobody.jpg](131125-voice-hud-desktop-hear-nobody.jpg) |
| 13:11:29 | [131129-terrain-shadow-merged-evening-noshadowmaps-2000-before.jpg](131129-terrain-shadow-merged-evening-noshadowmaps-2000-before.jpg) |
| 13:11:31 | [131131-terrain-shadow-merged-evening-noshadowmaps-2000-after.jpg](131131-terrain-shadow-merged-evening-noshadowmaps-2000-after.jpg) |
| 13:11:38 | [131138-terrain-shadow-merged-evening-noshadowmaps-1000-before.jpg](131138-terrain-shadow-merged-evening-noshadowmaps-1000-before.jpg) |
| 13:11:41 | [131141-terrain-shadow-merged-evening-noshadowmaps-1000-after.jpg](131141-terrain-shadow-merged-evening-noshadowmaps-1000-after.jpg) |
| 13:11:45 | [131145-terrain-shadow-merged-evening-noshadowmaps-last.jpg](131145-terrain-shadow-merged-evening-noshadowmaps-last.jpg) |
| 13:11:46 | [131146-terrain-shadow-merged-evening-noshadowmaps-1000-compare.jpg](131146-terrain-shadow-merged-evening-noshadowmaps-1000-compare.jpg) |
| 13:11:46 | [131146-terrain-shadow-merged-evening-noshadowmaps-10000-compare.jpg](131146-terrain-shadow-merged-evening-noshadowmaps-10000-compare.jpg) |
| 13:11:46 | [131146-terrain-shadow-merged-evening-noshadowmaps-2000-compare.jpg](131146-terrain-shadow-merged-evening-noshadowmaps-2000-compare.jpg) |
| 13:11:46 | [131146-terrain-shadow-merged-evening-noshadowmaps-3000-compare.jpg](131146-terrain-shadow-merged-evening-noshadowmaps-3000-compare.jpg) |
| 13:11:46 | [131146-voice-hud-desktop-failed.jpg](131146-voice-hud-desktop-failed.jpg) |
| 13:11:47 | [131147-terrain-shadow-merged-evening-noshadowmaps-5000-compare.jpg](131147-terrain-shadow-merged-evening-noshadowmaps-5000-compare.jpg) |
| 13:12:05 | [131205-terrain-shadow-merged-sunset-vella-before.jpg](131205-terrain-shadow-merged-sunset-vella-before.jpg) |
| 13:12:06 | [131206-voice-hud-desktop-reconnecting.jpg](131206-voice-hud-desktop-reconnecting.jpg) |
| 13:12:07 | [131207-terrain-shadow-merged-sunset-vella-after.jpg](131207-terrain-shadow-merged-sunset-vella-after.jpg) |
| 13:12:09 | [131209-terrain-shadow-merged-sunset-vella-last.jpg](131209-terrain-shadow-merged-sunset-vella-last.jpg) |
| 13:12:26 | [131226-voice-hud-desktop-lines-several.jpg](131226-voice-hud-desktop-lines-several.jpg) |
| 13:12:28 | [131228-terrain-shadow-merged-sunset-vella-noshadowmaps-before.jpg](131228-terrain-shadow-merged-sunset-vella-noshadowmaps-before.jpg) |
| 13:12:30 | [131230-terrain-shadow-merged-sunset-vella-noshadowmaps-after.jpg](131230-terrain-shadow-merged-sunset-vella-noshadowmaps-after.jpg) |
| 13:12:32 | [131232-terrain-shadow-merged-sunset-vella-noshadowmaps-last.jpg](131232-terrain-shadow-merged-sunset-vella-noshadowmaps-last.jpg) |
| 13:12:47 | [131247-voice-hud-desktop-compact-icons.jpg](131247-voice-hud-desktop-compact-icons.jpg) |
| 13:12:49 | [131249-terrain-shadow-merged-morning-encamp-before.jpg](131249-terrain-shadow-merged-morning-encamp-before.jpg) |
| 13:12:51 | [131251-terrain-shadow-merged-morning-encamp-after.jpg](131251-terrain-shadow-merged-morning-encamp-after.jpg) |
| 13:12:55 | [131255-terrain-shadow-merged-morning-encamp-last.jpg](131255-terrain-shadow-merged-morning-encamp-last.jpg) |
| 13:13:15 | [131315-terrain-shadow-merged-approach-evening-compare.mp4](131315-terrain-shadow-merged-approach-evening-compare.mp4) |
| 13:13:17 | [131317-terrain-shadow-merged-approach-morning-compare.mp4](131317-terrain-shadow-merged-approach-morning-compare.mp4) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-compact-icons.jpg](132347-voice-hud-web-voice-hud-phone-compact-icons.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-failed.jpg](132347-voice-hud-web-voice-hud-phone-failed.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-idle.jpg](132347-voice-hud-web-voice-hud-phone-idle.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-lines-fps.jpg](132347-voice-hud-web-voice-hud-phone-lines-fps.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-lines-notice.jpg](132347-voice-hud-web-voice-hud-phone-lines-notice.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-lines-several.jpg](132347-voice-hud-web-voice-hud-phone-lines-several.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-mic-off.jpg](132347-voice-hud-web-voice-hud-phone-mic-off.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-no-voice.jpg](132347-voice-hud-web-voice-hud-phone-no-voice.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-nobody.jpg](132347-voice-hud-web-voice-hud-phone-nobody.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-others.jpg](132347-voice-hud-web-voice-hud-phone-others.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-reconnecting.jpg](132347-voice-hud-web-voice-hud-phone-reconnecting.jpg) |
| 13:23:47 | [132347-voice-hud-web-voice-hud-phone-speaking.jpg](132347-voice-hud-web-voice-hud-phone-speaking.jpg) |
| 13:27:04 | [132704-scenes-newkit-4-newkit-mirror.jpg](132704-scenes-newkit-4-newkit-mirror.jpg) |
| 13:27:15 | [132715-scenes-newkit-4-newkit-mirror-back.jpg](132715-scenes-newkit-4-newkit-mirror-back.jpg) |
| 13:27:41 | [132741-scenes-newkit-4-newkit-bf-ride.jpg](132741-scenes-newkit-4-newkit-bf-ride.jpg) |
| 13:27:52 | [132752-scenes-newkit-4-newkit-front-straight-skinny.jpg](132752-scenes-newkit-4-newkit-front-straight-skinny.jpg) |
| 13:28:03 | [132803-scenes-newkit-4-newkit-front-right-skinny.jpg](132803-scenes-newkit-4-newkit-front-right-skinny.jpg) |
| 13:28:13 | [132813-scenes-newkit-4-newkit-front-straight-fat.jpg](132813-scenes-newkit-4-newkit-front-straight-fat.jpg) |
| 13:28:24 | [132824-scenes-newkit-4-newkit-front-right-fat.jpg](132824-scenes-newkit-4-newkit-front-right-fat.jpg) |
| 13:40:57 | [134057-scenes-wild-env-after-wild-downhill-envalira.jpg](134057-scenes-wild-env-after-wild-downhill-envalira.jpg) |
| 13:42:52 | [134252-8125e837-shot-wayland-face-a-front.jpg](134252-8125e837-shot-wayland-face-a-front.jpg) |
| 13:43:03 | [134303-8125e837-shot-wayland-face-a-threeq.jpg](134303-8125e837-shot-wayland-face-a-threeq.jpg) |
| 13:43:14 | [134314-8125e837-shot-wayland-face-a-side.jpg](134314-8125e837-shot-wayland-face-a-side.jpg) |
| 13:43:25 | [134325-8125e837-shot-wayland-face-b-front.jpg](134325-8125e837-shot-wayland-face-b-front.jpg) |
| 13:43:36 | [134336-8125e837-shot-wayland-face-b-threeq.jpg](134336-8125e837-shot-wayland-face-b-threeq.jpg) |
| 13:43:47 | [134347-8125e837-shot-wayland-face-b-side.jpg](134347-8125e837-shot-wayland-face-b-side.jpg) |
| 13:43:58 | [134358-8125e837-shot-wayland-face-c-front.jpg](134358-8125e837-shot-wayland-face-c-front.jpg) |
| 13:44:09 | [134409-8125e837-shot-wayland-face-c-threeq.jpg](134409-8125e837-shot-wayland-face-c-threeq.jpg) |
| 13:44:19 | [134419-8125e837-shot-wayland-face-c-side.jpg](134419-8125e837-shot-wayland-face-c-side.jpg) |
| 13:44:30 | [134430-8125e837-shot-wayland-face-d-front.jpg](134430-8125e837-shot-wayland-face-d-front.jpg) |
| 13:44:35 | [134435-scenes-wild-env-before-wild-downhill-envalira.jpg](134435-scenes-wild-env-before-wild-downhill-envalira.jpg) |
| 13:44:41 | [134441-8125e837-shot-wayland-face-d-threeq.jpg](134441-8125e837-shot-wayland-face-d-threeq.jpg) |
| 13:44:52 | [134452-8125e837-shot-wayland-face-d-side.jpg](134452-8125e837-shot-wayland-face-d-side.jpg) |
| 13:45:03 | [134503-8125e837-shot-wayland-face-e-front.jpg](134503-8125e837-shot-wayland-face-e-front.jpg) |
| 13:45:14 | [134514-8125e837-shot-wayland-face-e-threeq.jpg](134514-8125e837-shot-wayland-face-e-threeq.jpg) |
| 13:45:25 | [134525-8125e837-shot-wayland-face-e-side.jpg](134525-8125e837-shot-wayland-face-e-side.jpg) |
| 13:45:36 | [134536-8125e837-shot-wayland-face-f-front.jpg](134536-8125e837-shot-wayland-face-f-front.jpg) |
| 13:45:47 | [134547-8125e837-shot-wayland-face-f-threeq.jpg](134547-8125e837-shot-wayland-face-f-threeq.jpg) |
| 13:45:49 | [134549-wild-downhill-envalira-after.mp4](134549-wild-downhill-envalira-after.mp4) |
| 13:45:49 | [134549-wild-downhill-envalira-before.mp4](134549-wild-downhill-envalira-before.mp4) |
| 13:45:50 | [134550-wild-downhill-envalira-before-4s.jpg](134550-wild-downhill-envalira-before-4s.jpg) |
| 13:45:51 | [134551-wild-downhill-envalira-after-4s.jpg](134551-wild-downhill-envalira-after-4s.jpg) |
| 13:45:51 | [134551-wild-downhill-envalira-before-10s.jpg](134551-wild-downhill-envalira-before-10s.jpg) |
| 13:45:52 | [134552-wild-downhill-envalira-after-10s.jpg](134552-wild-downhill-envalira-after-10s.jpg) |
| 13:45:52 | [134552-wild-downhill-envalira-before-after-10s.jpg](134552-wild-downhill-envalira-before-after-10s.jpg) |
| 13:45:58 | [134558-8125e837-shot-wayland-face-f-side.jpg](134558-8125e837-shot-wayland-face-f-side.jpg) |
| 13:46:03 | [134603-wild-downhill-envalira-before-1280.mp4](134603-wild-downhill-envalira-before-1280.mp4) |
| 13:46:08 | [134608-wild-downhill-schauinsland-before-1280.mp4](134608-wild-downhill-schauinsland-before-1280.mp4) |
| 13:46:09 | [134609-8125e837-shot-wayland-face-g-front.jpg](134609-8125e837-shot-wayland-face-g-front.jpg) |
| 13:46:14 | [134614-wild-downhill-envalira-after-1280.mp4](134614-wild-downhill-envalira-after-1280.mp4) |
| 13:46:18 | [134618-wild-downhill-schauinsland-after-1280.mp4](134618-wild-downhill-schauinsland-after-1280.mp4) |
| 13:46:20 | [134620-8125e837-shot-wayland-face-g-threeq.jpg](134620-8125e837-shot-wayland-face-g-threeq.jpg) |
| 13:46:31 | [134631-8125e837-shot-wayland-face-g-side.jpg](134631-8125e837-shot-wayland-face-g-side.jpg) |
| 13:46:42 | [134642-8125e837-shot-wayland-face-h-front.jpg](134642-8125e837-shot-wayland-face-h-front.jpg) |
| 13:46:52 | [134652-8125e837-shot-wayland-face-h-threeq.jpg](134652-8125e837-shot-wayland-face-h-threeq.jpg) |
| 13:47:04 | [134704-8125e837-shot-wayland-face-h-side.jpg](134704-8125e837-shot-wayland-face-h-side.jpg) |
| 13:47:14 | [134714-8125e837-shot-wayland-face-i-front.jpg](134714-8125e837-shot-wayland-face-i-front.jpg) |
| 13:47:26 | [134726-8125e837-shot-wayland-face-i-threeq.jpg](134726-8125e837-shot-wayland-face-i-threeq.jpg) |
| 13:47:37 | [134737-8125e837-shot-wayland-face-i-side.jpg](134737-8125e837-shot-wayland-face-i-side.jpg) |
| 13:47:47 | [134747-8125e837-shot-wayland-face-a-bare.jpg](134747-8125e837-shot-wayland-face-a-bare.jpg) |
| 13:47:58 | [134758-8125e837-shot-wayland-face-b-bare.jpg](134758-8125e837-shot-wayland-face-b-bare.jpg) |
| 13:48:08 | [134808-8125e837-shot-wayland-face-c-bare.jpg](134808-8125e837-shot-wayland-face-c-bare.jpg) |
| 13:48:19 | [134819-8125e837-shot-wayland-face-d-bare.jpg](134819-8125e837-shot-wayland-face-d-bare.jpg) |
| 13:48:30 | [134830-8125e837-shot-wayland-face-e-bare.jpg](134830-8125e837-shot-wayland-face-e-bare.jpg) |
| 13:48:41 | [134841-8125e837-shot-wayland-face-f-bare.jpg](134841-8125e837-shot-wayland-face-f-bare.jpg) |
| 13:48:56 | [134856-8125e837-shot-wayland-face-ride.jpg](134856-8125e837-shot-wayland-face-ride.jpg) |
| 13:51:08 | [135108-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-sant-antoni.jpg](135108-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-sant-antoni.jpg) |
| 13:51:26 | [135126-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-gallery.jpg](135126-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-gallery.jpg) |
| 13:51:43 | [135143-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-gallery-valley.jpg](135143-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-gallery-valley.jpg) |
| 13:52:02 | [135202-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-tunnel.jpg](135202-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-cg3-tunnel.jpg) |
| 13:52:20 | [135220-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-prat-del-ruiders.jpg](135220-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-prat-del-ruiders.jpg) |
| 13:52:37 | [135237-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-radio-andorra.jpg](135237-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-radio-andorra.jpg) |
| 13:52:54 | [135254-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-santa-coloma.jpg](135254-scenes-tunnels-outside-attempt1-andorra-tunnel-outside-santa-coloma.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-device-webgl2.jpg](135355-web-marge-web-web-gpu-device-webgl2.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-forced-webgpu.jpg](135355-web-marge-web-web-gpu-forced-webgpu.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-iphone-safari.jpg](135355-web-marge-web-web-gpu-iphone-safari.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-noframe-webgl2.jpg](135355-web-marge-web-web-gpu-noframe-webgl2.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-uncaptured-webgl2.jpg](135355-web-marge-web-web-gpu-uncaptured-webgl2.jpg) |
| 13:53:55 | [135355-web-marge-web-web-gpu-webgpu.jpg](135355-web-marge-web-web-gpu-webgpu.jpg) |
| 13:55:11 | [135511-scenes-tunnels-after3-andorra-tunnel-arcalis-exit.jpg](135511-scenes-tunnels-after3-andorra-tunnel-arcalis-exit.jpg) |
| 13:55:37 | [135537-scenes-tunnels-after3-andorra-tunnel-arcalis-video.jpg](135537-scenes-tunnels-after3-andorra-tunnel-arcalis-video.jpg) |
| 13:56:34 | [135634-scenes-tunnels-after3-andorra-tunnel-arcalis-video.mp4](135634-scenes-tunnels-after3-andorra-tunnel-arcalis-video.mp4) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-calendar-select.jpg](140254-web-marge-web-web-webgl2-calendar-select.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-calendar.jpg](140254-web-marge-web-web-webgl2-calendar.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-console.jpg](140254-web-marge-web-web-webgl2-console.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-damage-crash.jpg](140254-web-marge-web-web-webgl2-damage-crash.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-damage-fresh.jpg](140254-web-marge-web-web-webgl2-damage-fresh.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-devices-collapsed.jpg](140254-web-marge-web-web-webgl2-devices-collapsed.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-devices-expanded.jpg](140254-web-marge-web-web-webgl2-devices-expanded.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-downloads-OCW-2026-11-28-14-04-20.jpg](140254-web-marge-web-web-webgl2-downloads-OCW-2026-11-28-14-04-20.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-downloads-ocw-2026-11-28-14-04-48.webm](140254-web-marge-web-web-webgl2-downloads-ocw-2026-11-28-14-04-48.webm) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-gamepad.jpg](140254-web-marge-web-web-webgl2-gamepad.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-gps.jpg](140254-web-marge-web-web-webgl2-gps.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-history-delete.jpg](140254-web-marge-web-web-webgl2-history-delete.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-history-ride-file.jpg](140254-web-marge-web-web-webgl2-history-ride-file.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-history-ride-map.jpg](140254-web-marge-web-web-webgl2-history-ride-map.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-hud.jpg](140254-web-marge-web-web-webgl2-hud.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-input-mapping-capture.jpg](140254-web-marge-web-web-webgl2-input-mapping-capture.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-input-mapping-junctions.jpg](140254-web-marge-web-web-webgl2-input-mapping-junctions.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-input-mapping-swapped.jpg](140254-web-marge-web-web-webgl2-input-mapping-swapped.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-input-mapping.jpg](140254-web-marge-web-web-webgl2-input-mapping.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-join.jpg](140254-web-marge-web-web-webgl2-join.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-menu.jpg](140254-web-marge-web-web-webgl2-menu.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-photo-preview.jpg](140254-web-marge-web-web-webgl2-photo-preview.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-ride.jpg](140254-web-marge-web-web-webgl2-ride.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-riders.jpg](140254-web-marge-web-web-webgl2-riders.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-settings.jpg](140254-web-marge-web-web-webgl2-settings.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-strava-recording-downloaded.jpg](140254-web-marge-web-web-webgl2-strava-recording-downloaded.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-strava-recording-saved-to-folder.jpg](140254-web-marge-web-web-webgl2-strava-recording-saved-to-folder.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-strava-recording.jpg](140254-web-marge-web-web-webgl2-strava-recording.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-strava-row.jpg](140254-web-marge-web-web-webgl2-strava-row.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-strava-steps.jpg](140254-web-marge-web-web-webgl2-strava-steps.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-touch-hints.jpg](140254-web-marge-web-web-webgl2-touch-hints.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-touch-hold.jpg](140254-web-marge-web-web-webgl2-touch-hold.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-unicorn-flight.jpg](140254-web-marge-web-web-webgl2-unicorn-flight.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-unicorn-inspect.jpg](140254-web-marge-web-web-webgl2-unicorn-inspect.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-unicorn-menu.jpg](140254-web-marge-web-web-webgl2-unicorn-menu.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-weather.jpg](140254-web-marge-web-web-webgl2-weather.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2-workout-map.jpg](140254-web-marge-web-web-webgl2-workout-map.jpg) |
| 14:02:54 | [140254-web-marge-web-web-webgl2.jpg](140254-web-marge-web-web-webgl2.jpg) |
| 14:05:19 | [140519-web-marge-web-web-compare-webgl2-graphics.jpg](140519-web-marge-web-web-compare-webgl2-graphics.jpg) |
| 14:05:19 | [140519-web-marge-web-web-compare-webgl2-low.jpg](140519-web-marge-web-web-compare-webgl2-low.jpg) |
| 14:05:19 | [140519-web-marge-web-web-compare-webgpu-high.jpg](140519-web-marge-web-web-compare-webgpu-high.jpg) |
| 14:05:19 | [140519-web-marge-web-web-compare.jpg](140519-web-marge-web-web-compare.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-ada.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-ada.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-bea.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-bea.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-blocked.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-blocked.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-i-hear-nobody.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-i-hear-nobody.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-range-far.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-range-far.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-range-selected-far.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-range-selected-far.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit-livekit-selected.jpg](140547-voice-hud-livekit-web-audio-livekit-livekit-selected.jpg) |
| 14:05:47 | [140547-voice-hud-livekit-web-audio-livekit.mic.wav](140547-voice-hud-livekit-web-audio-livekit.mic.wav) |
| 14:06:08 | [140608-web-marge-web-web-gpu-device-webgl2.jpg](140608-web-marge-web-web-gpu-device-webgl2.jpg) |
| 14:06:08 | [140608-web-marge-web-web-gpu-forced-webgpu.jpg](140608-web-marge-web-web-gpu-forced-webgpu.jpg) |
| 14:06:08 | [140608-web-marge-web-web-gpu-iphone-safari.jpg](140608-web-marge-web-web-gpu-iphone-safari.jpg) |
| 14:06:08 | [140608-web-marge-web-web-gpu-noframe-webgl2.jpg](140608-web-marge-web-web-gpu-noframe-webgl2.jpg) |
| 14:06:08 | [140608-web-marge-web-web-gpu-uncaptured-webgl2.jpg](140608-web-marge-web-web-gpu-uncaptured-webgl2.jpg) |
| 14:06:08 | [140608-web-marge-web-web-gpu-webgpu.jpg](140608-web-marge-web-web-gpu-webgpu.jpg) |
| 14:14:25 | [141425-796b5f84-dirty-shot-ocw.jpg](141425-796b5f84-dirty-shot-ocw.jpg) |
| 14:14:35 | [141435-796b5f84-dirty-shot-wayland-ocw-wayland.jpg](141435-796b5f84-dirty-shot-wayland-ocw-wayland.jpg) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-hints.png](141925-web-marge-web-web-webkit-iphone-hints.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-hold.png](141925-web-marge-web-web-webkit-iphone-hold.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-landscape-hints.png](141925-web-marge-web-web-webkit-iphone-landscape-hints.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-landscape-hold.png](141925-web-marge-web-web-webkit-iphone-landscape-hold.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-landscape-riding.png](141925-web-marge-web-web-webkit-iphone-landscape-riding.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-landscape-stopped.png](141925-web-marge-web-web-webkit-iphone-landscape-stopped.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-landscape.png](141925-web-marge-web-web-webkit-iphone-landscape.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-riding.png](141925-web-marge-web-web-webkit-iphone-riding.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-start.png](141925-web-marge-web-web-webkit-iphone-start.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone-stopped.png](141925-web-marge-web-web-webkit-iphone-stopped.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-iphone.png](141925-web-marge-web-web-webkit-iphone.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-layout-android-360x640.png](141925-web-marge-web-web-webkit-layout-android-360x640.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-layout-android-640x360.png](141925-web-marge-web-web-webkit-layout-android-640x360.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-layout-iphone-390x844.png](141925-web-marge-web-web-webkit-layout-iphone-390x844.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-layout-iphone-844x390.png](141925-web-marge-web-web-webkit-layout-iphone-844x390.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-mac.png](141925-web-marge-web-web-webkit-mac.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-too-old-ride.png](141925-web-marge-web-web-webkit-too-old-ride.png) |
| 14:19:25 | [141925-web-marge-web-web-webkit-world-liechtenstein.png](141925-web-marge-web-web-webkit-world-liechtenstein.png) |
| 14:30:51 | [143051-2aba03fb-dirty-shot-ocw.jpg](143051-2aba03fb-dirty-shot-ocw.jpg) |
| 14:31:01 | [143101-2aba03fb-dirty-shot-wayland-ocw-wayland.jpg](143101-2aba03fb-dirty-shot-wayland-ocw-wayland.jpg) |
| 14:40:32 | [144032-scenes-tunnels-outside-before-andorra-tunnel-outside-sant-antoni-right.jpg](144032-scenes-tunnels-outside-before-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 14:40:47 | [144047-scenes-tunnels-outside-before-andorra-tunnel-outside-sant-antoni-left.jpg](144047-scenes-tunnels-outside-before-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 14:41:02 | [144102-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-gallery-right.jpg](144102-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 14:41:17 | [144117-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-gallery-left.jpg](144117-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 14:41:31 | [144131-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-tunnel-right.jpg](144131-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 14:41:46 | [144146-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-tunnel-left.jpg](144146-scenes-tunnels-outside-before-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 14:42:01 | [144201-scenes-tunnels-outside-before-andorra-tunnel-outside-prat-del-ruiders-right.jpg](144201-scenes-tunnels-outside-before-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 14:42:15 | [144215-scenes-tunnels-outside-before-andorra-tunnel-outside-prat-del-ruiders-left.jpg](144215-scenes-tunnels-outside-before-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 14:42:30 | [144230-scenes-tunnels-outside-before-andorra-tunnel-outside-radio-andorra-right.jpg](144230-scenes-tunnels-outside-before-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 14:42:45 | [144245-scenes-tunnels-outside-before-andorra-tunnel-outside-radio-andorra-left.jpg](144245-scenes-tunnels-outside-before-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 14:43:00 | [144300-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg](144300-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 14:43:15 | [144315-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg](144315-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 14:43:29 | [144329-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg](144329-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 14:43:44 | [144344-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg](144344-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 14:43:59 | [144359-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg](144359-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 14:44:14 | [144414-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg](144414-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 14:44:28 | [144428-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg](144428-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 14:44:43 | [144443-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg](144443-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 14:44:58 | [144458-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg](144458-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 14:45:12 | [144512-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg](144512-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 14:45:18 | [144518-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg](144518-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 14:45:18 | [144518-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg](144518-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 14:45:19 | [144519-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg](144519-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 14:45:20 | [144520-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg](144520-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 14:52:25 | [145225-smoke-marge-2026-11-28-cb9f0efe-shot-ocw.jpg](145225-smoke-marge-2026-11-28-cb9f0efe-shot-ocw.jpg) |
| 14:52:36 | [145236-smoke-marge-2026-11-28-cb9f0efe-shot-wayland-ocw-wayland.jpg](145236-smoke-marge-2026-11-28-cb9f0efe-shot-wayland-ocw-wayland.jpg) |
| 14:57:21 | [145721-smoke-faces-7996d5d2-shot-ocw.jpg](145721-smoke-faces-7996d5d2-shot-ocw.jpg) |
| 14:57:33 | [145733-smoke-faces-7996d5d2-shot-wayland-ocw-wayland.jpg](145733-smoke-faces-7996d5d2-shot-wayland-ocw-wayland.jpg) |
| 14:58:35 | [145835-road-holes-a-vella-vsplit-after.jpg](145835-road-holes-a-vella-vsplit-after.jpg) |
| 14:58:54 | [145854-road-holes-b-switchback-after.jpg](145854-road-holes-b-switchback-after.jpg) |
| 14:59:13 | [145913-road-holes-c-hairpin-apex-after.jpg](145913-road-holes-c-hairpin-apex-after.jpg) |
| 14:59:32 | [145932-road-holes-c-hairpin-apex-low-after.jpg](145932-road-holes-c-hairpin-apex-low-after.jpg) |
| 14:59:51 | [145951-road-holes-d-corner-after.jpg](145951-road-holes-d-corner-after.jpg) |
| 15:00:07 | [150007-road-holes-ride-arcalis-hairpins-after.jpg](150007-road-holes-ride-arcalis-hairpins-after.jpg) |
| 15:00:33 | [150033-road-holes-ride-arcalis-hairpins-after.mp4](150033-road-holes-ride-arcalis-hairpins-after.mp4) |
| 15:00:52 | [150052-road-holes-a-vella-vsplit-before.jpg](150052-road-holes-a-vella-vsplit-before.jpg) |
| 15:01:10 | [150110-road-holes-b-switchback-before.jpg](150110-road-holes-b-switchback-before.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-compact-icons.jpg](150118-voice-hud-web-web-voice-hud-desktop-compact-icons.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-devices-open.jpg](150118-voice-hud-web-web-voice-hud-desktop-devices-open.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-failed.jpg](150118-voice-hud-web-web-voice-hud-desktop-failed.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-idle.jpg](150118-voice-hud-web-web-voice-hud-desktop-idle.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-lines-fps.jpg](150118-voice-hud-web-web-voice-hud-desktop-lines-fps.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-lines-notice.jpg](150118-voice-hud-web-web-voice-hud-desktop-lines-notice.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-lines-several.jpg](150118-voice-hud-web-web-voice-hud-desktop-lines-several.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-mic-off.jpg](150118-voice-hud-web-web-voice-hud-desktop-mic-off.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-no-voice.jpg](150118-voice-hud-web-web-voice-hud-desktop-no-voice.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-nobody.jpg](150118-voice-hud-web-web-voice-hud-desktop-nobody.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-others.jpg](150118-voice-hud-web-web-voice-hud-desktop-others.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-reconnecting.jpg](150118-voice-hud-web-web-voice-hud-desktop-reconnecting.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-desktop-speaking.jpg](150118-voice-hud-web-web-voice-hud-desktop-speaking.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-compact-icons.jpg](150118-voice-hud-web-web-voice-hud-phone-compact-icons.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-failed.jpg](150118-voice-hud-web-web-voice-hud-phone-failed.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-idle.jpg](150118-voice-hud-web-web-voice-hud-phone-idle.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-lines-fps.jpg](150118-voice-hud-web-web-voice-hud-phone-lines-fps.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-lines-notice.jpg](150118-voice-hud-web-web-voice-hud-phone-lines-notice.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-lines-several.jpg](150118-voice-hud-web-web-voice-hud-phone-lines-several.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-mic-off.jpg](150118-voice-hud-web-web-voice-hud-phone-mic-off.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-no-voice.jpg](150118-voice-hud-web-web-voice-hud-phone-no-voice.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-nobody.jpg](150118-voice-hud-web-web-voice-hud-phone-nobody.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-others.jpg](150118-voice-hud-web-web-voice-hud-phone-others.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-reconnecting.jpg](150118-voice-hud-web-web-voice-hud-phone-reconnecting.jpg) |
| 15:01:18 | [150118-voice-hud-web-web-voice-hud-phone-speaking.jpg](150118-voice-hud-web-web-voice-hud-phone-speaking.jpg) |
| 15:01:29 | [150129-road-holes-c-hairpin-apex-before.jpg](150129-road-holes-c-hairpin-apex-before.jpg) |
| 15:01:48 | [150148-road-holes-c-hairpin-apex-low-before.jpg](150148-road-holes-c-hairpin-apex-low-before.jpg) |
| 15:02:07 | [150207-road-holes-d-corner-before.jpg](150207-road-holes-d-corner-before.jpg) |
| 15:02:15 | [150215-road-holes-a-vella-vsplit-compare.jpg](150215-road-holes-a-vella-vsplit-compare.jpg) |
| 15:02:16 | [150216-road-holes-b-switchback-compare.jpg](150216-road-holes-b-switchback-compare.jpg) |
| 15:02:16 | [150216-road-holes-c-hairpin-apex-compare.jpg](150216-road-holes-c-hairpin-apex-compare.jpg) |
| 15:02:16 | [150216-road-holes-d-corner-compare.jpg](150216-road-holes-d-corner-compare.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-gravel-drops-out.jpg](150508-hand-fix-v2-before-handfix-gravel-drops-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-gravel-drops-top.jpg](150508-hand-fix-v2-before-handfix-gravel-drops-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-gravel-hoods-out.jpg](150508-hand-fix-v2-before-handfix-gravel-hoods-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-gravel-hoods-top.jpg](150508-hand-fix-v2-before-handfix-gravel-hoods-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-mtb-grips-out.jpg](150508-hand-fix-v2-before-handfix-mtb-grips-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-mtb-grips-top.jpg](150508-hand-fix-v2-before-handfix-mtb-grips-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-drops-out.jpg](150508-hand-fix-v2-before-handfix-road-drops-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-drops-top.jpg](150508-hand-fix-v2-before-handfix-road-drops-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-handshake-out.jpg](150508-hand-fix-v2-before-handfix-road-handshake-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-handshake-top.jpg](150508-hand-fix-v2-before-handfix-road-handshake-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-hoods-out.jpg](150508-hand-fix-v2-before-handfix-road-hoods-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-hoods-top.jpg](150508-hand-fix-v2-before-handfix-road-hoods-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-tops-out.jpg](150508-hand-fix-v2-before-handfix-road-tops-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-road-tops-top.jpg](150508-hand-fix-v2-before-handfix-road-tops-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-tt-basebar-out.jpg](150508-hand-fix-v2-before-handfix-tt-basebar-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-tt-basebar-top.jpg](150508-hand-fix-v2-before-handfix-tt-basebar-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-tt-extensions-out.jpg](150508-hand-fix-v2-before-handfix-tt-extensions-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handfix-tt-extensions-top.jpg](150508-hand-fix-v2-before-handfix-tt-extensions-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-cuff-full-drops-top.jpg](150508-hand-fix-v2-before-handv2-cuff-full-drops-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-cuff-full-hoods.jpg](150508-hand-fix-v2-before-handv2-cuff-full-hoods.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-cuff-winter-drops.jpg](150508-hand-fix-v2-before-handv2-cuff-winter-drops.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-cuff-winter-hoods-top.jpg](150508-hand-fix-v2-before-handv2-cuff-winter-hoods-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-mtb-far-out.jpg](150508-hand-fix-v2-before-handv2-mtb-far-out.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-mtb-far-top.jpg](150508-hand-fix-v2-before-handv2-mtb-far-top.jpg) |
| 15:05:08 | [150508-hand-fix-v2-before-handv2-tt-extensions-top.jpg](150508-hand-fix-v2-before-handv2-tt-extensions-top.jpg) |
| 15:11:06 | [151106-d33b1170-dirty-shot-ocw.jpg](151106-d33b1170-dirty-shot-ocw.jpg) |
| 15:11:17 | [151117-d33b1170-dirty-shot-wayland-ocw-wayland.jpg](151117-d33b1170-dirty-shot-wayland-ocw-wayland.jpg) |
| 15:13:18 | [151318-road-holes-a-vella-vsplit-after.jpg](151318-road-holes-a-vella-vsplit-after.jpg) |
| 15:13:56 | [151356-road-holes-c-hairpin-apex-after.jpg](151356-road-holes-c-hairpin-apex-after.jpg) |
| 15:14:15 | [151415-road-holes-c-hairpin-apex-low-after.jpg](151415-road-holes-c-hairpin-apex-low-after.jpg) |
| 15:14:29 | [151429-road-holes-ride-arcalis-hairpins-after.jpg](151429-road-holes-ride-arcalis-hairpins-after.jpg) |
| 15:14:49 | [151449-road-holes-ride-arcalis-hairpins-after.mp4](151449-road-holes-ride-arcalis-hairpins-after.mp4) |
| 15:15:08 | [151508-road-holes-a-vella-vsplit-before.jpg](151508-road-holes-a-vella-vsplit-before.jpg) |
| 15:15:46 | [151546-road-holes-c-hairpin-apex-before.jpg](151546-road-holes-c-hairpin-apex-before.jpg) |
| 15:16:05 | [151605-road-holes-c-hairpin-apex-low-before.jpg](151605-road-holes-c-hairpin-apex-low-before.jpg) |
| 15:16:12 | [151612-road-holes-a-vella-vsplit-compare.jpg](151612-road-holes-a-vella-vsplit-compare.jpg) |
| 15:16:12 | [151612-road-holes-c-hairpin-apex-compare.jpg](151612-road-holes-c-hairpin-apex-compare.jpg) |
| 15:16:12 | [151612-road-holes-c-hairpin-apex-low-compare.jpg](151612-road-holes-c-hairpin-apex-low-compare.jpg) |
| 15:16:27 | [151627-road-holes-ride-arcalis-hairpins-after-1280.mp4](151627-road-holes-ride-arcalis-hairpins-after-1280.mp4) |
| 15:19:50 | [151950-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg](151950-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 15:20:05 | [152005-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg](152005-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 15:20:20 | [152020-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg](152020-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 15:20:35 | [152035-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg](152035-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 15:20:50 | [152050-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg](152050-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 15:21:05 | [152105-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg](152105-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 15:21:19 | [152119-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg](152119-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 15:21:34 | [152134-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg](152134-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 15:21:49 | [152149-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg](152149-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 15:22:04 | [152204-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg](152204-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 15:22:10 | [152210-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg](152210-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 15:22:11 | [152211-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg](152211-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 15:22:11 | [152211-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg](152211-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 15:22:11 | [152211-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg](152211-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 15:22:11 | [152211-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg](152211-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 15:22:19 | [152219-scenes-tunnels-after3-andorra-tunnel-arcalis-entry.jpg](152219-scenes-tunnels-after3-andorra-tunnel-arcalis-entry.jpg) |
| 15:22:34 | [152234-scenes-tunnels-after3-andorra-tunnel-arcalis-exit.jpg](152234-scenes-tunnels-after3-andorra-tunnel-arcalis-exit.jpg) |
| 15:22:50 | [152250-scenes-tunnels-after3-andorra-tunnel-envalira-entry.jpg](152250-scenes-tunnels-after3-andorra-tunnel-envalira-entry.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-compact-icons.jpg](152309-voice-hud-web2-web-voice-hud-desktop-compact-icons.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-devices-open.jpg](152309-voice-hud-web2-web-voice-hud-desktop-devices-open.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-failed.jpg](152309-voice-hud-web2-web-voice-hud-desktop-failed.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-idle.jpg](152309-voice-hud-web2-web-voice-hud-desktop-idle.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-lines-fps.jpg](152309-voice-hud-web2-web-voice-hud-desktop-lines-fps.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-lines-notice.jpg](152309-voice-hud-web2-web-voice-hud-desktop-lines-notice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-lines-several.jpg](152309-voice-hud-web2-web-voice-hud-desktop-lines-several.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-mic-off.jpg](152309-voice-hud-web2-web-voice-hud-desktop-mic-off.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-no-voice.jpg](152309-voice-hud-web2-web-voice-hud-desktop-no-voice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-nobody.jpg](152309-voice-hud-web2-web-voice-hud-desktop-nobody.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-others.jpg](152309-voice-hud-web2-web-voice-hud-desktop-others.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-reconnecting.jpg](152309-voice-hud-web2-web-voice-hud-desktop-reconnecting.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-desktop-speaking.jpg](152309-voice-hud-web2-web-voice-hud-desktop-speaking.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-compact-icons.jpg](152309-voice-hud-web2-web-voice-hud-phone-compact-icons.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-failed.jpg](152309-voice-hud-web2-web-voice-hud-phone-failed.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-idle.jpg](152309-voice-hud-web2-web-voice-hud-phone-idle.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-lines-fps.jpg](152309-voice-hud-web2-web-voice-hud-phone-lines-fps.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-lines-notice.jpg](152309-voice-hud-web2-web-voice-hud-phone-lines-notice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-lines-several.jpg](152309-voice-hud-web2-web-voice-hud-phone-lines-several.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-mic-off.jpg](152309-voice-hud-web2-web-voice-hud-phone-mic-off.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-no-voice.jpg](152309-voice-hud-web2-web-voice-hud-phone-no-voice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-nobody.jpg](152309-voice-hud-web2-web-voice-hud-phone-nobody.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-others.jpg](152309-voice-hud-web2-web-voice-hud-phone-others.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-reconnecting.jpg](152309-voice-hud-web2-web-voice-hud-phone-reconnecting.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-compact-icons.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-compact-icons.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-failed.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-failed.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-idle.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-idle.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-lines-fps.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-lines-fps.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-lines-notice.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-lines-notice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-lines-several.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-lines-several.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-mic-off.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-mic-off.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-no-voice.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-no-voice.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-nobody.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-nobody.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-others.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-others.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-reconnecting.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-reconnecting.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-safe-speaking.jpg](152309-voice-hud-web2-web-voice-hud-phone-safe-speaking.jpg) |
| 15:23:09 | [152309-voice-hud-web2-web-voice-hud-phone-speaking.jpg](152309-voice-hud-web2-web-voice-hud-phone-speaking.jpg) |
| 15:23:17 | [152317-scenes-tunnels-after3-andorra-tunnel-arcalis-video.jpg](152317-scenes-tunnels-after3-andorra-tunnel-arcalis-video.jpg) |
| 15:24:07 | [152407-scenes-tunnels-after3-andorra-tunnel-arcalis-video.mp4](152407-scenes-tunnels-after3-andorra-tunnel-arcalis-video.mp4) |
| 15:24:34 | [152434-scenes-tunnels-after3-tunnel-video.jpg](152434-scenes-tunnels-after3-tunnel-video.jpg) |
| 15:25:06 | [152506-scenes-tunnels-after3-tunnel-video.mp4](152506-scenes-tunnels-after3-tunnel-video.mp4) |
| 15:25:20 | [152520-scenes-tunnels-after3-tunnel-ceiling-day.jpg](152520-scenes-tunnels-after3-tunnel-ceiling-day.jpg) |
| 15:25:35 | [152535-scenes-tunnels-after3-tunnel-ceiling-night.jpg](152535-scenes-tunnels-after3-tunnel-ceiling-night.jpg) |
| 15:25:49 | [152549-scenes-tunnels-after3-tunnel-portal-day.jpg](152549-scenes-tunnels-after3-tunnel-portal-day.jpg) |
| 15:37:03 | [153703-754c7ab4-dirty-shot-wayland-handfix-road-hoods-out.jpg](153703-754c7ab4-dirty-shot-wayland-handfix-road-hoods-out.jpg) |
| 15:44:48 | [154448-754c7ab4-dirty-shot-wayland-handfix-road-hoods-top.jpg](154448-754c7ab4-dirty-shot-wayland-handfix-road-hoods-top.jpg) |
| 15:44:59 | [154459-754c7ab4-dirty-shot-wayland-handfix-road-handshake-out.jpg](154459-754c7ab4-dirty-shot-wayland-handfix-road-handshake-out.jpg) |
| 15:45:10 | [154510-754c7ab4-dirty-shot-wayland-handfix-road-handshake-top.jpg](154510-754c7ab4-dirty-shot-wayland-handfix-road-handshake-top.jpg) |
| 15:45:21 | [154521-754c7ab4-dirty-shot-wayland-handfix-road-drops-out.jpg](154521-754c7ab4-dirty-shot-wayland-handfix-road-drops-out.jpg) |
| 15:45:32 | [154532-754c7ab4-dirty-shot-wayland-handfix-road-drops-top.jpg](154532-754c7ab4-dirty-shot-wayland-handfix-road-drops-top.jpg) |
| 15:45:44 | [154544-754c7ab4-dirty-shot-wayland-handfix-road-tops-out.jpg](154544-754c7ab4-dirty-shot-wayland-handfix-road-tops-out.jpg) |
| 15:45:55 | [154555-754c7ab4-dirty-shot-wayland-handfix-road-tops-top.jpg](154555-754c7ab4-dirty-shot-wayland-handfix-road-tops-top.jpg) |
| 15:46:06 | [154606-754c7ab4-dirty-shot-wayland-handfix-tt-extensions-out.jpg](154606-754c7ab4-dirty-shot-wayland-handfix-tt-extensions-out.jpg) |
| 15:46:17 | [154617-754c7ab4-dirty-shot-wayland-handfix-tt-extensions-top.jpg](154617-754c7ab4-dirty-shot-wayland-handfix-tt-extensions-top.jpg) |
| 15:46:29 | [154629-754c7ab4-dirty-shot-wayland-handfix-tt-basebar-out.jpg](154629-754c7ab4-dirty-shot-wayland-handfix-tt-basebar-out.jpg) |
| 15:46:39 | [154639-754c7ab4-dirty-shot-wayland-handfix-tt-basebar-top.jpg](154639-754c7ab4-dirty-shot-wayland-handfix-tt-basebar-top.jpg) |
| 15:46:50 | [154650-754c7ab4-dirty-shot-wayland-handfix-mtb-grips-out.jpg](154650-754c7ab4-dirty-shot-wayland-handfix-mtb-grips-out.jpg) |
| 15:47:01 | [154701-754c7ab4-dirty-shot-wayland-handfix-mtb-grips-top.jpg](154701-754c7ab4-dirty-shot-wayland-handfix-mtb-grips-top.jpg) |
| 15:47:12 | [154712-754c7ab4-dirty-shot-wayland-handfix-gravel-hoods-out.jpg](154712-754c7ab4-dirty-shot-wayland-handfix-gravel-hoods-out.jpg) |
| 15:47:23 | [154723-754c7ab4-dirty-shot-wayland-handfix-gravel-hoods-top.jpg](154723-754c7ab4-dirty-shot-wayland-handfix-gravel-hoods-top.jpg) |
| 15:47:34 | [154734-754c7ab4-dirty-shot-wayland-handfix-gravel-drops-out.jpg](154734-754c7ab4-dirty-shot-wayland-handfix-gravel-drops-out.jpg) |
| 15:47:38 | [154738-voice-hud-desktop-no-voice.jpg](154738-voice-hud-desktop-no-voice.jpg) |
| 15:47:44 | [154744-754c7ab4-dirty-shot-wayland-handfix-gravel-drops-top.jpg](154744-754c7ab4-dirty-shot-wayland-handfix-gravel-drops-top.jpg) |
| 15:47:55 | [154755-754c7ab4-dirty-shot-wayland-handv2-cuff-full-hoods.jpg](154755-754c7ab4-dirty-shot-wayland-handv2-cuff-full-hoods.jpg) |
| 15:48:02 | [154802-voice-hud-desktop-not-in-call.jpg](154802-voice-hud-desktop-not-in-call.jpg) |
| 15:48:06 | [154806-754c7ab4-dirty-shot-wayland-handv2-cuff-winter-drops.jpg](154806-754c7ab4-dirty-shot-wayland-handv2-cuff-winter-drops.jpg) |
| 15:48:18 | [154818-754c7ab4-dirty-shot-wayland-handv2-cuff-full-drops-top.jpg](154818-754c7ab4-dirty-shot-wayland-handv2-cuff-full-drops-top.jpg) |
| 15:48:26 | [154826-voice-hud-desktop-mic-off.jpg](154826-voice-hud-desktop-mic-off.jpg) |
| 15:48:29 | [154829-754c7ab4-dirty-shot-wayland-handv2-cuff-winter-hoods-top.jpg](154829-754c7ab4-dirty-shot-wayland-handv2-cuff-winter-hoods-top.jpg) |
| 15:48:40 | [154840-754c7ab4-dirty-shot-wayland-handv2-mtb-far-out.jpg](154840-754c7ab4-dirty-shot-wayland-handv2-mtb-far-out.jpg) |
| 15:48:51 | [154851-754c7ab4-dirty-shot-wayland-handv2-mtb-far-top.jpg](154851-754c7ab4-dirty-shot-wayland-handv2-mtb-far-top.jpg) |
| 15:48:51 | [154851-voice-hud-desktop-speaking.jpg](154851-voice-hud-desktop-speaking.jpg) |
| 15:49:02 | [154902-754c7ab4-dirty-shot-wayland-handv2-tt-extensions-top.jpg](154902-754c7ab4-dirty-shot-wayland-handv2-tt-extensions-top.jpg) |
| 15:49:15 | [154915-voice-hud-desktop-others.jpg](154915-voice-hud-desktop-others.jpg) |
| 15:49:40 | [154940-voice-hud-desktop-hear-nobody.jpg](154940-voice-hud-desktop-hear-nobody.jpg) |
| 15:50:04 | [155004-voice-hud-desktop-failed.jpg](155004-voice-hud-desktop-failed.jpg) |
| 15:50:29 | [155029-voice-hud-desktop-reconnecting.jpg](155029-voice-hud-desktop-reconnecting.jpg) |
| 15:50:53 | [155053-voice-hud-desktop-lines-several.jpg](155053-voice-hud-desktop-lines-several.jpg) |
| 15:51:17 | [155117-voice-hud-desktop-compact-icons.jpg](155117-voice-hud-desktop-compact-icons.jpg) |
| 15:59:24 | [155924-ae17a564-shot-wayland-face-c-front.jpg](155924-ae17a564-shot-wayland-face-c-front.jpg) |
| 15:59:35 | [155935-ae17a564-shot-wayland-face-e-front.jpg](155935-ae17a564-shot-wayland-face-e-front.jpg) |
| 15:59:46 | [155946-ae17a564-shot-wayland-face-h-threeq.jpg](155946-ae17a564-shot-wayland-face-h-threeq.jpg) |
| 15:59:57 | [155957-ae17a564-shot-wayland-face-c-bare.jpg](155957-ae17a564-shot-wayland-face-c-bare.jpg) |
| 16:00:10 | [160010-ae17a564-shot-wayland-face-ride.jpg](160010-ae17a564-shot-wayland-face-ride.jpg) |
| 16:01:55 | [160155-scenes-newkit-5-newkit-front-right-skinny.jpg](160155-scenes-newkit-5-newkit-front-right-skinny.jpg) |
| 16:02:06 | [160206-scenes-newkit-5-newkit-front-right-fat.jpg](160206-scenes-newkit-5-newkit-front-right-fat.jpg) |
| 16:05:22 | [160522-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg](160522-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 16:05:38 | [160538-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg](160538-scenes-tunnels-outside-after-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 16:05:55 | [160555-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg](160555-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 16:06:11 | [160611-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg](160611-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 16:06:26 | [160626-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg](160626-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 16:06:43 | [160643-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg](160643-scenes-tunnels-outside-after-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 16:06:59 | [160659-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg](160659-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 16:07:15 | [160715-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg](160715-scenes-tunnels-outside-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 16:07:31 | [160731-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg](160731-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 16:07:48 | [160748-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg](160748-scenes-tunnels-outside-after-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 16:08:05 | [160805-scenes-tunnels-after4-andorra-tunnel-arcalis-entry.jpg](160805-scenes-tunnels-after4-andorra-tunnel-arcalis-entry.jpg) |
| 16:08:22 | [160822-scenes-tunnels-after4-andorra-tunnel-arcalis-exit.jpg](160822-scenes-tunnels-after4-andorra-tunnel-arcalis-exit.jpg) |
| 16:08:38 | [160838-scenes-tunnels-after4-andorra-tunnel-arcalis-inside-day.jpg](160838-scenes-tunnels-after4-andorra-tunnel-arcalis-inside-day.jpg) |
| 16:08:54 | [160854-scenes-tunnels-after4-andorra-tunnel-arcalis-inside-night.jpg](160854-scenes-tunnels-after4-andorra-tunnel-arcalis-inside-night.jpg) |
| 16:09:25 | [160925-scenes-tunnels-after4-andorra-tunnel-arcalis-video.jpg](160925-scenes-tunnels-after4-andorra-tunnel-arcalis-video.jpg) |
| 16:10:07 | [161007-scenes-tunnels-after4-andorra-tunnel-arcalis-video.mp4](161007-scenes-tunnels-after4-andorra-tunnel-arcalis-video.mp4) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 16:10:16 | [161016-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg](161016-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-arcalis-entry.jpg](161017-scenes-tunnels-compare-andorra-tunnel-arcalis-entry.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-arcalis-exit.jpg](161017-scenes-tunnels-compare-andorra-tunnel-arcalis-exit.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-arcalis-inside-day.jpg](161017-scenes-tunnels-compare-andorra-tunnel-arcalis-inside-day.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg](161017-scenes-tunnels-compare-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg](161017-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg](161017-scenes-tunnels-compare-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 16:10:17 | [161017-scenes-tunnels-compare-tunnel-ceiling-day.jpg](161017-scenes-tunnels-compare-tunnel-ceiling-day.jpg) |
| 16:10:39 | [161039-scenes-tunnels-after4-andorra-tunnel-arcalis-video-1280.mp4](161039-scenes-tunnels-after4-andorra-tunnel-arcalis-video-1280.mp4) |
| 16:31:55 | [163155-voice-hud-marge-desktop-no-voice.jpg](163155-voice-hud-marge-desktop-no-voice.jpg) |
| 16:32:20 | [163220-voice-hud-marge-desktop-not-in-call.jpg](163220-voice-hud-marge-desktop-not-in-call.jpg) |
| 16:32:42 | [163242-voice-hud-marge-desktop-mic-off.jpg](163242-voice-hud-marge-desktop-mic-off.jpg) |
| 16:33:10 | [163310-voice-hud-marge-desktop-speaking.jpg](163310-voice-hud-marge-desktop-speaking.jpg) |
| 16:33:38 | [163338-voice-hud-marge-desktop-others.jpg](163338-voice-hud-marge-desktop-others.jpg) |
| 16:34:10 | [163410-voice-hud-marge-desktop-hear-nobody.jpg](163410-voice-hud-marge-desktop-hear-nobody.jpg) |
| 16:34:44 | [163444-voice-hud-marge-desktop-failed.jpg](163444-voice-hud-marge-desktop-failed.jpg) |
| 16:35:18 | [163518-voice-hud-marge-desktop-reconnecting.jpg](163518-voice-hud-marge-desktop-reconnecting.jpg) |
| 16:35:47 | [163547-voice-hud-marge-desktop-lines-several.jpg](163547-voice-hud-marge-desktop-lines-several.jpg) |
| 16:36:21 | [163621-voice-hud-marge-desktop-compact-icons.jpg](163621-voice-hud-marge-desktop-compact-icons.jpg) |
| 16:40:02 | [164002-79a773dc-shot-ocw.jpg](164002-79a773dc-shot-ocw.jpg) |
| 16:40:12 | [164012-79a773dc-shot-wayland-ocw-wayland.jpg](164012-79a773dc-shot-wayland-ocw-wayland.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-compact-icons.jpg](164736-voice-hud-marge-web-voice-hud-desktop-compact-icons.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-devices-open.jpg](164736-voice-hud-marge-web-voice-hud-desktop-devices-open.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-failed.jpg](164736-voice-hud-marge-web-voice-hud-desktop-failed.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-idle.jpg](164736-voice-hud-marge-web-voice-hud-desktop-idle.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-lines-fps.jpg](164736-voice-hud-marge-web-voice-hud-desktop-lines-fps.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-lines-notice.jpg](164736-voice-hud-marge-web-voice-hud-desktop-lines-notice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-lines-several.jpg](164736-voice-hud-marge-web-voice-hud-desktop-lines-several.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-mic-off.jpg](164736-voice-hud-marge-web-voice-hud-desktop-mic-off.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-no-voice.jpg](164736-voice-hud-marge-web-voice-hud-desktop-no-voice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-nobody.jpg](164736-voice-hud-marge-web-voice-hud-desktop-nobody.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-others.jpg](164736-voice-hud-marge-web-voice-hud-desktop-others.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-reconnecting.jpg](164736-voice-hud-marge-web-voice-hud-desktop-reconnecting.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-desktop-speaking.jpg](164736-voice-hud-marge-web-voice-hud-desktop-speaking.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-compact-icons.jpg](164736-voice-hud-marge-web-voice-hud-phone-compact-icons.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-failed.jpg](164736-voice-hud-marge-web-voice-hud-phone-failed.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-idle.jpg](164736-voice-hud-marge-web-voice-hud-phone-idle.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-lines-fps.jpg](164736-voice-hud-marge-web-voice-hud-phone-lines-fps.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-lines-notice.jpg](164736-voice-hud-marge-web-voice-hud-phone-lines-notice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-lines-several.jpg](164736-voice-hud-marge-web-voice-hud-phone-lines-several.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-mic-off.jpg](164736-voice-hud-marge-web-voice-hud-phone-mic-off.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-no-voice.jpg](164736-voice-hud-marge-web-voice-hud-phone-no-voice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-nobody.jpg](164736-voice-hud-marge-web-voice-hud-phone-nobody.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-others.jpg](164736-voice-hud-marge-web-voice-hud-phone-others.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-reconnecting.jpg](164736-voice-hud-marge-web-voice-hud-phone-reconnecting.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-compact-icons.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-compact-icons.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-failed.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-failed.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-idle.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-idle.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-lines-fps.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-lines-fps.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-lines-notice.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-lines-notice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-lines-several.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-lines-several.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-mic-off.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-mic-off.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-no-voice.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-no-voice.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-nobody.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-nobody.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-others.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-others.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-reconnecting.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-reconnecting.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-safe-speaking.jpg](164736-voice-hud-marge-web-voice-hud-phone-safe-speaking.jpg) |
| 16:47:36 | [164736-voice-hud-marge-web-voice-hud-phone-speaking.jpg](164736-voice-hud-marge-web-voice-hud-phone-speaking.jpg) |
| 16:47:48 | [164748-scenes-fix-after-andorra-tunnel-arcalis-exit.jpg](164748-scenes-fix-after-andorra-tunnel-arcalis-exit.jpg) |
| 16:48:08 | [164808-scenes-fix-after-andorra-tunnel-arcalis-video.jpg](164808-scenes-fix-after-andorra-tunnel-arcalis-video.jpg) |
| 16:48:33 | [164833-scenes-fix-after-andorra-tunnel-arcalis-video.mp4](164833-scenes-fix-after-andorra-tunnel-arcalis-video.mp4) |
| 16:48:48 | [164848-scenes-fix-after-andorra-tunnel-outside-sant-antoni-right.jpg](164848-scenes-fix-after-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 16:49:04 | [164904-scenes-fix-after-andorra-tunnel-outside-sant-antoni-left.jpg](164904-scenes-fix-after-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 16:49:20 | [164920-scenes-fix-after-andorra-tunnel-outside-cg3-gallery-right.jpg](164920-scenes-fix-after-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 16:49:35 | [164935-scenes-fix-after-andorra-tunnel-outside-cg3-gallery-left.jpg](164935-scenes-fix-after-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 16:49:50 | [164950-scenes-fix-after-andorra-tunnel-outside-cg3-tunnel-right.jpg](164950-scenes-fix-after-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 16:50:06 | [165006-scenes-fix-after-andorra-tunnel-outside-cg3-tunnel-left.jpg](165006-scenes-fix-after-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 16:50:22 | [165022-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg](165022-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 16:50:38 | [165038-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg](165038-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 16:50:55 | [165055-scenes-fix-after-andorra-tunnel-outside-radio-andorra-right.jpg](165055-scenes-fix-after-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 16:51:10 | [165110-scenes-fix-after-andorra-tunnel-outside-radio-andorra-left.jpg](165110-scenes-fix-after-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 16:51:26 | [165126-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-left-night.jpg](165126-scenes-fix-after-andorra-tunnel-outside-prat-del-ruiders-left-night.jpg) |
| 16:51:41 | [165141-scenes-fix-after-andorra-tunnel-outside-radio-andorra-left-night.jpg](165141-scenes-fix-after-andorra-tunnel-outside-radio-andorra-left-night.jpg) |
| 16:52:17 | [165217-scenes-fix-compare-andorra-tunnel-outside-cg3-gallery-left.jpg](165217-scenes-fix-compare-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 16:52:17 | [165217-scenes-fix-compare-andorra-tunnel-outside-cg3-gallery-right.jpg](165217-scenes-fix-compare-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 16:52:17 | [165217-scenes-fix-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg](165217-scenes-fix-compare-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 16:52:17 | [165217-scenes-fix-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg](165217-scenes-fix-compare-andorra-tunnel-outside-cg3-tunnel-right.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-radio-andorra-left.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-radio-andorra-right.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-sant-antoni-left.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-sant-antoni-left.jpg) |
| 16:52:18 | [165218-scenes-fix-compare-andorra-tunnel-outside-sant-antoni-right.jpg](165218-scenes-fix-compare-andorra-tunnel-outside-sant-antoni-right.jpg) |
| 16:52:19 | [165219-scenes-fix-compare-andorra-tunnel-arcalis-exit.jpg](165219-scenes-fix-compare-andorra-tunnel-arcalis-exit.jpg) |
| 16:52:19 | [165219-scenes-fix-compare-day-night-prat-del-ruiders-left.jpg](165219-scenes-fix-compare-day-night-prat-del-ruiders-left.jpg) |
| 16:52:19 | [165219-scenes-fix-compare-day-night-radio-andorra-left.jpg](165219-scenes-fix-compare-day-night-radio-andorra-left.jpg) |
| 16:52:50 | [165250-c893e30f-shot-wayland-face-c-front.jpg](165250-c893e30f-shot-wayland-face-c-front.jpg) |
| 16:53:01 | [165301-c893e30f-shot-wayland-face-c-threeq.jpg](165301-c893e30f-shot-wayland-face-c-threeq.jpg) |
| 16:53:12 | [165312-c893e30f-shot-wayland-face-c-side.jpg](165312-c893e30f-shot-wayland-face-c-side.jpg) |
| 16:53:13 | [165313-scenes-fix-compare-arcalis-portal-frames.jpg](165313-scenes-fix-compare-arcalis-portal-frames.jpg) |
| 16:53:23 | [165323-c893e30f-shot-wayland-face-h-front.jpg](165323-c893e30f-shot-wayland-face-h-front.jpg) |
| 16:53:34 | [165334-c893e30f-shot-wayland-face-h-threeq.jpg](165334-c893e30f-shot-wayland-face-h-threeq.jpg) |
| 16:53:46 | [165346-c893e30f-shot-wayland-face-h-side.jpg](165346-c893e30f-shot-wayland-face-h-side.jpg) |
| 16:53:57 | [165357-c893e30f-shot-wayland-face-i-front.jpg](165357-c893e30f-shot-wayland-face-i-front.jpg) |
| 16:54:08 | [165408-c893e30f-shot-wayland-face-i-threeq.jpg](165408-c893e30f-shot-wayland-face-i-threeq.jpg) |
| 16:54:19 | [165419-c893e30f-shot-wayland-face-i-side.jpg](165419-c893e30f-shot-wayland-face-i-side.jpg) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-end.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-end.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-slower.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-landscape-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-text-field.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-text-field.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-session.webm](170534-touch-controls-2026-11-28-web-touch-chromium-phone-session.webm) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-slower.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-phone-stopped.png](170534-touch-controls-2026-11-28-web-touch-chromium-phone-stopped.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-end.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-end.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-faster.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-slower.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-landscape-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-chromium-tablet-slower.png](170534-touch-controls-2026-11-28-web-touch-chromium-tablet-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-end.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-end.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-slower.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-landscape-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-text-field.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-text-field.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-session.webm](170534-touch-controls-2026-11-28-web-touch-webkit-phone-session.webm) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-slower.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-phone-stopped.png](170534-touch-controls-2026-11-28-web-touch-webkit-phone-stopped.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-end.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden-note.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-shown.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-end.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-end.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-faster.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-faster.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-slower.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-landscape-slower.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu-settings.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu-settings.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu-touch-controls.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu-touch-controls.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-menu.png) |
| 17:05:34 | [170534-touch-controls-2026-11-28-web-touch-webkit-tablet-slower.png](170534-touch-controls-2026-11-28-web-touch-webkit-tablet-slower.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-faster.png](171218-touch-controls-2026-11-28-web-webkit-iphone-faster.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-hints.png](171218-touch-controls-2026-11-28-web-webkit-iphone-hints.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-hold.png](171218-touch-controls-2026-11-28-web-webkit-iphone-hold.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-faster.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-faster.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-hints.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-hints.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-hold.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-hold.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-riding.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-riding.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-stopped.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape-stopped.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-landscape.png](171218-touch-controls-2026-11-28-web-webkit-iphone-landscape.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-riding.png](171218-touch-controls-2026-11-28-web-webkit-iphone-riding.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone-stopped.png](171218-touch-controls-2026-11-28-web-webkit-iphone-stopped.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-iphone.png](171218-touch-controls-2026-11-28-web-webkit-iphone.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-layout-android-360x640.png](171218-touch-controls-2026-11-28-web-webkit-layout-android-360x640.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-layout-android-640x360.png](171218-touch-controls-2026-11-28-web-webkit-layout-android-640x360.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-layout-iphone-390x844.png](171218-touch-controls-2026-11-28-web-webkit-layout-iphone-390x844.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-layout-iphone-844x390.png](171218-touch-controls-2026-11-28-web-webkit-layout-iphone-844x390.png) |
| 17:12:18 | [171218-touch-controls-2026-11-28-web-webkit-mac.png](171218-touch-controls-2026-11-28-web-webkit-mac.png) |
| 17:15:21 | [171521-touch-controls-2026-11-28-web-menu.jpg](171521-touch-controls-2026-11-28-web-menu.jpg) |
| 17:15:21 | [171521-touch-controls-2026-11-28-web-touch-hints.jpg](171521-touch-controls-2026-11-28-web-touch-hints.jpg) |
| 17:15:21 | [171521-touch-controls-2026-11-28-web-touch-hold.jpg](171521-touch-controls-2026-11-28-web-touch-hold.jpg) |
| 17:15:22 | [171522-voice-hud-desktop-no-voice.jpg](171522-voice-hud-desktop-no-voice.jpg) |
| 17:16:06 | [171606-voice-hud-desktop-not-in-call.jpg](171606-voice-hud-desktop-not-in-call.jpg) |
| 17:16:51 | [171651-voice-hud-desktop-mic-off.jpg](171651-voice-hud-desktop-mic-off.jpg) |
| 17:17:35 | [171735-voice-hud-desktop-speaking.jpg](171735-voice-hud-desktop-speaking.jpg) |
| 17:18:21 | [171821-voice-hud-desktop-others.jpg](171821-voice-hud-desktop-others.jpg) |
| 17:19:03 | [171903-voice-hud-desktop-hear-nobody.jpg](171903-voice-hud-desktop-hear-nobody.jpg) |
| 17:19:46 | [171946-voice-hud-desktop-failed.jpg](171946-voice-hud-desktop-failed.jpg) |
| 17:20:31 | [172031-voice-hud-desktop-reconnecting.jpg](172031-voice-hud-desktop-reconnecting.jpg) |
| 17:21:16 | [172116-voice-hud-desktop-lines-several.jpg](172116-voice-hud-desktop-lines-several.jpg) |
| 17:22:03 | [172203-voice-hud-desktop-compact-icons.jpg](172203-voice-hud-desktop-compact-icons.jpg) |
| 17:25:25 | [172525-scenes-fix-after2-andorra-tunnel-arcalis-exit.jpg](172525-scenes-fix-after2-andorra-tunnel-arcalis-exit.jpg) |
| 17:25:57 | [172557-scenes-fix-after2-andorra-tunnel-arcalis-video.jpg](172557-scenes-fix-after2-andorra-tunnel-arcalis-video.jpg) |
| 17:27:00 | [172700-scenes-fix-after2-andorra-tunnel-arcalis-video.mp4](172700-scenes-fix-after2-andorra-tunnel-arcalis-video.mp4) |
| 17:27:17 | [172717-scenes-fix-after2-andorra-tunnel-outside-cg3-gallery-right.jpg](172717-scenes-fix-after2-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 17:27:33 | [172733-scenes-fix-after2-andorra-tunnel-outside-cg3-gallery-left.jpg](172733-scenes-fix-after2-andorra-tunnel-outside-cg3-gallery-left.jpg) |
| 17:27:49 | [172749-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-right.jpg](172749-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-right.jpg) |
| 17:28:04 | [172804-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-left.jpg](172804-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-left.jpg) |
| 17:28:20 | [172820-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-right.jpg](172820-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-right.jpg) |
| 17:28:37 | [172837-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-left.jpg](172837-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-left.jpg) |
| 17:28:53 | [172853-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-left-night.jpg](172853-scenes-fix-after2-andorra-tunnel-outside-prat-del-ruiders-left-night.jpg) |
| 17:29:10 | [172910-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-left-night.jpg](172910-scenes-fix-after2-andorra-tunnel-outside-radio-andorra-left-night.jpg) |
| 17:29:51 | [172951-scenes-fix-compare-v2-cg3-gallery-left.jpg](172951-scenes-fix-compare-v2-cg3-gallery-left.jpg) |
| 17:29:51 | [172951-scenes-fix-compare-v2-cg3-gallery-right.jpg](172951-scenes-fix-compare-v2-cg3-gallery-right.jpg) |
| 17:29:51 | [172951-scenes-fix-compare-v2-radio-andorra-left.jpg](172951-scenes-fix-compare-v2-radio-andorra-left.jpg) |
| 17:29:52 | [172952-scenes-fix-compare-arcalis-portal-frames-v2.jpg](172952-scenes-fix-compare-arcalis-portal-frames-v2.jpg) |
| 17:34:19 | [173419-web-web-webkit-iphone-hints.png](173419-web-web-webkit-iphone-hints.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-hold.png](173419-web-web-webkit-iphone-hold.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-landscape-hints.png](173419-web-web-webkit-iphone-landscape-hints.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-landscape-hold.png](173419-web-web-webkit-iphone-landscape-hold.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-landscape-riding.png](173419-web-web-webkit-iphone-landscape-riding.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-landscape-stopped.png](173419-web-web-webkit-iphone-landscape-stopped.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-landscape.png](173419-web-web-webkit-iphone-landscape.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-riding.png](173419-web-web-webkit-iphone-riding.png) |
| 17:34:19 | [173419-web-web-webkit-iphone-stopped.png](173419-web-web-webkit-iphone-stopped.png) |
| 17:34:19 | [173419-web-web-webkit-iphone.png](173419-web-web-webkit-iphone.png) |
| 17:34:19 | [173419-web-web-webkit-layout-android-360x640.png](173419-web-web-webkit-layout-android-360x640.png) |
| 17:34:19 | [173419-web-web-webkit-layout-android-640x360.png](173419-web-web-webkit-layout-android-640x360.png) |
| 17:34:19 | [173419-web-web-webkit-layout-iphone-390x844.png](173419-web-web-webkit-layout-iphone-390x844.png) |
| 17:34:19 | [173419-web-web-webkit-layout-iphone-844x390.png](173419-web-web-webkit-layout-iphone-844x390.png) |
| 17:34:19 | [173419-web-web-webkit-mac.png](173419-web-web-webkit-mac.png) |
| 17:34:19 | [173419-web-web-webkit-world-liechtenstein.png](173419-web-web-webkit-world-liechtenstein.png) |
| 17:38:19 | [173819-29f371be-shot-wayland-face-c-front.jpg](173819-29f371be-shot-wayland-face-c-front.jpg) |
| 17:38:30 | [173830-29f371be-shot-wayland-face-c-threeq.jpg](173830-29f371be-shot-wayland-face-c-threeq.jpg) |
| 17:38:41 | [173841-29f371be-shot-wayland-face-c-side.jpg](173841-29f371be-shot-wayland-face-c-side.jpg) |
| 17:38:52 | [173852-29f371be-shot-wayland-face-h-front.jpg](173852-29f371be-shot-wayland-face-h-front.jpg) |
| 17:39:03 | [173903-29f371be-shot-wayland-face-h-threeq.jpg](173903-29f371be-shot-wayland-face-h-threeq.jpg) |
| 17:39:14 | [173914-29f371be-shot-wayland-face-h-side.jpg](173914-29f371be-shot-wayland-face-h-side.jpg) |
| 17:39:25 | [173925-29f371be-shot-wayland-face-i-front.jpg](173925-29f371be-shot-wayland-face-i-front.jpg) |
| 17:39:35 | [173935-29f371be-shot-wayland-face-i-threeq.jpg](173935-29f371be-shot-wayland-face-i-threeq.jpg) |
| 17:39:46 | [173946-29f371be-shot-wayland-face-i-side.jpg](173946-29f371be-shot-wayland-face-i-side.jpg) |
| 17:49:22 | [174922-web-web-webkit-iphone-hints.png](174922-web-web-webkit-iphone-hints.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-hold.png](174922-web-web-webkit-iphone-hold.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-landscape-hints.png](174922-web-web-webkit-iphone-landscape-hints.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-landscape-hold.png](174922-web-web-webkit-iphone-landscape-hold.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-landscape-riding.png](174922-web-web-webkit-iphone-landscape-riding.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-landscape-stopped.png](174922-web-web-webkit-iphone-landscape-stopped.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-landscape.png](174922-web-web-webkit-iphone-landscape.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-riding.png](174922-web-web-webkit-iphone-riding.png) |
| 17:49:22 | [174922-web-web-webkit-iphone-stopped.png](174922-web-web-webkit-iphone-stopped.png) |
| 17:49:22 | [174922-web-web-webkit-iphone.png](174922-web-web-webkit-iphone.png) |
| 17:49:22 | [174922-web-web-webkit-layout-android-360x640.png](174922-web-web-webkit-layout-android-360x640.png) |
| 17:49:22 | [174922-web-web-webkit-layout-android-640x360.png](174922-web-web-webkit-layout-android-640x360.png) |
| 17:49:22 | [174922-web-web-webkit-layout-iphone-390x844.png](174922-web-web-webkit-layout-iphone-390x844.png) |
| 17:49:22 | [174922-web-web-webkit-layout-iphone-844x390.png](174922-web-web-webkit-layout-iphone-844x390.png) |
| 17:49:22 | [174922-web-web-webkit-mac.png](174922-web-web-webkit-mac.png) |
| 17:49:22 | [174922-web-web-webkit-world-liechtenstein.png](174922-web-web-webkit-world-liechtenstein.png) |
| 17:54:23 | [175423-29f371be-shot-ocw.jpg](175423-29f371be-shot-ocw.jpg) |
| 17:54:34 | [175434-29f371be-shot-wayland-ocw-wayland.jpg](175434-29f371be-shot-wayland-ocw-wayland.jpg) |
| 17:55:09 | [175509-scenes-fix-after3-andorra-tunnel-arcalis-entry.jpg](175509-scenes-fix-after3-andorra-tunnel-arcalis-entry.jpg) |
| 17:55:24 | [175524-scenes-fix-after3-andorra-tunnel-arcalis-exit.jpg](175524-scenes-fix-after3-andorra-tunnel-arcalis-exit.jpg) |
| 17:55:57 | [175557-scenes-fix-after3-andorra-tunnel-arcalis-video.jpg](175557-scenes-fix-after3-andorra-tunnel-arcalis-video.jpg) |
| 17:57:02 | [175702-scenes-fix-after3-andorra-tunnel-arcalis-video.mp4](175702-scenes-fix-after3-andorra-tunnel-arcalis-video.mp4) |
| 17:57:19 | [175719-scenes-fix-after3-andorra-tunnel-outside-cg3-gallery-right.jpg](175719-scenes-fix-after3-andorra-tunnel-outside-cg3-gallery-right.jpg) |
| 17:57:35 | [175735-scenes-fix-after3-andorra-tunnel-outside-cg3-tunnel-left.jpg](175735-scenes-fix-after3-andorra-tunnel-outside-cg3-tunnel-left.jpg) |
| 17:57:59 | [175759-scenes-fix-compare-arcalis-portal-frames-v3.jpg](175759-scenes-fix-compare-arcalis-portal-frames-v3.jpg) |
| 17:58:05 | [175805-scenes-fix-after3-andorra-tunnel-arcalis-video-1280.mp4](175805-scenes-fix-after3-andorra-tunnel-arcalis-video-1280.mp4) |
| 18:21:22 | [182122-scenes-fix-after4-andorra-tunnel-arcalis-entry.jpg](182122-scenes-fix-after4-andorra-tunnel-arcalis-entry.jpg) |
| 18:21:37 | [182137-scenes-fix-after4-andorra-tunnel-arcalis-exit.jpg](182137-scenes-fix-after4-andorra-tunnel-arcalis-exit.jpg) |
| 18:22:03 | [182203-scenes-fix-after4-andorra-tunnel-arcalis-video.jpg](182203-scenes-fix-after4-andorra-tunnel-arcalis-video.jpg) |
| 18:23:03 | [182303-scenes-fix-after4-andorra-tunnel-arcalis-video.mp4](182303-scenes-fix-after4-andorra-tunnel-arcalis-video.mp4) |
| 18:23:19 | [182319-scenes-fix-compare-arcalis-portal-frames-v4.jpg](182319-scenes-fix-compare-arcalis-portal-frames-v4.jpg) |
| 18:23:26 | [182326-scenes-fix-after4-andorra-tunnel-arcalis-video-1280.mp4](182326-scenes-fix-after4-andorra-tunnel-arcalis-video-1280.mp4) |
| 18:23:26 | [182326-scenes-fix-compare-v4-andorra-tunnel-arcalis-exit.jpg](182326-scenes-fix-compare-v4-andorra-tunnel-arcalis-exit.jpg) |
| 18:24:03 | [182403-1c74b9bf-shot-wayland-face-c-threeq.jpg](182403-1c74b9bf-shot-wayland-face-c-threeq.jpg) |
| 18:24:15 | [182415-1c74b9bf-shot-wayland-face-c-side.jpg](182415-1c74b9bf-shot-wayland-face-c-side.jpg) |
| 18:24:26 | [182426-1c74b9bf-shot-wayland-face-h-threeq.jpg](182426-1c74b9bf-shot-wayland-face-h-threeq.jpg) |
| 18:24:36 | [182436-1c74b9bf-shot-wayland-face-h-side.jpg](182436-1c74b9bf-shot-wayland-face-h-side.jpg) |
| 18:24:47 | [182447-1c74b9bf-shot-wayland-face-i-threeq.jpg](182447-1c74b9bf-shot-wayland-face-i-threeq.jpg) |
| 18:24:58 | [182458-1c74b9bf-shot-wayland-face-i-side.jpg](182458-1c74b9bf-shot-wayland-face-i-side.jpg) |
| 18:25:03 | [182503-hair-2026-11-29-preview-before-short-bare-front.jpg](182503-hair-2026-11-29-preview-before-short-bare-front.jpg) |
| 18:25:03 | [182503-hair-2026-11-29-preview-before-short-helmet-back.jpg](182503-hair-2026-11-29-preview-before-short-helmet-back.jpg) |
| 18:25:03 | [182503-hair-2026-11-29-preview-before-short-helmet-front.jpg](182503-hair-2026-11-29-preview-before-short-helmet-front.jpg) |
| 18:25:03 | [182503-hair-2026-11-29-preview-before-short-helmet-side.jpg](182503-hair-2026-11-29-preview-before-short-helmet-side.jpg) |
| 18:25:03 | [182503-hair-2026-11-29-preview-before-short-helmet-threeq.jpg](182503-hair-2026-11-29-preview-before-short-helmet-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-bare-back.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-bare-back.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-bare-front.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-bare-front.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-bare-side.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-bare-side.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-bare-threeq.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-bare-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmet-back.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmet-back.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmet-front.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmet-front.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmet-side.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmet-side.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmet-threeq.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmet-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmets-aero-road.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmets-aero-road.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmets-light.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmets-light.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmets-road.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmets-road.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-buzz-cut-helmets-tt.jpg](182504-hair-2026-11-29-preview-before-buzz-cut-helmets-tt.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-bare-back.jpg](182504-hair-2026-11-29-preview-before-long-bare-back.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-bare-front.jpg](182504-hair-2026-11-29-preview-before-long-bare-front.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-bare-side.jpg](182504-hair-2026-11-29-preview-before-long-bare-side.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-bare-threeq.jpg](182504-hair-2026-11-29-preview-before-long-bare-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-helmet-back.jpg](182504-hair-2026-11-29-preview-before-long-helmet-back.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-helmet-front.jpg](182504-hair-2026-11-29-preview-before-long-helmet-front.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-helmet-side.jpg](182504-hair-2026-11-29-preview-before-long-helmet-side.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-helmet-threeq.jpg](182504-hair-2026-11-29-preview-before-long-helmet-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-long-helmets-road.jpg](182504-hair-2026-11-29-preview-before-long-helmets-road.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-bare-back.jpg](182504-hair-2026-11-29-preview-before-short-bare-back.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-bare-side.jpg](182504-hair-2026-11-29-preview-before-short-bare-side.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-bare-threeq.jpg](182504-hair-2026-11-29-preview-before-short-bare-threeq.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-helmets-aero-road.jpg](182504-hair-2026-11-29-preview-before-short-helmets-aero-road.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-helmets-light.jpg](182504-hair-2026-11-29-preview-before-short-helmets-light.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-helmets-road.jpg](182504-hair-2026-11-29-preview-before-short-helmets-road.jpg) |
| 18:25:04 | [182504-hair-2026-11-29-preview-before-short-helmets-tt.jpg](182504-hair-2026-11-29-preview-before-short-helmets-tt.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bald-helmet-front.jpg](182505-hair-2026-11-29-preview-before-bald-helmet-front.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bald-helmet-side.jpg](182505-hair-2026-11-29-preview-before-bald-helmet-side.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bald-helmet-threeq.jpg](182505-hair-2026-11-29-preview-before-bald-helmet-threeq.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-bare-back.jpg](182505-hair-2026-11-29-preview-before-bun-bare-back.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-bare-front.jpg](182505-hair-2026-11-29-preview-before-bun-bare-front.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-bare-side.jpg](182505-hair-2026-11-29-preview-before-bun-bare-side.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-bare-threeq.jpg](182505-hair-2026-11-29-preview-before-bun-bare-threeq.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmet-back.jpg](182505-hair-2026-11-29-preview-before-bun-helmet-back.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmet-front.jpg](182505-hair-2026-11-29-preview-before-bun-helmet-front.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmet-side.jpg](182505-hair-2026-11-29-preview-before-bun-helmet-side.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmet-threeq.jpg](182505-hair-2026-11-29-preview-before-bun-helmet-threeq.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmets-aero-road.jpg](182505-hair-2026-11-29-preview-before-bun-helmets-aero-road.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmets-light.jpg](182505-hair-2026-11-29-preview-before-bun-helmets-light.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmets-road.jpg](182505-hair-2026-11-29-preview-before-bun-helmets-road.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-bun-helmets-tt.jpg](182505-hair-2026-11-29-preview-before-bun-helmets-tt.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-long-helmets-aero-road.jpg](182505-hair-2026-11-29-preview-before-long-helmets-aero-road.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-long-helmets-light.jpg](182505-hair-2026-11-29-preview-before-long-helmets-light.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-long-helmets-tt.jpg](182505-hair-2026-11-29-preview-before-long-helmets-tt.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-bare-back.jpg](182505-hair-2026-11-29-preview-before-ponytail-bare-back.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-bare-front.jpg](182505-hair-2026-11-29-preview-before-ponytail-bare-front.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-bare-side.jpg](182505-hair-2026-11-29-preview-before-ponytail-bare-side.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-bare-threeq.jpg](182505-hair-2026-11-29-preview-before-ponytail-bare-threeq.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmet-back.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmet-back.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmet-front.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmet-front.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmet-side.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmet-side.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmet-threeq.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmet-threeq.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmets-aero-road.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmets-aero-road.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmets-light.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmets-light.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmets-road.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmets-road.jpg) |
| 18:25:05 | [182505-hair-2026-11-29-preview-before-ponytail-helmets-tt.jpg](182505-hair-2026-11-29-preview-before-ponytail-helmets-tt.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-bare-back.jpg](182506-hair-2026-11-29-preview-before-bald-bare-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-bare-front.jpg](182506-hair-2026-11-29-preview-before-bald-bare-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-bare-side.jpg](182506-hair-2026-11-29-preview-before-bald-bare-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-bare-threeq.jpg](182506-hair-2026-11-29-preview-before-bald-bare-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-helmet-back.jpg](182506-hair-2026-11-29-preview-before-bald-helmet-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-helmets-aero-road.jpg](182506-hair-2026-11-29-preview-before-bald-helmets-aero-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-helmets-light.jpg](182506-hair-2026-11-29-preview-before-bald-helmets-light.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-helmets-road.jpg](182506-hair-2026-11-29-preview-before-bald-helmets-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-bald-helmets-tt.jpg](182506-hair-2026-11-29-preview-before-bald-helmets-tt.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-bare-back.jpg](182506-hair-2026-11-29-preview-before-crew-cut-bare-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-bare-front.jpg](182506-hair-2026-11-29-preview-before-crew-cut-bare-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-bare-side.jpg](182506-hair-2026-11-29-preview-before-crew-cut-bare-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-bare-threeq.jpg](182506-hair-2026-11-29-preview-before-crew-cut-bare-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmet-back.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmet-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmet-front.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmet-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmet-side.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmet-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmet-threeq.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmet-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmets-aero-road.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmets-aero-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmets-light.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmets-light.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmets-road.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmets-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-crew-cut-helmets-tt.jpg](182506-hair-2026-11-29-preview-before-crew-cut-helmets-tt.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-bare-back.jpg](182506-hair-2026-11-29-preview-before-shaved-bare-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-bare-front.jpg](182506-hair-2026-11-29-preview-before-shaved-bare-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-bare-side.jpg](182506-hair-2026-11-29-preview-before-shaved-bare-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-bare-threeq.jpg](182506-hair-2026-11-29-preview-before-shaved-bare-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmet-back.jpg](182506-hair-2026-11-29-preview-before-shaved-helmet-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmet-front.jpg](182506-hair-2026-11-29-preview-before-shaved-helmet-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmet-side.jpg](182506-hair-2026-11-29-preview-before-shaved-helmet-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmet-threeq.jpg](182506-hair-2026-11-29-preview-before-shaved-helmet-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmets-aero-road.jpg](182506-hair-2026-11-29-preview-before-shaved-helmets-aero-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmets-light.jpg](182506-hair-2026-11-29-preview-before-shaved-helmets-light.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmets-road.jpg](182506-hair-2026-11-29-preview-before-shaved-helmets-road.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-shaved-helmets-tt.jpg](182506-hair-2026-11-29-preview-before-shaved-helmets-tt.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-bare-back.jpg](182506-hair-2026-11-29-preview-before-short-textured-bare-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-bare-front.jpg](182506-hair-2026-11-29-preview-before-short-textured-bare-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-bare-side.jpg](182506-hair-2026-11-29-preview-before-short-textured-bare-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-bare-threeq.jpg](182506-hair-2026-11-29-preview-before-short-textured-bare-threeq.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-helmet-back.jpg](182506-hair-2026-11-29-preview-before-short-textured-helmet-back.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-helmet-front.jpg](182506-hair-2026-11-29-preview-before-short-textured-helmet-front.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-helmet-side.jpg](182506-hair-2026-11-29-preview-before-short-textured-helmet-side.jpg) |
| 18:25:06 | [182506-hair-2026-11-29-preview-before-short-textured-helmet-threeq.jpg](182506-hair-2026-11-29-preview-before-short-textured-helmet-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-afro-helmet-front.jpg](182507-hair-2026-11-29-preview-before-afro-helmet-front.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-afro-helmet-side.jpg](182507-hair-2026-11-29-preview-before-afro-helmet-side.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-afro-helmet-threeq.jpg](182507-hair-2026-11-29-preview-before-afro-helmet-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-bare-back.jpg](182507-hair-2026-11-29-preview-before-short-curly-bare-back.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-bare-front.jpg](182507-hair-2026-11-29-preview-before-short-curly-bare-front.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-bare-side.jpg](182507-hair-2026-11-29-preview-before-short-curly-bare-side.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-bare-threeq.jpg](182507-hair-2026-11-29-preview-before-short-curly-bare-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmet-back.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmet-back.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmet-front.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmet-front.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmet-side.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmet-side.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmet-threeq.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmet-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmets-aero-road.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmets-aero-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmets-light.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmets-light.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmets-road.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmets-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-curly-helmets-tt.jpg](182507-hair-2026-11-29-preview-before-short-curly-helmets-tt.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-textured-helmets-aero-road.jpg](182507-hair-2026-11-29-preview-before-short-textured-helmets-aero-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-textured-helmets-light.jpg](182507-hair-2026-11-29-preview-before-short-textured-helmets-light.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-textured-helmets-road.jpg](182507-hair-2026-11-29-preview-before-short-textured-helmets-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-short-textured-helmets-tt.jpg](182507-hair-2026-11-29-preview-before-short-textured-helmets-tt.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-bare-back.jpg](182507-hair-2026-11-29-preview-before-side-part-bare-back.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-bare-front.jpg](182507-hair-2026-11-29-preview-before-side-part-bare-front.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-bare-side.jpg](182507-hair-2026-11-29-preview-before-side-part-bare-side.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-bare-threeq.jpg](182507-hair-2026-11-29-preview-before-side-part-bare-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmet-back.jpg](182507-hair-2026-11-29-preview-before-side-part-helmet-back.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmet-front.jpg](182507-hair-2026-11-29-preview-before-side-part-helmet-front.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmet-side.jpg](182507-hair-2026-11-29-preview-before-side-part-helmet-side.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmet-threeq.jpg](182507-hair-2026-11-29-preview-before-side-part-helmet-threeq.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmets-aero-road.jpg](182507-hair-2026-11-29-preview-before-side-part-helmets-aero-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmets-light.jpg](182507-hair-2026-11-29-preview-before-side-part-helmets-light.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmets-road.jpg](182507-hair-2026-11-29-preview-before-side-part-helmets-road.jpg) |
| 18:25:07 | [182507-hair-2026-11-29-preview-before-side-part-helmets-tt.jpg](182507-hair-2026-11-29-preview-before-side-part-helmets-tt.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-bare-back.jpg](182508-hair-2026-11-29-preview-before-afro-bare-back.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-bare-front.jpg](182508-hair-2026-11-29-preview-before-afro-bare-front.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-bare-side.jpg](182508-hair-2026-11-29-preview-before-afro-bare-side.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-bare-threeq.jpg](182508-hair-2026-11-29-preview-before-afro-bare-threeq.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-helmet-back.jpg](182508-hair-2026-11-29-preview-before-afro-helmet-back.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-helmets-aero-road.jpg](182508-hair-2026-11-29-preview-before-afro-helmets-aero-road.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-helmets-light.jpg](182508-hair-2026-11-29-preview-before-afro-helmets-light.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-helmets-road.jpg](182508-hair-2026-11-29-preview-before-afro-helmets-road.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-afro-helmets-tt.jpg](182508-hair-2026-11-29-preview-before-afro-helmets-tt.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-mid-length-bare-front.jpg](182508-hair-2026-11-29-preview-before-mid-length-bare-front.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-mid-length-helmet-back.jpg](182508-hair-2026-11-29-preview-before-mid-length-helmet-back.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-mid-length-helmet-front.jpg](182508-hair-2026-11-29-preview-before-mid-length-helmet-front.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-mid-length-helmet-side.jpg](182508-hair-2026-11-29-preview-before-mid-length-helmet-side.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-mid-length-helmet-threeq.jpg](182508-hair-2026-11-29-preview-before-mid-length-helmet-threeq.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-bare-back.jpg](182508-hair-2026-11-29-preview-before-pixie-bare-back.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-bare-front.jpg](182508-hair-2026-11-29-preview-before-pixie-bare-front.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-bare-side.jpg](182508-hair-2026-11-29-preview-before-pixie-bare-side.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-bare-threeq.jpg](182508-hair-2026-11-29-preview-before-pixie-bare-threeq.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmet-back.jpg](182508-hair-2026-11-29-preview-before-pixie-helmet-back.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmet-front.jpg](182508-hair-2026-11-29-preview-before-pixie-helmet-front.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmet-side.jpg](182508-hair-2026-11-29-preview-before-pixie-helmet-side.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmet-threeq.jpg](182508-hair-2026-11-29-preview-before-pixie-helmet-threeq.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmets-aero-road.jpg](182508-hair-2026-11-29-preview-before-pixie-helmets-aero-road.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmets-light.jpg](182508-hair-2026-11-29-preview-before-pixie-helmets-light.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmets-road.jpg](182508-hair-2026-11-29-preview-before-pixie-helmets-road.jpg) |
| 18:25:08 | [182508-hair-2026-11-29-preview-before-pixie-helmets-tt.jpg](182508-hair-2026-11-29-preview-before-pixie-helmets-tt.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-bare-back.jpg](182509-hair-2026-11-29-preview-before-long-curly-bare-back.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-bare-front.jpg](182509-hair-2026-11-29-preview-before-long-curly-bare-front.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-bare-side.jpg](182509-hair-2026-11-29-preview-before-long-curly-bare-side.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-bare-threeq.jpg](182509-hair-2026-11-29-preview-before-long-curly-bare-threeq.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmet-back.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmet-back.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmet-front.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmet-front.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmet-side.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmet-side.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmet-threeq.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmet-threeq.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmets-aero-road.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmets-aero-road.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmets-light.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmets-light.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmets-road.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmets-road.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-long-curly-helmets-tt.jpg](182509-hair-2026-11-29-preview-before-long-curly-helmets-tt.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-low-ponytail-helmet-back.jpg](182509-hair-2026-11-29-preview-before-low-ponytail-helmet-back.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-low-ponytail-helmet-front.jpg](182509-hair-2026-11-29-preview-before-low-ponytail-helmet-front.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-low-ponytail-helmet-side.jpg](182509-hair-2026-11-29-preview-before-low-ponytail-helmet-side.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-low-ponytail-helmet-threeq.jpg](182509-hair-2026-11-29-preview-before-low-ponytail-helmet-threeq.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-bare-back.jpg](182509-hair-2026-11-29-preview-before-mid-length-bare-back.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-bare-side.jpg](182509-hair-2026-11-29-preview-before-mid-length-bare-side.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-bare-threeq.jpg](182509-hair-2026-11-29-preview-before-mid-length-bare-threeq.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-helmets-aero-road.jpg](182509-hair-2026-11-29-preview-before-mid-length-helmets-aero-road.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-helmets-light.jpg](182509-hair-2026-11-29-preview-before-mid-length-helmets-light.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-helmets-road.jpg](182509-hair-2026-11-29-preview-before-mid-length-helmets-road.jpg) |
| 18:25:09 | [182509-hair-2026-11-29-preview-before-mid-length-helmets-tt.jpg](182509-hair-2026-11-29-preview-before-mid-length-helmets-tt.jpg) |
| 18:25:10 | [182510-1c74b9bf-shot-wayland-face-v3-helmet-road.jpg](182510-1c74b9bf-shot-wayland-face-v3-helmet-road.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-bare-back.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-bare-back.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-bare-front.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-bare-front.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-bare-side.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-bare-side.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-bare-threeq.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-bare-threeq.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-helmets-aero-road.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-helmets-aero-road.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-helmets-light.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-helmets-light.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-helmets-road.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-helmets-road.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-low-ponytail-helmets-tt.jpg](182510-hair-2026-11-29-preview-before-low-ponytail-helmets-tt.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-bare-back.jpg](182510-hair-2026-11-29-preview-before-single-braid-bare-back.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-bare-front.jpg](182510-hair-2026-11-29-preview-before-single-braid-bare-front.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-bare-side.jpg](182510-hair-2026-11-29-preview-before-single-braid-bare-side.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-bare-threeq.jpg](182510-hair-2026-11-29-preview-before-single-braid-bare-threeq.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmet-back.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmet-back.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmet-front.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmet-front.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmet-side.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmet-side.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmet-threeq.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmet-threeq.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmets-aero-road.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmets-aero-road.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmets-light.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmets-light.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmets-road.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmets-road.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-single-braid-helmets-tt.jpg](182510-hair-2026-11-29-preview-before-single-braid-helmets-tt.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-bare-back.jpg](182510-hair-2026-11-29-preview-before-two-braids-bare-back.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-bare-front.jpg](182510-hair-2026-11-29-preview-before-two-braids-bare-front.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-bare-side.jpg](182510-hair-2026-11-29-preview-before-two-braids-bare-side.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-bare-threeq.jpg](182510-hair-2026-11-29-preview-before-two-braids-bare-threeq.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmet-back.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmet-back.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmet-front.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmet-front.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmet-side.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmet-side.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmet-threeq.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmet-threeq.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmets-light.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmets-light.jpg) |
| 18:25:10 | [182510-hair-2026-11-29-preview-before-two-braids-helmets-road.jpg](182510-hair-2026-11-29-preview-before-two-braids-helmets-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-cornrows-helmet-front.jpg](182511-hair-2026-11-29-preview-before-cornrows-helmet-front.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-cornrows-helmet-side.jpg](182511-hair-2026-11-29-preview-before-cornrows-helmet-side.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-cornrows-helmet-threeq.jpg](182511-hair-2026-11-29-preview-before-cornrows-helmet-threeq.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-bare-back.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-bare-back.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-bare-front.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-bare-front.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-bare-side.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-bare-side.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-bare-threeq.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-bare-threeq.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-back.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-back.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-front.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-front.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-side.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-side.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-threeq.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmet-threeq.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-aero-road.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-aero-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-light.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-light.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-road.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-tt.jpg](182511-hair-2026-11-29-preview-before-locs-tied-back-helmets-tt.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-bare-back.jpg](182511-hair-2026-11-29-preview-before-low-bun-bare-back.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-bare-front.jpg](182511-hair-2026-11-29-preview-before-low-bun-bare-front.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-bare-side.jpg](182511-hair-2026-11-29-preview-before-low-bun-bare-side.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-bare-threeq.jpg](182511-hair-2026-11-29-preview-before-low-bun-bare-threeq.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmet-back.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmet-back.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmet-front.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmet-front.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmet-side.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmet-side.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmet-threeq.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmet-threeq.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmets-aero-road.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmets-aero-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmets-light.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmets-light.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmets-road.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmets-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-low-bun-helmets-tt.jpg](182511-hair-2026-11-29-preview-before-low-bun-helmets-tt.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-two-braids-helmets-aero-road.jpg](182511-hair-2026-11-29-preview-before-two-braids-helmets-aero-road.jpg) |
| 18:25:11 | [182511-hair-2026-11-29-preview-before-two-braids-helmets-tt.jpg](182511-hair-2026-11-29-preview-before-two-braids-helmets-tt.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-bare-back.jpg](182512-hair-2026-11-29-preview-before-cornrows-bare-back.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-bare-front.jpg](182512-hair-2026-11-29-preview-before-cornrows-bare-front.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-bare-side.jpg](182512-hair-2026-11-29-preview-before-cornrows-bare-side.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-bare-threeq.jpg](182512-hair-2026-11-29-preview-before-cornrows-bare-threeq.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-helmet-back.jpg](182512-hair-2026-11-29-preview-before-cornrows-helmet-back.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-helmets-aero-road.jpg](182512-hair-2026-11-29-preview-before-cornrows-helmets-aero-road.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-helmets-light.jpg](182512-hair-2026-11-29-preview-before-cornrows-helmets-light.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-helmets-road.jpg](182512-hair-2026-11-29-preview-before-cornrows-helmets-road.jpg) |
| 18:25:12 | [182512-hair-2026-11-29-preview-before-cornrows-helmets-tt.jpg](182512-hair-2026-11-29-preview-before-cornrows-helmets-tt.jpg) |
| 18:25:21 | [182521-1c74b9bf-shot-wayland-face-v3-helmet-light.jpg](182521-1c74b9bf-shot-wayland-face-v3-helmet-light.jpg) |
| 18:25:32 | [182532-1c74b9bf-shot-wayland-face-v3-helmet-aero.jpg](182532-1c74b9bf-shot-wayland-face-v3-helmet-aero.jpg) |
| 18:25:43 | [182543-1c74b9bf-shot-wayland-face-v3-helmet-tt.jpg](182543-1c74b9bf-shot-wayland-face-v3-helmet-tt.jpg) |
| 18:26:38 | [182638-2c656420-shot-wayland-face-c-threeq.jpg](182638-2c656420-shot-wayland-face-c-threeq.jpg) |
| 18:26:49 | [182649-2c656420-shot-wayland-face-c-side.jpg](182649-2c656420-shot-wayland-face-c-side.jpg) |
| 18:27:00 | [182700-2c656420-shot-wayland-face-h-threeq.jpg](182700-2c656420-shot-wayland-face-h-threeq.jpg) |
| 18:27:11 | [182711-2c656420-shot-wayland-face-h-side.jpg](182711-2c656420-shot-wayland-face-h-side.jpg) |
| 18:27:22 | [182722-2c656420-shot-wayland-face-i-threeq.jpg](182722-2c656420-shot-wayland-face-i-threeq.jpg) |
| 18:27:33 | [182733-2c656420-shot-wayland-face-i-side.jpg](182733-2c656420-shot-wayland-face-i-side.jpg) |
| 18:27:44 | [182744-2c656420-shot-wayland-face-v3-helmet-road.jpg](182744-2c656420-shot-wayland-face-v3-helmet-road.jpg) |
| 18:27:55 | [182755-2c656420-shot-wayland-face-v3-helmet-light.jpg](182755-2c656420-shot-wayland-face-v3-helmet-light.jpg) |
| 18:28:07 | [182807-2c656420-shot-wayland-face-v3-helmet-aero.jpg](182807-2c656420-shot-wayland-face-v3-helmet-aero.jpg) |
| 18:28:18 | [182818-2c656420-shot-wayland-face-v3-helmet-tt.jpg](182818-2c656420-shot-wayland-face-v3-helmet-tt.jpg) |
| 18:30:15 | [183015-2c656420-shot-ocw.jpg](183015-2c656420-shot-ocw.jpg) |
| 18:30:25 | [183025-2c656420-shot-wayland-ocw-wayland.jpg](183025-2c656420-shot-wayland-ocw-wayland.jpg) |
| 18:38:14 | [183814-10d9f9f4-shot-ocw.jpg](183814-10d9f9f4-shot-ocw.jpg) |
| 18:38:24 | [183824-10d9f9f4-shot-wayland-ocw-wayland.jpg](183824-10d9f9f4-shot-wayland-ocw-wayland.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-bare-back.jpg](184057-hair-2026-11-29-v1-buzz-cut-bare-back.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-bare-front.jpg](184057-hair-2026-11-29-v1-buzz-cut-bare-front.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-bare-side.jpg](184057-hair-2026-11-29-v1-buzz-cut-bare-side.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-bare-threeq.jpg](184057-hair-2026-11-29-v1-buzz-cut-bare-threeq.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-helmet-back.jpg](184057-hair-2026-11-29-v1-buzz-cut-helmet-back.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-helmet-front.jpg](184057-hair-2026-11-29-v1-buzz-cut-helmet-front.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-helmet-side.jpg](184057-hair-2026-11-29-v1-buzz-cut-helmet-side.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-helmet-threeq.jpg](184057-hair-2026-11-29-v1-buzz-cut-helmet-threeq.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-buzz-cut-helmets-road.jpg](184057-hair-2026-11-29-v1-buzz-cut-helmets-road.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-bare-back.jpg](184057-hair-2026-11-29-v1-short-bare-back.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-bare-front.jpg](184057-hair-2026-11-29-v1-short-bare-front.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-bare-side.jpg](184057-hair-2026-11-29-v1-short-bare-side.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-bare-threeq.jpg](184057-hair-2026-11-29-v1-short-bare-threeq.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmet-back.jpg](184057-hair-2026-11-29-v1-short-helmet-back.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmet-front.jpg](184057-hair-2026-11-29-v1-short-helmet-front.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmet-side.jpg](184057-hair-2026-11-29-v1-short-helmet-side.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmet-threeq.jpg](184057-hair-2026-11-29-v1-short-helmet-threeq.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmets-aero-road.jpg](184057-hair-2026-11-29-v1-short-helmets-aero-road.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmets-light.jpg](184057-hair-2026-11-29-v1-short-helmets-light.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmets-road.jpg](184057-hair-2026-11-29-v1-short-helmets-road.jpg) |
| 18:40:57 | [184057-hair-2026-11-29-v1-short-helmets-tt.jpg](184057-hair-2026-11-29-v1-short-helmets-tt.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-buzz-cut-helmets-aero-road.jpg](184058-hair-2026-11-29-v1-buzz-cut-helmets-aero-road.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-buzz-cut-helmets-light.jpg](184058-hair-2026-11-29-v1-buzz-cut-helmets-light.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-buzz-cut-helmets-tt.jpg](184058-hair-2026-11-29-v1-buzz-cut-helmets-tt.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-bare-back.jpg](184058-hair-2026-11-29-v1-long-bare-back.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-bare-front.jpg](184058-hair-2026-11-29-v1-long-bare-front.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-bare-side.jpg](184058-hair-2026-11-29-v1-long-bare-side.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-bare-threeq.jpg](184058-hair-2026-11-29-v1-long-bare-threeq.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmet-back.jpg](184058-hair-2026-11-29-v1-long-helmet-back.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmet-front.jpg](184058-hair-2026-11-29-v1-long-helmet-front.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmet-side.jpg](184058-hair-2026-11-29-v1-long-helmet-side.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmet-threeq.jpg](184058-hair-2026-11-29-v1-long-helmet-threeq.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmets-aero-road.jpg](184058-hair-2026-11-29-v1-long-helmets-aero-road.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmets-light.jpg](184058-hair-2026-11-29-v1-long-helmets-light.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmets-road.jpg](184058-hair-2026-11-29-v1-long-helmets-road.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-long-helmets-tt.jpg](184058-hair-2026-11-29-v1-long-helmets-tt.jpg) |
| 18:40:58 | [184058-hair-2026-11-29-v1-ponytail-helmet-front.jpg](184058-hair-2026-11-29-v1-ponytail-helmet-front.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-bare-back.jpg](184059-hair-2026-11-29-v1-bun-bare-back.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-bare-front.jpg](184059-hair-2026-11-29-v1-bun-bare-front.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-bare-side.jpg](184059-hair-2026-11-29-v1-bun-bare-side.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-bare-threeq.jpg](184059-hair-2026-11-29-v1-bun-bare-threeq.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmet-back.jpg](184059-hair-2026-11-29-v1-bun-helmet-back.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmet-front.jpg](184059-hair-2026-11-29-v1-bun-helmet-front.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmet-side.jpg](184059-hair-2026-11-29-v1-bun-helmet-side.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmet-threeq.jpg](184059-hair-2026-11-29-v1-bun-helmet-threeq.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmets-light.jpg](184059-hair-2026-11-29-v1-bun-helmets-light.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-bun-helmets-road.jpg](184059-hair-2026-11-29-v1-bun-helmets-road.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-bare-back.jpg](184059-hair-2026-11-29-v1-ponytail-bare-back.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-bare-front.jpg](184059-hair-2026-11-29-v1-ponytail-bare-front.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-bare-side.jpg](184059-hair-2026-11-29-v1-ponytail-bare-side.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-bare-threeq.jpg](184059-hair-2026-11-29-v1-ponytail-bare-threeq.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmet-back.jpg](184059-hair-2026-11-29-v1-ponytail-helmet-back.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmet-side.jpg](184059-hair-2026-11-29-v1-ponytail-helmet-side.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmet-threeq.jpg](184059-hair-2026-11-29-v1-ponytail-helmet-threeq.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmets-aero-road.jpg](184059-hair-2026-11-29-v1-ponytail-helmets-aero-road.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmets-light.jpg](184059-hair-2026-11-29-v1-ponytail-helmets-light.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmets-road.jpg](184059-hair-2026-11-29-v1-ponytail-helmets-road.jpg) |
| 18:40:59 | [184059-hair-2026-11-29-v1-ponytail-helmets-tt.jpg](184059-hair-2026-11-29-v1-ponytail-helmets-tt.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-bare-back.jpg](184100-hair-2026-11-29-v1-bald-bare-back.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-bare-front.jpg](184100-hair-2026-11-29-v1-bald-bare-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-bare-side.jpg](184100-hair-2026-11-29-v1-bald-bare-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-bare-threeq.jpg](184100-hair-2026-11-29-v1-bald-bare-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-helmet-front.jpg](184100-hair-2026-11-29-v1-bald-helmet-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-helmet-side.jpg](184100-hair-2026-11-29-v1-bald-helmet-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bald-helmet-threeq.jpg](184100-hair-2026-11-29-v1-bald-helmet-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bun-helmets-aero-road.jpg](184100-hair-2026-11-29-v1-bun-helmets-aero-road.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-bun-helmets-tt.jpg](184100-hair-2026-11-29-v1-bun-helmets-tt.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-bare-front.jpg](184100-hair-2026-11-29-v1-crew-cut-bare-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-bare-side.jpg](184100-hair-2026-11-29-v1-crew-cut-bare-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-bare-threeq.jpg](184100-hair-2026-11-29-v1-crew-cut-bare-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-helmet-back.jpg](184100-hair-2026-11-29-v1-crew-cut-helmet-back.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-helmet-front.jpg](184100-hair-2026-11-29-v1-crew-cut-helmet-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-helmet-side.jpg](184100-hair-2026-11-29-v1-crew-cut-helmet-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-crew-cut-helmet-threeq.jpg](184100-hair-2026-11-29-v1-crew-cut-helmet-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-bare-back.jpg](184100-hair-2026-11-29-v1-shaved-bare-back.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-bare-front.jpg](184100-hair-2026-11-29-v1-shaved-bare-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-bare-side.jpg](184100-hair-2026-11-29-v1-shaved-bare-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-bare-threeq.jpg](184100-hair-2026-11-29-v1-shaved-bare-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmet-back.jpg](184100-hair-2026-11-29-v1-shaved-helmet-back.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmet-front.jpg](184100-hair-2026-11-29-v1-shaved-helmet-front.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmet-side.jpg](184100-hair-2026-11-29-v1-shaved-helmet-side.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmet-threeq.jpg](184100-hair-2026-11-29-v1-shaved-helmet-threeq.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmets-aero-road.jpg](184100-hair-2026-11-29-v1-shaved-helmets-aero-road.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmets-light.jpg](184100-hair-2026-11-29-v1-shaved-helmets-light.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmets-road.jpg](184100-hair-2026-11-29-v1-shaved-helmets-road.jpg) |
| 18:41:00 | [184100-hair-2026-11-29-v1-shaved-helmets-tt.jpg](184100-hair-2026-11-29-v1-shaved-helmets-tt.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-crew-cut-bare-back.jpg](184101-hair-2026-11-29-v1-crew-cut-bare-back.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-crew-cut-helmets-aero-road.jpg](184101-hair-2026-11-29-v1-crew-cut-helmets-aero-road.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-crew-cut-helmets-light.jpg](184101-hair-2026-11-29-v1-crew-cut-helmets-light.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-crew-cut-helmets-road.jpg](184101-hair-2026-11-29-v1-crew-cut-helmets-road.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-crew-cut-helmets-tt.jpg](184101-hair-2026-11-29-v1-crew-cut-helmets-tt.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-bare-back.jpg](184101-hair-2026-11-29-v1-short-textured-bare-back.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-bare-front.jpg](184101-hair-2026-11-29-v1-short-textured-bare-front.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-bare-side.jpg](184101-hair-2026-11-29-v1-short-textured-bare-side.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-bare-threeq.jpg](184101-hair-2026-11-29-v1-short-textured-bare-threeq.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmet-back.jpg](184101-hair-2026-11-29-v1-short-textured-helmet-back.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmet-front.jpg](184101-hair-2026-11-29-v1-short-textured-helmet-front.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmet-side.jpg](184101-hair-2026-11-29-v1-short-textured-helmet-side.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmet-threeq.jpg](184101-hair-2026-11-29-v1-short-textured-helmet-threeq.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmets-aero-road.jpg](184101-hair-2026-11-29-v1-short-textured-helmets-aero-road.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmets-light.jpg](184101-hair-2026-11-29-v1-short-textured-helmets-light.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmets-road.jpg](184101-hair-2026-11-29-v1-short-textured-helmets-road.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-short-textured-helmets-tt.jpg](184101-hair-2026-11-29-v1-short-textured-helmets-tt.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-side-part-helmet-back.jpg](184101-hair-2026-11-29-v1-side-part-helmet-back.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-side-part-helmet-front.jpg](184101-hair-2026-11-29-v1-side-part-helmet-front.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-side-part-helmet-side.jpg](184101-hair-2026-11-29-v1-side-part-helmet-side.jpg) |
| 18:41:01 | [184101-hair-2026-11-29-v1-side-part-helmet-threeq.jpg](184101-hair-2026-11-29-v1-side-part-helmet-threeq.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-bare-back.jpg](184102-hair-2026-11-29-v1-short-curly-bare-back.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-bare-front.jpg](184102-hair-2026-11-29-v1-short-curly-bare-front.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-bare-side.jpg](184102-hair-2026-11-29-v1-short-curly-bare-side.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-bare-threeq.jpg](184102-hair-2026-11-29-v1-short-curly-bare-threeq.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmet-back.jpg](184102-hair-2026-11-29-v1-short-curly-helmet-back.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmet-front.jpg](184102-hair-2026-11-29-v1-short-curly-helmet-front.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmet-side.jpg](184102-hair-2026-11-29-v1-short-curly-helmet-side.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmet-threeq.jpg](184102-hair-2026-11-29-v1-short-curly-helmet-threeq.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmets-light.jpg](184102-hair-2026-11-29-v1-short-curly-helmets-light.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-short-curly-helmets-road.jpg](184102-hair-2026-11-29-v1-short-curly-helmets-road.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-bare-back.jpg](184102-hair-2026-11-29-v1-side-part-bare-back.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-bare-front.jpg](184102-hair-2026-11-29-v1-side-part-bare-front.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-bare-side.jpg](184102-hair-2026-11-29-v1-side-part-bare-side.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-bare-threeq.jpg](184102-hair-2026-11-29-v1-side-part-bare-threeq.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-helmets-aero-road.jpg](184102-hair-2026-11-29-v1-side-part-helmets-aero-road.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-helmets-light.jpg](184102-hair-2026-11-29-v1-side-part-helmets-light.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-helmets-road.jpg](184102-hair-2026-11-29-v1-side-part-helmets-road.jpg) |
| 18:41:02 | [184102-hair-2026-11-29-v1-side-part-helmets-tt.jpg](184102-hair-2026-11-29-v1-side-part-helmets-tt.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-bare-back.jpg](184103-hair-2026-11-29-v1-afro-bare-back.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-bare-front.jpg](184103-hair-2026-11-29-v1-afro-bare-front.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-bare-side.jpg](184103-hair-2026-11-29-v1-afro-bare-side.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-bare-threeq.jpg](184103-hair-2026-11-29-v1-afro-bare-threeq.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmet-back.jpg](184103-hair-2026-11-29-v1-afro-helmet-back.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmet-front.jpg](184103-hair-2026-11-29-v1-afro-helmet-front.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmet-side.jpg](184103-hair-2026-11-29-v1-afro-helmet-side.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmet-threeq.jpg](184103-hair-2026-11-29-v1-afro-helmet-threeq.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmets-aero-road.jpg](184103-hair-2026-11-29-v1-afro-helmets-aero-road.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmets-light.jpg](184103-hair-2026-11-29-v1-afro-helmets-light.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmets-road.jpg](184103-hair-2026-11-29-v1-afro-helmets-road.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-afro-helmets-tt.jpg](184103-hair-2026-11-29-v1-afro-helmets-tt.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-pixie-bare-front.jpg](184103-hair-2026-11-29-v1-pixie-bare-front.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-pixie-helmet-back.jpg](184103-hair-2026-11-29-v1-pixie-helmet-back.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-pixie-helmet-front.jpg](184103-hair-2026-11-29-v1-pixie-helmet-front.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-pixie-helmet-side.jpg](184103-hair-2026-11-29-v1-pixie-helmet-side.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-pixie-helmet-threeq.jpg](184103-hair-2026-11-29-v1-pixie-helmet-threeq.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-short-curly-helmets-aero-road.jpg](184103-hair-2026-11-29-v1-short-curly-helmets-aero-road.jpg) |
| 18:41:03 | [184103-hair-2026-11-29-v1-short-curly-helmets-tt.jpg](184103-hair-2026-11-29-v1-short-curly-helmets-tt.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-bare-back.jpg](184104-hair-2026-11-29-v1-mid-length-bare-back.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-bare-front.jpg](184104-hair-2026-11-29-v1-mid-length-bare-front.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-bare-side.jpg](184104-hair-2026-11-29-v1-mid-length-bare-side.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-bare-threeq.jpg](184104-hair-2026-11-29-v1-mid-length-bare-threeq.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmet-back.jpg](184104-hair-2026-11-29-v1-mid-length-helmet-back.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmet-front.jpg](184104-hair-2026-11-29-v1-mid-length-helmet-front.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmet-side.jpg](184104-hair-2026-11-29-v1-mid-length-helmet-side.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmet-threeq.jpg](184104-hair-2026-11-29-v1-mid-length-helmet-threeq.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmets-aero-road.jpg](184104-hair-2026-11-29-v1-mid-length-helmets-aero-road.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmets-light.jpg](184104-hair-2026-11-29-v1-mid-length-helmets-light.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-mid-length-helmets-road.jpg](184104-hair-2026-11-29-v1-mid-length-helmets-road.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-bare-back.jpg](184104-hair-2026-11-29-v1-pixie-bare-back.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-bare-side.jpg](184104-hair-2026-11-29-v1-pixie-bare-side.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-bare-threeq.jpg](184104-hair-2026-11-29-v1-pixie-bare-threeq.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-helmets-aero-road.jpg](184104-hair-2026-11-29-v1-pixie-helmets-aero-road.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-helmets-light.jpg](184104-hair-2026-11-29-v1-pixie-helmets-light.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-helmets-road.jpg](184104-hair-2026-11-29-v1-pixie-helmets-road.jpg) |
| 18:41:04 | [184104-hair-2026-11-29-v1-pixie-helmets-tt.jpg](184104-hair-2026-11-29-v1-pixie-helmets-tt.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-bare-back.jpg](184105-hair-2026-11-29-v1-long-curly-bare-back.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-bare-front.jpg](184105-hair-2026-11-29-v1-long-curly-bare-front.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-bare-side.jpg](184105-hair-2026-11-29-v1-long-curly-bare-side.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-bare-threeq.jpg](184105-hair-2026-11-29-v1-long-curly-bare-threeq.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmet-back.jpg](184105-hair-2026-11-29-v1-long-curly-helmet-back.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmet-front.jpg](184105-hair-2026-11-29-v1-long-curly-helmet-front.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmet-side.jpg](184105-hair-2026-11-29-v1-long-curly-helmet-side.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmet-threeq.jpg](184105-hair-2026-11-29-v1-long-curly-helmet-threeq.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmets-aero-road.jpg](184105-hair-2026-11-29-v1-long-curly-helmets-aero-road.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmets-light.jpg](184105-hair-2026-11-29-v1-long-curly-helmets-light.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-long-curly-helmets-road.jpg](184105-hair-2026-11-29-v1-long-curly-helmets-road.jpg) |
| 18:41:05 | [184105-hair-2026-11-29-v1-mid-length-helmets-tt.jpg](184105-hair-2026-11-29-v1-mid-length-helmets-tt.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-long-curly-helmets-tt.jpg](184106-hair-2026-11-29-v1-long-curly-helmets-tt.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-bare-back.jpg](184106-hair-2026-11-29-v1-low-ponytail-bare-back.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-bare-front.jpg](184106-hair-2026-11-29-v1-low-ponytail-bare-front.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-bare-side.jpg](184106-hair-2026-11-29-v1-low-ponytail-bare-side.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-bare-threeq.jpg](184106-hair-2026-11-29-v1-low-ponytail-bare-threeq.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmet-back.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmet-back.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmet-front.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmet-front.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmet-side.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmet-side.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmet-threeq.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmet-threeq.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmets-aero-road.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmets-aero-road.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmets-light.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmets-light.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmets-road.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmets-road.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-low-ponytail-helmets-tt.jpg](184106-hair-2026-11-29-v1-low-ponytail-helmets-tt.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-bare-back.jpg](184106-hair-2026-11-29-v1-single-braid-bare-back.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-bare-front.jpg](184106-hair-2026-11-29-v1-single-braid-bare-front.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-bare-side.jpg](184106-hair-2026-11-29-v1-single-braid-bare-side.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-bare-threeq.jpg](184106-hair-2026-11-29-v1-single-braid-bare-threeq.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-helmet-back.jpg](184106-hair-2026-11-29-v1-single-braid-helmet-back.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-helmet-front.jpg](184106-hair-2026-11-29-v1-single-braid-helmet-front.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-helmet-side.jpg](184106-hair-2026-11-29-v1-single-braid-helmet-side.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-helmet-threeq.jpg](184106-hair-2026-11-29-v1-single-braid-helmet-threeq.jpg) |
| 18:41:06 | [184106-hair-2026-11-29-v1-single-braid-helmets-road.jpg](184106-hair-2026-11-29-v1-single-braid-helmets-road.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-bare-front.jpg](184107-hair-2026-11-29-v1-low-bun-bare-front.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-bare-threeq.jpg](184107-hair-2026-11-29-v1-low-bun-bare-threeq.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-helmet-back.jpg](184107-hair-2026-11-29-v1-low-bun-helmet-back.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-helmet-front.jpg](184107-hair-2026-11-29-v1-low-bun-helmet-front.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-helmet-side.jpg](184107-hair-2026-11-29-v1-low-bun-helmet-side.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-low-bun-helmet-threeq.jpg](184107-hair-2026-11-29-v1-low-bun-helmet-threeq.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-single-braid-helmets-aero-road.jpg](184107-hair-2026-11-29-v1-single-braid-helmets-aero-road.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-single-braid-helmets-light.jpg](184107-hair-2026-11-29-v1-single-braid-helmets-light.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-single-braid-helmets-tt.jpg](184107-hair-2026-11-29-v1-single-braid-helmets-tt.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-bare-back.jpg](184107-hair-2026-11-29-v1-two-braids-bare-back.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-bare-front.jpg](184107-hair-2026-11-29-v1-two-braids-bare-front.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-bare-side.jpg](184107-hair-2026-11-29-v1-two-braids-bare-side.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-bare-threeq.jpg](184107-hair-2026-11-29-v1-two-braids-bare-threeq.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmet-back.jpg](184107-hair-2026-11-29-v1-two-braids-helmet-back.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmet-front.jpg](184107-hair-2026-11-29-v1-two-braids-helmet-front.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmet-side.jpg](184107-hair-2026-11-29-v1-two-braids-helmet-side.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmet-threeq.jpg](184107-hair-2026-11-29-v1-two-braids-helmet-threeq.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmets-aero-road.jpg](184107-hair-2026-11-29-v1-two-braids-helmets-aero-road.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmets-light.jpg](184107-hair-2026-11-29-v1-two-braids-helmets-light.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmets-road.jpg](184107-hair-2026-11-29-v1-two-braids-helmets-road.jpg) |
| 18:41:07 | [184107-hair-2026-11-29-v1-two-braids-helmets-tt.jpg](184107-hair-2026-11-29-v1-two-braids-helmets-tt.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-cornrows-helmet-front.jpg](184108-hair-2026-11-29-v1-cornrows-helmet-front.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-cornrows-helmet-side.jpg](184108-hair-2026-11-29-v1-cornrows-helmet-side.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-cornrows-helmet-threeq.jpg](184108-hair-2026-11-29-v1-cornrows-helmet-threeq.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-bare-back.jpg](184108-hair-2026-11-29-v1-locs-tied-back-bare-back.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-bare-front.jpg](184108-hair-2026-11-29-v1-locs-tied-back-bare-front.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-bare-side.jpg](184108-hair-2026-11-29-v1-locs-tied-back-bare-side.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-bare-threeq.jpg](184108-hair-2026-11-29-v1-locs-tied-back-bare-threeq.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmet-back.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmet-back.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmet-front.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmet-front.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmet-side.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmet-side.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmet-threeq.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmet-threeq.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmets-aero-road.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmets-aero-road.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmets-light.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmets-light.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmets-road.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmets-road.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-locs-tied-back-helmets-tt.jpg](184108-hair-2026-11-29-v1-locs-tied-back-helmets-tt.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-bare-back.jpg](184108-hair-2026-11-29-v1-low-bun-bare-back.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-bare-side.jpg](184108-hair-2026-11-29-v1-low-bun-bare-side.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-helmets-aero-road.jpg](184108-hair-2026-11-29-v1-low-bun-helmets-aero-road.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-helmets-light.jpg](184108-hair-2026-11-29-v1-low-bun-helmets-light.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-helmets-road.jpg](184108-hair-2026-11-29-v1-low-bun-helmets-road.jpg) |
| 18:41:08 | [184108-hair-2026-11-29-v1-low-bun-helmets-tt.jpg](184108-hair-2026-11-29-v1-low-bun-helmets-tt.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-bare-back.jpg](184109-hair-2026-11-29-v1-cornrows-bare-back.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-bare-front.jpg](184109-hair-2026-11-29-v1-cornrows-bare-front.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-bare-side.jpg](184109-hair-2026-11-29-v1-cornrows-bare-side.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-bare-threeq.jpg](184109-hair-2026-11-29-v1-cornrows-bare-threeq.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-helmet-back.jpg](184109-hair-2026-11-29-v1-cornrows-helmet-back.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-helmets-aero-road.jpg](184109-hair-2026-11-29-v1-cornrows-helmets-aero-road.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-helmets-light.jpg](184109-hair-2026-11-29-v1-cornrows-helmets-light.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-helmets-road.jpg](184109-hair-2026-11-29-v1-cornrows-helmets-road.jpg) |
| 18:41:09 | [184109-hair-2026-11-29-v1-cornrows-helmets-tt.jpg](184109-hair-2026-11-29-v1-cornrows-helmets-tt.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-bare-back.jpg](184340-hair-2026-11-29-v2-short-bare-back.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-bare-front.jpg](184340-hair-2026-11-29-v2-short-bare-front.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-bare-side.jpg](184340-hair-2026-11-29-v2-short-bare-side.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-bare-threeq.jpg](184340-hair-2026-11-29-v2-short-bare-threeq.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmet-back.jpg](184340-hair-2026-11-29-v2-short-helmet-back.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmet-front.jpg](184340-hair-2026-11-29-v2-short-helmet-front.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmet-side.jpg](184340-hair-2026-11-29-v2-short-helmet-side.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmet-threeq.jpg](184340-hair-2026-11-29-v2-short-helmet-threeq.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmets-aero-road.jpg](184340-hair-2026-11-29-v2-short-helmets-aero-road.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmets-light.jpg](184340-hair-2026-11-29-v2-short-helmets-light.jpg) |
| 18:43:40 | [184340-hair-2026-11-29-v2-short-helmets-road.jpg](184340-hair-2026-11-29-v2-short-helmets-road.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-bare-back.jpg](184341-hair-2026-11-29-v2-buzz-cut-bare-back.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-bare-front.jpg](184341-hair-2026-11-29-v2-buzz-cut-bare-front.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-bare-side.jpg](184341-hair-2026-11-29-v2-buzz-cut-bare-side.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-bare-threeq.jpg](184341-hair-2026-11-29-v2-buzz-cut-bare-threeq.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmet-back.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmet-back.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmet-front.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmet-front.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmet-side.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmet-side.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmet-threeq.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmet-threeq.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmets-aero-road.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmets-aero-road.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmets-light.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmets-light.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmets-road.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmets-road.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-buzz-cut-helmets-tt.jpg](184341-hair-2026-11-29-v2-buzz-cut-helmets-tt.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-bare-front.jpg](184341-hair-2026-11-29-v2-long-bare-front.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-bare-side.jpg](184341-hair-2026-11-29-v2-long-bare-side.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-bare-threeq.jpg](184341-hair-2026-11-29-v2-long-bare-threeq.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-helmet-back.jpg](184341-hair-2026-11-29-v2-long-helmet-back.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-helmet-front.jpg](184341-hair-2026-11-29-v2-long-helmet-front.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-helmet-side.jpg](184341-hair-2026-11-29-v2-long-helmet-side.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-long-helmet-threeq.jpg](184341-hair-2026-11-29-v2-long-helmet-threeq.jpg) |
| 18:43:41 | [184341-hair-2026-11-29-v2-short-helmets-tt.jpg](184341-hair-2026-11-29-v2-short-helmets-tt.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-bun-helmet-front.jpg](184342-hair-2026-11-29-v2-bun-helmet-front.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-bun-helmet-threeq.jpg](184342-hair-2026-11-29-v2-bun-helmet-threeq.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-long-bare-back.jpg](184342-hair-2026-11-29-v2-long-bare-back.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-long-helmets-aero-road.jpg](184342-hair-2026-11-29-v2-long-helmets-aero-road.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-long-helmets-light.jpg](184342-hair-2026-11-29-v2-long-helmets-light.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-long-helmets-road.jpg](184342-hair-2026-11-29-v2-long-helmets-road.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-long-helmets-tt.jpg](184342-hair-2026-11-29-v2-long-helmets-tt.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-bare-back.jpg](184342-hair-2026-11-29-v2-ponytail-bare-back.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-bare-front.jpg](184342-hair-2026-11-29-v2-ponytail-bare-front.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-bare-side.jpg](184342-hair-2026-11-29-v2-ponytail-bare-side.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-bare-threeq.jpg](184342-hair-2026-11-29-v2-ponytail-bare-threeq.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmet-back.jpg](184342-hair-2026-11-29-v2-ponytail-helmet-back.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmet-front.jpg](184342-hair-2026-11-29-v2-ponytail-helmet-front.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmet-side.jpg](184342-hair-2026-11-29-v2-ponytail-helmet-side.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmet-threeq.jpg](184342-hair-2026-11-29-v2-ponytail-helmet-threeq.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmets-aero-road.jpg](184342-hair-2026-11-29-v2-ponytail-helmets-aero-road.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmets-light.jpg](184342-hair-2026-11-29-v2-ponytail-helmets-light.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmets-road.jpg](184342-hair-2026-11-29-v2-ponytail-helmets-road.jpg) |
| 18:43:42 | [184342-hair-2026-11-29-v2-ponytail-helmets-tt.jpg](184342-hair-2026-11-29-v2-ponytail-helmets-tt.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-bare-back.jpg](184343-hair-2026-11-29-v2-bun-bare-back.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-bare-front.jpg](184343-hair-2026-11-29-v2-bun-bare-front.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-bare-side.jpg](184343-hair-2026-11-29-v2-bun-bare-side.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-bare-threeq.jpg](184343-hair-2026-11-29-v2-bun-bare-threeq.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmet-back.jpg](184343-hair-2026-11-29-v2-bun-helmet-back.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmet-side.jpg](184343-hair-2026-11-29-v2-bun-helmet-side.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmets-aero-road.jpg](184343-hair-2026-11-29-v2-bun-helmets-aero-road.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmets-light.jpg](184343-hair-2026-11-29-v2-bun-helmets-light.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmets-road.jpg](184343-hair-2026-11-29-v2-bun-helmets-road.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-bun-helmets-tt.jpg](184343-hair-2026-11-29-v2-bun-helmets-tt.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-bare-back.jpg](184343-hair-2026-11-29-v2-shaved-bare-back.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-bare-front.jpg](184343-hair-2026-11-29-v2-shaved-bare-front.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-bare-side.jpg](184343-hair-2026-11-29-v2-shaved-bare-side.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-bare-threeq.jpg](184343-hair-2026-11-29-v2-shaved-bare-threeq.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-helmet-back.jpg](184343-hair-2026-11-29-v2-shaved-helmet-back.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-helmet-front.jpg](184343-hair-2026-11-29-v2-shaved-helmet-front.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-helmet-side.jpg](184343-hair-2026-11-29-v2-shaved-helmet-side.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-helmet-threeq.jpg](184343-hair-2026-11-29-v2-shaved-helmet-threeq.jpg) |
| 18:43:43 | [184343-hair-2026-11-29-v2-shaved-helmets-road.jpg](184343-hair-2026-11-29-v2-shaved-helmets-road.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-bare-back.jpg](184344-hair-2026-11-29-v2-crew-cut-bare-back.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-bare-front.jpg](184344-hair-2026-11-29-v2-crew-cut-bare-front.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-bare-side.jpg](184344-hair-2026-11-29-v2-crew-cut-bare-side.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-bare-threeq.jpg](184344-hair-2026-11-29-v2-crew-cut-bare-threeq.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmet-back.jpg](184344-hair-2026-11-29-v2-crew-cut-helmet-back.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmet-front.jpg](184344-hair-2026-11-29-v2-crew-cut-helmet-front.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmet-side.jpg](184344-hair-2026-11-29-v2-crew-cut-helmet-side.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmet-threeq.jpg](184344-hair-2026-11-29-v2-crew-cut-helmet-threeq.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmets-aero-road.jpg](184344-hair-2026-11-29-v2-crew-cut-helmets-aero-road.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmets-light.jpg](184344-hair-2026-11-29-v2-crew-cut-helmets-light.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmets-road.jpg](184344-hair-2026-11-29-v2-crew-cut-helmets-road.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-crew-cut-helmets-tt.jpg](184344-hair-2026-11-29-v2-crew-cut-helmets-tt.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-shaved-helmets-aero-road.jpg](184344-hair-2026-11-29-v2-shaved-helmets-aero-road.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-shaved-helmets-light.jpg](184344-hair-2026-11-29-v2-shaved-helmets-light.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-shaved-helmets-tt.jpg](184344-hair-2026-11-29-v2-shaved-helmets-tt.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-bare-back.jpg](184344-hair-2026-11-29-v2-short-textured-bare-back.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-bare-front.jpg](184344-hair-2026-11-29-v2-short-textured-bare-front.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-bare-side.jpg](184344-hair-2026-11-29-v2-short-textured-bare-side.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-bare-threeq.jpg](184344-hair-2026-11-29-v2-short-textured-bare-threeq.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-helmet-back.jpg](184344-hair-2026-11-29-v2-short-textured-helmet-back.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-helmet-front.jpg](184344-hair-2026-11-29-v2-short-textured-helmet-front.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-helmet-side.jpg](184344-hair-2026-11-29-v2-short-textured-helmet-side.jpg) |
| 18:43:44 | [184344-hair-2026-11-29-v2-short-textured-helmet-threeq.jpg](184344-hair-2026-11-29-v2-short-textured-helmet-threeq.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-curly-helmet-back.jpg](184345-hair-2026-11-29-v2-short-curly-helmet-back.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-curly-helmet-front.jpg](184345-hair-2026-11-29-v2-short-curly-helmet-front.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-curly-helmet-side.jpg](184345-hair-2026-11-29-v2-short-curly-helmet-side.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-curly-helmet-threeq.jpg](184345-hair-2026-11-29-v2-short-curly-helmet-threeq.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-textured-helmets-aero-road.jpg](184345-hair-2026-11-29-v2-short-textured-helmets-aero-road.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-textured-helmets-light.jpg](184345-hair-2026-11-29-v2-short-textured-helmets-light.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-textured-helmets-road.jpg](184345-hair-2026-11-29-v2-short-textured-helmets-road.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-short-textured-helmets-tt.jpg](184345-hair-2026-11-29-v2-short-textured-helmets-tt.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-bare-back.jpg](184345-hair-2026-11-29-v2-side-part-bare-back.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-bare-front.jpg](184345-hair-2026-11-29-v2-side-part-bare-front.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-bare-side.jpg](184345-hair-2026-11-29-v2-side-part-bare-side.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-bare-threeq.jpg](184345-hair-2026-11-29-v2-side-part-bare-threeq.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmet-back.jpg](184345-hair-2026-11-29-v2-side-part-helmet-back.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmet-front.jpg](184345-hair-2026-11-29-v2-side-part-helmet-front.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmet-side.jpg](184345-hair-2026-11-29-v2-side-part-helmet-side.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmet-threeq.jpg](184345-hair-2026-11-29-v2-side-part-helmet-threeq.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmets-aero-road.jpg](184345-hair-2026-11-29-v2-side-part-helmets-aero-road.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmets-light.jpg](184345-hair-2026-11-29-v2-side-part-helmets-light.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmets-road.jpg](184345-hair-2026-11-29-v2-side-part-helmets-road.jpg) |
| 18:43:45 | [184345-hair-2026-11-29-v2-side-part-helmets-tt.jpg](184345-hair-2026-11-29-v2-side-part-helmets-tt.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-bare-back.jpg](184346-hair-2026-11-29-v2-afro-bare-back.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-bare-front.jpg](184346-hair-2026-11-29-v2-afro-bare-front.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-bare-side.jpg](184346-hair-2026-11-29-v2-afro-bare-side.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-bare-threeq.jpg](184346-hair-2026-11-29-v2-afro-bare-threeq.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-helmet-back.jpg](184346-hair-2026-11-29-v2-afro-helmet-back.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-helmet-front.jpg](184346-hair-2026-11-29-v2-afro-helmet-front.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-helmet-side.jpg](184346-hair-2026-11-29-v2-afro-helmet-side.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-helmet-threeq.jpg](184346-hair-2026-11-29-v2-afro-helmet-threeq.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-afro-helmets-road.jpg](184346-hair-2026-11-29-v2-afro-helmets-road.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-bare-back.jpg](184346-hair-2026-11-29-v2-short-curly-bare-back.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-bare-front.jpg](184346-hair-2026-11-29-v2-short-curly-bare-front.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-bare-side.jpg](184346-hair-2026-11-29-v2-short-curly-bare-side.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-bare-threeq.jpg](184346-hair-2026-11-29-v2-short-curly-bare-threeq.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-helmets-aero-road.jpg](184346-hair-2026-11-29-v2-short-curly-helmets-aero-road.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-helmets-light.jpg](184346-hair-2026-11-29-v2-short-curly-helmets-light.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-helmets-road.jpg](184346-hair-2026-11-29-v2-short-curly-helmets-road.jpg) |
| 18:43:46 | [184346-hair-2026-11-29-v2-short-curly-helmets-tt.jpg](184346-hair-2026-11-29-v2-short-curly-helmets-tt.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-afro-helmets-aero-road.jpg](184347-hair-2026-11-29-v2-afro-helmets-aero-road.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-afro-helmets-light.jpg](184347-hair-2026-11-29-v2-afro-helmets-light.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-afro-helmets-tt.jpg](184347-hair-2026-11-29-v2-afro-helmets-tt.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-bare-front.jpg](184347-hair-2026-11-29-v2-mid-length-bare-front.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-bare-threeq.jpg](184347-hair-2026-11-29-v2-mid-length-bare-threeq.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-helmet-back.jpg](184347-hair-2026-11-29-v2-mid-length-helmet-back.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-helmet-front.jpg](184347-hair-2026-11-29-v2-mid-length-helmet-front.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-helmet-side.jpg](184347-hair-2026-11-29-v2-mid-length-helmet-side.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-mid-length-helmet-threeq.jpg](184347-hair-2026-11-29-v2-mid-length-helmet-threeq.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-bare-back.jpg](184347-hair-2026-11-29-v2-pixie-bare-back.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-bare-front.jpg](184347-hair-2026-11-29-v2-pixie-bare-front.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-bare-side.jpg](184347-hair-2026-11-29-v2-pixie-bare-side.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-bare-threeq.jpg](184347-hair-2026-11-29-v2-pixie-bare-threeq.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmet-back.jpg](184347-hair-2026-11-29-v2-pixie-helmet-back.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmet-front.jpg](184347-hair-2026-11-29-v2-pixie-helmet-front.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmet-side.jpg](184347-hair-2026-11-29-v2-pixie-helmet-side.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmet-threeq.jpg](184347-hair-2026-11-29-v2-pixie-helmet-threeq.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmets-aero-road.jpg](184347-hair-2026-11-29-v2-pixie-helmets-aero-road.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmets-light.jpg](184347-hair-2026-11-29-v2-pixie-helmets-light.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmets-road.jpg](184347-hair-2026-11-29-v2-pixie-helmets-road.jpg) |
| 18:43:47 | [184347-hair-2026-11-29-v2-pixie-helmets-tt.jpg](184347-hair-2026-11-29-v2-pixie-helmets-tt.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-bare-front.jpg](184348-hair-2026-11-29-v2-long-curly-bare-front.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-bare-side.jpg](184348-hair-2026-11-29-v2-long-curly-bare-side.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-bare-threeq.jpg](184348-hair-2026-11-29-v2-long-curly-bare-threeq.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-helmet-back.jpg](184348-hair-2026-11-29-v2-long-curly-helmet-back.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-helmet-front.jpg](184348-hair-2026-11-29-v2-long-curly-helmet-front.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-helmet-side.jpg](184348-hair-2026-11-29-v2-long-curly-helmet-side.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-long-curly-helmet-threeq.jpg](184348-hair-2026-11-29-v2-long-curly-helmet-threeq.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-bare-back.jpg](184348-hair-2026-11-29-v2-mid-length-bare-back.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-bare-side.jpg](184348-hair-2026-11-29-v2-mid-length-bare-side.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-helmets-aero-road.jpg](184348-hair-2026-11-29-v2-mid-length-helmets-aero-road.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-helmets-light.jpg](184348-hair-2026-11-29-v2-mid-length-helmets-light.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-helmets-road.jpg](184348-hair-2026-11-29-v2-mid-length-helmets-road.jpg) |
| 18:43:48 | [184348-hair-2026-11-29-v2-mid-length-helmets-tt.jpg](184348-hair-2026-11-29-v2-mid-length-helmets-tt.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-long-curly-bare-back.jpg](184349-hair-2026-11-29-v2-long-curly-bare-back.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-long-curly-helmets-aero-road.jpg](184349-hair-2026-11-29-v2-long-curly-helmets-aero-road.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-long-curly-helmets-light.jpg](184349-hair-2026-11-29-v2-long-curly-helmets-light.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-long-curly-helmets-road.jpg](184349-hair-2026-11-29-v2-long-curly-helmets-road.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-long-curly-helmets-tt.jpg](184349-hair-2026-11-29-v2-long-curly-helmets-tt.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-bare-back.jpg](184349-hair-2026-11-29-v2-low-ponytail-bare-back.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-bare-front.jpg](184349-hair-2026-11-29-v2-low-ponytail-bare-front.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-bare-side.jpg](184349-hair-2026-11-29-v2-low-ponytail-bare-side.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-bare-threeq.jpg](184349-hair-2026-11-29-v2-low-ponytail-bare-threeq.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-helmet-back.jpg](184349-hair-2026-11-29-v2-low-ponytail-helmet-back.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-helmet-front.jpg](184349-hair-2026-11-29-v2-low-ponytail-helmet-front.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-helmet-side.jpg](184349-hair-2026-11-29-v2-low-ponytail-helmet-side.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-helmet-threeq.jpg](184349-hair-2026-11-29-v2-low-ponytail-helmet-threeq.jpg) |
| 18:43:49 | [184349-hair-2026-11-29-v2-low-ponytail-helmets-road.jpg](184349-hair-2026-11-29-v2-low-ponytail-helmets-road.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-low-ponytail-helmets-aero-road.jpg](184350-hair-2026-11-29-v2-low-ponytail-helmets-aero-road.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-low-ponytail-helmets-light.jpg](184350-hair-2026-11-29-v2-low-ponytail-helmets-light.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-low-ponytail-helmets-tt.jpg](184350-hair-2026-11-29-v2-low-ponytail-helmets-tt.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-bare-back.jpg](184350-hair-2026-11-29-v2-single-braid-bare-back.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-bare-front.jpg](184350-hair-2026-11-29-v2-single-braid-bare-front.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-bare-side.jpg](184350-hair-2026-11-29-v2-single-braid-bare-side.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-bare-threeq.jpg](184350-hair-2026-11-29-v2-single-braid-bare-threeq.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmet-back.jpg](184350-hair-2026-11-29-v2-single-braid-helmet-back.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmet-front.jpg](184350-hair-2026-11-29-v2-single-braid-helmet-front.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmet-side.jpg](184350-hair-2026-11-29-v2-single-braid-helmet-side.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmet-threeq.jpg](184350-hair-2026-11-29-v2-single-braid-helmet-threeq.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmets-aero-road.jpg](184350-hair-2026-11-29-v2-single-braid-helmets-aero-road.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmets-light.jpg](184350-hair-2026-11-29-v2-single-braid-helmets-light.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmets-road.jpg](184350-hair-2026-11-29-v2-single-braid-helmets-road.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-single-braid-helmets-tt.jpg](184350-hair-2026-11-29-v2-single-braid-helmets-tt.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-bare-front.jpg](184350-hair-2026-11-29-v2-two-braids-bare-front.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-bare-side.jpg](184350-hair-2026-11-29-v2-two-braids-bare-side.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-bare-threeq.jpg](184350-hair-2026-11-29-v2-two-braids-bare-threeq.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-helmet-back.jpg](184350-hair-2026-11-29-v2-two-braids-helmet-back.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-helmet-front.jpg](184350-hair-2026-11-29-v2-two-braids-helmet-front.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-helmet-side.jpg](184350-hair-2026-11-29-v2-two-braids-helmet-side.jpg) |
| 18:43:50 | [184350-hair-2026-11-29-v2-two-braids-helmet-threeq.jpg](184350-hair-2026-11-29-v2-two-braids-helmet-threeq.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-locs-tied-back-helmet-front.jpg](184351-hair-2026-11-29-v2-locs-tied-back-helmet-front.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-locs-tied-back-helmet-side.jpg](184351-hair-2026-11-29-v2-locs-tied-back-helmet-side.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-locs-tied-back-helmet-threeq.jpg](184351-hair-2026-11-29-v2-locs-tied-back-helmet-threeq.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-bare-back.jpg](184351-hair-2026-11-29-v2-low-bun-bare-back.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-bare-front.jpg](184351-hair-2026-11-29-v2-low-bun-bare-front.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-bare-side.jpg](184351-hair-2026-11-29-v2-low-bun-bare-side.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-bare-threeq.jpg](184351-hair-2026-11-29-v2-low-bun-bare-threeq.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmet-back.jpg](184351-hair-2026-11-29-v2-low-bun-helmet-back.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmet-front.jpg](184351-hair-2026-11-29-v2-low-bun-helmet-front.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmet-side.jpg](184351-hair-2026-11-29-v2-low-bun-helmet-side.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmet-threeq.jpg](184351-hair-2026-11-29-v2-low-bun-helmet-threeq.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmets-aero-road.jpg](184351-hair-2026-11-29-v2-low-bun-helmets-aero-road.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmets-light.jpg](184351-hair-2026-11-29-v2-low-bun-helmets-light.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmets-road.jpg](184351-hair-2026-11-29-v2-low-bun-helmets-road.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-low-bun-helmets-tt.jpg](184351-hair-2026-11-29-v2-low-bun-helmets-tt.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-two-braids-bare-back.jpg](184351-hair-2026-11-29-v2-two-braids-bare-back.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-two-braids-helmets-aero-road.jpg](184351-hair-2026-11-29-v2-two-braids-helmets-aero-road.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-two-braids-helmets-light.jpg](184351-hair-2026-11-29-v2-two-braids-helmets-light.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-two-braids-helmets-road.jpg](184351-hair-2026-11-29-v2-two-braids-helmets-road.jpg) |
| 18:43:51 | [184351-hair-2026-11-29-v2-two-braids-helmets-tt.jpg](184351-hair-2026-11-29-v2-two-braids-helmets-tt.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-cornrows-bare-front.jpg](184352-hair-2026-11-29-v2-cornrows-bare-front.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-cornrows-bare-side.jpg](184352-hair-2026-11-29-v2-cornrows-bare-side.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-cornrows-bare-threeq.jpg](184352-hair-2026-11-29-v2-cornrows-bare-threeq.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-cornrows-helmet-front.jpg](184352-hair-2026-11-29-v2-cornrows-helmet-front.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-cornrows-helmet-threeq.jpg](184352-hair-2026-11-29-v2-cornrows-helmet-threeq.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-bare-back.jpg](184352-hair-2026-11-29-v2-locs-tied-back-bare-back.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-bare-front.jpg](184352-hair-2026-11-29-v2-locs-tied-back-bare-front.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-bare-side.jpg](184352-hair-2026-11-29-v2-locs-tied-back-bare-side.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-bare-threeq.jpg](184352-hair-2026-11-29-v2-locs-tied-back-bare-threeq.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-helmet-back.jpg](184352-hair-2026-11-29-v2-locs-tied-back-helmet-back.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-helmets-aero-road.jpg](184352-hair-2026-11-29-v2-locs-tied-back-helmets-aero-road.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-helmets-light.jpg](184352-hair-2026-11-29-v2-locs-tied-back-helmets-light.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-helmets-road.jpg](184352-hair-2026-11-29-v2-locs-tied-back-helmets-road.jpg) |
| 18:43:52 | [184352-hair-2026-11-29-v2-locs-tied-back-helmets-tt.jpg](184352-hair-2026-11-29-v2-locs-tied-back-helmets-tt.jpg) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](185056-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-controls-hidden-note.png](185056-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-controls-hidden.png](185056-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-controls-shown.png](185056-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-end.png](185056-web-touch-web-touch-chromium-phone-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-faster.png](185056-web-touch-web-touch-chromium-phone-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](185056-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](185056-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-end.png](185056-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-faster.png](185056-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](185056-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](185056-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-menu.png](185056-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-landscape-slower.png](185056-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-menu-settings.png](185056-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-menu-text-field.png](185056-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-menu-touch-controls.png](185056-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-menu.png](185056-web-touch-web-touch-chromium-phone-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-session.webm](185056-web-touch-web-touch-chromium-phone-session.webm) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-slower.png](185056-web-touch-web-touch-chromium-phone-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-phone-stopped.png](185056-web-touch-web-touch-chromium-phone-stopped.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](185056-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](185056-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-controls-hidden.png](185056-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-controls-shown.png](185056-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-end.png](185056-web-touch-web-touch-chromium-tablet-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-faster.png](185056-web-touch-web-touch-chromium-tablet-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](185056-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](185056-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-end.png](185056-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-faster.png](185056-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](185056-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](185056-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-menu.png](185056-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-landscape-slower.png](185056-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-menu-settings.png](185056-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](185056-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-menu.png](185056-web-touch-web-touch-chromium-tablet-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-chromium-tablet-slower.png](185056-web-touch-web-touch-chromium-tablet-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](185056-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-controls-hidden-note.png](185056-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-controls-hidden.png](185056-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-controls-shown.png](185056-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-end.png](185056-web-touch-web-touch-webkit-phone-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-faster.png](185056-web-touch-web-touch-webkit-phone-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](185056-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](185056-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-end.png](185056-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-faster.png](185056-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](185056-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](185056-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-menu.png](185056-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-landscape-slower.png](185056-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-menu-settings.png](185056-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-menu-text-field.png](185056-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-menu-touch-controls.png](185056-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-menu.png](185056-web-touch-web-touch-webkit-phone-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-session.webm](185056-web-touch-web-touch-webkit-phone-session.webm) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-slower.png](185056-web-touch-web-touch-webkit-phone-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-phone-stopped.png](185056-web-touch-web-touch-webkit-phone-stopped.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](185056-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](185056-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-controls-hidden.png](185056-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-controls-shown.png](185056-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-end.png](185056-web-touch-web-touch-webkit-tablet-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-faster.png](185056-web-touch-web-touch-webkit-tablet-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](185056-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](185056-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-end.png](185056-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-faster.png](185056-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](185056-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](185056-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-menu.png](185056-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-landscape-slower.png](185056-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-menu-settings.png](185056-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](185056-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-menu.png](185056-web-touch-web-touch-webkit-tablet-menu.png) |
| 18:50:56 | [185056-web-touch-web-touch-webkit-tablet-slower.png](185056-web-touch-web-touch-webkit-tablet-slower.png) |
| 18:58:11 | [185811-8fc44989-shot-wayland-face-c-threeq.jpg](185811-8fc44989-shot-wayland-face-c-threeq.jpg) |
| 18:58:22 | [185822-8fc44989-shot-wayland-face-c-side.jpg](185822-8fc44989-shot-wayland-face-c-side.jpg) |
| 18:58:33 | [185833-8fc44989-shot-wayland-face-h-threeq.jpg](185833-8fc44989-shot-wayland-face-h-threeq.jpg) |
| 18:58:44 | [185844-8fc44989-shot-wayland-face-h-side.jpg](185844-8fc44989-shot-wayland-face-h-side.jpg) |
| 18:58:55 | [185855-8fc44989-shot-wayland-face-i-threeq.jpg](185855-8fc44989-shot-wayland-face-i-threeq.jpg) |
| 18:59:06 | [185906-8fc44989-shot-wayland-face-i-side.jpg](185906-8fc44989-shot-wayland-face-i-side.jpg) |
| 18:59:17 | [185917-8fc44989-shot-wayland-face-v3-helmet-road.jpg](185917-8fc44989-shot-wayland-face-v3-helmet-road.jpg) |
| 18:59:28 | [185928-8fc44989-shot-wayland-face-v3-helmet-light.jpg](185928-8fc44989-shot-wayland-face-v3-helmet-light.jpg) |
| 18:59:39 | [185939-8fc44989-shot-wayland-face-v3-helmet-aero.jpg](185939-8fc44989-shot-wayland-face-v3-helmet-aero.jpg) |
| 18:59:50 | [185950-8fc44989-shot-wayland-face-v3-helmet-tt.jpg](185950-8fc44989-shot-wayland-face-v3-helmet-tt.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-bare-front.jpg](190337-hair-2026-11-29-v3-short-bare-front.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-bare-threeq.jpg](190337-hair-2026-11-29-v3-short-bare-threeq.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-helmet-back.jpg](190337-hair-2026-11-29-v3-short-helmet-back.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-helmet-front.jpg](190337-hair-2026-11-29-v3-short-helmet-front.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-helmet-side.jpg](190337-hair-2026-11-29-v3-short-helmet-side.jpg) |
| 19:03:37 | [190337-hair-2026-11-29-v3-short-helmet-threeq.jpg](190337-hair-2026-11-29-v3-short-helmet-threeq.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-bare-back.jpg](190338-hair-2026-11-29-v3-buzz-cut-bare-back.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-bare-front.jpg](190338-hair-2026-11-29-v3-buzz-cut-bare-front.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-bare-side.jpg](190338-hair-2026-11-29-v3-buzz-cut-bare-side.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-bare-threeq.jpg](190338-hair-2026-11-29-v3-buzz-cut-bare-threeq.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmet-back.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmet-back.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmet-front.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmet-front.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmet-side.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmet-side.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmet-threeq.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmet-threeq.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmets-aero-road.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmets-aero-road.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmets-light.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmets-light.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmets-road.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmets-road.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-buzz-cut-helmets-tt.jpg](190338-hair-2026-11-29-v3-buzz-cut-helmets-tt.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-long-helmet-front.jpg](190338-hair-2026-11-29-v3-long-helmet-front.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-bare-back.jpg](190338-hair-2026-11-29-v3-short-bare-back.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-bare-side.jpg](190338-hair-2026-11-29-v3-short-bare-side.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-helmets-aero-road.jpg](190338-hair-2026-11-29-v3-short-helmets-aero-road.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-helmets-light.jpg](190338-hair-2026-11-29-v3-short-helmets-light.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-helmets-road.jpg](190338-hair-2026-11-29-v3-short-helmets-road.jpg) |
| 19:03:38 | [190338-hair-2026-11-29-v3-short-helmets-tt.jpg](190338-hair-2026-11-29-v3-short-helmets-tt.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-bare-back.jpg](190339-hair-2026-11-29-v3-long-bare-back.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-bare-front.jpg](190339-hair-2026-11-29-v3-long-bare-front.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-bare-side.jpg](190339-hair-2026-11-29-v3-long-bare-side.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-bare-threeq.jpg](190339-hair-2026-11-29-v3-long-bare-threeq.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmet-back.jpg](190339-hair-2026-11-29-v3-long-helmet-back.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmet-side.jpg](190339-hair-2026-11-29-v3-long-helmet-side.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmet-threeq.jpg](190339-hair-2026-11-29-v3-long-helmet-threeq.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmets-aero-road.jpg](190339-hair-2026-11-29-v3-long-helmets-aero-road.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmets-light.jpg](190339-hair-2026-11-29-v3-long-helmets-light.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmets-road.jpg](190339-hair-2026-11-29-v3-long-helmets-road.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-long-helmets-tt.jpg](190339-hair-2026-11-29-v3-long-helmets-tt.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-ponytail-helmet-front.jpg](190339-hair-2026-11-29-v3-ponytail-helmet-front.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-ponytail-helmet-side.jpg](190339-hair-2026-11-29-v3-ponytail-helmet-side.jpg) |
| 19:03:39 | [190339-hair-2026-11-29-v3-ponytail-helmet-threeq.jpg](190339-hair-2026-11-29-v3-ponytail-helmet-threeq.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-bare-back.jpg](190340-hair-2026-11-29-v3-bun-bare-back.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-bare-front.jpg](190340-hair-2026-11-29-v3-bun-bare-front.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-bare-side.jpg](190340-hair-2026-11-29-v3-bun-bare-side.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-bare-threeq.jpg](190340-hair-2026-11-29-v3-bun-bare-threeq.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmet-back.jpg](190340-hair-2026-11-29-v3-bun-helmet-back.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmet-front.jpg](190340-hair-2026-11-29-v3-bun-helmet-front.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmet-side.jpg](190340-hair-2026-11-29-v3-bun-helmet-side.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmet-threeq.jpg](190340-hair-2026-11-29-v3-bun-helmet-threeq.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmets-light.jpg](190340-hair-2026-11-29-v3-bun-helmets-light.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-bun-helmets-road.jpg](190340-hair-2026-11-29-v3-bun-helmets-road.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-bare-back.jpg](190340-hair-2026-11-29-v3-ponytail-bare-back.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-bare-front.jpg](190340-hair-2026-11-29-v3-ponytail-bare-front.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-bare-side.jpg](190340-hair-2026-11-29-v3-ponytail-bare-side.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-bare-threeq.jpg](190340-hair-2026-11-29-v3-ponytail-bare-threeq.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-helmet-back.jpg](190340-hair-2026-11-29-v3-ponytail-helmet-back.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-helmets-aero-road.jpg](190340-hair-2026-11-29-v3-ponytail-helmets-aero-road.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-helmets-light.jpg](190340-hair-2026-11-29-v3-ponytail-helmets-light.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-helmets-road.jpg](190340-hair-2026-11-29-v3-ponytail-helmets-road.jpg) |
| 19:03:40 | [190340-hair-2026-11-29-v3-ponytail-helmets-tt.jpg](190340-hair-2026-11-29-v3-ponytail-helmets-tt.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-bun-helmets-aero-road.jpg](190341-hair-2026-11-29-v3-bun-helmets-aero-road.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-bun-helmets-tt.jpg](190341-hair-2026-11-29-v3-bun-helmets-tt.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-crew-cut-helmet-front.jpg](190341-hair-2026-11-29-v3-crew-cut-helmet-front.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-crew-cut-helmet-side.jpg](190341-hair-2026-11-29-v3-crew-cut-helmet-side.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-crew-cut-helmet-threeq.jpg](190341-hair-2026-11-29-v3-crew-cut-helmet-threeq.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-bare-back.jpg](190341-hair-2026-11-29-v3-shaved-bare-back.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-bare-front.jpg](190341-hair-2026-11-29-v3-shaved-bare-front.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-bare-side.jpg](190341-hair-2026-11-29-v3-shaved-bare-side.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-bare-threeq.jpg](190341-hair-2026-11-29-v3-shaved-bare-threeq.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmet-back.jpg](190341-hair-2026-11-29-v3-shaved-helmet-back.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmet-front.jpg](190341-hair-2026-11-29-v3-shaved-helmet-front.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmet-side.jpg](190341-hair-2026-11-29-v3-shaved-helmet-side.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmet-threeq.jpg](190341-hair-2026-11-29-v3-shaved-helmet-threeq.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmets-aero-road.jpg](190341-hair-2026-11-29-v3-shaved-helmets-aero-road.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmets-light.jpg](190341-hair-2026-11-29-v3-shaved-helmets-light.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmets-road.jpg](190341-hair-2026-11-29-v3-shaved-helmets-road.jpg) |
| 19:03:41 | [190341-hair-2026-11-29-v3-shaved-helmets-tt.jpg](190341-hair-2026-11-29-v3-shaved-helmets-tt.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-bare-back.jpg](190342-hair-2026-11-29-v3-crew-cut-bare-back.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-bare-front.jpg](190342-hair-2026-11-29-v3-crew-cut-bare-front.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-bare-side.jpg](190342-hair-2026-11-29-v3-crew-cut-bare-side.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-bare-threeq.jpg](190342-hair-2026-11-29-v3-crew-cut-bare-threeq.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-helmet-back.jpg](190342-hair-2026-11-29-v3-crew-cut-helmet-back.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-helmets-aero-road.jpg](190342-hair-2026-11-29-v3-crew-cut-helmets-aero-road.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-helmets-light.jpg](190342-hair-2026-11-29-v3-crew-cut-helmets-light.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-helmets-road.jpg](190342-hair-2026-11-29-v3-crew-cut-helmets-road.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-crew-cut-helmets-tt.jpg](190342-hair-2026-11-29-v3-crew-cut-helmets-tt.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-bare-back.jpg](190342-hair-2026-11-29-v3-short-textured-bare-back.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-bare-front.jpg](190342-hair-2026-11-29-v3-short-textured-bare-front.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-bare-side.jpg](190342-hair-2026-11-29-v3-short-textured-bare-side.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-bare-threeq.jpg](190342-hair-2026-11-29-v3-short-textured-bare-threeq.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmet-back.jpg](190342-hair-2026-11-29-v3-short-textured-helmet-back.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmet-front.jpg](190342-hair-2026-11-29-v3-short-textured-helmet-front.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmet-side.jpg](190342-hair-2026-11-29-v3-short-textured-helmet-side.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmet-threeq.jpg](190342-hair-2026-11-29-v3-short-textured-helmet-threeq.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmets-aero-road.jpg](190342-hair-2026-11-29-v3-short-textured-helmets-aero-road.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmets-light.jpg](190342-hair-2026-11-29-v3-short-textured-helmets-light.jpg) |
| 19:03:42 | [190342-hair-2026-11-29-v3-short-textured-helmets-road.jpg](190342-hair-2026-11-29-v3-short-textured-helmets-road.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-curly-bare-front.jpg](190343-hair-2026-11-29-v3-short-curly-bare-front.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-curly-helmet-back.jpg](190343-hair-2026-11-29-v3-short-curly-helmet-back.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-curly-helmet-front.jpg](190343-hair-2026-11-29-v3-short-curly-helmet-front.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-curly-helmet-side.jpg](190343-hair-2026-11-29-v3-short-curly-helmet-side.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-curly-helmet-threeq.jpg](190343-hair-2026-11-29-v3-short-curly-helmet-threeq.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-short-textured-helmets-tt.jpg](190343-hair-2026-11-29-v3-short-textured-helmets-tt.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-bare-back.jpg](190343-hair-2026-11-29-v3-side-part-bare-back.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-bare-front.jpg](190343-hair-2026-11-29-v3-side-part-bare-front.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-bare-side.jpg](190343-hair-2026-11-29-v3-side-part-bare-side.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-bare-threeq.jpg](190343-hair-2026-11-29-v3-side-part-bare-threeq.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmet-back.jpg](190343-hair-2026-11-29-v3-side-part-helmet-back.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmet-front.jpg](190343-hair-2026-11-29-v3-side-part-helmet-front.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmet-side.jpg](190343-hair-2026-11-29-v3-side-part-helmet-side.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmet-threeq.jpg](190343-hair-2026-11-29-v3-side-part-helmet-threeq.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmets-aero-road.jpg](190343-hair-2026-11-29-v3-side-part-helmets-aero-road.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmets-light.jpg](190343-hair-2026-11-29-v3-side-part-helmets-light.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmets-road.jpg](190343-hair-2026-11-29-v3-side-part-helmets-road.jpg) |
| 19:03:43 | [190343-hair-2026-11-29-v3-side-part-helmets-tt.jpg](190343-hair-2026-11-29-v3-side-part-helmets-tt.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-bare-back.jpg](190344-hair-2026-11-29-v3-afro-bare-back.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-bare-front.jpg](190344-hair-2026-11-29-v3-afro-bare-front.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-bare-side.jpg](190344-hair-2026-11-29-v3-afro-bare-side.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-bare-threeq.jpg](190344-hair-2026-11-29-v3-afro-bare-threeq.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-helmet-back.jpg](190344-hair-2026-11-29-v3-afro-helmet-back.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-helmet-front.jpg](190344-hair-2026-11-29-v3-afro-helmet-front.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-helmet-side.jpg](190344-hair-2026-11-29-v3-afro-helmet-side.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-afro-helmet-threeq.jpg](190344-hair-2026-11-29-v3-afro-helmet-threeq.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-bare-back.jpg](190344-hair-2026-11-29-v3-short-curly-bare-back.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-bare-side.jpg](190344-hair-2026-11-29-v3-short-curly-bare-side.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-bare-threeq.jpg](190344-hair-2026-11-29-v3-short-curly-bare-threeq.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-helmets-aero-road.jpg](190344-hair-2026-11-29-v3-short-curly-helmets-aero-road.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-helmets-light.jpg](190344-hair-2026-11-29-v3-short-curly-helmets-light.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-helmets-road.jpg](190344-hair-2026-11-29-v3-short-curly-helmets-road.jpg) |
| 19:03:44 | [190344-hair-2026-11-29-v3-short-curly-helmets-tt.jpg](190344-hair-2026-11-29-v3-short-curly-helmets-tt.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-afro-helmets-aero-road.jpg](190345-hair-2026-11-29-v3-afro-helmets-aero-road.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-afro-helmets-light.jpg](190345-hair-2026-11-29-v3-afro-helmets-light.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-afro-helmets-road.jpg](190345-hair-2026-11-29-v3-afro-helmets-road.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-afro-helmets-tt.jpg](190345-hair-2026-11-29-v3-afro-helmets-tt.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-mid-length-helmet-front.jpg](190345-hair-2026-11-29-v3-mid-length-helmet-front.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-mid-length-helmet-side.jpg](190345-hair-2026-11-29-v3-mid-length-helmet-side.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-mid-length-helmet-threeq.jpg](190345-hair-2026-11-29-v3-mid-length-helmet-threeq.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-bare-back.jpg](190345-hair-2026-11-29-v3-pixie-bare-back.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-bare-front.jpg](190345-hair-2026-11-29-v3-pixie-bare-front.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-bare-side.jpg](190345-hair-2026-11-29-v3-pixie-bare-side.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-bare-threeq.jpg](190345-hair-2026-11-29-v3-pixie-bare-threeq.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmet-back.jpg](190345-hair-2026-11-29-v3-pixie-helmet-back.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmet-front.jpg](190345-hair-2026-11-29-v3-pixie-helmet-front.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmet-side.jpg](190345-hair-2026-11-29-v3-pixie-helmet-side.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmet-threeq.jpg](190345-hair-2026-11-29-v3-pixie-helmet-threeq.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmets-aero-road.jpg](190345-hair-2026-11-29-v3-pixie-helmets-aero-road.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmets-light.jpg](190345-hair-2026-11-29-v3-pixie-helmets-light.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmets-road.jpg](190345-hair-2026-11-29-v3-pixie-helmets-road.jpg) |
| 19:03:45 | [190345-hair-2026-11-29-v3-pixie-helmets-tt.jpg](190345-hair-2026-11-29-v3-pixie-helmets-tt.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-long-curly-helmet-back.jpg](190346-hair-2026-11-29-v3-long-curly-helmet-back.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-long-curly-helmet-front.jpg](190346-hair-2026-11-29-v3-long-curly-helmet-front.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-long-curly-helmet-side.jpg](190346-hair-2026-11-29-v3-long-curly-helmet-side.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-long-curly-helmet-threeq.jpg](190346-hair-2026-11-29-v3-long-curly-helmet-threeq.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-bare-back.jpg](190346-hair-2026-11-29-v3-mid-length-bare-back.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-bare-front.jpg](190346-hair-2026-11-29-v3-mid-length-bare-front.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-bare-side.jpg](190346-hair-2026-11-29-v3-mid-length-bare-side.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-bare-threeq.jpg](190346-hair-2026-11-29-v3-mid-length-bare-threeq.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-helmet-back.jpg](190346-hair-2026-11-29-v3-mid-length-helmet-back.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-helmets-aero-road.jpg](190346-hair-2026-11-29-v3-mid-length-helmets-aero-road.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-helmets-light.jpg](190346-hair-2026-11-29-v3-mid-length-helmets-light.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-helmets-road.jpg](190346-hair-2026-11-29-v3-mid-length-helmets-road.jpg) |
| 19:03:46 | [190346-hair-2026-11-29-v3-mid-length-helmets-tt.jpg](190346-hair-2026-11-29-v3-mid-length-helmets-tt.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-bare-back.jpg](190347-hair-2026-11-29-v3-long-curly-bare-back.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-bare-front.jpg](190347-hair-2026-11-29-v3-long-curly-bare-front.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-bare-side.jpg](190347-hair-2026-11-29-v3-long-curly-bare-side.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-bare-threeq.jpg](190347-hair-2026-11-29-v3-long-curly-bare-threeq.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-helmets-aero-road.jpg](190347-hair-2026-11-29-v3-long-curly-helmets-aero-road.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-helmets-light.jpg](190347-hair-2026-11-29-v3-long-curly-helmets-light.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-helmets-road.jpg](190347-hair-2026-11-29-v3-long-curly-helmets-road.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-long-curly-helmets-tt.jpg](190347-hair-2026-11-29-v3-long-curly-helmets-tt.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-low-ponytail-helmet-front.jpg](190347-hair-2026-11-29-v3-low-ponytail-helmet-front.jpg) |
| 19:03:47 | [190347-hair-2026-11-29-v3-low-ponytail-helmet-threeq.jpg](190347-hair-2026-11-29-v3-low-ponytail-helmet-threeq.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-bare-back.jpg](190348-hair-2026-11-29-v3-low-ponytail-bare-back.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-bare-front.jpg](190348-hair-2026-11-29-v3-low-ponytail-bare-front.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-bare-side.jpg](190348-hair-2026-11-29-v3-low-ponytail-bare-side.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-bare-threeq.jpg](190348-hair-2026-11-29-v3-low-ponytail-bare-threeq.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmet-back.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmet-back.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmet-side.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmet-side.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmets-aero-road.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmets-aero-road.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmets-light.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmets-light.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmets-road.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmets-road.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-low-ponytail-helmets-tt.jpg](190348-hair-2026-11-29-v3-low-ponytail-helmets-tt.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-bare-back.jpg](190348-hair-2026-11-29-v3-single-braid-bare-back.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-bare-front.jpg](190348-hair-2026-11-29-v3-single-braid-bare-front.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-bare-side.jpg](190348-hair-2026-11-29-v3-single-braid-bare-side.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-bare-threeq.jpg](190348-hair-2026-11-29-v3-single-braid-bare-threeq.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmet-back.jpg](190348-hair-2026-11-29-v3-single-braid-helmet-back.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmet-front.jpg](190348-hair-2026-11-29-v3-single-braid-helmet-front.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmet-side.jpg](190348-hair-2026-11-29-v3-single-braid-helmet-side.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmet-threeq.jpg](190348-hair-2026-11-29-v3-single-braid-helmet-threeq.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmets-light.jpg](190348-hair-2026-11-29-v3-single-braid-helmets-light.jpg) |
| 19:03:48 | [190348-hair-2026-11-29-v3-single-braid-helmets-road.jpg](190348-hair-2026-11-29-v3-single-braid-helmets-road.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-low-bun-helmet-back.jpg](190349-hair-2026-11-29-v3-low-bun-helmet-back.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-low-bun-helmet-front.jpg](190349-hair-2026-11-29-v3-low-bun-helmet-front.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-low-bun-helmet-side.jpg](190349-hair-2026-11-29-v3-low-bun-helmet-side.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-low-bun-helmet-threeq.jpg](190349-hair-2026-11-29-v3-low-bun-helmet-threeq.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-single-braid-helmets-aero-road.jpg](190349-hair-2026-11-29-v3-single-braid-helmets-aero-road.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-single-braid-helmets-tt.jpg](190349-hair-2026-11-29-v3-single-braid-helmets-tt.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-bare-back.jpg](190349-hair-2026-11-29-v3-two-braids-bare-back.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-bare-front.jpg](190349-hair-2026-11-29-v3-two-braids-bare-front.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-bare-side.jpg](190349-hair-2026-11-29-v3-two-braids-bare-side.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-bare-threeq.jpg](190349-hair-2026-11-29-v3-two-braids-bare-threeq.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmet-back.jpg](190349-hair-2026-11-29-v3-two-braids-helmet-back.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmet-front.jpg](190349-hair-2026-11-29-v3-two-braids-helmet-front.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmet-side.jpg](190349-hair-2026-11-29-v3-two-braids-helmet-side.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmet-threeq.jpg](190349-hair-2026-11-29-v3-two-braids-helmet-threeq.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmets-aero-road.jpg](190349-hair-2026-11-29-v3-two-braids-helmets-aero-road.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmets-light.jpg](190349-hair-2026-11-29-v3-two-braids-helmets-light.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmets-road.jpg](190349-hair-2026-11-29-v3-two-braids-helmets-road.jpg) |
| 19:03:49 | [190349-hair-2026-11-29-v3-two-braids-helmets-tt.jpg](190349-hair-2026-11-29-v3-two-braids-helmets-tt.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-bare-back.jpg](190350-hair-2026-11-29-v3-locs-tied-back-bare-back.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-bare-front.jpg](190350-hair-2026-11-29-v3-locs-tied-back-bare-front.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-bare-side.jpg](190350-hair-2026-11-29-v3-locs-tied-back-bare-side.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-bare-threeq.jpg](190350-hair-2026-11-29-v3-locs-tied-back-bare-threeq.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmet-back.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmet-back.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmet-front.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmet-front.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmet-side.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmet-side.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmet-threeq.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmet-threeq.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmets-aero-road.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmets-aero-road.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmets-light.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmets-light.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-locs-tied-back-helmets-road.jpg](190350-hair-2026-11-29-v3-locs-tied-back-helmets-road.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-bare-back.jpg](190350-hair-2026-11-29-v3-low-bun-bare-back.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-bare-front.jpg](190350-hair-2026-11-29-v3-low-bun-bare-front.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-bare-side.jpg](190350-hair-2026-11-29-v3-low-bun-bare-side.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-bare-threeq.jpg](190350-hair-2026-11-29-v3-low-bun-bare-threeq.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-helmets-aero-road.jpg](190350-hair-2026-11-29-v3-low-bun-helmets-aero-road.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-helmets-light.jpg](190350-hair-2026-11-29-v3-low-bun-helmets-light.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-helmets-road.jpg](190350-hair-2026-11-29-v3-low-bun-helmets-road.jpg) |
| 19:03:50 | [190350-hair-2026-11-29-v3-low-bun-helmets-tt.jpg](190350-hair-2026-11-29-v3-low-bun-helmets-tt.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-bare-back.jpg](190351-hair-2026-11-29-v3-cornrows-bare-back.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-bare-front.jpg](190351-hair-2026-11-29-v3-cornrows-bare-front.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-bare-side.jpg](190351-hair-2026-11-29-v3-cornrows-bare-side.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-bare-threeq.jpg](190351-hair-2026-11-29-v3-cornrows-bare-threeq.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmet-back.jpg](190351-hair-2026-11-29-v3-cornrows-helmet-back.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmet-front.jpg](190351-hair-2026-11-29-v3-cornrows-helmet-front.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmet-side.jpg](190351-hair-2026-11-29-v3-cornrows-helmet-side.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmet-threeq.jpg](190351-hair-2026-11-29-v3-cornrows-helmet-threeq.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmets-aero-road.jpg](190351-hair-2026-11-29-v3-cornrows-helmets-aero-road.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmets-light.jpg](190351-hair-2026-11-29-v3-cornrows-helmets-light.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmets-road.jpg](190351-hair-2026-11-29-v3-cornrows-helmets-road.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-cornrows-helmets-tt.jpg](190351-hair-2026-11-29-v3-cornrows-helmets-tt.jpg) |
| 19:03:51 | [190351-hair-2026-11-29-v3-locs-tied-back-helmets-tt.jpg](190351-hair-2026-11-29-v3-locs-tied-back-helmets-tt.jpg) |
| 19:18:34 | [191834-8fc44989-shot-ocw.jpg](191834-8fc44989-shot-ocw.jpg) |
| 19:18:43 | [191843-8fc44989-shot-wayland-ocw-wayland.jpg](191843-8fc44989-shot-wayland-ocw-wayland.jpg) |
| 19:25:40 | [192540-web-web-webkit-iphone-faster.png](192540-web-web-webkit-iphone-faster.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-hints.png](192540-web-web-webkit-iphone-hints.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-hold.png](192540-web-web-webkit-iphone-hold.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape-faster.png](192540-web-web-webkit-iphone-landscape-faster.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape-hints.png](192540-web-web-webkit-iphone-landscape-hints.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape-hold.png](192540-web-web-webkit-iphone-landscape-hold.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape-riding.png](192540-web-web-webkit-iphone-landscape-riding.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape-stopped.png](192540-web-web-webkit-iphone-landscape-stopped.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-landscape.png](192540-web-web-webkit-iphone-landscape.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-riding.png](192540-web-web-webkit-iphone-riding.png) |
| 19:25:40 | [192540-web-web-webkit-iphone-stopped.png](192540-web-web-webkit-iphone-stopped.png) |
| 19:25:40 | [192540-web-web-webkit-iphone.png](192540-web-web-webkit-iphone.png) |
| 19:25:40 | [192540-web-web-webkit-layout-android-360x640.png](192540-web-web-webkit-layout-android-360x640.png) |
| 19:25:40 | [192540-web-web-webkit-layout-android-640x360.png](192540-web-web-webkit-layout-android-640x360.png) |
| 19:25:40 | [192540-web-web-webkit-layout-iphone-390x844.png](192540-web-web-webkit-layout-iphone-390x844.png) |
| 19:25:40 | [192540-web-web-webkit-layout-iphone-844x390.png](192540-web-web-webkit-layout-iphone-844x390.png) |
| 19:25:40 | [192540-web-web-webkit-mac.png](192540-web-web-webkit-mac.png) |
| 19:25:40 | [192540-web-web-webkit-world-liechtenstein.png](192540-web-web-webkit-world-liechtenstein.png) |
| 19:31:42 | [193142-5ab7e9c7-shot-ocw.jpg](193142-5ab7e9c7-shot-ocw.jpg) |
| 19:31:51 | [193151-5ab7e9c7-shot-wayland-ocw-wayland.jpg](193151-5ab7e9c7-shot-wayland-ocw-wayland.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-calendar-select.jpg](193814-rebuild-2026-11-28-web-web-calendar-select.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-calendar.jpg](193814-rebuild-2026-11-28-web-web-calendar.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-console.jpg](193814-rebuild-2026-11-28-web-web-console.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-damage-crash.jpg](193814-rebuild-2026-11-28-web-web-damage-crash.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-damage-fresh.jpg](193814-rebuild-2026-11-28-web-web-damage-fresh.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-devices-collapsed.jpg](193814-rebuild-2026-11-28-web-web-devices-collapsed.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-devices-expanded.jpg](193814-rebuild-2026-11-28-web-web-devices-expanded.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-gamepad.jpg](193814-rebuild-2026-11-28-web-web-gamepad.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-gps.jpg](193814-rebuild-2026-11-28-web-web-gps.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-history-delete.jpg](193814-rebuild-2026-11-28-web-web-history-delete.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-history-ride-file.jpg](193814-rebuild-2026-11-28-web-web-history-ride-file.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-history-ride-map.jpg](193814-rebuild-2026-11-28-web-web-history-ride-map.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-hud.jpg](193814-rebuild-2026-11-28-web-web-hud.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-input-mapping-capture.jpg](193814-rebuild-2026-11-28-web-web-input-mapping-capture.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-input-mapping-junctions.jpg](193814-rebuild-2026-11-28-web-web-input-mapping-junctions.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-input-mapping-swapped.jpg](193814-rebuild-2026-11-28-web-web-input-mapping-swapped.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-input-mapping.jpg](193814-rebuild-2026-11-28-web-web-input-mapping.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-join.jpg](193814-rebuild-2026-11-28-web-web-join.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-menu.jpg](193814-rebuild-2026-11-28-web-web-menu.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-photo-preview.jpg](193814-rebuild-2026-11-28-web-web-photo-preview.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-ride.jpg](193814-rebuild-2026-11-28-web-web-ride.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-riders.jpg](193814-rebuild-2026-11-28-web-web-riders.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-settings.jpg](193814-rebuild-2026-11-28-web-web-settings.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-strava-recording-downloaded.jpg](193814-rebuild-2026-11-28-web-web-strava-recording-downloaded.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-strava-recording-saved-to-folder.jpg](193814-rebuild-2026-11-28-web-web-strava-recording-saved-to-folder.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-strava-recording.jpg](193814-rebuild-2026-11-28-web-web-strava-recording.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-strava-row.jpg](193814-rebuild-2026-11-28-web-web-strava-row.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-strava-steps.jpg](193814-rebuild-2026-11-28-web-web-strava-steps.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-touch-hints.jpg](193814-rebuild-2026-11-28-web-web-touch-hints.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-touch-hold.jpg](193814-rebuild-2026-11-28-web-web-touch-hold.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-unicorn-flight.jpg](193814-rebuild-2026-11-28-web-web-unicorn-flight.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-unicorn-inspect.jpg](193814-rebuild-2026-11-28-web-web-unicorn-inspect.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-unicorn-menu.jpg](193814-rebuild-2026-11-28-web-web-unicorn-menu.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-weather.jpg](193814-rebuild-2026-11-28-web-web-weather.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web-workout-map.jpg](193814-rebuild-2026-11-28-web-web-workout-map.jpg) |
| 19:38:14 | [193814-rebuild-2026-11-28-web-web.jpg](193814-rebuild-2026-11-28-web-web.jpg) |
| 19:38:28 | [193828-web-web-webkit-iphone-faster.png](193828-web-web-webkit-iphone-faster.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-hints.png](193828-web-web-webkit-iphone-hints.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-hold.png](193828-web-web-webkit-iphone-hold.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape-faster.png](193828-web-web-webkit-iphone-landscape-faster.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape-hints.png](193828-web-web-webkit-iphone-landscape-hints.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape-hold.png](193828-web-web-webkit-iphone-landscape-hold.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape-riding.png](193828-web-web-webkit-iphone-landscape-riding.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape-stopped.png](193828-web-web-webkit-iphone-landscape-stopped.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-landscape.png](193828-web-web-webkit-iphone-landscape.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-riding.png](193828-web-web-webkit-iphone-riding.png) |
| 19:38:28 | [193828-web-web-webkit-iphone-stopped.png](193828-web-web-webkit-iphone-stopped.png) |
| 19:38:28 | [193828-web-web-webkit-iphone.png](193828-web-web-webkit-iphone.png) |
| 19:38:28 | [193828-web-web-webkit-layout-android-360x640.png](193828-web-web-webkit-layout-android-360x640.png) |
| 19:38:28 | [193828-web-web-webkit-layout-android-640x360.png](193828-web-web-webkit-layout-android-640x360.png) |
| 19:38:28 | [193828-web-web-webkit-layout-iphone-390x844.png](193828-web-web-webkit-layout-iphone-390x844.png) |
| 19:38:28 | [193828-web-web-webkit-layout-iphone-844x390.png](193828-web-web-webkit-layout-iphone-844x390.png) |
| 19:38:28 | [193828-web-web-webkit-mac.png](193828-web-web-webkit-mac.png) |
| 19:38:28 | [193828-web-web-webkit-world-liechtenstein.png](193828-web-web-webkit-world-liechtenstein.png) |
| 19:44:22 | [194422-9a8f5d3d-shot-wayland-face-c-threeq.jpg](194422-9a8f5d3d-shot-wayland-face-c-threeq.jpg) |
| 19:44:32 | [194432-9a8f5d3d-shot-wayland-face-c-side.jpg](194432-9a8f5d3d-shot-wayland-face-c-side.jpg) |
| 19:44:43 | [194443-9a8f5d3d-shot-wayland-face-h-threeq.jpg](194443-9a8f5d3d-shot-wayland-face-h-threeq.jpg) |
| 19:44:53 | [194453-9a8f5d3d-shot-wayland-face-h-side.jpg](194453-9a8f5d3d-shot-wayland-face-h-side.jpg) |
| 19:45:03 | [194503-9a8f5d3d-shot-wayland-face-i-threeq.jpg](194503-9a8f5d3d-shot-wayland-face-i-threeq.jpg) |
| 19:45:14 | [194514-9a8f5d3d-shot-wayland-face-i-side.jpg](194514-9a8f5d3d-shot-wayland-face-i-side.jpg) |
| 19:45:24 | [194524-9a8f5d3d-shot-wayland-face-v3-helmet-road.jpg](194524-9a8f5d3d-shot-wayland-face-v3-helmet-road.jpg) |
| 19:45:34 | [194534-9a8f5d3d-shot-wayland-face-v3-helmet-light.jpg](194534-9a8f5d3d-shot-wayland-face-v3-helmet-light.jpg) |
| 19:45:44 | [194544-9a8f5d3d-shot-wayland-face-v3-helmet-aero.jpg](194544-9a8f5d3d-shot-wayland-face-v3-helmet-aero.jpg) |
| 19:45:55 | [194555-9a8f5d3d-shot-wayland-face-v3-helmet-tt.jpg](194555-9a8f5d3d-shot-wayland-face-v3-helmet-tt.jpg) |
| 19:46:32 | [194632-rebuild-2026-11-28-web-web-world-cached-loading.jpg](194632-rebuild-2026-11-28-web-web-world-cached-loading.jpg) |
| 19:46:32 | [194632-rebuild-2026-11-28-web-web-world-cached.jpg](194632-rebuild-2026-11-28-web-web-world-cached.jpg) |
| 19:46:32 | [194632-rebuild-2026-11-28-web-web-world-first-loading.jpg](194632-rebuild-2026-11-28-web-web-world-first-loading.jpg) |
| 19:46:32 | [194632-rebuild-2026-11-28-web-web-world-teleport.jpg](194632-rebuild-2026-11-28-web-web-world-teleport.jpg) |
| 19:46:32 | [194632-rebuild-2026-11-28-web-web-world.jpg](194632-rebuild-2026-11-28-web-web-world.jpg) |
| 19:53:58 | [195358-rebuild-2026-11-28-web-web-trust-declined.jpg](195358-rebuild-2026-11-28-web-web-trust-declined.jpg) |
| 19:53:58 | [195358-rebuild-2026-11-28-web-web-trust-dialog.jpg](195358-rebuild-2026-11-28-web-web-trust-dialog.jpg) |
| 19:53:58 | [195358-rebuild-2026-11-28-web-web-trust-trusted.jpg](195358-rebuild-2026-11-28-web-web-trust-trusted.jpg) |
| 19:55:56 | [195556-rebuild-2026-11-28-scenes-rebuild-andorra-arcalis-tunnel.jpg](195556-rebuild-2026-11-28-scenes-rebuild-andorra-arcalis-tunnel.jpg) |
| 19:56:09 | [195609-rebuild-2026-11-28-scenes-rebuild-liechtenstein-steg-tunnel.jpg](195609-rebuild-2026-11-28-scenes-rebuild-liechtenstein-steg-tunnel.jpg) |
| 19:56:44 | [195644-rebuild-2026-11-28-scenes-rebuild-tenerife-canary-pines.jpg](195644-rebuild-2026-11-28-scenes-rebuild-tenerife-canary-pines.jpg) |
| 19:57:26 | [195726-rebuild-2026-11-28-scenes-rebuild-blackforest-schauinsland-forest.jpg](195726-rebuild-2026-11-28-scenes-rebuild-blackforest-schauinsland-forest.jpg) |
| 19:58:03 | [195803-rebuild-2026-11-28-scenes-rebuild-blackforest-north-hochstrasse.jpg](195803-rebuild-2026-11-28-scenes-rebuild-blackforest-north-hochstrasse.jpg) |
| 19:58:38 | [195838-rebuild-2026-11-28-scenes-rebuild-blackforest-middle-triberg.jpg](195838-rebuild-2026-11-28-scenes-rebuild-blackforest-middle-triberg.jpg) |
| 20:06:01 | [200601-rebuild-2026-11-28-web-web-world-cached-loading.jpg](200601-rebuild-2026-11-28-web-web-world-cached-loading.jpg) |
| 20:06:01 | [200601-rebuild-2026-11-28-web-web-world-cached.jpg](200601-rebuild-2026-11-28-web-web-world-cached.jpg) |
| 20:06:01 | [200601-rebuild-2026-11-28-web-web-world-first-loading.jpg](200601-rebuild-2026-11-28-web-web-world-first-loading.jpg) |
| 20:06:01 | [200601-rebuild-2026-11-28-web-web-world-teleport.jpg](200601-rebuild-2026-11-28-web-web-world-teleport.jpg) |
| 20:06:01 | [200601-rebuild-2026-11-28-web-web-world.jpg](200601-rebuild-2026-11-28-web-web-world.jpg) |
| 20:13:32 | [201332-rebuild-2026-11-28-web-web-world-cached-loading.jpg](201332-rebuild-2026-11-28-web-web-world-cached-loading.jpg) |
| 20:13:32 | [201332-rebuild-2026-11-28-web-web-world-cached.jpg](201332-rebuild-2026-11-28-web-web-world-cached.jpg) |
| 20:13:32 | [201332-rebuild-2026-11-28-web-web-world-first-loading.jpg](201332-rebuild-2026-11-28-web-web-world-first-loading.jpg) |
| 20:13:32 | [201332-rebuild-2026-11-28-web-web-world-teleport.jpg](201332-rebuild-2026-11-28-web-web-world-teleport.jpg) |
| 20:13:32 | [201332-rebuild-2026-11-28-web-web-world.jpg](201332-rebuild-2026-11-28-web-web-world.jpg) |
| 20:24:08 | [202408-merge-pair-web-webkit-iphone-landscape-riding.png](202408-merge-pair-web-webkit-iphone-landscape-riding.png) |
| 20:32:43 | [203243-merge-pair-web-touch-chromium-phone-controls-shown.png](203243-merge-pair-web-touch-chromium-phone-controls-shown.png) |
| 20:32:43 | [203243-merge-pair-web-touch-chromium-phone-landscape-controls-shown.png](203243-merge-pair-web-touch-chromium-phone-landscape-controls-shown.png) |
| 20:32:43 | [203243-merge-pair-web-touch-chromium-phone-menu.png](203243-merge-pair-web-touch-chromium-phone-menu.png) |
| 20:54:18 | [205418-merge-pair-web-voice-hud-desktop-devices-open.jpg](205418-merge-pair-web-voice-hud-desktop-devices-open.jpg) |
| 20:54:18 | [205418-merge-pair-web-voice-hud-desktop-others.jpg](205418-merge-pair-web-voice-hud-desktop-others.jpg) |
| 20:54:18 | [205418-merge-pair-web-voice-hud-phone-others.jpg](205418-merge-pair-web-voice-hud-phone-others.jpg) |
| 20:54:18 | [205418-merge-pair-web-voice-hud-phone-safe-mic-off.jpg](205418-merge-pair-web-voice-hud-phone-safe-mic-off.jpg) |
| 20:54:18 | [205418-merge-pair-web-voice-hud-phone-speaking.jpg](205418-merge-pair-web-voice-hud-phone-speaking.jpg) |
| 20:57:10 | [205710-merge-pair-f50fd2fc-shot-ocw.jpg](205710-merge-pair-f50fd2fc-shot-ocw.jpg) |
| 20:57:21 | [205721-merge-pair-f50fd2fc-shot-wayland-ocw-wayland.jpg](205721-merge-pair-f50fd2fc-shot-wayland-ocw-wayland.jpg) |
| 23:00:45 | [230045-e87168a2-dirty-shot-wayland-line-twolane-chase.jpg](230045-e87168a2-dirty-shot-wayland-line-twolane-chase.jpg) |
| 23:01:38 | [230138-e87168a2-dirty-shot-wayland-line-twolane-above.jpg](230138-e87168a2-dirty-shot-wayland-line-twolane-above.jpg) |
| 23:02:09 | [230209-e87168a2-dirty-shot-wayland-line-narrow-chase.jpg](230209-e87168a2-dirty-shot-wayland-line-narrow-chase.jpg) |
| 23:02:40 | [230240-e87168a2-dirty-shot-wayland-line-narrow-above.jpg](230240-e87168a2-dirty-shot-wayland-line-narrow-above.jpg) |
| 23:03:35 | [230335-e87168a2-dirty-shot-wayland-line-oneway-chase.jpg](230335-e87168a2-dirty-shot-wayland-line-oneway-chase.jpg) |
| 23:04:32 | [230432-e87168a2-dirty-shot-wayland-line-oneway-above.jpg](230432-e87168a2-dirty-shot-wayland-line-oneway-above.jpg) |
| 23:06:46 | [230646-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg](230646-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg) |
| 23:06:46 | [230646-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4](230646-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4) |
| 23:07:52 | [230752-02477ac6-dirty-shot-wayland-tunnel-lamps-steg.jpg](230752-02477ac6-dirty-shot-wayland-tunnel-lamps-steg.jpg) |
| 23:08:07 | [230807-02477ac6-dirty-shot-wayland-tunnel-lamps-arcalis.jpg](230807-02477ac6-dirty-shot-wayland-tunnel-lamps-arcalis.jpg) |
| 23:08:22 | [230822-02477ac6-dirty-shot-wayland-tunnel-lamps-sant-antoni.jpg](230822-02477ac6-dirty-shot-wayland-tunnel-lamps-sant-antoni.jpg) |
| 23:08:37 | [230837-02477ac6-dirty-shot-wayland-tunnel-lamps-dos-valires.jpg](230837-02477ac6-dirty-shot-wayland-tunnel-lamps-dos-valires.jpg) |
| 23:10:13 | [231013-02477ac6-shot-wayland-tunnel-lamps-steg.jpg](231013-02477ac6-shot-wayland-tunnel-lamps-steg.jpg) |
| 23:10:28 | [231028-02477ac6-shot-wayland-tunnel-lamps-arcalis.jpg](231028-02477ac6-shot-wayland-tunnel-lamps-arcalis.jpg) |
| 23:10:44 | [231044-02477ac6-shot-wayland-tunnel-lamps-sant-antoni.jpg](231044-02477ac6-shot-wayland-tunnel-lamps-sant-antoni.jpg) |
| 23:10:59 | [231059-02477ac6-shot-wayland-tunnel-lamps-dos-valires.jpg](231059-02477ac6-shot-wayland-tunnel-lamps-dos-valires.jpg) |
| 23:11:04 | [231104-e87168a2-dirty-shot-wayland-line-twolane-chase.jpg](231104-e87168a2-dirty-shot-wayland-line-twolane-chase.jpg) |
| 23:11:50 | [231150-e87168a2-dirty-shot-wayland-line-twolane-above.jpg](231150-e87168a2-dirty-shot-wayland-line-twolane-above.jpg) |
| 23:12:19 | [231219-e87168a2-dirty-shot-wayland-line-narrow-chase.jpg](231219-e87168a2-dirty-shot-wayland-line-narrow-chase.jpg) |
| 23:12:48 | [231248-e87168a2-dirty-shot-wayland-line-narrow-above.jpg](231248-e87168a2-dirty-shot-wayland-line-narrow-above.jpg) |
| 23:13:32 | [231332-e87168a2-dirty-shot-wayland-line-oneway-chase.jpg](231332-e87168a2-dirty-shot-wayland-line-oneway-chase.jpg) |
| 23:14:15 | [231415-e87168a2-dirty-shot-wayland-line-oneway-above.jpg](231415-e87168a2-dirty-shot-wayland-line-oneway-above.jpg) |
| 23:15:51 | [231551-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg](231551-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg) |
| 23:15:51 | [231551-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4](231551-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4) |
| 23:16:31 | [231631-scenes-line-overtake-traffic-1280.mp4](231631-scenes-line-overtake-traffic-1280.mp4) |
| 23:18:28 | [231828-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg](231828-e87168a2-dirty-video-wayland-line-overtake-traffic.jpg) |
| 23:18:28 | [231828-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4](231828-e87168a2-dirty-video-wayland-line-overtake-traffic.mp4) |
| 23:26:55 | [232655-smoke-e87168a2-dirty-shot-ocw.jpg](232655-smoke-e87168a2-dirty-shot-ocw.jpg) |
| 23:27:04 | [232704-smoke-e87168a2-dirty-shot-wayland-ocw-wayland.jpg](232704-smoke-e87168a2-dirty-shot-wayland-ocw-wayland.jpg) |
