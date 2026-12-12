# OCW build diary – day 30, 2026-12-10

25 commits (5 merges), +6041 / −300 lines, 855 images, 11 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:00 | `3f876e3a` | Scene car-slope-vaduz: vehicles on a 20 % road above Vaduz from the side |
| 00:08 | `610871b2` | Dev command traffic.demo and scenes car-slope-right / -left: a car, van, bus and lorry in both lanes on the 20 % Vaduz - Malbun road |
| 00:09 | `6fbc3e47` | The moves' sidecar rewrite works on Windows: sidecars read and written as TOML, paths compared as paths (literal strings and mixed separators were missed) (spec 3.2.4a) |
| 00:10 | `da7a0a10` (merge) | Merge origin/main into merge/ocw-home: spec 3.2.4a's stages renumbered to v9.06 (stage 1) and v9.07 (stage 2, joined) above main's 9.05 |
| 00:23 | `4ca6b5ee` | scripts/ocw-home-ride-shots.sh: a finished ride's folder and its history page in a scratch OCW folder with the virtual trainer (spec 3.2.4a) |
| 08:46 | `2ac4bf12` | Memory guards on deb: scripts/capped.sh runs heavy local jobs in a memory-capped unit; the dashboard warns at 85 % memory used and names the biggest units (v1.17.0) |
| 08:50 | `8f6eaef5` | Buildings standing in the road: the road narrowed only beside the house to at least 1 m, kerb and sidewalk dropped there, else the house cut back; canopies only where OSM shows them over the road (spec 4.8.13, v9.08) |
| 09:21 | `898ce577` | Wheels on top of the road: the body keeps the road profile's own height (the terrain mesh gave only the slope, it can lie under the drawn road), stands on the wheel meshes' lowest points and the 2 cm road lift; the regression test checks the drawn wheel meshes against the road; scene car-slope-flat |
| 09:26 | `a7dabf36` | WebXR: an XR frame without an app frame shows the last picture again instead of a cleared canvas, and GL errors stop a session only after three black probes in a row past the first 8 s (spec 14I) |
| 09:27 | `564c197f` | A `standalone` quality level for standalone headsets: no far plants (their meshes dropped from the GPU), 2.5 km view, one 512 px shadow cascade over 25 m, render scale 0.6, the highest fixed foveation, 72 Hz (spec 14I, v9.09) |
| 09:27 | `4fa996dd` | WebXR on the Quest 3: the standalone level in the session with its 0.6 layer and 72 Hz, and a warm-up eye that compiles the eyes' pipelines in the flat view instead of at Enter VR (spec 14I, v9.09) |
| 09:27 | `2ece42cf` (merge) | Merge remote-tracking branch 'origin/main' into webxr-quest |
| 11:35 | `a96e62eb` | Junction heights: touching roads are levelled in the height solve before places, strips and meshes are built (spec 4.8.10 W2c; scratch measurement, not merged) |
| 11:37 | `0b3ec322` | WebXR: the app updates and draws in every XR frame also when the page has no focus – it drew outside them on a timer and the headset got a cleared canvas; the repeat-the-last-picture attempt dropped, presents inside / outside the XR frames logged (spec 14I, v9.09) |
| 14:09 | `7b66ffd5` (merge) | Merge remote-tracking branch 'origin/car-slope' into merge/car-slope |
| 14:09 | `8f1294d3` | Fixed: vehicles on slopes stand on all wheels, pitching and rolling with the road (spec v9.09) |
| 14:13 | `a5129ede` | Buildings standing in the road are revisited after the junction fixes: the first count ran on the old, too large junction patches (spec 4.8.13) |
| 14:29 | `31d41535` | Junction heights bounded by the solve without them: pairs and steps taken from a base solve, each road held within 2 m of it (the road taking the ramp) or the 0.3 m cap (the others) and within its class grade + 1 % (spec 4.8.10 W2c; scratch measurement, not merged) |
| 14:43 | `ffd5cd2e` | Street lamps: another level is decided only from OSM (bridge, tunnel, layer); a road nothing separates blocks a lamp's foot at any height, and drawn place surfaces block like roads (spec 4.6, v9.09) |
| 14:49 | `656e4675` (merge) | Merge remote-tracking branch 'origin/main' into merge/car-slope |
| 19:13 | `d5e5d336` (merge) | Merge origin/lamp-levels: street lamp level check (spec 4.6, v9.10) |
| 19:17 | `d01ac925` | Fixed: a place's mouth row in line with a way split no longer takes the next edge's height (tD1 wedge, Tenerife; spec 4.8.10 W2c) |
| 19:32 | `b71e6011` | road-hole-td1: cargo fmt |
| 19:56 | `b7280b55` | road-hole-td1: the regression test checks the row and 2 cm inside (the hand-over's 0.5 m pieces fall 3 cm by 10 cm) |
| 23:38 | `2bb508cd` | Atmospheric fog recorded as its own feature: spec 4.6.4 (v9.11) |

## Builds and build servers

81 build/test runs on the build machines, 34.8 h in total, 6 failed; 1438 server samples; cargo compiled 9285 crates in 7.0 h, 5.2 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 3 | 1.7 | 1.1 | 593 | 0.0 | 1 | 7% |
| Win11Builder | 3 | 1.4 | 0.9 | 630 | 0.0 | 1 | 99% |
| leela | 6 | 1.2 | 0.1 | 62 | 0.0 | 2 | 33% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| marge | 69 | 30.5 | 4.8 | 8000 | 5.2 | 2 | 100% |

Failed runs:

- 09:21 leela: `source ~/.cargo/env; make check > ocw-check.log 2>&1; echo exit=$?; grep -E "tes` (exit 255, log `build-log/092124-leela-662886.log`)
- 08:46 marge: `make check` (exit 2, log `build-log/084652-marge-575346.log`)
- 09:27 leela: `make check > /tmp/ocw-quest-check.log 2>&1; echo "make check exit $?"; grep -E "` (exit 255, log `build-log/092748-leela-669549.log`)
- 15:13 marge: `make check > /tmp/lamp-levels-check.log 2>&1; rc=$?; tail -40 /tmp/lamp-levels-c` (exit 2, log `build-log/151348-marge-1388530.log`)
- 22:50 Win11Builder: `cargo test --workspace; exit $LASTEXITCODE` (exit 101, log `build-log/225054-Win11Builder-2219128.log`)
- 23:52 Weela: `Set-ExecutionPolicy -Scope Process Bypass -Force; $d="D:\ocw-vr-try"; New-Item -` (exit 255, log `build-log/235212-Weela-2373399.log`)

Longest runs:

- 137 min on marge: `WORLDS=tenerife VARIANTS=jh2 JH=jh2 bash scripts/junction-heights-check.sh build`
- 136 min on marge: `bash k0run.sh > ~/k0run3.log 2>&1; grep -E "^===|no points|DGM1|LoD2|NO |DTM|lic`
- 136 min on marge: `bash k0run.sh > ~/k0run.log 2>&1; tail -3 ~/k0run.log`
- 83 min on marge: `make check > /tmp/ocw-quest-check.log 2>&1; echo "make check exit $?"; grep -E "`
- 76 min on marge: `WEB_GPU=webxr scripts/build-web.sh && { scripts/test-web-xr.py --out test-output`

## Token usage

252.8 M tokens in 1,408 model messages (output 1.0 M, cache reads 233.8 M, cache writes 18.0 M, uncached input 3 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 145.7 M | 526 k | 883 |
| Worlds & terrain | 41.3 M | 125 k | 195 |
| Planning & spec | 30.3 M | 233 k | 146 |
| Build, release & infra | 22.5 M | 131 k | 134 |
| Sky, time & weather | 9.5 M | 17 k | 33 |
| Art project | 1.3 M | 5 k | 4 |
| Multiplayer & server | 1.2 M | 2 k | 6 |
| Materials & look | 1.1 M | 3 k | 7 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Lamp check: OSM levels + places | Worlds & terrain | 29.3 M | 96 k |
| agent: Fix black screen in WebXR headset | Other | 25.6 M | 46 k |
| agent: Count connected vs touching pairs | Other | 17.1 M | 86 k |
| agent: Diagnose road hole at tD1 | Other | 15.6 M | 61 k |
| agent: Fix cars floating on slopes | Other | 15.1 M | 38 k |
| agent: Join ~/OCW stages and merge | Other | 14.6 M | 20 k |
| agent: Junction heights: final-height pass | Other | 12.5 M | 60 k |
| agent: Log window inside the VR view | Planning & spec | 10.5 M | 60 k |
| agent: Profiling for the VR app | Planning & spec | 10.1 M | 84 k |
| coordination: deb had an OOM tonight, investigate what triggered it and propose solution. chec… | Sky, time & weather | 9.5 M | 17 k |
| agent: Buildings in road: 1 m rule + canopy count | Build, release & infra | 9.5 M | 72 k |
| agent: Junction height matching: count + renders | Other | 8.0 M | 12 k |
| agent: Karlsruhe K0: fetch data for the box | Other | 7.8 M | 40 k |
| agent: Day video 2026-12-09 | Other | 6.8 M | 17 k |
| coordination: can you also start preparing the new, bigger black forest (bf) map going up to k… | Worlds & terrain | 6.5 M | 22 k |
| agent: Fix black picture in Quest 3 VR | Planning & spec | 5.3 M | 74 k |
| agent: Atmospheric fog on all platforms | Other | 4.2 M | 52 k |
| coordination: i booted leela now, so you can use it for building. lets do the VR test on Weela… | Build, release & infra | 4.1 M | 18 k |
| agent: OCW: capped wrapper + 85% memory alert | Other | 2.7 M | 18 k |
| coordination: build the map on marge | Build, release & infra | 2.7 M | 6 k |
| coordination: Buildings standing in roads: My proposal is to narrow the road only next to the … | Build, release & infra | 2.7 M | 6 k |
| agent: OCW-ART: render off deb, capped jobs | Other | 2.6 M | 18 k |
| agent: Build Karlsruhe map on marge | Build, release & infra | 2.3 M | 21 k |
| coordination: Where does the height data come from? I mean, is it reliable in OSM, or is it ju… | Worlds & terrain | 2.1 M | 3 k |
| coordination: just to be sure, the w2c and w4 fixes change the world builder, right? after tha… | Worlds & terrain | 2.1 M | 1 k |
| coordination: can you create sketches for the lampf fix and the 2m issue? | Other | 1.8 M | 11 k |
| agent: Merge lamp-levels into main | Other | 1.3 M | 7 k |
| coordination: implement Proposed fixes: 1. Never render on deb (recommended). diary.py render … | Art project | 1.3 M | 5 k |
| agent: Merge car-slope into main | Other | 1.2 M | 5 k |
| agent: Merge car-slope fix to main | Other | 1.1 M | 4 k |
| coordination: Postpone | Other | 1.0 M | 2 k |
| coordination: Well, let's record it for now as a future feature under a specific own number. A… | Planning & spec | 1.0 M | 3 k |
| coordination: whats the status on the world enhancements w2b and next steps? | Worlds & terrain | 972 k | 1 k |
| coordination: merge the lamp check | Other | 970 k | 5 k |
| coordination: Continue all stopped jobs | Other | 925 k | 1 k |
| coordination: can you start the VR desktop app on Wheeler? | Materials & look | 901 k | 2 k |
| coordination: the cars look good now. the height fix, too. about the question for the lamp: ho… | Planning & spec | 812 k | 3 k |
| coordination: Are you using the Bevy feature atmospheric fog? | Other | 771 k | 1 k |
| coordination: could you build the karlsruhe map on weela? | Build, release & infra | 730 k | 3 k |
| coordination: would the xr vr streaming work for the oculus quest 3 ? we did a test with the q… | Planning & spec | 695 k | 1 k |

## CO2 footprint (estimate)

**≈ 7.4 kg CO2e (1.7–37)** – about as much as 72,000 web searches. 20 kWh (6.3–82). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 17 | 6.4 | 1.1–35 |
| Build machines and coordinator | 2.9 | 0.98 | 0.52–1.9 |
| **Total** | 20 | 7.4 | 1.7–37 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Weela | 1.7 busy | 0.13 | 0.046 |
| Win11Builder | 1.4 busy | 0.19 | 0.065 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 0.7 busy | 0.051 | 0.018 |
| marge | 12.6 busy | 1.9 | 0.65 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 4.0 (0.78–21) |
| Planning & spec | 0.81 (0.15–4.3) |
| Worlds & terrain | 0.79 (0.10–4.9) |
| Build, release & infra | 0.57 (0.10–3.1) |
| Sky, time & weather | 0.17 (0.021–1.1) |
| Art project | 0.020 (0.002–0.14) |
| Multiplayer & server | 0.017 (0.001–0.12) |
| Materials & look | 0.017 (0.001–0.12) |

## Prompts

37 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 07:55 | deb had an OOM tonight, investigate what triggered it and propose solution. check background tasks since the user session was down for 7h af |
| 08:44 | implement Proposed fixes:  	1.	Never render on deb (recommended). diary.py render on deb automatically renders on the least busy build machi |
| 08:47 | yeah, i turned off leela and booted quickly as weela (its the same physical machine, just with different OS). then weela went into power sav |
| 08:47 | whats the status on the world enhancements w2b and next steps? |
| 08:49 | Buildings standing in roads: My proposal is to narrow the road only next to the house, to at least 1 m, otherwise cut the house back, and to |
| 08:50 | just to be sure, the w2c and w4 fixes change the world builder, right? after that, building other worlds will leverage from the enhamcements |
| 09:12 | would the xr vr streaming work for the oculus quest 3 ? we did a test with the quest 1 which was succesfull. |
| 09:14 | i booted leela now, so you can use it for building. lets do the VR test on Weela later. |
| 14:08 | the cars look good now. the height fix, too. about the question for the lamp: how can a road 3m below have a street lamp un the surface? |
| 14:13 | what i hear is that the house in rhe road problem was investigated with old junction data. so lets fet the junction fixes in first and then  |
| 14:16 | can you create sketches for the lampf fix and the 2m issue? |
| 14:25 | okay for your proposed lamp fix |
| 14:26 | about the 2m limit: is the pulling and uplevelling of roads minimized? |
| 14:28 | So did you say it's gonna be touched in W4B anyway, and we shouldn't interfere with the planned fix there, maybe? |
| 14:31 | I mean, can we be for sure that if roads are just touching or if there is a junction, is OpenStreetMap data good enough to tell us reliable  |
| 14:34 | Where does the height data come from? I mean, is it reliable in OSM, or is it just the terrain we have and we use? |
| 14:38 | I understand better the problem, and it's important to understand if every junction we build, does it really have a junction in OSM, or do w |
| 14:42 | yes |
| 14:44 | can you also start preparing the new, bigger  black forest (bf) map going up to karlsuhe, as discussed before. do only steps we have done an |
| 19:00 | which is the forest data server? |
| 19:12 | merge the lamp check |
| 22:29 | could you build the karlsruhe map on weela? |
| 22:32 | the weak charger on weela/leela is fixed, note that down |
| 22:35 | [pasted page log left out] |
| 22:39 | Add the log window to the vr window |
| 22:41 | I actually have the problem that once the xr vr app is running, i have no log bc i have to close the app to get back. Can u somehow get the  |
| 22:42 | can you start the VR desktop app on Wheeler? |
| 22:47 | So I think you're doing something substantially wrong because it switches when I click enter VR in the XR VR app. It switches to a full scre |
| 22:48 | And what you said earlier about copying all the files to Wheeler, sure, that will take some time, but wouldn't be the same the case if we bu |
| 22:50 | One question about the forest data. So, were you able to get the forest data from that very same server that is now not available anymore fo |
| 22:50 | And where is the map data available on Marge? |
| 22:50 | Continue all stopped jobs |
| 22:52 | can you also implement some profiling into the VR app? So I think we need to know where the most slowdowns come from, or what's the most res |
| 22:56 | Are you using the Bevy feature atmospheric fog? |
| 23:10 | planning feature, add the atmospheric fog that Bevy shows in the example to OCW. |
| 23:35 | Well, let's record it for now as a future feature under a specific own number. And I would implement it on all platforms, then create this b |
| 23:46 | build the map on marge |

## Features

4 spec versions added, 2 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 9.07 | Every ride's FIT file on disk from the start | 00:10 `da7a0a10` (merge) | – |
| 9.08 | Buildings standing in the road | 08:50 `8f6eaef5` | – |
| 9.09 | Fixed: vehicles on slopes stand on all wheels | 14:09 `8f1294d3` | – |
| 9.10 | Street lamps | 19:13 `d5e5d336` (merge) | ok at 19:13, 103 suites, 5453 passed, 0 failed (commit) |

## Agent jobs

20 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| day-2026-12-09 | day-2026 | 00:00 | 15:18 | reported |  |  |
| a56d1699d3c1e5bdf | merge/ro | 07:56 | 07:56 | merged |  |  |
| webxr-quest | webxr-qu | 07:56 | 23:46 | reported |  |  |
| a2c68c3f05764423b | ocw-home | 08:08 | 08:08 | merged |  | `4ca6b5ee` |
| a78db48dcfa46667a | merge/oc | 08:09 | 08:09 | merged |  | `4ca6b5ee` |
| car-slope-agent | car-slop | 08:23 | 14:52 | merged |  |  |
| merge-car-slope | merge/ca | 08:24 | 14:52 | merged |  |  |
| oom-guard | oom-guar | 08:44 | 10:33 | merged |  |  |
| art-oom | art-oom | 08:52 | 23:46 | reported |  |  |
| buildings-1m | building | 08:56 | 11:43 | reported |  |  |
| agent-abcb427c0435da186 | junction | 11:35 | 11:36 | started |  |  |
| lamp-levels | aaead2a0 | 14:26 | 16:11 | reported |  |  |
| touch-vs-junction | a98dc466 | 14:42 | 16:43 | reported |  |  |
| bf-karlsruhe-k0 | bf-karls | 14:44 | 19:23 | started |  |  |
| road-hole-td1 | road-hol | 18:52 | 20:29 | reported |  |  |
| merge-lamp-levels | merge/la | 19:12 |  | started |  |  |
| xr-black-quest3 | xr-black | 22:47 |  | started |  |  |
| vr-profiling | vr-profi | 22:52 |  | started |  |  |
| atmospheric-fog | atmosphe | 23:36 |  | started |  |  |
| agent-a45fe8c431c37eb8a | a45fe8c4 | 23:46 | 23:46 | reported |  |  |

## Incidents

64 collected (disk-full 2, janitor-delete 27, machine-offline 15, machine-online 14, oom-kill 2, runs-failed 1, unit-failed 3), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 00:25 | oom-kill | deb | OOM killer stopped tmux scope (a terminal session) |
| 01:58 | janitor-delete | marge | janitor delete OCW-merge-4811-merge-4811/target (29.9 GB) |
| 03:46 | janitor-delete | Win11Builder | janitor error  (0.0 GB) |
| 03:46 | janitor-delete | Win11Builder | janitor failed OCW-merge-4811-merge-4811/target (20.5 GB) |
| 03:46 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 03:46 | janitor-delete | Win11Builder | janitor error  (0.0 GB) |
| 03:50 | machine-online | Win11Builder | Win11Builder back online |
| 03:59 | janitor-delete | marge | janitor delete OCW-merge-2b2-merge-2b2/target (37.0 GB) |
| 04:52 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:02 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 07:41 | machine-offline | leela | leela unreachable (timeout) |
| 07:43 | machine-online | Weela | Weela back online |
| 07:55 | machine-offline | Weela | Weela unreachable (timeout) |
| 08:13 | janitor-delete | marge | janitor delete OCW-merge-ocw-home/target (43.1 GB) |
| 08:14 | janitor-delete | Win11Builder | janitor delete OCW-merge-ocw-home/target (21.6 GB) |
| 08:14 | janitor-delete | macos | janitor delete OCW-ocw-home-1/target (7.9 GB) |
| 08:14 | janitor-delete | marge | janitor delete OCW-ocw-home-1/target (42.2 GB) |
| 08:14 | janitor-delete | macos | janitor delete OCW-ocw-home-2/target (7.4 GB) |
| 08:14 | janitor-delete | marge | janitor delete OCW-ocw-home-2/target (45.2 GB) |
| 08:46 | oom-kill | deb | OOM killer stopped ocw-capped-oomtest-575125.scope |
| 09:14 | machine-online | leela | leela back online |
| 09:14 | janitor-delete | macos | janitor delete OCW-merge-2b4-merge-2b4/target (1.3 GB) |
| 09:26 | janitor-delete | marge | janitor delete OCW-merge-2b4-merge-2b4/target (30.2 GB) |
| 09:26 | janitor-delete | marge | janitor delete OCW/target (31.9 GB) |
| 09:30 | machine-offline | leela | leela unreachable (no route to host) |
| 09:42 | machine-offline | marge | marge unreachable (timeout) |
| 09:43 | machine-online | marge | marge back online |
| 10:26 | janitor-delete | marge | janitor delete OCW/target (3.3 GB) |
| 10:33 | janitor-delete | marge | janitor delete OCW-oom-guard/target (56.0 GB) |
| 14:50 | janitor-delete | marge | janitor delete OCW-car-slope/target (76.4 GB) |
| 14:50 | janitor-delete | marge | janitor delete OCW-merge-car-slope/target (60.6 GB) |
| 14:51 | janitor-delete | Win11Builder | janitor delete OCW-merge-car-slope/target (25.1 GB) |
| 15:27 | janitor-delete | marge | janitor delete OCW/target (0.8 GB) |
| 15:53 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 15:54 | machine-online | Win11Builder | Win11Builder back online |
| 15:56 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 15:57 | machine-online | Win11Builder | Win11Builder back online |
| 15:58 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 16:00 | machine-online | Win11Builder | Win11Builder back online |
| 16:11 | janitor-delete | marge | janitor delete OCW-lamp-levels-before/target (3.8 GB) |
| 20:15 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 20:17 | machine-online | Win11Builder | Win11Builder back online |
| 20:22 | disk-full | marge | disk home on marge at 90 % |
| 20:29 | janitor-delete | marge | janitor delete OCW-worktree-agent-a1546ef06a3d6a5dc/target (2.4 GB) |
| 20:29 | janitor-delete | marge | janitor delete OCW-worktree-agent-a04d3e14f588efb51/target (40.4 GB) |
| 20:29 | janitor-delete | marge | janitor delete OCW-cliff-count/target (2.6 GB) |
| 20:46 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 20:47 | machine-online | Win11Builder | Win11Builder back online |
| 21:15 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:17 | machine-online | Win11Builder | Win11Builder back online |
| 21:20 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:21 | machine-online | Win11Builder | Win11Builder back online |
| 21:22 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:25 | machine-online | Win11Builder | Win11Builder back online |
| 21:28 | janitor-delete | marge | janitor delete OCW-buildings-on-roads/target (12.1 GB) |
| 22:02 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 22:29 | machine-online | leela | leela back online |
| 22:29 | janitor-delete | marge | janitor delete OCW-diag-2528/target (5.6 GB) |

## Media

| Time | File |
|---|---|
| 00:07:35 | [000735-3f876e3a-video-wayland-car-slope-vaduz.jpg](000735-3f876e3a-video-wayland-car-slope-vaduz.jpg) |
| 00:07:35 | [000735-3f876e3a-video-wayland-car-slope-vaduz.mp4](000735-3f876e3a-video-wayland-car-slope-vaduz.mp4) |
| 00:10:32 | [001032-webxr-quest-web-xr-after.jpg](001032-webxr-quest-web-xr-after.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-blit-stopped.jpg](001032-webxr-quest-web-xr-blit-stopped.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-flat.jpg](001032-webxr-quest-web-xr-flat.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-lit-errors.jpg](001032-webxr-quest-web-xr-lit-errors.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-pair.jpg](001032-webxr-quest-web-xr-pair.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-quest3-left.jpg](001032-webxr-quest-web-xr-quest3-left.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-quest3.jpg](001032-webxr-quest-web-xr-quest3.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-unsupported.jpg](001032-webxr-quest-web-xr-unsupported.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-beacon-shot.jpg](001032-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-computer-left.jpg](001032-webxr-quest-web-xr-xr-computer-left.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-computer-right.jpg](001032-webxr-quest-web-xr-xr-computer-right.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-computer.jpg](001032-webxr-quest-web-xr-xr-computer.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-copy.png](001032-webxr-quest-web-xr-xr-copy.png) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-down.jpg](001032-webxr-quest-web-xr-xr-down.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-left.jpg](001032-webxr-quest-web-xr-xr-left.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-menu-left.jpg](001032-webxr-quest-web-xr-xr-menu-left.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-right.jpg](001032-webxr-quest-web-xr-xr-right.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-standing-left.jpg](001032-webxr-quest-web-xr-xr-standing-left.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-standing.jpg](001032-webxr-quest-web-xr-xr-standing.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-000.jpg](001032-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-001.jpg](001032-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-002.jpg](001032-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-003.jpg](001032-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-004.jpg](001032-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-005.jpg](001032-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-006.jpg](001032-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-007.jpg](001032-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-008.jpg](001032-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-009.jpg](001032-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-010.jpg](001032-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-011.jpg](001032-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-012.jpg](001032-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-013.jpg](001032-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-014.jpg](001032-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-015.jpg](001032-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-016.jpg](001032-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-017.jpg](001032-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-018.jpg](001032-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-019.jpg](001032-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-020.jpg](001032-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-021.jpg](001032-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-022.jpg](001032-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-023.jpg](001032-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-024.jpg](001032-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-025.jpg](001032-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-026.jpg](001032-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-027.jpg](001032-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-028.jpg](001032-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-029.jpg](001032-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-030.jpg](001032-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-031.jpg](001032-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-032.jpg](001032-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-033.jpg](001032-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-034.jpg](001032-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-035.jpg](001032-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-036.jpg](001032-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-037.jpg](001032-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-038.jpg](001032-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-039.jpg](001032-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-040.jpg](001032-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-041.jpg](001032-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-042.jpg](001032-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-043.jpg](001032-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-044.jpg](001032-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-045.jpg](001032-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-046.jpg](001032-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep-047.jpg](001032-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-sweep.mp4](001032-webxr-quest-web-xr-xr-sweep.mp4) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-turned.jpg](001032-webxr-quest-web-xr-xr-turned.jpg) |
| 00:10:32 | [001032-webxr-quest-web-xr-xr-view.jpg](001032-webxr-quest-web-xr-xr-view.jpg) |
| 00:15:50 | [001550-610871b2-shot-wayland-car-slope-right.jpg](001550-610871b2-shot-wayland-car-slope-right.jpg) |
| 00:16:03 | [001603-610871b2-shot-wayland-car-slope-left.jpg](001603-610871b2-shot-wayland-car-slope-left.jpg) |
| 00:16:41 | [001641-car-slope-before-right.jpg](001641-car-slope-before-right.jpg) |
| 00:16:42 | [001642-car-slope-before-left.jpg](001642-car-slope-before-left.jpg) |
| 00:16:42 | [001642-car-slope-compare-left.jpg](001642-car-slope-compare-left.jpg) |
| 00:16:42 | [001642-car-slope-compare-right.jpg](001642-car-slope-compare-right.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-after.jpg](001828-webxr-quest-web-xr-after.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-blit-stopped.jpg](001828-webxr-quest-web-xr-blit-stopped.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-flat.jpg](001828-webxr-quest-web-xr-flat.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-lit-errors.jpg](001828-webxr-quest-web-xr-lit-errors.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-pair.jpg](001828-webxr-quest-web-xr-pair.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-quest3-left.jpg](001828-webxr-quest-web-xr-quest3-left.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-quest3.jpg](001828-webxr-quest-web-xr-quest3.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-unsupported.jpg](001828-webxr-quest-web-xr-unsupported.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-beacon-shot.jpg](001828-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-computer-left.jpg](001828-webxr-quest-web-xr-xr-computer-left.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-computer-right.jpg](001828-webxr-quest-web-xr-xr-computer-right.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-computer.jpg](001828-webxr-quest-web-xr-xr-computer.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-copy.png](001828-webxr-quest-web-xr-xr-copy.png) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-down.jpg](001828-webxr-quest-web-xr-xr-down.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-left.jpg](001828-webxr-quest-web-xr-xr-left.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-menu-left.jpg](001828-webxr-quest-web-xr-xr-menu-left.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-right.jpg](001828-webxr-quest-web-xr-xr-right.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-standing-left.jpg](001828-webxr-quest-web-xr-xr-standing-left.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-standing.jpg](001828-webxr-quest-web-xr-xr-standing.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-000.jpg](001828-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-001.jpg](001828-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-002.jpg](001828-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-003.jpg](001828-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-004.jpg](001828-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-005.jpg](001828-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-006.jpg](001828-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-007.jpg](001828-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-008.jpg](001828-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-009.jpg](001828-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-010.jpg](001828-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-011.jpg](001828-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-012.jpg](001828-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-013.jpg](001828-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-014.jpg](001828-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-015.jpg](001828-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-016.jpg](001828-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-017.jpg](001828-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-018.jpg](001828-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-019.jpg](001828-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-020.jpg](001828-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-021.jpg](001828-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-022.jpg](001828-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-023.jpg](001828-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-024.jpg](001828-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-025.jpg](001828-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-026.jpg](001828-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-027.jpg](001828-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-028.jpg](001828-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-029.jpg](001828-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-030.jpg](001828-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-031.jpg](001828-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-032.jpg](001828-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-033.jpg](001828-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-034.jpg](001828-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-035.jpg](001828-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-036.jpg](001828-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-037.jpg](001828-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-038.jpg](001828-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-039.jpg](001828-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-040.jpg](001828-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-041.jpg](001828-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-042.jpg](001828-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-043.jpg](001828-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-044.jpg](001828-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-045.jpg](001828-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-046.jpg](001828-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep-047.jpg](001828-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-sweep.mp4](001828-webxr-quest-web-xr-xr-sweep.mp4) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-turned.jpg](001828-webxr-quest-web-xr-xr-turned.jpg) |
| 00:18:28 | [001828-webxr-quest-web-xr-xr-view.jpg](001828-webxr-quest-web-xr-xr-view.jpg) |
| 00:22:33 | [002233-ocw-home-joined-history-list.jpg](002233-ocw-home-joined-history-list.jpg) |
| 00:22:33 | [002233-ocw-home-joined-history-ride.jpg](002233-ocw-home-joined-history-ride.jpg) |
| 00:22:33 | [002233-ocw-home-joined-ride-end.jpg](002233-ocw-home-joined-ride-end.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-after.jpg](091710-webxr-quest-web-xr-after.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-blit-stopped.jpg](091710-webxr-quest-web-xr-blit-stopped.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-flat.jpg](091710-webxr-quest-web-xr-flat.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-lit-errors.jpg](091710-webxr-quest-web-xr-lit-errors.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-pair.jpg](091710-webxr-quest-web-xr-pair.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-quest3-left.jpg](091710-webxr-quest-web-xr-quest3-left.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-quest3.jpg](091710-webxr-quest-web-xr-quest3.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-unsupported.jpg](091710-webxr-quest-web-xr-unsupported.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-computer-left.jpg](091710-webxr-quest-web-xr-xr-computer-left.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-computer-right.jpg](091710-webxr-quest-web-xr-xr-computer-right.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-computer.jpg](091710-webxr-quest-web-xr-xr-computer.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-copy.png](091710-webxr-quest-web-xr-xr-copy.png) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-down.jpg](091710-webxr-quest-web-xr-xr-down.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-left.jpg](091710-webxr-quest-web-xr-xr-left.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-menu-left.jpg](091710-webxr-quest-web-xr-xr-menu-left.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-right.jpg](091710-webxr-quest-web-xr-xr-right.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-standing-left.jpg](091710-webxr-quest-web-xr-xr-standing-left.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-standing.jpg](091710-webxr-quest-web-xr-xr-standing.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-000.jpg](091710-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-001.jpg](091710-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-002.jpg](091710-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-003.jpg](091710-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-004.jpg](091710-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-005.jpg](091710-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-006.jpg](091710-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-007.jpg](091710-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-008.jpg](091710-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-009.jpg](091710-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-010.jpg](091710-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-011.jpg](091710-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-012.jpg](091710-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-013.jpg](091710-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-014.jpg](091710-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-015.jpg](091710-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-016.jpg](091710-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-017.jpg](091710-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-018.jpg](091710-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-019.jpg](091710-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-020.jpg](091710-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-021.jpg](091710-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-022.jpg](091710-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-023.jpg](091710-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-024.jpg](091710-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-025.jpg](091710-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-026.jpg](091710-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-027.jpg](091710-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-028.jpg](091710-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-029.jpg](091710-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-030.jpg](091710-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-031.jpg](091710-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-032.jpg](091710-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-033.jpg](091710-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-034.jpg](091710-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-035.jpg](091710-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-036.jpg](091710-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-037.jpg](091710-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-038.jpg](091710-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-039.jpg](091710-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-040.jpg](091710-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-041.jpg](091710-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-042.jpg](091710-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-043.jpg](091710-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-044.jpg](091710-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-045.jpg](091710-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-046.jpg](091710-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep-047.jpg](091710-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-sweep.mp4](091710-webxr-quest-web-xr-xr-sweep.mp4) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-turned.jpg](091710-webxr-quest-web-xr-xr-turned.jpg) |
| 09:17:10 | [091710-webxr-quest-web-xr-xr-view.jpg](091710-webxr-quest-web-xr-xr-view.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-after.jpg](092342-webxr-quest-web-xr-after.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-blit-stopped.jpg](092342-webxr-quest-web-xr-blit-stopped.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-flat.jpg](092342-webxr-quest-web-xr-flat.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-lit-errors.jpg](092342-webxr-quest-web-xr-lit-errors.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-pair.jpg](092342-webxr-quest-web-xr-pair.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-quest3-left.jpg](092342-webxr-quest-web-xr-quest3-left.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-quest3.jpg](092342-webxr-quest-web-xr-quest3.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-unsupported.jpg](092342-webxr-quest-web-xr-unsupported.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-beacon-shot.jpg](092342-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-computer-left.jpg](092342-webxr-quest-web-xr-xr-computer-left.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-computer-right.jpg](092342-webxr-quest-web-xr-xr-computer-right.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-computer.jpg](092342-webxr-quest-web-xr-xr-computer.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-copy.png](092342-webxr-quest-web-xr-xr-copy.png) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-down.jpg](092342-webxr-quest-web-xr-xr-down.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-left.jpg](092342-webxr-quest-web-xr-xr-left.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-menu-left.jpg](092342-webxr-quest-web-xr-xr-menu-left.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-right.jpg](092342-webxr-quest-web-xr-xr-right.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-standing-left.jpg](092342-webxr-quest-web-xr-xr-standing-left.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-standing.jpg](092342-webxr-quest-web-xr-xr-standing.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-000.jpg](092342-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-001.jpg](092342-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-002.jpg](092342-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-003.jpg](092342-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-004.jpg](092342-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-005.jpg](092342-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-006.jpg](092342-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-007.jpg](092342-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-008.jpg](092342-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-009.jpg](092342-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-010.jpg](092342-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-011.jpg](092342-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-012.jpg](092342-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-013.jpg](092342-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-014.jpg](092342-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-015.jpg](092342-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-016.jpg](092342-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-017.jpg](092342-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-018.jpg](092342-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-019.jpg](092342-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-020.jpg](092342-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-021.jpg](092342-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-022.jpg](092342-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-023.jpg](092342-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-024.jpg](092342-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-025.jpg](092342-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-026.jpg](092342-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-027.jpg](092342-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-028.jpg](092342-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-029.jpg](092342-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-030.jpg](092342-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-031.jpg](092342-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-032.jpg](092342-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-033.jpg](092342-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-034.jpg](092342-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-035.jpg](092342-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-036.jpg](092342-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-037.jpg](092342-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-038.jpg](092342-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-039.jpg](092342-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-040.jpg](092342-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-041.jpg](092342-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-042.jpg](092342-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-043.jpg](092342-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-044.jpg](092342-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-045.jpg](092342-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-046.jpg](092342-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep-047.jpg](092342-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-sweep.mp4](092342-webxr-quest-web-xr-xr-sweep.mp4) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-turned.jpg](092342-webxr-quest-web-xr-xr-turned.jpg) |
| 09:23:42 | [092342-webxr-quest-web-xr-xr-view.jpg](092342-webxr-quest-web-xr-xr-view.jpg) |
| 09:48:22 | [094822-898ce577-shot-wayland-car-slope-right.jpg](094822-898ce577-shot-wayland-car-slope-right.jpg) |
| 09:48:34 | [094834-898ce577-shot-wayland-car-slope-left.jpg](094834-898ce577-shot-wayland-car-slope-left.jpg) |
| 09:48:52 | [094852-898ce577-shot-wayland-car-slope-flat.jpg](094852-898ce577-shot-wayland-car-slope-flat.jpg) |
| 10:12:54 | [101254-junction-heights-t2359-top-main.jpg](101254-junction-heights-t2359-top-main.jpg) |
| 10:13:18 | [101318-junction-heights-t2359-top-jh.jpg](101318-junction-heights-t2359-top-jh.jpg) |
| 10:13:42 | [101342-junction-heights-t2359-eye-main.jpg](101342-junction-heights-t2359-eye-main.jpg) |
| 10:14:05 | [101405-junction-heights-t2359-eye-jh.jpg](101405-junction-heights-t2359-eye-jh.jpg) |
| 10:14:29 | [101429-junction-heights-tA-top-main.jpg](101429-junction-heights-tA-top-main.jpg) |
| 10:14:53 | [101453-junction-heights-tA-top-jh.jpg](101453-junction-heights-tA-top-jh.jpg) |
| 10:15:17 | [101517-junction-heights-tA-eye-main.jpg](101517-junction-heights-tA-eye-main.jpg) |
| 10:15:41 | [101541-junction-heights-tA-eye-jh.jpg](101541-junction-heights-tA-eye-jh.jpg) |
| 10:16:05 | [101605-junction-heights-tB-top-main.jpg](101605-junction-heights-tB-top-main.jpg) |
| 10:16:29 | [101629-junction-heights-tB-top-jh.jpg](101629-junction-heights-tB-top-jh.jpg) |
| 10:16:51 | [101651-junction-heights-tB-eye-main.jpg](101651-junction-heights-tB-eye-main.jpg) |
| 10:17:15 | [101715-junction-heights-tB-eye-jh.jpg](101715-junction-heights-tB-eye-jh.jpg) |
| 10:17:39 | [101739-junction-heights-tC-top-main.jpg](101739-junction-heights-tC-top-main.jpg) |
| 10:18:02 | [101802-junction-heights-tC-top-jh.jpg](101802-junction-heights-tC-top-jh.jpg) |
| 10:18:25 | [101825-junction-heights-tC-eye-main.jpg](101825-junction-heights-tC-eye-main.jpg) |
| 10:18:49 | [101849-junction-heights-tC-eye-jh.jpg](101849-junction-heights-tC-eye-jh.jpg) |
| 10:19:12 | [101912-junction-heights-tD-top-main.jpg](101912-junction-heights-tD-top-main.jpg) |
| 10:19:35 | [101935-junction-heights-tD-top-jh.jpg](101935-junction-heights-tD-top-jh.jpg) |
| 10:20:00 | [102000-junction-heights-tD-eye-main.jpg](102000-junction-heights-tD-eye-main.jpg) |
| 10:20:23 | [102023-junction-heights-tD-eye-jh.jpg](102023-junction-heights-tD-eye-jh.jpg) |
| 10:20:47 | [102047-junction-heights-tE-top-main.jpg](102047-junction-heights-tE-top-main.jpg) |
| 10:21:11 | [102111-junction-heights-tE-top-jh.jpg](102111-junction-heights-tE-top-jh.jpg) |
| 10:21:33 | [102133-junction-heights-tE-eye-main.jpg](102133-junction-heights-tE-eye-main.jpg) |
| 10:21:56 | [102156-junction-heights-tE-eye-jh.jpg](102156-junction-heights-tE-eye-jh.jpg) |
| 10:22:18 | [102218-junction-heights-tF-top-main.jpg](102218-junction-heights-tF-top-main.jpg) |
| 10:22:41 | [102241-junction-heights-tF-top-jh.jpg](102241-junction-heights-tF-top-jh.jpg) |
| 10:23:05 | [102305-junction-heights-tF-eye-main.jpg](102305-junction-heights-tF-eye-main.jpg) |
| 10:23:29 | [102329-junction-heights-tF-eye-jh.jpg](102329-junction-heights-tF-eye-jh.jpg) |
| 10:23:49 | [102349-junction-heights-lA-top-main.jpg](102349-junction-heights-lA-top-main.jpg) |
| 10:24:09 | [102409-junction-heights-lA-top-jh.jpg](102409-junction-heights-lA-top-jh.jpg) |
| 10:24:30 | [102430-junction-heights-lA-eye-main.jpg](102430-junction-heights-lA-eye-main.jpg) |
| 10:24:49 | [102449-junction-heights-lA-eye-jh.jpg](102449-junction-heights-lA-eye-jh.jpg) |
| 10:25:09 | [102509-junction-heights-lB-top-main.jpg](102509-junction-heights-lB-top-main.jpg) |
| 10:25:29 | [102529-junction-heights-lB-top-jh.jpg](102529-junction-heights-lB-top-jh.jpg) |
| 10:25:49 | [102549-junction-heights-lB-eye-main.jpg](102549-junction-heights-lB-eye-main.jpg) |
| 10:26:10 | [102610-junction-heights-lB-eye-jh.jpg](102610-junction-heights-lB-eye-jh.jpg) |
| 10:26:30 | [102630-junction-heights-lC-top-main.jpg](102630-junction-heights-lC-top-main.jpg) |
| 10:26:50 | [102650-junction-heights-lC-top-jh.jpg](102650-junction-heights-lC-top-jh.jpg) |
| 10:27:10 | [102710-junction-heights-lC-eye-main.jpg](102710-junction-heights-lC-eye-main.jpg) |
| 10:27:29 | [102729-junction-heights-lC-eye-jh.jpg](102729-junction-heights-lC-eye-jh.jpg) |
| 10:27:49 | [102749-junction-heights-l2528-top-main.jpg](102749-junction-heights-l2528-top-main.jpg) |
| 10:28:09 | [102809-junction-heights-l2528-top-jh.jpg](102809-junction-heights-l2528-top-jh.jpg) |
| 10:28:29 | [102829-junction-heights-l2528-eye-main.jpg](102829-junction-heights-l2528-eye-main.jpg) |
| 10:28:48 | [102848-junction-heights-l2528-eye-jh.jpg](102848-junction-heights-l2528-eye-jh.jpg) |
| 10:28:49 | [102849-junction-heights-l2528-eye-compare.jpg](102849-junction-heights-l2528-eye-compare.jpg) |
| 10:28:49 | [102849-junction-heights-l2528-top-compare.jpg](102849-junction-heights-l2528-top-compare.jpg) |
| 10:28:49 | [102849-junction-heights-lA-eye-compare.jpg](102849-junction-heights-lA-eye-compare.jpg) |
| 10:28:49 | [102849-junction-heights-lA-top-compare.jpg](102849-junction-heights-lA-top-compare.jpg) |
| 10:28:50 | [102850-junction-heights-lB-eye-compare.jpg](102850-junction-heights-lB-eye-compare.jpg) |
| 10:28:50 | [102850-junction-heights-lB-top-compare.jpg](102850-junction-heights-lB-top-compare.jpg) |
| 10:28:50 | [102850-junction-heights-lC-eye-compare.jpg](102850-junction-heights-lC-eye-compare.jpg) |
| 10:28:50 | [102850-junction-heights-lC-top-compare.jpg](102850-junction-heights-lC-top-compare.jpg) |
| 10:28:51 | [102851-junction-heights-t2359-eye-compare.jpg](102851-junction-heights-t2359-eye-compare.jpg) |
| 10:28:51 | [102851-junction-heights-t2359-top-compare.jpg](102851-junction-heights-t2359-top-compare.jpg) |
| 10:28:51 | [102851-junction-heights-tA-eye-compare.jpg](102851-junction-heights-tA-eye-compare.jpg) |
| 10:28:51 | [102851-junction-heights-tA-top-compare.jpg](102851-junction-heights-tA-top-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tB-eye-compare.jpg](102852-junction-heights-tB-eye-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tB-top-compare.jpg](102852-junction-heights-tB-top-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tC-eye-compare.jpg](102852-junction-heights-tC-eye-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tC-top-compare.jpg](102852-junction-heights-tC-top-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tD-eye-compare.jpg](102852-junction-heights-tD-eye-compare.jpg) |
| 10:28:52 | [102852-junction-heights-tD-top-compare.jpg](102852-junction-heights-tD-top-compare.jpg) |
| 10:28:53 | [102853-junction-heights-tE-eye-compare.jpg](102853-junction-heights-tE-eye-compare.jpg) |
| 10:28:53 | [102853-junction-heights-tE-top-compare.jpg](102853-junction-heights-tE-top-compare.jpg) |
| 10:28:53 | [102853-junction-heights-tF-eye-compare.jpg](102853-junction-heights-tF-eye-compare.jpg) |
| 10:28:53 | [102853-junction-heights-tF-top-compare.jpg](102853-junction-heights-tF-top-compare.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-after.jpg](103359-webxr-quest-web-xr-after.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-blit-stopped.jpg](103359-webxr-quest-web-xr-blit-stopped.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-flat.jpg](103359-webxr-quest-web-xr-flat.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-lit-errors.jpg](103359-webxr-quest-web-xr-lit-errors.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-pair.jpg](103359-webxr-quest-web-xr-pair.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-quest3-left.jpg](103359-webxr-quest-web-xr-quest3-left.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-quest3.jpg](103359-webxr-quest-web-xr-quest3.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-unsupported.jpg](103359-webxr-quest-web-xr-unsupported.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-beacon-shot.jpg](103359-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-computer-left.jpg](103359-webxr-quest-web-xr-xr-computer-left.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-computer-right.jpg](103359-webxr-quest-web-xr-xr-computer-right.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-computer.jpg](103359-webxr-quest-web-xr-xr-computer.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-copy.png](103359-webxr-quest-web-xr-xr-copy.png) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-down.jpg](103359-webxr-quest-web-xr-xr-down.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-left.jpg](103359-webxr-quest-web-xr-xr-left.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-menu-left.jpg](103359-webxr-quest-web-xr-xr-menu-left.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-right.jpg](103359-webxr-quest-web-xr-xr-right.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-standing-left.jpg](103359-webxr-quest-web-xr-xr-standing-left.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-standing.jpg](103359-webxr-quest-web-xr-xr-standing.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-000.jpg](103359-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-001.jpg](103359-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-002.jpg](103359-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-003.jpg](103359-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-004.jpg](103359-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-005.jpg](103359-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-006.jpg](103359-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-007.jpg](103359-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-008.jpg](103359-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-009.jpg](103359-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-010.jpg](103359-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-011.jpg](103359-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-012.jpg](103359-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-013.jpg](103359-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-014.jpg](103359-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-015.jpg](103359-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-016.jpg](103359-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-017.jpg](103359-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-018.jpg](103359-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-019.jpg](103359-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-020.jpg](103359-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-021.jpg](103359-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-022.jpg](103359-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-023.jpg](103359-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-024.jpg](103359-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-025.jpg](103359-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-026.jpg](103359-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-027.jpg](103359-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-028.jpg](103359-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-029.jpg](103359-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-030.jpg](103359-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-031.jpg](103359-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-032.jpg](103359-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-033.jpg](103359-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-034.jpg](103359-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-035.jpg](103359-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-036.jpg](103359-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-037.jpg](103359-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-038.jpg](103359-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-039.jpg](103359-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-040.jpg](103359-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-041.jpg](103359-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-042.jpg](103359-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-043.jpg](103359-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-044.jpg](103359-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-045.jpg](103359-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-046.jpg](103359-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep-047.jpg](103359-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-sweep.mp4](103359-webxr-quest-web-xr-xr-sweep.mp4) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-turned.jpg](103359-webxr-quest-web-xr-xr-turned.jpg) |
| 10:33:59 | [103359-webxr-quest-web-xr-xr-view.jpg](103359-webxr-quest-web-xr-xr-view.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-after.jpg](105341-webxr-quest-web-xr-after.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-blit-stopped.jpg](105341-webxr-quest-web-xr-blit-stopped.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-flat.jpg](105341-webxr-quest-web-xr-flat.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-lit-errors.jpg](105341-webxr-quest-web-xr-lit-errors.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-pair.jpg](105341-webxr-quest-web-xr-pair.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-unsupported.jpg](105341-webxr-quest-web-xr-unsupported.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-beacon-shot.jpg](105341-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-computer-left.jpg](105341-webxr-quest-web-xr-xr-computer-left.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-computer-right.jpg](105341-webxr-quest-web-xr-xr-computer-right.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-computer.jpg](105341-webxr-quest-web-xr-xr-computer.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-copy.png](105341-webxr-quest-web-xr-xr-copy.png) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-down.jpg](105341-webxr-quest-web-xr-xr-down.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-left.jpg](105341-webxr-quest-web-xr-xr-left.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-menu-left.jpg](105341-webxr-quest-web-xr-xr-menu-left.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-right.jpg](105341-webxr-quest-web-xr-xr-right.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-standing-left.jpg](105341-webxr-quest-web-xr-xr-standing-left.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-standing.jpg](105341-webxr-quest-web-xr-xr-standing.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-000.jpg](105341-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-001.jpg](105341-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-002.jpg](105341-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-003.jpg](105341-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-004.jpg](105341-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-005.jpg](105341-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-006.jpg](105341-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-007.jpg](105341-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-008.jpg](105341-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-009.jpg](105341-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-010.jpg](105341-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-011.jpg](105341-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-012.jpg](105341-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-013.jpg](105341-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-014.jpg](105341-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-015.jpg](105341-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-016.jpg](105341-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-017.jpg](105341-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-018.jpg](105341-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-019.jpg](105341-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-020.jpg](105341-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-021.jpg](105341-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-022.jpg](105341-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-023.jpg](105341-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-024.jpg](105341-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-025.jpg](105341-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-026.jpg](105341-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-027.jpg](105341-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-028.jpg](105341-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-029.jpg](105341-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-030.jpg](105341-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-031.jpg](105341-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-032.jpg](105341-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-033.jpg](105341-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-034.jpg](105341-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-035.jpg](105341-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-036.jpg](105341-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-037.jpg](105341-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-038.jpg](105341-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-039.jpg](105341-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-040.jpg](105341-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-041.jpg](105341-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-042.jpg](105341-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-043.jpg](105341-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-044.jpg](105341-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-045.jpg](105341-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-046.jpg](105341-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep-047.jpg](105341-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-sweep.mp4](105341-webxr-quest-web-xr-xr-sweep.mp4) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-turned.jpg](105341-webxr-quest-web-xr-xr-turned.jpg) |
| 10:53:41 | [105341-webxr-quest-web-xr-xr-view.jpg](105341-webxr-quest-web-xr-xr-view.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-after.jpg](111112-webxr-quest-web-xr-after.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-blit-stopped.jpg](111112-webxr-quest-web-xr-blit-stopped.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-flat.jpg](111112-webxr-quest-web-xr-flat.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-lit-errors.jpg](111112-webxr-quest-web-xr-lit-errors.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-pair.jpg](111112-webxr-quest-web-xr-pair.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-quest3.jpg](111112-webxr-quest-web-xr-quest3.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-unsupported.jpg](111112-webxr-quest-web-xr-unsupported.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-beacon-shot.jpg](111112-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-computer-left.jpg](111112-webxr-quest-web-xr-xr-computer-left.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-computer-right.jpg](111112-webxr-quest-web-xr-xr-computer-right.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-computer.jpg](111112-webxr-quest-web-xr-xr-computer.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-copy.png](111112-webxr-quest-web-xr-xr-copy.png) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-down.jpg](111112-webxr-quest-web-xr-xr-down.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-left.jpg](111112-webxr-quest-web-xr-xr-left.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-menu-left.jpg](111112-webxr-quest-web-xr-xr-menu-left.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-right.jpg](111112-webxr-quest-web-xr-xr-right.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-standing-left.jpg](111112-webxr-quest-web-xr-xr-standing-left.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-standing.jpg](111112-webxr-quest-web-xr-xr-standing.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-000.jpg](111112-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-001.jpg](111112-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-002.jpg](111112-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-003.jpg](111112-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-004.jpg](111112-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-005.jpg](111112-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-006.jpg](111112-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-007.jpg](111112-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-008.jpg](111112-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-009.jpg](111112-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-010.jpg](111112-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-011.jpg](111112-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-012.jpg](111112-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-013.jpg](111112-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-014.jpg](111112-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-015.jpg](111112-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-016.jpg](111112-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-017.jpg](111112-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-018.jpg](111112-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-019.jpg](111112-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-020.jpg](111112-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-021.jpg](111112-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-022.jpg](111112-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-023.jpg](111112-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-024.jpg](111112-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-025.jpg](111112-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-026.jpg](111112-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-027.jpg](111112-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-028.jpg](111112-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-029.jpg](111112-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-030.jpg](111112-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-031.jpg](111112-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-032.jpg](111112-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-033.jpg](111112-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-034.jpg](111112-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-035.jpg](111112-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-036.jpg](111112-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-037.jpg](111112-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-038.jpg](111112-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-039.jpg](111112-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-040.jpg](111112-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-041.jpg](111112-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-042.jpg](111112-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-043.jpg](111112-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-044.jpg](111112-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-045.jpg](111112-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-046.jpg](111112-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep-047.jpg](111112-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-sweep.mp4](111112-webxr-quest-web-xr-xr-sweep.mp4) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-turned.jpg](111112-webxr-quest-web-xr-xr-turned.jpg) |
| 11:11:12 | [111112-webxr-quest-web-xr-xr-view.jpg](111112-webxr-quest-web-xr-xr-view.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-after.jpg](113357-webxr-quest-web-xr-after.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-blit-stopped.jpg](113357-webxr-quest-web-xr-blit-stopped.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-flat.jpg](113357-webxr-quest-web-xr-flat.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-lit-errors.jpg](113357-webxr-quest-web-xr-lit-errors.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-pair.jpg](113357-webxr-quest-web-xr-pair.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-quest3-left.jpg](113357-webxr-quest-web-xr-quest3-left.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-quest3.jpg](113357-webxr-quest-web-xr-quest3.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-unsupported.jpg](113357-webxr-quest-web-xr-unsupported.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-beacon-shot.jpg](113357-webxr-quest-web-xr-xr-beacon-shot.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-computer-left.jpg](113357-webxr-quest-web-xr-xr-computer-left.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-computer-right.jpg](113357-webxr-quest-web-xr-xr-computer-right.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-computer.jpg](113357-webxr-quest-web-xr-xr-computer.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-copy.png](113357-webxr-quest-web-xr-xr-copy.png) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-down.jpg](113357-webxr-quest-web-xr-xr-down.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-left.jpg](113357-webxr-quest-web-xr-xr-left.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-menu-left.jpg](113357-webxr-quest-web-xr-xr-menu-left.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-right.jpg](113357-webxr-quest-web-xr-xr-right.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-standing-left.jpg](113357-webxr-quest-web-xr-xr-standing-left.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-standing.jpg](113357-webxr-quest-web-xr-xr-standing.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-000.jpg](113357-webxr-quest-web-xr-xr-sweep-000.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-001.jpg](113357-webxr-quest-web-xr-xr-sweep-001.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-002.jpg](113357-webxr-quest-web-xr-xr-sweep-002.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-003.jpg](113357-webxr-quest-web-xr-xr-sweep-003.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-004.jpg](113357-webxr-quest-web-xr-xr-sweep-004.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-005.jpg](113357-webxr-quest-web-xr-xr-sweep-005.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-006.jpg](113357-webxr-quest-web-xr-xr-sweep-006.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-007.jpg](113357-webxr-quest-web-xr-xr-sweep-007.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-008.jpg](113357-webxr-quest-web-xr-xr-sweep-008.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-009.jpg](113357-webxr-quest-web-xr-xr-sweep-009.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-010.jpg](113357-webxr-quest-web-xr-xr-sweep-010.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-011.jpg](113357-webxr-quest-web-xr-xr-sweep-011.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-012.jpg](113357-webxr-quest-web-xr-xr-sweep-012.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-013.jpg](113357-webxr-quest-web-xr-xr-sweep-013.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-014.jpg](113357-webxr-quest-web-xr-xr-sweep-014.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-015.jpg](113357-webxr-quest-web-xr-xr-sweep-015.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-016.jpg](113357-webxr-quest-web-xr-xr-sweep-016.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-017.jpg](113357-webxr-quest-web-xr-xr-sweep-017.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-018.jpg](113357-webxr-quest-web-xr-xr-sweep-018.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-019.jpg](113357-webxr-quest-web-xr-xr-sweep-019.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-020.jpg](113357-webxr-quest-web-xr-xr-sweep-020.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-021.jpg](113357-webxr-quest-web-xr-xr-sweep-021.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-022.jpg](113357-webxr-quest-web-xr-xr-sweep-022.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-023.jpg](113357-webxr-quest-web-xr-xr-sweep-023.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-024.jpg](113357-webxr-quest-web-xr-xr-sweep-024.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-025.jpg](113357-webxr-quest-web-xr-xr-sweep-025.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-026.jpg](113357-webxr-quest-web-xr-xr-sweep-026.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-027.jpg](113357-webxr-quest-web-xr-xr-sweep-027.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-028.jpg](113357-webxr-quest-web-xr-xr-sweep-028.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-029.jpg](113357-webxr-quest-web-xr-xr-sweep-029.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-030.jpg](113357-webxr-quest-web-xr-xr-sweep-030.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-031.jpg](113357-webxr-quest-web-xr-xr-sweep-031.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-032.jpg](113357-webxr-quest-web-xr-xr-sweep-032.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-033.jpg](113357-webxr-quest-web-xr-xr-sweep-033.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-034.jpg](113357-webxr-quest-web-xr-xr-sweep-034.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-035.jpg](113357-webxr-quest-web-xr-xr-sweep-035.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-036.jpg](113357-webxr-quest-web-xr-xr-sweep-036.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-037.jpg](113357-webxr-quest-web-xr-xr-sweep-037.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-038.jpg](113357-webxr-quest-web-xr-xr-sweep-038.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-039.jpg](113357-webxr-quest-web-xr-xr-sweep-039.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-040.jpg](113357-webxr-quest-web-xr-xr-sweep-040.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-041.jpg](113357-webxr-quest-web-xr-xr-sweep-041.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-042.jpg](113357-webxr-quest-web-xr-xr-sweep-042.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-043.jpg](113357-webxr-quest-web-xr-xr-sweep-043.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-044.jpg](113357-webxr-quest-web-xr-xr-sweep-044.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-045.jpg](113357-webxr-quest-web-xr-xr-sweep-045.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-046.jpg](113357-webxr-quest-web-xr-xr-sweep-046.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep-047.jpg](113357-webxr-quest-web-xr-xr-sweep-047.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-sweep.mp4](113357-webxr-quest-web-xr-xr-sweep.mp4) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-turned.jpg](113357-webxr-quest-web-xr-xr-turned.jpg) |
| 11:33:57 | [113357-webxr-quest-web-xr-xr-view.jpg](113357-webxr-quest-web-xr-xr-view.jpg) |
| 11:43:21 | [114321-buildings-1m-sketch-tenerife-cut-back.png](114321-buildings-1m-sketch-tenerife-cut-back.png) |
| 11:43:21 | [114321-buildings-1m-sketch-tenerife-fuel-canopy.png](114321-buildings-1m-sketch-tenerife-fuel-canopy.png) |
| 11:43:21 | [114321-buildings-1m-sketch-tenerife-narrowed-1m.png](114321-buildings-1m-sketch-tenerife-narrowed-1m.png) |
| 11:43:21 | [114321-buildings-1m-sketch-tenerife-narrowed-3m.png](114321-buildings-1m-sketch-tenerife-narrowed-3m.png) |
| 14:17:38 | [141738-junction-sketches-lamp-2528.png](141738-junction-sketches-lamp-2528.png) |
| 14:17:38 | [141738-junction-sketches-two-metre-limit.png](141738-junction-sketches-two-metre-limit.png) |
| 15:07:36 | [150736-lamp-levels-l2528-top-before.jpg](150736-lamp-levels-l2528-top-before.jpg) |
| 15:07:56 | [150756-lamp-levels-l2528-top-after.jpg](150756-lamp-levels-l2528-top-after.jpg) |
| 15:08:15 | [150815-lamp-levels-l2528-eye-before.jpg](150815-lamp-levels-l2528-eye-before.jpg) |
| 15:08:35 | [150835-lamp-levels-l2528-eye-after.jpg](150835-lamp-levels-l2528-eye-after.jpg) |
| 15:08:56 | [150856-lamp-levels-t9346-top-before.jpg](150856-lamp-levels-t9346-top-before.jpg) |
| 15:09:18 | [150918-lamp-levels-t9346-top-after.jpg](150918-lamp-levels-t9346-top-after.jpg) |
| 15:09:40 | [150940-lamp-levels-t9346-eye-before.jpg](150940-lamp-levels-t9346-eye-before.jpg) |
| 15:10:02 | [151002-lamp-levels-t9346-eye-after.jpg](151002-lamp-levels-t9346-eye-after.jpg) |
| 15:10:23 | [151023-lamp-levels-t13644-top-before.jpg](151023-lamp-levels-t13644-top-before.jpg) |
| 15:10:46 | [151046-lamp-levels-t13644-top-after.jpg](151046-lamp-levels-t13644-top-after.jpg) |
| 15:11:08 | [151108-lamp-levels-t13644-eye-before.jpg](151108-lamp-levels-t13644-eye-before.jpg) |
| 15:11:31 | [151131-lamp-levels-t13644-eye-after.jpg](151131-lamp-levels-t13644-eye-after.jpg) |
| 15:11:54 | [151154-lamp-levels-t19007-top-before.jpg](151154-lamp-levels-t19007-top-before.jpg) |
| 15:12:17 | [151217-lamp-levels-t19007-top-after.jpg](151217-lamp-levels-t19007-top-after.jpg) |
| 15:12:40 | [151240-lamp-levels-t19007-eye-before.jpg](151240-lamp-levels-t19007-eye-before.jpg) |
| 15:13:03 | [151303-lamp-levels-t19007-eye-after.jpg](151303-lamp-levels-t19007-eye-after.jpg) |
| 15:13:04 | [151304-lamp-levels-l2528-eye-compare.jpg](151304-lamp-levels-l2528-eye-compare.jpg) |
| 15:13:04 | [151304-lamp-levels-l2528-top-compare.jpg](151304-lamp-levels-l2528-top-compare.jpg) |
| 15:13:04 | [151304-lamp-levels-t13644-eye-compare.jpg](151304-lamp-levels-t13644-eye-compare.jpg) |
| 15:13:05 | [151305-lamp-levels-t13644-top-compare.jpg](151305-lamp-levels-t13644-top-compare.jpg) |
| 15:13:05 | [151305-lamp-levels-t19007-eye-compare.jpg](151305-lamp-levels-t19007-eye-compare.jpg) |
| 15:13:05 | [151305-lamp-levels-t19007-top-compare.jpg](151305-lamp-levels-t19007-top-compare.jpg) |
| 15:13:05 | [151305-lamp-levels-t9346-eye-compare.jpg](151305-lamp-levels-t9346-eye-compare.jpg) |
| 15:13:06 | [151306-lamp-levels-t9346-top-compare.jpg](151306-lamp-levels-t9346-top-compare.jpg) |
| 15:35:29 | [153529-touch-vs-junction-tA1-sketch.png](153529-touch-vs-junction-tA1-sketch.png) |
| 15:35:50 | [153550-touch-vs-junction-tA1-top.jpg](153550-touch-vs-junction-tA1-top.jpg) |
| 15:36:12 | [153612-touch-vs-junction-tA1-eye.jpg](153612-touch-vs-junction-tA1-eye.jpg) |
| 15:36:13 | [153613-touch-vs-junction-lA1-sketch.png](153613-touch-vs-junction-lA1-sketch.png) |
| 15:36:32 | [153632-touch-vs-junction-lA1-top.jpg](153632-touch-vs-junction-lA1-top.jpg) |
| 15:36:51 | [153651-touch-vs-junction-lA1-eye.jpg](153651-touch-vs-junction-lA1-eye.jpg) |
| 15:36:51 | [153651-touch-vs-junction-tA2-sketch.png](153651-touch-vs-junction-tA2-sketch.png) |
| 15:37:13 | [153713-touch-vs-junction-tA2-top.jpg](153713-touch-vs-junction-tA2-top.jpg) |
| 15:37:34 | [153734-touch-vs-junction-tA2-eye.jpg](153734-touch-vs-junction-tA2-eye.jpg) |
| 15:37:35 | [153735-touch-vs-junction-lB1-sketch.png](153735-touch-vs-junction-lB1-sketch.png) |
| 15:37:54 | [153754-touch-vs-junction-lB1-top.jpg](153754-touch-vs-junction-lB1-top.jpg) |
| 15:38:13 | [153813-touch-vs-junction-lB1-eye.jpg](153813-touch-vs-junction-lB1-eye.jpg) |
| 15:38:13 | [153813-touch-vs-junction-tB1-sketch.png](153813-touch-vs-junction-tB1-sketch.png) |
| 15:38:35 | [153835-touch-vs-junction-tB1-top.jpg](153835-touch-vs-junction-tB1-top.jpg) |
| 15:38:57 | [153857-touch-vs-junction-lB2-sketch.png](153857-touch-vs-junction-lB2-sketch.png) |
| 15:38:57 | [153857-touch-vs-junction-tB1-eye.jpg](153857-touch-vs-junction-tB1-eye.jpg) |
| 15:39:16 | [153916-touch-vs-junction-lB2-top.jpg](153916-touch-vs-junction-lB2-top.jpg) |
| 15:39:35 | [153935-touch-vs-junction-lB2-eye.jpg](153935-touch-vs-junction-lB2-eye.jpg) |
| 15:39:36 | [153936-touch-vs-junction-tC1-sketch.png](153936-touch-vs-junction-tC1-sketch.png) |
| 15:39:57 | [153957-touch-vs-junction-tC1-top.jpg](153957-touch-vs-junction-tC1-top.jpg) |
| 15:40:19 | [154019-touch-vs-junction-lC1-sketch.png](154019-touch-vs-junction-lC1-sketch.png) |
| 15:40:19 | [154019-touch-vs-junction-tC1-eye.jpg](154019-touch-vs-junction-tC1-eye.jpg) |
| 15:40:38 | [154038-touch-vs-junction-lC1-top.jpg](154038-touch-vs-junction-lC1-top.jpg) |
| 15:40:58 | [154058-touch-vs-junction-lC1-eye.jpg](154058-touch-vs-junction-lC1-eye.jpg) |
| 15:40:58 | [154058-touch-vs-junction-tC2-sketch.png](154058-touch-vs-junction-tC2-sketch.png) |
| 15:41:19 | [154119-touch-vs-junction-tC2-top.jpg](154119-touch-vs-junction-tC2-top.jpg) |
| 15:41:41 | [154141-touch-vs-junction-tC2-eye.jpg](154141-touch-vs-junction-tC2-eye.jpg) |
| 15:41:42 | [154142-touch-vs-junction-lD1-sketch.png](154142-touch-vs-junction-lD1-sketch.png) |
| 15:42:01 | [154201-touch-vs-junction-lD1-top.jpg](154201-touch-vs-junction-lD1-top.jpg) |
| 15:42:20 | [154220-touch-vs-junction-lD1-eye.jpg](154220-touch-vs-junction-lD1-eye.jpg) |
| 15:42:21 | [154221-touch-vs-junction-tD1-sketch.png](154221-touch-vs-junction-tD1-sketch.png) |
| 15:42:42 | [154242-touch-vs-junction-tD1-top.jpg](154242-touch-vs-junction-tD1-top.jpg) |
| 15:43:04 | [154304-touch-vs-junction-tD1-eye.jpg](154304-touch-vs-junction-tD1-eye.jpg) |
| 15:43:05 | [154305-touch-vs-junction-lD2-sketch.png](154305-touch-vs-junction-lD2-sketch.png) |
| 15:43:25 | [154325-touch-vs-junction-lD2-top.jpg](154325-touch-vs-junction-lD2-top.jpg) |
| 15:43:44 | [154344-touch-vs-junction-lD2-eye.jpg](154344-touch-vs-junction-lD2-eye.jpg) |
| 15:46:57 | [154657-touch-vs-junction-tA1-sketch.png](154657-touch-vs-junction-tA1-sketch.png) |
| 15:47:21 | [154721-touch-vs-junction-tA1-top.jpg](154721-touch-vs-junction-tA1-top.jpg) |
| 15:47:43 | [154743-touch-vs-junction-tA1-eye.jpg](154743-touch-vs-junction-tA1-eye.jpg) |
| 15:47:44 | [154744-touch-vs-junction-lA2-sketch.png](154744-touch-vs-junction-lA2-sketch.png) |
| 15:48:03 | [154803-touch-vs-junction-lA2-top.jpg](154803-touch-vs-junction-lA2-top.jpg) |
| 15:48:22 | [154822-touch-vs-junction-lA2-eye.jpg](154822-touch-vs-junction-lA2-eye.jpg) |
| 15:48:23 | [154823-touch-vs-junction-tA3-sketch.png](154823-touch-vs-junction-tA3-sketch.png) |
| 15:48:45 | [154845-touch-vs-junction-tA3-top.jpg](154845-touch-vs-junction-tA3-top.jpg) |
| 15:49:07 | [154907-touch-vs-junction-tA3-eye.jpg](154907-touch-vs-junction-tA3-eye.jpg) |
| 15:49:08 | [154908-touch-vs-junction-lB1-sketch.png](154908-touch-vs-junction-lB1-sketch.png) |
| 15:49:27 | [154927-touch-vs-junction-lB1-top.jpg](154927-touch-vs-junction-lB1-top.jpg) |
| 15:49:47 | [154947-touch-vs-junction-lB1-eye.jpg](154947-touch-vs-junction-lB1-eye.jpg) |
| 15:49:48 | [154948-touch-vs-junction-tB1-sketch.png](154948-touch-vs-junction-tB1-sketch.png) |
| 15:50:10 | [155010-touch-vs-junction-tB1-top.jpg](155010-touch-vs-junction-tB1-top.jpg) |
| 15:50:32 | [155032-touch-vs-junction-tB1-eye.jpg](155032-touch-vs-junction-tB1-eye.jpg) |
| 15:50:33 | [155033-touch-vs-junction-lB2-sketch.png](155033-touch-vs-junction-lB2-sketch.png) |
| 15:50:53 | [155053-touch-vs-junction-lB2-top.jpg](155053-touch-vs-junction-lB2-top.jpg) |
| 15:51:13 | [155113-touch-vs-junction-lB2-eye.jpg](155113-touch-vs-junction-lB2-eye.jpg) |
| 15:51:13 | [155113-touch-vs-junction-tC1-sketch.png](155113-touch-vs-junction-tC1-sketch.png) |
| 15:51:36 | [155136-touch-vs-junction-tC1-top.jpg](155136-touch-vs-junction-tC1-top.jpg) |
| 15:51:58 | [155158-touch-vs-junction-lC1-sketch.png](155158-touch-vs-junction-lC1-sketch.png) |
| 15:51:58 | [155158-touch-vs-junction-tC1-eye.jpg](155158-touch-vs-junction-tC1-eye.jpg) |
| 15:52:18 | [155218-touch-vs-junction-lC1-top.jpg](155218-touch-vs-junction-lC1-top.jpg) |
| 15:52:38 | [155238-touch-vs-junction-lC1-eye.jpg](155238-touch-vs-junction-lC1-eye.jpg) |
| 15:52:39 | [155239-touch-vs-junction-tC2-sketch.png](155239-touch-vs-junction-tC2-sketch.png) |
| 15:53:00 | [155300-touch-vs-junction-tC2-top.jpg](155300-touch-vs-junction-tC2-top.jpg) |
| 15:53:22 | [155322-touch-vs-junction-tC2-eye.jpg](155322-touch-vs-junction-tC2-eye.jpg) |
| 15:53:23 | [155323-touch-vs-junction-tD1-sketch.png](155323-touch-vs-junction-tD1-sketch.png) |
| 15:53:45 | [155345-touch-vs-junction-tD1-top.jpg](155345-touch-vs-junction-tD1-top.jpg) |
| 15:54:09 | [155409-touch-vs-junction-lD1-sketch.png](155409-touch-vs-junction-lD1-sketch.png) |
| 15:54:09 | [155409-touch-vs-junction-tD1-eye.jpg](155409-touch-vs-junction-tD1-eye.jpg) |
| 15:54:29 | [155429-touch-vs-junction-lD1-top.jpg](155429-touch-vs-junction-lD1-top.jpg) |
| 15:54:48 | [155448-touch-vs-junction-lD1-eye.jpg](155448-touch-vs-junction-lD1-eye.jpg) |
| 15:54:49 | [155449-touch-vs-junction-tD3-sketch.png](155449-touch-vs-junction-tD3-sketch.png) |
| 15:55:11 | [155511-touch-vs-junction-tD3-top.jpg](155511-touch-vs-junction-tD3-top.jpg) |
| 15:55:33 | [155533-touch-vs-junction-tD3-eye.jpg](155533-touch-vs-junction-tD3-eye.jpg) |
| 19:29:43 | [192943-road-hole-td1-tD1-top.jpg](192943-road-hole-td1-tD1-top.jpg) |
| 19:30:06 | [193006-road-hole-td1-tD1-eye.jpg](193006-road-hole-td1-tD1-eye.jpg) |
| 19:30:28 | [193028-road-hole-td1-w1-top.jpg](193028-road-hole-td1-w1-top.jpg) |
| 19:30:50 | [193050-road-hole-td1-w1-eye.jpg](193050-road-hole-td1-w1-eye.jpg) |
| 19:31:12 | [193112-road-hole-td1-w2-top.jpg](193112-road-hole-td1-w2-top.jpg) |
| 19:31:33 | [193133-road-hole-td1-w2-eye.jpg](193133-road-hole-td1-w2-eye.jpg) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-headset-broken-layers.png](231111-xr-black-quest3-before-web-xr-headset-broken-layers.png) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-headset-opaque.png](231111-xr-black-quest3-before-web-xr-headset-opaque.png) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-page-broken-layers.jpg](231111-xr-black-quest3-before-web-xr-page-broken-layers.jpg) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-page-opaque.jpg](231111-xr-black-quest3-before-web-xr-page-opaque.jpg) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-page-quest3-layers.jpg](231111-xr-black-quest3-before-web-xr-page-quest3-layers.jpg) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-page-quest3-no-layers.jpg](231111-xr-black-quest3-before-web-xr-page-quest3-no-layers.jpg) |
| 23:11:11 | [231111-xr-black-quest3-before-web-xr-page-quest3-switch.jpg](231111-xr-black-quest3-before-web-xr-page-quest3-switch.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-after.jpg](231530-xr-black-quest3-after-web-xr-after.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-blit-stopped.jpg](231530-xr-black-quest3-after-web-xr-blit-stopped.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-flat.jpg](231530-xr-black-quest3-after-web-xr-flat.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-headset-broken-layers.png](231530-xr-black-quest3-after-web-xr-headset-broken-layers.png) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-headset-opaque.png](231530-xr-black-quest3-after-web-xr-headset-opaque.png) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-headset-quest3-layers.png](231530-xr-black-quest3-after-web-xr-headset-quest3-layers.png) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-headset-quest3-switch.png](231530-xr-black-quest3-after-web-xr-headset-quest3-switch.png) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-lit-errors.jpg](231530-xr-black-quest3-after-web-xr-lit-errors.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-page-broken-layers.jpg](231530-xr-black-quest3-after-web-xr-page-broken-layers.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-page-opaque.jpg](231530-xr-black-quest3-after-web-xr-page-opaque.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-page-quest3-layers.jpg](231530-xr-black-quest3-after-web-xr-page-quest3-layers.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-page-quest3-no-layers.jpg](231530-xr-black-quest3-after-web-xr-page-quest3-no-layers.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-page-quest3-switch.jpg](231530-xr-black-quest3-after-web-xr-page-quest3-switch.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-pair.jpg](231530-xr-black-quest3-after-web-xr-pair.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-quest3-left.jpg](231530-xr-black-quest3-after-web-xr-quest3-left.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-quest3.jpg](231530-xr-black-quest3-after-web-xr-quest3.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-unsupported.jpg](231530-xr-black-quest3-after-web-xr-unsupported.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-beacon-shot.jpg](231530-xr-black-quest3-after-web-xr-xr-beacon-shot.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-computer-left.jpg](231530-xr-black-quest3-after-web-xr-xr-computer-left.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-computer-right.jpg](231530-xr-black-quest3-after-web-xr-xr-computer-right.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-computer.jpg](231530-xr-black-quest3-after-web-xr-xr-computer.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-copy.png](231530-xr-black-quest3-after-web-xr-xr-copy.png) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-down.jpg](231530-xr-black-quest3-after-web-xr-xr-down.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-left.jpg](231530-xr-black-quest3-after-web-xr-xr-left.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-menu-left.jpg](231530-xr-black-quest3-after-web-xr-xr-menu-left.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-right.jpg](231530-xr-black-quest3-after-web-xr-xr-right.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-standing-left.jpg](231530-xr-black-quest3-after-web-xr-xr-standing-left.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-standing.jpg](231530-xr-black-quest3-after-web-xr-xr-standing.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-sweep.mp4](231530-xr-black-quest3-after-web-xr-xr-sweep.mp4) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-turned.jpg](231530-xr-black-quest3-after-web-xr-xr-turned.jpg) |
| 23:15:30 | [231530-xr-black-quest3-after-web-xr-xr-view.jpg](231530-xr-black-quest3-after-web-xr-xr-view.jpg) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-headset-broken-layers.png](232716-xr-black-quest3-noon-web-xr-headset-broken-layers.png) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-headset-opaque.png](232716-xr-black-quest3-noon-web-xr-headset-opaque.png) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-headset-quest3-layers.png](232716-xr-black-quest3-noon-web-xr-headset-quest3-layers.png) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-headset-quest3-switch.png](232716-xr-black-quest3-noon-web-xr-headset-quest3-switch.png) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-page-broken-layers.jpg](232716-xr-black-quest3-noon-web-xr-page-broken-layers.jpg) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-page-opaque.jpg](232716-xr-black-quest3-noon-web-xr-page-opaque.jpg) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-page-quest3-layers.jpg](232716-xr-black-quest3-noon-web-xr-page-quest3-layers.jpg) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-page-quest3-no-layers.jpg](232716-xr-black-quest3-noon-web-xr-page-quest3-no-layers.jpg) |
| 23:27:16 | [232716-xr-black-quest3-noon-web-xr-page-quest3-switch.jpg](232716-xr-black-quest3-noon-web-xr-page-quest3-switch.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-after.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-after.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-blit-stopped.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-flat.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-lit-errors.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-pair.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-quest3-half-no-plants.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-quest3-left.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-quest3.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-unsupported.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-beacon-shot.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-left.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer-right.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-computer.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-copy.png) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-down.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-left.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-menu-left.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-right.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-standing-left.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-standing.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-000.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-001.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-002.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-003.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-004.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-005.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-006.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-007.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-008.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-009.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-010.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-011.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-012.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-013.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-014.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-015.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-016.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-017.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-018.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-019.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-020.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-021.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-022.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-023.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-024.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-025.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-026.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-027.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-028.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-029.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-030.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-031.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-032.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-033.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-034.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-035.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-036.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-037.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-038.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-039.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-040.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-041.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-042.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-043.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-044.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-045.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-046.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep-047.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-sweep.mp4) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-turned.jpg) |
| 23:56:10 | [235610-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg](235610-2026-12-11-vr-profiling-test-run-web-xr-xr-view.jpg) |
| 23:59:20 | [235920-vr-log-window-web-xr-vr-site-without-xr.jpg](235920-vr-log-window-web-xr-vr-site-without-xr.jpg) |
| 23:59:20 | [235920-vr-log-window-web-xr-xr-log-left.jpg](235920-vr-log-window-web-xr-xr-log-left.jpg) |
| 23:59:20 | [235920-vr-log-window-web-xr-xr-log-scrolled-left.jpg](235920-vr-log-window-web-xr-xr-log-scrolled-left.jpg) |
| 23:59:20 | [235920-vr-log-window-web-xr-xr-log.jpg](235920-vr-log-window-web-xr-xr-log.jpg) |
