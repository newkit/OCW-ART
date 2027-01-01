# OCW Build Diary – Art Project Specification

Version 3.28 – 28 December 2026

| Version | Change |
|---|---|
| 1.0 | The brief, the diary format, the media archive, the tool (`art/diary.py`), day scripts for 11 and 12 November 2026 |
| 1.1 | Every photo and video carries its ISO 8601 date and time, in the file and in the picture (§2.1) |
| 1.2 | The build process itself is documented: every build/test run on the build machines and the build servers' state (§2.2) |
| 1.3 | The user's prompts are part of the archive and the videos (§2.3) |
| 1.4 | Token usage of the build: in total, per task and per feature (§2.4) |
| 1.5 | The archive moved to `art/build-history/`; its text files (index, checksums, journals, token usage) are tracked in git, masked, while media stay out of git (§2, §2.5). An hourly collector on the dev machine, a systemd user timer: gather + journal of yesterday and today, the mask check, the contact sheets at 23:xx, a lock, a status file, a dashboard line (§5.1). Day videos: images stay on screen about 1.4× longer (3–5 s), and shots run in capture order within a chapter (§3, §4). All decided by the user 2026-11-14 |
| 1.6 | Music with more variety and a style per day (user 2026-11-14): synthwave, funk, lofi, chiptune, house (`style` and `mode` in the day script, else picked by the day number). It varies within the video: a progression, drum pattern, bass line and arpeggio per chapter; fills, build-ups and stops at chapter changes; crashes, a breakdown, a bridge and a key lift in long videos; a developing lead (motif, variations, call and response); and swells. Deterministic, loudness-normalised, tested (`art/music.py`, §3.2, §4) |
| 1.7 | Incident log (user 2026-11-15, §2.6): the hourly collector gathers OOM kills, failed and restarted units (journalctl), machines offline / online, full disks, janitor deletions and failed runs into `test-output/build-log/DAY/incidents.jsonl` (masked). The coordinator writes root-cause notes to `DAY/incidents.md` (tracked, masked). The journal merges both under "Incidents", and a day script can show an incident as a card (`incident = "HH:MM"`, §4). First entry: the 2026-11-15 00:39 OOM on deb |
| 1.8 | Features and agent jobs (user 2026-11-15, §2.7): the journal lists the day's spec rows with the merge that landed each, its marge check (suites, passed, failed), deploys (`deploys.jsonl` from `deploy-test.sh`) and releases. Agent jobs come from the coordinator's `agents.jsonl` (`diary.py agent-event`, `agent-backfill`). The day video closes with a "Today's features" roll (`features_roll`, §4). `remote.sh` logs each run's commit |
| 1.9 | **Own repository** (user 2026-11-15: "Use this repository for everything ART related", "also move the build-history to the new art project location"): the art project moved out of OCW into [newkit/OCW-ART](https://github.com/newkit/OCW-ART), with the history of OCW's `art/`. The former `art/` is its root; `scripts/art-collect.sh` is `collect.sh`; the `make art-*` targets are `make gather`, `render`, … in OCW-ART. The tool reads OCW from outside (`OCW_REPO`, else `ocw_repo` in `ocw-art.toml`, else `../OCW`): git log, `SPECIFICATION.md`, `test-output/`, `config/machines.toml` (§5). The archive is OCW-ART's `build-history/` (§2, §5.2: how it moves). New videos and day zips go to the release `build-history` of OCW-ART, where days 1–4 were copied; OCW's release keeps the README images. Logo and Fira Mono are copied into `assets/`. The status file stays in OCW's `test-output/build-log/DAY/art.json`, so the build dashboard is unchanged. The regional reference boards (`reference/`) serve OCW's world look and stay in OCW, now `docs/reference/` |
| 2.0 | **Restructure, gallery, Git LFS** (user 2026-11-15: "looks a bit unstructured. Re-structure and cleanup"; "I miss seeing the actual photos and videos"; "add the fotos and videos into the free git LFS"; git-lfs "to the build dependencies where it fits"). Layout (§5): the code is the package `ocwart/` (the former 2,400-line `diary.py` split into `core`, `mask`, `archive`, `prompts`, `incidents`, `agents`, `journal`, `subtitles`, `sfx`, `render`, `publish`, `collect`, `cli`, plus `music`, `features` and the new `gallery`, `lfs`); `diary.py` stays the command; `collect.sh` is `bin/collect.sh` (the timer was reinstalled); tests in `tests/`, this document in `docs/`, the gallery's templates in `site/`. The check for the archive at its old place in OCW is gone (the move is done). **Gallery** (§6): a static site of every picture and video poster, day by day, on GitHub Pages of OCW-ART, built on the dev machine and deployed by a workflow from small gallery zips on the release, under a size budget (900 MB; the oldest days get smaller web copies first, then thumbnails only); `make publish` refreshes it. **Git LFS** (§2.8): the day folders' pictures and videos, one commit per day, within a 9 GiB budget of the free plan's 10 GiB, policy `all` or `pictures`; day zips, diary videos and `.work/` stay out. `make deps` installs ffmpeg and git-lfs; `check-masked` also checks the media file names. **README** (§5.3, user: "a nice overview (visually) over the project, the evolution and the build days"): generated by `diary.py readme` from a template, the evolution strip and the journals; `make publish` refreshes it |
| 2.1 | `timelapse_skip` in the day script (§4): pictures left out of the time-lapse and the end card's mosaic – first used on day 5 for three early sign-in screenshots that showed a real cyclist's name as the test account |
| 2.2 | **Withheld media** (§2.5, user 2026-11-16): `build-history/withheld.txt` keeps listed pictures out of gather, journal, day zip, gallery and Git LFS; day 5's three sign-in screenshots with a real cyclist's name are withheld and removed from the published gallery. **Decision titles** (§2.7): decision rows show what was decided, not "Decision by the user" |
| 2.3 | **Compile time on the end card** (§2.2, user 2026-11-16: "record also compile time"): COMPILE MINUTES – cargo's time of the day's build runs – next to BUILD RUNS and BUILD HOURS; the journal already lists it per machine |
| 2.4 | **Day 6 fixes** (2026-11-17): the transcripts also come from the project folder of the directory holding the OCW checkout (on deb since the move: `~/src`, where the coordinator runs; day 6 had 22 of its 63 prompts without it, §2.3); private words in the git-ignored `ocw-art.toml` (`mask_users`: the coordinator's former user, `mask_names`: a real person's name in a prompt) are masked too, and the day-5 journal's former user was masked (§2.5); `timelapse_skip` takes shell patterns and a plain card its own `text` (§4); the collector's unit sets `TMPDIR=%h/tmp` (§5.1) |
| 2.5 | **`darkchip`, a cooler 8-bit style** (user 2026-11-17 on day 6: "less squeeky and less happy. make something cooler with different drums styles"): dorian or phrygian, a rounded low-passed pulse lead in the middle register, slow triangle arpeggios, a solid square/triangle bass with a sine sub, a darker soft kit with a rim click, and a drum style per chapter in turn (half-time, four-on-the-floor with an open hat, 2-step, half-time break; kick and rim in the breakdown) with tom fills into the chapters (§3.2). A still can push in on a detail (`focus = [x, y, zoom]`, §4) |
| 2.6 | **`melodic-deep-house`** (user 2026-11-18 for day 7: "use music style: melodic deep house"): minor with 7th and 9th chords (e.g. F minor), 120–124 bpm, a four-on-the-floor kit with soft off-beat open hats, the clap (or a rim) on 2 and 4 and shaker ghosts, a warm sine-sub bass with a little low-passed saw, lush detuned pads whose filter opens over every 4-bar phrase, a mellow plucked arpeggio and an FM lead, both with a dotted-8th delay; build-ups into the chapters, a kick-less breakdown, no key lift (§3.2). Withheld on day 7 (§2.5): a whole-desktop capture of Weela and the build dashboard's battery screenshots, which show a user name |
| 2.7 | **CO2 footprint of the tokens (planned, not built)** (user 2026-11-18: "estimate also the co2 footprint for the token usage and log that and show it in the video"; §2.4.1): an estimate with a range from the token counts of §2.4 × energy per token kind (output, input, cache writes, cache reads) × data-centre overhead × grid carbon intensity, cited factors in `co2.toml`; logged in `tokens.json` and the journal, shown on the end card with a plain comparison; open Q1 (which figures), Q2 (also the build machines?), Q3 (which comparison) |
| 2.8 | **`liquid-dnb`** (day 8, 2026-11-19; the end-of-day video's style is picked to differ from the days before: day 6 darkchip, day 7 melodic deep house): liquid drum & bass, dorian with 7th and 9th chords (e.g. G dorian), 170–174 bpm, the two-step breakbeat (kick on 1 and the "and" of 3, the snare on 2 and 4) with ghost snares and shuffled 16th hats, a drum style per chapter in turn (two-step, rolling, ride, half-time; hats and rim in the breakdown), a reese bass (two detuned low-passed saws) over a sine sub in long rolling notes, FM-Rhodes chords, an airy detuned pad whose filter opens over each phrase, a sparse FM lead with a dotted-8th delay (§3.2). Withheld on day 8 (§2.5): the build dashboard's two battery screenshots of 00:00, which show the coordinator's user name |
| 2.9 | **`electro`** (day 9, 2026-11-19, the busiest day yet; a style unlike days 6–8): 808 electro-funk, phrygian (e.g. E phrygian, the bII chord), 124–128 bpm, the broken 808 beat (kick on 1, the "a" of 2 and the "and" of 3, never four on the floor; the clap on 2 and 4; 16th hats, a rim like a cowbell), a drum style per chapter in turn, a booming 808 bass (a sine dropping into its pitch, a little drive) in syncopated 16ths, a sequenced saw arpeggio, a pulse lead with a delay (§3.2). Nothing withheld on day 9 (1,380 pictures checked). **A day without tokens** (day 10, 2026-11-20: the weekly token limit was reached the evening before; no commits, no prompts, no pictures; §4.1): `diary.py crab DAY` draws the diary's own pictures – an ASCII crab in the terminal's orange turning its trouser pockets inside out, a moth and dust flying out, the token counter running down to 0 – as a clip and stills in the day folder; **`ambient`**, a quiet bed without drums (lydian 7th/9th chords, a sine drone, a music-box arpeggio and lead, a slow pad); the day script can drop the time-lapse (`timelapse = false`) and set the end card's numbers (`stats`); a day with a day script but no commits keeps its day number (§4) |
| 3.0 | **`trance`** (day 11, 2026-11-21, the day the tokens came back; a style unlike days 6–10): uplifting trance, aeolian (e.g. A minor, i–VI–III–VII), 136–140 bpm, four on the floor with the open hat on every off-beat and the clap on 2 and 4, a drum style per chapter in turn (trance, driving 16ths, rim and shaker, half-time lift), a rolling bass – three saw 16ths after every kick, never on the beat –, a gated detuned supersaw pad whose filter opens over each phrase, a plucked 16th arpeggio with an echo and a saw lead with vibrato (§3.2). Day 11 withholds one picture: Host a ride's join link showing the build machine's private network address (§2.5) |
| 3.1 | **`dub`** (day 12, 2026-11-22, the day of smooth junctions and smooth riders; a style unlike days 6–11): roots dub, dorian (e.g. D dorian, i–IV), 72–76 bpm with swung 16ths, the one-drop beat (kick and rim together on the third beat, nothing on the one), a drum style per chapter in turn (one drop, rockers, steppers, a half-drop with the open hat), a round melodic sub bass that leaves the downbeat to the drop, the skank – short plucked chord chops on 2 and 4 – with a dotted-8th echo (chord stabs can now have an echo), a sustained organ, a reedy melodica-like pulse lead with a long delay, dub stops at chapter changes; rim and hats alone in the breakdown (§3.2) |
| 3.2 | **`garage`** (day 13, 2026-11-23, the day the riders left the road; a style unlike days 6–12): UK garage, 2-step, minor with 7th and 9th chords (e.g. C minor), 130–134 bpm with heavily swung 16ths, the 2-step beat (the kick on the one and skipping past the third beat, the snare on 2 and 4, shuffled hats with ghosts), a drum style per chapter in turn (2-step, 2-step with a rim, speed garage – four on the floor with the open hat off the beat –, half-time), a bouncing sub bass that skips with the kick and leaves gaps, chopped Rhodes-like chord stabs, a plucked lead with an echo like a cut-up vocal; hats and rim in the breakdown (§3.2). Feature titles of "Built: …" / "Fixed: …" rows keep an acronym's case ("Built: OCW Studio edits model files", not "oCW") |
| 3.3 | **`acid`** (day 14, 2026-11-24, the day of smooth road sides and the first WebXR build for a headset; a style unlike days 6–13): acid house / acid techno, minor with 7th chords (e.g. F minor), 126–130 bpm, a squelching 303-like bass – a saw through a resonant low-pass whose cutoff snaps open on every note and closes again – in 16ths with octave jumps, a 909-like kit with a drum style per chapter in turn (four on the floor with the open hat off the beat, a jacking variant with a 16th ride and an extra kick, a broken break, a half-time stomp), dry minor stabs off the beat, a hollow square lead with an echo; open hats and hats in the breakdown (§3.2). **Decision rows that start with the decision** (OCW's rule since 2026-11-16: "**The browser app is built with WebAssembly SIMD …** (decision by the user, 2026-11-24; Phase 10 Q10 (a); …)") get "Decided: Phase 10 Q10 – the browser app is built with …" too (§2.7); the question is the one named after the parenthesis' first ";", none when it names only sections. A name with inner capitals keeps its case ("WebXR", not "webXR") |
| 3.4 | **Gathered every 5 minutes** (user 2026-11-28: "make sure we collect such images earlier on automatically too"): a second systemd user timer, `ocw-art-gather.timer`, runs `diary.py gather` for today every 5 minutes – only the copy into `build-history/DAY/`, no sheets, gallery or LFS –, so the pictures of an agent whose worktree is removed minutes after it finished are kept; it skips a round while the hourly collector holds the lock; `make install-timer` installs both timers (§5.1) |
| 3.5 | **The gallery plans with its real page size** (2026-11-29; the publish of day 17 stopped with "901 MB is over the budget of 900 MB": the planner kept 200 KB for the HTML, the 18 days' pages take 9.7 MB): when the built site is over the budget, the tiers are planned again with the pages' real size, so one more old day steps down (reduced, then thumbnails only) within the same 900 MB budget (§6.3) |
| 3.6 | **A day zip over 2 GB is split** (2026-11-29: day 18's zip, 2.17 GB, was refused by GitHub – "size must be less than 2147483648" – and `gh release upload --clobber` had already removed some of the old videos, uploaded again at once): `publish` puts a day whose zip reaches 2 GB into `ocw-build-history-DAY.zip` without its videos and `ocw-build-history-DAY-videos.zip` with them; `SHA256SUMS` lists both, the README links "⇩ Videos zip" next to the day zip, the gallery's lightbox points a video's full size to the videos zip, `fetch` downloads and unpacks both |
| 3.7 | **Other companies' brands are masked** (user 2026-11-29: "mask the name <brand> (as \"<brand>\")"; a prompt of day 18 named a kit maker the user had asked to leave out, and it showed in the day video's prompt bubble and the journal): `mask_brands` in the git-ignored `ocw-art.toml` → `<brand>`, in any case, as a word of its own; day 18's journal, video and zips were made again with it (§2.5) |
| 3.9 | **The artwork and files moved to OCW's deploy server; the art project has its own site** (user 2026-11-30: "move all artwork and files to ocw-files. make sure nothing gets lost. update the readme and everything else. leave the ocw-art readme file linking the new file locations. create a standalone site for the artproject served on ocw-art.newk.it"; OCW spec 11.6 Q4, before "(c) for now, later move everything"; §6.4): every file is on <https://ocw-files.newk.it/art/> – `days/` (the day zips, `index.md`), `videos/` (the day videos, the diary), `gallery/` (the gallery zips), `media/DAY/` (every published picture, video and sound), each folder with its `SHA256SUMS` and a plain index – and the site, the former gallery with a home page (what the diary is, the diary video, the days) and a page per day (its video, its pictures and clips playing from the files server, its journal, its zips), on <https://ocw-art.newk.it/>; no cookies, no tracking, nothing from other sites (a Content-Security-Policy says so). Moved on 2026-11-30: the release's 63 assets (13.1 GB) and the 17,179 published media (10.5 GB: the 12,775 Git LFS files and the media of days 18 and 19 that the LFS budget had left local), each checked by SHA-256 on the server against the release's `SHA256SUMS` and sizes and the LFS oids; `build-history/MANIFEST.tsv` (tracked) lists every file with its size, SHA-256, source and URL. `publish_target = "server"` (default; `files_base_url`, `site_base_url`, `deploy_machine`): `make publish` sends the files and the site through OCW's `scripts/deploy-server.sh art-sync`, the collector no longer commits to Git LFS, the README links the new places. Only days that passed the end-of-day check go out; withheld files stay on the dev machine. Nothing on GitHub is deleted (the release, LFS and Pages stay until the user decides) |
| 3.8 | **A deploy server's public domains stay, its address is masked** (2026-11-30, day 19: the public game server moved to the self-hosted deploy server, whose host in `config/machines.toml` is its game domain ocw.newk.it, so the mask had turned every "ocw.newk.it" into "ocw" – the user: the domains ocw.newk.it, ocw-art.newk.it and ocw-files.newk.it may appear, its IP address never): a host that is one of the machine's `game_domain` / `art_domain` / `files_domain` is no mask word, the machine's `public_host` is masked as `<ip>` (§2.5) |
| 3.10 | **Every command answers `--help` and does nothing else; `publish` needs DAY or `--all`** (2026-11-30: `diary.py publish --help` was taken as a publish of every day and deleted and rebuilt day zips before it was stopped): each `diary.py` command parses its arguments before it reads or writes anything; `-h`/`--help` prints its usage and exits 0, an unknown option, a stray argument or a malformed DAY exits 2 (never taken as a day or ignored); `publish` without DAY refuses unless `--all` (every day with commits) or `--videos` is given, `make publish` passes `ALL=1` as `--all`; `bin/collect.sh --help` prints the usage before it takes the lock (§5) |
| 3.11 | **The LFS budget warning only while the media go to Git LFS** (2026-12-01: since 3.9 the collector no longer commits to Git LFS, yet every `diary.py collect` – and the `art.json` status on OCW's build dashboard – still warned "LFS budget (nearly) reached … lfs_policy = \"pictures\" … or more LFS storage"): the collector warns only with `publish_target = "github"`; with `"server"` it says nothing (`art.json`'s `lfs` gains `in_use: false`). `diary.py lfs-budget` still reports the budget, and with `"server"` says a reached budget needs nothing done instead of the advice. `lfs_policy` and `lfs_budget_gib` are unchanged (§2.8, §6.4) |
| 3.12 | **The titles in the brand font Gobold Uplow, Oswald Bold as the open fallback** (OCW spec 3.2.7; the user, 2026-12-01: "use it everywhere possible … newk.it uses gobold uplow"): the videos' *Title*, *ChTitle* and *Outro* and the site's headings use Gobold Uplow where this machine has it (`brand_fonts`, default the OCW checkout's private `config/fonts/brand/`; `ocwart/fonts.py`), else Oswald Bold (`assets/fonts/`, SIL OFL 1.1). The font is licensed, not open: never in this repository or on GitHub – libass reads it through a link in `build-history/.work/fonts/`, the site gets its web files only for the deploy server; `tests/test_fonts.py` fails if a Gobold file is ever tracked (§3.1) |
| 3.13 | **The crab's limit line follows the day** (days 23 and 24, 2026-12-03/04: the weekly limit was reached again at 03:51 on 2026-12-03, "resets Dec 5, 9am", and 2026-12-04 passed without a token; §4.1): `diary.py crab DAY` now writes the reset of the day after DAY at 9:00 (`crab.limit_texts`) instead of the fixed "Nov 21" of day 10; day 24 is the second day without tokens, told by the crab over `ambient`; day 23 a short night of frame-rate tests in `darkchip`, with coordinator notes on both days (`incidents.md`) |
| 3.14 | **Garbled browser pictures withheld** (day 25, 2026-12-05; OCW spec 11.4.4: leela's two GPUs made the test browser's 3D view a mosaic of static): the 151 pictures of 11 runs (2026-11-19 – 12-03) on the coordinator's list and five more found by OCW's `scripts/shot_check.py` (three browser videos by their first frame, two leela graph pictures of 2026-12-05) are in `withheld.txt` and `.withheld/`; the day videos whose time-lapse held some (days 16, 19, 20, 23) were rendered again and the affected days' zips (2026-11-19, 11-26, 11-28, 11-29, 11-30, 12-03) published again. Day 25 in `trance` |
| 3.15 | **The growing diary video is paused; only day videos are made** (user 2026-12-06: "art project: pause updating the entire video for now, only day videos."): the end-of-day run renders and publishes the day video only, `make diary` / `diary.py diary` is not run; the published `ocw-build-diary.mp4` stays as it was until the user resumes it |
| 3.16 | **Material from private sources is never collected or shown** (2026-12-06, reworded 2026-12-07): nothing of a private source is read into the journal, the archive, the videos or the site – no titles, file names, code, logs, media and no counts; a private checkout's `test-output/` is never an archive source (`archive.sources`). Which sources are private is set only in the git-ignored `ocw-art.toml` (`private_repo`, `mask_private_repos`; `ocwart/private.py`). The deploy kit `make publish` / `diary.py sync` call is configured there too (`files.ocw_kit`) |
| 3.17 | **The CO2 footprint of the build, built** (§2.4.1; Q2 decided by the user, 2026-12-07: "token usage and local compile and build time should be taken into consideration"): two parts, separately and as a total, each low / central / high – the model work (tokens of each kind × Wh per million tokens × model factor × PUE × the data centres' grid) and the build machines' busy hours from the run log × their power plus the coordinator all day × the German grid; factors with their sources in `co2.toml` (version `2026-12-07.1`), `diary.py co2 DAY…` recomputes; in `tokens.json`, `journal.json`, the journal's *CO2 footprint (estimate)*, the README's day and total lines and the end card (KG CO2e after MILLION TOKENS, a line with the range and the day's comparison). Day 2026-12-06: ≈ 26 kg CO2e (3.9–163), model 25, machines 1.8. **Q3 decided** (the user, 2026-12-07: "do a different comparison for every day. also include funny ones."): 15 cited comparisons in `co2.toml`, sensible and funny, one per day in rotation (no repeat until the list is used up, stable per day), "– about as much as …" in the journal and on the end card. Days before recomputed in the tracked text only. Q1 (which figures) elaborated, still open |
| 3.18 | **From day 27 on a private source is not mentioned at all** (user 2026-12-07: "keep the day video as it is" and "do not mention it at all"): from 2026-12-07 (`private.REPO_FROM`) a journal line, quoted prompt, OCW commit, token task, day-script line, subtitle, card, caption, README or gallery line or a line of the day zip's text that mentions a private source is **left out entirely**, not reworded (`mask.mask` / `write_tracked` drop the line; in a JSON file the list item, key or string; the journal leaves out the commit and the prompt). A mention is a configured name as owner/name (also in a URL or with `.git`), `name.git`, its checkout paths (`~/src/…`, `/home/…/src/…`, `/Users/…/src/…`, `../…`, `X:\src\…`, the configured checkout) or the name next to "repo" / "repository"; the same word alone – e.g. a public program's crate, binary or service name in OCW's commits and commands – stays. `make check` (`check-masked`, also run by the hourly collector) reports "a private source" for such a line in the tracked files of days from 2026-12-07 on, in the top-level tracked files, the README and the day scripts from 2026-12-07 on (`FIX=1` leaves them out). Day 26 (2026-12-06) and earlier keep their published text and are not rendered, published or rewritten again |
| 3.19 | **CO2 figures: the proposal (a), as built** (§2.4.1 Q1, decided by the user 2026-12-07: "CO2 Q1: a"): the factors of `co2.toml` version `2026-12-07.1` stay – Couch's 100 k-context Wh per million tokens with PUE 1.15 and the US grid as central, the 10 k-context case and cache reads at 1 % of input as low, twice the central and cache reads at 25 % as high; journals, README and end cards show the central value with the range. No change to the code or the figures |
| 3.20 | **More forms of a private source are left out from day 27 on** (3.18, extended 2026-12-08 after day 27's journal still showed some): mentions without the name – "the private repo" (also typed "privare repo"), "private hosting repository", "mask private repo name", "art-mask-private" – and the name as a build-machine checkout (`NAME-BRANCH/…`, the janitor's rows) or at the start of a title (an agent job, a task: "NAME workshop redirect"); commands ("NAME --listen", "-p NAME"), "NAME:" and the config keys stay (`private.GENERIC_RES`, `name_res`). The incidents leave out such a janitor deletion, also from every total made of them (`incidents.janitor_bytes`): day 27's janitor total is 1,078 GB (without: 1,089 GB). Day 27's journal was written again; day 26 stays as published |
| 3.21 | **Alternative day videos: variants, concept modules and shared blocks** (§4.2; for the three concepts of day 27, 2026-12-07): `days/DAY-NAME.toml` renders with `diary.py render DAY-NAME` into `diary/variants/` (never the regular video, the diary, publishing, the README or the gallery; no archive lock, reads the written journal); `concept = "NAME"` loads `ocwart/concepts/NAME.py` with the hooks `setup`, `SHOTS`, `overlay`, `music`, `render` (`render.Ctx`, `render.assemble`); colour emoji as pictures (`ocwart/emoji.py`: Noto Emoji SVGs pinned by commit and SHA-256 in `assets/emoji/`, Apache-2.0, rasterised by ffmpeg's librsvg; `Overlay` with fade and pop; `diary.py emoji fetch`); the shot forms `flicker` (pictures alternating on the beat), `chat` (lines one by one in the prompt bubble style) and `emoji`, chapter `section`, script `xfade` / `transitions`. The regular render is unchanged (same filter graph and text layer) |
| 3.22 | **Never render on the coordinator; heavy jobs run capped** (user 2026-12-10, after deb ran out of memory at 00:25: a local `make render` beside the session's agents took the session's scope to 14.6 GB + 3.2 GB swap and the OOM killer ended the whole session): `diary.py render` (also variants) on deb picks the least busy enabled Linux build machine with OCW's `scripts/pick-machine.sh` (marge or leela; the other if it is not reachable) and renders there as `--on` does; no usable machine: it refuses. Only `--local` renders on deb, under the cap. The coordinator is the host `deb` or `OCW_ART_COORDINATOR=1`; `OCW_ART_RENDER_ONLY=1` (a render machine) renders locally. Heavy local commands (collect, gather, sheet, publish, stage / sync, gallery, LFS, diary, all, `render --local`) re-execute under `systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=1G` with oom_score_adj 500 (`ocwart/guard.py`; `OCW_ART_NO_CAP=1` turns it off), so an overrun ends that job only; the collector's and gather's user units carry the same limits (`systemd/`, reinstall with `make install-timer`). §4.3 |
| 3.23 | **The collector and the gather stay small** (after the collector passed its 6 GB limit and the gather its 10 minutes on 2026-12-25): the day's server samples (over 1 GB a day) and the session transcripts are read line by line, transcripts last written before the day are left out, pictures are stamped without loading them. The gather walks the checkouts once for all days, not once per day, and keeps each file's checksum with its size and times in `build-history/.work/seen.sqlite`, so an archived file is not opened again; a grown server log gets only its new end. Without DAY `gather` also takes yesterday and today when they have no commit yet. §5.1 |
| 3.24 | **New sound, flow and look of the day videos** (user 2026-12-24: "update the sound effects for the day videos. I can't hear the ding and the chime anymore. Make better sounds, make a cool flow and style. Change it up a little bit, do some rework for the design."): **sound** (§3.2 *Effects*, `ocwart/sfx.py`) – the bicycle bell and the ding are gone everywhere, with the whoosh, the pop and the tick; in their place a family of designed sounds per job (opening, chapter title, a swell into a section, note, a number landing, the end card's closing chord), made from the day's band: its voices, the chord of the bar they fall in, on the 16th grid, several variants per job ordered by the day's seed and never the same form twice in a video, low-passed (nothing rings above about 700 Hz), at most −12 dBFS and turned down with the music where it is quiet; chapter changes are marked by the music itself (its fill, build-up or stop, and the crash); **flow** (§3.3, `ocwart/flow.py`) – every segment starts on a bar line of the day's music and lasts whole bars, every cut inside a chapter falls on a beat, a chapter's stills are paced as a short run and a longer look, the time-lapse shows one picture per beat (never more than three a second; before: every picture for two frames), three kinds of transitions chosen by rule (a cut where the music stops, a push between chapters, a short fade where the section changes), before / after shots show both pictures whole with a wipe and labels; **look** (§3.1, `ocwart/look.py`) – the title, chapter cards, captions, notes, the time-lapse's clock and the end card are text on panels in one style, with the logo on the title and the end card, no text under 34 px, every text on screen long enough to read, nothing changing more than three times a second; panels are only as wide as their text and are placed by the picture (off the subject the script names – `subject`, `hero_subject`, `focus` – and off the busiest part of the stills; `panel` fixes a chapter's), a screenshot of a menu or page (`page = true`) is shown whole beside the texts, the chapter's number is shown only when there is more than one, and the end card takes 8 to 10 s (its numbers land a column per beat from the first beat); a day has one of three layouts and three colour moods, in turn or by the day script (`layout`, `mood`). Day scripts of old days render in the new style; `seconds`, `title_seconds` and `end_seconds` are now targets that are moved onto the beat grid, `split` is a wipe instead of two halves, `transitions` names replace only the kind, not the timing (§4). The music's intro brings the arpeggio and the bass in under the title, and its outro keeps a sparse kick and the bass for four bars, then pad, a softer bass and the arpeggio (before: both almost silent, 20 dB under the rest; the loudness range of a video fell from about 20 LU to 14 LU). Tests: `tests/test_sfx.py`, `test_flow.py` (every day script of `days/` laid out on its grid), `test_look.py`; `tools/sound_proof.py` writes an old / new comparison of the sounds |
| 3.25 | **Prompts left out of the video are left out everywhere** (2026-12-27, before days 43 – 46 are published): `skip_prompts` (§4) also applies to the journal, `prompts.*` and `tokens.json`, which only count them; `tokens.json` quotes no prompt the day's journal does not show. From day 43 on the disks' state and the clean-up on the build machines are not in the journal or the day zip, the build accounts' folders are shown as `~`, servers named in `mask_servers` as `<server>`. The day zip leaves out withheld files (`withheld.txt`, also texts and logs) and files with a private name; the site shows no withheld picture either. New in the day script: `sfx_under` (effects closer to the music) and a chapter's `top` (labels, notes and prompt below a HUD's text) |
| 3.26 | **What the privacy check of days 43 – 46 found** (2026-12-27): the clean-up logs of the merge queue are not in the day zip; a private source's checkout named at the end of a line is left out too; from day 43 on a machine's free memory or disk space is shown as `<n>`; the page-log panels and page logs of the browser tests are withheld |
| 3.27 | **A checked day is frozen, and is built before it is sent** (2026-12-27): `diary.py freeze DAY --list FILE` (also `--published`, `--off`) fixes which files of the day go out; what the collector archives later for that day stays local, in the zip, the gallery, the plan and the journal's count (`build-history/.selection/`, local). `publish --no-sync` and `gallery publish --no-sync` build and stage everything without sending, so that the finished files can be searched; `diary.py sync` sends exactly those. The mask: a deploy server's public domains are never a mask word, the address in an ssh message is shown as `<server>`, Windows' `MACHINE\user` becomes `user`, macOS' `/var/folders/…` becomes `<tmp>`. The README shows a day once it is published |
| 3.28 | **All agents' tokens are counted** (2026-12-28, after the user asked why the video of day 47 shows 120 million tokens): since 21 December agents also run inside workflows, and their logs lie deeper in the session's folder, where the count did not look. It now takes every agent's log below that folder, at any depth, and the collector's run fails when it finds a log it does not know (§2.4). The tokens and the CO2 estimate of 21 to 27 December are corrected in `tokens.json`, the journals, the site and the README (27 December: 120 → 834 million tokens, ≈ 6.7 → 54 kg CO2e); all other content of these days is as it was, and their videos and day zips keep the old numbers, which the journals say of the videos. New: `diary.py recount DAY`; a day counted again never gets lower numbers because old logs are gone |

## 1. The brief

The art project documents the **entire build process of Open Cycling World**:
every step, with images, videos, text and audio. Every commit, merge and test
is part of the story. From this material a video is made for **every build day**,
and the days are joined into a growing **diary**: each new day is added after the
day before, so the diary video tells the whole story from the first commit to today.
Each day's video is also kept on its own.

Tone and style:

- **Cool and stylish**: a clear visual identity (the app's colours and fonts),
  confident typography, motion that serves the story.
- **Funny**: dry, affectionate humour about the build, the bugs, the riders and the
  agents who never sleep. It never mocks real people, and it doesn't invent facts:
  every joke is about something that really happened that day (commits, tests,
  pictures).
- **Appealing to the viewer**: short (about 1.5–3 minutes per day), fast
  but readable, music and sound, a story arc per day.
- **Time-lapse elements**: the whole day is compressed into a time-lapse
  (every picture in order, the clock running, the commits scrolling by),
  and video shots can be sped up (with a "TIME-LAPSE ×N" badge).

The source text of this brief (the user's own words, 12 November 2026):

> I want to create an Art Project on the entire Build Process of this OCW App.
> Therefore it is super important to document every step we do with images,
> videos, text and audio. Every merge, commit and test is interesting as well.
> […] create a video which documents the evolution of the world, the riders,
> the images, the landscapes and such. […] for every build day, adding each new
> day to the previous video from the day before, so that it becomes like a diary.
> Also keep the per day video separately as well. Use a cool and stylish way of
> story telling and make it funny too. Make it appealing to the viewer. Use some
> time lapse elements.

## 2. What is documented (the archive)

**Everything** made while building OCW is kept; nothing is curated away. The
selection happens only in the video.

| Kind | Source | Kept as |
|---|---|---|
| Screenshots (single pictures; comparisons only as `-compare-` images) | test runs (`test-output/`, agent worktrees), scene harness | `YYYY-MM-DD/HHMMSS-label.png` |
| Videos | `--capture` recordings, scenes, multiplayer kiosk/camera | `YYYY-MM-DD/HHMMSS-label.mp4` |
| Audio | game-audio demos (`.wav`) | `YYYY-MM-DD/HHMMSS-label.wav` |
| Text | test verdicts and summaries (`.txt`) | `YYYY-MM-DD/HHMMSS-label.txt` |
| Logs | app/server/bot logs, run args, route files | `YYYY-MM-DD/logs/…` |
| Commits, merges, spec versions, tests | git history | `YYYY-MM-DD/journal.md` + `journal.json` |

- **Pictures stand alone (decided by the user 2026-11-14, spec §11.4 v3.25):** every
  screenshot and frame is kept (and sent to the user) as its own file, exactly as
  rendered with its timestamp – no grids or contact sheets made of several shots.
  A joined image is made only to show a comparison (before / after, two settings,
  two dates or places side by side); it is kept as well, next to the single pictures,
  labelled `…-compare-….jpg`.
- **Where:** `build-history/YYYY-MM-DD/` of the OCW-ART checkout on the dev
  machine (until 2026-11-15: `art/build-history/` of the OCW checkout, until
  2026-11-14 `artwork/build-history/`). Its text files are tracked, masked
  (§2.5). Since v2.0 the day folders' pictures and videos go into **Git LFS**
  of OCW-ART, one commit per day, within a budget (§2.8). They never go into
  plain git, and never into OCW (OCW spec §11.3; OCW's history was
  rewritten on 2026-11-12 to remove them).
- **Seen:** on the art project's site, <https://ocw-art.newk.it/> (§6, §6.4; until
  2026-11-30 the gallery on GitHub Pages): every picture and video, day by
  day, with the day videos and the journals.
- **Published:** one zip per day, `ocw-build-history-YYYY-MM-DD.zip`, since
  2026-11-30 on the deploy server, <https://ocw-files.newk.it/art/days/>, next to the
  videos and every picture and video (§6.4); before on the GitHub release
  [`build-history`](https://github.com/newkit/OCW-ART/releases/tag/build-history) of OCW-ART,
  which keeps its copies. `diary.py fetch` (`make fetch DAY=…`) restores a day on
  another machine: from the files server, else OCW-ART's release, then OCW's
  [`build-history`](https://github.com/newkit/OCW/releases/tag/build-history),
  which still has days 1–4 (and OCW's README images, which stay there).
  The zip's text files (logs, build log, journal, prompts) are masked like the
  prompts (§2.3: build machines' hosts and users, the home directory, e-mail
  addresses, private IP addresses); the local archive keeps the originals.
- **Time** of a file: the `HHMMSS-` prefix (local time of the run), else the time
  in its folder name, else its modification time. Commits use local time as well.
- Identical files (same SHA-256) are kept once.

### 2.1 Date and time on every photo and video

Every photo and video carries its **ISO 8601 date and time** (local time with
UTC offset, e.g. `2026-11-12T22:14:05+01:00`) twice:

- **In the picture:** the app draws it in the in-game HUD's **top-right corner**
  on every screenshot and every video frame, also when the HUD is otherwise
  off (spec §3.2). In frame-exact `--capture` videos it is the capture start
  plus the video time.
- **In the file:** PNG `tEXt` chunk `Creation Time` (plus `Software`); MP4
  `creation_time` (UTC, the start of the recording). The diary videos carry
  their render time.
- **Older material** (made before this rule): `diary.py stamp` (run by
  `gather`) writes the capture time from the file name into the archive copy's
  metadata; the picture itself is left as it was taken.

### 2.2 The build process: runs, build times, errors, build servers

The build infrastructure is part of the story, so it is recorded continuously,
in `test-output/build-log/YYYY-MM-DD/` of the OCW main checkout (git-ignored;
gathered into the day folder's `logs/build-log/`):

| File | Written by | Content |
|---|---|---|
| `runs.jsonl` | `scripts/remote.sh run` (every build / test run on a build machine, by people and agents) | one JSON line per run: start (ISO 8601), seconds (including any wait for a build slot), machine, OS, checkout, branch, command, exit code, log file |
| `HHMMSS-MACHINE-PID.log` | `scripts/remote.sh run` | the run's full output (stdout + stderr): build times, warnings, test results, **errors** |
| `servers.jsonl` | the build dashboard (`make dashboard-install`; every 60 s) | the build servers' state: online / offline, CPU, memory, disk, running and queued tasks, build slots |

- **Privacy:** host names, addresses, user names and key paths are replaced by
  the machine's name before anything is written (the dashboard masks too).
- **Journal:** `diary.py journal` adds "Builds and build servers" to the day's
  `journal.md`: runs, build hours, failures with their commands and logs, the
  longest runs, each server's online share and the **compile time** (cargo's
  time and the crates compiled, per machine and in total). The day video's end
  card shows BUILD RUNS, BUILD HOURS and COMPILE MINUTES (user 2026-11-16:
  "record also compile time").
- `OCW_BUILD_LOG=0` turns the run log off for a single command.

### 2.3 The prompts

The user's prompts to Claude Code (the conversation that builds OCW) are part
of the story.

- **Source:** the Claude Code session transcripts of the project
  (`~/.claude/projects/*OCW*/*.jsonl`, and the project of the directory that
  holds the OCW checkout, on deb `-home-claude-src` since the move;
  `OCW_TRANSCRIPTS` overrides the root): the
  user's own messages, including those sent while Claude was working; not the
  agents' messages, tool output or notifications; slash commands as `/name args`.
- **Kept as:** `DAY/prompts.jsonl` (time, ISO 8601, text) and `DAY/prompts.md`;
  the journal lists them. `diary.py prompts DAY` (run by `journal`).
- **Pasted logs are left out** (2026-12-11): a page log of the browser app
  pasted into a prompt (device, browser and address details) is cut and
  replaced by "[pasted page log left out]"; the user's own words before it stay.
- **Masked** before they are written: every build machine's host and user name,
  e-mail addresses, private IP addresses and the home directory. The day zips are public.
- **In the video:** during the time-lapse each prompt pops up as a chat bubble
  ("YOU · 08:58") when its time comes (at most one new bubble per 1.2 s; the
  newest wins); a chapter can quote the prompt that started it (`prompt = "…"`
  in the day script, shown as "YOU ASKED"); the end card counts PROMPTS.

### 2.4 Token usage

How much model work went into the build is part of the record too.

- **Source:** every assistant message in the project's Claude Code
  transcripts: the main session and every agent (`agent-*.jsonl` with its
  `meta.json`, at any depth below the session's `subagents/` folder: also the
  agents of workflows, since 3.28). Each message is counted once
  (de-duplicated by message id and request id), on the local day of its timestamp.
- **An unknown log is loud** (3.28): any other session log below a session's
  folder is named in a warning, and the collector's run fails with it, so that
  a new layout is not missed. A workflow's `journal.jsonl` holds no model
  messages. Known and not counted, on no day: the calls that shorten a long
  conversation, which are in a record of their own
  (`model-calls/calls.jsonl.record`, about 1 to 3 % of a day since 21 December).
- **A day never shrinks** (3.28): when fewer tokens are left in the logs than
  `tokens.json` has (old logs are deleted), the kept numbers stay, with a
  warning; `OCW_ART_TOKENS_LOWER=1` takes the lower count. The kept task list
  stays as it is too: a prompt added to `skip_prompts` after its logs are gone
  is taken out of `tokens.json` by hand.
- **Correcting a finished day** (3.28): `diary.py recount DAY` counts again and
  changes only the tokens and the CO2 estimate in `tokens.json`,
  `journal.json` and `journal.md`, also of a frozen day (3.27). The day's
  video keeps its numbers; the journal says so in one sentence.
- **Counted:** uncached input, cache writes, cache reads and output tokens,
  their sum ("tokens"), and the number of model messages; per model too.
- **Per task:** an agent's task description (e.g. "agent: Fix wheels sinking
  into road"); the main session's work under the user prompt it answered
  ("coordination: <prompt>", masked like the prompts, §2.3). The agents that check
  finished days are one task (3.28).
- **Per feature:** tasks are grouped by keywords (`FEATURES` in `diary.py`:
  art project, materials & look, menus, sky & time, audio, multiplayer,
  riders, worlds & terrain, build & infra, planning; the first match wins).
- **Kept as:** `DAY/tokens.json`; the journal has a "Token usage" section
  (per feature, the 40 biggest tasks); the day video's end card shows
  MILLION TOKENS. `diary.py tokens DAY` (run by `journal`).
- Most of the total is cache reads (the conversation re-read from the cache
  on every step); output tokens are about 0.2 % of it.

#### 2.4.1 The CO2 footprint of the build (built 2026-12-07; Q1 – Q3 decided)

The user (2026-11-18): "estimate also the CO2 footprint for the token usage and
log that and show it in the video"; (2026-12-07, Q2): "token usage and
local compile and build time should be taken into consideration."; and
(2026-12-07, Q3): "do a different comparison for every day. also include
funny ones."

- **What is estimated:** the greenhouse-gas emissions (kg CO2e) of the build,
  in two parts shown separately and as a total: (1) the **model work** counted
  in 2.4 and (2) the **electricity of the build machines and the
  coordinator**. Always an **estimate with a range**, never an exact number:
  the provider does not publish energy per token, so the result comes from
  published estimates and assumptions, all written down in `co2.toml`.
- **The model work:** energy = Σ tokens of each kind × energy per million
  tokens of that kind (Wh/MTok at the servers) × the model's factor; × the
  data centres' PUE; × the data centres' grid intensity (g CO2e/kWh) = CO2e.
  - The token kinds cost very differently: output (generated one by one) far
    more than uncached input (processed in parallel), cache writes about
    like input, **cache reads much less** – and cache reads are about 97 % of
    our tokens, so their factor decides most of the result.
  - Per model (the factor by model name: `opus` 1, `sonnet` 0.6, `haiku`
    0.2, by price ratio); per task and per feature with the day's
    token-weighted model factor (the tasks carry no model).
- **The machines:** each build machine's **busy hours** from OCW's run log
  (`test-output/build-log/DAY/runs.jsonl` of the main checkout, the agent
  worktrees' and the archive's copy, each run once; 2.2): the union of its
  runs from the end of the build-slot wait to the end, so two parallel runs
  count once; × the machine's power while building (W, by machine type) ×
  the local grid (Germany). The coordinator (deb) counts **all day** (24 h;
  today until now). A machine not in `co2.toml` gets `machines.default`. Only
  machine names are used – never hosts, addresses or users.
- **Range:** every factor is [low, central, high]; the low end multiplies
  the lows, the high end the highs (the widest honest range); shown as
  "≈ 26 kg CO2e (3.9–163)".
- **Factors:** `co2.toml` (sources as comments, `version`). The journal and
  `tokens.json` name the version a day used; `diary.py co2 DAY…` recomputes
  days from their kept `tokens.json` and the run log with new factors (only
  the tracked text: `tokens.json`, `journal.json`, the journal's section; no
  transcript is read, no video or zip is made again).
- **Logged:** `DAY/tokens.json` → `co2`: `tokens` (kWh, kg; per model, per
  feature, per task), `machines` (kWh, kg; per machine with its hours),
  `total`, `comparison`, `factors_version`, each as low / central / high;
  `journal.json` → `tokens.co2` (without the tasks); the journal's section
  **CO2 footprint (estimate)** after *Token usage* (the parts, the machines,
  the features); `diary.py tokens DAY` (run by `journal`) computes it.
- **The comparison** (Q3, decided): a different one every day. `co2.toml`
  lists 15, each with its factor and source – sensible ones (km by car, km
  in an electric car, kettles boiled, hot showers, laptop hours, video
  streaming hours, phone charges, beef burgers, bananas) and funny ones (a
  dairy cow burping for N hours, party balloons of pure CO2, an astronaut
  breathing for N days, what a young tree takes up in N years, a toaster
  glowing for N hours, web searches). Day N since `start` (2026-11-11) gets
  item N mod 15, in the list's order: none comes twice until the list is
  used up, and re-rendering a day gives the same one. Shown as
  "≈ 26 kg CO2e (3.9–163) – about as much as 2,560 hours of a laptop";
  numbers from 1,000 up to three digits. `mode` = "rotate", one item's key
  for every day, or "none"; the total of all days uses `total` (car).
- **README:** the day's line "**≈ 26 kg CO2e (3.9–163)** (estimate)", the
  totals line the sum of the days that have one, with its comparison
  (car).
- **In the video:** the end card's stat **KG CO2e** right after MILLION
  TOKENS (the central value counting up) and a line under the numbers:
  "≈ 26 kg CO2e (3.9–163) – about as much as 2,560 hours of a laptop". A day
  script's `stats` replaces both. The growing diary video is paused (3.15);
  when it resumes, its end card gets the running total.
- **Tests** (`tests/test_co2.py`): the arithmetic per token kind and model,
  PUE and grid, the range, the machines' busy time (overlaps, waits), the
  coordinator all day, the default machine, a day without tokens or run log,
  the recompute with new factors (the journal section replaced, not added),
  the comparisons, the end card's stat and text, the shipped `co2.toml`.
- **Days before 2026-12-07** were recomputed in the tracked text only
  (`diary.py co2`); their published videos and zips stay as they are.

**Day 2026-12-06 with the proposed factors** (1.16 billion tokens: 1.124 B
cache reads, 29 M cache writes, 3.1 M output, 11 k uncached input; 395 build
runs): model work **≈ 25 kg CO2e (2.9–159)**, 64 kWh – cache reads 16.9 kg,
cache writes 5.4 kg, output 2.3 kg; machines **≈ 1.8 kg (1.0–3.5)**, 5.3 kWh
– marge 16.6 busy hours 0.85 kg, Win11Builder 14.7 h 0.66 kg, the Mac 3.6 h
0.04 kg, Weela 2.3 h 0.06 kg, deb 24 h 0.21 kg; **total ≈ 26 kg CO2e
(3.9–163)** – about as much as 2,560 hours of a laptop (the day's
comparison), or 161 km by car. All 27 days so far (2026-11-11 – 12-07):
≈ 708 kg CO2e (87–4,580), about as much as 4,320 km by car.

- **Questions (all decided):**
  - **Q1 (decided by the user, 2026-12-07: "CO2 Q1: a") – Which figures: (a)**, the figures as built in `co2.toml` version `2026-12-07.1` – Couch's 100 k-context factors with PUE 1.15 and the US grid as central, the 10 k-context case and cache reads at 1 % as low, twice the central and cache reads at 25 % as high – shown as the central value with the range. The question as it was asked: Anthropic publishes no energy per token,
    so every number rests on outside estimates. The researched candidates:
    Epoch AI (2025-02: ≈ 0.3 Wh per GPT-4o answer of 500 tokens, ≈ 2.4 Wh with
    10 k input, ≈ 40 Wh with 100 k input; per GPU 1500 W with overhead);
    S. P. Couch (2026-01, Claude Code: Epoch split by Anthropic's price
    ratios – 390 / 1950 / 490 / 39 Wh/MTok for input / output / cache writes /
    cache reads at 100 k context); Z. Hausfather (2026: eight weeks of Claude
    Code, 3.2 billion tokens, 96 % cache reads, ≈ 170 kWh (70–330), cache reads
    at 10 % (1–25 %) of input); Google's measured Gemini median prompt
    (2025-08: 0.24 Wh, 0.10 Wh for the chips alone); PUE 1.09 (Google) /
    1.15 (AWS) / 1.56 (industry, Uptime 2024); the US grid 384 g/kWh (Ember
    2024); the German grid 344 g/kWh (UBA 2025, 353 for 2024); build power
    by machine type (desktops 100–220 W, laptops 45–120 W, M1 at most 39 W).
    What it changes for 2026-12-06's model work (≈ 25 kg as proposed): (a)
    **the proposal** – Couch's 100 k-context factors with PUE 1.15 and the US
    grid as central, the 10 k-context case and cache reads at 1 % as low, twice
    the central and cache reads at 25 % as high: ≈ 25 kg (2.9–159); (b) Couch's
    10 k-context factors (about half) as central: ≈ 12 kg; (c) cache reads at
    1 % of input (a cache read as almost free): ≈ 8.6 kg; (d) cache reads at
    25 %: ≈ 50 kg. Display: the central value with the range (as built), or
    only the range. Proposal: (a), with the central value and the range.
  - **Q3 (decided by the user, 2026-12-07) – The comparison:** "do a
    different comparison for every day. also include funny ones." Built as
    the rotating list above.

### 2.5 Text in git (decided by the user 2026-11-14)

The archive's text record is versioned with the code; its media are not in
plain git (since v2.0 the day folders' pictures and videos are in Git LFS, §2.8).

| In `build-history/` | Git |
|---|---|
| `index.md`, `SHA256SUMS` | **tracked** |
| `withheld.txt` | **tracked**: media withheld from the archive (below) |
| per day `journal.md`, `journal.json`, `tokens.json` | **tracked** |
| the day folders' pictures and videos (jpg, jpeg, png, webp, mp4, webm, mkv) | **Git LFS**, per day within the budget (§2.8); the rest ignored |
| other media (wav, gif …), the day zips, `diary/*.mp4` | ignored (GitHub release `build-history`) |
| per day `logs/` (unmasked originals), `prompts.*` (published masked in the zip), `.txt` verdicts | ignored |
| `.work/` (render, contact-sheet and gallery files), `.lock` | ignored |

- `.gitignore` ignores `/build-history/**` and re-includes exactly the
  tracked files above, plus the media of the days in Git LFS (the managed
  `lfs-days` block, §2.8).
- **Masked:** the tracked files are written masked by `diary.py`
  (`journal`, `tokens`, `publish`'s `SHA256SUMS`), with the same mask as the
  zip's text (§2.3). The mask replaces each build machine's host with the
  machine's name and its user with `user`; a deploy server's public address
  (`public_host`) with `<ip>`, while a host that is one of its public domains
  (`game_domain`, `art_domain`, `files_domain`, e.g. ocw.newk.it) always stays. The host and user list comes from
  `config/machines.toml`, read through `scripts/remote.sh … field`; its
  values are never printed. The mask also replaces any home directory
  (`/home/NAME`, `/Users/NAME`, `C:\Users\NAME`) with `~`, the private
  words of the git-ignored `ocw-art.toml` (`mask_users` → `user`, e.g. the
  coordinator's former user on deb; `mask_names` → `<name>`, a real person's
  name that reached a prompt; `mask_secrets` → `<secret>`, a key that may
  never be published, such as the ANT+ network key, a hex key also written
  byte by byte; `mask_brands` → `<brand>`, another company's brand name
  that reached a prompt, in any case; `mask_machines` → `<machine>`, a build
  machine's name that must not be published – names are public otherwise), API tokens (Vercel `vck_…`, Fly.io `FlyV1 fm2_…`, GitHub,
  `sk-…`, Slack, AWS key ids) with `<token>` (2026-11-27: two tokens had
  reached day 16's prompts), Windows' `MACHINE\user` with `user`, macOS'
  per-account `/var/folders/…` with `<tmp>`, e-mail addresses
  with `<e-mail>` and private IP addresses with `<ip>`. A user name is masked
  as a word of its own (`claude@host`, `"claude"`). It is not masked inside a
  path or a name such as `~/.claude/` or `claude.ai`.
- **`diary.py check-masked`** (`make check`; the hourly collector runs
  it too) fails if a tracked file still holds a private pattern, or a media
  file name of a day folder does (names go public through LFS, the gallery
  and the zips; the binaries themselves are not checked). It prints
  `file:line: kind` (a file name masked), never the value. `check-masked --fix` (`make check
  FIX=1`) masks the files in place, for files written before this rule
  (`index.md`, old journals). The untracked originals are left as they are.

**Withheld media** (user 2026-11-16: "leave out the images where that name is
visible"): a picture or video that must not be published – e.g. a test
account that showed a real person's name – is listed as `DAY/name` in
`build-history/withheld.txt` (with a comment why) and moved, local only, to
`build-history/.withheld/DAY/`. `gather` never copies it back, so it is in
no journal, day zip, gallery or Git LFS commit. A gallery already published
with it is rebuilt by the next `make publish DAY=…`. Test data in OCW uses
only made-up names (OCW's CLAUDE.md).

### 2.6 Incidents (decided by the user 2026-11-15)

What went wrong on the build infrastructure is part of the story too: crashes,
machines dropping out, full disks.

- **Collected every hour** by the collector (§5.1), per day into
  `test-output/build-log/DAY/incidents.jsonl`, which is rewritten on each run
  and gathered into the day's `logs/build-log/`. Each line holds `time`,
  `kind`, `source`, `machine` and `text`, masked like the journals (§2.5).
  - *From the journal of the dev machine* (`journalctl`, user and system,
    read-only; `OCW_ART_JOURNAL=0` turns it off):
    - OOM kills (`oom-kill`: "killed by the OOM killer", the kernel's
      "Killed process");
    - failed OCW user units (`unit-failed`: `ocw-build-dashboard`,
      `ocw-art-collect`, …);
    - restarts (`unit-restart`).

    A tmux scope is listed as "tmux scope (a terminal session)".
  - *From the build log* (§2.2):
    - a machine going offline or back online (`machine-offline`,
      `machine-online`, from the dashboard samples);
    - a disk over 90 % (`disk-full`, once per crossing);
    - janitor deletions (`janitor-delete`);
    - the failed `remote.sh` runs of the day, as a count per machine
      (`runs-failed`).
- **Root-cause notes** by the coordinator: `build-history/DAY/incidents.md`,
  tracked in git, masked and checked by `check-masked`. It has one `## HH:MM –
  title` section per incident, with **What happened**, **Cause**, **Effect**,
  **Fix** and **Follow-up**. The first entry is 2026-11-15, 00:39, when deb
  ran out of memory.
- **Journal:** `journal.md` gets an "Incidents" section. It shows counts per
  kind, the table of collected incidents and the root-cause notes, merged.
  `journal.json` has `incidents`, with `auto` (the collected list), `notes`
  (the Markdown) and `noted` (the headings).
- **In the video:** a chapter can be about an incident: a card shot with
  `incident = "HH:MM"` (§4) shows "INCIDENT · HH:MM" and the incident's text:
  the shot's `text` if it has one, else the heading of its root-cause note,
  else the collected entry.

### 2.7 Features and agent jobs (decided by the user 2026-11-15)

What got built each day, and by which agent job, is part of the record.

- **Features** (`journal.md` "Features", `journal.json` `features`, `deploys`,
  `releases`), built automatically by `journal` (`features.py`):
  - *Spec rows:* the `SPECIFICATION.md` version rows that are in the
    end-of-day spec but were not in the start-of-day spec. Each gets its
    number and a title: the first clause, without parentheses and bold.
    A decision row ("Decision by the user / from the build dashboard: Phase
    10 Q8 – …") gets what was decided instead: "Decided: Phase 10 Q8 – the
    first clause of the answer" (user 2026-11-16: "use a description of
    what the user actually decided"). OCW's own rule since then: the row
    starts with the decision itself, followed by "(decision by the user,
    DATE; Phase 10 Q10 (a); …)"; such a row gets "Decided: Phase 10 Q10 –
    its first clause" (v3.3).
    These come from `git log --first-parent -p` of the spec over the day.
  - *Landed by:* the first-parent commit whose diff added the final row
    (usually the merge; a direct "Spec X.Y" commit otherwise), with its time.
    If several commits added it, a merge naming "spec X.Y" in its subject
    wins. That subject alone counts only when no diff shows the row.
  - *Check:* the latest marge test run (`cargo test`, `make check|test`)
    from the build log, found by one of three rules, best first: the merge
    or its branch tip as the run's `commit` (`scripts/remote.sh` logs it
    since 2026-11-15); the merged agent branch before the merge; or `main`
    between this merge and the next. It reports the exit code and, from
    the run's log, the test suites, passed and failed ("test result:" lines).
  - *Deploys:* `scripts/deploy-test.sh` appends one line per deploy (start,
    end, machine, commit, exit) to `test-output/build-log/DAY/deploys.jsonl`.
  - *Releases:* from `gh release list`, the ones published that day. They are
    skipped when gh fails (offline) or with `OCW_ART_GH=0`.
- **Agent jobs** (`journal.md` "Agent jobs", `journal.json` `agent_jobs`): a
  log the coordinator writes, `test-output/build-log/DAY/agents.jsonl`
  (git-ignored, masked). It has one line per event: `time`,
  `agent_id_short`, `task`, `branch`, `event` (`started`, `reported`,
  `interrupted`, `resumed`, `merged` or `abandoned`), `commits` and `note`.
  - Appending: `diary.py agent-event --task … --branch … --event …
    [--commits …] [--note …]`. The agent id comes from the branch name
    (`worktree-agent-<id>`).
  - The journal shows one row per job: task, start, end, status (the last
    event), interruptions and the merged commit.
  - `diary.py agent-backfill DAY` derives a day's merged jobs from git
    (first and last branch commit, the merge) and the incident log (an OOM
    kill of the coordinator's session interrupts the jobs running then). It
    replaces only its own earlier lines ("backfilled from git"). 2026-11-15
    was backfilled this way.
- **In the video:** a closing **"Today's features"** roll after the chapters,
  before the end card: the merged spec rows, six per page, 3.6 s per page,
  on a violet card under "TODAY'S FEATURES". `features_roll = false` in the
  day script turns it off (§4).
- Everything in these sections is masked like the journals (§2.5). The
  journal is tracked in git; `agents.jsonl` and `deploys.jsonl` stay in the
  git-ignored `test-output/`.

### 2.8 Pictures and videos in Git LFS (decided by the user 2026-11-15)

**Since 2026-11-30 (v3.9) no new media go into Git LFS:** with
`publish_target = "server"` (§6.4) the pictures and videos are published
on the deploy server (https://ocw-files.newk.it/art/media/), the hourly collector no
longer commits to LFS, and the end-of-day step drops `lfs-commit`. Every
file in LFS (days 1 – 17, 12,775 files, 7.2 GiB) is on the server too. The
LFS commands stay for `publish_target = "github"`; `lfs_policy` and
`lfs_budget_gib` are unchanged. Freeing the LFS storage needs the
repository deleted and created again (GitHub keeps every pushed object
until then) – the user's decision, steps in §6.4.

"Add the fotos and videos into the free git LFS": the day folders' media are
versioned in OCW-ART through [Git LFS](https://git-lfs.com/), within the
free GitHub plan's quota, which nothing may exceed:

| Free plan | Quota | What counts |
|---|---|---|
| LFS storage | 10 GiB | every pushed object, each version once, also of files changed or deleted later |
| LFS bandwidth | 10 GiB a month | every download of LFS objects: clones, fetches, CI checkouts |

- **What:** `build-history/YYYY-MM-DD/*.{jpg,jpeg,png,webp,mp4,webm,mkv}`
  (`.gitattributes`). Never in LFS or git: the day zips (they duplicate the
  media; on the release), the diary videos `build-history/diary/*.mp4` (on
  the release), `.work/` (contact sheets, renders, the gallery). A media
  file whose name holds a private pattern (§2.5) is never committed.
- **One commit per day:** `diary.py lfs-commit [DAY…]` (`make lfs-commit`)
  commits a day's media in one commit, "Build history DAY: N pictures and M
  videos in Git LFS (X MB)", together with the day's lines in the managed
  `lfs-days` block of `.gitignore` (between `# >>> lfs-days` and
  `# <<< lfs-days`; one `!/build-history/DAY/*.ext` per committed kind).
  Without days it takes every finished day (before today) with new media,
  oldest first. Late additions to a committed day get a small commit of
  their own. Empty files (aborted captures) are committed as plain empty
  files: LFS keeps no object for them. It refuses to run without git-lfs ("install git-lfs (make
  deps)"), off `main`, or during a merge or rebase. It checks that every
  staged file is an LFS pointer, never a raw blob. `--dry-run` shows what it
  would do.
- **Budget guard:** `diary.py lfs-budget` (`make lfs-check`) sums the LFS
  objects of the history (`git lfs ls-files --all`, each object once) and
  the media about to be added, against the budget: **9 GiB** by default
  (`lfs_budget_gib` in `ocw-art.toml` or `OCW_ART_LFS_BUDGET_GIB`; at most
  the 10 GiB quota). It reports the total, the files, the rate (the average
  media of a finished day, and the largest day) and the days left at both. `lfs-commit` adds whole days
  while they fit. The first day that does not fit, and every later day,
  stays local and ignored, with the warning "LFS budget reached".
- **Policy** (`lfs_policy` in `ocw-art.toml` or `OCW_ART_LFS_POLICY`): `all`
  (default: pictures and videos) or `pictures` (videos stay local and in
  the day zips). One setting switches it; days already committed keep what
  they have.
- **When the budget is reached** (open, for the user to decide): the guard
  stops adding (nothing new). The choices:
  - `lfs_policy = "pictures"`: pictures are about a third of the bytes
    (1.05 of 2.81 GiB on days 1–5);
  - more storage: a paid data pack and a higher `lfs_budget_gib`;
  - more disk on the dev machine: every committed file is kept twice there,
    as the working copy and in `.git/lfs/objects/` (ext4 has no
    copy-on-write).

  Until then the collector warns.
- **When:** the end-of-day step commits the day explicitly
  (`make lfs-commit DAY=… && make lfs-push`). The hourly collector's 23:xx
  run commits every finished day still pending (yesterday, after its last
  gather), and `bin/collect.sh` then pushes, after the archive lock is
  released. There is no push in the other hours.
- **Push:** `diary.py lfs-push` (`make lfs-push`) pushes `main` (`git lfs
  push`, then `git push`) only when every unpushed commit touches nothing
  but `build-history/` and `.gitignore`, and not when `main` is behind;
  anything else is pushed by hand. Then it checks that `git lfs ls-files`
  lists as many files as there are committed media.
- **Bandwidth:** the gallery workflow takes nothing from git (no checkout;
  a checkout added there must keep `lfs: false`). It builds from the
  release's gallery zips, and release downloads do not count against LFS
  (§6). Clones that do not need the media skip them:
  `GIT_LFS_SKIP_SMUDGE=1 git clone git@github.com:newkit/OCW-ART.git`, or
  once per machine `git lfs install --skip-smudge`; then `git lfs pull
  --include "build-history/2026-11-14/*"` fetches a single day. The
  coordinator's move to its new user on deb copies the media by rsync and
  clones with skip-smudge (OCW's `docs/MIGRATE-DEB-USER.md`). A git worktree
  of OCW-ART on deb is made with `GIT_LFS_SKIP_SMUDGE=1 git worktree add …`,
  else it copies every committed medium out of the local LFS store (disk).
- **Requirements:** git-lfs (`make deps`: apt or dnf, a hint for brew, and
  `git lfs install`). The collector and the LFS commands fail with "install
  git-lfs (make deps)" without it; `OCW_ART_LFS=0` turns LFS off (tests,
  machines without it).

## 3. The day video

About 2–4 minutes, 1920×1080, 30 fps, H.264 + AAC, built from these parts.
Each part starts on a bar line of the day's music and lasts a whole number
of bars (§3.3):

1. **Title** (≈8–11 s, as long as its texts need): the day's hero picture with a
   slow zoom and the title block – the logo, "OCW BUILD DIARY", **DAY N**, the
   date, the day's title and its tagline – arriving one after the other on the
   beat. The opening sound lands with DAY N.
2. **The day in N seconds** (≈13–20 s, time-lapse): pictures spread over
   the day (half by their number, half by the clock), in time order, one per beat (no review sheets or before/after
   crops). A panel shows the clock of the picture on screen and the counters
   for commits, merges and pictures; a line at the bottom shows the newest
   commit, changing on bar lines; prompts appear as chat bubbles.
3. **Chapters** (the story, ≈8–16 s each): a lower third arrives a beat after
   the cut with the time (the chapter's number of the day's chapters beside
   it, when there is more than one) and the title; after about two seconds the title becomes the small
   line above the caption, which stays to the chapter's end. Marks in the
   panel's corner show which shot of the chapter is on. Shots are stills
   with a slow Ken-Burns zoom, video clips (optionally sped up, with a
   time-lapse label) or **before / after** shots. A **note** (dark text on the
   sticker yellow) moves in at a top corner on the beat, with a joke or a
   pointer. A chapter can play a sound file of that day (e.g. the game's own
   audio) while the music ducks.
   - **Before / after** (`split`): the "before" picture whole, labelled
     BEFORE; on a beat a bright seam wipes across from the left in about half
     a second and leaves the "after" picture, labelled AFTER (pink). Both are
     seen whole and in the same place, so they can be compared; `labels =
     ["GAME", "REFERENCE"]` names the two pictures when they are not a before
     and an after. (Until 3.22:
     the left half of one next to the right half of the other.)
   - **Shots run in capture order** (decided by the user 2026-11-14): within a
     chapter the shots follow their `HHMMSS-` time, so images and videos mix
     chronologically. A card stays after the shot it follows.
   - **Today's features** (§2.7, optional, on by default): after the
     chapters, the merged spec rows of the day, six per page, a page for
     whole bars of at least 3.6 s.
4. **End card** (≈8–10 s): a dimmed mosaic of the day's pictures under a
   panel with the logo, there from the start; the numbers of the day
   (commits, merges, lines written, pictures and videos, tests passing, …)
   land a column per beat from the first beat on (ten numbers: five beats),
   then at once the CO2 line and the closing line, two beats later the
   teaser for the next day. It lasts what its texts need (the closing lines
   at 20 letters a second, the closing line alone at the usual reading
   time), in whole beats.

**Diary video** (`ocw-build-diary.mp4`): a short opener ("The Build Diary",
the logo, the opening sound), then every day video in order. Rebuilding it after a new
day is the same as appending the new day to the previous diary.

### 3.1 Visual identity

One calm style for every text of the video (`ocwart/look.py`; since 3.24):

- **Colours** from the logo (`assets/logos/ocw.svg`, a copy of OCW's `artwork/logos/`): rider pink `#FF1472`, deep
  violet `#3A2F55`, gold `#C98A00`; sticker yellow `#FFE45C`.
- **Type:** the titles and the site's headings in the brand font
  **Gobold Uplow** where this machine has it, else **Oswald Bold** (`assets/fonts/`; OCW spec 3.2.7,
  `ocwart/fonts.py`); **Lato** (Semibold, Medium Italic, Black for the numbers) for captions, taglines and notes,
  **Fira Mono** (the app's UI font, `assets/fonts/`, copied from OCW's `crates/ocw-render/assets/fonts/`) for times,
  the clock, counters and labels.
- **The logo** (`assets/logos/ocw-512.png`) sits on the title block and on the end card.
- **Text is on a support, never bare on a picture:** a panel (a rounded
  rectangle, 88–94 % opaque, with an accent bar in pink or yellow) for the
  title block, the lower third, the time-lapse's clock and commit line and
  the end card; a box of its own for a note (sticker yellow), a BEFORE /
  AFTER label and the prompt bubbles; cards are plain.
- **Readable on a phone:** no text under 34 px of the 1080 px frame
  (`look.MIN_TEXT_PX`); a text block stays at least as long as it takes to
  read (`flow.read_time`: 0.9 s plus a second per 18 characters, at least
  1.5 s) – a title, an end card, a chapter or a shot gets longer for its
  text, never the text shorter; nothing on screen changes more than three
  times a second (pictures of a run, numbers, text blocks; `flow.MIN_HOLD_S`).
  No typewriter effect any more: a text block fades and moves in over a fifth
  of a second, starting on a beat.
- **Panels fit their text:** the title block and the lower third are only
  as wide and high as their lines (`look.tw` measures a line from the font
  files, `ocwart/metrics.py`), so a short title gets a small panel.
- **Placed by the picture** (`look.place`, `look.chapter_layout`): a panel
  has a default place – the layout's side, the lower third at the bottom –
  and leaves it when the picture says so: (1) when the **subject** lies
  under it – the day script names it per shot (`subject = "left"`,
  `"right"`, `"centre"`, `"top"`, `"bottom"`, `"top-left"` … or `[x, y]` as
  fractions of the frame; a `focus` counts too), for the title's picture
  `hero_subject`; (2) when the picture there is clearly **busier** than at
  the next candidate (a detail map of every still, 96 × 54 cells of
  brightness steps, `render.detail_map`; another side has to be a quarter
  calmer, the top 1.6 times). The candidates of a lower third: the layout's
  side at the bottom, the other side at the bottom, then the same two at the
  top; it keeps one place for the whole chapter (weighed over all its
  shots), `panel = "top-right"` … in a chapter fixes it. The title block
  changes sides the same way. A **note** takes, shot by shot, the free
  corner that is calmest and off the subject (first the top corner away
  from the panel), never the label's corner.
- **Menus and pages stay readable** (`page = true` on a still or a before /
  after shot): a screenshot of a menu, a settings page or a web page is
  shown whole and still, in its own shape (a phone's upright picture, a
  wide board) as large as it fits into the part of the frame the panel
  leaves free (over a blurred, darkened copy of itself), and its note goes into
  the panel's band beside the panel – or, if it is too long for that, into
  a column beside the picture. No panel or note covers the page's own text.
- **A day's look:** one of three **layouts** – where the text block sits:
  `left`, `centre`, `right` (notes go to the top corner away from it, labels
  to its side) – and one of three **colour moods**: `night` (near-black
  panels, white text, pink accent), `violet` (deep violet panels, yellow
  accent) and `paper` (off-white panels, ink text, pink accent). The layout
  changes every day, the mood every third day (nine looks in turn,
  `look.theme_for`); a day script can name them (`layout`, `mood`, §4).
- Pictures that are not 16:9 sit on a blurred, darkened copy of themselves (no
  black bars). Time-lapse and end card get a light vignette.

### 3.2 Sound

- **Music** (`music.py`): synthesised by the tool itself (no samples, no
  licences), deterministic from the day's seed. The same seed gives the same
  samples, in every process.
- **Performance from Day 51** (`ensemble.py`, `instruments.py`, `stereo.py`).
  The lo-fi and funk bands use velocity-sensitive electric keys, plucked
  strings with body resonances, and percussion with separate attack and decay.
  The other twelve styles keep their existing instruments. A seed per part
  and bar varies touch, note length and timing without moving the beat grid
  used for pictures and captions. The shared mix adds room reflections and
  stereo width while keeping effects centred and preserving the mono sum.
  Set `music_stereo = false` in the day script to render the mix in mono.
  Render with NumPy installed in the selected Python interpreter. Without
  NumPy a warning identifies the fallback to the original mono band. Use
  the same dependency versions on each renderer for reproducible output.
  Days 1–50 retain their original code path without loading NumPy.
- **A style per day** (decided by the user 2026-11-14: "make different music
  for different days"). Each day has its own musical identity: a band
  (timbres), a mode, a groove (swing), a drum kit and its own chord
  progressions.

  | Style | Mode | Band | Groove |
  |---|---|---|---|
  | `synthwave` | minor | detuned super-saw pad, saw bass in 16ths, triangle arpeggio with a dotted-8th echo, saw lead with vibrato, big gated snare | motorik, gated, half-time |
  | `funk` | dorian | filter-wah bass (syncopated 16ths, octave slaps), plucked clavinet stabs, FM lead, organ, ghost notes | swung 16ths |
  | `lofi` | major with 7th chords | FM electric-piano chords, round sine bass (lazy, walking), soft triangle lead, dusty kit, vinyl crackle | boom-bap and half-time, swung |
  | `chiptune` | major | square bass, pulse arpeggio, pulse lead, saw pad, chip kit (the band every day had until v1.6) | four-on-the-floor, half-time, breaks |
  | `darkchip` | dorian (or phrygian, minor) | rounded 25 % pulse lead in the middle register, slow triangle arpeggio with an echo, square/triangle bass over a sine sub, dark low-passed saw pad, soft kit with a rim click | a drum style per chapter in turn: half-time, four-on-the-floor with an open hat, 2-step, half-time break; a break under the time-lapse; kick and rim in the breakdown; tom fills |
  | `melodic-deep-house` | minor with 7th and 9th chords | warm sine-sub bass (syncopated, mostly the root), lush low-passed detuned pad whose filter opens over each 4-bar phrase, mellow plucked arpeggio and FM lead with a dotted-8th delay, soft clap, rim, shaker | four-on-the-floor with off-beat open hats and the clap on 2 and 4, a half-time breather; build-ups into the chapters, a kick-less breakdown |
  | `electro` | phrygian (the bII chord) | booming 808 bass (a sine dropping into its pitch, a little drive) in syncopated 16ths with octave jumps, sequenced saw arpeggio with an echo, pulse lead with a delay, low-passed saw pad, an 808 kit with a long kick, clap and a cowbell-like rim | 124–128 bpm broken electro beat (kick on 1, the "a" of 2, the "and" of 3; clap on 2 and 4), a drum style per chapter in turn: electro, broken, cowbell, half-time; hats and rim in the breakdown |
  | `trance` | minor (aeolian), i–VI–III–VII | rolling saw bass (three 16ths after every kick, never on the beat), detuned supersaw pad whose filter opens over each phrase, plucked 16th arpeggio with an echo, saw lead with vibrato and a delay, a punchy kit with a clap | 136–140 bpm four-on-the-floor with the open hat on every off-beat, a drum style per chapter in turn: trance, driving 16ths, rim and shaker, half-time lift; hats alone in the breakdown (day 11) |
  | `dub` | dorian, i–IV | round sine-sub bass in a melodic line that rests on the downbeat, plucked skank chords on 2 and 4 with a dotted-8th echo, a sustained organ, a reedy pulse lead (a melodica) with a long delay, a soft kit with a rim click | 72–76 bpm one drop (kick and rim on beat 3), swung 16ths, a drum style per chapter in turn: one drop, rockers, steppers, half-drop; rim and hats in the breakdown; dub stops (day 12) |
  | `acid` | minor with 7th chords | squelching 303-like bass (a saw through a resonant low-pass whose cutoff snaps open on every note) in 16ths with octave jumps, dry minor stabs off the beat, a hollow square lead with an echo, a dark low-passed saw pad, a 909-like kit with a clap | 126–130 bpm, a drum style per chapter in turn: four on the floor with the open hat off the beat, jacking (a 16th ride, an extra kick), a broken break, half-time; open hats and hats in the breakdown (day 14) |
  | `garage` | minor with 7th and 9th chords | bouncing sine-sub bass that skips with the kick and leaves gaps, chopped FM-Rhodes chord stabs, a plucked lead with an echo (a cut-up vocal), a soft sine pad, a crisp kit with a clap | 130–134 bpm 2-step (the kick on the one and past the third beat, the snare on 2 and 4), heavily swung 16th hats, a drum style per chapter in turn: 2-step, 2-step with a rim, speed garage, half-time; hats and rim in the breakdown (day 13) |
  | `ambient` | lydian with 7th and 9th chords | slow sine pad whose filter opens over each phrase, a sine drone (root, sometimes the fifth), music-box arpeggio and sparse music-box lead with an echo; **no drums** – no fills, crashes or risers | none: a quiet bed (day 10, the day without tokens) |
  | `liquid-dnb` | dorian with 7th and 9th chords | reese bass (two detuned low-passed saws) over a sine sub in long rolling notes, FM-Rhodes chords, airy detuned pad whose filter opens over each phrase, sparse FM lead with a dotted-8th delay, a crisp kit with ghost snares | 170–174 bpm two-step breakbeat (kick on 1 and the "and" of 3, snare on 2 and 4), a drum style per chapter in turn: two-step, rolling, ride, half-time; hats and rim in the breakdown |
  | `house` | mixolydian with 7ths | sine sub bass on the off-beats, piano stabs, plucked lead, organ, clap, open hats, shaker | four-on-the-floor |

  By default the day number picks the style. Days 1–5 are synthwave, funk,
  lofi, chiptune and house, then the cycle starts again. A day script can
  choose one (`style`) and a mode (`mode`: `major`, `minor`, `dorian`,
  `mixolydian`, `lydian`, `phrygian`; §4).
- **Sections follow the video:** *intro* under the title, *drive* under the
  time-lapse, one *groove* per chapter, *outro* under the end card. A bar
  belongs to the segment that holds its middle – and since 3.24 every
  segment starts on a bar line and lasts whole bars (§3.3), so a section's
  first bar starts with its first picture and its fill ends on the cut.
- **Variation within a day** (decided by the user 2026-11-14: "a bit
  monotone, make it a bit more varied"):
  - *Intro:* no drums, the pad's filter opens and the volume swells, the
    arpeggio or stabs come in from the second bar and grow, the bass joins in
    the second half, and a riser leads into the drive (since 3.24; before,
    only the pad played, about 20 dB under the rest of the video, while the
    title is read).
  - *Drive:* the style's drive pattern, the motif stated as call and response
    in its second phrase, and a build-up at the end.
  - *Chapters:* each chapter picks its own progression (never the previous
    one), drum pattern (e.g. half-time, breakbeat, four-on-the-floor), bass
    line and arpeggio or stab pattern, and the lead plays in most of them.
    The 4-bar phrases swell slightly.
  - *Chapter changes:* the last bar of a chapter is a fill (toms), a build-up
    (snare roll crescendo and a noise riser) or a stop (everything breaks off
    at the half bar). The new chapter starts with a crash.
  - *Breakdown:* with 4 chapters or more, one chapter in the middle drops the
    drums and the bass.
  - *Bridge and key lift:* in videos over 90 s with 5 chapters or more, the
    chapter before the last third plays the bridge progression. From there
    on, including the end card, the key goes up 1–3 semitones (the style's
    lift).
  - *Outro:* a cadence (e.g. IV–V–I–I, VI–VII–i–i, ii–V–I–I) and the last
    answer ending on the root; a sparse kick and the bass stay for four bars
    (the end card's numbers land over them), then the pad, a softer bass and
    the arpeggio carry the closing lines (since 3.24; before, the music was
    almost silent from the second bar).
- **Melody:** a two-bar motif from the seed, with degrees relative to each
  bar's chord, so it follows the harmony. It develops over the video: every
  second chapter adds a variation (sequence, inversion, syncopation,
  ornament, thinning). Each phrase is a call (the motif or its variation)
  and a response (the same first bar, then a second bar moved to end on the
  root, held).
- **Levels:** the music is normalised to an RMS of about −19 dBFS, with peaks
  at most −2.5 dBFS (headroom for the effects). Chapters with game audio
  duck it. `music.stats` reports peak, RMS, brightness, zero-crossing rate
  and onsets per second. The tests (`tests/test_music.py`, in `make test`)
  check determinism, that the days sound different, that nothing clips, the
  loudness, and the variation.
- Tempo and key per day (`bpm`, `key`).
- **Effects** (`ocwart/sfx.py`; since 3.24, user 2026-12-24: "I can't hear the
  ding and the chime anymore"): **no bell, no chime, no ding** – and no
  whoosh, pop or high tick. A small family of designed sounds, synthesised
  by the tool from the day's music, so a drum and bass day sounds different
  from a house day:

  | Job | Where | The sound |
  |---|---|---|
  | `open` | DAY N lands on the title | three tones of the bar's chord in one of the band's voices, a soft low thump under the first (≤ 0.9 s) |
  | `chapter` | a chapter's title arrives, a beat after the cut | a low root and a chord tone above it, a 16th apart, sometimes as a pick-up before the beat (≤ 0.5 s) |
  | `move` | into a new section – only where the music has no fill or riser of its own (the drumless `ambient` style, a concept's own music) | a short swell of low-passed noise and a tone that stops on the bar line (≤ 0.6 s) |
  | `note` | a note moves in | a tap on a chord tone: one, two (the second a tone up) or a low one in the bass voice (≤ 0.2 s) |
  | `count` | a number of the day lands on the end card | a soft tick that climbs the chord from number to number (≤ 0.07 s) |
  | `end` | the end card's numbers are complete, on a bar line | the bar's chord, strummed, soft and round (≤ 1.0 s) |

  - **Of the music:** the tones are played by the band's own voices (the
    day's arpeggio or stab voice, its lead, its bass; `music.Music.tone`), in
    the chord of the bar they fall in (so in the day's key, and lifted with
    it), in the register G3 – about F5; every event is moved to the nearest
    16th of the beat grid.
  - **Variants:** each job has 3–18 forms (voice, chord tone, figure,
    voicing); the day's seed orders them, and within a video no sound is made
    twice in the same form (40 notes are 40 different sounds).
  - **Under the music:** every sound goes through a two-pole low-pass at
    about 1.6 kHz (almost no energy above 3 kHz – the old bell rang at 2.3 kHz
    and above); peaks at most **−12 dBFS** (`sfx.CEIL_DB`; the old bell
    peaked near −7), per job −12 … −16 dBFS (`LEVEL_DB`); where the music is
    quiet (the title's swell, the end of the outro, a chapter ducked for game
    audio) a sound is turned down with it, to at least 3 dB under the music's
    RMS over the bar that starts with it, by at most 10 dB (`UNDER_DB`,
    `MAX_RIDE_DB`). A render logs the measured mix and writes it to the work
    folder (`sound.json`: the effects' peak, the music's RMS, how far the
    effects are below the music per job; `sfx.wav`: the effects alone).
  - **Where the music does the job, there is no effect:** a chapter change
    is the music's own fill, build-up (snare roll and riser) or stop and the
    crash on the new bar – now exactly on the cut; the title's swell and
    riser lead into the time-lapse. The picture follows: where the music
    stops, the picture cuts (§3.3).
  - The old names in a concept's `ctx.sfx` still work and give the new
    sounds: `bell` → `open`, `ding` → `end`, `pop` → `note`, `tick` →
    `count`, `whoosh` → `move`. A concept's own samples pass through as
    they are.
  - `tools/sound_proof.py OUT.wav` writes a comparison: per job the old
    sound, then the new ones, then eight bars of music with the old and with
    the new sounds (the old sounds live only in that tool).
- **Game audio** from the day's archive (e.g. the freehub demo) can be mixed in
  per chapter.

### 3.3 Flow: everything on the beat (since 3.24)

`ocwart/flow.py` lays a video out on the beat grid of its music before
anything is rendered (`render.plan_standard`); the music's bars start at
t = 0, a bar is four beats of the script's `bpm`.

- **The cut unit** is the shortest of an 8th, a beat or two beats that still
  lasts a third of a second (74 bpm: an 8th, 0.41 s; 124 bpm: a beat, 0.48 s;
  172 bpm: a beat, 0.35 s): nothing is cut faster, so nothing flashes more
  than three times a second.
- **Segments** (title, time-lapse, each chapter, the features roll, the end
  card) start on a bar line and last a whole number of bars – but the end
  card, the last one, whole beats. The title and the end card take the time
  their texts need (at least `title_seconds` / `end_seconds`).
- **Shots** start on a cut unit. A chapter keeps about the length its script
  gives it (to the nearest bar, longer when its title, caption or notes need
  it). Clips, before / after shots and cards keep their own lengths (moved
  to the grid; a before / after at least 4.2 s, a card as long as its text
  needs); the **stills are paced**: a run of short ones and one to look at
  for longer – the long one last (`run-hold`), first (`hold-run`) or in the
  middle; a figure per chapter by the day's seed, never the same twice in a
  row. A still is at least 2 s, and long enough for its note. `pace =
  "script"` (in a script or a chapter) keeps the script's lengths.
- **The time-lapse** is a whole number of four-bar phrases of about 18 s:
  one picture per cut unit, the last picture of each phrase held twice as
  long. The pictures are spread half by their number and half by the clock
  (`flow.spread`): a test run that leaves a thousand pictures within a few
  minutes no longer fills the time-lapse with one minute and near-identical
  pictures, a quiet night is not skipped, no picture comes twice and picks
  from one burst are not neighbours. (Until 3.22 every picture was
  shown for two frames – fifteen pictures a second, 80 s on a day with 1,100
  pictures.) The clock and the counters still count through all of the
  day's pictures.
- **Three kinds of transitions, by rule** (`flow.transition_kind`), each
  centred on its bar line:
  - a **cut** where the music's last bar is a *stop* (everything breaks off
    at the half bar – the picture changes on the downbeat with the crash);
  - a **push** (the new chapter moves in from the right, a quarter of a
    second) between chapters and from the time-lapse into the first chapter;
  - a short **fade** (a third to half a second) where the section changes:
    into the time-lapse, the features roll and the end card.

  Inside a chapter shots change with hard cuts on the beat. `xfade = 0`
  makes every transition a cut; `transitions = [...]` replaces the kind
  (ffmpeg xfade names, in turn), not the timing.
- **Text and sound on the grid:** a lower third arrives one cut unit after
  the chapter's first picture, a note one unit after its shot's cut (two in
  the chapter's first shot, after the title), the before / after wipe starts
  on a unit, the end card's numbers land a column per unit and the closing
  chord one unit after the last.

## 4. The day script (`days/YYYY-MM-DD.toml`)

The story is written per day. It can be changed at any time and the video
rendered again.

```toml
title = "A one-line title of the day"
tagline = "In which … (on the title, under the day's title)"
hero = "HHMMSS-label.png"          # title background
bpm = 108                          # music tempo (optional)
key = "C"                          # music key, the tonic (optional)
style = "funk"                     # music style (optional; default from the day
                                   # number): synthwave, funk, lofi, chiptune, house,
                                   # darkchip, melodic-deep-house, liquid-dnb,
                                   # electro, ambient, trance, dub, garage, acid (not in the automatic
                                   # cycle)
mode = "dorian"                    # music mode (optional; default the style's):
                                   # major, minor, dorian, mixolydian, lydian
tests = 903                        # tests passing at the end of the day (optional;
                                   # else the highest "N tests" in a commit message)
layout = "left"                    # optional: where the text block sits – left, centre,
                                   # right (default: by the day number, §3.1)
mood = "night"                     # optional: the colour mood – night, violet, paper
                                   # (default: by the day number, §3.1)
pace = "script"                    # optional, also per chapter: keep the shots' own
                                   # seconds (moved to the beat) instead of the paced
                                   # stills (§3.3)
outro = "Closing line on the end card."
teaser = "NEXT TIME: …"            # optional
title_seconds = 6.5                # optional: at least this long (whole bars; default
                                   # about 5 s, longer only if the tagline needs it –
                                   # keep taglines under about 80 characters)
skip_prompts = ["00:25"]           # optional: prompts shown nowhere (time-lapse, journal,
                                   # prompts.*, tokens.json; only counted)
sfx_under = 2.5                    # optional: effects further below the music than this
                                   # (dB) are turned up to it, by at most 6 dB (§3.2)
end_seconds = 12                   # optional: at least this long (whole beats; default:
                                   # what the numbers and closing lines need, 8–10 s)
hero_subject = "right"             # optional: where the hero picture's subject is
                                   # (as `subject` of a shot); the title block keeps off it
features_roll = true               # the closing "Today's features" roll (§2.7;
                                   # default true, false turns it off)
timelapse_skip = ["HHMMSS-x.jpg"]  # optional: pictures left out of the time-lapse
                                   # and the end card's mosaic (e.g. a screenshot
                                   # showing a real person's name); shell
                                   # patterns too ("*-calibration-*")
timelapse = false                  # optional: no time-lapse (default true; a day
                                   # without a build, §4.1)
stats = [[0, "COMMITS"], [1440, "DASHBOARD SAMPLES"]]
                                   # optional: the end card's numbers instead of
                                   # the journal's (§4.1)

[[chapter]]
time = "15:02"                     # when it happened (shown in gold)
title = "Hello, Liechtenstein"
caption = "The funny caption, under the chapter's title."
prompt = "the user's prompt that started it"   # optional, shown as a chat bubble
sound = "HHMMSS-audio.wav"         # optional: the day's sound file, music ducks
sound_gain = 1.0                   # optional
top = 0.36                         # optional: a HUD's text fills the top of the pictures down
                                   # to this fraction: labels, notes and the prompt go below it
panel = "top-right"                # optional: the lower third's place (top / bottom and
                                   # left / centre / right); default: by the pictures (§3.1)
shots = [
  { file = "HHMMSS-x.png", seconds = 4.2, note = "note text" },        # still: Ken Burns
  { file = "HHMMSS-x.png", seconds = 4.2, focus = [0.42, 0.41, 2.5] }, # push in on a detail
                                                                       # (x, y as fractions, end zoom)
  { file = "HHMMSS-y.mp4", seconds = 4.0, start = 2.0, speed = 2 },    # clip, 2× time-lapse
  { file = "HHMMSS-x.png", seconds = 4.2, subject = "left" },          # where its subject is:
                                                                       # texts keep off it (§3.1);
                                                                       # or [x, y] as fractions,
                                                                       # or a box [x0, y0, x1, y1]
                                                                       # for a rider seen close
  { file = "HHMMSS-menu.png", seconds = 4.2, page = true },            # a menu or page: whole,
                                                                       # beside the texts (§3.1)
  { split = ["before.png", "after.png"], seconds = 4.9 },              # before, a wipe, after;
                                                                       # labels = ["GAME", "REFERENCE"]
                                                                       # instead of BEFORE / AFTER
  { card = true, seconds = 2.0 },                                      # plain violet card;
                                                                       # optional text = "…" (centred)
  { card = true, seconds = 4.0, incident = "00:39" },                  # an incident (§2.6);
                                                                       # optional text = "…"
]
```

`file` is a name in the day folder, or a path in the repository (e.g.
`assets/logos/ocw-512.png`), or `../YYYY-MM-DD/name` for another day.

**Fields whose meaning changed with 3.24** (old scripts render unchanged in
the new style; the published videos of old days are not rendered again):

- `seconds` of a shot is a target, not an exact length: a clip, a before /
  after shot and a card get the nearest whole number of cut units (§3.3),
  the stills of a chapter share the chapter's time by the pacing figure
  (`pace = "script"`: each its own length, to the nearest unit). A shot is
  never shorter than its note or card text needs.
- `title_seconds` and `end_seconds` are lower bounds (the title in whole
  bars, the end card in whole beats); without `end_seconds` the end card is
  as long as its texts need (before: at least 9 s).
- `emoji` positions are still frame positions; on a `page` shot the picture
  is scaled, so place them for the scaled picture.
- `split = [a, b]` shows `a` whole, then wipes to `b` whole, with BEFORE /
  AFTER labels – so `a` must be the before picture. A note such as
  "before | after" on it is no longer needed.
- `xfade`: only `xfade = 0` (cuts everywhere) is still read in a standard
  video; the length of a transition comes from the tempo. `transitions`
  replaces the kind of the transitions that are not cuts.
- `timelapse_skip` works as before; the time-lapse shows a selection of the
  remaining pictures (one per beat), not all of them.
- `color` of a card still sets its colour; without it a card has the mood's
  card colour (before: violet).
- In a concept (§4.2) nothing changes but the sounds behind the old names
  (`bell`, `ding`, `pop`, `tick`, `whoosh`; §3.2).

Writing guidelines:

- A rider seen close gets a `subject` box round head and body, so that no
  panel lies on the head (a point only protects its surroundings). An
  upright phone picture as a `page` stands beside the panel over the whole
  height of the frame.
- 6–12 chapters in time order, each one thing that changed what you see or
  how it works. Use the journal (`journal.md`) and the contact sheets.
- Shots of a chapter in capture order (their `HHMMSS-` time), images and
  videos mixed; a card right after the shot it belongs to (§3).
- Stills about 3–5 s (3.5–4.9 s is typical; the flow paces them, §3.3),
  before / after shots about 4.5–5 s; clips as long as the action needs (§3).
- Captions ≤ 120 characters, notes ≤ 40, titles ≤ 30. One joke per chapter
  is plenty. Notes on a before / after shot say what or where, not
  "before | after" (the labels do).
- Prefer shots that show change: first appearances, before/after, failures that
  look funny (a rider inside a tree is content).
- Facts must be true: times, numbers and names come from the journal.

### 4.1 A day without tokens (2026-11-20)

A build day can pass without a build: on 2026-11-20 the account's weekly
token limit had been reached the evening before ("You've hit your weekly
limit · resets Nov 21, 9am"), so there were no commits, prompts, tokens or
pictures. Such a day still gets its journal, its README entry and its video
(a day without media keeps its journal and README entry):

- **The note:** the coordinator writes the day's `incidents.md` (§2.6), which
  the journal shows under "Incidents".
- **The pictures:** `diary.py crab DAY` draws the diary's own – an ASCII crab
  in the terminal's orange on a dark terminal, in the spirit of the Claude
  Code CLI's mascot (drawn for the diary, not copied), turning its trouser
  pockets inside out while the token counter runs down from the day before's
  tokens to 0; a moth and some dust fly out, the crab shrugs and falls
  asleep; "2026-11-20 – no tokens left · weekly limit · resets Nov 21, 9:00".
  A 22 s clip (`120000-no-tokens-crab-pockets.mp4`), the terminal alone as
  the title's background and three stills, in the day folder (so the
  gallery, the day zip and Git LFS have them). Everything is text: each
  ASCII frame is a Fira Mono block of the videos' ASS layer, one block per
  colour so the monospace layers line up, drawn by ffmpeg (`crab.py`).
- **The video:** a short day script – no time-lapse (`timelapse = false`),
  no features roll, the clip as the one chapter, the end card's numbers
  from `stats` (0 commits, prompts, tokens and build runs; the dashboard's
  1,440 samples), the quiet `ambient` style. About 35 s.
- **The day number:** a day with a day script but no commits counts in the journal's
  day number, so 2026-11-20 is day 10 and the next build day day 11.

### 4.2 Alternative day videos: variants, concepts and shared blocks (2026-12-08)

A day can get more than one video: alternative concepts of the same day,
built side by side (first for day 27, 2026-12-07: "Dear Diary, I am a
junction", "Who Wants to Be a Junction?", "Diff Rave"). Media only from the
day's real material; the privacy rules (§2.3, 3.16, 3.18) apply unchanged.

- **Variants:** `days/DAY-NAME.toml` (NAME: lower-case letters, digits,
  `_`; e.g. `days/2026-12-07-a.toml`) is a variant of DAY.
  `./diary.py render 2026-12-07-a` renders it into
  `build-history/diary/variants/ocw-diary-day-27-2026-12-07-a.mp4`, with
  its work files in `build-history/.work/2026-12-07/render-a/`. A variant
  never overwrites the regular day video, is not chained into the diary,
  not published unless its script says `publish = true` (then `diary.py publish DAY` sends it with the day: `videos/`, SHA256SUMS, MANIFEST.tsv; the day video, else variant A, is the day page's and the README's main video, the others are listed as "Variant B" …; day 27: A, B, C), not in the gallery otherwise; it is not a day of its
  own (`days_with_scripts`). It reads the written (masked) `journal.json`
  instead of writing the journal, and takes no archive lock, so variants
  can render beside the collector and each other. The mask check covers
  variant scripts like day scripts.
- **Concepts:** `concept = "NAME"` in a script loads
  `ocwart/concepts/NAME.py`; one module per concept, so concepts never edit
  the same file. A module defines any of `setup(ctx)` (change the script,
  e.g. chapters from the run log), `SHOTS = {"kind": fn(ctx, shot, seconds,
  out, at)}` (shot kinds of its own, `kind = "…"` in a shot), `overlay(ctx)`
  (text, emoji and sounds after the standard text), `music(ctx, total,
  sections)` (its own soundtrack) and `render(ctx)` (the whole video, ending
  with `render.assemble(ctx, total)`). `ctx` (`render.Ctx`) holds the day,
  script, journal, the segments and their start times, the beat (`60/bpm`),
  the ASS layer `sub`, `sfx` (time, kind or samples, gain), `emoji`,
  `duck` and `audio`. The API is in `ocwart/concepts/__init__.py`.
- **Colour emoji** (`ocwart/emoji.py`): libass and drawtext draw no colour
  emoji, so the videos overlay pictures – Noto Emoji SVGs from
  googlefonts/noto-emoji (`2D/svg/`), pinned by commit and SHA-256 in
  `assets/emoji/emoji.toml`, kept in `assets/emoji/` (Apache-2.0),
  rasterised by ffmpeg's librsvg into `build-history/.work/emoji/SIZE/`.
  `emoji.Overlay(char or name, x, y, size, start, end, fade_in, fade_out,
  pop, pop_from)` – (x, y) the centre – goes into `ctx.emoji` (times of the
  video) or, burnt into one file, through `emoji.apply`. `./diary.py emoji
  fetch` downloads a missing pinned file again; a new emoji gets a manifest
  entry with its hash first.
- **New shot forms** in any script:

```toml
  { flicker = ["a.jpg", "b.jpg"], seconds = 4.0, beats = 1 },  # alternate on the beat
                                                               # (beats per picture; zoom = 0.04)
  { chat = [["YOU", "is it done?"], ["CLAUDE", "Yes.", "✅"]], seconds = 5.0 },
                                                               # lines one by one, prompt-bubble
                                                               # style; YOU left, others right;
                                                               # optional emoji beside a line
  { file = "x.jpg", seconds = 4, emoji = [["😐", 1700, 200, 180]] },
                                                               # emoji over a shot (whole shot), or
                                                               # { char, x, y, size, from, to, fade, pop }
  { kind = "quiz_card", seconds = 4, q = "…" },                # the concept's own shot kind
```

  A chapter may set `section = "drive"` (the music section, default
  `groove`) and leave out `title`; a script may set `xfade = 0` (hard cuts
  instead of the 0.5 s cross-transitions) and `transitions = ["fade", …]`
  (ffmpeg xfade names).
- **Rendering:** on deb (8 cores, 15 GB); a 2–3 minute video takes about 3–5
  minutes, most of it in the shots and the final encode (ffmpeg uses all
  cores). Two variants at once are fine, three at once slow each other down
  but fit in memory; every emoji overlay costs a little per frame, so keep
  them to a few dozen per video (or burn them into the shot with
  `emoji.apply`).


### 4.3 Where a render runs; memory caps (2026-12-10)

deb, the 16 GB coordinator, also runs the Claude session and its agents. A
local render beside them ended the whole session in the OOM killer on
2026-12-10. So:

- **`diary.py render DAY` never encodes on deb.** Without `--on` it asks OCW's
  `scripts/pick-machine.sh` for the least busy enabled Linux build machine
  (marge or leela; the other one when that is not enabled or reachable) and
  renders there (ocwart/remote.py; the mp4 and log come back). Variants
  (`DAY-NAME`) do the same. With no usable machine it refuses and says so.
  `--on MACHINE` names the machine (any enabled one); `--dry-run` lists what
  would be synced and shows the machine; **`--local`** is the only way to
  render on deb, and it runs under the cap below.
- The coordinator is the host `deb` (or `OCW_ART_COORDINATOR=1`; `=0` denies
  it). A build machine rendering for us runs with `OCW_ART_RENDER_ONLY=1`
  (set by `--on`) and renders locally.
- **Heavy local work is capped.** On the coordinator `collect`, `gather`,
  `sheet` (thumbnails, ffmpeg), `publish` (packaging), `stage` / `sync`,
  `gallery`, `lfs-*`, `diary`, `all` and `render --local` re-execute
  diary.py inside `systemd-run --user --scope -p MemoryMax=6G
  -p MemorySwapMax=1G` (oom_score_adj 500 is set on the process first: a scope takes no `OOMScoreAdjust=`; `ocwart/guard.py`, marker
  `OCW_ART_CAPPED=1`; `OCW_ART_NO_CAP=1` switches it off), so an overrun kills
  that job, never the session. `systemd/ocw-art-collect.service` and
  `ocw-art-gather.service` carry the same limits (`make install-timer`).

**Memory of the final join (found 2026-12-11).** Day 29's join was killed out
of memory on a loaded build machine. Two things made it large, both measured
with a synthetic graph under a memory cap:

- Every emoji picture was a `-loop 1 -i` input. ffmpeg 7 read those far ahead
  of the video and queued their frames: with 20 segments at 640x360, 8
  overlays took the peak from 1.0 to 2.2 GB. The pictures are now `movie`
  sources inside the filter graph, read only when an overlay asks for a frame
  (the same case: 1.0 GB).
- Every segment is open at once, each with a frame-threaded decoder. The join
  now gives each segment input `-threads 1`: 14 segments and 8 overlays at
  1920x1080 peak at 2.3 GB instead of 3.5 GB.

Memory still grows with the number of segments (one per chapter, plus title,
time-lapse, features roll and end card). A remote render runs in its own scope
with `MemoryMax=6G` where the machine has a user systemd, so it cannot push
the builds beside it out of memory.

## 5. Workflow

Needs Python 3.11+ (`/usr/bin/python3` on Debian 13; the pyenv default 3.8
is too old), ffmpeg with libass, git-lfs, `zip`, the Lato font, and `gh`
(logged in) for fetching and publishing. `make deps` checks them and
installs ffmpeg, git-lfs and zip (apt on Debian, dnf on Fedora, a hint for
`brew` on macOS), then runs `git lfs install`. Pillow is not needed: ffmpeg
does every frame and every scaling. The tool runs on the dev machine; no
Rust build is involved.

**Layout** (since v2.0):

```
OCW-ART/
├── README.md, Makefile, LICENSE-MIT, LICENSE-APACHE
├── ocw-art.example.toml   # → ocw-art.toml (git-ignored): ocw_repo, lfs_policy, lfs_budget_gib, publish_target, …
├── .gitattributes         # the day folders' media → Git LFS (§2.8)
├── .gitignore             # the build-history allow-list, with the managed lfs-days block
├── diary.py               # the command line (every `diary.py …` command)
├── ocwart/                # the Python package
│   ├── cli.py             #   the commands
│   ├── core.py            #   settings, paths, the lock, git/ffmpeg helpers
│   ├── mask.py            #   masking, the tracked files, check-masked (§2.3, §2.5)
│   ├── archive.py         #   fetch, gather, stamp (§2, §2.1)
│   ├── seen.py            #   the gather's cache of checksums (§5.1)
│   ├── prompts.py         #   prompts and token usage (§2.3, §2.4)
│   ├── incidents.py       #   incidents (§2.6)
│   ├── agents.py          #   agent jobs (§2.7)
│   ├── features.py        #   the features log, pure (§2.7)
│   ├── journal.py         #   the day's journal (§2)
│   ├── render.py          #   contact sheets, the day and diary videos (§3)
│   ├── crab.py            #   a day without tokens: the ASCII crab (§4.1)
│   ├── emoji.py           #   colour emoji as pictures (§4.2)
│   ├── concepts/          #   one module per concept of an alternative day video (§4.2)
│   ├── subtitles.py       #   the ASS layer of the videos
│   ├── music.py, sfx.py   #   the music and the effects (§3.2)
│   ├── publish.py         #   day zips and videos → the files server (or the release)
│   ├── selection.py       #   which files of a checked day go out (diary.py freeze)
│   ├── files.py           #   publish target, URLs, the plan and MANIFEST.tsv, art-sync (§6.4)
│   ├── gallery.py         #   the site (§6, §6.4)
│   ├── mdhtml.py          #   the journals' Markdown for the site
│   ├── lfs.py             #   Git LFS, the budget (§2.8)
│   ├── readme.py          #   the generated README (§5.3)
│   └── collect.py         #   the hourly collector (§5.1)
├── bin/collect.sh         # the collector's entry (the systemd unit runs it)
├── systemd/               # ocw-art-collect.service / .timer
├── site/                  # the gallery's templates: page.html, gallery.css, gallery.js
├── .github/workflows/gallery.yml   # deploys the gallery to GitHub Pages
├── days/YYYY-MM-DD.toml   # the day scripts (§4); YYYY-MM-DD-NAME.toml: a variant (§4.2)
├── assets/                # the OCW logo, the fonts, the pinned emoji (assets/README.md)
├── docs/ART-PROJECT.md    # this document; docs/readme/: the README's template (§5.3)
├── tests/                 # unit tests (hermetic: fixture archives and repositories)
└── build-history/         # the archive (§2): text tracked, media in LFS or local
```

**Two checkouts.** This repository ([newkit/OCW-ART](https://github.com/newkit/OCW-ART))
holds the tool, the day scripts and the archive. OCW is read from its own
checkout, by default `../OCW` next to this one (on deb `~/data/git/OCW` next
to `~/data/git/OCW-ART`; after the coordinator's move to its new user on deb
`~/src/OCW` and `~/src/OCW-ART`). `OCW_REPO` (environment) or
`ocw_repo` in a git-ignored `ocw-art.toml` (see `ocw-art.example.toml`) point
elsewhere; `make ocw-repo` prints the one in use. From OCW the tool reads only:

- `git log` and `SPECIFICATION.md` (commits, merges, spec rows, day numbers);
- `test-output/` (media, the build log, `agents.jsonl`, `deploys.jsonl`,
  incidents) and the agent worktrees' `.claude/worktrees/*/test-output/`;
- `config/machines.toml` through OCW's `scripts/remote.sh … field`, for the
  mask list (in an agent worktree the main checkout's). **Without a machine
  list it refuses to mask** (`OCW_ART_NO_MACHINES=1` is for tests only).

It writes into OCW only the collector's status and logs
(`test-output/build-log/DAY/art.json`, `art-runs.jsonl`, `art.log`,
`incidents.jsonl`) and `agents.jsonl` (`agent-event`), so the build
dashboard's "Art project" panel keeps working unchanged.

```bash
make deps                     # ffmpeg, git-lfs, zip; git lfs install
make gather DAY=2026-11-13    # collect everything of the day, stamp times, journal
make sheets DAY=2026-11-13    # contact sheets: build-history/.work/DAY/sheets/
# write days/2026-11-13.toml (story, shots, jokes)
make render DAY=2026-11-13    # → build-history/diary/ocw-diary-day-NN-DAY.mp4 (on deb: rendered on the least busy build machine, §4.3)
make diary                    # → build-history/diary/ocw-build-diary.mp4
make publish DAY=2026-11-13   # day zip + all videos → the files server, then the site (§6.4); ALL=1: every day
make gallery                  # the gallery, locally (make gallery-preview: http://127.0.0.1:8000/)
make lfs-check                # the LFS total, the budget, the days left (§2.8)
make lfs-commit DAY=2026-11-13 && make lfs-push   # the day's media → Git LFS
make check                    # tracked text files and media names masked? (FIX=1 masks the text)
git commit build-history/index.md build-history/SHA256SUMS \
    build-history/2026-11-13/{journal.md,journal.json,tokens.json}
make test                     # unit tests of the tool, the gallery, LFS and the collector
```

or directly `diary.py gather|journal|sheet|render|diary|freeze|publish|all|collect|crab|gallery|lfs-budget|lfs-commit|lfs-push|check-masked [DAY…]`.
`diary.py COMMAND --help` prints a command's usage and does nothing else; an
unknown option is an error (exit 2). `diary.py publish` needs the DAY(s) or
`--all` (every day with commits; `make publish ALL=1`), or `--videos`.

**At the end of every build day** (or when asked): the hourly collector (§5.1)
has already gathered the day and written its journal. The coordinator:

1. writes the day script and renders the day (`make render DAY=…`);
2. rebuilds the diary (`make diary`);
3. checks the day (§2.5) and freezes it (`diary.py freeze DAY`; with
   `--list FILE` exactly the files looked at);
   then publishes (`make publish DAY=…`; `diary.py publish --no-sync DAY` +
   `gallery publish --no-sync` first build all of it for a last search,
   then `make sync`): the day zip, the videos and
   `SHA256SUMS` go to the deploy server's files (§6.4) with the day's
   pictures and videos, then the site is rebuilt and sent, then
   `README.md` is regenerated (§5.3); `make sync` resumes an interrupted
   send (with `publish_target = "github"`: the release, the gallery zips
   and GitHub Pages);
4. (only with `publish_target = "github"`: commits the day's media to Git
   LFS and pushes, `make lfs-commit DAY=… && make lfs-push`);
5. runs `make check` and commits the day's tracked text files (§2.5,
   with `MANIFEST.tsv`) and `README.md`.

During the day, keep every screenshot, video and sound in `test-output/`
(the test harnesses already do), so the gather step finds them.

### 5.1 The hourly collector (decided by the user 2026-11-14)

Collecting no longer waits for a session. A systemd user timer on the dev machine
(deb, the coordinator's machine with the OCW main checkout and the OCW-ART
checkout) collects the day's data every hour.

**Each hour** `bin/collect.sh` runs `diary.py collect`, which does:

1. **`gather` + `journal` for yesterday and today**, so the last hour before
   midnight is not lost. Other days can be given as arguments:
   `bin/collect.sh 2026-11-12`. `gather` is idempotent: sources are
   deduplicated by SHA-256, and the build log is updated in place. The checksums
   are kept with each file's size and times in `build-history/.work/seen.sqlite`
   (only a cache), so unchanged files are not read again. A day
   that fails is reported, and the other day is still collected. Each day's
   incidents are collected too (§2.6), and the status counts them.
2. **The mask check** (`check-masked`, §2.5) over all tracked text files
   and the media names. Any finding fails the run.
3. **The local gallery** (`gallery build`, §6): incremental, two ffmpeg
   processes, not published. `--no-gallery` or `OCW_ART_GALLERY=0` skips it.
4. **Contact sheets** (`sheet`) of today, only in the 23:xx run. They are
   heavier (ffmpeg); `--sheets` / `--no-sheets` force them on or off.
5. **Git LFS** (§2.8): every run reports the LFS total and the days left;
   the 23:xx run commits the finished days' media within the budget, one
   commit per day (`--lfs` / `--no-lfs` force it on or off). After
   `diary.py` has released the lock, `bin/collect.sh` pushes when that run
   made a commit (`lfs-push`). "LFS budget reached" is a warning in the
   status, not a failure. Without git-lfs the run still gathers, then fails
   with "install git-lfs (make deps)" (`OCW_ART_LFS=0` turns LFS off).

No Claude run, no render, no publish of videos or the gallery: the
coordinator writes the day script, renders and publishes in a session.

- **Lock:** runs never overlap. The script holds an `flock` on
  `build-history/.lock`. Every `diary.py` command takes the same lock,
  including manual runs, `check-masked --fix`, `gallery build|publish` and
  `lfs-commit`; plain `check-masked`, `lfs-budget`, `lfs-push` and `gallery
  serve` take none. A manual run waits for the collector (it says whose
  lock it waits for), and the collector waits up to 45 min
  (`OCW_ART_LOCK_WAIT`, seconds) for a manual run. If the lock is still held,
  the run gives up with status `locked` and exit 75, which is not a unit
  failure. The script sets `OCW_ART_LOCK_HELD=1` for the `diary.py` it starts,
  which then does not lock again.
- **Python:** `/usr/bin/python3` (3.11+; `OCW_ART_PYTHON` overrides), never the
  pyenv default 3.8. The script finds this checkout from its own path and
  OCW through `diary.py ocw-repo` (§5).
- **Overrides (tests):** `OCW_REPO` names the OCW checkout. `OCW_ART_HISTORY`
  replaces the archive. `OCW_TEST_OUTPUT` replaces OCW's `test-output/`
  (and receives the status): it is then the only source of `gather`, without
  the agent worktrees' `test-output/` (`OCW_ART_WORKTREES` names a worktrees
  folder, `""` none). `OCW_TRANSCRIPTS` replaces the Claude Code transcripts.
  `OCW_ART_GALLERY=0` and `OCW_ART_LFS=0` skip the gallery and LFS steps.
  `make test` checks that the real archive at the default place stays
  untouched (it holds the archive's lock and compares every file's size and
  mtime).
- **Status file:** OCW's `test-output/build-log/DAY/art.json` holds the latest run
  of DAY: start, end, status (`running`, `ok`, `failed`, `locked`), new
  files, media of today, the mask check, contact sheets yes/no, the gallery,
  LFS (`lfs`: policy, stored, pending, budget in GiB, days left; `lfs_push`),
  errors and warnings (masked), and new files and media per day. `art-runs.jsonl` next to it
  has one line per run. The exit code is 0 for ok, 1 for failed and 75 for
  locked.
- **Logs:** the output of every run is appended to OCW's `test-output/build-log/DAY/art.log`
  (one `=== start` / `=== exit` block per run). The systemd journal has it too
  (`journalctl --user -u ocw-art-collect`). The collector's own files are
  gathered into the day's `logs/build-log/` like the rest of the build log,
  but they do not count as new files.
- **Dashboard:** the build dashboard's "Art project" panel (and `--once`,
  `/api/status` → `art`) shows the last run from the newest `art.json`:
  time, status, new files, media of today, the mask check and errors. It is
  flagged **late** when no run has ended for 2.5 h.
- **Units:** `systemd/ocw-art-collect.service` (oneshot, `nice`, idle I/O,
  `TimeoutStartSec=150min`, which leaves room for the 23:xx LFS push;
  `ExecStart=…/bin/collect.sh`) and `ocw-art-collect.timer` (`OnCalendar=hourly`,
  `Persistent=true`, so missed runs are made up after boot, and
  `RandomizedDelaySec=5min`). The service sets `TMPDIR=%h/tmp` (deb's
  `/tmp` is RAM). The contact sheets are part of the 23:xx run,
  so there is no separate sheets timer.

```bash
make install-timer     # units → ~/.config/systemd/user/ (this checkout's path filled in),
                       # daemon-reload, enable --now ocw-art-collect.timer
make timer-status      # list-timers, the installed ExecStart, the last status file
make collect           # one run now (DAY=… for other days)
make uninstall-timer   # stop and remove the timer and service
sudo loginctl enable-linger $USER   # once: user timers run without a login session
```

Install the timer from the **OCW-ART checkout on the dev machine**, never
from a worktree: the units point to the checkout they were installed from.

### 5.2 History: from OCW to OCW-ART (2026-11-15)

Until 2026-11-15 the art project lived in OCW (`art/`, `scripts/art-collect.sh`,
`make art-*`), with its archive in OCW's `art/build-history/` (until
2026-11-14 `artwork/build-history/`) and the timer installed from OCW. On
2026-11-15 the timer was stopped, the archive moved on the same file system
into OCW-ART's `build-history/`, OCW's `art/` was removed, and the timer was
installed from OCW-ART. OCW's `make art-*` targets only print where they
went. Days 1–4 (videos, zips, `SHA256SUMS`, `index.md`) were copied to
OCW-ART's release with matching SHA-256; OCW's release still has them and
the README's product images (`world-*.jpg`, `readme-*.png`), which stay.
The restructure of v2.0 moved `collect.sh` to `bin/collect.sh`; the timer
was reinstalled (`make install-timer`) and `make timer-status` shows
`ExecStart=…/OCW-ART/bin/collect.sh`.

Another user (the coordinator's move to a new user on deb): clone OCW-ART
next to OCW (`~/src/OCW-ART` next to `~/src/OCW`) with
`GIT_LFS_SKIP_SMUDGE=1` (the media come by copy, not by download, §2.8),
copy the git-ignored and LFS media of `build-history/` into it (OCW's
`scripts/migrate-user.sh` and `docs/MIGRATE-DEB-USER.md` do it), then
`make deps` and `make install-timer` there.

### 5.3 The README (decided by the user 2026-11-15)

"A nice overview (visually) over the project, the evolution and the build
days. Link the images and videos." `README.md` is generated by
`diary.py readme` (`make readme`; `make publish` runs it after the gallery)
from:

- `docs/readme/README.template.md`: the hand-written parts (the idea, how it
  is made with a diagram, the layout, the commands, the licences and
  credits) with the slots `{{hero}}`, `{{totals}}`, `{{evolution}}` and
  `{{days}}`;
- `docs/readme/evolution.toml`: "How the game grew", hand-picked pictures
  with one-line captions (day 1's capsules on a green field, Liechtenstein,
  the Black Forest, Tenerife, the unicorn, seasons, weather, the browser,
  vegetation);
- per day, newest first: the title and tagline of `days/DAY.toml`, four
  pictures (the hero, then one still per chapter spread over the story,
  else pictures spread over the day), the day video, the day zip, the
  gallery, and the numbers of the journal (commits, merges, the spec
  versions from the features log, pictures, videos, tokens, the music
  style).

Pictures are the site's thumbnails (320 px; the hero one web copy; since
2026-11-30 on the art site, §6.4, before on GitHub Pages), each linking to
its place on the day's page (`#N`). Videos are poster thumbnails linking to
the video files on the files server, since github.com does not play
embedded videos. Every day lists its data: the day script, the journal
files, its pictures and videos on the files server and its gallery zip.
Only pictures the built site holds are used, and file links only for files
that are published (`MANIFEST.tsv`; with `publish_target = "github"` the
release's assets), so no link is dead once the site is published. The page itself
stays small (about 20 kB of Markdown, about 2 MB of thumbnails). The text is
masked and checked before it is written, and `check-masked` checks
`README.md` too (which is why its clone URLs are HTTPS: `git@github.com` looks
like an e-mail address).

## 6. The gallery (decided by the user 2026-11-15)

"I miss seeing the actual photos and videos": a static web site shows the
whole archive, day by day – since 2026-11-30 the art project's own site on
OCW's deploy server, **<https://ocw-art.newk.it/>** (§6.4); before at
<https://newkit.github.io/OCW-ART/> (GitHub Pages of OCW-ART, which still
serves its last copy).

- **Start page:** one card per day, newest first: the hero picture (the day
  script's `hero`, else the middle picture of the day), day number and date,
  the day's title, the number of pictures, videos and commits, and links to
  the day's gallery and video. At the top, the whole diary video and the
  release.
- **Day page:** a thumbnail grid of every picture and a poster frame of
  every video (with a play mark and the clip's length), in time order, with
  the time, the caption (the file name as words) and, for the shots the day
  video uses, "In the video: chapter – note". Clicking opens the web copy
  in a lightbox with previous / next (buttons, arrow keys, swipe), `Esc`,
  and a deep link (`#N`). Every item links to its full-size source: the day
  zip on the release (and the file name in it), for videos the day video.
  Until the day is published (no zip, no day video yet) the links say so.
  Without JavaScript every thumbnail still links to its web copy.
- **Not on Pages:** the raw MP4s and full-size originals (they are in the
  day zips and LFS), the audio.
- **Text:** captions, titles and notes are masked (§2.5) and every page is
  checked with the mask rules before the site is replaced; a file whose
  name holds a private pattern is left out. The pictures themselves are
  public already (day zips).
- **Footer:** the art project's licence (code MIT OR Apache-2.0) and "©
  OpenStreetMap contributors" (ODbL) for the map and world renders, as on
  the release.

### 6.1 Build

`diary.py gallery build` (`make gallery`; `make gallery-preview` serves it on
`http://127.0.0.1:8000/`) writes `build-history/.work/gallery/`:

- `cache/DAY/t/` thumbnails (320 px wide, JPEG `-q:v 4`, about 10 KB),
  `cache/DAY/w1280/` web copies (1280 px, `-q:v 3`, about 100 KB) and, when
  the budget needs them, `cache/DAY/w960/` (960 px, `-q:v 6`, about 45 KB);
  never scaled up. A video's poster is its frame at 40 % of its length.
  `cache/manifest.json` keys every source on its size and mtime: a run only
  makes what is new or changed (the first build of days 1–5, 2,239 items,
  took 2 minutes; an unchanged rebuild 2 seconds). One ffmpeg run makes
  both sizes; at most 4 ffmpeg processes at once (default 3, the collector
  2), under `nice` and idle I/O. A file ffmpeg cannot read gets "no
  preview" and is listed, the build goes on.
- `site/`: the pages from `site/page.html`, `gallery.css`, `gallery.js` and
  hard links to the cache. It is built in `site.new` and swapped in only
  when the mask check and the size guard pass.
- Tools: ffmpeg only (no Pillow, no other dependency).

### 6.2 Hosting: Pages from the release, no media in git

`diary.py gallery publish` (`make gallery-publish`; `make publish` runs it
after the day's publish):

1. builds the site;
2. uploads to the release `build-history`: `gallery-pages.zip` (the pages,
   CSS, JS, logo; small, every time) and one `gallery-YYYY-MM-DD.zip` per
   day with its thumbnails and web copies, only when they changed (a digest
   per day in `.work/gallery/published.json`) or are missing on the release;
3. starts the workflow `.github/workflows/gallery.yml` (`gh workflow run`),
   which downloads the `gallery-*.zip` assets, unpacks them and deploys them
   with `actions/upload-pages-artifact` and `actions/deploy-pages`
   (`--wait` follows it). `make gallery-deploy` only redeploys.

Why this way: the media stay out of git completely (no `gh-pages` branch,
whose objects every clone would fetch and whose force-pushed history would
still grow on GitHub). The site is built where the media are (the dev
machine), incrementally, including the current day before it has a day zip.
A build on the runner from the day zips would download 2–3 GB per deploy
(1.4 GB for day 4 alone) and make every thumbnail again. The workflow uses
no checkout, so it costs no LFS bandwidth (§2.8). Pages is set to "GitHub
Actions" as its source (`gh api -X POST repos/newkit/OCW-ART/pages -f
build_type=workflow`, once).

The hourly collector refreshes the local gallery but does not publish it:
an hourly upload of the day's zip (50–70 MB) and a redeploy would cost more
than it gives. The end-of-day publish refreshes it.

### 6.3 The size budget

Pages allows 1 GB per site. `--max-mb` (default 900, `MAX_MB=…`; at most 999)
is the budget of the whole site. Days 1–5 take 243 MB (about 50–70 MB a day
at full size), so the budget lasts about 10 more days at full size. Then:

1. While the site fits, every day is **full** (thumbnails and 1280 px copies).
2. When it does not, the oldest day steps down to **reduced** (960 px
   copies, about half the bytes), then the next oldest, until it fits.
3. When every day is reduced and it still does not fit, the oldest day steps
   down to **thumbnails only** (the lightbox shows the thumbnail and links
   to the day zip), then the next oldest. The newest day stays full the
   longest.
4. When even thumbnails only do not fit, the build stops with a message
   (raise `--max-mb` up to 999, or thin the thumbnails out: a later decision).

A stepped-down day says so on its page. The plan is computed fresh on every
build from the real file sizes, so the tiers move as days are added. The
plan keeps room for the pages (HTML); when the built pages turn out bigger
than that (about 0.7 KB per item, 9.7 MB for 18 days), it is planned again
with their real size, so one more old day steps down instead of the build
failing (2026-11-29: "901 MB is over the budget of 900 MB"). The
workflow refuses to deploy a site of 1 GB or more.

### 6.4 The site and the files on the deploy server (decided by the user 2026-11-30)

"Move all artwork and files to ocw-files. Make sure nothing gets lost.
Update the readme and everything else. Leave the ocw-art readme file linking
the new file locations. Create a standalone site for the artproject served
on ocw-art.newk.it." OCW's deploy server (OCW spec 11.6) serves both; OCW's
kit sends them (`scripts/deploy-server.sh art-sync MACHINE`), its Caddy
configuration is part of the kit.

**The files**, <https://ocw-files.newk.it/art/> (OCW's `files_domain`, folder `art/`):

| Folder | What | Cache |
|---|---|---|
| `days/` | the day zips (`ocw-build-history-DAY.zip`, day 18 also `-videos.zip`), `index.md` | a day |
| `videos/` | the day videos and the whole diary, `ocw-build-diary.mp4` | a day; the diary 5 min |
| `gallery/` | the gallery zips (thumbnails and web copies of a day; `gallery-pages.zip`) | a day |
| `media/DAY/` | every published picture, video and sound of the day, full size | a day |
| `MANIFEST.tsv` | every file: size, SHA-256, source (`release`, `lfs`, `local`), URL | 5 min |

Each folder has its `SHA256SUMS` (`media/` one for all and one per day) and
a plain `index.html` (name, size, SHA-256; no script). Byte ranges work
(video seeking, resumed downloads).

**The site**, <https://ocw-art.newk.it/> (OCW's `art_domain`): the gallery of §6, built
by `diary.py gallery build` into `build-history/.work/gallery/site/`, with

- a **home page**: what the diary is, the whole diary video (playing from
  the files server, the newest hero as its poster), one card per day;
- a **page per day**: its video, its pictures and video posters in time
  order with the lightbox – a clip plays in the lightbox, every item links
  its full-size file –, its journal (`journal.md` rendered, without the
  media table; the tracked files link to GitHub), the day zip, the videos
  zip, the gallery zip and the day's folder on the files server.

Thumbnails and web copies are part of the site; the full-size pictures,
videos and zips load from the files server. No cookies, no tracking, no
fonts, scripts or styles from other sites: Caddy sends a
Content-Security-Policy that allows only the site itself and the files
server. It works on phones (the layout is one column below 420 px, the
tables of the journal scroll sideways). There is no size budget on the
server: every day has its full web copies (`--max-mb` is for Pages).

**Privacy (binding):** only what passed the check goes out. A day is
published when its day zip is in `SHA256SUMS` – after its end-of-day
privacy check (CLAUDE.md of OCW: no whole-desktop captures, no addresses,
user names or home paths, made-up rider names only). The plan takes the
media of those days only, never a withheld file (`withheld.txt`; they stay
in `build-history/.withheld/` on the dev machine and nowhere else), never
a file whose name holds a private pattern; the site shows those days only
(today's pictures wait for the day's publish; `OCW_ART_SITE_ALL_DAYS=1`
shows every day in a local preview). The user's own photos are withheld and
stay out.

**Publishing:** `publish_target` in `ocw-art.toml` (default `"server"`;
`"github"` is the former way), `files_base_url`, `site_base_url` and
`deploy_machine` (OCW's machine entry, default `ocw`), each with a
commented example in `ocw-art.example.toml`. `diary.py publish DAY` makes
the day zip (no 2 GB split on the server), writes `SHA256SUMS`, then
`diary.py stage` (the plan `build-history/.work/server/publish.json` and
`MANIFEST.tsv`) and `art-sync --files`; `diary.py gallery publish` builds
the site, the gallery zips, stages and sends files and site; `diary.py sync`
(`make sync`) resumes. art-sync checks every file here against the plan,
sends it with rsync (resumable), checks it on the server by SHA-256
(deletes a bad one, so the next run sends it again) and writes the folder's
`SHA256SUMS` and index last.

**The move (2026-11-30):** first everything was copied, then checked:

- the release's 63 assets (13.1 GB: 20 day zips, 21 gallery zips, 20
  videos, `index.md`, `SHA256SUMS`) – the local copies matched the
  release's sizes and its `SHA256SUMS`, the gallery zips were downloaded
  with `gh release download`;
- the 12,775 files in Git LFS (12,737 objects, every one in the current
  tree; the local files matched their oids, which are their SHA-256) and the
  4,404 media of days 18 and 19 that the budget had kept out of LFS;
- on the server, every file by SHA-256 against the plan; samples over HTTPS.

The source of each file is in `MANIFEST.tsv`. The dev machine keeps its
archive as the second copy (the server's backup leaves the art files out).

**Next step, the user's decision (not done):** after checking the site,
GitHub's copies can go. The release assets: `gh release delete-asset
build-history NAME -R newkit/OCW-ART --yes` per asset (or `gh release
delete build-history -R newkit/OCW-ART --yes`); Pages: `gh api -X DELETE
repos/newkit/OCW-ART/pages`. Git LFS storage is freed only by deleting
the repository and creating it again (GitHub keeps every pushed LFS
object): keep a full mirror first (`git clone --mirror
https://github.com/newkit/OCW-ART.git OCW-ART-mirror.git`), then remove
the media from the history in a fresh clone with `git filter-repo
--invert-paths --path-regex
'^build-history/[0-9]{4}-[0-9]{2}-[0-9]{2}/[^/]+\.(png|jpe?g|webp|mp4|webm|mkv)$'`
(the pointers go, nothing becomes a plain blob; then drop the media lines
of `.gitattributes` and the `lfs-days` block of `.gitignore`), `gh repo
delete newkit/OCW-ART --yes`, `gh repo create newkit/OCW-ART --public`,
`git push --mirror` from the cleaned clone (the release and its tag go with
the old repository: the files are on the server), and on the dev machine a
fresh clone with the archive's untracked files moved over.

## 7. Future elements (ideas, not built yet)

- A narrator voice (local TTS, e.g. Piper) reading the captions.
- Per-commit "diff art": lines added/removed as a growing skyline.
- A map of Liechtenstein (and later worlds) lighting up the roads ridden so far.
- Test results as a heartbeat line (passes per run over the day).
- Chapter music stingers per theme (night shift, release day).
- An auto-drafted day script from the journal, for a human to polish.
