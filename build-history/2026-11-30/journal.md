# OCW build diary – day 20, 2026-11-30

120 commits (48 merges), +66291 / −2442 lines, 1304 images, 28 videos, 1 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:02 | `4908f4f9` | Web test: Page Up returns to the month the arrows left the calendar on (failed near a month's end) |
| 00:04 | `7bc19ce8` (merge) | Merge: the Fly server's memory – jemalloc for the server binary on Linux (background thread, thp:never), a world switch to the same package keeps its road network, a memory log line every 5 min, Fly image with make and .cargo/config.toml (spec 11.5 Memory, v7.43) |
| 00:05 | `a381f481` | key.tap KEY: a Dev console command that presses and releases a key through the keyboard input, for scripted runs and scenes (the photo key's picture; spec 3.2.5, v7.38) |
| 00:09 | `50893b51` (merge) | Merge: one start place per server, and Restart works on a server (spec 6.1, v7.43) |
| 00:10 | `12595e68` | rustfmt: the rejoin-after-restart test |
| 00:21 | `246c6a23` | Echo test: the voice page's help text says the Echo rider rides beside you; menu riders opens Navi -> Riders (scenes); label a little lower; daylight echo scenes |
| 00:25 | `74913734` (merge) | Merge worktree-agent-ae45733fc8da02429: per-rider voice Echo rider (spec 7 Echo bot, 7.1.11, v7.44) |
| 00:53 | `fc200f21` (merge) | Merge: the hairline thins with age – Character::hairline, RiderLook.hairline = 37, a Hairline row on the hair page, per-vertex rank in the 40 hair files, gear.wesl thinning, the age table (Phase 4 Q36 (c) decided, v7.44) |
| 01:04 | `9c7fdf58` (merge) | Merge main (memory fix, v7.43) into merge/start: this branch is v7.44 |
| 01:05 | `a3ec7d5f` | public: one world under its full or short manifest id (the deploy server names europe/spain/tenerife); the Fly join info test keeps Fly's voice |
| 01:24 | `f3ac327b` (merge) | Merge main (hairline, v7.44) into merge/start: this branch is v7.45 |
| 01:49 | `ffa4cdab` (merge) | Merge main (start/restart v7.45) into merge/echo: the Echo rider is v7.46 |
| 01:49 | `3ae8b1dd` | Memory examples: no echo_bot_at_start any more (per-rider Echo, spec 7) |
| 02:01 | `3f561687` (merge) | Merge: a photo key – "Take a photo" on P (gamepad RB) in desktop and browser, unicorn flight included; the unicorn pin moves to B; "P: photo" in the HUD key line; Strava in the "Voice chat, map, Strava" controls group; key.tap KEY console command (spec 3.2.5, v7.46) |
| 02:33 | `f864a58c` (merge) | Merge: the deploy server is the public server – PUBLIC_JOIN_INFO https://ocw.newk.it:44433/join.json (voice wss://ocw.newk.it:44433), Tenerife; Fly retired (machine stopped), FLY_JOIN_INFO, host_of ports, public::same_id on the last part of world ids, kiosk.env, preview site, status page without the Fly row (spec 11.6 Q1 (b) decided, v7.47) |
| 02:42 | `4df5738b` | Echo merge fixes: Echo riders take no start place (spec 6.1), the voice page's help fits 16:9 again, rustfmt |
| 02:42 | `a30588ff` (merge) | Merge main (photo key, v7.46) into merge/echo: the Echo rider is v7.47 |
| 02:54 | `0dae2852` (merge) | Merge: Settings → Heart-rate sensor page with discover/pair for ANT+ and Bluetooth (v7.48) |
| 03:19 | `cccff20a` | Hair files the same on every platform: the long styles' curtain ends face their way by strip, not by a near tie |
| 03:19 | `4a0ff0f6` (merge) | Merge main (0dae2852) into the Windows test fixes branch |
| 03:20 | `765d2649` (merge) | Merge main (public server, heart-rate page, v7.48) into merge/echo: the Echo rider is v7.49 |
| 03:51 | `13939ff3` | Recipe tests pass on Windows: the expected command lines take the sources' paths as the platform writes them |
| 04:04 | `3655eb01` (merge) | Merge: the long hairstyles' curtain sides face outward on every platform; Windows test fixes (v7.50) |
| 04:26 | `9809e1e7` | Fly.io and Vercel removed: the Fly app is deleted and its files are gone from the repo (v7.50) |
| 04:27 | `84c836cc` | Spec, CLAUDE.md: the last current-state Fly mentions reworded (v7.50) |
| 04:50 | `2dd0526c` | Release 0.2.8 |
| 05:52 | `1e72565a` | README: the latest release is v0.2.8 |
| 05:58 | `68775c3a` (merge) | Merge: the deploy server kit behind a router – public_https_port 44433, ssh_listen_port, acme.sh DNS-01 via netcup (NC_Apikey + NC_Apikey_Legacy), ocw-acme, ocw-livekit, livekit-keys and session commands, UDP buffers; spec 11.6 Q2 – Q6 decided (v7.51, v7.52) |
| 05:59 | `7c921313` (merge) | Merge: Fly.io and Vercel removed – deploy/fly/, test-fly-start.sh, vercel.json, FLY_JOIN_INFO, the README's Fly section; spec 11.5 marked deleted (v7.53) |
| 08:08 | `ba138582` | Left-handed touch buttons: controls.touch_hand left mirrors ☰ and the eye to the top right; the steering sides never swap (spec 3.2.3 Handedness, v7.54) |
| 08:33 | `25d3edee` | Left-handed: the faster / slower zone words move to the left edge, clear of the buttons at the top right (spec 3.2.3, v7.54) |
| 09:04 | `19b5f231` (merge) | Merge: left-handed touch buttons – controls.touch_hand left mirrors ☰ and the eye to the top right, the faster / slower words move to the left edge; the steering sides never swap (spec 3.2.3 Handedness, v7.54) |
| 10:11 | `1943aae0` | Touch haptics: 10 ms on a tap step, 20 ms when the junction's choice locks, through navigator.vibrate where the browser has it; controls.haptics on/off (spec 3.2.3 Haptics, TS6, v7.55) |
| 10:22 | `1fd1d428` | Scenes menu-touch-haptics / menu-unicorn-mode: five steps down to Settings (spec 3.2.3 Haptics, v7.55) |
| 10:39 | `aa7c537e` | Planned: home page with account creation on ocw.newk.it – overview, Google or e-mail + password accounts, PostgreSQL on the deploy server, every app signing in there; steps H1 – H8, nine open questions (spec 9.2, v7.55) |
| 10:40 | `17dd14fa` (merge) | Merge: planned home page and accounts on ocw.newk.it – overview page, sign-up with Google or e-mail and password, PostgreSQL on the deploy server, steps H1 – H8, open questions Q1 – Q9 (spec 9.2, v7.55) |
| 11:03 | `ff819f8a` | Mail is sent by the deploy server itself: send-only Postfix with DKIM on ocw.newk.it, SPF / DKIM / DMARC through netcup's API; real sending waits for a dedicated IPv4 with reverse DNS ocw.newk.it (spec 9.2 Q2, v7.56) |
| 11:04 | `1c54682d` (merge) | Merge: mail is sent by the deploy server itself – send-only Postfix with DKIM on ocw.newk.it, mail-setup / mail-dns / mail-test, SPF / DKIM / DMARC through netcup's API (deploy/server/netcup_dns.py), machine settings mail / mail_domain / dkim_selector / dns_zone; real sending waits for a dedicated IPv4 with reverse DNS (spec 9.2 Q2, v7.56) |
| 11:30 | `21845814` (merge) | Merge: touch haptics – 10 ms on a tap step, 20 ms when the junction's choice locks, through navigator.vibrate where the browser has it; controls.haptics on/off; the unicorn's rows on their own Unicorn mode settings page (spec 3.2.3 Haptics, TS6, v7.57) |
| 11:40 | `751e9931` | The art project's files move to the deploy server and the art domain becomes the OCW Build Diary's own site (spec 11.6 Q4, v7.56) |
| 12:40 | `b732dabe` (merge) | Merge: the art project's artwork and files move to the deploy server (ocw-files.newk.it/art/) and the OCW Build Diary gets its own site on ocw-art.newk.it – art-sync --files/--site/--plan, ocw_site.py art-index, CSP for the art and files sites, art-site-shots.py; CLAUDE.md: publishing to the deploy server and the day agent's steps (spec 11.6 Q4 decided, v7.58) |
| 14:04 | `0a434537` | "Road closed" signs at the ends of live closures, on the verge facing the traffic (spec 18D, 18L, v7.59) |
| 14:05 | `9b948beb` (merge) | Merge: "Road closed" signs at the ends of live closures – a round sign with a red ring on a post over a striped barrier with an amber lamp, on the verge facing the traffic where it could enter a closed direction (spec 18D, 18L, v7.59) |
| 14:40 | `6353312e` | Mail goes out through an authenticated SMTP relay (a newk.it mailbox) until the dedicated address with reverse DNS is there – machines.toml mail = "relay", relay_host / relay_port (587 STARTTLS, 465 TLS) / relay_tls / relay_tls_verify / relay_user / mail_from, the password in config/secrets.toml [mail_relay] (spec 9.2 H4, v7.59) |
| 15:06 | `2eb62c8e` (merge) | Merge: mail goes out through an authenticated SMTP relay (a newk.it mailbox) until the dedicated address with reverse DNS is there – machines.toml mail = "relay", relay_host / relay_port / relay_tls / relay_tls_verify / relay_user / mail_from, the password in config/secrets.toml [mail_relay] (spec 9.2 H4, v7.60) |
| 15:19 | `130ad9d4` | WIP accounts H2 |
| 15:19 | `5744254d` | Home page and accounts: the 9.2 proposals accepted, Strava postponed (paid access); H1 built – the home page at the root of ocw.newk.it, the status page at /status, the imprint and privacy pages (spec 9.2, 11.6, v7.61) |
| 15:25 | `27b4f885` | WIP accounts H2 (2) |
| 15:32 | `1461f046` | WIP accounts H2 (3) |
| 15:38 | `ba7cb773` | The road-closed barrier stands on the road with a gap to ride around (spec 18D, 18L, 5.2.1, v7.61) |
| 15:41 | `92e1cdad` | PostgreSQL and the accounts service live on ocw.newk.it at /id: discovery, JWKS and the sign-in pages under https://ocw.newk.it:44433/id, Google and Strava "not available yet" until registered, PostgreSQL on its Unix socket only with peer authentication, a daily age-encrypted backup that refuses without the user's key (spec 9.2 H2, v7.61) |
| 15:48 | `51c5002d` | net check probes the voice server at LiveKit's /rtc/validate: the voice URL's root is the home page now (spec 9.2 H1, v7.61) |
| 15:50 | `3d3114b3` (merge) | Merge: home page at the root of ocw.newk.it, the status page at /status, imprint and privacy pages; the 9.2 proposals accepted, Strava postponed; net check probes LiveKit's /rtc/validate (spec 9.2 H1, 11.6, v7.61) |
| 15:50 | `c974be30` | Accounts kit: Strava off (postponed: its API needs a paid subscription) – no [strava] in the rendered config, no Strava secret (spec 9.2 H2) |
| 16:17 | `33d13c70` (merge) | Merge origin/main (the home page H1) into accounts-h2: the /id route first in game_site(), before the home page's catch-all; spec row renumbered 7.62 |
| 16:18 | `03e99835` (merge) | Merge the earlier WIP push of accounts-h2 (its content is in the squashed commit) |
| 16:19 | `86fee820` (merge) | Merge: PostgreSQL and the accounts service live on ocw.newk.it at /id – accounts-setup, accounts-deploy, accounts-rollback, accounts-restore-test, ocw-server --backend-only, the device forms' absolute URLs, Google "not available yet" until registered, Strava off, daily age-encrypted backup (spec 9.2 H2, v7.62) |
| 17:40 | `2cb5d802` (merge) | Merge: the road-closed barrier stands on the road with a 1.6 m gap in the middle to ride around – barrier_layout, ocw_world::closure_gates, RoadNetwork::set_closure_gates, riding line and avoidance through the gap, wild-mode collisions, renderer (spec 18D, 18L, 5.2.1, v7.63) |
| 19:29 | `efd121bd` | Touch mode for the menu: rows a finger high (48 px) on a touch device, pages paged earlier where the window is short – controls.touch auto/on/off (spec 3.2.2, v7.64) |
| 20:12 | `f2a0f713` | Google's OAuth client from config/secrets.toml [google_oauth], pushed by accounts-setup – the client id into accounts.toml (over the entry's google_client_id), the secret only on ssh's stdin into accounts-secrets.env, ocw-accounts restarted only when it changed; placeholders keep Google "not available yet" (spec 9.2 H2, v7.64) |
| 20:26 | `004b132e` | The imprint's contact e-mail only as an image, no telephone line: home-imprint renders the address with ffmpeg drawtext into imprint-contact.png / -dark.png (2x, the page's colours, <picture> for dark mode), the legal pages show it with an alt text without the address (no text, no mailto), refused without drawtext; phone = "none" leaves the Telefon / Telephone line out (spec 9.2 H1, Q7, v7.65) |
| 20:30 | `df16ee3f` (merge) | Merge: touch mode for the menu – controls.touch auto/on/off, rows a finger high (48 px) on a touch device, menu paging by measured room, new "Hand and haptics" page, safe-area fix (spec 3.2.2, 3.2.3, v7.66) |
| 20:33 | `8a337bff` | WIP H3 |
| 20:41 | `b1389ae5` (merge) | Merge origin/main |
| 20:48 | `4bcf0f82` | WIP H3 test fix |
| 20:53 | `d27b4110` | E-mail accounts and the accounts service's mail: sign-up with address, password and rider name (the account exists once the mailed link is opened), sign-in with e-mail on the sign-in and device pages, forgot password, a password added to a Google account; Argon2id, 12+ characters, a bundled leaked-password list, no enumeration, honeypot, signed form time, limits; a PostgreSQL outbox sent to the local Postfix on 127.0.0.1:25 with retries, English and German mails (spec 9.2 H4, H5) |
| 20:53 | `7359da54` (merge) | Merge origin/main into the H4/H5 branch |
| 20:55 | `f5db2e80` | Spec 9.2 H4 / H5 built: the accounts service's mail (outbox, 127.0.0.1:25, EN/DE templates, limits, masked addresses) and e-mail accounts (sign-up, confirm, sign-in on the choice and device pages, reset, a password added to Google, Argon2id, leaked-password list, no enumeration), v7.67; Appendix C regenerated |
| 21:00 | `c4e035de` | E-mail accounts: screenshots of the pages at desktop and phone width (scripts/test-email-pages.sh: ocw-server --auth-dev with OCW_AUTH_DEV_MAIL_DIR, curl, headless Chromium), the rider name's error capitalised, formatting (spec 9.2 H5) |
| 21:05 | `de95f257` | Spec 9.2 H5: e-mail accounts live on ocw (bundle c4e035de; the live checks) |
| 21:07 | `fc0b0978` | WIP H3 lenient providers |
| 21:08 | `df4847a5` (merge) | Merge the H5 branch (e-mail accounts) into H3 |
| 21:19 | `b0d3206c` | The deploy server receives mail: it fetches the mailbox <e-mail> over IMAP read-only into a local Maildir, records bounces as JSON lines, mail-inbox lists them (spec 9.2 H4, 11.6, v7.67) |
| 21:19 | `cd5fc5d7` | Planned: automated smoothness and frame-rate tests – ride measures without GPU, frame-time recorder with hitch causes, network profiles, baselines, steps S1–S11, questions Q1–Q8 (spec 11.4.2, v7.67) |
| 21:20 | `9bb1a8af` (merge) | Merge: planned automated smoothness and frame-rate tests – new 11.4.2 (planning) with Q1–Q8, 11.4 Performance row fix (spec 11.4, 11.4.2, v7.67) |
| 21:31 | `3da71cc3` | Spec 9.2 H3: the apps sign in at the public accounts server by default – live on ocw (bundle 0.2.8-df4847a5 with H5: ocw-accounts with the clients and CORS for the live page, ocw-server checking the tokens with keys read on 127.0.0.1:8480), scripts/test-account-live.py (v7.68) |
| 21:36 | `8af8c991` | Planned: smooth rider motion under packet loss, delay and reordering – diagnosis of today's jumps, tick-timed adaptive jitter buffer, dead reckoning along the path, error blending, input redundancy and ack with replay, junction choices in datagrams, compact split snapshots, steps N1–N13, questions Q1–Q5 (spec 6.2.1, v7.68) |
| 21:37 | `d8a0b80e` (merge) | Merge: planned smooth rider motion under packet loss, delay and reordering – new 6.2.1 (planning) with steps N1–N13, Q1–Q5 (spec 6.2.1, v7.68) |
| 21:39 | `16c8ed0c` | Planned: camera control with the gamepad's right stick (spec 3.2.6, v7.69) |
| 21:40 | `0b0d1718` (merge) | Merge: planned camera control with the right stick – new 3.2.6 (planning) with Q1–Q6 (spec 3.2.6, v7.69) |
| 21:59 | `eaae74f8` | Fix: a mailed link's button answered "The page expired" – Origin: null under no-referrer (spec 9.2 H5, v7.68) |
| 22:00 | `2a7c9214` (merge) | Merge: H5 e-mail accounts with the fix for "The page expired" on the mailed links' buttons (spec 9.2 H5, v7.70, v7.71) |
| 22:03 | `1e7cb235` | Fixed: the exit chosen at a junction is taken again – the server keeps one choice per junction, the client no longer wipes the current junction's choice with a "no choice" for the next one (spec 2.2.1, 6.5, v7.70) |
| 22:03 | `c58e1941` (merge) | Merge origin/main into the junction choice fix (the version row renumbered 7.70) |
| 22:04 | `695320d4` | cargo fmt (spec 9.2 H5 fix) |
| 22:04 | `e72d2882` | Spec 6.2.1 P1: the junction choices are kept per junction since v7.70 |
| 22:05 | `66d4ac6d` | Junction choice fix: god mode clears the pending choices too; rustfmt |
| 22:13 | `c7d3c60e` | Planned: closing the test gaps – coverage measured (lines 86.7 %, the glue and render layers 77–86 %), 75 use cases mapped to their tests, ranked gaps, steps T1–T14, questions Q1–Q4 (spec 11.4.3, docs/testing/use-case-matrix.md, v7.70) |
| 22:14 | `93d766b4` (merge) | Merge: planned closing of the test gaps – new 11.4.3 (planning) with Q1–Q4 and docs/testing/use-case-matrix.md (spec 11.4.3, v7.70) |
| 22:15 | `82d9d3bc` | Junction choice regression test through the desktop's own glue: the exit key via the steer system, send_steer to the stepped local server, the rider takes the exit on both sides |
| 22:17 | `cac224d2` | Planned: workshop, dressing room and a character portrait in the account (spec 9.2.1, v7.71) |
| 22:18 | `d9583df0` (merge) | Merge: planned workshop, dressing room and a character portrait in the account – new 9.2.1 (planning) with Q1–Q6 (spec 9.2.1, v7.71) |
| 22:27 | `ffda0af2` | Junction choice tests: ride just past the junction (the crossroads' arms end in U-turns) |
| 22:29 | `86d61f85` | The ride's climbing next to the distance ridden: "12.34 km ↑ 1234 m" in the bike computer's place line (ft in imperial), also in Unicorn flight; one hysteresis count (ocw_fit::Ascent) for the HUD and the FIT file's total ascent (spec 3.2, v7.68) |
| 22:29 | `cdb4e3fc` (merge) | Merge origin/main into the climbing branch: the climbing next to the distance renumbered to v7.72 (spec 3.2), Appendix C regenerated |
| 22:31 | `8e214ba2` | Scene freeride-junction-left-right: 50 s, a second chosen exit, probes for the next junctions |
| 22:34 | `59b5365e` | Junction choice tests: clippy (no to_ method name, a type for the cases) |
| 22:38 | `3338be47` (merge) | Merge fix/h5-confirm-click (forms with Origin: null) and main into H3 |
| 22:38 | `43d82a5b` | Junction choice fix: a choice the prediction used up at the lock is never taken back (a short dead end's U-turn brings the same junction back as the next one) |
| 22:38 | `cd39d61c` | The proposals of today's plans accepted: smoothness tests, smooth network motion, test gaps, right-stick camera, account workshop and portrait (spec 11.4.2, 6.2.1, 11.4.3, 3.2.6, 9.2.1, v7.72) |
| 22:39 | `ba5d7882` (merge) | Merge: H4 mail outbox + H5 e-mail accounts in services/accounts, with the fix for the accounts pages' forms refused in real browsers (Referrer-Policy no-referrer → Origin: null) (spec 9.2 H4, H5, v7.73, v7.74) |
| 23:11 | `6ced1680` (merge) | Merge: the deploy server receives mail – ocw_mail_fetch.py fetches <e-mail> over IMAP read-only into a local Maildir, bounces as JSON lines, mail-inbox, mail_imap / imap_* settings, the [mail_imap] secret example (spec 9.2 H4, 11.6, v7.75) |
| 23:13 | `b283b329` | Input → effect table through both apps' glue (spec 11.4.3 T2, work in progress) |
| 23:14 | `5228b4e9` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a4e49f8e614cce755 |
| 23:14 | `7ff844a9` | Menu and console walk (spec 11.4.3 T6, work in progress) and the matrix's input rows (T2) |
| 23:29 | `fbf7f924` | Spec 2.2.1 / 7.70: where the junction choice bug showed (every time in the browser, by timing on the desktop and over a network) |
| 23:29 | `8ebf3f47` | Spec: the junction choice fix renumbered 7.75 (main is at 7.74) |
| 23:30 | `ff88fc55` (merge) | Merge origin/main into the junction choice fix (the version row renumbered 7.75) |
| 23:30 | `f2ec9227` | Use-case matrix: the junction exit row covered (v7.75) |
| 23:33 | `f1f81377` | scripts/test-account-live.py --form: a real browser's e-mail sign-in post with a wrong password must answer 401, never "The page expired" (spec 9.2 H3/H5 live check) |
| 23:37 | `da6aaedc` | test_home: test_sync_fill_resync no longer flaky – age the first sync's files before the second |
| 23:38 | `be49522f` (merge) | The apps sign in at the public accounts server on ocw.newk.it by default; the public game server checks the tokens (spec 9.2 H3, v7.76) |
| 23:39 | `bcf880a5` | Built: the other riders never stop or jump because of the network – 6.2.1 N1 – N5 (spec 6.2.1, v7.76) |
| 23:39 | `8dc6e0f9` | Every rider's bike lights on every screen, with a light budget (spec 9I-S2, Q3, v7.76) |
| 23:39 | `11c00db1` | Smoothness tests S1 – S4 built: ride measures, ride tests through the simulated network, camera and streaming budget (spec 11.4.2, v7.73) |
| 23:39 | `3a53dfa0` | Test gaps T3, T4, T7, T8: free-ride scenarios on real roads, fix commits on the dashboard, whole rides, every setting through a restart (spec 11.4.3) |
| 23:43 | `1f339589` | Accounts: userinfo skips unknown provider names like discovery; the Account page's note names only the providers shown (spec 9.2 H3) |
| 23:44 | `f182ba06` (merge) | The exit chosen at a junction is taken again: the server keeps one choice per junction, and a "no choice" for the next junction no longer wipes the current one (spec 2.2.1, 6.5, v7.77) |
| 23:47 | `79fc0fd5` | Menu and console walk: final files from the walk (spec 11.4.3 T6), mod order |
| 23:47 | `5adee197` (merge) | Merge remote-tracking branch 'origin/main' into worktree-agent-a4e49f8e614cce755 |

## Builds and build servers

393 build/test runs on the build machines, 81.6 h in total, 37 failed; 1434 server samples; cargo compiled 37967 crates in 21.0 h, 15.7 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 23 | 21.7 | 8.3 | 6880 | 1.2 | 7 | 99% |
| leela | 114 | 15.2 | 4.9 | 9367 | 2.0 | 7 | 100% |
| macos | 91 | 18.2 | 3.8 | 11221 | 6.7 | 8 | 100% |
| marge | 165 | 26.6 | 4.0 | 10499 | 5.8 | 15 | 99% |

Failed runs:

- 00:10 leela: `make check` (exit 2, log `build-log/001003-leela-4104836.log`)
- 01:04 macos: `cargo build --release -p ocw-bot` (exit 1, log `build-log/010432-macos-148633.log`)
- 01:51 Win11Builder: `$env:CARGO_BUILD_JOBS=2; cargo run --release -p ocw-assets -- model export-all -` (exit 1, log `build-log/015109-Win11Builder-371623.log`)
- 01:32 marge: `make test-smoke && make test-web && echo ALL-GREEN` (exit 2, log `build-log/013205-marge-284835.log`)
- 01:46 Win11Builder: `cargo clippy --workspace --all-targets -- -D warnings; if ($LASTEXITCODE -ne 0) ` (exit 1, log `build-log/014606-Win11Builder-321219.log`)
- 02:33 marge: `make test-smoke` (exit 2, log `build-log/023337-marge-529222.log`)
- 03:18 marge: `target/release/ocw-bot verdict --server-stats target/mp/stats.json --processes 2` (exit 1, log `build-log/031858-marge-745761.log`)
- 10:53 marge: `scripts/test-deploy-server.sh; python3 deploy/server/test_deploy_server.py MailT` (exit 255, log `build-log/105337-marge-2235323.log`)
- 10:54 leela: `scripts/test-deploy-server.sh 2>&1 | grep -E "^(ok|FAIL|skip)|Error|FAILED"; pyt` (exit 1, log `build-log/105407-leela-2236617.log`)
- 11:04 macos: `command -v shellcheck && shellcheck deploy/server/mail-setup.sh deploy/server/ki` (exit 1, log `build-log/110447-macos-2276760.log`)
- 11:20 leela: `for f in deploy/server/mail-setup.sh deploy/server/kit/ocw-mail; do sh -n "$f" &` (exit 1, log `build-log/112023-leela-2339161.log`)
- 11:34 marge: `scripts/test-deploy-server.sh` (exit 1, log `build-log/113436-marge-2467746.log`)
- 13:32 macos: `cargo fmt --all -- --check` (exit 1, log `build-log/133201-macos-2951586.log`)
- 13:32 macos: `cargo fmt --all -- --check` (exit 1, log `build-log/133215-macos-2952273.log`)
- 15:14 marge: `scripts/test-deploy-server.sh` (exit 1, log `build-log/151416-marge-3299116.log`)
- 15:14 marge: `scripts/test-deploy-server.sh` (exit 1, log `build-log/151433-marge-3299807.log`)
- 15:17 marge: `scripts/test-deploy-server.sh 2>&1 | tail -60` (exit 255, log `build-log/151712-marge-3306234.log`)
- 15:18 marge: `OCW_LIVE_ROAD_FILE=services/server/src/live_road/fixtures/dgt-2026-11-28.xml scr` (exit 255, log `build-log/151825-marge-3309351.log`)
- 15:19 marge: `OCW_LIVE_ROAD_FILE=services/server/src/live_road/fixtures/dgt-2026-11-28.xml scr` (exit 255, log `build-log/151905-marge-3311073.log`)
- 15:18 marge: `scripts/test-deploy-server.sh && python3 -m py_compile scripts/home-shots.py && ` (exit 255, log `build-log/151840-marge-3310021.log`)
- 15:19 marge: `scripts/test-deploy-server.sh && python3 -m py_compile scripts/home-shots.py && ` (exit 255, log `build-log/151922-marge-3311809.log`)
- 15:19 leela: `set -e; command -v podman; cargo build --release --locked -p ocw-server --bin oc` (exit 1, log `build-log/151923-leela-3311904.log`)
- 15:22 macos: `make lint && cargo test -p ocw-client public` (exit 2, log `build-log/152207-macos-3319320.log`)
- 15:22 leela: `cargo test -p ocw-desktop netcheck && cargo check -p ocw-web --target wasm32-unk` (exit 101, log `build-log/152207-leela-3319348.log`)
- 18:41 Win11Builder: `cargo test -p ocw-client -p ocw-render -p ocw-ui 2>&1 | Select-Object -Last 80` (exit 101, log `build-log/184124-Win11Builder-4020022.log`)
- 20:14 macos: `cargo test -p ocw-desktop && python3 -m pytest -q deploy/server/test_deploy_serv` (exit 1, log `build-log/201432-macos-102829.log`)
- 20:33 marge: `bash test-output/h3-marge.sh` (exit 127, log `build-log/203349-marge-152119.log`)
- 21:16 macos: `command -v shellcheck && shellcheck -S warning deploy/server/mail-setup.sh deplo` (exit 1, log `build-log/211643-macos-339774.log`)
- 21:25 marge: `scripts/render-scenes.sh --out test-output/scenes/climbing-after --scenes script` (exit 1, log `build-log/212549-marge-371459.log`)
- 20:33 Win11Builder: `cargo fmt --all -- --check; if ($LASTEXITCODE -ne 0) { Write-Output "FMT_FAIL" }` (exit 101, log `build-log/203331-Win11Builder-151332.log`)
- 21:50 marge: `make test-smoke > test-output/smoke-climb.log 2>&1; echo SMOKE_EXIT=$?; make tes` (exit 1, log `build-log/215027-marge-450006.log`)
- 21:53 Win11Builder: `cargo test -p ocw-sim pending_choices; cargo test -p ocw-sim junction_choices_fo` (exit 101, log `build-log/215331-Win11Builder-456901.log`)
- 23:24 leela: `cargo test -p ocw-web walk_tests -- --nocapture --test-threads=4 > /tmp/t6-web.o` (exit 1, log `build-log/232426-leela-946516.log`)
- 23:30 leela: `cargo test -p ocw-web walk_tests -- --nocapture --test-threads=4 > /tmp/t6-web.o` (exit 1, log `build-log/233039-leela-966102.log`)
- 23:39 macos: `cargo fmt --all --check && cargo test -p ocw-auth -p ocw-client account && cargo` (exit 1, log `build-log/233934-macos-999100.log`)
- 23:16 Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "test result|FAILED|panicke` (exit 101, log `build-log/231619-Win11Builder-889585.log`)
- 22:42 Win11Builder: `cargo test --workspace *> $env:TEMP\ocw-test.log; "test rc=$LASTEXITCODE"; Selec` (exit 101, log `build-log/224200-Win11Builder-678467.log`)

Longest runs:

- 133 min on Win11Builder: `cargo test --workspace`
- 119 min on Win11Builder: `cargo test --workspace *> $env:TEMP\ocw-test.log; "test rc=$LASTEXITCODE"; Selec`
- 119 min on Win11Builder: `cargo test --workspace 2>&1 | Select-String -Pattern "test result|panicked|FAILE`
- 87 min on Win11Builder: `cargo fmt --all -- --check; if ($LASTEXITCODE -ne 0) { Write-Output "FMT_FAIL" }`
- 80 min on Win11Builder: `cargo test --workspace`

## Token usage

1.48 B tokens in 6,802 model messages (output 3.8 M, cache reads 1.43 B, cache writes 38.0 M, uncached input 15 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 915.7 M | 2.4 M | 3,957 |
| Planning & spec | 191.8 M | 620 k | 1,132 |
| Build, release & infra | 110.1 M | 166 k | 475 |
| UI & menus | 103.0 M | 225 k | 406 |
| Riders & bikes | 67.1 M | 172 k | 353 |
| Art project | 47.6 M | 108 k | 233 |
| Multiplayer & server | 40.0 M | 77 k | 246 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Opus: accounts H3 (apps use ocw.newk.it) | Other | 77.7 M | 132 k |
| agent: Opus: accounts H2 on ocw.newk.it | Other | 76.1 M | 178 k |
| agent: Opus: road-closed barrier on the road | Other | 75.5 M | 167 k |
| agent: Opus: accounts H4+H5 (mail + e-mail accounts) | Other | 72.5 M | 207 k |
| agent: Opus: fix junction choices ignored | Other | 70.8 M | 142 k |
| agent: Build T6 menu/console walk | UI & menus | 65.0 M | 127 k |
| coordination: fyi, there are unused build capacities on mac and windows | Build, release & infra | 61.8 M | 29 k |
| agent: Opus: test gaps T3,T4,T7,T8 | Other | 56.8 M | 127 k |
| agent: Opus: smooth netcode N1–N5 | Other | 51.8 M | 167 k |
| agent: Opus: move all art to ocw.newk.it | Other | 50.6 M | 145 k |
| agent: Opus: fix remote riders' bike lights | Riders & bikes | 48.1 M | 114 k |
| coordination: accept proposals and start all (s1-4,N1-5,T1-8) | Other | 42.2 M | 32 k |
| agent: Opus: next unblocked spec feature (4) | Planning & spec | 39.6 M | 105 k |
| agent: Opus: home page H1 + 9.2 decisions | Other | 39.0 M | 126 k |
| agent: Opus: test gaps T2+T6 (input, menus) | UI & menus | 30.6 M | 75 k |
| agent: Opus: smoothness tests S1–S4 | Other | 28.6 M | 133 k |
| agent: Opus: day 19 video + README | Art project | 27.1 M | 52 k |
| agent: Opus: test gaps T1+T5 (parity, wire) | Other | 26.7 M | 84 k |
| agent: Opus: next unblocked spec feature (2) | Planning & spec | 26.5 M | 63 k |
| agent: Opus: elevation gain next to km in navi | Other | 25.8 M | 64 k |
| agent: Opus: next unblocked spec feature (3) | Planning & spec | 24.5 M | 66 k |
| agent: Opus: next unblocked spec feature | Planning & spec | 22.7 M | 53 k |
| coordination: where to register the google callback | Other | 22.3 M | 20 k |
| agent: Opus: fix confirm button "page expired" | Other | 19.0 M | 67 k |
| coordination: move all artwork and files to ocw-files. make sure nothing gets lost. update the… | Art project | 16.9 M | 24 k |
| agent: Opus: merge per-rider Echo | Riders & bikes | 15.7 M | 52 k |
| agent: Opus: release 0.2.8 + deploy ocw.newk.it | Build, release & infra | 15.5 M | 43 k |
| agent: Opus: plan untested use cases | Planning & spec | 14.7 M | 64 k |
| agent: Opus: merge server start + restart | Multiplayer & server | 14.2 M | 33 k |
| agent: Opus: mail from ocw.newk.it | Other | 14.1 M | 77 k |
| agent: Opus: finish T2/T6 (spec, checks) | Planning & spec | 13.2 M | 40 k |
| coordination: yes | Other | 11.2 M | 11 k |
| coordination: gamepad: the second (right) analogstick should be used to move the camera. plan … | Planning & spec | 10.9 M | 9 k |
| agent: Opus: IMAP inbox for <e-mail> | Other | 10.2 M | 68 k |
| agent: Opus: Windows glb export order | Build, release & infra | 10.0 M | 33 k |
| coordination: remove vercel and leftovers | Other | 9.8 M | 26 k |
| coordination: yes, delete stopped fly app and remove the server instance. remove everything re… | Multiplayer & server | 9.3 M | 8 k |
| coordination: planning: how about the workshop and dressing room is available when logging int… | Planning & spec | 9.2 M | 9 k |
| coordination: add the accumulated altitude next the km ridden in the navi. is there a hotkey t… | Other | 9.1 M | 9 k |
| agent: Opus: merge H3 + start release 0.2.9 | Build, release & infra | 8.1 M | 24 k |

## Prompts

41 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 04:18 | bump version and build a new release. drploy this release also to ocw.newk.it |
| 04:19 | yes, delete stopped fly app and remove the server instance. remove everything regarding fly so that we have no cost. |
| 04:21 | remove vercel and leftovers |
| 10:33 | do the planning for the account creation page. So the idea is that there is like a home page running on ocw.newkit, and that from there you  |
| 10:34 | prepare the move of the data from the GitHub LFS to Marge. So what should go over are all the zip files for now. Leave the rest on LFS. How  |
| 10:42 | where are the zips? all should go to ocw.newk.it. |
| 10:44 | Lets sent email from ocw.newk.it. You can do the required domain settings for dmarc, spf and dkim yourself since you have the netcup api key |
| 10:47 | what would free space on lfs? |
| 11:02 | move all artwork and files to ocw-files. make sure nothing gets lost. update the readme and everything else. leave the ocw-art readme file l |
| 14:25 | can  you send a testmail from ocw to <e-mail> |
| 14:31 | setup relay now, create example credentials and i'll fill in |
| 14:39 | update: the road closed barrier should be placed on the road, but such that you can ride around if you want. |
| 14:49 | i've updated the relay information for newk.it |
| 14:52 | i've received the test mail and replied, can you see the reply |
| 14:56 | whats the status on the ocw main page and the account site? |
| 15:01 | accept proposals. postpone strava if that would mean buying strava access. use this for imprint "newk it GmbH, <name>, <name>, Germany" |
| 15:45 | where to register the google callback |
| 19:51 | this is what i find in google console -> API & Services:  Cloud OAuth Service API |
| 20:08 | where do i put the secret exactly? wouldnt it make sense to put it in secrets.toml? |
| 20:11 | okay, done |
| 20:18 | H3? |
| 20:18 | take the imprint details from www.newk.it |
| 20:18 | yes |
| 20:19 | use <e-mail> as e-mail, but do not embedded it as text but as image. |
| 20:20 | no phone |
| 20:21 | whats H4? |
| 20:22 | yes |
| 21:09 | Yes, use the gmail address from before. You can also setup IMAP on ocw to receive the mails to ocw@newk. it |
| 21:11 | do we have to rebuild the app to get the account integration in? |
| 21:15 | yes, release 0.2.9 once H3 is merged |
| 21:15 | plann for unit tests that check for ride smoothnes and frame rate stability. |
| 21:17 | add the accumulated altitude next the km ridden in the navi. is there a hotkey to ena le or disiable navi? yesterday i habent seen it all th |
| 21:28 | plan for a solution to avoid rider jumping in network multiplayer if packets are lost/delayed/reordered |
| 21:29 | bug: i noticed that a network rider does not show his light in my screen and vice-versa |
| 21:30 | bug: i noticed the junction choises did not have an effect. fix that and create a unit test for that usecase. |
| 21:30 | planning: investigate and plan for usecases that are currently not tested in unit tests |
| 21:32 | gamepad: the second (right) analogstick should be used to move the camera. plan for a good control mechanism. |
| 21:43 | i've received the test mail. but when i've tried to click on the Confirm My Address butten i got this: The page expired  This form is too ol |
| 22:09 | Why is H3 checked on windows? Does that mean the deploy server could be on windows? |
| 22:12 | planning: how about the workshop and dressing room is available when logging into your account? would that be possible? use a rendering of t |
| 22:35 | accept proposals and start all (s1-4,N1-5,T1-8) |

## Features

35 spec versions added, 32 landed by a merge; 4 deploys, 1 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 7.43 | The Fly server's memory | 01:49 `ffa4cdab` (merge) | ok at 02:32 (commit) |
| 7.44 | Decided: the hairline thins with age | 01:49 `ffa4cdab` (merge) | ok at 02:32 (commit) |
| 7.45 | One start place per server, and Restart works on a server | 01:49 `ffa4cdab` (merge) | ok at 02:32 (commit) |
| 7.46 | A photo key | 02:42 `a30588ff` (merge) | ok at 02:42 (commit) |
| 7.47 | Decided: 6 Q1 – the deploy server is the public server | 03:20 `765d2649` (merge) | ok at 03:20 (commit) |
| 7.48 | Settings → Heart-rate sensor in both apps | 03:20 `765d2649` (merge) | ok at 03:20 (commit) |
| 7.49 | The voice Echo rider is per rider | 03:20 `765d2649` (merge) | ok at 03:20 (commit) |
| 7.50 | The long hairstyles' curtain sides face outward on every platform | 04:04 `3655eb01` (merge) | ok at 04:05 (commit) |
| 7.51 | The first deploy server runs the Tenerife game server | 05:58 `68775c3a` (merge) | – |
| 7.52 | Decided: 6 Q2 – the deploy server's voice is a LiveKit of its own with fixed keys | 05:58 `68775c3a` (merge) | – |
| 7.53 | Fly.io and Vercel removed | 05:59 `7c921313` (merge) | ok at 06:00, 97 suites, 4453 passed, 0 failed (commit) |
| 7.54 | Left-handed touch buttons | 09:04 `19b5f231` (merge) | ok at 10:07 (commit) |
| 7.55 | Planned: a home page with account creation on ocw.newk.it | 10:40 `17dd14fa` (merge) | – |
| 7.56 | Mail is sent by the deploy server itself | 11:04 `1c54682d` (merge) | ok at 11:04, 97 suites, 4455 passed, 0 failed (commit) |
| 7.57 | Touch haptics | 11:30 `21845814` (merge) | – |
| 7.58 | The art project's artwork and files moved to the deploy server, and the art project has a… | 12:40 `b732dabe` (merge) | ok at 13:33 (commit) |
| 7.59 | "Road closed" signs at the ends of live closures | 14:05 `9b948beb` (merge) | ok at 14:36 (commit) |
| 7.60 | Mail goes out through an authenticated SMTP relay | 15:06 `2eb62c8e` (merge) | – |
| 7.61 | Home page and accounts | 15:50 `3d3114b3` (merge) | ok at 15:50 (commit) |
| 7.62 | PostgreSQL and the accounts service are live on ocw.newk.it at https://ocw.newk.it:44433/… | 16:19 `86fee820` (merge) | ok at 16:20, 7 suites, 76 passed, 0 failed (commit) |
| 7.63 | The road-closed barrier stands on the road with a gap to ride around | 17:40 `2cb5d802` (merge) | ok at 19:06 (commit) |
| 7.64 | Google's OAuth client for the accounts service is kept in the coordinator's private confi… | 20:12 `f2a0f713` | – |
| 7.65 | The imprint's contact e-mail is shown only as an image, and the imprint has no telephone… | 20:26 `004b132e` | – |
| 7.66 | Touch mode for the menu | 20:30 `df16ee3f` (merge) | – |
| 7.67 | Planned: automated smoothness and frame-rate tests | 21:20 `9bb1a8af` (merge) | ok at 21:39, 3 suites, 19 passed, 1 failed (commit) |
| 7.68 | Planned: smooth rider motion under packet loss, delay and reordering | 21:37 `d8a0b80e` (merge) | – |
| 7.69 | Planned: camera control with the right stick | 21:40 `0b0d1718` (merge) | – |
| 7.70 | Planned: closing the test gaps | 22:14 `93d766b4` (merge) | – |
| 7.71 | Planned: workshop, dressing room and a character portrait in the account | 22:18 `d9583df0` (merge) | ok at 22:58, 1 suites, 5 passed, 6 failed (commit) |
| 7.72 | The proposals of today's plans accepted | 22:38 `cd39d61c` | – |
| 7.73 | E-mail accounts and the accounts service's mail are built | 22:39 `ba5d7882` (merge) | – |
| 7.74 | Fixed: a mailed link's button answered "The page expired" | 22:39 `ba5d7882` (merge) | – |
| 7.75 | The deploy server receives mail | 23:11 `6ced1680` (merge) | – |
| 7.76 | The apps sign in at the public accounts server on ocw.newk.it by default, and the public… | 23:38 `be49522f` (merge) | – |
| 7.77 | Fixed: the exit chosen at a junction is taken again | 23:44 `f182ba06` (merge) | ok at 23:44, 8 suites, 112 passed, 0 failed (commit) |

Deploys:

- 02:53 marge: `f864a58c` (ok)
- 05:13 marge: `2dd0526c` (ok)
- 09:59 marge: `19b5f231` (ok)
- 18:24 marge: `2cb5d802` (ok)

Releases:

- 05:52 v0.2.8 (pre-release)

## Agent jobs

76 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Diary: day 19 video and README | a903633f | 00:05 | 01:01 | merged |  |  |
| Merge: rejoin after a lost connection, net check | a7086656 | 00:07 | 00:07 | merged |  |  |
| Multiplayer: rejoin a server automatically after a network drop | a8b22edd | 00:07 | 00:07 | merged |  |  |
| Desktop: stay in the foreground at launch and restart | aa98bd76 | 00:10 | 00:10 | reported |  |  |
| Voice: Echo only for riders with the echo test, distinct look, rides beside its owner | ae45733f | 00:22 | 03:42 | merged |  |  |
| Merge: per-rider Echo | a61bc2be | 00:22 | 03:42 | merged |  |  |
| Riders: hairline with age (4N Q36 c) | a3a5b9a5 | 00:52 | 01:29 | merged |  |  |
| Merge: hairline with age | a43e2dc2 | 00:52 | 01:29 | merged |  |  |
| Controls: P takes a photo | a8d6b3b5 | 01:02 | 02:31 | merged |  |  |
| Merge: photo key P | a74eda3b | 01:02 | 02:31 | merged |  |  |
| Public server moves to ocw.newk.it (11.6 Q1 b) | abac871c | 01:20 | 02:52 | merged |  |  |
| Merge: ocw-server memory fix | a8e264bd | 01:29 | 01:29 | merged |  |  |
| Merge: ocw.newk.it as the public server | a093ea88 | 01:30 | 02:52 | merged |  |  |
| Merge: server start place and restart | a91df423 | 01:48 | 01:48 | merged |  |  |
| Server rides: one start place, restart on a server | a415e697 | 01:48 | 01:48 | merged |  |  |
| Fly: ocw-server out of memory after 2.5 h – find and fix | a0624643 | 01:49 | 01:49 | merged |  |  |
| Windows: deterministic hair model export | a8f12c7c | 01:50 | 04:53 | merged |  |  |
| Merge: heart-rate sensor page | aa8ebce0 | 03:19 | 03:19 | merged |  |  |
| Settings: heart-rate sensor with discover and pairing (ANT+ and Bluetooth) | abeb9f3e | 03:19 | 03:19 | merged |  |  |
| Merge: Windows test fixes (hair curtain, path separators) | a0072f43 | 04:03 | 04:53 | merged |  |  |
| Release 0.2.8 and deploy to ocw.newk.it | a59976d2 | 04:18 | 05:56 | merged |  |  |
| Remove Fly.io from the repo | aebdf88a | 04:21 | 06:52 | merged |  |  |
| Merge: deploy kit (ocw.newk.it) and Fly/Vercel removal | a3d43239 | 05:56 | 06:52 | merged |  |  |
| Tenerife server on ocw.newk.it (deploy kit) | a90e8024 | 06:52 | 06:52 | merged |  |  |
| Next unblocked spec feature | a599f30e | 07:36 | 09:58 | merged |  |  |
| Merge: left-handed touch layout | a1a88914 | 09:04 | 09:58 | merged |  |  |
| Next unblocked spec feature (2) | a0be51b4 | 09:59 | 11:48 | merged |  |  |
| Planning: home page and accounts on ocw.newk.it | a7cef646 | 10:33 | 10:48 | merged |  |  |
| Merge: home page and accounts plan | a853b412 | 10:40 | 10:48 | merged |  |  |
| Mail from ocw.newk.it (Postfix send-only, DKIM, SPF, DMARC) | a7f8d417 | 10:45 | 11:33 | merged |  |  |
| Merge: touch haptics | a7b1c3e0 | 10:58 | 11:48 | merged |  |  |
| Move all art media and files to ocw.newk.it; standalone art site | af2f05dd | 11:03 | 12:57 | merged |  |  |
| Merge: mail setup for ocw.newk.it | a2e4624a | 11:04 | 11:33 | merged |  |  |
| Merge: art move (OCW kit + OCW-ART publish) | a5fec0ba | 12:38 | 12:57 | merged |  |  |
| OCW-ART: subcommand --help guard (publish safety) | a43f06b3 | 12:58 | 13:07 | merged |  |  |
| Next unblocked spec feature (3) | a8a62213 | 13:08 | 15:07 | merged |  |  |
| Merge: road closed sign | a8457133 | 14:05 | 15:07 | merged |  |  |
| Mail relay via newk.it (smarthost) | a4fbd67e | 14:32 | 15:07 | merged |  |  |
| Road-closed barrier on the road with a gap | ae947262 | 14:39 | 18:24 | merged |  |  |
| Merge: mail relay | a9a6b818 | 14:41 | 15:07 | merged |  |  |
| Home page H1 + 9.2 decisions (imprint, legal pages) | a251f26d | 15:01 | 16:25 | merged |  |  |
| Accounts H2: PostgreSQL + ocw-accounts at /id on ocw.newk.it | abf5739e | 15:01 | 17:45 | merged |  |  |
| Merge: home page H1 | a11889a0 | 15:49 | 16:25 | merged |  |  |
| Merge: accounts H2 | a8f0a73b | 16:19 | 17:45 | merged |  |  |
| Merge: road-closed barrier with gap | a3c5fb32 | 16:55 | 18:24 | merged |  |  |
| Next unblocked spec feature (4) | a55b239e | 18:24 | 20:46 | merged |  |  |
| Merge: touch menu rows | abc23faa | 19:39 | 20:46 | merged |  |  |
| Google OAuth secret from secrets.toml | a700f28e | 20:09 | 20:13 | merged |  |  |
| Accounts H3: apps use ocw.newk.it as account server | a037b7a1 | 20:19 | 23:37 | reported |  |  |
| Imprint: contact e-mail as image, no phone | adadefa6 | 20:20 | 20:29 | merged |  |  |
| Accounts H4+H5: mail outbox, e-mail accounts | a3cfc9a6 | 20:22 | 23:26 | merged |  |  |
| Mail: IMAP inbox for <e-mail> on the deploy server | afcf66d9 | 21:09 | 23:38 | merged |  |  |
| Merge: accounts H4+H5 | aa0678d4 | 21:11 | 23:26 | merged |  |  |
| Planning: smoothness and frame-rate tests | afe6590a | 21:16 | 21:21 | merged |  |  |
| Navi: accumulated elevation gain next to km | a9c46d18 | 21:17 |  | started |  |  |
| Merge: IMAP inbox | a8661247 | 21:20 | 23:38 | merged |  |  |
| Merge: smoothness test plan | a19de694 | 21:20 | 21:21 | merged |  |  |
| Planning: no rider jumps under packet loss/delay/reordering | aa1ce7bc | 21:28 | 21:38 | merged |  |  |
| Bug: network riders' bike lights not shown | ad99af92 | 21:29 |  | started |  |  |
| Bug: junction choices have no effect | acc6ac15 | 21:30 | 23:38 | reported |  |  |
| Planning: untested use cases (coverage + use-case matrix) | aa118e90 | 21:31 | 22:18 | merged |  |  |
| Planning: camera control with the right stick | af4d0ee6 | 21:32 | 21:40 | merged |  |  |
| Merge: netcode smoothness plan | a5844b13 | 21:37 | 21:38 | merged |  |  |
| Merge: right-stick camera plan | a7a00c39 | 21:39 | 21:40 | merged |  |  |
| Bug: confirm button says page expired | a4c94472 | 21:44 | 23:26 | merged |  |  |
| Planning: workshop, dressing room and portrait in the account | a56f5b7d | 22:12 | 22:19 | merged |  |  |
| Merge: test-gap plan | a6b8a583 | 22:14 | 22:18 | merged |  |  |
| Merge: account workshop/portrait plan | a5340a48 | 22:18 | 22:19 | merged |  |  |
| Spec: accepted proposals of today's plans + CLAUDE.md layer rule | a1e76ce0 | 22:36 | 22:39 | merged |  |  |
| Smoothness tests 11.4.2 S1-S4 | a085c959 | 22:36 |  | started |  |  |
| Smooth netcode 6.2.1 N1-N5 | a7c76f93 | 22:36 |  | started |  |  |
| Test gaps T1+T5 (remote parity, wire completeness) | afac738c | 22:36 |  | started |  |  |
| Test gaps T2+T6 (input to effect, menu/console walk) | a4e49f8e | 22:36 | 23:48 | abandoned |  |  |
| Test gaps T3,T4,T7,T8 | aac19fa0 | 22:36 |  | started |  |  |
| Finish T2/T6: spec, browser walk, checks | ae79417c | 23:15 |  | started |  |  |
| Merge H3, live page, release 0.2.9 | afdab98d | 23:37 |  | started |  |  |

## Incidents

150 collected (disk-full 3, janitor-delete 125, machine-offline 11, machine-online 10, runs-failed 1), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:00 | disk-full | macos | disk home on macos at 96 % |
| 00:05 | janitor-delete | marge | janitor delete OCW-worktree-agent-a8b22edd15250bb05/target (21.3 GB) |
| 00:05 | janitor-delete | leela | janitor delete OCW-worktree-agent-a8b22edd15250bb05/target (40.3 GB) |
| 00:05 | janitor-delete | macos | janitor delete OCW-worktree-agent-a8b22edd15250bb05/target (37.9 GB) |
| 00:06 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a8b22edd15250bb05/target (10.9 GB) |
| 00:06 | janitor-delete | marge | janitor delete OCW-merge-rejoin/target (13.6 GB) |
| 00:07 | janitor-delete | leela | janitor delete OCW-merge-rejoin/target (33.8 GB) |
| 01:11 | janitor-delete | macos | janitor alert  (0.0 GB) |
| 01:26 | disk-full | Win11Builder | disk C: on Win11Builder at 90 % |
| 01:27 | janitor-delete | marge | janitor delete OCW-worktree-agent-a3a5b9a59989bba70/target (44.9 GB) |
| 01:27 | janitor-delete | leela | janitor delete OCW-worktree-agent-a3a5b9a59989bba70/target (47.0 GB) |
| 01:28 | janitor-delete | macos | janitor delete OCW-worktree-agent-a3a5b9a59989bba70/target (25.2 GB) |
| 01:28 | janitor-delete | marge | janitor delete OCW-merge-hairline/target (8.3 GB) |
| 01:28 | janitor-delete | leela | janitor delete OCW-merge-hairline/target (23.3 GB) |
| 01:30 | janitor-delete | marge | janitor delete OCW-merge-mem/target (8.3 GB) |
| 01:30 | janitor-delete | leela | janitor delete OCW-merge-mem/target (45.6 GB) |
| 01:30 | janitor-delete | macos | janitor delete OCW-merge-mem/target (19.8 GB) |
| 01:47 | janitor-delete | marge | janitor delete OCW-worktree-agent-a06246437d2d42108/target (11.9 GB) |
| 01:47 | janitor-delete | leela | janitor delete OCW-worktree-agent-a06246437d2d42108/target (46.0 GB) |
| 01:47 | janitor-delete | marge | janitor delete OCW-worktree-agent-a415e6979478b0055/target (16.9 GB) |
| 01:47 | janitor-delete | leela | janitor delete OCW-worktree-agent-a415e6979478b0055/target (56.6 GB) |
| 01:47 | janitor-delete | macos | janitor delete OCW-worktree-agent-a415e6979478b0055/target (15.8 GB) |
| 01:47 | janitor-delete | macos | janitor delete OCW-merge-start/target (0.8 GB) |
| 01:47 | janitor-delete | marge | janitor delete OCW-merge-start/target (17.8 GB) |
| 01:47 | janitor-delete | leela | janitor delete OCW-merge-start/target (67.1 GB) |
| 01:48 | janitor-delete | Win11Builder | janitor delete OCW-merge-start/target (0.0 GB) |
| 01:49 | janitor-delete | Win11Builder | janitor delete OCW-merge-mem/target (19.4 GB) |
| 02:30 | janitor-delete | marge | janitor delete OCW-worktree-agent-a8d6b3b5c99ee0645/target (13.3 GB) |
| 02:30 | janitor-delete | leela | janitor delete OCW-worktree-agent-a8d6b3b5c99ee0645/target (42.2 GB) |
| 02:30 | janitor-delete | macos | janitor delete OCW-worktree-agent-a8d6b3b5c99ee0645/target (15.3 GB) |
| 02:30 | janitor-delete | marge | janitor delete OCW-merge-photo/target (14.4 GB) |
| 02:30 | janitor-delete | leela | janitor delete OCW-merge-photo/target (29.6 GB) |
| 02:51 | janitor-delete | marge | janitor delete OCW-worktree-agent-abac871c119309631/target (24.5 GB) |
| 02:51 | janitor-delete | leela | janitor delete OCW-worktree-agent-abac871c119309631/target (22.5 GB) |
| 02:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-abac871c119309631/target (17.9 GB) |
| 02:52 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-abac871c119309631/target (9.0 GB) |
| 02:52 | janitor-delete | marge | janitor delete OCW-merge-public/target (14.3 GB) |
| 02:52 | janitor-delete | leela | janitor delete OCW-merge-public/target (37.1 GB) |
| 03:17 | janitor-delete | marge | janitor delete OCW-worktree-agent-abeb9f3ea792cee31/target (12.5 GB) |
| 03:17 | janitor-delete | leela | janitor delete OCW-worktree-agent-abeb9f3ea792cee31/target (43.4 GB) |
| 03:17 | janitor-delete | macos | janitor delete OCW-worktree-agent-abeb9f3ea792cee31/target (15.8 GB) |
| 03:17 | janitor-delete | marge | janitor delete OCW-merge-hr/target (50.5 GB) |
| 03:17 | janitor-delete | leela | janitor delete OCW-merge-hr/target (65.4 GB) |
| 03:17 | janitor-delete | macos | janitor delete OCW-merge-hr/target (16.8 GB) |
| 03:18 | janitor-delete | Win11Builder | janitor delete OCW-merge-hr/target (27.7 GB) |
| 03:41 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae45733fc8da02429/target (13.5 GB) |
| 03:41 | janitor-delete | leela | janitor delete OCW-worktree-agent-ae45733fc8da02429/target (50.9 GB) |
| 03:41 | janitor-delete | macos | janitor delete OCW-worktree-agent-ae45733fc8da02429/target (11.5 GB) |
| 03:41 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-ae45733fc8da02429/target (8.8 GB) |
| 03:41 | janitor-delete | marge | janitor delete OCW-merge-echo/target (21.4 GB) |
| 03:42 | janitor-delete | leela | janitor delete OCW-merge-echo/target (44.9 GB) |
| 03:42 | janitor-delete | macos | janitor delete OCW-merge-echo/target (18.9 GB) |
| 04:52 | janitor-delete | marge | janitor delete OCW-worktree-agent-a8f12c7c506c575dc/target (1.3 GB) |
| 04:52 | janitor-delete | macos | janitor delete OCW-worktree-agent-a8f12c7c506c575dc/target (7.8 GB) |
| 04:52 | janitor-delete | leela | janitor delete OCW-worktree-agent-a8f12c7c506c575dc/target (47.7 GB) |
| 04:53 | janitor-delete | Win11Builder | janitor delete OCW-worktree-agent-a8f12c7c506c575dc/target (10.0 GB) |
| 04:53 | janitor-delete | marge | janitor delete OCW-merge-win/target (8.3 GB) |
| 04:53 | janitor-delete | leela | janitor delete OCW-merge-win/target (37.0 GB) |
| 04:53 | janitor-delete | Win11Builder | janitor delete OCW-merge-win/target (8.3 GB) |

## Media

| Time | File |
|---|---|
| 00:04:11 | [000411-photo-key-desktop-after-p-preview.png](000411-photo-key-desktop-after-p-preview.png) |
| 00:07:32 | [000732-web-web-ble-hr-hr-discover-phone.jpg](000732-web-web-ble-hr-hr-discover-phone.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-discover.jpg](000732-web-web-ble-hr-hr-discover.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-nobt-phone.jpg](000732-web-web-ble-hr-hr-nobt-phone.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-nobt.jpg](000732-web-web-ble-hr-hr-nobt.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-paired-phone.jpg](000732-web-web-ble-hr-hr-paired-phone.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-paired.jpg](000732-web-web-ble-hr-hr-paired.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-settings.jpg](000732-web-web-ble-hr-hr-settings.jpg) |
| 00:07:32 | [000732-web-web-ble-hr-hr-unpaired.jpg](000732-web-web-ble-hr-hr-unpaired.jpg) |
| 00:08:45 | [000845-42f34e5f-shot-ocw.jpg](000845-42f34e5f-shot-ocw.jpg) |
| 00:08:55 | [000855-42f34e5f-shot-wayland-ocw-wayland.jpg](000855-42f34e5f-shot-wayland-ocw-wayland.jpg) |
| 00:09:21 | [000921-relaunch-relaunch-after-adapter-and-reset.jpg](000921-relaunch-relaunch-after-adapter-and-reset.jpg) |
| 00:13:16 | [001316-photo-key-desktop-OCW-2026-11-30-00-13-14.jpg](001316-photo-key-desktop-OCW-2026-11-30-00-13-14.jpg) |
| 00:13:16 | [001316-photo-key-desktop-photo-key-preview.jpg](001316-photo-key-desktop-photo-key-preview.jpg) |
| 00:14:45 | [001445-4908f4f9-shot-ocw.jpg](001445-4908f4f9-shot-ocw.jpg) |
| 00:14:55 | [001455-4908f4f9-shot-wayland-ocw-wayland.jpg](001455-4908f4f9-shot-wayland-ocw-wayland.jpg) |
| 00:21:50 | [002150-photo-key-web-web-calendar-select.jpg](002150-photo-key-web-web-calendar-select.jpg) |
| 00:21:50 | [002150-photo-key-web-web-calendar.jpg](002150-photo-key-web-web-calendar.jpg) |
| 00:21:50 | [002150-photo-key-web-web-console.jpg](002150-photo-key-web-web-console.jpg) |
| 00:21:50 | [002150-photo-key-web-web-damage-crash.jpg](002150-photo-key-web-web-damage-crash.jpg) |
| 00:21:50 | [002150-photo-key-web-web-damage-fresh.jpg](002150-photo-key-web-web-damage-fresh.jpg) |
| 00:21:50 | [002150-photo-key-web-web-devices-collapsed.jpg](002150-photo-key-web-web-devices-collapsed.jpg) |
| 00:21:50 | [002150-photo-key-web-web-devices-expanded.jpg](002150-photo-key-web-web-devices-expanded.jpg) |
| 00:21:50 | [002150-photo-key-web-web-gamepad.jpg](002150-photo-key-web-web-gamepad.jpg) |
| 00:21:50 | [002150-photo-key-web-web-gps.jpg](002150-photo-key-web-web-gps.jpg) |
| 00:21:50 | [002150-photo-key-web-web-history-delete.jpg](002150-photo-key-web-web-history-delete.jpg) |
| 00:21:50 | [002150-photo-key-web-web-history-ride-file.jpg](002150-photo-key-web-web-history-ride-file.jpg) |
| 00:21:50 | [002150-photo-key-web-web-history-ride-map.jpg](002150-photo-key-web-web-history-ride-map.jpg) |
| 00:21:50 | [002150-photo-key-web-web-hud.jpg](002150-photo-key-web-web-hud.jpg) |
| 00:21:50 | [002150-photo-key-web-web-input-mapping-capture.jpg](002150-photo-key-web-web-input-mapping-capture.jpg) |
| 00:21:50 | [002150-photo-key-web-web-input-mapping-junctions.jpg](002150-photo-key-web-web-input-mapping-junctions.jpg) |
| 00:21:50 | [002150-photo-key-web-web-input-mapping-swapped.jpg](002150-photo-key-web-web-input-mapping-swapped.jpg) |
| 00:21:50 | [002150-photo-key-web-web-input-mapping.jpg](002150-photo-key-web-web-input-mapping.jpg) |
| 00:21:50 | [002150-photo-key-web-web-join.jpg](002150-photo-key-web-web-join.jpg) |
| 00:21:50 | [002150-photo-key-web-web-menu.jpg](002150-photo-key-web-web-menu.jpg) |
| 00:21:50 | [002150-photo-key-web-web-photo-key-preview.jpg](002150-photo-key-web-web-photo-key-preview.jpg) |
| 00:21:50 | [002150-photo-key-web-web-photo-preview.jpg](002150-photo-key-web-web-photo-preview.jpg) |
| 00:21:50 | [002150-photo-key-web-web-ride.jpg](002150-photo-key-web-web-ride.jpg) |
| 00:21:50 | [002150-photo-key-web-web-riders.jpg](002150-photo-key-web-web-riders.jpg) |
| 00:21:50 | [002150-photo-key-web-web-settings.jpg](002150-photo-key-web-web-settings.jpg) |
| 00:21:50 | [002150-photo-key-web-web-strava-recording-downloaded.jpg](002150-photo-key-web-web-strava-recording-downloaded.jpg) |
| 00:21:50 | [002150-photo-key-web-web-strava-recording-saved-to-folder.jpg](002150-photo-key-web-web-strava-recording-saved-to-folder.jpg) |
| 00:21:50 | [002150-photo-key-web-web-strava-recording.jpg](002150-photo-key-web-web-strava-recording.jpg) |
| 00:21:50 | [002150-photo-key-web-web-strava-row.jpg](002150-photo-key-web-web-strava-row.jpg) |
| 00:21:50 | [002150-photo-key-web-web-strava-steps.jpg](002150-photo-key-web-web-strava-steps.jpg) |
| 00:21:50 | [002150-photo-key-web-web-touch-hints.jpg](002150-photo-key-web-web-touch-hints.jpg) |
| 00:21:50 | [002150-photo-key-web-web-touch-hold.jpg](002150-photo-key-web-web-touch-hold.jpg) |
| 00:21:50 | [002150-photo-key-web-web-unicorn-flight.jpg](002150-photo-key-web-web-unicorn-flight.jpg) |
| 00:21:50 | [002150-photo-key-web-web-unicorn-inspect.jpg](002150-photo-key-web-web-unicorn-inspect.jpg) |
| 00:21:50 | [002150-photo-key-web-web-unicorn-menu.jpg](002150-photo-key-web-web-unicorn-menu.jpg) |
| 00:21:50 | [002150-photo-key-web-web-weather.jpg](002150-photo-key-web-web-weather.jpg) |
| 00:21:50 | [002150-photo-key-web-web-workout-map.jpg](002150-photo-key-web-web-workout-map.jpg) |
| 00:21:50 | [002150-photo-key-web-web.jpg](002150-photo-key-web-web.jpg) |
| 00:23:54 | [002354-remote-server-remote-web-.mic.wav](002354-remote-server-remote-web-.mic.wav) |
| 00:23:54 | [002354-remote-server-remote-web-end.jpg](002354-remote-server-remote-web-end.jpg) |
| 00:23:54 | [002354-remote-server-remote-web-joined.jpg](002354-remote-server-remote-web-joined.jpg) |
| 00:23:54 | [002354-remote-server-remote-web-riding.jpg](002354-remote-server-remote-web-riding.jpg) |
| 00:27:33 | [002733-remote-server-remote-web-end.jpg](002733-remote-server-remote-web-end.jpg) |
| 00:27:33 | [002733-remote-server-remote-web-joined.jpg](002733-remote-server-remote-web-joined.jpg) |
| 00:27:33 | [002733-remote-server-remote-web-riding.jpg](002733-remote-server-remote-web-riding.jpg) |
| 00:27:41 | [002741-remote-server-remote-web-end.jpg](002741-remote-server-remote-web-end.jpg) |
| 00:27:41 | [002741-remote-server-remote-web-joined.jpg](002741-remote-server-remote-web-joined.jpg) |
| 00:27:41 | [002741-remote-server-remote-web-riding.jpg](002741-remote-server-remote-web-riding.jpg) |
| 00:28:54 | [002854-web-web-calendar-select.jpg](002854-web-web-calendar-select.jpg) |
| 00:28:54 | [002854-web-web-calendar.jpg](002854-web-web-calendar.jpg) |
| 00:28:54 | [002854-web-web-console.jpg](002854-web-web-console.jpg) |
| 00:28:54 | [002854-web-web-damage-crash.jpg](002854-web-web-damage-crash.jpg) |
| 00:28:54 | [002854-web-web-damage-fresh.jpg](002854-web-web-damage-fresh.jpg) |
| 00:28:54 | [002854-web-web-devices-collapsed.jpg](002854-web-web-devices-collapsed.jpg) |
| 00:28:54 | [002854-web-web-devices-expanded.jpg](002854-web-web-devices-expanded.jpg) |
| 00:28:54 | [002854-web-web-downloads-OCW-2026-11-30-00-30-21.jpg](002854-web-web-downloads-OCW-2026-11-30-00-30-21.jpg) |
| 00:28:54 | [002854-web-web-downloads-ocw-2026-11-30-00-30-49.webm](002854-web-web-downloads-ocw-2026-11-30-00-30-49.webm) |
| 00:28:54 | [002854-web-web-gamepad.jpg](002854-web-web-gamepad.jpg) |
| 00:28:54 | [002854-web-web-gps.jpg](002854-web-web-gps.jpg) |
| 00:28:54 | [002854-web-web-history-delete.jpg](002854-web-web-history-delete.jpg) |
| 00:28:54 | [002854-web-web-history-ride-file.jpg](002854-web-web-history-ride-file.jpg) |
| 00:28:54 | [002854-web-web-history-ride-map.jpg](002854-web-web-history-ride-map.jpg) |
| 00:28:54 | [002854-web-web-hud.jpg](002854-web-web-hud.jpg) |
| 00:28:54 | [002854-web-web-input-mapping-capture.jpg](002854-web-web-input-mapping-capture.jpg) |
| 00:28:54 | [002854-web-web-input-mapping-junctions.jpg](002854-web-web-input-mapping-junctions.jpg) |
| 00:28:54 | [002854-web-web-input-mapping-swapped.jpg](002854-web-web-input-mapping-swapped.jpg) |
| 00:28:54 | [002854-web-web-input-mapping.jpg](002854-web-web-input-mapping.jpg) |
| 00:28:54 | [002854-web-web-join.jpg](002854-web-web-join.jpg) |
| 00:28:54 | [002854-web-web-menu.jpg](002854-web-web-menu.jpg) |
| 00:28:54 | [002854-web-web-photo-preview.jpg](002854-web-web-photo-preview.jpg) |
| 00:28:54 | [002854-web-web-ride.jpg](002854-web-web-ride.jpg) |
| 00:28:54 | [002854-web-web-riders.jpg](002854-web-web-riders.jpg) |
| 00:28:54 | [002854-web-web-settings.jpg](002854-web-web-settings.jpg) |
| 00:28:54 | [002854-web-web-strava-recording-downloaded.jpg](002854-web-web-strava-recording-downloaded.jpg) |
| 00:28:54 | [002854-web-web-strava-recording-saved-to-folder.jpg](002854-web-web-strava-recording-saved-to-folder.jpg) |
| 00:28:54 | [002854-web-web-strava-recording.jpg](002854-web-web-strava-recording.jpg) |
| 00:28:54 | [002854-web-web-strava-row.jpg](002854-web-web-strava-row.jpg) |
| 00:28:54 | [002854-web-web-strava-steps.jpg](002854-web-web-strava-steps.jpg) |
| 00:28:54 | [002854-web-web-touch-hints.jpg](002854-web-web-touch-hints.jpg) |
| 00:28:54 | [002854-web-web-touch-hold.jpg](002854-web-web-touch-hold.jpg) |
| 00:28:54 | [002854-web-web-unicorn-flight.jpg](002854-web-web-unicorn-flight.jpg) |
| 00:28:54 | [002854-web-web-unicorn-inspect.jpg](002854-web-web-unicorn-inspect.jpg) |
| 00:28:54 | [002854-web-web-unicorn-menu.jpg](002854-web-web-unicorn-menu.jpg) |
| 00:28:54 | [002854-web-web-weather.jpg](002854-web-web-weather.jpg) |
| 00:28:54 | [002854-web-web-workout-map.jpg](002854-web-web-workout-map.jpg) |
| 00:28:54 | [002854-web-web.jpg](002854-web-web.jpg) |
| 01:01:08 | [010108-photo-key-controls-photo-p.jpg](010108-photo-key-controls-photo-p.jpg) |
| 01:50:29 | [015029-26793baf-shot-ocw.jpg](015029-26793baf-shot-ocw.jpg) |
| 01:50:39 | [015039-26793baf-shot-wayland-ocw-wayland.jpg](015039-26793baf-shot-wayland-ocw-wayland.jpg) |
| 02:20:18 | [022018-web-web-calendar-select.jpg](022018-web-web-calendar-select.jpg) |
| 02:20:18 | [022018-web-web-calendar.jpg](022018-web-web-calendar.jpg) |
| 02:20:18 | [022018-web-web-console.jpg](022018-web-web-console.jpg) |
| 02:20:18 | [022018-web-web-damage-crash.jpg](022018-web-web-damage-crash.jpg) |
| 02:20:18 | [022018-web-web-damage-fresh.jpg](022018-web-web-damage-fresh.jpg) |
| 02:20:18 | [022018-web-web-devices-collapsed.jpg](022018-web-web-devices-collapsed.jpg) |
| 02:20:18 | [022018-web-web-devices-expanded.jpg](022018-web-web-devices-expanded.jpg) |
| 02:20:18 | [022018-web-web-gamepad.jpg](022018-web-web-gamepad.jpg) |
| 02:20:18 | [022018-web-web-gps.jpg](022018-web-web-gps.jpg) |
| 02:20:18 | [022018-web-web-history-delete.jpg](022018-web-web-history-delete.jpg) |
| 02:20:18 | [022018-web-web-history-ride-file.jpg](022018-web-web-history-ride-file.jpg) |
| 02:20:18 | [022018-web-web-history-ride-map.jpg](022018-web-web-history-ride-map.jpg) |
| 02:20:18 | [022018-web-web-hud.jpg](022018-web-web-hud.jpg) |
| 02:20:18 | [022018-web-web-input-mapping-capture.jpg](022018-web-web-input-mapping-capture.jpg) |
| 02:20:18 | [022018-web-web-input-mapping-junctions.jpg](022018-web-web-input-mapping-junctions.jpg) |
| 02:20:18 | [022018-web-web-input-mapping-swapped.jpg](022018-web-web-input-mapping-swapped.jpg) |
| 02:20:18 | [022018-web-web-input-mapping.jpg](022018-web-web-input-mapping.jpg) |
| 02:20:18 | [022018-web-web-join.jpg](022018-web-web-join.jpg) |
| 02:20:18 | [022018-web-web-menu.jpg](022018-web-web-menu.jpg) |
| 02:20:18 | [022018-web-web-photo-preview.jpg](022018-web-web-photo-preview.jpg) |
| 02:20:18 | [022018-web-web-ride.jpg](022018-web-web-ride.jpg) |
| 02:20:18 | [022018-web-web-riders.jpg](022018-web-web-riders.jpg) |
| 02:20:18 | [022018-web-web-settings.jpg](022018-web-web-settings.jpg) |
| 02:20:18 | [022018-web-web-strava-recording-downloaded.jpg](022018-web-web-strava-recording-downloaded.jpg) |
| 02:20:18 | [022018-web-web-strava-recording-saved-to-folder.jpg](022018-web-web-strava-recording-saved-to-folder.jpg) |
| 02:20:18 | [022018-web-web-strava-recording.jpg](022018-web-web-strava-recording.jpg) |
| 02:20:18 | [022018-web-web-strava-row.jpg](022018-web-web-strava-row.jpg) |
| 02:20:18 | [022018-web-web-strava-steps.jpg](022018-web-web-strava-steps.jpg) |
| 02:20:18 | [022018-web-web-touch-hints.jpg](022018-web-web-touch-hints.jpg) |
| 02:20:18 | [022018-web-web-touch-hold.jpg](022018-web-web-touch-hold.jpg) |
| 02:20:18 | [022018-web-web-unicorn-flight.jpg](022018-web-web-unicorn-flight.jpg) |
| 02:20:18 | [022018-web-web-unicorn-inspect.jpg](022018-web-web-unicorn-inspect.jpg) |
| 02:20:18 | [022018-web-web-unicorn-menu.jpg](022018-web-web-unicorn-menu.jpg) |
| 02:20:18 | [022018-web-web-weather.jpg](022018-web-web-weather.jpg) |
| 02:20:18 | [022018-web-web-workout-map.jpg](022018-web-web-workout-map.jpg) |
| 02:20:18 | [022018-web-web.jpg](022018-web-web.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-discover-phone.jpg](023222-web-web-ble-hr-hr-discover-phone.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-discover.jpg](023222-web-web-ble-hr-hr-discover.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-nobt-phone.jpg](023222-web-web-ble-hr-hr-nobt-phone.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-nobt.jpg](023222-web-web-ble-hr-hr-nobt.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-paired-phone.jpg](023222-web-web-ble-hr-hr-paired-phone.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-paired.jpg](023222-web-web-ble-hr-hr-paired.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-settings.jpg](023222-web-web-ble-hr-hr-settings.jpg) |
| 02:32:22 | [023222-web-web-ble-hr-hr-unpaired.jpg](023222-web-web-ble-hr-hr-unpaired.jpg) |
| 02:35:13 | [023513-900e0cff-shot-ocw.jpg](023513-900e0cff-shot-ocw.jpg) |
| 02:44:17 | [024417-web-web-calendar-select.jpg](024417-web-web-calendar-select.jpg) |
| 02:44:17 | [024417-web-web-calendar.jpg](024417-web-web-calendar.jpg) |
| 02:44:17 | [024417-web-web-console.jpg](024417-web-web-console.jpg) |
| 02:44:17 | [024417-web-web-damage-crash.jpg](024417-web-web-damage-crash.jpg) |
| 02:44:17 | [024417-web-web-damage-fresh.jpg](024417-web-web-damage-fresh.jpg) |
| 02:44:17 | [024417-web-web-devices-collapsed.jpg](024417-web-web-devices-collapsed.jpg) |
| 02:44:17 | [024417-web-web-devices-expanded.jpg](024417-web-web-devices-expanded.jpg) |
| 02:44:17 | [024417-web-web-gamepad.jpg](024417-web-web-gamepad.jpg) |
| 02:44:17 | [024417-web-web-gps.jpg](024417-web-web-gps.jpg) |
| 02:44:17 | [024417-web-web-history-delete.jpg](024417-web-web-history-delete.jpg) |
| 02:44:17 | [024417-web-web-history-ride-file.jpg](024417-web-web-history-ride-file.jpg) |
| 02:44:17 | [024417-web-web-history-ride-map.jpg](024417-web-web-history-ride-map.jpg) |
| 02:44:17 | [024417-web-web-hud.jpg](024417-web-web-hud.jpg) |
| 02:44:17 | [024417-web-web-input-mapping-capture.jpg](024417-web-web-input-mapping-capture.jpg) |
| 02:44:17 | [024417-web-web-input-mapping-junctions.jpg](024417-web-web-input-mapping-junctions.jpg) |
| 02:44:17 | [024417-web-web-input-mapping-swapped.jpg](024417-web-web-input-mapping-swapped.jpg) |
| 02:44:17 | [024417-web-web-input-mapping.jpg](024417-web-web-input-mapping.jpg) |
| 02:44:17 | [024417-web-web-join.jpg](024417-web-web-join.jpg) |
| 02:44:17 | [024417-web-web-menu.jpg](024417-web-web-menu.jpg) |
| 02:44:17 | [024417-web-web-photo-key-preview.jpg](024417-web-web-photo-key-preview.jpg) |
| 02:44:17 | [024417-web-web-photo-preview.jpg](024417-web-web-photo-preview.jpg) |
| 02:44:17 | [024417-web-web-ride.jpg](024417-web-web-ride.jpg) |
| 02:44:17 | [024417-web-web-riders.jpg](024417-web-web-riders.jpg) |
| 02:44:17 | [024417-web-web-settings.jpg](024417-web-web-settings.jpg) |
| 02:44:17 | [024417-web-web-strava-recording-downloaded.jpg](024417-web-web-strava-recording-downloaded.jpg) |
| 02:44:17 | [024417-web-web-strava-recording-saved-to-folder.jpg](024417-web-web-strava-recording-saved-to-folder.jpg) |
| 02:44:17 | [024417-web-web-strava-recording.jpg](024417-web-web-strava-recording.jpg) |
| 02:44:17 | [024417-web-web-strava-row.jpg](024417-web-web-strava-row.jpg) |
| 02:44:17 | [024417-web-web-strava-steps.jpg](024417-web-web-strava-steps.jpg) |
| 02:44:17 | [024417-web-web-touch-hints.jpg](024417-web-web-touch-hints.jpg) |
| 02:44:17 | [024417-web-web-touch-hold.jpg](024417-web-web-touch-hold.jpg) |
| 02:44:17 | [024417-web-web-unicorn-flight.jpg](024417-web-web-unicorn-flight.jpg) |
| 02:44:17 | [024417-web-web-unicorn-inspect.jpg](024417-web-web-unicorn-inspect.jpg) |
| 02:44:17 | [024417-web-web-unicorn-menu.jpg](024417-web-web-unicorn-menu.jpg) |
| 02:44:17 | [024417-web-web-weather.jpg](024417-web-web-weather.jpg) |
| 02:44:17 | [024417-web-web-workout-map.jpg](024417-web-web-workout-map.jpg) |
| 02:44:17 | [024417-web-web.jpg](024417-web-web.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-discover-phone.jpg](025306-web-web-ble-hr-hr-discover-phone.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-discover.jpg](025306-web-web-ble-hr-hr-discover.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-nobt-phone.jpg](025306-web-web-ble-hr-hr-nobt-phone.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-nobt.jpg](025306-web-web-ble-hr-hr-nobt.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-paired-phone.jpg](025306-web-web-ble-hr-hr-paired-phone.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-paired.jpg](025306-web-web-ble-hr-hr-paired.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-settings.jpg](025306-web-web-ble-hr-hr-settings.jpg) |
| 02:53:06 | [025306-web-web-ble-hr-hr-unpaired.jpg](025306-web-web-ble-hr-hr-unpaired.jpg) |
| 02:55:20 | [025520-0dae2852-shot-ocw.jpg](025520-0dae2852-shot-ocw.jpg) |
| 02:55:31 | [025531-0dae2852-shot-wayland-ocw-wayland.jpg](025531-0dae2852-shot-wayland-ocw-wayland.jpg) |
| 03:02:19 | [030219-web-web-calendar-select.jpg](030219-web-web-calendar-select.jpg) |
| 03:02:19 | [030219-web-web-calendar.jpg](030219-web-web-calendar.jpg) |
| 03:02:19 | [030219-web-web-console.jpg](030219-web-web-console.jpg) |
| 03:02:19 | [030219-web-web-damage-crash.jpg](030219-web-web-damage-crash.jpg) |
| 03:02:19 | [030219-web-web-damage-fresh.jpg](030219-web-web-damage-fresh.jpg) |
| 03:02:19 | [030219-web-web-devices-collapsed.jpg](030219-web-web-devices-collapsed.jpg) |
| 03:02:19 | [030219-web-web-devices-expanded.jpg](030219-web-web-devices-expanded.jpg) |
| 03:02:19 | [030219-web-web-gamepad.jpg](030219-web-web-gamepad.jpg) |
| 03:02:19 | [030219-web-web-gps.jpg](030219-web-web-gps.jpg) |
| 03:02:19 | [030219-web-web-history-delete.jpg](030219-web-web-history-delete.jpg) |
| 03:02:19 | [030219-web-web-history-ride-file.jpg](030219-web-web-history-ride-file.jpg) |
| 03:02:19 | [030219-web-web-history-ride-map.jpg](030219-web-web-history-ride-map.jpg) |
| 03:02:19 | [030219-web-web-hud.jpg](030219-web-web-hud.jpg) |
| 03:02:19 | [030219-web-web-input-mapping-capture.jpg](030219-web-web-input-mapping-capture.jpg) |
| 03:02:19 | [030219-web-web-input-mapping-junctions.jpg](030219-web-web-input-mapping-junctions.jpg) |
| 03:02:19 | [030219-web-web-input-mapping-swapped.jpg](030219-web-web-input-mapping-swapped.jpg) |
| 03:02:19 | [030219-web-web-input-mapping.jpg](030219-web-web-input-mapping.jpg) |
| 03:02:19 | [030219-web-web-join.jpg](030219-web-web-join.jpg) |
| 03:02:19 | [030219-web-web-menu.jpg](030219-web-web-menu.jpg) |
| 03:02:19 | [030219-web-web-photo-key-preview.jpg](030219-web-web-photo-key-preview.jpg) |
| 03:02:19 | [030219-web-web-photo-preview.jpg](030219-web-web-photo-preview.jpg) |
| 03:02:19 | [030219-web-web-ride.jpg](030219-web-web-ride.jpg) |
| 03:02:19 | [030219-web-web-riders.jpg](030219-web-web-riders.jpg) |
| 03:02:19 | [030219-web-web-settings.jpg](030219-web-web-settings.jpg) |
| 03:02:19 | [030219-web-web-strava-recording-downloaded.jpg](030219-web-web-strava-recording-downloaded.jpg) |
| 03:02:19 | [030219-web-web-strava-recording-saved-to-folder.jpg](030219-web-web-strava-recording-saved-to-folder.jpg) |
| 03:02:19 | [030219-web-web-strava-recording.jpg](030219-web-web-strava-recording.jpg) |
| 03:02:19 | [030219-web-web-strava-row.jpg](030219-web-web-strava-row.jpg) |
| 03:02:19 | [030219-web-web-strava-steps.jpg](030219-web-web-strava-steps.jpg) |
| 03:02:19 | [030219-web-web-touch-hints.jpg](030219-web-web-touch-hints.jpg) |
| 03:02:19 | [030219-web-web-touch-hold.jpg](030219-web-web-touch-hold.jpg) |
| 03:02:19 | [030219-web-web-unicorn-flight.jpg](030219-web-web-unicorn-flight.jpg) |
| 03:02:19 | [030219-web-web-unicorn-inspect.jpg](030219-web-web-unicorn-inspect.jpg) |
| 03:02:19 | [030219-web-web-unicorn-menu.jpg](030219-web-web-unicorn-menu.jpg) |
| 03:02:19 | [030219-web-web-weather.jpg](030219-web-web-weather.jpg) |
| 03:02:19 | [030219-web-web-workout-map.jpg](030219-web-web-workout-map.jpg) |
| 03:02:19 | [030219-web-web.jpg](030219-web-web.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-discover-phone.jpg](031326-web-web-ble-hr-hr-discover-phone.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-discover.jpg](031326-web-web-ble-hr-hr-discover.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-nobt-phone.jpg](031326-web-web-ble-hr-hr-nobt-phone.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-nobt.jpg](031326-web-web-ble-hr-hr-nobt.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-paired-phone.jpg](031326-web-web-ble-hr-hr-paired-phone.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-paired.jpg](031326-web-web-ble-hr-hr-paired.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-settings.jpg](031326-web-web-ble-hr-hr-settings.jpg) |
| 03:13:26 | [031326-web-web-ble-hr-hr-unpaired.jpg](031326-web-web-ble-hr-hr-unpaired.jpg) |
| 03:18:59 | [031859-a30588ff-multiplayer-camera-camera.mp4](031859-a30588ff-multiplayer-camera-camera.mp4) |
| 03:18:59 | [031859-a30588ff-multiplayer-camera-final.jpg](031859-a30588ff-multiplayer-camera-final.jpg) |
| 03:18:59 | [031859-a30588ff-multiplayer-camera-still-30.jpg](031859-a30588ff-multiplayer-camera-still-30.jpg) |
| 03:18:59 | [031859-a30588ff-multiplayer-camera-still-50.jpg](031859-a30588ff-multiplayer-camera-still-50.jpg) |
| 03:18:59 | [031859-a30588ff-multiplayer-camera-still-65.jpg](031859-a30588ff-multiplayer-camera-still-65.jpg) |
| 03:32:36 | [033236-web-web-calendar-select.jpg](033236-web-web-calendar-select.jpg) |
| 03:32:36 | [033236-web-web-calendar.jpg](033236-web-web-calendar.jpg) |
| 03:32:36 | [033236-web-web-console.jpg](033236-web-web-console.jpg) |
| 03:32:36 | [033236-web-web-damage-crash.jpg](033236-web-web-damage-crash.jpg) |
| 03:32:36 | [033236-web-web-damage-fresh.jpg](033236-web-web-damage-fresh.jpg) |
| 03:32:36 | [033236-web-web-devices-collapsed.jpg](033236-web-web-devices-collapsed.jpg) |
| 03:32:36 | [033236-web-web-devices-expanded.jpg](033236-web-web-devices-expanded.jpg) |
| 03:32:36 | [033236-web-web-downloads-OCW-2026-11-30-03-34-03.jpg](033236-web-web-downloads-OCW-2026-11-30-03-34-03.jpg) |
| 03:32:36 | [033236-web-web-downloads-OCW-2026-11-30-03-34-07.jpg](033236-web-web-downloads-OCW-2026-11-30-03-34-07.jpg) |
| 03:32:36 | [033236-web-web-downloads-ocw-2026-11-30-03-34-34.webm](033236-web-web-downloads-ocw-2026-11-30-03-34-34.webm) |
| 03:32:36 | [033236-web-web-gamepad.jpg](033236-web-web-gamepad.jpg) |
| 03:32:36 | [033236-web-web-gps.jpg](033236-web-web-gps.jpg) |
| 03:32:36 | [033236-web-web-history-delete.jpg](033236-web-web-history-delete.jpg) |
| 03:32:36 | [033236-web-web-history-ride-file.jpg](033236-web-web-history-ride-file.jpg) |
| 03:32:36 | [033236-web-web-history-ride-map.jpg](033236-web-web-history-ride-map.jpg) |
| 03:32:36 | [033236-web-web-hud.jpg](033236-web-web-hud.jpg) |
| 03:32:36 | [033236-web-web-input-mapping-capture.jpg](033236-web-web-input-mapping-capture.jpg) |
| 03:32:36 | [033236-web-web-input-mapping-junctions.jpg](033236-web-web-input-mapping-junctions.jpg) |
| 03:32:36 | [033236-web-web-input-mapping-swapped.jpg](033236-web-web-input-mapping-swapped.jpg) |
| 03:32:36 | [033236-web-web-input-mapping.jpg](033236-web-web-input-mapping.jpg) |
| 03:32:36 | [033236-web-web-join.jpg](033236-web-web-join.jpg) |
| 03:32:36 | [033236-web-web-menu.jpg](033236-web-web-menu.jpg) |
| 03:32:36 | [033236-web-web-photo-key-preview.jpg](033236-web-web-photo-key-preview.jpg) |
| 03:32:36 | [033236-web-web-photo-preview.jpg](033236-web-web-photo-preview.jpg) |
| 03:32:36 | [033236-web-web-ride.jpg](033236-web-web-ride.jpg) |
| 03:32:36 | [033236-web-web-riders.jpg](033236-web-web-riders.jpg) |
| 03:32:36 | [033236-web-web-settings.jpg](033236-web-web-settings.jpg) |
| 03:32:36 | [033236-web-web-strava-recording-downloaded.jpg](033236-web-web-strava-recording-downloaded.jpg) |
| 03:32:36 | [033236-web-web-strava-recording-saved-to-folder.jpg](033236-web-web-strava-recording-saved-to-folder.jpg) |
| 03:32:36 | [033236-web-web-strava-recording.jpg](033236-web-web-strava-recording.jpg) |
| 03:32:36 | [033236-web-web-strava-row.jpg](033236-web-web-strava-row.jpg) |
| 03:32:36 | [033236-web-web-strava-steps.jpg](033236-web-web-strava-steps.jpg) |
| 03:32:36 | [033236-web-web-touch-hints.jpg](033236-web-web-touch-hints.jpg) |
| 03:32:36 | [033236-web-web-touch-hold.jpg](033236-web-web-touch-hold.jpg) |
| 03:32:36 | [033236-web-web-unicorn-flight.jpg](033236-web-web-unicorn-flight.jpg) |
| 03:32:36 | [033236-web-web-unicorn-inspect.jpg](033236-web-web-unicorn-inspect.jpg) |
| 03:32:36 | [033236-web-web-unicorn-menu.jpg](033236-web-web-unicorn-menu.jpg) |
| 03:32:36 | [033236-web-web-weather.jpg](033236-web-web-weather.jpg) |
| 03:32:36 | [033236-web-web-workout-map.jpg](033236-web-web-workout-map.jpg) |
| 03:32:36 | [033236-web-web.jpg](033236-web-web.jpg) |
| 04:12:11 | [041211-3655eb01-shot-ocw.jpg](041211-3655eb01-shot-ocw.jpg) |
| 04:12:20 | [041220-3655eb01-shot-wayland-ocw-wayland.jpg](041220-3655eb01-shot-wayland-ocw-wayland.jpg) |
| 04:58:37 | [045837-2026-11-30-release-028-remote-web-ada-remote-web-end.jpg](045837-2026-11-30-release-028-remote-web-ada-remote-web-end.jpg) |
| 04:58:37 | [045837-2026-11-30-release-028-remote-web-ada-remote-web-joined.jpg](045837-2026-11-30-release-028-remote-web-ada-remote-web-joined.jpg) |
| 04:58:37 | [045837-2026-11-30-release-028-remote-web-ada-remote-web-riding.jpg](045837-2026-11-30-release-028-remote-web-ada-remote-web-riding.jpg) |
| 04:58:45 | [045845-2026-11-30-release-028-remote-web-bea-remote-web-end.jpg](045845-2026-11-30-release-028-remote-web-bea-remote-web-end.jpg) |
| 04:58:45 | [045845-2026-11-30-release-028-remote-web-bea-remote-web-joined.jpg](045845-2026-11-30-release-028-remote-web-bea-remote-web-joined.jpg) |
| 04:58:45 | [045845-2026-11-30-release-028-remote-web-bea-remote-web-riding.jpg](045845-2026-11-30-release-028-remote-web-bea-remote-web-riding.jpg) |
| 05:10:31 | [051031-2026-11-30-release-028-web-webgpu-web-world-cached-loading.jpg](051031-2026-11-30-release-028-web-webgpu-web-world-cached-loading.jpg) |
| 05:10:31 | [051031-2026-11-30-release-028-web-webgpu-web-world-cached.jpg](051031-2026-11-30-release-028-web-webgpu-web-world-cached.jpg) |
| 05:10:31 | [051031-2026-11-30-release-028-web-webgpu-web-world-first-loading.jpg](051031-2026-11-30-release-028-web-webgpu-web-world-first-loading.jpg) |
| 05:10:31 | [051031-2026-11-30-release-028-web-webgpu-web-world-teleport.jpg](051031-2026-11-30-release-028-web-webgpu-web-world-teleport.jpg) |
| 05:10:31 | [051031-2026-11-30-release-028-web-webgpu-web-world.jpg](051031-2026-11-30-release-028-web-webgpu-web-world.jpg) |
| 05:11:53 | [051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-cached-loading.jpg](051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-cached-loading.jpg) |
| 05:11:53 | [051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-cached.jpg](051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-cached.jpg) |
| 05:11:53 | [051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-first-loading.jpg](051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-first-loading.jpg) |
| 05:11:53 | [051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-teleport.jpg](051153-2026-11-30-release-028-web-webgl2-web-world-webgl2-teleport.jpg) |
| 05:11:53 | [051153-2026-11-30-release-028-web-webgl2-web-world-webgl2.jpg](051153-2026-11-30-release-028-web-webgl2-web-world-webgl2.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-calendar-select.jpg](061036-2026-11-30-merge-kit-web-web-calendar-select.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-calendar.jpg](061036-2026-11-30-merge-kit-web-web-calendar.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-console.jpg](061036-2026-11-30-merge-kit-web-web-console.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-damage-crash.jpg](061036-2026-11-30-merge-kit-web-web-damage-crash.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-damage-fresh.jpg](061036-2026-11-30-merge-kit-web-web-damage-fresh.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-devices-collapsed.jpg](061036-2026-11-30-merge-kit-web-web-devices-collapsed.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-devices-expanded.jpg](061036-2026-11-30-merge-kit-web-web-devices-expanded.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-gamepad.jpg](061036-2026-11-30-merge-kit-web-web-gamepad.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-gps.jpg](061036-2026-11-30-merge-kit-web-web-gps.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-history-delete.jpg](061036-2026-11-30-merge-kit-web-web-history-delete.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-history-ride-file.jpg](061036-2026-11-30-merge-kit-web-web-history-ride-file.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-history-ride-map.jpg](061036-2026-11-30-merge-kit-web-web-history-ride-map.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-hud.jpg](061036-2026-11-30-merge-kit-web-web-hud.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-input-mapping-capture.jpg](061036-2026-11-30-merge-kit-web-web-input-mapping-capture.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-input-mapping-junctions.jpg](061036-2026-11-30-merge-kit-web-web-input-mapping-junctions.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-input-mapping-swapped.jpg](061036-2026-11-30-merge-kit-web-web-input-mapping-swapped.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-input-mapping.jpg](061036-2026-11-30-merge-kit-web-web-input-mapping.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-join.jpg](061036-2026-11-30-merge-kit-web-web-join.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-menu.jpg](061036-2026-11-30-merge-kit-web-web-menu.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-photo-key-preview.jpg](061036-2026-11-30-merge-kit-web-web-photo-key-preview.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-photo-preview.jpg](061036-2026-11-30-merge-kit-web-web-photo-preview.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-ride.jpg](061036-2026-11-30-merge-kit-web-web-ride.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-riders.jpg](061036-2026-11-30-merge-kit-web-web-riders.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-settings.jpg](061036-2026-11-30-merge-kit-web-web-settings.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-strava-recording-downloaded.jpg](061036-2026-11-30-merge-kit-web-web-strava-recording-downloaded.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-strava-recording-saved-to-folder.jpg](061036-2026-11-30-merge-kit-web-web-strava-recording-saved-to-folder.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-strava-recording.jpg](061036-2026-11-30-merge-kit-web-web-strava-recording.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-strava-row.jpg](061036-2026-11-30-merge-kit-web-web-strava-row.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-strava-steps.jpg](061036-2026-11-30-merge-kit-web-web-strava-steps.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-touch-hints.jpg](061036-2026-11-30-merge-kit-web-web-touch-hints.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-touch-hold.jpg](061036-2026-11-30-merge-kit-web-web-touch-hold.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-unicorn-flight.jpg](061036-2026-11-30-merge-kit-web-web-unicorn-flight.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-unicorn-inspect.jpg](061036-2026-11-30-merge-kit-web-web-unicorn-inspect.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-unicorn-menu.jpg](061036-2026-11-30-merge-kit-web-web-unicorn-menu.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-weather.jpg](061036-2026-11-30-merge-kit-web-web-weather.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web-workout-map.jpg](061036-2026-11-30-merge-kit-web-web-workout-map.jpg) |
| 06:10:36 | [061036-2026-11-30-merge-kit-web-web.jpg](061036-2026-11-30-merge-kit-web-web.jpg) |
| 07:54:44 | [075444-7c921313-dirty-shot-wayland-touch-hand-right.jpg](075444-7c921313-dirty-shot-wayland-touch-hand-right.jpg) |
| 07:54:57 | [075457-7c921313-dirty-shot-wayland-touch-hand-left.jpg](075457-7c921313-dirty-shot-wayland-touch-hand-left.jpg) |
| 07:55:11 | [075511-7c921313-dirty-shot-wayland-touch-hand-left-hidden.jpg](075511-7c921313-dirty-shot-wayland-touch-hand-left-hidden.jpg) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](075820-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-controls-hidden-note.png](075820-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-controls-hidden.png](075820-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-controls-shown.png](075820-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-end.png](075820-web-touch-web-touch-chromium-phone-end.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-faster.png](075820-web-touch-web-touch-chromium-phone-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](075820-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](075820-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-end.png](075820-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-faster.png](075820-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-left-handed.png](075820-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](075820-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](075820-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-menu.png](075820-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-landscape-slower.png](075820-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-left-handed.png](075820-web-touch-web-touch-chromium-phone-left-handed.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-menu-settings.png](075820-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-menu-text-field.png](075820-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-menu-touch-controls.png](075820-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-menu.png](075820-web-touch-web-touch-chromium-phone-menu.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-session.webm](075820-web-touch-web-touch-chromium-phone-session.webm) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-slower.png](075820-web-touch-web-touch-chromium-phone-slower.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-phone-stopped.png](075820-web-touch-web-touch-chromium-phone-stopped.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](075820-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](075820-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-controls-hidden.png](075820-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-controls-shown.png](075820-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-end.png](075820-web-touch-web-touch-chromium-tablet-end.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-faster.png](075820-web-touch-web-touch-chromium-tablet-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](075820-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](075820-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-end.png](075820-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-faster.png](075820-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](075820-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](075820-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](075820-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-menu.png](075820-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-landscape-slower.png](075820-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-left-handed.png](075820-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-menu-settings.png](075820-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](075820-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-menu.png](075820-web-touch-web-touch-chromium-tablet-menu.png) |
| 07:58:20 | [075820-web-touch-web-touch-chromium-tablet-slower.png](075820-web-touch-web-touch-chromium-tablet-slower.png) |
| 07:58:29 | [075829-7c921313-dirty-shot-wayland-touch-hand-right.jpg](075829-7c921313-dirty-shot-wayland-touch-hand-right.jpg) |
| 07:58:42 | [075842-7c921313-dirty-shot-wayland-touch-hand-left.jpg](075842-7c921313-dirty-shot-wayland-touch-hand-left.jpg) |
| 07:58:55 | [075855-7c921313-dirty-shot-wayland-touch-hand-left-hidden.jpg](075855-7c921313-dirty-shot-wayland-touch-hand-left-hidden.jpg) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](081427-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-controls-hidden-note.png](081427-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-controls-hidden.png](081427-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-controls-shown.png](081427-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-end.png](081427-web-touch-web-touch-webkit-phone-end.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-faster.png](081427-web-touch-web-touch-webkit-phone-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](081427-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](081427-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-end.png](081427-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-faster.png](081427-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-left-handed.png](081427-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](081427-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](081427-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-menu.png](081427-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-landscape-slower.png](081427-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-left-handed.png](081427-web-touch-web-touch-webkit-phone-left-handed.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-menu-settings.png](081427-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-menu-text-field.png](081427-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-menu-touch-controls.png](081427-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-menu.png](081427-web-touch-web-touch-webkit-phone-menu.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-session.webm](081427-web-touch-web-touch-webkit-phone-session.webm) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-slower.png](081427-web-touch-web-touch-webkit-phone-slower.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-phone-stopped.png](081427-web-touch-web-touch-webkit-phone-stopped.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](081427-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](081427-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-controls-hidden.png](081427-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-controls-shown.png](081427-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-end.png](081427-web-touch-web-touch-webkit-tablet-end.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-faster.png](081427-web-touch-web-touch-webkit-tablet-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](081427-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](081427-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-end.png](081427-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-faster.png](081427-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](081427-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](081427-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](081427-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-menu.png](081427-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-landscape-slower.png](081427-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-left-handed.png](081427-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-menu-settings.png](081427-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](081427-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-menu.png](081427-web-touch-web-touch-webkit-tablet-menu.png) |
| 08:14:27 | [081427-web-touch-web-touch-webkit-tablet-slower.png](081427-web-touch-web-touch-webkit-tablet-slower.png) |
| 08:22:11 | [082211-ba138582-dirty-shot-wayland-touch-hand-right.jpg](082211-ba138582-dirty-shot-wayland-touch-hand-right.jpg) |
| 08:22:24 | [082224-ba138582-dirty-shot-wayland-touch-hand-left.jpg](082224-ba138582-dirty-shot-wayland-touch-hand-left.jpg) |
| 08:22:37 | [082237-ba138582-dirty-shot-wayland-touch-hand-left-hidden.jpg](082237-ba138582-dirty-shot-wayland-touch-hand-left-hidden.jpg) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](082947-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-controls-hidden-note.png](082947-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-controls-hidden.png](082947-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-controls-shown.png](082947-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-end.png](082947-web-touch-web-touch-webkit-phone-end.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-faster.png](082947-web-touch-web-touch-webkit-phone-faster.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](082947-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](082947-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-end.png](082947-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-faster.png](082947-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-left-handed.png](082947-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](082947-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](082947-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-menu.png](082947-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-landscape-slower.png](082947-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-left-handed.png](082947-web-touch-web-touch-webkit-phone-left-handed.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-menu-settings.png](082947-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-menu-text-field.png](082947-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-menu-touch-controls.png](082947-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-menu.png](082947-web-touch-web-touch-webkit-phone-menu.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-session.webm](082947-web-touch-web-touch-webkit-phone-session.webm) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-slower.png](082947-web-touch-web-touch-webkit-phone-slower.png) |
| 08:29:47 | [082947-web-touch-web-touch-webkit-phone-stopped.png](082947-web-touch-web-touch-webkit-phone-stopped.png) |
| 09:11:43 | [091143-2026-11-30-merge-hand-smoke-d7a47298-shot-ocw.jpg](091143-2026-11-30-merge-hand-smoke-d7a47298-shot-ocw.jpg) |
| 09:11:52 | [091152-2026-11-30-merge-hand-smoke-d7a47298-shot-wayland-ocw-wayland.jpg](091152-2026-11-30-merge-hand-smoke-d7a47298-shot-wayland-ocw-wayland.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-calendar-select.jpg](092400-2026-11-30-merge-hand-web-web-calendar-select.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-calendar.jpg](092400-2026-11-30-merge-hand-web-web-calendar.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-console.jpg](092400-2026-11-30-merge-hand-web-web-console.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-damage-crash.jpg](092400-2026-11-30-merge-hand-web-web-damage-crash.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-damage-fresh.jpg](092400-2026-11-30-merge-hand-web-web-damage-fresh.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-devices-collapsed.jpg](092400-2026-11-30-merge-hand-web-web-devices-collapsed.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-devices-expanded.jpg](092400-2026-11-30-merge-hand-web-web-devices-expanded.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-downloads-OCW-2026-11-30-09-25-28.jpg](092400-2026-11-30-merge-hand-web-web-downloads-OCW-2026-11-30-09-25-28.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-downloads-OCW-2026-11-30-09-25-32.jpg](092400-2026-11-30-merge-hand-web-web-downloads-OCW-2026-11-30-09-25-32.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-downloads-ocw-2026-11-30-09-25-59.webm](092400-2026-11-30-merge-hand-web-web-downloads-ocw-2026-11-30-09-25-59.webm) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-gamepad.jpg](092400-2026-11-30-merge-hand-web-web-gamepad.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-gps.jpg](092400-2026-11-30-merge-hand-web-web-gps.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-history-delete.jpg](092400-2026-11-30-merge-hand-web-web-history-delete.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-history-ride-file.jpg](092400-2026-11-30-merge-hand-web-web-history-ride-file.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-history-ride-map.jpg](092400-2026-11-30-merge-hand-web-web-history-ride-map.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-hud.jpg](092400-2026-11-30-merge-hand-web-web-hud.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-input-mapping-capture.jpg](092400-2026-11-30-merge-hand-web-web-input-mapping-capture.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-input-mapping-junctions.jpg](092400-2026-11-30-merge-hand-web-web-input-mapping-junctions.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-input-mapping-swapped.jpg](092400-2026-11-30-merge-hand-web-web-input-mapping-swapped.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-input-mapping.jpg](092400-2026-11-30-merge-hand-web-web-input-mapping.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-join.jpg](092400-2026-11-30-merge-hand-web-web-join.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-menu.jpg](092400-2026-11-30-merge-hand-web-web-menu.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-photo-key-preview.jpg](092400-2026-11-30-merge-hand-web-web-photo-key-preview.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-photo-preview.jpg](092400-2026-11-30-merge-hand-web-web-photo-preview.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-ride.jpg](092400-2026-11-30-merge-hand-web-web-ride.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-riders.jpg](092400-2026-11-30-merge-hand-web-web-riders.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-settings.jpg](092400-2026-11-30-merge-hand-web-web-settings.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-strava-recording-downloaded.jpg](092400-2026-11-30-merge-hand-web-web-strava-recording-downloaded.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-strava-recording-saved-to-folder.jpg](092400-2026-11-30-merge-hand-web-web-strava-recording-saved-to-folder.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-strava-recording.jpg](092400-2026-11-30-merge-hand-web-web-strava-recording.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-strava-row.jpg](092400-2026-11-30-merge-hand-web-web-strava-row.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-strava-steps.jpg](092400-2026-11-30-merge-hand-web-web-strava-steps.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-touch-hints.jpg](092400-2026-11-30-merge-hand-web-web-touch-hints.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-touch-hold.jpg](092400-2026-11-30-merge-hand-web-web-touch-hold.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-unicorn-flight.jpg](092400-2026-11-30-merge-hand-web-web-unicorn-flight.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-unicorn-inspect.jpg](092400-2026-11-30-merge-hand-web-web-unicorn-inspect.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-unicorn-menu.jpg](092400-2026-11-30-merge-hand-web-web-unicorn-menu.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-weather.jpg](092400-2026-11-30-merge-hand-web-web-weather.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web-workout-map.jpg](092400-2026-11-30-merge-hand-web-web-workout-map.jpg) |
| 09:24:00 | [092400-2026-11-30-merge-hand-web-web.jpg](092400-2026-11-30-merge-hand-web-web.jpg) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-text-field.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-session.webm](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-session.webm) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-stopped.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-phone-stopped.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-chromium-tablet-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-text-field.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-session.webm](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-session.webm) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-stopped.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-phone-stopped.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-end.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-faster.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-left-handed.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu-settings.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-menu.png) |
| 09:31:51 | [093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-slower.png](093151-2026-11-30-merge-hand-web-touch-web-touch-webkit-tablet-slower.png) |
| 10:21:14 | [102114-1943aae0-shot-wayland-menu-touch-haptics.jpg](102114-1943aae0-shot-wayland-menu-touch-haptics.jpg) |
| 10:21:29 | [102129-1943aae0-shot-wayland-menu-unicorn-mode.jpg](102129-1943aae0-shot-wayland-menu-unicorn-mode.jpg) |
| 10:22:18 | [102218-1943aae0-dirty-shot-wayland-menu-touch-haptics.jpg](102218-1943aae0-dirty-shot-wayland-menu-touch-haptics.jpg) |
| 10:22:32 | [102232-1943aae0-dirty-shot-wayland-menu-unicorn-mode.jpg](102232-1943aae0-dirty-shot-wayland-menu-unicorn-mode.jpg) |
| 10:23:23 | [102323-1fd1d428-dirty-shot-wayland-menu-touch-haptics.jpg](102323-1fd1d428-dirty-shot-wayland-menu-touch-haptics.jpg) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-end.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-end.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-text-field.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-session.webm](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-session.webm) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-stopped.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-phone-stopped.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-end.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-end.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-chromium-tablet-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-end.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-end.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-text-field.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-session.webm](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-session.webm) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-stopped.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-phone-stopped.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-end.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-end.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-faster.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-left-handed.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu-settings.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-menu.png) |
| 10:24:03 | [102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-slower.png](102403-2026-11-30-haptics-web-touch-web-touch-webkit-tablet-slower.png) |
| 11:05:45 | [110545-merge-haptics-marge-2026-11-30-1b751a13-shot-ocw.jpg](110545-merge-haptics-marge-2026-11-30-1b751a13-shot-ocw.jpg) |
| 11:05:55 | [110555-merge-haptics-marge-2026-11-30-1b751a13-shot-wayland-ocw-wayland.jpg](110555-merge-haptics-marge-2026-11-30-1b751a13-shot-wayland-ocw-wayland.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-calendar-select.jpg](112426-merge-haptics-marge-web-web-calendar-select.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-calendar.jpg](112426-merge-haptics-marge-web-web-calendar.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-console.jpg](112426-merge-haptics-marge-web-web-console.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-damage-crash.jpg](112426-merge-haptics-marge-web-web-damage-crash.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-damage-fresh.jpg](112426-merge-haptics-marge-web-web-damage-fresh.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-devices-collapsed.jpg](112426-merge-haptics-marge-web-web-devices-collapsed.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-devices-expanded.jpg](112426-merge-haptics-marge-web-web-devices-expanded.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-downloads-OCW-2026-11-30-11-26-07.jpg](112426-merge-haptics-marge-web-web-downloads-OCW-2026-11-30-11-26-07.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-downloads-OCW-2026-11-30-11-26-11.jpg](112426-merge-haptics-marge-web-web-downloads-OCW-2026-11-30-11-26-11.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-downloads-ocw-2026-11-30-11-26-39.webm](112426-merge-haptics-marge-web-web-downloads-ocw-2026-11-30-11-26-39.webm) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-gamepad.jpg](112426-merge-haptics-marge-web-web-gamepad.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-gps.jpg](112426-merge-haptics-marge-web-web-gps.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-history-delete.jpg](112426-merge-haptics-marge-web-web-history-delete.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-history-ride-file.jpg](112426-merge-haptics-marge-web-web-history-ride-file.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-history-ride-map.jpg](112426-merge-haptics-marge-web-web-history-ride-map.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-hud.jpg](112426-merge-haptics-marge-web-web-hud.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-input-mapping-capture.jpg](112426-merge-haptics-marge-web-web-input-mapping-capture.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-input-mapping-junctions.jpg](112426-merge-haptics-marge-web-web-input-mapping-junctions.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-input-mapping-swapped.jpg](112426-merge-haptics-marge-web-web-input-mapping-swapped.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-input-mapping.jpg](112426-merge-haptics-marge-web-web-input-mapping.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-join.jpg](112426-merge-haptics-marge-web-web-join.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-menu.jpg](112426-merge-haptics-marge-web-web-menu.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-photo-key-preview.jpg](112426-merge-haptics-marge-web-web-photo-key-preview.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-photo-preview.jpg](112426-merge-haptics-marge-web-web-photo-preview.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-ride.jpg](112426-merge-haptics-marge-web-web-ride.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-riders.jpg](112426-merge-haptics-marge-web-web-riders.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-settings.jpg](112426-merge-haptics-marge-web-web-settings.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-strava-recording-downloaded.jpg](112426-merge-haptics-marge-web-web-strava-recording-downloaded.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-strava-recording-saved-to-folder.jpg](112426-merge-haptics-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-strava-recording.jpg](112426-merge-haptics-marge-web-web-strava-recording.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-strava-row.jpg](112426-merge-haptics-marge-web-web-strava-row.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-strava-steps.jpg](112426-merge-haptics-marge-web-web-strava-steps.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-touch-hints.jpg](112426-merge-haptics-marge-web-web-touch-hints.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-touch-hold.jpg](112426-merge-haptics-marge-web-web-touch-hold.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-unicorn-flight.jpg](112426-merge-haptics-marge-web-web-unicorn-flight.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-unicorn-inspect.jpg](112426-merge-haptics-marge-web-web-unicorn-inspect.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-unicorn-menu.jpg](112426-merge-haptics-marge-web-web-unicorn-menu.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-weather.jpg](112426-merge-haptics-marge-web-web-weather.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web-workout-map.jpg](112426-merge-haptics-marge-web-web-workout-map.jpg) |
| 11:24:26 | [112426-merge-haptics-marge-web-web.jpg](112426-merge-haptics-marge-web-web.jpg) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-end.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-end.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-slower.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-text-field.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-session.webm](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-session.webm) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-slower.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-stopped.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-phone-stopped.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-end.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-end.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-slower.png](113312-merge-haptics-marge-web-touch-web-touch-chromium-tablet-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-end.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-end.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-slower.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-text-field.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-session.webm](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-session.webm) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-slower.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-stopped.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-phone-stopped.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-end.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-end.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-left-handed.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu-settings.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-menu.png) |
| 11:33:12 | [113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-slower.png](113312-merge-haptics-marge-web-touch-web-touch-webkit-tablet-slower.png) |
| 12:30:48 | [123048-art-site-2026-11-30-01-home-desktop.png](123048-art-site-2026-11-30-01-home-desktop.png) |
| 12:31:14 | [123114-art-site-2026-11-30-02-home-phone.png](123114-art-site-2026-11-30-02-home-phone.png) |
| 12:31:42 | [123142-art-site-2026-11-30-03-day-desktop.png](123142-art-site-2026-11-30-03-day-desktop.png) |
| 12:32:09 | [123209-art-site-2026-11-30-04-day-phone.png](123209-art-site-2026-11-30-04-day-phone.png) |
| 13:23:17 | [132317-scenes-closure-probe-closure-sign-probe.jpg](132317-scenes-closure-probe-closure-sign-probe.jpg) |
| 13:28:35 | [132835-scenes-closure-signs-closure-sign-tf82-before.jpg](132835-scenes-closure-signs-closure-sign-tf82-before.jpg) |
| 13:29:22 | [132922-scenes-closure-signs-closure-sign-tf82-after.jpg](132922-scenes-closure-signs-closure-sign-tf82-after.jpg) |
| 13:30:09 | [133009-scenes-closure-signs-closure-sign-tf82-side.jpg](133009-scenes-closure-signs-closure-sign-tf82-side.jpg) |
| 13:30:56 | [133056-scenes-closure-signs-closure-sign-tf82-east.jpg](133056-scenes-closure-signs-closure-sign-tf82-east.jpg) |
| 13:34:10 | [133410-scenes-closure-signs-closure-sign-tf82-before.jpg](133410-scenes-closure-signs-closure-sign-tf82-before.jpg) |
| 13:38:03 | [133803-scenes-closure-signs-closure-sign-tf82-after.jpg](133803-scenes-closure-signs-closure-sign-tf82-after.jpg) |
| 13:41:27 | [134127-scenes-closure-signs-closure-sign-tf82-side.jpg](134127-scenes-closure-signs-closure-sign-tf82-side.jpg) |
| 13:42:14 | [134214-scenes-closure-signs-closure-sign-tf82-east.jpg](134214-scenes-closure-signs-closure-sign-tf82-east.jpg) |
| 14:42:40 | [144240-9b948beb-shot-ocw.jpg](144240-9b948beb-shot-ocw.jpg) |
| 14:42:49 | [144249-9b948beb-shot-wayland-ocw-wayland.jpg](144249-9b948beb-shot-wayland-ocw-wayland.jpg) |
| 15:11:56 | [151156-scenes-closure-gap-closure-sign-tf82-after.jpg](151156-scenes-closure-gap-closure-sign-tf82-after.jpg) |
| 15:12:43 | [151243-scenes-closure-gap-closure-sign-tf82-side.jpg](151243-scenes-closure-gap-closure-sign-tf82-side.jpg) |
| 15:13:30 | [151330-scenes-closure-gap-closure-sign-tf82-east.jpg](151330-scenes-closure-gap-closure-sign-tf82-east.jpg) |
| 15:14:27 | [151427-scenes-closure-gap-closure-gap-tf82-ride.jpg](151427-scenes-closure-gap-closure-gap-tf82-ride.jpg) |
| 15:14:55 | [151455-scenes-closure-gap-closure-gap-tf82-ride.mp4](151455-scenes-closure-gap-closure-gap-tf82-ride.mp4) |
| 15:19:46 | [151946-2026-11-30-closure-gap-before-after-tf82.jpg](151946-2026-11-30-closure-gap-before-after-tf82.jpg) |
| 15:20:42 | [152042-scenes-closure-gap2-closure-gap-tf82-ride.jpg](152042-scenes-closure-gap2-closure-gap-tf82-ride.jpg) |
| 15:21:11 | [152111-scenes-closure-gap2-closure-gap-tf82-ride.mp4](152111-scenes-closure-gap2-closure-gap-tf82-ride.mp4) |
| 15:22:37 | [152237-scenes-closure-gap2-closure-gap-tf82-ride-b.mp4](152237-scenes-closure-gap2-closure-gap-tf82-ride-b.mp4) |
| 15:23:04 | [152304-home-2026-11-30-01-home-desktop.png](152304-home-2026-11-30-01-home-desktop.png) |
| 15:23:17 | [152317-2026-11-30-closure-gap-closure-gap-tf82-ride-last-frame.jpg](152317-2026-11-30-closure-gap-closure-gap-tf82-ride-last-frame.jpg) |
| 15:23:28 | [152328-2026-11-30-closure-gap-closure-gap-tf82-ride.mp4](152328-2026-11-30-closure-gap-closure-gap-tf82-ride.mp4) |
| 15:23:30 | [152330-home-2026-11-30-02-home-phone.png](152330-home-2026-11-30-02-home-phone.png) |
| 15:23:32 | [152332-2026-11-30-closure-gap-closure-gap-tf82-west-through-gap.jpg](152332-2026-11-30-closure-gap-closure-gap-tf82-west-through-gap.jpg) |
| 15:23:32 | [152332-2026-11-30-closure-gap-closure-gap-tf82-west.mp4](152332-2026-11-30-closure-gap-closure-gap-tf82-west.mp4) |
| 17:41:46 | [174146-2cb5d802-shot-ocw.jpg](174146-2cb5d802-shot-ocw.jpg) |
| 17:41:55 | [174155-2cb5d802-shot-wayland-ocw-wayland.jpg](174155-2cb5d802-shot-wayland-ocw-wayland.jpg) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-landscape-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-text-field.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-text-field.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu.png](191340-touch-menu-2026-11-30-web-touch-chromium-phone-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-landscape-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu.png](191340-touch-menu-2026-11-30-web-touch-chromium-tablet-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-landscape-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-text-field.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-text-field.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu.png](191340-touch-menu-2026-11-30-web-touch-webkit-phone-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-landscape-menu.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-settings.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-settings.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-touch-controls.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-touch-controls.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-touch-off.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu-touch-off.png) |
| 19:13:40 | [191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu.png](191340-touch-menu-2026-11-30-web-touch-webkit-tablet-menu.png) |
| 19:46:35 | [194635-2026-11-30-merge-touchmenu-smoke-aa411aa9-shot-ocw.jpg](194635-2026-11-30-merge-touchmenu-smoke-aa411aa9-shot-ocw.jpg) |
| 19:46:45 | [194645-2026-11-30-merge-touchmenu-smoke-aa411aa9-shot-wayland-ocw-wayland.jpg](194645-2026-11-30-merge-touchmenu-smoke-aa411aa9-shot-wayland-ocw-wayland.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-calendar-select.jpg](195853-2026-11-30-merge-touchmenu-web-web-calendar-select.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-calendar.jpg](195853-2026-11-30-merge-touchmenu-web-web-calendar.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-console.jpg](195853-2026-11-30-merge-touchmenu-web-web-console.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-damage-crash.jpg](195853-2026-11-30-merge-touchmenu-web-web-damage-crash.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-damage-fresh.jpg](195853-2026-11-30-merge-touchmenu-web-web-damage-fresh.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-devices-collapsed.jpg](195853-2026-11-30-merge-touchmenu-web-web-devices-collapsed.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-devices-expanded.jpg](195853-2026-11-30-merge-touchmenu-web-web-devices-expanded.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-gamepad.jpg](195853-2026-11-30-merge-touchmenu-web-web-gamepad.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-gps.jpg](195853-2026-11-30-merge-touchmenu-web-web-gps.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-history-delete.jpg](195853-2026-11-30-merge-touchmenu-web-web-history-delete.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-history-ride-file.jpg](195853-2026-11-30-merge-touchmenu-web-web-history-ride-file.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-history-ride-map.jpg](195853-2026-11-30-merge-touchmenu-web-web-history-ride-map.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-hud.jpg](195853-2026-11-30-merge-touchmenu-web-web-hud.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-input-mapping-capture.jpg](195853-2026-11-30-merge-touchmenu-web-web-input-mapping-capture.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-input-mapping-junctions.jpg](195853-2026-11-30-merge-touchmenu-web-web-input-mapping-junctions.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-input-mapping-swapped.jpg](195853-2026-11-30-merge-touchmenu-web-web-input-mapping-swapped.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-input-mapping.jpg](195853-2026-11-30-merge-touchmenu-web-web-input-mapping.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-join.jpg](195853-2026-11-30-merge-touchmenu-web-web-join.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-menu.jpg](195853-2026-11-30-merge-touchmenu-web-web-menu.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-photo-key-preview.jpg](195853-2026-11-30-merge-touchmenu-web-web-photo-key-preview.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-photo-preview.jpg](195853-2026-11-30-merge-touchmenu-web-web-photo-preview.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-ride.jpg](195853-2026-11-30-merge-touchmenu-web-web-ride.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-riders.jpg](195853-2026-11-30-merge-touchmenu-web-web-riders.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-settings.jpg](195853-2026-11-30-merge-touchmenu-web-web-settings.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-strava-recording-downloaded.jpg](195853-2026-11-30-merge-touchmenu-web-web-strava-recording-downloaded.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-strava-recording-saved-to-folder.jpg](195853-2026-11-30-merge-touchmenu-web-web-strava-recording-saved-to-folder.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-strava-recording.jpg](195853-2026-11-30-merge-touchmenu-web-web-strava-recording.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-strava-row.jpg](195853-2026-11-30-merge-touchmenu-web-web-strava-row.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-strava-steps.jpg](195853-2026-11-30-merge-touchmenu-web-web-strava-steps.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-touch-hints.jpg](195853-2026-11-30-merge-touchmenu-web-web-touch-hints.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-touch-hold.jpg](195853-2026-11-30-merge-touchmenu-web-web-touch-hold.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-unicorn-flight.jpg](195853-2026-11-30-merge-touchmenu-web-web-unicorn-flight.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-unicorn-inspect.jpg](195853-2026-11-30-merge-touchmenu-web-web-unicorn-inspect.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-unicorn-menu.jpg](195853-2026-11-30-merge-touchmenu-web-web-unicorn-menu.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-weather.jpg](195853-2026-11-30-merge-touchmenu-web-web-weather.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web-workout-map.jpg](195853-2026-11-30-merge-touchmenu-web-web-workout-map.jpg) |
| 19:58:53 | [195853-2026-11-30-merge-touchmenu-web-web.jpg](195853-2026-11-30-merge-touchmenu-web-web.jpg) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden-note.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden-fa.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden-no.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-touch-control.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-text-field.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-session.webm](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-session.webm) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-stopped.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-phone-stopped.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-f.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-n.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-touch-contro.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-chromium-tablet-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden-note.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden-fast.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-text-field.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-session.webm](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-session.webm) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-stopped.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-phone-stopped.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-fas.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-not.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-end.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-faster.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-left-handed.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-settings.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-touch-off.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-menu.png) |
| 20:06:46 | [200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-slower.png](200646-2026-11-30-merge-touchmenu-web-touch-web-touch-webkit-tablet-slower.png) |
| 20:57:40 | [205740-web-web-account-signed-in.jpg](205740-web-web-account-signed-in.jpg) |
| 20:57:40 | [205740-web-web-account-signed-out.jpg](205740-web-web-account-signed-out.jpg) |
| 20:57:50 | [205750-email-pages-choice-desktop.png](205750-email-pages-choice-desktop.png) |
| 20:57:50 | [205750-email-pages-choice-phone.png](205750-email-pages-choice-phone.png) |
| 20:57:51 | [205751-email-pages-signup-desktop.png](205751-email-pages-signup-desktop.png) |
| 20:57:51 | [205751-email-pages-signup-phone.png](205751-email-pages-signup-phone.png) |
| 20:57:55 | [205755-email-pages-signup-errors-desktop.png](205755-email-pages-signup-errors-desktop.png) |
| 20:57:55 | [205755-email-pages-signup-errors-phone.png](205755-email-pages-signup-errors-phone.png) |
| 20:57:59 | [205759-email-pages-sent-desktop.png](205759-email-pages-sent-desktop.png) |
| 20:57:59 | [205759-email-pages-sent-phone.png](205759-email-pages-sent-phone.png) |
| 20:58:00 | [205800-email-pages-confirm-desktop.png](205800-email-pages-confirm-desktop.png) |
| 20:58:00 | [205800-email-pages-confirm-phone.png](205800-email-pages-confirm-phone.png) |
| 20:58:04 | [205804-email-pages-ready-desktop.png](205804-email-pages-ready-desktop.png) |
| 20:58:05 | [205805-email-pages-ready-phone.png](205805-email-pages-ready-phone.png) |
| 20:58:05 | [205805-email-pages-reset-desktop.png](205805-email-pages-reset-desktop.png) |
| 20:58:06 | [205806-email-pages-reset-phone.png](205806-email-pages-reset-phone.png) |
| 20:58:10 | [205810-email-pages-reset-new-desktop.png](205810-email-pages-reset-new-desktop.png) |
| 20:58:11 | [205811-email-pages-reset-new-phone.png](205811-email-pages-reset-new-phone.png) |
| 20:58:12 | [205812-email-pages-device-desktop.png](205812-email-pages-device-desktop.png) |
| 20:58:13 | [205813-email-pages-device-phone.png](205813-email-pages-device-phone.png) |
| 21:06:04 | [210604-h3-desktop-account-public.jpg](210604-h3-desktop-account-public.jpg) |
| 21:06:27 | [210627-h3-desktop-account-code.jpg](210627-h3-desktop-account-code.jpg) |
| 21:28:19 | [212819-h3-desktop-account-live.jpg](212819-h3-desktop-account-live.jpg) |
| 21:29:10 | [212910-h3-desktop-account-live-code.jpg](212910-h3-desktop-account-live-code.jpg) |
| 21:29:56 | [212956-h3-account-live-google.jpg](212956-h3-account-live-google.jpg) |
| 21:29:56 | [212956-h3-account-live-page.jpg](212956-h3-account-live-page.jpg) |
| 21:39:51 | [213951-scenes-climbing-before-climb-malbun.jpg](213951-scenes-climbing-before-climb-malbun.jpg) |
| 21:55:22 | [215522-climbing-2026-11-30-desktop-malbun-after.jpg](215522-climbing-2026-11-30-desktop-malbun-after.jpg) |
| 21:55:22 | [215522-climbing-2026-11-30-desktop-malbun-unicorn-after.jpg](215522-climbing-2026-11-30-desktop-malbun-unicorn-after.jpg) |
| 21:55:22 | [215522-climbing-2026-11-30-desktop-teide-imperial-after.jpg](215522-climbing-2026-11-30-desktop-teide-imperial-after.jpg) |
| 22:20:36 | [222036-2026-11-30-h5-confirm-click-signup-errors-desktop.png](222036-2026-11-30-h5-confirm-click-signup-errors-desktop.png) |
| 22:20:37 | [222037-2026-11-30-h5-confirm-click-signup-errors-phone.png](222037-2026-11-30-h5-confirm-click-signup-errors-phone.png) |
| 22:20:55 | [222055-2026-11-30-h5-confirm-click-reset-click-done.png](222055-2026-11-30-h5-confirm-click-reset-click-done.png) |
| 22:20:56 | [222056-2026-11-30-h5-confirm-click-device-desktop.png](222056-2026-11-30-h5-confirm-click-device-desktop.png) |
| 22:20:57 | [222057-2026-11-30-h5-confirm-click-device-phone.png](222057-2026-11-30-h5-confirm-click-device-phone.png) |
| 22:21:02 | [222102-web-web-calendar-select.jpg](222102-web-web-calendar-select.jpg) |
| 22:21:02 | [222102-web-web-calendar.jpg](222102-web-web-calendar.jpg) |
| 22:21:02 | [222102-web-web-console.jpg](222102-web-web-console.jpg) |
| 22:21:02 | [222102-web-web-damage-crash.jpg](222102-web-web-damage-crash.jpg) |
| 22:21:02 | [222102-web-web-damage-fresh.jpg](222102-web-web-damage-fresh.jpg) |
| 22:21:02 | [222102-web-web-devices-collapsed.jpg](222102-web-web-devices-collapsed.jpg) |
| 22:21:02 | [222102-web-web-devices-expanded.jpg](222102-web-web-devices-expanded.jpg) |
| 22:21:02 | [222102-web-web-downloads-OCW-2026-11-30-22-22-47.jpg](222102-web-web-downloads-OCW-2026-11-30-22-22-47.jpg) |
| 22:21:02 | [222102-web-web-downloads-OCW-2026-11-30-22-22-52.jpg](222102-web-web-downloads-OCW-2026-11-30-22-22-52.jpg) |
| 22:21:02 | [222102-web-web-downloads-ocw-2026-11-30-22-23-20.webm](222102-web-web-downloads-ocw-2026-11-30-22-23-20.webm) |
| 22:21:02 | [222102-web-web-gamepad.jpg](222102-web-web-gamepad.jpg) |
| 22:21:02 | [222102-web-web-gps.jpg](222102-web-web-gps.jpg) |
| 22:21:02 | [222102-web-web-history-delete.jpg](222102-web-web-history-delete.jpg) |
| 22:21:02 | [222102-web-web-history-ride-file.jpg](222102-web-web-history-ride-file.jpg) |
| 22:21:02 | [222102-web-web-history-ride-map.jpg](222102-web-web-history-ride-map.jpg) |
| 22:21:02 | [222102-web-web-hud.jpg](222102-web-web-hud.jpg) |
| 22:21:02 | [222102-web-web-input-mapping-capture.jpg](222102-web-web-input-mapping-capture.jpg) |
| 22:21:02 | [222102-web-web-input-mapping-junctions.jpg](222102-web-web-input-mapping-junctions.jpg) |
| 22:21:02 | [222102-web-web-input-mapping-swapped.jpg](222102-web-web-input-mapping-swapped.jpg) |
| 22:21:02 | [222102-web-web-input-mapping.jpg](222102-web-web-input-mapping.jpg) |
| 22:21:02 | [222102-web-web-join.jpg](222102-web-web-join.jpg) |
| 22:21:02 | [222102-web-web-menu.jpg](222102-web-web-menu.jpg) |
| 22:21:02 | [222102-web-web-photo-key-preview.jpg](222102-web-web-photo-key-preview.jpg) |
| 22:21:02 | [222102-web-web-photo-preview.jpg](222102-web-web-photo-preview.jpg) |
| 22:21:02 | [222102-web-web-ride.jpg](222102-web-web-ride.jpg) |
| 22:21:02 | [222102-web-web-riders.jpg](222102-web-web-riders.jpg) |
| 22:21:02 | [222102-web-web-settings.jpg](222102-web-web-settings.jpg) |
| 22:21:02 | [222102-web-web-strava-recording-downloaded.jpg](222102-web-web-strava-recording-downloaded.jpg) |
| 22:21:02 | [222102-web-web-strava-recording-saved-to-folder.jpg](222102-web-web-strava-recording-saved-to-folder.jpg) |
| 22:21:02 | [222102-web-web-strava-recording.jpg](222102-web-web-strava-recording.jpg) |
| 22:21:02 | [222102-web-web-strava-row.jpg](222102-web-web-strava-row.jpg) |
| 22:21:02 | [222102-web-web-strava-steps.jpg](222102-web-web-strava-steps.jpg) |
| 22:21:02 | [222102-web-web-touch-hints.jpg](222102-web-web-touch-hints.jpg) |
| 22:21:02 | [222102-web-web-touch-hold.jpg](222102-web-web-touch-hold.jpg) |
| 22:21:02 | [222102-web-web-unicorn-flight.jpg](222102-web-web-unicorn-flight.jpg) |
| 22:21:02 | [222102-web-web-unicorn-inspect.jpg](222102-web-web-unicorn-inspect.jpg) |
| 22:21:02 | [222102-web-web-unicorn-menu.jpg](222102-web-web-unicorn-menu.jpg) |
| 22:21:02 | [222102-web-web-weather.jpg](222102-web-web-weather.jpg) |
| 22:21:02 | [222102-web-web-workout-map.jpg](222102-web-web-workout-map.jpg) |
| 22:25:05 | [222505-web-climb-before-web-world-cached-loading.jpg](222505-web-climb-before-web-world-cached-loading.jpg) |
| 22:25:05 | [222505-web-climb-before-web-world-cached.jpg](222505-web-climb-before-web-world-cached.jpg) |
| 22:25:05 | [222505-web-climb-before-web-world-first-loading.jpg](222505-web-climb-before-web-world-first-loading.jpg) |
| 22:25:05 | [222505-web-climb-before-web-world.jpg](222505-web-climb-before-web-world.jpg) |
| 22:26:12 | [222612-web-climb-web-world-cached-loading.jpg](222612-web-climb-web-world-cached-loading.jpg) |
| 22:26:12 | [222612-web-climb-web-world-cached.jpg](222612-web-climb-web-world-cached.jpg) |
| 22:26:12 | [222612-web-climb-web-world-first-loading.jpg](222612-web-climb-web-world-first-loading.jpg) |
| 22:26:12 | [222612-web-climb-web-world.jpg](222612-web-climb-web-world.jpg) |
| 22:28:31 | [222831-66d4ac6d-video-wayland-freeride-junction-left-right.jpg](222831-66d4ac6d-video-wayland-freeride-junction-left-right.jpg) |
| 22:28:31 | [222831-66d4ac6d-video-wayland-freeride-junction-left-right.mp4](222831-66d4ac6d-video-wayland-freeride-junction-left-right.mp4) |
| 22:28:31 | [222831-climbing-2026-11-30-browser-hills-after.jpg](222831-climbing-2026-11-30-browser-hills-after.jpg) |
| 22:28:31 | [222831-climbing-2026-11-30-browser-malbun-after.jpg](222831-climbing-2026-11-30-browser-malbun-after.jpg) |
| 22:28:31 | [222831-climbing-2026-11-30-browser-malbun-before.jpg](222831-climbing-2026-11-30-browser-malbun-before.jpg) |
| 22:30:41 | [223041-rider-lights-before-chase-8s.png](223041-rider-lights-before-chase-8s.png) |
| 22:30:46 | [223046-rider-lights-before-chase-13s.png](223046-rider-lights-before-chase-13s.png) |
| 22:30:51 | [223051-rider-lights-before-orbit.png](223051-rider-lights-before-orbit.png) |
| 22:30:55 | [223055-rider-lights-before-front.png](223055-rider-lights-before-front.png) |
| 22:30:56 | [223056-rider-lights-before-chase.jpg](223056-rider-lights-before-chase.jpg) |
| 22:33:12 | [223312-rider-lights-after-chase-8s.png](223312-rider-lights-after-chase-8s.png) |
| 22:33:17 | [223317-rider-lights-after-chase-13s.png](223317-rider-lights-after-chase-13s.png) |
| 22:33:22 | [223322-rider-lights-after-orbit.png](223322-rider-lights-after-orbit.png) |
| 22:33:26 | [223326-rider-lights-after-front.png](223326-rider-lights-after-front.png) |
| 22:33:27 | [223327-rider-lights-after-chase.jpg](223327-rider-lights-after-chase.jpg) |
| 22:34:38 | [223438-8e214ba2-video-wayland-freeride-junction-left-right-1280.mp4](223438-8e214ba2-video-wayland-freeride-junction-left-right-1280.mp4) |
| 22:34:38 | [223438-8e214ba2-video-wayland-freeride-junction-left-right.jpg](223438-8e214ba2-video-wayland-freeride-junction-left-right.jpg) |
| 22:34:38 | [223438-8e214ba2-video-wayland-freeride-junction-left-right.mp4](223438-8e214ba2-video-wayland-freeride-junction-left-right.mp4) |
| 22:36:05 | [223605-rider-lights-after-chase-8s.png](223605-rider-lights-after-chase-8s.png) |
| 22:36:10 | [223610-rider-lights-after-chase-13s.png](223610-rider-lights-after-chase-13s.png) |
| 22:36:15 | [223615-rider-lights-after-orbit.png](223615-rider-lights-after-orbit.png) |
| 22:36:19 | [223619-rider-lights-after-front.png](223619-rider-lights-after-front.png) |
| 22:36:32 | [223632-rider-lights-after-chase.jpg](223632-rider-lights-after-chase.jpg) |
| 22:39:56 | [223956-43d82a5b-shot-ocw.jpg](223956-43d82a5b-shot-ocw.jpg) |
| 22:40:05 | [224005-43d82a5b-shot-wayland-ocw-wayland.jpg](224005-43d82a5b-shot-wayland-ocw-wayland.jpg) |
| 22:42:10 | [224210-rider-lights-after-chase-8s.png](224210-rider-lights-after-chase-8s.png) |
| 22:42:20 | [224220-rider-lights-after-chase-13s.png](224220-rider-lights-after-chase-13s.png) |
| 22:42:27 | [224227-rider-lights-after-orbit.png](224227-rider-lights-after-orbit.png) |
| 22:42:32 | [224232-rider-lights-after-front.png](224232-rider-lights-after-front.png) |
| 22:42:35 | [224235-rider-lights-after-chase.jpg](224235-rider-lights-after-chase.jpg) |
| 22:42:35 | [224235-rider-lights-after-front-quest1-budget.png](224235-rider-lights-after-front-quest1-budget.png) |
| 23:07:04 | [230704-rider-lights-web-web-night-chase.jpg](230704-rider-lights-web-web-night-chase.jpg) |
| 23:07:04 | [230704-rider-lights-web-web-night-front.jpg](230704-rider-lights-web-web-night-front.jpg) |
| 23:07:04 | [230704-rider-lights-web-web.jpg](230704-rider-lights-web-web.jpg) |
| 23:12:02 | [231202-web-web-calendar-select.jpg](231202-web-web-calendar-select.jpg) |
| 23:12:02 | [231202-web-web-calendar.jpg](231202-web-web-calendar.jpg) |
| 23:12:02 | [231202-web-web-console.jpg](231202-web-web-console.jpg) |
| 23:12:02 | [231202-web-web-damage-crash.jpg](231202-web-web-damage-crash.jpg) |
| 23:12:02 | [231202-web-web-damage-fresh.jpg](231202-web-web-damage-fresh.jpg) |
| 23:12:02 | [231202-web-web-devices-collapsed.jpg](231202-web-web-devices-collapsed.jpg) |
| 23:12:02 | [231202-web-web-devices-expanded.jpg](231202-web-web-devices-expanded.jpg) |
| 23:12:02 | [231202-web-web-downloads-OCW-2026-11-30-23-13-45.jpg](231202-web-web-downloads-OCW-2026-11-30-23-13-45.jpg) |
| 23:12:02 | [231202-web-web-downloads-OCW-2026-11-30-23-13-49.jpg](231202-web-web-downloads-OCW-2026-11-30-23-13-49.jpg) |
| 23:12:02 | [231202-web-web-downloads-ocw-2026-11-30-23-14-17.webm](231202-web-web-downloads-ocw-2026-11-30-23-14-17.webm) |
| 23:12:02 | [231202-web-web-gamepad.jpg](231202-web-web-gamepad.jpg) |
| 23:12:02 | [231202-web-web-gps.jpg](231202-web-web-gps.jpg) |
| 23:12:02 | [231202-web-web-history-delete.jpg](231202-web-web-history-delete.jpg) |
| 23:12:02 | [231202-web-web-history-ride-file.jpg](231202-web-web-history-ride-file.jpg) |
| 23:12:02 | [231202-web-web-history-ride-map.jpg](231202-web-web-history-ride-map.jpg) |
| 23:12:02 | [231202-web-web-hud.jpg](231202-web-web-hud.jpg) |
| 23:12:02 | [231202-web-web-input-mapping-capture.jpg](231202-web-web-input-mapping-capture.jpg) |
| 23:12:02 | [231202-web-web-input-mapping-junctions.jpg](231202-web-web-input-mapping-junctions.jpg) |
| 23:12:02 | [231202-web-web-input-mapping-swapped.jpg](231202-web-web-input-mapping-swapped.jpg) |
| 23:12:02 | [231202-web-web-input-mapping.jpg](231202-web-web-input-mapping.jpg) |
| 23:12:02 | [231202-web-web-join.jpg](231202-web-web-join.jpg) |
| 23:12:02 | [231202-web-web-menu.jpg](231202-web-web-menu.jpg) |
| 23:12:02 | [231202-web-web-photo-key-preview.jpg](231202-web-web-photo-key-preview.jpg) |
| 23:12:02 | [231202-web-web-photo-preview.jpg](231202-web-web-photo-preview.jpg) |
| 23:12:02 | [231202-web-web-ride.jpg](231202-web-web-ride.jpg) |
| 23:12:02 | [231202-web-web-riders.jpg](231202-web-web-riders.jpg) |
| 23:12:02 | [231202-web-web-settings.jpg](231202-web-web-settings.jpg) |
| 23:12:02 | [231202-web-web-strava-recording-downloaded.jpg](231202-web-web-strava-recording-downloaded.jpg) |
| 23:12:02 | [231202-web-web-strava-recording-saved-to-folder.jpg](231202-web-web-strava-recording-saved-to-folder.jpg) |
| 23:12:02 | [231202-web-web-strava-recording.jpg](231202-web-web-strava-recording.jpg) |
| 23:12:02 | [231202-web-web-strava-row.jpg](231202-web-web-strava-row.jpg) |
| 23:12:02 | [231202-web-web-strava-steps.jpg](231202-web-web-strava-steps.jpg) |
| 23:12:02 | [231202-web-web-touch-hints.jpg](231202-web-web-touch-hints.jpg) |
| 23:12:02 | [231202-web-web-touch-hold.jpg](231202-web-web-touch-hold.jpg) |
| 23:12:02 | [231202-web-web-unicorn-flight.jpg](231202-web-web-unicorn-flight.jpg) |
| 23:12:02 | [231202-web-web-unicorn-inspect.jpg](231202-web-web-unicorn-inspect.jpg) |
| 23:12:02 | [231202-web-web-unicorn-menu.jpg](231202-web-web-unicorn-menu.jpg) |
| 23:12:02 | [231202-web-web-weather.jpg](231202-web-web-weather.jpg) |
| 23:12:02 | [231202-web-web-workout-map.jpg](231202-web-web-workout-map.jpg) |
| 23:12:02 | [231202-web-web.jpg](231202-web-web.jpg) |
| 23:24:28 | [232428-44f49979-shot-ocw.jpg](232428-44f49979-shot-ocw.jpg) |
| 23:24:38 | [232438-44f49979-shot-wayland-ocw-wayland.jpg](232438-44f49979-shot-wayland-ocw-wayland.jpg) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-controls-hidden-faster.png](232558-web-touch-web-touch-chromium-phone-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-controls-hidden-note.png](232558-web-touch-web-touch-chromium-phone-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-controls-hidden.png](232558-web-touch-web-touch-chromium-phone-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-controls-shown.png](232558-web-touch-web-touch-chromium-phone-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-end.png](232558-web-touch-web-touch-chromium-phone-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-faster.png](232558-web-touch-web-touch-chromium-phone-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png](232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png](232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png](232558-web-touch-web-touch-chromium-phone-landscape-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-controls-shown.png](232558-web-touch-web-touch-chromium-phone-landscape-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-end.png](232558-web-touch-web-touch-chromium-phone-landscape-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-faster.png](232558-web-touch-web-touch-chromium-phone-landscape-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-left-handed.png](232558-web-touch-web-touch-chromium-phone-landscape-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-menu-controls.png](232558-web-touch-web-touch-chromium-phone-landscape-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-menu-settings.png](232558-web-touch-web-touch-chromium-phone-landscape-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png](232558-web-touch-web-touch-chromium-phone-landscape-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png](232558-web-touch-web-touch-chromium-phone-landscape-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-menu.png](232558-web-touch-web-touch-chromium-phone-landscape-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-landscape-slower.png](232558-web-touch-web-touch-chromium-phone-landscape-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-left-handed.png](232558-web-touch-web-touch-chromium-phone-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu-controls.png](232558-web-touch-web-touch-chromium-phone-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu-settings.png](232558-web-touch-web-touch-chromium-phone-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu-text-field.png](232558-web-touch-web-touch-chromium-phone-menu-text-field.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu-touch-controls.png](232558-web-touch-web-touch-chromium-phone-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu-touch-off.png](232558-web-touch-web-touch-chromium-phone-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-menu.png](232558-web-touch-web-touch-chromium-phone-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-session.webm](232558-web-touch-web-touch-chromium-phone-session.webm) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-slower.png](232558-web-touch-web-touch-chromium-phone-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-phone-stopped.png](232558-web-touch-web-touch-chromium-phone-stopped.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png](232558-web-touch-web-touch-chromium-tablet-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-controls-hidden-note.png](232558-web-touch-web-touch-chromium-tablet-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-controls-hidden.png](232558-web-touch-web-touch-chromium-tablet-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-controls-shown.png](232558-web-touch-web-touch-chromium-tablet-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-end.png](232558-web-touch-web-touch-chromium-tablet-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-faster.png](232558-web-touch-web-touch-chromium-tablet-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png](232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png](232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png](232558-web-touch-web-touch-chromium-tablet-landscape-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png](232558-web-touch-web-touch-chromium-tablet-landscape-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-end.png](232558-web-touch-web-touch-chromium-tablet-landscape-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-faster.png](232558-web-touch-web-touch-chromium-tablet-landscape-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-left-handed.png](232558-web-touch-web-touch-chromium-tablet-landscape-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png](232558-web-touch-web-touch-chromium-tablet-landscape-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png](232558-web-touch-web-touch-chromium-tablet-landscape-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png](232558-web-touch-web-touch-chromium-tablet-landscape-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png](232558-web-touch-web-touch-chromium-tablet-landscape-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-menu.png](232558-web-touch-web-touch-chromium-tablet-landscape-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-landscape-slower.png](232558-web-touch-web-touch-chromium-tablet-landscape-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-left-handed.png](232558-web-touch-web-touch-chromium-tablet-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-menu-controls.png](232558-web-touch-web-touch-chromium-tablet-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-menu-settings.png](232558-web-touch-web-touch-chromium-tablet-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-menu-touch-controls.png](232558-web-touch-web-touch-chromium-tablet-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-menu-touch-off.png](232558-web-touch-web-touch-chromium-tablet-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-menu.png](232558-web-touch-web-touch-chromium-tablet-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-chromium-tablet-slower.png](232558-web-touch-web-touch-chromium-tablet-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-controls-hidden-faster.png](232558-web-touch-web-touch-webkit-phone-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-controls-hidden-note.png](232558-web-touch-web-touch-webkit-phone-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-controls-hidden.png](232558-web-touch-web-touch-webkit-phone-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-controls-shown.png](232558-web-touch-web-touch-webkit-phone-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-end.png](232558-web-touch-web-touch-webkit-phone-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-faster.png](232558-web-touch-web-touch-webkit-phone-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png](232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png](232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png](232558-web-touch-web-touch-webkit-phone-landscape-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-controls-shown.png](232558-web-touch-web-touch-webkit-phone-landscape-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-end.png](232558-web-touch-web-touch-webkit-phone-landscape-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-faster.png](232558-web-touch-web-touch-webkit-phone-landscape-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-left-handed.png](232558-web-touch-web-touch-webkit-phone-landscape-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-menu-controls.png](232558-web-touch-web-touch-webkit-phone-landscape-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-menu-settings.png](232558-web-touch-web-touch-webkit-phone-landscape-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png](232558-web-touch-web-touch-webkit-phone-landscape-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png](232558-web-touch-web-touch-webkit-phone-landscape-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-menu.png](232558-web-touch-web-touch-webkit-phone-landscape-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-landscape-slower.png](232558-web-touch-web-touch-webkit-phone-landscape-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-left-handed.png](232558-web-touch-web-touch-webkit-phone-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu-controls.png](232558-web-touch-web-touch-webkit-phone-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu-settings.png](232558-web-touch-web-touch-webkit-phone-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu-text-field.png](232558-web-touch-web-touch-webkit-phone-menu-text-field.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu-touch-controls.png](232558-web-touch-web-touch-webkit-phone-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu-touch-off.png](232558-web-touch-web-touch-webkit-phone-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-menu.png](232558-web-touch-web-touch-webkit-phone-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-session.webm](232558-web-touch-web-touch-webkit-phone-session.webm) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-slower.png](232558-web-touch-web-touch-webkit-phone-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-phone-stopped.png](232558-web-touch-web-touch-webkit-phone-stopped.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png](232558-web-touch-web-touch-webkit-tablet-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-controls-hidden-note.png](232558-web-touch-web-touch-webkit-tablet-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-controls-hidden.png](232558-web-touch-web-touch-webkit-tablet-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-controls-shown.png](232558-web-touch-web-touch-webkit-tablet-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-end.png](232558-web-touch-web-touch-webkit-tablet-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-faster.png](232558-web-touch-web-touch-webkit-tablet-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png](232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png](232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden-note.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png](232558-web-touch-web-touch-webkit-tablet-landscape-controls-hidden.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png](232558-web-touch-web-touch-webkit-tablet-landscape-controls-shown.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-end.png](232558-web-touch-web-touch-webkit-tablet-landscape-end.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-faster.png](232558-web-touch-web-touch-webkit-tablet-landscape-faster.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-left-handed.png](232558-web-touch-web-touch-webkit-tablet-landscape-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png](232558-web-touch-web-touch-webkit-tablet-landscape-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png](232558-web-touch-web-touch-webkit-tablet-landscape-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png](232558-web-touch-web-touch-webkit-tablet-landscape-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png](232558-web-touch-web-touch-webkit-tablet-landscape-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-menu.png](232558-web-touch-web-touch-webkit-tablet-landscape-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-landscape-slower.png](232558-web-touch-web-touch-webkit-tablet-landscape-slower.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-left-handed.png](232558-web-touch-web-touch-webkit-tablet-left-handed.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-menu-controls.png](232558-web-touch-web-touch-webkit-tablet-menu-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-menu-settings.png](232558-web-touch-web-touch-webkit-tablet-menu-settings.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-menu-touch-controls.png](232558-web-touch-web-touch-webkit-tablet-menu-touch-controls.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-menu-touch-off.png](232558-web-touch-web-touch-webkit-tablet-menu-touch-off.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-menu.png](232558-web-touch-web-touch-webkit-tablet-menu.png) |
| 23:25:58 | [232558-web-touch-web-touch-webkit-tablet-slower.png](232558-web-touch-web-touch-webkit-tablet-slower.png) |
| 23:33:54 | [233354-web-web.jpg](233354-web-web.jpg) |
| 23:35:49 | [233549-h3-account-live-form.jpg](233549-h3-account-live-form.jpg) |
