# OCW build diary – day 51, 2026-12-31

33 commits (24 merges), +5568 / −297 lines, 0 images, 0 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:01 | `87dd9735` | Keep one continuous barrier on shared bridges and leave road surfaces clear |
| 00:02 | `add039d8` (merge) | Merge main after #23 into bridge parapets |
| 00:41 | `4bb31026` | Exercise seven available workshop pages on each test bike |
| 02:29 | `2043232c` (merge) | Bring the verified purchase correction from #24 into the workshop |
| 02:29 | `4937fb40` | Name the workshop picture node query |
| 02:30 | `80c3ea99` | Pause ride tips while the browser workshop is open |
| 03:00 | `1bd41e3f` | Prepare junction rules in parallel within each road block |
| 04:10 | `c106fd27` | Level overlapping one-way tunnel lanes without moving the surrounding roads |
| 04:10 | `b652fa37` (merge) | Merge main after #23 into tunnel lane levels |
| 05:04 | `0d35a202` | Keep tunnel sections and layers attached to streamed road pieces |
| 05:38 | `c64afef1` | Keep grass between the ruts of unpaved tracks only |
| 09:00 | `a1fcb48d` | Assign spec versions for #27 at landing: 13.31, 13.30 |
| 11:08 | `28637acb` (merge) | Merge pull request #27 from newkit/codex/web-location-ar |
| 11:09 | `17bcdd8f` (merge) | Merge main into #24 and assign spec 13.32 |
| 11:11 | `ef39bdaf` (merge) | Check #25 on top of #24 and assign spec 13.33 |
| 11:11 | `5c741d21` (merge) | Check #26 on top of #25 and assign spec 13.34 |
| 12:12 | `17c895f0` (merge) | Merge #24 (codex/purchase-one-intent) into the joint integration branch |
| 12:12 | `1853d3e9` (merge) | Merge #25 (codex/vr-junction) into the joint integration branch |
| 12:12 | `469965df` (merge) | Merge #26 (codex/road-place-levels) into the joint integration branch |
| 12:12 | `b4819fd2` (merge) | Merge #28 (codex/water-detail-builds) into the joint integration branch |
| 12:12 | `9dc083b2` (merge) | Merge #29 (codex/webkit-dressing-room) into the joint integration branch |
| 12:12 | `fc7d5b64` (merge) | Merge #30 (codex/bridge-parapets) into the joint integration branch |
| 12:12 | `0f667a11` (merge) | Merge #31 (codex/tenerife-steep-roads) into the joint integration branch |
| 12:12 | `f9bbbd91` (merge) | Merge #32 (codex/web-forget-power) into the joint integration branch |
| 12:12 | `52ed872f` (merge) | Merge #33 (codex/junction-preview-check) into the joint integration branch |
| 12:13 | `031bbda8` (merge) | Merge #34 (codex/dashboard-workflow-reviewers) into the joint integration branch |
| 12:13 | `0f3d9814` (merge) | Merge #35 (codex/masca-ride-check) into the joint integration branch |
| 12:13 | `c79717ff` (merge) | Merge #36 (codex/map-junction-workers) into the joint integration branch |
| 12:13 | `056be27f` (merge) | Merge #37 (codex/workshop-stage-5) into the joint integration branch |
| 12:13 | `d012e152` (merge) | Merge #38 (codex/tunnel-lane-levels) into the joint integration branch |
| 12:13 | `c6610a12` (merge) | Merge #39 (codex/tunnel-block-sections) into the joint integration branch |
| 12:13 | `5bb3f79e` (merge) | Merge #40 (codex/track-grass) into the joint integration branch |
| 16:16 | `5764d1ec` (merge) | Merge pull request #41 from newkit/codex/24-40-merge |

## Builds and build servers

0 build/test runs on the build machines, 0.0 h in total, 0 failed; 1436 server samples; cargo compiled 0 crates in 0.0 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| <machine> | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| leela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 61% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| marge | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| ocw-ibg-build | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| paris | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |

## CO2 footprint (estimate)

**≈ 0.21 kg CO2e (0.072–0.46)** – about as much as charging a phone 32 times. 0.60 kWh (0.24–1.1). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 0 | 0 | 0–0 |
| Build machines and coordinator | 0.60 | 0.21 | 0.072–0.46 |
| **Total** | 0.60 | 0.21 | 0.072–0.46 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| deb | 24.0 (all day) | 0.60 | 0.21 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 0 (0–0) |

## Prompts

1 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 15:42 | how can i get more hearts |

## Features

21 spec versions added, 21 landed by a merge; 0 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 13.30 | Show where I am in the browser | 10:08 `28637acb` (merge) | – |
| 13.31 | Look around with the phone | 10:08 `28637acb` (merge) | – |
| 13.32 | With an account, a purchase, sale or repair whose answer was lost is not booked a second time when the rider presses again | 15:16 `5764d1ec` (merge) | – |
| 13.33 | The VR page keeps *Enter VR* clear of the junction arrows and puts the trainer panel behind a *Pair trainer* button | 15:16 `5764d1ec` (merge) | – |
| 13.34 | A ramp crossing back over its own tunnel stays on the upper level | 15:16 `5764d1ec` (merge) | – |
| 13.35 | The region build can make the detailed water | 15:16 `5764d1ec` (merge) | – |
| 13.36 | Detailed water runs out into the plain stream without an edge, covers five times as much, and nothing grown stands in it | 15:16 `5764d1ec` (merge) | – |
| 13.37 | Safari keeps the rider and the floor in the workshop's dressing room | 15:16 `5764d1ec` (merge) | – |
| 13.38 | One barrier between a road and a footway on a bridge | 15:16 `5764d1ec` (merge) | – |
| 13.39 | The world check lists where the ridden road is unusually steep | 15:16 `5764d1ec` (merge) | – |
| 13.40 | Stopping the browser's sensor bridge releases the last measured watts | 15:16 `5764d1ec` (merge) | – |
| 13.41 | The browser junction check fails on uncaught page errors | 15:16 `5764d1ec` (merge) | – |
| 13.42 | The build dashboard keeps workflow reviewers separate | 15:16 `5764d1ec` (merge) | – |
| 13.43 | Saved routes continue across road joins even when the stored distances round down | 15:16 `5764d1ec` (merge) | – |
| 13.44 | Build junction rules on several cores within one road block | 15:16 `5764d1ec` (merge) | – |
| 13.45 | The workshop has three tabs and one page per choice | 15:16 `5764d1ec` (merge) | – |
| 13.46 | The workshop shows wheels and gears in full and turns each part or outfit to show what differs | 15:16 `5764d1ec` (merge) | – |
| 13.47 | Ride tips wait while the workshop is open | 15:16 `5764d1ec` (merge) | – |
| 13.48 | Keep opposite lanes in one tunnel at one height | 15:16 `5764d1ec` (merge) | – |
| 13.49 | Road markings reach the tunnel mouth across a block boundary | 15:16 `5764d1ec` (merge) | – |
| 13.50 | Paved tracks keep their surface between the wheel ruts | 15:16 `5764d1ec` (merge) | – |

Releases:

- 21:11 v0.2.18 (pre-release)

## Incidents

5 collected (machine-offline 4, machine-online 1), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | ocw-ibg-build | ocw-ibg-build unreachable (no route to host) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 02:41 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 02:44 | machine-online | Win11Builder | Win11Builder back online |
| 14:44 | machine-offline | leela | leela unreachable (timeout) |

## Media

| Time | File |
|---|---|
