#!/usr/bin/env python3
"""OCW Build Diary: the art project's tool (docs/ART-PROJECT.md).

    diary.py fetch   [DAY...]   download and unpack the day zips from the
                                GitHub release `build-history` (OCW-ART,
                                else OCW's for days 1-4)
    diary.py gather  [DAY...]   collect every image, video, sound, text and
                                log of the day into build-history/DAY/
    diary.py stamp   [DAY...]   write the ISO 8601 capture time into every
                                archived PNG/MP4 that has none (gather does it)
    diary.py prompts [DAY...]   the user's prompts of the day (from the Claude
                                Code transcripts, masked) – journal runs it
    diary.py co2     [DAY...]   recompute the CO2 estimate (co2.toml, §2.4.1)
                                from the kept tokens.json and the run log:
                                tokens.json, journal.json, the journal's CO2
                                section (tokens and journal compute it too)
    diary.py recount DAY...     count a finished day's tokens again and
                                correct only them and the CO2 estimate in
                                tokens.json, journal.json and journal.md
                                (never lower; also on a frozen day)
    diary.py journal [DAY...]   write DAY/journal.md + journal.json (commits,
                                merges, spec versions, tests, media; masked)
    diary.py sheet   DAY        contact sheets of the day's media (for
                                writing the day's script)
    diary.py render  [DAY...] [--on MACHINE [--out FILE] [--dry-run]]
                                render the day video(s) from days/DAY.toml;
                                DAY-NAME (e.g. 2026-12-07-a): the variant
                                days/DAY-NAME.toml into diary/variants/
    diary.py emoji fetch        download the pinned Noto Emoji SVGs again
                                (assets/emoji/emoji.toml; ART-PROJECT 4.2)
    diary.py diary              chain all day videos into the diary video
    diary.py publish DAY...|--all|--videos
                                zip the day folders (masked) and publish
                                zips, videos and the day's pictures and
                                videos: to the deploy server's files
                                (publish_target "server", the default:
                                https://ocw-files.newk.it/art/), else
                                to the release `build-history` (--all:
                                every day with commits, never by default;
                                --videos: only the videos and SHA256SUMS);
                                --no-sync: build and stage, send nothing
                                (`diary.py sync` sends exactly that later)
    diary.py freeze DAY [--list FILE|--published|--off]
                                fix which files of the day go out once its
                                privacy check passed (ART-PROJECT 3.27):
                                later finds of the collector stay local
    diary.py stage              write the publish plan (build-history/
                                .work/server/publish.json) and the tracked
                                build-history/MANIFEST.tsv (§6.4)
    diary.py sync [--files|--site] [--dry-run]
                                send the staged files and/or the built site
                                to the deploy server (OCW's deploy-server.sh
                                art-sync); resumes an interrupted publish
    diary.py all     [DAY...]   gather + journal + render + diary
    diary.py crab    DAY        a day without tokens (§4.1): the ASCII crab
                                turning its pockets out, a clip and three
                                stills into build-history/DAY/ for the day
                                script (the counter runs down from the day
                                before's tokens)
    diary.py collect [--sheets|--no-sheets] [--no-gallery] [--lfs|--no-lfs] [DAY...]
                                the hourly collector (bin/collect.sh):
                                gather + journal of yesterday and today,
                                the mask check, the local gallery; in the
                                23:xx run the contact sheets and the LFS
                                commit of the finished days; status in
                                OCW's test-output/build-log/DAY/art.json
                                (the build dashboard reads it)
    diary.py gallery build|publish|deploy|serve [--max-mb N] [--jobs N]
                 [--wait] [--no-sync] [--port P]
                                the site (§6, §6.4): build it locally
                                (build-history/.work/gallery/site/), publish
                                it with the files (server: art-sync to
                                https://ocw-art.newk.it/; github: the
                                release's gallery zips and Pages), deploy
                                only the built site, or preview it
    diary.py readme             regenerate README.md (the visual overview:
                                hero, evolution, one section per day) from
                                docs/readme/, the day scripts and journals
    diary.py lfs-budget         the Git LFS total, the budget and the days
                                left (§2.8)
    diary.py lfs-commit [--dry-run] [--trailer T] [DAY...]
                                commit the days' media to Git LFS, one
                                commit per day, within the budget (default:
                                every finished day with new media)
    diary.py lfs-push           push the archive commits (LFS objects
                                first) and verify the LFS file list
    diary.py agent-event --task T --branch B --event E [--agent ID]
                 [--commits C] [--note N] [--time ISO] [--day DAY]
                                append an agent job event (E: started,
                                reported, interrupted, resumed, merged,
                                abandoned) to OCW's test-output/build-log/
                                DAY/agents.jsonl, masked (the coordinator)
    diary.py agent-backfill DAY the day's agent jobs from git (merged agent
                                branches) and the incident log
    diary.py check-masked [--fix]
                                fail if a tracked text file of the archive
                                (index.md, SHA256SUMS, DAY/journal.*,
                                DAY/tokens.json, DAY/incidents.md) or a
                                media file name holds a private pattern;
                                --fix masks the text files in place
    diary.py ocw-repo           print the OCW checkout the tool reads

DAY is YYYY-MM-DD; without DAY: every day that has a script in days/
(fetch, gather, stamp, prompts, tokens, journal: every day with commits;
publish: none, it needs DAY or --all). `diary.py COMMAND --help` prints a
command's usage and does nothing else; an unknown option is an error
(exit 2), never taken as a day or ignored.
The OCW checkout (git log, SPECIFICATION.md, test-output/, config/
machines.toml for the mask): OCW_REPO, else `ocw_repo` in ocw-art.toml,
else ../OCW next to this checkout.
Needs Python 3.11+ (tomllib), ffmpeg/ffprobe with libass, git-lfs, and
`gh` for fetch/publish (make deps). The media land in build-history/; only
its masked text files and, through Git LFS within the budget, the day
folders' pictures and videos are committed (§2.5, §2.8).
Runs never overlap: every command but check-masked, lfs-budget, lfs-push
and gallery serve takes the lock build-history/.lock (bin/collect.sh takes
the same one).
"""


