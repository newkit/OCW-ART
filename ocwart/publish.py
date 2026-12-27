"""Publishing (ART-PROJECT §2, §6.4): masked day zips, videos, SHA256SUMS –
to the deploy server's files (publish_target "server", the default since
2026-11-30: ocwart/files.py stages them and OCW's deploy-server.sh art-sync
sends them), else to the GitHub release build-history."""

from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

from . import core as C
from . import files as F
from .core import ART_GH, log, LOGS, RELEASE, run, sha, TEXT, VIDEO

# GitHub refuses release assets of 2 GiB or more: a bigger day zip is split
# into the day zip without the videos and ocw-build-history-DAY-videos.zip.
ASSET_MAX = 2_000_000_000
from .archive import withheld
from .incidents import hosting_line
from .mask import _secrets, mask, private_findings, write_tracked
from .selection import keeps

# Left out of the public day zip: the build machines' samples (1 GB a day,
# and nothing a reader of the diary needs; the archive keeps it).
NOT_IN_ZIP = {"servers.jsonl", "deb.jsonl", ".sources.json"}
# … and what the build infrastructure writes about itself (disks, services,
# cleaning up, this collector): a machine's business, no part of the diary.
NOT_IN_ZIP_RE = re.compile(r"(?:^|-)(?:janitor|art-runs|art(?=\.(?:json|log)$)"
                           r"|merge-queue-logs-batch-\d+-gc(?=[.-]))")


def zip_text(f: Path, secrets, day: str) -> str:
    """A text file of the day folder as it goes into the public zip: masked,
    the incident log without the hosting kinds (as in the journal)."""
    text = f.read_text(errors="replace")
    if f.name == "incidents.jsonl":
        text = "".join(ln for ln in text.splitlines(keepends=True) if not hosting_line(ln))
    return mask(text, secrets, day=day)


def zip_files(day: str) -> list[Path]:
    """The day folder's files that go into its public zip: no withheld file
    (withheld.txt), no name with a private pattern, no machine samples; of a
    frozen day only its selection (ocwart/selection.py)."""
    held, secrets = withheld(), _secrets()
    src = C.HIST / day
    return [f for f in sorted(src.rglob("*"))
            if f.is_file() and f.name not in NOT_IN_ZIP and not NOT_IN_ZIP_RE.search(f.name)
            and keeps(day, f.relative_to(src).as_posix())
            and f"{day}/{f.name}" not in held and not private_findings(f.name, secrets, day=day)]


def masked_copy(day: str) -> Path:
    """A copy of the day folder for the public zip: text files (logs, build
    log, journal, prompts) masked like the prompts (§2.3: build machines'
    hosts and users, the home directory, e-mail addresses); media are
    hard-linked. The archive itself is left as it was."""
    secrets = _secrets()
    src = C.HIST / day
    stage = C.WORK / "publish"
    dest = stage / day
    if dest.exists():
        shutil.rmtree(dest)
    for f in zip_files(day):
        t = dest / f.relative_to(src)
        t.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix.lower() in TEXT | LOGS:
            t.write_text(zip_text(f, secrets, day))
            shutil.copystat(f, t)
        else:
            try:
                os.link(f, t)
            except OSError:
                shutil.copy2(f, t)
    return stage


def publish(days: list[str], sync: bool = True):
    """Day zips, SHA256SUMS and (server) the plan, then the upload; with
    sync=False everything is built and staged and nothing leaves this machine
    (`diary.py sync` sends exactly that later)."""
    if not sync and not F.on_server():
        raise SystemExit('publish --no-sync: only with publish_target "server"')
    files = []
    for d in days:
        folder = C.HIST / d
        if not folder.exists():
            continue
        z = C.HIST / f"ocw-build-history-{d}.zip"
        if z.exists():
            z.unlink()
        zv = C.HIST / f"ocw-build-history-{d}-videos.zip"
        if zv.exists():
            zv.unlink()
        stage = masked_copy(d)
        run(["zip", "-q", "-r", z, d], cwd=stage)
        if z.stat().st_size >= ASSET_MAX and not F.on_server():  # the server takes any size
            # too big for one release asset: the videos go into their own zip
            z.unlink()
            videos = sorted(str(f.relative_to(stage)) for f in (stage / d).rglob("*")
                            if f.is_file() and f.suffix.lower() in VIDEO)
            run(["zip", "-q", "-r", z, d, "-x", *videos], cwd=stage)
            run(["zip", "-q", zv, *videos], cwd=stage)
            for f in (z, zv):
                if f.stat().st_size >= ASSET_MAX:
                    raise SystemExit(f"publish: {f.name} is {f.stat().st_size / 1e9:.2f} GB, over "
                                     f"the release's 2 GiB per file")
            files.append(zv)
        shutil.rmtree(stage / d)
        files.append(z)
    files += sorted(C.OUT.glob("*.mp4")) + F.variant_videos()
    # Checksums of every zip and video known locally (all days, not only these).
    sums = C.HIST / "SHA256SUMS"
    write_tracked(sums, "".join(f"{sha(f)}  {f.name}\n" for f in
                                [*sorted(C.HIST.glob("ocw-build-history-*.zip")), *sorted(C.OUT.glob("*.mp4")), *F.variant_videos()]))
    files.append(sums)
    if F.on_server():
        # The day's zip, the videos and SHA256SUMS go to the files server; the
        # site follows with `diary.py gallery publish` (make publish).
        F.stage()
        if sync:
            F.sync("files")
        return
    for f in files:
        log(f"upload {f.name} ({f.stat().st_size / 1e6:.1f} MB)")
    ensure_release()
    run(["gh", "release", "upload", RELEASE, "-R", ART_GH, "--clobber", *files])


RELEASE_NOTES = (
    "The OCW Build Diary (https://github.com/newkit/OCW-ART): a video per build day of Open Cycling World "
    "(`ocw-diary-day-NN-YYYY-MM-DD.mp4`), the growing diary (`ocw-build-diary.mp4`), and the day's archive, "
    "one zip per day (`ocw-build-history-YYYY-MM-DD.zip`: screenshots, videos, sounds, logs, journal; text "
    "masked; a day over 2 GB keeps its videos in `ocw-build-history-YYYY-MM-DD-videos.zip`). `SHA256SUMS` lists the zips and videos; `index.md` describes the test-output files. "
    "`gallery-pages.zip` and `gallery-YYYY-MM-DD.zip` are the web gallery (thumbnails, web copies, pages), "
    "deployed to https://newkit.github.io/OCW-ART/.\n\n"
    "Not a software release. Map renders contain OpenStreetMap-derived data: © OpenStreetMap contributors "
    "(ODbL).\n")


def ensure_release():
    """Creates the release `build-history` on OCW-ART when it is missing."""
    if run(["gh", "release", "view", RELEASE, "-R", ART_GH], capture_output=True, check=False).returncode == 0:
        return
    log(f"creating the release {RELEASE} on {ART_GH}")
    run(["gh", "release", "create", RELEASE, "-R", ART_GH, "--prerelease",
         "--title", "OCW Build Diary (videos and day archives)", "--notes", RELEASE_NOTES])
