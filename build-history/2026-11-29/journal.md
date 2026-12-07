# OCW build diary – day 19, 2026-11-29

62 commits (16 merges), +27761 / −1735 lines, 1529 images, 12 videos, 2 sounds.

## Commits

| Time | Commit | |
|---|---|---|
| 00:39 | `92a821ea` (merge) | Merge branch 'worktree-agent-a09e078ff5d9da480': Spec 7.28 riding line on the driving side |
| 01:51 | `3ee486e0` | Hand scenes from the side at hand height (drops, TT base bar, gravel drops); spec note on the hoods' curl (4N; 7.04) |
| 01:54 | `5082978d` (merge) | Merge branch 'neck-fix': Spec 7.29 the neck without a gap, hands round the grips, glove cuffs on the forearm |
| 01:55 | `a96eef96` (merge) | Merge branch 'worktree-agent-ae8839b536e6a2b9f': Spec 7.30 riders' faces v3 (eyes, lips, beards, sloped jaw, refitted helmet straps) |
| 01:56 | `995032ba` | Models re-exported on marge from the merged generator (neck fix + faces v3): all eight bike files (lod1 bakes the far rider) and four hand files |
| 02:46 | `cc36e81a` (merge) | Merge remote-tracking branch 'origin/main' into hair-realistic |
| 02:47 | `079a5804` | Hair spec: the heaviest look after merging main (8,822 of 9,000) |
| 05:58 | `1e912c6b` | Hair: a narrow, soft hairline of fine single hairs instead of a band of coarse dots, partings without a light seam; long hair under a helmet in a rounded fall along the neck, not a flat slab |
| 05:58 | `f5370a6d` | Hair scenes: close-ups of the hairline at the forehead and the temple |
| 06:38 | `3f39e992` (merge) | Merge branch 'hair-realistic': Spec 7.31 realistic haircuts (one scalp-fitted shell per style with a natural hairline; rider triangle budget 9,000, heaviest look 8,822) |
| 10:18 | `361ac1e6` | Fixed: the browser's first ride frames no longer stand still for 12 s (no wasm hypot in the junction shapes and road-clear checks); make test-web-world green on marge again; the world-switch test holds task results instead of racing the task pool (spec 7.32) |
| 10:19 | `d081862c` (merge) | Merge branch 'worktree-agent-a53064910edc37ee1': Spec 7.32 fixed ride-start freeze in the browser (no wasm hypot in junction shapes and road-clear checks), make test-web-world green, deterministic world-switch test |
| 14:02 | `c698eeab` | Spec 7.33: the public Fly server runs main d081862c (riding line on the driving side), live page rebuilt from the same main |
| 14:04 | `1ec68122` | Menu top page without the ride status line (spec 3.2.1, v7.34) |
| 14:05 | `08059e10` | Spec: 4N Q32 decided (a) – the glasses keep three choices, no lens row |
| 14:48 | `3bd08b58` (merge) | Merge: the menu's top page no longer shows the ride status line (v7.35) |
| 15:12 | `c2c6d550` | Echo test page: the microphone's level in dBFS with peak hold, clip lamp and voice threshold, a scrolling waveform, record and play back, and a test via the server's Echo bot with the round trip (spec 7.1.14, v7.33) |
| 15:35 | `c80b81d0` | Settings -> Heart-rate sensor in both apps: discover ANT+ and Bluetooth at once, pair one sensor (kept, reconnected at start, wins over a trainer's heart rate), forget, pair a different one (spec 3.4.2) |
| 16:13 | `0458314d` | Fly: no server bots for now, only Echo (--bots 0 --echo-bot); server rolled back to image main-9e72842f after an out-of-memory restart |
| 16:54 | `eef8af8f` | Hairline thins with age: a Hairline row on the hair page, proposed by the age per base body until picked by hand (spec 7.34, 4N Q36 (c)) |
| 16:59 | `5488a790` | Spec 11.6: a new machine category, the deploy server – role deploy never builds, tests or gets cleaned; deploy/server/ kit sets a Debian 13 machine up as public game server, art site and downloads |
| 17:23 | `05546e24` | Five face shapes in their own part files, and near riders blink (spec 7.35; 4N Q35 (b), Q33 (b)) |
| 17:24 | `b4a88029` | Hairline on the wire as field 37 (36 goes to face_shape) |
| 18:03 | `38aac048` | Fly: ride Tenerife on the route Puerto de la Cruz – Teide (OCW_ROUTE: a package route by its exact name, spaces allowed) |
| 18:12 | `d7211df4` | Releases move the tag latest: README links the latest release (0.2.7), make release-publish force-moves latest and updates that link; rule in CLAUDE.md |
| 18:31 | `a5d36aa8` | Fly: back to Liechtenstein, free ride (Tenerife ran out of memory at start even with 2 GB) |
| 18:33 | `881e93d1` (merge) | Merge remote-tracking branch 'origin/worktree-agent-a7ab62841bdf8ed39' into worktree-agent-a90e80243b1138570 |
| 18:38 | `66afa5e0` | Bluetooth trainer control: one control-point write in flight at a time, newest target wins, busy retry, lost control re-requested (spec 3.4, v7.36) |
| 18:49 | `f3f0ede4` | Fly: Liechtenstein on the route Vaduz – Malbun |
| 19:01 | `4b581549` | A trainer's measured power always counts: the power keys no longer override it – braked at 0 W, pedalling starts the ride (spec 3.2, v7.36) |
| 19:11 | `c4e4b7b2` | One start place per server, and Restart works on a server (spec 6.1, v7.36) |
| 19:27 | `c0980838` (merge) | Merge: five face shapes as part files, blinking near riders (v7.36) |
| 19:41 | `30fbeebd` (merge) | Merge: a new machine category, the deploy server – role deploy never builds, tests or gets cleaned; deploy/server/ kit, scripts/deploy-server.sh, dashboard 1.11.0 (spec 11.6, v7.37) |
| 19:41 | `8e859ce4` | A shared ride rejoins its server by itself after a lost connection (spec 6.2 Rejoin, v7.36) |
| 19:43 | `ceab3e0a` | poll_server: the inboxes as one type (clippy type_complexity) |
| 20:03 | `99480793` | Join test: the busy message names the server it still joins |
| 20:15 | `ad918156` | The first deploy server runs the Tenerife game server behind a router: HTTPS on outside port 44433, certificates by the DNS challenge (spec 11.6, v7.37) |
| 20:22 | `708e56aa` | Server: the accept path's health in the log (every new handshake, endpoint counters every minute, a self-check every 5 min) and a regression test that new riders keep being accepted |
| 20:23 | `7513a968` | A restart asked for before the first snapshot is noticed too (the own count starts at 0 with the Welcome) |
| 20:23 | `9a0ca125` | Spec 6.1: the restart regression test listed |
| 21:00 | `ec58ab31` | Rejoin: short HUD notices (at most 36 characters, one line on a phone, clear of the browser's Devices panel) |
| 21:02 | `43e8c7ea` | deploy kit: a netcup key with an API password is a legacy CCP key – sent as NC_Apikey and NC_Apikey_Legacy (acme.sh 3.1.6 reads both); ocw-acme accepts either. First Let's Encrypt certificate for ocw.newk.it, ocw-art.newk.it, ocw-files.newk.it issued by DNS-01 |
| 21:17 | `0bc2a4a8` | Desktop app stays in the foreground across its restarts (spec 3.2 Launch and restart, v7.36) |
| 21:26 | `d4770377` | Server memory: jemalloc with background thread and no THP, world switch to the same package keeps its network, memory log line (spec 11.5 Memory, v7.36) |
| 21:31 | `4e8e80b4` | Spec 7.36: the 52-minute show-mode ride ended at 98 MB |
| 22:09 | `4bc78a59` | Spec: Phase 18 Q12 on hold – no adsb.lol key for now, live aircraft stay keyless |
| 22:13 | `f9a18d16` | The deploy server is the public server: PUBLIC_JOIN_INFO = https://ocw.newk.it:44433/join.json, Fly retired (spec 11.6 Q1 (b), v7.38) |
| 22:13 | `71d0cf14` | The deploy server's voice is a LiveKit of its own with fixed keys; downloads mirrored, art later, reboots at 04:30 (spec 11.6 Q2 (b), Q3 (a), Q4 (c)/(d), Q5 (a), Q6 (b); v7.39) |
| 22:19 | `04306887` (merge) | Merge worktree-agent-a9b3987ec19797e91: BLE trainer control writes (spec 3.4, v7.39) |
| 22:20 | `2f9391ec` | Fly stopped on 2026-11-29 (not deleted): docs, spec 11.5/11.6, headers say so (spec 11.6 Q1, v7.38) |
| 22:21 | `a86e0588` | Spec: planned on-the-fly world downloads from the files site (4.7.1, v7.39) |
| 22:22 | `a6429e7c` | A photo key: P (gamepad RB) takes a photo as `screenshot` does; unicorn pin moves to B (spec 3.2.5, v7.38) |
| 22:22 | `d768e1ef` (merge) | Merge: planning – on-the-fly world downloads from the files site (spec 4.7.1, v7.40; 4.7.1 Q1–Q11 open) |
| 22:23 | `9ca8cabf` (merge) | Merge power source rule (v7.41): trainer power counts after up/down, brake released by pedalling >20 W for 1 s |
| 22:25 | `4aa99ab5` | Voice Echo rider per rider: only with the echo test on, beside its rider, seen and heard by it alone, distinct look, 2 s delay |
| 22:27 | `3ab98ffe` | README: a contents index of all chapters and sections; the VR chapter links the headset build https://newkit.github.io/OCW/xr/ at its top |
| 22:28 | `7cde903c` (merge) | Merge main into the public-server switch: spec row renumbered 7.41, Appendix C regenerated, README contents index entry, rustfmt of host_of |
| 23:02 | `0456fede` (merge) | Merge worktree-agent-a8b22edd15250bb05: automatic rejoin after a lost connection (spec 6.2 Rejoin, v7.42) |
| 23:07 | `769f6f20` | The HUD's key line names the photo key: "P: photo" on the desktop and in the browser (spec 3.2.5, v7.38) |
| 23:30 | `bfe46c00` (merge) | Merge origin/main (face shapes, blinking, v7.36) into the hairline branch; hairline now v7.37, after Grey hair with age on the hair page |
| 23:34 | `42f34e5f` | test-relaunch: the virtual trainer, Get-Process on Windows (CIM is refused over SSH) |
| 23:57 | `3825abd4` | Hair page subtitle on one line, so the panel fits Grey hair with age and Hairline |

## Builds and build servers

287 build/test runs on the build machines, 142.3 h in total, 20 failed; 1433 server samples; cargo compiled 50418 crates in 22.6 h, 81.6 h waiting for build slots.

| Machine | Runs | Hours | Cargo h | Crates | Waited h | Failed | Online |
|---|---|---|---|---|---|---|---|
| Weela | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| Win11Builder | 10 | 9.6 | 3.8 | 2517 | 2.7 | 7 | 90% |
| deploy | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 0% |
| leela | 108 | 54.0 | 14.5 | 36666 | 25.0 | 5 | 100% |
| macos | 47 | 14.3 | 2.2 | 4660 | 6.4 | 1 | 100% |
| marge | 122 | 64.4 | 2.2 | 6575 | 47.5 | 7 | 100% |
| ocw | 0 | 0.0 | 0.0 | 0 | 0.0 | 0 | 91% |

Failed runs:

- 13:59 marge: `python3 scripts/test-remote-web.py --together --url https://newkit.github.io/OCW` (exit 1, log `build-log/135949-marge-1989108.log`)
- 16:43 leela: `podman run --rm -v "$PWD:/mnt:ro,Z" -w /mnt docker.io/koalaman/shellcheck:stable` (exit 1, log `build-log/164328-leela-2519859.log`)
- 16:50 leela: `podman run --rm -v "$PWD:/mnt:ro,Z" -w /mnt docker.io/koalaman/shellcheck:stable` (exit 1, log `build-log/165030-leela-2531851.log`)
- 17:25 leela: `make check` (exit 2, log `build-log/172541-leela-2641590.log`)
- 17:38 marge: `source ~/.cargo/env; set -o pipefail; cargo fmt --all -- --check && cargo clippy` (exit 1, log `build-log/173852-marge-2666597.log`)
- 19:15 marge: `python3 deploy/server/test_deploy_server.py 2>&1 | grep -E "^(FAIL|ERROR):|^Ran|` (exit 1, log `build-log/191544-marge-2947739.log`)
- 19:51 marge: `make test-smoke && make test-web && make test-web-hr` (exit 2, log `build-log/195132-marge-3061247.log`)
- 21:41 Win11Builder: `$ProgressPreference = "SilentlyContinue"; Set-ExecutionPolicy -Scope Process Byp` (exit 1, log `build-log/214132-Win11Builder-3414745.log`)
- 21:49 Win11Builder: `$ProgressPreference = "SilentlyContinue"; Set-ExecutionPolicy -Scope Process Byp` (exit 1, log `build-log/214912-Win11Builder-3429995.log`)
- 22:13 leela: `source ~/.cargo/env 2>/dev/null; make check` (exit 2, log `build-log/221322-leela-3521590.log`)
- 22:43 Win11Builder: `cargo check -p ocw-core -p ocw-protocol -p ocw-client --target wasm32-unknown-un` (exit 1, log `build-log/224339-Win11Builder-3663167.log`)
- 22:44 Win11Builder: `cargo check -p ocw-core -p ocw-protocol -p ocw-client --target wasm32-unknown-un` (exit 1, log `build-log/224412-Win11Builder-3665522.log`)
- 23:44 leela: `target/release/ocw-bot --server marge:47800 --server-cert 83813e2cb4ef7a` (exit 1, log `build-log/234400-leela-3902546.log`)
- 23:45 marge: `target/release/ocw-bot verdict --server-stats target/mp/stats.json --processes 2` (exit 1, log `build-log/234530-marge-3905824.log`)
- 21:56 marge: `make test-smoke && make test-web` (exit 2, log `build-log/215648-marge-3447260.log`)
- 22:32 marge: `make test-web` (exit 2, log `build-log/223220-marge-3600585.log`)
- 22:44 Win11Builder: `cargo test -p ocw-client -p ocw-web -p ocw-server --lib 2>&1 | Select-String -Pa` (exit 101, log `build-log/224402-Win11Builder-3664885.log`)
- 23:47 macos: `make check` (exit 2, log `build-log/234756-macos-3911917.log`)
- 23:47 Win11Builder: `cargo clippy --workspace --all-targets -- -D warnings; if ($LASTEXITCODE -ne 0) ` (exit 1, log `build-log/234756-Win11Builder-3911944.log`)
- 22:43 Win11Builder: `cargo clippy --workspace --all-targets -- -D warnings; if ($LASTEXITCODE -ne 0) ` (exit 1, log `build-log/224344-Win11Builder-3663715.log`)

Longest runs:

- 183 min on Win11Builder: `cargo clippy --workspace --all-targets -- -D warnings; if ($LASTEXITCODE -ne 0) `
- 132 min on marge: `make test-smoke > /tmp/echo-agent-smoke.log 2>&1; echo "SMOKE-RC $?"; tail -15 /`
- 130 min on marge: `make test-smoke`
- 127 min on marge: `cargo build --release -p ocw-server -p ocw-bot`
- 127 min on marge: `make test-smoke && make test-web && make test-web-hr`

## Token usage

1.50 B tokens in 5,337 model messages (output 2.9 M, cache reads 1.46 B, cache writes 38.5 M, uncached input 12 k). Full breakdown: [tokens.json](tokens.json).

| Feature | Tokens | Output | Messages |
|---|---|---|---|
| Other | 812.1 M | 1.5 M | 2,728 |
| Multiplayer & server | 520.9 M | 1.1 M | 1,911 |
| Art project | 49.5 M | 81 k | 178 |
| Worlds & terrain | 40.2 M | 88 k | 214 |
| Build, release & infra | 27.2 M | 19 k | 45 |
| UI & menus | 15.1 M | 34 k | 116 |
| Audio & voice | 14.2 M | 17 k | 25 |
| Materials & look | 10.2 M | 20 k | 64 |
| Planning & spec | 9.5 M | 41 k | 48 |
| Riders & bikes | 4.4 M | 4 k | 8 |

| Task | Feature | Tokens | Output |
|---|---|---|---|
| agent: Opus: auto-rejoin after network drop | Other | 194.9 M | 291 k |
| agent: Opus: find ocw-server memory leak | Multiplayer & server | 127.0 M | 214 k |
| agent: Opus: server ride restart + one start | Multiplayer & server | 123.7 M | 192 k |
| agent: Opus: face shapes (Q35 b) | Other | 90.9 M | 187 k |
| agent: Opus: dedicated echo / mic test | Other | 79.4 M | 211 k |
| agent: Opus: hairline with age (Q36 c) | Other | 79.1 M | 135 k |
| agent: Opus: Tenerife server on ocw.newk.it | Multiplayer & server | 77.3 M | 158 k |
| agent: Opus: HR sensor item in Settings | Other | 70.4 M | 156 k |
| agent: Opus: Echo bot per-player, distinct, nearby | Multiplayer & server | 58.2 M | 141 k |
| agent: Opus: prepare deploy-server machine type | Multiplayer & server | 44.1 M | 204 k |
| agent: Opus: realistic haircuts | Other | 42.3 M | 38 k |
| coordination: yes, use p | Other | 37.7 M | 22 k |
| agent: Opus: fix test-web-world + flaky test | Worlds & terrain | 37.2 M | 85 k |
| agent: Opus: app stays in foreground | Other | 32.0 M | 87 k |
| agent: Opus: day 18 video + README | Art project | 29.6 M | 65 k |
| coordination: mask the name <brand> ( as "<brand>") | Other | 20.5 M | 22 k |
| agent: Opus: make ocw.newk.it the public server | Multiplayer & server | 20.5 M | 62 k |
| coordination: fyi, there are unused build capacities on mac and windows | Build, release & infra | 17.5 M | 9 k |
| agent: Opus: P key takes a photo | Other | 16.3 M | 43 k |
| agent: Opus: trainer power after key braking | Other | 12.6 M | 50 k |
| coordination: is there a timeout or something blociking the rejoin on the server? after i was … | Multiplayer & server | 12.4 M | 12 k |
| coordination: create a tag to the latest release and link it in the readme. make it a rule to … | Art project | 10.9 M | 11 k |
| agent: Opus: BLE trainer command queue | Other | 10.6 M | 67 k |
| coordination: whats the status on ocw.newk.it? | Other | 10.0 M | 4 k |
| agent: Opus: merge neck/hands + faces | Other | 10.0 M | 28 k |
| coordination: the lights in a tunnel should be centered over the road or centerd over lanes. | Materials & look | 9.3 M | 18 k |
| coordination: no, stop fly.io server completely and switch to ocw.newk.it. | Multiplayer & server | 9.1 M | 5 k |
| coordination: In menu -> Settings add an item for the HR sensor. Make sure there is a discover… | UI & menus | 8.6 M | 13 k |
| coordination: update the readme. add an index. make sure this link is in the VR chapter: https… | Art project | 8.5 M | 4 k |
| agent: Opus: finish hands on neck-fix branch | Other | 7.6 M | 12 k |
| coordination: i added an ocw.newk.it deploy machine to machine.toml. see if you can reach the … | Audio & voice | 7.0 M | 9 k |
| coordination: recreated netcup credentials with a password this time, retry | Other | 6.7 M | 4 k |
| coordination: dns records are created | Other | 6.2 M | 4 k |
| agent: Opus: merge rejoin + net check | Other | 5.2 M | 17 k |
| agent: Opus: remove status line from menu | UI & menus | 5.0 M | 15 k |
| agent: Opus: plan in-app map download | Planning & spec | 5.0 M | 37 k |
| coordination: how much do the videos require on LFS? | Other | 4.8 M | 4 k |
| coordination: is there a hotkey for taking a photo? | Other | 4.8 M | 2 k |
| coordination: i see 2026-11-29T19:14:41.295147Z WARN ocw_desktop::ride::join: join failed: no … | Multiplayer & server | 4.6 M | 5 k |
| agent: Opus: merge trainer power fix | Other | 4.6 M | 19 k |

## CO2 footprint (estimate)

**≈ 33 kg CO2e (4.3–208)** – about as much as 1,550 party balloons of pure CO2. 86 kWh (17–462). An estimate with its range (low and high factors together), factors version `2026-12-07.1` (co2.toml, ART-PROJECT 2.4.1).

| Part | kWh | kg CO2e | Range (kg) |
|---|---|---|---|
| Model work (tokens) | 82 | 31 | 3.6–205 |
| Build machines and coordinator | 4.1 | 1.4 | 0.75–2.8 |
| **Total** | 86 | 33 | 4.3–208 |

| Machine | Hours | kWh | kg CO2e |
|---|---|---|---|
| Win11Builder | 4.8 busy | 0.62 | 0.21 |
| deb | 24.0 (all day) | 0.60 | 0.21 |
| leela | 13.6 busy | 1.0 | 0.35 |
| macos | 4.9 busy | 0.15 | 0.050 |
| marge | 11.7 busy | 1.8 | 0.61 |

| Feature | kg CO2e (model work) |
|---|---|
| Other | 18 (2.3–114) |
| Multiplayer & server | 10 (1.0–69) |
| Art project | 0.86 (0.059–6.2) |
| Worlds & terrain | 0.72 (0.055–5.1) |
| Build, release & infra | 0.49 (0.038–3.5) |
| UI & menus | 0.33 (0.041–2.1) |
| Audio & voice | 0.23 (0.012–1.7) |
| Materials & look | 0.22 (0.025–1.4) |
| Planning & spec | 0.20 (0.022–1.3) |
| Riders & bikes | 0.071 (0.004–0.54) |

## Prompts

80 prompts (full text: [prompts.md](prompts.md)).

| Time | Prompt |
|---|---|
| 04:34 | mask the name <brand> ( as "<brand>") |
| 13:33 | yes, deploy to fly. |
| 13:34 | rebuild live page |
| 13:48 | create a dedicated echo test. show the microphone input levels and amplitude when spoken. |
| 13:59 | In menu -> Settings add an item for the HR sensor. Make sure there is a discover and pairing entry. Make sure ANT and Bluetooth sensors are  |
| 14:17 | how much do the videos require on LFS? |
| 15:14 | prepare for a new category of machine: deploy server. I will give you ssh access to a debian machine where we will host an ocw-server, the a |
| 15:15 | also maps and releases could go there |
| 15:16 | whats eating win11builserver cpu cycles? it should be more or less idle |
| 15:23 | i see that 90% of the CPU time is allocated to SSH. can you see the many sshd processes? |
| 15:23 | add the config for the deploy machine also to machine.toml using the new role. add a default example. |
| 15:24 | make sure using a non standard ssh port for the deploy machine works. |
| 15:48 | what gpu does leela habe? |
| 16:05 | the https://ocw-server.fly.dev/ server seems down? |
| 16:08 | why does the marge kiosk restart all the time? |
| 16:09 | Roll back now to the previous version, which ran stable. The bots then ride the old line again until the fix is deployed. It's quick, and co |
| 16:09 | and remove the bots for now |
| 16:12 | on fly.io start all the rides at the same place |
| 16:16 | is the fly.io server allowing the required pots? i get this error on the client when i try to join  2026-11-29T15:15:04.154516Z  INFO ocw_de |
| 16:17 | i disabled the kios on marge manually fyi |
| 16:18 | 2026-11-29T15:17:42.640516Z  WARN ocw_desktop::ride::join: join failed: no answer from the server within 10 s (is it running, is UDP open on |
| 16:26 | it works now |
| 16:26 | restarting a ride does not work |
| 16:33 | stop redeploying ocw-server on fly.io for now. i am doing a testride |
| 16:37 | now it failes again connecting to fly.io server:  2026-11-29T15:17:42.640516Z  WARN ocw_desktop::ride::join: join failed: no answer from the |
| 16:39 | stop the echo test agent, not needed anymore |
| 16:41 | something see ms flaky |
| 16:41 | 2026-11-29T15:41:13.586361Z ERROR livekit::rtc_engine: restarting connection... attempt: 1 2026-11-29T15:41:13.591036Z  WARN livekit_signali |
| 16:50 | yes, start those fixes. |
| 16:51 | another thing that needs to be fixed is that once the cursor keys are used to accelerate and break, the trainer does not work properly. when |
| 16:52 | when launching the app, stay open in foreground, do not fork in background |
| 16:52 | is there a timeout or something blociking the rejoin on the server? after i was in successfuly, i cannot reconnect. |
| 17:42 | restart fly.io with hosting teneriffa with route from santa cruz to teide at noon 12:00 |
| 17:48 | is the artwork locally still safe? |
| 17:49 | create a tag to the latest release and link it in the readme. make it a rule to always update latest when releasing |
| 18:03 | what is the link to then join the tenrife ride? is there a discover mode to find all rides/routes on OCW server? can OCW server host multipl |
| 18:09 | i added an ocw.newk.it deploy machine to machine.toml. see if you can reach the machine. create a list of ports you need to be forwarded for |
| 18:18 | okay, i allow all the ports, but we cannot use 443 on the firewall, i use 44433 and do portforwarding to 443. all ports should be open now,  |
| 18:18 | whats the bootstrap user for? |
| 18:19 | we dont need bootstrap. use the user user. you hav sudo there |
| 18:21 | yes, use the 1TB disk for /srv. umount and delete the LV /dev/ocw-vg/srv. redestribute its space to os root and /var in a sensible way. |
| 18:25 | The domains: is the game server ocw.newk.it on port 44433? Should the diary site and downloads use the same name, or separate subdomains? An |
| 18:27 | i suggest ocw-art.newk.it and ocw-files.newk.it |
| 18:28 | do the disk as you suggested. |
| 18:30 | dns records are created |
| 18:31 | okay, switch fly back to lichtenstein. try deploying the teneriffa server on ocw.newk.it |
| 18:33 | install this locale de_DE.UTF-8 on ocw.newk.it |
| 18:34 | i cannot provide port 80 for ocw.newk.it for LE . is there another way? |
| 18:38 | i've added the netcup secrets to that file. note that there is a new password less key format now. try that and if it does not work i could  |
| 18:41 | deploy the BT trainer fixed version to /var/tmp/ocw onm marge |
| 18:47 | can the fly.io server host a ride in lichtenstein at noon that goes through the mountains? |
| 18:48 | yes, do 1 now. explain how to change the hosted ride. |
| 18:50 | how to change the time of day? |
| 18:53 | can you check that the voice server is running on fly? |
| 18:57 | whats inconsistent: the voice bot is always there, no matter if voice echo test is disabled in the settings. voice bot should not be there i |
| 18:59 | joining the voice server on marge seems not to work, or is this a normal join? can you make to log clearer whats from the voice and whats fr |
| 18:59 | make the default delay for echo bot 2 seconds. |
| 19:01 | is there a ping kind of status check via udp to the game server? |
| 19:01 | yes |
| 19:03 | yes |
| 19:03 | whats the status on ocw.newk.it? |
| 20:10 | is there a way to teleport to another rider |
| 20:11 | has the fly server crashed? |
| 20:12 | Quiet Spinner is my buddy. I disabled echo, most probably its gone bc of that. |
| 20:15 | i see 2026-11-29T19:14:41.295147Z  WARN ocw_desktop::ride::join: join failed: no answer from the server within 10 s (is it running, is UDP o |
| 20:21 | 2026-11-29T19:14:41.295147Z  WARN ocw_desktop::ride::join: join failed: no answer from the server within 10 s (is it running, is UDP open on |
| 20:31 | something is odd with the new server and port 44433: 2026-11-29T19:31:09.048260Z  INFO livekit_signaling::signal_stream: connecting to wss:/ |
| 20:32 | nothing is listeing on 443 on ocw.newk.it |
| 20:37 | recreated netcup credentials with a password this time, retry |
| 20:38 | but its not a legacy api key. would you like a legacy one? |
| 20:40 | okay, legacy api key updated |
| 20:43 | is there a hotkey for taking a photo? |
| 20:51 | yes, use p |
| 22:14 | planning: add on the fly map downloading from ocw-files.newk.it |
| 22:16 | watch the new server 7 days, ask me before the move |
| 22:17 | whats the Fly deploy and 1 GB qestion? |
| 22:18 | can we run a VR test wirelessly on the headset? |
| 22:19 | no, stop fly.io server completely and switch to ocw.newk.it. |
| 22:26 | update the readme. add an index. make sure this link is in the VR chapter: https://newkit.github.io/OCW/xr/ |
| 22:43 | fyi, there are unused build capacities on mac and windows |

## Features

15 spec versions added, 12 landed by a merge; 3 deploys, 0 releases.

| Spec | Feature | Landed | Check (marge) |
|---|---|---|---|
| 7.28 | Riders ride on the driving side | 00:39 `92a821ea` (merge) | ok at 00:40 (commit) |
| 7.29 | Fixed: the neck no longer comes off the jersey | 01:54 `5082978d` (merge) | – |
| 7.30 | Riders' faces rebuilt to read as real up close | 01:55 `a96eef96` (merge) | – |
| 7.31 | Riders' haircuts rebuilt to look real | 06:38 `3f39e992` (merge) | ok at 09:46 (commit) |
| 7.32 | Fixed: the browser's first ride frames no longer stand still for 12 s | 10:19 `d081862c` (merge) | ok at 15:34 (commit) |
| 7.33 | The public Fly server runs main d081862c | 14:02 `c698eeab` | – |
| 7.34 | The glasses keep three choices | 14:05 `08059e10` | – |
| 7.35 | The menu's top page no longer shows the ride status line under its title | 14:48 `3bd08b58` (merge) | ok at 15:19 (commit) |
| 7.36 | Riders choose one of five face shapes | 19:27 `c0980838` (merge) | – |
| 7.37 | A new machine category, the deploy server | 19:41 `30fbeebd` (merge) | ok at 20:57 (commit) |
| 7.38 | No adsb.lol key for the game server for now | 22:09 `4bc78a59` | – |
| 7.39 | Bluetooth trainer control | 22:19 `04306887` (merge) | – |
| 7.40 | Planned: on-the-fly world downloads | 22:22 `d768e1ef` (merge) | – |
| 7.41 | A trainer's measured power always counts | 22:23 `9ca8cabf` (merge) | – |
| 7.42 | A shared ride rejoins its server by itself after a lost connection | 23:02 `0456fede` (merge) | ok at 23:02 (commit) |

Deploys:

- 18:41 marge: `66afa5e0` (ok)
- 19:40 marge: `66afa5e0` (ok)
- 22:41 marge: `9ca8cabf` (ok)

## Agent jobs

39 jobs (coordinator log agents.jsonl).

| Task | Branch | Start | End | Status | Interrupted | Merged |
|---|---|---|---|---|---|---|
| Riding line: middle of the right lane, off centre on narrow roads | a09e078f | 00:01 | 01:22 | merged |  |  |
| Merge: tunnel lights onto main | ad9ed431 | 00:38 | 00:38 | merged |  |  |
| Tunnel lights centred over the road or the lanes | a9619aaa | 00:38 | 00:38 | merged |  |  |
| Merge: riding line onto main | ab7a6a6f | 00:38 | 01:22 | merged |  |  |
| Diary: day 18 video and README | ac6f33b0 | 01:15 | 01:15 | merged |  |  |
| Riders: hands and grip, glove cuffs, far hand (continued on Opus 5.5) | aaf534cc | 01:52 | 02:45 | merged |  |  |
| Merge: neck/hands and faces onto main, bike files re-exported | abb320dd | 01:53 | 02:45 | merged |  |  |
| Riders: realistic eyes, lips and beards (continued on Opus 5.5) | aece5539 | 02:45 | 02:45 | merged |  |  |
| Riders: realistic haircuts | aecced7f | 05:52 | 07:21 | merged |  |  |
| Merge: haircuts onto main | ad85f958 | 06:38 | 07:21 | merged |  |  |
| Tests: browser world test on marge, flaky world-switch test | a5306491 | 08:50 | 11:01 | merged |  |  |
| Merge: test fixes (ride-start freeze, world-switch test) | aa07f859 | 10:19 | 11:01 | merged |  |  |
| Fly: deploy main (riding line for the bots) | a49cac84 | 13:34 | 14:02 | merged |  |  |
| Voice: dedicated echo test with mic level and waveform | aee8badc | 13:49 |  | started |  |  |
| Settings: heart-rate sensor with discover and pairing (ANT+ and Bluetooth) | abeb9f3e | 14:00 | 16:29 | reported |  |  |
| Menu: remove the ride status line from the top menu | ade5aa63 | 14:01 | 16:05 | merged |  |  |
| Riders: hairline with age (4N Q36 c) | a3a5b9a5 | 14:03 |  | started |  |  |
| Riders: face shapes as part files (4N Q35 b) | a9057adc | 14:04 | 19:31 | merged |  |  |
| Merge: menu status line removal | acee4c17 | 14:47 | 16:05 | merged |  |  |
| Deploy server: new machine role, self-hosted kit (ocw-server, art, worlds, releases) | a7ab6284 | 15:15 | 20:12 | merged |  |  |
| Fly: ocw-server out of memory after 2.5 h – find and fix | a0624643 | 16:06 | 21:32 | reported |  |  |
| Server rides: one start place, restart on a server | a415e697 | 16:29 | 21:54 | reported |  |  |
| Merge: heart-rate sensor page | aa8ebce0 | 16:29 |  | started |  |  |
| Bluetooth trainer: one control write at a time, newest wins | a9b3987e | 16:50 | 22:23 | merged |  |  |
| Multiplayer: rejoin a server automatically after a network drop | a8b22edd | 16:50 | 23:00 | reported |  |  |
| Controls: trainer power wins after key braking | aca34b6a | 16:51 | 22:41 | merged |  |  |
| Desktop: stay in the foreground at launch and restart | aa98bd76 | 16:52 |  | started |  |  |
| Merge: deploy-server kit | aaad2200 | 17:00 | 20:12 | merged |  |  |
| Merge: face shapes and blinking | a236070a | 17:24 | 19:31 | merged |  |  |
| Deploy server: set up ocw, Tenerife server | a90e8024 | 18:32 | 20:19 | reported |  |  |
| Merge: Bluetooth trainer write fix | aa262060 | 18:39 | 22:23 | merged |  |  |
| Voice: Echo only for riders with the echo test, distinct look, rides beside its owner | ae45733f | 18:58 |  | started |  |  |
| Merge: trainer power after key braking | ac53cdf8 | 19:02 | 22:41 | merged |  |  |
| Controls: P takes a photo | a8d6b3b5 | 20:51 |  | started |  |  |
| Merge: ocw-server memory fix | a8e264bd | 21:32 |  | started |  |  |
| Merge: server start place and restart | a91df423 | 21:54 |  | started |  |  |
| Public server moves to ocw (11.6 Q1 b) | abac871c | 22:04 |  | started |  |  |
| Planning: on-the-fly world download from ocw-files.newk.it | abc95b36 | 22:14 | 22:22 | merged |  |  |
| Merge: rejoin after a lost connection, net check | a7086656 | 23:00 |  | started |  |  |

## Incidents

72 collected (disk-full 1, janitor-delete 58, machine-offline 6, machine-online 4, runs-failed 1, unit-failed 2), 0 with root-cause notes ([incidents.md](incidents.md)).

| Time | Kind | Machine | What |
|---|---|---|---|
| 00:00 | machine-offline | Weela | Weela unreachable (no route to host) |
| 00:05 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 00:38 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9619aaa1d682d342/target (9.4 GB) |
| 00:38 | janitor-delete | leela | janitor delete OCW-worktree-agent-a9619aaa1d682d342/target (43.2 GB) |
| 00:38 | janitor-delete | marge | janitor delete OCW-merge-lamps/target (7.6 GB) |
| 00:38 | janitor-delete | leela | janitor delete OCW-merge-lamps/target (35.7 GB) |
| 01:21 | janitor-delete | macos | janitor delete OCW-worktree-agent-a09e078ff5d9da480/target (0.8 GB) |
| 01:21 | janitor-delete | marge | janitor delete OCW-worktree-agent-a09e078ff5d9da480/target (9.8 GB) |
| 01:21 | janitor-delete | leela | janitor delete OCW-worktree-agent-a09e078ff5d9da480/target (43.0 GB) |
| 01:21 | janitor-delete | macos | janitor delete OCW-merge-line/target (0.8 GB) |
| 01:21 | janitor-delete | marge | janitor delete OCW-merge-line/target (8.9 GB) |
| 01:21 | janitor-delete | leela | janitor delete OCW-merge-line/target (36.6 GB) |
| 01:51 | janitor-delete | marge | janitor delete OCW-handv2-before/target (7.5 GB) |
| 02:44 | janitor-delete | marge | janitor delete OCW-worktree-agent-ae8839b536e6a2b9f/target (37.5 GB) |
| 02:44 | janitor-delete | leela | janitor delete OCW-worktree-agent-ae8839b536e6a2b9f/target (45.4 GB) |
| 02:45 | janitor-delete | macos | janitor delete OCW-worktree-agent-ae8839b536e6a2b9f/target (60.1 GB) |
| 02:45 | janitor-delete | marge | janitor delete OCW-merge-riders/target (8.3 GB) |
| 02:45 | janitor-delete | leela | janitor delete OCW-merge-riders/target (36.4 GB) |
| 07:19 | janitor-delete | macos | janitor delete OCW-hair-realistic/target (0.3 GB) |
| 07:19 | janitor-delete | marge | janitor delete OCW-hair-realistic/target (10.4 GB) |
| 07:19 | janitor-delete | leela | janitor delete OCW-hair-realistic/target (50.4 GB) |
| 07:19 | janitor-delete | marge | janitor delete OCW-merge-hair/target (7.9 GB) |
| 07:19 | janitor-delete | leela | janitor delete OCW-merge-hair/target (36.0 GB) |
| 11:01 | janitor-delete | marge | janitor delete OCW-worktree-agent-a53064910edc37ee1/target (5.9 GB) |
| 11:01 | janitor-delete | leela | janitor delete OCW-worktree-agent-a53064910edc37ee1/target (46.3 GB) |
| 11:01 | janitor-delete | marge | janitor delete OCW-merge-tests/target (13.1 GB) |
| 11:01 | janitor-delete | leela | janitor delete OCW-merge-tests/target (36.0 GB) |
| 15:27 | machine-offline | Win11Builder | Win11Builder unreachable (ssh error) |
| 15:35 | machine-offline | deploy | deploy unreachable (unknown host) |
| 16:01 | janitor-delete | marge | janitor delete OCW-worktree-agent-ade5aa633033c62f5/target (12.9 GB) |
| 16:01 | janitor-delete | leela | janitor delete OCW-worktree-agent-ade5aa633033c62f5/target (36.0 GB) |
| 16:01 | janitor-delete | marge | janitor delete OCW-merge-menu/target (12.2 GB) |
| 16:01 | janitor-delete | leela | janitor delete OCW-merge-menu/target (36.0 GB) |
| 16:07 | unit-failed | deb | ocw-art-collect.service failed (exit-code) |
| 17:46 | machine-online | Win11Builder | Win11Builder back online |
| 17:55 | machine-offline | ocw | ocw unreachable (host key mismatch) |
| 17:58 | janitor-delete | leela | janitor delete OCW-merge-newkit-bike/target (1.4 GB) |
| 17:58 | janitor-delete | leela | janitor delete OCW/target (6.9 GB) |
| 18:02 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 18:03 | machine-online | Win11Builder | Win11Builder back online |
| 18:18 | machine-online | ocw | ocw back online |
| 18:59 | janitor-delete | leela | janitor delete OCW/target (0.8 GB) |
| 19:09 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9d68cfe8d9f4be51/target (16.5 GB) |
| 19:09 | janitor-delete | macos | janitor delete OCW-worktree-agent-a5253d313ebe20123/target (7.3 GB) |
| 19:30 | janitor-delete | marge | janitor delete OCW-merge-faces/target (7.9 GB) |
| 19:30 | janitor-delete | leela | janitor delete OCW-merge-faces/target (36.1 GB) |
| 19:30 | janitor-delete | marge | janitor delete OCW-worktree-agent-a9057adc2cb2694cd/target (9.6 GB) |
| 19:30 | janitor-delete | macos | janitor delete OCW-worktree-agent-a9057adc2cb2694cd/target (1.5 GB) |
| 19:30 | janitor-delete | leela | janitor delete OCW-worktree-agent-a9057adc2cb2694cd/target (46.8 GB) |
| 19:59 | janitor-delete | leela | janitor delete OCW-worktree-agent-a635a78a2503edd00/target (3.6 GB) |
| 19:59 | janitor-delete | leela | janitor delete OCW-worktree-agent-a4e4e506f8222d638/target (47.2 GB) |
| 20:09 | janitor-delete | macos | janitor delete OCW-rhine-scene/target (7.0 GB) |
| 20:11 | janitor-delete | leela | janitor delete OCW-worktree-agent-a7ab62841bdf8ed39/target (36.0 GB) |
| 20:11 | janitor-delete | marge | janitor delete OCW-merge-deploy/target (7.2 GB) |
| 20:11 | janitor-delete | leela | janitor delete OCW-merge-deploy/target (36.0 GB) |
| 20:59 | janitor-delete | leela | janitor delete OCW-worktree-agent-a9d68cfe8d9f4be51/target (52.9 GB) |
| 21:04 | machine-offline | Win11Builder | Win11Builder unreachable (timeout) |
| 21:07 | machine-online | Win11Builder | Win11Builder back online |
| 21:30 | janitor-delete | marge | janitor delete OCW/target (1.5 GB) |
| 21:59 | janitor-delete | leela | janitor delete OCW-worktree-agent-a5253d313ebe20123/target (43.4 GB) |

## Media

| Time | File |
|---|---|
| 00:46:44 | [004644-92a821ea-shot-ocw.jpg](004644-92a821ea-shot-ocw.jpg) |
| 00:46:54 | [004654-92a821ea-shot-wayland-ocw-wayland.jpg](004654-92a821ea-shot-wayland-ocw-wayland.jpg) |
| 00:47:07 | [004707-92a821ea-shot-wayland-line-twolane-chase.jpg](004707-92a821ea-shot-wayland-line-twolane-chase.jpg) |
| 00:47:53 | [004753-92a821ea-shot-wayland-line-twolane-above.jpg](004753-92a821ea-shot-wayland-line-twolane-above.jpg) |
| 00:48:22 | [004822-92a821ea-shot-wayland-line-narrow-chase.jpg](004822-92a821ea-shot-wayland-line-narrow-chase.jpg) |
| 00:48:51 | [004851-92a821ea-shot-wayland-line-narrow-above.jpg](004851-92a821ea-shot-wayland-line-narrow-above.jpg) |
| 00:49:34 | [004934-92a821ea-shot-wayland-line-oneway-chase.jpg](004934-92a821ea-shot-wayland-line-oneway-chase.jpg) |
| 00:50:18 | [005018-92a821ea-shot-wayland-line-oneway-above.jpg](005018-92a821ea-shot-wayland-line-oneway-above.jpg) |
| 00:52:06 | [005206-92a821ea-video-wayland-line-overtake-traffic.jpg](005206-92a821ea-video-wayland-line-overtake-traffic.jpg) |
| 00:52:06 | [005206-92a821ea-video-wayland-line-overtake-traffic.mp4](005206-92a821ea-video-wayland-line-overtake-traffic.mp4) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-gravel-drops-out.jpg](014926-hand-fix-v2-after-handfix-gravel-drops-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-gravel-drops-top.jpg](014926-hand-fix-v2-after-handfix-gravel-drops-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-gravel-hoods-out.jpg](014926-hand-fix-v2-after-handfix-gravel-hoods-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-gravel-hoods-top.jpg](014926-hand-fix-v2-after-handfix-gravel-hoods-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-mtb-grips-out.jpg](014926-hand-fix-v2-after-handfix-mtb-grips-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-mtb-grips-top.jpg](014926-hand-fix-v2-after-handfix-mtb-grips-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-drops-out.jpg](014926-hand-fix-v2-after-handfix-road-drops-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-drops-top.jpg](014926-hand-fix-v2-after-handfix-road-drops-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-handshake-out.jpg](014926-hand-fix-v2-after-handfix-road-handshake-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-handshake-top.jpg](014926-hand-fix-v2-after-handfix-road-handshake-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-hoods-out.jpg](014926-hand-fix-v2-after-handfix-road-hoods-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-hoods-top.jpg](014926-hand-fix-v2-after-handfix-road-hoods-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-tops-out.jpg](014926-hand-fix-v2-after-handfix-road-tops-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-road-tops-top.jpg](014926-hand-fix-v2-after-handfix-road-tops-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-tt-basebar-out.jpg](014926-hand-fix-v2-after-handfix-tt-basebar-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-tt-basebar-top.jpg](014926-hand-fix-v2-after-handfix-tt-basebar-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-tt-extensions-out.jpg](014926-hand-fix-v2-after-handfix-tt-extensions-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handfix-tt-extensions-top.jpg](014926-hand-fix-v2-after-handfix-tt-extensions-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-cuff-full-drops-top.jpg](014926-hand-fix-v2-after-handv2-cuff-full-drops-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-cuff-full-hoods.jpg](014926-hand-fix-v2-after-handv2-cuff-full-hoods.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-cuff-winter-drops.jpg](014926-hand-fix-v2-after-handv2-cuff-winter-drops.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-cuff-winter-hoods-top.jpg](014926-hand-fix-v2-after-handv2-cuff-winter-hoods-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-mtb-far-out.jpg](014926-hand-fix-v2-after-handv2-mtb-far-out.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-mtb-far-top.jpg](014926-hand-fix-v2-after-handv2-mtb-far-top.jpg) |
| 01:49:26 | [014926-hand-fix-v2-after-handv2-tt-extensions-top.jpg](014926-hand-fix-v2-after-handv2-tt-extensions-top.jpg) |
| 01:49:27 | [014927-hand-fix-v2-before-handv2-cuff-full-hoods.jpg](014927-hand-fix-v2-before-handv2-cuff-full-hoods.jpg) |
| 01:49:27 | [014927-hand-fix-v2-before-handv2-cuff-winter-drops.jpg](014927-hand-fix-v2-before-handv2-cuff-winter-drops.jpg) |
| 01:50:17 | [015017-86ef76f6-dirty-shot-wayland-handv2-road-drops-side.jpg](015017-86ef76f6-dirty-shot-wayland-handv2-road-drops-side.jpg) |
| 01:50:28 | [015028-86ef76f6-dirty-shot-wayland-handv2-tt-basebar-side.jpg](015028-86ef76f6-dirty-shot-wayland-handv2-tt-basebar-side.jpg) |
| 01:50:38 | [015038-86ef76f6-dirty-shot-wayland-handv2-gravel-drops-side.jpg](015038-86ef76f6-dirty-shot-wayland-handv2-gravel-drops-side.jpg) |
| 01:51:37 | [015137-hand-fix-v2-before-handv2-gravel-drops-side.jpg](015137-hand-fix-v2-before-handv2-gravel-drops-side.jpg) |
| 01:51:37 | [015137-hand-fix-v2-before-handv2-road-drops-side.jpg](015137-hand-fix-v2-before-handv2-road-drops-side.jpg) |
| 01:51:37 | [015137-hand-fix-v2-before-handv2-tt-basebar-side.jpg](015137-hand-fix-v2-before-handv2-tt-basebar-side.jpg) |
| 02:04:22 | [020422-merge-riders-2026-11-29-995032ba-shot-ocw.jpg](020422-merge-riders-2026-11-29-995032ba-shot-ocw.jpg) |
| 02:04:31 | [020431-merge-riders-2026-11-29-995032ba-shot-wayland-ocw-wayland.jpg](020431-merge-riders-2026-11-29-995032ba-shot-wayland-ocw-wayland.jpg) |
| 02:05:18 | [020518-merge-riders-2026-11-29-995032ba-shot-wayland-neck-pos-hoods-side.jpg](020518-merge-riders-2026-11-29-995032ba-shot-wayland-neck-pos-hoods-side.jpg) |
| 02:05:30 | [020530-merge-riders-2026-11-29-995032ba-shot-wayland-neck-pos-aero-front.jpg](020530-merge-riders-2026-11-29-995032ba-shot-wayland-neck-pos-aero-front.jpg) |
| 02:05:40 | [020540-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-cuff-full-hoods.jpg](020540-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-cuff-full-hoods.jpg) |
| 02:05:50 | [020550-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-mtb-far-out.jpg](020550-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-mtb-far-out.jpg) |
| 02:06:00 | [020600-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-road-drops-side.jpg](020600-merge-riders-2026-11-29-995032ba-shot-wayland-handv2-road-drops-side.jpg) |
| 02:06:11 | [020611-merge-riders-2026-11-29-995032ba-shot-wayland-face-b-threeq.jpg](020611-merge-riders-2026-11-29-995032ba-shot-wayland-face-b-threeq.jpg) |
| 02:06:21 | [020621-merge-riders-2026-11-29-995032ba-shot-wayland-face-e-side.jpg](020621-merge-riders-2026-11-29-995032ba-shot-wayland-face-e-side.jpg) |
| 02:06:31 | [020631-merge-riders-2026-11-29-995032ba-shot-wayland-face-v3-helmet-road.jpg](020631-merge-riders-2026-11-29-995032ba-shot-wayland-face-v3-helmet-road.jpg) |
| 02:06:41 | [020641-merge-riders-2026-11-29-995032ba-shot-wayland-face-v3-helmet-tt.jpg](020641-merge-riders-2026-11-29-995032ba-shot-wayland-face-v3-helmet-tt.jpg) |
| 05:55:59 | [055559-hair-2026-11-29-v4-long-helmet-front.jpg](055559-hair-2026-11-29-v4-long-helmet-front.jpg) |
| 05:55:59 | [055559-hair-2026-11-29-v4-long-helmet-side.jpg](055559-hair-2026-11-29-v4-long-helmet-side.jpg) |
| 05:55:59 | [055559-hair-2026-11-29-v4-long-helmet-threeq.jpg](055559-hair-2026-11-29-v4-long-helmet-threeq.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-bare-front.jpg](055600-hair-2026-11-29-v4-long-bare-front.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-bare-side.jpg](055600-hair-2026-11-29-v4-long-bare-side.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-bare-threeq.jpg](055600-hair-2026-11-29-v4-long-bare-threeq.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-curly-helmet-back.jpg](055600-hair-2026-11-29-v4-long-curly-helmet-back.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-curly-helmet-front.jpg](055600-hair-2026-11-29-v4-long-curly-helmet-front.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-curly-helmet-side.jpg](055600-hair-2026-11-29-v4-long-curly-helmet-side.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-curly-helmet-threeq.jpg](055600-hair-2026-11-29-v4-long-curly-helmet-threeq.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-helmet-back.jpg](055600-hair-2026-11-29-v4-long-helmet-back.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-helmets-aero-road.jpg](055600-hair-2026-11-29-v4-long-helmets-aero-road.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-helmets-light.jpg](055600-hair-2026-11-29-v4-long-helmets-light.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-helmets-road.jpg](055600-hair-2026-11-29-v4-long-helmets-road.jpg) |
| 05:56:00 | [055600-hair-2026-11-29-v4-long-helmets-tt.jpg](055600-hair-2026-11-29-v4-long-helmets-tt.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-bare-front.jpg](055601-hair-2026-11-29-v4-long-curly-bare-front.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-bare-side.jpg](055601-hair-2026-11-29-v4-long-curly-bare-side.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-bare-threeq.jpg](055601-hair-2026-11-29-v4-long-curly-bare-threeq.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-helmets-aero-road.jpg](055601-hair-2026-11-29-v4-long-curly-helmets-aero-road.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-helmets-light.jpg](055601-hair-2026-11-29-v4-long-curly-helmets-light.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-helmets-road.jpg](055601-hair-2026-11-29-v4-long-curly-helmets-road.jpg) |
| 05:56:01 | [055601-hair-2026-11-29-v4-long-curly-helmets-tt.jpg](055601-hair-2026-11-29-v4-long-curly-helmets-tt.jpg) |
| 05:56:28 | [055628-hair-2026-11-29-v5-long-helmet-front.jpg](055628-hair-2026-11-29-v5-long-helmet-front.jpg) |
| 05:56:28 | [055628-hair-2026-11-29-v5-long-helmet-threeq.jpg](055628-hair-2026-11-29-v5-long-helmet-threeq.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmet-back.jpg](055629-hair-2026-11-29-v5-long-helmet-back.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmet-side.jpg](055629-hair-2026-11-29-v5-long-helmet-side.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmets-aero-road.jpg](055629-hair-2026-11-29-v5-long-helmets-aero-road.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmets-light.jpg](055629-hair-2026-11-29-v5-long-helmets-light.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmets-road.jpg](055629-hair-2026-11-29-v5-long-helmets-road.jpg) |
| 05:56:29 | [055629-hair-2026-11-29-v5-long-helmets-tt.jpg](055629-hair-2026-11-29-v5-long-helmets-tt.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmet-back.jpg](055635-hair-2026-11-29-v5-mid-length-helmet-back.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmet-front.jpg](055635-hair-2026-11-29-v5-mid-length-helmet-front.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmet-side.jpg](055635-hair-2026-11-29-v5-mid-length-helmet-side.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmet-threeq.jpg](055635-hair-2026-11-29-v5-mid-length-helmet-threeq.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmets-aero-road.jpg](055635-hair-2026-11-29-v5-mid-length-helmets-aero-road.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmets-light.jpg](055635-hair-2026-11-29-v5-mid-length-helmets-light.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmets-road.jpg](055635-hair-2026-11-29-v5-mid-length-helmets-road.jpg) |
| 05:56:35 | [055635-hair-2026-11-29-v5-mid-length-helmets-tt.jpg](055635-hair-2026-11-29-v5-mid-length-helmets-tt.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmet-back.jpg](055636-hair-2026-11-29-v5-long-curly-helmet-back.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmet-front.jpg](055636-hair-2026-11-29-v5-long-curly-helmet-front.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmet-side.jpg](055636-hair-2026-11-29-v5-long-curly-helmet-side.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmet-threeq.jpg](055636-hair-2026-11-29-v5-long-curly-helmet-threeq.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmets-aero-road.jpg](055636-hair-2026-11-29-v5-long-curly-helmets-aero-road.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmets-light.jpg](055636-hair-2026-11-29-v5-long-curly-helmets-light.jpg) |
| 05:56:36 | [055636-hair-2026-11-29-v5-long-curly-helmets-road.jpg](055636-hair-2026-11-29-v5-long-curly-helmets-road.jpg) |
| 05:56:37 | [055637-hair-2026-11-29-v5-long-curly-helmets-tt.jpg](055637-hair-2026-11-29-v5-long-curly-helmets-tt.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-afro-back.jpg](063511-hair-2026-11-29-scenes-after-hair-afro-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-afro-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-afro-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-afro-front.jpg](063511-hair-2026-11-29-scenes-after-hair-afro-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-afro-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-afro-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braid-back.jpg](063511-hair-2026-11-29-scenes-after-hair-braid-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braid-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-braid-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braid-front.jpg](063511-hair-2026-11-29-scenes-after-hair-braid-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braid-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-braid-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braids-back.jpg](063511-hair-2026-11-29-scenes-after-hair-braids-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braids-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-braids-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braids-front.jpg](063511-hair-2026-11-29-scenes-after-hair-braids-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-braids-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-braids-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-bun-back.jpg](063511-hair-2026-11-29-scenes-after-hair-bun-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-bun-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-bun-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-bun-front.jpg](063511-hair-2026-11-29-scenes-after-hair-bun-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-bun-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-bun-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-buzz-back.jpg](063511-hair-2026-11-29-scenes-after-hair-buzz-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-buzz-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-buzz-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-buzz-front.jpg](063511-hair-2026-11-29-scenes-after-hair-buzz-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-buzz-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-buzz-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-crew-back.jpg](063511-hair-2026-11-29-scenes-after-hair-crew-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-crew-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-crew-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-crew-front.jpg](063511-hair-2026-11-29-scenes-after-hair-crew-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-crew-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-crew-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-curly-back.jpg](063511-hair-2026-11-29-scenes-after-hair-curly-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-curly-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-curly-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-curly-front.jpg](063511-hair-2026-11-29-scenes-after-hair-curly-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-curly-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-curly-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-afro-forehead.jpg](063511-hair-2026-11-29-scenes-after-hair-line-afro-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-afro-temple.jpg](063511-hair-2026-11-29-scenes-after-hair-line-afro-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-crew-forehead.jpg](063511-hair-2026-11-29-scenes-after-hair-line-crew-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-crew-temple.jpg](063511-hair-2026-11-29-scenes-after-hair-line-crew-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-long-forehead.jpg](063511-hair-2026-11-29-scenes-after-hair-line-long-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-long-temple.jpg](063511-hair-2026-11-29-scenes-after-hair-line-long-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-pixie-forehead.jpg](063511-hair-2026-11-29-scenes-after-hair-line-pixie-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-line-pixie-temple.jpg](063511-hair-2026-11-29-scenes-after-hair-line-pixie-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-locs-back.jpg](063511-hair-2026-11-29-scenes-after-hair-locs-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-locs-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-locs-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-locs-front.jpg](063511-hair-2026-11-29-scenes-after-hair-locs-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-locs-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-locs-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-long-back.jpg](063511-hair-2026-11-29-scenes-after-hair-long-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-long-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-long-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-long-front.jpg](063511-hair-2026-11-29-scenes-after-hair-long-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-long-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-long-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-longcurly-back.jpg](063511-hair-2026-11-29-scenes-after-hair-longcurly-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-longcurly-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-longcurly-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-longcurly-front.jpg](063511-hair-2026-11-29-scenes-after-hair-longcurly-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-longcurly-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-longcurly-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowbun-back.jpg](063511-hair-2026-11-29-scenes-after-hair-lowbun-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowbun-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-lowbun-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowbun-front.jpg](063511-hair-2026-11-29-scenes-after-hair-lowbun-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowbun-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-lowbun-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowtail-back.jpg](063511-hair-2026-11-29-scenes-after-hair-lowtail-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowtail-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-lowtail-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowtail-front.jpg](063511-hair-2026-11-29-scenes-after-hair-lowtail-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-lowtail-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-lowtail-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-mid-back.jpg](063511-hair-2026-11-29-scenes-after-hair-mid-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-mid-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-mid-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-mid-front.jpg](063511-hair-2026-11-29-scenes-after-hair-mid-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-mid-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-mid-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-pixie-back.jpg](063511-hair-2026-11-29-scenes-after-hair-pixie-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-pixie-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-pixie-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-pixie-front.jpg](063511-hair-2026-11-29-scenes-after-hair-pixie-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-pixie-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-pixie-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-ride.jpg](063511-hair-2026-11-29-scenes-after-hair-ride.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-rows-back.jpg](063511-hair-2026-11-29-scenes-after-hair-rows-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-rows-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-rows-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-rows-front.jpg](063511-hair-2026-11-29-scenes-after-hair-rows-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-rows-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-rows-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-shaved-back.jpg](063511-hair-2026-11-29-scenes-after-hair-shaved-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-shaved-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-shaved-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-shaved-front.jpg](063511-hair-2026-11-29-scenes-after-hair-shaved-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-shaved-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-shaved-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-short-back.jpg](063511-hair-2026-11-29-scenes-after-hair-short-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-short-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-short-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-short-front.jpg](063511-hair-2026-11-29-scenes-after-hair-short-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-short-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-short-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-side-back.jpg](063511-hair-2026-11-29-scenes-after-hair-side-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-side-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-side-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-side-front.jpg](063511-hair-2026-11-29-scenes-after-hair-side-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-side-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-side-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-tail-back.jpg](063511-hair-2026-11-29-scenes-after-hair-tail-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-tail-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-tail-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-tail-front.jpg](063511-hair-2026-11-29-scenes-after-hair-tail-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-tail-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-tail-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-textured-back.jpg](063511-hair-2026-11-29-scenes-after-hair-textured-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-textured-bare.jpg](063511-hair-2026-11-29-scenes-after-hair-textured-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-textured-front.jpg](063511-hair-2026-11-29-scenes-after-hair-textured-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-after-hair-textured-threeq.jpg](063511-hair-2026-11-29-scenes-after-hair-textured-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-afro-back.jpg](063511-hair-2026-11-29-scenes-before-hair-afro-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-afro-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-afro-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-afro-front.jpg](063511-hair-2026-11-29-scenes-before-hair-afro-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-afro-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-afro-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braid-back.jpg](063511-hair-2026-11-29-scenes-before-hair-braid-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braid-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-braid-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braid-front.jpg](063511-hair-2026-11-29-scenes-before-hair-braid-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braid-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-braid-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braids-back.jpg](063511-hair-2026-11-29-scenes-before-hair-braids-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braids-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-braids-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braids-front.jpg](063511-hair-2026-11-29-scenes-before-hair-braids-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-braids-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-braids-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-bun-back.jpg](063511-hair-2026-11-29-scenes-before-hair-bun-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-bun-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-bun-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-bun-front.jpg](063511-hair-2026-11-29-scenes-before-hair-bun-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-bun-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-bun-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-buzz-back.jpg](063511-hair-2026-11-29-scenes-before-hair-buzz-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-buzz-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-buzz-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-buzz-front.jpg](063511-hair-2026-11-29-scenes-before-hair-buzz-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-buzz-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-buzz-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-crew-back.jpg](063511-hair-2026-11-29-scenes-before-hair-crew-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-crew-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-crew-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-crew-front.jpg](063511-hair-2026-11-29-scenes-before-hair-crew-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-crew-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-crew-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-curly-back.jpg](063511-hair-2026-11-29-scenes-before-hair-curly-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-curly-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-curly-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-curly-front.jpg](063511-hair-2026-11-29-scenes-before-hair-curly-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-curly-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-curly-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-afro-forehead.jpg](063511-hair-2026-11-29-scenes-before-hair-line-afro-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-afro-temple.jpg](063511-hair-2026-11-29-scenes-before-hair-line-afro-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-crew-forehead.jpg](063511-hair-2026-11-29-scenes-before-hair-line-crew-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-crew-temple.jpg](063511-hair-2026-11-29-scenes-before-hair-line-crew-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-long-forehead.jpg](063511-hair-2026-11-29-scenes-before-hair-line-long-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-long-temple.jpg](063511-hair-2026-11-29-scenes-before-hair-line-long-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-pixie-forehead.jpg](063511-hair-2026-11-29-scenes-before-hair-line-pixie-forehead.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-line-pixie-temple.jpg](063511-hair-2026-11-29-scenes-before-hair-line-pixie-temple.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-locs-back.jpg](063511-hair-2026-11-29-scenes-before-hair-locs-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-locs-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-locs-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-locs-front.jpg](063511-hair-2026-11-29-scenes-before-hair-locs-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-locs-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-locs-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-long-back.jpg](063511-hair-2026-11-29-scenes-before-hair-long-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-long-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-long-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-long-front.jpg](063511-hair-2026-11-29-scenes-before-hair-long-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-long-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-long-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-longcurly-back.jpg](063511-hair-2026-11-29-scenes-before-hair-longcurly-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-longcurly-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-longcurly-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-longcurly-front.jpg](063511-hair-2026-11-29-scenes-before-hair-longcurly-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-longcurly-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-longcurly-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowbun-back.jpg](063511-hair-2026-11-29-scenes-before-hair-lowbun-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowbun-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-lowbun-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowbun-front.jpg](063511-hair-2026-11-29-scenes-before-hair-lowbun-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowbun-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-lowbun-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowtail-back.jpg](063511-hair-2026-11-29-scenes-before-hair-lowtail-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowtail-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-lowtail-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowtail-front.jpg](063511-hair-2026-11-29-scenes-before-hair-lowtail-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-lowtail-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-lowtail-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-mid-back.jpg](063511-hair-2026-11-29-scenes-before-hair-mid-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-mid-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-mid-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-mid-front.jpg](063511-hair-2026-11-29-scenes-before-hair-mid-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-mid-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-mid-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-pixie-back.jpg](063511-hair-2026-11-29-scenes-before-hair-pixie-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-pixie-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-pixie-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-pixie-front.jpg](063511-hair-2026-11-29-scenes-before-hair-pixie-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-pixie-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-pixie-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-ride.jpg](063511-hair-2026-11-29-scenes-before-hair-ride.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-rows-back.jpg](063511-hair-2026-11-29-scenes-before-hair-rows-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-rows-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-rows-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-rows-front.jpg](063511-hair-2026-11-29-scenes-before-hair-rows-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-rows-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-rows-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-shaved-back.jpg](063511-hair-2026-11-29-scenes-before-hair-shaved-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-shaved-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-shaved-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-shaved-front.jpg](063511-hair-2026-11-29-scenes-before-hair-shaved-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-shaved-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-shaved-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-short-back.jpg](063511-hair-2026-11-29-scenes-before-hair-short-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-short-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-short-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-short-front.jpg](063511-hair-2026-11-29-scenes-before-hair-short-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-short-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-short-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-side-back.jpg](063511-hair-2026-11-29-scenes-before-hair-side-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-side-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-side-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-side-front.jpg](063511-hair-2026-11-29-scenes-before-hair-side-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-side-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-side-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-tail-back.jpg](063511-hair-2026-11-29-scenes-before-hair-tail-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-tail-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-tail-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-tail-front.jpg](063511-hair-2026-11-29-scenes-before-hair-tail-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-tail-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-tail-threeq.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-textured-back.jpg](063511-hair-2026-11-29-scenes-before-hair-textured-back.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-textured-bare.jpg](063511-hair-2026-11-29-scenes-before-hair-textured-bare.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-textured-front.jpg](063511-hair-2026-11-29-scenes-before-hair-textured-front.jpg) |
| 06:35:11 | [063511-hair-2026-11-29-scenes-before-hair-textured-threeq.jpg](063511-hair-2026-11-29-scenes-before-hair-textured-threeq.jpg) |
| 06:35:18 | [063518-hair-2026-11-29-preview-after-short-helmet-front.jpg](063518-hair-2026-11-29-preview-after-short-helmet-front.jpg) |
| 06:35:18 | [063518-hair-2026-11-29-preview-after-short-helmet-threeq.jpg](063518-hair-2026-11-29-preview-after-short-helmet-threeq.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-bare-back.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-bare-back.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-bare-front.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-bare-front.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-bare-side.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-bare-side.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-bare-threeq.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-bare-threeq.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-helmet-back.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-helmet-back.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-helmet-front.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-helmet-front.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-helmet-side.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-helmet-side.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-helmet-threeq.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-helmet-threeq.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-buzz-cut-helmets-road.jpg](063519-hair-2026-11-29-preview-after-buzz-cut-helmets-road.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-bare-back.jpg](063519-hair-2026-11-29-preview-after-short-bare-back.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-bare-front.jpg](063519-hair-2026-11-29-preview-after-short-bare-front.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-bare-side.jpg](063519-hair-2026-11-29-preview-after-short-bare-side.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-bare-threeq.jpg](063519-hair-2026-11-29-preview-after-short-bare-threeq.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmet-back.jpg](063519-hair-2026-11-29-preview-after-short-helmet-back.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmet-side.jpg](063519-hair-2026-11-29-preview-after-short-helmet-side.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmets-aero-road.jpg](063519-hair-2026-11-29-preview-after-short-helmets-aero-road.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmets-light.jpg](063519-hair-2026-11-29-preview-after-short-helmets-light.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmets-road.jpg](063519-hair-2026-11-29-preview-after-short-helmets-road.jpg) |
| 06:35:19 | [063519-hair-2026-11-29-preview-after-short-helmets-tt.jpg](063519-hair-2026-11-29-preview-after-short-helmets-tt.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-buzz-cut-helmets-aero-road.jpg](063520-hair-2026-11-29-preview-after-buzz-cut-helmets-aero-road.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-buzz-cut-helmets-light.jpg](063520-hair-2026-11-29-preview-after-buzz-cut-helmets-light.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-buzz-cut-helmets-tt.jpg](063520-hair-2026-11-29-preview-after-buzz-cut-helmets-tt.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-bare-back.jpg](063520-hair-2026-11-29-preview-after-long-bare-back.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-bare-front.jpg](063520-hair-2026-11-29-preview-after-long-bare-front.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-bare-side.jpg](063520-hair-2026-11-29-preview-after-long-bare-side.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-bare-threeq.jpg](063520-hair-2026-11-29-preview-after-long-bare-threeq.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmet-back.jpg](063520-hair-2026-11-29-preview-after-long-helmet-back.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmet-front.jpg](063520-hair-2026-11-29-preview-after-long-helmet-front.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmet-side.jpg](063520-hair-2026-11-29-preview-after-long-helmet-side.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmet-threeq.jpg](063520-hair-2026-11-29-preview-after-long-helmet-threeq.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmets-light.jpg](063520-hair-2026-11-29-preview-after-long-helmets-light.jpg) |
| 06:35:20 | [063520-hair-2026-11-29-preview-after-long-helmets-road.jpg](063520-hair-2026-11-29-preview-after-long-helmets-road.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-bun-helmet-front.jpg](063521-hair-2026-11-29-preview-after-bun-helmet-front.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-bun-helmet-side.jpg](063521-hair-2026-11-29-preview-after-bun-helmet-side.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-bun-helmet-threeq.jpg](063521-hair-2026-11-29-preview-after-bun-helmet-threeq.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-long-helmets-aero-road.jpg](063521-hair-2026-11-29-preview-after-long-helmets-aero-road.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-long-helmets-tt.jpg](063521-hair-2026-11-29-preview-after-long-helmets-tt.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-bare-back.jpg](063521-hair-2026-11-29-preview-after-ponytail-bare-back.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-bare-front.jpg](063521-hair-2026-11-29-preview-after-ponytail-bare-front.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-bare-side.jpg](063521-hair-2026-11-29-preview-after-ponytail-bare-side.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-bare-threeq.jpg](063521-hair-2026-11-29-preview-after-ponytail-bare-threeq.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmet-back.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmet-back.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmet-front.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmet-front.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmet-side.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmet-side.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmet-threeq.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmet-threeq.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmets-aero-road.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmets-aero-road.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmets-light.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmets-light.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmets-road.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmets-road.jpg) |
| 06:35:21 | [063521-hair-2026-11-29-preview-after-ponytail-helmets-tt.jpg](063521-hair-2026-11-29-preview-after-ponytail-helmets-tt.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-bare-back.jpg](063522-hair-2026-11-29-preview-after-bald-bare-back.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-bare-front.jpg](063522-hair-2026-11-29-preview-after-bald-bare-front.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-bare-side.jpg](063522-hair-2026-11-29-preview-after-bald-bare-side.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-bare-threeq.jpg](063522-hair-2026-11-29-preview-after-bald-bare-threeq.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmet-back.jpg](063522-hair-2026-11-29-preview-after-bald-helmet-back.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmet-front.jpg](063522-hair-2026-11-29-preview-after-bald-helmet-front.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmet-side.jpg](063522-hair-2026-11-29-preview-after-bald-helmet-side.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmet-threeq.jpg](063522-hair-2026-11-29-preview-after-bald-helmet-threeq.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmets-aero-road.jpg](063522-hair-2026-11-29-preview-after-bald-helmets-aero-road.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmets-light.jpg](063522-hair-2026-11-29-preview-after-bald-helmets-light.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmets-road.jpg](063522-hair-2026-11-29-preview-after-bald-helmets-road.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bald-helmets-tt.jpg](063522-hair-2026-11-29-preview-after-bald-helmets-tt.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-bare-back.jpg](063522-hair-2026-11-29-preview-after-bun-bare-back.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-bare-front.jpg](063522-hair-2026-11-29-preview-after-bun-bare-front.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-bare-side.jpg](063522-hair-2026-11-29-preview-after-bun-bare-side.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-bare-threeq.jpg](063522-hair-2026-11-29-preview-after-bun-bare-threeq.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-helmet-back.jpg](063522-hair-2026-11-29-preview-after-bun-helmet-back.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-helmets-aero-road.jpg](063522-hair-2026-11-29-preview-after-bun-helmets-aero-road.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-helmets-light.jpg](063522-hair-2026-11-29-preview-after-bun-helmets-light.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-helmets-road.jpg](063522-hair-2026-11-29-preview-after-bun-helmets-road.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-bun-helmets-tt.jpg](063522-hair-2026-11-29-preview-after-bun-helmets-tt.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-bare-front.jpg](063522-hair-2026-11-29-preview-after-shaved-bare-front.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-bare-side.jpg](063522-hair-2026-11-29-preview-after-shaved-bare-side.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-bare-threeq.jpg](063522-hair-2026-11-29-preview-after-shaved-bare-threeq.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-helmet-back.jpg](063522-hair-2026-11-29-preview-after-shaved-helmet-back.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-helmet-front.jpg](063522-hair-2026-11-29-preview-after-shaved-helmet-front.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-helmet-side.jpg](063522-hair-2026-11-29-preview-after-shaved-helmet-side.jpg) |
| 06:35:22 | [063522-hair-2026-11-29-preview-after-shaved-helmet-threeq.jpg](063522-hair-2026-11-29-preview-after-shaved-helmet-threeq.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-bare-back.jpg](063523-hair-2026-11-29-preview-after-crew-cut-bare-back.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-bare-front.jpg](063523-hair-2026-11-29-preview-after-crew-cut-bare-front.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-bare-side.jpg](063523-hair-2026-11-29-preview-after-crew-cut-bare-side.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-bare-threeq.jpg](063523-hair-2026-11-29-preview-after-crew-cut-bare-threeq.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmet-back.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmet-back.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmet-front.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmet-front.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmet-side.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmet-side.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmet-threeq.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmet-threeq.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmets-aero-road.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmets-aero-road.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmets-light.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmets-light.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmets-road.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmets-road.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-crew-cut-helmets-tt.jpg](063523-hair-2026-11-29-preview-after-crew-cut-helmets-tt.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-shaved-bare-back.jpg](063523-hair-2026-11-29-preview-after-shaved-bare-back.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-shaved-helmets-aero-road.jpg](063523-hair-2026-11-29-preview-after-shaved-helmets-aero-road.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-shaved-helmets-light.jpg](063523-hair-2026-11-29-preview-after-shaved-helmets-light.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-shaved-helmets-road.jpg](063523-hair-2026-11-29-preview-after-shaved-helmets-road.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-shaved-helmets-tt.jpg](063523-hair-2026-11-29-preview-after-shaved-helmets-tt.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-short-textured-helmet-front.jpg](063523-hair-2026-11-29-preview-after-short-textured-helmet-front.jpg) |
| 06:35:23 | [063523-hair-2026-11-29-preview-after-short-textured-helmet-threeq.jpg](063523-hair-2026-11-29-preview-after-short-textured-helmet-threeq.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-bare-back.jpg](063524-hair-2026-11-29-preview-after-short-textured-bare-back.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-bare-front.jpg](063524-hair-2026-11-29-preview-after-short-textured-bare-front.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-bare-side.jpg](063524-hair-2026-11-29-preview-after-short-textured-bare-side.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-bare-threeq.jpg](063524-hair-2026-11-29-preview-after-short-textured-bare-threeq.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmet-back.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmet-back.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmet-side.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmet-side.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmets-aero-road.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmets-aero-road.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmets-light.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmets-light.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmets-road.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmets-road.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-short-textured-helmets-tt.jpg](063524-hair-2026-11-29-preview-after-short-textured-helmets-tt.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-bare-back.jpg](063524-hair-2026-11-29-preview-after-side-part-bare-back.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-bare-front.jpg](063524-hair-2026-11-29-preview-after-side-part-bare-front.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-bare-side.jpg](063524-hair-2026-11-29-preview-after-side-part-bare-side.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-bare-threeq.jpg](063524-hair-2026-11-29-preview-after-side-part-bare-threeq.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-helmet-back.jpg](063524-hair-2026-11-29-preview-after-side-part-helmet-back.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-helmet-front.jpg](063524-hair-2026-11-29-preview-after-side-part-helmet-front.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-helmet-side.jpg](063524-hair-2026-11-29-preview-after-side-part-helmet-side.jpg) |
| 06:35:24 | [063524-hair-2026-11-29-preview-after-side-part-helmet-threeq.jpg](063524-hair-2026-11-29-preview-after-side-part-helmet-threeq.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-bare-back.jpg](063525-hair-2026-11-29-preview-after-short-curly-bare-back.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-bare-front.jpg](063525-hair-2026-11-29-preview-after-short-curly-bare-front.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-bare-side.jpg](063525-hair-2026-11-29-preview-after-short-curly-bare-side.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-bare-threeq.jpg](063525-hair-2026-11-29-preview-after-short-curly-bare-threeq.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmet-back.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmet-back.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmet-front.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmet-front.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmet-side.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmet-side.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmet-threeq.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmet-threeq.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmets-aero-road.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmets-aero-road.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmets-light.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmets-light.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-short-curly-helmets-road.jpg](063525-hair-2026-11-29-preview-after-short-curly-helmets-road.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-side-part-helmets-aero-road.jpg](063525-hair-2026-11-29-preview-after-side-part-helmets-aero-road.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-side-part-helmets-light.jpg](063525-hair-2026-11-29-preview-after-side-part-helmets-light.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-side-part-helmets-road.jpg](063525-hair-2026-11-29-preview-after-side-part-helmets-road.jpg) |
| 06:35:25 | [063525-hair-2026-11-29-preview-after-side-part-helmets-tt.jpg](063525-hair-2026-11-29-preview-after-side-part-helmets-tt.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-bare-back.jpg](063526-hair-2026-11-29-preview-after-afro-bare-back.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-bare-front.jpg](063526-hair-2026-11-29-preview-after-afro-bare-front.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-bare-side.jpg](063526-hair-2026-11-29-preview-after-afro-bare-side.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-bare-threeq.jpg](063526-hair-2026-11-29-preview-after-afro-bare-threeq.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmet-back.jpg](063526-hair-2026-11-29-preview-after-afro-helmet-back.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmet-front.jpg](063526-hair-2026-11-29-preview-after-afro-helmet-front.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmet-side.jpg](063526-hair-2026-11-29-preview-after-afro-helmet-side.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmet-threeq.jpg](063526-hair-2026-11-29-preview-after-afro-helmet-threeq.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmets-aero-road.jpg](063526-hair-2026-11-29-preview-after-afro-helmets-aero-road.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmets-light.jpg](063526-hair-2026-11-29-preview-after-afro-helmets-light.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmets-road.jpg](063526-hair-2026-11-29-preview-after-afro-helmets-road.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-afro-helmets-tt.jpg](063526-hair-2026-11-29-preview-after-afro-helmets-tt.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-pixie-helmet-front.jpg](063526-hair-2026-11-29-preview-after-pixie-helmet-front.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-pixie-helmet-threeq.jpg](063526-hair-2026-11-29-preview-after-pixie-helmet-threeq.jpg) |
| 06:35:26 | [063526-hair-2026-11-29-preview-after-short-curly-helmets-tt.jpg](063526-hair-2026-11-29-preview-after-short-curly-helmets-tt.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-bare-front.jpg](063527-hair-2026-11-29-preview-after-mid-length-bare-front.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-bare-side.jpg](063527-hair-2026-11-29-preview-after-mid-length-bare-side.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-bare-threeq.jpg](063527-hair-2026-11-29-preview-after-mid-length-bare-threeq.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-helmet-back.jpg](063527-hair-2026-11-29-preview-after-mid-length-helmet-back.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-helmet-front.jpg](063527-hair-2026-11-29-preview-after-mid-length-helmet-front.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-helmet-side.jpg](063527-hair-2026-11-29-preview-after-mid-length-helmet-side.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-mid-length-helmet-threeq.jpg](063527-hair-2026-11-29-preview-after-mid-length-helmet-threeq.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-bare-back.jpg](063527-hair-2026-11-29-preview-after-pixie-bare-back.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-bare-front.jpg](063527-hair-2026-11-29-preview-after-pixie-bare-front.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-bare-side.jpg](063527-hair-2026-11-29-preview-after-pixie-bare-side.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-bare-threeq.jpg](063527-hair-2026-11-29-preview-after-pixie-bare-threeq.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmet-back.jpg](063527-hair-2026-11-29-preview-after-pixie-helmet-back.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmet-side.jpg](063527-hair-2026-11-29-preview-after-pixie-helmet-side.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmets-aero-road.jpg](063527-hair-2026-11-29-preview-after-pixie-helmets-aero-road.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmets-light.jpg](063527-hair-2026-11-29-preview-after-pixie-helmets-light.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmets-road.jpg](063527-hair-2026-11-29-preview-after-pixie-helmets-road.jpg) |
| 06:35:27 | [063527-hair-2026-11-29-preview-after-pixie-helmets-tt.jpg](063527-hair-2026-11-29-preview-after-pixie-helmets-tt.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-bare-front.jpg](063528-hair-2026-11-29-preview-after-long-curly-bare-front.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-bare-threeq.jpg](063528-hair-2026-11-29-preview-after-long-curly-bare-threeq.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-helmet-back.jpg](063528-hair-2026-11-29-preview-after-long-curly-helmet-back.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-helmet-front.jpg](063528-hair-2026-11-29-preview-after-long-curly-helmet-front.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-helmet-side.jpg](063528-hair-2026-11-29-preview-after-long-curly-helmet-side.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-long-curly-helmet-threeq.jpg](063528-hair-2026-11-29-preview-after-long-curly-helmet-threeq.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-mid-length-bare-back.jpg](063528-hair-2026-11-29-preview-after-mid-length-bare-back.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-mid-length-helmets-aero-road.jpg](063528-hair-2026-11-29-preview-after-mid-length-helmets-aero-road.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-mid-length-helmets-light.jpg](063528-hair-2026-11-29-preview-after-mid-length-helmets-light.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-mid-length-helmets-road.jpg](063528-hair-2026-11-29-preview-after-mid-length-helmets-road.jpg) |
| 06:35:28 | [063528-hair-2026-11-29-preview-after-mid-length-helmets-tt.jpg](063528-hair-2026-11-29-preview-after-mid-length-helmets-tt.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-bare-back.jpg](063529-hair-2026-11-29-preview-after-long-curly-bare-back.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-bare-side.jpg](063529-hair-2026-11-29-preview-after-long-curly-bare-side.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-helmets-aero-road.jpg](063529-hair-2026-11-29-preview-after-long-curly-helmets-aero-road.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-helmets-light.jpg](063529-hair-2026-11-29-preview-after-long-curly-helmets-light.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-helmets-road.jpg](063529-hair-2026-11-29-preview-after-long-curly-helmets-road.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-long-curly-helmets-tt.jpg](063529-hair-2026-11-29-preview-after-long-curly-helmets-tt.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-bare-front.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-bare-front.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-bare-side.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-bare-side.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-bare-threeq.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-bare-threeq.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-helmet-back.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-helmet-back.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-helmet-front.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-helmet-front.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-helmet-side.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-helmet-side.jpg) |
| 06:35:29 | [063529-hair-2026-11-29-preview-after-low-ponytail-helmet-threeq.jpg](063529-hair-2026-11-29-preview-after-low-ponytail-helmet-threeq.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-low-ponytail-bare-back.jpg](063530-hair-2026-11-29-preview-after-low-ponytail-bare-back.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-low-ponytail-helmets-aero-road.jpg](063530-hair-2026-11-29-preview-after-low-ponytail-helmets-aero-road.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-low-ponytail-helmets-light.jpg](063530-hair-2026-11-29-preview-after-low-ponytail-helmets-light.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-low-ponytail-helmets-road.jpg](063530-hair-2026-11-29-preview-after-low-ponytail-helmets-road.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-low-ponytail-helmets-tt.jpg](063530-hair-2026-11-29-preview-after-low-ponytail-helmets-tt.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-bare-back.jpg](063530-hair-2026-11-29-preview-after-single-braid-bare-back.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-bare-front.jpg](063530-hair-2026-11-29-preview-after-single-braid-bare-front.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-bare-side.jpg](063530-hair-2026-11-29-preview-after-single-braid-bare-side.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-bare-threeq.jpg](063530-hair-2026-11-29-preview-after-single-braid-bare-threeq.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmet-back.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmet-back.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmet-front.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmet-front.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmet-side.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmet-side.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmet-threeq.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmet-threeq.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmets-aero-road.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmets-aero-road.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmets-light.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmets-light.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmets-road.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmets-road.jpg) |
| 06:35:30 | [063530-hair-2026-11-29-preview-after-single-braid-helmets-tt.jpg](063530-hair-2026-11-29-preview-after-single-braid-helmets-tt.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-bare-front.jpg](063531-hair-2026-11-29-preview-after-low-bun-bare-front.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-bare-threeq.jpg](063531-hair-2026-11-29-preview-after-low-bun-bare-threeq.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-helmet-back.jpg](063531-hair-2026-11-29-preview-after-low-bun-helmet-back.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-helmet-front.jpg](063531-hair-2026-11-29-preview-after-low-bun-helmet-front.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-helmet-side.jpg](063531-hair-2026-11-29-preview-after-low-bun-helmet-side.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-low-bun-helmet-threeq.jpg](063531-hair-2026-11-29-preview-after-low-bun-helmet-threeq.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-bare-back.jpg](063531-hair-2026-11-29-preview-after-two-braids-bare-back.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-bare-front.jpg](063531-hair-2026-11-29-preview-after-two-braids-bare-front.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-bare-side.jpg](063531-hair-2026-11-29-preview-after-two-braids-bare-side.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-bare-threeq.jpg](063531-hair-2026-11-29-preview-after-two-braids-bare-threeq.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmet-back.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmet-back.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmet-front.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmet-front.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmet-side.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmet-side.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmet-threeq.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmet-threeq.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmets-aero-road.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmets-aero-road.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmets-light.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmets-light.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmets-road.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmets-road.jpg) |
| 06:35:31 | [063531-hair-2026-11-29-preview-after-two-braids-helmets-tt.jpg](063531-hair-2026-11-29-preview-after-two-braids-helmets-tt.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-bare-back.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-bare-back.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-bare-front.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-bare-front.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-bare-side.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-bare-side.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-bare-threeq.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-bare-threeq.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-back.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-back.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-front.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-front.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-side.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-side.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-threeq.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmet-threeq.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-aero-road.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-aero-road.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-light.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-light.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-road.jpg](063532-hair-2026-11-29-preview-after-locs-tied-back-helmets-road.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-bare-back.jpg](063532-hair-2026-11-29-preview-after-low-bun-bare-back.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-bare-side.jpg](063532-hair-2026-11-29-preview-after-low-bun-bare-side.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-helmets-aero-road.jpg](063532-hair-2026-11-29-preview-after-low-bun-helmets-aero-road.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-helmets-light.jpg](063532-hair-2026-11-29-preview-after-low-bun-helmets-light.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-helmets-road.jpg](063532-hair-2026-11-29-preview-after-low-bun-helmets-road.jpg) |
| 06:35:32 | [063532-hair-2026-11-29-preview-after-low-bun-helmets-tt.jpg](063532-hair-2026-11-29-preview-after-low-bun-helmets-tt.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-bare-back.jpg](063533-hair-2026-11-29-preview-after-cornrows-bare-back.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-bare-front.jpg](063533-hair-2026-11-29-preview-after-cornrows-bare-front.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-bare-side.jpg](063533-hair-2026-11-29-preview-after-cornrows-bare-side.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-bare-threeq.jpg](063533-hair-2026-11-29-preview-after-cornrows-bare-threeq.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmet-back.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmet-back.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmet-front.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmet-front.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmet-side.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmet-side.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmet-threeq.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmet-threeq.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmets-aero-road.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmets-aero-road.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmets-light.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmets-light.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmets-road.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmets-road.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-cornrows-helmets-tt.jpg](063533-hair-2026-11-29-preview-after-cornrows-helmets-tt.jpg) |
| 06:35:33 | [063533-hair-2026-11-29-preview-after-locs-tied-back-helmets-tt.jpg](063533-hair-2026-11-29-preview-after-locs-tied-back-helmets-tt.jpg) |
| 09:32:56 | [093256-web-web-world-cached-loading.jpg](093256-web-web-world-cached-loading.jpg) |
| 09:32:56 | [093256-web-web-world-cached.jpg](093256-web-web-world-cached.jpg) |
| 09:32:56 | [093256-web-web-world-first-loading.jpg](093256-web-web-world-first-loading.jpg) |
| 09:32:56 | [093256-web-web-world-teleport.jpg](093256-web-web-world-teleport.jpg) |
| 09:32:56 | [093256-web-web-world.jpg](093256-web-web-world.jpg) |
| 09:34:19 | [093419-web-web-world-cached-loading.jpg](093419-web-web-world-cached-loading.jpg) |
| 09:34:19 | [093419-web-web-world-first-loading.jpg](093419-web-web-world-first-loading.jpg) |
| 09:39:01 | [093901-web-web-world-cached-loading.jpg](093901-web-web-world-cached-loading.jpg) |
| 09:39:01 | [093901-web-web-world-cached.jpg](093901-web-web-world-cached.jpg) |
| 09:39:01 | [093901-web-web-world-first-loading.jpg](093901-web-web-world-first-loading.jpg) |
| 09:39:01 | [093901-web-web-world-teleport.jpg](093901-web-web-world-teleport.jpg) |
| 09:39:01 | [093901-web-web-world.jpg](093901-web-web-world.jpg) |
| 09:45:06 | [094506-web-web-world-cached-loading.jpg](094506-web-web-world-cached-loading.jpg) |
| 09:45:06 | [094506-web-web-world-cached.jpg](094506-web-web-world-cached.jpg) |
| 09:45:06 | [094506-web-web-world-first-loading.jpg](094506-web-web-world-first-loading.jpg) |
| 09:45:06 | [094506-web-web-world-teleport.jpg](094506-web-web-world-teleport.jpg) |
| 09:45:06 | [094506-web-web-world.jpg](094506-web-web-world.jpg) |
| 09:51:23 | [095123-web-web-calendar-select.jpg](095123-web-web-calendar-select.jpg) |
| 09:51:23 | [095123-web-web-calendar.jpg](095123-web-web-calendar.jpg) |
| 09:51:23 | [095123-web-web-console.jpg](095123-web-web-console.jpg) |
| 09:51:23 | [095123-web-web-damage-crash.jpg](095123-web-web-damage-crash.jpg) |
| 09:51:23 | [095123-web-web-damage-fresh.jpg](095123-web-web-damage-fresh.jpg) |
| 09:51:23 | [095123-web-web-devices-collapsed.jpg](095123-web-web-devices-collapsed.jpg) |
| 09:51:23 | [095123-web-web-devices-expanded.jpg](095123-web-web-devices-expanded.jpg) |
| 09:51:23 | [095123-web-web-gamepad.jpg](095123-web-web-gamepad.jpg) |
| 09:51:23 | [095123-web-web-gps.jpg](095123-web-web-gps.jpg) |
| 09:51:23 | [095123-web-web-history-delete.jpg](095123-web-web-history-delete.jpg) |
| 09:51:23 | [095123-web-web-history-ride-file.jpg](095123-web-web-history-ride-file.jpg) |
| 09:51:23 | [095123-web-web-history-ride-map.jpg](095123-web-web-history-ride-map.jpg) |
| 09:51:23 | [095123-web-web-hud.jpg](095123-web-web-hud.jpg) |
| 09:51:23 | [095123-web-web-input-mapping-capture.jpg](095123-web-web-input-mapping-capture.jpg) |
| 09:51:23 | [095123-web-web-input-mapping-junctions.jpg](095123-web-web-input-mapping-junctions.jpg) |
| 09:51:23 | [095123-web-web-input-mapping-swapped.jpg](095123-web-web-input-mapping-swapped.jpg) |
| 09:51:23 | [095123-web-web-input-mapping.jpg](095123-web-web-input-mapping.jpg) |
| 09:51:23 | [095123-web-web-join.jpg](095123-web-web-join.jpg) |
| 09:51:23 | [095123-web-web-menu.jpg](095123-web-web-menu.jpg) |
| 09:51:23 | [095123-web-web-photo-preview.jpg](095123-web-web-photo-preview.jpg) |
| 09:51:23 | [095123-web-web-ride.jpg](095123-web-web-ride.jpg) |
| 09:51:23 | [095123-web-web-riders.jpg](095123-web-web-riders.jpg) |
| 09:51:23 | [095123-web-web-settings.jpg](095123-web-web-settings.jpg) |
| 09:51:23 | [095123-web-web-strava-recording-downloaded.jpg](095123-web-web-strava-recording-downloaded.jpg) |
| 09:51:23 | [095123-web-web-strava-recording-saved-to-folder.jpg](095123-web-web-strava-recording-saved-to-folder.jpg) |
| 09:51:23 | [095123-web-web-strava-recording.jpg](095123-web-web-strava-recording.jpg) |
| 09:51:23 | [095123-web-web-strava-row.jpg](095123-web-web-strava-row.jpg) |
| 09:51:23 | [095123-web-web-strava-steps.jpg](095123-web-web-strava-steps.jpg) |
| 09:51:23 | [095123-web-web-touch-hints.jpg](095123-web-web-touch-hints.jpg) |
| 09:51:23 | [095123-web-web-touch-hold.jpg](095123-web-web-touch-hold.jpg) |
| 09:51:23 | [095123-web-web-unicorn-flight.jpg](095123-web-web-unicorn-flight.jpg) |
| 09:51:23 | [095123-web-web-unicorn-inspect.jpg](095123-web-web-unicorn-inspect.jpg) |
| 09:51:23 | [095123-web-web-unicorn-menu.jpg](095123-web-web-unicorn-menu.jpg) |
| 09:51:23 | [095123-web-web-weather.jpg](095123-web-web-weather.jpg) |
| 09:51:23 | [095123-web-web-workout-map.jpg](095123-web-web-workout-map.jpg) |
| 09:51:23 | [095123-web-web.jpg](095123-web-web.jpg) |
| 10:17:09 | [101709-web-web-world-cached-loading.jpg](101709-web-web-world-cached-loading.jpg) |
| 10:17:09 | [101709-web-web-world-first-loading.jpg](101709-web-web-world-first-loading.jpg) |
| 10:25:50 | [102550-d081862c-shot-ocw.jpg](102550-d081862c-shot-ocw.jpg) |
| 10:25:59 | [102559-d081862c-shot-wayland-ocw-wayland.jpg](102559-d081862c-shot-wayland-ocw-wayland.jpg) |
| 10:38:08 | [103808-web-web-calendar-select.jpg](103808-web-web-calendar-select.jpg) |
| 10:38:08 | [103808-web-web-calendar.jpg](103808-web-web-calendar.jpg) |
| 10:38:08 | [103808-web-web-console.jpg](103808-web-web-console.jpg) |
| 10:38:08 | [103808-web-web-damage-crash.jpg](103808-web-web-damage-crash.jpg) |
| 10:38:08 | [103808-web-web-damage-fresh.jpg](103808-web-web-damage-fresh.jpg) |
| 10:38:08 | [103808-web-web-devices-collapsed.jpg](103808-web-web-devices-collapsed.jpg) |
| 10:38:08 | [103808-web-web-devices-expanded.jpg](103808-web-web-devices-expanded.jpg) |
| 10:38:08 | [103808-web-web-downloads-OCW-2026-11-29-10-39-35.jpg](103808-web-web-downloads-OCW-2026-11-29-10-39-35.jpg) |
| 10:38:08 | [103808-web-web-downloads-ocw-2026-11-29-10-40-03.webm](103808-web-web-downloads-ocw-2026-11-29-10-40-03.webm) |
| 10:38:08 | [103808-web-web-gamepad.jpg](103808-web-web-gamepad.jpg) |
| 10:38:08 | [103808-web-web-gps.jpg](103808-web-web-gps.jpg) |
| 10:38:08 | [103808-web-web-history-delete.jpg](103808-web-web-history-delete.jpg) |
| 10:38:08 | [103808-web-web-history-ride-file.jpg](103808-web-web-history-ride-file.jpg) |
| 10:38:08 | [103808-web-web-history-ride-map.jpg](103808-web-web-history-ride-map.jpg) |
| 10:38:08 | [103808-web-web-hud.jpg](103808-web-web-hud.jpg) |
| 10:38:08 | [103808-web-web-input-mapping-capture.jpg](103808-web-web-input-mapping-capture.jpg) |
| 10:38:08 | [103808-web-web-input-mapping-junctions.jpg](103808-web-web-input-mapping-junctions.jpg) |
| 10:38:08 | [103808-web-web-input-mapping-swapped.jpg](103808-web-web-input-mapping-swapped.jpg) |
| 10:38:08 | [103808-web-web-input-mapping.jpg](103808-web-web-input-mapping.jpg) |
| 10:38:08 | [103808-web-web-join.jpg](103808-web-web-join.jpg) |
| 10:38:08 | [103808-web-web-menu.jpg](103808-web-web-menu.jpg) |
| 10:38:08 | [103808-web-web-photo-preview.jpg](103808-web-web-photo-preview.jpg) |
| 10:38:08 | [103808-web-web-ride.jpg](103808-web-web-ride.jpg) |
| 10:38:08 | [103808-web-web-riders.jpg](103808-web-web-riders.jpg) |
| 10:38:08 | [103808-web-web-settings.jpg](103808-web-web-settings.jpg) |
| 10:38:08 | [103808-web-web-strava-recording-downloaded.jpg](103808-web-web-strava-recording-downloaded.jpg) |
| 10:38:08 | [103808-web-web-strava-recording-saved-to-folder.jpg](103808-web-web-strava-recording-saved-to-folder.jpg) |
| 10:38:08 | [103808-web-web-strava-recording.jpg](103808-web-web-strava-recording.jpg) |
| 10:38:08 | [103808-web-web-strava-row.jpg](103808-web-web-strava-row.jpg) |
| 10:38:08 | [103808-web-web-strava-steps.jpg](103808-web-web-strava-steps.jpg) |
| 10:38:08 | [103808-web-web-touch-hints.jpg](103808-web-web-touch-hints.jpg) |
| 10:38:08 | [103808-web-web-touch-hold.jpg](103808-web-web-touch-hold.jpg) |
| 10:38:08 | [103808-web-web-unicorn-flight.jpg](103808-web-web-unicorn-flight.jpg) |
| 10:38:08 | [103808-web-web-unicorn-inspect.jpg](103808-web-web-unicorn-inspect.jpg) |
| 10:38:08 | [103808-web-web-unicorn-menu.jpg](103808-web-web-unicorn-menu.jpg) |
| 10:38:08 | [103808-web-web-weather.jpg](103808-web-web-weather.jpg) |
| 10:38:08 | [103808-web-web-workout-map.jpg](103808-web-web-workout-map.jpg) |
| 10:38:08 | [103808-web-web.jpg](103808-web-web.jpg) |
| 10:46:40 | [104640-web-web-world-cached-loading.jpg](104640-web-web-world-cached-loading.jpg) |
| 10:46:40 | [104640-web-web-world-cached.jpg](104640-web-web-world-cached.jpg) |
| 10:46:40 | [104640-web-web-world-first-loading.jpg](104640-web-web-world-first-loading.jpg) |
| 10:46:40 | [104640-web-web-world-teleport.jpg](104640-web-web-world-teleport.jpg) |
| 10:46:40 | [104640-web-web-world.jpg](104640-web-web-world.jpg) |
| 13:59:51 | [135951-remote-server-deploy-2026-11-29-remote-web-.mic.wav](135951-remote-server-deploy-2026-11-29-remote-web-.mic.wav) |
| 13:59:51 | [135951-remote-server-deploy-2026-11-29-remote-web-end.jpg](135951-remote-server-deploy-2026-11-29-remote-web-end.jpg) |
| 13:59:51 | [135951-remote-server-deploy-2026-11-29-remote-web-joined.jpg](135951-remote-server-deploy-2026-11-29-remote-web-joined.jpg) |
| 13:59:51 | [135951-remote-server-deploy-2026-11-29-remote-web-riding.jpg](135951-remote-server-deploy-2026-11-29-remote-web-riding.jpg) |
| 14:11:54 | [141154-53c16741-dirty-shot-wayland-menu-main.jpg](141154-53c16741-dirty-shot-wayland-menu-main.jpg) |
| 14:12:26 | [141226-53c16741-shot-wayland-menu-main.jpg](141226-53c16741-shot-wayland-menu-main.jpg) |
| 14:13:14 | [141314-menu-no-status-smoke-53c16741-shot-ocw.jpg](141314-menu-no-status-smoke-53c16741-shot-ocw.jpg) |
| 14:13:24 | [141324-menu-no-status-smoke-53c16741-shot-wayland-ocw-wayland.jpg](141324-menu-no-status-smoke-53c16741-shot-wayland-ocw-wayland.jpg) |
| 14:31:10 | [143110-hairline-preview-hairline-ada-full-front.jpg](143110-hairline-preview-hairline-ada-full-front.jpg) |
| 14:31:10 | [143110-hairline-preview-hairline-ada-full-threeq-top.jpg](143110-hairline-preview-hairline-ada-full-threeq-top.jpg) |
| 14:31:10 | [143110-hairline-preview-hairline-ada-full-top.jpg](143110-hairline-preview-hairline-ada-full-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-both-front.jpg](143111-hairline-preview-hairline-ada-both-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-both-threeq-top.jpg](143111-hairline-preview-hairline-ada-both-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-both-top.jpg](143111-hairline-preview-hairline-ada-both-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-receding-front.jpg](143111-hairline-preview-hairline-ada-receding-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-receding-threeq-top.jpg](143111-hairline-preview-hairline-ada-receding-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-receding-top.jpg](143111-hairline-preview-hairline-ada-receding-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-thinning-crown-front.jpg](143111-hairline-preview-hairline-ada-thinning-crown-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-thinning-crown-threeq-top.jpg](143111-hairline-preview-hairline-ada-thinning-crown-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ada-thinning-crown-top.jpg](143111-hairline-preview-hairline-ada-thinning-crown-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-both-front.jpg](143111-hairline-preview-hairline-ben-both-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-both-threeq-top.jpg](143111-hairline-preview-hairline-ben-both-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-both-top.jpg](143111-hairline-preview-hairline-ben-both-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-full-front.jpg](143111-hairline-preview-hairline-ben-full-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-full-threeq-top.jpg](143111-hairline-preview-hairline-ben-full-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-full-top.jpg](143111-hairline-preview-hairline-ben-full-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-receding-front.jpg](143111-hairline-preview-hairline-ben-receding-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-receding-threeq-top.jpg](143111-hairline-preview-hairline-ben-receding-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-receding-top.jpg](143111-hairline-preview-hairline-ben-receding-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-thinning-crown-front.jpg](143111-hairline-preview-hairline-ben-thinning-crown-front.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-thinning-crown-threeq-top.jpg](143111-hairline-preview-hairline-ben-thinning-crown-threeq-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-ben-thinning-crown-top.jpg](143111-hairline-preview-hairline-ben-thinning-crown-top.jpg) |
| 14:31:11 | [143111-hairline-preview-hairline-cleo-full-front.jpg](143111-hairline-preview-hairline-cleo-full-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-both-front.jpg](143112-hairline-preview-hairline-cleo-both-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-both-threeq-top.jpg](143112-hairline-preview-hairline-cleo-both-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-both-top.jpg](143112-hairline-preview-hairline-cleo-both-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-full-threeq-top.jpg](143112-hairline-preview-hairline-cleo-full-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-full-top.jpg](143112-hairline-preview-hairline-cleo-full-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-receding-front.jpg](143112-hairline-preview-hairline-cleo-receding-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-receding-threeq-top.jpg](143112-hairline-preview-hairline-cleo-receding-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-receding-top.jpg](143112-hairline-preview-hairline-cleo-receding-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-thinning-crown-front.jpg](143112-hairline-preview-hairline-cleo-thinning-crown-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-thinning-crown-threeq-top.jpg](143112-hairline-preview-hairline-cleo-thinning-crown-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-cleo-thinning-crown-top.jpg](143112-hairline-preview-hairline-cleo-thinning-crown-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-both-front.jpg](143112-hairline-preview-hairline-dag-both-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-both-threeq-top.jpg](143112-hairline-preview-hairline-dag-both-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-full-front.jpg](143112-hairline-preview-hairline-dag-full-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-full-threeq-top.jpg](143112-hairline-preview-hairline-dag-full-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-full-top.jpg](143112-hairline-preview-hairline-dag-full-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-receding-front.jpg](143112-hairline-preview-hairline-dag-receding-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-receding-threeq-top.jpg](143112-hairline-preview-hairline-dag-receding-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-receding-top.jpg](143112-hairline-preview-hairline-dag-receding-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-thinning-crown-front.jpg](143112-hairline-preview-hairline-dag-thinning-crown-front.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-thinning-crown-threeq-top.jpg](143112-hairline-preview-hairline-dag-thinning-crown-threeq-top.jpg) |
| 14:31:12 | [143112-hairline-preview-hairline-dag-thinning-crown-top.jpg](143112-hairline-preview-hairline-dag-thinning-crown-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-dag-both-top.jpg](143113-hairline-preview-hairline-dag-both-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-both-front.jpg](143113-hairline-preview-hairline-eda-both-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-both-threeq-top.jpg](143113-hairline-preview-hairline-eda-both-threeq-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-both-top.jpg](143113-hairline-preview-hairline-eda-both-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-full-front.jpg](143113-hairline-preview-hairline-eda-full-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-full-threeq-top.jpg](143113-hairline-preview-hairline-eda-full-threeq-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-full-top.jpg](143113-hairline-preview-hairline-eda-full-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-receding-front.jpg](143113-hairline-preview-hairline-eda-receding-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-receding-threeq-top.jpg](143113-hairline-preview-hairline-eda-receding-threeq-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-receding-top.jpg](143113-hairline-preview-hairline-eda-receding-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-thinning-crown-front.jpg](143113-hairline-preview-hairline-eda-thinning-crown-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-thinning-crown-threeq-top.jpg](143113-hairline-preview-hairline-eda-thinning-crown-threeq-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-eda-thinning-crown-top.jpg](143113-hairline-preview-hairline-eda-thinning-crown-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-fin-full-front.jpg](143113-hairline-preview-hairline-fin-full-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-fin-full-threeq-top.jpg](143113-hairline-preview-hairline-fin-full-threeq-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-fin-full-top.jpg](143113-hairline-preview-hairline-fin-full-top.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-fin-receding-front.jpg](143113-hairline-preview-hairline-fin-receding-front.jpg) |
| 14:31:13 | [143113-hairline-preview-hairline-fin-receding-threeq-top.jpg](143113-hairline-preview-hairline-fin-receding-threeq-top.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-both-front.jpg](143114-hairline-preview-hairline-fin-both-front.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-both-threeq-top.jpg](143114-hairline-preview-hairline-fin-both-threeq-top.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-both-top.jpg](143114-hairline-preview-hairline-fin-both-top.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-receding-top.jpg](143114-hairline-preview-hairline-fin-receding-top.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-thinning-crown-front.jpg](143114-hairline-preview-hairline-fin-thinning-crown-front.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-thinning-crown-threeq-top.jpg](143114-hairline-preview-hairline-fin-thinning-crown-threeq-top.jpg) |
| 14:31:14 | [143114-hairline-preview-hairline-fin-thinning-crown-top.jpg](143114-hairline-preview-hairline-fin-thinning-crown-top.jpg) |
| 14:33:36 | [143336-menu-no-status-web-web-menu.jpg](143336-menu-no-status-web-web-menu.jpg) |
| 14:36:13 | [143613-hairline-preview-hairline-ada-thinning-crown-front.jpg](143613-hairline-preview-hairline-ada-thinning-crown-front.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ada-both-front.jpg](143614-hairline-preview-hairline-ada-both-front.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ada-both-threeq-top.jpg](143614-hairline-preview-hairline-ada-both-threeq-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ada-both-top.jpg](143614-hairline-preview-hairline-ada-both-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ada-thinning-crown-threeq-top.jpg](143614-hairline-preview-hairline-ada-thinning-crown-threeq-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ada-thinning-crown-top.jpg](143614-hairline-preview-hairline-ada-thinning-crown-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-both-front.jpg](143614-hairline-preview-hairline-ben-both-front.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-both-threeq-top.jpg](143614-hairline-preview-hairline-ben-both-threeq-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-both-top.jpg](143614-hairline-preview-hairline-ben-both-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-thinning-crown-front.jpg](143614-hairline-preview-hairline-ben-thinning-crown-front.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-thinning-crown-threeq-top.jpg](143614-hairline-preview-hairline-ben-thinning-crown-threeq-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-ben-thinning-crown-top.jpg](143614-hairline-preview-hairline-ben-thinning-crown-top.jpg) |
| 14:36:14 | [143614-hairline-preview-hairline-cleo-receding-front.jpg](143614-hairline-preview-hairline-cleo-receding-front.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-both-front.jpg](143615-hairline-preview-hairline-cleo-both-front.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-both-threeq-top.jpg](143615-hairline-preview-hairline-cleo-both-threeq-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-both-top.jpg](143615-hairline-preview-hairline-cleo-both-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-thinning-crown-front.jpg](143615-hairline-preview-hairline-cleo-thinning-crown-front.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-thinning-crown-threeq-top.jpg](143615-hairline-preview-hairline-cleo-thinning-crown-threeq-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-cleo-thinning-crown-top.jpg](143615-hairline-preview-hairline-cleo-thinning-crown-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-both-front.jpg](143615-hairline-preview-hairline-dag-both-front.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-both-threeq-top.jpg](143615-hairline-preview-hairline-dag-both-threeq-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-both-top.jpg](143615-hairline-preview-hairline-dag-both-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-thinning-crown-front.jpg](143615-hairline-preview-hairline-dag-thinning-crown-front.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-thinning-crown-threeq-top.jpg](143615-hairline-preview-hairline-dag-thinning-crown-threeq-top.jpg) |
| 14:36:15 | [143615-hairline-preview-hairline-dag-thinning-crown-top.jpg](143615-hairline-preview-hairline-dag-thinning-crown-top.jpg) |
| 14:36:16 | [143616-hairline-preview-hairline-eda-both-front.jpg](143616-hairline-preview-hairline-eda-both-front.jpg) |
| 14:36:16 | [143616-hairline-preview-hairline-eda-both-threeq-top.jpg](143616-hairline-preview-hairline-eda-both-threeq-top.jpg) |
| 14:36:16 | [143616-hairline-preview-hairline-eda-thinning-crown-front.jpg](143616-hairline-preview-hairline-eda-thinning-crown-front.jpg) |
| 14:36:16 | [143616-hairline-preview-hairline-eda-thinning-crown-threeq-top.jpg](143616-hairline-preview-hairline-eda-thinning-crown-threeq-top.jpg) |
| 14:36:16 | [143616-hairline-preview-hairline-eda-thinning-crown-top.jpg](143616-hairline-preview-hairline-eda-thinning-crown-top.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-eda-both-top.jpg](143617-hairline-preview-hairline-eda-both-top.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-both-front.jpg](143617-hairline-preview-hairline-fin-both-front.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-both-threeq-top.jpg](143617-hairline-preview-hairline-fin-both-threeq-top.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-both-top.jpg](143617-hairline-preview-hairline-fin-both-top.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-thinning-crown-front.jpg](143617-hairline-preview-hairline-fin-thinning-crown-front.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-thinning-crown-threeq-top.jpg](143617-hairline-preview-hairline-fin-thinning-crown-threeq-top.jpg) |
| 14:36:17 | [143617-hairline-preview-hairline-fin-thinning-crown-top.jpg](143617-hairline-preview-hairline-fin-thinning-crown-top.jpg) |
| 14:52:35 | [145235-c698eeab-dirty-shot-ocw.jpg](145235-c698eeab-dirty-shot-ocw.jpg) |
| 14:52:46 | [145246-c698eeab-dirty-shot-wayland-ocw-wayland.jpg](145246-c698eeab-dirty-shot-wayland-ocw-wayland.jpg) |
| 14:54:12 | [145412-c698eeab-dirty-shot-wayland-hairline-v30-full-front.jpg](145412-c698eeab-dirty-shot-wayland-hairline-v30-full-front.jpg) |
| 14:54:24 | [145424-c698eeab-dirty-shot-wayland-hairline-v30-full-top.jpg](145424-c698eeab-dirty-shot-wayland-hairline-v30-full-top.jpg) |
| 14:54:37 | [145437-c698eeab-dirty-shot-wayland-hairline-v30-receding-front.jpg](145437-c698eeab-dirty-shot-wayland-hairline-v30-receding-front.jpg) |
| 14:54:49 | [145449-c698eeab-dirty-shot-wayland-hairline-v30-receding-top.jpg](145449-c698eeab-dirty-shot-wayland-hairline-v30-receding-top.jpg) |
| 14:55:01 | [145501-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-front.jpg](145501-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-front.jpg) |
| 14:55:13 | [145513-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-top.jpg](145513-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-top.jpg) |
| 14:55:26 | [145526-c698eeab-dirty-shot-wayland-hairline-v30-both-front.jpg](145526-c698eeab-dirty-shot-wayland-hairline-v30-both-front.jpg) |
| 14:55:38 | [145538-c698eeab-dirty-shot-wayland-hairline-v30-both-top.jpg](145538-c698eeab-dirty-shot-wayland-hairline-v30-both-top.jpg) |
| 14:55:51 | [145551-c698eeab-dirty-shot-wayland-hairline-w50-full-front.jpg](145551-c698eeab-dirty-shot-wayland-hairline-w50-full-front.jpg) |
| 14:56:03 | [145603-c698eeab-dirty-shot-wayland-hairline-w50-full-top.jpg](145603-c698eeab-dirty-shot-wayland-hairline-w50-full-top.jpg) |
| 14:56:16 | [145616-c698eeab-dirty-shot-wayland-hairline-w50-receding-front.jpg](145616-c698eeab-dirty-shot-wayland-hairline-w50-receding-front.jpg) |
| 14:56:28 | [145628-c698eeab-dirty-shot-wayland-hairline-w50-receding-top.jpg](145628-c698eeab-dirty-shot-wayland-hairline-w50-receding-top.jpg) |
| 14:56:41 | [145641-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-front.jpg](145641-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-front.jpg) |
| 14:56:53 | [145653-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-top.jpg](145653-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-top.jpg) |
| 14:57:05 | [145705-c698eeab-dirty-shot-wayland-hairline-w50-both-front.jpg](145705-c698eeab-dirty-shot-wayland-hairline-w50-both-front.jpg) |
| 14:57:17 | [145717-c698eeab-dirty-shot-wayland-hairline-w50-both-top.jpg](145717-c698eeab-dirty-shot-wayland-hairline-w50-both-top.jpg) |
| 14:57:30 | [145730-c698eeab-dirty-shot-wayland-hairline-x70-full-front.jpg](145730-c698eeab-dirty-shot-wayland-hairline-x70-full-front.jpg) |
| 14:57:42 | [145742-c698eeab-dirty-shot-wayland-hairline-x70-full-top.jpg](145742-c698eeab-dirty-shot-wayland-hairline-x70-full-top.jpg) |
| 14:57:54 | [145754-c698eeab-dirty-shot-wayland-hairline-x70-receding-front.jpg](145754-c698eeab-dirty-shot-wayland-hairline-x70-receding-front.jpg) |
| 14:58:06 | [145806-c698eeab-dirty-shot-wayland-hairline-x70-receding-top.jpg](145806-c698eeab-dirty-shot-wayland-hairline-x70-receding-top.jpg) |
| 14:58:19 | [145819-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-front.jpg](145819-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-front.jpg) |
| 14:58:31 | [145831-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-top.jpg](145831-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-top.jpg) |
| 14:58:43 | [145843-c698eeab-dirty-shot-wayland-hairline-x70-both-front.jpg](145843-c698eeab-dirty-shot-wayland-hairline-x70-both-front.jpg) |
| 14:58:55 | [145855-c698eeab-dirty-shot-wayland-hairline-x70-both-top.jpg](145855-c698eeab-dirty-shot-wayland-hairline-x70-both-top.jpg) |
| 14:59:07 | [145907-c698eeab-dirty-shot-wayland-hairline-y60-full-front.jpg](145907-c698eeab-dirty-shot-wayland-hairline-y60-full-front.jpg) |
| 14:59:19 | [145919-c698eeab-dirty-shot-wayland-hairline-y60-full-top.jpg](145919-c698eeab-dirty-shot-wayland-hairline-y60-full-top.jpg) |
| 14:59:31 | [145931-c698eeab-dirty-shot-wayland-hairline-y60-receding-front.jpg](145931-c698eeab-dirty-shot-wayland-hairline-y60-receding-front.jpg) |
| 14:59:43 | [145943-c698eeab-dirty-shot-wayland-hairline-y60-receding-top.jpg](145943-c698eeab-dirty-shot-wayland-hairline-y60-receding-top.jpg) |
| 14:59:56 | [145956-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-front.jpg](145956-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-front.jpg) |
| 15:00:08 | [150008-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-top.jpg](150008-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-top.jpg) |
| 15:00:20 | [150020-c698eeab-dirty-shot-wayland-hairline-y60-both-front.jpg](150020-c698eeab-dirty-shot-wayland-hairline-y60-both-front.jpg) |
| 15:00:32 | [150032-c698eeab-dirty-shot-wayland-hairline-y60-both-top.jpg](150032-c698eeab-dirty-shot-wayland-hairline-y60-both-top.jpg) |
| 15:00:44 | [150044-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-front.jpg](150044-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-front.jpg) |
| 15:00:56 | [150056-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-top.jpg](150056-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-top.jpg) |
| 15:01:07 | [150107-c698eeab-dirty-shot-wayland-hairline-editor-page.jpg](150107-c698eeab-dirty-shot-wayland-hairline-editor-page.jpg) |
| 15:01:16 | [150116-hr-sensor-A-end.jpg](150116-hr-sensor-A-end.jpg) |
| 15:01:50 | [150150-hr-sensor-B-end.jpg](150150-hr-sensor-B-end.jpg) |
| 15:01:51 | [150151-c698eeab-dirty-shot-wayland-hairline-v30-full-front.jpg](150151-c698eeab-dirty-shot-wayland-hairline-v30-full-front.jpg) |
| 15:01:52 | [150152-hr-sensor-B-1-no-ant-key.png](150152-hr-sensor-B-1-no-ant-key.png) |
| 15:02:03 | [150203-c698eeab-dirty-shot-wayland-hairline-v30-full-top.jpg](150203-c698eeab-dirty-shot-wayland-hairline-v30-full-top.jpg) |
| 15:02:15 | [150215-c698eeab-dirty-shot-wayland-hairline-v30-receding-front.jpg](150215-c698eeab-dirty-shot-wayland-hairline-v30-receding-front.jpg) |
| 15:02:27 | [150227-c698eeab-dirty-shot-wayland-hairline-v30-receding-top.jpg](150227-c698eeab-dirty-shot-wayland-hairline-v30-receding-top.jpg) |
| 15:02:34 | [150234-hr-sensor-C-end.jpg](150234-hr-sensor-C-end.jpg) |
| 15:02:39 | [150239-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-front.jpg](150239-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-front.jpg) |
| 15:02:51 | [150251-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-top.jpg](150251-c698eeab-dirty-shot-wayland-hairline-v30-thinning-crown-top.jpg) |
| 15:03:03 | [150303-c698eeab-dirty-shot-wayland-hairline-v30-both-front.jpg](150303-c698eeab-dirty-shot-wayland-hairline-v30-both-front.jpg) |
| 15:03:14 | [150314-c698eeab-dirty-shot-wayland-hairline-v30-both-top.jpg](150314-c698eeab-dirty-shot-wayland-hairline-v30-both-top.jpg) |
| 15:03:26 | [150326-c698eeab-dirty-shot-wayland-hairline-w50-full-front.jpg](150326-c698eeab-dirty-shot-wayland-hairline-w50-full-front.jpg) |
| 15:03:37 | [150337-c698eeab-dirty-shot-wayland-hairline-w50-full-top.jpg](150337-c698eeab-dirty-shot-wayland-hairline-w50-full-top.jpg) |
| 15:03:49 | [150349-c698eeab-dirty-shot-wayland-hairline-w50-receding-front.jpg](150349-c698eeab-dirty-shot-wayland-hairline-w50-receding-front.jpg) |
| 15:04:01 | [150401-c698eeab-dirty-shot-wayland-hairline-w50-receding-top.jpg](150401-c698eeab-dirty-shot-wayland-hairline-w50-receding-top.jpg) |
| 15:04:12 | [150412-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-front.jpg](150412-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-front.jpg) |
| 15:04:24 | [150424-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-top.jpg](150424-c698eeab-dirty-shot-wayland-hairline-w50-thinning-crown-top.jpg) |
| 15:04:36 | [150436-c698eeab-dirty-shot-wayland-hairline-w50-both-front.jpg](150436-c698eeab-dirty-shot-wayland-hairline-w50-both-front.jpg) |
| 15:04:48 | [150448-c698eeab-dirty-shot-wayland-hairline-w50-both-top.jpg](150448-c698eeab-dirty-shot-wayland-hairline-w50-both-top.jpg) |
| 15:05:00 | [150500-c698eeab-dirty-shot-wayland-hairline-x70-full-front.jpg](150500-c698eeab-dirty-shot-wayland-hairline-x70-full-front.jpg) |
| 15:05:12 | [150512-c698eeab-dirty-shot-wayland-hairline-x70-full-top.jpg](150512-c698eeab-dirty-shot-wayland-hairline-x70-full-top.jpg) |
| 15:05:24 | [150524-c698eeab-dirty-shot-wayland-hairline-x70-receding-front.jpg](150524-c698eeab-dirty-shot-wayland-hairline-x70-receding-front.jpg) |
| 15:05:36 | [150536-c698eeab-dirty-shot-wayland-hairline-x70-receding-top.jpg](150536-c698eeab-dirty-shot-wayland-hairline-x70-receding-top.jpg) |
| 15:05:47 | [150547-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-front.jpg](150547-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-front.jpg) |
| 15:05:59 | [150559-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-top.jpg](150559-c698eeab-dirty-shot-wayland-hairline-x70-thinning-crown-top.jpg) |
| 15:06:11 | [150611-c698eeab-dirty-shot-wayland-hairline-x70-both-front.jpg](150611-c698eeab-dirty-shot-wayland-hairline-x70-both-front.jpg) |
| 15:06:23 | [150623-c698eeab-dirty-shot-wayland-hairline-x70-both-top.jpg](150623-c698eeab-dirty-shot-wayland-hairline-x70-both-top.jpg) |
| 15:06:35 | [150635-c698eeab-dirty-shot-wayland-hairline-y60-full-front.jpg](150635-c698eeab-dirty-shot-wayland-hairline-y60-full-front.jpg) |
| 15:06:46 | [150646-c698eeab-dirty-shot-wayland-hairline-y60-full-top.jpg](150646-c698eeab-dirty-shot-wayland-hairline-y60-full-top.jpg) |
| 15:06:58 | [150658-c698eeab-dirty-shot-wayland-hairline-y60-receding-front.jpg](150658-c698eeab-dirty-shot-wayland-hairline-y60-receding-front.jpg) |
| 15:07:09 | [150709-c698eeab-dirty-shot-wayland-hairline-y60-receding-top.jpg](150709-c698eeab-dirty-shot-wayland-hairline-y60-receding-top.jpg) |
| 15:07:21 | [150721-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-front.jpg](150721-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-front.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-.mic.wav](150728-web-echo-web-echo-.mic.wav) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-echo-bot.jpg](150728-web-echo-web-echo-desktop-echo-bot.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-live.jpg](150728-web-echo-web-echo-desktop-live.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-no-server.jpg](150728-web-echo-web-echo-desktop-no-server.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-playback.jpg](150728-web-echo-web-echo-desktop-playback.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-recording.jpg](150728-web-echo-web-echo-desktop-recording.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-desktop-threshold.jpg](150728-web-echo-web-echo-desktop-threshold.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-echo-bot.jpg](150728-web-echo-web-echo-phone-echo-bot.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-live.jpg](150728-web-echo-web-echo-phone-live.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-no-server.jpg](150728-web-echo-web-echo-phone-no-server.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-playback.jpg](150728-web-echo-web-echo-phone-playback.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-recording.jpg](150728-web-echo-web-echo-phone-recording.jpg) |
| 15:07:28 | [150728-web-echo-web-echo-phone-threshold.jpg](150728-web-echo-web-echo-phone-threshold.jpg) |
| 15:07:33 | [150733-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-top.jpg](150733-c698eeab-dirty-shot-wayland-hairline-y60-thinning-crown-top.jpg) |
| 15:07:44 | [150744-c698eeab-dirty-shot-wayland-hairline-y60-both-front.jpg](150744-c698eeab-dirty-shot-wayland-hairline-y60-both-front.jpg) |
| 15:07:56 | [150756-c698eeab-dirty-shot-wayland-hairline-y60-both-top.jpg](150756-c698eeab-dirty-shot-wayland-hairline-y60-both-top.jpg) |
| 15:08:07 | [150807-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-front.jpg](150807-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-front.jpg) |
| 15:08:08 | [150808-hr-sensor-A-1-settings.png](150808-hr-sensor-A-1-settings.png) |
| 15:08:09 | [150809-hr-sensor-A-2-unpaired.png](150809-hr-sensor-A-2-unpaired.png) |
| 15:08:13 | [150813-hr-sensor-A-3-discover-mixed.png](150813-hr-sensor-A-3-discover-mixed.png) |
| 15:08:15 | [150815-hr-sensor-A-4-found-sensor.png](150815-hr-sensor-A-4-found-sensor.png) |
| 15:08:19 | [150819-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-top.jpg](150819-c698eeab-dirty-shot-wayland-hairline-zoe70-by-age-top.jpg) |
| 15:08:19 | [150819-hr-sensor-A-5-paired-ant.png](150819-hr-sensor-A-5-paired-ant.png) |
| 15:08:24 | [150824-hr-sensor-A-6-ride-hud.png](150824-hr-sensor-A-6-ride-hud.png) |
| 15:08:30 | [150830-c698eeab-dirty-shot-wayland-hairline-editor-page.jpg](150830-c698eeab-dirty-shot-wayland-hairline-editor-page.jpg) |
| 15:09:41 | [150941-hr-sensor-A-end.jpg](150941-hr-sensor-A-end.jpg) |
| 15:10:07 | [151007-hr-sensor-B-1-no-ant-key.png](151007-hr-sensor-B-1-no-ant-key.png) |
| 15:10:12 | [151012-hr-sensor-B-2-discover-bluetooth-only.png](151012-hr-sensor-B-2-discover-bluetooth-only.png) |
| 15:10:18 | [151018-hr-sensor-B-3-paired-bluetooth.png](151018-hr-sensor-B-3-paired-bluetooth.png) |
| 15:10:54 | [151054-hr-sensor-B-end.jpg](151054-hr-sensor-B-end.jpg) |
| 15:11:28 | [151128-hr-sensor-C-1-reconnected-portrait.png](151128-hr-sensor-C-1-reconnected-portrait.png) |
| 15:11:49 | [151149-hr-sensor-C-end.jpg](151149-hr-sensor-C-end.jpg) |
| 15:26:15 | [152615-c2c6d550-shot-wayland-menu-audio-voice.jpg](152615-c2c6d550-shot-wayland-menu-audio-voice.jpg) |
| 15:29:03 | [152903-c2c6d550-shot-wayland-menu-echo-test.jpg](152903-c2c6d550-shot-wayland-menu-echo-test.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-discover-phone.jpg](153332-web-web-ble-hr-hr-discover-phone.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-discover.jpg](153332-web-web-ble-hr-hr-discover.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-nobt-phone.jpg](153332-web-web-ble-hr-hr-nobt-phone.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-nobt.jpg](153332-web-web-ble-hr-hr-nobt.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-paired-phone.jpg](153332-web-web-ble-hr-hr-paired-phone.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-paired.jpg](153332-web-web-ble-hr-hr-paired.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-settings.jpg](153332-web-web-ble-hr-hr-settings.jpg) |
| 15:33:32 | [153332-web-web-ble-hr-hr-unpaired.jpg](153332-web-web-ble-hr-hr-unpaired.jpg) |
| 15:34:22 | [153422-c2c6d550-shot-wayland-menu-echo-test-record.jpg](153422-c2c6d550-shot-wayland-menu-echo-test-record.jpg) |
| 15:34:34 | [153434-c2c6d550-shot-wayland-menu-echo-test-echo-bot.jpg](153434-c2c6d550-shot-wayland-menu-echo-test-echo-bot.jpg) |
| 15:34:43 | [153443-c2c6d550-shot-wayland-menu-echo-test-clip.jpg](153443-c2c6d550-shot-wayland-menu-echo-test-clip.jpg) |
| 15:35:08 | [153508-echo-server-echo-server.jpg](153508-echo-server-echo-server.jpg) |
| 15:35:35 | [153535-c2c6d550-video-wayland-menu-echo-test-video.jpg](153535-c2c6d550-video-wayland-menu-echo-test-video.jpg) |
| 15:35:35 | [153535-c2c6d550-video-wayland-menu-echo-test-video.mp4](153535-c2c6d550-video-wayland-menu-echo-test-video.mp4) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-bare-dark-front.png](160129-face-shapes-preview-shape-classic-bare-dark-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-bare-dark-three-quarter.png](160129-face-shapes-preview-shape-classic-bare-dark-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-bare-front.png](160129-face-shapes-preview-shape-classic-bare-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-bare-side.png](160129-face-shapes-preview-shape-classic-bare-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-bare-three-quarter.png](160129-face-shapes-preview-shape-classic-bare-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-beard-front.png](160129-face-shapes-preview-shape-classic-beard-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-beard-three-quarter.png](160129-face-shapes-preview-shape-classic-beard-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-blink-front.png](160129-face-shapes-preview-shape-classic-blink-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-blink-three-quarter.png](160129-face-shapes-preview-shape-classic-blink-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-glasses-front.png](160129-face-shapes-preview-shape-classic-glasses-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-glasses-three-quarter.png](160129-face-shapes-preview-shape-classic-glasses-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-helmet-front.png](160129-face-shapes-preview-shape-classic-helmet-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-helmet-side.png](160129-face-shapes-preview-shape-classic-helmet-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-classic-helmet-three-quarter.png](160129-face-shapes-preview-shape-classic-helmet-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-bare-dark-front.png](160129-face-shapes-preview-shape-fine-bare-dark-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-bare-dark-three-quarter.png](160129-face-shapes-preview-shape-fine-bare-dark-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-bare-front.png](160129-face-shapes-preview-shape-fine-bare-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-bare-side.png](160129-face-shapes-preview-shape-fine-bare-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-bare-three-quarter.png](160129-face-shapes-preview-shape-fine-bare-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-beard-front.png](160129-face-shapes-preview-shape-fine-beard-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-beard-three-quarter.png](160129-face-shapes-preview-shape-fine-beard-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-blink-front.png](160129-face-shapes-preview-shape-fine-blink-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-blink-three-quarter.png](160129-face-shapes-preview-shape-fine-blink-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-glasses-front.png](160129-face-shapes-preview-shape-fine-glasses-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-glasses-three-quarter.png](160129-face-shapes-preview-shape-fine-glasses-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-helmet-front.png](160129-face-shapes-preview-shape-fine-helmet-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-helmet-side.png](160129-face-shapes-preview-shape-fine-helmet-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-fine-helmet-three-quarter.png](160129-face-shapes-preview-shape-fine-helmet-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-bare-dark-front.png](160129-face-shapes-preview-shape-long-bare-dark-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-bare-dark-three-quarter.png](160129-face-shapes-preview-shape-long-bare-dark-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-bare-front.png](160129-face-shapes-preview-shape-long-bare-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-bare-side.png](160129-face-shapes-preview-shape-long-bare-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-bare-three-quarter.png](160129-face-shapes-preview-shape-long-bare-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-beard-front.png](160129-face-shapes-preview-shape-long-beard-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-beard-three-quarter.png](160129-face-shapes-preview-shape-long-beard-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-blink-front.png](160129-face-shapes-preview-shape-long-blink-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-blink-three-quarter.png](160129-face-shapes-preview-shape-long-blink-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-glasses-front.png](160129-face-shapes-preview-shape-long-glasses-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-glasses-three-quarter.png](160129-face-shapes-preview-shape-long-glasses-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-helmet-front.png](160129-face-shapes-preview-shape-long-helmet-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-helmet-side.png](160129-face-shapes-preview-shape-long-helmet-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-long-helmet-three-quarter.png](160129-face-shapes-preview-shape-long-helmet-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-bare-dark-front.png](160129-face-shapes-preview-shape-round-bare-dark-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-bare-dark-three-quarter.png](160129-face-shapes-preview-shape-round-bare-dark-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-bare-front.png](160129-face-shapes-preview-shape-round-bare-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-bare-side.png](160129-face-shapes-preview-shape-round-bare-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-bare-three-quarter.png](160129-face-shapes-preview-shape-round-bare-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-beard-front.png](160129-face-shapes-preview-shape-round-beard-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-beard-three-quarter.png](160129-face-shapes-preview-shape-round-beard-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-blink-front.png](160129-face-shapes-preview-shape-round-blink-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-blink-three-quarter.png](160129-face-shapes-preview-shape-round-blink-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-glasses-front.png](160129-face-shapes-preview-shape-round-glasses-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-glasses-three-quarter.png](160129-face-shapes-preview-shape-round-glasses-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-helmet-front.png](160129-face-shapes-preview-shape-round-helmet-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-helmet-side.png](160129-face-shapes-preview-shape-round-helmet-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-round-helmet-three-quarter.png](160129-face-shapes-preview-shape-round-helmet-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-bare-dark-front.png](160129-face-shapes-preview-shape-square-bare-dark-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-bare-dark-three-quarter.png](160129-face-shapes-preview-shape-square-bare-dark-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-bare-front.png](160129-face-shapes-preview-shape-square-bare-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-bare-side.png](160129-face-shapes-preview-shape-square-bare-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-bare-three-quarter.png](160129-face-shapes-preview-shape-square-bare-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-beard-front.png](160129-face-shapes-preview-shape-square-beard-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-beard-three-quarter.png](160129-face-shapes-preview-shape-square-beard-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-blink-front.png](160129-face-shapes-preview-shape-square-blink-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-blink-three-quarter.png](160129-face-shapes-preview-shape-square-blink-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-glasses-front.png](160129-face-shapes-preview-shape-square-glasses-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-glasses-three-quarter.png](160129-face-shapes-preview-shape-square-glasses-three-quarter.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-helmet-front.png](160129-face-shapes-preview-shape-square-helmet-front.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-helmet-side.png](160129-face-shapes-preview-shape-square-helmet-side.png) |
| 16:01:29 | [160129-face-shapes-preview-shape-square-helmet-three-quarter.png](160129-face-shapes-preview-shape-square-helmet-three-quarter.png) |
| 16:05:16 | [160516-web-web-ble-hr-hr-discover-phone.jpg](160516-web-web-ble-hr-hr-discover-phone.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-discover.jpg](160516-web-web-ble-hr-hr-discover.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-nobt-phone.jpg](160516-web-web-ble-hr-hr-nobt-phone.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-nobt.jpg](160516-web-web-ble-hr-hr-nobt.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-paired-phone.jpg](160516-web-web-ble-hr-hr-paired-phone.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-paired.jpg](160516-web-web-ble-hr-hr-paired.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-settings.jpg](160516-web-web-ble-hr-hr-settings.jpg) |
| 16:05:16 | [160516-web-web-ble-hr-hr-unpaired.jpg](160516-web-web-ble-hr-hr-unpaired.jpg) |
| 16:12:24 | [161224-web-web-calendar-select.jpg](161224-web-web-calendar-select.jpg) |
| 16:12:24 | [161224-web-web-calendar.jpg](161224-web-web-calendar.jpg) |
| 16:12:24 | [161224-web-web-console.jpg](161224-web-web-console.jpg) |
| 16:12:24 | [161224-web-web-damage-crash.jpg](161224-web-web-damage-crash.jpg) |
| 16:12:24 | [161224-web-web-damage-fresh.jpg](161224-web-web-damage-fresh.jpg) |
| 16:12:24 | [161224-web-web-devices-collapsed.jpg](161224-web-web-devices-collapsed.jpg) |
| 16:12:24 | [161224-web-web-devices-expanded.jpg](161224-web-web-devices-expanded.jpg) |
| 16:12:24 | [161224-web-web-downloads-OCW-2026-11-29-16-13-53.jpg](161224-web-web-downloads-OCW-2026-11-29-16-13-53.jpg) |
| 16:12:24 | [161224-web-web-downloads-ocw-2026-11-29-16-14-21.webm](161224-web-web-downloads-ocw-2026-11-29-16-14-21.webm) |
| 16:12:24 | [161224-web-web-gamepad.jpg](161224-web-web-gamepad.jpg) |
| 16:12:24 | [161224-web-web-gps.jpg](161224-web-web-gps.jpg) |
| 16:12:24 | [161224-web-web-history-delete.jpg](161224-web-web-history-delete.jpg) |
| 16:12:24 | [161224-web-web-history-ride-file.jpg](161224-web-web-history-ride-file.jpg) |
| 16:12:24 | [161224-web-web-history-ride-map.jpg](161224-web-web-history-ride-map.jpg) |
| 16:12:24 | [161224-web-web-hud.jpg](161224-web-web-hud.jpg) |
| 16:12:24 | [161224-web-web-input-mapping-capture.jpg](161224-web-web-input-mapping-capture.jpg) |
| 16:12:24 | [161224-web-web-input-mapping-junctions.jpg](161224-web-web-input-mapping-junctions.jpg) |
| 16:12:24 | [161224-web-web-input-mapping-swapped.jpg](161224-web-web-input-mapping-swapped.jpg) |
| 16:12:24 | [161224-web-web-input-mapping.jpg](161224-web-web-input-mapping.jpg) |
| 16:12:24 | [161224-web-web-join.jpg](161224-web-web-join.jpg) |
| 16:12:24 | [161224-web-web-menu.jpg](161224-web-web-menu.jpg) |
| 16:12:24 | [161224-web-web-photo-preview.jpg](161224-web-web-photo-preview.jpg) |
| 16:12:24 | [161224-web-web-ride.jpg](161224-web-web-ride.jpg) |
| 16:12:24 | [161224-web-web-riders.jpg](161224-web-web-riders.jpg) |
| 16:12:24 | [161224-web-web-settings.jpg](161224-web-web-settings.jpg) |
| 16:12:24 | [161224-web-web-strava-recording-downloaded.jpg](161224-web-web-strava-recording-downloaded.jpg) |
| 16:12:24 | [161224-web-web-strava-recording-saved-to-folder.jpg](161224-web-web-strava-recording-saved-to-folder.jpg) |
| 16:12:24 | [161224-web-web-strava-recording.jpg](161224-web-web-strava-recording.jpg) |
| 16:12:24 | [161224-web-web-strava-row.jpg](161224-web-web-strava-row.jpg) |
| 16:12:24 | [161224-web-web-strava-steps.jpg](161224-web-web-strava-steps.jpg) |
| 16:12:24 | [161224-web-web-touch-hints.jpg](161224-web-web-touch-hints.jpg) |
| 16:12:24 | [161224-web-web-touch-hold.jpg](161224-web-web-touch-hold.jpg) |
| 16:12:24 | [161224-web-web-unicorn-flight.jpg](161224-web-web-unicorn-flight.jpg) |
| 16:12:24 | [161224-web-web-unicorn-inspect.jpg](161224-web-web-unicorn-inspect.jpg) |
| 16:12:24 | [161224-web-web-unicorn-menu.jpg](161224-web-web-unicorn-menu.jpg) |
| 16:12:24 | [161224-web-web-weather.jpg](161224-web-web-weather.jpg) |
| 16:12:24 | [161224-web-web-workout-map.jpg](161224-web-web-workout-map.jpg) |
| 16:12:24 | [161224-web-web.jpg](161224-web-web.jpg) |
| 16:16:09 | [161609-echo-server-echo-server.jpg](161609-echo-server-echo-server.jpg) |
| 16:24:59 | [162459-08059e10-dirty-shot-wayland-char2-face-glasses-front.jpg](162459-08059e10-dirty-shot-wayland-char2-face-glasses-front.jpg) |
| 16:25:31 | [162531-08059e10-dirty-shot-wayland-char2-tiles-age.jpg](162531-08059e10-dirty-shot-wayland-char2-tiles-age.jpg) |
| 16:25:42 | [162542-08059e10-dirty-shot-wayland-fshape-classic-front.jpg](162542-08059e10-dirty-shot-wayland-fshape-classic-front.jpg) |
| 16:25:52 | [162552-08059e10-dirty-shot-wayland-fshape-classic-threeq.jpg](162552-08059e10-dirty-shot-wayland-fshape-classic-threeq.jpg) |
| 16:26:02 | [162602-08059e10-dirty-shot-wayland-fshape-fine-front.jpg](162602-08059e10-dirty-shot-wayland-fshape-fine-front.jpg) |
| 16:26:13 | [162613-08059e10-dirty-shot-wayland-fshape-fine-threeq.jpg](162613-08059e10-dirty-shot-wayland-fshape-fine-threeq.jpg) |
| 16:26:23 | [162623-08059e10-dirty-shot-wayland-fshape-square-front.jpg](162623-08059e10-dirty-shot-wayland-fshape-square-front.jpg) |
| 16:26:34 | [162634-08059e10-dirty-shot-wayland-fshape-square-threeq.jpg](162634-08059e10-dirty-shot-wayland-fshape-square-threeq.jpg) |
| 16:26:44 | [162644-08059e10-dirty-shot-wayland-fshape-round-front.jpg](162644-08059e10-dirty-shot-wayland-fshape-round-front.jpg) |
| 16:26:55 | [162655-08059e10-dirty-shot-wayland-fshape-round-threeq.jpg](162655-08059e10-dirty-shot-wayland-fshape-round-threeq.jpg) |
| 16:27:05 | [162705-08059e10-dirty-shot-wayland-fshape-long-front.jpg](162705-08059e10-dirty-shot-wayland-fshape-long-front.jpg) |
| 16:27:16 | [162716-08059e10-dirty-shot-wayland-fshape-long-threeq.jpg](162716-08059e10-dirty-shot-wayland-fshape-long-threeq.jpg) |
| 16:27:47 | [162747-08059e10-dirty-shot-wayland-fshape-tiles.jpg](162747-08059e10-dirty-shot-wayland-fshape-tiles.jpg) |
| 16:27:58 | [162758-08059e10-dirty-shot-wayland-fshape-blink-half.jpg](162758-08059e10-dirty-shot-wayland-fshape-blink-half.jpg) |
| 16:28:08 | [162808-08059e10-dirty-shot-wayland-fshape-blink-closed.jpg](162808-08059e10-dirty-shot-wayland-fshape-blink-closed.jpg) |
| 16:28:56 | [162856-08059e10-dirty-video-wayland-fshape-blink-video.jpg](162856-08059e10-dirty-video-wayland-fshape-blink-video.jpg) |
| 16:28:56 | [162856-08059e10-dirty-video-wayland-fshape-blink-video.mp4](162856-08059e10-dirty-video-wayland-fshape-blink-video.mp4) |
| 16:30:01 | [163001-08059e10-dirty-shot-ocw.jpg](163001-08059e10-dirty-shot-ocw.jpg) |
| 16:30:11 | [163011-08059e10-dirty-shot-wayland-ocw-wayland.jpg](163011-08059e10-dirty-shot-wayland-ocw-wayland.jpg) |
| 18:11:20 | [181120-web-web-calendar-select.jpg](181120-web-web-calendar-select.jpg) |
| 18:11:20 | [181120-web-web-calendar.jpg](181120-web-web-calendar.jpg) |
| 18:11:20 | [181120-web-web-console.jpg](181120-web-web-console.jpg) |
| 18:11:20 | [181120-web-web-damage-crash.jpg](181120-web-web-damage-crash.jpg) |
| 18:11:20 | [181120-web-web-damage-fresh.jpg](181120-web-web-damage-fresh.jpg) |
| 18:11:20 | [181120-web-web-devices-collapsed.jpg](181120-web-web-devices-collapsed.jpg) |
| 18:11:20 | [181120-web-web-devices-expanded.jpg](181120-web-web-devices-expanded.jpg) |
| 18:11:20 | [181120-web-web-downloads-OCW-2026-11-29-18-12-50.jpg](181120-web-web-downloads-OCW-2026-11-29-18-12-50.jpg) |
| 18:11:20 | [181120-web-web-downloads-ocw-2026-11-29-18-13-18.webm](181120-web-web-downloads-ocw-2026-11-29-18-13-18.webm) |
| 18:11:20 | [181120-web-web-gamepad.jpg](181120-web-web-gamepad.jpg) |
| 18:11:20 | [181120-web-web-gps.jpg](181120-web-web-gps.jpg) |
| 18:11:20 | [181120-web-web-history-delete.jpg](181120-web-web-history-delete.jpg) |
| 18:11:20 | [181120-web-web-history-ride-file.jpg](181120-web-web-history-ride-file.jpg) |
| 18:11:20 | [181120-web-web-history-ride-map.jpg](181120-web-web-history-ride-map.jpg) |
| 18:11:20 | [181120-web-web-hud.jpg](181120-web-web-hud.jpg) |
| 18:11:20 | [181120-web-web-input-mapping-capture.jpg](181120-web-web-input-mapping-capture.jpg) |
| 18:11:20 | [181120-web-web-input-mapping-junctions.jpg](181120-web-web-input-mapping-junctions.jpg) |
| 18:11:20 | [181120-web-web-input-mapping-swapped.jpg](181120-web-web-input-mapping-swapped.jpg) |
| 18:11:20 | [181120-web-web-input-mapping.jpg](181120-web-web-input-mapping.jpg) |
| 18:11:20 | [181120-web-web-join.jpg](181120-web-web-join.jpg) |
| 18:11:20 | [181120-web-web-menu.jpg](181120-web-web-menu.jpg) |
| 18:11:20 | [181120-web-web-photo-preview.jpg](181120-web-web-photo-preview.jpg) |
| 18:11:20 | [181120-web-web-ride.jpg](181120-web-web-ride.jpg) |
| 18:11:20 | [181120-web-web-riders.jpg](181120-web-web-riders.jpg) |
| 18:11:20 | [181120-web-web-settings.jpg](181120-web-web-settings.jpg) |
| 18:11:20 | [181120-web-web-strava-recording-downloaded.jpg](181120-web-web-strava-recording-downloaded.jpg) |
| 18:11:20 | [181120-web-web-strava-recording-saved-to-folder.jpg](181120-web-web-strava-recording-saved-to-folder.jpg) |
| 18:11:20 | [181120-web-web-strava-recording.jpg](181120-web-web-strava-recording.jpg) |
| 18:11:20 | [181120-web-web-strava-row.jpg](181120-web-web-strava-row.jpg) |
| 18:11:20 | [181120-web-web-strava-steps.jpg](181120-web-web-strava-steps.jpg) |
| 18:11:20 | [181120-web-web-touch-hints.jpg](181120-web-web-touch-hints.jpg) |
| 18:11:20 | [181120-web-web-touch-hold.jpg](181120-web-web-touch-hold.jpg) |
| 18:11:20 | [181120-web-web-unicorn-flight.jpg](181120-web-web-unicorn-flight.jpg) |
| 18:11:20 | [181120-web-web-unicorn-inspect.jpg](181120-web-web-unicorn-inspect.jpg) |
| 18:11:20 | [181120-web-web-unicorn-menu.jpg](181120-web-web-unicorn-menu.jpg) |
| 18:11:20 | [181120-web-web-weather.jpg](181120-web-web-weather.jpg) |
| 18:11:20 | [181120-web-web-workout-map.jpg](181120-web-web-workout-map.jpg) |
| 18:11:20 | [181120-web-web.jpg](181120-web-web.jpg) |
| 18:14:19 | [181419-smoke-20261129-ftms-wayland.jpg](181419-smoke-20261129-ftms-wayland.jpg) |
| 18:14:19 | [181419-smoke-20261129-ftms-x11.jpg](181419-smoke-20261129-ftms-x11.jpg) |
| 18:23:22 | [182322-2e41748d-shot-ocw.jpg](182322-2e41748d-shot-ocw.jpg) |
| 18:23:32 | [182332-2e41748d-shot-wayland-ocw-wayland.jpg](182332-2e41748d-shot-wayland-ocw-wayland.jpg) |
| 18:31:44 | [183144-0458314d-dirty-shot-ocw.jpg](183144-0458314d-dirty-shot-ocw.jpg) |
| 18:31:54 | [183154-0458314d-dirty-shot-wayland-ocw-wayland.jpg](183154-0458314d-dirty-shot-wayland-ocw-wayland.jpg) |
| 18:52:16 | [185216-web-web-calendar-select.jpg](185216-web-web-calendar-select.jpg) |
| 18:52:16 | [185216-web-web-calendar.jpg](185216-web-web-calendar.jpg) |
| 18:52:16 | [185216-web-web-console.jpg](185216-web-web-console.jpg) |
| 18:52:16 | [185216-web-web-damage-crash.jpg](185216-web-web-damage-crash.jpg) |
| 18:52:16 | [185216-web-web-damage-fresh.jpg](185216-web-web-damage-fresh.jpg) |
| 18:52:16 | [185216-web-web-devices-collapsed.jpg](185216-web-web-devices-collapsed.jpg) |
| 18:52:16 | [185216-web-web-devices-expanded.jpg](185216-web-web-devices-expanded.jpg) |
| 18:52:16 | [185216-web-web-downloads-OCW-2026-11-29-18-53-54.jpg](185216-web-web-downloads-OCW-2026-11-29-18-53-54.jpg) |
| 18:52:16 | [185216-web-web-downloads-ocw-2026-11-29-18-54-24.webm](185216-web-web-downloads-ocw-2026-11-29-18-54-24.webm) |
| 18:52:16 | [185216-web-web-gamepad.jpg](185216-web-web-gamepad.jpg) |
| 18:52:16 | [185216-web-web-gps.jpg](185216-web-web-gps.jpg) |
| 18:52:16 | [185216-web-web-history-delete.jpg](185216-web-web-history-delete.jpg) |
| 18:52:16 | [185216-web-web-history-ride-file.jpg](185216-web-web-history-ride-file.jpg) |
| 18:52:16 | [185216-web-web-history-ride-map.jpg](185216-web-web-history-ride-map.jpg) |
| 18:52:16 | [185216-web-web-hud.jpg](185216-web-web-hud.jpg) |
| 18:52:16 | [185216-web-web-input-mapping-capture.jpg](185216-web-web-input-mapping-capture.jpg) |
| 18:52:16 | [185216-web-web-input-mapping-junctions.jpg](185216-web-web-input-mapping-junctions.jpg) |
| 18:52:16 | [185216-web-web-input-mapping-swapped.jpg](185216-web-web-input-mapping-swapped.jpg) |
| 18:52:16 | [185216-web-web-input-mapping.jpg](185216-web-web-input-mapping.jpg) |
| 18:52:16 | [185216-web-web-join.jpg](185216-web-web-join.jpg) |
| 18:52:16 | [185216-web-web-menu.jpg](185216-web-web-menu.jpg) |
| 18:52:16 | [185216-web-web-photo-preview.jpg](185216-web-web-photo-preview.jpg) |
| 18:52:16 | [185216-web-web-ride.jpg](185216-web-web-ride.jpg) |
| 18:52:16 | [185216-web-web-riders.jpg](185216-web-web-riders.jpg) |
| 18:52:16 | [185216-web-web-settings.jpg](185216-web-web-settings.jpg) |
| 18:52:16 | [185216-web-web-strava-recording-downloaded.jpg](185216-web-web-strava-recording-downloaded.jpg) |
| 18:52:16 | [185216-web-web-strava-recording-saved-to-folder.jpg](185216-web-web-strava-recording-saved-to-folder.jpg) |
| 18:52:16 | [185216-web-web-strava-recording.jpg](185216-web-web-strava-recording.jpg) |
| 18:52:16 | [185216-web-web-strava-row.jpg](185216-web-web-strava-row.jpg) |
| 18:52:16 | [185216-web-web-strava-steps.jpg](185216-web-web-strava-steps.jpg) |
| 18:52:16 | [185216-web-web-touch-hints.jpg](185216-web-web-touch-hints.jpg) |
| 18:52:16 | [185216-web-web-touch-hold.jpg](185216-web-web-touch-hold.jpg) |
| 18:52:16 | [185216-web-web-unicorn-flight.jpg](185216-web-web-unicorn-flight.jpg) |
| 18:52:16 | [185216-web-web-unicorn-inspect.jpg](185216-web-web-unicorn-inspect.jpg) |
| 18:52:16 | [185216-web-web-unicorn-menu.jpg](185216-web-web-unicorn-menu.jpg) |
| 18:52:16 | [185216-web-web-weather.jpg](185216-web-web-weather.jpg) |
| 18:52:16 | [185216-web-web-workout-map.jpg](185216-web-web-workout-map.jpg) |
| 18:52:16 | [185216-web-web.jpg](185216-web-web.jpg) |
| 19:25:11 | [192511-f30d8488-shot-ocw.jpg](192511-f30d8488-shot-ocw.jpg) |
| 19:25:20 | [192520-f30d8488-shot-wayland-ocw-wayland.jpg](192520-f30d8488-shot-wayland-ocw-wayland.jpg) |
| 19:40:59 | [194059-web-web-calendar-select.jpg](194059-web-web-calendar-select.jpg) |
| 19:40:59 | [194059-web-web-calendar.jpg](194059-web-web-calendar.jpg) |
| 19:40:59 | [194059-web-web-console.jpg](194059-web-web-console.jpg) |
| 19:40:59 | [194059-web-web-damage-crash.jpg](194059-web-web-damage-crash.jpg) |
| 19:40:59 | [194059-web-web-damage-fresh.jpg](194059-web-web-damage-fresh.jpg) |
| 19:40:59 | [194059-web-web-devices-collapsed.jpg](194059-web-web-devices-collapsed.jpg) |
| 19:40:59 | [194059-web-web-devices-expanded.jpg](194059-web-web-devices-expanded.jpg) |
| 19:40:59 | [194059-web-web-gamepad.jpg](194059-web-web-gamepad.jpg) |
| 19:40:59 | [194059-web-web-gps.jpg](194059-web-web-gps.jpg) |
| 19:40:59 | [194059-web-web-history-delete.jpg](194059-web-web-history-delete.jpg) |
| 19:40:59 | [194059-web-web-history-ride-file.jpg](194059-web-web-history-ride-file.jpg) |
| 19:40:59 | [194059-web-web-history-ride-map.jpg](194059-web-web-history-ride-map.jpg) |
| 19:40:59 | [194059-web-web-hud.jpg](194059-web-web-hud.jpg) |
| 19:40:59 | [194059-web-web-input-mapping-capture.jpg](194059-web-web-input-mapping-capture.jpg) |
| 19:40:59 | [194059-web-web-input-mapping-junctions.jpg](194059-web-web-input-mapping-junctions.jpg) |
| 19:40:59 | [194059-web-web-input-mapping-swapped.jpg](194059-web-web-input-mapping-swapped.jpg) |
| 19:40:59 | [194059-web-web-input-mapping.jpg](194059-web-web-input-mapping.jpg) |
| 19:40:59 | [194059-web-web-join.jpg](194059-web-web-join.jpg) |
| 19:40:59 | [194059-web-web-menu.jpg](194059-web-web-menu.jpg) |
| 19:40:59 | [194059-web-web-photo-preview.jpg](194059-web-web-photo-preview.jpg) |
| 19:40:59 | [194059-web-web-ride.jpg](194059-web-web-ride.jpg) |
| 19:40:59 | [194059-web-web-riders.jpg](194059-web-web-riders.jpg) |
| 19:40:59 | [194059-web-web-settings.jpg](194059-web-web-settings.jpg) |
| 19:40:59 | [194059-web-web-strava-recording-downloaded.jpg](194059-web-web-strava-recording-downloaded.jpg) |
| 19:40:59 | [194059-web-web-strava-recording-saved-to-folder.jpg](194059-web-web-strava-recording-saved-to-folder.jpg) |
| 19:40:59 | [194059-web-web-strava-recording.jpg](194059-web-web-strava-recording.jpg) |
| 19:40:59 | [194059-web-web-strava-row.jpg](194059-web-web-strava-row.jpg) |
| 19:40:59 | [194059-web-web-strava-steps.jpg](194059-web-web-strava-steps.jpg) |
| 19:40:59 | [194059-web-web-touch-hints.jpg](194059-web-web-touch-hints.jpg) |
| 19:40:59 | [194059-web-web-touch-hold.jpg](194059-web-web-touch-hold.jpg) |
| 19:40:59 | [194059-web-web-unicorn-flight.jpg](194059-web-web-unicorn-flight.jpg) |
| 19:40:59 | [194059-web-web-unicorn-inspect.jpg](194059-web-web-unicorn-inspect.jpg) |
| 19:40:59 | [194059-web-web-unicorn-menu.jpg](194059-web-web-unicorn-menu.jpg) |
| 19:40:59 | [194059-web-web-weather.jpg](194059-web-web-weather.jpg) |
| 19:40:59 | [194059-web-web-workout-map.jpg](194059-web-web-workout-map.jpg) |
| 19:40:59 | [194059-web-web.jpg](194059-web-web.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-discover-phone.jpg](195000-web-web-ble-hr-hr-discover-phone.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-discover.jpg](195000-web-web-ble-hr-hr-discover.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-nobt-phone.jpg](195000-web-web-ble-hr-hr-nobt-phone.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-nobt.jpg](195000-web-web-ble-hr-hr-nobt.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-paired-phone.jpg](195000-web-web-ble-hr-hr-paired-phone.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-paired.jpg](195000-web-web-ble-hr-hr-paired.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-settings.jpg](195000-web-web-ble-hr-hr-settings.jpg) |
| 19:50:00 | [195000-web-web-ble-hr-hr-unpaired.jpg](195000-web-web-ble-hr-hr-unpaired.jpg) |
| 19:52:59 | [195259-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-cleo-at-start.jpg](195259-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-cleo-at-start.jpg) |
| 19:53:49 | [195349-2026-11-29-start-restart-ada.jpg](195349-2026-11-29-start-restart-ada.jpg) |
| 19:53:59 | [195359-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-bea.jpg](195359-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-bea.jpg) |
| 19:54:08 | [195408-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-dora-after-restart.jpg](195408-2026-11-29-start-restart-archive-2026-11-29-0458314d-dirty-shot-dora-after-restart.jpg) |
| 19:57:50 | [195750-2026-11-29-start-restart-cleo-at-start.png](195750-2026-11-29-start-restart-cleo-at-start.png) |
| 19:59:54 | [195954-2026-11-29-start-restart-archive-2026-11-29-shot-cleo.jpg](195954-2026-11-29-start-restart-archive-2026-11-29-shot-cleo.jpg) |
| 20:03:11 | [200311-2026-11-29-start-restart-dora-before-restart.png](200311-2026-11-29-start-restart-dora-before-restart.png) |
| 20:04:04 | [200404-2026-11-29-start-restart-archive-2026-11-29-shot-dora.jpg](200404-2026-11-29-start-restart-archive-2026-11-29-shot-dora.jpg) |
| 20:07:24 | [200724-2026-11-29-start-restart-cleo-at-start.png](200724-2026-11-29-start-restart-cleo-at-start.png) |
| 20:08:04 | [200804-2026-11-29-start-restart-cleo-at-start-side.png](200804-2026-11-29-start-restart-cleo-at-start-side.png) |
| 20:09:01 | [200901-deploy-ocw-remote-web-end.jpg](200901-deploy-ocw-remote-web-end.jpg) |
| 20:09:01 | [200901-deploy-ocw-remote-web-joined.jpg](200901-deploy-ocw-remote-web-joined.jpg) |
| 20:09:01 | [200901-deploy-ocw-remote-web-riding.jpg](200901-deploy-ocw-remote-web-riding.jpg) |
| 20:09:30 | [200930-2026-11-29-start-restart-archive-2026-11-29-shot-cleo.jpg](200930-2026-11-29-start-restart-archive-2026-11-29-shot-cleo.jpg) |
| 20:11:56 | [201156-2026-11-29-start-restart-dora-before-restart.png](201156-2026-11-29-start-restart-dora-before-restart.png) |
| 20:12:09 | [201209-2026-11-29-start-restart-dora-after-restart.png](201209-2026-11-29-start-restart-dora-after-restart.png) |
| 20:13:33 | [201333-2026-11-29-start-restart-archive-2026-11-29-shot-dora.jpg](201333-2026-11-29-start-restart-archive-2026-11-29-shot-dora.jpg) |
| 20:23:10 | [202310-rejoin-rejoin-reconnecting.jpg](202310-rejoin-rejoin-reconnecting.jpg) |
| 20:23:10 | [202310-rejoin-rejoin-rejoined.jpg](202310-rejoin-rejoin-rejoined.jpg) |
| 20:59:05 | [205905-web-rejoin-web-rejoin-1280x720-reconnecting.jpg](205905-web-rejoin-web-rejoin-1280x720-reconnecting.jpg) |
| 20:59:05 | [205905-web-rejoin-web-rejoin-1280x720-rejoined.jpg](205905-web-rejoin-web-rejoin-1280x720-rejoined.jpg) |
| 20:59:05 | [205905-web-rejoin-web-rejoin-430x932-reconnecting.jpg](205905-web-rejoin-web-rejoin-430x932-reconnecting.jpg) |
| 20:59:05 | [205905-web-rejoin-web-rejoin-430x932-rejoined.jpg](205905-web-rejoin-web-rejoin-430x932-rejoined.jpg) |
| 21:12:57 | [211257-3e6a8a8c-shot-ocw.jpg](211257-3e6a8a8c-shot-ocw.jpg) |
| 21:13:07 | [211307-3e6a8a8c-shot-wayland-ocw-wayland.jpg](211307-3e6a8a8c-shot-wayland-ocw-wayland.jpg) |
| 21:30:29 | [213029-marge-2026-11-29-ceab3e0a-shot-ocw.jpg](213029-marge-2026-11-29-ceab3e0a-shot-ocw.jpg) |
| 21:30:38 | [213038-marge-2026-11-29-ceab3e0a-shot-wayland-ocw-wayland.jpg](213038-marge-2026-11-29-ceab3e0a-shot-wayland-ocw-wayland.jpg) |
| 21:51:25 | [215125-marge-web-web-calendar-select.jpg](215125-marge-web-web-calendar-select.jpg) |
| 21:51:25 | [215125-marge-web-web-calendar.jpg](215125-marge-web-web-calendar.jpg) |
| 21:51:25 | [215125-marge-web-web-console.jpg](215125-marge-web-web-console.jpg) |
| 21:51:25 | [215125-marge-web-web-damage-crash.jpg](215125-marge-web-web-damage-crash.jpg) |
| 21:51:25 | [215125-marge-web-web-damage-fresh.jpg](215125-marge-web-web-damage-fresh.jpg) |
| 21:51:25 | [215125-marge-web-web-devices-collapsed.jpg](215125-marge-web-web-devices-collapsed.jpg) |
| 21:51:25 | [215125-marge-web-web-devices-expanded.jpg](215125-marge-web-web-devices-expanded.jpg) |
| 21:51:25 | [215125-marge-web-web-downloads-OCW-2026-11-29-21-52-55.jpg](215125-marge-web-web-downloads-OCW-2026-11-29-21-52-55.jpg) |
| 21:51:25 | [215125-marge-web-web-downloads-ocw-2026-11-29-21-53-22.webm](215125-marge-web-web-downloads-ocw-2026-11-29-21-53-22.webm) |
| 21:51:25 | [215125-marge-web-web-gamepad.jpg](215125-marge-web-web-gamepad.jpg) |
| 21:51:25 | [215125-marge-web-web-gps.jpg](215125-marge-web-web-gps.jpg) |
| 21:51:25 | [215125-marge-web-web-history-delete.jpg](215125-marge-web-web-history-delete.jpg) |
| 21:51:25 | [215125-marge-web-web-history-ride-file.jpg](215125-marge-web-web-history-ride-file.jpg) |
| 21:51:25 | [215125-marge-web-web-history-ride-map.jpg](215125-marge-web-web-history-ride-map.jpg) |
| 21:51:25 | [215125-marge-web-web-hud.jpg](215125-marge-web-web-hud.jpg) |
| 21:51:25 | [215125-marge-web-web-input-mapping-capture.jpg](215125-marge-web-web-input-mapping-capture.jpg) |
| 21:51:25 | [215125-marge-web-web-input-mapping-junctions.jpg](215125-marge-web-web-input-mapping-junctions.jpg) |
| 21:51:25 | [215125-marge-web-web-input-mapping-swapped.jpg](215125-marge-web-web-input-mapping-swapped.jpg) |
| 21:51:25 | [215125-marge-web-web-input-mapping.jpg](215125-marge-web-web-input-mapping.jpg) |
| 21:51:25 | [215125-marge-web-web-join.jpg](215125-marge-web-web-join.jpg) |
| 21:51:25 | [215125-marge-web-web-menu.jpg](215125-marge-web-web-menu.jpg) |
| 21:51:25 | [215125-marge-web-web-photo-preview.jpg](215125-marge-web-web-photo-preview.jpg) |
| 21:51:25 | [215125-marge-web-web-ride.jpg](215125-marge-web-web-ride.jpg) |
| 21:51:25 | [215125-marge-web-web-riders.jpg](215125-marge-web-web-riders.jpg) |
| 21:51:25 | [215125-marge-web-web-settings.jpg](215125-marge-web-web-settings.jpg) |
| 21:51:25 | [215125-marge-web-web-strava-recording-downloaded.jpg](215125-marge-web-web-strava-recording-downloaded.jpg) |
| 21:51:25 | [215125-marge-web-web-strava-recording-saved-to-folder.jpg](215125-marge-web-web-strava-recording-saved-to-folder.jpg) |
| 21:51:25 | [215125-marge-web-web-strava-recording.jpg](215125-marge-web-web-strava-recording.jpg) |
| 21:51:25 | [215125-marge-web-web-strava-row.jpg](215125-marge-web-web-strava-row.jpg) |
| 21:51:25 | [215125-marge-web-web-strava-steps.jpg](215125-marge-web-web-strava-steps.jpg) |
| 21:51:25 | [215125-marge-web-web-touch-hints.jpg](215125-marge-web-web-touch-hints.jpg) |
| 21:51:25 | [215125-marge-web-web-touch-hold.jpg](215125-marge-web-web-touch-hold.jpg) |
| 21:51:25 | [215125-marge-web-web-unicorn-flight.jpg](215125-marge-web-web-unicorn-flight.jpg) |
| 21:51:25 | [215125-marge-web-web-unicorn-inspect.jpg](215125-marge-web-web-unicorn-inspect.jpg) |
| 21:51:25 | [215125-marge-web-web-unicorn-menu.jpg](215125-marge-web-web-unicorn-menu.jpg) |
| 21:51:25 | [215125-marge-web-web-weather.jpg](215125-marge-web-web-weather.jpg) |
| 21:51:25 | [215125-marge-web-web-workout-map.jpg](215125-marge-web-web-workout-map.jpg) |
| 21:51:25 | [215125-marge-web-web.jpg](215125-marge-web-web.jpg) |
| 21:54:38 | [215438-relaunch-marge-relaunch-after-adapter-and-reset.jpg](215438-relaunch-marge-relaunch-after-adapter-and-reset.jpg) |
| 22:09:49 | [220949-deploy-ocw-voice-remote-web-end.jpg](220949-deploy-ocw-voice-remote-web-end.jpg) |
| 22:09:49 | [220949-deploy-ocw-voice-remote-web-joined.jpg](220949-deploy-ocw-voice-remote-web-joined.jpg) |
| 22:09:49 | [220949-deploy-ocw-voice-remote-web-riding.jpg](220949-deploy-ocw-voice-remote-web-riding.jpg) |
| 22:10:09 | [221009-deploy-ocw-voice-remote-web-end.jpg](221009-deploy-ocw-voice-remote-web-end.jpg) |
| 22:10:09 | [221009-deploy-ocw-voice-remote-web-joined.jpg](221009-deploy-ocw-voice-remote-web-joined.jpg) |
| 22:10:09 | [221009-deploy-ocw-voice-remote-web-riding.jpg](221009-deploy-ocw-voice-remote-web-riding.jpg) |
| 22:22:32 | [222232-4a5880bf-shot-ocw.jpg](222232-4a5880bf-shot-ocw.jpg) |
| 22:22:42 | [222242-4a5880bf-shot-wayland-ocw-wayland.jpg](222242-4a5880bf-shot-wayland-ocw-wayland.jpg) |
| 22:31:54 | [223154-rejoin-rejoin-reconnecting.jpg](223154-rejoin-rejoin-reconnecting.jpg) |
| 22:31:54 | [223154-rejoin-rejoin-rejoined.jpg](223154-rejoin-rejoin-rejoined.jpg) |
| 22:32:14 | [223214-photo-key-smoke-wayland.jpg](223214-photo-key-smoke-wayland.jpg) |
| 22:32:14 | [223214-photo-key-smoke-x11.jpg](223214-photo-key-smoke-x11.jpg) |
| 22:33:58 | [223358-web-web-calendar-select.jpg](223358-web-web-calendar-select.jpg) |
| 22:33:58 | [223358-web-web-calendar.jpg](223358-web-web-calendar.jpg) |
| 22:33:58 | [223358-web-web-console.jpg](223358-web-web-console.jpg) |
| 22:33:58 | [223358-web-web-damage-crash.jpg](223358-web-web-damage-crash.jpg) |
| 22:33:58 | [223358-web-web-damage-fresh.jpg](223358-web-web-damage-fresh.jpg) |
| 22:33:58 | [223358-web-web-devices-collapsed.jpg](223358-web-web-devices-collapsed.jpg) |
| 22:33:58 | [223358-web-web-devices-expanded.jpg](223358-web-web-devices-expanded.jpg) |
| 22:33:58 | [223358-web-web-downloads-OCW-2026-11-29-22-35-34.jpg](223358-web-web-downloads-OCW-2026-11-29-22-35-34.jpg) |
| 22:33:58 | [223358-web-web-downloads-ocw-2026-11-29-22-36-03.webm](223358-web-web-downloads-ocw-2026-11-29-22-36-03.webm) |
| 22:33:58 | [223358-web-web-gamepad.jpg](223358-web-web-gamepad.jpg) |
| 22:33:58 | [223358-web-web-gps.jpg](223358-web-web-gps.jpg) |
| 22:33:58 | [223358-web-web-history-delete.jpg](223358-web-web-history-delete.jpg) |
| 22:33:58 | [223358-web-web-history-ride-file.jpg](223358-web-web-history-ride-file.jpg) |
| 22:33:58 | [223358-web-web-history-ride-map.jpg](223358-web-web-history-ride-map.jpg) |
| 22:33:58 | [223358-web-web-hud.jpg](223358-web-web-hud.jpg) |
| 22:33:58 | [223358-web-web-input-mapping-capture.jpg](223358-web-web-input-mapping-capture.jpg) |
| 22:33:58 | [223358-web-web-input-mapping-junctions.jpg](223358-web-web-input-mapping-junctions.jpg) |
| 22:33:58 | [223358-web-web-input-mapping-swapped.jpg](223358-web-web-input-mapping-swapped.jpg) |
| 22:33:58 | [223358-web-web-input-mapping.jpg](223358-web-web-input-mapping.jpg) |
| 22:33:58 | [223358-web-web-join.jpg](223358-web-web-join.jpg) |
| 22:33:58 | [223358-web-web-menu.jpg](223358-web-web-menu.jpg) |
| 22:33:58 | [223358-web-web-photo-preview.jpg](223358-web-web-photo-preview.jpg) |
| 22:33:58 | [223358-web-web-ride.jpg](223358-web-web-ride.jpg) |
| 22:33:58 | [223358-web-web-riders.jpg](223358-web-web-riders.jpg) |
| 22:33:58 | [223358-web-web-settings.jpg](223358-web-web-settings.jpg) |
| 22:33:58 | [223358-web-web-strava-recording-downloaded.jpg](223358-web-web-strava-recording-downloaded.jpg) |
| 22:33:58 | [223358-web-web-strava-recording-saved-to-folder.jpg](223358-web-web-strava-recording-saved-to-folder.jpg) |
| 22:33:58 | [223358-web-web-strava-recording.jpg](223358-web-web-strava-recording.jpg) |
| 22:33:58 | [223358-web-web-strava-row.jpg](223358-web-web-strava-row.jpg) |
| 22:33:58 | [223358-web-web-strava-steps.jpg](223358-web-web-strava-steps.jpg) |
| 22:33:58 | [223358-web-web-touch-hints.jpg](223358-web-web-touch-hints.jpg) |
| 22:33:58 | [223358-web-web-touch-hold.jpg](223358-web-web-touch-hold.jpg) |
| 22:33:58 | [223358-web-web-unicorn-flight.jpg](223358-web-web-unicorn-flight.jpg) |
| 22:33:58 | [223358-web-web-unicorn-inspect.jpg](223358-web-web-unicorn-inspect.jpg) |
| 22:33:58 | [223358-web-web-unicorn-menu.jpg](223358-web-web-unicorn-menu.jpg) |
| 22:33:58 | [223358-web-web-weather.jpg](223358-web-web-weather.jpg) |
| 22:33:58 | [223358-web-web-workout-map.jpg](223358-web-web-workout-map.jpg) |
| 22:33:58 | [223358-web-web.jpg](223358-web-web.jpg) |
| 22:43:40 | [224340-web-rejoin-web-rejoin-1280x720-reconnecting.jpg](224340-web-rejoin-web-rejoin-1280x720-reconnecting.jpg) |
| 22:43:40 | [224340-web-rejoin-web-rejoin-1280x720-rejoined.jpg](224340-web-rejoin-web-rejoin-1280x720-rejoined.jpg) |
| 22:43:40 | [224340-web-rejoin-web-rejoin-430x932-reconnecting.jpg](224340-web-rejoin-web-rejoin-430x932-reconnecting.jpg) |
| 22:43:40 | [224340-web-rejoin-web-rejoin-430x932-rejoined.jpg](224340-web-rejoin-web-rejoin-430x932-rejoined.jpg) |
| 22:44:27 | [224427-web-web-calendar-select.jpg](224427-web-web-calendar-select.jpg) |
| 22:44:27 | [224427-web-web-calendar.jpg](224427-web-web-calendar.jpg) |
| 22:44:27 | [224427-web-web-console.jpg](224427-web-web-console.jpg) |
| 22:44:27 | [224427-web-web-damage-crash.jpg](224427-web-web-damage-crash.jpg) |
| 22:44:27 | [224427-web-web-damage-fresh.jpg](224427-web-web-damage-fresh.jpg) |
| 22:44:27 | [224427-web-web-devices-collapsed.jpg](224427-web-web-devices-collapsed.jpg) |
| 22:44:27 | [224427-web-web-devices-expanded.jpg](224427-web-web-devices-expanded.jpg) |
| 22:44:27 | [224427-web-web-downloads-OCW-2026-11-29-22-46-04.jpg](224427-web-web-downloads-OCW-2026-11-29-22-46-04.jpg) |
| 22:44:27 | [224427-web-web-downloads-ocw-2026-11-29-22-46-34.webm](224427-web-web-downloads-ocw-2026-11-29-22-46-34.webm) |
| 22:44:27 | [224427-web-web-gamepad.jpg](224427-web-web-gamepad.jpg) |
| 22:44:27 | [224427-web-web-gps.jpg](224427-web-web-gps.jpg) |
| 22:44:27 | [224427-web-web-history-delete.jpg](224427-web-web-history-delete.jpg) |
| 22:44:27 | [224427-web-web-history-ride-file.jpg](224427-web-web-history-ride-file.jpg) |
| 22:44:27 | [224427-web-web-history-ride-map.jpg](224427-web-web-history-ride-map.jpg) |
| 22:44:27 | [224427-web-web-hud.jpg](224427-web-web-hud.jpg) |
| 22:44:27 | [224427-web-web-input-mapping-capture.jpg](224427-web-web-input-mapping-capture.jpg) |
| 22:44:27 | [224427-web-web-input-mapping-junctions.jpg](224427-web-web-input-mapping-junctions.jpg) |
| 22:44:27 | [224427-web-web-input-mapping-swapped.jpg](224427-web-web-input-mapping-swapped.jpg) |
| 22:44:27 | [224427-web-web-input-mapping.jpg](224427-web-web-input-mapping.jpg) |
| 22:44:27 | [224427-web-web-join.jpg](224427-web-web-join.jpg) |
| 22:44:27 | [224427-web-web-menu.jpg](224427-web-web-menu.jpg) |
| 22:44:27 | [224427-web-web-photo-preview.jpg](224427-web-web-photo-preview.jpg) |
| 22:44:27 | [224427-web-web-ride.jpg](224427-web-web-ride.jpg) |
| 22:44:27 | [224427-web-web-riders.jpg](224427-web-web-riders.jpg) |
| 22:44:27 | [224427-web-web-settings.jpg](224427-web-web-settings.jpg) |
| 22:44:27 | [224427-web-web-strava-recording-downloaded.jpg](224427-web-web-strava-recording-downloaded.jpg) |
| 22:44:27 | [224427-web-web-strava-recording-saved-to-folder.jpg](224427-web-web-strava-recording-saved-to-folder.jpg) |
| 22:44:27 | [224427-web-web-strava-recording.jpg](224427-web-web-strava-recording.jpg) |
| 22:44:27 | [224427-web-web-strava-row.jpg](224427-web-web-strava-row.jpg) |
| 22:44:27 | [224427-web-web-strava-steps.jpg](224427-web-web-strava-steps.jpg) |
| 22:44:27 | [224427-web-web-touch-hints.jpg](224427-web-web-touch-hints.jpg) |
| 22:44:27 | [224427-web-web-touch-hold.jpg](224427-web-web-touch-hold.jpg) |
| 22:44:27 | [224427-web-web-unicorn-flight.jpg](224427-web-web-unicorn-flight.jpg) |
| 22:44:27 | [224427-web-web-unicorn-inspect.jpg](224427-web-web-unicorn-inspect.jpg) |
| 22:44:27 | [224427-web-web-unicorn-menu.jpg](224427-web-web-unicorn-menu.jpg) |
| 22:44:27 | [224427-web-web-weather.jpg](224427-web-web-weather.jpg) |
| 22:44:27 | [224427-web-web-workout-map.jpg](224427-web-web-workout-map.jpg) |
| 22:44:27 | [224427-web-web.jpg](224427-web-web.jpg) |
| 22:53:55 | [225355-f3f0ede4-dirty-shot-wayland-menu-audio-voice.jpg](225355-f3f0ede4-dirty-shot-wayland-menu-audio-voice.jpg) |
| 22:54:09 | [225409-f3f0ede4-dirty-shot-wayland-echo-beside-chase.jpg](225409-f3f0ede4-dirty-shot-wayland-echo-beside-chase.jpg) |
| 22:54:22 | [225422-f3f0ede4-dirty-shot-wayland-echo-beside-side.jpg](225422-f3f0ede4-dirty-shot-wayland-echo-beside-side.jpg) |
| 22:54:33 | [225433-f3f0ede4-dirty-shot-wayland-echo-rider-list.jpg](225433-f3f0ede4-dirty-shot-wayland-echo-rider-list.jpg) |
| 22:55:01 | [225501-f3f0ede4-dirty-shot-ocw.jpg](225501-f3f0ede4-dirty-shot-ocw.jpg) |
| 22:55:10 | [225510-f3f0ede4-dirty-shot-wayland-ocw-wayland.jpg](225510-f3f0ede4-dirty-shot-wayland-ocw-wayland.jpg) |
| 22:56:29 | [225629-4aa99ab5-dirty-shot-wayland-menu-audio-voice.jpg](225629-4aa99ab5-dirty-shot-wayland-menu-audio-voice.jpg) |
| 22:56:43 | [225643-4aa99ab5-dirty-shot-wayland-echo-beside-chase.jpg](225643-4aa99ab5-dirty-shot-wayland-echo-beside-chase.jpg) |
| 22:56:57 | [225657-4aa99ab5-dirty-shot-wayland-echo-beside-side.jpg](225657-4aa99ab5-dirty-shot-wayland-echo-beside-side.jpg) |
| 22:57:07 | [225707-4aa99ab5-dirty-shot-wayland-echo-rider-list.jpg](225707-4aa99ab5-dirty-shot-wayland-echo-rider-list.jpg) |
| 23:06:40 | [230640-a6429e7c-shot-wayland-menu-bindings-photo.jpg](230640-a6429e7c-shot-wayland-menu-bindings-photo.jpg) |
| 23:07:17 | [230717-a6429e7c-shot-wayland-menu-input-mapping.jpg](230717-a6429e7c-shot-wayland-menu-input-mapping.jpg) |
| 23:10:32 | [231032-merge-rejoin-0456fede-shot-ocw.jpg](231032-merge-rejoin-0456fede-shot-ocw.jpg) |
| 23:10:42 | [231042-merge-rejoin-0456fede-shot-wayland-ocw-wayland.jpg](231042-merge-rejoin-0456fede-shot-wayland-ocw-wayland.jpg) |
| 23:18:30 | [231830-web-web-calendar-select.jpg](231830-web-web-calendar-select.jpg) |
| 23:18:30 | [231830-web-web-calendar.jpg](231830-web-web-calendar.jpg) |
| 23:18:30 | [231830-web-web-console.jpg](231830-web-web-console.jpg) |
| 23:18:30 | [231830-web-web-damage-crash.jpg](231830-web-web-damage-crash.jpg) |
| 23:18:30 | [231830-web-web-damage-fresh.jpg](231830-web-web-damage-fresh.jpg) |
| 23:18:30 | [231830-web-web-devices-collapsed.jpg](231830-web-web-devices-collapsed.jpg) |
| 23:18:30 | [231830-web-web-devices-expanded.jpg](231830-web-web-devices-expanded.jpg) |
| 23:18:30 | [231830-web-web-gamepad.jpg](231830-web-web-gamepad.jpg) |
| 23:18:30 | [231830-web-web-gps.jpg](231830-web-web-gps.jpg) |
| 23:18:30 | [231830-web-web-history-delete.jpg](231830-web-web-history-delete.jpg) |
| 23:18:30 | [231830-web-web-history-ride-file.jpg](231830-web-web-history-ride-file.jpg) |
| 23:18:30 | [231830-web-web-history-ride-map.jpg](231830-web-web-history-ride-map.jpg) |
| 23:18:30 | [231830-web-web-hud.jpg](231830-web-web-hud.jpg) |
| 23:18:30 | [231830-web-web-input-mapping-capture.jpg](231830-web-web-input-mapping-capture.jpg) |
| 23:18:30 | [231830-web-web-input-mapping-junctions.jpg](231830-web-web-input-mapping-junctions.jpg) |
| 23:18:30 | [231830-web-web-input-mapping-swapped.jpg](231830-web-web-input-mapping-swapped.jpg) |
| 23:18:30 | [231830-web-web-input-mapping.jpg](231830-web-web-input-mapping.jpg) |
| 23:18:30 | [231830-web-web-join.jpg](231830-web-web-join.jpg) |
| 23:18:30 | [231830-web-web-menu.jpg](231830-web-web-menu.jpg) |
| 23:18:30 | [231830-web-web-photo-preview.jpg](231830-web-web-photo-preview.jpg) |
| 23:18:30 | [231830-web-web-ride.jpg](231830-web-web-ride.jpg) |
| 23:18:30 | [231830-web-web-riders.jpg](231830-web-web-riders.jpg) |
| 23:18:30 | [231830-web-web-settings.jpg](231830-web-web-settings.jpg) |
| 23:18:30 | [231830-web-web-strava-recording-downloaded.jpg](231830-web-web-strava-recording-downloaded.jpg) |
| 23:18:30 | [231830-web-web-strava-recording-saved-to-folder.jpg](231830-web-web-strava-recording-saved-to-folder.jpg) |
| 23:18:30 | [231830-web-web-strava-recording.jpg](231830-web-web-strava-recording.jpg) |
| 23:18:30 | [231830-web-web-strava-row.jpg](231830-web-web-strava-row.jpg) |
| 23:18:30 | [231830-web-web-strava-steps.jpg](231830-web-web-strava-steps.jpg) |
| 23:18:30 | [231830-web-web-touch-hints.jpg](231830-web-web-touch-hints.jpg) |
| 23:18:30 | [231830-web-web-touch-hold.jpg](231830-web-web-touch-hold.jpg) |
| 23:18:30 | [231830-web-web-unicorn-flight.jpg](231830-web-web-unicorn-flight.jpg) |
| 23:18:30 | [231830-web-web-unicorn-inspect.jpg](231830-web-web-unicorn-inspect.jpg) |
| 23:18:30 | [231830-web-web-unicorn-menu.jpg](231830-web-web-unicorn-menu.jpg) |
| 23:18:30 | [231830-web-web-weather.jpg](231830-web-web-weather.jpg) |
| 23:18:30 | [231830-web-web-workout-map.jpg](231830-web-web-workout-map.jpg) |
| 23:18:30 | [231830-web-web.jpg](231830-web-web.jpg) |
| 23:21:46 | [232146-e53c2aa8-shot-ocw.jpg](232146-e53c2aa8-shot-ocw.jpg) |
| 23:21:55 | [232155-e53c2aa8-shot-wayland-ocw-wayland.jpg](232155-e53c2aa8-shot-wayland-ocw-wayland.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-calendar-select.jpg](232639-merge-rejoin-web-web-calendar-select.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-calendar.jpg](232639-merge-rejoin-web-web-calendar.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-console.jpg](232639-merge-rejoin-web-web-console.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-damage-crash.jpg](232639-merge-rejoin-web-web-damage-crash.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-damage-fresh.jpg](232639-merge-rejoin-web-web-damage-fresh.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-devices-collapsed.jpg](232639-merge-rejoin-web-web-devices-collapsed.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-devices-expanded.jpg](232639-merge-rejoin-web-web-devices-expanded.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-downloads-OCW-2026-11-29-23-28-19.jpg](232639-merge-rejoin-web-web-downloads-OCW-2026-11-29-23-28-19.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-downloads-ocw-2026-11-29-23-28-48.webm](232639-merge-rejoin-web-web-downloads-ocw-2026-11-29-23-28-48.webm) |
| 23:26:39 | [232639-merge-rejoin-web-web-gamepad.jpg](232639-merge-rejoin-web-web-gamepad.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-gps.jpg](232639-merge-rejoin-web-web-gps.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-history-delete.jpg](232639-merge-rejoin-web-web-history-delete.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-history-ride-file.jpg](232639-merge-rejoin-web-web-history-ride-file.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-history-ride-map.jpg](232639-merge-rejoin-web-web-history-ride-map.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-hud.jpg](232639-merge-rejoin-web-web-hud.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-input-mapping-capture.jpg](232639-merge-rejoin-web-web-input-mapping-capture.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-input-mapping-junctions.jpg](232639-merge-rejoin-web-web-input-mapping-junctions.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-input-mapping-swapped.jpg](232639-merge-rejoin-web-web-input-mapping-swapped.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-input-mapping.jpg](232639-merge-rejoin-web-web-input-mapping.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-join.jpg](232639-merge-rejoin-web-web-join.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-menu.jpg](232639-merge-rejoin-web-web-menu.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-photo-preview.jpg](232639-merge-rejoin-web-web-photo-preview.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-ride.jpg](232639-merge-rejoin-web-web-ride.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-riders.jpg](232639-merge-rejoin-web-web-riders.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-settings.jpg](232639-merge-rejoin-web-web-settings.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-strava-recording-downloaded.jpg](232639-merge-rejoin-web-web-strava-recording-downloaded.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-strava-recording-saved-to-folder.jpg](232639-merge-rejoin-web-web-strava-recording-saved-to-folder.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-strava-recording.jpg](232639-merge-rejoin-web-web-strava-recording.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-strava-row.jpg](232639-merge-rejoin-web-web-strava-row.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-strava-steps.jpg](232639-merge-rejoin-web-web-strava-steps.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-touch-hints.jpg](232639-merge-rejoin-web-web-touch-hints.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-touch-hold.jpg](232639-merge-rejoin-web-web-touch-hold.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-unicorn-flight.jpg](232639-merge-rejoin-web-web-unicorn-flight.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-unicorn-inspect.jpg](232639-merge-rejoin-web-web-unicorn-inspect.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-unicorn-menu.jpg](232639-merge-rejoin-web-web-unicorn-menu.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-weather.jpg](232639-merge-rejoin-web-web-weather.jpg) |
| 23:26:39 | [232639-merge-rejoin-web-web-workout-map.jpg](232639-merge-rejoin-web-web-workout-map.jpg) |
| 23:26:39 | [232639-merge-rejoin-web.jpg](232639-merge-rejoin-web.jpg) |
| 23:33:23 | [233323-relaunch-marge-virtual-relaunch-after-adapter-and-reset.jpg](233323-relaunch-marge-virtual-relaunch-after-adapter-and-reset.jpg) |
| 23:34:46 | [233446-web-web-calendar-select.jpg](233446-web-web-calendar-select.jpg) |
| 23:34:46 | [233446-web-web-calendar.jpg](233446-web-web-calendar.jpg) |
| 23:34:46 | [233446-web-web-console.jpg](233446-web-web-console.jpg) |
| 23:34:46 | [233446-web-web-damage-crash.jpg](233446-web-web-damage-crash.jpg) |
| 23:34:46 | [233446-web-web-damage-fresh.jpg](233446-web-web-damage-fresh.jpg) |
| 23:34:46 | [233446-web-web-devices-collapsed.jpg](233446-web-web-devices-collapsed.jpg) |
| 23:34:46 | [233446-web-web-devices-expanded.jpg](233446-web-web-devices-expanded.jpg) |
| 23:34:46 | [233446-web-web-gamepad.jpg](233446-web-web-gamepad.jpg) |
| 23:34:46 | [233446-web-web-gps.jpg](233446-web-web-gps.jpg) |
| 23:34:46 | [233446-web-web-history-delete.jpg](233446-web-web-history-delete.jpg) |
| 23:34:46 | [233446-web-web-history-ride-file.jpg](233446-web-web-history-ride-file.jpg) |
| 23:34:46 | [233446-web-web-history-ride-map.jpg](233446-web-web-history-ride-map.jpg) |
| 23:34:46 | [233446-web-web-hud.jpg](233446-web-web-hud.jpg) |
| 23:34:46 | [233446-web-web-input-mapping-capture.jpg](233446-web-web-input-mapping-capture.jpg) |
| 23:34:46 | [233446-web-web-input-mapping-junctions.jpg](233446-web-web-input-mapping-junctions.jpg) |
| 23:34:46 | [233446-web-web-input-mapping-swapped.jpg](233446-web-web-input-mapping-swapped.jpg) |
| 23:34:46 | [233446-web-web-input-mapping.jpg](233446-web-web-input-mapping.jpg) |
| 23:34:46 | [233446-web-web-join.jpg](233446-web-web-join.jpg) |
| 23:34:46 | [233446-web-web-menu.jpg](233446-web-web-menu.jpg) |
| 23:34:46 | [233446-web-web-photo-preview.jpg](233446-web-web-photo-preview.jpg) |
| 23:34:46 | [233446-web-web-ride.jpg](233446-web-web-ride.jpg) |
| 23:34:46 | [233446-web-web-riders.jpg](233446-web-web-riders.jpg) |
| 23:34:46 | [233446-web-web-settings.jpg](233446-web-web-settings.jpg) |
| 23:34:46 | [233446-web-web-strava-recording-downloaded.jpg](233446-web-web-strava-recording-downloaded.jpg) |
| 23:34:46 | [233446-web-web-strava-recording-saved-to-folder.jpg](233446-web-web-strava-recording-saved-to-folder.jpg) |
| 23:34:46 | [233446-web-web-strava-recording.jpg](233446-web-web-strava-recording.jpg) |
| 23:34:46 | [233446-web-web-strava-row.jpg](233446-web-web-strava-row.jpg) |
| 23:34:46 | [233446-web-web-strava-steps.jpg](233446-web-web-strava-steps.jpg) |
| 23:34:46 | [233446-web-web-touch-hints.jpg](233446-web-web-touch-hints.jpg) |
| 23:34:46 | [233446-web-web-touch-hold.jpg](233446-web-web-touch-hold.jpg) |
| 23:34:46 | [233446-web-web-unicorn-flight.jpg](233446-web-web-unicorn-flight.jpg) |
| 23:34:46 | [233446-web-web-unicorn-inspect.jpg](233446-web-web-unicorn-inspect.jpg) |
| 23:34:46 | [233446-web-web-unicorn-menu.jpg](233446-web-web-unicorn-menu.jpg) |
| 23:34:46 | [233446-web-web-weather.jpg](233446-web-web-weather.jpg) |
| 23:34:46 | [233446-web-web-workout-map.jpg](233446-web-web-workout-map.jpg) |
| 23:34:46 | [233446-web-web.jpg](233446-web-web.jpg) |
| 23:40:31 | [234031-merge-rejoin-web-rejoin-web-rejoin-1280x720-reconnecting.jpg](234031-merge-rejoin-web-rejoin-web-rejoin-1280x720-reconnecting.jpg) |
| 23:40:31 | [234031-merge-rejoin-web-rejoin-web-rejoin-1280x720-rejoined.jpg](234031-merge-rejoin-web-rejoin-web-rejoin-1280x720-rejoined.jpg) |
| 23:40:31 | [234031-merge-rejoin-web-rejoin-web-rejoin-430x932-reconnecting.jpg](234031-merge-rejoin-web-rejoin-web-rejoin-430x932-reconnecting.jpg) |
| 23:40:31 | [234031-merge-rejoin-web-rejoin-web-rejoin-430x932-rejoined.jpg](234031-merge-rejoin-web-rejoin-web-rejoin-430x932-rejoined.jpg) |
| 23:43:19 | [234319-aeae77a2-shot-ocw.jpg](234319-aeae77a2-shot-ocw.jpg) |
| 23:43:29 | [234329-aeae77a2-shot-wayland-ocw-wayland.jpg](234329-aeae77a2-shot-wayland-ocw-wayland.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-discover-phone.jpg](234634-web-web-ble-hr-hr-discover-phone.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-discover.jpg](234634-web-web-ble-hr-hr-discover.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-nobt-phone.jpg](234634-web-web-ble-hr-hr-nobt-phone.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-nobt.jpg](234634-web-web-ble-hr-hr-nobt.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-paired-phone.jpg](234634-web-web-ble-hr-hr-paired-phone.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-paired.jpg](234634-web-web-ble-hr-hr-paired.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-settings.jpg](234634-web-web-ble-hr-hr-settings.jpg) |
| 23:46:34 | [234634-web-web-ble-hr-hr-unpaired.jpg](234634-web-web-ble-hr-hr-unpaired.jpg) |
| 23:49:20 | [234920-7327f7cf-shot-ocw.jpg](234920-7327f7cf-shot-ocw.jpg) |
| 23:49:21 | [234921-bfe46c00-shot-wayland-hairline-v30-full-front.jpg](234921-bfe46c00-shot-wayland-hairline-v30-full-front.jpg) |
| 23:49:30 | [234930-7327f7cf-shot-wayland-ocw-wayland.jpg](234930-7327f7cf-shot-wayland-ocw-wayland.jpg) |
| 23:49:33 | [234933-bfe46c00-shot-wayland-hairline-v30-full-top.jpg](234933-bfe46c00-shot-wayland-hairline-v30-full-top.jpg) |
| 23:49:45 | [234945-bfe46c00-shot-wayland-hairline-v30-receding-front.jpg](234945-bfe46c00-shot-wayland-hairline-v30-receding-front.jpg) |
| 23:49:57 | [234957-bfe46c00-shot-wayland-hairline-v30-receding-top.jpg](234957-bfe46c00-shot-wayland-hairline-v30-receding-top.jpg) |
| 23:50:09 | [235009-bfe46c00-shot-wayland-hairline-v30-thinning-crown-front.jpg](235009-bfe46c00-shot-wayland-hairline-v30-thinning-crown-front.jpg) |
| 23:50:21 | [235021-bfe46c00-shot-wayland-hairline-v30-thinning-crown-top.jpg](235021-bfe46c00-shot-wayland-hairline-v30-thinning-crown-top.jpg) |
| 23:50:33 | [235033-bfe46c00-shot-wayland-hairline-v30-both-front.jpg](235033-bfe46c00-shot-wayland-hairline-v30-both-front.jpg) |
| 23:50:45 | [235045-bfe46c00-shot-wayland-hairline-v30-both-top.jpg](235045-bfe46c00-shot-wayland-hairline-v30-both-top.jpg) |
| 23:50:57 | [235057-bfe46c00-shot-wayland-hairline-w50-full-front.jpg](235057-bfe46c00-shot-wayland-hairline-w50-full-front.jpg) |
| 23:51:10 | [235110-bfe46c00-shot-wayland-hairline-w50-full-top.jpg](235110-bfe46c00-shot-wayland-hairline-w50-full-top.jpg) |
| 23:51:22 | [235122-bfe46c00-shot-wayland-hairline-w50-receding-front.jpg](235122-bfe46c00-shot-wayland-hairline-w50-receding-front.jpg) |
| 23:51:34 | [235134-bfe46c00-shot-wayland-hairline-w50-receding-top.jpg](235134-bfe46c00-shot-wayland-hairline-w50-receding-top.jpg) |
| 23:51:46 | [235146-bfe46c00-shot-wayland-hairline-w50-thinning-crown-front.jpg](235146-bfe46c00-shot-wayland-hairline-w50-thinning-crown-front.jpg) |
| 23:51:57 | [235157-bfe46c00-shot-wayland-hairline-w50-thinning-crown-top.jpg](235157-bfe46c00-shot-wayland-hairline-w50-thinning-crown-top.jpg) |
| 23:52:09 | [235209-bfe46c00-shot-wayland-hairline-w50-both-front.jpg](235209-bfe46c00-shot-wayland-hairline-w50-both-front.jpg) |
| 23:52:22 | [235222-bfe46c00-shot-wayland-hairline-w50-both-top.jpg](235222-bfe46c00-shot-wayland-hairline-w50-both-top.jpg) |
| 23:52:34 | [235234-bfe46c00-shot-wayland-hairline-x70-full-front.jpg](235234-bfe46c00-shot-wayland-hairline-x70-full-front.jpg) |
| 23:52:46 | [235246-bfe46c00-shot-wayland-hairline-x70-full-top.jpg](235246-bfe46c00-shot-wayland-hairline-x70-full-top.jpg) |
| 23:52:58 | [235258-bfe46c00-shot-wayland-hairline-x70-receding-front.jpg](235258-bfe46c00-shot-wayland-hairline-x70-receding-front.jpg) |
| 23:53:10 | [235310-bfe46c00-shot-wayland-hairline-x70-receding-top.jpg](235310-bfe46c00-shot-wayland-hairline-x70-receding-top.jpg) |
| 23:53:22 | [235322-bfe46c00-shot-wayland-hairline-x70-thinning-crown-front.jpg](235322-bfe46c00-shot-wayland-hairline-x70-thinning-crown-front.jpg) |
| 23:53:34 | [235334-bfe46c00-shot-wayland-hairline-x70-thinning-crown-top.jpg](235334-bfe46c00-shot-wayland-hairline-x70-thinning-crown-top.jpg) |
| 23:53:46 | [235346-bfe46c00-shot-wayland-hairline-x70-both-front.jpg](235346-bfe46c00-shot-wayland-hairline-x70-both-front.jpg) |
| 23:53:58 | [235358-bfe46c00-shot-wayland-hairline-x70-both-top.jpg](235358-bfe46c00-shot-wayland-hairline-x70-both-top.jpg) |
| 23:54:10 | [235410-bfe46c00-shot-wayland-hairline-y60-full-front.jpg](235410-bfe46c00-shot-wayland-hairline-y60-full-front.jpg) |
| 23:54:21 | [235421-bfe46c00-shot-wayland-hairline-y60-full-top.jpg](235421-bfe46c00-shot-wayland-hairline-y60-full-top.jpg) |
| 23:54:33 | [235433-bfe46c00-shot-wayland-hairline-y60-receding-front.jpg](235433-bfe46c00-shot-wayland-hairline-y60-receding-front.jpg) |
| 23:54:44 | [235444-bfe46c00-shot-wayland-hairline-y60-receding-top.jpg](235444-bfe46c00-shot-wayland-hairline-y60-receding-top.jpg) |
| 23:54:56 | [235456-bfe46c00-shot-wayland-hairline-y60-thinning-crown-front.jpg](235456-bfe46c00-shot-wayland-hairline-y60-thinning-crown-front.jpg) |
| 23:55:08 | [235508-bfe46c00-shot-wayland-hairline-y60-thinning-crown-top.jpg](235508-bfe46c00-shot-wayland-hairline-y60-thinning-crown-top.jpg) |
| 23:55:20 | [235520-bfe46c00-shot-wayland-hairline-y60-both-front.jpg](235520-bfe46c00-shot-wayland-hairline-y60-both-front.jpg) |
| 23:55:32 | [235532-bfe46c00-shot-wayland-hairline-y60-both-top.jpg](235532-bfe46c00-shot-wayland-hairline-y60-both-top.jpg) |
| 23:55:43 | [235543-bfe46c00-shot-wayland-hairline-zoe70-by-age-front.jpg](235543-bfe46c00-shot-wayland-hairline-zoe70-by-age-front.jpg) |
| 23:55:55 | [235555-bfe46c00-shot-wayland-hairline-zoe70-by-age-top.jpg](235555-bfe46c00-shot-wayland-hairline-zoe70-by-age-top.jpg) |
| 23:56:05 | [235605-bfe46c00-shot-wayland-hairline-editor-page.jpg](235605-bfe46c00-shot-wayland-hairline-editor-page.jpg) |
| 23:56:43 | [235643-bfe46c00-shot-ocw.jpg](235643-bfe46c00-shot-ocw.jpg) |
| 23:56:52 | [235652-bfe46c00-shot-wayland-ocw-wayland.jpg](235652-bfe46c00-shot-wayland-ocw-wayland.jpg) |
| 23:57:32 | [235732-3825abd4-shot-wayland-hairline-editor-page.jpg](235732-3825abd4-shot-wayland-hairline-editor-page.jpg) |
| 23:57:33 | [235733-web-web-calendar-select.jpg](235733-web-web-calendar-select.jpg) |
| 23:57:33 | [235733-web-web-calendar.jpg](235733-web-web-calendar.jpg) |
| 23:57:33 | [235733-web-web-console.jpg](235733-web-web-console.jpg) |
| 23:57:33 | [235733-web-web-damage-crash.jpg](235733-web-web-damage-crash.jpg) |
| 23:57:33 | [235733-web-web-damage-fresh.jpg](235733-web-web-damage-fresh.jpg) |
| 23:57:33 | [235733-web-web-devices-collapsed.jpg](235733-web-web-devices-collapsed.jpg) |
| 23:57:33 | [235733-web-web-devices-expanded.jpg](235733-web-web-devices-expanded.jpg) |
| 23:57:33 | [235733-web-web-gamepad.jpg](235733-web-web-gamepad.jpg) |
| 23:57:33 | [235733-web-web-gps.jpg](235733-web-web-gps.jpg) |
| 23:57:33 | [235733-web-web-history-delete.jpg](235733-web-web-history-delete.jpg) |
| 23:57:33 | [235733-web-web-history-ride-file.jpg](235733-web-web-history-ride-file.jpg) |
| 23:57:33 | [235733-web-web-history-ride-map.jpg](235733-web-web-history-ride-map.jpg) |
| 23:57:33 | [235733-web-web-hud.jpg](235733-web-web-hud.jpg) |
| 23:57:33 | [235733-web-web-input-mapping-capture.jpg](235733-web-web-input-mapping-capture.jpg) |
| 23:57:33 | [235733-web-web-input-mapping-junctions.jpg](235733-web-web-input-mapping-junctions.jpg) |
| 23:57:33 | [235733-web-web-input-mapping-swapped.jpg](235733-web-web-input-mapping-swapped.jpg) |
| 23:57:33 | [235733-web-web-input-mapping.jpg](235733-web-web-input-mapping.jpg) |
| 23:57:33 | [235733-web-web-join.jpg](235733-web-web-join.jpg) |
| 23:57:33 | [235733-web-web-menu.jpg](235733-web-web-menu.jpg) |
| 23:57:33 | [235733-web-web-photo-preview.jpg](235733-web-web-photo-preview.jpg) |
| 23:57:33 | [235733-web-web-ride.jpg](235733-web-web-ride.jpg) |
| 23:57:33 | [235733-web-web-riders.jpg](235733-web-web-riders.jpg) |
| 23:57:33 | [235733-web-web-settings.jpg](235733-web-web-settings.jpg) |
| 23:57:33 | [235733-web-web-strava-recording-downloaded.jpg](235733-web-web-strava-recording-downloaded.jpg) |
| 23:57:33 | [235733-web-web-strava-recording-saved-to-folder.jpg](235733-web-web-strava-recording-saved-to-folder.jpg) |
| 23:57:33 | [235733-web-web-strava-recording.jpg](235733-web-web-strava-recording.jpg) |
| 23:57:33 | [235733-web-web-strava-row.jpg](235733-web-web-strava-row.jpg) |
| 23:57:33 | [235733-web-web-strava-steps.jpg](235733-web-web-strava-steps.jpg) |
| 23:57:33 | [235733-web-web-touch-hints.jpg](235733-web-web-touch-hints.jpg) |
| 23:57:33 | [235733-web-web-touch-hold.jpg](235733-web-web-touch-hold.jpg) |
| 23:57:33 | [235733-web-web-unicorn-flight.jpg](235733-web-web-unicorn-flight.jpg) |
| 23:57:33 | [235733-web-web-unicorn-inspect.jpg](235733-web-web-unicorn-inspect.jpg) |
| 23:57:33 | [235733-web-web-unicorn-menu.jpg](235733-web-web-unicorn-menu.jpg) |
| 23:57:33 | [235733-web-web-weather.jpg](235733-web-web-weather.jpg) |
| 23:57:33 | [235733-web-web-workout-map.jpg](235733-web-web-workout-map.jpg) |
| 23:57:33 | [235733-web-web.jpg](235733-web-web.jpg) |
| 23:59:01 | [235901-web-web-calendar-select.jpg](235901-web-web-calendar-select.jpg) |
| 23:59:01 | [235901-web-web-calendar.jpg](235901-web-web-calendar.jpg) |
| 23:59:01 | [235901-web-web-console.jpg](235901-web-web-console.jpg) |
| 23:59:01 | [235901-web-web-damage-crash.jpg](235901-web-web-damage-crash.jpg) |
| 23:59:01 | [235901-web-web-damage-fresh.jpg](235901-web-web-damage-fresh.jpg) |
| 23:59:01 | [235901-web-web-devices-collapsed.jpg](235901-web-web-devices-collapsed.jpg) |
| 23:59:01 | [235901-web-web-devices-expanded.jpg](235901-web-web-devices-expanded.jpg) |
| 23:59:01 | [235901-web-web-downloads-OCW-2026-11-30-00-00-34.jpg](235901-web-web-downloads-OCW-2026-11-30-00-00-34.jpg) |
| 23:59:01 | [235901-web-web-downloads-ocw-2026-11-30-00-01-02.webm](235901-web-web-downloads-ocw-2026-11-30-00-01-02.webm) |
| 23:59:01 | [235901-web-web-gamepad.jpg](235901-web-web-gamepad.jpg) |
| 23:59:01 | [235901-web-web-gps.jpg](235901-web-web-gps.jpg) |
| 23:59:01 | [235901-web-web-history-delete.jpg](235901-web-web-history-delete.jpg) |
| 23:59:01 | [235901-web-web-history-ride-file.jpg](235901-web-web-history-ride-file.jpg) |
| 23:59:01 | [235901-web-web-history-ride-map.jpg](235901-web-web-history-ride-map.jpg) |
| 23:59:01 | [235901-web-web-hud.jpg](235901-web-web-hud.jpg) |
| 23:59:01 | [235901-web-web-input-mapping-capture.jpg](235901-web-web-input-mapping-capture.jpg) |
| 23:59:01 | [235901-web-web-input-mapping-junctions.jpg](235901-web-web-input-mapping-junctions.jpg) |
| 23:59:01 | [235901-web-web-input-mapping-swapped.jpg](235901-web-web-input-mapping-swapped.jpg) |
| 23:59:01 | [235901-web-web-input-mapping.jpg](235901-web-web-input-mapping.jpg) |
| 23:59:01 | [235901-web-web-join.jpg](235901-web-web-join.jpg) |
| 23:59:01 | [235901-web-web-menu.jpg](235901-web-web-menu.jpg) |
| 23:59:01 | [235901-web-web-photo-preview.jpg](235901-web-web-photo-preview.jpg) |
| 23:59:01 | [235901-web-web-ride.jpg](235901-web-web-ride.jpg) |
| 23:59:01 | [235901-web-web-riders.jpg](235901-web-web-riders.jpg) |
| 23:59:01 | [235901-web-web-settings.jpg](235901-web-web-settings.jpg) |
| 23:59:01 | [235901-web-web-strava-recording-downloaded.jpg](235901-web-web-strava-recording-downloaded.jpg) |
| 23:59:01 | [235901-web-web-strava-recording-saved-to-folder.jpg](235901-web-web-strava-recording-saved-to-folder.jpg) |
| 23:59:01 | [235901-web-web-strava-recording.jpg](235901-web-web-strava-recording.jpg) |
| 23:59:01 | [235901-web-web-strava-row.jpg](235901-web-web-strava-row.jpg) |
| 23:59:01 | [235901-web-web-strava-steps.jpg](235901-web-web-strava-steps.jpg) |
| 23:59:01 | [235901-web-web-touch-hints.jpg](235901-web-web-touch-hints.jpg) |
| 23:59:01 | [235901-web-web-touch-hold.jpg](235901-web-web-touch-hold.jpg) |
| 23:59:01 | [235901-web-web-unicorn-flight.jpg](235901-web-web-unicorn-flight.jpg) |
| 23:59:01 | [235901-web-web-unicorn-inspect.jpg](235901-web-web-unicorn-inspect.jpg) |
| 23:59:01 | [235901-web-web-unicorn-menu.jpg](235901-web-web-unicorn-menu.jpg) |
| 23:59:01 | [235901-web-web-weather.jpg](235901-web-web-weather.jpg) |
| 23:59:01 | [235901-web-web-workout-map.jpg](235901-web-web-workout-map.jpg) |
| 23:59:01 | [235901-web-web.jpg](235901-web-web.jpg) |
