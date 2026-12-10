# OCW build diary – day 29, 2026-12-09

47 commits (13 merges), +19504 / −1375 lines, 498 images, 5 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:29 | `62097e28` | Five package-era download questions superseded by the grid: 4.7.1 Q6, Q7, Q10, 4.7.2 Q1, Q2 leave Appendix C |
| 00:53 | `72bd2298` | Browser keeps regions for offline rides: any size on desktops and Android, up to 100 MB on iPhones and iPads (spec 4.7.1 Q8 (b)) |
| 00:55 | `3e0b6e34` | Region downloads continue during a ride at low priority (spec 4.7.1 Q9 (b)) |
| 01:02 | `250f4dd6` | Buildings on slopes built: the ground floor at the ground in front of the wall facing the nearest road, storeys counted from it with a base below (stone, render, concrete, basalt or painted, matched to the wall, with a ledge), basement windows where a storey shows, doors with steps, garage doors and roller shutters by regional shares, the window guard and a world check that refuses buried windows (spec 4.8.11 Q1–Q3 (a)) |
| 01:02 | `160eb478` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a45fe8c431c37eb8a |
| 01:03 | `f028583b` | Buildings on slopes are built: ground floor at the wall facing the nearest road, storeys from it with a base below, a world check refusing buried windows (spec 4.8.11, v8.91) |
| 01:56 | `cfd4048e` | Places get their outline: one merged surface per place with mouth rows, sides, fillets and kerbed or painted islands, tagged for the kerbs; the Tenerife knot 2359 one place with 8 arms and two holes (spec 4.8.10 W2c (2b-2), v8.91) |
| 02:06 | `15b3c0ff` | Spec line 7: version 8.91 |
| 03:21 | `d0a1d3ba` (merge) | Merge origin/main into merge/2b2; row renumbered 8.92 |
| 03:21 | `d18ca1d8` | W2c 2b-2 built note: v8.92 |
| 03:45 | `afbeb789` | Roofs have no holes: ear-clipping loop bound taken once, constrained Delaunay fallback, world-builder roofs-check (spec 4.8.5, v8.88) |
| 03:45 | `c2ee72fb` (merge) | Merge origin/main; roofs row renumbered 8.93 |
| 03:46 | `1c8023e6` | Fix test initialiser and clippy type_complexity in roof tests |
| 04:00 | `85a5d5ae` | Roof tests: mid and far sit inside the footprint by their inset |
| 05:39 | `c83e34ff` | Places are stored with their surface solved as one field: JNCT layout 6 holds every place with its members, mouth rows, tagged outline, holes and mesh heights; the rider rides the field the place is drawn with (spec 4.8.10 W2c (2b-3), v8.93) |
| 08:32 | `2af4cad3` | Places are drawn as they are ridden: one mesh per place with the ridden heights, strips ending on the mouth rows, lines along their own lanes, twin zebras as one, kerbs from the tagged outline (spec 4.8.10 W2c (2b-4), v8.94) |
| 08:33 | `fa4c1b7e` (merge) | Merge branch 'worktree-agent-a67a82d9907ea3b05' (spec 4.8.10 W2c 2b-4, v8.94) |
| 08:34 | `3126b8fd` | Kept offline regions are updated by hand; online rides cache the newer tiles beside the complete old copy (spec 4.7.2 Q3, v8.94) |
| 08:35 | `98c96826` (merge) | Merge origin/main; row renumbered 8.95 |
| 08:43 | `99010679` | No package bundles a world for now: neither the Windows installer nor the AppImage, tar.xz or dmg (spec 4.7.2 Q6, v8.95) |
| 08:43 | `97ca9545` (merge) | Merge origin/main; row renumbered 8.96 |
| 08:45 | `b4854e6b` | The browser never asks about mobile data: a ride streams what it needs and keeps the tiles for offline rides (spec 4.7.2 Q4, v8.96) |
| 08:46 | `ffc0f294` (merge) | Merge origin/main; row renumbered 8.97 |
| 08:57 | `e7cba4c7` | A join or a host's world switch that cannot load its tiles shows the reason with an automatic Try again countdown and Leave; the rider stays in voice (spec 4.7.2 Q5, v8.97) |
| 08:57 | `b03ef6a7` (merge) | Merge origin/main; row renumbered |
| 09:09 | `ca602d45` | A device that switches account keeps the previous account's local data; Sign out syncs first and asks whether to delete it, warning about unsynced data (spec 9.2 Q10) |
| 09:09 | `41570a36` (merge) | Merge origin/main; row renumbered |
| 09:10 | `dc004320` | The Windows installer is an MSI built with the WiX Toolset (spec 11.7 Q1 (a), v8.99) |
| 09:10 | `61d02783` (merge) | Merge origin/main; row renumbered |
| 09:55 | `ecdc6f41` | The Windows installer installs the game; OCW Studio and the game server are optional features (spec 11.7 Q3 (b)) |
| 12:08 | `f9784b81` | fmt |
| 12:30 | `5ec32f30` (merge) | Merge origin/main; roofs row renumbered 9.02 |
| 12:31 | `4fe8bd3c` | Spec header 9.02 and row order after the merge |
| 14:42 | `de5907b2` | No door under the drawn ground: the door's threshold and the world check share one reading of the ground in front of it, and a buried door fails the build (spec 4.8.11 (d), v9.03) |
| 14:43 | `ee8c7e27` | Spec 4.8.11: door_buried now fails the build (v9.03) |
| 19:26 | `0f83b225` | One folder for the user's data, ~/OCW: Activities/<date>_<time>_<route>/ with the FIT and media/, the same names on every platform, every ride's FIT written from the start and flushed every minute, short rides not kept (spec 3.2.4a, v9.04) |
| 20:35 | `0e0a9fb4` | Pick the least busy Linux build machine: scripts/pick-machine.sh (marge or leela by running + queued jobs from the dashboard) and the rule in CLAUDE.md |
| 20:54 | `3bf1d29f` | Every ride's FIT file on disk from the start: .fit.part flushed every minute, finished and renamed at the end, recovered after a crash, rides under 5 min and 1 km not kept, ride.record removed (spec 3.2.4a, v9.05) |
| 21:24 | `961263c9` | One folder for the user's data, ~/OCW, stage 1: names the same on every system, the resolver for the game, Studio and the server, the OCW folder setting with its move, the first start's move from the old places (spec 3.2.4a) |
| 21:28 | `04fa0402` | Spec 3.2.4a: one folder for the user's data, stage 1 built (v9.05) |
| 21:29 | `f438df5f` (merge) | Merge remote-tracking branch 'origin/ocw-home-1' into merge/ocw-home |
| 21:30 | `6f33760d` (merge) | Merge remote-tracking branch 'origin/ocw-home-2' into merge/ocw-home |
| 21:49 | `1c9c3a5b` | One folder for the user's data, stages 1 and 2 joined: every ride's FIT file in Activities/<name>/<name>.fit beside its media/, recovered there, the history naming it <name>/<name>.fit, the first start moving the training history (spec 3.2.4a, v9.06) |
| 21:55 | `a3fc1472` | Fixed: the WebXR headset showed black while the sound played – the page draws the picture into the headset's framebuffer instead of blitting it there, and a session that cannot show a picture ends with the reason (spec 14I, v9.05) |
| 22:53 | `852284e9` | Vehicles sit on the slope: pitch from the road heights under the axles, roll from the wheels, smoothed; cars, vans, buses, lorries, motorbikes and the box fallback |
| 22:54 | `e21e26c4` | Scene car-slope-side: vehicles on a steep Andorran climb, from the side |
| 23:23 | `f1989d43` | car-slope-side: a 16 s video from a low orbit |

## Builds and build servers

168 build/test runs on the build machines, 34.6 h in total, 17 failed; 1436 server samples; cargo compiled 19294 crates in 11.1 h, 2.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 8 | 6.6 | 4.6 | 3167 | 0.0 | 3 | 99% |
| leela | 11 | 5.4 | 2.9 | 7375 | 0.0 | 2 | 99% |
| macos | 24 | 2.0 | 0.3 | 586 | 0.0 | 3 | 98% |
| marge | 125 | 20.6 | 3.3 | 8166 | 2.0 | 9 | 100% |

Failed runs:

- 00:23 marge: `source ~/.cargo/env; cargo fmt --all -- --check && cargo clippy --workspace --al` (exit 101, log `build-log/002346-marge-95372.log`)
- 01:32 macos: `cargo clippy -p ocw-worldgen -p world-builder --all-targets -- -D warnings 2>&1 ` (exit 255, log `build-log/013252-macos-695850.log`)
- 03:45 marge: `source ~/.cargo/env; cargo fmt --all -- --check && cargo clippy --workspace --al` (exit 101, log `build-log/034523-marge-1040125.log`)
- 03:45 macos: `source ~/.cargo/env; cargo clippy -p ocw-world -p ocw-render -p world-builder --` (exit 101, log `build-log/034523-macos-1040126.log`)
- 03:46 marge: `source ~/.cargo/env; cargo fmt --all -- --check && cargo clippy --workspace --al` (exit 101, log `build-log/034627-marge-1041673.log`)
- 03:46 macos: `source ~/.cargo/env; cargo clippy -p ocw-world -p ocw-render -p world-builder --` (exit 101, log `build-log/034627-macos-1041674.log`)
- 04:01 marge: `bash roof-final.sh` (exit 1, log `build-log/040112-marge-1057285.log`)
- 04:01 marge: `bash roof-final.sh` (exit 1, log `build-log/040126-marge-1057827.log`)
- 04:16 marge: `bash scripts/w2c-measure-places.sh $HOME/src/OCW/data/w2c-2b3-test` (exit 1, log `build-log/041606-marge-1118051.log`)
- 14:43 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/144351-Win11Builder-2485493.log`)
- 21:03 marge: `cargo fmt --all && cargo clippy -p ocw-worldgen -p world-builder --all-targets -` (exit 129, log `build-log/210356-marge-3232870.log`)
- 21:32 marge: `cargo fmt -p ocw-render -- --check >/dev/null 2>&1 && echo FMT-OK || { cargo fmt` (exit 129, log `build-log/213257-marge-3320813.log`)
- 21:39 marge: `cargo clippy -p ocw-desktop -p ocw-worldstore --all-targets -- -D warnings && ca` (exit 101, log `build-log/213935-marge-3331690.log`)
- 21:50 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/215000-Win11Builder-3346070.log`)
- 23:39 Win11Builder: `cargo test --workspace` (exit 101, log `build-log/233926-Win11Builder-3600763.log`)
- 23:39 leela: `cargo fmt --all -- --check && cargo clippy --workspace --all-targets -- -D warni` (exit 101, log `build-log/233926-leela-3600742.log`)
- 23:43 leela: `cargo fmt --all -- --check && cargo clippy --workspace --all-targets -- -D warni` (exit 101, log `build-log/234310-leela-3665006.log`)

