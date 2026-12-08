# OCW build diary – day 28, 2026-12-08

10 commits (1 merges), +1414 / −61 lines, 62 images, 1 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 07:46 | `8581d199` | Windows installer: unsigned now, SignPath later; daily update check; x64 only; uninstall with checkboxes; no firewall rules (spec 11.7, v8.80) |
| 07:51 | `5aa773f7` | Places grouped from carriageway runs, report-only world-builder road-places (spec 4.8.10 W2c (2b-1)) |
| 07:51 | `0d14f401` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-ac0218f715557b65e |
| 07:54 | `25ceb179` | Places listing: measured counts, Landstrasse split, Q10; spec 4.8.10 W2c (2b-1) built (v8.81) |
| 20:25 | `9900a2a5` | Buildings on slopes: ground floor from the entrance side with a base below, no buried windows, a world check; varied doors, garages, roller shutters and bases (spec 4.8.11, v8.82) |
| 20:29 | `9c2f42ff` | Painted cycle paths: pictograms, lines, elephant feet and coloured surfaces on about half of the paths, varied per path and region; built after the junction work and the buildings on slopes (spec 4.8.12, v8.83) |
| 21:54 | `4cf7abeb` | Twin zebra crossings become one in a place: one zebra across the merged outline, twin-zebra count as a regression check; the 14490 split waits for 2b (spec 4.8.10 W2c (2b) stage (4), v8.84) |
| 21:59 | `0c05489f` | Buildings on slopes: ground floor from the wall facing the nearest road, storeys counted from it with the base below, entrance shares per region (spec 4.8.11 Q1–Q3 (a), v8.85) |
| 22:13 | `d8823db5` | Long side-by-side stretches cut every 250 m at most (spec 4.8.10 Q10 (a)) |
| 22:28 | `7a1775e3` | Places refined after the Tenerife knot: touching arms belong to the place, runs coming back within 25 m are one stretch, long mouths end where the carriageways stop touching + 2 m, gyratories not reported (spec 4.8.10 W2c (2b)) |

## Builds and build servers

37 build/test runs on the build machines, 2.2 h in total, 6 failed; 1342 server samples; cargo compiled 80 crates in 0.6 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 95% |
| leela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| marge | 37 | 2.2 | 0.6 | 80 | 0.0 | 6 | 99% |

Failed runs:

- 07:27 marge: `source ~/.cargo/env; cargo fmt --all && cargo fmt --all --check && cargo clippy ` (exit 1, log `build-log/072758-marge-1041335.log`)
- 07:28 marge: `source ~/.cargo/env; cargo fmt --all && cargo fmt --all --check && cargo clippy ` (exit 1, log `build-log/072824-marge-1041965.log`)
- 20:26 marge: `bash test-output/w2c-places/tenerife-2359/issues/render_issues.sh; bash test-out` (exit 2, log `build-log/202616-marge-2695488.log`)
- 20:26 marge: `source ~/.cargo/env; T=data/tenerife/tenerife.ocwpkg; L=data/pilot/liechtenstein` (exit 1, log `build-log/202616-marge-2695527.log`)
- 22:36 marge: `pwd cargo test -p ocw-world --lib buildings 2>&1 | tail -15 cargo build --releas` (exit 127, log `build-log/223620-marge-901602.log`)
- 22:49 marge: `cargo test -p ocw-render --lib roofs_ 2>&1 | tail -25 cargo test -p ocw-render -` (exit 255, log `build-log/224936-marge-916178.log`)

Longest runs:

- 20 min on marge: `source ~/.cargo/env; cargo fmt --all && cargo fmt --all --check && cargo clippy `
- 11 min on marge: `source ~/.cargo/env; cargo build -q --release -p world-builder 2>&1 | tail -3; m`
- 10 min on marge: `cargo build --release -p ocw-render --example roof_probe 2>&1 | grep -E "^error"`
- 9 min on marge: `source ~/.cargo/env; cargo build --release -p ocw-desktop 2>&1 | tail -5; ls -la`
- 9 min on marge: `export OCW_WORLD_TENERIFE=$HOME/src/OCW/data/tenerife/tenerife.ocwpkg OCW_WORLD_`

## Token usage

