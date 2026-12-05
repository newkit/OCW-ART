# Incidents – 2026-12-04

Root-cause notes by the coordinator (docs/ART-PROJECT.md §2.6). The collected
entries (journal, build log) are in `logs/build-log/incidents.jsonl` and in
the journal's "Incidents" section.

## 00:00 – No tokens all day: the weekly limit holds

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