from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

from . import core as C
from . import features as F
from . import files, gallery, lfs, readme, selection
from . import guard as G
from .agents import agent_backfill, agent_event
from .archive import fetch, gather, gather_days, stamp
from .collect import collect, default_collect_days, iso_now, write_status
from .core import all_days, art_lock, check_ocw, days_with_scripts, log
from .co2 import co2
from .crab import render_crab
from .journal import journal, recount
from .mask import check_masked, tracked_files
from .prompts import prompts, tokens
from .publish import publish
from .render import diary, render, sheet, split_variant



# Every command and its description (`diary.py CMD --help`).
COMMANDS = {
    "fetch": "Download and unpack the day zips from the release build-history.",
    "gather": "Collect every image, video, sound, text and log of the day into build-history/DAY/.",
    "stamp": "Write the ISO 8601 capture time into every archived PNG/MP4 that has none.",
    "prompts": "The user's prompts of the day (masked).",
    "tokens": "The day's token counts (with the CO2 estimate).",
    "co2": "Recompute the days' CO2 estimate (co2.toml) from their tokens.json and the run log: only the "
           "tracked text (tokens.json, journal.json, the journal's CO2 section), no video.",
    "recount": "Count the tokens of finished days again and correct only them and the CO2 estimate in "
               "tokens.json, journal.json and journal.md (never lower).",
    "journal": "Write DAY/journal.md + journal.json (masked).",
    "sheet": "Contact sheets of the day's media.",
    "render": "Render the day video(s) from days/DAY.toml; DAY-NAME renders the variant days/DAY-NAME.toml.",
    "diary": "Chain all day videos into the diary video.",
    "publish": "Zip the named days (masked) and publish the zips, the videos and the days' pictures and "
               "videos. Without DAY only with --all (every day with commits) or --videos (only the videos "
               "and SHA256SUMS).",
    "freeze": "Fix which files of the DAY go out (after its privacy check): --list FILE, --published, --off.",
    "stage": "Write the publish plan and build-history/MANIFEST.tsv.",
    "sync": "Send the staged files and/or the built site to the deploy server (resumes).",
    "all": "gather + journal + render + diary.",
    "crab": "A day without tokens: the ASCII crab clip and stills.",
    "collect": "The hourly collector: gather + journal of yesterday and today, the mask check, the local "
               "gallery; in the 23:xx run the contact sheets and the LFS commit.",
    "gallery": "The site: build, publish, deploy or serve it.",
    "readme": "Regenerate README.md.",
    "lfs-budget": "The Git LFS total, the budget and the days left.",
    "lfs-commit": "Commit the days' media to Git LFS, one commit per day, within the budget.",
    "lfs-push": "Push the archive commits (LFS objects first) and verify the LFS file list.",
    "agent-event": "Append an agent job event to OCW's test-output/build-log/DAY/agents.jsonl (masked).",
    "agent-backfill": "The day's agent jobs from git and the incident log.",
    "emoji": "Download the pinned Noto Emoji SVGs that are missing or changed (assets/emoji/emoji.toml).",
    "check-masked": "Fail if a tracked text file or a media file name holds a private pattern.",
    "ocw-repo": "Print the OCW checkout the tool reads.",
}
# The commands that take DAYs, and those whose default is every day with
# commits (the others: every day with a script in days/; collect: yesterday
# and today; lfs-commit: every finished day with new media).
DAY_COMMANDS = {"fetch", "gather", "stamp", "prompts", "tokens", "co2", "journal", "sheet", "render", "publish", "all",
                "crab", "recount", "collect", "agent-backfill", "lfs-commit", "freeze"}
