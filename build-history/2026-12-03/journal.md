# OCW build diary – day 23, 2026-12-03

0 commits (0 merges), +0 / −0 lines, 71 images, 2 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|

## Builds and build servers

15 build/test runs on the build machines, 2.6 h in total, 0 failed; 1374 server samples; cargo compiled 6 crates in 0.5 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 28% |
| leela | 13 | 2.3 | 0.2 | 6 | 0.0 | 0 | 36% |
| macos | 2 | 0.3 | 0.3 | 0 | 0.0 | 0 | 99% |
| marge | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 1% |

Longest runs:

- 32 min on leela: `cargo test -p ocw-client --lib perf:: 2>&1 | grep -E "test result|panicked"; bas`
- 29 min on leela: `cargo test -p ocw-ui --lib perf 2>&1 | grep -E "test result|panicked|FAILED|^err`
- 18 min on leela: `bash target-perf-run.sh`
- 15 min on macos: `make test-web-build 2>&1 | grep -E "^(error|warning)|-->|Finished" | head -40; e`
- 15 min on leela: `make lint 2>&1 | tail -4; cargo test --workspace --no-fail-fast 2>&1 | grep -E "`

## Token usage

146.8 M tokens in 462 model messages (output 280 k, cache reads 143.5 M, cache writes 3.0 M, uncached input 1 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 146.8 M | 280 k | 462 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Opus: smoothness tests 11.4.2 S5+ | Other | 120.6 M | 230 k |
| coordination: @"~/.claude/uploads/e04e9dc8-43c6-409c-a780-31815783e9fa/3f9752bd-Scr… | Other | 12.6 M | 7 k |
| agent: Opus: day 22 video + publish | Other | 10.0 M | 34 k |
| agent: Privacy sweep day-22 sheets | Other | 3.6 M | 9 k |

## Agent jobs

2 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Day 22 video (2026-12-02) + publish + README | ac3ec9bf | 00:16 | 00:55 | merged |  |  |
| Smoothness and frame-rate tests 11.4.2 S5+ | a6fd0520 | 01:16 |  | started |  |  |

## Incidents

8 collected (machine-offline 6, machine-online 2), 2 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:10 | machine-offline | marge | marge unreachable (no route to host) |
| 07:31 | machine-offline | Win11Builder | Win11Builder unreachable (no route to host) |
| 09:01 | machine-offline | leela | leela unreachable (no route to host) |
| 14:32 | machine-offline | macos | macos unreachable (timeout) |
| 14:49 | machine-online | macos | macos back online |
| 21:59 | machine-online | leela | leela back online |
| 22:23 | machine-offline | leela | leela unreachable (no route to host) |

### Root-cause notes


Root-cause notes by the coordinator (docs/ART-PROJECT.md §2.6). The collected
entries (journal, build log) are in `logs/build-log/incidents.jsonl` and in
the journal's "Incidents" section.

### 03:51 – The weekly limit was reached

- **What happened:** at 03:51 the agent building the frame-rate tests (spec
  11.4.2 S5 – S11) stopped with "You've hit your weekly limit · resets Dec 5,
  9am"; the coordinator stopped with the same message at 04:17. No commit,
  merge, prompt or build run followed for the rest of the day.
- **Cause:** the account's weekly token limit.
- **Effect:** S5 – S11 (the frame-time recorder, `make test-perf`,
  `make test-web-perf`, the soak, the dashboard's Smoothness card, the VR
  rules; the spec row v8.15) stay uncommitted in the agent's worktree, with
  leela's first baseline and the day's 73 pictures and videos. The day has
  no commits; day 22's video (published at 00:54) is its only push.
- **Fix:** wait for the reset on 2026-12-05 at 09:00, then commit, check and
  merge the worktree's work.

### 00:00 – Most build machines unreachable

- **What happened:** marge, Win11Builder and Weela were unreachable ("no route
  to host") nearly all day; leela came and went; only the Mac stayed online.
- **Effect:** the night's runs went to leela (13) and the Mac (2).

## Media

| Time | File |
|---|---|
| 02:26:09 | [022609-perf-leela-lavapipe-hills-frames.png](022609-perf-leela-lavapipe-hills-frames.png) |
| 02:31:38 | [023138-perf-leela-baseline-hills-frames.png](023138-perf-leela-baseline-hills-frames.png) |
| 02:32:04 | [023204-perf-leela-baseline-hills-graph.jpg](023204-perf-leela-baseline-hills-graph.jpg) |
| 02:36:00 | [023600-perf-leela-scenes-valley-frames.png](023600-perf-leela-scenes-valley-frames.png) |
| 02:36:37 | [023637-perf-leela-scenes-valley-graph.jpg](023637-perf-leela-scenes-valley-graph.jpg) |
| 02:40:05 | [024005-perf-leela-scenes-town-frames.png](024005-perf-leela-scenes-town-frames.png) |
| 02:40:33 | [024033-perf-leela-scenes-town-graph.jpg](024033-perf-leela-scenes-town-graph.jpg) |
| 02:44:30 | [024430-perf-leela-scenes-forest-frames.png](024430-perf-leela-scenes-forest-frames.png) |
| 02:45:05 | [024505-perf-leela-scenes-forest-graph.jpg](024505-perf-leela-scenes-forest-graph.jpg) |
| 02:49:04 | [024904-perf-leela-scenes-pass-fog-frames.png](024904-perf-leela-scenes-pass-fog-frames.png) |
| 02:49:40 | [024940-perf-leela-scenes-pass-fog-graph.jpg](024940-perf-leela-scenes-pass-fog-graph.jpg) |
| 02:53:01 | [025301-perf-leela-scenes-hills-frames.png](025301-perf-leela-scenes-hills-frames.png) |
| 02:53:26 | [025326-perf-leela-scenes-hills-graph.jpg](025326-perf-leela-scenes-hills-graph.jpg) |
| 03:06:17 | [030617-perf-leela-compare-hills-frames.png](030617-perf-leela-compare-hills-frames.png) |
| 03:06:43 | [030643-perf-leela-compare-hills-graph.jpg](030643-perf-leela-compare-hills-graph.jpg) |
| 03:08:05 | [030805-perf-leela-soak-soak-shot-01.jpg](030805-perf-leela-soak-soak-shot-01.jpg) |
| 03:09:25 | [030925-perf-leela-soak-2026-12-03-02-09-05.mp4](030925-perf-leela-soak-2026-12-03-02-09-05.mp4) |
| 03:09:35 | [030935-perf-leela-soak-soak-shot-02.jpg](030935-perf-leela-soak-soak-shot-02.jpg) |
| 03:11:06 | [031106-perf-leela-soak-soak-shot-03.jpg](031106-perf-leela-soak-soak-shot-03.jpg) |
| 03:12:37 | [031237-perf-leela-soak-soak-shot-04.jpg](031237-perf-leela-soak-soak-shot-04.jpg) |
| 03:13:08 | [031308-perf-leela-soak-soak-frames.png](031308-perf-leela-soak-soak-frames.png) |
| 03:28:05 | [032805-perf-leela-web-web-chromium-webgpu-hills-graph-graph.jpg](032805-perf-leela-web-web-chromium-webgpu-hills-graph-graph.jpg) |
| 03:28:08 | [032808-perf-leela-web-web-chromium-webgpu-hills-graph-report.png](032808-perf-leela-web-web-chromium-webgpu-hills-graph-report.png) |
| 03:32:04 | [033204-perf-leela-web-web-chromium-webgl2-hills-graph-graph.jpg](033204-perf-leela-web-web-chromium-webgl2-hills-graph-graph.jpg) |
| 03:32:06 | [033206-perf-leela-web-web-chromium-webgl2-hills-graph-report.png](033206-perf-leela-web-web-chromium-webgl2-hills-graph-report.png) |
| 03:34:37 | [033437-perf-leela-web-pictures-web-chromium-webgpu-hills-graph-graph.jpg](033437-perf-leela-web-pictures-web-chromium-webgpu-hills-graph-graph.jpg) |
| 03:34:44 | [033444-perf-leela-web-pictures-web-chromium-webgpu-hills-graph-report.png](033444-perf-leela-web-pictures-web-chromium-webgpu-hills-graph-report.png) |
| 03:35:36 | [033536-perf-leela-web-pictures-web-chromium-webgl2-hills-graph-graph.jpg](033536-perf-leela-web-pictures-web-chromium-webgl2-hills-graph-graph.jpg) |
| 03:35:38 | [033538-perf-leela-web-pictures-web-chromium-webgl2-hills-graph-report.png](033538-perf-leela-web-pictures-web-chromium-webgl2-hills-graph-report.png) |
| 03:35:39 | [033539-perf-leela-compare-hills-comparison.png](033539-perf-leela-compare-hills-comparison.png) |
| 03:44:04 | [034404-relaunch-relaunch-after-adapter-and-reset.jpg](034404-relaunch-relaunch-after-adapter-and-reset.jpg) |
| 03:46:37 | [034637-web-web-calendar-select.jpg](034637-web-web-calendar-select.jpg) |
| 03:46:37 | [034637-web-web-calendar.jpg](034637-web-web-calendar.jpg) |
| 03:46:37 | [034637-web-web-console.jpg](034637-web-web-console.jpg) |
| 03:46:37 | [034637-web-web-damage-crash.jpg](034637-web-web-damage-crash.jpg) |
| 03:46:37 | [034637-web-web-damage-fresh.jpg](034637-web-web-damage-fresh.jpg) |
| 03:46:37 | [034637-web-web-devices-collapsed.jpg](034637-web-web-devices-collapsed.jpg) |
| 03:46:37 | [034637-web-web-devices-expanded.jpg](034637-web-web-devices-expanded.jpg) |
| 03:46:37 | [034637-web-web-downloads-OCW-2026-12-03-03-48-11.jpg](034637-web-web-downloads-OCW-2026-12-03-03-48-11.jpg) |
| 03:46:37 | [034637-web-web-downloads-OCW-2026-12-03-03-48-15.jpg](034637-web-web-downloads-OCW-2026-12-03-03-48-15.jpg) |
| 03:46:37 | [034637-web-web-downloads-ocw-2026-12-03-03-48-42.webm](034637-web-web-downloads-ocw-2026-12-03-03-48-42.webm) |
| 03:46:37 | [034637-web-web-gamepad.jpg](034637-web-web-gamepad.jpg) |
| 03:46:37 | [034637-web-web-gps.jpg](034637-web-web-gps.jpg) |
| 03:46:37 | [034637-web-web-history-delete.jpg](034637-web-web-history-delete.jpg) |
| 03:46:37 | [034637-web-web-history-ride-file.jpg](034637-web-web-history-ride-file.jpg) |
| 03:46:37 | [034637-web-web-history-ride-map.jpg](034637-web-web-history-ride-map.jpg) |
| 03:46:37 | [034637-web-web-hud.jpg](034637-web-web-hud.jpg) |
| 03:46:37 | [034637-web-web-input-mapping-capture.jpg](034637-web-web-input-mapping-capture.jpg) |
| 03:46:37 | [034637-web-web-input-mapping-junctions.jpg](034637-web-web-input-mapping-junctions.jpg) |
| 03:46:37 | [034637-web-web-input-mapping-swapped.jpg](034637-web-web-input-mapping-swapped.jpg) |
| 03:46:37 | [034637-web-web-input-mapping.jpg](034637-web-web-input-mapping.jpg) |
| 03:46:37 | [034637-web-web-join.jpg](034637-web-web-join.jpg) |
| 03:46:37 | [034637-web-web-menu.jpg](034637-web-web-menu.jpg) |
| 03:46:37 | [034637-web-web-pad-camera-after.jpg](034637-web-web-pad-camera-after.jpg) |
| 03:46:37 | [034637-web-web-pad-camera-before.jpg](034637-web-web-pad-camera-before.jpg) |
| 03:46:37 | [034637-web-web-photo-key-preview.jpg](034637-web-web-photo-key-preview.jpg) |
| 03:46:37 | [034637-web-web-photo-preview.jpg](034637-web-web-photo-preview.jpg) |
| 03:46:37 | [034637-web-web-ride.jpg](034637-web-web-ride.jpg) |
| 03:46:37 | [034637-web-web-riders.jpg](034637-web-web-riders.jpg) |
| 03:46:37 | [034637-web-web-settings.jpg](034637-web-web-settings.jpg) |
| 03:46:37 | [034637-web-web-strava-recording-downloaded.jpg](034637-web-web-strava-recording-downloaded.jpg) |
| 03:46:37 | [034637-web-web-strava-recording-saved-to-folder.jpg](034637-web-web-strava-recording-saved-to-folder.jpg) |
| 03:46:37 | [034637-web-web-strava-recording.jpg](034637-web-web-strava-recording.jpg) |
| 03:46:37 | [034637-web-web-strava-row.jpg](034637-web-web-strava-row.jpg) |
| 03:46:37 | [034637-web-web-strava-steps.jpg](034637-web-web-strava-steps.jpg) |
| 03:46:37 | [034637-web-web-touch-hints.jpg](034637-web-web-touch-hints.jpg) |
| 03:46:37 | [034637-web-web-touch-hold.jpg](034637-web-web-touch-hold.jpg) |
| 03:46:37 | [034637-web-web-unicorn-flight.jpg](034637-web-web-unicorn-flight.jpg) |
| 03:46:37 | [034637-web-web-unicorn-inspect.jpg](034637-web-web-unicorn-inspect.jpg) |
| 03:46:37 | [034637-web-web-unicorn-menu.jpg](034637-web-web-unicorn-menu.jpg) |
| 03:46:37 | [034637-web-web-weather.jpg](034637-web-web-weather.jpg) |
| 03:46:37 | [034637-web-web-workout-map.jpg](034637-web-web-workout-map.jpg) |
| 03:46:37 | [034637-web-web.jpg](034637-web-web.jpg) |