Longest runs:

- 108 min on Win11Builder: `cargo test --workspace`
- 97 min on leela: `make check`
- 76 min on marge: `bash scripts/w2c-cliff-variants.sh && cargo build --release -p ocw-desktop 2>&1 `
- 75 min on Win11Builder: `cargo test --workspace`
- 69 min on Win11Builder: `cargo test --workspace`

## Token usage

506.4 M tokens in 2,902 model messages (output 2.0 M, cache reads 479.0 M, cache writes 25.3 M, uncached input 6 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 431.5 M | 1.8 M | 2,467 |
| Build, release & infra | 35.7 M | 121 k | 233 |
| Worlds & terrain | 16.7 M | 63 k | 80 |
| Planning & spec | 7.9 M | 27 k | 35 |
| Multiplayer & server | 5.2 M | 13 k | 23 |
| Audio & voice | 4.5 M | 25 k | 38 |
| Materials & look | 2.8 M | 12 k | 16 |
| UI & menus | 849 k | 3 k | 4 |
| Art project | 682 k | 1 k | 3 |
| Riders & bikes | 552 k | 1 k | 3 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Fix black screen in WebXR headset | Other | 55.0 M | 187 k |
| agent: ~/OCW stage 1: folder and names | Other | 45.5 M | 169 k |
| agent: W2c stage 2b-4 drawing of places | Other | 43.2 M | 234 k |
| agent: W2c stage 2b-3 place record + solve | Other | 37.8 M | 162 k |
| agent: Fix place grouping height cliffs | Other | 35.1 M | 118 k |
| agent: ~/OCW stage 2: FIT always written | Other | 29.2 M | 112 k |
| agent: Measure buildings standing in roads | Build, release & infra | 21.6 M | 85 k |
| agent: Diagnose place 2528 after cliff fix | Other | 21.2 M | 84 k |
| agent: Join ~/OCW stages and merge | Other | 19.5 M | 88 k |
| agent: Junction height matching: count + renders | Other | 17.0 M | 88 k |
| agent: Houses: fix the last buried doors | Other | 16.8 M | 68 k |
| agent: Continue W2c stage 2b-2 | Other | 16.3 M | 62 k |
| agent: Day-27 mix video D | Other | 13.2 M | 89 k |
| agent: Render 0.3 m vs 1 m rule spots | Other | 11.1 M | 52 k |
| coordination: planning: i think we can narrow down the road to as little as we need to put the… | Worlds & terrain | 8.5 M | 31 k |
| agent: Fix cars floating on slopes | Other | 8.4 M | 32 k |
| agent: Continue 4.8.11 buildings on slopes | Build, release & infra | 8.4 M | 27 k |
| coordination: yes, b | Other | 7.1 M | 20 k |
| agent: Continue roof fix a+b+spade | Other | 5.9 M | 24 k |
| coordination: yeah, check whats obsolete and remove. then lets do them 1 by 1 | Other | 4.5 M | 9 k |
| coordination: Postpone | Other | 4.1 M | 5 k |
| coordination: planning: yes, sounds good. make sure that the filenames are identlical on all p… | Audio & voice | 4.1 M | 24 k |
| agent: Publish day-27 variants A, B, C | Other | 3.5 M | 14 k |
| agent: Day video 2026-12-08 (restart) | Other | 3.1 M | 13 k |
| coordination: Is the new world streaming technique actually ready? | Worlds & terrain | 2.9 M | 4 k |
| coordination: Do we have a compiled Quest app that has the black image fix already? We could j… | Build, release & infra | 2.8 M | 6 k |
| coordination: i have an oculus rift 3 now. i have opened the vr xr app in the browser. after c… | Planning & spec | 2.4 M | 7 k |
| agent: Finish day-27 variants A and B | Other | 2.3 M | 10 k |
| agent: Count cliff places with OSM walls | Worlds & terrain | 2.3 M | 20 k |
| coordination: leela and marge are both capable linux build servers. make it a rule in claude.m… | Multiplayer & server | 2.2 M | 4 k |
| coordination: 11.7 Q1: a | Other | 2.1 M | 6 k |
| agent: Merge W2c 2b-4 to main | Other | 2.1 M | 12 k |
| coordination: whats missing for building the Karlsruhe Blackforest map with streaming? | Worlds & terrain | 2.0 M | 4 k |
| coordination: growing from 0,3 to 1m seems to me alot. can you create renderings of the proble… | Other | 1.9 M | 6 k |
| agent: Merge buried-doors fix to main | Other | 1.9 M | 6 k |
| agent: Build 4.8.11 buildings on slopes | Build, release & infra | 1.9 M | 2 k |
| coordination: record and implement: the whole ~/OCW plan in the spec now | Planning & spec | 1.6 M | 11 k |
| coordination: servers are backup up, continue what you were doing | Multiplayer & server | 1.5 M | 3 k |
| agent: Fix OCW-ART test failures | Other | 1.4 M | 7 k |
| coordination: Answers: 1. Which headset is it exactly? A Quest 3 (standalone, with the built-i… | Planning & spec | 1.4 M | 1 k |

## CO2 footprint (estimate)

**≈ 14 kg CO2e (2.7–77)** – about as much as a toaster glowing for 41 hours. 37 kWh (10–172). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 34 | 13 | 2.0–75 |
| Build machines and coordinator | 3.7 | 1.3 | 0.67–2.4 |
| **Total** | 37 | 14 | 2.7–77 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 6.6 busy | 0.86 | 0.30 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 3.8 busy | 0.28 | 0.098 |
| macos | 2.0 busy | 0.061 | 0.021 |
| marge | 12.4 busy | 1.9 | 0.64 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 11 (1.8–64) |
| Build, release & infra | 0.96 (0.16–5.4) |
| Worlds & terrain | 0.32 (0.032–2.1) |
| Planning & spec | 0.17 (0.020–1.1) |
| Audio & voice | 0.14 (0.027–0.74) |
| Multiplayer & server | 0.13 (0.020–0.75) |
| Materials & look | 0.079 (0.014–0.43) |
| Art project | 0.048 (0.013–0.19) |
| UI & menus | 0.015 (0.001–0.11) |
| Riders & bikes | 0.009 (0.001–0.067) |

## Prompts

57 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 00:20 | servers are backup up, continue what you were doing |
| 00:21 | continue background agent |
| 00:22 | please continue the stopped jobs |
| 00:24 | whats missing for building the Karlsruhe Blackforest map with streaming? |
| 00:27 | is for all those questions everything answeres? |
| 00:28 | yeah, check whats obsolete and remove. then lets do them 1 by 1 |
| 00:53 | 4.7.1 Q8 b |
| 00:54 | Day 27 Vid: they all are good bit a bit to slow. create a mix by taking the rave video and include the other videos telling a story of punta |
| 00:55 | yes, b |
| 08:17 | Day 27: Publish A,B,C |
| 08:21 | 4.7.2 Q3: planning: don't update them automatically in the background. provide an update function in the world/region download section. But  |
| 08:32 | okay, i see the problem. planning: we keep the outdated offline copy complete. but when riding online with a newer version available, stream |
| 08:34 | yes, include your proposal: "One proposal: if a fresh offline ride starts in a partly updated region, the app uses the old copy whole, with  |
| 08:39 | remove mix D |
| 08:40 | About the reported Problem: "One problem before any rebuild: in 97 places on Tenerife and 9 in Liechtenstein, two roads metres apart in heig |
| 08:43 | Q6: do not bundle anything anywhere for now. |
| 08:43 | 4.7.2 Q4: elaborate |
| 08:45 | 4.7.2 Q4: never ask. stream and save offline for later use. |
| 08:46 | Q5? |
| 08:52 | Q5: planning: for  "ride alone" we would need the region downloaded. if that streaming failes, thats typically a network/server issue, so on |
| 08:57 | yes, i like the proposals, record the answer |
| 09:01 | Q10: planning: don't we get the account data and kit/bike/statistic from the account server? so why would we have to cache it locally? |
| 09:06 | Q10: planning, lets keep it simple. local data is not necessarily worth to be proteced in that case. let's keep it. One add addition: offer  |
| 09:07 | planning, warn, when there is uncommited data still local thats about to be deleted. offer retry to sync it. |
| 09:08 | would you write tests to cover the bespoken use cases? |
| 09:08 | yes |
| 09:09 | what comes after the w2c 2b merge? |
| 09:10 | 11.7 Q1: a |
| 09:54 | 11.7 Q3: install the game, studio and server are optional |
| 10:04 | Planning, unify all file locations for user data under ~/OCW (default, the user can change. ask to move the existing data (config and activi |
| 12:08 | planning: yes, sounds good. make sure that the filenames are identlical on all platforms. every ride creates automatically a fit file. |
| 19:14 | planning: Regarding autorecording, make it a config option, that (default) rides under 5 min and 1km are not automatically recorded, resp. s |
| 19:15 | whats ment with cliff fix? |
| 19:18 | change the plan, always write the fit file to disk, flush every minute. |
| 19:20 | regarding clip fix: does osm tell if the road is joined with another road? or are we only estimating that by proximity? |
| 19:23 | lets use those wall and embarkment flags. how many plaxes remain? |
| 19:25 | record and implement: the whole ~/OCW plan in the spec now |
| 19:32 | can you create a sketch of the situation es is and the propased solutions? i find it otherwise hard to understand. also where /what the 1m r |
| 19:37 | yes, start the measurement agent now. And record the rule in the spec once i've seen the numbers. |
| 19:44 | growing from 0,3 to 1m seems to me alot. can you create renderings of the problematic spots in a before/after comparison? |
| 20:23 | would it be possible to build a a world or should we finish other stages before? |
| 20:25 | whats after w2c 3? |
| 20:27 | about w4, if i understand correctly, we first take the terrain, then match the roads and then in w4 we match the terrain to the road again? |
| 20:34 | leela and marge are both capable linux build servers. make it a rule in claude.md to first look which build machine has less jobs (running a |
| 20:37 | i have an oculus rift 3 now. i have opened the vr xr app in the browser. after clicking open vr i can hear the app running, but the screen s |
| 21:09 | Answers: 1.	Which headset is it exactly? A Quest 3 (standalone, with the built-in browser)  	2.	Which browser and which address did you open |
| 21:20 | planning: i think we can narrow down the road to as little as we need to put the road around the house. only narrow the road where the house |
| 22:11 | Here's a log from the browser on the Quest 3. So first the app ran 2D, everything worked. Then I switched to VR. It stuttered a bit, but the |
| 22:14 | So did you say there is a version or a fix for the Quest? Did you deploy it somewhere, or how could I try it out? |
| 22:15 | No, I wanna test it together, that's fine. Regarding the different clip, fixes and renderings you made above, I mean, as far as I could see, |
| 22:38 | Okay, I agree. We should park the cliff fix, because it seems to make things worse. Then I like your approach of matching the heights at the |
| 22:39 | Do we have a compiled Quest app that has the black image fix already? We could just deploy and test. |
| 22:43 | There's one bug report. So I noticed yesterday when writing that the cars look like they have their front or back wheels in the air, dependi |
| 22:45 | Ppkpage log: Open Cycling World – started 2026-12-09T21:43:30.824Z, now +  45.750 s page build: WebXR, channel preview app build: 0.2.9-3a25 |
| 22:47 | Is the new world streaming technique actually ready? |
| 23:19 | Would a native quest app run better |
| 23:21 | Postpone |

## Features

19 spec versions added, 17 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 8.88 | Five download questions of the package era superseded by the grid | 03:45 `c2ee72fb` (merge) | ok at 04:58 (commit) |
| 8.89 | The browser keeps regions for offline rides | 03:45 `c2ee72fb` (merge) | ok at 04:58 (commit) |
| 8.90 | Region downloads and updates continue during a ride at low priority | 03:45 `c2ee72fb` (merge) | ok at 04:58 (commit) |
| 8.91 | Buildings on slopes are built | 03:45 `c2ee72fb` (merge) | ok at 04:58 (commit) |
| 8.92 | Places get their outline | 03:45 `c2ee72fb` (merge) | ok at 04:58 (commit) |
| 8.93 | Places are stored with their surface solved as one field | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.94 | Kept offline regions are updated by hand | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.95 | No package bundles a world for now | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.96 | The browser never asks about mobile data | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.97 | A join or a host's world switch that cannot load its tiles shows the reason with an autom… | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.98 | A device that switches account keeps the previous account's local data | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 8.99 | The Windows installer is an MSI built with the WiX Toolset | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 9.00 | Places are drawn as they are ridden | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 9.01 | The Windows installer installs the game | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 9.02 | Building roofs have no holes | 12:30 `5ec32f30` (merge) | ok at 12:01 (branch) |
| 9.03 | No door under the drawn ground | 14:42 `de5907b2` | – |
| 9.04 | One folder for the user's data, ~/OCW | 19:26 `0f83b225` | – |
| 9.05 | One folder for the user's data, stage 1 built | 21:29 `f438df5f` (merge) | – |
| 9.06 | Every ride's FIT file on disk from the start | 21:30 `6f33760d` (merge) | exit 101 at 21:39, 2 suites, 57 passed, 1 failed (commit) |

## Agent jobs

27 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| day-2026-12-08 | main | 00:20 | 08:52 | reported |  |  |
| w2c-2b2-2 | abe4db97 | 00:23 | 03:42 | merged |  | `1` |
| houses-4811-2 | a45fe8c4 | 00:23 | 02:47 | merged |  | `f028583b` |
| roof-fix-2 | abea35fa | 00:23 | 13:40 | merged |  |  |
| merge-4811 | merge/48 | 01:16 | 02:47 | merged |  | `f028583b154c397577c62fc043ec3589d2c0504d` |
| merge-2b2 | merge/2b | 02:06 | 09:48 | merged |  | `61d02783` |
| w2c-2b3 | a223dc9e | 03:45 | 06:58 | merged |  | `1` |
| w2c-2b4 | a67a82d9 | 06:59 | 09:48 | merged |  | `61d02783` |
| w2c-cliff-fix | a04d3e14 | 09:49 |  | started |  |  |
| w2c-cliff-fix | w2c-clif | 12:24 | 12:25 | reported |  |  |
| a56d1699d3c1e5bdf | merge/ro | 12:31 | 13:40 | merged |  |  |
| a99c5170416ac758c | ocwart-t | 13:40 | 13:51 | merged |  |  |
| houses-doors | a4d874ba | 13:51 | 14:42 | reported |  |  |
| a4d874ba197c7ff0c | houses-d | 14:43 | 15:56 | merged |  |  |
| merge-houses-doors | merge/ho | 14:43 | 15:56 | merged |  |  |
| cliff-count | cliff-co | 19:23 | 19:29 | reported |  |  |
| a2c68c3f05764423b | ocw-home | 19:27 | 21:29 | reported |  |  |
| aea1cbebde7e67d1d | aea1cbeb | 19:30 | 20:54 | reported |  |  |
| buildings-on-roads | building | 19:38 | 20:45 | reported |  |  |
| w2c-cliff-variants | cliff-va | 19:44 | 21:50 | reported |  |  |
| diag-2528 | diag-252 | 20:21 | 21:34 | reported |  |  |
| webxr-black | webxr-bl | 20:37 | 23:42 | merged |  |  |
| a78db48dcfa46667a | merge/oc | 21:29 |  | started |  |  |
| merge-webxr-black | merge/we | 21:57 | 23:42 | merged |  |  |
| webxr-quest | webxr-qu | 22:12 |  | started |  |  |
| agent-abcb427c0435da186 | junction | 22:39 |  | started |  |  |
| car-slope-agent | car-slop | 22:43 |  | started |  |  |

## Incidents

52 collected (disk-full 1, janitor-delete 24, machine-offline 12, machine-online 11, runs-failed 1, unit-failed 3), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:03 | machine-offline | leela | leela unreachable (no route to host) |
| 00:03 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:23 | machine-online | leela | leela back online |
| 00:30 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 00:32 | machine-online | Win11Builder | Win11Builder back online |
| 01:09 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 01:31 | machine-offline | macos | macos unreachable (timeout) |
| 01:47 | machine-online | macos | macos back online |
| 02:40 | janitor-delete | marge | janitor delete OCW-worktree-agent-a45fe8c431c37eb8a/target (55.8 GB) |
| 02:41 | janitor-delete | macos | janitor delete OCW-worktree-agent-a45fe8c431c37eb8a/target (14.2 GB) |
| 03:42 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a286218e35f197993/target (22.2 GB) |
| 03:42 | janitor-delete | marge | janitor delete OCW-worktree-agent-abe4db9729174e299/target (35.2 GB) |
| 03:42 | janitor-delete | macos | janitor delete OCW-worktree-agent-abe4db9729174e299/target (12.0 GB) |
| 03:44 | janitor-delete | Win11Builder | janitor delete OCW-merge-2b2/target (20.6 GB) |
| 05:06 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:46 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 05:47 | machine-online | Win11Builder | Win11Builder back online |
| 06:58 | janitor-delete | macos | janitor delete OCW-worktree-agent-a223dc9e34308d074/target (5.3 GB) |
| 06:58 | janitor-delete | marge | janitor delete OCW-worktree-agent-a223dc9e34308d074/target (62.5 GB) |
| 06:58 | janitor-delete | marge | janitor delete OCW-merge-2b3/target (30.2 GB) |
| 06:58 | janitor-delete | Win11Builder | janitor delete OCW-merge-2b3/target (20.6 GB) |
| 09:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-a67a82d9907ea3b05/target (43.0 GB) |
| 09:48 | janitor-delete | leela | janitor delete OCW-worktree-agent-a67a82d9907ea3b05/target (30.3 GB) |
| 09:48 | janitor-delete | macos | janitor delete OCW-worktree-agent-a67a82d9907ea3b05/target (6.1 GB) |
| 13:39 | janitor-delete | marge | janitor delete OCW-worktree-agent-abea35fa154508376/target (46.5 GB) |
| 13:39 | janitor-delete | leela | janitor delete OCW-worktree-agent-abea35fa154508376/target (28.9 GB) |
| 13:39 | janitor-delete | macos | janitor delete OCW-worktree-agent-abea35fa154508376/target (12.4 GB) |
| 13:39 | janitor-delete | marge | janitor delete OCW-merge-roof-fix/target (30.3 GB) |
| 13:40 | janitor-delete | Win11Builder | janitor delete OCW-merge-roof-fix/target (20.7 GB) |
| 15:54 | janitor-delete | marge | janitor delete OCW-worktree-agent-a4d874ba197c7ff0c/target (51.0 GB) |
| 15:54 | janitor-delete | marge | janitor delete OCW-merge-houses-doors/target (30.3 GB) |
| 15:56 | janitor-delete | Win11Builder | janitor delete OCW-merge-houses-doors/target (20.7 GB) |
| 16:05 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:06 | machine-online | Win11Builder | Win11Builder back online |
| 16:07 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:08 | machine-online | Win11Builder | Win11Builder back online |
| 16:09 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 16:10 | machine-online | Win11Builder | Win11Builder back online |
| 16:16 | machine-offline | macos | macos unreachable (timeout) |
| 16:31 | machine-online | macos | macos back online |
| 17:36 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 17:42 | machine-online | Win11Builder | Win11Builder back online |
| 17:45 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 17:47 | machine-online | Win11Builder | Win11Builder back online |
| 19:31 | janitor-delete | marge | janitor delete OCW-worktree-agent-a43139ee209a7143f/target (50.2 GB) |
| 21:24 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:25 | machine-online | Win11Builder | Win11Builder back online |
| 22:34 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 22:53 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 22:58 | janitor-delete | marge | janitor delete OCW/target (10.9 GB) |
| 23:42 | janitor-delete | leela | janitor delete OCW-merge-webxr-black/target (56.3 GB) |
| 23:43 | runs-failed | Win11Builder, leela, macos, marge | 17 failed remote.sh runs (Win11Builder 3, leela 2, macos 3, marge 9) |

## Media

| Time | File |
|---|---|
| 01:00:33 | [010033-scenes-slope-4811-before-slope-tf-puerto-a.jpg](010033-scenes-slope-4811-before-slope-tf-puerto-a.jpg) |
| 01:00:48 | [010048-scenes-slope-4811-before-slope-tf-puerto-b.jpg](010048-scenes-slope-4811-before-slope-tf-puerto-b.jpg) |
| 01:01:04 | [010104-scenes-slope-4811-before-slope-bf-murg-a.jpg](010104-scenes-slope-4811-before-slope-bf-murg-a.jpg) |
| 01:01:20 | [010120-scenes-slope-4811-before-slope-bf-murg-b.jpg](010120-scenes-slope-4811-before-slope-bf-murg-b.jpg) |
| 01:01:35 | [010135-scenes-slope-4811-after-slope-tf-puerto-a.jpg](010135-scenes-slope-4811-after-slope-tf-puerto-a.jpg) |
| 01:01:49 | [010149-scenes-slope-4811-after-slope-tf-puerto-b.jpg](010149-scenes-slope-4811-after-slope-tf-puerto-b.jpg) |
| 01:02:04 | [010204-scenes-slope-4811-after-slope-bf-murg-a.jpg](010204-scenes-slope-4811-after-slope-bf-murg-a.jpg) |
| 01:02:20 | [010220-scenes-slope-4811-after-slope-bf-murg-b.jpg](010220-scenes-slope-4811-after-slope-bf-murg-b.jpg) |
| 01:30:53 | [013053-w2c-places-2b2-shots-knot-top.jpg](013053-w2c-places-2b2-shots-knot-top.jpg) |
| 01:31:18 | [013118-w2c-places-2b2-shots-split-top.jpg](013118-w2c-places-2b2-shots-split-top.jpg) |
| 01:31:43 | [013143-w2c-places-2b2-shots-knot-oblique.jpg](013143-w2c-places-2b2-shots-knot-oblique.jpg) |
| 01:31:57 | [013157-w2c-places-2b2-plots-knot-overlay-g30.jpg](013157-w2c-places-2b2-plots-knot-overlay-g30.jpg) |
| 01:31:57 | [013157-w2c-places-2b2-plots-split-overlay-g30.jpg](013157-w2c-places-2b2-plots-split-overlay-g30.jpg) |
| 01:31:58 | [013158-w2c-places-2b2-plots-knot-overlay-g34.jpg](013158-w2c-places-2b2-plots-knot-overlay-g34.jpg) |
| 01:31:58 | [013158-w2c-places-2b2-plots-split-overlay-g34.jpg](013158-w2c-places-2b2-plots-split-overlay-g34.jpg) |
| 01:31:59 | [013159-w2c-places-2b2-plots-knot-outline-plan.png](013159-w2c-places-2b2-plots-knot-outline-plan.png) |
| 01:31:59 | [013159-w2c-places-2b2-plots-split14490-outline-plan.png](013159-w2c-places-2b2-plots-split14490-outline-plan.png) |
| 04:45:12 | [044512-w2c-places-2b3-plots-knot-surface-plan.png](044512-w2c-places-2b3-plots-knot-surface-plan.png) |
| 04:45:13 | [044513-w2c-places-2b3-plots-knot-profile-10517.png](044513-w2c-places-2b3-plots-knot-profile-10517.png) |
| 04:45:13 | [044513-w2c-places-2b3-plots-knot-profile-51655.png](044513-w2c-places-2b3-plots-knot-profile-51655.png) |
| 04:45:13 | [044513-w2c-places-2b3-plots-split-profile-12657.png](044513-w2c-places-2b3-plots-split-profile-12657.png) |
| 04:45:13 | [044513-w2c-places-2b3-plots-split-profile-32818.png](044513-w2c-places-2b3-plots-split-profile-32818.png) |
| 04:45:13 | [044513-w2c-places-2b3-plots-split-surface-plan.png](044513-w2c-places-2b3-plots-split-surface-plan.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-knot-profile-10517.png](045836-w2c-places-2b3-plots-knot-profile-10517.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-knot-profile-51655.png](045836-w2c-places-2b3-plots-knot-profile-51655.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-knot-surface-plan.png](045836-w2c-places-2b3-plots-knot-surface-plan.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-split-profile-12657.png](045836-w2c-places-2b3-plots-split-profile-12657.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-split-profile-32818.png](045836-w2c-places-2b3-plots-split-profile-32818.png) |
| 04:58:36 | [045836-w2c-places-2b3-plots-split-surface-plan.png](045836-w2c-places-2b3-plots-split-surface-plan.png) |
| 08:16:52 | [081652-w2c-places-2b4-after-knot-oblique.jpg](081652-w2c-places-2b4-after-knot-oblique.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-after-knot-ride.jpg](081652-w2c-places-2b4-after-knot-ride.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-after-knot-top.jpg](081652-w2c-places-2b4-after-knot-top.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-after-split-top.jpg](081652-w2c-places-2b4-after-split-top.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-before-knot-oblique.jpg](081652-w2c-places-2b4-before-knot-oblique.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-before-knot-ride.jpg](081652-w2c-places-2b4-before-knot-ride.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-before-knot-top.jpg](081652-w2c-places-2b4-before-knot-top.jpg) |
| 08:16:52 | [081652-w2c-places-2b4-before-split-top.jpg](081652-w2c-places-2b4-before-split-top.jpg) |
| 11:43:37 | [114337-w2c-places-cliff-fix-before-t7599-top.jpg](114337-w2c-places-cliff-fix-before-t7599-top.jpg) |
| 11:44:00 | [114400-w2c-places-cliff-fix-before-t7599-oblique.jpg](114400-w2c-places-cliff-fix-before-t7599-oblique.jpg) |
| 11:44:22 | [114422-w2c-places-cliff-fix-before-t7599-eye.jpg](114422-w2c-places-cliff-fix-before-t7599-eye.jpg) |
| 11:44:44 | [114444-w2c-places-cliff-fix-before-t1047-top.jpg](114444-w2c-places-cliff-fix-before-t1047-top.jpg) |
| 11:45:06 | [114506-w2c-places-cliff-fix-before-t1047-oblique.jpg](114506-w2c-places-cliff-fix-before-t1047-oblique.jpg) |
| 11:45:28 | [114528-w2c-places-cliff-fix-before-t1047-eye.jpg](114528-w2c-places-cliff-fix-before-t1047-eye.jpg) |
| 11:45:51 | [114551-w2c-places-cliff-fix-before-t12113-top.jpg](114551-w2c-places-cliff-fix-before-t12113-top.jpg) |
| 11:46:13 | [114613-w2c-places-cliff-fix-before-t12113-oblique.jpg](114613-w2c-places-cliff-fix-before-t12113-oblique.jpg) |
| 11:46:35 | [114635-w2c-places-cliff-fix-before-t12113-eye.jpg](114635-w2c-places-cliff-fix-before-t12113-eye.jpg) |
| 11:46:57 | [114657-w2c-places-cliff-fix-before-t15929-top.jpg](114657-w2c-places-cliff-fix-before-t15929-top.jpg) |
| 11:47:19 | [114719-w2c-places-cliff-fix-before-t15929-oblique.jpg](114719-w2c-places-cliff-fix-before-t15929-oblique.jpg) |
| 11:47:41 | [114741-w2c-places-cliff-fix-before-t15929-eye.jpg](114741-w2c-places-cliff-fix-before-t15929-eye.jpg) |
| 11:48:04 | [114804-w2c-places-cliff-fix-before-t18721-top.jpg](114804-w2c-places-cliff-fix-before-t18721-top.jpg) |
| 11:48:26 | [114826-w2c-places-cliff-fix-before-t18721-oblique.jpg](114826-w2c-places-cliff-fix-before-t18721-oblique.jpg) |
| 11:48:48 | [114848-w2c-places-cliff-fix-before-t18721-eye.jpg](114848-w2c-places-cliff-fix-before-t18721-eye.jpg) |
| 11:49:10 | [114910-w2c-places-cliff-fix-after-t7599-top.jpg](114910-w2c-places-cliff-fix-after-t7599-top.jpg) |
| 11:49:33 | [114933-w2c-places-cliff-fix-after-t7599-oblique.jpg](114933-w2c-places-cliff-fix-after-t7599-oblique.jpg) |
| 11:49:55 | [114955-w2c-places-cliff-fix-after-t7599-eye.jpg](114955-w2c-places-cliff-fix-after-t7599-eye.jpg) |
| 11:50:17 | [115017-w2c-places-cliff-fix-after-t1047-top.jpg](115017-w2c-places-cliff-fix-after-t1047-top.jpg) |
| 11:50:39 | [115039-w2c-places-cliff-fix-after-t1047-oblique.jpg](115039-w2c-places-cliff-fix-after-t1047-oblique.jpg) |
| 11:51:01 | [115101-w2c-places-cliff-fix-after-t1047-eye.jpg](115101-w2c-places-cliff-fix-after-t1047-eye.jpg) |
| 11:51:24 | [115124-w2c-places-cliff-fix-after-t12113-top.jpg](115124-w2c-places-cliff-fix-after-t12113-top.jpg) |
| 11:51:46 | [115146-w2c-places-cliff-fix-after-t12113-oblique.jpg](115146-w2c-places-cliff-fix-after-t12113-oblique.jpg) |
| 11:52:08 | [115208-w2c-places-cliff-fix-after-t12113-eye.jpg](115208-w2c-places-cliff-fix-after-t12113-eye.jpg) |
| 11:52:30 | [115230-w2c-places-cliff-fix-after-t15929-top.jpg](115230-w2c-places-cliff-fix-after-t15929-top.jpg) |
| 11:52:52 | [115252-w2c-places-cliff-fix-after-t15929-oblique.jpg](115252-w2c-places-cliff-fix-after-t15929-oblique.jpg) |
| 11:53:15 | [115315-w2c-places-cliff-fix-after-t15929-eye.jpg](115315-w2c-places-cliff-fix-after-t15929-eye.jpg) |
| 11:53:37 | [115337-w2c-places-cliff-fix-after-t18721-top.jpg](115337-w2c-places-cliff-fix-after-t18721-top.jpg) |
| 11:53:59 | [115359-w2c-places-cliff-fix-after-t18721-oblique.jpg](115359-w2c-places-cliff-fix-after-t18721-oblique.jpg) |
| 11:54:21 | [115421-w2c-places-cliff-fix-after-t18721-eye.jpg](115421-w2c-places-cliff-fix-after-t18721-eye.jpg) |
| 11:54:41 | [115441-w2c-places-cliff-fix-before-l2528-top.jpg](115441-w2c-places-cliff-fix-before-l2528-top.jpg) |
| 11:55:00 | [115500-w2c-places-cliff-fix-before-l2528-oblique.jpg](115500-w2c-places-cliff-fix-before-l2528-oblique.jpg) |
| 11:55:19 | [115519-w2c-places-cliff-fix-before-l2528-eye.jpg](115519-w2c-places-cliff-fix-before-l2528-eye.jpg) |
| 11:55:39 | [115539-w2c-places-cliff-fix-before-l1799-top.jpg](115539-w2c-places-cliff-fix-before-l1799-top.jpg) |
| 11:55:58 | [115558-w2c-places-cliff-fix-before-l1799-oblique.jpg](115558-w2c-places-cliff-fix-before-l1799-oblique.jpg) |
| 11:56:17 | [115617-w2c-places-cliff-fix-before-l1799-eye.jpg](115617-w2c-places-cliff-fix-before-l1799-eye.jpg) |
| 11:56:37 | [115637-w2c-places-cliff-fix-before-l2863-top.jpg](115637-w2c-places-cliff-fix-before-l2863-top.jpg) |
| 11:56:56 | [115656-w2c-places-cliff-fix-before-l2863-oblique.jpg](115656-w2c-places-cliff-fix-before-l2863-oblique.jpg) |
| 11:57:15 | [115715-w2c-places-cliff-fix-before-l2863-eye.jpg](115715-w2c-places-cliff-fix-before-l2863-eye.jpg) |
| 11:57:35 | [115735-w2c-places-cliff-fix-after-l2528-top.jpg](115735-w2c-places-cliff-fix-after-l2528-top.jpg) |
| 11:57:54 | [115754-w2c-places-cliff-fix-after-l2528-oblique.jpg](115754-w2c-places-cliff-fix-after-l2528-oblique.jpg) |
| 11:58:13 | [115813-w2c-places-cliff-fix-after-l2528-eye.jpg](115813-w2c-places-cliff-fix-after-l2528-eye.jpg) |
| 11:58:33 | [115833-w2c-places-cliff-fix-after-l1799-top.jpg](115833-w2c-places-cliff-fix-after-l1799-top.jpg) |
| 11:58:52 | [115852-w2c-places-cliff-fix-after-l1799-oblique.jpg](115852-w2c-places-cliff-fix-after-l1799-oblique.jpg) |
| 11:59:11 | [115911-w2c-places-cliff-fix-after-l1799-eye.jpg](115911-w2c-places-cliff-fix-after-l1799-eye.jpg) |
| 11:59:31 | [115931-w2c-places-cliff-fix-after-l2863-top.jpg](115931-w2c-places-cliff-fix-after-l2863-top.jpg) |
| 11:59:50 | [115950-w2c-places-cliff-fix-after-l2863-oblique.jpg](115950-w2c-places-cliff-fix-after-l2863-oblique.jpg) |
| 12:00:09 | [120009-w2c-places-cliff-fix-after-l2863-eye.jpg](120009-w2c-places-cliff-fix-after-l2863-eye.jpg) |
| 12:00:32 | [120032-w2c-places-cliff-fix-after-split14490-top.jpg](120032-w2c-places-cliff-fix-after-split14490-top.jpg) |
| 12:00:54 | [120054-w2c-places-cliff-fix-after-split14490-top-oblique.jpg](120054-w2c-places-cliff-fix-after-split14490-top-oblique.jpg) |
| 12:01:16 | [120116-w2c-places-cliff-fix-after-split14490-eye-west.jpg](120116-w2c-places-cliff-fix-after-split14490-eye-west.jpg) |
| 12:01:38 | [120138-w2c-places-cliff-fix-after-split14490-eye-north.jpg](120138-w2c-places-cliff-fix-after-split14490-eye-north.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-88-closeup-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-88-closeup-after-fix.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-88-top-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-88-top-after-fix.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-left-658-oblique-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-left-658-oblique-after-fix.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-left-658-top-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-left-658-top-after-fix.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-left-70-oblique-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-left-70-oblique-after-fix.jpg) |
| 12:30:09 | [123009-w2c-places-tenerife-2359-issues-roof-left-70-top-after-fix.jpg](123009-w2c-places-tenerife-2359-issues-roof-left-70-top-after-fix.jpg) |
| 12:30:12 | [123012-w2c-places-tenerife-2359-issues-roof-left-658-top-compare-after-a-vs-fix.jpg](123012-w2c-places-tenerife-2359-issues-roof-left-658-top-compare-after-a-vs-fix.jpg) |
| 12:30:12 | [123012-w2c-places-tenerife-2359-issues-roof-left-70-oblique-compare-after-a-vs-fix.jpg](123012-w2c-places-tenerife-2359-issues-roof-left-70-oblique-compare-after-a-vs-fix.jpg) |
| 12:30:12 | [123012-w2c-places-tenerife-2359-issues-roof-left-70-top-compare-after-a-vs-fix.jpg](123012-w2c-places-tenerife-2359-issues-roof-left-70-top-compare-after-a-vs-fix.jpg) |
| 12:30:13 | [123013-w2c-places-tenerife-2359-issues-roof-88-top-compare-today-vs-fix.jpg](123013-w2c-places-tenerife-2359-issues-roof-88-top-compare-today-vs-fix.jpg) |
| 12:30:13 | [123013-w2c-places-tenerife-2359-issues-roof-left-658-oblique-compare-after-a-vs-fix.jpg](123013-w2c-places-tenerife-2359-issues-roof-left-658-oblique-compare-after-a-vs-fix.jpg) |
| 14:32:57 | [143257-houses-doors-door-andorra-before.jpg](143257-houses-doors-door-andorra-before.jpg) |
| 14:33:14 | [143314-houses-doors-door-andorra-after.jpg](143314-houses-doors-door-andorra-after.jpg) |
| 14:33:35 | [143335-houses-doors-door-bf-north-before.jpg](143335-houses-doors-door-bf-north-before.jpg) |
| 14:33:54 | [143354-houses-doors-door-bf-north-after.jpg](143354-houses-doors-door-bf-north-after.jpg) |
| 14:35:16 | [143516-houses-doors-door-bf-north-before.jpg](143516-houses-doors-door-bf-north-before.jpg) |
| 14:35:34 | [143534-houses-doors-door-bf-north-after.jpg](143534-houses-doors-door-bf-north-after.jpg) |
| 20:10:11 | [201011-ocw-home-recovered-wayland.jpg](201011-ocw-home-recovered-wayland.jpg) |
| 20:10:11 | [201011-ocw-home-short-ride-wayland.jpg](201011-ocw-home-short-ride-wayland.jpg) |
| 20:42:26 | [204226-buildings-on-roads-b25757-18826.jpg](204226-buildings-on-roads-b25757-18826.jpg) |
| 20:42:49 | [204249-buildings-on-roads-b12710-19148.jpg](204249-buildings-on-roads-b12710-19148.jpg) |
| 20:43:13 | [204313-buildings-on-roads-b26880-21571.jpg](204313-buildings-on-roads-b26880-21571.jpg) |
| 20:43:36 | [204336-buildings-on-roads-b-5269-10225.jpg](204336-buildings-on-roads-b-5269-10225.jpg) |
| 20:44:00 | [204400-buildings-on-roads-b16893-22055.jpg](204400-buildings-on-roads-b16893-22055.jpg) |
| 20:57:21 | [205721-w2c-places-diag-2528-l2528-before-lowered.png](205721-w2c-places-diag-2528-l2528-before-lowered.png) |
| 20:57:21 | [205721-w2c-places-diag-2528-l2528-before-plan.png](205721-w2c-places-diag-2528-l2528-before-plan.png) |
| 20:57:22 | [205722-w2c-places-diag-2528-l2528-before-zoom-mouth.png](205722-w2c-places-diag-2528-l2528-before-zoom-mouth.png) |
| 20:57:24 | [205724-w2c-places-diag-2528-l2528-before-zoom-wedge.png](205724-w2c-places-diag-2528-l2528-before-zoom-wedge.png) |
| 20:57:25 | [205725-w2c-places-diag-2528-l2528-before-section-lamp.png](205725-w2c-places-diag-2528-l2528-before-section-lamp.png) |
| 20:57:25 | [205725-w2c-places-diag-2528-l2528-before-section-wedge.png](205725-w2c-places-diag-2528-l2528-before-section-wedge.png) |
| 20:57:25 | [205725-w2c-places-diag-2528-l2528-before-zoom-lamp.png](205725-w2c-places-diag-2528-l2528-before-zoom-lamp.png) |
| 20:57:26 | [205726-w2c-places-diag-2528-l2528-before-section-west.png](205726-w2c-places-diag-2528-l2528-before-section-west.png) |
| 20:57:28 | [205728-w2c-places-diag-2528-l2528-after-lowered.png](205728-w2c-places-diag-2528-l2528-after-lowered.png) |
| 20:57:28 | [205728-w2c-places-diag-2528-l2528-after-plan.png](205728-w2c-places-diag-2528-l2528-after-plan.png) |
| 20:57:29 | [205729-w2c-places-diag-2528-l2528-after-zoom-mouth.png](205729-w2c-places-diag-2528-l2528-after-zoom-mouth.png) |
| 20:57:30 | [205730-w2c-places-diag-2528-l2528-after-zoom-wedge.png](205730-w2c-places-diag-2528-l2528-after-zoom-wedge.png) |
| 20:57:31 | [205731-w2c-places-diag-2528-l2528-after-section-lamp.png](205731-w2c-places-diag-2528-l2528-after-section-lamp.png) |
| 20:57:31 | [205731-w2c-places-diag-2528-l2528-after-section-wedge.png](205731-w2c-places-diag-2528-l2528-after-section-wedge.png) |
| 20:57:31 | [205731-w2c-places-diag-2528-l2528-after-zoom-lamp.png](205731-w2c-places-diag-2528-l2528-after-zoom-lamp.png) |
| 20:57:32 | [205732-w2c-places-diag-2528-l2528-after-section-west.png](205732-w2c-places-diag-2528-l2528-after-section-west.png) |
| 20:58:25 | [205825-webxr-black-web-xr-after.jpg](205825-webxr-black-web-xr-after.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-blit-stopped.jpg](205825-webxr-black-web-xr-blit-stopped.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-flat.jpg](205825-webxr-black-web-xr-flat.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-pair.jpg](205825-webxr-black-web-xr-pair.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-unsupported.jpg](205825-webxr-black-web-xr-unsupported.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-beacon-shot.jpg](205825-webxr-black-web-xr-xr-beacon-shot.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-computer-left.jpg](205825-webxr-black-web-xr-xr-computer-left.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-computer-right.jpg](205825-webxr-black-web-xr-xr-computer-right.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-computer.jpg](205825-webxr-black-web-xr-xr-computer.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-copy.png](205825-webxr-black-web-xr-xr-copy.png) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-down.jpg](205825-webxr-black-web-xr-xr-down.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-left.jpg](205825-webxr-black-web-xr-xr-left.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-menu-left.jpg](205825-webxr-black-web-xr-xr-menu-left.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-right.jpg](205825-webxr-black-web-xr-xr-right.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-standing-left.jpg](205825-webxr-black-web-xr-xr-standing-left.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-standing.jpg](205825-webxr-black-web-xr-xr-standing.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-000.jpg](205825-webxr-black-web-xr-xr-sweep-000.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-001.jpg](205825-webxr-black-web-xr-xr-sweep-001.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-002.jpg](205825-webxr-black-web-xr-xr-sweep-002.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-003.jpg](205825-webxr-black-web-xr-xr-sweep-003.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-004.jpg](205825-webxr-black-web-xr-xr-sweep-004.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-005.jpg](205825-webxr-black-web-xr-xr-sweep-005.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-006.jpg](205825-webxr-black-web-xr-xr-sweep-006.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-007.jpg](205825-webxr-black-web-xr-xr-sweep-007.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-008.jpg](205825-webxr-black-web-xr-xr-sweep-008.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-009.jpg](205825-webxr-black-web-xr-xr-sweep-009.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-010.jpg](205825-webxr-black-web-xr-xr-sweep-010.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-011.jpg](205825-webxr-black-web-xr-xr-sweep-011.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-012.jpg](205825-webxr-black-web-xr-xr-sweep-012.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-013.jpg](205825-webxr-black-web-xr-xr-sweep-013.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-014.jpg](205825-webxr-black-web-xr-xr-sweep-014.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-015.jpg](205825-webxr-black-web-xr-xr-sweep-015.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-016.jpg](205825-webxr-black-web-xr-xr-sweep-016.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-017.jpg](205825-webxr-black-web-xr-xr-sweep-017.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-018.jpg](205825-webxr-black-web-xr-xr-sweep-018.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-019.jpg](205825-webxr-black-web-xr-xr-sweep-019.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-020.jpg](205825-webxr-black-web-xr-xr-sweep-020.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-021.jpg](205825-webxr-black-web-xr-xr-sweep-021.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-022.jpg](205825-webxr-black-web-xr-xr-sweep-022.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-023.jpg](205825-webxr-black-web-xr-xr-sweep-023.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-024.jpg](205825-webxr-black-web-xr-xr-sweep-024.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-025.jpg](205825-webxr-black-web-xr-xr-sweep-025.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-026.jpg](205825-webxr-black-web-xr-xr-sweep-026.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-027.jpg](205825-webxr-black-web-xr-xr-sweep-027.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-028.jpg](205825-webxr-black-web-xr-xr-sweep-028.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-029.jpg](205825-webxr-black-web-xr-xr-sweep-029.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-030.jpg](205825-webxr-black-web-xr-xr-sweep-030.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-031.jpg](205825-webxr-black-web-xr-xr-sweep-031.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-032.jpg](205825-webxr-black-web-xr-xr-sweep-032.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-033.jpg](205825-webxr-black-web-xr-xr-sweep-033.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-034.jpg](205825-webxr-black-web-xr-xr-sweep-034.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-035.jpg](205825-webxr-black-web-xr-xr-sweep-035.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-036.jpg](205825-webxr-black-web-xr-xr-sweep-036.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-037.jpg](205825-webxr-black-web-xr-xr-sweep-037.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-038.jpg](205825-webxr-black-web-xr-xr-sweep-038.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-039.jpg](205825-webxr-black-web-xr-xr-sweep-039.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-040.jpg](205825-webxr-black-web-xr-xr-sweep-040.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-041.jpg](205825-webxr-black-web-xr-xr-sweep-041.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-042.jpg](205825-webxr-black-web-xr-xr-sweep-042.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-043.jpg](205825-webxr-black-web-xr-xr-sweep-043.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-044.jpg](205825-webxr-black-web-xr-xr-sweep-044.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-045.jpg](205825-webxr-black-web-xr-xr-sweep-045.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-046.jpg](205825-webxr-black-web-xr-xr-sweep-046.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep-047.jpg](205825-webxr-black-web-xr-xr-sweep-047.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-sweep.mp4](205825-webxr-black-web-xr-xr-sweep.mp4) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-turned.jpg](205825-webxr-black-web-xr-xr-turned.jpg) |
| 20:58:25 | [205825-webxr-black-web-xr-xr-view.jpg](205825-webxr-black-web-xr-xr-view.jpg) |
| 20:59:34 | [205934-w2c-places-diag-2528-l2528-before-plan.png](205934-w2c-places-diag-2528-l2528-before-plan.png) |
| 20:59:35 | [205935-w2c-places-diag-2528-l2528-before-zoom-mouth.png](205935-w2c-places-diag-2528-l2528-before-zoom-mouth.png) |
| 20:59:36 | [205936-w2c-places-diag-2528-l2528-before-zoom-wedge.png](205936-w2c-places-diag-2528-l2528-before-zoom-wedge.png) |
| 20:59:37 | [205937-w2c-places-diag-2528-l2528-before-zoom-lamp.png](205937-w2c-places-diag-2528-l2528-before-zoom-lamp.png) |
| 20:59:40 | [205940-w2c-places-diag-2528-l2528-after-plan.png](205940-w2c-places-diag-2528-l2528-after-plan.png) |
| 20:59:41 | [205941-w2c-places-diag-2528-l2528-after-zoom-mouth.png](205941-w2c-places-diag-2528-l2528-after-zoom-mouth.png) |
| 20:59:42 | [205942-w2c-places-diag-2528-l2528-after-zoom-wedge.png](205942-w2c-places-diag-2528-l2528-after-zoom-wedge.png) |
| 20:59:43 | [205943-w2c-places-diag-2528-l2528-after-zoom-lamp.png](205943-w2c-places-diag-2528-l2528-after-zoom-lamp.png) |
| 21:25:41 | [212541-961263c9-dirty-shot-folders.jpg](212541-961263c9-dirty-shot-folders.jpg) |
| 21:26:29 | [212629-961263c9-dirty-shot-move-question.jpg](212629-961263c9-dirty-shot-move-question.jpg) |
| 21:27:19 | [212719-961263c9-dirty-shot-migrate-question.jpg](212719-961263c9-dirty-shot-migrate-question.jpg) |
| 21:28:38 | [212838-w2c-places-diag-2528-renders-after-mouth-top.jpg](212838-w2c-places-diag-2528-renders-after-mouth-top.jpg) |
| 21:28:57 | [212857-w2c-places-diag-2528-renders-after-mouth-eye.jpg](212857-w2c-places-diag-2528-renders-after-mouth-eye.jpg) |
| 21:29:16 | [212916-w2c-places-diag-2528-renders-after-wedge-oblique.jpg](212916-w2c-places-diag-2528-renders-after-wedge-oblique.jpg) |
| 21:29:36 | [212936-w2c-places-diag-2528-renders-after-wedge-eye.jpg](212936-w2c-places-diag-2528-renders-after-wedge-eye.jpg) |
| 21:29:56 | [212956-w2c-places-diag-2528-renders-after-lamp-top.jpg](212956-w2c-places-diag-2528-renders-after-lamp-top.jpg) |
| 21:30:15 | [213015-w2c-places-diag-2528-renders-after-lamp-eye.jpg](213015-w2c-places-diag-2528-renders-after-lamp-eye.jpg) |
| 21:30:35 | [213035-w2c-places-diag-2528-renders-before-mouth-top.jpg](213035-w2c-places-diag-2528-renders-before-mouth-top.jpg) |
| 21:30:55 | [213055-w2c-places-diag-2528-renders-before-mouth-eye.jpg](213055-w2c-places-diag-2528-renders-before-mouth-eye.jpg) |
| 21:31:14 | [213114-w2c-places-diag-2528-renders-before-wedge-oblique.jpg](213114-w2c-places-diag-2528-renders-before-wedge-oblique.jpg) |
| 21:31:34 | [213134-w2c-places-diag-2528-renders-before-wedge-eye.jpg](213134-w2c-places-diag-2528-renders-before-wedge-eye.jpg) |
| 21:31:53 | [213153-w2c-places-diag-2528-renders-before-lamp-top.jpg](213153-w2c-places-diag-2528-renders-before-lamp-top.jpg) |
| 21:32:13 | [213213-w2c-places-diag-2528-renders-before-lamp-eye.jpg](213213-w2c-places-diag-2528-renders-before-lamp-eye.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-eye-cap05.jpg](214540-w2c-places-rule-variants-lA-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-eye-cap10.jpg](214540-w2c-places-rule-variants-lA-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-eye-compare.jpg](214540-w2c-places-rule-variants-lA-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-eye-strict.jpg](214540-w2c-places-rule-variants-lA-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-top-cap05.jpg](214540-w2c-places-rule-variants-lA-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-top-cap10.jpg](214540-w2c-places-rule-variants-lA-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-top-compare.jpg](214540-w2c-places-rule-variants-lA-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lA-top-strict.jpg](214540-w2c-places-rule-variants-lA-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-eye-cap05.jpg](214540-w2c-places-rule-variants-lB-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-eye-cap10.jpg](214540-w2c-places-rule-variants-lB-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-eye-compare.jpg](214540-w2c-places-rule-variants-lB-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-eye-strict.jpg](214540-w2c-places-rule-variants-lB-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-top-cap05.jpg](214540-w2c-places-rule-variants-lB-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-top-cap10.jpg](214540-w2c-places-rule-variants-lB-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-top-compare.jpg](214540-w2c-places-rule-variants-lB-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lB-top-strict.jpg](214540-w2c-places-rule-variants-lB-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-eye-cap05.jpg](214540-w2c-places-rule-variants-lC-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-eye-cap10.jpg](214540-w2c-places-rule-variants-lC-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-eye-compare.jpg](214540-w2c-places-rule-variants-lC-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-eye-strict.jpg](214540-w2c-places-rule-variants-lC-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-top-cap05.jpg](214540-w2c-places-rule-variants-lC-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-top-cap10.jpg](214540-w2c-places-rule-variants-lC-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-top-compare.jpg](214540-w2c-places-rule-variants-lC-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-lC-top-strict.jpg](214540-w2c-places-rule-variants-lC-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-eye-cap05.jpg](214540-w2c-places-rule-variants-t2359-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-eye-cap10.jpg](214540-w2c-places-rule-variants-t2359-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-eye-compare.jpg](214540-w2c-places-rule-variants-t2359-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-eye-strict.jpg](214540-w2c-places-rule-variants-t2359-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-top-cap05.jpg](214540-w2c-places-rule-variants-t2359-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-top-cap10.jpg](214540-w2c-places-rule-variants-t2359-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-top-compare.jpg](214540-w2c-places-rule-variants-t2359-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-t2359-top-strict.jpg](214540-w2c-places-rule-variants-t2359-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-eye-cap05.jpg](214540-w2c-places-rule-variants-tA-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-eye-cap10.jpg](214540-w2c-places-rule-variants-tA-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-eye-compare.jpg](214540-w2c-places-rule-variants-tA-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-eye-strict.jpg](214540-w2c-places-rule-variants-tA-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-top-cap05.jpg](214540-w2c-places-rule-variants-tA-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-top-cap10.jpg](214540-w2c-places-rule-variants-tA-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-top-compare.jpg](214540-w2c-places-rule-variants-tA-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tA-top-strict.jpg](214540-w2c-places-rule-variants-tA-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-eye-cap05.jpg](214540-w2c-places-rule-variants-tB-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-eye-cap10.jpg](214540-w2c-places-rule-variants-tB-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-eye-compare.jpg](214540-w2c-places-rule-variants-tB-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-eye-strict.jpg](214540-w2c-places-rule-variants-tB-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-top-cap05.jpg](214540-w2c-places-rule-variants-tB-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-top-cap10.jpg](214540-w2c-places-rule-variants-tB-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-top-compare.jpg](214540-w2c-places-rule-variants-tB-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tB-top-strict.jpg](214540-w2c-places-rule-variants-tB-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-eye-cap05.jpg](214540-w2c-places-rule-variants-tC-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-eye-cap10.jpg](214540-w2c-places-rule-variants-tC-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-eye-compare.jpg](214540-w2c-places-rule-variants-tC-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-eye-strict.jpg](214540-w2c-places-rule-variants-tC-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-top-cap05.jpg](214540-w2c-places-rule-variants-tC-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-top-cap10.jpg](214540-w2c-places-rule-variants-tC-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-top-compare.jpg](214540-w2c-places-rule-variants-tC-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tC-top-strict.jpg](214540-w2c-places-rule-variants-tC-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-eye-cap05.jpg](214540-w2c-places-rule-variants-tD-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-eye-cap10.jpg](214540-w2c-places-rule-variants-tD-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-eye-compare.jpg](214540-w2c-places-rule-variants-tD-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-eye-strict.jpg](214540-w2c-places-rule-variants-tD-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-top-cap05.jpg](214540-w2c-places-rule-variants-tD-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-top-cap10.jpg](214540-w2c-places-rule-variants-tD-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-top-compare.jpg](214540-w2c-places-rule-variants-tD-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tD-top-strict.jpg](214540-w2c-places-rule-variants-tD-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-eye-cap05.jpg](214540-w2c-places-rule-variants-tE-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-eye-cap10.jpg](214540-w2c-places-rule-variants-tE-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-eye-compare.jpg](214540-w2c-places-rule-variants-tE-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-eye-strict.jpg](214540-w2c-places-rule-variants-tE-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-top-cap05.jpg](214540-w2c-places-rule-variants-tE-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-top-cap10.jpg](214540-w2c-places-rule-variants-tE-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-top-compare.jpg](214540-w2c-places-rule-variants-tE-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tE-top-strict.jpg](214540-w2c-places-rule-variants-tE-top-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-eye-cap05.jpg](214540-w2c-places-rule-variants-tF-eye-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-eye-cap10.jpg](214540-w2c-places-rule-variants-tF-eye-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-eye-compare.jpg](214540-w2c-places-rule-variants-tF-eye-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-eye-strict.jpg](214540-w2c-places-rule-variants-tF-eye-strict.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-top-cap05.jpg](214540-w2c-places-rule-variants-tF-top-cap05.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-top-cap10.jpg](214540-w2c-places-rule-variants-tF-top-cap10.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-top-compare.jpg](214540-w2c-places-rule-variants-tF-top-compare.jpg) |
| 21:45:40 | [214540-w2c-places-rule-variants-tF-top-strict.jpg](214540-w2c-places-rule-variants-tF-top-strict.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-after.jpg](215414-webxr-black-web-xr-after.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-blit-stopped.jpg](215414-webxr-black-web-xr-blit-stopped.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-flat.jpg](215414-webxr-black-web-xr-flat.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-pair.jpg](215414-webxr-black-web-xr-pair.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-unsupported.jpg](215414-webxr-black-web-xr-unsupported.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-beacon-shot.jpg](215414-webxr-black-web-xr-xr-beacon-shot.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-computer-left.jpg](215414-webxr-black-web-xr-xr-computer-left.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-computer-right.jpg](215414-webxr-black-web-xr-xr-computer-right.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-computer.jpg](215414-webxr-black-web-xr-xr-computer.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-copy.png](215414-webxr-black-web-xr-xr-copy.png) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-down.jpg](215414-webxr-black-web-xr-xr-down.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-left.jpg](215414-webxr-black-web-xr-xr-left.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-menu-left.jpg](215414-webxr-black-web-xr-xr-menu-left.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-right.jpg](215414-webxr-black-web-xr-xr-right.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-standing-left.jpg](215414-webxr-black-web-xr-xr-standing-left.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-standing.jpg](215414-webxr-black-web-xr-xr-standing.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-000.jpg](215414-webxr-black-web-xr-xr-sweep-000.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-001.jpg](215414-webxr-black-web-xr-xr-sweep-001.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-002.jpg](215414-webxr-black-web-xr-xr-sweep-002.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-003.jpg](215414-webxr-black-web-xr-xr-sweep-003.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-004.jpg](215414-webxr-black-web-xr-xr-sweep-004.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-005.jpg](215414-webxr-black-web-xr-xr-sweep-005.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-006.jpg](215414-webxr-black-web-xr-xr-sweep-006.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-007.jpg](215414-webxr-black-web-xr-xr-sweep-007.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-008.jpg](215414-webxr-black-web-xr-xr-sweep-008.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-009.jpg](215414-webxr-black-web-xr-xr-sweep-009.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-010.jpg](215414-webxr-black-web-xr-xr-sweep-010.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-011.jpg](215414-webxr-black-web-xr-xr-sweep-011.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-012.jpg](215414-webxr-black-web-xr-xr-sweep-012.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-013.jpg](215414-webxr-black-web-xr-xr-sweep-013.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-014.jpg](215414-webxr-black-web-xr-xr-sweep-014.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-015.jpg](215414-webxr-black-web-xr-xr-sweep-015.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-016.jpg](215414-webxr-black-web-xr-xr-sweep-016.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-017.jpg](215414-webxr-black-web-xr-xr-sweep-017.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-018.jpg](215414-webxr-black-web-xr-xr-sweep-018.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-019.jpg](215414-webxr-black-web-xr-xr-sweep-019.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-020.jpg](215414-webxr-black-web-xr-xr-sweep-020.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-021.jpg](215414-webxr-black-web-xr-xr-sweep-021.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-022.jpg](215414-webxr-black-web-xr-xr-sweep-022.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-023.jpg](215414-webxr-black-web-xr-xr-sweep-023.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-024.jpg](215414-webxr-black-web-xr-xr-sweep-024.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-025.jpg](215414-webxr-black-web-xr-xr-sweep-025.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-026.jpg](215414-webxr-black-web-xr-xr-sweep-026.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-027.jpg](215414-webxr-black-web-xr-xr-sweep-027.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-028.jpg](215414-webxr-black-web-xr-xr-sweep-028.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-029.jpg](215414-webxr-black-web-xr-xr-sweep-029.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-030.jpg](215414-webxr-black-web-xr-xr-sweep-030.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-031.jpg](215414-webxr-black-web-xr-xr-sweep-031.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-032.jpg](215414-webxr-black-web-xr-xr-sweep-032.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-033.jpg](215414-webxr-black-web-xr-xr-sweep-033.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-034.jpg](215414-webxr-black-web-xr-xr-sweep-034.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-035.jpg](215414-webxr-black-web-xr-xr-sweep-035.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-036.jpg](215414-webxr-black-web-xr-xr-sweep-036.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-037.jpg](215414-webxr-black-web-xr-xr-sweep-037.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-038.jpg](215414-webxr-black-web-xr-xr-sweep-038.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-039.jpg](215414-webxr-black-web-xr-xr-sweep-039.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-040.jpg](215414-webxr-black-web-xr-xr-sweep-040.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-041.jpg](215414-webxr-black-web-xr-xr-sweep-041.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-042.jpg](215414-webxr-black-web-xr-xr-sweep-042.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-043.jpg](215414-webxr-black-web-xr-xr-sweep-043.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-044.jpg](215414-webxr-black-web-xr-xr-sweep-044.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-045.jpg](215414-webxr-black-web-xr-xr-sweep-045.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-046.jpg](215414-webxr-black-web-xr-xr-sweep-046.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep-047.jpg](215414-webxr-black-web-xr-xr-sweep-047.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-sweep.mp4](215414-webxr-black-web-xr-xr-sweep.mp4) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-turned.jpg](215414-webxr-black-web-xr-xr-turned.jpg) |
| 21:54:14 | [215414-webxr-black-web-xr-xr-view.jpg](215414-webxr-black-web-xr-xr-view.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-after.jpg](224443-webxr-quest-web-xr-after.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-blit-stopped.jpg](224443-webxr-quest-web-xr-blit-stopped.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-flat.jpg](224443-webxr-quest-web-xr-flat.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-pair.jpg](224443-webxr-quest-web-xr-pair.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-beacon-shot.jpg](224443-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-computer-left.jpg](224443-webxr-quest-web-xr-xr-computer-left.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-computer-right.jpg](224443-webxr-quest-web-xr-xr-computer-right.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-computer.jpg](224443-webxr-quest-web-xr-xr-computer.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-copy.png](224443-webxr-quest-web-xr-xr-copy.png) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-down.jpg](224443-webxr-quest-web-xr-xr-down.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-left.jpg](224443-webxr-quest-web-xr-xr-left.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-menu-left.jpg](224443-webxr-quest-web-xr-xr-menu-left.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-right.jpg](224443-webxr-quest-web-xr-xr-right.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-standing-left.jpg](224443-webxr-quest-web-xr-xr-standing-left.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-standing.jpg](224443-webxr-quest-web-xr-xr-standing.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-000.jpg](224443-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-001.jpg](224443-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-002.jpg](224443-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-003.jpg](224443-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-004.jpg](224443-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-005.jpg](224443-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-006.jpg](224443-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-007.jpg](224443-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-008.jpg](224443-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-009.jpg](224443-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-010.jpg](224443-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-011.jpg](224443-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-012.jpg](224443-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-013.jpg](224443-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-014.jpg](224443-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-015.jpg](224443-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-016.jpg](224443-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-017.jpg](224443-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-018.jpg](224443-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-019.jpg](224443-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-020.jpg](224443-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-021.jpg](224443-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-022.jpg](224443-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-023.jpg](224443-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-024.jpg](224443-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-025.jpg](224443-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-026.jpg](224443-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-027.jpg](224443-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-028.jpg](224443-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-029.jpg](224443-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-030.jpg](224443-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-031.jpg](224443-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-032.jpg](224443-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-033.jpg](224443-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-034.jpg](224443-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-035.jpg](224443-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-036.jpg](224443-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-037.jpg](224443-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-038.jpg](224443-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-039.jpg](224443-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-040.jpg](224443-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-041.jpg](224443-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-042.jpg](224443-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-043.jpg](224443-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-044.jpg](224443-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-045.jpg](224443-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-046.jpg](224443-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep-047.jpg](224443-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-sweep.mp4](224443-webxr-quest-web-xr-xr-sweep.mp4) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-turned.jpg](224443-webxr-quest-web-xr-xr-turned.jpg) |
| 22:44:43 | [224443-webxr-quest-web-xr-xr-view.jpg](224443-webxr-quest-web-xr-xr-view.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-after.jpg](231244-webxr-quest-web-xr-after.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-blit-stopped.jpg](231244-webxr-quest-web-xr-blit-stopped.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-flat.jpg](231244-webxr-quest-web-xr-flat.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-lit-errors.jpg](231244-webxr-quest-web-xr-lit-errors.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-pair.jpg](231244-webxr-quest-web-xr-pair.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-unsupported.jpg](231244-webxr-quest-web-xr-unsupported.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-beacon-shot.jpg](231244-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-computer-left.jpg](231244-webxr-quest-web-xr-xr-computer-left.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-computer-right.jpg](231244-webxr-quest-web-xr-xr-computer-right.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-computer.jpg](231244-webxr-quest-web-xr-xr-computer.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-copy.png](231244-webxr-quest-web-xr-xr-copy.png) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-down.jpg](231244-webxr-quest-web-xr-xr-down.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-left.jpg](231244-webxr-quest-web-xr-xr-left.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-menu-left.jpg](231244-webxr-quest-web-xr-xr-menu-left.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-right.jpg](231244-webxr-quest-web-xr-xr-right.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-standing-left.jpg](231244-webxr-quest-web-xr-xr-standing-left.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-standing.jpg](231244-webxr-quest-web-xr-xr-standing.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-000.jpg](231244-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-001.jpg](231244-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-002.jpg](231244-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-003.jpg](231244-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-004.jpg](231244-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-005.jpg](231244-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-006.jpg](231244-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-007.jpg](231244-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-008.jpg](231244-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-009.jpg](231244-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-010.jpg](231244-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-011.jpg](231244-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-012.jpg](231244-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-013.jpg](231244-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-014.jpg](231244-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-015.jpg](231244-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-016.jpg](231244-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-017.jpg](231244-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-018.jpg](231244-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-019.jpg](231244-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-020.jpg](231244-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-021.jpg](231244-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-022.jpg](231244-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-023.jpg](231244-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-024.jpg](231244-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-025.jpg](231244-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-026.jpg](231244-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-027.jpg](231244-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-028.jpg](231244-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-029.jpg](231244-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-030.jpg](231244-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-031.jpg](231244-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-032.jpg](231244-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-033.jpg](231244-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-034.jpg](231244-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-035.jpg](231244-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-036.jpg](231244-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-037.jpg](231244-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-038.jpg](231244-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-039.jpg](231244-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-040.jpg](231244-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-041.jpg](231244-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-042.jpg](231244-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-043.jpg](231244-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-044.jpg](231244-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-045.jpg](231244-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-046.jpg](231244-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep-047.jpg](231244-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-sweep.mp4](231244-webxr-quest-web-xr-xr-sweep.mp4) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-turned.jpg](231244-webxr-quest-web-xr-xr-turned.jpg) |
| 23:12:44 | [231244-webxr-quest-web-xr-xr-view.jpg](231244-webxr-quest-web-xr-xr-view.jpg) |
| 23:13:22 | [231322-e21e26c4-dirty-shot-wayland-car-slope-side.jpg](231322-e21e26c4-dirty-shot-wayland-car-slope-side.jpg) |
| 23:23:28 | [232328-e21e26c4-dirty-video-wayland-car-slope-side.jpg](232328-e21e26c4-dirty-video-wayland-car-slope-side.jpg) |
| 23:23:28 | [232328-e21e26c4-dirty-video-wayland-car-slope-side.mp4](232328-e21e26c4-dirty-video-wayland-car-slope-side.mp4) |