ALL_DAYS_DEFAULT = {"fetch", "gather", "journal", "stamp", "prompts", "tokens", "co2"}


def build_parser(cmd: str) -> argparse.ArgumentParser | None:
    """The command's parser (None: no such command)."""
    if cmd not in COMMANDS:
        return None
    ap = argparse.ArgumentParser(prog=f"diary.py {cmd}", description=COMMANDS[cmd], allow_abbrev=False)
    if cmd in DAY_COMMANDS:
        ap.add_argument("days", nargs="*", metavar="DAY", help="YYYY-MM-DD")
    if cmd == "render":
        ap.add_argument("--on", metavar="MACHINE", help="render on a build machine of OCW's machines.toml "
                        "(e.g. leela) and fetch the mp4 and the log back (ocwart/remote.py)")
        ap.add_argument("--out", metavar="FILE", help="with --on: where the mp4 goes (default: where a local render puts it)")
        ap.add_argument("--dry-run", action="store_true", help="remote render: list what would be synced, do nothing")
        ap.add_argument("--local", action="store_true", help="render on this machine even on the coordinator "
                        "(deb), under the 6 GB memory cap; without --on or --local deb picks a build machine")
    if cmd == "publish":
        ap.add_argument("--all", action="store_true", help="every day with commits (needed when no DAY is named)")
        ap.add_argument("--videos", action="store_true", help="only the videos and SHA256SUMS, no day zips")
        ap.add_argument("--no-sync", action="store_true", help="build and stage, send nothing (then `diary.py sync`)")
    elif cmd == "freeze":
        g = ap.add_mutually_exclusive_group()
        g.add_argument("--list", metavar="FILE", help="the reviewed files, one path per line")
        g.add_argument("--published", action="store_true", help="a day published before: its media as in MANIFEST.tsv")
        g.add_argument("--off", action="store_true", help="put the selection aside")
    elif cmd == "sync":
        g = ap.add_mutually_exclusive_group()
        g.add_argument("--files", action="store_true", help="only the staged files")
        g.add_argument("--site", action="store_true", help="only the built site")
        ap.add_argument("--dry-run", action="store_true", help="show what would be sent, send nothing")
    elif cmd == "collect":
        g = ap.add_mutually_exclusive_group()
        g.add_argument("--sheets", action="store_const", const=True, dest="sheets", default=None,
                       help="make the contact sheets (default: in the 23:xx run)")
        g.add_argument("--no-sheets", action="store_const", const=False, dest="sheets")
        ap.add_argument("--no-gallery", action="store_true", help="no local gallery build")
        g = ap.add_mutually_exclusive_group()
        g.add_argument("--lfs", action="store_const", const=True, dest="lfs", default=None,
                       help="commit the finished days to Git LFS (default: in the 23:xx run)")
        g.add_argument("--no-lfs", action="store_const", const=False, dest="lfs")
    elif cmd == "emoji":
        ap.add_argument("action", choices=["fetch"])
    elif cmd == "check-masked":
        ap.add_argument("--fix", action="store_true", help="mask the tracked text files in place")
    elif cmd == "agent-event":
        ap.add_argument("--task", required=True)
        ap.add_argument("--branch", required=True)
        ap.add_argument("--event", required=True, choices=F.EVENTS)
        ap.add_argument("--agent", help="agent id (default: from the branch name)")
        ap.add_argument("--commits", default="")
        ap.add_argument("--note", default="")
        ap.add_argument("--time", help="ISO 8601 time (default: now)")
        ap.add_argument("--day", help="YYYY-MM-DD (default: the time's day)")
    elif cmd == "gallery":
        ap.add_argument("action", choices=["build", "publish", "deploy", "serve"])
        ap.add_argument("--max-mb", type=float, default=None,
                        help=f"size budget of the site (default: {gallery.DEFAULT_MAX_MB} for GitHub Pages, "
                             f"which allows 1000; none on the deploy server)")
        ap.add_argument("--jobs", type=int, default=gallery.DEFAULT_JOBS,
                        help=f"ffmpeg processes at once (1-{gallery.MAX_JOBS})")
        ap.add_argument("--wait", action="store_true", help="publish/deploy: wait for the Pages deployment")
        ap.add_argument("--no-sync", action="store_true", help="publish: build and stage, send nothing")
        ap.add_argument("--port", type=int, default=8000, help="serve: the local port")
    elif cmd == "lfs-commit":
        ap.add_argument("--dry-run", action="store_true")
        ap.add_argument("--trailer", action="append", default=[], help="a line appended to each commit message")
    return ap


