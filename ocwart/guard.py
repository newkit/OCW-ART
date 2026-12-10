"""Keeps heavy work off the coordinator's memory (docs/ART-PROJECT.md 4.3).

deb (the 16 GB coordinator) ran out of memory on 2026-12-10 when a local
render ran beside the Claude session's agents; the OOM killer ended the whole
session. Two rules, both only on the coordinator:

1. Rendering (and every other video encode: variants) runs on a build machine,
   never on deb. `choose_render_machine` picks the least busy enabled Linux
   machine through OCW's scripts/pick-machine.sh; only `--local` renders here.
2. Heavy local work (collect, gather, sheets / thumbnails, publish packaging,
   gallery, LFS, the diary video, a `--local` render) re-executes diary.py in
   its own memory-capped systemd scope, so an overrun kills that job only.

Switches: OCW_ART_COORDINATOR=1 / 0 (force / deny the coordinator role, else
the host name is `deb`), OCW_ART_RENDER_ONLY=1 (a build machine rendering: it
renders locally), OCW_ART_NO_CAP=1 (no scope), OCW_ART_CAPPED=1 (set by the
re-exec, and by the systemd units that carry the same limits themselves).
"""

from __future__ import annotations

import os
import shutil
import socket
import subprocess
from typing import Callable, Mapping

COORDINATOR_HOST = "deb"
LINUX_BUILDERS = ("marge", "leela")
CAP = ["-p", "MemoryMax=6G", "-p", "MemorySwapMax=1G"]
OOM_SCORE_ADJ = "500"  # scope units cannot take OOMScoreAdjust=: set on this process, the scope's job inherits it
# Commands that read, copy, package or encode a lot (cli.py command names).
HEAVY = {"collect", "gather", "sheet", "publish", "all", "diary", "gallery", "lfs-commit", "lfs-push",
         "stage", "sync", "render", "fetch"}


def is_coordinator(env: Mapping[str, str] | None = None, hostname: str | None = None) -> bool:
    env = os.environ if env is None else env
    if env.get("OCW_ART_RENDER_ONLY"):
        return False
    flag = env.get("OCW_ART_COORDINATOR")
    if flag is not None and flag != "":
        return flag not in ("0", "no", "false")
    host = (hostname if hostname is not None else socket.gethostname()).split(".")[0].lower()
    return host == COORDINATOR_HOST


def must_render_remote(local_flag: bool, on: str | None, env: Mapping[str, str] | None = None,
                       hostname: str | None = None) -> bool:
    """True when `render` has to go to a build machine (no --on given)."""
    return not on and not local_flag and is_coordinator(env, hostname)


def pick_machine() -> str:
    """OCW's scripts/pick-machine.sh: marge or leela, the least busy."""
    from . import core as C
    r = subprocess.run([str(C.ROOT / "scripts" / "pick-machine.sh")], capture_output=True, text=True, timeout=30)
    return r.stdout.strip().split("\n")[-1] if r.returncode == 0 else ""


def usable(machine: str) -> bool:
    """Enabled for building and reachable (`remote.sh M enabled`, then a no-op over ssh)."""
    from .remote import remote_sh
    try:
        if subprocess.run([str(remote_sh()), machine, "enabled"], capture_output=True, timeout=30).returncode:
            return False
        return subprocess.run([str(remote_sh()), machine, "ssh", "true"], capture_output=True,
                              stdin=subprocess.DEVNULL, timeout=60).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def choose_render_machine(pick: Callable[[], str] = pick_machine, ok: Callable[[str], bool] = usable,
                          builders: tuple[str, ...] = LINUX_BUILDERS) -> str:
    """The picked machine if usable, else the other Linux builders in order;
    refuses (SystemExit) when none is."""
    try:
        first = pick()
    except (OSError, subprocess.SubprocessError):
        first = ""
    order = ([first] if first in builders else []) + [m for m in builders if m != first]
    for m in order:
        if ok(m):
            return m
    raise SystemExit("render: no build machine (" + ", ".join(builders) + ") is enabled and reachable, and "
                     "rendering on the coordinator (deb) is not allowed (it ran out of memory on 2026-12-10). "
                     "Name one with --on MACHINE, or force a local render under the 6 GB cap with --local.")


def scope_argv(argv: list[str], python: str, script: str) -> list[str]:
    return ["systemd-run", "--user", "--scope", "--quiet", *CAP, python, script, *argv]


def needs_cap(cmd: str, env: Mapping[str, str] | None = None, hostname: str | None = None,
              local_flag: bool = False, remote_render: bool = False) -> bool:
    env = os.environ if env is None else env
    if env.get("OCW_ART_CAPPED") or env.get("OCW_ART_NO_CAP"):
        return False
    if not is_coordinator(env, hostname):
        return False
    if cmd == "render" and remote_render:
        return False  # its heavy part runs on the build machine; the journal and the rsync are light
    return cmd in HEAVY


def reexec_capped(argv: list[str], python: str, script: str):
    """Replaces this process by diary.py inside a capped scope (marker set)."""
    if not shutil.which("systemd-run"):
        raise SystemExit("systemd-run not found: cannot cap the memory of this heavy job "
                         "(OCW_ART_NO_CAP=1 runs it without the cap)")
    os.environ["OCW_ART_CAPPED"] = "1"
    try:
        with open("/proc/self/oom_score_adj", "w") as f:  # raising it needs no privilege
            f.write(OOM_SCORE_ADJ)
    except OSError:
        pass
    os.execvp("systemd-run", scope_argv(argv, python, script))