213.8 M tokens in 1,319 model messages (output 1.0 M, cache reads 203.2 M, cache writes 9.6 M, uncached input 3 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 101.5 M | 468 k | 608 |
| Build, release & infra | 53.0 M | 313 k | 300 |
| Worlds & terrain | 25.9 M | 113 k | 209 |
| Art project | 12.7 M | 58 k | 80 |
| Planning & spec | 6.9 M | 33 k | 55 |
| Multiplayer & server | 6.0 M | 11 k | 19 |
| UI & menus | 5.3 M | 25 k | 38 |
| Materials & look | 1.6 M | 4 k | 7 |
| Riders & bikes | 841 k | 2 k | 3 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Build 4.8.11 buildings on slopes | Build, release & infra | 27.4 M | 132 k |
| agent: Day 27 variant C: diff rave | Other | 21.8 M | 98 k |
| agent: Day 27 prep: housekeeping + emoji | Other | 15.8 M | 82 k |
| agent: Day 27 variant B: quiz show | Other | 13.5 M | 77 k |
| agent: Investigate building roof hole | Build, release & infra | 12.8 M | 52 k |
| agent: Day 27 variant A: junction diary | Art project | 12.7 M | 58 k |
| agent: Investigate knot road glitches | Other | 10.9 M | 50 k |
| agent: Build W2c stage 2b-2 | Build, release & infra | 10.2 M | 120 k |
| agent: Plan solution for Tenerife knot | Worlds & terrain | 8.5 M | 53 k |
| agent: W2c (2b-1): place grouping | Other | 7.2 M | 34 k |
| agent: Build San Andrés–Chamorga route | Worlds & terrain | 6.9 M | 24 k |
| agent: Render Tenerife knot 2359 | Worlds & terrain | 4.6 M | 19 k |
| agent: Roof fix a+b with spade fallback | Other | 4.5 M | 27 k |
| coordination: one addition for the day video could be usi ng emojies | Other | 4.0 M | 9 k |
| agent: Day 27 video: plan fresh concept | Planning & spec | 3.4 M | 22 k |
| coordination: Regarding buildings i have a general addition, do planning: sometimes the window… | Worlds & terrain | 3.4 M | 10 k |
| coordination: create a CLAUDE.md with what you have for the homepage and ocw-server on deploy … | Multiplayer & server | 3.3 M | 7 k |
| coordination: create all three videos | Other | 3.3 M | 10 k |
| coordination: put the route on marge and adjust the kiosk app so that it starts with the san a… | UI & menus | 3.0 M | 14 k |
| coordination: can you create a new route on tenerifa: San Andres to Charmorga? put this route … | Multiplayer & server | 2.7 M | 4 k |
| coordination: check and update the open question section, in appendex and the build dashboard | UI & menus | 2.3 M | 11 k |
| coordination: i didnt see the pictures for the roof hole fix, can you send them again? | Other | 2.1 M | 3 k |
| coordination: continue all stopped jobs here | Other | 1.9 M | 2 k |
| coordination: okay, write the house change apecification into the spec. when would be a good t… | Planning & spec | 1.7 M | 5 k |
| coordination: yes | Other | 1.7 M | 5 k |
| coordination: elaborate what the triangulation library would do and if we could reuse it? | Other | 1.6 M | 4 k |
| coordination: q10: can you create a sketch illustrating the options? | Other | 1.4 M | 8 k |
| coordination: but there are roads with more than 24 arms in the maos, richt? what happens to t… | Other | 1.3 M | 3 k |
| coordination: okay, create a rendering for the big knot in tenerifa 2359. make it part of the … | Worlds & terrain | 1.2 M | 4 k |
| coordination: Cyclelane markings: 1 a, 2. a and b, 3. a, put into spec | Materials & look | 1.2 M | 3 k |
| coordination: all three proposals (1a, 2a, 3a) | Other | 1.2 M | 5 k |
| coordination: use also leela for building and video creation. | Build, release & infra | 1.2 M | 3 k |
| agent: Art video renders on leela | Other | 1.1 M | 16 k |
| coordination: also create a sketch what the 24 arms topic mean and how its implemented now, al… | Other | 1.0 M | 8 k |
| coordination: planning: i noticed that for video recording we need ffmpeg, which is currently … | Build, release & infra | 969 k | 3 k |
| coordination: use opus and planning before: can you create the day video of yesterday? do some… | Planning & spec | 887 k | 3 k |
| coordination: 2b Q-a: a, 2b Q-c: b, 2b Q-d: no, don't report | Other | 862 k | 4 k |
| coordination: Planning regarding road painting: some cyclepaths have paintings, like little bi… | Riders & bikes | 841 k | 2 k |
| coordination: create an image showing how the fix a+b would look like. whats the estimated dif… | Other | 720 k | 1 k |
| coordination: is everything decided for the next world build? 2b? | Worlds & terrain | 710 k | 2 k |

## CO2 footprint (estimate)

**≈ 5.6 kg CO2e (0.96–32)** – about as much as 213 hours of video streaming. 15 kWh (3.8–70). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 14 | 5.3 | 0.83–31 |
| Build machines and coordinator | 0.88 | 0.30 | 0.13–0.64 |
| **Total** | 15 | 5.6 | 0.96–32 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| deb | 24.0 (all day) | 0.60 | 0.21 |
| marge | 1.8 busy | 0.28 | 0.095 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 2.5 (0.38–15) |
| Build, release & infra | 1.4 (0.22–7.8) |
| Worlds & terrain | 0.67 (0.11–3.8) |
| Art project | 0.42 (0.084–2.1) |
| Planning & spec | 0.16 (0.021–0.95) |
| UI & menus | 0.12 (0.017–0.73) |
| Multiplayer & server | 0.099 (0.007–0.72) |
| Materials & look | 0.028 (0.002–0.20) |
| Riders & bikes | 0.014 (0.001–0.10) |

## Prompts

48 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 07:18 | was is the trainer fix planning to di? |
| 07:20 | would bringing up leela speed up building? i notice that there now only runs one build job |
| 07:22 | could the grouping job also use all cpu cores? |
| 07:24 | why does ocw-world have to be build for the browser? |
| 07:25 | yes |
| 07:44 | check and update the open question section, in appendex and the build dashboard |
| 13:33 | q10: can you create a sketch illustrating the options? |
| 13:37 | where does the limit come from ypu mentioned? |
| 13:39 | also create a sketch what the 24 arms topic mean and how its implemented now, also on regards to the 250m |
| 18:05 | but there are roads with more than 24 arms in the maos, richt? what happens to them as of today? |
| 19:17 | okay, create a rendering for the big knot in tenerifa 2359. make it part of the day video. |
| 19:21 | can the day videos be done with sonnet? |
| 19:22 | what also should be rendered for the tenerifa knot is what a possible solution would look like. do that planning with opus. |
| 19:25 | use opus and planning before: can you create the day video of yesterday? do something new and fresh, a little bit crazy, break the routine. |
| 19:26 | one addition for the day video could be usi ng emojies |
| 19:48 | create all three videos |
| 20:14 | Regarding buildings i have a general addition, do planning: sometimes the windows are half submerged by terrain. thats not how windows are i |
| 20:21 | Planning: Regarding the house window topic: i like your proposal a,c,d. Also make some variety, some houses with a garage and a dior, some w |
| 20:22 | Planning regarding road painting: some cyclepaths have paintings, like little bikes, lines etc. Dont do all of the cyclepaths with that, onl |
| 20:25 | okay, write the house change apecification into the spec. when would be a good time to implement this? |
| 20:29 | Cyclelane markings: 1 a, 2. a and b, 3. a, put into spec |
| 20:31 | can you create a new route on tenerifa: San Andres to Charmorga? put this route on the deploy server. |
| 21:09 | continue all stopped jobs |
| 21:09 | wait |
| 21:12 | continue all stopped jobs here |
| 21:20 | create a  CLAUDE.md with what you have for the homepage and ocw-server on deploy so i can continue that in a new project. |
| 21:24 | i also have a different remote session, how to get the context in there? |
| 21:31 | i didnt see the pictures for the roof hole fix, can you send them again? |
| 21:38 | create an image showing how the fix a+b would look like. whats the estimated difference to fix c? |
| 21:40 | put the route on marge and adjust the kiosk app so that it starts with the san andres charmorga route. |
| 21:46 | postpone c) until we have reviewed the results of a |
| 21:53 | Yes, Issue 1 , no interim fix, lets wait for 2b and then revisit.  Isssue 2: Is there an update planned about the markings? |
| 21:54 | yes, add this as a rule to 2b. |
| 21:55 | the house fixes are decided and planned, right? |
| 21:56 | how is the hight of a house determined today? |
| 21:59 | all three proposals (1a, 2a, 3a) |
| 22:04 | is the route rolled out on marge? |
| 22:05 | is everything decided for the next world build? 2b? |
| 22:09 | 4.8.10 Q10: whats the problem if we dont cut the roads? whats better if we cut it? |
| 22:13 | decided 4.8.10 Q10: a |
| 22:14 | create a sketch showing 2b options |
| 22:15 | elaborate what the triangulation library would do and if we could reuse it? |
| 22:27 | 2b Q-a: a, 2b Q-c: b, 2b Q-d: no, don't report |
| 22:30 | can you create a test rendering of the roof with the courtyard house and  a+b |
| 22:32 | so can you do c with spade only if b indicates that the building failed? would that have fixed the courtyard? would you have to do a lot of  |
| 22:34 | yes |
| 22:47 | use also leela for building and video creation. |
| 22:47 | planning: i noticed that for video recording we need ffmpeg, which is currently not installed on windows clients. can we ship it or link it? |

