# Incidents – 2026-12-03

Root-cause notes by the coordinator (docs/ART-PROJECT.md §2.6). The collected
entries (journal, build log) are in `logs/build-log/incidents.jsonl` and in
the journal's "Incidents" section.

## 03:51 – The weekly limit was reached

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

## 00:00 – Most build machines unreachable

- **What happened:** marge, Win11Builder and Weela were unreachable ("no route
  to host") nearly all day; leela came and went; only the Mac stayed online.
- **Effect:** the night's runs went to leela (13) and the Mac (2).
