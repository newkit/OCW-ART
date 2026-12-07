# OCW build diary – day 26, 2026-12-06

69 commits (21 merges), +26903 / −1434 lines, 348 images, 10 videos, 0 sounds.

Private hosting repository: 14 commits, 6 test runs (counts only).

## Commits

| Time | Commit | |
|---|---|---|
| 00:05 | `ae6453a4` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a621af6a56ad5b6ed |
| 00:05 | `230b1f1b` (merge) | Merge W3: road heights from one joint solve per graph block – one height per vertex (I5 fails a build), nothing writes a road height after the solve, the same bits on Linux, macOS and Windows (spec 4.8.10 W3, v8.41) |
| 00:08 | `2e1867cd` (merge) | Merge origin/main into the S-2 branch (spec version 8.42) |
| 00:17 | `235941cb` | W2 (spec 4.8.10): no plan surface over any other road but a bridge or a tunnel |
| 00:22 | `b143c77d` (merge) | Merge S-2: the desktop streams a world over HTTP into a disk cache limited by world.cache_gb, rides on offline in what is cached and turns at its edge, keeps regions for offline rides, downloads a missing world on join; the signed world catalogue, publish-worlds --packages, the preview root trusted by both apps (spec 4.7.4 S-2, 4.7.1 W1, v8.42) |
| 00:25 | `9bf4b7e1` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a1c95c82e01515e3f |
| 00:25 | `47912446` | W2 (spec 4.8.10): the plan's surfaces feed W3's surface_plan; I4 and I14 fail beside I5 |
| 00:25 | `ce427165` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a1c95c82e01515e3f |
| 00:34 | `c3b2ec3e` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ae2059f6cef99699d |
| 00:55 | `15f30d73` | W2 (spec 4.8.10): a path going on from a bridge or a tunnel is never a side path – Balzers' cycleway bridge link is drawn, the rider no longer rides over nothing beside the deck |
| 00:56 | `05e3cfa2` | Regions download from the files site: S-2's HttpRegionSource behind R-2's RegionSource, the Regions page's and the World menu's Download use it (spec 4.7.4 R-2, S-2) |
| 01:02 | `c0f4797e` | W2 (spec 4.8.10): render-layer test – a path going on from a bridge is drawn |
| 01:02 | `fa940f6d` | W2 (spec 4.8.10): Balzers bridge scenes, before / after packages for w2-scenes.sh |
| 01:26 | `d2c7d9b5` | Spec 4.7.4 R-2: downloads from the files site over S-2's HttpRegionSource, make test-regions-http end to end; the test's page shot on Wayland (v8.43) |
| 01:28 | `eb09fcd9` (merge) | Merge: e-mail sign-in is offered at every place a rider signs in – only release 0.2.9's apps lacked it; tests guard it (spec 9.1.1, 9.2 H5, v8.43) |
| 01:46 | `468d441b` | W2 (spec 4.8.10): no plan surface where two arms run beside each other at different heights beyond it (a street on a terrace above the main road) |
| 01:59 | `c526a769` | The one-time sign-in code is built: apps launched from the account page sign in as that page's account (spec 9.2, v8.45) |
| 02:03 | `c2842163` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ae2059f6cef99699d |
| 02:06 | `6f9927d6` (merge) | Merge R-2: World → Download worlds – the region picker's page in both apps beside the globe (R-3), reached from the World menu, with a Download link on each listed world not kept; the ready-made regions, the country › state › Regierungsbezirk › district dropdowns, download / pause / resume / cancel / update / delete; downloads from this computer's packages, else from the files site over S-2's HttpRegionSource, tested end to end against world-builder serve (spec 4.7.4 R-2, v8.44) |
| 02:09 | `c02f7a9b` | W2 (spec 4.8.10): two leaning mouths share the edge between them (a strip between two surfaces no longer folds); the holes probe names where carriageway folds |
| 02:15 | `9f4c6c40` | W2 (spec 4.8.10): after the height solve the plan keeps to the solve's vertices (no surface the solve did not lay its arms onto) |
| 03:28 | `ebc5b38b` | W2 built (spec 4.8.10, v8.43): every junction gets a surface where the junction rules gave none; I4 and I14 fail a build |
| 03:28 | `abab36ce` (merge) | Merge origin/main into W2 (the W2 version row becomes 8.45) |
| 04:08 | `b943094a` | Global grid S-3a: zone frames, grid names, world-builder grid (.ocwtile files, graph blocks), riding from grid files (spec 4.7.4 S-3a) |
| 04:38 | `047152b1` | Spec 4.7.4 S-3a built with the block sizes and the zone frame's accuracy, Q11 (a tile's own parts in its tile file only); a page's grid.json#ZONE is a URL; fmt (v8.46) |
| 04:50 | `261c727c` | A desktop without the public server's world can join it again: the world comes from the public world mirror when neither the join info nor the files site's catalogue offers it, checked to be the server's build before any package byte (spec 4.7.4 S-2 / 4.7.1 W1 as built, 11.6, v8.46) |
| 06:17 | `04519be3` | Withheld art files can be deleted from the files site: deploy-server.sh art-prune MACHINE [--not-in-plan] [--dry-run] removes every file of OCW-ART's withheld.txt (by day and name, in every area) from www/files/art/ and, asked, media/gallery/days files the publish plan does not name; then SHA256SUMS, the indexes and MANIFEST.tsv again (spec 11.6, v8.47) |
| 06:17 | `dc7c3dce` (merge) | Merge art prune: deploy-server.sh art-prune deletes withheld art files from the files site's www/files/art/ (OCW-ART withheld.txt, by day and name in every area; --not-in-plan also media/gallery/days files the publish plan does not name), rewrites SHA256SUMS, the indexes and MANIFEST.tsv; --dry-run lists them (spec 11.6, v8.47) |
| 06:21 | `7adb5b75` | Art project: the growing diary video is paused, only day videos at the end of the day |
| 06:33 | `61b8b4ec` | The browser app's public home is the deploy server: https://ocw.newk.it:44433/ride/, deployed with deploy-server.sh web-deploy (checked by SHA-256 on both sides, switched in one step, web-rollback), served by Caddy with the headers of make web-serve; the account page, the accounts' redirect URIs, the home page, the README, the status page and the desktop's bridge link point there; GitHub Pages stays as a mirror (spec 11.6, 9.2 Q8 (a), 14 Phase 10 B8, v8.48) |
| 06:49 | `e3090eb7` | Spec 4.7.4 S-3a: the browser rides one zone of a grid |
| 07:29 | `aa9d2f27` | deploy-server.sh web-deploy --dry-run: the plan lines before rsync's list (flushed) |
| 07:57 | `88df4113` (merge) | Merge origin/main into W2 (the W2 version row becomes 8.49) |
| 08:08 | `0e16ff34` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ae48b8ec65ce80480 |
| 08:10 | `f9ac72e1` | WIP spec 4.7.4 S-3b: L1 / L2 pyramid, far view, loader, region far view, globe near view |
| 08:20 | `f9426946` (merge) | Merge origin/main into W2 (the W2 version row becomes 8.50) |
| 08:40 | `d2784214` | Spec 4.7.4 S-3b: level-0 ground without land use takes the land cover's class; far.goto, the far-view scenes, clippy |
| 09:32 | `c307b054` | Spec 4.7.4 S-3b: far.goto takes the far view's height where the level-0 tiles are not loaded; far.status counts the wanted tiles here and the held ones |
| 09:32 | `45215d6c` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-af3df90ddc8698abe |
| 09:32 | `4046cc03` | Spec 4.7.4 S-3b built: the L1 / L2 pyramid, the far view in both apps, region downloads with the far view, the globe's near 3D view; new Q12 (fog reach and curvature) (v8.51) |
| 09:39 | `faf3f025` | Spec 4.7.4 S-3b: clippy (collapsible if) |
| 10:22 | `ff3d57c5` | Spec 4.7.4 S-3b: the unicorn flies over the far view (a streamed world's loaded tiles no longer hold it) |
| 10:22 | `97809293` | Spec 4.7.4 S-3b as built: the unicorn's bounds over the far view |
| 11:55 | `872d4f16` | Spec 4.7.4 S-3c: a grid world version is signed and pinned per ride (v8.52) |
| 14:18 | `ccda7f85` | Spec 4.7.4 S-3e: the grid hosted on the files site (publish-grid, rollback-grid, Caddy rules), the catalogue's grid versions, the desktop rides a hosted grid and the session's version (WIP) |
| 14:26 | `0280a4fa` | Spec 4.7.4 S-3d: the incremental world build – osm-changes, the dirty-tile rule, grid-update --verify, lod --update, grid-compare; tile files keep strip edges by stable id |
| 15:10 | `cd245ecc` | Spec 4.7.4 S-3d: only road-height changes touch through-roads; a relation's member-list change counts its changed members; week script tolerates comma decimals |
| 15:13 | `0effe913` | Spec 4.7.4 S-3d: the dirty-tile map clipped, with a readable legend |
| 15:30 | `0ddc7690` | Spec 4.7.4 S-3d: the week script's shot step (a ride over a rebuilt tile of a day's signed version) |
| 15:51 | `1b26b091` | Spec 4.7.4 S-3d: a changed road graph cuts every graph block (they hold the whole graph's numbering; day 5 of the week found it) |
| 15:54 | `25c5e2c2` | Spec 4.7.4 S-3e: the desktop joins the session again on a new connection after loading its grid version (was stuck at Connecting...); test-grid-http without SwiftShader in the browser, a switch to skip the desktop stages |
| 16:26 | `fc4ac48c` | Spec 4.7.4 S-3d as built (v8.53): a grid version built incrementally from the day's OSM changes – a week of Black Forest diffs: 5 – 22 % of the tiles dirty, 0 – 5 tile files changed, none missed; the graph blocks still change daily (Q11 has the numbers) |
| 17:34 | `142ff9a8` | Desktop tests: two Windows flakes made deterministic (bridge port slots, Strava start-up sync) |
| 18:54 | `277bfdc4` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a263fa9f540c9bf4f |
| 19:04 | `0fb49363` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a263fa9f540c9bf4f |
| 19:13 | `8ce4dba6` | Accounts: read an unrouted request's body before the 404 / 405 (Windows ConnectionAborted in photo_wall_in_the_account) |
| 19:33 | `0c98037a` | Accounts tests: the fake mail reader ends a MIME part only at the message's boundary (flaky every_sign_in_page_offers_email_beside_google) |
| 19:33 | `7a9bde49` (merge) | Merge origin/main |
| 20:37 | `d4d267cb` | Spec 4.8.10 Q7 decided (a): a stage W2b with all seven junction leftovers before W4 (v8.55) |
| 20:43 | `d203bd3d` | Spec 4.7.4 Q12 decided: the far view follows the render distance, blended level switches, the Earth's curvature, a 400 km slider with a new level L3 (v8.56) |
| 20:47 | `4155c9a0` | Spec 4.7.4 Q11 decided (a): a grid tile's details only in its tile file, blocks keep the road network (v8.57) |
| 20:52 | `710e1552` | Spec 11.8 planned: the hosting goes to a private repository, the game logic stays public; open Q1 – Q4 (v8.58) |
| 20:57 | `fc5015f8` | Revert "Spec 11.8 planned: the hosting goes to a private repository …" – still in planning (v8.58 withdrawn) |
| 20:59 | `04974a4e` | World build: its own measure of holes on the meshes both apps draw – I14 fails a build on them (spec 4.8.10 W2b (6)) |
| 20:59 | `796de022` (merge) | Merge origin/main |
| 21:59 | `36489029` | Spec 4.7.4 Q11 (a): a grid tile's details only in its tile file, the stream decodes them as the tile arrives (work in progress) |
| 22:31 | `09106bc1` | Spec 4.7.4 Q11 (a) as built: the tiles' details only in the tile files, measured on Liechtenstein and the S-3d week (v8.58) |
| 22:31 | `9f9b1d1f` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ac155a0c7f03ef7ef |
| 22:45 | `aae3b240` | Spec 4.7.4 Q11 (a) as built: the pictures |

## Builds and build servers

395 build/test runs on the build machines, 78.6 h in total, 40 failed; 1440 server samples; cargo compiled 2131 crates in 3.4 h, 18.5 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 2 | 2.3 | 0.0 | 0 | 0.0 | 1 | 100% |
| Win11Builder | 38 | 19.9 | 1.6 | 50 | 1.9 | 19 | 99% |
| leela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| macos | 82 | 4.3 | 0.1 | 270 | 0.1 | 3 | 100% |
| marge | 273 | 52.1 | 1.8 | 1811 | 16.6 | 17 | 100% |

Failed runs:

- 01:59 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick` (exit 101, log `build-log/015923-Win11Builder-1965542.log`)
- 02:58 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul` (exit 255, log `build-log/025844-Win11Builder-2126687.log`)
- 03:43 marge: `bash test-output/grid-debug.sh` (exit 127, log `build-log/034353-marge-2268137.log`)
- 04:04 marge: `echo IyEvdXNyL2Jpbi9lbnYgYmFzaAojIFNjcmF0Y2ggKFMtM2EpOiB0aGUgYnJvd3NlciBhcHAgcml` (exit 1, log `build-log/040458-marge-2337880.log`)
- 04:38 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "test result|FAILED|panicke` (exit 101, log `build-log/043808-Win11Builder-2417127.log`)
- 06:34 marge: `docker run --rm -v "$PWD/target/caddy-check/files/etc/caddy:/c:ro" caddy:2 sh -c` (exit 1, log `build-log/063453-marge-2685469.log`)
- 05:59 Win11Builder: `$env:OCW_AUDIO="off"; cmd /c "cargo test --workspace > w2-wintest.log 2>&1"; "EX` (exit 101, log `build-log/055904-Win11Builder-2586843.log`)
- 06:46 Win11Builder: `cmd /c "cargo test -p ocw-studio --bin ocw-studio a_chain_runs > w2-wintest2.log` (exit 1, log `build-log/064601-Win11Builder-2696694.log`)
- 06:46 Win11Builder: `cmd /c "cargo test -p ocw-studio --bin ocw-studio a_chain_runs > w2-wintest2.log` (exit 1, log `build-log/064624-Win11Builder-2697309.log`)
- 06:31 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "test result|FAILED|panicke` (exit 101, log `build-log/063149-Win11Builder-2681036.log`)
- 07:34 marge: `cargo build --release -p world-builder 2>&1 | grep -E "^(error|warning)|-->" | h` (exit 1, log `build-log/073412-marge-2842227.log`)
- 08:20 marge: `scripts/render-scenes.sh --out test-output/scenes/fv-wayland --world 'li-grid=~/` (exit 1, log `build-log/082041-marge-2938317.log`)
- 09:33 Win11Builder: `$env:OCW_AUDIO="off"; cargo test --workspace 2>&1 | Select-String -Pattern "test` (exit 255, log `build-log/093306-Win11Builder-3154249.log`)
- 11:25 marge: `ls data/pilot 2>/dev/null | head; ls ~/src/OCW/data/pilot | grep -E "liechtenste` (exit 2, log `build-log/112533-marge-3415095.log`)
- 11:32 marge: `V=data/grid-test/li/grid/test-li; S=$HOME/src/OCW/data/far-sources; WB=target/re` (exit 1, log `build-log/113226-marge-3422535.log`)
- 11:55 macos: `cargo test -q --no-fail-fast -p ocw-world -p ocw-worldstore -p ocw-protocol -p o` (exit 1, log `build-log/115547-macos-3447127.log`)
- 12:20 Win11Builder: `cargo test -q --workspace --no-fail-fast 2>&1 | Select-String -Pattern "FAILED",` (exit 255, log `build-log/122009-Win11Builder-3516813.log`)
- 13:23 Win11Builder: `$o = cargo test -q --workspace --no-fail-fast 2>&1 | Out-String -Stream; $r = $o` (exit 101, log `build-log/132359-Win11Builder-3624500.log`)
- 13:57 Win11Builder: `cargo test -p ocw-accounts --test workshop unrouted 2>&1 | Select-Object -Last 1` (exit 101, log `build-log/135745-Win11Builder-3712554.log`)
- 14:10 marge: `scripts/test-grid-http.sh` (exit 127, log `build-log/141025-marge-3773195.log`)
- 14:15 marge: `scripts/test-grid-http.sh` (exit 141, log `build-log/141528-marge-3779413.log`)
- 13:54 marge: `scripts/grid-incremental-week.sh package 0 && scripts/grid-incremental-week.sh p` (exit 143, log `build-log/135421-marge-3708141.log`)
- 14:18 marge: `scripts/test-grid-http.sh` (exit 1, log `build-log/141845-marge-3783688.log`)
- 14:50 marge: `scripts/grid-incremental-week.sh base && scripts/grid-incremental-week.sh day 1` (exit 1, log `build-log/145052-marge-3820137.log`)
- 14:19 marge: `scripts/test-grid-http.sh` (exit 1, log `build-log/141919-marge-3784659.log`)
- 15:16 Win11Builder: `cargo test -q --workspace 2>&1 | Select-String -Pattern "test result|FAILED|pani` (exit 101, log `build-log/151639-Win11Builder-3894527.log`)
- 14:17 marge: `scripts/grid-incremental-week.sh week && scripts/grid-incremental-week.sh determ` (exit 123, log `build-log/141738-marge-3782291.log`)
- 16:14 Win11Builder: `cargo test -q --workspace --no-fail-fast 2>&1 | Select-String -Pattern "test res` (exit 255, log `build-log/161420-Win11Builder-4002991.log`)
- 16:32 Win11Builder: `$r = cargo test -q --workspace --no-fail-fast 2>&1 | Out-String; $code = $LASTEX` (exit 101, log `build-log/163257-Win11Builder-4022953.log`)
- 16:26 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick` (exit 101, log `build-log/162642-Win11Builder-4016428.log`)
- 17:25 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul` (exit 255, log `build-log/172515-Win11Builder-4171424.log`)
- 19:13 Win11Builder: `cargo test -p ocw-accounts --test email --no-run 2>&1 | Out-Null; $exe = (Get-Ch` (exit 101, log `build-log/191319-Win11Builder-229218.log`)
- 19:20 Win11Builder: `$tw = { (netstat -an -p tcp | Select-String "WARTEND").Count }; "TW before: $(& ` (exit 255, log `build-log/192040-Win11Builder-237259.log`)
- 21:57 marge: `source ~/.cargo/env; set -e; cargo build --release -p world-builder 2>&1 | tail ` (exit 1, log `build-log/215727-marge-516785.log`)
- 22:34 marge: `chmod +x q12-scenes.sh; source ~/.cargo/env; cargo build -q --release -p ocw-des` (exit 127, log `build-log/223434-marge-632300.log`)
- 23:10 macos: `OCW_W2B_DEBUG=254,97,55,1172 cargo run -q --release -p ocw-worldgen --example pl` (exit 1, log `build-log/231044-macos-715943.log`)
- 23:55 macos: `scripts/w2b-measure.sh ad` (exit 101, log `build-log/235522-macos-832291.log`)
- 22:45 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^error|test result|FAILED|` (exit 255, log `build-log/224516-Win11Builder-665728.log`)
- 23:34 marge: `scripts/w2b-measure.sh li ad` (exit 101, log `build-log/233438-marge-806762.log`)
- 23:17 Weela: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul` (exit 255, log `build-log/231744-Weela-786134.log`)

Longest runs:

- 126 min on marge: `scripts/grid-incremental-week.sh week && scripts/grid-incremental-week.sh determ`
- 118 min on Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^test result|FAILED|panick`
- 93 min on Win11Builder: `cargo test --workspace 2>&1 | Select-Object -Last 40; "EXIT=$LASTEXITCODE"`
- 83 min on Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "^error|test result|FAILED|`
- 79 min on marge: `scripts/test-grid-http.sh`

## Token usage

1.16 B tokens in 5,274 model messages (output 3.1 M, cache reads 1.12 B, cache writes 29.0 M, uncached input 11 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 674.3 M | 1.9 M | 3,032 |
| Build, release & infra | 178.8 M | 527 k | 935 |
| Multiplayer & server | 174.3 M | 426 k | 733 |
| Riders & bikes | 83.3 M | 196 k | 395 |
| Planning & spec | 44.3 M | 51 k | 174 |
| Art project | 876 k | 2 k | 5 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: S-3b: LOD pyramid and far view | Other | 108.7 M | 337 k |
| agent: Q12: far view follows render distance | Other | 86.1 M | 251 k |
| agent: Split server/accounts to private repo | Multiplayer & server | 85.5 M | 223 k |
| agent: S-3c: manifests, cache, version pin | Build, release & infra | 84.3 M | 225 k |
| agent: W2b-B: clearance, seams, holes | Other | 82.5 M | 197 k |
| agent: S-3a: the global tile grid | Other | 78.0 M | 283 k |
| agent: W2b-A: junction surfaces | Other | 74.6 M | 236 k |
| agent: S-3e: hosting the grid | Other | 74.6 M | 188 k |
| agent: W2: road surface model | Riders & bikes | 74.5 M | 152 k |
| agent: Q11: details only in tiles | Other | 72.6 M | 206 k |
| agent: S-3d: incremental grid build | Build, release & infra | 70.6 M | 211 k |
| agent: Fix joining the hosted server | Multiplayer & server | 44.2 M | 80 k |
| agent: Browser launch uses signed-in account | Planning & spec | 40.8 M | 41 k |
| agent: Browser app on the deploy server | Multiplayer & server | 39.0 M | 90 k |
| agent: R-2: region dropdowns and page | Other | 31.6 M | 57 k |
| agent: Art days 23 and 24 | Other | 26.4 M | 38 k |
| agent: E-mail sign-in shown everywhere | Other | 15.3 M | 19 k |
| agent: Fix two Windows test flakes | Build, release & infra | 11.2 M | 39 k |
| coordination: yes, resume. #never stop jobs unless I explicitly say so. but not from this "Req… | Other | 10.6 M | 33 k |
| agent: Fix Windows accounts test failure | Build, release & infra | 9.8 M | 41 k |
| coordination: what happend if the rider approsches a region where no tiles sre, either bc the … | Riders & bikes | 8.7 M | 44 k |
| agent: W3: joint height solve | Other | 4.9 M | 8 k |
| agent: S-2: streaming over HTTP + W1 | Other | 2.7 M | 9 k |
| agent: Prune withheld art from files server | Multiplayer & server | 2.5 M | 21 k |
| coordination: deploy, delete garbled files, backup: u need mecsetting a key for that, no? | Build, release & infra | 1.8 M | 5 k |
| coordination: does weela have no git repo access via key? what will be in git history ofter th… | Planning & spec | 1.7 M | 2 k |
| coordination: do the split as proposed. | Other | 1.3 M | 7 k |
| coordination: The reason. : A different licence or access (for example keeping the hosting cod… | Build, release & infra | 1.1 M | 6 k |
| coordination: Q12: yes, as proposed with one little question: what would be a correct range fo… | Planning & spec | 1.0 M | 7 k |
| coordination: 4.8.10 Q7: elaborate, 4.7.4 Q11: elaborate | Other | 934 k | 5 k |
| coordination: art project: pause updating the entire video for now, only day videos. | Art project | 876 k | 2 k |
| coordination: planning: i would like to move to ocw-server to its own repository. would that b… | Multiplayer & server | 866 k | 3 k |
| coordination: 4.8.10 Q7: a | Other | 794 k | 6 k |
| coordination: where to put/create the age1 key?rebuilt the browser app, deploy to gh and ocw d… | Multiplayer & server | 722 k | 4 k |
| coordination: to carve out the account page too, what would be required? would carvong out bot… | Other | 702 k | 3 k |
| coordination: dont, revert the push, its still in planning | Planning & spec | 686 k | 2 k |
| coordination: Q11: a | Other | 641 k | 3 k |
| coordination: i've created the private repo newkit/ocw-server for the server and the account. … | Multiplayer & server | 481 k | 1 k |
| coordination: both in one repo is fine? could cou also carve out the relevent sections in the … | Multiplayer & server | 477 k | 3 k |
| coordination: whats the difference begween the plain server and the one aplit into a seperate … | Multiplayer & server | 462 k | 2 k |

## CO2 footprint (estimate)

**≈ 26 kg CO2e (3.9–163)** – about as much as 2,560 hours of a laptop. 69 kWh (15–362). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 64 | 25 | 2.9–159 |
| Build machines and coordinator | 5.3 | 1.8 | 0.97–3.5 |
| **Total** | 69 | 26 | 3.9–163 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Weela | 2.3 busy | 0.18 | 0.063 |
| Win11Builder | 14.7 busy | 1.9 | 0.66 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| macos | 3.6 busy | 0.11 | 0.038 |
| marge | 16.6 busy | 2.5 | 0.85 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 14 (1.4–91) |
| Multiplayer & server | 4.0 (0.52–25) |
| Build, release & infra | 3.8 (0.45–25) |
| Riders & bikes | 1.8 (0.22–12) |
| Planning & spec | 1.4 (0.26–7.4) |
| Art project | 0.016 (0.001–0.11) |

## Prompts

22 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 06:11 | deploy, delete garbled files, backup: u need mecsetting a key for that, no? |
| 06:20 | art project: pause updating the entire video for now, only day videos. |
| 06:22 | where to put/create the age1 key?rebuilt the browser app, deploy to gh and ocw deploy server. use the deploy server now as default. |
| 06:23 | is the map built done? |
| 06:23 | imesn the tiling stream? |
| 06:28 | what happend if the rider approsches a region where no tiles sre, either bc the do not exist or ste not doenloaded due to network issues? |
| 20:28 | 4.8.10 Q7: elaborate, 4.7.4 Q11: elaborate |
| 20:36 | 4.8.10 Q7: a |
| 20:38 | 4.7.4 Q11:  why do we need blocks? couldnt we do all with tiles? |
| 20:42 | Q12: yes, as proposed with one little question: what would be a correct range for the static render distance slider? 60 km seems to low |
| 20:46 | Q11: a |
| 20:47 | planning: i would like to move to ocw-server to its own repository. would that be possible or are there many dependencies? |
| 20:51 | The reason. : A different licence or access (for example keeping the hosting code private): (a), with accounts and deploy moving too. |
| 20:57 | dont, revert the push, its still in planning |
| 21:04 | whats the difference begween the plain server and the one aplit into a seperate repo |
| 21:29 | to carve out the account page too, what would be required? would carvong out both and changeing the license be possible? |
| 21:35 | both in one repo is fine? could cou also carve out the relevent sections in the spec? i also want to remove the carved out code ( server and |
| 21:43 | i've created the private repo newkit/ocw-server for the server and the account. i think recreating the git hashes is too much risk and work. |
| 21:46 | does weela have no git repo access via key? what will be in git history ofter the switch as planned currently? |
| 21:49 | so is the history in OCW gone after the split ? does the code still exist in the older repo? |
| 21:51 | whats the implication of the history rewrite? |
| 21:53 | do the split as proposed. |

## Features

17 spec versions added, 8 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 8.42 | The desktop streams a world from a files site into a cache on disk, rides on offline in w… | 01:28 `eb09fcd9` (merge) | ok at 01:40, 2 suites, 1 passed, 0 failed (commit) |
| 8.43 | E-mail sign-in is offered at every place a rider signs in | 01:28 `eb09fcd9` (merge) | ok at 01:40, 2 suites, 1 passed, 0 failed (commit) |
| 8.44 | World → Download worlds is built | 02:06 `6f9927d6` (merge) | ok at 03:54 (commit) |
| 8.45 | The one-time sign-in code is built | 01:59 `c526a769` | – |
| 8.46 | A desktop without the public server's world can join it again | 04:50 `261c727c` | – |
| 8.47 | Withheld art files can be deleted from the files site | 06:17 `dc7c3dce` (merge) | – |
| 8.48 | The global grid's first part is built | 04:38 `047152b1` | – |
| 8.49 | The browser app's public home is the deploy server | 09:32 `45215d6c` (merge) | ok at 03:14, 1 suites, 1 passed, 0 failed (branch) |
| 8.50 | Every junction gets a surface where the junction rules gave none | 09:32 `45215d6c` (merge) | ok at 03:14, 1 suites, 1 passed, 0 failed (branch) |
| 8.51 | The far view comes from the global grid's L1 / L2 pyramid | 09:32 `4046cc03` | – |
| 8.52 | A grid world version is signed and pinned per ride | 11:55 `872d4f16` | – |
| 8.53 | The global grid is hosted on the files site and published with deploy-server.sh publish-g… | 19:33 `7a9bde49` (merge) | ok at 19:33, 7 suites, 159 passed, 0 failed (commit) |
| 8.54 | A grid world version is built incrementally from the day's OSM changes | 19:33 `7a9bde49` (merge) | ok at 19:33, 7 suites, 159 passed, 0 failed (commit) |
| 8.55 | A stage W2b before W4 fixes all of W2's junction leftovers | 20:37 `d4d267cb` | – |
| 8.56 | The far view follows the render distance, the detail levels blend without a visible line,… | 20:43 `d203bd3d` | – |
| 8.57 | A grid tile's details live only in its tile file | 20:47 `4155c9a0` | – |
| 8.58 | The hosted server's extras, the accounts service and the deploy kit are developed in a pr… | 22:25 `f224b99c` | – |

## Agent jobs

22 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| 4.8.10 W3 joint height solve | a621af6a | 00:15 | 00:15 | reported |  |  |
| S-2: worlds over HTTP, disk cache, offline edge, regions; 4.7.1 W1 | a8b28450 | 00:22 | 00:29 | reported |  | `b143c77d` |
| Art days 23-25 | acb48699 | 01:18 | 01:18 | reported |  |  |
| E-mail sign-in everywhere a rider signs in | aa61235c | 01:29 | 01:34 | reported |  | `eb09fcd9` |
| R-2: World → Download worlds (region picker page, downloads over HTTP) | ae2059f6 | 02:06 | 02:16 | reported |  | `6f9927d6` |
| S-3a global grid | a2d5ec1e | 02:17 | 07:09 | reported |  | `b943094a 047152b1 e3090eb7` |
| One-time sign-in code from the account page | a4e556ba | 03:43 | 04:03 | reported |  | `c526a769` |
| Fix joining the hosted server on the deploy server | ae47329d | 04:51 | 04:58 | reported |  |  |
| art prune | a09a1c6f | 06:13 | 06:17 | reported |  |  |
| browser app on deploy server | ae48b8ec | 06:23 | 08:36 | reported |  | `61b8b4ec aa9d2f27 0e16ff34` |
| S-3b LOD pyramid | af3df90d | 07:09 | 10:45 | reported |  | `97809293` |
| W2 road surface plan (spec 4.8.10) | a1c95c82 | 08:20 | 08:29 | reported |  | `f9426946` |
| S-3c | a754ffd2 | 10:45 | 13:45 | reported |  |  |
| S-3e | a286218e | 13:45 | 17:19 | reported |  |  |
| S-3d | a263fa9f | 13:45 | 19:12 | reported |  | `0fb49363` |
| win-accounts-test | a23d6111 | 13:46 | 19:39 | merged |  | `8ce4dba6,0c98037a` |
| win-flakes | a893f81b | 17:19 | 19:01 | merged |  |  |
| W2b-B | ad9eb25f | 20:37 |  | started |  |  |
| W2b-A | a3e45944 | 20:37 |  | started |  |  |
| Q12-far-view | aadd275b | 20:44 |  | started |  |  |
| Q11-tile-details | ac155a0c | 20:47 |  | started |  |  |
| server-split | a0f53e6d | 21:54 |  | started |  |  |

## Incidents

64 collected (disk-full 1, janitor-delete 39, machine-offline 10, machine-online 9, runs-failed 1, unit-failed 4), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:12 | janitor-delete | macos | janitor delete OCW-worktree-agent-a621af6a56ad5b6ed/target (6.3 GB) |
| 00:12 | janitor-delete | Weela | janitor delete OCW-worktree-agent-a621af6a56ad5b6ed/target (1.8 GB) |
| 00:12 | janitor-delete | marge | janitor delete OCW-worktree-agent-a621af6a56ad5b6ed/target (45.3 GB) |
| 00:14 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a621af6a56ad5b6ed/target (20.8 GB) |
| 00:26 | janitor-delete | macos | janitor delete OCW-worktree-agent-a8b28450e9380dd55/target (21.6 GB) |
| 00:26 | janitor-delete | marge | janitor delete OCW-worktree-agent-a8b28450e9380dd55/target (96.8 GB) |
| 00:28 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a8b28450e9380dd55/target (20.1 GB) |
| 01:32 | janitor-delete | macos | janitor delete OCW-worktree-agent-aa61235c36dc6b328/target (3.9 GB) |
| 01:32 | janitor-delete | marge | janitor delete OCW-worktree-agent-aa61235c36dc6b328/target (50.7 GB) |
| 01:33 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-aa61235c36dc6b328/target (20.7 GB) |
| 02:10 | janitor-delete | macos | janitor delete OCW-worktree-agent-ae2059f6cef99699d/target (26.0 GB) |
| 02:10 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae2059f6cef99699d/target (121.9 GB) |
| 02:13 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae2059f6cef99699d/target (33.3 GB) |
| 03:31 | disk-full | Win11Builder | disk C: on Win11Builder at 92 % |
| 03:52 | janitor-delete | marge | janitor delete OCW-worktree-agent-a4e556ba160de8a4d/target (85.4 GB) |
| 04:53 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae47329d6e873d393/target (63.3 GB) |
| 05:29 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:39 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 06:55 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 06:56 | machine-online | Win11Builder | Win11Builder back online |
| 07:05 | janitor-delete | macos | janitor delete OCW-worktree-agent-a2d5ec1eece432551/target (10.5 GB) |
| 07:05 | janitor-delete | marge | janitor delete OCW-worktree-agent-a2d5ec1eece432551/target (62.0 GB) |
| 07:08 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a2d5ec1eece432551/target (27.8 GB) |
| 07:15 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:16 | machine-online | Win11Builder | Win11Builder back online |
| 07:17 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:18 | machine-online | Win11Builder | Win11Builder back online |
| 07:23 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:24 | machine-online | Win11Builder | Win11Builder back online |
| 08:27 | janitor-delete | macos | janitor delete OCW-worktree-agent-a1c95c82e01515e3f/target (8.5 GB) |
| 08:27 | janitor-delete | Weela | janitor delete OCW-worktree-agent-a1c95c82e01515e3f/target (7.8 GB) |
| 08:27 | janitor-delete | marge | janitor delete OCW-worktree-agent-a1c95c82e01515e3f/target (81.2 GB) |
| 08:28 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a1c95c82e01515e3f/target (21.0 GB) |
| 08:30 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae48b8ec65ce80480/target (57.0 GB) |
| 08:32 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae48b8ec65ce80480/target (21.0 GB) |
| 10:42 | janitor-delete | macos | janitor delete OCW-worktree-agent-af3df90ddc8698abe/target (9.2 GB) |
| 10:42 | janitor-delete | marge | janitor delete OCW-worktree-agent-af3df90ddc8698abe/target (79.7 GB) |
| 10:43 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-af3df90ddc8698abe/target (21.2 GB) |
| 13:42 | janitor-delete | macos | janitor delete OCW-worktree-agent-a754ffd25e2d5ff4d/target (12.6 GB) |
| 13:43 | janitor-delete | marge | janitor delete OCW-worktree-agent-a754ffd25e2d5ff4d/target (77.1 GB) |
| 13:44 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a754ffd25e2d5ff4d/target (21.3 GB) |
| 17:04 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:05 | machine-online | Win11Builder | Win11Builder back online |
| 17:07 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 17:09 | machine-online | Win11Builder | Win11Builder back online |
| 17:14 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 17:15 | janitor-delete | macos | janitor delete OCW-worktree-agent-a286218e35f197993/target (3.8 GB) |
| 17:15 | machine-online | Win11Builder | Win11Builder back online |
| 17:15 | janitor-delete | marge | janitor delete OCW-worktree-agent-a286218e35f197993/target (67.5 GB) |
| 17:17 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:18 | machine-online | Win11Builder | Win11Builder back online |
| 19:00 | janitor-delete | marge | janitor delete OCW-worktree-agent-a893f81bce2d7d588/target (11.6 GB) |
| 19:01 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a893f81bce2d7d588/target (9.6 GB) |
| 19:07 | janitor-delete | macos | janitor delete OCW-worktree-agent-a263fa9f540c9bf4f/target (9.5 GB) |
| 19:07 | janitor-delete | marge | janitor delete OCW-worktree-agent-a263fa9f540c9bf4f/target (41.5 GB) |
| 19:08 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a263fa9f540c9bf4f/target (21.4 GB) |
| 19:38 | janitor-delete | marge | janitor delete OCW-worktree-agent-a23d61116db014e21/target (4.7 GB) |
| 19:39 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a23d61116db014e21/target (4.5 GB) |
| 21:23 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |

## Media

| Time | File |
|---|---|
| 00:08:09 | [000809-join-preview-together.jpg](000809-join-preview-together.jpg) |
| 00:16:07 | [001607-join-preview-together.jpg](001607-join-preview-together.jpg) |
| 00:18:50 | [001850-both-desktop.jpg](001850-both-desktop.jpg) |
| 00:34:56 | [003456-cdf79471-shot-regions-world-entry.jpg](003456-cdf79471-shot-regions-world-entry.jpg) |
| 00:35:12 | [003512-join-noworld-desktop.jpg](003512-join-noworld-desktop.jpg) |
| 00:36:07 | [003607-cdf79471-shot-regions-world-download.jpg](003607-cdf79471-shot-regions-world-download.jpg) |
| 00:37:06 | [003706-cdf79471-shot-regions-district.jpg](003706-cdf79471-shot-regions-district.jpg) |
| 00:38:13 | [003813-cdf79471-shot-regions-downloading.jpg](003813-cdf79471-shot-regions-downloading.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-district.jpg](003934-web-regions-web-regions-web-regions-district.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-dropdown.jpg](003934-web-regions-web-regions-web-regions-dropdown.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-phone.jpg](003934-web-regions-web-regions-web-regions-phone.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-pick.jpg](003934-web-regions-web-regions-web-regions-pick.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-ready.jpg](003934-web-regions-web-regions-web-regions-ready.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-regions.jpg](003934-web-regions-web-regions-web-regions-regions.jpg) |
| 00:39:34 | [003934-web-regions-web-regions-web-regions-world.jpg](003934-web-regions-web-regions-web-regions-world.jpg) |
| 01:24:40 | [012440-05e3cfa2-shot-regions-page-x11.jpg](012440-05e3cfa2-shot-regions-page-x11.jpg) |
| 01:24:56 | [012456-05e3cfa2-shot-wayland-regions-download-page-wayland.jpg](012456-05e3cfa2-shot-wayland-regions-download-page-wayland.jpg) |
| 01:25:49 | [012549-05e3cfa2-shot-ride-from-region-x11.jpg](012549-05e3cfa2-shot-ride-from-region-x11.jpg) |
| 01:34:01 | [013401-d2c7d9b5-shot-wayland-regions-page-wayland.jpg](013401-d2c7d9b5-shot-wayland-regions-page-wayland.jpg) |
| 01:34:41 | [013441-d2c7d9b5-shot-regions-download-page-x11.jpg](013441-d2c7d9b5-shot-regions-download-page-x11.jpg) |
| 01:35:32 | [013532-d2c7d9b5-shot-ride-from-region-x11.jpg](013532-d2c7d9b5-shot-ride-from-region-x11.jpg) |
| 01:52:14 | [015214-join-preview-together.jpg](015214-join-preview-together.jpg) |
| 01:57:37 | [015737-account-launch-01-account-ada.jpg](015737-account-launch-01-account-ada.jpg) |
| 01:57:37 | [015737-account-launch-02-app-ada.jpg](015737-account-launch-02-app-ada.jpg) |
| 01:57:37 | [015737-account-launch-03-account-bea.jpg](015737-account-launch-03-account-bea.jpg) |
| 01:57:37 | [015737-account-launch-04-before-app-ada-on-bea-page.jpg](015737-account-launch-04-before-app-ada-on-bea-page.jpg) |
| 01:57:37 | [015737-account-launch-05-after-app-bea.jpg](015737-account-launch-05-after-app-bea.jpg) |
| 01:57:37 | [015737-account-launch-06-used-code-refused.jpg](015737-account-launch-06-used-code-refused.jpg) |
| 01:57:37 | [015737-account-launch-07-workshop-bea.jpg](015737-account-launch-07-workshop-bea.jpg) |
| 01:57:37 | [015737-account-launch-08-account-kiosk-code.jpg](015737-account-launch-08-account-kiosk-code.jpg) |
| 01:57:37 | [015737-account-launch-09-app-code-typed.jpg](015737-account-launch-09-app-code-typed.jpg) |
| 01:57:37 | [015737-account-launch-10-app-kiosk-bea.jpg](015737-account-launch-10-app-kiosk-bea.jpg) |
| 02:06:14 | [020614-join-ask-desktop.jpg](020614-join-ask-desktop.jpg) |
| 02:15:04 | [021504-join-preview-together.jpg](021504-join-preview-together.jpg) |
| 02:15:50 | [021550-account-workshop-01-login-desktop.jpg](021550-account-workshop-01-login-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-01-login-phone.jpg](021550-account-workshop-01-login-phone.jpg) |
| 02:15:50 | [021550-account-workshop-02-account-desktop.jpg](021550-account-workshop-02-account-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-02-account-phone.jpg](021550-account-workshop-02-account-phone.jpg) |
| 02:15:50 | [021550-account-workshop-02b-portrait-light-desktop.jpg](021550-account-workshop-02b-portrait-light-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-02b-portrait-light-phone.jpg](021550-account-workshop-02b-portrait-light-phone.jpg) |
| 02:15:50 | [021550-account-workshop-02c-portrait-dark-desktop.jpg](021550-account-workshop-02c-portrait-dark-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-02c-portrait-dark-phone.jpg](021550-account-workshop-02c-portrait-dark-phone.jpg) |
| 02:15:50 | [021550-account-workshop-04-workshop-desktop.jpg](021550-account-workshop-04-workshop-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-04-workshop-phone.jpg](021550-account-workshop-04-workshop-phone.jpg) |
| 02:15:50 | [021550-account-workshop-04a-first-uncovered-frame-phone.jpg](021550-account-workshop-04a-first-uncovered-frame-phone.jpg) |
| 02:15:50 | [021550-account-workshop-05-account-bikes-desktop.jpg](021550-account-workshop-05-account-bikes-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-05-account-bikes-phone.jpg](021550-account-workshop-05-account-bikes-phone.jpg) |
| 02:15:50 | [021550-account-workshop-06-mirror-desktop.jpg](021550-account-workshop-06-mirror-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-06-mirror-phone.jpg](021550-account-workshop-06-mirror-phone.jpg) |
| 02:15:50 | [021550-account-workshop-06b-mirror-torso-desktop.jpg](021550-account-workshop-06b-mirror-torso-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-06c-mirror-designs-desktop.jpg](021550-account-workshop-06c-mirror-designs-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-06d-mirror-legs-tap-desktop.jpg](021550-account-workshop-06d-mirror-legs-tap-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-07-mirror-jersey-desktop.jpg](021550-account-workshop-07-mirror-jersey-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-08-account-after-desktop.jpg](021550-account-workshop-08-account-after-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-08-account-after-phone.jpg](021550-account-workshop-08-account-after-phone.jpg) |
| 02:15:50 | [021550-account-workshop-09-phone-mirror-torso-desktop.jpg](021550-account-workshop-09-phone-mirror-torso-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-09-portrait-after-change-desktop.jpg](021550-account-workshop-09-portrait-after-change-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-10-conflict-desktop.jpg](021550-account-workshop-10-conflict-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-10-phone-mirror-shorts-desktop.jpg](021550-account-workshop-10-phone-mirror-shorts-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-11-phone-workshop-desktop.jpg](021550-account-workshop-11-phone-workshop-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-12-phone-dress-markers-desktop.jpg](021550-account-workshop-12-phone-dress-markers-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-13-phone-room-one-back-desktop.jpg](021550-account-workshop-13-phone-room-one-back-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-14-phone-photo-wall-desktop.jpg](021550-account-workshop-14-phone-photo-wall-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-14a-phone-tap-to-fly-1-desktop.jpg](021550-account-workshop-14a-phone-tap-to-fly-1-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-14b-phone-tap-to-fly-2-desktop.jpg](021550-account-workshop-14b-phone-tap-to-fly-2-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-14c-phone-tap-to-fly-3-desktop.jpg](021550-account-workshop-14c-phone-tap-to-fly-3-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-16-phone-bench-turned-desktop.jpg](021550-account-workshop-16-phone-bench-turned-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-17-phone-part-desktop.jpg](021550-account-workshop-17-phone-part-desktop.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-frames-f0000.jpg](021550-account-workshop-fly-in-frames-f0000.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-frames-f0001.jpg](021550-account-workshop-fly-in-frames-f0001.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-frames-f0002.jpg](021550-account-workshop-fly-in-frames-f0002.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-frames-f0003.jpg](021550-account-workshop-fly-in-frames-f0003.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-frames-f0004.jpg](021550-account-workshop-fly-in-frames-f0004.jpg) |
| 02:15:50 | [021550-account-workshop-fly-in-phone.mp4](021550-account-workshop-fly-in-phone.mp4) |
| 02:34:55 | [023455-junctions-w2-before-wayland-w2-adlerkreisel-rider.jpg](023455-junctions-w2-before-wayland-w2-adlerkreisel-rider.jpg) |
| 02:35:06 | [023506-junctions-w2-before-wayland-w2-adlerkreisel-top.jpg](023506-junctions-w2-before-wayland-w2-adlerkreisel-top.jpg) |
| 02:35:17 | [023517-junctions-w2-before-wayland-w2-landstrasse-split-rider.jpg](023517-junctions-w2-before-wayland-w2-landstrasse-split-rider.jpg) |
| 02:35:29 | [023529-junctions-w2-before-wayland-w2-landstrasse-split-top.jpg](023529-junctions-w2-before-wayland-w2-landstrasse-split-top.jpg) |
| 02:35:41 | [023541-junctions-w2-after-wayland-w2-adlerkreisel-rider.jpg](023541-junctions-w2-after-wayland-w2-adlerkreisel-rider.jpg) |
| 02:35:53 | [023553-junctions-w2-after-wayland-w2-adlerkreisel-top.jpg](023553-junctions-w2-after-wayland-w2-adlerkreisel-top.jpg) |
| 02:36:04 | [023604-junctions-w2-after-wayland-w2-landstrasse-split-rider.jpg](023604-junctions-w2-after-wayland-w2-landstrasse-split-rider.jpg) |
| 02:36:16 | [023616-junctions-w2-after-wayland-w2-landstrasse-split-top.jpg](023616-junctions-w2-after-wayland-w2-landstrasse-split-top.jpg) |
| 02:36:32 | [023632-junctions-w2-before-x11-w2-adlerkreisel-rider.jpg](023632-junctions-w2-before-x11-w2-adlerkreisel-rider.jpg) |
| 02:37:01 | [023701-junctions-w2-before-x11-w2-adlerkreisel-top.jpg](023701-junctions-w2-before-x11-w2-adlerkreisel-top.jpg) |
| 02:37:22 | [023722-junctions-w2-before-x11-w2-landstrasse-split-rider.jpg](023722-junctions-w2-before-x11-w2-landstrasse-split-rider.jpg) |
| 02:37:46 | [023746-junctions-w2-before-x11-w2-landstrasse-split-top.jpg](023746-junctions-w2-before-x11-w2-landstrasse-split-top.jpg) |
| 02:38:12 | [023812-junctions-w2-after-x11-w2-adlerkreisel-rider.jpg](023812-junctions-w2-after-x11-w2-adlerkreisel-rider.jpg) |
| 02:38:41 | [023841-junctions-w2-after-x11-w2-adlerkreisel-top.jpg](023841-junctions-w2-after-x11-w2-adlerkreisel-top.jpg) |
| 02:39:12 | [023912-junctions-w2-after-x11-w2-landstrasse-split-rider.jpg](023912-junctions-w2-after-x11-w2-landstrasse-split-rider.jpg) |
| 02:39:36 | [023936-junctions-w2-after-x11-w2-landstrasse-split-top.jpg](023936-junctions-w2-after-x11-w2-landstrasse-split-top.jpg) |
| 02:39:54 | [023954-junctions-w2-bridge-before-wayland-w2-balzers-bridge-side.jpg](023954-junctions-w2-bridge-before-wayland-w2-balzers-bridge-side.jpg) |
| 02:40:06 | [024006-junctions-w2-bridge-before-wayland-w2-balzers-bridge-rider.jpg](024006-junctions-w2-bridge-before-wayland-w2-balzers-bridge-rider.jpg) |
| 02:40:18 | [024018-junctions-w2-bridge-after-wayland-w2-balzers-bridge-side.jpg](024018-junctions-w2-bridge-after-wayland-w2-balzers-bridge-side.jpg) |
| 02:40:29 | [024029-junctions-w2-bridge-after-wayland-w2-balzers-bridge-rider.jpg](024029-junctions-w2-bridge-after-wayland-w2-balzers-bridge-rider.jpg) |
| 02:40:45 | [024045-junctions-w2-bridge-before-x11-w2-balzers-bridge-side.jpg](024045-junctions-w2-bridge-before-x11-w2-balzers-bridge-side.jpg) |
| 02:41:10 | [024110-junctions-w2-bridge-before-x11-w2-balzers-bridge-rider.jpg](024110-junctions-w2-bridge-before-x11-w2-balzers-bridge-rider.jpg) |
| 02:41:34 | [024134-junctions-w2-bridge-after-x11-w2-balzers-bridge-side.jpg](024134-junctions-w2-bridge-after-x11-w2-balzers-bridge-side.jpg) |
| 02:42:01 | [024201-junctions-w2-bridge-after-x11-w2-balzers-bridge-rider.jpg](024201-junctions-w2-bridge-after-x11-w2-balzers-bridge-rider.jpg) |
| 02:44:57 | [024457-public-join-preview-together.jpg](024457-public-join-preview-together.jpg) |
| 02:48:47 | [024847-public-join-after-desktop.jpg](024847-public-join-after-desktop.jpg) |
| 02:48:47 | [024847-public-join-before-desktop.jpg](024847-public-join-before-desktop.jpg) |
| 03:00:43 | [030043-w2-web-web-world-first-loading.jpg](030043-w2-web-web-world-first-loading.jpg) |
| 03:00:43 | [030043-w2-web-web-world-teleport.jpg](030043-w2-web-web-world-teleport.jpg) |
| 03:00:43 | [030043-w2-web-web-world.jpg](030043-w2-web-web-world.jpg) |
| 03:38:29 | [033829-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg](033829-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg) |
| 03:38:49 | [033849-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg](033849-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg) |
| 03:39:43 | [033943-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg](033943-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg) |
| 03:39:43 | [033943-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4](033943-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4) |
| 03:42:37 | [034237-6f9927d6-dirty-shot-wayland-zone-after.jpg](034237-6f9927d6-dirty-shot-wayland-zone-after.jpg) |
| 03:42:52 | [034252-6f9927d6-dirty-shot-wayland-zone-top.jpg](034252-6f9927d6-dirty-shot-wayland-zone-top.jpg) |
| 03:43:07 | [034307-6f9927d6-dirty-shot-wayland-li-12.6.jpg](034307-6f9927d6-dirty-shot-wayland-li-12.6.jpg) |
| 03:43:20 | [034320-6f9927d6-dirty-shot-wayland-li-13.2.jpg](034320-6f9927d6-dirty-shot-wayland-li-13.2.jpg) |
| 03:44:45 | [034445-6f9927d6-dirty-shot-wayland-pkg-top.jpg](034445-6f9927d6-dirty-shot-wayland-pkg-top.jpg) |
| 03:45:01 | [034501-6f9927d6-dirty-shot-wayland-grid-alone-top.jpg](034501-6f9927d6-dirty-shot-wayland-grid-alone-top.jpg) |
| 03:45:16 | [034516-6f9927d6-dirty-shot-wayland-pkg-alone-top.jpg](034516-6f9927d6-dirty-shot-wayland-pkg-alone-top.jpg) |
| 03:47:14 | [034714-6f9927d6-dirty-shot-wayland-same-zone-top.jpg](034714-6f9927d6-dirty-shot-wayland-same-zone-top.jpg) |
| 03:47:30 | [034730-6f9927d6-dirty-shot-wayland-two-zone-top.jpg](034730-6f9927d6-dirty-shot-wayland-two-zone-top.jpg) |
| 03:51:48 | [035148-6f9927d6-dirty-shot-wayland-two-zone-nojunctions.jpg](035148-6f9927d6-dirty-shot-wayland-two-zone-nojunctions.jpg) |
| 03:56:44 | [035644-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg](035644-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg) |
| 03:57:01 | [035701-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg](035701-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg) |
| 03:57:36 | [035736-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg](035736-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg) |
| 03:57:36 | [035736-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4](035736-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4) |
| 03:58:36 | [035836-6f9927d6-dirty-shot-wayland-probe.jpg](035836-6f9927d6-dirty-shot-wayland-probe.jpg) |
| 03:59:59 | [035959-6f9927d6-dirty-shot-wayland-probe.jpg](035959-6f9927d6-dirty-shot-wayland-probe.jpg) |
| 04:01:20 | [040120-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg](040120-6f9927d6-dirty-shot-wayland-grid-zone-edge.jpg) |
| 04:01:38 | [040138-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg](040138-6f9927d6-dirty-shot-wayland-grid-block-edge.jpg) |
| 04:02:12 | [040212-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg](040212-6f9927d6-dirty-video-wayland-grid-block-edge-video.jpg) |
| 04:02:12 | [040212-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4](040212-6f9927d6-dirty-video-wayland-grid-block-edge-video.mp4) |
| 04:03:14 | [040314-6f9927d6-dirty-shot-grid-zone-edge.jpg](040314-6f9927d6-dirty-shot-grid-zone-edge.jpg) |
| 04:04:00 | [040400-6f9927d6-dirty-shot-grid-block-edge.jpg](040400-6f9927d6-dirty-shot-grid-block-edge.jpg) |
| 04:46:39 | [044639-2026-12-06-s3a-grid-grid-block-edge-browser.jpg](044639-2026-12-06-s3a-grid-grid-block-edge-browser.jpg) |
| 04:46:39 | [044639-2026-12-06-s3a-grid-grid-zone-31n-browser.jpg](044639-2026-12-06-s3a-grid-grid-zone-31n-browser.jpg) |
| 04:46:42 | [044642-2026-12-06-s3a-grid-grid-block-edge-video-1280.mp4](044642-2026-12-06-s3a-grid-grid-block-edge-video-1280.mp4) |
| 07:28:43 | [072843-web-ride-preview-preview-credits.jpg](072843-web-ride-preview-preview-credits.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-hills.jpg](072843-web-ride-preview-preview-hills.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-untrusted.jpg](072843-web-ride-preview-preview-untrusted.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-webgl2.jpg](072843-web-ride-preview-preview-webgl2.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-world-world-loading.jpg](072843-web-ride-preview-preview-world-world-loading.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-world-world.jpg](072843-web-ride-preview-preview-world-world.jpg) |
| 07:28:43 | [072843-web-ride-preview-preview-world.jpg](072843-web-ride-preview-preview-world.jpg) |
| 07:35:15 | [073515-web-ride-account-launch-02-app-ada.jpg](073515-web-ride-account-launch-02-app-ada.jpg) |
| 07:35:15 | [073515-web-ride-account-launch-07-workshop-bea.jpg](073515-web-ride-account-launch-07-workshop-bea.jpg) |
| 07:35:15 | [073515-web-ride-account-launch-08-account-kiosk-code.jpg](073515-web-ride-account-launch-08-account-kiosk-code.jpg) |
| 07:59:50 | [075950-web-ride-regions-web-regions-phone.jpg](075950-web-ride-regions-web-regions-phone.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-02-app-ada.jpg](082320-web-ride-account-launch-dev-02-app-ada.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-04-before-app-ada-on-bea-page.jpg](082320-web-ride-account-launch-dev-04-before-app-ada-on-bea-page.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-05-after-app-bea.jpg](082320-web-ride-account-launch-dev-05-after-app-bea.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-06-used-code-refused.jpg](082320-web-ride-account-launch-dev-06-used-code-refused.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-07-workshop-bea.jpg](082320-web-ride-account-launch-dev-07-workshop-bea.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-08-account-kiosk-code.jpg](082320-web-ride-account-launch-dev-08-account-kiosk-code.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-09-app-code-typed.jpg](082320-web-ride-account-launch-dev-09-app-code-typed.jpg) |
| 08:23:20 | [082320-web-ride-account-launch-dev-10-app-kiosk-bea.jpg](082320-web-ride-account-launch-dev-10-app-kiosk-bea.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-district.jpg](082428-web-ride-regions-dev-web-regions-district.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-dropdown.jpg](082428-web-ride-regions-dev-web-regions-dropdown.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-phone.jpg](082428-web-ride-regions-dev-web-regions-phone.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-pick.jpg](082428-web-ride-regions-dev-web-regions-pick.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-ready.jpg](082428-web-ride-regions-dev-web-regions-ready.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-regions.jpg](082428-web-ride-regions-dev-web-regions-regions.jpg) |
| 08:24:28 | [082428-web-ride-regions-dev-web-regions-world.jpg](082428-web-ride-regions-dev-web-regions-world.jpg) |
| 08:27:57 | [082757-f9ac72e1-dirty-shot-wayland-fv-feldberg-south.jpg](082757-f9ac72e1-dirty-shot-wayland-fv-feldberg-south.jpg) |
| 08:28:22 | [082822-f9ac72e1-dirty-shot-wayland-fv-feldberg-south-before.jpg](082822-f9ac72e1-dirty-shot-wayland-fv-feldberg-south-before.jpg) |
| 08:28:45 | [082845-f9ac72e1-dirty-shot-wayland-fv-teide-west.jpg](082845-f9ac72e1-dirty-shot-wayland-fv-teide-west.jpg) |
| 08:29:08 | [082908-f9ac72e1-dirty-shot-wayland-fv-teide-west-before.jpg](082908-f9ac72e1-dirty-shot-wayland-fv-teide-west-before.jpg) |
| 08:29:26 | [082926-f9ac72e1-dirty-shot-wayland-fv-grid-ride.jpg](082926-f9ac72e1-dirty-shot-wayland-fv-grid-ride.jpg) |
| 08:29:46 | [082946-f9ac72e1-dirty-shot-wayland-fv-grid-above.jpg](082946-f9ac72e1-dirty-shot-wayland-fv-grid-above.jpg) |
| 08:30:06 | [083006-f9ac72e1-dirty-shot-wayland-fv-grid-above-before.jpg](083006-f9ac72e1-dirty-shot-wayland-fv-grid-above-before.jpg) |
| 08:30:35 | [083035-f9ac72e1-dirty-video-wayland-fv-level-switch.jpg](083035-f9ac72e1-dirty-video-wayland-fv-level-switch.jpg) |
| 08:30:35 | [083035-f9ac72e1-dirty-video-wayland-fv-level-switch.mp4](083035-f9ac72e1-dirty-video-wayland-fv-level-switch.mp4) |
| 08:30:56 | [083056-f9ac72e1-dirty-shot-wayland-fv-globe-near.jpg](083056-f9ac72e1-dirty-shot-wayland-fv-globe-near.jpg) |
| 08:31:18 | [083118-f9ac72e1-dirty-shot-wayland-fv-globe-near-high.jpg](083118-f9ac72e1-dirty-shot-wayland-fv-globe-near-high.jpg) |
| 08:37:26 | [083726-f9ac72e1-dirty-shot-wayland-fv-feldberg-south.jpg](083726-f9ac72e1-dirty-shot-wayland-fv-feldberg-south.jpg) |
| 08:37:51 | [083751-f9ac72e1-dirty-shot-wayland-fv-feldberg-south-before.jpg](083751-f9ac72e1-dirty-shot-wayland-fv-feldberg-south-before.jpg) |
| 08:38:14 | [083814-f9ac72e1-dirty-shot-wayland-fv-teide-west.jpg](083814-f9ac72e1-dirty-shot-wayland-fv-teide-west.jpg) |
| 08:38:36 | [083836-f9ac72e1-dirty-shot-wayland-fv-teide-west-before.jpg](083836-f9ac72e1-dirty-shot-wayland-fv-teide-west-before.jpg) |
| 08:38:54 | [083854-f9ac72e1-dirty-shot-wayland-fv-grid-ride.jpg](083854-f9ac72e1-dirty-shot-wayland-fv-grid-ride.jpg) |
| 08:39:14 | [083914-f9ac72e1-dirty-shot-wayland-fv-grid-above.jpg](083914-f9ac72e1-dirty-shot-wayland-fv-grid-above.jpg) |
| 08:39:34 | [083934-f9ac72e1-dirty-shot-wayland-fv-grid-above-before.jpg](083934-f9ac72e1-dirty-shot-wayland-fv-grid-above-before.jpg) |
| 08:40:03 | [084003-f9ac72e1-dirty-video-wayland-fv-level-switch.jpg](084003-f9ac72e1-dirty-video-wayland-fv-level-switch.jpg) |
| 08:40:03 | [084003-f9ac72e1-dirty-video-wayland-fv-level-switch.mp4](084003-f9ac72e1-dirty-video-wayland-fv-level-switch.mp4) |
| 08:40:25 | [084025-f9ac72e1-dirty-shot-wayland-fv-globe-near.jpg](084025-f9ac72e1-dirty-shot-wayland-fv-globe-near.jpg) |
| 08:40:47 | [084047-f9ac72e1-dirty-shot-wayland-fv-globe-near-high.jpg](084047-f9ac72e1-dirty-shot-wayland-fv-globe-near-high.jpg) |
| 08:42:48 | [084248-d2784214-dirty-shot-fv-feldberg-south.jpg](084248-d2784214-dirty-shot-fv-feldberg-south.jpg) |
| 08:43:29 | [084329-d2784214-dirty-shot-fv-feldberg-south-before.jpg](084329-d2784214-dirty-shot-fv-feldberg-south-before.jpg) |
| 08:44:16 | [084416-d2784214-dirty-shot-fv-teide-west.jpg](084416-d2784214-dirty-shot-fv-teide-west.jpg) |
| 08:44:58 | [084458-d2784214-dirty-shot-fv-teide-west-before.jpg](084458-d2784214-dirty-shot-fv-teide-west-before.jpg) |
| 08:45:37 | [084537-d2784214-dirty-shot-fv-grid-ride.jpg](084537-d2784214-dirty-shot-fv-grid-ride.jpg) |
| 08:46:21 | [084621-d2784214-dirty-shot-fv-grid-above.jpg](084621-d2784214-dirty-shot-fv-grid-above.jpg) |
| 08:47:02 | [084702-d2784214-dirty-shot-fv-grid-above-before.jpg](084702-d2784214-dirty-shot-fv-grid-above-before.jpg) |
| 08:52:33 | [085233-d2784214-dirty-video-fv-level-switch.jpg](085233-d2784214-dirty-video-fv-level-switch.jpg) |
| 08:52:33 | [085233-d2784214-dirty-video-fv-level-switch.mp4](085233-d2784214-dirty-video-fv-level-switch.mp4) |
| 08:53:17 | [085317-d2784214-dirty-shot-fv-globe-near.jpg](085317-d2784214-dirty-shot-fv-globe-near.jpg) |
| 08:54:02 | [085402-d2784214-dirty-shot-fv-globe-near-high.jpg](085402-d2784214-dirty-shot-fv-globe-near-high.jpg) |
| 08:56:39 | [085639-d2784214-dirty-shot-fv-feldberg-south.jpg](085639-d2784214-dirty-shot-fv-feldberg-south.jpg) |
| 08:58:09 | [085809-d2784214-dirty-shot-fv-feldberg-south-before.jpg](085809-d2784214-dirty-shot-fv-feldberg-south-before.jpg) |
| 08:59:34 | [085934-d2784214-dirty-shot-fv-teide-west.jpg](085934-d2784214-dirty-shot-fv-teide-west.jpg) |
| 09:00:57 | [090057-d2784214-dirty-shot-fv-teide-west-before.jpg](090057-d2784214-dirty-shot-fv-teide-west-before.jpg) |
| 09:02:25 | [090225-d2784214-dirty-shot-fv-grid-ride.jpg](090225-d2784214-dirty-shot-fv-grid-ride.jpg) |
| 09:03:51 | [090351-d2784214-dirty-shot-fv-grid-above.jpg](090351-d2784214-dirty-shot-fv-grid-above.jpg) |
| 09:05:11 | [090511-d2784214-dirty-shot-fv-grid-above-before.jpg](090511-d2784214-dirty-shot-fv-grid-above-before.jpg) |
| 09:06:41 | [090641-d2784214-dirty-shot-fv-globe-near.jpg](090641-d2784214-dirty-shot-fv-globe-near.jpg) |
| 09:08:12 | [090812-d2784214-dirty-shot-fv-globe-near-high.jpg](090812-d2784214-dirty-shot-fv-globe-near-high.jpg) |
| 09:22:26 | [092226-web-farview-web-world-above-far.jpg](092226-web-farview-web-world-above-far.jpg) |
| 09:22:26 | [092226-web-farview-web-world-above.jpg](092226-web-farview-web-world-above.jpg) |
| 09:22:26 | [092226-web-farview-web-world-first-loading.jpg](092226-web-farview-web-world-first-loading.jpg) |
| 09:22:26 | [092226-web-farview-web-world-globe-near.jpg](092226-web-farview-web-world-globe-near.jpg) |
| 09:22:26 | [092226-web-farview-web-world-ride.jpg](092226-web-farview-web-world-ride.jpg) |
| 09:22:26 | [092226-web-farview-web-world.jpg](092226-web-farview-web-world.jpg) |
| 09:23:48 | [092348-web-farview-web-world-above-before.jpg](092348-web-farview-web-world-above-before.jpg) |
| 09:23:48 | [092348-web-farview-web-world-first-loading.jpg](092348-web-farview-web-world-first-loading.jpg) |
| 09:23:48 | [092348-web-farview-web-world.jpg](092348-web-farview-web-world.jpg) |
| 09:24:29 | [092429-web-farview-web-world-feldberg-status.jpg](092429-web-farview-web-world-feldberg-status.jpg) |
| 09:24:29 | [092429-web-farview-web-world-feldberg.jpg](092429-web-farview-web-world-feldberg.jpg) |
| 09:24:29 | [092429-web-farview-web-world-first-loading.jpg](092429-web-farview-web-world-first-loading.jpg) |
| 09:24:29 | [092429-web-farview-web-world.jpg](092429-web-farview-web-world.jpg) |
| 09:25:27 | [092527-web-farview-web-world-feldberg-before.jpg](092527-web-farview-web-world-feldberg-before.jpg) |
| 09:25:27 | [092527-web-farview-web-world-first-loading.jpg](092527-web-farview-web-world-first-loading.jpg) |
| 09:25:27 | [092527-web-farview-web-world.jpg](092527-web-farview-web-world.jpg) |
| 09:26:18 | [092618-web-farview-web-world-first-loading.jpg](092618-web-farview-web-world-first-loading.jpg) |
| 09:26:18 | [092618-web-farview-web-world-teide-status.jpg](092618-web-farview-web-world-teide-status.jpg) |
| 09:26:18 | [092618-web-farview-web-world-teide.jpg](092618-web-farview-web-world-teide.jpg) |
| 09:26:18 | [092618-web-farview-web-world.jpg](092618-web-farview-web-world.jpg) |
| 09:27:14 | [092714-web-farview-web-world-first-loading.jpg](092714-web-farview-web-world-first-loading.jpg) |
| 09:27:14 | [092714-web-farview-web-world-teide-before.jpg](092714-web-farview-web-world-teide-before.jpg) |
| 09:27:14 | [092714-web-farview-web-world.jpg](092714-web-farview-web-world.jpg) |
| 09:55:32 | [095532-web-farview2-web-world-above-far.jpg](095532-web-farview2-web-world-above-far.jpg) |
| 09:55:32 | [095532-web-farview2-web-world-above.jpg](095532-web-farview2-web-world-above.jpg) |
| 09:55:32 | [095532-web-farview2-web-world-first-loading.jpg](095532-web-farview2-web-world-first-loading.jpg) |
| 09:55:32 | [095532-web-farview2-web-world-globe-near.jpg](095532-web-farview2-web-world-globe-near.jpg) |
| 09:55:32 | [095532-web-farview2-web-world-ride.jpg](095532-web-farview2-web-world-ride.jpg) |
| 09:55:32 | [095532-web-farview2-web-world.jpg](095532-web-farview2-web-world.jpg) |
| 09:57:02 | [095702-web-farview2-web-world-above-before.jpg](095702-web-farview2-web-world-above-before.jpg) |
| 09:57:02 | [095702-web-farview2-web-world-first-loading.jpg](095702-web-farview2-web-world-first-loading.jpg) |
| 09:57:02 | [095702-web-farview2-web-world.jpg](095702-web-farview2-web-world.jpg) |
| 09:57:47 | [095747-web-farview2-web-world-feldberg-status.jpg](095747-web-farview2-web-world-feldberg-status.jpg) |
| 09:57:47 | [095747-web-farview2-web-world-feldberg.jpg](095747-web-farview2-web-world-feldberg.jpg) |
| 09:57:47 | [095747-web-farview2-web-world-first-loading.jpg](095747-web-farview2-web-world-first-loading.jpg) |
| 09:57:47 | [095747-web-farview2-web-world.jpg](095747-web-farview2-web-world.jpg) |
| 09:59:10 | [095910-web-farview2-web-world-feldberg-before.jpg](095910-web-farview2-web-world-feldberg-before.jpg) |
| 09:59:10 | [095910-web-farview2-web-world-first-loading.jpg](095910-web-farview2-web-world-first-loading.jpg) |
| 09:59:10 | [095910-web-farview2-web-world.jpg](095910-web-farview2-web-world.jpg) |
| 10:00:08 | [100008-web-farview2-web-world-first-loading.jpg](100008-web-farview2-web-world-first-loading.jpg) |
| 10:00:08 | [100008-web-farview2-web-world-teide-status.jpg](100008-web-farview2-web-world-teide-status.jpg) |
| 10:00:08 | [100008-web-farview2-web-world-teide.jpg](100008-web-farview2-web-world-teide.jpg) |
| 10:00:08 | [100008-web-farview2-web-world.jpg](100008-web-farview2-web-world.jpg) |
| 10:01:17 | [100117-web-farview2-web-world-first-loading.jpg](100117-web-farview2-web-world-first-loading.jpg) |
| 10:01:17 | [100117-web-farview2-web-world-teide-before.jpg](100117-web-farview2-web-world-teide-before.jpg) |
| 10:01:17 | [100117-web-farview2-web-world.jpg](100117-web-farview2-web-world.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-above-far.jpg](101145-web-farview3-web-world-above-far.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-above-go.jpg](101145-web-farview3-web-world-above-go.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-above.jpg](101145-web-farview3-web-world-above.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-first-loading.jpg](101145-web-farview3-web-world-first-loading.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-globe-near.jpg](101145-web-farview3-web-world-globe-near.jpg) |
| 10:11:45 | [101145-web-farview3-web-world-ride.jpg](101145-web-farview3-web-world-ride.jpg) |
| 10:11:45 | [101145-web-farview3-web-world.jpg](101145-web-farview3-web-world.jpg) |
| 10:13:14 | [101314-web-farview3-web-world-above-before-go.jpg](101314-web-farview3-web-world-above-before-go.jpg) |
| 10:13:14 | [101314-web-farview3-web-world-above-before.jpg](101314-web-farview3-web-world-above-before.jpg) |
| 10:13:14 | [101314-web-farview3-web-world-first-loading.jpg](101314-web-farview3-web-world-first-loading.jpg) |
| 10:13:14 | [101314-web-farview3-web-world.jpg](101314-web-farview3-web-world.jpg) |
| 10:13:58 | [101358-web-farview3-web-world-feldberg-go.jpg](101358-web-farview3-web-world-feldberg-go.jpg) |
| 10:13:58 | [101358-web-farview3-web-world-feldberg-status.jpg](101358-web-farview3-web-world-feldberg-status.jpg) |
| 10:13:58 | [101358-web-farview3-web-world-feldberg.jpg](101358-web-farview3-web-world-feldberg.jpg) |
| 10:13:58 | [101358-web-farview3-web-world-first-loading.jpg](101358-web-farview3-web-world-first-loading.jpg) |
| 10:13:58 | [101358-web-farview3-web-world.jpg](101358-web-farview3-web-world.jpg) |
| 10:15:17 | [101517-web-farview3-web-world-feldberg-before-go.jpg](101517-web-farview3-web-world-feldberg-before-go.jpg) |
| 10:15:17 | [101517-web-farview3-web-world-feldberg-before.jpg](101517-web-farview3-web-world-feldberg-before.jpg) |
| 10:15:17 | [101517-web-farview3-web-world-first-loading.jpg](101517-web-farview3-web-world-first-loading.jpg) |
| 10:15:17 | [101517-web-farview3-web-world.jpg](101517-web-farview3-web-world.jpg) |
| 10:16:12 | [101612-web-farview3-web-world-first-loading.jpg](101612-web-farview3-web-world-first-loading.jpg) |
| 10:16:12 | [101612-web-farview3-web-world-teide-go.jpg](101612-web-farview3-web-world-teide-go.jpg) |
| 10:16:12 | [101612-web-farview3-web-world-teide-status.jpg](101612-web-farview3-web-world-teide-status.jpg) |
| 10:16:12 | [101612-web-farview3-web-world-teide.jpg](101612-web-farview3-web-world-teide.jpg) |
| 10:16:12 | [101612-web-farview3-web-world.jpg](101612-web-farview3-web-world.jpg) |
| 10:17:12 | [101712-web-farview3-web-world-first-loading.jpg](101712-web-farview3-web-world-first-loading.jpg) |
| 10:17:12 | [101712-web-farview3-web-world-teide-before-go.jpg](101712-web-farview3-web-world-teide-before-go.jpg) |
| 10:17:12 | [101712-web-farview3-web-world-teide-before.jpg](101712-web-farview3-web-world-teide-before.jpg) |
| 10:17:12 | [101712-web-farview3-web-world.jpg](101712-web-farview3-web-world.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-above-far.jpg](102832-web-farview4-web-world-above-far.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-above-go.jpg](102832-web-farview4-web-world-above-go.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-above.jpg](102832-web-farview4-web-world-above.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-first-loading.jpg](102832-web-farview4-web-world-first-loading.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-globe-near.jpg](102832-web-farview4-web-world-globe-near.jpg) |
| 10:28:32 | [102832-web-farview4-web-world-ride.jpg](102832-web-farview4-web-world-ride.jpg) |
| 10:28:32 | [102832-web-farview4-web-world.jpg](102832-web-farview4-web-world.jpg) |
| 10:30:00 | [103000-web-farview4-web-world-above-before-go.jpg](103000-web-farview4-web-world-above-before-go.jpg) |
| 10:30:00 | [103000-web-farview4-web-world-above-before.jpg](103000-web-farview4-web-world-above-before.jpg) |
| 10:30:00 | [103000-web-farview4-web-world-first-loading.jpg](103000-web-farview4-web-world-first-loading.jpg) |
| 10:30:00 | [103000-web-farview4-web-world.jpg](103000-web-farview4-web-world.jpg) |
| 10:30:45 | [103045-web-farview4-web-world-feldberg-go.jpg](103045-web-farview4-web-world-feldberg-go.jpg) |
| 10:30:45 | [103045-web-farview4-web-world-feldberg-status.jpg](103045-web-farview4-web-world-feldberg-status.jpg) |
| 10:30:45 | [103045-web-farview4-web-world-feldberg.jpg](103045-web-farview4-web-world-feldberg.jpg) |
| 10:30:45 | [103045-web-farview4-web-world-first-loading.jpg](103045-web-farview4-web-world-first-loading.jpg) |
| 10:30:45 | [103045-web-farview4-web-world.jpg](103045-web-farview4-web-world.jpg) |
| 10:32:05 | [103205-web-farview4-web-world-feldberg-before-go.jpg](103205-web-farview4-web-world-feldberg-before-go.jpg) |
| 10:32:05 | [103205-web-farview4-web-world-feldberg-before.jpg](103205-web-farview4-web-world-feldberg-before.jpg) |
| 10:32:05 | [103205-web-farview4-web-world-first-loading.jpg](103205-web-farview4-web-world-first-loading.jpg) |
| 10:32:05 | [103205-web-farview4-web-world.jpg](103205-web-farview4-web-world.jpg) |
| 10:33:00 | [103300-web-farview4-web-world-first-loading.jpg](103300-web-farview4-web-world-first-loading.jpg) |
| 10:33:00 | [103300-web-farview4-web-world-teide-go.jpg](103300-web-farview4-web-world-teide-go.jpg) |
| 10:33:00 | [103300-web-farview4-web-world-teide-status.jpg](103300-web-farview4-web-world-teide-status.jpg) |
| 10:33:00 | [103300-web-farview4-web-world-teide.jpg](103300-web-farview4-web-world-teide.jpg) |
| 10:33:00 | [103300-web-farview4-web-world.jpg](103300-web-farview4-web-world.jpg) |
| 10:34:04 | [103404-web-farview4-web-world-first-loading.jpg](103404-web-farview4-web-world-first-loading.jpg) |
| 10:34:04 | [103404-web-farview4-web-world-teide-before-go.jpg](103404-web-farview4-web-world-teide-before-go.jpg) |
| 10:34:04 | [103404-web-farview4-web-world-teide-before.jpg](103404-web-farview4-web-world-teide-before.jpg) |
| 10:34:04 | [103404-web-farview4-web-world.jpg](103404-web-farview4-web-world.jpg) |
| 12:07:23 | [120723-web-s3c-web-world-cached-loading.jpg](120723-web-s3c-web-world-cached-loading.jpg) |
| 12:07:23 | [120723-web-s3c-web-world-cached.jpg](120723-web-s3c-web-world-cached.jpg) |
| 12:07:23 | [120723-web-s3c-web-world-first-loading.jpg](120723-web-s3c-web-world-first-loading.jpg) |
| 12:07:23 | [120723-web-s3c-web-world.jpg](120723-web-s3c-web-world.jpg) |
| 14:48:39 | [144839-grid-http-desktop-x11.jpg](144839-grid-http-desktop-x11.jpg) |
| 14:50:04 | [145004-grid-http-desktop-wayland.jpg](145004-grid-http-desktop-wayland.jpg) |
| 15:06:22 | [150622-grid-http-desktop-ride.jpg](150622-grid-http-desktop-ride.jpg) |
| 15:06:34 | [150634-grid-http-desktop-ride.mp4](150634-grid-http-desktop-ride.mp4) |
| 15:10:06 | [151006-grid-http-desktop-session-version.jpg](151006-grid-http-desktop-session-version.jpg) |
| 15:26:41 | [152641-s3d-d1-ride-rebuilt-tile-442-5403.jpg](152641-s3d-d1-ride-rebuilt-tile-442-5403.jpg) |
| 15:30:04 | [153004-s3d-d2-dirty-tiles-map.png](153004-s3d-d2-dirty-tiles-map.png) |
| 15:30:44 | [153044-grid-http-web-world-teleport.jpg](153044-grid-http-web-world-teleport.jpg) |
| 15:39:53 | [153953-grid-http-web-world-cached-loading.jpg](153953-grid-http-web-world-cached-loading.jpg) |
| 15:39:53 | [153953-grid-http-web-world-cached.jpg](153953-grid-http-web-world-cached.jpg) |
| 15:39:53 | [153953-grid-http-web-world-first-loading.jpg](153953-grid-http-web-world-first-loading.jpg) |
| 15:39:53 | [153953-grid-http-web-world-teleport.jpg](153953-grid-http-web-world-teleport.jpg) |
| 15:39:53 | [153953-grid-http-web-world.jpg](153953-grid-http-web-world.jpg) |
| 15:44:18 | [154418-grid-http-desktop-x11.jpg](154418-grid-http-desktop-x11.jpg) |
| 15:45:16 | [154516-grid-http-desktop-wayland.jpg](154516-grid-http-desktop-wayland.jpg) |
| 15:52:36 | [155236-grid-http-desktop-ride.jpg](155236-grid-http-desktop-ride.jpg) |
| 15:52:45 | [155245-grid-http-desktop-ride.mp4](155245-grid-http-desktop-ride.mp4) |
| 15:53:54 | [155354-grid-http-desktop-session-version.jpg](155354-grid-http-desktop-session-version.jpg) |
| 16:25:09 | [162509-s3d-d5-dirty-tiles-map.png](162509-s3d-d5-dirty-tiles-map.png) |
| 22:15:58 | [221558-2026-12-06-q11-tile-details-li-before-x11.jpg](221558-2026-12-06-q11-tile-details-li-before-x11.jpg) |
| 22:16:56 | [221656-2026-12-06-q11-tile-details-li-before-wayland.jpg](221656-2026-12-06-q11-tile-details-li-before-wayland.jpg) |
| 22:17:57 | [221757-2026-12-06-q11-tile-details-li-after-x11.jpg](221757-2026-12-06-q11-tile-details-li-after-x11.jpg) |
| 22:19:04 | [221904-2026-12-06-q11-tile-details-li-after-wayland.jpg](221904-2026-12-06-q11-tile-details-li-after-wayland.jpg) |
| 22:42:26 | [224226-2026-12-06-q11-tile-details-web-before-web-world-first-loading.jpg](224226-2026-12-06-q11-tile-details-web-before-web-world-first-loading.jpg) |
| 22:42:26 | [224226-2026-12-06-q11-tile-details-web-before-web-world-teleport.jpg](224226-2026-12-06-q11-tile-details-web-before-web-world-teleport.jpg) |
| 22:42:26 | [224226-2026-12-06-q11-tile-details-web-before-web-world.jpg](224226-2026-12-06-q11-tile-details-web-before-web-world.jpg) |
| 22:43:18 | [224318-2026-12-06-q11-tile-details-web-after-web-world-first-loading.jpg](224318-2026-12-06-q11-tile-details-web-after-web-world-first-loading.jpg) |
| 22:43:18 | [224318-2026-12-06-q11-tile-details-web-after-web-world-teleport.jpg](224318-2026-12-06-q11-tile-details-web-after-web-world-teleport.jpg) |
| 22:43:18 | [224318-2026-12-06-q11-tile-details-web-after-web-world.jpg](224318-2026-12-06-q11-tile-details-web-after-web-world.jpg) |
| 23:14:40 | [231440-1701d94a-dirty-shot-q12-li-unicorn-2600-x11.jpg](231440-1701d94a-dirty-shot-q12-li-unicorn-2600-x11.jpg) |
| 23:19:47 | [231947-q12-q12-li-unicorn-2600-x11.jpg](231947-q12-q12-li-unicorn-2600-x11.jpg) |
| 23:37:04 | [233704-q12-q12-li-unicorn-2600-x11.jpg](233704-q12-q12-li-unicorn-2600-x11.jpg) |
| 23:37:55 | [233755-q12-q12-li-unicorn-2600-wayland.jpg](233755-q12-q12-li-unicorn-2600-wayland.jpg) |
| 23:38:40 | [233840-q12-q12-li-unicorn-2600-hard-x11.jpg](233840-q12-q12-li-unicorn-2600-hard-x11.jpg) |
| 23:39:32 | [233932-q12-q12-li-unicorn-2600-hard-wayland.jpg](233932-q12-q12-li-unicorn-2600-hard-wayland.jpg) |
| 23:40:26 | [234026-q12-q12-feldberg-south-clear-x11.jpg](234026-q12-q12-feldberg-south-clear-x11.jpg) |
| 23:41:23 | [234123-q12-q12-feldberg-south-clear-wayland.jpg](234123-q12-q12-feldberg-south-clear-wayland.jpg) |
| 23:42:20 | [234220-q12-q12-feldberg-south-weather-x11.jpg](234220-q12-q12-feldberg-south-weather-x11.jpg) |
| 23:43:22 | [234322-q12-q12-feldberg-south-weather-wayland.jpg](234322-q12-q12-feldberg-south-weather-wayland.jpg) |
| 23:44:19 | [234419-q12-q12-feldberg-south-hard-x11.jpg](234419-q12-q12-feldberg-south-hard-x11.jpg) |
| 23:45:17 | [234517-q12-q12-feldberg-south-hard-wayland.jpg](234517-q12-q12-feldberg-south-hard-wayland.jpg) |
| 23:46:11 | [234611-q12-q12-teide-west-clear-x11.jpg](234611-q12-q12-teide-west-clear-x11.jpg) |
| 23:47:03 | [234703-q12-q12-teide-west-clear-wayland.jpg](234703-q12-q12-teide-west-clear-wayland.jpg) |
| 23:47:55 | [234755-q12-q12-teide-west-hard-x11.jpg](234755-q12-q12-teide-west-hard-x11.jpg) |
| 23:48:48 | [234848-q12-q12-teide-west-hard-wayland.jpg](234848-q12-q12-teide-west-hard-wayland.jpg) |
| 23:49:42 | [234942-q12-q12-road-feldberg-x11.jpg](234942-q12-q12-road-feldberg-x11.jpg) |
| 23:50:40 | [235040-q12-q12-road-feldberg-wayland.jpg](235040-q12-q12-road-feldberg-wayland.jpg) |
| 23:59:17 | [235917-2026-12-07-w2b-b-crossing-from-below-before.jpg](235917-2026-12-07-w2b-b-crossing-from-below-before.jpg) |
| 23:59:41 | [235941-2026-12-07-w2b-b-crossing-from-below-before-wayland.jpg](235941-2026-12-07-w2b-b-crossing-from-below-before-wayland.jpg) |