## Features

8 spec versions added, 1 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 8.80 | Decided: 7 Q2 – windows installer | 07:51 `0d14f401` (merge) | ok at 07:52, 1 suites, 8 passed, 0 failed (commit) |
| 8.81 | Places grouped and listed | 07:54 `25ceb179` | – |
| 8.82 | Buildings on slopes | 20:25 `9900a2a5` | – |
| 8.83 | Painted cycle paths | 20:29 `9c2f42ff` | – |
| 8.84 | Twin zebra crossings become one in a place | 21:54 `4cf7abeb` | – |
| 8.85 | Buildings on slopes | 21:59 `0c05489f` | – |
| 8.86 | Long side-by-side stretches are cut every 250 m at most | 22:13 `d8823db5` | – |
| 8.87 | Places: arms that touch along their whole length belong to the place, runs of one road co… | 22:28 `7a1775e3` | – |

## Agent jobs

5 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| ac0218f715557b65e | ac0218f7 | 08:09 | 08:09 | merged |  | `25ceb179` |
| a3069f9268af9bbb0 | main | 19:21 | 22:04 | reported |  | `5c65f4a 14d4cc3 3e4ef12 7e83ef5` |
| agent-a45fe8c431c37eb8a | a45fe8c4 | 21:59 |  | started |  |  |
| ade002656c2dd0eb9 | roof-pre | 22:10 | 22:10 | abandoned |  |  |
| worktree-agent-abea35fa154508376 | abea35fa | 22:34 |  | started |  |  |

