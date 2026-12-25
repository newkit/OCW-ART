"""The archive (ART-PROJECT §2): fetch a day from the release, gather the day's
files from OCW's test-output, stamp capture times into PNG/MP4."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import shutil
import struct
from pathlib import Path

from . import core as C
from .core import ART_GH, AUDIO, COLLECTOR_FILES, ffmpeg, IMAGE, log, LOGS, OCW_GH, RELEASE, run, TEXT, VIDEO
from .seen import Seen

# ------------------------------------------------------------------ gather


def download(name: str) -> bool:
    """A day zip from the files server (§6.4), checked against its folder's
    SHA256SUMS there; False when it is not there."""
    import hashlib
    import urllib.error
    import urllib.request
    from . import files as F
    try:
        with urllib.request.urlopen(F.folder_url("days") + "SHA256SUMS", timeout=30) as r:
            sums = {}
            for line in r.read().decode().splitlines():
                m = re.match(r"^([0-9a-f]{64}) [ *](.+)$", line.strip())
                if m:
                    sums[m.group(2)] = m.group(1)
        if name not in sums:
            return False
        tmp = C.HIST / (name + ".part")
        h = hashlib.sha256()
        with urllib.request.urlopen(F.url(name, "days"), timeout=60) as r, open(tmp, "wb") as f:
            for b in iter(lambda: r.read(1 << 20), b""):
                h.update(b)
                f.write(b)
    except (urllib.error.URLError, OSError) as e:
        log(f"{name}: not from the files server ({e})")
        return False
    if h.hexdigest() != sums[name]:
        tmp.unlink(missing_ok=True)
        log(f"{name}: the download does not match SHA256SUMS")
        return False
    tmp.replace(C.HIST / name)
    return True


def fetch(day: str):
    """The day zip (and its videos zip) from the files server, else the
    GitHub release (OCW-ART's, then OCW's for days 1-4), unpacked."""
    from . import files as F
    C.HIST.mkdir(parents=True, exist_ok=True)
    z = C.HIST / f"ocw-build-history-{day}.zip"
    if F.on_server() and not z.exists() and download(z.name):
        download(f"ocw-build-history-{day}-videos.zip")
    if not z.exists():
        r = run(
            ["gh", "release", "download", RELEASE, "-R", ART_GH, "-D", C.HIST, "-p", z.name],
            check=False,
        )
        if r.returncode:  # days 1-4 are on OCW's release too
            r = run(["gh", "release", "download", RELEASE, "-R", OCW_GH, "-D", C.HIST, "-p", z.name],
                    check=False)
        if r.returncode:
            log(f"{day}: no zip on the release")
            return
    # a day over 2 GB keeps its videos in a zip of their own (publish.ASSET_MAX)
    zv = C.HIST / f"ocw-build-history-{day}-videos.zip"
    if not zv.exists():
        run(["gh", "release", "download", RELEASE, "-R", ART_GH, "-D", C.HIST, "-p", zv.name], check=False)
    if not (C.HIST / day).exists():
        run(["unzip", "-q", "-n", z, "-d", C.HIST])
        if zv.exists():
            run(["unzip", "-q", "-n", zv, "-d", C.HIST])
    log(f"{day}: unpacked {z.name}" + (f" and {zv.name}" if zv.exists() else ""))


TIME_RE = re.compile(r"^(\d{6})-")
DIR_TIME_RE = re.compile(r"(\d{4}-?\d{2}-?\d{2})[-_T]?(\d{6})")


def file_time(path: Path) -> tuple[str, str]:
    """(YYYY-MM-DD, HHMMSS) of a file: name, folder name, else mtime."""
    for part in [path.name, *[p.name for p in path.parents][:3]]:
        m = DIR_TIME_RE.search(part)
        if m:
            d = m.group(1).replace("-", "")
            return f"{d[:4]}-{d[4:6]}-{d[6:]}", m.group(2)
    t = dt.datetime.fromtimestamp(path.stat().st_mtime)
    m = TIME_RE.match(path.name)
    hms = m.group(1) if m else t.strftime("%H%M%S")
    # A date folder (test-output/YYYY-MM-DD/...) is the day.
    for p in path.parents:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.name):
            return p.name, hms
    return t.strftime("%Y-%m-%d"), hms


def slug(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9.,+-]+", "-", s).strip("-")
    return re.sub(r"-{2,}", "-", s)


def sources() -> list[Path]:
    """Every checkout's test-output (main + agent worktrees)."""
    out = [C.TEST_OUTPUT]
    if C.WORKTREES is not None:
        out += sorted(C.WORKTREES.glob("*/test-output"))
    # Never a private checkout's media (ART-PROJECT 3.16).
    from .private import private_dir
    priv = private_dir()
    return [p for p in out if p.is_dir() and not (priv and p.resolve().is_relative_to(priv))]