def parse(argv: list[str]) -> tuple[str, argparse.Namespace]:
    """The command and its arguments, parsed before anything is read or
    written: -h/--help prints the usage and exits 0; an unknown command or
    option, a stray argument or a malformed DAY exits 2."""
    if not argv or argv[0] in {"-h", "--help", "help"}:
        print(__doc__)
        raise SystemExit(0)
    cmd, args = argv[0], argv[1:]
    ap = build_parser(cmd)
    if ap is None:
        print(f"diary.py: unknown command {cmd!r}; see diary.py --help", file=sys.stderr)
        raise SystemExit(2)
    a = ap.parse_args(args)
    days = getattr(a, "days", [])
    for d in days:
        if cmd == "render" and re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9_]{0,23}", d):
            continue  # an alternative day video, days/DAY-NAME.toml (ART-PROJECT 4.2)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            ap.error(f"not a day: {d} (YYYY-MM-DD" + (", or YYYY-MM-DD-NAME for a variant)" if cmd == "render" else ")"))
    if cmd == "render":
        if a.local and a.on:
            ap.error("--local and --on exclude each other")
        if (a.out or a.dry_run) and a.local:
            ap.error("--out and --dry-run are for a remote render, not --local")
        if (a.out or a.dry_run) and not a.on and not G.is_coordinator():
            ap.error("--out and --dry-run need --on MACHINE")
        if a.out and len(days) != 1:
            ap.error("--out: exactly one DAY")
    if cmd == "publish":
        if a.videos and (days or a.all):
            ap.error("--videos publishes only the videos: no DAY, no --all")
        if a.all and days:
            ap.error("either DAYs or --all")
        if not (days or a.all or a.videos):
            ap.error("name the DAY(s) to publish, or --all for every day")
    if cmd == "freeze" and (not days or (a.list and len(days) != 1)):
        ap.error("name the DAY(s) to freeze (with --list exactly one)")
    return cmd, a


