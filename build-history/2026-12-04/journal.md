# OCW build diary – day 24, 2026-12-04

0 commits (0 merges), +0 / −0 lines, 4 images, 1 videos, 0 sounds.

## Commits

| Time | Commit | |
|---|---|---|

## Builds and build servers

0 build/test runs on the build machines, 0.0 h in total, 0 failed; 1439 server samples; cargo compiled 0 crates in 0.0 h, 0.0 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| leela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 12% |
| macos | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 100% |
| marge | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |

## Incidents

10 collected (machine-offline 6, machine-online 2, unit-failed 2), 1 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | leela | leela unreachable (no route to host) |
| 00:00 | machine-offline | marge | marge unreachable (no route to host) |
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | machine-offline | Win11Builder | Win11Builder unreachable (no route to host) |
| 07:19 | machine-online | leela | leela back online |
| 09:30 | machine-offline | leela | leela unreachable (no route to host) |
| 21:45 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 21:55 | unit-failed | deb | ocw-art-gather.service failed (timeout) |
| 22:35 | machine-online | leela | leela back online |
| 23:17 | machine-offline | leela | leela unreachable (no route to host) |

### Root-cause notes


Root-cause notes by the coordinator (docs/ART-PROJECT.md §2.6). The collected
entries (journal, build log) are in `logs/build-log/incidents.jsonl` and in
the journal's "Incidents" section.

### 00:00 – No tokens all day: the weekly limit holds

- **What happened:** nothing was built on 2026-12-04. Since 03:51 on
  2026-12-03 every session stopped with "You've hit your weekly limit ·
  resets Dec 5, 9am". The day has no commits, no merges, no build runs, no
  prompts, no tokens and no pictures of the game.
- **Cause:** the account's weekly token limit.
- **Effect:** a day without a build. The frame-rate tests (spec 11.4.2
  S5 – S11) wait uncommitted in their agent's worktree. marge, Win11Builder
  and Weela were unreachable all day, leela for most of it; the dashboard
  kept sampling (1,439 samples). The art collector's 5-minute gather timer
  timed out twice (21:45, 21:55).
- **Fix:** wait for the reset on 2026-12-05 at 09:00.
- **Follow-up:** as on day 10 (2026-11-20), the diary tells the day with its
  own pictures: the ASCII crab turning its pockets out (`diary.py crab`,
  ART-PROJECT §4.1; its limit line now follows the day) over a quiet ambient
  bed. Its clip and three stills are the day folder's only pictures.

## Media

| Time | File |
|---|---|
| 12:00:00 | [120000-no-tokens-crab-pockets-0-terminal.jpg](120000-no-tokens-crab-pockets-0-terminal.jpg) |
| 12:00:00 | [120000-no-tokens-crab-pockets-1-limit.jpg](120000-no-tokens-crab-pockets-1-limit.jpg) |
| 12:00:00 | [120000-no-tokens-crab-pockets-2-pockets.jpg](120000-no-tokens-crab-pockets-2-pockets.jpg) |
| 12:00:00 | [120000-no-tokens-crab-pockets-3-moth.jpg](120000-no-tokens-crab-pockets-3-moth.jpg) |
| 12:00:00 | [120000-no-tokens-crab-pockets.mp4](120000-no-tokens-crab-pockets.mp4) |

## CO2 footprint (estimate)

**≈ 0.21 kg CO2e (0.072–0.46)** – about as much as 2.9 km in an electric car. 0.60 kWh (0.24–1.1). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 0 | 0 | 0–0 |
| Build machines and coordinator | 0.60 | 0.21 | 0.072–0.46 |
| **Total** | 0.60 | 0.21 | 0.072–0.46 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| deb | 24.0 (all day) | 0.60 | 0.21 |