def withheld() -> set[str]:
    """`DAY/name` of the media withheld from the archive (ART-PROJECT §2.5):
    `build-history/withheld.txt`, one per line, `#` starts a comment. They
    are never gathered again; the files themselves wait, local only, in
    `build-history/.withheld/DAY/`."""
    p = C.HIST / "withheld.txt"
    if not p.exists():
        return set()
    return {ln.split("#", 1)[0].strip() for ln in p.read_text().splitlines()} - {""}


def is_build_log(f: Path) -> bool:
    """`build-log/DAY/file` only: a run's own build log further down
    (`build-log/NAME/DAY/runs.jsonl`) must not replace the day's."""
    return f.parent.parent.name == "build-log"


def scan() -> dict[str, list[tuple[Path, Path]]]:
    """Every source file worth keeping, by its day: {day: [(source folder,
    file)]}. One walk over the checkouts for all days (their test-output/
    folders hold over 50,000 files)."""
    out: dict[str, list[tuple[Path, Path]]] = {}
    for src in sources():
        for f in sorted(src.rglob("*")):
            if f.suffix.lower() not in IMAGE | VIDEO | AUDIO | TEXT | LOGS or f.name == "index.md":
                continue
            if C.HIST in f.parents or not f.is_file():
                continue
            try:
                day, _ = file_time(f)
            except FileNotFoundError:  # its worktree is being removed
                continue
            out.setdefault(day, []).append((src, f))
    return out


# A build log file above this size is only added to (servers.jsonl, over 1 GB
# a day): its archive copy gets the new end, not the whole file again.
BIG_LOG = 16 << 20


def update_copy(src: Path, target: Path):
    """Brings the archive's copy of a build log up to date."""
    target.parent.mkdir(parents=True, exist_ok=True)
    have = target.stat().st_size if target.exists() else 0
    if src.suffix == ".jsonl" and BIG_LOG <= have < src.stat().st_size:
        tail = 1 << 16
        with open(src, "rb") as s, open(target, "r+b") as t:
            s.seek(have - tail)
            t.seek(have - tail)
            if s.read(tail) == t.read(tail):  # the same file, grown
                shutil.copyfileobj(s, t, 1 << 20)
                t.flush()
                shutil.copystat(src, target)
                return
    shutil.copy2(src, target)


def gather(day: str, found: dict | None = None) -> int:
    """Copies the day's new files into the archive. `found`: a scan() to use
    (several days: one walk for all)."""
    files = (scan() if found is None else found).get(day, [])
    held = withheld()
    dest = C.HIST / day
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "logs").mkdir(exist_ok=True)
    # Checksums of the gathered originals: the copies here get metadata
    # (stamp), so their own checksums differ from the sources'.
    manifest = dest / "logs" / ".sources.json"
    known = json.loads(manifest.read_text()) if manifest.exists() else {}
    build_log = dest / "logs" / "build-log"
    added = 0
    with Seen() as seen:
        for f in dest.rglob("*"):
            if f.is_file() and f.name != manifest.name:
                if f.parent == build_log and f.stat().st_size >= BIG_LOG:
                    continue  # updated in place, never compared by checksum
                known.setdefault(seen.sha(f), f.name)
        for src, f in files:
            try:
                added += gather_file(day, src, f, dest, known, held, seen)
            except FileNotFoundError:
                if f.exists():
                    raise
                log(f"{day}: {f.name} is gone (its worktree was removed)")
        manifest.write_text(json.dumps(known, indent=0))
        stamp(day, seen)
    media = [f for f in dest.iterdir() if f.suffix.lower() in IMAGE | VIDEO | AUDIO]
    log(f"{day}: {added} new files; {len(media)} images/videos/sounds in {dest}")
    return added


def gather_file(day: str, src: Path, f: Path, dest: Path, known: dict, held: set[str], seen: Seen) -> int:
    """One source file into the day's folder; 1 when it is new there."""
    ext = f.suffix.lower()
    if is_build_log(f):
        # The build log (remote.sh runs, dashboard samples) grows
        # during the day: keep one copy per file, updated in place.
        target = dest / "logs" / "build-log" / f.name
        if target.exists() and target.stat().st_size == f.stat().st_size:
            return 0
        update_copy(f, target)
        # The collector's own status and log change every run.
        return int(f.name not in COLLECTOR_FILES)
    h = seen.sha(f)
    if h in known:
        return 0
    _, hms = file_time(f)
    rel = f.relative_to(src).with_suffix("").as_posix()
    stem = re.sub(r"^\d{4}-\d{2}-\d{2}/", "", rel)
    stem = DIR_TIME_RE.sub("", stem)
    stem = re.sub(r"(^|/)\d{6}-", r"\1", stem)
    stem = re.sub(r"(^|[-/])(nogit|[0-9a-f]{7}(-dirty)?)-", r"\1", stem)
    stem = re.sub(r"agent-[0-9a-f]{17}", "agent", stem)
    name = f"{hms}-{slug(stem)[:90] or 'file'}{ext}"
    if f"{day}/{name}" in held:
        known[h] = name
        return 0
    target = (dest / "logs" if ext in LOGS else dest) / name
    n = 2
    while target.exists():
        target = target.with_name(f"{hms}-{slug(stem)[:90]}-{n}{ext}")
        n += 1
    shutil.copy2(f, target)
    known[h] = target.name
    return 1


