"""Rendering a day video on a build machine (`diary.py render DAY --on leela`).

deb has little memory (15 GB; parallel renders pushed it into swap), so a
render can run on a build machine of OCW's config/machines.toml. The machine
gets a small checkout of this tool (`~/src/OCW-ART-render`): the code, the
assets, the day's script and the day's archive folder (its pictures, videos
and text; of logs/ only the build-log run list the diff-rave concept reads),
plus the brand font if this machine has it. The render runs there with the
same command and `OCW_ART_RENDER_ONLY=1` (no OCW checkout there: the written
journal.json is read, as a variant does), the finished mp4 and the render log
come back to the place they would have on deb. Nothing is published, and the
media go nowhere but deb and that machine.

The connection is OCW's scripts/remote.sh: rsync uses a tiny wrapper that
runs `remote.sh MACHINE ssh …`, so the keys, the known_hosts file and the
host stay in OCW's config (nothing of them is written here). The machine must
be enabled for building (`remote.sh MACHINE enabled`; the build dashboard's
battery guard applies).
"""

from __future__ import annotations

import os
import shlex
import subprocess
import time
from pathlib import Path

from . import core as C
from .core import log

# Relative to the build user's home. OCW_ART_REMOTE_DIR names another folder
# (a branch's own, so its code never mixes with a render of the main checkout).
REMOTE_DIR = os.environ.get("OCW_ART_REMOTE_DIR") or "src/OCW-ART-render"
BRAND_DIR = "brand-fonts"          # in the remote checkout
# What of a day's logs/ a render reads (concepts/diffrave.py).
LOG_KEEP = ("logs/build-log/runs.jsonl",)
CODE_DIRS = ("ocwart", "assets")
# The render's own memory-capped scope on the build machine (where it has a
# user systemd): it shares the machine with builds and must not push it out of
# memory.
REMOTE_CAP = "systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0"


def remote_sh() -> Path:
    return C.ROOT / "scripts" / "remote.sh"


def script_names(day: str, variant: str | None) -> list[str]:
    """The day scripts a render reads: the variant's, else the day's."""
    return [f"days/{day}-{variant}.toml" if variant else f"days/{day}.toml"]


def plan(day: str, variant: str | None = None) -> list[str]:
    """What gets synced, as paths relative to this checkout (sorted)."""
    out = ["diary.py"]
    for d in CODE_DIRS:
        for p in sorted((C.ART / d).rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
                out.append(p.relative_to(C.ART).as_posix())
    out += [s for s in script_names(day, variant) if (C.ART / s).is_file()]
    hist = C.HIST / day
    hrel = hist.relative_to(C.ART).as_posix() if hist.is_relative_to(C.ART) else f"build-history/{day}"
    if hist.is_dir():
        for p in sorted(hist.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(hist).as_posix()
            if rel.startswith("logs/") and rel not in LOG_KEEP:
                continue
            out.append(f"{hrel}/{rel}")
    return out


def output_path(day: str, variant: str | None) -> Path:
    """Where the finished video lands (and on the machine): the same as a
    local render, from the written journal's day number."""
    import json
    from .render import video_path
    j = json.loads((C.HIST / day / "journal.json").read_text())
    return video_path(day, int(j["number"]), variant)


def check_enabled(machine: str):
    r = subprocess.run([str(remote_sh()), machine, "enabled"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"render --on {machine}: {(r.stdout + r.stderr).strip() or 'not enabled'}")


def wrapper(machine: str) -> Path:
    """rsync's remote shell: drops the host argument rsync adds and runs the
    command through `remote.sh MACHINE ssh` (OCW's key and known_hosts)."""
    d = C.WORK / "remote"
    d.mkdir(parents=True, exist_ok=True)
    w = d / f"rsh-{machine}.sh"
    w.write_text(f"#!/bin/sh\nshift\nexec {shlex.quote(str(remote_sh()))} {shlex.quote(machine)} ssh \"$@\"\n")
    w.chmod(0o755)
    return w


def rsync(machine: str, args: list[str]):
    cmd = ["rsync", "-a", "-e", str(wrapper(machine)), *args]
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise SystemExit(f"rsync failed ({r.returncode}): {' '.join(args[:2])} …")


def render_on(machine: str, day: str, variant: str | None = None, out: Path | None = None,
              dry_run: bool = False) -> Path:
    """Renders the day (or variant) on `machine` and brings the mp4 and the
    render log back; returns the local mp4 (`out`, else the usual place)."""
    from .render import journal
    name = f"{day}-{variant}" if variant else day
    if not variant and not dry_run:
        journal(day)  # written here (needs the OCW checkout); the machine reads it
    files = plan(day, variant)
    if dry_run:
        for f in files:
            print(f)
        log(f"render --on {machine} {name}: {len(files)} files would be synced to ~/{REMOTE_DIR}")
        return output_path(day, variant) if (C.HIST / day / "journal.json").is_file() else Path()
    check_enabled(machine)
    mp4 = output_path(day, variant)
    dest = out or mp4
    t0 = time.time()
    lst = C.WORK / "remote" / f"files-{name}.txt"
    lst.parent.mkdir(parents=True, exist_ok=True)
    lst.write_text("\n".join(files) + "\n")
    sh = [str(remote_sh()), machine, "ssh"]
    subprocess.run([*sh, f"mkdir -p {REMOTE_DIR}/build-history"], check=True)
    log(f"render --on {machine} {name}: syncing {len(files)} files")
    rsync(machine, [f"--files-from={lst}", f"{C.ART}/", f"{machine}:{REMOTE_DIR}/"])
    env = "OCW_ART_RENDER_ONLY=1 OCW_ART_NO_MACHINES=1 OCW_AUDIO=off"  # (the journal read there is masked already)
    from .fonts import brand_dir, brand_otf
    if brand_otf():
        rsync(machine, ["--delete", f"{brand_dir()}/", f"{machine}:{REMOTE_DIR}/{BRAND_DIR}/"])
        env += f" OCW_ART_BRAND_FONTS={BRAND_DIR}"
    t1 = time.time()
    rel_log = f"build-history/.work/render-{name}.log"
    cmd = (f"cd {REMOTE_DIR} && mkdir -p build-history/.work && "
           f"cap=; if systemd-run --user --scope -q true 2>/dev/null; then cap='{REMOTE_CAP}'; fi; "
           f"{env} $cap nice -n 10 python3 diary.py render {name} > {rel_log} 2>&1; rc=$?; tail -n 5 {rel_log}; exit $rc")
    log(f"render --on {machine} {name}: rendering (log: {rel_log} there)")
    r = subprocess.run([*sh, cmd])
    t2 = time.time()
    dest.parent.mkdir(parents=True, exist_ok=True)
    logdest = dest.with_suffix(".log")
    rsync(machine, [f"{machine}:{REMOTE_DIR}/{rel_log}", str(logdest)])
    if r.returncode:
        raise SystemExit(f"render --on {machine} {name} failed ({r.returncode}); log: {logdest}")
    rel_mp4 = mp4.relative_to(C.ART).as_posix() if mp4.is_relative_to(C.ART) else f"build-history/diary/{mp4.name}"
    rsync(machine, [f"{machine}:{REMOTE_DIR}/{rel_mp4}", str(dest)])
    log(f"render --on {machine} {name}: {dest} (sync {t1 - t0:.0f} s, render {t2 - t1:.0f} s, "
        f"fetch {time.time() - t2:.0f} s)")
    return dest