## Incidents

107 collected (janitor-delete 4, machine-offline 51, machine-online 49, oom-kill 1, runs-failed 1, unit-failed 1), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:04 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 00:05 | machine-online | Win11Builder | Win11Builder back online |
| 00:32 | machine-offline | marge | marge unreachable (timeout) |
| 00:33 | machine-online | marge | marge back online |
| 00:34 | machine-offline | marge | marge unreachable (timeout) |
| 00:38 | machine-online | marge | marge back online |
| 00:39 | machine-offline | marge | marge unreachable (timeout) |
| 00:40 | machine-online | marge | marge back online |
| 02:19 | machine-offline | marge | marge unreachable (timeout) |
| 02:22 | machine-online | marge | marge back online |
| 04:01 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:02 | machine-online | Win11Builder | Win11Builder back online |
| 04:03 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:05 | machine-online | Win11Builder | Win11Builder back online |
| 04:09 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-adca634c9d276ad35/target (19.4 GB) |
| 04:47 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:49 | machine-online | Win11Builder | Win11Builder back online |
| 04:55 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 04:57 | machine-online | Win11Builder | Win11Builder back online |
| 05:10 | machine-offline | marge | marge unreachable (ssh error) |
| 05:11 | machine-online | marge | marge back online |
| 05:13 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 05:20 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 05:22 | machine-online | Win11Builder | Win11Builder back online |
| 07:49 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:50 | machine-online | Win11Builder | Win11Builder back online |
| 07:55 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 07:55 | janitor-delete | marge | janitor delete OCW-worktree-agent-ac0218f715557b65e/target (44.8 GB) |
| 07:56 | machine-online | Win11Builder | Win11Builder back online |
| 08:00 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 08:01 | machine-online | Win11Builder | Win11Builder back online |
| 08:09 | machine-offline | marge | marge unreachable (timeout) |
| 08:10 | machine-online | marge | marge back online |
| 08:25 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 08:26 | machine-online | Win11Builder | Win11Builder back online |
| 08:28 | machine-offline | marge | marge unreachable (ssh error) |
| 08:29 | machine-online | marge | marge back online |
| 08:41 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 08:42 | machine-online | Win11Builder | Win11Builder back online |
| 08:46 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 08:48 | machine-online | Win11Builder | Win11Builder back online |
| 09:39 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 09:40 | machine-online | Win11Builder | Win11Builder back online |
| 09:47 | machine-offline | marge | marge unreachable (no route to host) |
| 09:48 | machine-online | marge | marge back online |
| 09:51 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 09:52 | machine-online | Win11Builder | Win11Builder back online |
| 10:03 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 10:04 | machine-online | Win11Builder | Win11Builder back online |
| 10:26 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 10:27 | machine-online | Win11Builder | Win11Builder back online |
| 10:32 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 10:33 | machine-online | Win11Builder | Win11Builder back online |
| 10:44 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 10:47 | machine-online | Win11Builder | Win11Builder back online |
| 10:52 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 10:53 | machine-online | Win11Builder | Win11Builder back online |
| 11:03 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |

