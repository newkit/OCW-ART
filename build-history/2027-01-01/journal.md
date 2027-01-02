# OCW build diary – day 52, 2027-01-01

10 commits (2 merges), +2982 / −560 lines, 0 images, 0 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 12:05 | `b1fb2519` | Share OCW project rules across coding tools and load guides by task |
| 14:43 | `36844fef` (merge) | Merge pull request #44 from newkit/codex/shared-agent-guidance |
| 14:49 | `d90c742f` | Keep Phase 4 workshop questions distinct from earlier dashboard answers |
| 14:52 | `4e5421fd` | Show each dashboard question’s own spec section next to its number |
| 19:24 | `1fb5f3af` | Spec: version numbers at landing (13.51) |
| 20:36 | `49b340fa` (merge) | Merge pull request #45 from newkit/codex/dashboard-question-ids |
| 21:45 | `049ee7ed` | Suspend the route in Wild mode and require event hosts to opt in |
| 22:36 | `0e2d7b15` | Keep Wild efforts out of course records and remove the last navigation cues |
| 23:04 | `7d3f3e6b` | Clear hidden browser directions and omit course distance in Wild event status |
| 23:55 | `4843a514` | Verify that unresolved ride links preserve an active Wild session |

## Builds and build servers

0 build/test runs on the build machines, 0.0 h in total, 0 failed; 1437 server samples; cargo compiled 0 crates in 0.0 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 10% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 98% |
| <machine> | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| leela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 19% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| marge | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 67% |
| ocw-ibg-build | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| paris | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 98% |

## CO2 footprint (estimate)

**≈ 0.21 kg CO2e (0.072–0.46)** – about as much as 0.63 hot five-minute showers. 0.60 kWh (0.24–1.1). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 0 | 0 | 0–0 |
| Build machines and coordinator | 0.60 | 0.21 | 0.072–0.46 |
| **Total** | 0.60 | 0.21 | 0.072–0.46 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| deb | 24.0 (all day) | 0.60 | 0.21 |

## Features

1 spec versions added, 1 landed by a merge; 0 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 13.51 | Keep workshop answers separate from earlier Phase 4 decisions | 19:36 `49b340fa` (merge) | – |

## Incidents

17 collected (machine-offline 10, machine-online 7), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:00 | machine-offline | ocw-ibg-build | ocw-ibg-build unreachable (no route to host) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:19 | machine-offline | macos | macos unreachable (timeout) |
| 00:23 | machine-online | macos | macos back online |
| 00:57 | machine-offline | paris | paris unreachable (no route to host) |
| 00:57 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 01:19 | machine-online | paris | paris back online |
| 01:28 | machine-online | Win11Builder | Win11Builder back online |
| 01:59 | machine-offline | marge | marge unreachable (connection refused) |
| 10:00 | machine-online | marge | marge back online |
| 10:23 | machine-online | leela | leela back online |
| 14:55 | machine-offline | leela | leela unreachable (no route to host) |
| 14:56 | machine-online | leela | leela back online |
| 14:57 | machine-offline | leela | leela unreachable (timeout) |
| 14:58 | machine-online | Weela | Weela back online |
| 17:15 | machine-offline | Weela | Weela unreachable (no route to host) |

## Media

| Time | File |
|---|---|
