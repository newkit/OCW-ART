<!-- The README is generated: `make readme` (diary.py readme) fills this
     template (docs/readme/README.template.md) with the hero, the totals, the
     evolution strip (docs/readme/evolution.toml) and one section per build
     day from the day scripts and journals. Edit the template, not README.md. -->
# OCW Build Diary

**🚴 The art project of [Open Cycling World](https://github.com/newkit/OCW)** – the open-source indoor
cycling game ([▶ try it in your browser](https://newkit.github.io/OCW/) ·
[downloads](https://github.com/newkit/OCW/releases) ·
[repository](https://github.com/newkit/OCW)).
OCW is built by a human and a crowd of AI agents, day and night.
The OCW Build Diary keeps *everything* that was made on the way: every
screenshot, video, sound, log, commit, merge and test. From it, each build
day becomes a short video (title, a time-lapse of the whole day, the story in
chapters, today's features, the numbers), and the days are joined into one
growing diary video.

{{hero}}

**[The OCW Build Diary's site](https://ocw-art.newk.it/)** (the diary video, a page per day with its video, pictures and journal) ·
**▶ [Watch the whole diary](https://ocw-files.newk.it/art/videos/ocw-build-diary.mp4)** ·
[All files](https://ocw-files.newk.it/art/) (day zips, videos, gallery zips, every picture and video, with checksums) ·
[The brief and the rules](docs/ART-PROJECT.md)

{{totals}}

## How the game grew

{{evolution}}

Days 50 and 51 include the selected footage and aggregate token counts in UTC.
The energy estimate excludes these two days because their machine logs are incomplete.

## The build days

{{days}}

## How it is made

```mermaid
flowchart LR
  A[OCW test runs: screenshots, videos, sounds] --> C[hourly collector: gather and journal]
  B[git log, spec, build log, prompts, tokens] --> C
  C --> D[build-history day folders]
  D --> E[day script]
  E --> F[render: ffmpeg and synthesised music]
  F --> G[files: day video, diary, day zip]
  D --> H[site: pages, thumbnails, web copies]
  H --> I[ocw-art.newk.it]
  G --> K[ocw-files.newk.it/art]
  D --> J[files: every picture and video]
  J --> K
```

1. **Collect** (every hour, a systemd timer): every picture, video, sound and
   log of OCW's test runs is gathered into `build-history/DAY/`, with its
   capture time; the journal adds commits, merges, spec versions, builds,
   prompts, token usage, incidents and the day's features. All text is
   masked (no hosts, users, home paths, e-mail or private addresses).
2. **Write** the day's story: `days/DAY.toml` picks the chapters, shots, captions
   and jokes from the journal and the contact sheets – facts only.
3. **Render** the day video with ffmpeg: Ken Burns stills, clips, splits,
   sticker notes, a time-lapse with a running clock and the commit log, the
   features roll and the end card; music and sound effects are synthesised
   by the tool (a style per day). Then the diary is rebuilt.
4. **Publish** (to OCW's self-hosted deploy server since 2026-11-30): the
   day zip, the videos and every picture and video of the day go to
   [ocw-files.newk.it](https://ocw-files.newk.it/art/), the site to [ocw-art.newk.it](https://ocw-art.newk.it/), and
   this README is regenerated.

## Layout

```
OCW-ART/
├── diary.py               # the command line (diary.py --help)
├── ocwart/                # the Python package: core, mask, archive, prompts, incidents,
│                          # agents, features, journal, render, subtitles, music, sfx,
│                          # publish, files, gallery, mdhtml, lfs, readme, collect, cli
├── bin/collect.sh         # the hourly collector (run by the systemd user timer)
├── systemd/               # ocw-art-collect.service / .timer
├── site/                  # the site's templates (page, CSS, lightbox script)
├── .github/workflows/     # gallery.yml: the former GitHub Pages deploy (publish_target "github")
├── days/YYYY-MM-DD.toml   # the day scripts (story, shots, jokes)
├── assets/                # the OCW logo and Fira Mono (copies from OCW)
├── docs/ART-PROJECT.md    # the specification; docs/readme/ this README's template
├── tests/                 # unit tests (hermetic: fixture archives and repositories)
└── build-history/         # the archive (masked text tracked; MANIFEST.tsv lists every published file)
```

## All the data

| What | Where |
|---|---|
| The site: the diary video, a page per day (its video, every picture and video, its journal) | [https://ocw-art.newk.it/](https://ocw-art.newk.it/) |
| Every picture and video, full size, day by day | [`media/`](https://ocw-files.newk.it/art/media/) – one folder per day with its `SHA256SUMS` |
| The day zips (full size, text masked) and the archive's index | [`days/`](https://ocw-files.newk.it/art/days/) ([SHA256SUMS](https://ocw-files.newk.it/art/days/SHA256SUMS)) |
| The day videos and the whole diary | [`videos/`](https://ocw-files.newk.it/art/videos/) ([SHA256SUMS](https://ocw-files.newk.it/art/videos/SHA256SUMS)) |
| The gallery zips (thumbnails and web copies per day) | [`gallery/`](https://ocw-files.newk.it/art/gallery/) |
| Every published file with its size, SHA-256, source and URL | [`build-history/MANIFEST.tsv`](build-history/MANIFEST.tsv) (also [on the server](https://ocw-files.newk.it/art/MANIFEST.tsv)) |
| Each day's story: chapters, shots, captions | [`days/`](days/) – one `DAY.toml` per day |
| Each day's journal: commits, merges, spec versions, builds, prompts, incidents, features | `build-history/DAY/journal.md` and `journal.json` (linked under each day above) |
| Token usage per day and agent | `build-history/DAY/tokens.json` (linked under each day above) |
| The game itself: code, specification, releases | [OCW](https://github.com/newkit/OCW) · [SPECIFICATION.md](https://github.com/newkit/OCW/blob/main/SPECIFICATION.md) · [releases](https://github.com/newkit/OCW/releases) · [play in the browser](https://newkit.github.io/OCW/) |
| How this diary is made, and its rules | [docs/ART-PROJECT.md](docs/ART-PROJECT.md) |

## Where the media live

| Where | What |
|---|---|
| `build-history/` on the dev machine | the archive: everything, full size |
| [ocw-files.newk.it/art/](https://ocw-files.newk.it/art/) (OCW's deploy server) | **since 2026-11-30:** the day zips, the videos, the gallery zips and every published picture and video, each folder with its `SHA256SUMS` ([§6.4](docs/ART-PROJECT.md#64-the-site-and-the-files-on-the-deploy-server-decided-by-the-user-2026-11-30)) |
| [ocw-art.newk.it](https://ocw-art.newk.it/) (OCW's deploy server) | **since 2026-11-30:** the site – pages, thumbnails, web copies |
| Git LFS of this repository | until 2026-11-27: the day folders' pictures and videos (all of them are on the files server too) |
| the release [`build-history`](https://github.com/newkit/OCW-ART/releases/tag/build-history) and [GitHub Pages](https://newkit.github.io/OCW-ART/) | until 2026-11-30: the day zips, videos and gallery (copied to the server, checked by SHA-256; removing them is a later decision) |

Git tracks the archive's masked text (`index.md`, `SHA256SUMS`,
`MANIFEST.tsv`, per day `journal.md`, `journal.json`, `tokens.json`,
`incidents.md`); new media go to the files server, not into git or LFS.

**Clone without the media** (the code, the day scripts, the journals) – this
saves the free LFS bandwidth of 10 GiB a month:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/newkit/OCW-ART.git
# or once per machine: git lfs install --skip-smudge
git lfs pull --include "build-history/2026-11-14/*"   # later: one day's media
```

## Setup and commands

Needs Python 3.11+, ffmpeg with libass, git-lfs, `zip`, the Lato font and
`gh` (logged in); publishing needs the OCW checkout's deploy kit with the
deploy server's entry (`scripts/deploy-server.sh`, OCW's spec 11.6). `make deps` checks them, installs ffmpeg, git-lfs and zip
(apt or dnf; on macOS it prints the `brew` line) and runs `git lfs install`.
For the new instrument sounds and stereo mix from Day 51 onwards, install
NumPy for the Python used on each render machine (e.g. `python3-numpy` on
Debian). Without it the renderer warns and uses the original mono band.
The tool reads OCW from a checkout next to this one (`../OCW`; `OCW_REPO` or
`ocw_repo` in a git-ignored `ocw-art.toml` point elsewhere).

```bash
git clone https://github.com/newkit/OCW.git OCW
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/newkit/OCW-ART.git OCW-ART
cd OCW-ART && make deps && make help

make gather DAY=2026-11-13    # collect the day's media and logs, write the journal
make sheets DAY=2026-11-13    # contact sheets for writing days/DAY.toml
make render DAY=2026-11-13    # the day video (on deb: rendered on the least busy build machine; --local forces deb, capped to 6 GB)
make diary                    # the diary video
make publish DAY=2026-11-13   # day zip, videos, pictures → files server, the site, this README (ALL=1: every day)
make gallery                  # the site locally (make gallery-preview)
make readme                   # regenerate this README
make sync                     # resume an interrupted publish (files and site)
make check                    # tracked text, README and media names masked?
make test                     # unit tests
make install-timer            # the hourly collector (systemd user timer)
```

The art project lived in OCW until 2026-11-15
([docs/ART-PROJECT.md §5.2](docs/ART-PROJECT.md#52-history-from-ocw-to-ocw-art-2026-11-15)).

## Licences and credits

- **Code** (`diary.py`, `ocwart/`, `bin/`, `site/`, the tests, the Makefile,
  the units and the workflow): MIT OR Apache-2.0, like OCW
  ([LICENSE-MIT](LICENSE-MIT), [LICENSE-APACHE](LICENSE-APACHE)).
- **Fonts:** Fira Mono (SIL Open Font License 1.1, `assets/fonts/OFL.txt`;
  © 2012-2015 The Mozilla Foundation and Telefonica S.A.); Lato (SIL OFL 1.1,
  from the system).
- **Map data:** the world renders contain OpenStreetMap-derived data,
  **© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)**
  (ODbL). The attribution rules of OCW and of each of its assets apply
  (OCW's spec §4.6).
- **Music and sound effects:** synthesised by the tool itself – no samples.
- **The pictures and videos** are renders of Open Cycling World, made while
  building it.