## Media

| Time | File |
|---|---|
| 19:31:35 | [193135-w2c-places-tenerife-2359-place2359-plan.png](193135-w2c-places-tenerife-2359-place2359-plan.png) |
| 19:34:12 | [193412-w2c-places-tenerife-2359-aerial-northeast.jpg](193412-w2c-places-tenerife-2359-aerial-northeast.jpg) |
| 19:34:12 | [193412-w2c-places-tenerife-2359-aerial-south.jpg](193412-w2c-places-tenerife-2359-aerial-south.jpg) |
| 19:34:12 | [193412-w2c-places-tenerife-2359-eye-avenida.jpg](193412-w2c-places-tenerife-2359-eye-avenida.jpg) |
| 19:34:13 | [193413-w2c-places-tenerife-2359-eye-side.jpg](193413-w2c-places-tenerife-2359-eye-side.jpg) |
| 19:43:47 | [194347-w2c-places-tenerife-2359-aerial2-northeast.jpg](194347-w2c-places-tenerife-2359-aerial2-northeast.jpg) |
| 19:43:47 | [194347-w2c-places-tenerife-2359-aerial2-south.jpg](194347-w2c-places-tenerife-2359-aerial2-south.jpg) |
| 19:43:47 | [194347-w2c-places-tenerife-2359-aerial2-west.jpg](194347-w2c-places-tenerife-2359-aerial2-west.jpg) |
| 19:43:47 | [194347-w2c-places-tenerife-2359-circle-knot.jpg](194347-w2c-places-tenerife-2359-circle-knot.jpg) |
| 19:43:47 | [194347-w2c-places-tenerife-2359-circle-knot.mp4](194347-w2c-places-tenerife-2359-circle-knot.mp4) |
| 19:43:48 | [194348-w2c-places-tenerife-2359-solution-proposal.png](194348-w2c-places-tenerife-2359-solution-proposal.png) |
| 19:43:48 | [194348-w2c-places-tenerife-2359-solution-today.png](194348-w2c-places-tenerife-2359-solution-today.png) |
| 19:43:49 | [194349-w2c-places-tenerife-2359-solution-compare.png](194349-w2c-places-tenerife-2359-solution-compare.png) |
| 19:44:00 | [194400-w2c-places-tenerife-2359-solution-overlay.jpg](194400-w2c-places-tenerife-2359-solution-overlay.jpg) |
| 20:13:29 | [201329-w2c-places-tenerife-2359-issues-user-marked.jpg](201329-w2c-places-tenerife-2359-issues-user-marked.jpg) |
| 20:25:52 | [202552-w2c-places-tenerife-2359-issues-roof-88-top.jpg](202552-w2c-places-tenerife-2359-issues-roof-88-top.jpg) |
| 20:26:07 | [202607-w2c-places-tenerife-2359-issues-roof-88-west.jpg](202607-w2c-places-tenerife-2359-issues-roof-88-west.jpg) |
| 20:26:23 | [202623-w2c-places-tenerife-2359-issues-roof-88-northwest.jpg](202623-w2c-places-tenerife-2359-issues-roof-88-northwest.jpg) |
| 20:26:39 | [202639-w2c-places-tenerife-2359-issues-roof-88-closeup.jpg](202639-w2c-places-tenerife-2359-issues-roof-88-closeup.jpg) |
| 20:26:42 | [202642-w2c-places-tenerife-2359-issues-split14490-top.jpg](202642-w2c-places-tenerife-2359-issues-split14490-top.jpg) |
| 20:26:57 | [202657-w2c-places-tenerife-2359-issues-roof-1-top.jpg](202657-w2c-places-tenerife-2359-issues-roof-1-top.jpg) |
| 20:26:58 | [202658-w2c-places-tenerife-2359-issues-split14490-top-oblique.jpg](202658-w2c-places-tenerife-2359-issues-split14490-top-oblique.jpg) |
| 20:27:15 | [202715-w2c-places-tenerife-2359-issues-split14490-eye-west.jpg](202715-w2c-places-tenerife-2359-issues-split14490-eye-west.jpg) |
| 20:27:33 | [202733-w2c-places-tenerife-2359-issues-split14490-eye-north.jpg](202733-w2c-places-tenerife-2359-issues-split14490-eye-north.jpg) |
| 20:27:51 | [202751-w2c-places-tenerife-2359-issues-zebra44664-top.jpg](202751-w2c-places-tenerife-2359-issues-zebra44664-top.jpg) |
| 20:28:07 | [202807-w2c-places-tenerife-2359-issues-zebra44664-eye.jpg](202807-w2c-places-tenerife-2359-issues-zebra44664-eye.jpg) |
| 20:28:23 | [202823-w2c-places-tenerife-2359-issues-building51690-top.jpg](202823-w2c-places-tenerife-2359-issues-building51690-top.jpg) |
| 20:28:38 | [202838-w2c-places-tenerife-2359-issues-building51690-eye.jpg](202838-w2c-places-tenerife-2359-issues-building51690-eye.jpg) |
| 20:28:55 | [202855-w2c-places-tenerife-2359-issues-split14490-top-pre-w2.jpg](202855-w2c-places-tenerife-2359-issues-split14490-top-pre-w2.jpg) |
| 20:29:10 | [202910-w2c-places-tenerife-2359-issues-split14490-top-oblique-pre-w2.jpg](202910-w2c-places-tenerife-2359-issues-split14490-top-oblique-pre-w2.jpg) |
| 20:29:26 | [202926-w2c-places-tenerife-2359-issues-split14490-eye-west-pre-w2.jpg](202926-w2c-places-tenerife-2359-issues-split14490-eye-west-pre-w2.jpg) |
| 20:29:42 | [202942-w2c-places-tenerife-2359-issues-split14490-eye-north-pre-w2.jpg](202942-w2c-places-tenerife-2359-issues-split14490-eye-north-pre-w2.jpg) |
| 20:29:59 | [202959-w2c-places-tenerife-2359-issues-zebra44664-top-pre-w2.jpg](202959-w2c-places-tenerife-2359-issues-zebra44664-top-pre-w2.jpg) |
| 20:30:14 | [203014-w2c-places-tenerife-2359-issues-zebra44664-eye-pre-w2.jpg](203014-w2c-places-tenerife-2359-issues-zebra44664-eye-pre-w2.jpg) |
| 20:30:30 | [203030-w2c-places-tenerife-2359-issues-building51690-top-pre-w2.jpg](203030-w2c-places-tenerife-2359-issues-building51690-top-pre-w2.jpg) |
| 20:30:45 | [203045-w2c-places-tenerife-2359-issues-building51690-eye-pre-w2.jpg](203045-w2c-places-tenerife-2359-issues-building51690-eye-pre-w2.jpg) |
| 21:13:19 | [211319-routes-tenerife-san-andres-chamorga-san-andres-chamorga-map.png](211319-routes-tenerife-san-andres-chamorga-san-andres-chamorga-map.png) |
| 21:14:18 | [211418-routes-tenerife-san-andres-chamorga-1-start-san-andres.jpg](211418-routes-tenerife-san-andres-chamorga-1-start-san-andres.jpg) |
| 21:14:48 | [211448-routes-tenerife-san-andres-chamorga-2-climb-ridge.jpg](211448-routes-tenerife-san-andres-chamorga-2-climb-ridge.jpg) |
| 21:15:14 | [211514-routes-tenerife-san-andres-chamorga-3-chamorga.jpg](211514-routes-tenerife-san-andres-chamorga-3-chamorga.jpg) |
| 21:56:39 | [215639-w2c-places-tenerife-2359-issues-roof-88-top-after-a.jpg](215639-w2c-places-tenerife-2359-issues-roof-88-top-after-a.jpg) |
| 21:56:54 | [215654-w2c-places-tenerife-2359-issues-roof-88-west-after-a.jpg](215654-w2c-places-tenerife-2359-issues-roof-88-west-after-a.jpg) |
| 21:57:08 | [215708-w2c-places-tenerife-2359-issues-roof-88-northwest-after-a.jpg](215708-w2c-places-tenerife-2359-issues-roof-88-northwest-after-a.jpg) |
| 21:57:23 | [215723-w2c-places-tenerife-2359-issues-roof-88-closeup-after-a.jpg](215723-w2c-places-tenerife-2359-issues-roof-88-closeup-after-a.jpg) |
| 21:57:37 | [215737-w2c-places-tenerife-2359-issues-roof-1-top-after-a.jpg](215737-w2c-places-tenerife-2359-issues-roof-1-top-after-a.jpg) |
| 21:59:57 | [215957-w2c-places-tenerife-2359-issues-roof-left-70-top-after-a.jpg](215957-w2c-places-tenerife-2359-issues-roof-left-70-top-after-a.jpg) |
| 22:00:11 | [220011-w2c-places-tenerife-2359-issues-roof-left-70-oblique-after-a.jpg](220011-w2c-places-tenerife-2359-issues-roof-left-70-oblique-after-a.jpg) |
| 22:00:25 | [220025-w2c-places-tenerife-2359-issues-roof-left-658-top-after-a.jpg](220025-w2c-places-tenerife-2359-issues-roof-left-658-top-after-a.jpg) |
| 22:00:40 | [220040-w2c-places-tenerife-2359-issues-roof-left-658-oblique-after-a.jpg](220040-w2c-places-tenerife-2359-issues-roof-left-658-oblique-after-a.jpg) |
| 22:00:52 | [220052-w2c-places-tenerife-2359-issues-roof-88-top-compare.jpg](220052-w2c-places-tenerife-2359-issues-roof-88-top-compare.jpg) |
| 22:00:53 | [220053-w2c-places-tenerife-2359-issues-roof-88-closeup-compare.jpg](220053-w2c-places-tenerife-2359-issues-roof-88-closeup-compare.jpg) |
| 22:36:05 | [223605-scenes-slopes-after-slope-tf-puerto-a.jpg](223605-scenes-slopes-after-slope-tf-puerto-a.jpg) |
| 22:36:19 | [223619-scenes-slopes-after-slope-tf-puerto-b.jpg](223619-scenes-slopes-after-slope-tf-puerto-b.jpg) |
| 22:36:36 | [223636-scenes-slopes-after-slope-bf-murg-a.jpg](223636-scenes-slopes-after-slope-bf-murg-a.jpg) |
| 22:36:53 | [223653-scenes-slopes-after-slope-bf-murg-b.jpg](223653-scenes-slopes-after-slope-bf-murg-b.jpg) |
| 22:37:10 | [223710-scenes-slopes-before-slope-tf-puerto-a.jpg](223710-scenes-slopes-before-slope-tf-puerto-a.jpg) |
| 22:37:25 | [223725-scenes-slopes-before-slope-tf-puerto-b.jpg](223725-scenes-slopes-before-slope-tf-puerto-b.jpg) |
| 22:37:43 | [223743-scenes-slopes-before-slope-bf-murg-a.jpg](223743-scenes-slopes-before-slope-bf-murg-a.jpg) |
| 22:38:04 | [223804-scenes-slopes-before-slope-bf-murg-b.jpg](223804-scenes-slopes-before-slope-bf-murg-b.jpg) |
| 22:38:36 | [223836-scenes-slopes-compare-slope-bf-murg-a-before-after.jpg](223836-scenes-slopes-compare-slope-bf-murg-a-before-after.jpg) |
| 22:38:36 | [223836-scenes-slopes-compare-slope-bf-murg-b-before-after.jpg](223836-scenes-slopes-compare-slope-bf-murg-b-before-after.jpg) |
| 22:38:36 | [223836-scenes-slopes-compare-slope-tf-puerto-a-before-after.jpg](223836-scenes-slopes-compare-slope-tf-puerto-a-before-after.jpg) |
| 22:38:36 | [223836-scenes-slopes-compare-slope-tf-puerto-b-before-after.jpg](223836-scenes-slopes-compare-slope-tf-puerto-b-before-after.jpg) |
