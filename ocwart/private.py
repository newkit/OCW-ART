"""The private hosting repository (ART-PROJECT 3.16): counts only.

Since 2026-12-06 the hosted server's extras, the accounts service and the
deploy kit are developed in a private repository (newkit/ocw-server,
proprietary; OCW spec 10 *The hosting is private*). The diary shows how
much happened there – commits and test runs per day – and nothing else: no
commit titles, file names, code, logs or media of it are read into the
journal, the archive or the videos.

Its checkout: OCW_SERVER_DIR, else `ocw_server_repo` in ocw-art.toml (relative
to this checkout), else ../ocw-server next to this checkout. Without it the
counts are None and nothing is shown. The deploy kit (`files.sync`) is its
`scripts/deploy-server.sh`.
"""

from __future__ import annotations

import json
import os
import subprocess
import tomllib
from pathlib import Path

from . import core as C


def server_repo() -> Path:
    """The private repository's checkout (OCW_SERVER_DIR, ocw-art.toml, ../ocw-server)."""
    env = os.environ.get("OCW_SERVER_DIR")
    if env:
        return Path(env).expanduser().resolve()
    if C.CONFIG.is_file():
        try:
            v = tomllib.loads(C.CONFIG.read_text()).get("ocw_server_repo")
        except tomllib.TOMLDecodeError as e:
            raise SystemExit(f"{C.CONFIG.name}: {e}") from None
        if v:
            return (C.ART / Path(v).expanduser()).resolve()
    return (C.ART.parent / "ocw-server").resolve()


def commits(day: str, repo: Path | None = None) -> int | None:
    """Commits authored on `day` (local time) on any branch; None without
    the checkout. Only the dates are read."""
    repo = repo or server_repo()
    if not (repo / ".git").exists():
        return None
    try:
        r = subprocess.run(["git", "-C", str(repo), "log", "--all", "--format=%ad",
                            "--date=format-local:%Y-%m-%d"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    return sum(1 for line in r.stdout.split() if line == day)


def test_runs(day: str, repo: Path | None = None) -> int | None:
    """Build and test runs on the build machines on `day` (the lines of its
    own test-output/build-log/DAY/runs.jsonl, written by OCW's remote.sh with
    OCW_REMOTE_TREE); None without the checkout. Only counted."""
    repo = repo or server_repo()
    if not repo.is_dir():
        return None
    p = repo / "test-output" / "build-log" / day / "runs.jsonl"
    if not p.is_file():
        return 0
    n = 0
    for line in p.read_text(errors="replace").splitlines():
        try:
            json.loads(line)
        except ValueError:
            continue
        n += 1
    return n


def counts(day: str, repo: Path | None = None) -> dict | None:
    """{"commits", "test_runs"} of `day`, or None without the checkout."""
    repo = repo or server_repo()
    c = commits(day, repo)
    if c is None:
        return None
    return {"commits": c, "test_runs": test_runs(day, repo) or 0}


def line(cnt: dict | None) -> str | None:
    """The journal's one line about it (counts only), or None."""
    if not cnt or not (cnt["commits"] or cnt["test_runs"]):
        return None
    return (f"Private hosting repository: {cnt['commits']} commits, {cnt['test_runs']} test runs "
            "(counts only).")