def main(argv: list[str] | None = None):
    argv = sys.argv[1:] if argv is None else argv
    cmd, a = parse(argv)
    if G.needs_cap(cmd, local_flag=getattr(a, "local", False),
                   remote_render=cmd == "render" and not getattr(a, "local", False)):
        G.reexec_capped(argv, sys.executable, str(C.ART / "diary.py"))  # a heavy job: own memory-capped scope
    if cmd == "ocw-repo":  # for collect.sh and the Makefile
        print(C.ROOT)
        return
    try:
        if not (cmd == "render" and os.environ.get("OCW_ART_RENDER_ONLY")):  # a render machine has no OCW checkout
            check_ocw()
    except SystemExit as e:
        if cmd == "collect":  # the dashboard shows why the collector stopped
            now = iso_now()
            write_status({"start": now, "end": now, "status": "failed", "run_day": now[:10], "days": {},
                          "new_files": 0, "media": None, "mask_check": None, "sheets": False,
                          "errors": [str(e).splitlines()[0]], "log": os.environ.get("OCW_ART_LOG", "")},
                         final=True)
        raise
    if cmd == "agent-event":
        t = a.time or dt.datetime.now().astimezone().isoformat(timespec="seconds")
        e = agent_event(a.day or t[:10], a.task, a.branch, a.event, a.agent, a.commits, a.note, t)
        print(json.dumps(e, ensure_ascii=False))
        return
    if cmd == "gallery":
        gallery_command(a)
        return
    if cmd == "emoji":
        from . import emoji
        log(f"emoji: {len(emoji.fetch())} fetched, {len(emoji.entries())} pinned")
        return
    if cmd == "readme":
        with art_lock("readme"):
            readme.build()
        return
    if cmd in ("stage", "sync"):
        if not files.on_server():
            raise SystemExit(f"{cmd}: publish_target is not \"server\" (ocw-art.toml)")
        if cmd == "stage":
            with art_lock("stage"):
                files.stage()
        else:
            files.sync("files" if a.files else "site" if a.site else "all", dry_run=a.dry_run)
        return
    if cmd in ("lfs-budget", "lfs-commit", "lfs-push"):
        lfs_command(cmd, a)
        return
    if cmd == "check-masked":
        with art_lock(cmd) if a.fix else contextlib.nullcontext():
            found = check_masked(fix=a.fix)
        for f in found:
            print(f)
        n = len(tracked_files())
        if found:
            raise SystemExit(f"check-masked: {len(found)} private pattern(s) in the tracked text files or media "
                             f"names (values not shown); `diary.py check-masked --fix` masks the text files")
        log(f"check-masked: {n} tracked text files and the media names, no private patterns")
        return
    on = a.on if cmd == "render" else None
    if cmd == "render" and not on and G.must_render_remote(a.local, None):
        on = G.choose_render_machine()  # never on the coordinator (ART-PROJECT 4.3)
        log(f"render: the coordinator does not render; using the least busy build machine, {on}")
    if cmd == "render" and on:  # on a build machine: no archive lock (it only reads the archive)
        from .remote import render_on
        for d in a.days or days_with_scripts():
            render_on(on, *split_variant(d), out=Path(a.out).expanduser().resolve() if a.out else None,
                      dry_run=a.dry_run)
        return
    if cmd == "render" and a.days and all(split_variant(d)[1] for d in a.days):
        # Variants write only their own work folder and diary/variants/ and
        # read the written journal: no archive lock, so they can run beside
        # the collector and each other (ART-PROJECT 4.2).
        for d in a.days:
            render(*split_variant(d))
        return
    with art_lock(" ".join(argv)):
        run_command(cmd, a)