def gather_days(days: list[str]):
    """gather for several days: one walk over the sources, and what the cache
    holds of files that are gone is forgotten."""
    found = scan()
    for d in days:
        gather(d, found)
    with Seen() as seen:
        seen.prune()


# ------------------------------------------------------------------- stamp
#
# Every photo and video carries its ISO 8601 date and time in the file
# (ART-PROJECT.md §2): PNG `tEXt` "Creation Time", MP4 `creation_time`.
# The app writes them itself (spec 2.24+); for older files the archive copy
# gets them from the capture time (file name / folder / mtime).


def capture_time(day: str, name: str) -> dt.datetime:
    m = TIME_RE.match(name)
    hms = m.group(1) if m else "000000"
    t = dt.datetime.strptime(f"{day} {hms}", "%Y-%m-%d %H%M%S")
    return t.astimezone()  # local time zone of this machine (the build's)


def png_chunks(f, size: int):
    """(offset, length, kind) of a PNG's chunks up to its end; only the chunk
    headers are read, never the picture data."""
    i = 8
    while i + 8 <= size:
        f.seek(i)
        n, kind = struct.unpack(">I4s", f.read(8))
        yield i, n, kind
        i += 12 + n


def png_text(path: Path) -> dict[str, str]:
    out = {}
    with open(path, "rb") as f:
        for i, n, kind in png_chunks(f, path.stat().st_size):
            if kind == b"tEXt":
                f.seek(i + 8)
                k, _, v = f.read(min(n, 1 << 20)).partition(b"\0")
                out[k.decode("latin-1")] = v.decode("latin-1")
            if kind == b"IEND":
                break
    return out


def png_add_text(path: Path, items: dict[str, str]):
    """Insert tEXt chunks before the first IDAT."""
    import zlib

    size = path.stat().st_size
    with open(path, "rb") as f:
        if f.read(8) != b"\x89PNG\r\n\x1a\n":
            return
        at = size
        for i, _, kind in png_chunks(f, size):
            if kind == b"IDAT":
                at = i
                break
        chunks = b""
        for k, v in items.items():
            body = k.encode("latin-1") + b"\0" + v.encode("latin-1")
            chunks += struct.pack(">I", len(body)) + b"tEXt" + body + struct.pack(
                ">I", zlib.crc32(b"tEXt" + body) & 0xFFFFFFFF)
        tmp = path.with_suffix(path.suffix + ".tmp")
        f.seek(0)
        with open(tmp, "wb") as t:
            t.write(f.read(at))  # the header chunks
            t.write(chunks)
            shutil.copyfileobj(f, t, 1 << 20)
    os.utime(tmp, (path.stat().st_atime, path.stat().st_mtime))
    tmp.replace(path)


def mp4_creation_time(path: Path) -> str:
    return run(["ffprobe", "-v", "error", "-show_entries", "format_tags=creation_time",
                "-of", "csv=p=0", path], capture_output=True, text=True,
               check=False).stdout.strip()


def stamp(day: str, seen: Seen | None = None):
    """Writes the capture time into every archived PNG and MP4 that has none
    (`seen`: the files checked before are not opened again)."""
    if seen is None:
        with Seen() as s:
            return stamp(day, s)
    n = 0
    for f in sorted((C.HIST / day).iterdir()):
        ext = f.suffix.lower()
        if ext not in {".png", ".mp4"}:
            continue
        if seen.stamped(f):
            continue
        t = capture_time(day, f.name)
        if ext == ".png":
            if "Creation Time" in png_text(f):
                seen.set_stamped(f)
                continue
            png_add_text(f, {"Creation Time": t.isoformat(timespec="seconds"),
                             "Comment": "OCW build history (time from the capture's file name)"})
        else:
            if mp4_creation_time(f):
                seen.set_stamped(f)
                continue
            tmp = f.with_name(f.stem + ".stamp.mp4")
            ffmpeg("-i", f, "-map", "0", "-c", "copy", "-metadata",
                   f"creation_time={t.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000000Z')}",
                   "-metadata", "comment=OCW build history (time from the capture's file name)", tmp)
            os.utime(tmp, (f.stat().st_atime, f.stat().st_mtime))
            tmp.replace(f)
        seen.set_stamped(f)
        n += 1
    log(f"{day}: stamped {n} files with their ISO 8601 capture time")
