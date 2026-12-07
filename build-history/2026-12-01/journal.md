# OCW build diary – day 21, 2026-12-01

91 commits (34 merges), +25665 / −2826 lines, 1656 images, 29 videos, 1 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:04 | `3c809ef3` | Built: test gaps T3, T4 (dashboard), T7, T8 – free-ride scenarios on real roads, fix commits without a rider-layer test on the dashboard, whole rides, every setting through a restart (spec 11.4.3, v7.73) |
| 00:08 | `91999a98` | Spec 11.4.3: T2 and T6 built (v7.76) – Built paragraph, matrix rows, Appendix C; the desktop's Stop rows wait for the virtual trainer's thread |
| 00:27 | `cfee993f` | cargo fmt of the 11.4.2 S1 – S4 code and the shared netsim |
| 00:47 | `2852fc03` | Remote-parity harness and wire completeness built: every per-rider attribute checked from the other rider's screen, no look field forgotten on the wire (spec 11.4.3 T1, T5, v7.76) |
| 00:49 | `c2f1c3da` (merge) | Merge origin/main into the 11.4.2 S1 – S4 branch (version row renumbered to v7.76) |
| 02:32 | `5cf5ea02` | Release 0.2.9 |
| 02:35 | `e9db58da` | Spec 7.77: the junction fix's row points to 2.2.1 *Fixed (v7.77)* (renumbered from 7.75 at the merge) |
| 04:55 | `7a0b0914` | CLAUDE.md: Win11Builder only for release builds and one Windows test run per merge; feature agents use marge, leela and the Mac and cancel their queued tasks (user, 2026-12-01) |
| 05:00 | `54e55316` | Traffic moves into the World menu and the heart-rate sensor under Trainer; world downloads: auto up to 250 MB, one old version kept, GitHub fallback, full files log (spec 3.4.2 Q1, 4.7.1 Q1-Q4, Q11, v7.78) |
| 05:00 | `e32ab314` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a2b571d48142b7f90 |
| 05:08 | `4f87f762` | README: the latest release is v0.2.9 |
| 05:08 | `cc34fc90` | Scenes: menu-accessibility steps to Accessibility again (Display's row 3 since Traffic moved to World; spec 3.4.2 Q1) |
| 05:15 | `a35db37f` | Desktop and browser menu tests step to Weather as World's fourth row and to Hills past About this world (spec 3.4.2 Q1); the browser's World page has Traffic |
| 05:22 | `2f0f733f` (merge) | Merge agent/rider-lights: bike lights for every rider (spec 7.78) |
| 05:22 | `31af03b1` (merge) | Merge climbing-next-to-distance: elevation gain next to the distance (spec 7.79) |
| 05:23 | `973d1723` (merge) | Merge T1+T5 (remote parity, wire completeness) (spec 7.80) |
| 05:31 | `f500337c` (merge) | Merge T2+T6 (input to effect table, menu and console walk) (spec 7.81) |
| 05:32 | `33791f30` (merge) | Merge T3/T4/T7/T8 (free-ride scenarios, fix-commit panel, whole rides, every setting) (spec 7.82) |
| 05:33 | `03831254` (merge) | Merge smoothness tests S1-S4 (spec 7.83) |
| 05:33 | `3f893e88` (merge) | Merge smooth network motion 6.2.1 N1-N5 (spec 7.84) |
| 05:48 | `5af23df2` | test-web-touch: the menu walk to World -> Traffic and Trainer -> Heart-rate sensor starts on the top page's first page and waits for each page (spec 3.4.2 Q1) |
| 05:49 | `577a329d` | T8 every-setting tests: account.server (from 9.2 H3) gets "off", a value it accepts |
| 05:55 | `0fcc7041` | Smoothness goal tests after 6.2.1 N1-N5: the impairment goal runs, two stay ignored |
| 05:55 | `498e0893` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a2b571d48142b7f90 |
| 06:03 | `9b1abc34` | Scenes: menu-settings and menu-settings-display reach Settings (sixth top item) and Display (fifth Settings item) again |
| 06:18 | `5b2e6c8a` | Home page: Create an account links to the sign-up page when accounts are on (9.2 H1) |
| 06:26 | `faa1c9ae` | Spec: this branch's row is 7.79 (main took 7.78) |
| 06:26 | `045fef3d` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a2b571d48142b7f90 |
| 06:44 | `2b4e2144` | Accounts: the account page with web sessions, the Log in page and Create an account (9.2 H6) |
| 06:45 | `c1d572bd` | Spec 7.79: the account page with web sessions and one Log in page for every sign-in (9.2 H6, the user's decisions of 2026-12-01); deploy README |
| 06:47 | `c259c0d6` | Apps: one generic "Sign in" that opens the account server's own sign-in page; signed in, "Manage account" (spec 7.78, 9.1.1, 9.2 H3) |
| 06:47 | `013d1e76` (merge) | Merge origin/main into the generic sign-in branch (spec row renumbered to 7.79) |
| 08:03 | `1a311abf` (merge) | Merge origin/main (home page sign-up link, spec 7.78) into the merge train; the train's rows renumbered 7.79 – 7.85 |
| 08:11 | `aa5ddb23` (merge) | Merge the menu layout (Traffic under World, heart-rate sensor under Trainer) and the world-download decisions (spec 3.4.2 Q1, 4.7.1 Q1-Q4, Q11, v7.86) |
| 08:12 | `8a41d883` (merge) | Merge the H6 account page: web sessions (migration 0008), one Log in page for every sign-in, Create an account (spec 9.2 H6, v7.87) |
| 08:12 | `0e1e7934` (merge) | Merge the apps' generic sign-in: one "Sign in" row opens the account server's sign-in page, "Manage account" its account page (spec 9.1.1, 9.2 H3, v7.88) |
| 10:11 | `17f0e91b` | A pad button bound to any action works like its key; the browser's menu leaves out Riders and Strava (spec 3.2.5, 11.4.3 T2/T6, v7.89) |
| 10:12 | `ba980e3d` (merge) | Merge the pad bindings fix: a bound pad button works like its key (Camera, Unicorn mode, Video, Fullscreen, Restart); the browser's menu leaves out Riders and Strava (spec 3.2.5, 11.4.3 T2/T6, v7.89) |
| 10:34 | `9b473c55` | Camera with the right stick: orbit, zoom, reset and the spring back for every device (spec 3.2.6 C1-C7, v7.89) |
| 11:07 | `8ae7997d` | A new rider starts on the folding bike with 1,000 hearts, and what they buy is kept in the account (spec 4E, 4O, 9.2, v7.89) |
| 11:15 | `68021d05` | Renumber to v7.90 after main's v7.89; the second desktop app calls the module's app() |
| 11:15 | `edb12f7e` (merge) | Merge origin/main into the new-rider start branch (v7.90 after main's v7.89) |
| 11:17 | `fe60d444` (merge) | Merge main (the pad bindings fix) into the right-stick camera: the bindable reset feeds the eased reset, mute voices keeps Select held 1 s; the camera's spec row is v7.90 |
| 11:20 | `8da20e72` | Keep the wall's order (the folding bike on a new rider's stand); tests for saved riders on the road bike, the ANT speed on the folding wheel |
| 11:21 | `d0d4368c` (merge) | Merge the right-stick camera: the gamepad's right stick orbits, LB + stick zooms, R3 resets, the camera springs back behind the rider; every device orbits, zooms and resets it (spec 3.2.6 C1-C7, v7.90) |
| 11:47 | `388df208` | test-web-account: the second client's sign-in waits for the server's page while the browser navigates |
| 12:03 | `a76f7d35` | The account page's Workshop and Dressing room open the browser app's workshop and changing corner signed in, around a read-only summary (spec 9.2.1 P5/P6, v7.90) |
| 12:34 | `451d112f` (merge) | Merge the account page's Workshop and Dressing room into the browser app signed in (spec 9.2.1 P5/P6, v7.91) |
| 12:48 | `6ca3a03f` | Renumber to v7.91 after main's v7.90 |
| 12:48 | `11a49519` (merge) | Merge origin/main (the right-stick camera, v7.90) into the new-rider start branch (v7.91) |
| 13:04 | `e98b0cf2` | Renumber to v7.92 after main's v7.91 |
| 13:05 | `113025fb` (merge) | Merge origin/main (the account page's workshop, v7.91) into the new-rider start branch (v7.92) |
| 13:05 | `e8ca049b` (merge) | Merge a new rider's start: the folding bike and 1,000 hearts, and what they buy kept in the account (spec 4E, 4O, 9.2, v7.92) |
| 13:32 | `ebe1a577` | The account site in four pages: Overview with Download OCW, Profile with one Save changes, Sign-in & security, Your data (spec 9.2 H6, v7.93) |
| 14:22 | `a5498929` | Home page: Andorra shown with its mountains – riders below Grau Roig, snowy ridges behind (spec 9.2 H1, v7.93) |
| 14:22 | `40b5b533` (merge) | Merge the home page's new Andorra picture: riders below Grau Roig, snowy ridges behind (spec 9.2 H1, v7.93) |
| 14:51 | `7e5cc075` (merge) | Merge the account site in four pages: Overview with Download OCW, Profile with one Save changes, Sign-in & security, Your data (spec 9.2 H6, v7.94) |
| 15:17 | `a065c16a` | Portrait wire types: look hash, worker job and upload, portrait state (spec 9.2.1 P1 – P4, start) |
| 15:45 | `cec94646` | Rider revisions with ETag / If-Match and the field-wise merge; the portrait's drawing, queue, worker hand-over, storage and the account page (spec 9.2.1 P2 – P4) |
| 16:15 | `9b7f325d` (merge) | Merge the unmerged newk.it kit branch (spec 14 Phase 8, 8E) into the dressing-room work |
| 16:22 | `6c5b67f3` | The rider's portrait scene and the portrait worker: ocw_render::portrait, ocw-portrait, portrait / --portrait (spec 9.2.1 P1, P4 worker) |
| 16:25 | `01c9ccd4` (merge) | Merge branch 'worktree-agent-aefb9233657d0f437' into worktree-agent-a2c9de639d87fa73c |
| 16:31 | `6dd6d890` | Spec 9.2.1: P1 – P4 built – the portrait rendered on the deploy server, its drawing, the rider's revisions and merge (v7.95) |
| 16:39 | `dc6caacc` | Dressing room: the character editor and the kit on the body – tabs, region clicks, jersey colours and designs with the newk.it kit, socks colours, glasses lenses (spec 14 Phase 4, 4C Dressing room, v7.95) |
| 16:48 | `5b84bca5` | Fix: the portrait drawing with the helmet overflowed (signed coordinates); the account page test fetches it (spec 9.2.1 P2) |
| 16:51 | `fbf08555` | Dressing room: test fixes (wire field count, parity row, menu row), the jersey's colour row label, the open slot's mark |
| 17:15 | `81d22b8c` (merge) | Merge the rider's portrait – rendered on the deploy server, drawn until then – and rider revisions merged field by field (spec 9.2.1 P1 – P4, v7.95) |
| 17:40 | `ca32d187` | Dressing room: the tabs stay while the camera moves; the browser test waits for the dressing room's answer |
| 18:19 | `2b414cc6` | Fix: the portrait worker found no Vulkan adapter on the deploy server – Debian 13's lavapipe ICD is lvp_icd.json (spec 9.2.1 P4) |
| 18:49 | `593fd1bf` | Echo test page: the server test keeps the server's own Echo rider, hears the Echo bot at full volume in the middle wherever it stands and lets it hear the own voice at any distance; voice.echo-test-fake is a User command (spec 7.1.14) |
| 18:59 | `add6d4c0` (merge) | Merge the echo test page (spec 7.1.14, v7.96; was v7.33 on its branch) |
| 18:59 | `740a1446` (merge) | Merge: the desktop app stays in the foreground across its restarts (spec 3.2 Launch and restart, v7.97; was v7.36 on its branch) |
| 19:00 | `05f18434` (merge) | Merge: live and simulated aircraft in one sky (spec 14 Phase 18 Q13 (c), 18C, v7.98; was v7.14 on its branch) |
| 19:09 | `cb21add4` (merge) | Merge main (the rider's portrait and revisions, 9.2.1 P1 – P4) into the dressing room; its row renumbered 7.96, the lens in the rider's merge parts and the portrait's look keys |
| 19:15 | `31158126` | Merge fixes: the echo test's action and page in main's input-effect table and menu walk (spec 11.4.3 T2/T6), 22 actions, the air mix test's Flight with main's model field, rustfmt |
| 19:21 | `6e83b32f` | Fix after the merge: the portrait's rider model takes the newk.it kit's name argument (none in the portrait) |
| 19:53 | `31f650b3` | Echo test page after the merge: the server test keeps its Echo rider when the first call's notice re-applies the settings; test-echo-server.sh reads this run's room and the latest Echo rider (spec 7.1.14) |
| 20:01 | `902f437e` | rustfmt: the echo page's Echo rider test |
| 20:18 | `2f182afe` | Workshop and dressing room: no ride HUD (scene and page), the picker below the rider on an upright phone, taps of a real finger, window.ocw.workshop() and phone touch checks (spec 14 Phase 4, 4C, v7.96) |
| 20:25 | `d666f5a4` | Workshop gestures test: the long press at 0.6 s |
| 20:56 | `a966139d` | Dressing room upright: the tabs over the mirror, a tap on the scene's own buttons is theirs (not the body's behind them) |
| 20:57 | `8bd50799` | Workshop UI fonts by the smaller side of the window (upright phones: no giant text, the hearts clear of the account button) |
| 21:45 | `b99f642d` | Desktop echo test: unit tests never open a real audio device |
| 21:45 | `533a499c` | Spec: the three merged rows renumbered 7.97 – 7.99 (main's dressing room took 7.96) |
| 21:46 | `91e4e8e1` (merge) | Merge main (dressing room and the kit, v7.96) into merge/old3: the three merged rows are 7.97 – 7.99 |
| 22:22 | `7a9cded0` | Scenes: save the three unicorn-over-the-Hornisgrinde scenes from 2026-11-26 |
| 22:55 | `df1aabd2` | Spec: fictional race and brand names that hint at the originals (Phase 4 Q37); planned 4P – workshop and dressing room decorated, the black wall closed, the rider's photo wall (v8.00) |
| 23:08 | `3480e7c5` | Workshop posters: each rider starts with a seeded set of 3 posters of their own and earns more through the game, reflecting events ridden and products bought (Phase 4 Q38, 4P; v8.01) |
| 23:12 | `ad750643` | The photo wall picks its photos automatically and hangs them like a pin board – tilted, some overlapping (Phase 4 Q39, 4P; v8.02) |
| 23:13 | `eaff0d99` | Photos showing other riders may hang on a rider's photo wall (Phase 4 Q40, 4P; v8.03) |
| 23:14 | `b961ac06` | The photo wall's pictures are kept in the rider's account as small copies, so every device shows the same wall (Phase 4 Q41, 4P; v8.04) |

## Builds and build servers

239 build/test runs on the build machines, 51.2 h in total, 13 failed; 1438 server samples; cargo compiled 10631 crates in 6.0 h, 9.4 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 21 | 19.3 | 1.8 | 1505 | 7.5 | 9 | 99% |
| leela | 65 | 9.8 | 1.8 | 2253 | 0.0 | 0 | 100% |
| macos | 15 | 2.4 | 0.8 | 1542 | 0.0 | 1 | 100% |
| marge | 138 | 19.6 | 1.6 | 5331 | 1.9 | 3 | 99% |

Failed runs:

- 00:09 marge: `make test-web-touch` (exit 2, log `build-log/000902-marge-1123963.log`)
- 02:33 marge: `scripts/release-linux.sh ~/ocw-release-0.2.9 && cd ~/ocw-release-0.2.9 && sha256` (exit 1, log `build-log/023313-marge-1685962.log`)
- 02:38 marge: `scripts/release-linux.sh ~/ocw-release-0.2.9 && cd ~/ocw-release-0.2.9 && sha256` (exit 1, log `build-log/023817-marge-1698479.log`)
- 05:55 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul` (exit 101, log `build-log/055518-Win11Builder-2286845.log`)
- 07:44 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "FAILED|pani` (exit 255, log `build-log/074410-Win11Builder-2686390.log`)
- 09:47 macos: `cargo fmt --all -- --check` (exit 1, log `build-log/094733-macos-3204419.log`)
- 12:06 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "test result` (exit 255, log `build-log/120637-Win11Builder-3677689.log`)
- 17:40 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "FAILED|pani` (exit 255, log `build-log/174022-Win11Builder-851719.log`)
- 19:15 Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul` (exit 101, log `build-log/191536-Win11Builder-1273895.log`)
- 20:33 Win11Builder: `New-Item -ItemType Directory -Force test-output | Out-Null; cargo test --workspa` (exit 101, log `build-log/203312-Win11Builder-1554757.log`)
- 20:48 Win11Builder: `Set-Location B:\src\OCW-merge-old3; foreach ($i in 1,2) { & target\debug\deps\oc` (exit 5, log `build-log/204807-Win11Builder-1592764.log`)
- 20:49 Win11Builder: `Set-Location B:\src\OCW-merge-old3; & target\debug\deps\ocw_desktop-616e246c1b58` (exit 5, log `build-log/204934-Win11Builder-1596466.log`)
- 20:53 Win11Builder: `cargo test -p ocw-desktop --bin ocw-desktop *> target\win-desktop.log; "first ex` (exit 101, log `build-log/205325-Win11Builder-1606403.log`)

Longest runs:

- 230 min on Win11Builder: `cargo test --workspace --no-fail-fast *> $env:TEMP\ocw-test2.log; "test rc=$LAST`
- 140 min on Win11Builder: `cargo build --release -p ocw-desktop -p ocw-studio -p ocw-server -p world-builde`
- 109 min on Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "^test resul`
- 78 min on Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "test result`
- 77 min on Win11Builder: `cargo test --workspace --no-fail-fast 2>&1 | Select-String -Pattern "FAILED|pani`

## Token usage

1.42 B tokens in 4,682 model messages (output 2.5 M, cache reads 1.39 B, cache writes 24.9 M, uncached input 10 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 1.12 B | 2.1 M | 3,544 |
| Riders & bikes | 148.9 M | 165 k | 430 |
| UI & menus | 65.9 M | 126 k | 336 |
| Build, release & infra | 45.5 M | 54 k | 162 |
| Planning & spec | 38.6 M | 118 k | 210 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Opus: full dressing room (editor, kit) | Other | 215.0 M | 240 k |
| agent: Opus: account portrait 9.2.1 P1-P4 | Other | 148.6 M | 243 k |
| agent: Opus: new-rider defaults + saved items | Riders & bikes | 112.1 M | 144 k |
| agent: Opus: right-stick camera C1–C7 | Other | 93.5 M | 203 k |
| agent: Opus: workshop/dressing room phone fixes | Other | 88.6 M | 213 k |
| agent: Opus: workshop from account page (P5+P6) | Other | 64.4 M | 124 k |
| agent: Portrait scene and worker app | Other | 58.7 M | 117 k |
| agent: Opus: accounts H6 account page | Other | 53.4 M | 172 k |
| agent: Opus: record answers + menu layout | UI & menus | 50.4 M | 95 k |
| agent: Opus: merge 3 forgotten branches | Other | 49.9 M | 99 k |
| coordination: accept proposals and start all (s1-4,N1-5,T1-8) | Other | 47.0 M | 25 k |
| agent: Opus: smooth netcode N1–N5 | Other | 37.5 M | 24 k |
| agent: Opus: Gobold brand font everywhere | Other | 34.0 M | 130 k |
| agent: Opus: merge H3 + start release 0.2.9 | Build, release & infra | 31.2 M | 46 k |
| agent: Opus: account page download + one save | Other | 30.4 M | 110 k |
| coordination: make the default bike for a new rider the foldable bike. give him 1000 hearts as… | Riders & bikes | 30.1 M | 11 k |
| coordination: why does one have to be 16 to create a n account? | Other | 25.8 M | 15 k |
| agent: Opus: merge train of finished branches | Other | 24.0 M | 64 k |
| agent: Opus: generic in-game sign-in | Other | 19.1 M | 71 k |
| agent: Opus: fix pad bindings + browser rows | Planning & spec | 18.8 M | 55 k |
| coordination: yes | Other | 15.9 M | 11 k |
| agent: Opus: day 20 video + publish | Other | 15.1 M | 38 k |
| agent: Opus: smoothness tests S1–S4 | Other | 14.5 M | 17 k |
| agent: Opus: merge menu, H6, generic sign-in | UI & menus | 11.0 M | 29 k |
| coordination: i miss the character editor in the dressing room, that should go there. i miss c… | Planning & spec | 10.8 M | 22 k |
| agent: Opus: representative Andorra picture | Other | 9.8 M | 32 k |
| agent: Opus: test gaps T3,T4,T7,T8 | Other | 9.1 M | 9 k |
| coordination: the in game function should be generic sign in and use the dign in fuction of oc… | Other | 7.7 M | 6 k |
| agent: Opus: test gaps T1+T5 (parity, wire) | Other | 7.2 M | 9 k |
| coordination: also delete the obsolete win build tasks where the agent has finished already | Build, release & infra | 5.7 M | 3 k |
| coordination: which are the leftover buildprocesses on win11builder? | Build, release & infra | 4.8 M | 2 k |
| coordination: what about adding the workshop via browser app into the logged in page? | Planning & spec | 4.6 M | 3 k |
| coordination: Daily deploy-server watch (memory deploy-server-watch, until 2026-12-06): check … | UI & menus | 4.6 M | 2 k |
| coordination: resteucture the account site in a reasonable way | Other | 4.1 M | 6 k |
| coordination: use a more representive image for the Andorra map on the website | Other | 4.0 M | 10 k |
| agent: Opus: fix remote riders' bike lights | Riders & bikes | 3.9 M | 4 k |
| coordination: whats still running? | Other | 3.5 M | 3 k |
| coordination: @"~/.claude/uploads/e04e9dc8-43c6-409c-a780-31815783e9fa/b8546c44-gob… | Other | 3.4 M | 6 k |
| coordination: link the latest release for download in the account site. insteadt of having mul… | Build, release & infra | 2.9 M | 2 k |
| coordination: the workflow on the homepage should be Login -> new formular: enter email and pa… | Other | 2.6 M | 2 k |

## CO2 footprint (estimate)

**≈ 29 kg CO2e (3.5–190)** – about as much as charging a phone 4,440 times. 76 kWh (13–424). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 72 | 27 | 2.7–187 |
| Build machines and coordinator | 4.5 | 1.6 | 0.82–3.0 |
| **Total** | 76 | 29 | 3.5–190 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 11.8 busy | 1.5 | 0.53 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 7.6 busy | 0.57 | 0.20 |
| macos | 2.1 busy | 0.063 | 0.022 |
| marge | 11.7 busy | 1.8 | 0.60 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 21 (2.0–147) |
| Riders & bikes | 2.6 (0.19–19) |
| UI & menus | 1.5 (0.21–9.5) |
| Build, release & infra | 1.0 (0.13–6.4) |
| Planning & spec | 0.87 (0.11–5.5) |

## Prompts

41 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 04:38 | which are the leftover buildprocesses on win11builder? |
| 04:40 | whats with the branch q30-kit-tiles-mockup? i see its idle since 14 days |
| 04:42 | yes, delete it |
| 04:43 | also delete the obsolete win build tasks where the agent has finished already |
| 04:45 | yes, delete the 95 obsolete branches |
| 04:54 | do all the queued tasks have to run on win11builder? |
| 04:55 | yes |
| 06:13 | where to set the db backup key? whats the db passwd? |
| 06:15 | is there a blocker for enaböing the login on the homepage? |
| 06:16 | yes |
| 06:17 | the in game function should be generic sign in and use the dign in fuction of ocw.newk.it. there it can be chosen if either via email, googl |
| 06:32 | the workflow on the homepage should be Login -> new formular: enter email and password. button there: no account? create. new dialog: use em |
| 06:34 | i thought once created an account through google he could sign in with his google email address? |
| 06:35 | a |
| 06:37 | why does one have to be 16 to create a n account? |
| 10:32 | h6 status? |
| 10:33 | sign in works, with email and with google 🥰 |
| 10:38 | what about adding the workshop via browser app into the logged in page? |
| 10:41 | make the default bike for a new rider the foldable bike. give him 1000 hearts as a start. save the items he buys and has in his account. |
| 13:14 | link the latest release for download in the account site. insteadt of having multiple save buttons in there, reduce it to one, saving all ch |
| 13:15 | resteucture the account site in a reasonable way |
| 14:02 | use a more representive image for the Andorra map on the website |
| 16:13 | i miss the character editor in the dressing room, that should go there. i miss changing socks and colors. jerseys and colors, also special j |
| 22:21 | save the unicorn scenes by adding them to the scenes list |
| 22:22 | whats still running? |
| 22:23 | how do the unicorn scenes look in code? how are they teiggered? |
| 22:49 | planning: also one wall of the workshop room is entirely black. create fiktive artwork such as advertisement for bikes, bike parts, ride eve |
| 22:49 | addon: decorate the entire workshop and dressing room, not only that one wall |
| 22:51 | a, fiktive race and event names, but with a hint tobthe original ones |
| 22:53 | touch gestures: implement pinch and zoom |
| 22:55 | can i navigate eith touch gestures or keys on desktop between the various stations in dressing room/workshop/foto wall? |
| 23:00 | with touch gestures we can swirl around the camera. clicking then on something makes the camera fly there. i like your proposal regarding th |
| 23:03 | for the other input controls like keyboard and gamepad, i think the proposed hotkeys or fixed bittens are not inuitive enough. make a soluti |
| 23:05 | and when selected, habe rhe camera fly there |
| 23:07 | q38: a small seeded selection: 3, individual per rider. get more posters theoughought the game, reflecting events and products. |
| 23:11 | q38: a. put images in a chaotic/creative way, e.g. tilted, sometimes on top of eachother. |
| 23:13 | q49: yes |
| 23:14 | q41: yes, keep them in the account |
| 23:15 | okay |
| 23:22 | i've purchased a license for the gobold font. so we can use it here now. |
| 23:33 | @"~/.claude/uploads/e04e9dc8-43c6-409c-a780-31815783e9fa/b8546c44-gobold.zip" here is the font. keep it on deb for now, but use it for the p |

## Features

27 spec versions added, 19 landed by a merge; 1 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 7.78 | The home page's *Create an account* opens the sign-up page | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.79 | Every rider's bike lights show on every screen | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.80 | The ride's climbing stands next to the distance ridden | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.81 | Remote-parity harness and wire completeness built | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.82 | Test gaps T2 and T6 built | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.83 | Test gaps T3, T4, T7 and T8 built | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.84 | Smoothness tests S1 | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.85 | Built: the other riders never stop or jump because of the network | 08:03 `1a311abf` (merge) | ok at 08:03, 1 suites, 8 passed, 0 failed (commit) |
| 7.86 | Decided: 2 Q1 – traffic moves into the World menu and the heart-rate sensor under Trainer… | 08:11 `aa5ddb23` (merge) | – |
| 7.87 | The account page with web sessions is built, and every sign-in starts on one Log in page | 08:12 `8a41d883` (merge) | – |
| 7.88 | The apps' Settings → Account has one generic *Sign in* | 08:12 `0e1e7934` (merge) | ok at 11:03, 9 suites, 141 passed, 0 failed (commit) |
| 7.89 | A gamepad button bound to any action now works exactly like its key | 10:12 `ba980e3d` (merge) | – |
| 7.90 | The camera moves with the gamepad's right stick, springs back behind the rider, and every… | 11:21 `d0d4368c` (merge) | – |
| 7.91 | The account page's *Workshop* and *Dressing room* buttons open the browser app's workshop… | 12:34 `451d112f` (merge) | – |
| 7.92 | A new rider starts on the folding bike with 1,000 ♥, and what they buy is kept in their a… | 13:05 `e8ca049b` (merge) | ok at 13:31 (commit) |
| 7.93 | The home page shows Andorra with a new picture of its mountains | 14:22 `40b5b533` (merge) | – |
| 7.94 | The account site in four pages | 14:51 `7e5cc075` (merge) | ok at 13:32 (commit) |
| 7.95 | The rider's portrait on the account page, rendered on the deploy server from the rider's… | 17:15 `81d22b8c` (merge) | ok at 18:19 (commit) |
| 7.96 | The character editor is in the dressing room, and the kit is chosen on the body | 21:46 `91e4e8e1` (merge) | – |
| 7.97 | Echo test page | 21:45 `533a499c` | – |
| 7.98 | The desktop app stays in the foreground when started from a terminal, also across its res… | 21:45 `533a499c` | – |
| 7.99 | Built: live and simulated aircraft in one sky | 21:45 `533a499c` | – |
| 8.00 | Fictional race, event and brand names that hint at the originals on the workshop's posters | 22:55 `df1aabd2` | – |
| 8.01 | Workshop posters | 23:08 `3480e7c5` | – |
| 8.02 | The photo wall picks its photos automatically and hangs them like a pin board | 23:12 `ad750643` | – |
| 8.03 | Photos showing other riders may hang on a rider's photo wall | 23:13 `eaff0d99` | – |
| 8.04 | The photo wall's pictures are kept in the rider's account as small copies, so every devic… | 23:14 `b961ac06` | – |

Deploys:

- 04:58 marge: `5cf5ea02` (ok)

Releases:

- 05:08 v0.2.9 (pre-release)

## Agent jobs

33 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Finish T2/T6: spec, browser walk, checks | ae79417c | 00:08 | 22:23 | merged |  |  |
| Day 20 video (2026-11-30) and publish to the deploy server | a5fad05c | 00:09 | 01:01 | merged |  |  |
| Test gaps T3,T4,T7,T8 | aac19fa0 | 00:22 | 08:17 | merged |  |  |
| Navi: accumulated elevation gain next to km | a9c46d18 | 00:43 | 08:17 | merged |  |  |
| Test gaps T1+T5 (remote parity, wire completeness) | afac738c | 00:48 | 08:17 | merged |  |  |
| Smoothness tests 11.4.2 S1-S4 | a085c959 | 01:28 | 08:17 | merged |  |  |
| Smooth netcode 6.2.1 N1-N5 | a7c76f93 | 01:39 | 08:17 | merged |  |  |
| Bug: network riders' bike lights not shown | ad99af92 | 04:32 | 08:17 | merged |  |  |
| Dashboard answers 4.7.1 Q1-4/Q11 + 3.4.2 Q1 menu layout (Traffic under World, HR under Tra | a2b571d4 | 04:32 | 09:39 | merged |  |  |
| Merge H3, live page, release 0.2.9 | afdab98d | 05:21 | 05:21 | merged |  |  |
| Accounts H3: apps use ocw.newk.it as account server | a037b7a1 | 05:21 | 05:21 | merged |  |  |
| Bug: junction choices have no effect | acc6ac15 | 05:21 | 05:21 | merged |  |  |
| Merge train: lights, climbing, T1/T5, T2/T6, T3/T4/T7/T8, S1-S4, N1-N5 | a5f842b2 | 05:21 | 08:17 | merged |  |  |
| Home page: Create an account link | a01118be | 06:17 | 06:27 | merged |  |  |
| Accounts H6: account page with website sign-in | ab47874f | 06:17 | 09:39 | merged |  |  |
| Generic in-game sign-in via ocw.newk.it | afb08e28 | 06:18 | 09:39 | merged |  |  |
| Merge: menu layout, H6 account page, generic sign-in | a3f84d88 | 08:10 | 09:39 | merged |  |  |
| Fix pad bindings (camera, unicorn, video, fullscreen, restart) + browser Riders/Strava row | aaf6f884 | 09:41 | 11:08 | merged |  |  |
| Right-stick camera 3.2.6 C1-C7 | a3f0d779 | 09:41 | 12:20 | merged |  |  |
| Workshop and dressing room from the account page (9.2.1 P5+P6) | a426aabe | 10:39 | 22:23 | merged |  |  |
| New riders: folding bike, 1000 hearts, items saved in the account | a06242d0 | 10:41 | 13:24 | merged |  |  |
| Merge: right-stick camera | af8783fa | 11:21 | 12:20 | merged |  |  |
| OCW-ART: LFS warning only when LFS publishing is used | a45d3a46 | 12:21 | 12:26 | merged |  |  |
| Account page: latest release download + one save button | a0ebaa37 | 13:15 | 22:23 | merged |  |  |
| Home page: representative Andorra picture | a95038e2 | 14:02 | 14:24 | merged |  |  |
| Account portrait + rider revisions (9.2.1 P1-P4) | a2c9de63 | 15:11 | 18:28 | merged |  |  |
| 9.2.1 P1/P4 portrait scene and worker (fork) | aefb9233 | 15:17 | 18:27 | merged |  | `6c5b67f3` |
| Dressing room: character editor, click-on-body kit (jerseys, socks, glasses, colours) | af3ebedc | 16:13 | 22:23 | merged |  |  |
| Merge forgotten branches: echo test page, relaunch, mixed aircraft | a282d525 | 18:49 | 22:06 | merged |  |  |
| Voice: dedicated echo test with mic level and waveform | aee8badc | 22:23 | 22:23 | merged |  |  |
| Workshop/dressing room on phones: markers fixed to parts, real touch, one Back, no ride fl | af54a962 | 22:44 |  | started |  |  |
| Plan: workshop wall posters and the rider's photo wall | ac9230b1 | 22:49 | 22:56 | merged |  |  |
| Gobold brand font: newk it typeface, websites, in-game headings, video titles (private fil | aee2d426 | 23:34 |  | started |  |  |

## Incidents

145 collected (disk-full 4, janitor-delete 99, machine-offline 21, machine-online 20, runs-failed 1), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 92 % |
| 00:09 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 00:11 | disk-full | Win11Builder | disk C: on Win11Builder at 91 % |
| 01:19 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 01:27 | janitor-delete | macos | janitor failed OCW-worktree-agent-a085c959a57e4ea1c/target (0.0 GB) |
| 01:27 | janitor-delete | marge | janitor delete OCW-worktree-agent-a085c959a57e4ea1c/target (35.6 GB) |
| 01:29 | janitor-delete | macos | janitor delete OCW-worktree-agent-a085c959a57e4ea1c/target (11.0 GB) |
| 01:29 | janitor-delete | marge | janitor delete OCW-worktree-agent-afac738c1cc6b8d2a/target (13.4 GB) |
| 01:29 | janitor-delete | macos | janitor delete OCW-worktree-agent-afac738c1cc6b8d2a/target (18.7 GB) |
| 01:31 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-afac738c1cc6b8d2a/target (13.3 GB) |
| 01:31 | janitor-delete | marge | janitor delete OCW-worktree-agent-aac19fa07e71f6e2c/target (8.1 GB) |
| 01:31 | janitor-delete | leela | janitor delete OCW-worktree-agent-aac19fa07e71f6e2c/target (22.0 GB) |
| 01:31 | janitor-delete | macos | janitor delete OCW-worktree-agent-aac19fa07e71f6e2c/target (17.5 GB) |
| 01:31 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9c46d18a1290df93/target (43.7 GB) |
| 01:31 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9c46d18a1290df93/target (6.6 GB) |
| 01:31 | janitor-delete | marge | janitor delete OCW-worktree-agent-acc6ac15fe0f09fcf/target (13.4 GB) |
| 01:31 | janitor-delete | leela | janitor delete OCW-worktree-agent-acc6ac15fe0f09fcf/target (27.5 GB) |
| 01:31 | janitor-delete | macos | janitor delete OCW-worktree-agent-acc6ac15fe0f09fcf/target (28.3 GB) |
| 01:31 | janitor-delete | marge | janitor delete OCW-worktree-agent-a037b7a1f0c0733e3/target (25.9 GB) |
| 01:31 | janitor-delete | macos | janitor delete OCW-worktree-agent-a037b7a1f0c0733e3/target (26.5 GB) |
| 01:31 | janitor-delete | macos | janitor delete OCW-finish-t2t6/target (3.0 GB) |
| 01:31 | janitor-delete | leela | janitor delete OCW-finish-t2t6/target (35.2 GB) |
| 02:06 | machine-offline | marge | marge unreachable (timeout) |
| 02:07 | machine-online | marge | marge back online |
| 02:19 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 02:20 | machine-online | Win11Builder | Win11Builder back online |
| 02:22 | janitor-delete | Win11Builder | janitor delete OCW-merge-rejoin/target (0.0 GB) |
| 02:23 | janitor-delete | Win11Builder | janitor delete OCW/target (1.1 GB) |
| 02:27 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 02:28 | machine-online | Win11Builder | Win11Builder back online |
| 02:34 | janitor-delete | marge | janitor delete OCW-merge-h3/target (7.7 GB) |
| 02:34 | janitor-delete | leela | janitor delete OCW-merge-h3/target (21.7 GB) |
| 02:34 | janitor-delete | macos | janitor delete OCW-merge-h3/target (5.1 GB) |
| 02:35 | machine-offline | marge | marge unreachable (ssh error) |
| 02:36 | machine-online | marge | marge back online |
| 02:54 | machine-offline | marge | marge unreachable (timeout) |
| 02:56 | machine-online | marge | marge back online |
| 03:24 | machine-offline | marge | marge unreachable (timeout) |
| 03:26 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-acc6ac15fe0f09fcf/target (28.2 GB) |
| 03:28 | machine-online | marge | marge back online |
| 04:09 | machine-offline | marge | marge unreachable (no route to host) |
| 04:10 | machine-online | marge | marge back online |
| 04:16 | machine-offline | marge | marge unreachable (timeout) |
| 04:17 | machine-online | marge | marge back online |
| 04:35 | machine-offline | marge | marge unreachable (timeout) |
| 04:36 | machine-online | marge | marge back online |
| 04:37 | machine-offline | marge | marge unreachable (timeout) |
| 04:38 | machine-online | marge | marge back online |
| 04:41 | machine-offline | marge | marge unreachable (timeout) |
| 04:42 | machine-online | marge | marge back online |
| 04:46 | disk-full | Win11Builder | disk B: on Win11Builder at 90 % |
| 05:26 | janitor-delete | Win11Builder | janitor alert  (0.0 GB) |
| 05:31 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a037b7a1f0c0733e3/target (31.3 GB) |
| 05:48 | janitor-delete | marge | janitor delete OCW-worktree-agent-a5253d313ebe20123/target (17.4 GB) |
| 05:59 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 06:00 | machine-online | Win11Builder | Win11Builder back online |
| 06:05 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 06:06 | machine-online | Win11Builder | Win11Builder back online |
| 06:25 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-aa98bd76bc9c1d867/target (16.6 GB) |

## Media

| Time | File |
|---|---|
| 00:54:37 | [005437-netsim-6.2.1-after-reference-outage-v2.jpg](005437-netsim-6.2.1-after-reference-outage-v2.jpg) |
| 00:54:37 | [005437-netsim-6.2.1-after-reference-outage-v2.mp4](005437-netsim-6.2.1-after-reference-outage-v2.mp4) |
| 00:54:37 | [005437-netsim-6.2.1-before-reference-outage-v2.jpg](005437-netsim-6.2.1-before-reference-outage-v2.jpg) |
| 00:54:37 | [005437-netsim-6.2.1-before-reference-outage-v2.mp4](005437-netsim-6.2.1-before-reference-outage-v2.mp4) |
| 00:54:37 | [005437-netsim-6.2.1-netsim-side-by-side.mp4](005437-netsim-6.2.1-netsim-side-by-side.mp4) |
| 01:06:40 | [010640-web-marge-web-calendar-select.jpg](010640-web-marge-web-calendar-select.jpg) |
| 01:06:40 | [010640-web-marge-web-calendar.jpg](010640-web-marge-web-calendar.jpg) |
| 01:06:40 | [010640-web-marge-web-console.jpg](010640-web-marge-web-console.jpg) |
| 01:06:40 | [010640-web-marge-web-damage-crash.jpg](010640-web-marge-web-damage-crash.jpg) |
| 01:06:40 | [010640-web-marge-web-damage-fresh.jpg](010640-web-marge-web-damage-fresh.jpg) |
| 01:06:40 | [010640-web-marge-web-devices-collapsed.jpg](010640-web-marge-web-devices-collapsed.jpg) |
| 01:06:40 | [010640-web-marge-web-devices-expanded.jpg](010640-web-marge-web-devices-expanded.jpg) |
| 01:06:40 | [010640-web-marge-web-gamepad.jpg](010640-web-marge-web-gamepad.jpg) |
| 01:06:40 | [010640-web-marge-web-gps.jpg](010640-web-marge-web-gps.jpg) |
| 01:06:40 | [010640-web-marge-web-history-delete.jpg](010640-web-marge-web-history-delete.jpg) |
| 01:06:40 | [010640-web-marge-web-history-ride-file.jpg](010640-web-marge-web-history-ride-file.jpg) |
| 01:06:40 | [010640-web-marge-web-history-ride-map.jpg](010640-web-marge-web-history-ride-map.jpg) |
| 01:06:40 | [010640-web-marge-web-hud.jpg](010640-web-marge-web-hud.jpg) |
| 01:06:40 | [010640-web-marge-web-input-mapping-capture.jpg](010640-web-marge-web-input-mapping-capture.jpg) |
| 01:06:40 | [010640-web-marge-web-input-mapping-junctions.jpg](010640-web-marge-web-input-mapping-junctions.jpg) |
| 01:06:40 | [010640-web-marge-web-input-mapping-swapped.jpg](010640-web-marge-web-input-mapping-swapped.jpg) |
| 01:06:40 | [010640-web-marge-web-input-mapping.jpg](010640-web-marge-web-input-mapping.jpg) |
| 01:06:40 | [010640-web-marge-web-join.jpg](010640-web-marge-web-join.jpg) |
| 01:06:40 | [010640-web-marge-web-menu.jpg](010640-web-marge-web-menu.jpg) |
| 01:06:40 | [010640-web-marge-web-photo-key-preview.jpg](010640-web-marge-web-photo-key-preview.jpg) |
| 01:06:40 | [010640-web-marge-web-photo-preview.jpg](010640-web-marge-web-photo-preview.jpg) |
| 01:06:40 | [010640-web-marge-web-ride.jpg](010640-web-marge-web-ride.jpg) |
| 01:06:40 | [010640-web-marge-web-riders.jpg](010640-web-marge-web-riders.jpg) |
| 01:06:40 | [010640-web-marge-web-settings.jpg](010640-web-marge-web-settings.jpg) |
| 01:06:40 | [010640-web-marge-web-strava-recording-downloaded.jpg](010640-web-marge-web-strava-recording-downloaded.jpg) |
| 01:06:40 | [010640-web-marge-web-strava-recording-saved-to-folder.jpg](010640-web-marge-web-strava-recording-saved-to-folder.jpg) |
| 01:06:40 | [010640-web-marge-web-strava-recording.jpg](010640-web-marge-web-strava-recording.jpg) |
| 01:06:40 | [010640-web-marge-web-strava-row.jpg](010640-web-marge-web-strava-row.jpg) |
| 01:06:40 | [010640-web-marge-web-strava-steps.jpg](010640-web-marge-web-strava-steps.jpg) |
| 01:06:40 | [010640-web-marge-web-touch-hints.jpg](010640-web-marge-web-touch-hints.jpg) |
| 01:06:40 | [010640-web-marge-web-touch-hold.jpg](010640-web-marge-web-touch-hold.jpg) |
| 01:06:40 | [010640-web-marge-web-unicorn-flight.jpg](010640-web-marge-web-unicorn-flight.jpg) |
| 01:06:40 | [010640-web-marge-web-unicorn-inspect.jpg](010640-web-marge-web-unicorn-inspect.jpg) |
| 01:06:40 | [010640-web-marge-web-unicorn-menu.jpg](010640-web-marge-web-unicorn-menu.jpg) |
| 01:06:40 | [010640-web-marge-web-weather.jpg](010640-web-marge-web-weather.jpg) |
| 01:06:40 | [010640-web-marge-web-workout-map.jpg](010640-web-marge-web-workout-map.jpg) |
| 01:06:40 | [010640-web-marge-web.jpg](010640-web-marge-web.jpg) |
| 02:52:18 | [025218-account-live-account-live-form.jpg](025218-account-live-account-live-form.jpg) |
| 04:57:58 | [045758-account-live-account-live-google.jpg](045758-account-live-account-live-google.jpg) |
| 04:57:58 | [045758-account-live-account-live-page.jpg](045758-account-live-account-live-page.jpg) |
| 05:07:16 | [050716-e32ab314-shot-wayland-menu-world-traffic.jpg](050716-e32ab314-shot-wayland-menu-world-traffic.jpg) |
| 05:07:24 | [050724-e32ab314-shot-wayland-menu-world-traffic-page.jpg](050724-e32ab314-shot-wayland-menu-world-traffic-page.jpg) |
| 05:07:33 | [050733-e32ab314-shot-wayland-menu-trainer-hr.jpg](050733-e32ab314-shot-wayland-menu-trainer-hr.jpg) |
| 05:07:35 | [050735-e32ab314-shot-ocw.jpg](050735-e32ab314-shot-ocw.jpg) |
| 05:07:42 | [050742-e32ab314-shot-wayland-menu-trainer-hr-page.jpg](050742-e32ab314-shot-wayland-menu-trainer-hr-page.jpg) |
| 05:07:45 | [050745-e32ab314-shot-wayland-ocw-wayland.jpg](050745-e32ab314-shot-wayland-ocw-wayland.jpg) |
| 05:07:53 | [050753-e32ab314-shot-wayland-menu-accessibility.jpg](050753-e32ab314-shot-wayland-menu-accessibility.jpg) |
| 05:08:03 | [050803-e32ab314-shot-wayland-menu-world.jpg](050803-e32ab314-shot-wayland-menu-world.jpg) |
| 05:08:13 | [050813-e32ab314-shot-wayland-menu-world-info.jpg](050813-e32ab314-shot-wayland-menu-world-info.jpg) |
| 05:08:25 | [050825-e32ab314-shot-wayland-menu-world-weather.jpg](050825-e32ab314-shot-wayland-menu-world-weather.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-discover-phone.jpg](054648-web-web-ble-hr-hr-discover-phone.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-discover.jpg](054648-web-web-ble-hr-hr-discover.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-nobt-phone.jpg](054648-web-web-ble-hr-hr-nobt-phone.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-nobt.jpg](054648-web-web-ble-hr-hr-nobt.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-paired-phone.jpg](054648-web-web-ble-hr-hr-paired-phone.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-paired.jpg](054648-web-web-ble-hr-hr-paired.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-settings.jpg](054648-web-web-ble-hr-hr-settings.jpg) |
| 05:46:48 | [054648-web-web-ble-hr-hr-unpaired.jpg](054648-web-web-ble-hr-hr-unpaired.jpg) |
| 05:47:31 | [054731-web-traffic-web-traffic-traffic-more.jpg](054731-web-traffic-web-traffic-traffic-more.jpg) |
| 05:47:31 | [054731-web-traffic-web-traffic-traffic-phone.jpg](054731-web-traffic-web-traffic-traffic-phone.jpg) |
| 05:47:31 | [054731-web-traffic-web-traffic-traffic.jpg](054731-web-traffic-web-traffic-traffic.jpg) |
| 05:47:31 | [054731-web-traffic-web-traffic-world-phone.jpg](054731-web-traffic-web-traffic-world-phone.jpg) |
| 05:47:31 | [054731-web-traffic-web-traffic-world.jpg](054731-web-traffic-web-traffic-world.jpg) |
| 05:48:34 | [054834-menu-phone-after-menu-phone-hr.jpg](054834-menu-phone-after-menu-phone-hr.jpg) |
| 05:48:34 | [054834-menu-phone-after-menu-phone-settings.jpg](054834-menu-phone-after-menu-phone-settings.jpg) |
| 05:48:34 | [054834-menu-phone-after-menu-phone-traffic.jpg](054834-menu-phone-after-menu-phone-traffic.jpg) |
| 05:48:34 | [054834-menu-phone-after-menu-phone-trainer.jpg](054834-menu-phone-after-menu-phone-trainer.jpg) |
| 05:48:34 | [054834-menu-phone-after-menu-phone-world.jpg](054834-menu-phone-after-menu-phone-world.jpg) |
| 05:51:48 | [055148-scenes-before-before-display-traffic.jpg](055148-scenes-before-before-display-traffic.jpg) |
| 05:51:48 | [055148-scenes-before-before-settings.jpg](055148-scenes-before-before-settings.jpg) |
| 05:51:48 | [055148-scenes-before-before-trainer.jpg](055148-scenes-before-before-trainer.jpg) |
| 05:51:48 | [055148-scenes-before-before-world.jpg](055148-scenes-before-before-world.jpg) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](055615-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](055615-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](055615-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-phone-menu-world-traffic.png](055615-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](055615-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](055615-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](055615-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](055615-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](055615-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](055615-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](055615-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-phone-menu-world-traffic.png](055615-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](055615-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](055615-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](055615-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 05:56:15 | [055615-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](055615-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 06:07:17 | [060717-9b1abc34-shot-wayland-menu-settings.jpg](060717-9b1abc34-shot-wayland-menu-settings.jpg) |
| 06:07:27 | [060727-9b1abc34-shot-wayland-menu-settings-display.jpg](060727-9b1abc34-shot-wayland-menu-settings-display.jpg) |
| 06:07:38 | [060738-9b1abc34-shot-wayland-menu-accessibility.jpg](060738-9b1abc34-shot-wayland-menu-accessibility.jpg) |
| 06:12:17 | [061217-merge-train-20261201-marge-2026-12-01-0fcc7041-shot-ocw.jpg](061217-merge-train-20261201-marge-2026-12-01-0fcc7041-shot-ocw.jpg) |
| 06:12:27 | [061227-merge-train-20261201-marge-2026-12-01-0fcc7041-shot-wayland-ocw-wayland.jpg](061227-merge-train-20261201-marge-2026-12-01-0fcc7041-shot-wayland-ocw-wayland.jpg) |
| 06:16:56 | [061656-menu-phone-before-menu-phone-hr.jpg](061656-menu-phone-before-menu-phone-hr.jpg) |
| 06:16:56 | [061656-menu-phone-before-menu-phone-settings.jpg](061656-menu-phone-before-menu-phone-settings.jpg) |
| 06:16:56 | [061656-menu-phone-before-menu-phone-traffic.jpg](061656-menu-phone-before-menu-phone-traffic.jpg) |
| 06:16:56 | [061656-menu-phone-before-menu-phone-trainer.jpg](061656-menu-phone-before-menu-phone-trainer.jpg) |
| 06:16:56 | [061656-menu-phone-before-menu-phone-world.jpg](061656-menu-phone-before-menu-phone-world.jpg) |
| 06:20:42 | [062042-2026-12-01-home-create-account-home-desktop.png](062042-2026-12-01-home-create-account-home-desktop.png) |
| 06:20:42 | [062042-2026-12-01-home-create-account-home-phone.png](062042-2026-12-01-home-create-account-home-phone.png) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-calendar-select.jpg](062642-merge-train-20261201-marge-web-web-calendar-select.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-calendar.jpg](062642-merge-train-20261201-marge-web-web-calendar.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-console.jpg](062642-merge-train-20261201-marge-web-web-console.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-damage-crash.jpg](062642-merge-train-20261201-marge-web-web-damage-crash.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-damage-fresh.jpg](062642-merge-train-20261201-marge-web-web-damage-fresh.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-devices-collapsed.jpg](062642-merge-train-20261201-marge-web-web-devices-collapsed.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-devices-expanded.jpg](062642-merge-train-20261201-marge-web-web-devices-expanded.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-downloads-OCW-2026-12-01-06-28-11.jpg](062642-merge-train-20261201-marge-web-web-downloads-OCW-2026-12-01-06-28-11.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-downloads-OCW-2026-12-01-06-28-16.jpg](062642-merge-train-20261201-marge-web-web-downloads-OCW-2026-12-01-06-28-16.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-downloads-ocw-2026-12-01-06-28-42.webm](062642-merge-train-20261201-marge-web-web-downloads-ocw-2026-12-01-06-28-42.webm) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-gamepad.jpg](062642-merge-train-20261201-marge-web-web-gamepad.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-gps.jpg](062642-merge-train-20261201-marge-web-web-gps.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-history-delete.jpg](062642-merge-train-20261201-marge-web-web-history-delete.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-history-ride-file.jpg](062642-merge-train-20261201-marge-web-web-history-ride-file.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-history-ride-map.jpg](062642-merge-train-20261201-marge-web-web-history-ride-map.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-hud.jpg](062642-merge-train-20261201-marge-web-web-hud.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-input-mapping-capture.jpg](062642-merge-train-20261201-marge-web-web-input-mapping-capture.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-input-mapping-junctions.jpg](062642-merge-train-20261201-marge-web-web-input-mapping-junctions.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-input-mapping-swapped.jpg](062642-merge-train-20261201-marge-web-web-input-mapping-swapped.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-input-mapping.jpg](062642-merge-train-20261201-marge-web-web-input-mapping.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-join.jpg](062642-merge-train-20261201-marge-web-web-join.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-menu.jpg](062642-merge-train-20261201-marge-web-web-menu.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-photo-key-preview.jpg](062642-merge-train-20261201-marge-web-web-photo-key-preview.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-photo-preview.jpg](062642-merge-train-20261201-marge-web-web-photo-preview.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-ride.jpg](062642-merge-train-20261201-marge-web-web-ride.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-riders.jpg](062642-merge-train-20261201-marge-web-web-riders.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-settings.jpg](062642-merge-train-20261201-marge-web-web-settings.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-strava-recording-downloaded.jpg](062642-merge-train-20261201-marge-web-web-strava-recording-downloaded.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-strava-recording-saved-to-folder.jpg](062642-merge-train-20261201-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-strava-recording.jpg](062642-merge-train-20261201-marge-web-web-strava-recording.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-strava-row.jpg](062642-merge-train-20261201-marge-web-web-strava-row.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-strava-steps.jpg](062642-merge-train-20261201-marge-web-web-strava-steps.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-touch-hints.jpg](062642-merge-train-20261201-marge-web-web-touch-hints.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-touch-hold.jpg](062642-merge-train-20261201-marge-web-web-touch-hold.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-unicorn-flight.jpg](062642-merge-train-20261201-marge-web-web-unicorn-flight.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-unicorn-inspect.jpg](062642-merge-train-20261201-marge-web-web-unicorn-inspect.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-unicorn-menu.jpg](062642-merge-train-20261201-marge-web-web-unicorn-menu.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-weather.jpg](062642-merge-train-20261201-marge-web-web-weather.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web-workout-map.jpg](062642-merge-train-20261201-marge-web-web-workout-map.jpg) |
| 06:26:42 | [062642-merge-train-20261201-marge-web-web.jpg](062642-merge-train-20261201-marge-web-web.jpg) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-text-field.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-session.webm](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-session.webm) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-stopped.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-phone-stopped.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-chromium-tablet-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-text-field.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-session.webm](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-session.webm) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-stopped.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-phone-stopped.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-end.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-left-handed.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-settings.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-menu.png) |
| 06:35:22 | [063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-slower.png](063522-merge-train-20261201-marge-web-touch-web-touch-webkit-tablet-slower.png) |
| 06:43:57 | [064357-2026-12-01-h6-account-page-01-login-desktop-dark.png](064357-2026-12-01-h6-account-page-01-login-desktop-dark.png) |
| 06:43:57 | [064357-2026-12-01-h6-account-page-01-login-desktop-light.png](064357-2026-12-01-h6-account-page-01-login-desktop-light.png) |
| 06:43:57 | [064357-2026-12-01-h6-account-page-01-login-phone-light.png](064357-2026-12-01-h6-account-page-01-login-phone-light.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-01-login-phone-dark.png](064358-2026-12-01-h6-account-page-01-login-phone-dark.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-02-create-desktop-dark.png](064358-2026-12-01-h6-account-page-02-create-desktop-dark.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-02-create-desktop-light.png](064358-2026-12-01-h6-account-page-02-create-desktop-light.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-02-create-phone-dark.png](064358-2026-12-01-h6-account-page-02-create-phone-dark.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-02-create-phone-light.png](064358-2026-12-01-h6-account-page-02-create-phone-light.png) |
| 06:43:58 | [064358-2026-12-01-h6-account-page-03-signup-desktop-light.png](064358-2026-12-01-h6-account-page-03-signup-desktop-light.png) |
| 06:43:59 | [064359-2026-12-01-h6-account-page-03-signup-desktop-dark.png](064359-2026-12-01-h6-account-page-03-signup-desktop-dark.png) |
| 06:43:59 | [064359-2026-12-01-h6-account-page-03-signup-phone-dark.png](064359-2026-12-01-h6-account-page-03-signup-phone-dark.png) |
| 06:43:59 | [064359-2026-12-01-h6-account-page-03-signup-phone-light.png](064359-2026-12-01-h6-account-page-03-signup-phone-light.png) |
| 06:44:02 | [064402-2026-12-01-h6-account-page-04-account-desktop-dark.png](064402-2026-12-01-h6-account-page-04-account-desktop-dark.png) |
| 06:44:02 | [064402-2026-12-01-h6-account-page-04-account-desktop-light.png](064402-2026-12-01-h6-account-page-04-account-desktop-light.png) |
| 06:44:02 | [064402-2026-12-01-h6-account-page-04-account-phone-dark.png](064402-2026-12-01-h6-account-page-04-account-phone-dark.png) |
| 06:44:02 | [064402-2026-12-01-h6-account-page-04-account-phone-light.png](064402-2026-12-01-h6-account-page-04-account-phone-light.png) |
| 06:44:03 | [064403-2026-12-01-h6-account-page-05-renamed-desktop-dark.png](064403-2026-12-01-h6-account-page-05-renamed-desktop-dark.png) |
| 06:44:03 | [064403-2026-12-01-h6-account-page-05-renamed-desktop-light.png](064403-2026-12-01-h6-account-page-05-renamed-desktop-light.png) |
| 06:44:03 | [064403-2026-12-01-h6-account-page-05-renamed-phone-dark.png](064403-2026-12-01-h6-account-page-05-renamed-phone-dark.png) |
| 06:44:03 | [064403-2026-12-01-h6-account-page-05-renamed-phone-light.png](064403-2026-12-01-h6-account-page-05-renamed-phone-light.png) |
| 06:44:04 | [064404-2026-12-01-h6-account-page-06-account-de-desktop-dark.png](064404-2026-12-01-h6-account-page-06-account-de-desktop-dark.png) |
| 06:44:04 | [064404-2026-12-01-h6-account-page-06-account-de-desktop-light.png](064404-2026-12-01-h6-account-page-06-account-de-desktop-light.png) |
| 06:44:04 | [064404-2026-12-01-h6-account-page-06-account-de-phone-dark.png](064404-2026-12-01-h6-account-page-06-account-de-phone-dark.png) |
| 06:44:04 | [064404-2026-12-01-h6-account-page-06-account-de-phone-light.png](064404-2026-12-01-h6-account-page-06-account-de-phone-light.png) |
| 06:44:04 | [064404-2026-12-01-h6-account-page-07-delete-desktop-light.png](064404-2026-12-01-h6-account-page-07-delete-desktop-light.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-07-delete-desktop-dark.png](064405-2026-12-01-h6-account-page-07-delete-desktop-dark.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-07-delete-phone-dark.png](064405-2026-12-01-h6-account-page-07-delete-phone-dark.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-07-delete-phone-light.png](064405-2026-12-01-h6-account-page-07-delete-phone-light.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-08-signed-out-desktop-dark.png](064405-2026-12-01-h6-account-page-08-signed-out-desktop-dark.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-08-signed-out-desktop-light.png](064405-2026-12-01-h6-account-page-08-signed-out-desktop-light.png) |
| 06:44:05 | [064405-2026-12-01-h6-account-page-08-signed-out-phone-light.png](064405-2026-12-01-h6-account-page-08-signed-out-phone-light.png) |
| 06:44:06 | [064406-2026-12-01-h6-account-page-08-signed-out-phone-dark.png](064406-2026-12-01-h6-account-page-08-signed-out-phone-dark.png) |
| 06:44:09 | [064409-2026-12-01-h6-account-page-09-device-desktop-dark.png](064409-2026-12-01-h6-account-page-09-device-desktop-dark.png) |
| 06:44:09 | [064409-2026-12-01-h6-account-page-09-device-desktop-light.png](064409-2026-12-01-h6-account-page-09-device-desktop-light.png) |
| 06:44:09 | [064409-2026-12-01-h6-account-page-09-device-phone-dark.png](064409-2026-12-01-h6-account-page-09-device-phone-dark.png) |
| 06:44:09 | [064409-2026-12-01-h6-account-page-09-device-phone-light.png](064409-2026-12-01-h6-account-page-09-device-phone-light.png) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-choice.jpg](070414-2026-12-01-generic-signin-web-web-account-choice.jpg) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-linked.jpg](070414-2026-12-01-generic-signin-web-web-account-linked.jpg) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-signed-in.jpg](070414-2026-12-01-generic-signin-web-web-account-signed-in.jpg) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-signed-out-phone.jpg](070414-2026-12-01-generic-signin-web-web-account-signed-out-phone.jpg) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-signed-out.jpg](070414-2026-12-01-generic-signin-web-web-account-signed-out.jpg) |
| 07:04:14 | [070414-2026-12-01-generic-signin-web-web-account-workshop.jpg](070414-2026-12-01-generic-signin-web-web-account-workshop.jpg) |
| 07:10:48 | [071048-2026-12-01-generic-signin-fake-account-signed-out.jpg](071048-2026-12-01-generic-signin-fake-account-signed-out.jpg) |
| 07:11:12 | [071112-2026-12-01-generic-signin-fake-account-waiting.jpg](071112-2026-12-01-generic-signin-fake-account-waiting.jpg) |
| 07:11:39 | [071139-2026-12-01-generic-signin-fake-choice-page.png](071139-2026-12-01-generic-signin-fake-choice-page.png) |
| 07:12:00 | [071200-2026-12-01-generic-signin-fake-account-signed-in.jpg](071200-2026-12-01-generic-signin-fake-account-signed-in.jpg) |
| 07:12:20 | [071220-2026-12-01-generic-signin-fake-account-code.jpg](071220-2026-12-01-generic-signin-fake-account-code.jpg) |
| 07:12:48 | [071248-2026-12-01-generic-signin-fake-device-page.png](071248-2026-12-01-generic-signin-fake-device-page.png) |
| 07:13:29 | [071329-2026-12-01-generic-signin-live-account-waiting.jpg](071329-2026-12-01-generic-signin-live-account-waiting.jpg) |
| 07:13:56 | [071356-2026-12-01-generic-signin-live-choice-page.png](071356-2026-12-01-generic-signin-live-choice-page.png) |
| 08:24:58 | [082458-merge-acct-20261201-marge-2026-12-01-0e1e7934-shot-ocw.jpg](082458-merge-acct-20261201-marge-2026-12-01-0e1e7934-shot-ocw.jpg) |
| 08:25:08 | [082508-merge-acct-20261201-marge-2026-12-01-0e1e7934-shot-wayland-ocw-wayland.jpg](082508-merge-acct-20261201-marge-2026-12-01-0e1e7934-shot-wayland-ocw-wayland.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-calendar-select.jpg](083014-merge-acct-20261201-marge-web-web-calendar-select.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-calendar.jpg](083014-merge-acct-20261201-marge-web-web-calendar.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-console.jpg](083014-merge-acct-20261201-marge-web-web-console.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-damage-crash.jpg](083014-merge-acct-20261201-marge-web-web-damage-crash.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-damage-fresh.jpg](083014-merge-acct-20261201-marge-web-web-damage-fresh.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-devices-collapsed.jpg](083014-merge-acct-20261201-marge-web-web-devices-collapsed.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-devices-expanded.jpg](083014-merge-acct-20261201-marge-web-web-devices-expanded.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-downloads-OCW-2026-12-01-08-31-44.jpg](083014-merge-acct-20261201-marge-web-web-downloads-OCW-2026-12-01-08-31-44.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-downloads-OCW-2026-12-01-08-31-48.jpg](083014-merge-acct-20261201-marge-web-web-downloads-OCW-2026-12-01-08-31-48.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-downloads-ocw-2026-12-01-08-32-14.webm](083014-merge-acct-20261201-marge-web-web-downloads-ocw-2026-12-01-08-32-14.webm) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-gamepad.jpg](083014-merge-acct-20261201-marge-web-web-gamepad.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-gps.jpg](083014-merge-acct-20261201-marge-web-web-gps.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-history-delete.jpg](083014-merge-acct-20261201-marge-web-web-history-delete.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-history-ride-file.jpg](083014-merge-acct-20261201-marge-web-web-history-ride-file.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-history-ride-map.jpg](083014-merge-acct-20261201-marge-web-web-history-ride-map.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-hud.jpg](083014-merge-acct-20261201-marge-web-web-hud.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-input-mapping-capture.jpg](083014-merge-acct-20261201-marge-web-web-input-mapping-capture.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-input-mapping-junctions.jpg](083014-merge-acct-20261201-marge-web-web-input-mapping-junctions.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-input-mapping-swapped.jpg](083014-merge-acct-20261201-marge-web-web-input-mapping-swapped.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-input-mapping.jpg](083014-merge-acct-20261201-marge-web-web-input-mapping.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-join.jpg](083014-merge-acct-20261201-marge-web-web-join.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-menu.jpg](083014-merge-acct-20261201-marge-web-web-menu.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-photo-key-preview.jpg](083014-merge-acct-20261201-marge-web-web-photo-key-preview.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-photo-preview.jpg](083014-merge-acct-20261201-marge-web-web-photo-preview.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-ride.jpg](083014-merge-acct-20261201-marge-web-web-ride.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-riders.jpg](083014-merge-acct-20261201-marge-web-web-riders.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-settings.jpg](083014-merge-acct-20261201-marge-web-web-settings.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-strava-recording-downloaded.jpg](083014-merge-acct-20261201-marge-web-web-strava-recording-downloaded.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-strava-recording-saved-to-folder.jpg](083014-merge-acct-20261201-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-strava-recording.jpg](083014-merge-acct-20261201-marge-web-web-strava-recording.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-strava-row.jpg](083014-merge-acct-20261201-marge-web-web-strava-row.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-strava-steps.jpg](083014-merge-acct-20261201-marge-web-web-strava-steps.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-touch-hints.jpg](083014-merge-acct-20261201-marge-web-web-touch-hints.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-touch-hold.jpg](083014-merge-acct-20261201-marge-web-web-touch-hold.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-unicorn-flight.jpg](083014-merge-acct-20261201-marge-web-web-unicorn-flight.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-unicorn-inspect.jpg](083014-merge-acct-20261201-marge-web-web-unicorn-inspect.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-unicorn-menu.jpg](083014-merge-acct-20261201-marge-web-web-unicorn-menu.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-weather.jpg](083014-merge-acct-20261201-marge-web-web-weather.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web-workout-map.jpg](083014-merge-acct-20261201-marge-web-web-workout-map.jpg) |
| 08:30:14 | [083014-merge-acct-20261201-marge-web-web.jpg](083014-merge-acct-20261201-marge-web-web.jpg) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fas.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fas.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-not.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-not.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-text-field.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-session.webm](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-session.webm) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-stopped.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-phone-stopped.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-fa.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-fa.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-no.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-no.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-control.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-control.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-chromium-tablet-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faste.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faste.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-text-field.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-session.webm](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-session.webm) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-stopped.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-phone-stopped.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fast.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fast.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-end.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-left-handed.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-settings.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-menu.png) |
| 08:38:11 | [083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-slower.png](083811-merge-acct-20261201-marge-web-touch-web-touch-webkit-tablet-slower.png) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-discover-phone.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-discover-phone.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-discover.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-discover.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-nobt-phone.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-nobt-phone.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-nobt.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-nobt.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-paired-phone.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-paired-phone.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-paired.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-paired.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-settings.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-settings.jpg) |
| 08:51:52 | [085152-merge-acct-20261201-marge-web-web-ble-hr-hr-unpaired.jpg](085152-merge-acct-20261201-marge-web-web-ble-hr-hr-unpaired.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-choice.jpg](085839-merge-acct-20261201-marge-web-web-account-choice.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-linked.jpg](085839-merge-acct-20261201-marge-web-web-account-linked.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-signed-in.jpg](085839-merge-acct-20261201-marge-web-web-account-signed-in.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-signed-out-phone.jpg](085839-merge-acct-20261201-marge-web-web-account-signed-out-phone.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-signed-out.jpg](085839-merge-acct-20261201-marge-web-web-account-signed-out.jpg) |
| 08:58:39 | [085839-merge-acct-20261201-marge-web-web-account-workshop.jpg](085839-merge-acct-20261201-marge-web-web-account-workshop.jpg) |
| 09:29:01 | [092901-merge-acct-20261201-marge-account-live-account-live-choice.jpg](092901-merge-acct-20261201-marge-account-live-account-live-choice.jpg) |
| 09:29:01 | [092901-merge-acct-20261201-marge-account-live-account-live-page.jpg](092901-merge-acct-20261201-marge-account-live-account-live-page.jpg) |
| 09:54:58 | [095458-0e1e7934-dirty-shot-ocw.jpg](095458-0e1e7934-dirty-shot-ocw.jpg) |
| 09:55:07 | [095507-0e1e7934-dirty-shot-wayland-ocw-wayland.jpg](095507-0e1e7934-dirty-shot-wayland-ocw-wayland.jpg) |
| 10:09:18 | [100918-web-web-calendar-select.jpg](100918-web-web-calendar-select.jpg) |
| 10:09:18 | [100918-web-web-calendar.jpg](100918-web-web-calendar.jpg) |
| 10:09:18 | [100918-web-web-console.jpg](100918-web-web-console.jpg) |
| 10:09:18 | [100918-web-web-damage-crash.jpg](100918-web-web-damage-crash.jpg) |
| 10:09:18 | [100918-web-web-damage-fresh.jpg](100918-web-web-damage-fresh.jpg) |
| 10:09:18 | [100918-web-web-devices-collapsed.jpg](100918-web-web-devices-collapsed.jpg) |
| 10:09:18 | [100918-web-web-devices-expanded.jpg](100918-web-web-devices-expanded.jpg) |
| 10:09:18 | [100918-web-web-downloads-OCW-2026-12-01-10-10-55.jpg](100918-web-web-downloads-OCW-2026-12-01-10-10-55.jpg) |
| 10:09:18 | [100918-web-web-downloads-OCW-2026-12-01-10-10-59.jpg](100918-web-web-downloads-OCW-2026-12-01-10-10-59.jpg) |
| 10:09:18 | [100918-web-web-downloads-ocw-2026-12-01-10-11-27.webm](100918-web-web-downloads-ocw-2026-12-01-10-11-27.webm) |
| 10:09:18 | [100918-web-web-gamepad.jpg](100918-web-web-gamepad.jpg) |
| 10:09:18 | [100918-web-web-gps.jpg](100918-web-web-gps.jpg) |
| 10:09:18 | [100918-web-web-history-delete.jpg](100918-web-web-history-delete.jpg) |
| 10:09:18 | [100918-web-web-history-ride-file.jpg](100918-web-web-history-ride-file.jpg) |
| 10:09:18 | [100918-web-web-history-ride-map.jpg](100918-web-web-history-ride-map.jpg) |
| 10:09:18 | [100918-web-web-hud.jpg](100918-web-web-hud.jpg) |
| 10:09:18 | [100918-web-web-input-mapping-capture.jpg](100918-web-web-input-mapping-capture.jpg) |
| 10:09:18 | [100918-web-web-input-mapping-junctions.jpg](100918-web-web-input-mapping-junctions.jpg) |
| 10:09:18 | [100918-web-web-input-mapping-swapped.jpg](100918-web-web-input-mapping-swapped.jpg) |
| 10:09:18 | [100918-web-web-input-mapping.jpg](100918-web-web-input-mapping.jpg) |
| 10:09:18 | [100918-web-web-join.jpg](100918-web-web-join.jpg) |
| 10:09:18 | [100918-web-web-menu.jpg](100918-web-web-menu.jpg) |
| 10:09:18 | [100918-web-web-photo-key-preview.jpg](100918-web-web-photo-key-preview.jpg) |
| 10:09:18 | [100918-web-web-photo-preview.jpg](100918-web-web-photo-preview.jpg) |
| 10:09:18 | [100918-web-web-ride.jpg](100918-web-web-ride.jpg) |
| 10:09:18 | [100918-web-web-riders.jpg](100918-web-web-riders.jpg) |
| 10:09:18 | [100918-web-web-settings.jpg](100918-web-web-settings.jpg) |
| 10:09:18 | [100918-web-web-strava-recording-downloaded.jpg](100918-web-web-strava-recording-downloaded.jpg) |
| 10:09:18 | [100918-web-web-strava-recording-saved-to-folder.jpg](100918-web-web-strava-recording-saved-to-folder.jpg) |
| 10:09:18 | [100918-web-web-strava-recording.jpg](100918-web-web-strava-recording.jpg) |
| 10:09:18 | [100918-web-web-strava-row.jpg](100918-web-web-strava-row.jpg) |
| 10:09:18 | [100918-web-web-strava-steps.jpg](100918-web-web-strava-steps.jpg) |
| 10:09:18 | [100918-web-web-touch-hints.jpg](100918-web-web-touch-hints.jpg) |
| 10:09:18 | [100918-web-web-touch-hold.jpg](100918-web-web-touch-hold.jpg) |
| 10:09:18 | [100918-web-web-unicorn-flight.jpg](100918-web-web-unicorn-flight.jpg) |
| 10:09:18 | [100918-web-web-unicorn-inspect.jpg](100918-web-web-unicorn-inspect.jpg) |
| 10:09:18 | [100918-web-web-unicorn-menu.jpg](100918-web-web-unicorn-menu.jpg) |
| 10:09:18 | [100918-web-web-weather.jpg](100918-web-web-weather.jpg) |
| 10:09:18 | [100918-web-web-workout-map.jpg](100918-web-web-workout-map.jpg) |
| 10:09:18 | [100918-web-web.jpg](100918-web-web.jpg) |
| 10:41:32 | [104132-9b473c55-shot-wayland-camera-stick-side.jpg](104132-9b473c55-shot-wayland-camera-stick-side.jpg) |
| 10:41:44 | [104144-9b473c55-shot-wayland-camera-stick-front.jpg](104144-9b473c55-shot-wayland-camera-stick-front.jpg) |
| 10:41:55 | [104155-9b473c55-shot-wayland-camera-stick-top.jpg](104155-9b473c55-shot-wayland-camera-stick-top.jpg) |
| 10:42:07 | [104207-9b473c55-shot-wayland-camera-stick-return.jpg](104207-9b473c55-shot-wayland-camera-stick-return.jpg) |
| 10:42:14 | [104214-9b473c55-shot-wayland-menu-camera-page.jpg](104214-9b473c55-shot-wayland-menu-camera-page.jpg) |
| 10:42:41 | [104241-9b473c55-video-wayland-camera-stick-video.jpg](104241-9b473c55-video-wayland-camera-stick-video.jpg) |
| 10:42:41 | [104241-9b473c55-video-wayland-camera-stick-video.mp4](104241-9b473c55-video-wayland-camera-stick-video.mp4) |
| 10:43:43 | [104343-9b473c55-shot-camera-stick-side.jpg](104343-9b473c55-shot-camera-stick-side.jpg) |
| 10:44:26 | [104426-web-web-calendar-select.jpg](104426-web-web-calendar-select.jpg) |
| 10:44:26 | [104426-web-web-calendar.jpg](104426-web-web-calendar.jpg) |
| 10:44:26 | [104426-web-web-console.jpg](104426-web-web-console.jpg) |
| 10:44:26 | [104426-web-web-damage-crash.jpg](104426-web-web-damage-crash.jpg) |
| 10:44:26 | [104426-web-web-damage-fresh.jpg](104426-web-web-damage-fresh.jpg) |
| 10:44:26 | [104426-web-web-devices-collapsed.jpg](104426-web-web-devices-collapsed.jpg) |
| 10:44:26 | [104426-web-web-devices-expanded.jpg](104426-web-web-devices-expanded.jpg) |
| 10:44:26 | [104426-web-web-gamepad.jpg](104426-web-web-gamepad.jpg) |
| 10:44:26 | [104426-web-web-gps.jpg](104426-web-web-gps.jpg) |
| 10:44:26 | [104426-web-web-history-delete.jpg](104426-web-web-history-delete.jpg) |
| 10:44:26 | [104426-web-web-history-ride-file.jpg](104426-web-web-history-ride-file.jpg) |
| 10:44:26 | [104426-web-web-history-ride-map.jpg](104426-web-web-history-ride-map.jpg) |
| 10:44:26 | [104426-web-web-hud.jpg](104426-web-web-hud.jpg) |
| 10:44:26 | [104426-web-web-input-mapping-capture.jpg](104426-web-web-input-mapping-capture.jpg) |
| 10:44:26 | [104426-web-web-input-mapping-junctions.jpg](104426-web-web-input-mapping-junctions.jpg) |
| 10:44:26 | [104426-web-web-input-mapping-swapped.jpg](104426-web-web-input-mapping-swapped.jpg) |
| 10:44:26 | [104426-web-web-input-mapping.jpg](104426-web-web-input-mapping.jpg) |
| 10:44:26 | [104426-web-web-join.jpg](104426-web-web-join.jpg) |
| 10:44:26 | [104426-web-web-menu.jpg](104426-web-web-menu.jpg) |
| 10:44:26 | [104426-web-web-pad-camera-after.jpg](104426-web-web-pad-camera-after.jpg) |
| 10:44:26 | [104426-web-web-pad-camera-before.jpg](104426-web-web-pad-camera-before.jpg) |
| 10:44:26 | [104426-web-web-photo-key-preview.jpg](104426-web-web-photo-key-preview.jpg) |
| 10:44:26 | [104426-web-web-photo-preview.jpg](104426-web-web-photo-preview.jpg) |
| 10:44:26 | [104426-web-web-ride.jpg](104426-web-web-ride.jpg) |
| 10:44:26 | [104426-web-web-riders.jpg](104426-web-web-riders.jpg) |
| 10:44:26 | [104426-web-web-settings.jpg](104426-web-web-settings.jpg) |
| 10:44:26 | [104426-web-web-strava-recording-downloaded.jpg](104426-web-web-strava-recording-downloaded.jpg) |
| 10:44:26 | [104426-web-web-strava-recording-saved-to-folder.jpg](104426-web-web-strava-recording-saved-to-folder.jpg) |
| 10:44:26 | [104426-web-web-strava-recording.jpg](104426-web-web-strava-recording.jpg) |
| 10:44:26 | [104426-web-web-strava-row.jpg](104426-web-web-strava-row.jpg) |
| 10:44:26 | [104426-web-web-strava-steps.jpg](104426-web-web-strava-steps.jpg) |
| 10:44:26 | [104426-web-web-touch-hints.jpg](104426-web-web-touch-hints.jpg) |
| 10:44:26 | [104426-web-web-touch-hold.jpg](104426-web-web-touch-hold.jpg) |
| 10:44:26 | [104426-web-web-unicorn-flight.jpg](104426-web-web-unicorn-flight.jpg) |
| 10:44:26 | [104426-web-web-unicorn-inspect.jpg](104426-web-web-unicorn-inspect.jpg) |
| 10:44:26 | [104426-web-web-unicorn-menu.jpg](104426-web-web-unicorn-menu.jpg) |
| 10:44:26 | [104426-web-web-weather.jpg](104426-web-web-weather.jpg) |
| 10:44:26 | [104426-web-web-workout-map.jpg](104426-web-web-workout-map.jpg) |
| 10:44:26 | [104426-web-web.jpg](104426-web-web.jpg) |
| 10:45:45 | [104545-9b473c55-video-camera-stick-video.jpg](104545-9b473c55-video-camera-stick-video.jpg) |
| 10:45:45 | [104545-9b473c55-video-camera-stick-video.mp4](104545-9b473c55-video-camera-stick-video.mp4) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](105721-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-controls-hidden-note.png](105721-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-controls-hidden.png](105721-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-controls-shown.png](105721-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-end.png](105721-web-touch-web-touch-chromium-phone-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-faster.png](105721-web-touch-web-touch-chromium-phone-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](105721-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](105721-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-end.png](105721-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-faster.png](105721-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-left-handed.png](105721-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](105721-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-menu.png](105721-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-landscape-slower.png](105721-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-left-handed.png](105721-web-touch-web-touch-chromium-phone-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-controls.png](105721-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-settings.png](105721-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-text-field.png](105721-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-touch-controls.png](105721-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-touch-off.png](105721-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](105721-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu-world-traffic.png](105721-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-menu.png](105721-web-touch-web-touch-chromium-phone-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-session.webm](105721-web-touch-web-touch-chromium-phone-session.webm) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-slower.png](105721-web-touch-web-touch-chromium-phone-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-phone-stopped.png](105721-web-touch-web-touch-chromium-phone-stopped.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](105721-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](105721-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-controls-hidden.png](105721-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-controls-shown.png](105721-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-end.png](105721-web-touch-web-touch-chromium-tablet-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-faster.png](105721-web-touch-web-touch-chromium-tablet-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](105721-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](105721-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-end.png](105721-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-faster.png](105721-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](105721-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-menu.png](105721-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-landscape-slower.png](105721-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-left-handed.png](105721-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-controls.png](105721-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-settings.png](105721-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](105721-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-touch-off.png](105721-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](105721-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](105721-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-menu.png](105721-web-touch-web-touch-chromium-tablet-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-chromium-tablet-slower.png](105721-web-touch-web-touch-chromium-tablet-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](105721-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-controls-hidden-note.png](105721-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-controls-hidden.png](105721-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-controls-shown.png](105721-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-end.png](105721-web-touch-web-touch-webkit-phone-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-faster.png](105721-web-touch-web-touch-webkit-phone-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](105721-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](105721-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-end.png](105721-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-faster.png](105721-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-left-handed.png](105721-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](105721-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-menu.png](105721-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-landscape-slower.png](105721-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-left-handed.png](105721-web-touch-web-touch-webkit-phone-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-controls.png](105721-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-settings.png](105721-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-text-field.png](105721-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-touch-controls.png](105721-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-touch-off.png](105721-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](105721-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu-world-traffic.png](105721-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-menu.png](105721-web-touch-web-touch-webkit-phone-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-session.webm](105721-web-touch-web-touch-webkit-phone-session.webm) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-slower.png](105721-web-touch-web-touch-webkit-phone-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-phone-stopped.png](105721-web-touch-web-touch-webkit-phone-stopped.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](105721-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](105721-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-controls-hidden.png](105721-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-controls-shown.png](105721-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-end.png](105721-web-touch-web-touch-webkit-tablet-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-faster.png](105721-web-touch-web-touch-webkit-tablet-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](105721-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](105721-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-end.png](105721-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-faster.png](105721-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](105721-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-menu.png](105721-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-landscape-slower.png](105721-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-left-handed.png](105721-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-controls.png](105721-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-settings.png](105721-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](105721-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-touch-off.png](105721-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](105721-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](105721-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-menu.png](105721-web-touch-web-touch-webkit-tablet-menu.png) |
| 10:57:21 | [105721-web-touch-web-touch-webkit-tablet-slower.png](105721-web-touch-web-touch-webkit-tablet-slower.png) |
| 11:06:58 | [110658-9b473c55-shot-ocw.jpg](110658-9b473c55-shot-ocw.jpg) |
| 11:07:08 | [110708-9b473c55-shot-wayland-ocw-wayland.jpg](110708-9b473c55-shot-wayland-ocw-wayland.jpg) |
| 11:08:33 | [110833-account-workshop-01-login-desktop.jpg](110833-account-workshop-01-login-desktop.jpg) |
| 11:09:02 | [110902-account-workshop-01-login-phone.jpg](110902-account-workshop-01-login-phone.jpg) |
| 11:09:02 | [110902-account-workshop-02-account-desktop.jpg](110902-account-workshop-02-account-desktop.jpg) |
| 11:09:02 | [110902-account-workshop-02-account-phone.jpg](110902-account-workshop-02-account-phone.jpg) |
| 11:09:31 | [110931-account-workshop-03-continue-desktop.jpg](110931-account-workshop-03-continue-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-04-workshop-desktop.jpg](110931-account-workshop-04-workshop-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-04-workshop-phone.jpg](110931-account-workshop-04-workshop-phone.jpg) |
| 11:09:31 | [110931-account-workshop-05-account-bikes-desktop.jpg](110931-account-workshop-05-account-bikes-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-05-account-bikes-phone.jpg](110931-account-workshop-05-account-bikes-phone.jpg) |
| 11:09:31 | [110931-account-workshop-06-mirror-desktop.jpg](110931-account-workshop-06-mirror-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-06-mirror-phone.jpg](110931-account-workshop-06-mirror-phone.jpg) |
| 11:09:31 | [110931-account-workshop-07-mirror-jersey-desktop.jpg](110931-account-workshop-07-mirror-jersey-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-08-account-after-desktop.jpg](110931-account-workshop-08-account-after-desktop.jpg) |
| 11:09:31 | [110931-account-workshop-08-account-after-phone.jpg](110931-account-workshop-08-account-after-phone.jpg) |
| 11:17:37 | [111737-account-start-new-local-rider.jpg](111737-account-start-new-local-rider.jpg) |
| 11:18:55 | [111855-account-start-new-account.jpg](111855-account-start-new-account.jpg) |
| 11:19:20 | [111920-account-start-purchase.jpg](111920-account-start-purchase.jpg) |
| 11:19:35 | [111935-account-start-second-device.jpg](111935-account-start-second-device.jpg) |
| 11:21:11 | [112111-account-workshop-04-workshop-desktop.jpg](112111-account-workshop-04-workshop-desktop.jpg) |
| 11:21:11 | [112111-account-workshop-04-workshop-phone.jpg](112111-account-workshop-04-workshop-phone.jpg) |
| 11:21:11 | [112111-account-workshop-06-mirror-desktop.jpg](112111-account-workshop-06-mirror-desktop.jpg) |
| 11:21:11 | [112111-account-workshop-06-mirror-phone.jpg](112111-account-workshop-06-mirror-phone.jpg) |
| 11:21:11 | [112111-account-workshop-07-mirror-jersey-desktop.jpg](112111-account-workshop-07-mirror-jersey-desktop.jpg) |
| 11:34:26 | [113426-2026-12-01-merge-cam-marge-2026-12-01-140a8adb-shot-ocw.jpg](113426-2026-12-01-merge-cam-marge-2026-12-01-140a8adb-shot-ocw.jpg) |
| 11:34:33 | [113433-web-web-calendar-select.jpg](113433-web-web-calendar-select.jpg) |
| 11:34:33 | [113433-web-web-calendar.jpg](113433-web-web-calendar.jpg) |
| 11:34:33 | [113433-web-web-console.jpg](113433-web-web-console.jpg) |
| 11:34:33 | [113433-web-web-damage-crash.jpg](113433-web-web-damage-crash.jpg) |
| 11:34:33 | [113433-web-web-damage-fresh.jpg](113433-web-web-damage-fresh.jpg) |
| 11:34:33 | [113433-web-web-devices-collapsed.jpg](113433-web-web-devices-collapsed.jpg) |
| 11:34:33 | [113433-web-web-devices-expanded.jpg](113433-web-web-devices-expanded.jpg) |
| 11:34:33 | [113433-web-web-downloads-OCW-2026-12-01-11-36-10.jpg](113433-web-web-downloads-OCW-2026-12-01-11-36-10.jpg) |
| 11:34:33 | [113433-web-web-downloads-OCW-2026-12-01-11-36-15.jpg](113433-web-web-downloads-OCW-2026-12-01-11-36-15.jpg) |
| 11:34:33 | [113433-web-web-downloads-ocw-2026-12-01-11-36-43.webm](113433-web-web-downloads-ocw-2026-12-01-11-36-43.webm) |
| 11:34:33 | [113433-web-web-gamepad.jpg](113433-web-web-gamepad.jpg) |
| 11:34:33 | [113433-web-web-gps.jpg](113433-web-web-gps.jpg) |
| 11:34:33 | [113433-web-web-history-delete.jpg](113433-web-web-history-delete.jpg) |
| 11:34:33 | [113433-web-web-history-ride-file.jpg](113433-web-web-history-ride-file.jpg) |
| 11:34:33 | [113433-web-web-history-ride-map.jpg](113433-web-web-history-ride-map.jpg) |
| 11:34:33 | [113433-web-web-hud.jpg](113433-web-web-hud.jpg) |
| 11:34:33 | [113433-web-web-input-mapping-capture.jpg](113433-web-web-input-mapping-capture.jpg) |
| 11:34:33 | [113433-web-web-input-mapping-junctions.jpg](113433-web-web-input-mapping-junctions.jpg) |
| 11:34:33 | [113433-web-web-input-mapping-swapped.jpg](113433-web-web-input-mapping-swapped.jpg) |
| 11:34:33 | [113433-web-web-input-mapping.jpg](113433-web-web-input-mapping.jpg) |
| 11:34:33 | [113433-web-web-join.jpg](113433-web-web-join.jpg) |
| 11:34:33 | [113433-web-web-menu.jpg](113433-web-web-menu.jpg) |
| 11:34:33 | [113433-web-web-photo-key-preview.jpg](113433-web-web-photo-key-preview.jpg) |
| 11:34:33 | [113433-web-web-photo-preview.jpg](113433-web-web-photo-preview.jpg) |
| 11:34:33 | [113433-web-web-ride.jpg](113433-web-web-ride.jpg) |
| 11:34:33 | [113433-web-web-riders.jpg](113433-web-web-riders.jpg) |
| 11:34:33 | [113433-web-web-settings.jpg](113433-web-web-settings.jpg) |
| 11:34:33 | [113433-web-web-strava-recording-downloaded.jpg](113433-web-web-strava-recording-downloaded.jpg) |
| 11:34:33 | [113433-web-web-strava-recording-saved-to-folder.jpg](113433-web-web-strava-recording-saved-to-folder.jpg) |
| 11:34:33 | [113433-web-web-strava-recording.jpg](113433-web-web-strava-recording.jpg) |
| 11:34:33 | [113433-web-web-strava-row.jpg](113433-web-web-strava-row.jpg) |
| 11:34:33 | [113433-web-web-strava-steps.jpg](113433-web-web-strava-steps.jpg) |
| 11:34:33 | [113433-web-web-touch-hints.jpg](113433-web-web-touch-hints.jpg) |
| 11:34:33 | [113433-web-web-touch-hold.jpg](113433-web-web-touch-hold.jpg) |
| 11:34:33 | [113433-web-web-unicorn-flight.jpg](113433-web-web-unicorn-flight.jpg) |
| 11:34:33 | [113433-web-web-unicorn-inspect.jpg](113433-web-web-unicorn-inspect.jpg) |
| 11:34:33 | [113433-web-web-unicorn-menu.jpg](113433-web-web-unicorn-menu.jpg) |
| 11:34:33 | [113433-web-web-weather.jpg](113433-web-web-weather.jpg) |
| 11:34:33 | [113433-web-web-workout-map.jpg](113433-web-web-workout-map.jpg) |
| 11:34:33 | [113433-web-web.jpg](113433-web-web.jpg) |
| 11:34:36 | [113436-2026-12-01-merge-cam-marge-2026-12-01-140a8adb-shot-wayland-ocw-wayland.jpg](113436-2026-12-01-merge-cam-marge-2026-12-01-140a8adb-shot-wayland-ocw-wayland.jpg) |
| 11:45:27 | [114527-web-web-account-linked.jpg](114527-web-web-account-linked.jpg) |
| 11:45:27 | [114527-web-web-account-signed-in.jpg](114527-web-web-account-signed-in.jpg) |
| 11:45:27 | [114527-web-web-account-signed-out-phone.jpg](114527-web-web-account-signed-out-phone.jpg) |
| 11:45:27 | [114527-web-web-account-signed-out.jpg](114527-web-web-account-signed-out.jpg) |
| 11:45:27 | [114527-web-web-account-workshop.jpg](114527-web-web-account-workshop.jpg) |
| 11:50:49 | [115049-web-web.jpg](115049-web-web.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-calendar-select.jpg](115134-2026-12-01-merge-cam-marge-web-web-calendar-select.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-calendar.jpg](115134-2026-12-01-merge-cam-marge-web-web-calendar.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-console.jpg](115134-2026-12-01-merge-cam-marge-web-web-console.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-damage-crash.jpg](115134-2026-12-01-merge-cam-marge-web-web-damage-crash.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-damage-fresh.jpg](115134-2026-12-01-merge-cam-marge-web-web-damage-fresh.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-devices-collapsed.jpg](115134-2026-12-01-merge-cam-marge-web-web-devices-collapsed.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-devices-expanded.jpg](115134-2026-12-01-merge-cam-marge-web-web-devices-expanded.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-downloads-OCW-2026-12-01-11-53-08.jpg](115134-2026-12-01-merge-cam-marge-web-web-downloads-OCW-2026-12-01-11-53-08.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-downloads-OCW-2026-12-01-11-53-13.jpg](115134-2026-12-01-merge-cam-marge-web-web-downloads-OCW-2026-12-01-11-53-13.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-downloads-ocw-2026-12-01-11-53-40.webm](115134-2026-12-01-merge-cam-marge-web-web-downloads-ocw-2026-12-01-11-53-40.webm) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-gamepad.jpg](115134-2026-12-01-merge-cam-marge-web-web-gamepad.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-gps.jpg](115134-2026-12-01-merge-cam-marge-web-web-gps.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-history-delete.jpg](115134-2026-12-01-merge-cam-marge-web-web-history-delete.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-history-ride-file.jpg](115134-2026-12-01-merge-cam-marge-web-web-history-ride-file.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-history-ride-map.jpg](115134-2026-12-01-merge-cam-marge-web-web-history-ride-map.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-hud.jpg](115134-2026-12-01-merge-cam-marge-web-web-hud.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-input-mapping-capture.jpg](115134-2026-12-01-merge-cam-marge-web-web-input-mapping-capture.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-input-mapping-junctions.jpg](115134-2026-12-01-merge-cam-marge-web-web-input-mapping-junctions.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-input-mapping-swapped.jpg](115134-2026-12-01-merge-cam-marge-web-web-input-mapping-swapped.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-input-mapping.jpg](115134-2026-12-01-merge-cam-marge-web-web-input-mapping.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-join.jpg](115134-2026-12-01-merge-cam-marge-web-web-join.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-menu.jpg](115134-2026-12-01-merge-cam-marge-web-web-menu.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-pad-camera-after.jpg](115134-2026-12-01-merge-cam-marge-web-web-pad-camera-after.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-pad-camera-before.jpg](115134-2026-12-01-merge-cam-marge-web-web-pad-camera-before.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-photo-key-preview.jpg](115134-2026-12-01-merge-cam-marge-web-web-photo-key-preview.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-photo-preview.jpg](115134-2026-12-01-merge-cam-marge-web-web-photo-preview.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-ride.jpg](115134-2026-12-01-merge-cam-marge-web-web-ride.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-riders.jpg](115134-2026-12-01-merge-cam-marge-web-web-riders.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-settings.jpg](115134-2026-12-01-merge-cam-marge-web-web-settings.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-strava-recording-downloaded.jpg](115134-2026-12-01-merge-cam-marge-web-web-strava-recording-downloaded.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-strava-recording-saved-to-folder.jpg](115134-2026-12-01-merge-cam-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-strava-recording.jpg](115134-2026-12-01-merge-cam-marge-web-web-strava-recording.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-strava-row.jpg](115134-2026-12-01-merge-cam-marge-web-web-strava-row.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-strava-steps.jpg](115134-2026-12-01-merge-cam-marge-web-web-strava-steps.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-touch-hints.jpg](115134-2026-12-01-merge-cam-marge-web-web-touch-hints.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-touch-hold.jpg](115134-2026-12-01-merge-cam-marge-web-web-touch-hold.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-unicorn-flight.jpg](115134-2026-12-01-merge-cam-marge-web-web-unicorn-flight.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-unicorn-inspect.jpg](115134-2026-12-01-merge-cam-marge-web-web-unicorn-inspect.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-unicorn-menu.jpg](115134-2026-12-01-merge-cam-marge-web-web-unicorn-menu.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-weather.jpg](115134-2026-12-01-merge-cam-marge-web-web-weather.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web-workout-map.jpg](115134-2026-12-01-merge-cam-marge-web-web-workout-map.jpg) |
| 11:51:34 | [115134-2026-12-01-merge-cam-marge-web-web.jpg](115134-2026-12-01-merge-cam-marge-web-web.jpg) |
| 11:52:27 | [115227-account-workshop-06-mirror-desktop.jpg](115227-account-workshop-06-mirror-desktop.jpg) |
| 11:52:27 | [115227-account-workshop-06-mirror-phone.jpg](115227-account-workshop-06-mirror-phone.jpg) |
| 11:52:27 | [115227-account-workshop-07-mirror-jersey-desktop.jpg](115227-account-workshop-07-mirror-jersey-desktop.jpg) |
| 12:03:09 | [120309-5432e782-shot-ocw.jpg](120309-5432e782-shot-ocw.jpg) |
| 12:03:19 | [120319-5432e782-shot-wayland-ocw-wayland.jpg](120319-5432e782-shot-wayland-ocw-wayland.jpg) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-text-field.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-session.webm](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-session.webm) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-stopped.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-phone-stopped.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffi.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffi.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-chromium-tablet-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-text-field.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-session.webm](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-session.webm) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-stopped.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-phone-stopped.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-end.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-left-handed.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-settings.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-menu.png) |
| 12:03:50 | [120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-slower.png](120350-2026-12-01-merge-cam-marge-web-touch-web-touch-webkit-tablet-slower.png) |
| 12:05:28 | [120528-web-web-account-linked.jpg](120528-web-web-account-linked.jpg) |
| 12:05:28 | [120528-web-web-account-second-client.jpg](120528-web-web-account-second-client.jpg) |
| 12:05:28 | [120528-web-web-account-signed-in.jpg](120528-web-web-account-signed-in.jpg) |
| 12:05:28 | [120528-web-web-account-signed-out-phone.jpg](120528-web-web-account-signed-out-phone.jpg) |
| 12:05:28 | [120528-web-web-account-signed-out.jpg](120528-web-web-account-signed-out.jpg) |
| 12:05:28 | [120528-web-web-account-workshop.jpg](120528-web-web-account-workshop.jpg) |
| 13:20:09 | [132009-account-workshop-live-20261201-live-signin.jpg](132009-account-workshop-live-20261201-live-signin.jpg) |
| 13:30:26 | [133026-account-pages-01-login-desktop-light.png](133026-account-pages-01-login-desktop-light.png) |
| 13:30:27 | [133027-account-pages-01-login-desktop-dark.png](133027-account-pages-01-login-desktop-dark.png) |
| 13:30:27 | [133027-account-pages-01-login-phone-dark.png](133027-account-pages-01-login-phone-dark.png) |
| 13:30:27 | [133027-account-pages-01-login-phone-light.png](133027-account-pages-01-login-phone-light.png) |
| 13:30:27 | [133027-account-pages-02-create-desktop-dark.png](133027-account-pages-02-create-desktop-dark.png) |
| 13:30:27 | [133027-account-pages-02-create-desktop-light.png](133027-account-pages-02-create-desktop-light.png) |
| 13:30:27 | [133027-account-pages-02-create-phone-light.png](133027-account-pages-02-create-phone-light.png) |
| 13:30:28 | [133028-account-pages-02-create-phone-dark.png](133028-account-pages-02-create-phone-dark.png) |
| 13:30:28 | [133028-account-pages-03-signup-desktop-dark.png](133028-account-pages-03-signup-desktop-dark.png) |
| 13:30:28 | [133028-account-pages-03-signup-desktop-light.png](133028-account-pages-03-signup-desktop-light.png) |
| 13:30:28 | [133028-account-pages-03-signup-phone-dark.png](133028-account-pages-03-signup-phone-dark.png) |
| 13:30:28 | [133028-account-pages-03-signup-phone-light.png](133028-account-pages-03-signup-phone-light.png) |
| 13:30:31 | [133031-account-pages-04-overview-desktop-light.png](133031-account-pages-04-overview-desktop-light.png) |
| 13:30:31 | [133031-account-pages-04-overview-phone-light.png](133031-account-pages-04-overview-phone-light.png) |
| 13:30:32 | [133032-account-pages-04-overview-desktop-dark.png](133032-account-pages-04-overview-desktop-dark.png) |
| 13:30:32 | [133032-account-pages-04-overview-phone-dark.png](133032-account-pages-04-overview-phone-dark.png) |
| 13:30:32 | [133032-account-pages-05-profile-desktop-dark.png](133032-account-pages-05-profile-desktop-dark.png) |
| 13:30:32 | [133032-account-pages-05-profile-desktop-light.png](133032-account-pages-05-profile-desktop-light.png) |
| 13:30:32 | [133032-account-pages-05-profile-phone-dark.png](133032-account-pages-05-profile-phone-dark.png) |
| 13:30:32 | [133032-account-pages-05-profile-phone-light.png](133032-account-pages-05-profile-phone-light.png) |
| 13:30:33 | [133033-account-pages-06-profile-error-desktop-dark.png](133033-account-pages-06-profile-error-desktop-dark.png) |
| 13:30:33 | [133033-account-pages-06-profile-error-desktop-light.png](133033-account-pages-06-profile-error-desktop-light.png) |
| 13:30:33 | [133033-account-pages-06-profile-error-phone-dark.png](133033-account-pages-06-profile-error-phone-dark.png) |
| 13:30:33 | [133033-account-pages-06-profile-error-phone-light.png](133033-account-pages-06-profile-error-phone-light.png) |
| 13:30:33 | [133033-account-pages-07-profile-saved-desktop-light.png](133033-account-pages-07-profile-saved-desktop-light.png) |
| 13:30:34 | [133034-account-pages-07-profile-saved-desktop-dark.png](133034-account-pages-07-profile-saved-desktop-dark.png) |
| 13:30:34 | [133034-account-pages-07-profile-saved-phone-dark.png](133034-account-pages-07-profile-saved-phone-dark.png) |
| 13:30:34 | [133034-account-pages-07-profile-saved-phone-light.png](133034-account-pages-07-profile-saved-phone-light.png) |
| 13:30:34 | [133034-account-pages-08-security-desktop-dark.png](133034-account-pages-08-security-desktop-dark.png) |
| 13:30:34 | [133034-account-pages-08-security-desktop-light.png](133034-account-pages-08-security-desktop-light.png) |
| 13:30:34 | [133034-account-pages-08-security-phone-light.png](133034-account-pages-08-security-phone-light.png) |
| 13:30:35 | [133035-account-pages-08-security-phone-dark.png](133035-account-pages-08-security-phone-dark.png) |
| 13:30:35 | [133035-account-pages-09-data-desktop-dark.png](133035-account-pages-09-data-desktop-dark.png) |
| 13:30:35 | [133035-account-pages-09-data-desktop-light.png](133035-account-pages-09-data-desktop-light.png) |
| 13:30:35 | [133035-account-pages-09-data-phone-dark.png](133035-account-pages-09-data-phone-dark.png) |
| 13:30:35 | [133035-account-pages-09-data-phone-light.png](133035-account-pages-09-data-phone-light.png) |
| 13:30:36 | [133036-account-pages-10-overview-de-desktop-dark.png](133036-account-pages-10-overview-de-desktop-dark.png) |
| 13:30:36 | [133036-account-pages-10-overview-de-desktop-light.png](133036-account-pages-10-overview-de-desktop-light.png) |
| 13:30:36 | [133036-account-pages-10-overview-de-phone-dark.png](133036-account-pages-10-overview-de-phone-dark.png) |
| 13:30:36 | [133036-account-pages-10-overview-de-phone-light.png](133036-account-pages-10-overview-de-phone-light.png) |
| 13:30:36 | [133036-account-pages-11-profile-de-desktop-light.png](133036-account-pages-11-profile-de-desktop-light.png) |
| 13:30:36 | [133036-account-pages-11-profile-de-phone-light.png](133036-account-pages-11-profile-de-phone-light.png) |
| 13:30:37 | [133037-account-pages-11-profile-de-desktop-dark.png](133037-account-pages-11-profile-de-desktop-dark.png) |
| 13:30:37 | [133037-account-pages-11-profile-de-phone-dark.png](133037-account-pages-11-profile-de-phone-dark.png) |
| 13:30:37 | [133037-account-pages-12-delete-desktop-dark.png](133037-account-pages-12-delete-desktop-dark.png) |
| 13:30:37 | [133037-account-pages-12-delete-desktop-light.png](133037-account-pages-12-delete-desktop-light.png) |
| 13:30:37 | [133037-account-pages-12-delete-phone-dark.png](133037-account-pages-12-delete-phone-dark.png) |
| 13:30:37 | [133037-account-pages-12-delete-phone-light.png](133037-account-pages-12-delete-phone-light.png) |
| 13:30:38 | [133038-account-pages-13-signed-out-desktop-dark.png](133038-account-pages-13-signed-out-desktop-dark.png) |
| 13:30:38 | [133038-account-pages-13-signed-out-desktop-light.png](133038-account-pages-13-signed-out-desktop-light.png) |
| 13:30:38 | [133038-account-pages-13-signed-out-phone-dark.png](133038-account-pages-13-signed-out-phone-dark.png) |
| 13:30:38 | [133038-account-pages-13-signed-out-phone-light.png](133038-account-pages-13-signed-out-phone-light.png) |
| 13:30:41 | [133041-account-pages-14-device-desktop-light.png](133041-account-pages-14-device-desktop-light.png) |
| 13:30:42 | [133042-account-pages-14-device-desktop-dark.png](133042-account-pages-14-device-desktop-dark.png) |
| 13:30:42 | [133042-account-pages-14-device-phone-dark.png](133042-account-pages-14-device-phone-dark.png) |
| 13:30:42 | [133042-account-pages-14-device-phone-light.png](133042-account-pages-14-device-phone-light.png) |
| 14:12:13 | [141213-scenes-2026-12-01-home-andorra-r1-home-andorra-envalira.jpg](141213-scenes-2026-12-01-home-andorra-r1-home-andorra-envalira.jpg) |
| 14:12:30 | [141230-scenes-2026-12-01-home-andorra-r1-home-andorra-grau-roig.jpg](141230-scenes-2026-12-01-home-andorra-r1-home-andorra-grau-roig.jpg) |
| 14:12:46 | [141246-scenes-2026-12-01-home-andorra-r1-home-andorra-arcalis.jpg](141246-scenes-2026-12-01-home-andorra-r1-home-andorra-arcalis.jpg) |
| 14:13:03 | [141303-scenes-2026-12-01-home-andorra-r1-home-andorra-gallina.jpg](141303-scenes-2026-12-01-home-andorra-r1-home-andorra-gallina.jpg) |
| 14:13:19 | [141319-scenes-2026-12-01-home-andorra-r1-home-andorra-vella.jpg](141319-scenes-2026-12-01-home-andorra-r1-home-andorra-vella.jpg) |
| 14:13:36 | [141336-scenes-2026-12-01-home-andorra-r1-home-andorra-envalira-high.jpg](141336-scenes-2026-12-01-home-andorra-r1-home-andorra-envalira-high.jpg) |
| 14:14:39 | [141439-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-early.jpg](141439-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-early.jpg) |
| 14:14:55 | [141455-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-low.jpg](141455-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-low.jpg) |
| 14:15:12 | [141512-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-wide.jpg](141512-scenes-2026-12-01-home-andorra-r2-home-andorra-grau-roig-wide.jpg) |
| 14:15:28 | [141528-scenes-2026-12-01-home-andorra-r2-home-andorra-envalira-may.jpg](141528-scenes-2026-12-01-home-andorra-r2-home-andorra-envalira-may.jpg) |
| 14:15:45 | [141545-scenes-2026-12-01-home-andorra-r2-home-andorra-arcalis-low.jpg](141545-scenes-2026-12-01-home-andorra-r2-home-andorra-arcalis-low.jpg) |
| 14:16:01 | [141601-scenes-2026-12-01-home-andorra-r2-home-andorra-encamp.jpg](141601-scenes-2026-12-01-home-andorra-r2-home-andorra-encamp.jpg) |
| 15:56:20 | [155620-portrait-det-1-5975982ec2b120aa-128.png](155620-portrait-det-1-5975982ec2b120aa-128.png) |
| 15:56:20 | [155620-portrait-det-1-5975982ec2b120aa-512.png](155620-portrait-det-1-5975982ec2b120aa-512.png) |
| 15:56:20 | [155620-portrait-det-1-5975982ec2b120aa-64.png](155620-portrait-det-1-5975982ec2b120aa-64.png) |
| 15:56:21 | [155621-portrait-det-2-bae4a42f01e32694-128.png](155621-portrait-det-2-bae4a42f01e32694-128.png) |
| 15:56:21 | [155621-portrait-det-2-bae4a42f01e32694-512.png](155621-portrait-det-2-bae4a42f01e32694-512.png) |
| 15:56:21 | [155621-portrait-det-2-bae4a42f01e32694-64.png](155621-portrait-det-2-bae4a42f01e32694-64.png) |
| 15:58:13 | [155813-portrait-golden-run-seed-1-5975982ec2b120aa-128.png](155813-portrait-golden-run-seed-1-5975982ec2b120aa-128.png) |
| 15:58:13 | [155813-portrait-golden-run-seed-1-5975982ec2b120aa-512.png](155813-portrait-golden-run-seed-1-5975982ec2b120aa-512.png) |
| 15:58:13 | [155813-portrait-golden-run-seed-1-5975982ec2b120aa-64.png](155813-portrait-golden-run-seed-1-5975982ec2b120aa-64.png) |
| 15:58:14 | [155814-portrait-golden-run-seed-2-bae4a42f01e32694-128.png](155814-portrait-golden-run-seed-2-bae4a42f01e32694-128.png) |
| 15:58:14 | [155814-portrait-golden-run-seed-2-bae4a42f01e32694-512.png](155814-portrait-golden-run-seed-2-bae4a42f01e32694-512.png) |
| 15:58:14 | [155814-portrait-golden-run-seed-2-bae4a42f01e32694-64.png](155814-portrait-golden-run-seed-2-bae4a42f01e32694-64.png) |
| 15:58:15 | [155815-portrait-golden-run-seed-3-ee3505e778e49294-128.png](155815-portrait-golden-run-seed-3-ee3505e778e49294-128.png) |
| 15:58:15 | [155815-portrait-golden-run-seed-3-ee3505e778e49294-512.png](155815-portrait-golden-run-seed-3-ee3505e778e49294-512.png) |
| 15:58:15 | [155815-portrait-golden-run-seed-3-ee3505e778e49294-64.png](155815-portrait-golden-run-seed-3-ee3505e778e49294-64.png) |
| 16:00:35 | [160035-portrait-shots-seed-4-73c443e3930b0e71-128.png](160035-portrait-shots-seed-4-73c443e3930b0e71-128.png) |
| 16:00:35 | [160035-portrait-shots-seed-4-73c443e3930b0e71-512.png](160035-portrait-shots-seed-4-73c443e3930b0e71-512.png) |
| 16:00:35 | [160035-portrait-shots-seed-4-73c443e3930b0e71-64.png](160035-portrait-shots-seed-4-73c443e3930b0e71-64.png) |
| 16:00:35 | [160035-portrait-shots-seed-4-dark.png](160035-portrait-shots-seed-4-dark.png) |
| 16:00:35 | [160035-portrait-shots-seed-4-light.png](160035-portrait-shots-seed-4-light.png) |
| 16:00:36 | [160036-portrait-shots-seed-5-6ccbf37e6bd57149-128.png](160036-portrait-shots-seed-5-6ccbf37e6bd57149-128.png) |
| 16:00:36 | [160036-portrait-shots-seed-5-6ccbf37e6bd57149-512.png](160036-portrait-shots-seed-5-6ccbf37e6bd57149-512.png) |
| 16:00:36 | [160036-portrait-shots-seed-5-6ccbf37e6bd57149-64.png](160036-portrait-shots-seed-5-6ccbf37e6bd57149-64.png) |
| 16:00:36 | [160036-portrait-shots-seed-5-dark.png](160036-portrait-shots-seed-5-dark.png) |
| 16:00:36 | [160036-portrait-shots-seed-5-light.png](160036-portrait-shots-seed-5-light.png) |
| 16:00:37 | [160037-portrait-shots-seed-6-bfdca555a2f0eb13-128.png](160037-portrait-shots-seed-6-bfdca555a2f0eb13-128.png) |
| 16:00:37 | [160037-portrait-shots-seed-6-bfdca555a2f0eb13-512.png](160037-portrait-shots-seed-6-bfdca555a2f0eb13-512.png) |
| 16:00:37 | [160037-portrait-shots-seed-6-bfdca555a2f0eb13-64.png](160037-portrait-shots-seed-6-bfdca555a2f0eb13-64.png) |
| 16:00:37 | [160037-portrait-shots-seed-6-dark.png](160037-portrait-shots-seed-6-dark.png) |
| 16:00:37 | [160037-portrait-shots-seed-6-light.png](160037-portrait-shots-seed-6-light.png) |
| 16:00:38 | [160038-portrait-shots-seed-7-01265565d0bc971e-128.png](160038-portrait-shots-seed-7-01265565d0bc971e-128.png) |
| 16:00:38 | [160038-portrait-shots-seed-7-01265565d0bc971e-512.png](160038-portrait-shots-seed-7-01265565d0bc971e-512.png) |
| 16:00:38 | [160038-portrait-shots-seed-7-01265565d0bc971e-64.png](160038-portrait-shots-seed-7-01265565d0bc971e-64.png) |
| 16:00:38 | [160038-portrait-shots-seed-7-dark.png](160038-portrait-shots-seed-7-dark.png) |
| 16:00:38 | [160038-portrait-shots-seed-7-light.png](160038-portrait-shots-seed-7-light.png) |
| 16:00:39 | [160039-portrait-shots-seed-8-83de7d689cfc6555-128.png](160039-portrait-shots-seed-8-83de7d689cfc6555-128.png) |
| 16:00:39 | [160039-portrait-shots-seed-8-83de7d689cfc6555-512.png](160039-portrait-shots-seed-8-83de7d689cfc6555-512.png) |
| 16:00:39 | [160039-portrait-shots-seed-8-83de7d689cfc6555-64.png](160039-portrait-shots-seed-8-83de7d689cfc6555-64.png) |
| 16:00:39 | [160039-portrait-shots-seed-8-dark.png](160039-portrait-shots-seed-8-dark.png) |
| 16:00:39 | [160039-portrait-shots-seed-8-light.png](160039-portrait-shots-seed-8-light.png) |
| 16:00:40 | [160040-portrait-shots-seed-9-b1581191edec1fef-128.png](160040-portrait-shots-seed-9-b1581191edec1fef-128.png) |
| 16:00:40 | [160040-portrait-shots-seed-9-b1581191edec1fef-512.png](160040-portrait-shots-seed-9-b1581191edec1fef-512.png) |
| 16:00:40 | [160040-portrait-shots-seed-9-b1581191edec1fef-64.png](160040-portrait-shots-seed-9-b1581191edec1fef-64.png) |
| 16:00:40 | [160040-portrait-shots-seed-9-dark.png](160040-portrait-shots-seed-9-dark.png) |
| 16:00:40 | [160040-portrait-shots-seed-9-light.png](160040-portrait-shots-seed-9-light.png) |
| 16:00:43 | [160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-128.png](160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-128.png) |
| 16:00:43 | [160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-512.png](160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-512.png) |
| 16:00:43 | [160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-64.png](160043-portrait-shots-seed-5-helmet-1e8cdb3a11502f92-64.png) |
| 16:00:43 | [160043-portrait-shots-seed-5-helmet-dark.png](160043-portrait-shots-seed-5-helmet-dark.png) |
| 16:00:43 | [160043-portrait-shots-seed-5-helmet-light.png](160043-portrait-shots-seed-5-helmet-light.png) |
| 16:00:44 | [160044-portrait-shots-seed-7-cap-1c085de9b1a43778-128.png](160044-portrait-shots-seed-7-cap-1c085de9b1a43778-128.png) |
| 16:00:44 | [160044-portrait-shots-seed-7-cap-1c085de9b1a43778-512.png](160044-portrait-shots-seed-7-cap-1c085de9b1a43778-512.png) |
| 16:00:44 | [160044-portrait-shots-seed-7-cap-1c085de9b1a43778-64.png](160044-portrait-shots-seed-7-cap-1c085de9b1a43778-64.png) |
| 16:00:44 | [160044-portrait-shots-seed-7-cap-dark.png](160044-portrait-shots-seed-7-cap-dark.png) |
| 16:00:44 | [160044-portrait-shots-seed-7-cap-light.png](160044-portrait-shots-seed-7-cap-light.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-1-5975982ec2b120aa-128.png](160045-portrait-gpu-run-seed-1-5975982ec2b120aa-128.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-1-5975982ec2b120aa-512.png](160045-portrait-gpu-run-seed-1-5975982ec2b120aa-512.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-1-5975982ec2b120aa-64.png](160045-portrait-gpu-run-seed-1-5975982ec2b120aa-64.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-2-bae4a42f01e32694-128.png](160045-portrait-gpu-run-seed-2-bae4a42f01e32694-128.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-2-bae4a42f01e32694-512.png](160045-portrait-gpu-run-seed-2-bae4a42f01e32694-512.png) |
| 16:00:45 | [160045-portrait-gpu-run-seed-2-bae4a42f01e32694-64.png](160045-portrait-gpu-run-seed-2-bae4a42f01e32694-64.png) |
| 16:00:46 | [160046-portrait-gpu-run-seed-3-ee3505e778e49294-128.png](160046-portrait-gpu-run-seed-3-ee3505e778e49294-128.png) |
| 16:00:46 | [160046-portrait-gpu-run-seed-3-ee3505e778e49294-512.png](160046-portrait-gpu-run-seed-3-ee3505e778e49294-512.png) |
| 16:00:46 | [160046-portrait-gpu-run-seed-3-ee3505e778e49294-64.png](160046-portrait-gpu-run-seed-3-ee3505e778e49294-64.png) |
| 16:05:47 | [160547-portrait-desktop-portrait.png](160547-portrait-desktop-portrait.png) |
| 16:17:34 | [161734-portrait-golden-run-seed-2-bae4a42f01e32694-128.png](161734-portrait-golden-run-seed-2-bae4a42f01e32694-128.png) |
| 16:17:34 | [161734-portrait-golden-run-seed-2-bae4a42f01e32694-512.png](161734-portrait-golden-run-seed-2-bae4a42f01e32694-512.png) |
| 16:17:34 | [161734-portrait-golden-run-seed-2-bae4a42f01e32694-64.png](161734-portrait-golden-run-seed-2-bae4a42f01e32694-64.png) |
| 16:17:38 | [161738-portrait-golden-run-seed-3-ee3505e778e49294-128.png](161738-portrait-golden-run-seed-3-ee3505e778e49294-128.png) |
| 16:17:38 | [161738-portrait-golden-run-seed-3-ee3505e778e49294-512.png](161738-portrait-golden-run-seed-3-ee3505e778e49294-512.png) |
| 16:17:38 | [161738-portrait-golden-run-seed-3-ee3505e778e49294-64.png](161738-portrait-golden-run-seed-3-ee3505e778e49294-64.png) |
| 16:17:41 | [161741-portrait-gpu-run-seed-1-5975982ec2b120aa-128.png](161741-portrait-gpu-run-seed-1-5975982ec2b120aa-128.png) |
| 16:17:41 | [161741-portrait-gpu-run-seed-1-5975982ec2b120aa-512.png](161741-portrait-gpu-run-seed-1-5975982ec2b120aa-512.png) |
| 16:17:41 | [161741-portrait-gpu-run-seed-1-5975982ec2b120aa-64.png](161741-portrait-gpu-run-seed-1-5975982ec2b120aa-64.png) |
| 16:17:43 | [161743-portrait-gpu-run-seed-2-bae4a42f01e32694-128.png](161743-portrait-gpu-run-seed-2-bae4a42f01e32694-128.png) |
| 16:17:43 | [161743-portrait-gpu-run-seed-2-bae4a42f01e32694-512.png](161743-portrait-gpu-run-seed-2-bae4a42f01e32694-512.png) |
| 16:17:43 | [161743-portrait-gpu-run-seed-2-bae4a42f01e32694-64.png](161743-portrait-gpu-run-seed-2-bae4a42f01e32694-64.png) |
| 16:17:44 | [161744-portrait-gpu-run-seed-3-ee3505e778e49294-128.png](161744-portrait-gpu-run-seed-3-ee3505e778e49294-128.png) |
| 16:17:44 | [161744-portrait-gpu-run-seed-3-ee3505e778e49294-512.png](161744-portrait-gpu-run-seed-3-ee3505e778e49294-512.png) |
| 16:17:44 | [161744-portrait-gpu-run-seed-3-ee3505e778e49294-64.png](161744-portrait-gpu-run-seed-3-ee3505e778e49294-64.png) |
| 16:17:46 | [161746-portrait-shots-seed-4-73c443e3930b0e71-128.png](161746-portrait-shots-seed-4-73c443e3930b0e71-128.png) |
| 16:17:46 | [161746-portrait-shots-seed-4-73c443e3930b0e71-512.png](161746-portrait-shots-seed-4-73c443e3930b0e71-512.png) |
| 16:17:46 | [161746-portrait-shots-seed-4-73c443e3930b0e71-64.png](161746-portrait-shots-seed-4-73c443e3930b0e71-64.png) |
| 16:17:46 | [161746-portrait-shots-seed-4-light.png](161746-portrait-shots-seed-4-light.png) |
| 16:17:47 | [161747-portrait-shots-seed-4-dark.png](161747-portrait-shots-seed-4-dark.png) |
| 16:17:58 | [161758-portrait-shots-seed-7-cap-1c085de9b1a43778-128.png](161758-portrait-shots-seed-7-cap-1c085de9b1a43778-128.png) |
| 16:17:58 | [161758-portrait-shots-seed-7-cap-1c085de9b1a43778-512.png](161758-portrait-shots-seed-7-cap-1c085de9b1a43778-512.png) |
| 16:17:58 | [161758-portrait-shots-seed-7-cap-1c085de9b1a43778-64.png](161758-portrait-shots-seed-7-cap-1c085de9b1a43778-64.png) |
| 16:17:58 | [161758-portrait-shots-seed-7-cap-light.png](161758-portrait-shots-seed-7-cap-light.png) |
| 16:17:59 | [161759-portrait-shots-seed-7-cap-dark.png](161759-portrait-shots-seed-7-cap-dark.png) |
| 16:19:08 | [161908-portrait-worker-00000000c0ffee00-128.png](161908-portrait-worker-00000000c0ffee00-128.png) |
| 16:19:08 | [161908-portrait-worker-00000000c0ffee00-512.png](161908-portrait-worker-00000000c0ffee00-512.png) |
| 16:19:08 | [161908-portrait-worker-00000000c0ffee00-64.png](161908-portrait-worker-00000000c0ffee00-64.png) |
| 16:22:42 | [162242-7e5cc075-shot-wayland-readme-mirror.jpg](162242-7e5cc075-shot-wayland-readme-mirror.jpg) |
| 16:23:05 | [162305-7e5cc075-shot-wayland-workshop-mirror.jpg](162305-7e5cc075-shot-wayland-workshop-mirror.jpg) |
| 16:23:31 | [162331-7e5cc075-shot-wayland-workshop-mirror-idle-kit-colours.jpg](162331-7e5cc075-shot-wayland-workshop-mirror-idle-kit-colours.jpg) |
| 16:41:49 | [164149-dc6caacc-shot-wayland-dressing-room-torso-jerseys.jpg](164149-dc6caacc-shot-wayland-dressing-room-torso-jerseys.jpg) |
| 16:42:03 | [164203-dc6caacc-shot-wayland-dressing-room-newkit-jersey.jpg](164203-dc6caacc-shot-wayland-dressing-room-newkit-jersey.jpg) |
| 16:42:17 | [164217-dc6caacc-shot-wayland-dressing-room-socks-colour.jpg](164217-dc6caacc-shot-wayland-dressing-room-socks-colour.jpg) |
| 16:42:32 | [164232-dc6caacc-shot-wayland-dressing-room-sunglasses.jpg](164232-dc6caacc-shot-wayland-dressing-room-sunglasses.jpg) |
| 16:42:46 | [164246-dc6caacc-shot-wayland-dressing-room-character-tab.jpg](164246-dc6caacc-shot-wayland-dressing-room-character-tab.jpg) |
| 16:43:00 | [164300-dc6caacc-shot-wayland-dressing-room-ride-result.jpg](164300-dc6caacc-shot-wayland-dressing-room-ride-result.jpg) |
| 16:44:14 | [164414-dc6caacc-video-wayland-dressing-room-video.jpg](164414-dc6caacc-video-wayland-dressing-room-video.jpg) |
| 16:44:14 | [164414-dc6caacc-video-wayland-dressing-room-video.mp4](164414-dc6caacc-video-wayland-dressing-room-video.mp4) |
| 16:46:43 | [164643-account-workshop-01-login-desktop.jpg](164643-account-workshop-01-login-desktop.jpg) |
| 16:46:46 | [164646-account-workshop-01-login-phone.jpg](164646-account-workshop-01-login-phone.jpg) |
| 16:46:48 | [164648-account-workshop-02-account-desktop.jpg](164648-account-workshop-02-account-desktop.jpg) |
| 16:46:50 | [164650-account-workshop-02-account-phone.jpg](164650-account-workshop-02-account-phone.jpg) |
| 16:46:56 | [164656-account-workshop-02b-portrait-light-desktop.jpg](164656-account-workshop-02b-portrait-light-desktop.jpg) |
| 16:46:58 | [164658-account-workshop-02b-portrait-light-phone.jpg](164658-account-workshop-02b-portrait-light-phone.jpg) |
| 16:47:01 | [164701-account-workshop-02c-portrait-dark-desktop.jpg](164701-account-workshop-02c-portrait-dark-desktop.jpg) |
| 16:47:03 | [164703-account-workshop-02c-portrait-dark-phone.jpg](164703-account-workshop-02c-portrait-dark-phone.jpg) |
| 16:47:07 | [164707-account-workshop-03-continue-desktop.jpg](164707-account-workshop-03-continue-desktop.jpg) |
| 16:47:13 | [164713-account-workshop-04-workshop-desktop.jpg](164713-account-workshop-04-workshop-desktop.jpg) |
| 16:47:13 | [164713-account-workshop-04-workshop-phone.jpg](164713-account-workshop-04-workshop-phone.jpg) |
| 16:47:13 | [164713-account-workshop-05-account-bikes-desktop.jpg](164713-account-workshop-05-account-bikes-desktop.jpg) |
| 16:47:15 | [164715-account-workshop-05-account-bikes-phone.jpg](164715-account-workshop-05-account-bikes-phone.jpg) |
| 16:47:22 | [164722-account-workshop-06-mirror-desktop.jpg](164722-account-workshop-06-mirror-desktop.jpg) |
| 16:47:22 | [164722-account-workshop-06-mirror-phone.jpg](164722-account-workshop-06-mirror-phone.jpg) |
| 16:47:22 | [164722-account-workshop-07-mirror-jersey-desktop.jpg](164722-account-workshop-07-mirror-jersey-desktop.jpg) |
| 16:47:24 | [164724-account-workshop-08-account-after-desktop.jpg](164724-account-workshop-08-account-after-desktop.jpg) |
| 16:47:26 | [164726-account-workshop-08-account-after-phone.jpg](164726-account-workshop-08-account-after-phone.jpg) |
| 16:47:32 | [164732-account-workshop-09-portrait-after-change-desktop.jpg](164732-account-workshop-09-portrait-after-change-desktop.jpg) |
| 16:47:34 | [164734-account-workshop-09-portrait-after-change-phone.jpg](164734-account-workshop-09-portrait-after-change-phone.jpg) |
| 16:47:50 | [164750-account-workshop-10-conflict-desktop.jpg](164750-account-workshop-10-conflict-desktop.jpg) |
| 16:52:54 | [165254-fbf08555-shot-wayland-dressing-room-torso-jerseys.jpg](165254-fbf08555-shot-wayland-dressing-room-torso-jerseys.jpg) |
| 16:53:08 | [165308-fbf08555-shot-wayland-dressing-room-newkit-jersey.jpg](165308-fbf08555-shot-wayland-dressing-room-newkit-jersey.jpg) |
| 16:53:21 | [165321-fbf08555-shot-ocw.jpg](165321-fbf08555-shot-ocw.jpg) |
| 16:53:22 | [165322-fbf08555-shot-wayland-dressing-room-socks-colour.jpg](165322-fbf08555-shot-wayland-dressing-room-socks-colour.jpg) |
| 16:53:30 | [165330-fbf08555-shot-wayland-ocw-wayland.jpg](165330-fbf08555-shot-wayland-ocw-wayland.jpg) |
| 16:53:36 | [165336-fbf08555-shot-wayland-dressing-room-sunglasses.jpg](165336-fbf08555-shot-wayland-dressing-room-sunglasses.jpg) |
| 16:54:00 | [165400-fbf08555-shot-wayland-dressing-room-character-tab.jpg](165400-fbf08555-shot-wayland-dressing-room-character-tab.jpg) |
| 16:54:14 | [165414-fbf08555-shot-wayland-dressing-room-ride-result.jpg](165414-fbf08555-shot-wayland-dressing-room-ride-result.jpg) |
| 16:55:34 | [165534-fbf08555-video-wayland-dressing-room-video.jpg](165534-fbf08555-video-wayland-dressing-room-video.jpg) |
| 16:55:34 | [165534-fbf08555-video-wayland-dressing-room-video.mp4](165534-fbf08555-video-wayland-dressing-room-video.mp4) |
| 17:07:31 | [170731-web-web-calendar-select.jpg](170731-web-web-calendar-select.jpg) |
| 17:07:31 | [170731-web-web-calendar.jpg](170731-web-web-calendar.jpg) |
| 17:07:31 | [170731-web-web-console.jpg](170731-web-web-console.jpg) |
| 17:07:31 | [170731-web-web-damage-crash.jpg](170731-web-web-damage-crash.jpg) |
| 17:07:31 | [170731-web-web-damage-fresh.jpg](170731-web-web-damage-fresh.jpg) |
| 17:07:31 | [170731-web-web-devices-collapsed.jpg](170731-web-web-devices-collapsed.jpg) |
| 17:07:31 | [170731-web-web-devices-expanded.jpg](170731-web-web-devices-expanded.jpg) |
| 17:07:31 | [170731-web-web-downloads-OCW-2026-12-01-17-09-15.jpg](170731-web-web-downloads-OCW-2026-12-01-17-09-15.jpg) |
| 17:07:31 | [170731-web-web-downloads-OCW-2026-12-01-17-09-20.jpg](170731-web-web-downloads-OCW-2026-12-01-17-09-20.jpg) |
| 17:07:31 | [170731-web-web-downloads-ocw-2026-12-01-17-09-48.webm](170731-web-web-downloads-ocw-2026-12-01-17-09-48.webm) |
| 17:07:31 | [170731-web-web-gamepad.jpg](170731-web-web-gamepad.jpg) |
| 17:07:31 | [170731-web-web-gps.jpg](170731-web-web-gps.jpg) |
| 17:07:31 | [170731-web-web-history-delete.jpg](170731-web-web-history-delete.jpg) |
| 17:07:31 | [170731-web-web-history-ride-file.jpg](170731-web-web-history-ride-file.jpg) |
| 17:07:31 | [170731-web-web-history-ride-map.jpg](170731-web-web-history-ride-map.jpg) |
| 17:07:31 | [170731-web-web-hud.jpg](170731-web-web-hud.jpg) |
| 17:07:31 | [170731-web-web-input-mapping-capture.jpg](170731-web-web-input-mapping-capture.jpg) |
| 17:07:31 | [170731-web-web-input-mapping-junctions.jpg](170731-web-web-input-mapping-junctions.jpg) |
| 17:07:31 | [170731-web-web-input-mapping-swapped.jpg](170731-web-web-input-mapping-swapped.jpg) |
| 17:07:31 | [170731-web-web-input-mapping.jpg](170731-web-web-input-mapping.jpg) |
| 17:07:31 | [170731-web-web-join.jpg](170731-web-web-join.jpg) |
| 17:07:31 | [170731-web-web-menu.jpg](170731-web-web-menu.jpg) |
| 17:07:31 | [170731-web-web-pad-camera-after.jpg](170731-web-web-pad-camera-after.jpg) |
| 17:07:31 | [170731-web-web-pad-camera-before.jpg](170731-web-web-pad-camera-before.jpg) |
| 17:07:31 | [170731-web-web-photo-key-preview.jpg](170731-web-web-photo-key-preview.jpg) |
| 17:07:31 | [170731-web-web-photo-preview.jpg](170731-web-web-photo-preview.jpg) |
| 17:07:31 | [170731-web-web-ride.jpg](170731-web-web-ride.jpg) |
| 17:07:31 | [170731-web-web-riders.jpg](170731-web-web-riders.jpg) |
| 17:07:31 | [170731-web-web-settings.jpg](170731-web-web-settings.jpg) |
| 17:07:31 | [170731-web-web-strava-recording-downloaded.jpg](170731-web-web-strava-recording-downloaded.jpg) |
| 17:07:31 | [170731-web-web-strava-recording-saved-to-folder.jpg](170731-web-web-strava-recording-saved-to-folder.jpg) |
| 17:07:31 | [170731-web-web-strava-recording.jpg](170731-web-web-strava-recording.jpg) |
| 17:07:31 | [170731-web-web-strava-row.jpg](170731-web-web-strava-row.jpg) |
| 17:07:31 | [170731-web-web-strava-steps.jpg](170731-web-web-strava-steps.jpg) |
| 17:07:31 | [170731-web-web-touch-hints.jpg](170731-web-web-touch-hints.jpg) |
| 17:07:31 | [170731-web-web-touch-hold.jpg](170731-web-web-touch-hold.jpg) |
| 17:07:31 | [170731-web-web-unicorn-flight.jpg](170731-web-web-unicorn-flight.jpg) |
| 17:07:31 | [170731-web-web-unicorn-inspect.jpg](170731-web-web-unicorn-inspect.jpg) |
| 17:07:31 | [170731-web-web-unicorn-menu.jpg](170731-web-web-unicorn-menu.jpg) |
| 17:07:31 | [170731-web-web-weather.jpg](170731-web-web-weather.jpg) |
| 17:07:31 | [170731-web-web-workout-map.jpg](170731-web-web-workout-map.jpg) |
| 17:07:31 | [170731-web-web.jpg](170731-web-web.jpg) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](171731-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-controls-hidden-note.png](171731-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-controls-hidden.png](171731-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-controls-shown.png](171731-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-end.png](171731-web-touch-web-touch-chromium-phone-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-faster.png](171731-web-touch-web-touch-chromium-phone-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](171731-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](171731-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-end.png](171731-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-faster.png](171731-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-left-handed.png](171731-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](171731-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-menu.png](171731-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-landscape-slower.png](171731-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-left-handed.png](171731-web-touch-web-touch-chromium-phone-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-controls.png](171731-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-settings.png](171731-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-text-field.png](171731-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-touch-controls.png](171731-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-touch-off.png](171731-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](171731-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu-world-traffic.png](171731-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-menu.png](171731-web-touch-web-touch-chromium-phone-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-session.webm](171731-web-touch-web-touch-chromium-phone-session.webm) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-slower.png](171731-web-touch-web-touch-chromium-phone-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-phone-stopped.png](171731-web-touch-web-touch-chromium-phone-stopped.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](171731-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](171731-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-controls-hidden.png](171731-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-controls-shown.png](171731-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-end.png](171731-web-touch-web-touch-chromium-tablet-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-faster.png](171731-web-touch-web-touch-chromium-tablet-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](171731-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](171731-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-end.png](171731-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-faster.png](171731-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](171731-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-menu.png](171731-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-landscape-slower.png](171731-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-left-handed.png](171731-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-controls.png](171731-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-settings.png](171731-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](171731-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-touch-off.png](171731-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](171731-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](171731-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-menu.png](171731-web-touch-web-touch-chromium-tablet-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-chromium-tablet-slower.png](171731-web-touch-web-touch-chromium-tablet-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](171731-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-controls-hidden-note.png](171731-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-controls-hidden.png](171731-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-controls-shown.png](171731-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-end.png](171731-web-touch-web-touch-webkit-phone-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-faster.png](171731-web-touch-web-touch-webkit-phone-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](171731-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](171731-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-end.png](171731-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-faster.png](171731-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-left-handed.png](171731-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](171731-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-menu.png](171731-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-landscape-slower.png](171731-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-left-handed.png](171731-web-touch-web-touch-webkit-phone-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-controls.png](171731-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-settings.png](171731-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-text-field.png](171731-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-touch-controls.png](171731-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-touch-off.png](171731-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](171731-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu-world-traffic.png](171731-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-menu.png](171731-web-touch-web-touch-webkit-phone-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-session.webm](171731-web-touch-web-touch-webkit-phone-session.webm) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-slower.png](171731-web-touch-web-touch-webkit-phone-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-phone-stopped.png](171731-web-touch-web-touch-webkit-phone-stopped.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](171731-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](171731-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-controls-hidden.png](171731-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-controls-shown.png](171731-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-end.png](171731-web-touch-web-touch-webkit-tablet-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-faster.png](171731-web-touch-web-touch-webkit-tablet-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](171731-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](171731-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-end.png](171731-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-faster.png](171731-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](171731-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-menu.png](171731-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-landscape-slower.png](171731-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-left-handed.png](171731-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-controls.png](171731-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-settings.png](171731-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](171731-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-touch-off.png](171731-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](171731-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](171731-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-menu.png](171731-web-touch-web-touch-webkit-tablet-menu.png) |
| 17:17:31 | [171731-web-touch-web-touch-webkit-tablet-slower.png](171731-web-touch-web-touch-webkit-tablet-slower.png) |
| 17:37:06 | [173706-dressing-room-browser-jersey-designs.jpg](173706-dressing-room-browser-jersey-designs.jpg) |
| 17:37:06 | [173706-dressing-room-browser-legs-tap.jpg](173706-dressing-room-browser-legs-tap.jpg) |
| 17:37:06 | [173706-dressing-room-browser-torso-click.jpg](173706-dressing-room-browser-torso-click.jpg) |
| 17:37:06 | [173706-dressing-room-dressing-room-ride-result-face-zoom.png](173706-dressing-room-dressing-room-ride-result-face-zoom.png) |
| 17:39:22 | [173922-account-workshop-02-account-desktop.jpg](173922-account-workshop-02-account-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-02-account-phone.jpg](173922-account-workshop-02-account-phone.jpg) |
| 17:39:22 | [173922-account-workshop-04-workshop-desktop.jpg](173922-account-workshop-04-workshop-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-05-account-bikes-desktop.jpg](173922-account-workshop-05-account-bikes-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-05-account-bikes-phone.jpg](173922-account-workshop-05-account-bikes-phone.jpg) |
| 17:39:22 | [173922-account-workshop-06-mirror-desktop.jpg](173922-account-workshop-06-mirror-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-06-mirror-phone.jpg](173922-account-workshop-06-mirror-phone.jpg) |
| 17:39:22 | [173922-account-workshop-06b-mirror-torso-desktop.jpg](173922-account-workshop-06b-mirror-torso-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-06c-mirror-designs-desktop.jpg](173922-account-workshop-06c-mirror-designs-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-06d-mirror-legs-tap-desktop.jpg](173922-account-workshop-06d-mirror-legs-tap-desktop.jpg) |
| 17:39:22 | [173922-account-workshop-07-mirror-jersey-desktop.jpg](173922-account-workshop-07-mirror-jersey-desktop.jpg) |
| 17:41:16 | [174116-ca32d187-video-wayland-dressing-room-video.jpg](174116-ca32d187-video-wayland-dressing-room-video.jpg) |
| 17:41:16 | [174116-ca32d187-video-wayland-dressing-room-video.mp4](174116-ca32d187-video-wayland-dressing-room-video.mp4) |
| 19:21:26 | [192126-merge-old3-marge-2026-12-01-relaunch-relaunch-after-adapter-and-reset.jpg](192126-merge-old3-marge-2026-12-01-relaunch-relaunch-after-adapter-and-reset.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-calendar-select.jpg](193414-merge-old3-marge-web-web-calendar-select.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-calendar.jpg](193414-merge-old3-marge-web-web-calendar.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-console.jpg](193414-merge-old3-marge-web-web-console.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-damage-crash.jpg](193414-merge-old3-marge-web-web-damage-crash.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-damage-fresh.jpg](193414-merge-old3-marge-web-web-damage-fresh.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-devices-collapsed.jpg](193414-merge-old3-marge-web-web-devices-collapsed.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-devices-expanded.jpg](193414-merge-old3-marge-web-web-devices-expanded.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-downloads-OCW-2026-12-01-19-35-48.jpg](193414-merge-old3-marge-web-web-downloads-OCW-2026-12-01-19-35-48.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-downloads-OCW-2026-12-01-19-35-53.jpg](193414-merge-old3-marge-web-web-downloads-OCW-2026-12-01-19-35-53.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-downloads-ocw-2026-12-01-19-36-19.webm](193414-merge-old3-marge-web-web-downloads-ocw-2026-12-01-19-36-19.webm) |
| 19:34:14 | [193414-merge-old3-marge-web-web-gamepad.jpg](193414-merge-old3-marge-web-web-gamepad.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-gps.jpg](193414-merge-old3-marge-web-web-gps.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-history-delete.jpg](193414-merge-old3-marge-web-web-history-delete.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-history-ride-file.jpg](193414-merge-old3-marge-web-web-history-ride-file.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-history-ride-map.jpg](193414-merge-old3-marge-web-web-history-ride-map.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-hud.jpg](193414-merge-old3-marge-web-web-hud.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-input-mapping-capture.jpg](193414-merge-old3-marge-web-web-input-mapping-capture.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-input-mapping-junctions.jpg](193414-merge-old3-marge-web-web-input-mapping-junctions.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-input-mapping-swapped.jpg](193414-merge-old3-marge-web-web-input-mapping-swapped.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-input-mapping.jpg](193414-merge-old3-marge-web-web-input-mapping.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-join.jpg](193414-merge-old3-marge-web-web-join.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-menu.jpg](193414-merge-old3-marge-web-web-menu.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-pad-camera-after.jpg](193414-merge-old3-marge-web-web-pad-camera-after.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-pad-camera-before.jpg](193414-merge-old3-marge-web-web-pad-camera-before.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-photo-key-preview.jpg](193414-merge-old3-marge-web-web-photo-key-preview.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-photo-preview.jpg](193414-merge-old3-marge-web-web-photo-preview.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-ride.jpg](193414-merge-old3-marge-web-web-ride.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-riders.jpg](193414-merge-old3-marge-web-web-riders.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-settings.jpg](193414-merge-old3-marge-web-web-settings.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-strava-recording-downloaded.jpg](193414-merge-old3-marge-web-web-strava-recording-downloaded.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-strava-recording-saved-to-folder.jpg](193414-merge-old3-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-strava-recording.jpg](193414-merge-old3-marge-web-web-strava-recording.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-strava-row.jpg](193414-merge-old3-marge-web-web-strava-row.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-strava-steps.jpg](193414-merge-old3-marge-web-web-strava-steps.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-touch-hints.jpg](193414-merge-old3-marge-web-web-touch-hints.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-touch-hold.jpg](193414-merge-old3-marge-web-web-touch-hold.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-unicorn-flight.jpg](193414-merge-old3-marge-web-web-unicorn-flight.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-unicorn-inspect.jpg](193414-merge-old3-marge-web-web-unicorn-inspect.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-unicorn-menu.jpg](193414-merge-old3-marge-web-web-unicorn-menu.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-weather.jpg](193414-merge-old3-marge-web-web-weather.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web-workout-map.jpg](193414-merge-old3-marge-web-web-workout-map.jpg) |
| 19:34:14 | [193414-merge-old3-marge-web-web.jpg](193414-merge-old3-marge-web-web.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-.mic.wav](193652-merge-old3-marge-web-echo-web-echo-.mic.wav) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-echo-bot.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-echo-bot.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-live.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-live.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-no-server.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-no-server.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-playback.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-playback.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-recording.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-recording.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-desktop-threshold.jpg](193652-merge-old3-marge-web-echo-web-echo-desktop-threshold.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-echo-bot.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-echo-bot.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-live.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-live.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-no-server.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-no-server.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-playback.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-playback.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-recording.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-recording.jpg) |
| 19:36:52 | [193652-merge-old3-marge-web-echo-web-echo-phone-threshold.jpg](193652-merge-old3-marge-web-echo-web-echo-phone-threshold.jpg) |
| 19:52:43 | [195243-merge-old3-marge-echo-server-echo-server.jpg](195243-merge-old3-marge-echo-server-echo-server.jpg) |
| 20:31:07 | [203107-account-workshop-04-workshop-desktop.jpg](203107-account-workshop-04-workshop-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-04-workshop-phone.jpg](203107-account-workshop-04-workshop-phone.jpg) |
| 20:31:07 | [203107-account-workshop-06-mirror-desktop.jpg](203107-account-workshop-06-mirror-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-06-mirror-phone.jpg](203107-account-workshop-06-mirror-phone.jpg) |
| 20:31:07 | [203107-account-workshop-06b-mirror-torso-desktop.jpg](203107-account-workshop-06b-mirror-torso-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-06c-mirror-designs-desktop.jpg](203107-account-workshop-06c-mirror-designs-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-06d-mirror-legs-tap-desktop.jpg](203107-account-workshop-06d-mirror-legs-tap-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-07-mirror-jersey-desktop.jpg](203107-account-workshop-07-mirror-jersey-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-09-phone-mirror-torso-desktop.jpg](203107-account-workshop-09-phone-mirror-torso-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-10-conflict-desktop.jpg](203107-account-workshop-10-conflict-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-10-phone-mirror-shorts-desktop.jpg](203107-account-workshop-10-phone-mirror-shorts-desktop.jpg) |
| 20:31:07 | [203107-account-workshop-11-phone-workshop-desktop.jpg](203107-account-workshop-11-phone-workshop-desktop.jpg) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](203759-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-controls-hidden-note.png](203759-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-controls-hidden.png](203759-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-controls-shown.png](203759-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-end.png](203759-web-touch-web-touch-chromium-phone-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-faster.png](203759-web-touch-web-touch-chromium-phone-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](203759-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](203759-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-end.png](203759-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-faster.png](203759-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-left-handed.png](203759-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](203759-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-menu.png](203759-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-landscape-slower.png](203759-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-left-handed.png](203759-web-touch-web-touch-chromium-phone-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-controls.png](203759-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-settings.png](203759-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-text-field.png](203759-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-touch-controls.png](203759-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-touch-off.png](203759-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](203759-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu-world-traffic.png](203759-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-menu.png](203759-web-touch-web-touch-chromium-phone-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-session.webm](203759-web-touch-web-touch-chromium-phone-session.webm) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-slower.png](203759-web-touch-web-touch-chromium-phone-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-phone-stopped.png](203759-web-touch-web-touch-chromium-phone-stopped.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](203759-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](203759-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-controls-hidden.png](203759-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-controls-shown.png](203759-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-end.png](203759-web-touch-web-touch-chromium-tablet-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-faster.png](203759-web-touch-web-touch-chromium-tablet-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](203759-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](203759-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-end.png](203759-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-faster.png](203759-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](203759-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-menu.png](203759-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-landscape-slower.png](203759-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-left-handed.png](203759-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-controls.png](203759-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-settings.png](203759-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](203759-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-touch-off.png](203759-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](203759-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](203759-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-menu.png](203759-web-touch-web-touch-chromium-tablet-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-chromium-tablet-slower.png](203759-web-touch-web-touch-chromium-tablet-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](203759-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-controls-hidden-note.png](203759-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-controls-hidden.png](203759-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-controls-shown.png](203759-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-end.png](203759-web-touch-web-touch-webkit-phone-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-faster.png](203759-web-touch-web-touch-webkit-phone-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](203759-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](203759-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-end.png](203759-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-faster.png](203759-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-left-handed.png](203759-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](203759-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-menu.png](203759-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-landscape-slower.png](203759-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-left-handed.png](203759-web-touch-web-touch-webkit-phone-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-controls.png](203759-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-settings.png](203759-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-text-field.png](203759-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-touch-controls.png](203759-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-touch-off.png](203759-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](203759-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu-world-traffic.png](203759-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-menu.png](203759-web-touch-web-touch-webkit-phone-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-session.webm](203759-web-touch-web-touch-webkit-phone-session.webm) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-slower.png](203759-web-touch-web-touch-webkit-phone-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-phone-stopped.png](203759-web-touch-web-touch-webkit-phone-stopped.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](203759-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](203759-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-controls-hidden.png](203759-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-controls-shown.png](203759-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-end.png](203759-web-touch-web-touch-webkit-tablet-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-faster.png](203759-web-touch-web-touch-webkit-tablet-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](203759-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](203759-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-end.png](203759-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-faster.png](203759-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](203759-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-menu.png](203759-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-landscape-slower.png](203759-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-left-handed.png](203759-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-controls.png](203759-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-settings.png](203759-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](203759-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-touch-off.png](203759-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](203759-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](203759-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-menu.png](203759-web-touch-web-touch-webkit-tablet-menu.png) |
| 20:37:59 | [203759-web-touch-web-touch-webkit-tablet-slower.png](203759-web-touch-web-touch-webkit-tablet-slower.png) |
| 20:56:02 | [205602-2f182afe-shot-ocw.jpg](205602-2f182afe-shot-ocw.jpg) |
| 20:56:11 | [205611-2f182afe-shot-wayland-ocw-wayland.jpg](205611-2f182afe-shot-wayland-ocw-wayland.jpg) |
| 21:07:54 | [210754-8bd50799-shot-wayland-dressing-room-torso-jerseys.jpg](210754-8bd50799-shot-wayland-dressing-room-torso-jerseys.jpg) |
| 21:08:08 | [210808-8bd50799-shot-wayland-dressing-room-newkit-jersey.jpg](210808-8bd50799-shot-wayland-dressing-room-newkit-jersey.jpg) |
| 21:08:22 | [210822-8bd50799-shot-wayland-dressing-room-sunglasses.jpg](210822-8bd50799-shot-wayland-dressing-room-sunglasses.jpg) |
| 21:15:34 | [211534-account-workshop-04-workshop-phone.jpg](211534-account-workshop-04-workshop-phone.jpg) |
| 21:15:34 | [211534-account-workshop-06-mirror-desktop.jpg](211534-account-workshop-06-mirror-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-06-mirror-phone.jpg](211534-account-workshop-06-mirror-phone.jpg) |
| 21:15:34 | [211534-account-workshop-06b-mirror-torso-desktop.jpg](211534-account-workshop-06b-mirror-torso-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-06c-mirror-designs-desktop.jpg](211534-account-workshop-06c-mirror-designs-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-06d-mirror-legs-tap-desktop.jpg](211534-account-workshop-06d-mirror-legs-tap-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-07-mirror-jersey-desktop.jpg](211534-account-workshop-07-mirror-jersey-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-09-phone-mirror-torso-desktop.jpg](211534-account-workshop-09-phone-mirror-torso-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-10-conflict-desktop.jpg](211534-account-workshop-10-conflict-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-10-phone-mirror-shorts-desktop.jpg](211534-account-workshop-10-phone-mirror-shorts-desktop.jpg) |
| 21:15:34 | [211534-account-workshop-11-phone-workshop-desktop.jpg](211534-account-workshop-11-phone-workshop-desktop.jpg) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](212212-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-controls-hidden-note.png](212212-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-controls-hidden.png](212212-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-controls-shown.png](212212-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-end.png](212212-web-touch-web-touch-chromium-phone-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-faster.png](212212-web-touch-web-touch-chromium-phone-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](212212-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](212212-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-end.png](212212-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-faster.png](212212-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-left-handed.png](212212-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png](212212-web-touch-web-touch-chromium-phone-landscape-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-menu.png](212212-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-landscape-slower.png](212212-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-left-handed.png](212212-web-touch-web-touch-chromium-phone-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-controls.png](212212-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-settings.png](212212-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-text-field.png](212212-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-touch-controls.png](212212-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-touch-off.png](212212-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-trainer-hr.png](212212-web-touch-web-touch-chromium-phone-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu-world-traffic.png](212212-web-touch-web-touch-chromium-phone-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-menu.png](212212-web-touch-web-touch-chromium-phone-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-session.webm](212212-web-touch-web-touch-chromium-phone-session.webm) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-slower.png](212212-web-touch-web-touch-chromium-phone-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-phone-stopped.png](212212-web-touch-web-touch-chromium-phone-stopped.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](212212-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](212212-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-controls-hidden.png](212212-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-controls-shown.png](212212-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-end.png](212212-web-touch-web-touch-chromium-tablet-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-faster.png](212212-web-touch-web-touch-chromium-tablet-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](212212-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](212212-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-end.png](212212-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-faster.png](212212-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](212212-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-menu.png](212212-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-landscape-slower.png](212212-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-left-handed.png](212212-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-controls.png](212212-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-settings.png](212212-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](212212-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-touch-off.png](212212-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png](212212-web-touch-web-touch-chromium-tablet-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu-world-traffic.png](212212-web-touch-web-touch-chromium-tablet-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-menu.png](212212-web-touch-web-touch-chromium-tablet-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-chromium-tablet-slower.png](212212-web-touch-web-touch-chromium-tablet-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](212212-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-controls-hidden-note.png](212212-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-controls-hidden.png](212212-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-controls-shown.png](212212-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-end.png](212212-web-touch-web-touch-webkit-phone-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-faster.png](212212-web-touch-web-touch-webkit-phone-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](212212-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](212212-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-end.png](212212-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-faster.png](212212-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-left-handed.png](212212-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png](212212-web-touch-web-touch-webkit-phone-landscape-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-menu.png](212212-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-landscape-slower.png](212212-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-left-handed.png](212212-web-touch-web-touch-webkit-phone-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-controls.png](212212-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-settings.png](212212-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-text-field.png](212212-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-touch-controls.png](212212-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-touch-off.png](212212-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-trainer-hr.png](212212-web-touch-web-touch-webkit-phone-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu-world-traffic.png](212212-web-touch-web-touch-webkit-phone-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-menu.png](212212-web-touch-web-touch-webkit-phone-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-session.webm](212212-web-touch-web-touch-webkit-phone-session.webm) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-slower.png](212212-web-touch-web-touch-webkit-phone-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-phone-stopped.png](212212-web-touch-web-touch-webkit-phone-stopped.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](212212-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](212212-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-controls-hidden.png](212212-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-controls-shown.png](212212-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-end.png](212212-web-touch-web-touch-webkit-tablet-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-faster.png](212212-web-touch-web-touch-webkit-tablet-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](212212-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](212212-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-end.png](212212-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-faster.png](212212-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](212212-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-menu.png](212212-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-landscape-slower.png](212212-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-left-handed.png](212212-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-controls.png](212212-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-settings.png](212212-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](212212-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-touch-off.png](212212-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png](212212-web-touch-web-touch-webkit-tablet-menu-trainer-hr.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu-world-traffic.png](212212-web-touch-web-touch-webkit-tablet-menu-world-traffic.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-menu.png](212212-web-touch-web-touch-webkit-tablet-menu.png) |
| 21:22:12 | [212212-web-touch-web-touch-webkit-tablet-slower.png](212212-web-touch-web-touch-webkit-tablet-slower.png) |
| 21:31:01 | [213101-8bd50799-shot-ocw.jpg](213101-8bd50799-shot-ocw.jpg) |
| 21:31:10 | [213110-8bd50799-shot-wayland-ocw-wayland.jpg](213110-8bd50799-shot-wayland-ocw-wayland.jpg) |