def gallery_command(a):
    if a.max_mb is None:
        a.max_mb = gallery.default_max_mb()
    elif not files.on_server() and not 0 < a.max_mb < 1000:
        raise SystemExit("--max-mb: above 0 and below 1000 (GitHub Pages allows 1 GB per site)")
    if a.action == "serve":
        gallery.serve(a.port)
    elif a.action == "deploy":
        gallery.deploy(a.wait)
    else:
        with art_lock(f"gallery {a.action}"):
            if a.action == "build":
                gallery.build(a.max_mb, a.jobs)
            else:
                gallery.publish(a.max_mb, a.jobs, a.wait, sync=not a.no_sync)


def lfs_command(cmd, a):
    if cmd == "lfs-budget":
        why = lfs.lfs_available()
        if why:
            raise SystemExit(why)
        from . import files
        print(lfs.report(lfs.status(), in_use=not files.on_server()))
        return
    if cmd == "lfs-push":
        r = lfs.push()
        if not r["ok"]:
            raise SystemExit(f"lfs-push: {r['lfs_files']} LFS files but {r['committed_media']} committed media")
        return
    with art_lock("lfs-commit"):
        r = lfs.commit_days(a.days or None, a.dry_run, trailers=a.trailer)
    for c in r["committed"]:
        log(f"{'would commit' if c.get('dry_run') else 'committed'} {c['day']}: {c['files']} files, "
            f"{c['bytes'] / lfs.GIB:.2f} GiB" + (f" ({c['commit']})" if c.get("commit") else ""))
    if not r["committed"] and not r["refused"]:
        log("lfs-commit: nothing new to commit")
    if r["refused"]:
        raise SystemExit("lfs-commit: the budget is reached; " + lfs.budget_advice())


def crab(day: str):
    """The no-token day's animation; the counter starts at the day before's tokens."""
    before = (dt.date.fromisoformat(day) - dt.timedelta(days=1)).isoformat()
    try:
        total = json.loads((C.HIST / before / "tokens.json").read_text())["total"]["total"]
    except (OSError, KeyError, ValueError):
        total = 0
    render_crab(day, int(total))


def run_command(cmd: str, a: argparse.Namespace):
    days = list(getattr(a, "days", []))
    if cmd == "diary":
        diary()
        return
    if cmd == "collect":
        st = collect(days or None, a.sheets, gallery_=not a.no_gallery, lfs_=a.lfs)
        if st["status"] != "ok":
            raise SystemExit("collect failed: " + "; ".join(st["errors"]))
        return
    if cmd == "publish":  # parse(): DAYs, --all, or --videos (only the videos + SHA256SUMS, no day zips)
        publish([] if a.videos else days or all_days(), sync=not a.no_sync)
        return
    if cmd == "freeze":
        for d in days:
            if a.off:
                selection.thaw(d)
            elif a.list:
                selection.freeze_list(d, Path(a.list))
            elif a.published:
                selection.freeze_published(d)
            else:
                selection.freeze_now(d)
        return
    if cmd == "recount" and not days:
        raise SystemExit("recount: name the days (YYYY-MM-DD ...)")
    if not days:
        days = all_days() if cmd in ALL_DAYS_DEFAULT else days_with_scripts()
    if cmd == "all":
        for d in days:
            gather(d)
            journal(d)
            render(d)
        diary()
        return
    if cmd == "gather":
        # Without DAY also yesterday and today: they may have no commit yet.
        gather_days(days if a.days else sorted({*days, *default_collect_days()}))
        return
    fn = {"fetch": fetch, "journal": journal, "sheet": sheet,
          "render": render, "stamp": stamp, "prompts": prompts,
          "tokens": tokens, "co2": co2, "recount": recount, "agent-backfill": agent_backfill, "crab": crab}[cmd]
    for d in days:
        if cmd == "render":
            render(*split_variant(d))
        else:
            fn(d)


if __name__ == "__main__":
    main()
